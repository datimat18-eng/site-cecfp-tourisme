<?php
// Accréditations : valider les demandes, imprimer badges et certificats de participation.
declare(strict_types=1);
require __DIR__ . '/commun.php';
$jeton = exiger_admin();
$profils = ['participant', 'ecole', 'partenaire', 'exposant', 'intervenant', 'presse', 'invitation', 'delegation'];
$statuts = ['a-valider' => 'À valider', 'valide' => 'Accrédité', 'present' => 'Présent (certificat)', 'refuse' => 'Refusé'];
$fiches = array_values(array_filter(inscriptions(), fn($f) => in_array($f['profil'], $profils, true)));

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $ref = texte('reference', 20);
    $s = texte('statut', 20);
    if (texte('action', 10) === 'code' && in_array($ref, array_column($fiches, 'reference'), true)) {
        $alphabet = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
        $code = '';
        for ($i = 0; $i < 12; $i++) $code .= $alphabet[random_int(0, strlen($alphabet) - 1)];
        // Un nouveau code remplace l'ancien de la même personne.
        modifier('acces', fn($d) => [empreinte_code($code) => $ref] + array_filter($d, fn($r) => $r !== $ref));
        $_SESSION['nouveau'] = "$ref : " . implode('-', str_split($code, 4));
    } elseif (isset($statuts[$s])) {
        modifier('accreditations', fn($d) => [$ref => $s] + $d);
    }
    header('Location: accreditations.php', true, 303);
    exit;
}
$etat = lire('accreditations');
$type = $_GET['piece'] ?? '';
$ref = is_string($_GET['ref'] ?? null) ? $_GET['ref'] : '';
$f = current(array_filter($fiches, fn($x) => $x['reference'] === $ref)) ?: null;

// Pièce à imprimer (ou enregistrer en PDF depuis la fenêtre d'impression).
if ($f && (($type === 'badge' && in_array($etat[$ref] ?? '', ['valide', 'present'], true)) || ($type === 'certificat' && ($etat[$ref] ?? '') === 'present'))) {
    haut($type === 'badge' ? 'Badge' : 'Certificat', 'accreditations.php');
    ?><div class="piece <?= $type ?>">
      <img src="../assets/img/logo.png" alt="FIFTHA" width="150" height="158">
      <?php if ($type === 'badge'): ?>
        <p class="sur"><?= echappe($f['profil']) ?></p><h2><?= echappe($f['nom']) ?></h2><p><?= echappe($f['organisation']) ?><br><?= echappe($f['pays']) ?></p>
        <div data-qr="<?= echappe($ref) ?>"></div><p><?= echappe($ref) ?> · 27 – 29 mai 2027 · Yamoussoukro</p>
      <?php else: ?>
        <p class="sur">Certificat de participation</p><h2><?= echappe($f['nom']) ?></h2>
        <p>a participé au FIFTHA 2027, Forum International de la Formation Touristique et Hôtelière en Afrique,<br>tenu du 27 au 29 mai 2027 à Yamoussoukro (Côte d'Ivoire).</p>
        <p class="signature">Le Commissaire Général<br><small>(signature et cachet manuscrits)</small></p><p><small>N° <?= echappe($ref) ?></small></p>
      <?php endif; ?>
    </div><p class="note">Utilisez « Imprimer » dans votre navigateur (Ctrl + P).</p>
    <script src="../assets/vendor/qrcode.js"></script><script src="../assets/outils.js"></script><?php
    bas();
    exit;
}
haut('Accréditations');
if (isset($_SESSION['nouveau'])) {
    echo '<p class="retour ok">Code personnel (affiché une seule fois) ' . echappe($_SESSION['nouveau']) . '</p>';
    unset($_SESSION['nouveau']);
}
?><ul class="fichiers"><?php foreach (array_reverse($fiches) as $x): $s = $etat[$x['reference']] ?? 'a-valider'; ?>
  <li><span><b><?= echappe($x['nom']) ?></b> · <?= echappe($x['profil'] . ' · ' . $x['pays'] . ' · ' . $x['reference']) ?></span>
  <form method="post"><input type="hidden" name="jeton" value="<?= echappe($jeton) ?>"><input type="hidden" name="reference" value="<?= echappe($x['reference']) ?>">
    <select name="statut" aria-label="Statut"><?php foreach ($statuts as $k => $n) echo "<option value=\"$k\"" . ($k === $s ? ' selected' : '') . ">$n</option>"; ?></select>
    <button class="bouton clair petitb">OK</button>
    <?php if (in_array($s, ['valide', 'present'], true)): ?><button class="bouton petitb" name="action" value="code">Code d'accès</button> <a href="?piece=badge&amp;ref=<?= echappe($x['reference']) ?>">Badge</a><?php endif; ?>
    <?php if ($s === 'present'): ?> · <a href="?piece=certificat&amp;ref=<?= echappe($x['reference']) ?>">Certificat</a><?php endif; ?></form></li>
<?php endforeach; ?></ul><?php if (!$fiches) echo '<p>Aucune demande pour le moment.</p>'; bas();
