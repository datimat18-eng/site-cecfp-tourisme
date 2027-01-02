<?php
// Fiches des partenaires, sondages et questions aux conférenciers.
declare(strict_types=1);
require __DIR__ . '/commun.php';
$jeton = exiger_admin();
$j = '<input type="hidden" name="jeton" value="' . echappe($jeton) . '">';
$logos = dossier_donnees() . '/logos';
if (!is_dir($logos)) mkdir($logos, 0700, true);
$https = fn(string $u) => filter_var($u, FILTER_VALIDATE_URL) && str_starts_with($u, 'https://') ? $u : '';
$message = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $a = texte('action');
    $id = texte('id', 16);
    if ($a === 'partenaire' && texte('nom') !== '') {
        $nid = bin2hex(random_bytes(6));
        $logo = false;
        $f = $_FILES['logo'] ?? null;
        if ($f && $f['error'] === UPLOAD_ERR_OK && $f['size'] < 3000000 && function_exists('imagecreatefromstring')) {
            $info = @getimagesize($f['tmp_name']);
            $im = $info && $info[0] <= 3000 && $info[1] <= 3000 ? @imagecreatefromstring((string)file_get_contents($f['tmp_name'])) : false;
            if ($im) {
                imagepalettetotruecolor($im);
                imagesavealpha($im, true);
                $logo = imagepng($im, "$logos/$nid.png");
            }
        }
        modifier('partenaires', fn($d) => $d + [$nid => ['nom' => texte('nom'), 'niveau' => texte('niveau', 40),
            'description' => texte('description', 800), 'site' => $https(texte('site')), 'video' => $https(texte('video')), 'logo' => $logo]]);
    } elseif ($a === 'suppr_partenaire' && preg_match('/^[a-f0-9]{12}$/', $id)) {
        modifier('partenaires', function ($d) use ($id) { unset($d[$id]); return $d; });
        @unlink("$logos/$id.png");
    } elseif ($a === 'sondage' && texte('question') !== '') {
        $choix = array_values(array_filter(array_map(fn($i) => texte("c$i", 80), [1, 2, 3, 4])));
        if (count($choix) >= 2) modifier('sondage', fn($d) => ['id' => bin2hex(random_bytes(4)), 'question' => texte('question'), 'choix' => $choix, 'voix' => array_fill(0, count($choix), 0), 'ouvert' => true]);
        else $message = 'Indiquez au moins deux réponses.';
    } elseif ($a === 'fermer') {
        modifier('sondage', function ($d) { $d['ouvert'] = false; return $d; });
    } elseif ($a === 'publier' || $a === 'retirer') {
        modifier('questions', function ($d) use ($id, $a) {
            if ($a === 'retirer') unset($d[$id]); elseif (isset($d[$id])) $d[$id]['publiee'] = true;
            return $d;
        });
    }
}
$s = lire('sondage');
haut('Partenaires et animation');
?><p class="retour ko"><?= echappe($message) ?></p>
<h2>Ajouter une fiche partenaire</h2><p class="note">Elle apparaît aussitôt sur la page publique. N'ajoutez que des partenaires confirmés qui ont autorisé l'usage de leur logo.</p>
<form class="formulaire" method="post" enctype="multipart/form-data"><?= $j ?>
  <label><span>Nom</span><input type="text" name="nom" required maxlength="200"></label>
  <label><span>Niveau</span><select name="niveau"><option>Partenaire officiel</option><option>Partenaire Or</option><option>Partenaire Argent</option><option>Site hôte</option><option>Transporteur officiel</option><option>Partenaire média</option><option>Partenaire institutionnel</option></select></label>
  <label><span>Site web (https://…)</span><input type="url" name="site"></label>
  <label><span>Vidéo de présentation (lien https://…)</span><input type="url" name="video"></label>
  <label class="large"><span>Logo (PNG ou JPG)</span><input type="file" name="logo" accept="image/png,image/jpeg"></label>
  <label class="large"><span>Présentation</span><textarea name="description" rows="4" maxlength="800"></textarea></label>
  <div class="large"><button class="bouton" name="action" value="partenaire">Publier la fiche</button></div></form>
<ul class="fichiers"><?php foreach (lire('partenaires') as $id => $x): ?>
  <li><span><b><?= echappe($x['nom']) ?></b> · <?= echappe($x['niveau']) ?></span><form method="post"><?= $j ?><input type="hidden" name="id" value="<?= echappe($id) ?>"><button class="bouton clair petitb" name="action" value="suppr_partenaire">Supprimer</button></form></li>
<?php endforeach; ?></ul>
<h2>Sondage en direct</h2>
<?php if ($s): ?><p><b><?= echappe($s['question']) ?></b> (<?= $s['ouvert'] ? 'ouvert' : 'fermé' ?>)</p>
  <?php foreach ($s['choix'] as $i => $c) echo '<div>' . echappe($c) . ' : <b>' . (int)$s['voix'][$i] . '</b></div>'; ?>
  <form method="post"><?= $j ?><button class="bouton clair petitb" name="action" value="fermer">Fermer le vote</button></form><?php endif; ?>
<form class="formulaire" method="post"><?= $j ?><label class="large"><span>Nouvelle question</span><input type="text" name="question" required maxlength="200"></label>
<?php for ($i = 1; $i <= 4; $i++) echo "<label><span>Réponse $i</span><input type=\"text\" name=\"c$i\" maxlength=\"80\"></label>"; ?>
  <div class="large"><button class="bouton" name="action" value="sondage">Lancer</button></div></form>
<h2>Questions aux conférenciers</h2><ul class="fichiers"><?php foreach (array_reverse(lire('questions'), true) as $id => $x): ?>
  <li><span><?= echappe($x['texte']) ?> <small><?= echappe($x['auteur']) ?><?= $x['publiee'] ? ' · publiée' : '' ?></small></span>
  <form method="post"><?= $j ?><input type="hidden" name="id" value="<?= echappe($id) ?>"><?php if (!$x['publiee']): ?><button class="bouton petitb" name="action" value="publier">Publier</button> <?php endif; ?><button class="bouton clair petitb" name="action" value="retirer">Retirer</button></form></li>
<?php endforeach; ?></ul>
<?php bas();
