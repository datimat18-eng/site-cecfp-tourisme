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
