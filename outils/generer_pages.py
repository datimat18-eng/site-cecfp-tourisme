"""Fabrique les pages du site (site/<page>/index.html) à partir de la page d'accueil site/index.html.

Chaque page est une copie de l'accueil dont seules les lignes d'en-tête propres à la page
(titre, description, adresse canonique, aperçu réseaux sociaux, données Google) sont remplacées.
Ces lignes sont rangées dans pages/<page>.json (les « / » du chemin deviennent « __ »).
Usage : python3 outils/generer_pages.py   -> affiche la liste des pages modifiées.
"""
import json, os, re, sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TYPES = [
    ("canonical", re.compile(r'^\s*<link rel="canonical"')),
    ("og:type", re.compile(r'^\s*<meta property="og:type"')),
    ("og:title", re.compile(r'^\s*<meta property="og:title"')),
    ("og:description", re.compile(r'^\s*<meta property="og:description"')),
    ("og:url", re.compile(r'^\s*<meta property="og:url"')),
    ("og:image", re.compile(r'^\s*<meta property="og:image"')),
    ("ld+json", re.compile(r'^\s*<script type="application/ld\+json">')),
    ("title", re.compile(r'^\s*<title>')),
    ("description", re.compile(r'^\s*<meta name="description"')),
]

def type_de(ligne):
    for nom, motif in TYPES:
        if motif.match(ligne):
            return nom
    return None

def main():
    accueil = open(os.path.join(RACINE, "site", "index.html"), encoding="utf-8", newline="").read()
    fin_entete = accueil.index("</head>")
    entete, corps = accueil[:fin_entete], accueil[fin_entete:]
    lignes = entete.split("\n")
    modifiees = []
    dossier = os.path.join(RACINE, "pages")
    for nom_fichier in sorted(os.listdir(dossier)):
        if not nom_fichier.endswith(".json"):
            continue
        meta = json.load(open(os.path.join(dossier, nom_fichier), encoding="utf-8"))
        propres = {}
        for l in meta["entete"]:
            t = type_de(l)
            if t is None or t in propres:
                sys.exit(f"{nom_fichier} : ligne d'en-tête inattendue ou en double : {l[:80]}")
            propres[t] = l
        nouvelles, vus = [], set()
        for l in lignes:
            t = type_de(l)
            if t and t in propres:
                fin = "\r" if l.endswith("\r") else ""
                nouvelles.append(propres[t] + fin)
                vus.add(t)
            else:
                nouvelles.append(l)
        manquants = set(propres) - vus
        if manquants:
            sys.exit(f"{nom_fichier} : l'accueil n'a pas de ligne pour {sorted(manquants)}")
        contenu = "\n".join(nouvelles) + corps
        cible = os.path.join(RACINE, "site", meta["page"], "index.html")
        ancien = open(cible, encoding="utf-8", newline="").read() if os.path.exists(cible) else None
        if ancien != contenu:
            os.makedirs(os.path.dirname(cible), exist_ok=True)
            open(cible, "w", encoding="utf-8", newline="").write(contenu)
            modifiees.append(os.path.relpath(cible, RACINE).replace(os.sep, "/"))
    for m in modifiees:
        print(m)

if __name__ == "__main__":
    main()
