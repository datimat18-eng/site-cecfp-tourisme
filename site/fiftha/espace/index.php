<?php
// Espace personnel des accrédités : badge, annuaire professionnel, rendez-vous B2B et messages.
declare(strict_types=1);
require __DIR__ . '/../api/commun.php';
entetes_prives("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; form-action 'self'");
ouvrir_session('fiftha_espace');
$en = ($_GET['lang'] ?? '') === 'en';
$t = fn(string $fr, string $an) => $en ? $an : $fr;
$ici = $en ? '?lang=en' : './';
const HEURES = ['09:00', '10:00', '11:00', '12:00', '14:00', '15:00', '16:00', '17:00'];
const TABLES = 20;
$creneaux = [];
foreach ([27, 28, 29] as $jour) foreach (HEURES as $h) $creneaux[] = "$jour/05 $h";
$erreur = '';
$aller = function () use ($ici) {
    header("Location: $ici", true, 303);
    exit;
};
$fiches = [];
foreach (inscriptions() as $f) $fiches[$f['reference']] = $f;
$etat = lire('accreditations');
$accredite = fn(string $r) => isset($fiches[$r]) && in_array($etat[$r] ?? '', ['valide', 'present'], true);

if ($_SERVER['REQUEST_METHOD'] === 'POST' && !meme_origine()) {
    http_response_code(403);
    exit;
}
if (isset($_POST['code']) && is_string($_POST['code'])) {
    $r = lire('acces')[empreinte_code($_POST['code'])] ?? '';
    if (!limite('espace', 30)) {
        $erreur = $t('Trop de tentatives. Réessayez plus tard.', 'Too many attempts. Try later.');
    } elseif ($r !== '' && $accredite($r)) {
        session_regenerate_id(true);
        $_SESSION = ['moi' => $r, 'code' => empreinte_code($_POST['code']), 'vu' => time(), 'jeton' => bin2hex(random_bytes(16))];
        $aller();
    } else {
        $erreur = $t('Code inconnu.', 'Unknown code.');
    }
}
$moi = $_SESSION['moi'] ?? '';
// Un code remplacé ou une accréditation retirée ferme l'accès aussitôt.
if ($moi !== '' && (!$accredite($moi) || (lire('acces')[$_SESSION['code']] ?? '') !== $moi)) $moi = '';
$annuaire = array_filter(lire('annuaire'), fn($k) => $accredite($k), ARRAY_FILTER_USE_KEY);
$occupe = fn(array $rdv, string $r, string $c) => (bool)array_filter($rdv, fn($x) => $x['statut'] === 'accepte' && $x['creneau'] === $c && ($x['de'] === $r || $x['a'] === $r));

