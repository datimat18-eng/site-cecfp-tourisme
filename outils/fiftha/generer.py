#!/usr/bin/env python3
"""Fabrique le mini-site FIFTHA 2027 dans site/fiftha/ (français + anglais).

Tout le contenu (textes, dates, programme, partenaires) est dans contenu.py.
Usage : python3 outils/fiftha/generer.py
Photos : déposer des .jpg/.png dans outils/fiftha/photos/ puis relancer ; elles sont
redimensionnées, corrigées et ajoutées à la galerie de la page « Édition 2026 ».
"""
import hashlib, html, json, os, sys, urllib.parse

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.dont_write_bytecode = True
from contenu import *  # noqa: E402,F403

SITE = os.path.join(os.path.dirname(os.path.dirname(ICI)), "site")
OUT = os.path.join(SITE, "fiftha")
e = lambda s: html.escape(s, quote=True)


def ecrire(chemin, texte):
    p = os.path.join(OUT, chemin)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(texte)


def visuel_accueil(h):
    import shutil
    film = os.path.join(ICI, "photos", "accueil.mp4")
    if os.path.isfile(film):
        os.makedirs(os.path.join(OUT, "assets", "photos"), exist_ok=True)
        shutil.copyfile(film, os.path.join(OUT, "assets", "photos", "accueil.mp4"))
        return f'<video class="afrique" autoplay muted loop playsinline poster="{CHEMIN}assets/img/afrique.jpg" src="{CHEMIN}assets/photos/accueil.mp4"></video>'
    return f'<img class="afrique" src="{CHEMIN}assets/img/afrique.jpg" alt="{h["alt"]}" width="860" height="580" fetchpriority="high">'


def videos():
    """Copie les .mp4 déposés dans photos/ et renvoie leurs noms."""
    import shutil
    src = os.path.join(ICI, "photos")
    sorties = []
    for i, n in enumerate(sorted(f for f in os.listdir(src) if f.lower().endswith(".mp4") and f.lower() != "accueil.mp4"), 1):
        os.makedirs(os.path.join(OUT, "assets", "photos"), exist_ok=True)
        shutil.copyfile(os.path.join(src, n), os.path.join(OUT, "assets", "photos", f"video-{i:02d}.mp4"))
        image = os.path.join(ICI, "affiches-videos", n[:-4] + ".jpg")
        if os.path.isfile(image):
            shutil.copyfile(image, os.path.join(OUT, "assets", "photos", f"video-{i:02d}.jpg"))
        sorties.append(f"video-{i:02d}.mp4")
    return sorties


def photos():
    """Traite les photos déposées (orientation, netteté, contraste) et renvoie leurs noms."""
    src = os.path.join(ICI, "photos")
    noms = sorted(f for f in os.listdir(src) if f.lower().endswith((".jpg", ".jpeg", ".png")))
    if not noms:
        return []
    from PIL import Image, ImageEnhance, ImageFilter, ImageOps
    dest = os.path.join(OUT, "assets", "photos")
    os.makedirs(dest, exist_ok=True)
    sorties = []
    for i, n in enumerate(noms, 1):
        im = ImageOps.exif_transpose(Image.open(os.path.join(src, n))).convert("RGB")
        im.thumbnail((1600, 1600), Image.LANCZOS)
        im = ImageOps.autocontrast(im, cutoff=0.5)
        im = ImageEnhance.Color(im).enhance(1.06).filter(ImageFilter.UnsharpMask(1.2, 60, 3))
        nom = f"photo-{i:02d}.webp"
        im.save(os.path.join(dest, nom), quality=86)  # sans données EXIF (ni position GPS)
        sorties.append(nom)
    return sorties


# ---------------------------------------------------------------- blocs communs
def url(lang, page):
    return BASE + ("en/" if lang == "en" else "") + (page + "/" if page else "")


def lien(lang, page, ancre=""):
    return CHEMIN + ("en/" if lang == "en" else "") + (page + "/" if page else "") + ancre


def a(lang, page, texte, classe="", ancre=""):
    c = f' class="{classe}"' if classe else ""
    return f'<a{c} href="{lien(lang, page, ancre)}">{texte}</a>'


def documents(lang):
    return CHEMIN + "documents/" + ("?lang=en" if lang == "en" else "")


def espace(lang):
    return CHEMIN + "espace/" + ("?lang=en" if lang == "en" else "")


def partage(lang):
    u = urllib.parse.quote(url(lang, ""), safe="")
    t = urllib.parse.quote(T[lang]["partage_texte"], safe="")
    liens = [("WhatsApp", f"https://wa.me/?text={t}%20{u}"),
             ("LinkedIn", f"https://www.linkedin.com/sharing/share-offsite/?url={u}"),
             ("Facebook", f"https://www.facebook.com/sharer/sharer.php?u={u}"),
             ("X", f"https://twitter.com/intent/tweet?text={t}&url={u}"),
             ("E-mail", f"mailto:?subject={t}&body={u}")]
    return '<div class="partage"><span>%s</span>%s</div>' % (
        T[lang]["partager"],
        "".join(f'<a href="{e(h)}" target="_blank" rel="noopener noreferrer">{n}</a>' for n, h in liens))


def agenda_google(lang):
    q = urllib.parse.urlencode({"action": "TEMPLATE", "text": "FIFTHA 2027", "dates": "20270527/20270530",
                                "location": LIEU_COMPLET, "details": url(lang, "")})
    return "https://calendar.google.com/calendar/render?" + q


def jsonld(lang):
    evt = {
        "@context": "https://schema.org", "@type": "BusinessEvent", "name": "FIFTHA 2027",
        "alternateName": T[lang]["nom_long"], "description": T[lang]["meta"]["accueil"][1],
        "startDate": "2027-05-27", "endDate": "2027-05-29",
        "eventStatus": "https://schema.org/EventScheduled",
        "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
        "location": {"@type": "Place", "name": "Hôtel Président", "address": {
            "@type": "PostalAddress", "addressLocality": "Yamoussoukro", "addressCountry": "CI"}},
        "image": [BASE + f"assets/img/og-{lang}.jpg"], "url": url(lang, ""),
        "organizer": [{"@type": "Organization", "name": "AMFORHT", "url": "https://www.amforht.org/"},
                      {"@type": "Organization", "name": "Cabinet CECFP", "url": "https://www.cecfp-tourisme.com/"}],
    }
    return evt


