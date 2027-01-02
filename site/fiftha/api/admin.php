<?php
// Espace organisateur : liste des inscrits, statistiques par origine, export Excel (CSV).
// Première utilisation : créer sur le serveur le fichier fiftha-data/admin.txt (hors public_html)
// contenant un mot de passe d'au moins 12 caractères. Il est chiffré puis supprimé à la 1re connexion.
declare(strict_types=1);
require __DIR__ . '/commun.php';

header('Cache-Control: no-store');
header('X-Frame-Options: DENY');
header('X-Content-Type-Options: nosniff');
header('X-Robots-Tag: noindex, nofollow');
header('Referrer-Policy: same-origin');
header("Content-Security-Policy: default-src 'none'; style-src 'self'; font-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'");

$https = !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off';
session_name('fiftha_admin');
session_set_cookie_params(['httponly' => true, 'secure' => $https, 'samesite' => 'Strict', 'path' => dirname($_SERVER['SCRIPT_NAME'])]);
ini_set('session.use_strict_mode', '1');
session_start();

$e = fn($s) => htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
$dossier = dossier_donnees();
$hash = "$dossier/admin.hash";
$clair = "$dossier/admin.txt";
$erreur = '';

if (isset($_SESSION['vu']) && time() - $_SESSION['vu'] > 1800) $_SESSION = [];

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['mdp']) && is_string($_POST['mdp'])) {
    if (!meme_origine() || !limite('admin', 8)) {
        $erreur = 'Trop de tentatives. Réessayez dans une heure.';
    } else {
        if (is_file($clair)) {
            $nouveau = trim((string)file_get_contents($clair));
            if (strlen($nouveau) >= 12) {
                file_put_contents($hash, password_hash($nouveau, PASSWORD_DEFAULT), LOCK_EX);
                unlink($clair);
            }
        }
        if (is_file($hash) && password_verify($_POST['mdp'], trim((string)file_get_contents($hash)))) {
            session_regenerate_id(true);
            $_SESSION = ['ok' => true, 'vu' => time(), 'jeton' => bin2hex(random_bytes(16))];
            header('Location: admin.php', true, 303);
            exit;
        }
        $erreur = 'Mot de passe incorrect.';
    }
}

$connecte = !empty($_SESSION['ok']);
$jeton = $_SESSION['jeton'] ?? '';
$action = ($_SERVER['REQUEST_METHOD'] === 'POST' && $connecte && hash_equals($jeton, (string)($_POST['jeton'] ?? '')))
    ? ($_POST['action'] ?? '') : '';
if ($action === 'sortir') {
    $_SESSION = [];
    session_destroy();
    header('Location: admin.php', true, 303);
    exit;
}

$fiches = [];
if ($connecte) {
    $_SESSION['vu'] = time();
    foreach (@file("$dossier/inscriptions.jsonl", FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) ?: [] as $l) {
        if ($f = json_decode($l, true)) $fiches[] = $f;
    }
}
$colonnes = ['reference', 'date', 'profil', 'nom', 'email', 'telephone', 'organisation', 'fonction', 'pays', 'ville',
    'jours', 'niveau', 'media', 'sujet', 'candidats', 'passeport', 'message', 'image', 'source', 'langue'];

if ($action === 'csv') {
    header('Content-Type: text/csv; charset=utf-8');
    header('Content-Disposition: attachment; filename="fiftha-2027-inscriptions.csv"');
    $out = fopen('php://output', 'w');
    fwrite($out, "\xEF\xBB\xBF");
    fputcsv($out, $colonnes, ';', '"', '');
    foreach ($fiches as $f) {
        // Neutralise les formules qu'un visiteur aurait saisies (protection d'Excel).
        fputcsv($out, array_map(fn($c) => preg_match('/^\s*[=+\-@]/', (string)($f[$c] ?? '')) ? "'" . $f[$c] : ($f[$c] ?? ''), $colonnes), ';', '"', '');
    }
    exit;
}
?><!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Espace organisateur FIFTHA</title><link rel="stylesheet" href="../assets/style.css"></head><body>
<section class="tete"><div class="conteneur"><h1>Espace organisateur</h1><p>FIFTHA 2027</p></div></section>
<section class="bloc"><div class="conteneur">
<?php if (!$connecte): ?>
  <form class="formulaire ligne" method="post"><label><span>Mot de passe</span><input type="password" name="mdp" required autocomplete="current-password"></label>
  <button class="bouton" type="submit">Entrer</button><p class="retour ko"><?= $e($erreur) ?></p></form>
<?php else:
  $compte = fn(string $c) => array_count_values(array_map(fn($f) => (string)(($f[$c] ?? '') ?: 'direct'), $fiches)); ?>
  <form method="post"><input type="hidden" name="jeton" value="<?= $e($jeton) ?>">
    <button class="bouton" name="action" value="csv">Télécharger pour Excel</button>
    <button class="bouton clair" name="action" value="sortir">Se déconnecter</button></form>
  <h2><?= count($fiches) ?> demande(s)</h2>
  <?php foreach (['profil' => 'Par profil', 'pays' => 'Par pays', 'source' => 'Par origine'] as $c => $titre): ?>
    <h3><?= $titre ?></h3><p><?php foreach ($compte($c) as $k => $n) echo $e($k) . ' : <b>' . $n . '</b> &nbsp; '; ?></p>
  <?php endforeach; ?>
  <?php foreach (array_reverse($fiches) as $f): ?>
    <details><summary><?= $e($f['reference'] . ' · ' . $f['profil'] . ' · ' . $f['nom']) ?></summary>
      <?php foreach ($colonnes as $c) if (($f[$c] ?? '') !== '') echo '<div><b>' . $e(ucfirst($c)) . ' :</b> ' . $e($f[$c]) . '</div>'; ?></details>
  <?php endforeach; ?>
<?php endif; ?>
</div></section></body></html>
