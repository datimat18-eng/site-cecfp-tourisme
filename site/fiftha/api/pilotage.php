<?php
// Tableau de bord du Commissariat général : objectifs, avancement, finances, courriers.
declare(strict_types=1);
require __DIR__ . '/commun.php';
$jeton = exiger_admin();
$j = '<input type="hidden" name="jeton" value="' . echappe($jeton) . '">';
const OBJECTIFS = ['participants' => ['Participants', 800], 'exposants' => ['Exposants', 60], 'pays' => ['Pays représentés', 12], 'sponsors' => ['Sponsors', 30]];
const CHANTIERS = ['stands' => 'Commercialisation des stands', 'sponsors' => 'Mobilisation des sponsors', 'inscriptions' => 'Inscriptions professionnelles', 'logistique' => 'Préparation logistique'];

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $a = texte('action');
    if ($a === 'reglages') {
        modifier('pilotage', function ($d) {
            foreach (OBJECTIFS as $k => $v) {
                $d['objectifs'][$k] = max(1, (int)texte("obj_$k"));
                $d['manuel'][$k] = max(0, (int)texte("man_$k"));
            }
            foreach (CHANTIERS as $k => $v) $d['chantiers'][$k] = min(100, max(0, (int)texte("ch_$k")));
            return $d;
        });
    } elseif ($a === 'ecriture' && texte('libelle') !== '' && (int)texte('montant') > 0) {
        modifier('finances', fn($d) => [...$d, ['id' => bin2hex(random_bytes(4)), 'date' => gmdate('Y-m-d'),
            'sens' => texte('sens') === 'depense' ? 'depense' : 'recette', 'libelle' => texte('libelle'),
            'commission' => texte('commission', 40), 'montant' => (int)texte('montant')]]);
    } elseif ($a === 'courrier' && texte('objet') !== '') {
        modifier('courriers', fn($d) => [...$d, ['id' => bin2hex(random_bytes(4)), 'reference' => texte('reference', 60),
            'destinataire' => texte('destinataire'), 'objet' => texte('objet'), 'date' => texte('date', 10), 'statut' => texte('statut', 20)]]);
    } elseif (in_array($a, ['suppr_finances', 'suppr_courriers'], true)) {
        modifier(substr($a, 6), fn($d) => array_values(array_filter($d, fn($x) => $x['id'] !== texte('id'))));
    }
    header('Location: pilotage.php', true, 303);
    exit;
}

$p = lire('pilotage');
$ins = inscriptions();
$compte = fn(string $profil) => count(array_filter($ins, fn($f) => $f['profil'] === $profil));
$auto = ['participants' => $compte('participant'), 'exposants' => $compte('exposant'), 'sponsors' => $compte('partenaire'),
    'pays' => count(array_unique(array_filter(array_map(fn($f) => mb_strtolower($f['pays'] ?? ''), $ins))))];
$fin = lire('finances');
$somme = fn(string $s) => array_sum(array_map(fn($x) => $x['sens'] === $s ? $x['montant'] : 0, $fin));
$fcfa = fn($n) => number_format($n, 0, ',', ' ') . ' FCFA';
haut('Tableau de bord');
?>
<ul class="chiffres">
<?php foreach (OBJECTIFS as $k => [$nom, $def]): $obj = $p['objectifs'][$k] ?? $def; $n = $auto[$k] + ($p['manuel'][$k] ?? 0); ?>
  <li><b><?= $n ?> / <?= $obj ?></b><span><?= $nom ?></span><progress max="<?= $obj ?>" value="<?= min($n, $obj) ?>"></progress></li>
<?php endforeach; ?>
  <li><b><?= $compte('delegation') + $compte('invitation') ?></b><span>Délégations et invitations</span></li>
  <li><b><?= count($ins) ?></b><span>Demandes reçues</span></li>