def page(lang, cle, slug, corps, extra_ld=None, noindex=False):
    t = T[lang]
    titre, desc = t["meta"][cle]
    autre = "en" if lang == "fr" else "fr"
    actif = "actualites" if slug.startswith("actualites/") else slug
    nav = "".join(
        f'<li><a href="{lien(lang, s)}"{" aria-current=page" if s == actif else ""}>{t["nav"][k]}</a></li>'
        for k, s in NAV)
    plus = "".join(f'<li><a href="{lien(lang, s)}">{t["nav"][k]}</a></li>' for k, s in NAV_PLUS)
    plus += f'<li><a href="{documents(lang)}">{t["nav"]["documents"]}</a></li>'
    nav += f'<li class="plus"><details><summary>{t["nav"]["plus"]}</summary><ul>{plus}</ul></details></li>'
    nav += f'<li><a href="{espace(lang)}">{t["nav"]["espace"]}</a></li>'
    ld = [jsonld(lang)] + ([extra_ld] if extra_ld else [])
    ld = "".join('<script type="application/ld+json">%s</script>\n' %
                 json.dumps(x, ensure_ascii=False).replace("<", "\\u003c") for x in ld)
    robots = '<meta name="robots" content="noindex">\n' if noindex else ""
    doc = f'''<!DOCTYPE html>
<html lang="{lang}" translate="no">
<head>
<meta charset="utf-8">
<meta name="google" content="notranslate">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(titre)}</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{url(lang, slug)}">
<link rel="alternate" hreflang="fr" href="{url("fr", slug)}">
<link rel="alternate" hreflang="en" href="{url("en", slug)}">
<link rel="alternate" hreflang="x-default" href="{url("fr", slug)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="FIFTHA 2027">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(lang, slug)}">
<meta property="og:image" content="{BASE}assets/img/og-{lang}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0F2D3D">
<link rel="icon" href="{CHEMIN}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{CHEMIN}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{CHEMIN}manifest.webmanifest">
<link rel="stylesheet" href="{CHEMIN}assets/style.css?v={VERSION}">
{ld}<script src="{CHEMIN}assets/app.js?v={VERSION}" defer></script>
</head>
<body>
<a class="saut" href="#contenu">{t["saut"]}</a>
<div class="bandeau">{t["bandeau"]}</div>
<header class="entete">
  <div class="conteneur barre">
    <a class="marque" href="{lien(lang, "")}"><img src="{CHEMIN}assets/img/embleme.webp" alt="" width="52" height="52"><span><b>FIFTHA</b><small>Yamoussoukro 2027</small></span></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="menu">{t["menu"]}</button>
    <nav id="menu" class="menu" aria-label="{t["menu"]}"><ul>{nav}</ul>
      <a class="langue" href="{lien(autre, slug)}" hreflang="{autre}" lang="{autre}">{autre.upper()}</a>
      {a(lang, "inscription", t["inscrire"], "bouton")}
    </nav>
  </div>
</header>
<main id="contenu">
{corps}
</main>
<footer class="pied">
  <div class="conteneur colonnes">
    <div><img class="logo-pied" src="{CHEMIN}assets/img/logo.webp" alt="FIFTHA" width="150" height="158" loading="lazy"></div>
    <div><h2>{t["contact"]}</h2><p>{t["commissariat"]}<br>
      <a href="tel:+2250707650645">+225 07 07 65 06 45</a><br><a href="tel:+2250768260168">+225 07 68 26 01 68</a><br>
      <a href="mailto:info.fiftha@gmail.com">info.fiftha@gmail.com</a><br>
      <a href="https://wa.me/2250707650645" target="_blank" rel="noopener noreferrer">WhatsApp</a></p></div>
    <div><h2>{t["explorer"]}</h2><p>{"<br>".join(a(lang, s, t["nav"][k]) for k, s in NAV + NAV_PLUS)}<br><a href="{documents(lang)}">{t["nav"]["documents"]}</a><br>
      {a(lang, "delegations", t["nav"]["deleg"])}<br><a href="{CHEMIN}en-direct/{"?lang=en" if lang == "en" else ""}">{t["nav"]["direct"]}</a><br>{a(lang, "carte", t["nav"]["carte"])}<br>{a(lang, "jy-serai", t["nav"]["badge"])}<br>{a(lang, "liens", t["nav"]["liens"])}<br>{a(lang, "confidentialite", t["nav"]["confid"])}</p></div>
    <div><h2>{t["porteurs"]}</h2><p><a href="https://www.amforht.org/" target="_blank" rel="noopener noreferrer">AMFORHT</a><br>
      <a href="https://www.cecfp-tourisme.com/">Cabinet CECFP</a></p><p class="petit">{t["patronage"]}</p></div>
  </div>
  <div class="conteneur">{partage(lang)}<p class="petit">© 2027 FIFTHA · {t["maj"]}</p></div>
</footer>
<a class="flottant" href="{lien(lang, "inscription")}">{t["inscrire"]}</a>
</body>
</html>
'''
    ecrire(("en/" if lang == "en" else "") + (slug + "/" if slug else "") + "index.html", doc)


def tete(titre, chapo):
    return f'<section class="tete"><div class="conteneur"><h1>{titre}</h1><p>{chapo}</p></div></section>'


def bloc(contenu, titre="", sur="", classe="", ident=""):
    h = (f'<p class="sur">{sur}</p>' if sur else "") + (f"<h2>{titre}</h2>" if titre else "")
    i = f' id="{ident}"' if ident else ""
    return f'<section class="bloc {classe}"{i}><div class="conteneur">{h}{contenu}</div></section>'


def cartes(liste, classe="trois"):
    return f'<div class="grille {classe}">' + "".join(
        f'<article class="carte"><h3>{t_}</h3><p>{d}</p></article>' for t_, d in liste) + "</div>"


def chiffres(liste):
    return '<ul class="chiffres">' + "".join(
        f'<li><b data-compte="{n}">{n}</b><span>{d}</span></li>' for n, d in liste) + "</ul>"


def programme(lang):
    t = T[lang]
    out = '<div class="grille trois jours">'
    for i, j in enumerate(t["jours"], 1):
        pts = "".join(f"<li>{x}</li>" for x in j["points"])
        out += (f'<article class="carte jour"><img src="{CHEMIN}assets/img/jour{i}.svg" alt="" width="400" height="220" loading="lazy">'
                f'<p class="sur">{j["date"]}</p><h3>{j["titre"]}</h3><ul>{pts}</ul></article>')
    return out + "</div>"


def partenaires(lang):
    return '<ul class="partenaires">' + "".join(
        f"<li><b>{n}</b><span>{r}</span></li>" for n, r in T[lang]["partenaires"]) + "</ul>"


def faq(lang):
    html_ = "".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in T[lang]["faq"])
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}}
        for q, r in T[lang]["faq"]]}
    return html_, ld


