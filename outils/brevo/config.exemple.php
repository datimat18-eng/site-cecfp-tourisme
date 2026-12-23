<?php
/* Modèle. À copier dans ~/brevo-liaison/config.php (droits 600), jamais dans public_html ni dans le dépôt.
   La clé se crée dans Brevo > Settings > SMTP & API > API keys & MCP. */
return [
    'cle'    => '',   // clé Brevo, collée par M. DATI directement sur le serveur
    'liste'  => 3,    // liste « La Lettre CECFP - Abonnés du site »
    'alerte' => '',   // adresse prévenue si la liaison est bloquée plus de 24 h
];
