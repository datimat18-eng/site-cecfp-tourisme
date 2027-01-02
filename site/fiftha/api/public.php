<?php
// Contenus publics saisis par l'organisateur : publications, intervenants, état des stands.
declare(strict_types=1);
require __DIR__ . '/commun.php';
header('X-Content-Type-Options: nosniff');
$id = is_string($_GET['photo'] ?? null) ? $_GET['photo'] : '';
if ($id !== '') {
    if (preg_match('/^[a-f0-9]{12}$/', $id) && isset(lire('intervenants')[$id]) && is_file(dossier_donnees() . "/photos/$id.jpg")) {
        header('Content-Type: image/jpeg');
        readfile(dossier_donnees() . "/photos/$id.jpg");
    } else {
        http_response_code(404);
    }
    exit;
}
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
$q = $_GET['q'] ?? '';
$intervenants = [];
foreach (lire('intervenants') as $k => $v) $intervenants[] = ['id' => $k] + $v;
echo json_encode(match ($q) {
    'publications' => array_reverse(array_values(lire('publications'))),
    'intervenants' => $intervenants,
    'stands' => array_values(lire('stands')),
    default => [],
}, JSON_UNESCAPED_UNICODE);