# ---------------------------------------------------------------- pages
def accueil(lang):
    t = T[lang]; h = t["accueil"]
    hero = f'''<section class="heros"><div class="conteneur duo">
<div><p class="sur">{h["sur"]}</p><h1>FIFTHA <em>2027</em></h1><p class="theme">{h["theme"]}</p>
<p class="quand"><b>{h["dates"]}</b><br>{h["lieu"]}</p>
<div class="actions">{a(lang, "inscription", t["inscrire"], "bouton")}{a(lang, "inscription", h["devenir"], "bouton clair", "?profil=partenaire")}</div>
<div class="rebours" data-cible="2027-05-27T09:00:00Z" data-fini="{h["fini"]}" aria-label="{h["rebours"]}">
<div><b data-u="j">–</b><span>{h["u"][0]}</span></div><div><b data-u="h">–</b><span>{h["u"][1]}</span></div><div><b data-u="m">–</b><span>{h["u"][2]}</span></div><div><b data-u="s">–</b><span>{h["u"][3]}</span></div></div>
<p class="agenda"><a href="{e(agenda_google(lang))}" target="_blank" rel="noopener noreferrer">{h["google"]}</a> · <a href="{CHEMIN}fiftha-2027.ics" download>{h["ics"]}</a></p></div>
<div class="visuel">{visuel_accueil(h)}</div>
</div></section>'''
    q, ld = faq(lang)
    corps = (hero
             + bloc(chiffres(h["chiffres"]), classe="serre")
             + bloc(f'<p class="grand">{h["bref"]}</p>' + cartes(h["pourquoi"], "quatre"), h["t_pourquoi"], h["s_pourquoi"])
             + bloc(cartes(h["publics"], "trois") , h["t_publics"], h["s_publics"], "teinte")
             + bloc(programme(lang) + f'<p class="centre">{a(lang, "programme", h["voir_prog"], "bouton")}</p>', h["t_prog"], h["s_prog"])
             + invite(lang) + reseau(lang) + patronage(lang) + coulisses(lang) + portraits(lang) + bande_logos(lang)
             + (bloc(f'<blockquote><p>{t["mot"]["texte"][2]}</p><footer>{t["mot"]["signataire"]}, {t["mot"]["qualite"]}</footer></blockquote><p class="centre">{a(lang, "mot-du-commissaire-general", t["mot"]["lire"], "bouton")}</p>', t["mot"]["titre"], "", "teinte") if MOT_VALIDE else "")
             + bloc(cartes_articles(lang) + f'<p class="centre">{a(lang, "actualites", h["voir_actu"], "bouton")}</p>', h["t_actu"])
             + bloc('<ol class="frise">' + "".join(f"<li><b>{d}</b><span>{x}</span></li>" for d, x in t["calendrier"]) + "</ol>", h["t_cal"], "", "sombre")
             + bloc(partenaires(lang) + f'<p class="centre">{a(lang, "partenaires", h["voir_part"], "bouton")}</p>', h["t_part"], h["s_part"])
             + bloc(q, h["t_faq"], "", "teinte", "faq")
             + bloc(f'<p>{h["lettre"]}</p>' + formulaire_lettre(lang), h["t_lettre"], "", "appel"))
    page(lang, "accueil", "", corps, ld)


def page_programme(lang):
    t = T[lang]; p = t["programme"]
    corps = (tete(p["titre"], p["chapo"]) + bloc(programme(lang) + f'<p class="note">{p["note"]}</p>')
             + bloc(cartes(p["dispositif"], "quatre"), p["t_disp"], "", "teinte")
             + bloc("<ol class='liste'>" + "".join(f"<li>{x}</li>" for x in p["objectifs"]) + "</ol>", p["t_obj"])
             + bloc(f'<p>{p["concours"]}</p><p>{a(lang, "inscription", p["b_concours"], "bouton", "?profil=ecole")} {a(lang, "inscription", p["b_interv"], "bouton clair", "?profil=intervenant")}</p>', p["t_concours"], "", "appel"))
    page(lang, "programme", "programme", corps)


def champ(nom, libelle, type_="text", requis=False, pour="", extra=""):
    r = " required" if requis else ""
    s = " *" if requis else ""
    d = f' data-pour="{pour}"' if pour else ""
    if type_ == "textarea":
        saisie = f'<textarea name="{nom}" rows="5" maxlength="2000"{r}></textarea>'
    else:
        saisie = f'<input type="{type_}" name="{nom}" maxlength="150"{r} {extra}>'
    return f'<label{d}><span>{libelle}{s}</span>{saisie}</label>'


def piege():
    return '<p class="piege" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></p><input type="hidden" name="t0" value="">'


def formulaire_lettre(lang):
    t = T[lang]["form"]
    return f'''<form class="formulaire ligne" action="{CHEMIN}api/inscription.php" method="post" data-form>
<input type="hidden" name="profil" value="lettre"><input type="hidden" name="lang" value="{lang}">{piege()}
{champ("nom", t["nom"], requis=True, extra='autocomplete="name"')}{champ("email", t["email"], "email", True, extra='autocomplete="email"')}
<label class="case"><input type="checkbox" name="consentement" value="oui" required><span>{t["consent_lettre"]}</span></label>
<button class="bouton" type="submit">{t["abonner"]}</button><p class="retour" role="status" aria-live="polite" data-ok="{t["ok"]}" data-ko="{t["ko"]}"></p></form>'''


def page_inscription(lang):
    t = T[lang]; f = t["form"]
    options = "".join(f'<option value="{v}">{n}</option>' for v, n in f["profils"])
    jours = "".join(f'<label class="case"><input type="checkbox" name="jours[]" value="{v}"><span>{n}</span></label>'
                    for v, n in zip(("27", "28", "29"), f["jours"]))
    niveaux = "".join(f'<option value="{e(n)}">{n}</option>' for n in f["niveaux"])
    form = f'''<form class="formulaire" action="{CHEMIN}api/inscription.php" method="post" data-form>
<input type="hidden" name="lang" value="{lang}"><input type="hidden" name="source" value="">{piege()}
<label class="large"><span>{f["profil"]} *</span><select name="profil" required>{options}</select></label>
{champ("nom", f["nom"], requis=True, extra='autocomplete="name"')}
{champ("email", f["email"], "email", True, extra='autocomplete="email"')}
{champ("telephone", f["tel"], "tel", True, extra='autocomplete="tel"')}
{champ("organisation", f["org"], extra='autocomplete="organization"')}
{champ("fonction", f["fonction"], extra='autocomplete="organization-title"')}
{champ("pays", f["pays"], requis=True, extra='autocomplete="country-name"')}
{champ("ville", f["ville"], extra='autocomplete="address-level2"')}
<p class="large note" data-pour="adhesion">{f["adhesion_note"]}</p>
<label data-pour="adhesion"><span>{f["categorie"]}</span><select name="categorie"><option value="">—</option>{"".join(f'<option value="{e(x)}">{x}</option>' for x in f["categories"])}</select></label>
<label data-pour="partenaire"><span>{f["niveau"]}</span><select name="niveau"><option value="">—</option>{niveaux}</select></label>
{champ("media", f["media"], pour="presse")}
{champ("sujet", f["sujet"], pour="intervenant")}
{champ("candidats", f["candidats"], "number", pour="ecole", extra='min="1" max="50"')}
{champ("passeport", f["passeport"], pour="invitation")}
{champ("personnes", f["personnes"], "number", pour="delegation transfert audience", extra='min="1" max="200"')}
{champ("arrivee", f["arrivee"], "datetime-local", pour="transfert delegation")}
{champ("vol", f["vol"], pour="transfert delegation")}
<label data-pour="participant invitation presse"><span>{f["pass"]}</span><select name="pass"><option value="">—</option>{"".join(f'<option value="{k}">{n}</option>' for k, n, d in t["billet"]["pass"])}</select></label>
<label data-pour="exposant"><span>{f["stand"]}</span><select name="stand"><option value="">—</option>{"".join(f"<option>{i}</option>" for i in range(1, 61))}</select></label>
<fieldset class="large" data-pour="exposant"><legend>{f["t_services"]}</legend>{"".join(f'<label class="case"><input type="checkbox" name="services[]" value="{k}"><span>{n}</span></label>' for k, n in f["services"])}</fieldset>
<label data-pour="satisfaction"><span>{f["note"]}</span><select name="note"><option value="">—</option><option>5</option><option>4</option><option>3</option><option>2</option><option>1</option></select></label>
<label data-pour="participant"><span>{f["sexe"]}</span><select name="sexe"><option value="">—</option>{"".join(f"<option>{x}</option>" for x in f["sexes"])}</select></label>
<label><span>{f["connu"]}</span><select name="connu"><option value="">—</option>{"".join(f"<option>{x}</option>" for x in f["canaux"])}</select></label>
<fieldset class="large" data-pour="participant"><legend>{f["t_jours"]}</legend>{jours}</fieldset>
<div class="large">{champ("message", f["message"], "textarea")}</div>
<label class="case large"><input type="checkbox" name="consentement" value="oui" required><span>{f["consent"]} {a(lang, "confidentialite", t["nav"]["confid"])}.</span></label>
<label class="case large"><input type="checkbox" name="image" value="oui"><span>{f["image"]}</span></label>
<label class="case large"><input type="checkbox" name="whatsapp" value="oui"><span>{f["whatsapp"]}</span></label>
<div class="large"><button class="bouton" type="submit">{f["envoyer"]}</button><p class="retour" role="status" aria-live="polite" data-ok="{f["ok"]}" data-ko="{f["ko"]}"></p></div>
</form>'''
    p = t["inscription"]
    page(lang, "inscription", "inscription", tete(p["titre"], p["chapo"]) + bloc(form + f'<p class="note">{p["note"]}</p>', classe="etroit"))
    merci = tete(p["merci"], p["merci_t"]) + bloc(f'<p class="centre">{a(lang, "", p["retour"], "bouton")} {a(lang, "jy-serai", t["nav"]["badge"], "bouton clair")}</p>' + partage(lang))
    page(lang, "inscription", "merci", merci, noindex=True)


