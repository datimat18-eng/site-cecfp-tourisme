# Liaison site → Brevo : installation

Ce qui change : une adresse inscrite à la newsletter sur le site entre toute seule dans la liste Brevo n° 3, en 10 minutes environ.
Ce qui ne change pas : le formulaire, l'enregistrement dans l'espace administrateur, CECFP 360, l'e-mail de bienvenue.
Seule l'adresse e-mail est transmise à Brevo (comme lors des imports à la main). L'envoi de la Lettre reste décidé par M. DATI.

## Étapes (après « prends la main et installe », Proton VPN actif, cPanel ouvert)
1. Fusionner la branche dans `main` : les fichiers arrivent dans `~/depot-site/outils/brevo/` (hors du site public), sans effet à ce stade.
2. Créer `~/brevo-liaison/config.php` à partir de `config.exemple.php`, droits 600 (dossier 700).
   M. DATI crée la clé dans Brevo (Settings > SMTP & API > API keys & MCP, droits limités aux contacts si proposé ;
   noter la date d'expiration éventuelle) et la colle lui-même dans ce fichier. Ne jamais l'écrire dans une discussion.
3. Contrôle : tâche cron ponctuelle `php ~/depot-site/outils/brevo/envoyer.php --etat >> ~/brevo-liaison/controle.log 2>&1`.
   Attendu : « Brevo répond. Liste n° 3 : … ». Vérifier la version de PHP (7.4 ou plus) et l'extension curl.
4. Tâche cron permanente : `*/10 * * * * php ~/depot-site/outils/brevo/envoyer.php >/dev/null 2>&1`
5. Sauvegarder `public_html/envoi.php` en `envoi.php.sauvegarde-AAAA-MM-JJ`, vérifier la copie, puis ajouter,
   APRÈS les contrôles anti-robots et l'enregistrement de la demande, AVANT la réponse au visiteur :

```php
/* Liaison Brevo : note l'abonné, envoyé ensuite par la tâche planifiée. Ne bloque jamais le formulaire. */
if (($_POST['module'] ?? '') === 'newsletter') {
    try {
        $brevo = dirname(__DIR__) . '/depot-site/outils/brevo/noter.php';
        if (is_file($brevo)) { require_once $brevo; cecfp_brevo_noter($_POST['email'] ?? ''); }
    } catch (Throwable $e) { /* sans effet pour le visiteur */ }
}
```

6. Rattraper les inscrits arrivés depuis le dernier import à la main (23/12/2026, 10 h 07) : copier leurs adresses depuis
   l'espace administrateur dans un fichier texte, puis `envoyer.php --rattraper FICHIER`. Supprimer le fichier ensuite.
7. Essai réel : s'abonner sur le site avec une adresse du Cabinet, attendre 10 minutes, la voir dans la liste n° 3.
   Vérifier aussi un autre formulaire (contact), l'e-mail de bienvenue et CECFP 360.

## Points à lire dans envoi.php avant l'étape 5 (le fichier n'est que sur le serveur)
Nom exact du champ `module`, place des contrôles anti-robots, usage éventuel de `exit` avant la fin.

## Retour en arrière
Remettre `envoi.php.sauvegarde-…` et supprimer la tâche cron. Les adresses déjà envoyées restent dans Brevo. La clé se désactive dans Brevo.

## Suivi
`~/brevo-liaison/journal.log` (adresses masquées), `attente/` (à envoyer), `rejets/` (refusées par Brevo, à corriger).
