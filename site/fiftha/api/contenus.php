<?php
// Organisateur : intervenants, publications du Media Center et offres, stands réservés.
declare(strict_types=1);
require __DIR__ . '/commun.php';
$jeton = exiger_admin();
$j = '<input type="hidden" name="jeton" value="' . echappe($jeton) . '">';
const CATEGORIES = ['direct' => 'Retransmission en direct', 'replay' => 'Replay', 'interview' => 'Interview', 'podcast' => 'Podcast', 'communique' => 'Communiqué de presse', 'journal' => 'Journal du forum', 'emploi' => 'Offre d’emploi ou de stage'];
$photos = dossier_donnees() . '/photos';
if (!is_dir($photos)) mkdir($photos, 0700, true);

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $a = texte('action');
    $id = texte('id', 12);
    $valide = (bool)preg_match('/^[a-f0-9]{12}$/', $id);
    $nid = bin2hex(random_bytes(6));
    if ($a === 'publication' && texte('titre') !== '' && isset(CATEGORIES[texte('categorie', 20)])) {
        $u = texte('lien', 300);
        $u = filter_var($u, FILTER_VALIDATE_URL) && str_starts_with($u, 'https://') ? $u : '';
        modifier('publications', fn($d) => $d + [$nid => ['id' => $nid, 'date' => gmdate('Y-m-d'), 'categorie' => texte('categorie', 20), 'titre' => texte('titre'), 'texte' => texte('texte', 2000), 'lien' => $u]]);
    } elseif ($a === 'intervenant' && texte('nom') !== '') {
        $photo = false;
        $f = $_FILES['photo'] ?? null;
        if ($f && $f['error'] === UPLOAD_ERR_OK && $f['size'] < 6000000 && function_exists('imagecreatefromstring')) {
            $info = @getimagesize($f['tmp_name']);
            $im = $info && $info[0] <= 5000 && $info[1] <= 5000 ? @imagecreatefromstring((string)file_get_contents($f['tmp_name'])) : false;
            if ($im) {
                if ($info[0] > 700) $im = imagescale($im, 700);
                $photo = imagejpeg($im, "$photos/$nid.jpg", 86);
            }
        }
        modifier('intervenants', fn($d) => $d + [$nid => ['nom' => texte('nom'), 'fonction' => texte('fonction'), 'bio' => texte('bio', 1200), 'photo' => $photo]]);
    } elseif (($a === 'suppr_publications' || $a === 'suppr_intervenants') && $valide) {
        modifier(substr($a, 6), function ($d) use ($id) { unset($d[$id]); return $d; });
        if ($a === 'suppr_intervenants') @unlink("$photos/$id.jpg");
    } elseif ($a === 'stands') {
        $s = array_values(array_unique(array_filter(array_map('intval', preg_split('/\D+/', texte('stands', 400))), fn($n) => $n >= 1 && $n <= 60)));
        modifier('stands', fn() => $s);
    }
    header('Location: contenus.php', true, 303);
    exit;
}
haut('Intervenants, médias et stands');
?><h2>Publier (Media Center et offres)</h2>
<form class="formulaire" method="post"><?= $j ?>
  <label><span>Rubrique</span><select name="categorie"><?php foreach (CATEGORIES as $k => $n) echo "<option value=\"$k\">" . echappe($n) . '</option>'; ?></select></label>
  <label><span>Titre</span><input type="text" name="titre" required maxlength="200"></label>
  <label class="large"><span>Texte</span><textarea name="texte" rows="4" maxlength="2000"></textarea></label>
  <label class="large"><span>Lien vidéo, audio ou document (https://…)</span><input type="url" name="lien"></label>
  <div class="large"><button class="bouton" name="action" value="publication">Publier</button></div></form>
<ul class="fichiers"><?php foreach (array_reverse(lire('publications'), true) as $id => $x): ?>
  <li><span><?= echappe($x['date'] . ' · ' . CATEGORIES[$x['categorie']] . ' · ' . $x['titre']) ?></span><form method="post"><?= $j ?><input type="hidden" name="id" value="<?= echappe($id) ?>"><button class="bouton clair petitb" name="action" value="suppr_publications">Supprimer</button></form></li>
<?php endforeach; ?></ul>
<h2>Ajouter un intervenant confirmé</h2>
<form class="formulaire" method="post" enctype="multipart/form-data"><?= $j ?>
  <label><span>Nom</span><input type="text" name="nom" required maxlength="200"></label>
  <label><span>Fonction et organisation</span><input type="text" name="fonction" maxlength="200"></label>
  <label class="large"><span>Photo (avec son accord)</span><input type="file" name="photo" accept="image/png,image/jpeg"></label>
  <label class="large"><span>Biographie</span><textarea name="bio" rows="4" maxlength="1200"></textarea></label>
  <div class="large"><button class="bouton" name="action" value="intervenant">Publier</button></div></form>
<ul class="fichiers"><?php foreach (lire('intervenants') as $id => $x): ?>
  <li><span><b><?= echappe($x['nom']) ?></b> · <?= echappe($x['fonction']) ?></span><form method="post"><?= $j ?><input type="hidden" name="id" value="<?= echappe($id) ?>"><button class="bouton clair petitb" name="action" value="suppr_intervenants">Supprimer</button></form></li>
<?php endforeach; ?></ul>
<h2>Stands réservés (1 à 60)</h2>
<form class="formulaire ligne" method="post"><?= $j ?><label><span>Numéros séparés par des virgules</span><input type="text" name="stands" value="<?= echappe(implode(', ', lire('stands'))) ?>"></label><button class="bouton" name="action" value="stands">Enregistrer</button></form>
<?php bas();
