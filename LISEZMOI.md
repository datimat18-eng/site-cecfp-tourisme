# Site cecfp-tourisme.com – dossier privé

Copie de travail du site du Cabinet CECFP. Toute modification enregistrée ici dans `site/` est mise en ligne
automatiquement : toutes les 10 minutes, le serveur Oxahost vient chercher la dernière version (clé de lecture seule). Plus besoin de cPanel pour mettre le site à jour.

## Ce qu'il y a dedans
- `site/` : les fichiers du site tels qu'ils sont sur le serveur (pages, styles, traductions anglaises).
- `pages/` : pour chaque page (Formations, Emplois, Expertises…), son titre, sa description et son aperçu réseaux sociaux.
- `outils/generer_pages.py` : refait toutes les pages à partir de la page d'accueil, pour qu'elles soient toujours à jour.
- `outils/deployer.sh` : la mise en ligne, lancée par une tâche planifiée du serveur (journal : ~/depot-site.log).
- `outils/brevo/` : ajoute les abonnés de la newsletter à la liste Brevo (voir INSTALLATION.md). Clé et adresses restent dans ~/brevo-liaison/ sur le serveur.

## Ce qui n'est PAS ici (reste uniquement sur le serveur)
- Les fichiers secrets et les données des visiteurs : `demandes-data/` (demandes, CV, mot de passe de l'espace administrateur, clé de l'assistant), `compteur-data/`.
- Les programmes PHP (formulaires, espace administrateur, assistant) et `.htaccess`.
- Les photos, vidéos et plaquettes déjà en ligne. Une nouvelle photo ajoutée dans `site/` sera envoyée.

## Règles de l'envoi
- Seuls les fichiers ajoutés ou modifiés sont copiés. Aucun fichier n'est jamais supprimé sur le serveur.
- Chaque fichier remplacé est d'abord sauvegardé dans ~/depot-sauvegardes/<date-heure>/ (hors du site public).
- Retour en arrière : revenir à la version précédente dans GitHub (« Revert ») ; elle est remise en ligne dans les 10 minutes.
- Accès : clé ~/.ssh/depot_github sur le serveur ; sa partie publique est déclarée dans GitHub comme clé de déploiement en lecture seule. Aucun mot de passe.

## Mini-site FIFTHA 2027 (`site/fiftha/`, adresse /fiftha/)
- Textes, dates, programme, partenaires : `outils/fiftha/contenu.py`, puis `python3 outils/fiftha/generer.py` (nécessite `pip install qrcode pillow`).
- Affiches et bannières : `node outils/fiftha/visuels.js` (Playwright).
- Photos de la galerie : les déposer dans `outils/fiftha/photos/`, puis relancer `generer.py`.
- Inscriptions : rangées sur le serveur dans `~/fiftha-data/`, hors du site public.
- Espace organisateur `/fiftha/api/admin.php` : créer une fois `~/fiftha-data/admin.txt` contenant un mot de passe d'au moins 12 caractères (chiffré puis supprimé à la première connexion).
- Salle des documents `/fiftha/documents/` : depuis l'espace organisateur, « Documents et codes d'accès ». Le PDF est converti en images dans le navigateur ; l'original n'est pas envoyé. Lecture à l'écran, page marquée au nom du lecteur. Une photo de l'écran reste toujours possible.
- Actualités et revue de presse : à la fin de `outils/fiftha/contenu.py`.
- Vidéos : déposer des `.mp4` dans `outils/fiftha/photos/`. Format H.264 ; image d'attente de même nom (`.jpg`) dans `outils/fiftha/affiches-videos/`. Photos des rendez-vous de l'AMFORHT : liste `SOUVENIRS` dans `generer.py`.
- Plateforme : `admin.php` donne accès au tableau de bord (dont les visiteurs par jour), aux accréditations (badges, certificats, codes personnels B2B), aux intervenants, médias et stands, aux partenaires, sondages et questions.
- Vidéo d'accueil : déposer `accueil.mp4` dans `outils/fiftha/photos/`.
- Dossier de partenariat PDF : `node outils/fiftha/dossier.js`.
- Newsletters et notifications : espace organisateur → « Newsletters et notifications » (préparer, s'envoyer un essai, puis envoyer par lots de 40, 10 lots par heure).
- Espace participant (`/fiftha/espace/`) : billet avec QR code, agenda `.ics`, annonces, certificat après le statut « Présent ».
- Assistant IA : créer `fiftha-data/cle-ia.txt` contenant la clé d'API (console Anthropic, facturée à l'usage ; fixer aussi une limite de dépense dans la console). Supprimer le fichier le désactive. Plafond du site : 300 réponses par jour.
- Logos : `site/fiftha/assets/partenaires/`. Photos des personnalités : `outils/fiftha/portraits/` (noms listés dans `generer.py`).
- Suivi de l'origine des visites : ajouter `?src=nom` aux liens partagés.
