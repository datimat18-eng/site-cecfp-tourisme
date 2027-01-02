<?php
// Réception des formulaires FIFTHA.
declare(strict_types=1);
require __DIR__ . '/commun.php';

const DESTINATAIRE = 'info.fiftha@gmail.com';
const EXPEDITEUR = 'no-reply@cecfp-tourisme.com';
const PROFILS = ['participant', 'ecole', 'partenaire', 'exposant', 'intervenant', 'presse', 'invitation', 'contact', 'lettre', 'delegation', 'transfert', 'audience', 'satisfaction', 'adhesion'];
const CHAMPS = ['nom' => 100, 'email' => 150, 'telephone' => 40, 'organisation' => 150, 'fonction' => 100,
    'pays' => 60, 'ville' => 60, 'niveau' => 40, 'media' => 100, 'sujet' => 150, 'candidats' => 3,
    'passeport' => 100, 'sexe' => 10, 'connu' => 60, 'pass' => 20, 'categorie' => 80, 'stand' => 3, 'personnes' => 3, 'arrivee' => 16, 'vol' => 40, 'note' => 2, 'message' => 2000, 'source' => 40];

$json = str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json');
$en = ($_POST['lang'] ?? '') === 'en';

function repondre(int $code, array $corps): never {
    global $json, $en;
    http_response_code($code);
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    if ($json) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode($corps);
    } elseif ($code === 200) {
        header('Location: ../' . ($en ? 'en/' : '') . 'merci/', true, 303);
    } else {
        header('Content-Type: text/plain; charset=utf-8');
        echo $en ? 'Your request could not be recorded. Please go back and check the form.'
                 : "Votre demande n'a pas été enregistrée. Revenez en arrière et vérifiez le formulaire.";
    }
    exit;
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') repondre(405, ['ok' => false]);
if (!meme_origine()) repondre(403, ['ok' => false]);

$reference = 'FIF27-' . strtoupper(bin2hex(random_bytes(3)));

// Pièges à robots : champ caché rempli, ou envoi en moins de 2 secondes. On fait semblant d'accepter.
$t0 = (int)($_POST['t0'] ?? 0);
if (($_POST['website'] ?? '') !== '' || ($t0 > 0 && (microtime(true) * 1000 - $t0) < 2000 && (microtime(true) * 1000 - $t0) >= 0)) {
    repondre(200, ['ok' => true, 'reference' => $reference]);
}

$d = [];
foreach (CHAMPS as $champ => $max) {
    $v = $_POST[$champ] ?? '';
    if (!is_string($v) || !mb_check_encoding($v, 'UTF-8')) repondre(422, ['ok' => false]);
    $v = trim($v);
    $v = $champ === 'message'
        ? preg_replace('/[^\P{C}\n\t]/u', '', str_replace("\r\n", "\n", $v))
        : preg_replace('/[\p{C}]+/u', ' ', $v);
    $d[$champ] = mb_substr((string)$v, 0, $max);
}
$profil = $_POST['profil'] ?? '';
if (!in_array($profil, PROFILS, true)
    || ($_POST['consentement'] ?? '') !== 'oui'
    || $d['nom'] === ''
    || !filter_var($d['email'], FILTER_VALIDATE_EMAIL)
    || (!in_array($profil, ['lettre', 'satisfaction'], true) && ($d['telephone'] === '' || $d['pays'] === ''))) {
    repondre(422, ['ok' => false]);
}
if (!limite('inscription', 10)) repondre(429, ['ok' => false]);

$jours = array_values(array_intersect((array)($_POST['jours'] ?? []), ['27', '28', '29']));
$services = array_intersect((array)($_POST['services'] ?? []), ['mobilier', 'electricite', 'internet', 'decoration']);
$fiche = ['reference' => $reference, 'date' => gmdate('c'), 'profil' => $profil, 'langue' => $en ? 'en' : 'fr'] + $d
    + ['services' => implode(' ', $services), 'jours' => implode(' ', $jours), 'image' => ($_POST['image'] ?? '') === 'oui' ? 'oui' : 'non',
        'whatsapp' => ($_POST['whatsapp'] ?? '') === 'oui' ? 'oui' : 'non'];

$ligne = json_encode($fiche, JSON_UNESCAPED_UNICODE) . "\n";
if (file_put_contents(dossier_donnees() . '/inscriptions.jsonl', $ligne, FILE_APPEND | LOCK_EX) === false) {
    repondre(500, ['ok' => false]);
}

// E-mails : l'adresse saisie n'est utilisée qu'après validation, et jamais le texte libre dans l'accusé de réception.
$entetes = 'From: FIFTHA <' . EXPEDITEUR . ">\r\nContent-Type: text/plain; charset=utf-8\r\n";
$corps = '';
foreach ($fiche as $k => $v) {
    if ($v !== '') $corps .= ucfirst($k) . " : $v\n";
}
@mail(DESTINATAIRE, "=?UTF-8?B?" . base64_encode("FIFTHA 2027 – $profil – $reference") . "?=", $corps,
    $entetes . 'Reply-To: ' . $d['email'] . "\r\n");

$accuse = $en
    ? "Thank you. Your FIFTHA 2027 request has been recorded (reference $reference).\nThe organisers will contact you.\n\n27-29 May 2027, Yamoussoukro\ninfo.fiftha@gmail.com"
    : "Merci. Votre demande FIFTHA 2027 est enregistrée (référence $reference).\nLe Commissariat Général vous contactera.\n\n27-29 mai 2027, Yamoussoukro\ninfo.fiftha@gmail.com";
@mail($d['email'], "FIFTHA 2027 - $reference", $accuse, $entetes . 'Reply-To: ' . DESTINATAIRE . "\r\n");

repondre(200, ['ok' => true, 'reference' => $reference]);
