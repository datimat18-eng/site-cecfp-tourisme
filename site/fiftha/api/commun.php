<?php
// Réglages communs. Les données des visiteurs sont rangées HORS du site public.
declare(strict_types=1);

function dossier_donnees(): string {
    $d = getenv('FIFTHA_DATA') ?: dirname(rtrim((string)$_SERVER['DOCUMENT_ROOT'], '/')) . '/fiftha-data';
    if (!is_dir($d) && !@mkdir($d, 0700, true) && !is_dir($d)) {
        http_response_code(500);
        exit('Stockage indisponible.');
    }
    return $d;
}

function empreinte_ip(): string {
    $sel = dossier_donnees() . '/sel.txt';
    if (!is_file($sel)) {
        file_put_contents($sel, bin2hex(random_bytes(32)), LOCK_EX);
    }
    return hash_hmac('sha256', $_SERVER['REMOTE_ADDR'] ?? '', (string)file_get_contents($sel));
}

// Renvoie false au-delà de $max essais par heure pour une même adresse.
function limite(string $usage, int $max): bool {
    $f = fopen(dossier_donnees() . "/limite-$usage.json", 'c+');
    flock($f, LOCK_EX);
    $tout = json_decode((string)stream_get_contents($f), true) ?: [];
    $depuis = time() - 3600;
    foreach ($tout as $k => $v) {
        $tout[$k] = array_values(array_filter($v, fn($t) => $t > $depuis));
        if (!$tout[$k]) unset($tout[$k]);
    }
    $ip = empreinte_ip();
    $ok = count($tout[$ip] ?? []) < $max;
    if ($ok) $tout[$ip][] = time();
    ftruncate($f, 0);
    rewind($f);
    fwrite($f, json_encode($tout));
    fclose($f);
    return $ok;
}

function meme_origine(): bool {
    $o = $_SERVER['HTTP_ORIGIN'] ?? '';
    if ($o === '') return true;
    $p = parse_url($o);
    $hote = ($p['host'] ?? '') . (isset($p['port']) ? ':' . $p['port'] : '');
    return strcasecmp($hote, $_SERVER['HTTP_HOST'] ?? '') === 0;
}

// ---------------------------------------------------------------- espace organisateur
function entetes_prives(string $csp): void {
    header('Cache-Control: no-store');
    header('X-Content-Type-Options: nosniff');
    header('X-Robots-Tag: noindex, nofollow');
    header('Referrer-Policy: same-origin');
    header('X-Frame-Options: DENY');
    header("Content-Security-Policy: $csp; frame-ancestors 'none'; base-uri 'none'");
}

function ouvrir_session(string $nom): void {
    $https = !empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off';
    session_name($nom);
    session_set_cookie_params(['httponly' => true, 'secure' => $https, 'samesite' => 'Strict',
        'path' => rtrim(dirname($_SERVER['SCRIPT_NAME'], 2), '/') . '/']);
    ini_set('session.use_strict_mode', '1');
    session_start();
    if (isset($_SESSION['vu']) && time() - $_SESSION['vu'] > 1800) $_SESSION = [];
    if ($_SESSION) $_SESSION['vu'] = time();
}

function echappe($s): string {
    return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8');
}

// ---------------------------------------------------------------- documents protégés
function dossier_docs(): string {
    $d = dossier_donnees() . '/docs';
    if (!is_dir($d)) mkdir($d, 0700, true);
    return $d;
}

function documents(): array {
    $liste = [];
    foreach (glob(dossier_docs() . '/*/meta.json') ?: [] as $f) {
        $m = json_decode((string)file_get_contents($f), true);
        if ($m && preg_match('/^[a-f0-9]{12}$/', basename(dirname($f)))) $liste[basename(dirname($f))] = $m;
    }
    uasort($liste, fn($a, $b) => strcmp($b['date'], $a['date']));
    return $liste;
}

// Codes d'accès : seule leur empreinte est conservée.
function codes(): array {
    return json_decode((string)@file_get_contents(dossier_donnees() . '/codes.json'), true) ?: [];
}

function empreinte_code(string $code): string {
    return hash('sha256', 'fiftha|' . strtoupper(preg_replace('/[^A-Za-z0-9]/', '', $code)));
}

function enregistrer_codes(array $c): void {
    file_put_contents(dossier_donnees() . '/codes.json', json_encode($c, JSON_UNESCAPED_UNICODE), LOCK_EX);
}

// Lecteur autorisé par son code : la révocation et l'expiration prennent effet immédiatement.
function lecteur(): ?array {
    $h = $_SESSION['code'] ?? '';
    $c = codes()[$h] ?? null;
    return ($c && $c['expire'] >= gmdate('Y-m-d')) ? $c : null;
}

// ---------------------------------------------------------------- petit stockage et pages privées
function lire(string $nom): array {
    return json_decode((string)@file_get_contents(dossier_donnees() . "/$nom.json"), true) ?: [];
}

// Lecture puis écriture sous verrou : deux personnes ne s'écrasent pas.
function modifier(string $nom, callable $f): void {
    $h = fopen(dossier_donnees() . "/$nom.json", 'c+');
    flock($h, LOCK_EX);
    $d = $f(json_decode((string)stream_get_contents($h), true) ?: []);
    ftruncate($h, 0);
    rewind($h);
    fwrite($h, json_encode($d, JSON_UNESCAPED_UNICODE));
    fclose($h);
}

function inscriptions(): array {
    $l = [];
    foreach (@file(dossier_donnees() . '/inscriptions.jsonl', FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES) ?: [] as $x) {
        if ($f = json_decode($x, true)) $l[] = $f;
    }
    return $l;
}

function texte(string $k, int $max = 200): string {
    $v = $_POST[$k] ?? '';
    return is_string($v) && mb_check_encoding($v, 'UTF-8') ? mb_substr(trim(preg_replace('/[\p{C}]+/u', ' ', $v)), 0, $max) : '';
}

// Réservé à l'organisateur connecté ; renvoie le jeton et vérifie tout envoi de formulaire.
function exiger_admin(): string {
    entetes_prives("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; form-action 'self'");
    ouvrir_session('fiftha_admin');
    if (empty($_SESSION['ok'])) {
        header('Location: admin.php', true, 303);
        exit;
    }
    if ($_SERVER['REQUEST_METHOD'] === 'POST' && (!meme_origine() || !hash_equals($_SESSION['jeton'], (string)($_POST['jeton'] ?? '')))) {
        http_response_code(403);
        exit;
    }
    return $_SESSION['jeton'];
}

function haut(string $titre, string $retour = 'admin.php'): void {
    echo '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        . '<title>' . echappe($titre) . ' | FIFTHA</title><link rel="stylesheet" href="../assets/style.css"></head><body>'
        . '<section class="tete"><div class="conteneur"><h1>' . echappe($titre) . '</h1><p><a class="bouton clair petitb" href="' . $retour . '">← Retour</a></p></div></section>'
        . '<section class="bloc"><div class="conteneur">';
}

function bas(): void {
    echo '</div></section></body></html>';
}

// Lien de désinscription : le jeton empêche de désinscrire quelqu'un d'autre.
function jeton_mail(string $email): string {
    $sel = dossier_donnees() . '/sel.txt';
    if (!is_file($sel)) file_put_contents($sel, bin2hex(random_bytes(32)), LOCK_EX);
    return hash_hmac('sha256', 'desabo|' . mb_strtolower($email), (string)file_get_contents($sel));
}
