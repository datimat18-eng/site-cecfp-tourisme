<?php
// Newsletters et notifications : réservé à l'organisateur. Envoi par lots pour ménager l'hébergement.
declare(strict_types=1);
require __DIR__ . '/commun.php';
$jeton = exiger_admin();
const LOT = 40;
const EXPEDITEUR = 'no-reply@cecfp-tourisme.com';
const REPONSE = 'info.fiftha@gmail.com';
$publics = ['lettre' => 'Abonnés à la newsletter', 'accredites' => 'Participants accrédités'];

function destinataires(string $public): array {
    $etat = lire('accreditations');
    $refus = lire('desabonnes');
    $l = [];
    foreach (inscriptions() as $f) {
        $ok = $public === 'lettre' ? $f['profil'] === 'lettre' : in_array($etat[$f['reference']] ?? '', ['valide', 'present'], true);
        $m = mb_strtolower($f['email'] ?? '');
        if ($ok && filter_var($m, FILTER_VALIDATE_EMAIL) && !($public === 'lettre' && isset($refus[$m]))) $l[$m] = true;
    }
    return array_keys($l);
}

function envoyer(string $email, string $sujet, string $message, bool $lettre): bool {
    $entetes = 'From: FIFTHA <' . EXPEDITEUR . ">\r\nReply-To: " . REPONSE . "\r\nContent-Type: text/plain; charset=utf-8";
    if ($lettre) {
        $https = !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off';
        $lien = ($https ? 'https' : 'http') . '://' . $_SERVER['HTTP_HOST'] . dirname($_SERVER['SCRIPT_NAME']) . '/desabonnement.php?e=' . rawurlencode($email) . '&j=' . jeton_mail($email);
        $message .= "\n\n--\nSe désinscrire / Unsubscribe : $lien";
        $entetes .= "\r\nList-Unsubscribe: <$lien>";
    }
    return @mail($email, '=?UTF-8?B?' . base64_encode($sujet) . '?=', $message, $entetes);
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $a = texte('action', 12);
    if ($a === 'preparer') {
        $sujet = texte('sujet', 150);
        $brut = is_string($_POST['message'] ?? null) && mb_check_encoding($_POST['message'], 'UTF-8') ? $_POST['message'] : '';
        $message = mb_substr(trim(preg_replace('/[^\P{C}\n]/u', '', str_replace("\r\n", "\n", $brut))), 0, 5000);
        $public = texte('public', 12);
        if ($sujet !== '' && $message !== '' && isset($publics[$public])) {
            if (($_POST['espace'] ?? '') === 'oui' && $public === 'accredites')
                modifier('annonces', fn($d) => array_merge($d, [['date' => gmdate('c'), 'sujet' => $sujet, 'message' => $message]]));
            modifier('campagne', fn() => ['sujet' => $sujet, 'message' => $message, 'public' => $public, 'reste' => destinataires($public), 'envoyes' => 0, 'echecs' => 0]);
        }
    } elseif ($a === 'essai' && ($c = lire('campagne'))) {
        $_SESSION['info'] = envoyer(REPONSE, '[ESSAI] ' . $c['sujet'], $c['message'], false) ? 'Essai envoyé à ' . REPONSE . '.' : "L'essai n'a pas pu partir : vérifiez l'envoi d'e-mails du serveur.";
    } elseif ($a === 'envoyer' && limite('campagne', 10)) {
        $lot = [];
        // Le lot est retiré de la liste avant l'envoi : un double clic ne renvoie rien deux fois.
        modifier('campagne', function ($c) use (&$lot) {
            $lot = array_splice($c['reste'], 0, LOT);
            return $c;
        });
        $c = lire('campagne');
        $ok = 0;
        foreach ($lot as $m) $ok += envoyer($m, $c['sujet'], $c['message'], $c['public'] === 'lettre') ? 1 : 0;
        modifier('campagne', fn($d) => ['envoyes' => $d['envoyes'] + $ok, 'echecs' => $d['echecs'] + count($lot) - $ok] + $d);
    } elseif ($a === 'abandonner') {
        modifier('campagne', fn() => []);
    }
    header('Location: communication.php', true, 303);
    exit;
}
$c = lire('campagne');
$j = '<input type="hidden" name="jeton" value="' . echappe($jeton) . '">';
haut('Newsletters et notifications');
if (isset($_SESSION['info'])) { echo '<p class="retour ok">' . echappe($_SESSION['info']) . '</p>'; unset($_SESSION['info']); }
?><p><?php foreach ($publics as $k => $n) echo echappe($n) . ' : <b>' . count(destinataires($k)) . '</b><br>'; ?></p>
<?php if ($c): ?>
<div class="carte"><h3><?= echappe($c['sujet']) ?></h3><p><?= nl2br(echappe($c['message'])) ?></p>
<p><?= echappe($publics[$c['public']]) ?> · envoyés : <?= (int)$c['envoyes'] ?> · échecs : <?= (int)$c['echecs'] ?> · restants : <?= count($c['reste']) ?></p>
<form method="post"><?= $j ?><button class="bouton clair petitb" name="action" value="essai">M'envoyer un essai</button>
<?php if ($c['reste']): ?><button class="bouton petitb" name="action" value="envoyer">Envoyer les <?= min(LOT, count($c['reste'])) ?> suivants</button><?php endif; ?>
<button class="bouton clair petitb" name="action" value="abandonner">Effacer</button></form></div>
<?php endif; ?>
<h2>Nouveau message</h2>
<form class="formulaire" method="post"><?= $j ?>
<label class="large"><span>Destinataires</span><select name="public"><?php foreach ($publics as $k => $n) echo "<option value=\"$k\">" . echappe($n) . '</option>'; ?></select></label>
<label class="large"><span>Objet</span><input type="text" name="sujet" required maxlength="150"></label>
<label class="large"><span>Message (texte simple)</span><textarea name="message" required maxlength="5000" rows="8"></textarea></label>
<label class="case large"><input type="checkbox" name="espace" value="oui" checked><span>Participants accrédités : afficher aussi dans « Mon espace ».</span></label>
<div class="large"><button class="bouton" name="action" value="preparer">Préparer (rien ne part encore)</button></div></form>
<?php bas();