def page_partenaires(lang):
    t = T[lang]; p = t["pp"]
    offres = '<div class="grille trois">' + "".join(
        f'<article class="carte offre"><h3>{n}</h3><p>{d}</p>{a(lang, "inscription", p["choisir"], "bouton petitb", "?profil=partenaire&niveau=" + urllib.parse.quote(v))}</article>'
        for (n, d), v in zip(p["offres"], t["form"]["niveaux"])) + "</div>"
    code = (f'<a href="{url(lang, "")}?src=badge-partenaire"><img src="{BASE}assets/kit/banniere-{lang}.png" '
            f'alt="FIFTHA 2027 – Yamoussoukro, 27-29 mai 2027" width="728" height="180"></a>')
    kit = (f'<p>{p["kit"]}</p><img class="apercu" src="{CHEMIN}assets/kit/banniere-{lang}.png" alt="FIFTHA 2027" width="728" height="180" loading="lazy">'
           f'<pre id="code-banniere">{e(code)}</pre><button class="bouton" type="button" data-copier="code-banniere" data-ok="{p["copie"]}">{p["copier"]}</button>')
    dossier = (f'<p class="centre"><a class="bouton" href="{CHEMIN}assets/kit/dossier-partenariat-{lang}.pdf" download>{p["dossier"]}</a> '
               f'{a(lang, "inscription", p["interet"], "bouton clair", "?profil=partenaire")} '
               f'<a class="bouton clair" href="{CHEMIN}reseau/{"?lang=en" if lang == "en" else ""}">{p["fiches"]}</a></p>')
    corps = (tete(p["titre"], p["chapo"]) + bande_logos(lang) + adhesion(lang) + bloc(cartes(p["raisons"], "trois") + dossier) + bloc(offres + f'<p class="note">{p["montants"]}</p>', p["t_offres"], "", "teinte")
             + bloc(partenaires(lang), t["accueil"]["t_part"]) + bloc(kit, p["t_kit"], "", "teinte"))
    page(lang, "partenaires", "partenaires", corps)


def page_bilan(lang, galerie, films):
    p = T[lang]["bilan"]
    g = ""
    if galerie:
        g = bloc('<div class="galerie">' + "".join(
            f'<a href="{CHEMIN}assets/photos/{n}" data-zoom><img src="{CHEMIN}assets/photos/{n}" alt="FIFTHA 2026" loading="lazy"></a>'
            for n in galerie) + "</div>", p["t_galerie"])
    if films:
        g += bloc('<div class="grille trois">' + "".join(
            f'<figure><video controls preload="none" playsinline poster="{CHEMIN}assets/photos/{n[:-4]}.jpg" src="{CHEMIN}assets/photos/{n}"></video>'
            f'<figcaption>{p["video_legende"]}</figcaption></figure>' for n in films)
            + "</div>", p["t_videos"])
    # Affiches officielles déjà en ligne sur le site du Cabinet (dossier /assets/).
    affiches = '<div class="grille quatre">' + "".join(
        f'<figure class="carte"><a href="/assets/affiche-fiftha-2026-{k}.jpg"><img src="/assets/affiche-fiftha-2026-{k}.jpg" '
        f'alt="{p["t_affiches"]} FIFTHA 2026" width="{w}" height="{h}" loading="lazy"></a></figure>'
        for k, w, h in (("theme", 1200, 1200), ("b", 853, 1280), ("c", 1200, 800), ("a", 933, 1400))) + "</div>"
    corps = (tete(p["titre"], p["chapo"]) + bloc(chiffres(p["chiffres"]) + f'<p class="centre">{p["pays"]}</p>', classe="serre")
             + bloc(affiches, p["t_affiches"]) + g + bloc(cartes(p["journees"]), p["t_jours"])
             + bloc(cartes(p["panels"]), p["t_panels"], "", "teinte")
             + bloc(cartes(p["reco"], "quatre"), p["t_reco"])
             + bloc(f'<blockquote><p>{p["citation"]}</p><footer>{p["auteur"]}</footer></blockquote>', classe="sombre"))
    page(lang, "bilan", "edition-2026", corps)


def page_infos(lang):
    p = T[lang]["infos"]
    carte = "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(LIEU_COMPLET)
    corps = (tete(p["titre"], p["chapo"])
             + bloc(f'<img class="large-img" src="{CHEMIN}assets/img/yamoussoukro.svg" alt="{p["alt"]}" width="1200" height="420">' + cartes(p["cartes"])
                    + f'<p class="centre"><a class="bouton" href="{e(carte)}" target="_blank" rel="noopener noreferrer">{p["carte"]}</a> {a(lang, "inscription", p["visa_b"], "bouton clair", "?profil=invitation")}</p>'))
    page(lang, "infos", "infos-pratiques", corps)


