<?php
// Pendant le forum : voter et poser une question. Les questions sont relues avant affichage.
declare(strict_types=1);
require __DIR__ . '/../api/commun.php';
entetes_prives("default-src 'none'; style-src 'self'; font-src 'self'; form-action 'self'");
ouvrir_session('fiftha_direct');
$en = ($_GET['lang'] ?? '') === 'en';
$t = fn(string $fr, string $an) => $en ? $an : $fr;
$ici = $en ? '?lang=en' : './';
$s = lire('sondage');
$message = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST' && meme_origine()) {
    if (isset($_POST['vote']) && $s && $s['ouvert'] && ($_SESSION['vote'] ?? '') !== $s['id']) {
        $v = (int)$_POST['vote'];
        // Plafond large : dans la salle, tout le monde partage souvent la même adresse Wi-Fi.
        if (isset($s['choix'][$v]) && limite('vote', 1000)) {
            modifier('sondage', function ($d) use ($v, $s) { if ($d['id'] === $s['id']) $d['voix'][$v]++; return $d; });
            $_SESSION = ['vote' => $s['id'], 'vu' => time()];
        }
        header("Location: $ici", true, 303);
        exit;
    }
    if (texte('question', 300) !== '' && ($_POST['website'] ?? '') === '') {
        if (limite('question', 200) && count(lire('questions')) < 2000) {
            modifier('questions', fn($d) => $d + ['q' . bin2hex(random_bytes(5)) => ['texte' => texte('question', 300), 'auteur' => texte('auteur', 60), 'publiee' => false]]);
            $message = $t('Merci. Votre question sera affichée après relecture.', 'Thank you. Your question will appear after review.');
        }
    }
}
$s = lire('sondage');
$vu = $s && (($_SESSION['vote'] ?? '') === $s['id'] || !$s['ouvert']);
?><!DOCTYPE html>
<html lang="<?= $en ? 'en' : 'fr' ?>"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title><?= $t('En direct', 'Live') ?> | FIFTHA 2027</title><link rel="stylesheet" href="../assets/style.css"></head><body>
<section class="tete"><div class="conteneur"><h1><?= $t('En direct du forum', 'Live from the forum') ?></h1><p><a class="bouton clair petitb" href="../<?= $en ? 'en/' : '' ?>">← <?= $t('Accueil', 'Home') ?></a></p></div></section>
<section class="bloc etroit"><div class="conteneur">
<?php if ($s): ?><h2><?= echappe($s['question']) ?></h2>
  <?php if ($vu): $total = max(1, array_sum($s['voix'])); foreach ($s['choix'] as $i => $c): ?>
    <p><?= echappe($c) ?> : <b><?= (int)round(100 * $s['voix'][$i] / $total) ?> %</b><br><progress max="<?= $total ?>" value="<?= (int)$s['voix'][$i] ?>"></progress></p>
  <?php endforeach; else: ?><form class="pile" method="post" action="<?= $ici ?>"><?php foreach ($s['choix'] as $i => $c): ?><button class="bouton clair" name="vote" value="<?= $i ?>"><?= echappe($c) ?></button><?php endforeach; ?></form><?php endif; ?>
<?php else: ?><p><?= $t('Aucun sondage en cours. Revenez pendant le forum.', 'No poll at the moment. Come back during the forum.') ?></p><?php endif; ?>
<h2><?= $t('Posez votre question', 'Ask a question') ?></h2><p class="retour ok"><?= echappe($message) ?></p>
<form class="formulaire" method="post" action="<?= $ici ?>"><label class="large"><span><?= $t('Votre question', 'Your question') ?></span><textarea name="question" required maxlength="300" rows="3"></textarea></label>
<label class="large"><span><?= $t('Votre nom (facultatif)', 'Your name (optional)') ?></span><input type="text" name="auteur" maxlength="60"></label>
<p class="piege" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></p><div class="large"><button class="bouton"><?= $t('Envoyer', 'Send') ?></button></div></form>
<?php foreach (array_reverse(lire('questions')) as $q) if ($q['publiee']) echo '<div class="carte"><p>' . echappe($q['texte']) . '</p><small>' . echappe($q['auteur']) . '</small></div>'; ?>
</div></section></body></html>
