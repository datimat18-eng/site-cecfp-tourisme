<?php
// Organisateur : ajouter des documents, créer et retirer les codes d'accès, voir qui a consulté.
// Le PDF est transformé en images DANS VOTRE NAVIGATEUR : le fichier original n'est jamais envoyé au serveur.
declare(strict_types=1);
require __DIR__ . '/commun.php';

entetes_prives("default-src 'none'; script-src 'self'; worker-src 'self'; connect-src 'self'; style-src 'self'; img-src 'self' data: blob:; font-src 'self' data:; form-action 'self'");
ouvrir_session('fiftha_admin');
if (empty($_SESSION['ok'])) {
    header('Location: admin.php', true, 303);
    exit;
}
$jeton = $_SESSION['jeton'];
$message = '';
$json = function (int $code, array $c): never {
    http_response_code($code);
    header('Content-Type: application/json');
    echo json_encode($c);
    exit;
};

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (!meme_origine() || !hash_equals($jeton, (string)($_POST['jeton'] ?? ''))) $json(403, ['ok' => false]);
    $action = (string)($_POST['action'] ?? '');
    $id = (string)($_POST['id'] ?? '');
    $valide = (bool)preg_match('/^[a-f0-9]{12}$/', $id);
    $dir = dossier_docs() . "/$id";

    if ($action === 'nouveau') {
        $titre = mb_substr(trim((string)($_POST['titre'] ?? '')), 0, 150);
        if ($titre === '') $json(422, ['ok' => false]);
        $id = bin2hex(random_bytes(6));
        mkdir(dossier_docs() . "/$id", 0700, true);
        // Le document reste invisible (brouillon) tant que toutes ses pages ne sont pas arrivées.
        file_put_contents(dossier_docs() . "/$id/brouillon.json", json_encode(['titre' => $titre,
            'categorie' => mb_substr(trim((string)($_POST['categorie'] ?? '')), 0, 40),
            'acces' => ($_POST['acces'] ?? '') === 'public' ? 'public' : 'code', 'date' => gmdate('c')]));
        $json(200, ['ok' => true, 'id' => $id]);
    }
    if ($action === 'page' && $valide && is_file("$dir/brouillon.json")) {
        $n = (int)($_POST['n'] ?? 0);
        $f = $_FILES['image'] ?? null;
        if ($n < 1 || $n > 200 || !$f || $f['error'] !== UPLOAD_ERR_OK || $f['size'] > 5000000) $json(422, ['ok' => false]);
        $info = @getimagesize($f['tmp_name']);
        if (!$info || $info[2] !== IMAGETYPE_JPEG || $info[0] > 2200 || $info[1] > 3200) $json(422, ['ok' => false]);
        $im = @imagecreatefromjpeg($f['tmp_name']);
        if (!$im || !imagejpeg($im, sprintf('%s/p%03d.jpg', $dir, $n), 86)) $json(500, ['ok' => false]);
        $json(200, ['ok' => true]);
    }
    if ($action === 'terminer' && $valide && is_file("$dir/brouillon.json")) {
        $m = json_decode((string)file_get_contents("$dir/brouillon.json"), true);
        $m['pages'] = count(glob("$dir/p*.jpg"));
        if ($m['pages'] < 1) $json(422, ['ok' => false]);
        file_put_contents("$dir/meta.json", json_encode($m, JSON_UNESCAPED_UNICODE));
        unlink("$dir/brouillon.json");
        $json(200, ['ok' => true]);
    }
    if ($action === 'supprimer' && $valide && is_dir($dir)) {
        array_map('unlink', glob("$dir/*") ?: []);
        rmdir($dir);
        $message = 'Document supprimé.';
    }
    if ($action === 'code') {
        $nom = mb_substr(trim((string)($_POST['nom'] ?? '')), 0, 80);
        $jours = min(365, max(1, (int)($_POST['jours'] ?? 30)));
        if ($nom !== '') {
            $alphabet = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
            $code = '';
            for ($i = 0; $i < 12; $i++) $code .= $alphabet[random_int(0, strlen($alphabet) - 1)];
            $c = codes();
            $c[empreinte_code($code)] = ['nom' => $nom, 'expire' => gmdate('Y-m-d', time() + 86400 * $jours)];
            enregistrer_codes($c);
            $message = "Code de $nom (affiché une seule fois) : " . implode('-', str_split($code, 4));
        }
    }
    if ($action === 'revoquer') {
        $c = codes();
        unset($c[(string)($_POST['h'] ?? '')]);
        enregistrer_codes($c);
        $message = 'Code retiré.';
    }
}
$j = '<input type="hidden" name="jeton" value="' . echappe($jeton) . '">';
$journal = array_slice(array_reverse(@file(dossier_donnees() . '/consultations.log', FILE_IGNORE_NEW_LINES) ?: []), 0, 100);
?><!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Documents FIFTHA</title><link rel="stylesheet" href="../assets/style.css">
<script type="module" src="../assets/depot.js"></script></head><body>
<section class="tete"><div class="conteneur"><h1>Documents et codes d'accès</h1><p><a class="bouton clair" href="admin.php">← Inscriptions</a></p></div></section>
<section class="bloc"><div class="conteneur">
<p class="retour ok" role="status"><?= echappe($message) ?></p>
<h2>Ajouter un document (PDF)</h2>
<form class="formulaire" id="depot" data-jeton="<?= echappe($jeton) ?>">
  <label><span>Titre</span><input type="text" name="titre" required maxlength="150"></label>
  <label><span>Catégorie</span><select name="categorie"><option>Convention</option><option>Contrat</option><option>Rapport</option><option>Courrier</option><option>Autre</option></select></label>
  <label><span>Qui peut le lire ?</span><select name="acces"><option value="code">Seulement les personnes avec un code</option><option value="public">Tout le monde</option></select></label>
  <label><span>Fichier PDF</span><input type="file" name="pdf" accept="application/pdf" required></label>
  <div class="large"><button class="bouton" type="submit">Ajouter</button><p class="retour" id="avancement" role="status"></p></div>
</form>
<h2>Documents en ligne</h2><ul class="fichiers">
<?php foreach (documents() as $id => $m): ?>
  <li><span><b><?= echappe($m['titre']) ?></b> · <?= echappe($m['categorie']) ?> · <?= (int)$m['pages'] ?> p. · <?= $m['acces'] === 'public' ? 'public' : 'sur code' ?></span>
  <form method="post"><?= $j ?><input type="hidden" name="id" value="<?= echappe($id) ?>"><button class="bouton clair petitb" name="action" value="supprimer">Supprimer</button></form></li>
<?php endforeach; ?></ul>
<h2>Créer un code d'accès</h2>
<form class="formulaire ligne" method="post"><?= $j ?><label><span>Pour qui ?</span><input type="text" name="nom" required maxlength="80"></label>
<label><span>Valable (jours)</span><input type="number" name="jours" value="30" min="1" max="365"></label>
<button class="bouton" name="action" value="code">Créer le code</button></form>
<ul class="fichiers"><?php foreach (codes() as $h => $c): ?>
  <li><span><b><?= echappe($c['nom']) ?></b> · jusqu'au <?= echappe($c['expire']) ?></span>
  <form method="post"><?= $j ?><input type="hidden" name="h" value="<?= echappe($h) ?>"><button class="bouton clair petitb" name="action" value="revoquer">Retirer</button></form></li>
<?php endforeach; ?></ul>
<h2>Dernières consultations</h2><?php foreach ($journal as $l) echo '<div>' . echappe($l) . '</div>'; ?>
</div></section></body></html>