def page_presse(lang):
    t = T[lang]; p = t["presse"]
    visuels = [("afrique", 1080, 1350), ("salle", 1080, 1350), ("affiche", 1080, 1350), ("carre", 1080, 1080), ("story", 1080, 1920), ("banniere", 728, 180)]
    kit = '<div class="grille quatre">' + "".join(
        f'<figure class="carte"><img src="{CHEMIN}assets/kit/{n}-{lang}.png" alt="{p["visuels"][i]}" width="{w}" height="{h}" loading="lazy">'
        f'<figcaption>{p["visuels"][i]}<br><a href="{CHEMIN}assets/kit/{n}-{lang}.png" download>{p["telecharger"]}</a></figcaption></figure>'
        for i, (n, w, h) in enumerate(visuels)) + "</div>"
    corps = (tete(p["titre"], p["chapo"]) + bloc(f'<p class="grand">{p["communique"]}</p>', p["t_comm"])
             + bloc(kit + f'<p><a href="{CHEMIN}assets/img/logo.png" download>{p["logo"]}</a></p>', p["t_kit"], "", "teinte")
             + bloc(f'<p class="centre">{a(lang, "inscription", p["accred"], "bouton", "?profil=presse")}</p>'))
    page(lang, "presse", "presse", corps)


def page_badge(lang):
    p = T[lang]["badge"]
    corps = tete(p["titre"], p["chapo"]) + bloc(f'''<div class="duo badge" data-badge data-lang="{lang}" data-logo="{CHEMIN}assets/img/logo.png" data-titre="{p["visuel"]}" data-dates="{p["dates"]}" data-adresse="{url(lang, "").replace("https://www.", "").rstrip("/")}">
<div class="formulaire"><label class="large"><span>{p["nom"]}</span><input type="text" id="b-nom" maxlength="32"></label>
<label class="large"><span>{p["role"]}</span><input type="text" id="b-role" maxlength="40"></label>
<label class="large"><span>{p["photo"]}</span><input type="file" id="b-photo" accept="image/*"></label>
<div class="large"><button class="bouton" type="button" id="b-dl">{p["telecharger"]}</button> <button class="bouton clair" type="button" id="b-share" hidden>{p["partager"]}</button></div>
<p class="note large">{p["prive"]}</p></div>
<canvas id="b-canvas" width="1080" height="1080" aria-label="{p["titre"]}"></canvas></div>{partage(lang)}''')
    page(lang, "badge", "jy-serai", corps)


def page_liens(lang):
    t = T[lang]; p = t["liens"]
    items = [(p["l"][0], "inscription", ""), (p["l"][1], "programme", ""), (p["l"][2], "jy-serai", ""),
             (p["l"][3], "inscription", "?profil=partenaire"), (p["l"][4], "inscription", "?profil=ecole"),
             (p["l"][5], "edition-2026", ""), (p["l"][6], "infos-pratiques", "")]
    corps = tete("FIFTHA 2027", p["chapo"]) + bloc(
        '<div class="pile">' + "".join(a(lang, s, n, "bouton", q) for n, s, q in items)
        + f'<a class="bouton clair" href="https://wa.me/2250707650645" target="_blank" rel="noopener noreferrer">WhatsApp</a></div>'
        + f'<p class="centre"><img class="qr" src="{CHEMIN}assets/img/qr.svg" alt="{p["qr"]}" width="220" height="220"><br>{p["qr"]}</p>'
        + partage(lang), classe="etroit")
    page(lang, "liens", "liens", corps)


def page_confid(lang):
    p = T[lang]["confid"]
    corps = tete(p["titre"], p["chapo"]) + bloc("".join(f"<h3>{t_}</h3><p>{d}</p>" for t_, d in p["sections"]), classe="etroit")
    page(lang, "confid", "confidentialite", corps)


def cartes_articles(lang):
    p = T[lang]["actu"]
    return '<div class="grille trois">' + "".join(
        f'<article class="carte article"><p class="sur">{x["date"]}</p><h3>{x["titre"]}</h3><p>{x["chapo"]}</p>'
        f'{a(lang, "actualites/" + x["slug"], p["lire"], "bouton petitb")}</article>' for x in p["articles"]) + "</div>"


def pages_actualites(lang):
    p = T[lang]["actu"]
    revue = '<ul class="revue">' + "".join(
        f'<li><p class="sur">{m} · {d}</p><h3>{titre}</h3><p>{resume}</p>'
        + (f'<a href="{e(u)}" target="_blank" rel="noopener noreferrer">{p["voir"]}</a>' if u else "") + "</li>"
        for m, d, titre, resume, u in p["revue"]) + "</ul>"
    corps = (tete(p["titre"], p["chapo"]) + bloc(cartes_articles(lang))
             + bloc(revue + f'<p class="note">{p["envoyer"]}</p>', p["t_revue"], "", "teinte"))
    page(lang, "actu", "actualites", corps)
    for x in p["articles"]:
        texte = "".join(f"<p>{par}</p>" for par in x["texte"])
        corps = (tete(x["titre"], x["chapo"]) + bloc(f'<p class="sur">{x["date"]} · {p["auteur"]}</p>{texte}'
                 + partage(lang) + f'<p class="centre">{a(lang, "actualites", p["retour"], "bouton clair")}</p>', classe="etroit"))
        ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": x["titre"],
              "datePublished": x["iso"], "image": [BASE + f"assets/img/og-{lang}.jpg"],
              "author": {"@type": "Organization", "name": "FIFTHA"}}
        page(lang, "actu", "actualites/" + x["slug"], corps, ld)


def page_delegations(lang):
    p = T[lang]["deleg"]
    boutons = "".join(a(lang, "inscription", n, "bouton", "?profil=" + v) + " " for n, v in p["boutons"])
    corps = tete(p["titre"], p["chapo"]) + bloc(cartes(p["services"]) + f'<p class="centre">{boutons}</p><p class="note">{p["note"]}</p>')
    page(lang, "deleg", "delegations", corps)


def page_carte(lang):
    p = T[lang]["carte"]
    champs_ = "".join(f'<label class="large"><span>{n}</span><input type="{t_}" name="{k}" maxlength="80"></label>'
                      for k, n, t_ in zip(("nom", "org", "role", "tel", "email"), p["champs"], ("text", "text", "text", "tel", "email")))
    corps = tete(p["titre"], p["chapo"]) + bloc(
        f'<div class="duo"><form class="formulaire" id="carte-visite">{champs_}</form><div class="centre"><div id="carte-qr"></div><p class="note">{p["note"]}</p></div></div>'
        f'<script src="{CHEMIN}assets/vendor/qrcode.js" defer></script><script src="{CHEMIN}assets/outils.js" defer></script>')
    page(lang, "carte", "carte", corps)