if ($moi !== '' && $_SERVER['REQUEST_METHOD'] === 'POST' && hash_equals($_SESSION['jeton'], (string)($_POST['jeton'] ?? ''))) {
    $a = texte('action', 20);
    if ($a === 'sortir') {
        $_SESSION = [];
        session_destroy();
    } elseif ($a === 'profil') {
        modifier('annuaire', function ($d) use ($moi) {
            if (($_POST['visible'] ?? '') === 'oui') $d[$moi] = ['secteur' => texte('secteur', 80), 'offre' => texte('offre', 300), 'recherche' => texte('recherche', 300), 'id' => $d[$moi]['id'] ?? bin2hex(random_bytes(6))];
            else unset($d[$moi]);
            return $d;
        });
    } elseif ($a === 'demande' && isset($annuaire[$moi]) && limite('rdv', 100)) {
        $vers = '';
        foreach ($annuaire as $r => $p) if ($p['id'] === texte('vers', 12) && $r !== $moi) $vers = $r;
        $c = texte('creneau', 12);
        if ($vers !== '' && in_array($c, $creneaux, true)) {
            modifier('rendezvous', function ($d) use ($moi, $vers, $c) {
                foreach ($d as $x) if ($x['de'] === $moi && $x['a'] === $vers && $x['statut'] === 'attente') return $d;
                $d[bin2hex(random_bytes(6))] = ['de' => $moi, 'a' => $vers, 'creneau' => $c, 'statut' => 'attente', 'table' => 0,
                    'messages' => texte('message', 500) !== '' ? [['de' => $moi, 'texte' => texte('message', 500)]] : []];
                return $d;
            });
        }
    } elseif (in_array($a, ['accepter', 'refuser', 'message'], true)) {
        $id = texte('id', 12);
        modifier('rendezvous', function ($d) use ($id, $a, $moi, $occupe) {
            $x = $d[$id] ?? null;
            if (!$x || ($x['de'] !== $moi && $x['a'] !== $moi)) return $d;
            if ($a === 'message' && texte('message', 500) !== '' && count($x['messages']) < 50) $d[$id]['messages'][] = ['de' => $moi, 'texte' => texte('message', 500)];
            if ($a === 'refuser') { $d[$id]['statut'] = 'refuse'; $d[$id]['table'] = 0; }
            if ($a === 'accepter' && $x['a'] === $moi && $x['statut'] === 'attente' && !$occupe($d, $x['de'], $x['creneau']) && !$occupe($d, $x['a'], $x['creneau'])) {
                $prises = array_column(array_filter($d, fn($y) => $y['statut'] === 'accepte' && $y['creneau'] === $x['creneau']), 'table');
                $libres = array_diff(range(1, TABLES), $prises);
                if ($libres) { $d[$id]['statut'] = 'accepte'; $d[$id]['table'] = min($libres); }
            }
            return $d;
        });
    }
    $aller();
}
// Agenda personnel à ajouter au calendrier du téléphone.
if ($moi !== '' && isset($_GET['agenda'])) {
    $ics = fn($s) => str_replace(['\\', ';', ',', "\r", "\n"], ['\\\\', '\\;', '\\,', '', '\\n'], (string)$s);
    $l = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//FIFTHA//2027//FR'];
    $ev = function (string $uid, string $debut, string $fin, string $titre, string $lieu) use (&$l, $ics) {
        array_push($l, 'BEGIN:VEVENT', "UID:$uid@cecfp-tourisme.com", 'DTSTAMP:' . gmdate('Ymd\THis\Z'), "DTSTART:$debut", "DTEND:$fin", 'SUMMARY:' . $ics($titre), 'LOCATION:' . $ics($lieu), 'END:VEVENT');
    };
    foreach (array_filter(explode(' ', $fiches[$moi]['jours'] ?? '')) as $jour)
        $ev("jour$jour-$moi", "202705{$jour}T090000Z", "202705{$jour}T180000Z", 'FIFTHA 2027', 'Hôtel Président, Yamoussoukro');
    foreach (lire('rendezvous') as $id => $x) {
        if ($x['statut'] !== 'accepte' || ($x['de'] !== $moi && $x['a'] !== $moi)) continue;
        [$date, $h] = explode(' ', $x['creneau']);
        $d = '202705' . substr($date, 0, 2) . 'T' . str_replace(':', '', $h);
        $autre = $fiches[$x['de'] === $moi ? $x['a'] : $x['de']]['nom'] ?? '';
        $ev("rdv-$id", $d . '00Z', substr($d, 0, 11) . '4500Z', "B2B : $autre", 'Table ' . (int)$x['table'] . ', Business Center FIFTHA');
    }
    $l[] = 'END:VCALENDAR';
    header('Content-Type: text/calendar; charset=utf-8');
    header('Content-Disposition: attachment; filename="mon-agenda-fiftha.ics"');
    echo implode("\r\n", $l) . "\r\n";
    exit;
}
$piece = $moi !== '' && is_string($_GET['piece'] ?? null) ? $_GET['piece'] : '';
if ($piece === 'certificat' && ($etat[$moi] ?? '') !== 'present') $piece = '';
$j = '<input type="hidden" name="jeton" value="' . echappe($_SESSION['jeton'] ?? '') . '">';
$qui = fn(string $r) => echappe(($fiches[$r]['nom'] ?? '?') . (empty($fiches[$r]['organisation']) ? '' : ' · ' . $fiches[$r]['organisation']));
?><!DOCTYPE html>
<html lang="<?= $en ? 'en' : 'fr' ?>" translate="no"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title><?= $t('Mon espace', 'My space') ?> | FIFTHA 2027</title><link rel="stylesheet" href="../assets/style.css"></head><body>
<section class="tete"><div class="conteneur"><h1><?= $t('Mon espace et rendez-vous B2B', 'My space and B2B meetings') ?></h1><p><a class="bouton clair petitb" href="../<?= $en ? 'en/' : '' ?>">← <?= $t('Accueil', 'Home') ?></a></p></div></section>
<section class="bloc"><div class="conteneur">
<?php if ($moi === ''): ?>
  <form class="formulaire ligne" method="post" action="<?= $ici ?>"><label><span><?= $t('Votre code personnel', 'Your personal code') ?></span><input type="text" name="code" required maxlength="20" autocomplete="off"></label><button class="bouton"><?= $t('Entrer', 'Enter') ?></button><p class="retour ko"><?= echappe($erreur) ?></p></form>
  <p class="note"><?= $t('Le code vous est remis après validation de votre inscription.', 'You receive the code once your registration is approved.') ?></p>
