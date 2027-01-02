<?php
// Désinscription de la newsletter depuis le lien reçu par e-mail.
declare(strict_types=1);
require __DIR__ . '/commun.php';
entetes_prives("default-src 'none'; style-src 'self'; font-src 'self'; form-action 'self'");
$email = is_string($_GET['e'] ?? null) ? mb_strtolower($_GET['e']) : '';
$ok = filter_var($email, FILTER_VALIDATE_EMAIL) && is_string($_GET['j'] ?? null) && hash_equals(jeton_mail($email), $_GET['j']);
$fait = false;
if ($ok && $_SERVER['REQUEST_METHOD'] === 'POST') {
    modifier('desabonnes', fn($d) => [$email => gmdate('c')] + $d);
    $fait = true;
}
haut('Newsletter FIFTHA', '../');
if (!$ok) echo '<p>Lien non valide. / Invalid link.</p>';
elseif ($fait) echo '<p class="retour ok">Vous êtes désinscrit(e). / You are unsubscribed.</p>';
else echo '<form method="post"><p>' . echappe($email) . '</p><button class="bouton">Me désinscrire / Unsubscribe</button></form>';
bas();