def assistant(lang):
    p = T[lang]["assistant"]
    rep = [{"mots": m.split(), "texte": t_, "lien": lien(lang, s, q) if s is not None else ""} for m, t_, s, q in p["reponses"]]
    ecrire(f"assets/assistant-{lang}.json", json.dumps({"bonjour": p["bonjour"], "reponses": rep,
           "defaut": {"texte": p["defaut"], "lien": lien(lang, "inscription", "?profil=contact")}}, ensure_ascii=False))


LOGOS = [("Ministère du Tourisme et des Loisirs de Côte d'Ivoire", "ministere-tourisme.png", "petit"), ("AMFORHT", "amforht.webp", ""), ("ONU Tourisme", "onu-tourisme.webp", ""), ("Région Île-de-France", "ile-de-france.svg", ""),
         ("Université Sorbonne Paris Nord", "sorbonne.png", "fonce")]
# Photos : déposer le fichier (même nom, .jpg ou .png) dans outils/fiftha/portraits/ pour l'afficher.
PORTRAITS = [("president-amforht", "M. Abderrahmane BELGAT", "Président de l'AMFORHT", "President of AMFORHT"),
             ("secretaire-general-amforht", "M. Djibril FOFANA", "Secrétaire Général de l'AMFORHT", "Secretary General of AMFORHT"),
             ("ministre-tourisme", "M. Siandou FOFANA", "Ministre du Tourisme et des Loisirs", "Minister of Tourism and Leisure"),
             ("secretaire-generale-onu-tourisme", "Mme Shaikha AL NUWAIS", "Secrétaire Générale d'ONU Tourisme", "Secretary-General of UN Tourism")]


def invite(lang):
    import shutil
    fr = lang == "fr"
    photo = ""
    for ext in ("jpg", "png"):
        src = os.path.join(ICI, "portraits", "francesco-frangialli." + ext)
        if os.path.isfile(src):
            os.makedirs(os.path.join(OUT, "assets", "portraits"), exist_ok=True)
            shutil.copyfile(src, os.path.join(OUT, "assets", "portraits", "francesco-frangialli." + ext))
            legende = "M. Francesco FRANGIALLI avec le Commissaire Général du FIFTHA" if fr else "Mr Francesco FRANGIALLI with the FIFTHA General Commissioner"
            photo = f'<img class="duo" src="{CHEMIN}assets/portraits/francesco-frangialli.{ext}" alt="{legende}"><p class="note">{legende}</p>'
            break
    role = "Ancien Secrétaire Général de l'Organisation mondiale du tourisme (OMT)" if fr else "Former Secretary-General of the World Tourism Organization (UNWTO)"
    carte_ = f'<figure class="carte invite">{photo}<figcaption><b>M. Francesco FRANGIALLI</b><br>{role}</figcaption></figure>'
    return bloc(carte_, "Invité d'honneur" if fr else "Guest of honour")


def coulisses(lang):
    """Les trois premières photos de la galerie, pour animer l'accueil."""
    dossier = os.path.join(OUT, "assets", "photos")
    noms = sorted(os.listdir(dossier))[1:4] if os.path.isdir(dossier) else []
    if not noms:
        return ""
    fr = lang == "fr"
    alt = "Réunion de préparation avec l'AMFORHT" if fr else "Preparatory meeting with AMFORHT"
    imgs = "".join(f'<img src="{CHEMIN}assets/photos/{n}" alt="{alt}" loading="lazy">' for n in noms)
    suite = f'<p><a href="{lien(lang, "edition-2026")}">{"Toutes les photos" if fr else "All photos"} →</a></p>'
    return bloc(f'<div class="galerie">{imgs}</div>{suite}', "La préparation en images" if fr else "Behind the scenes")


RESEAU = [
    ("reseau-1", "Les métiers de demain, aux 50 ans de l'AMFORHT", "Tomorrow's professions, at the AMFORHT 50th anniversary"),
    ("reseau-2", "La Côte d'Ivoire parmi les nations, Paris", "Côte d'Ivoire among the nations, Paris"),
    ("reseau-3", "Avec M. Taleb RIFAI, ancien Secrétaire Général de l'OMT", "With Mr Taleb RIFAI, former UNWTO Secretary-General"),
    ("reseau-4", "L'AMFORHT réunie à l'Institut Lyfe, Lyon", "AMFORHT gathered at Institut Lyfe, Lyon"),
    ("reseau-5", "À l'assemblée générale de l'AMFORHT", "At the AMFORHT General Assembly"),
    ("reseau-6", "Rencontres professionnelles à EquipHotel Paris", "Professional meetings at EquipHotel Paris"),
]


def reseau(lang):
    """Bande d'images de l'accueil : le réseau international du FIFTHA."""
    import shutil
    n = 1 if lang == "fr" else 2
    os.makedirs(os.path.join(OUT, "assets", "portraits"), exist_ok=True)
    figs = ""
    for item in RESEAU:
        src = os.path.join(ICI, "portraits", item[0] + ".jpg")
        if not os.path.isfile(src):
            continue
        shutil.copyfile(src, os.path.join(OUT, "assets", "portraits", item[0] + ".jpg"))
        figs += (f'<figure><img src="{CHEMIN}assets/portraits/{item[0]}.jpg" alt="{item[n]}" loading="lazy" width="960" height="720">'
                 f'<figcaption>{item[n]}</figcaption></figure>')
    return bloc(f'<div class="reseau">{figs}</div>', "Un réseau international" if lang == "fr" else "An international network") if figs else ""


# Rendez-vous de l'AMFORHT : (titre, lieu et date, [(photo, légende)]), en français puis en anglais.
SOUVENIRS = [
    (("Les 50 ans de l'AMFORHT", "50 years of AMFORHT"),
     ("Colloque du 15 mars 2019 à l'Hôtel de Lassay, Assemblée nationale, Paris.",
      "Symposium of 15 March 2019 at the Hôtel de Lassay, National Assembly, Paris."),
     [("amforht50-tribune", "M. Abderrahmane BELGAT, Président de l'AMFORHT, à la tribune.",
       "Mr Abderrahmane BELGAT, President of AMFORHT, at the lectern."),
      ("amforht50-drapeaux", "M. Abderrahmane BELGAT et le Commissaire Général du FIFTHA devant les drapeaux.",
       "Mr Abderrahmane BELGAT and the FIFTHA Commissioner General beside the flags."),
      ("amforht50-francois", "M. Philippe FRANÇOIS, ancien Président de l'AMFORHT, à la tribune.",
       "Mr Philippe FRANÇOIS, former President of AMFORHT, at the lectern."),
      ("amforht50-francois-cg", "M. Philippe FRANÇOIS et le Commissaire Général du FIFTHA.",
       "Mr Philippe FRANÇOIS and the FIFTHA Commissioner General."),
      ("amforht50-rifai", "M. Taleb RIFAI, ancien Secrétaire Général de l'OMT, à la tribune.",
       "Mr Taleb RIFAI, former UNWTO Secretary-General, at the lectern."),
      ("amforht50-rifai-cg", "M. Taleb RIFAI et le Commissaire Général du FIFTHA.",
       "Mr Taleb RIFAI and the FIFTHA Commissioner General."),
      ("amforht50-eleves", "Les élèves d'une école hôtelière réunis devant les drapeaux.",
       "Hospitality school students gathered in front of the flags.")]),
    (("EquipHotel Paris 2018", "EquipHotel Paris 2018"),
     ("Salon EquipHotel, Paris, novembre 2018.", "EquipHotel trade show, Paris, November 2018."),
     [("equiphotel", "M. Philippe FRANÇOIS et le Commissaire Général du FIFTHA.",
       "Mr Philippe FRANÇOIS and the FIFTHA Commissioner General.")]),
    (("L'AMFORHT à l'Institut Lyfe", "AMFORHT at Institut Lyfe"),
     ("Assemblée générale à l'Institut Lyfe (ex-Institut Paul Bocuse), Lyon.",
      "General Assembly at Institut Lyfe (formerly Institut Paul Bocuse), Lyon."),
     [("lyfe-groupe", "Les participants à l'Institut Lyfe.", "Participants at Institut Lyfe."),
      ("lyfe-cuisine", "L'accueil par les étudiants et les chefs de l'Institut.",
       "Welcome by the Institute's students and chefs.")]),
]


