#!/bin/bash
# Mise en ligne du site depuis le dossier privé GitHub, lancée par le serveur (tâche planifiée cPanel, toutes les 10 min).
# - Récupère la dernière version du dossier privé (clé de déploiement en lecture seule, ~/.ssh/depot_github).
# - Copie dans public_html uniquement les fichiers de site/ ajoutés ou modifiés depuis la dernière mise en ligne.
# - Avant d'écraser un fichier, en garde une copie dans ~/depot-sauvegardes/<date-heure>/.
# - Ne supprime jamais rien dans public_html.
set -u
DEPOT="$HOME/depot-site"
CIBLE="$HOME/public_html"
REPERE="$HOME/.depot-site-en-ligne"
cd "$DEPOT" || exit 1
git fetch -q origin main || { echo "$(date '+%F %T') échec de récupération GitHub"; exit 1; }
NOUVEAU=$(git rev-parse origin/main)
ANCIEN=$(cat "$REPERE" 2>/dev/null || true)
[ "$NOUVEAU" = "$ANCIEN" ] && exit 0
git reset -q --hard "$NOUVEAU"
if [ -n "$ANCIEN" ] && git cat-file -e "$ANCIEN^{commit}" 2>/dev/null; then
  LISTE=$(git diff --name-only --diff-filter=AMR "$ANCIEN" "$NOUVEAU" -- site)
else
  LISTE=$(git ls-files site)
fi
SAUV="$HOME/depot-sauvegardes/$(date '+%Y-%m-%d_%H%M%S')"
N=0
while IFS= read -r f; do
  [ -n "$f" ] || continue
  rel="${f#site/}"
  if [ -f "$CIBLE/$rel" ]; then mkdir -p "$SAUV/$(dirname "$rel")" && cp -p "$CIBLE/$rel" "$SAUV/$rel"; fi
  mkdir -p "$CIBLE/$(dirname "$rel")" && cp "$f" "$CIBLE/$rel" && chmod 644 "$CIBLE/$rel" && N=$((N+1))
done <<< "$LISTE"
echo "$NOUVEAU" > "$REPERE"
echo "$(date '+%F %T') version ${NOUVEAU:0:7} mise en ligne : $N fichier(s). Sauvegarde : $SAUV"
