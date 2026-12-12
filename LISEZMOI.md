# Site cecfp-tourisme.com – dossier privé

Copie de travail du site du Cabinet CECFP. Toute modification enregistrée ici dans `site/` est envoyée
automatiquement sur le serveur (Oxahost) par FTP sécurisé. Plus besoin de cPanel pour mettre le site à jour.

## Ce qu'il y a dedans
- `site/` : les fichiers du site tels qu'ils sont sur le serveur (pages, styles, traductions anglaises).
- `pages/` : pour chaque page (Formations, Emplois, Expertises…), son titre, sa description et son aperçu réseaux sociaux.
- `outils/generer_pages.py` : refait toutes les pages à partir de la page d'accueil, pour qu'elles soient toujours à jour.
- `.github/workflows/envoi-site.yml` : l'envoi automatique.

## Ce qui n'est PAS ici (reste uniquement sur le serveur)
- Les fichiers secrets et les données des visiteurs : `demandes-data/` (demandes, CV, mot de passe de l'espace administrateur, clé de l'assistant), `compteur-data/`.
- Les programmes PHP (formulaires, espace administrateur, assistant) et `.htaccess`.
- Les photos, vidéos et plaquettes déjà en ligne. Une nouvelle photo ajoutée dans `site/` sera envoyée.

## Règles de l'envoi
- Seuls les fichiers ajoutés ou modifiés sont envoyés. Aucun fichier n'est jamais supprimé sur le serveur.
- Retour en arrière : revenir à la version précédente dans GitHub (« Revert »), l'envoi remet l'ancienne version en ligne.
- Accès FTP rangé dans le coffre GitHub (Settings > Secrets and variables > Actions) : `FTP_HOTE`, `FTP_UTILISATEUR`, `FTP_MOT_DE_PASSE`.
  Le compte FTP est créé dans cPanel avec pour dossier `public_html`.