PHOTOS_INVITE = [
    (("L'invité d'honneur en images", "Our guest of honour in pictures"),
     ("M. Francesco FRANGIALLI, ancien Secrétaire Général de l'OMT.", "Mr Francesco FRANGIALLI, former UNWTO Secretary-General."),
     [("frangialli-2019", "Au colloque des 50 ans de l'AMFORHT, Paris, mars 2019.", "At the AMFORHT 50th anniversary symposium, Paris, March 2019."),
      ("frangialli-2023", "À la tribune, Lyon, novembre 2023.", "At the lectern, Lyon, November 2023.")]),
]


def souvenirs(lang, liste_=None):
    import shutil
    n = 0 if lang == "fr" else 1
    sortie = ""
    os.makedirs(os.path.join(OUT, "assets", "portraits"), exist_ok=True)
    for titre, lieu, photos_ in liste_ or SOUVENIRS:
        figs = ""
        for nom, *legendes in photos_:
            src = os.path.join(ICI, "portraits", nom + ".jpg")
            if not os.path.isfile(src):
                continue
            shutil.copyfile(src, os.path.join(OUT, "assets", "portraits", nom + ".jpg"))
            leg = legendes[n]
            figs += f'<figure><img src="{CHEMIN}assets/portraits/{nom}.jpg" alt="{leg}" loading="lazy"><figcaption>{leg}</figcaption></figure>'
        if figs:
            sortie += bloc(f'<p class="centre">{lieu[n]}</p><div class="duo">{figs}</div>', titre[n])
    return sortie


def adhesion(lang):
    p = T[lang]["adhesion"]
    return bloc(f'<p class="centre">{p["texte"]}</p><p class="centre">{a(lang, "inscription", p["bouton"], "bouton", "?profil=adhesion")}</p>', p["titre"], "", "teinte")


def patronage(lang):
    import shutil
    src = os.path.join(ICI, "portraits", "patronage.jpg")
    if not os.path.isfile(src):
        return ""
    os.makedirs(os.path.join(OUT, "assets", "portraits"), exist_ok=True)
    shutil.copyfile(src, os.path.join(OUT, "assets", "portraits", "patronage.jpg"))
    fr = lang == "fr"
    legende = ("À l'Hôtel Président de Yamoussoukro : M. Siandou FOFANA, Ministre du Tourisme et des Loisirs, et M. Djibril FOFANA, "
               "Secrétaire Général de l'AMFORHT, lors des échanges sur le patronage de la première édition du FIFTHA.") if fr else (
               "At the Hôtel Président in Yamoussoukro: Mr Siandou FOFANA, Minister of Tourism and Leisure, and Mr Djibril FOFANA, "
               "Secretary General of AMFORHT, discussing patronage of the first FIFTHA.")
    figure = f'<figure class="carte invite"><img class="duo" src="{CHEMIN}assets/portraits/patronage.jpg" alt="{legende}" loading="lazy"><figcaption>{legende}</figcaption></figure>'
    return bloc(figure, "Le patronage du Ministère" if fr else "Ministry patronage")


def bande_logos(lang):
    liste = "".join(f'<li class="{c}"><img src="{CHEMIN}assets/partenaires/{f}" alt="{n}" loading="lazy"></li>' for n, f, c in LOGOS)
    return bloc(f'<ul class="logos">{liste}</ul>', "Ils accompagnent le FIFTHA" if lang == "fr" else "Supporting FIFTHA")


def portraits(lang):
    import shutil
    cartes_ = ""
    for nom, qui, fr, en in PORTRAITS:
        for ext in ("jpg", "png"):
            src = os.path.join(ICI, "portraits", f"{nom}.{ext}")
            if os.path.isfile(src):
                os.makedirs(os.path.join(OUT, "assets", "portraits"), exist_ok=True)
                shutil.copyfile(src, os.path.join(OUT, "assets", "portraits", f"{nom}.{ext}"))
                cartes_ += f'<figure class="carte"><img class="portrait" src="{CHEMIN}assets/portraits/{nom}.{ext}" alt="{qui}" loading="lazy"><figcaption><b>{qui}</b><br>{fr if lang == "fr" else en}</figcaption></figure>'
                break
    if not cartes_:
        return ""
    return bloc(f'<div class="grille trois">{cartes_}</div>', "Personnalités" if lang == "fr" else "Leaders", "", "teinte")


def faits():
    """Ce que l'assistant IA a le droit de dire : uniquement des contenus déjà publiés."""
    t = T["fr"]
    lignes = [t["projet"]["chapo"], "Patronage : Ministre du Tourisme et des Loisirs. Porteurs : AMFORHT et Cabinet CECFP."]
    for titre, v in t["projet"]["blocs"]:
        lignes.append(titre + " : " + " ".join(f"{a_} : {b_}" for a_, b_ in v))
    lignes += [r[1] for r in t["assistant"]["reponses"]]
    lignes.append("Pass : " + " ; ".join(f"{n} ({d})" for k, n, d in t["billet"]["pass"]) + " " + t["billet"]["note"])
    lignes.append("Pages du site : https://www.cecfp-tourisme.com/fiftha/ (inscription/, programme/, partenaires/, infos-pratiques/, presse/).")
    ecrire("api/faits.txt", "\n".join(lignes))


