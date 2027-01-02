<?php
// Fiches publiques des partenaires confirmés, saisies par l'organisateur.
declare(strict_types=1);
require __DIR__ . '/../api/commun.php';
$id = is_string($_GET['logo'] ?? null) ? $_GET['logo'] : '';
if (preg_match('/^[a-f0-9]{12}$/', $id) && isset(lire('partenaires')[$id]) && is_file(dossier_donnees() . "/logos/$id.png")) {
    header('Content-Type: image/png');
    header('X-Content-Type-Options: nosniff');
    readfile(dossier_donnees() . "/logos/$id.png");
    exit;
}
entetes_prives("default-src 'none'; style-src 'self'; img-src 'self'; font-src 'self'");
$en = ($_GET['lang'] ?? '') === 'en';
$t = fn(string $fr, string $an) => $en ? $an : $fr;
$accueil = '../' . ($en ? 'en/' : '');
$liste = lire('partenaires');
?><!DOCTYPE html>
<html lang="<?= $en ? 'en' : 'fr' ?>"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title><?= $t('Nos partenaires', 'Our partners') ?> | FIFTHA 2027</title><link rel="stylesheet" href="../assets/style.css"></head><body>
<section class="tete"><div class="conteneur"><h1><?= $t('Nos partenaires', 'Our partners') ?></h1><p><a class="bouton clair petitb" href="<?= $accueil ?>partenaires/">← <?= $t('Devenir partenaire', 'Become a partner') ?></a></p></div></section>
<section class="bloc"><div class="conteneur"><div class="grille trois">
<?php foreach ($liste as $k => $p): ?>
  <article class="carte"><?php if ($p['logo']): ?><img class="logo-part" src="?logo=<?= echappe($k) ?>" alt="<?= echappe($p['nom']) ?>"><?php endif; ?>
    <p class="sur"><?= echappe($p['niveau']) ?></p><h3><?= echappe($p['nom']) ?></h3><p><?= echappe($p['description']) ?></p>
    <?php if ($p['site']): ?><a class="bouton petitb" href="<?= echappe($p['site']) ?>" target="_blank" rel="noopener noreferrer"><?= $t('Visiter le site', 'Visit website') ?></a> <?php endif; ?>
    <?php if ($p['video']): ?><a class="bouton clair petitb" href="<?= echappe($p['video']) ?>" target="_blank" rel="noopener noreferrer"><?= $t('Voir la vidéo', 'Watch video') ?></a><?php endif; ?></article>
<?php endforeach; ?></div>
<?php if (!$liste): ?><p><?= $t('Les fiches des partenaires seront publiées au fil des confirmations.', 'Partner profiles will be published as they are confirmed.') ?></p><?php endif; ?>
</div></section></body></html>