<?php elseif ($piece === 'billet' || $piece === 'certificat'): $f = $fiches[$moi]; ?>
  <div class="piece <?= $piece === 'billet' ? 'badge' : 'certificat' ?>">
    <img src="../assets/img/logo.png" alt="FIFTHA" width="150" height="158">
    <?php if ($piece === 'billet'): ?>
      <p class="sur"><?= echappe(($f['pass'] ?? '') !== '' ? 'Pass ' . $f['pass'] : $f['profil']) ?></p><h2><?= echappe($f['nom']) ?></h2><p><?= echappe($f['organisation'] ?? '') ?><br><?= echappe($f['pays'] ?? '') ?></p>
      <div data-qr="<?= echappe($moi) ?>"></div><p><?= echappe($moi) ?> · 27 – 29/05/2027 · Yamoussoukro</p>
    <?php else: ?>
      <p class="sur"><?= $t('Certificat de participation', 'Certificate of attendance') ?></p><h2><?= echappe($f['nom']) ?></h2>
      <p><?= $t('a participé au FIFTHA 2027, Forum International de la Formation Touristique et Hôtelière en Afrique, tenu du 27 au 29 mai 2027 à Yamoussoukro (Côte d’Ivoire).', 'attended FIFTHA 2027, the International Forum on Tourism and Hospitality Training in Africa, held from 27 to 29 May 2027 in Yamoussoukro (Côte d’Ivoire).') ?></p>
      <p class="signature"><?= $t('Le Commissaire Général', 'The General Commissioner') ?><br><small><?= $t('(signature et cachet manuscrits)', '(handwritten signature and stamp)') ?></small></p><p><small>N° <?= echappe($moi) ?></small></p>
    <?php endif; ?>
  </div>
  <p class="note"><a href="<?= $ici ?>">← <?= $t('Mon espace', 'My space') ?></a> · <?= $t('Pour imprimer ou enregistrer en PDF : menu « Imprimer » du navigateur.', 'To print or save as PDF: use your browser’s Print menu.') ?></p>