</ul>
<p class="note">Chiffres réels : formulaires reçus sur le site, plus vos ajouts saisis ci-dessous. Une demande n'est pas encore une confirmation.</p>
<h2>Visiteurs du site, jour par jour (jusqu'au 29 mai 2027)</h2>
<?php $v = lire('visites')['jours'] ?? []; krsort($v); $max = max([1, ...array_values($v)]); ?>
<p><b><?= array_sum($v) ?></b> visites quotidiennes cumulées depuis le début du comptage.</p>
<?php foreach ($v as $jour => $n): ?><div><?= echappe(date('d/m/Y', strtotime($jour))) ?> : <b><?= (int)$n ?></b> <progress max="<?= $max ?>" value="<?= (int)$n ?>"></progress></div><?php endforeach; ?>
<h2>Avancement</h2>
<?php foreach (CHANTIERS as $k => $nom): $v = $p['chantiers'][$k] ?? 0; ?>
  <p><?= $nom ?> : <b><?= $v ?> %</b><br><progress max="100" value="<?= $v ?>"></progress></p>
<?php endforeach; ?>
<details><summary>Modifier les objectifs et l'avancement</summary><form class="formulaire" method="post"><?= $j ?>
<?php foreach (OBJECTIFS as $k => [$nom, $def]): ?>
  <label><span>Objectif : <?= $nom ?></span><input type="number" name="obj_<?= $k ?>" min="1" value="<?= $p['objectifs'][$k] ?? $def ?>"></label>
  <label><span><?= $nom ?> confirmés hors site</span><input type="number" name="man_<?= $k ?>" min="0" value="<?= $p['manuel'][$k] ?? 0 ?>"></label>
<?php endforeach; foreach (CHANTIERS as $k => $nom): ?>
  <label><span><?= $nom ?> (%)</span><input type="number" name="ch_<?= $k ?>" min="0" max="100" value="<?= $p['chantiers'][$k] ?? 0 ?>"></label>
<?php endforeach; ?>
  <div class="large"><button class="bouton" name="action" value="reglages">Enregistrer</button></div></form></details>
<h2>Recettes et dépenses</h2>
<ul class="chiffres"><li><b><?= $fcfa($somme('recette')) ?></b><span>Recettes</span></li><li><b><?= $fcfa($somme('depense')) ?></b><span>Dépenses</span></li><li><b><?= $fcfa($somme('recette') - $somme('depense')) ?></b><span>Solde</span></li></ul>
<form class="formulaire" method="post"><?= $j ?>
  <label><span>Type</span><select name="sens"><option value="recette">Recette</option><option value="depense">Dépense</option></select></label>
  <label><span>Commission</span><select name="commission"><option>Programme</option><option>Partenariats</option><option>Communication</option><option>Logistique</option><option>Gastronomie</option></select></label>
  <label><span>Libellé</span><input type="text" name="libelle" required maxlength="200"></label>
  <label><span>Montant (FCFA)</span><input type="number" name="montant" min="1" required></label>
  <div class="large"><button class="bouton" name="action" value="ecriture">Ajouter</button></div></form>
<ul class="fichiers"><?php foreach (array_reverse($fin) as $x): ?>
  <li><span><?= echappe($x['date'] . ' · ' . $x['commission'] . ' · ' . $x['libelle']) ?> · <b><?= ($x['sens'] === 'depense' ? '− ' : '+ ') . $fcfa($x['montant']) ?></b></span>
  <form method="post"><?= $j ?><input type="hidden" name="id" value="<?= echappe($x['id']) ?>"><button class="bouton clair petitb" name="action" value="suppr_finances">Supprimer</button></form></li>
<?php endforeach; ?></ul>
<h2>Courriers</h2>
<form class="formulaire" method="post"><?= $j ?>
  <label><span>Référence</span><input type="text" name="reference" maxlength="60" placeholder="000/FIFTHA/CG/2027"></label>
  <label><span>Date</span><input type="date" name="date"></label>
  <label><span>Destinataire</span><input type="text" name="destinataire" maxlength="200"></label>
  <label><span>Statut</span><select name="statut"><option>À signer</option><option>Envoyé</option><option>Relancé</option><option>Réponse reçue</option></select></label>
  <label class="large"><span>Objet</span><input type="text" name="objet" required maxlength="200"></label>
  <div class="large"><button class="bouton" name="action" value="courrier">Ajouter au registre</button></div></form>
<ul class="fichiers"><?php foreach (array_reverse(lire('courriers')) as $x): ?>
  <li><span><b><?= echappe($x['reference']) ?></b> <?= echappe($x['date'] . ' · ' . $x['destinataire'] . ' · ' . $x['objet']) ?> · <?= echappe($x['statut']) ?></span>
  <form method="post"><?= $j ?><input type="hidden" name="id" value="<?= echappe($x['id']) ?>"><button class="bouton clair petitb" name="action" value="suppr_courriers">Supprimer</button></form></li>
<?php endforeach; ?></ul>
<?php bas();
