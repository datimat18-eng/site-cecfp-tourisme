<?php
/* Liaison site -> Brevo, étape 1 : appelé par envoi.php quand un visiteur s'abonne à la newsletter.
   Note seulement l'adresse dans ~/brevo-liaison/attente/. Aucun appel à Brevo ici : le visiteur n'attend pas,
   et une panne de Brevo ne gêne jamais le formulaire. L'envoi est fait par envoyer.php (tâche planifiée). */

function cecfp_brevo_dossier(): string {
    return getenv('CECFP_BREVO_DOSSIER') ?: dirname(__DIR__, 3) . '/brevo-liaison';
}

/* Renvoie true si l'adresse est notée. Une même adresse n'est notée qu'une fois. */
function cecfp_brevo_noter($email): bool {
    if (!is_string($email)) return false;
    $email = strtolower(trim($email));
    if (strlen($email) > 254 || !filter_var($email, FILTER_VALIDATE_EMAIL)) return false;
    $attente = cecfp_brevo_dossier() . '/attente';
    if (!is_dir($attente) && !@mkdir($attente, 0700, true) && !is_dir($attente)) return false;
    $fichier = $attente . '/' . sha1($email) . '.json';
    if (is_file($fichier)) return true;
    $tmp = $fichier . '.' . bin2hex(random_bytes(4)) . '.tmp';
    if (@file_put_contents($tmp, json_encode(['email' => $email, 'date' => date('c')])) === false) return false;
    @chmod($tmp, 0600);
    return @rename($tmp, $fichier);
}