def pages_rubriques(lang):
    t = T[lang]
    b = t["billet"]
    passes = '<div class="grille trois">' + "".join(
        f'<article class="carte"><h3>{n}</h3><p>{d}</p>'
        + a(lang, "inscription", b["demander"], "bouton petitb", f"?profil={dict(presse='presse', exposant='exposant', officiel='invitation').get(k, 'participant')}&pass={k}")
        + "</article>" for k, n, d in b["pass"]) + "</div>"
    page(lang, "billet", "billetterie", tete(b["titre"], b["chapo"]) + bloc(passes + f'<p class="note">{b["note"]}</p>'))

    x = t["expo"]
    plan = '<div class="plan" data-liste="stands">' + "".join(
        f'<a data-stand="{i}" href="{lien(lang, "inscription", "?profil=exposant&stand=" + str(i))}">{i}</a>' for i in range(1, 61)) + "</div>"
    page(lang, "expo", "exposition", tete(x["titre"], x["chapo"]) + bloc(cartes(x["espaces"]), x["t_espaces"])
         + bloc(plan + f'<p class="note">{x["note"]}</p><p class="centre">{a(lang, "inscription", x["reserver"], "bouton", "?profil=exposant")} '
                f'<a class="bouton clair" href="{CHEMIN}reseau/{"?lang=en" if lang == "en" else ""}">{x["catalogue"]}</a></p>', x["t_plan"], "", "teinte"))

    q = t["b2b"]
    page(lang, "b2b", "b2b", tete(q["titre"], q["chapo"]) + bloc(cartes(q["etapes"]) +
         f'<p class="centre">{a(lang, "inscription", q["inscrire"], "bouton", "?profil=participant&pass=premium")} <a class="bouton clair" href="{espace(lang)}">{t["nav"]["espace"]}</a></p>'))

    def liste(cats, p_):
        noms = e(json.dumps(p_["noms"], ensure_ascii=False))
        return f'<div class="grille trois" data-liste="publications" data-cat="{cats}" data-noms="{noms}" data-ouvrir="{p_["ouvrir"]}"><p>{p_["vide"]}</p></div>'

    m = t["medias"]
    corps = tete(m["titre"], m["chapo"]) + "".join(
        bloc(liste(cats, m), titre, "", "teinte" if i % 2 else "") for i, (titre, cats) in enumerate(m["sections"]))
    corps += bloc(f'<p class="centre">{a(lang, "presse", t["nav"]["presse"], "bouton")} {a(lang, "inscription", m["accred"], "bouton clair", "?profil=presse")} {a(lang, "edition-2026", m["photos"], "bouton clair")}</p>')
    page(lang, "medias", "medias", corps)

    i_ = t["inter"]
    page(lang, "inter", "intervenants", tete(i_["titre"], i_["chapo"]) + bloc(
        f'<div class="grille trois" data-liste="intervenants"><p>{i_["vide"]}</p></div><p class="centre">{a(lang, "inscription", i_["proposer"], "bouton", "?profil=intervenant")}</p>')
         + invite(lang) + souvenirs(lang, PHOTOS_INVITE))

    pj = t["projet"]
    corps = tete(pj["titre"], pj["chapo"]) + "".join(bloc(cartes(v), titre, "", "teinte" if i % 2 else "") for i, (titre, v) in enumerate(pj["blocs"]))
    corps += bloc('<p class="centre">' + " ".join(a(lang, s_, n, "bouton") for n, s_ in zip(pj["boutons"], ("programme", "edition-2026", "partenaires"))) + "</p>")
    page(lang, "projet", "projet-2027", corps)
    if MOT_VALIDE:
        mt = t["mot"]
        page(lang, "mot", "mot-du-commissaire-general", tete(mt["titre"], mt["chapo"]) + bloc(
            "".join(f"<p>{x}</p>" for x in mt["texte"]) + f'<p><b>{mt["signataire"]}</b><br>{mt["qualite"]}</p>', classe="etroit"))

    for cle, slug in (("apropos", "a-propos"), ("invest", "investissement"), ("gastro", "gastronomie"), ("emploi", "emploi-formation")):
        p = t[cle]
        corps = tete(p["titre"], p["chapo"]) + bloc(cartes(p["points"]))
        if cle == "emploi":
            corps += bloc(liste("emploi", t["medias"]), p["t_offres"], "", "teinte")
        if cle == "apropos":
            corps += adhesion(lang) + souvenirs(lang)
        corps += bloc(f'<p class="centre">' + " ".join(a(lang, "inscription", n, "bouton", "?profil=" + v) for n, v in p["boutons"]) + "</p>")
        page(lang, cle, slug, corps)


# ---------------------------------------------------------------- fichiers annexes
def annexes():
    slugs = ["projet-2027"] + (["mot-du-commissaire-general"] if MOT_VALIDE else []) + ["billetterie", "exposition", "b2b", "medias", "intervenants", "a-propos", "investissement", "gastronomie", "emploi-formation", "delegations", "carte", "", "programme", "inscription", "partenaires", "edition-2026", "infos-pratiques", "presse", "jy-serai", "liens", "confidentialite", "actualites"]
    slugs += ["actualites/" + x["slug"] for x in FR["actu"]["articles"]]
    urls = "".join(
        f'  <url><loc>{url(l, s)}</loc>'
        f'<xhtml:link rel="alternate" hreflang="fr" href="{url("fr", s)}"/>'
        f'<xhtml:link rel="alternate" hreflang="en" href="{url("en", s)}"/></url>\n'
        for s in slugs for l in ("fr", "en"))
    ecrire("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n")
    ics = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//FIFTHA//2027//FR", "BEGIN:VEVENT", "UID:fiftha-2027@cecfp-tourisme.com",
           "DTSTAMP:20270102T000000Z", "DTSTART;VALUE=DATE:20270527", "DTEND;VALUE=DATE:20270530", "SUMMARY:FIFTHA 2027",
           "LOCATION:" + LIEU_COMPLET.replace(",", "\\,"), "URL:" + BASE, "END:VEVENT", "END:VCALENDAR"]
    ecrire("fiftha-2027.ics", "\r\n".join(ics) + "\r\n")
    ecrire("manifest.webmanifest", json.dumps({
        "name": "FIFTHA 2027", "short_name": "FIFTHA", "start_url": CHEMIN, "scope": CHEMIN, "display": "standalone",
        "background_color": "#ffffff", "theme_color": "#0F2D3D", "lang": "fr",
        "icons": [{"src": f"{CHEMIN}assets/img/icon-{s}.png", "sizes": f"{s}x{s}", "type": "image/png"} for s in (192, 512)]},
        indent=1) + "\n")
    import qrcode, qrcode.image.svg
    qr = qrcode.make(BASE + "?src=qr", image_factory=qrcode.image.svg.SvgPathImage, border=2)
    qr.save(os.path.join(OUT, "assets", "img", "qr.svg"))


def version():
    h = hashlib.sha256()
    for f in ("style.css", "app.js"):
        h.update(open(os.path.join(OUT, "assets", f), "rb").read())
    return h.hexdigest()[:8]


if __name__ == "__main__":
    VERSION = version()
    faits()
    galerie = photos()
    films = videos()
    annexes()
    for lang in ("fr", "en"):
        accueil(lang); page_programme(lang); page_inscription(lang); page_partenaires(lang)
        page_bilan(lang, galerie, films); page_infos(lang); page_presse(lang); page_badge(lang)
        page_liens(lang); page_confid(lang); pages_actualites(lang)
        page_delegations(lang); page_carte(lang); assistant(lang); pages_rubriques(lang)
    print("Site FIFTHA fabriqué dans", OUT)
