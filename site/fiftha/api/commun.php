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
