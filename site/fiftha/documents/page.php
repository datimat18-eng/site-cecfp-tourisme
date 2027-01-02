<?php
// Sert UNE page sous forme d'image, marquée au nom du lecteur. Les originaux sont hors du site public.
declare(strict_types=1);
require __DIR__ . '/../api/commun.php';

entetes_prives("default-src 'none'");
header('Cross-Origin-Resource-Policy: same-origin');
ouvrir_session('fiftha_lecteur');
$refus = function (int $code): never {
    http_response_code($code);
    exit;
};
// Refuse l'ouverture directe de l'image (nouvel onglet, lien copié, aspirateur de fichiers).
$dest = $_SERVER['HTTP_SEC_FETCH_DEST'] ?? 'image';
if ($dest !== 'image') $refus(403);

$id = is_string($_GET['d'] ?? null) ? $_GET['d'] : '';
$p = (int)($_GET['p'] ?? 0);
$doc = documents()[$id] ?? null;
$moi = lecteur();
if (!$doc || $p < 1 || $p > $doc['pages']) $refus(404);
if ($doc['acces'] !== 'public' && !$moi) $refus(403);
if (!limite('pages', 600)) $refus(429);
// Sans la bibliothèque d'images, on ne sert rien plutôt qu'une page sans marque.
if (!function_exists('imagecreatefromjpeg')) $refus(503);

$im = imagecreatefromjpeg(sprintf('%s/%s/p%03d.jpg', dossier_docs(), $id, $p));
if (!$im) $refus(404);
$w = imagesx($im);
$h = imagesy($im);
$marque = 'FIFTHA · ' . ($moi['nom'] ?? 'Consultation publique') . ' · ' . gmdate('d/m/Y H:i');
$police = __DIR__ . '/../assets/fonts/filigrane.ttf';
$gris = imagecolorallocatealpha($im, 60, 80, 100, 98);
if (function_exists('imagettftext')) {
    $taille = max(14, (int)($w / 52));
    for ($y = (int)($h / 10); $y < $h + $w / 3; $y += (int)($h / 6)) {
        imagettftext($im, $taille, 28, (int)($w * 0.05), $y, $gris, $police, "$marque      $marque");
    }
} else {
    for ($y = 40; $y < $h; $y += 180) imagestring($im, 5, 40 + ($y % 360), $y, iconv('UTF-8', 'ISO-8859-1//TRANSLIT', $marque), $gris);
}
header('Content-Type: image/jpeg');
header('Content-Disposition: inline');
imagejpeg($im, null, 82);
