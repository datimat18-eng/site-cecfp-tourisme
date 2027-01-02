<?php
// Salle des documents : lecture à l'écran, page par page, sans fichier à télécharger.
declare(strict_types=1);
require __DIR__ . '/../api/commun.php';

entetes_prives("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; form-action 'self'");
ouvrir_session('fiftha_lecteur');
$en = ($_GET['lang'] ?? '') === 'en';
$t = fn(string $fr, string $an) => $en ? $an : $fr;
$q = $en ? '&lang=en' : '';
$erreur = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['code']) && is_string($_POST['code'])) {
    if (!meme_origine() || !limite('code', 10)) {
        $erreur = $t('Trop de tentatives. Réessayez dans une heure.', 'Too many attempts. Try again in an hour.');
    } else {
        $h = empreinte_code($_POST['code']);
        $c = codes()[$h] ?? null;
        if ($c && $c['expire'] >= gmdate('Y-m-d')) {
            session_regenerate_id(true);
            $_SESSION = ['code' => $h, 'vu' => time()];
            header('Location: ./' . ($en ? '?lang=en' : ''), true, 303);
            exit;
        }
        $erreur = $t('Code inconnu ou expiré.', 'Unknown or expired code.');
    }
}
$moi = lecteur();
$docs = array_filter(documents(), fn($m) => $m['acces'] === 'public' || $moi);
$id = is_string($_GET['d'] ?? null) ? $_GET['d'] : '';
$doc = $docs[$id] ?? null;
if ($doc) {
    file_put_contents(dossier_donnees() . '/consultations.log',
        gmdate('Y-m-d H:i') . ' UTC · ' . ($moi['nom'] ?? 'visiteur') . ' · ' . $doc['titre'] . "\n", FILE_APPEND | LOCK_EX);
}
$accueil = '../' . ($en ? 'en/' : '');
?><!DOCTYPE html>
<html lang="<?= $en ? 'en' : 'fr' ?>"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex"><title><?= $t('Documents', 'Documents') ?> | FIFTHA 2027</title>
<link rel="stylesheet" href="../assets/style.css"><script src="../assets/lecteur.js" defer></script></head><body>
<section class="tete"><div class="conteneur"><h1><?= $doc ? echappe($doc['titre']) : $t('Documents officiels', 'Official documents') ?></h1>
<p><a class="bouton clair petitb" href="<?= $doc ? './' . ($en ? '?lang=en' : '') : $accueil ?>">← <?= $doc ? $t('Tous les documents', 'All documents') : $t('Accueil', 'Home') ?></a></p></div></section>
<section class="bloc"><div class="conteneur">
<?php if ($doc): ?>
  <p class="note"><?= $t('Consultation à l’écran uniquement. Chaque page porte le nom du lecteur et chaque consultation est enregistrée.', 'Read on screen only. Every page is marked with the reader’s name and every visit is logged.') ?></p>
  <div class="lecteur"><?php for ($p = 1; $p <= $doc['pages']; $p++): ?>
    <div class="feuille"><img src="page.php?d=<?= echappe($id) ?>&amp;p=<?= $p ?>" alt="Page <?= $p ?>" loading="lazy" draggable="false"></div>
  <?php endfor; ?></div>
<?php else: ?>
  <ul class="fichiers"><?php foreach ($docs as $k => $m): ?>
    <li><span><b><?= echappe($m['titre']) ?></b><br><?= echappe($m['categorie']) ?> · <?= (int)$m['pages'] ?> p.</span><a class="bouton petitb" href="?d=<?= echappe($k . $q) ?>"><?= $t('Lire', 'Read') ?></a></li>
  <?php endforeach; ?></ul>
  <?php if (!$docs): ?><p><?= $t('Aucun document en accès libre pour le moment.', 'No public document at the moment.') ?></p><?php endif; ?>
  <?php if (!$moi): ?>
  <h2><?= $t('Accès réservé', 'Restricted access') ?></h2>
  <form class="formulaire ligne" method="post" action="<?= $en ? '?lang=en' : './' ?>"><label><span><?= $t('Votre code d’accès', 'Your access code') ?></span><input type="text" name="code" required autocomplete="off" maxlength="20"></label>
  <button class="bouton" type="submit"><?= $t('Ouvrir', 'Open') ?></button><p class="retour ko"><?= echappe($erreur) ?></p></form>
  <p class="note"><?= $t('Demandez votre code au Commissariat Général : info.fiftha@gmail.com', 'Request your code from the organisers: info.fiftha@gmail.com') ?></p>
  <?php endif; ?>
<?php endif; ?>
</div></section></body></html>