<?php else: $p = $annuaire[$moi] ?? null; $rdv = lire('rendezvous'); ?>
  <h2><?= $qui($moi) ?></h2><p><?= $t('Accréditation validée', 'Accreditation approved') ?> · <?= echappe($moi) ?></p>
  <form method="post" action="<?= $ici ?>"><?= $j ?><button class="bouton clair petitb" name="action" value="sortir"><?= $t('Se déconnecter', 'Log out') ?></button></form>
  <?php $annonces = array_reverse(lire('annonces')); if ($annonces): ?>
  <h2><?= $t('Annonces du forum', 'Forum announcements') ?></h2>
  <?php foreach (array_slice($annonces, 0, 5) as $n) echo '<div class="carte"><h3>' . echappe($n['sujet']) . '</h3><p>' . nl2br(echappe($n['message'])) . '</p></div>'; endif; ?>
  <h2><?= $t('Mon billet et mes documents', 'My ticket and documents') ?></h2>
  <p><a class="bouton petitb" href="?<?= $en ? 'lang=en&amp;' : '' ?>piece=billet"><?= $t('Mon billet (QR code)', 'My ticket (QR code)') ?></a>
  <a class="bouton clair petitb" href="?agenda=1"><?= $t('Mon agenda (calendrier)', 'My agenda (calendar)') ?></a>
  <?php if (($etat[$moi] ?? '') === 'present'): ?><a class="bouton clair petitb" href="?<?= $en ? 'lang=en&amp;' : '' ?>piece=certificat"><?= $t('Mon certificat', 'My certificate') ?></a>
  <?php else: ?><br><small><?= $t('Le certificat apparaît ici après enregistrement de votre présence.', 'Your certificate appears here once your attendance is recorded.') ?></small><?php endif; ?></p>
  <h2><?= $t('Mon profil professionnel', 'My business profile') ?></h2>
  <form class="formulaire" method="post" action="<?= $ici ?>"><?= $j ?>
    <label class="large"><span><?= $t('Secteur', 'Sector') ?></span><input type="text" name="secteur" maxlength="80" value="<?= echappe($p['secteur'] ?? '') ?>"></label>
    <label><span><?= $t('Ce que je propose', 'What I offer') ?></span><textarea name="offre" maxlength="300" rows="3"><?= echappe($p['offre'] ?? '') ?></textarea></label>
    <label><span><?= $t('Ce que je recherche', 'What I am looking for') ?></span><textarea name="recherche" maxlength="300" rows="3"><?= echappe($p['recherche'] ?? '') ?></textarea></label>
    <label class="case large"><input type="checkbox" name="visible" value="oui"<?= $p ? ' checked' : '' ?>><span><?= $t('Je souhaite figurer dans l’annuaire des accrédités (nom, organisation, pays et ce profil).', 'List me in the accredited directory (name, organisation, country and this profile).') ?></span></label>
    <div class="large"><button class="bouton" name="action" value="profil"><?= $t('Enregistrer', 'Save') ?></button></div></form>
  <h2><?= $t('Mes rendez-vous et messages', 'My meetings and messages') ?></h2>
  <?php foreach ($rdv as $id => $x): if ($x['de'] !== $moi && $x['a'] !== $moi) continue; ?>
    <div class="carte"><h3><?= $qui($x['de'] === $moi ? $x['a'] : $x['de']) ?></h3>
      <p><b><?= echappe($x['creneau']) ?></b> · <?= ['attente' => $t('En attente', 'Pending'), 'accepte' => $t('Confirmé, table ', 'Confirmed, table ') . (int)$x['table'], 'refuse' => $t('Décliné', 'Declined')][$x['statut']] ?></p>
      <?php foreach ($x['messages'] as $m) echo '<p><small>' . ($m['de'] === $moi ? $t('Moi', 'Me') : $qui($m['de'])) . ' :</small> ' . echappe($m['texte']) . '</p>'; ?>
      <form class="formulaire ligne" method="post" action="<?= $ici ?>"><?= $j ?><input type="hidden" name="id" value="<?= echappe($id) ?>"><label><span><?= $t('Message', 'Message') ?></span><input type="text" name="message" maxlength="500"></label>
        <button class="bouton clair petitb" name="action" value="message"><?= $t('Envoyer', 'Send') ?></button>
        <?php if ($x['a'] === $moi && $x['statut'] === 'attente'): ?><button class="bouton petitb" name="action" value="accepter"><?= $t('Accepter', 'Accept') ?></button><?php endif; ?>
        <?php if ($x['statut'] !== 'refuse'): ?><button class="bouton clair petitb" name="action" value="refuser"><?= $t('Annuler', 'Cancel') ?></button><?php endif; ?></form></div>
  <?php endforeach; ?>
  <h2><?= $t('Annuaire professionnel', 'Business directory') ?></h2>
  <?php if (!$p): ?><p><?= $t('Publiez votre profil ci-dessus pour consulter l’annuaire et demander des rendez-vous.', 'Publish your profile above to browse the directory and request meetings.') ?></p>
  <?php else: $q = mb_strtolower(is_string($_GET['q'] ?? null) ? trim($_GET['q']) : ''); ?>
    <form class="formulaire ligne" method="get"><?php if ($en) echo '<input type="hidden" name="lang" value="en">'; ?><label><span><?= $t('Rechercher un partenaire', 'Search for a partner') ?></span><input type="search" name="q" value="<?= echappe($q) ?>"></label><button class="bouton clair petitb"><?= $t('Chercher', 'Search') ?></button></form>
    <div class="grille trois"><?php foreach ($annuaire as $r => $x): if ($r === $moi) continue;
      if ($q !== '' && !str_contains(mb_strtolower(($fiches[$r]['nom'] ?? '') . ' ' . ($fiches[$r]['organisation'] ?? '') . ' ' . ($fiches[$r]['pays'] ?? '') . ' ' . implode(' ', $x)), $q)) continue; ?>
      <article class="carte"><h3><?= $qui($r) ?></h3><p class="sur"><?= echappe($x['secteur'] . ' · ' . ($fiches[$r]['pays'] ?? '')) ?></p><p><b><?= $t('Propose', 'Offers') ?> :</b> <?= echappe($x['offre']) ?></p><p><b><?= $t('Recherche', 'Seeks') ?> :</b> <?= echappe($x['recherche']) ?></p>
        <form class="pile" method="post" action="<?= $ici ?>"><?= $j ?><input type="hidden" name="vers" value="<?= echappe($x['id']) ?>">
          <select name="creneau" aria-label="<?= $t('Créneau', 'Time slot') ?>"><?php foreach ($creneaux as $c) echo "<option>$c</option>"; ?></select>
          <input type="text" name="message" maxlength="500" placeholder="<?= $t('Votre message', 'Your message') ?>">
          <button class="bouton petitb" name="action" value="demande"><?= $t('Demander un rendez-vous', 'Request a meeting') ?></button></form></article>
    <?php endforeach; ?></div>
  <?php endif; ?>
<?php endif; ?>
</div></section><?php if ($piece === 'billet'): ?><script src="../assets/vendor/qrcode.js"></script><script src="../assets/outils.js"></script><?php endif; ?></body></html>
