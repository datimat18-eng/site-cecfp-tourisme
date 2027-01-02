<?php
// Assistant IA du site (API Claude). Inactif tant que la clé n'est pas déposée dans fiftha-data/cle-ia.txt.
// Sans clé, le site garde son assistant à réponses préparées.
declare(strict_types=1);
require __DIR__ . '/commun.php';
const MODELE = 'claude-opus-5-6';
const PAR_JOUR = 300;   // plafond de dépense : réponses par jour, tous visiteurs confondus
const PAR_CONVERSATION = 12;

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');
$fin = function (int $code, array $c): never {
    http_response_code($code);
    echo json_encode($c, JSON_UNESCAPED_UNICODE);
    exit;
};
$cle = trim((string)@file_get_contents(dossier_donnees() . '/cle-ia.txt'));
$actif = $cle !== '' && function_exists('curl_init');
if (($_SERVER['REQUEST_METHOD'] ?? '') === 'GET') $fin(200, ['actif' => $actif]);
if (!meme_origine()) $fin(403, ['ok' => false]);
$question = texte('question', 500);
if (!$actif || $question === '') $fin(200, ['ok' => false]);
if (!limite('assistant', 30)) $fin(200, ['ok' => false]);
$autorise = false;
modifier('assistant-jour', function ($d) use (&$autorise) {
    if (($d['jour'] ?? '') !== gmdate('Y-m-d')) $d = ['jour' => gmdate('Y-m-d'), 'n' => 0];
    if ($d['n'] < PAR_JOUR) { $d['n']++; $autorise = true; }
    return $d;
});
if (!$autorise) $fin(200, ['ok' => false]);

ouvrir_session('fiftha_assistant');
// L'historique est gardé côté serveur : le visiteur ne peut pas le falsifier. On ne le modifie jamais, on repart à zéro.
if (count($_SESSION['h'] ?? []) >= 2 * PAR_CONVERSATION) $_SESSION['h'] = [];
$historique = array_map(fn($m) => json_decode($m), $_SESSION['h'] ?? []);
$moi = ['role' => 'user', 'content' => $question];

$consignes = "Tu es l'assistant du site du FIFTHA 2027. Réponds en français ou en anglais selon la question, en 3 à 5 phrases, sans mise en forme.\n"
    . "Utilise uniquement les informations ci-dessous. Si la réponse n'y est pas, dis-le et propose d'écrire à info.fiftha@gmail.com ou d'appeler le +225 07 07 65 06 45.\n"
    . "N'annonce aucun tarif, partenaire, intervenant ou engagement absent de ces informations. Ne demande pas de données personnelles.\n\n"
    . (string)@file_get_contents(__DIR__ . '/faits.txt');

$c = curl_init(getenv('FIFTHA_API_URL') ?: 'https://api.anthropic.com/v1/messages');
curl_setopt_array($c, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 45,
    CURLOPT_HTTPHEADER => ['content-type: application/json', "x-api-key: $cle", 'anthropic-version: 2023-06-01', 'anthropic-beta: server-side-fallback-2026-07-01'],
    CURLOPT_POSTFIELDS => json_encode(['model' => MODELE, 'max_tokens' => 4000, 'output_config' => ['effort' => 'low'],
        'fallbacks' => 'default', 'cache_control' => ['type' => 'ephemeral'], 'system' => $consignes, 'messages' => [...$historique, $moi]], JSON_UNESCAPED_UNICODE)]);
$brut = curl_exec($c);
$code = curl_getinfo($c, CURLINFO_RESPONSE_CODE);
curl_close($c);
$r = $code === 200 ? json_decode((string)$brut) : null;
if (!$r || !in_array($r->stop_reason ?? '', ['end_turn', 'max_tokens'], true)) $fin(200, ['ok' => false]);
$texte = '';
foreach ($r->content as $bloc) if ($bloc->type === 'text') $texte .= $bloc->text;
if (trim($texte) === '') $fin(200, ['ok' => false]);
$_SESSION['h'][] = json_encode($moi, JSON_UNESCAPED_UNICODE);
$_SESSION['h'][] = json_encode(['role' => 'assistant', 'content' => $r->content], JSON_UNESCAPED_UNICODE);
$_SESSION['vu'] = time();
$fin(200, ['ok' => true, 'texte' => trim($texte)]);
