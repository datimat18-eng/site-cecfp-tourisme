<?php
/* Liaison site -> Brevo, étape 2 : lancé par une tâche planifiée du serveur (toutes les 10 minutes).
   Ajoute les adresses en attente à la liste Brevo des abonnés. Une adresse ne quitte l'attente
   que lorsque Brevo l'a acceptée ; en cas de panne, elle est renvoyée au passage suivant.

   php envoyer.php                       envoi normal
   php envoyer.php --etat                contrôle : réglages, accès à la liste, adresses en attente
   php envoyer.php --rattraper FICHIER   met en attente toutes les adresses trouvées dans un fichier texte

   Réglages : ~/brevo-liaison/config.php (hors du site public et hors du dépôt, voir config.exemple.php). */

if (PHP_SAPI !== 'cli') { http_response_code(404); exit; }
require __DIR__ . '/noter.php';
umask(0077);

$dossier = cecfp_brevo_dossier();
@mkdir($dossier, 0700, true);

function journal(string $texte): void {
    global $dossier;
    $ligne = date('Y-m-d H:i:s') . ' ' . $texte . "\n";
    file_put_contents("$dossier/journal.log", $ligne, FILE_APPEND);
    echo $ligne;
}

function masquer(string $email): string {
    [$nom, $domaine] = explode('@', $email, 2);
    return substr($nom, 0, 2) . '***@' . $domaine;
}

/* Renvoie [code HTTP (0 si Brevo est injoignable), réponse décodée]. */
function brevo(array $config, string $methode, string $chemin, ?array $corps = null): array {
    $c = curl_init(($config['api'] ?? 'https://api.brevo.com/v3') . $chemin);
    $entetes = ['api-key: ' . $config['cle'], 'accept: application/json'];
    if ($corps !== null) {
        $entetes[] = 'content-type: application/json';
        curl_setopt($c, CURLOPT_POSTFIELDS, json_encode($corps));
    }
    curl_setopt_array($c, [CURLOPT_CUSTOMREQUEST => $methode, CURLOPT_HTTPHEADER => $entetes,
        CURLOPT_RETURNTRANSFER => true, CURLOPT_CONNECTTIMEOUT => 10, CURLOPT_TIMEOUT => 20]);
    $reponse = curl_exec($c);
    $code = $reponse === false ? 0 : (int) curl_getinfo($c, CURLINFO_HTTP_CODE);
    return [$code, json_decode((string) $reponse, true) ?: []];
}

/* Un e-mail d'alerte par jour au plus. */
function alerter(array $config, string $texte): void {
    global $dossier;
    journal("ALERTE : $texte");
    $marque = "$dossier/derniere-alerte";
    if (empty($config['alerte']) || (is_file($marque) && time() - filemtime($marque) < 86400)) return;
    $ok = mail($config['alerte'], '=?UTF-8?B?' . base64_encode('Site CECFP : liaison Brevo à vérifier') . '?=',
        $texte . "\n\nAucune adresse n'est perdue : elles restent sur le serveur, dans brevo-liaison.",
        "Content-Type: text/plain; charset=UTF-8\r\n");
    if ($ok) touch($marque);
}

function en_attente(string $dossier): array {
    return glob("$dossier/attente/*.json") ?: [];
}

$mode = $argv[1] ?? '';

if ($mode === '--rattraper') {
    $texte = @file_get_contents($argv[2] ?? '');
    if ($texte === false) { fwrite(STDERR, "Fichier introuvable.\n"); exit(1); }
    preg_match_all('/[A-Z0-9._%+\-]+@[A-Z0-9.\-]+\.[A-Z]{2,}/i', $texte, $m);
    $n = 0;
    foreach (array_unique(array_map('strtolower', $m[0])) as $email) if (cecfp_brevo_noter($email)) $n++;
    journal("rattrapage : $n adresse(s) mise(s) en attente");
    exit;
}
if ($mode !== '' && $mode !== '--etat') { fwrite(STDERR, "Option inconnue : $mode\n"); exit(1); }

$config = is_file("$dossier/config.php") ? require "$dossier/config.php" : null;
if (!is_array($config) || empty($config['cle']) || empty($config['liste'])) {
    fwrite(STDERR, "Réglages absents ou incomplets : $dossier/config.php\n");
    exit(1);
}
$liste = (int) $config['liste'];

if ($mode === '--etat') {
    [$code, $r] = brevo($config, 'GET', "/contacts/lists/$liste");
    echo $code === 200
        ? "Brevo répond. Liste n° $liste : " . ($r['name'] ?? '?') . "\n"
        : "Brevo refuse ou ne répond pas (code $code). " . ($r['message'] ?? '') . "\n";
    echo 'En attente : ' . count(en_attente($dossier)) . ' ; refusées : ' . count(glob("$dossier/rejets/*.json") ?: []) . "\n";
    exit($code === 200 ? 0 : 1);
}

$verrou = fopen("$dossier/verrou", 'c');
if (!flock($verrou, LOCK_EX | LOCK_NB)) exit;
$fichiers = en_attente($dossier);
if (!$fichiers) exit;

/* La liste est vérifiée d'abord : ensuite, un code 400 ne peut venir que de l'adresse elle-même. */
[$code, $r] = brevo($config, 'GET', "/contacts/lists/$liste");
$ajoutes = 0;
$refus = [];
if ($code === 200) {
    foreach ($fichiers as $fichier) {
        $email = json_decode((string) file_get_contents($fichier), true)['email'] ?? '';
        /* Pas de champ emailBlacklisted : une personne désabonnée dans Brevo le reste. */
        [$code, $r] = brevo($config, 'POST', '/contacts',
            ['email' => $email, 'listIds' => [$liste], 'updateEnabled' => true]);
        if ($code === 201 || $code === 204) {
            unlink($fichier);
            $ajoutes++;
            $note = 'ajouté';
            if ($code === 204) {
                [$c2, $contact] = brevo($config, 'GET', '/contacts/' . rawurlencode($email));
                $note = $c2 === 200 && !empty($contact['emailBlacklisted'])
                    ? 'déjà connu et désabonné dans Brevo : ne recevra pas la Lettre' : 'déjà connu, présent dans la liste';
            }
            journal(masquer($email) . " : $note");
        } elseif ($code === 400) {
            @mkdir("$dossier/rejets", 0700);
            rename($fichier, "$dossier/rejets/" . basename($fichier));
            $refus[] = $email;
            journal(masquer($email) . ' : refusé par Brevo. ' . ($r['message'] ?? ''));
        } else {
            break; /* clé refusée, limite atteinte ou panne : on garde tout pour le prochain passage */
        }
    }
}
$reste = en_attente($dossier);
if ($reste) {
    journal(count($reste) . " adresse(s) gardée(s) en attente (réponse de Brevo : $code). " . ($r['message'] ?? ''));
    if (time() - min(array_map('filemtime', $reste)) > 86400)
        alerter($config, count($reste) . " abonné(s) du site attendent depuis plus de 24 heures d'entrer dans Brevo (réponse de Brevo : $code). Vérifier la clé dans Brevo > Settings > SMTP & API.");
}
if ($refus) alerter($config, 'Brevo a refusé : ' . implode(', ', $refus) . '. Adresse sans doute mal saisie.');
