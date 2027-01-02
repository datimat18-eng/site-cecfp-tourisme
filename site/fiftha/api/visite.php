<?php
// Compteur de visiteurs par jour, jusqu'au dernier jour du forum. Sans cookie : seule une
// empreinte anonyme du jour est gardée, puis effacée le lendemain.
declare(strict_types=1);
require __DIR__ . '/commun.php';
const DERNIER_JOUR = '2027-05-29';
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST' || !meme_origine()) {
    http_response_code(405);
    exit;
}
$jour = gmdate('Y-m-d'); // heure d'Abidjan (UTC)
$robot = preg_match('/bot|crawl|spider|slurp|preview|headlesschrome-lighthouse/i', $_SERVER['HTTP_USER_AGENT'] ?? '');
$empreinte = substr(hash('sha256', $jour . empreinte_ip() . ($_SERVER['HTTP_USER_AGENT'] ?? '')), 0, 16);
$r = [];
modifier('visites', function ($d) use ($jour, $robot, $empreinte, &$r) {
    if (($d['jour'] ?? '') !== $jour) { $d['jour'] = $jour; $d['vus'] = []; }
    if (!$robot && $jour <= DERNIER_JOUR && !isset($d['vus'][$empreinte]) && count($d['vus']) < 100000) {
        $d['vus'][$empreinte] = 1;
        $d['jours'][$jour] = ($d['jours'][$jour] ?? 0) + 1;
    }
    $r = ['aujourdhui' => $d['jours'][$jour] ?? 0, 'total' => array_sum($d['jours'] ?? [])];
    return $d;
});
echo json_encode($r);
