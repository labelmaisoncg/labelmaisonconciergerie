# -*- coding: utf-8 -*-
"""Briques communes aux générateurs de silos SEO (public/*.html).

Toutes les pages statiques partagent le même gabarit que les silos existants
(/css/seo-silo.css) : même header, même footer, même formulaire branché sur
/api/contact via /js/audit-form.js. Ce module centralise ces briques pour que
les nouveaux silos (Paris, France, services) restent cohérents avec
/conciergerie-privee-paris et /conciergerie-airbnb-massy.

Règles maison respectées ici :
  - aucun avis, note ou statistique inventés (cf. mémoire « no fake reviews ») ;
  - uniquement des photos réelles de public/images/real ;
  - or utilisé avec parcimonie, la mise en forme vient de seo-silo.css.
"""
from __future__ import annotations

import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public"

SITE = "https://www.labelmaisoncg.fr"
TEL = "+33 7 49 54 83 55"
TEL_URI = "+33749548355"
WA = "https://wa.me/33749548355"
MAIL = "labelmaisonconciergerie@gmail.com"
INSTA = "https://www.instagram.com/labelmaisoncg/"
TIKTOK = "https://www.tiktok.com/@labelmaison.cg"
LOGO = f"{SITE}/images/logo-label-maison.jpg"

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Cormorant:wght@500;600;700'
    "&family=Figtree:wght@400;500;600;700;800"
    "&family=Playfair+Display:ital,wght@0,600;0,700;1,400;1,600"
    '&display=swap" rel="stylesheet"><link rel="stylesheet" href="/css/seo-silo.css">'
)
ICONS = (
    '<link rel="icon" type="image/svg+xml" href="/images/favicon.svg">'
    '<link rel="icon" type="image/png" sizes="512x512" href="/images/favicon.png">'
    '<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">'
)

# Photos réelles réutilisables (rotation par index pour éviter la répétition).
# Règle de l'équipe (3 et 4 décembre 2026) : aucune image floue, sombre, portant du
# texte Instagram ou tirée d'une vidéo en basse définition. Chaque photo de cette
# liste a été contrôlée à l'œil et mesurée (netteté, largeur ≥ 676 px). Avant d'en
# ajouter une, la regarder en grand : une photo douteuse ne rentre pas.
# Photos professionnelles tirées des annonces Airbnb des logements gérés par Label Maison
# (relevé du 4 décembre 2026). Chacune a été regardée en grand avant d'entrer ici.
PHOTOS_LOGEMENT = [
    ("logements/sejour-cuisine-clair.jpg", "Séjour et cuisine ouverte d'un appartement géré par Label Maison Conciergerie"),
    ("logements/chambre-lumineuse.jpg", "Chambre préparée pour l'arrivée des voyageurs"),
    ("logements/sejour-escalier-verriere.jpg", "Séjour avec verrière d'un logement géré par Label Maison Conciergerie"),
    ("logements/studio-baie-vitree.jpg", "Studio lumineux prêt à accueillir des voyageurs"),
    ("logements/chambre-bleue.jpg", "Chambre claire avec linge hôtelier"),
    ("logements/sejour-table-lumineux.jpg", "Séjour lumineux avec coin repas d'un appartement en gestion locative"),
    ("logements/chambre-verte.jpg", "Chambre dressée avec serviettes et linge de lit"),
    ("logements/salon-sous-les-toits.jpg", "Salon sous les toits d'un logement géré par Label Maison Conciergerie"),
    ("logements/chambre-plateau.jpg", "Chambre avec plateau d'accueil pour les voyageurs"),
    ("logements/sejour-salle-a-manger.jpg", "Séjour avec salle à manger et cuisine équipée"),
    ("logements/cuisine-salle-a-manger.jpg", "Cuisine équipée et table dressée d'un appartement en location courte durée"),
    ("logements/chambre-rangements.jpg", "Chambre avec rangements d'un logement en gestion"),
    ("logements/chambre-poutres.jpg", "Chambre sous poutres avec salle d'eau"),
    ("logements/cuisine-equipee.jpg", "Cuisine équipée d'un appartement en location courte durée"),
]


# Photographies de ville sous licence libre (Wikimedia Commons), stockées dans
# public/images/villes/<slug>/. Ce sont de vraies photographies — jamais d'IA ni
# de banque d'images générique — et chaque cliché porte son crédit auteur +
# licence, comme l'exigent les licences Creative Commons.
# Format : (fichier, largeur, hauteur, alt, légende, auteur, licence, url_licence, url_source)
PHOTOS_VILLE = {
    "dijon": [
        ("villes/dijon/place-liberation-nuit.webp", 1600, 800,
         "La place de la Libération et le palais des Ducs de Bourgogne illuminés la nuit, à Dijon",
         "La place de la Libération et le palais des Ducs : le périmètre le plus demandé en courte "
         "durée. La quasi-totalité des voyageurs cherchent un logement à moins de dix minutes à pied "
         "d'ici.",
         "Benjamin Smith", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
         "https://commons.wikimedia.org/wiki/File:Dijon_-_Place_de_la_Lib%C3%A9ration_-_Nuit_-_01.jpg"),
        ("villes/dijon/palais-des-ducs.webp", 1000, 500,
         "Le palais des Ducs et des États de Bourgogne, place de la Libération à Dijon",
         "Le palais des Ducs, départ du parcours de la Chouette : les séjours de deux à trois nuits "
         "s'organisent presque tous dans ce rayon.",
         "Benjamin Smith", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
         "https://commons.wikimedia.org/wiki/File:Dijon_-_Palais_des_Ducs_et_des_%C3%89tats_de_Bourgogne_-_01.jpg"),
        ("villes/dijon/place-francois-rude.webp", 1000, 618,
         "Maisons à pans de bois et carrousel place François-Rude, dans le centre historique de Dijon",
         "Place François-Rude, ses pans de bois et ses terrasses, à deux pas des Halles : l'argument "
         "qui fait accepter une nuitée plus élevée.",
         "Benjamin Smith", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
         "https://commons.wikimedia.org/wiki/File:Dijon_-_Place_Fran%C3%A7ois_Rude_-_1.jpg"),
        ("villes/dijon/vieille-ville-notre-dame.webp", 1000, 668,
         "Rue du centre ancien de Dijon menant à l'église Notre-Dame",
         "Le secteur Notre-Dame et ses rues piétonnes : hypercentre, commerces, tout à pied — c'est "
         "ce que filtre en premier un voyageur qui arrive en train.",
         "eugene_o", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0",
         "https://commons.wikimedia.org/wiki/File:20180628_-_Dijon_-_3_(43797528152).jpg"),
        ("villes/dijon/route-des-grands-crus.webp", 1000, 580,
         "Vignoble de la Côte de Nuits, sur la route des Grands Crus au sud de Dijon",
         "La Côte de Nuits commence à vingt minutes au sud. L'œnotourisme réserve court — deux à "
         "trois nuits — mais toute l'année, et à un budget élevé.",
         "Stefan Bauer", "CC BY-SA 2.5", "https://creativecommons.org/licenses/by-sa/2.5",
         "https://commons.wikimedia.org/wiki/File:Weinberg_Cote_de_Nuits.jpg"),
    ],
    "beaune": [
        ("villes/beaune/hotel-dieu-cour.webp", 1600, 800,
         "La cour intérieure de l'Hôtel-Dieu de Beaune et ses toits de tuiles vernissées",
         "L'Hôtel-Dieu et ses toits vernissés : le premier motif de venue à Beaune. Les séjours se "
         "calent sur la visite, donc sur deux à trois nuits en centre-ville.",
         "Stefan Bauer", "CC BY-SA 2.5", "https://creativecommons.org/licenses/by-sa/2.5",
         "https://commons.wikimedia.org/wiki/File:Hostel_Dieu_Beaune.jpg"),
        ("villes/beaune/hospices-toits.webp", 1000, 665,
         "Détail des toits polychromes des Hospices de Beaune",
         "Les Hospices attirent une clientèle internationale et âgée de plus de quarante ans : elle "
         "réserve tôt, annule peu et paie le confort.",
         "Jebulon", "domaine public", "",
         "https://commons.wikimedia.org/wiki/File:Hospices_beaune_toits1.jpg"),
        ("villes/beaune/hotel-de-ville.webp", 1000, 563,
         "La cour de l'hôtel de ville de Beaune",
         "Le centre intra-muros, ceinturé par les remparts : c'est là que se joue la différence de "
         "prix à la nuitée, à quelques rues près.",
         "Benjamin Smith", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
         "https://commons.wikimedia.org/wiki/File:Beaune_-_H%C3%B4tel_de_Ville_-_2.jpg"),
        ("villes/beaune/place-carnot-nuit.webp", 1000, 666,
         "La place Carnot de Beaune illuminée le soir",
         "Place Carnot le soir : restaurants et caves à deux pas. Un logement à moins de cinq "
         "minutes à pied d'ici se loue toute l'année, pas seulement en saison.",
         "Mark Fischer", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0",
         "https://commons.wikimedia.org/wiki/File:Place_Carnot,_Beaune,_France.jpg"),
        ("villes/beaune/vignoble-cote-de-beaune.webp", 1000, 750,
         "Beaune vue depuis les vignes de la Côte de Beaune en automne",
         "La Côte de Beaune commence au bout des rues. La Vente des vins des Hospices, le troisième "
         "week-end de novembre, sature la ville : les tarifs y sont sans rapport avec le reste de "
         "l'automne.",
         "Florian Pépellin", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
         "https://commons.wikimedia.org/wiki/File:Beaune_et_vignobles_en_automne_(2018).JPG"),
    ],
    "lyon": [
        ("villes/lyon/saone-vieux-lyon.webp", 1600, 800,
         "Les quais de Saône, le Vieux Lyon et la colline de Fourvière depuis la passerelle "
         "Saint-Georges",
         "Le Vieux Lyon et la colline de Fourvière depuis la Saône : le secteur le plus recherché "
         "en courte durée, et celui où la contrainte réglementaire est la plus forte.",
         "Zairon", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
         "https://commons.wikimedia.org/wiki/File:Lyon_Quai_Fulchiron_03.jpg"),
        ("villes/lyon/colline-fourviere.webp", 1000, 659,
         "La colline de Fourvière et sa basilique vues depuis la Presqu'île à Lyon",
         "Fourvière domine la Presqu'île. Un bien à dix minutes à pied du Vieux Lyon se remplit "
         "seul le week-end ; le reste de la semaine se joue sur la clientèle d'affaires.",
         "Romainbehar", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/",
         "https://commons.wikimedia.org/wiki/File:Lyon_2e_-_Jardins_suspendus_de_Perrache_-_Vue_sur_la_colline_et_la_basilique_de_Fourvi%C3%A8re.jpg"),
        ("villes/lyon/quais-de-saone.webp", 1000, 666,
         "Immeubles lyonnais en bord de Saône, quai Saint-Vincent",
         "Le parc lyonnais, ce sont surtout ces immeubles anciens : beaux volumes, mais des "
         "escaliers, du bruit de quai et des équipements à corriger avant la mise en ligne.",
         "Andrzej Otrębski", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
         "https://commons.wikimedia.org/wiki/File:Lyon_Quai_Saint-Vincent_2.jpg"),
        ("villes/lyon/croix-rousse.webp", 1000, 666,
         "La montée de la Grande Côte, sur les pentes de la Croix-Rousse à Lyon",
         "Les pentes de la Croix-Rousse : appartements de canut, grande hauteur sous plafond, "
         "clientèle plus jeune et séjours plus longs qu'en Presqu'île.",
         "Guilhem Vellut", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0",
         "https://commons.wikimedia.org/wiki/File:Mont%C3%A9e_de_la_Grande_C%C3%B4te_@_Croix-Rousse_@_Lyon_(35584702353).jpg"),
        ("villes/lyon/fete-des-lumieres.webp", 1000, 667,
         "Lyon illuminée la nuit pendant la Fête des Lumières",
         "La Fête des Lumières, début décembre : quatre nuits qui pèsent lourd dans une année. "
         "Elles se paramètrent en septembre, pas la semaine d'avant.",
         "Myrabella", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
         "https://commons.wikimedia.org/wiki/File:Lyon_fete_des_Lumieres_2013.jpg"),
    ],
}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def slugify(s: str) -> str:
    s = (
        s.lower()
        .replace("é", "e").replace("è", "e").replace("ê", "e").replace("ë", "e")
        .replace("à", "a").replace("â", "a").replace("ä", "a")
        .replace("î", "i").replace("ï", "i")
        .replace("ô", "o").replace("ö", "o")
        .replace("û", "u").replace("ù", "u").replace("ü", "u")
        .replace("ç", "c").replace("'", "-").replace("’", "-")
    )
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


_PHOTO_EN_TETE = ""


def photo(i: int) -> tuple[str, str]:
    return PHOTOS_LOGEMENT[i % len(PHOTOS_LOGEMENT)]


# --------------------------------------------------------------------------- #
#  Données structurées
# --------------------------------------------------------------------------- #
def ld(obj: dict) -> str:
    return (
        '<script type="application/ld+json">'
        + json.dumps(obj, ensure_ascii=False)
        + "</script>"
    )


def ld_business(name_suffix: str, url: str, desc: str, ville: str, region: str,
                cp: str = "", pays: str = "FR", geo: tuple | None = None,
                area: list | None = None) -> dict:
    o = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": f"Label Maison Conciergerie{name_suffix}",
        "image": LOGO,
        "url": url,
        "telephone": TEL,
        "email": MAIL,
        "priceRange": "€€€",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": ville,
            "addressRegion": region,
            "addressCountry": pays,
        },
        "areaServed": [{"@type": "City", "name": a} for a in (area or [ville])],
        "sameAs": [INSTA, TIKTOK],
        "description": desc,
        "openingHoursSpecification": [{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday",
                          "Friday", "Saturday", "Sunday"],
            "opens": "08:00", "closes": "22:00",
        }],
    }
    if cp:
        o["address"]["postalCode"] = cp
    if geo:
        o["geo"] = {"@type": "GeoCoordinates",
                    "latitude": str(geo[0]), "longitude": str(geo[1])}
    return o


def ld_service(service_type: str, area: str, url: str, desc: str,
               offers: list | None = None) -> dict:
    o = {
        "@context": "https://schema.org",
        "@type": "Service",
        "serviceType": service_type,
        "provider": {
            "@type": "LocalBusiness",
            "name": "Label Maison Conciergerie",
            "telephone": TEL,
            "url": SITE + "/",
        },
        "areaServed": area,
        "url": url,
        "description": desc,
    }
    if offers:
        o["hasOfferCatalog"] = {
            "@type": "OfferCatalog",
            "name": service_type,
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}}
                for n in offers
            ],
        }
    return o


def ld_faq(items: list) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in items
        ],
    }


def ld_breadcrumb(trail: list) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
            for i, (n, u) in enumerate(trail)
        ],
    }


def strip_tags(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


# --------------------------------------------------------------------------- #
#  Blocs de page
# --------------------------------------------------------------------------- #
LOCKUP = (
    '<span class="lockup"><img class="lk-key" src="/images/key-gold-deep.png" '
    'alt="Label Maison Conciergerie"><span class="lk-div" aria-hidden="true"></span>'
    '<span class="lk-tx"><span class="lk-name">LABEL MAISON</span>'
    '<span class="lk-sub">CONCIERGERIE</span></span></span>'
)


# --------------------------------------------------------------------------- #
#  Longueur des balises : Google tronque le title vers 60 caractères et la
#  description vers 155. On raccourcit sans couper un mot : d'abord le suffixe
#  de marque (Google l'ajoute lui-même), puis le code postal, puis la dernière
#  partie après un séparateur. La description s'arrête à une fin de phrase, sinon
#  à la dernière virgule.
# --------------------------------------------------------------------------- #
TITLE_MAX = 60
DESC_MAX = 155
_SUFFIXES_MARQUE = re.compile(
    r"\s*[|·–—-]\s*(Label ?Maison( Conciergerie| Studio| Sens)?|LabelMaison)\s*$", re.I)
_SEPARATEURS = (" — ", " – ", " | ", " · ", " : ")


_MOTS_CREUX = {"dans", "les", "et", "de", "à", "en", "pour", "du", "la", "le", "des", "sur",
               "au", "aux", "clé", "un", "une", "ou", "avec", "par", "vos", "votre", "nos"}


def _coupe_mots(t: str, maxi: int) -> str:
    """Coupe au dernier espace avant maxi, puis retire les mots creux et la
    ponctuation laissés en fin (« … gestion locative clé » -> « … gestion locative »)."""
    mots = t[:maxi + 1].rsplit(" ", 1)[0].split(" ")
    creux = lambda m: (m.lower().strip("’'") in _MOTS_CREUX or m in ("—", "–", "|", "·", ":")
                       or re.match(r"^(d|l|qu|j|n|s|c)[’'][\w-]*$", m, re.I))
    while mots and creux(mots[-1]):
        mots.pop()
    court = " ".join(mots).rstrip(" ,;:—–-|·")
    # Un seul mot après le dernier séparateur (« … — gestion ») : on s'arrête au séparateur.
    for sep in _SEPARATEURS:
        i = court.rfind(sep)
        if i > 0 and len(court[i + len(sep):].split()) < 2:
            court = court[:i].rstrip(" ,;:")
    return court


def title_court(title: str, maxi: int = TITLE_MAX, garder_cp: bool = False) -> str:
    t = re.sub(r"\s+", " ", title).strip()
    if len(t) <= maxi:
        return t
    t2 = _SUFFIXES_MARQUE.sub("", t).strip()
    if len(t2) <= maxi:
        return t2
    a_sep = lambda x: any(sep.strip() in x for sep in _SEPARATEURS)
    # Variante A : on garde le code postal (il distingue les communes homonymes :
    # Saint-Louis 68 et 974, La Trinité 06 et 972). Variante B : on le retire pour
    # garder la fin descriptive (« — gestion locative »). A gagne si elle conserve
    # une partie descriptive, sinon B.
    a = _coupe_mots(t2, maxi)
    if garder_cp and len(a) >= 25:  # communes homonymes : le code postal fait la différence
        return a
    t3 = re.sub(r"\s*\((\d{5}|\d{2,3}|\d{2}[AB])\)", "", t2).strip()
    b = t3 if len(t3) <= maxi else _coupe_mots(t3, maxi)
    # Les deux gardent une partie descriptive : on prend la plus complète
    # (« Essonne | Gestion Airbnb clé en main » plutôt que « Essonne (91) | Gestion Airbnb »).
    if a_sep(a) and a_sep(b) and len(a) >= 25 and len(b) >= 25:
        return b if len(b) > len(a) else a
    if a_sep(a) and len(a) >= 25:
        return a
    if a_sep(b) and len(b) >= 25:
        return b
    if len(a) >= 25:
        return a
    return t3[:maxi].rstrip(" ,;:—–-")


def desc_courte(desc: str, maxi: int = DESC_MAX) -> str:
    d = re.sub(r"\s+", " ", desc).strip()
    if len(d) <= maxi:
        return d
    # Fin de phrase si elle n'ampute pas trop ; sinon fin de proposition (virgule,
    # point-virgule, deux-points) : on garde le maximum de contenu propre à la page.
    fin = max(d.rfind(". ", 0, maxi), d.rfind("! ", 0, maxi), d.rfind("? ", 0, maxi))
    if fin >= maxi - 35:
        return d[:fin + 1]
    clause = max(d.rfind(", ", 0, maxi - 1), d.rfind(" ; ", 0, maxi - 1), d.rfind(" : ", 0, maxi - 1))
    if clause >= 70 and clause > fin:
        return d[:clause].rstrip() + "."
    if fin >= 70:
        return d[:fin + 1]
    mots = d[:maxi - 1].rsplit(" ", 1)[0]
    return mots.rstrip(" ,;:") + "…"


def head(title: str, desc: str, path: str, jsonlds: list,
         image: str = LOGO, garder_cp: bool = False) -> str:
    url = SITE + path
    title = title_court(title, garder_cp=garder_cp)
    desc = desc_courte(desc)
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">{ICONS}
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="author" content="Label Maison Conciergerie">
<meta name="geo.region" content="FR">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Label Maison Conciergerie">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#A97C30">
{FONTS}
{chr(10).join(ld(o) for o in jsonlds)}
</head>
<body>"""


def header(nav: list) -> str:
    links = "".join(f'<a class="lnk" href="{h}">{esc(l)}</a>' for l, h in nav)
    return (
        '<header class="top"><div class="topbar">'
        f'<a class="brand" href="/" aria-label="Label Maison Conciergerie - Accueil">{LOCKUP}</a>'
        f'<nav class="topnav">{links}'
        f'<a class="phone" href="{WA}" target="_blank" rel="noopener">{TEL}</a></nav></div></header>'
    )


def hero(badge: str, h1: str, sub: str, img: str, alt: str,
         puces: list, cta1: str = "Recevoir mon estimation",
         cta2: str = "Nous écrire sur WhatsApp") -> str:
    global _PHOTO_EN_TETE
    _PHOTO_EN_TETE = img  # la galerie de la même page ne la remontre pas
    b = "".join(f'<span class="badge">{p}</span>' for p in puces)
    media = (f'<div class="hero-media"><img src="/images/{img}" alt="{esc(alt)}" '
             'loading="eager" decoding="async" width="1200" height="900"></div>') if img else ""
    # Sans photo : le texte occupe seul l'en-tête.
    grille = "" if img else ' style="grid-template-columns:minmax(0,760px)"'
    return (
        f'<section class="hero"><div class="wrap hero-grid"{grille}><div class="hero-copy">'
        f'<span class="hero-badge">{esc(badge)}</span><h1>{h1}</h1>'
        f'<p class="sub">{sub}</p>'
        f'<div class="cta"><a class="btn" href="#contact-form">{esc(cta1)}</a>'
        f'<a class="btn ghost" href="{WA}" target="_blank" rel="noopener">{esc(cta2)}</a></div>'
        f'<div class="badges">{b}</div></div>'
        f"{media}</div></section>"
    )


def crumb(trail: list) -> str:
    """Fil d'Ariane visible (le JSON-LD est ajouté à part)."""
    parts = []
    for i, (n, u) in enumerate(trail):
        parts.append(f'<a href="{u}">{esc(n)}</a>' if i < len(trail) - 1 else f"<span>{esc(n)}</span>")
    return '<nav class="wrap crumb" aria-label="Fil d\'Ariane">' + " › ".join(parts) + "</nav>"


def texte(paras: list, titre: str = "", lead: str = "", pad: bool = False) -> str:
    st = ' style="padding-top:20px"' if pad else ""
    h = f"<h2>{titre}</h2>" if titre else ""
    l = f'<p class="lead">{lead}</p>' if lead else ""
    p = "".join(f"<p>{x}</p>" for x in paras)
    return f'<section class="wrap"{st}>{h}{l}{p}</section>'


def cartes(titre: str, lead: str, items: list, cols: str = "g3", ident: str = "") -> str:
    c = "".join(f"<div class=\"card\"><h3>{t}</h3><p>{d}</p></div>" for t, d in items)
    i = f' id="{ident}"' if ident else ""
    l = f'<p class="lead">{lead}</p>' if lead else ""
    return (f'<section class="wrap"{i}><h2>{titre}</h2>{l}'
            f'<div class="grid {cols}" style="margin-top:30px">{c}</div></section>')


def etapes(titre: str, items: list) -> str:
    # le chiffre est affiché par la feuille de style : on l'enlève du titre
    s = "".join(f"<div class=\"step\"><h3>{re.sub(r'^\d+\.\s*', '', t)}</h3><p>{d}</p></div>"
                for t, d in items)
    return (f'<section class="wrap"><h2>{titre}</h2>'
            f'<div class="steps" style="margin-top:34px">{s}</div></section>')


def galerie(idg: str, photos: list) -> str:
    # jamais deux fois la même photo, ni celle déjà montrée en tête de page
    photos = [p for p in dict.fromkeys(photos) if p[0] != _PHOTO_EN_TETE]
    figs = "".join(
        f'<figure><img src="/images/{f}" alt="{esc(a)}" loading="lazy" '
        'decoding="async" width="900" height="675"></figure>' for f, a in photos)
    return (f'<section class="wrap"><h2>Nos biens gérés en images</h2>'
            f'<div class="hscroll-wrap"><div class="hscroll" id="{idg}">{figs}</div>'
            f'<div class="hscroll-nav">'
            f'<button type="button" onclick="gal(\'{idg}\',-1)" aria-label="Photo précédente">&larr;</button>'
            f'<button type="button" class="next" onclick="gal(\'{idg}\',1)" aria-label="Photo suivante">&rarr;</button>'
            "</div></div>"
            "<script>function gal(i,d){var e=document.getElementById(i);"
            'e.scrollBy({left:d*Math.max(280,e.clientWidth*0.8),behavior:"smooth"});}</script>'
            "</section>")


def _fig_ville(f, w, h, alt, legende, auteur, lic, licurl, src, eager=False) -> str:
    # Une image du domaine public n'a pas d'URL de licence, et le « © » n'y a pas
    # de sens : on crédite alors l'auteur sans symbole de copyright.
    mention = (f'<a href="{licurl}" rel="nofollow noopener license" target="_blank">{esc(lic)}</a>'
               if licurl else esc(lic))
    prefixe = "Photo" if lic.lower().startswith(("domaine public", "cc0")) else "©"
    credit = (f'<span class="vg-credit">{prefixe} <a href="{src}" rel="nofollow noopener" '
              f'target="_blank">{esc(auteur)}</a> · {mention}</span>')
    return (f'<figure class="vg-fig"><img src="/images/{f}" alt="{esc(alt)}" '
            f'loading="{"eager" if eager else "lazy"}" decoding="async" width="{w}" height="{h}">'
            f'<figcaption>{esc(legende)} {credit}</figcaption></figure>')


def galerie_ville(slug: str, nom: str, lead: str = "") -> str:
    """Bande photo de la ville elle-même (photos libres de droits, créditées).

    Rend une section vide si la ville n'a pas encore de photos : la fonction
    peut donc être appelée sur toutes les pages d'un silo sans condition.
    """
    photos = PHOTOS_VILLE.get(slug)
    if not photos:
        return ""
    hero = _fig_ville(*photos[0], eager=False)
    tiles = "".join(_fig_ville(*p) for p in photos[1:])
    l = f'<p class="lead">{lead}</p>' if lead else ""
    return (f'<section class="wrap"><h2>{esc(nom)}, le terrain que nous couvrons</h2>{l}'
            f'<div class="villegal"><div class="vg-hero">{hero}</div>'
            f'<div class="vg-grid">{tiles}</div></div>'
            f'<p class="vg-note">Photographies de {esc(nom)} sous licence Creative Commons, '
            "redimensionnées pour le web. Les photos de logements présentées sur cette page sont "
            "celles de biens réellement gérés par nos équipes.</p></section>")


def zones(titre: str, lead: str, links: list, extra: str = "") -> str:
    z = "".join(f'<a href="{u}">{esc(n)}</a>' for n, u in links)
    l = f'<p class="lead">{lead}</p>' if lead else ""
    e = f'<p style="margin-top:34px">{extra}</p>' if extra else ""
    return (f'<section class="wrap" id="zones"><h2>{titre}</h2>{l}'
            f'<div class="zones" style="margin-top:24px">{z}</div>{e}</section>')


def faq(titre: str, items: list) -> str:
    d = "".join(
        f"<details><summary>{esc(q)}</summary><div class=\"ans\">{a}</div></details>"
        for q, a in items)
    return f'<section class="wrap" id="faq"><h2>{titre}</h2>{d}</section>'


def formulaire(titre: str, texte_intro: str, ville: str, service: str,
               page_title: str) -> str:
    return f"""<section class="wrap" id="contact-form"><div class="band">
<div class="grid g2" style="gap:26px;align-items:center">
<div>
<h2>{titre}</h2>
<p style="color:rgba(255,255,255,.85)">{texte_intro}</p>
<p style="color:rgba(255,255,255,.85)">📞 <a href="{WA}" target="_blank" rel="noopener" style="color:#fff;font-weight:700">{TEL}</a><br>✉️ <a href="mailto:{MAIL}" style="color:#fff">{MAIL}</a></p>
<a class="btn gold" href="{WA}" rel="nofollow">Discuter sur WhatsApp</a>
</div>
<div class="formcard">
<form class="auditform" action="/api/contact" method="POST" novalidate>
<div class="formgrid">
<div><label>Prénom *</label><input name="prenom" required></div>
<div><label>Téléphone *</label><input name="telephone" type="tel" required></div>
<div class="full"><label>E-mail *</label><input name="email" type="email" required></div>
<div><label>Ville / secteur</label><input name="ville" value="{esc(ville)}"></div>
<div><label>Votre besoin</label><input name="type" value="{esc(service)}"></div>
<div class="full"><label>Votre demande</label><textarea name="message" rows="3" placeholder="Type de bien, dates, objectif…"></textarea></div>
<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
<input type="hidden" name="page" value="{esc(page_title)}">
<div class="full"><button class="btn" style="width:100%" type="submit">Envoyer ma demande</button></div>
</div>
<p class="disc" style="margin-top:10px">En envoyant ce formulaire, vous acceptez d'être recontacté par Label Maison Conciergerie. Vos données ne sont jamais revendues.</p>
</form>
</div>
</div>
</div></section>"""


def footer(cols: list, tagline: str, lieu: str) -> str:
    """cols : liste de (titre, [(label, href), …]) — 2 colonnes de liens."""
    c = ""
    for titre, links in cols:
        li = "".join(f'<li><a href="{u}">{esc(n)}</a></li>' for n, u in links)
        c += f"<div><h4>{esc(titre)}</h4><ul>{li}</ul></div>"
    return (
        '<footer id="contact"><div class="wrap fcols">'
        f'<div class="fbrand">{LOCKUP}<p class="ftag">{tagline}</p>'
        '<ul style="list-style:none;padding:0;margin:14px 0 0">'
        f'<li>📧 <a href="mailto:{MAIL}">{MAIL}</a></li>'
        f'<li>📞 <a href="{WA}" target="_blank" rel="noopener">{TEL}</a></li>'
        f"<li>📍 {esc(lieu)}</li></ul>"
        '<div style="margin-top:24px;display:flex;gap:10px;flex-wrap:wrap">'
        f'<a href="{INSTA}" target="_blank" rel="noopener">Instagram @labelmaisoncg</a>'
        f'<a href="{TIKTOK}" target="_blank" rel="noopener">TikTok @labelmaison.cg</a>'
        f"</div></div>{c}</div>"
        '<div class="wrap" style="margin-top:28px;font-size:13px;color:var(--muted)">'
        "<strong>Conciergerie en France :</strong> "
        + " · ".join(f'<a href="{h}">{esc(n)}</a>' for n, h in REGIONS)
        + "</div>" + ligne_sourcing() + ligne_cote_azur() + ligne_grandes_villes()
        + '<div class="wrap fbot"><span>© 2026 Label Maison Conciergerie · Tous droits réservés</span>'
        "<span>Paris · France · Marrakech · Dubaï</span></div></footer>"
    )


# Hubs régionaux du maillage national (pages de gen_seo_communes.py), liés depuis le
# pied de page de toutes les pages statiques : les robots atteignent chaque région en
# un clic depuis n'importe quelle page indexée, puis les départements et les communes.
REGIONS = [
    ("Île-de-France", "/conciergerie-airbnb-ile-de-france"),
    ("Auvergne-Rhône-Alpes", "/conciergerie-auvergne-rhone-alpes"),
    ("Bourgogne-Franche-Comté", "/conciergerie-bourgogne-franche-comte"),
    ("Bretagne", "/conciergerie-bretagne"),
    ("Centre-Val de Loire", "/conciergerie-centre-val-de-loire"),
    ("Corse", "/conciergerie-corse"),
    ("Grand Est", "/conciergerie-grand-est"),
    ("Hauts-de-France", "/conciergerie-hauts-de-france"),
    ("Normandie", "/conciergerie-normandie"),
    ("Nouvelle-Aquitaine", "/conciergerie-nouvelle-aquitaine"),
    ("Occitanie", "/conciergerie-occitanie"),
    ("Pays de la Loire", "/conciergerie-pays-de-la-loire"),
    ("Provence-Alpes-Côte d'Azur", "/conciergerie-provence-alpes-cote-d-azur"),
    ("Outre-mer", "/conciergerie-airbnb-france"),
]


# Pages « Sourcing immobilier en Chine » (scripts/gen_sourcing_chine.py), liées depuis le pied
# de page de toutes les pages statiques : les robots les atteignent depuis n'importe quelle page.
SOURCING = [
    ("Sourcing immobilier en Chine", "/sourcing-immobilier-chine"),
    ("Paris", "/sourcing-chine-paris"),
    ("Dubaï", "/sourcing-chine-dubai"),
    ("Marrakech", "/sourcing-chine-marrakech"),
]


# Côte d'Azur (objectif été 2027 : signer des biens à Nice, Cannes et alentour). Liée depuis
# le pied de page de toutes les pages statiques, comme les régions.
COTE_AZUR = [
    ("Propriétaires : confier mon logement", "/proprietaires-cote-d-azur"),
    ("Nice", "/conciergerie-airbnb-nice"),
    ("Cannes", "/conciergerie-airbnb-cannes"),
    ("Antibes", "/conciergerie-airbnb-antibes"),
    ("Saint-Tropez", "/conciergerie-airbnb-saint-tropez"),
    ("Gestion de villa", "/gestion-villa-cote-d-azur"),
    ("Toute la Côte d'Azur", "/conciergerie-cote-d-azur"),
]


def ligne_cote_azur() -> str:
    return ('<div class="wrap" style="margin-top:10px;font-size:13px;color:var(--muted)">'
            "<strong>Conciergerie sur la Côte d'Azur :</strong> "
            + " · ".join(f'<a href="{h}">{esc(n)}</a>' for n, h in COTE_AZUR) + "</div>")


# Grandes villes : reliées depuis le pied de page de toutes les pages statiques
# (demande de Kamel, 26/12/2026). Nice, Cannes et Antibes sont dans la ligne Côte d'Azur.
GRANDES_VILLES = [
    ("Paris", "/conciergerie-airbnb-paris"),
    ("Lyon", "/conciergerie-airbnb-lyon"),
    ("Marseille", "/conciergerie-airbnb-marseille"),
    ("Aix-en-Provence", "/conciergerie-airbnb-aix-en-provence"),
    ("Toulon", "/conciergerie-airbnb-toulon"),
    ("Montpellier", "/conciergerie-airbnb-montpellier"),
    ("Toulouse", "/conciergerie-airbnb-toulouse"),
    ("Bordeaux", "/conciergerie-airbnb-bordeaux"),
    ("Nantes", "/conciergerie-airbnb-nantes"),
    ("Rennes", "/conciergerie-airbnb-rennes"),
    ("Lille", "/conciergerie-airbnb-lille"),
    ("Strasbourg", "/conciergerie-airbnb-strasbourg"),
    ("Grenoble", "/conciergerie-airbnb-grenoble"),
]


def ligne_grandes_villes() -> str:
    return ('<div class="wrap" style="margin-top:10px;font-size:13px;color:var(--muted)">'
            "<strong>Conciergerie dans les grandes villes :</strong> "
            + " · ".join(f'<a href="{h}">{esc(n)}</a>' for n, h in GRANDES_VILLES) + "</div>")


def ligne_sourcing() -> str:
    return ('<div class="wrap" style="margin-top:10px;font-size:13px;color:var(--muted)">'
            "<strong>Aménager votre bien :</strong> "
            + " · ".join(f'<a href="{h}">{esc(n)}</a>' for n, h in SOURCING) + "</div>")


def mobcta(label: str = "Faire une demande") -> str:
    return (f'<div class="mobcta"><a class="btn ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp</a>'
            f'<a class="btn" href="#contact-form">{esc(label)}</a></div>')


TAIL = ('<script defer src="/js/audit-form.js"></script>'
        '<script defer src="/js/mesure.js"></script></body></html>')


# Marqueur des pages produites par le générateur de masse (communes/départements/
# régions). Il permet de les distinguer des silos écrits à la main, notamment pour
# ne pas les prendre pour des pages « déjà couvertes » lors d'une régénération.
MARQUEUR_AUTO = "<!-- lm:auto-commune -->"


# --------------------------------------------------------------------------- #
#  Images retirées : aucune page ne les affiche plus
# --------------------------------------------------------------------------- #
IMAGES_RETIREES = frozenset(
    l.strip() for l in (pathlib.Path(__file__).with_name("images_retirees.txt")
                        .read_text(encoding="utf-8").splitlines())
    if l.strip() and not l.startswith("#"))


def nettoyer(html: str) -> str:
    """Enlève d'une page toute image de IMAGES_RETIREES.

    - vignette de galerie : la figure disparaît ; une galerie amputée qui garde
      moins de quatre photos disparaît en entier ;
    - photo d'en-tête : le cadre disparaît, le texte reste ;
    - image de partage (og:image, JSON-LD) : remplacée par le logo.
    """
    if not any("/" + b in html for b in IMAGES_RETIREES):
        return html
    def retiree(src: str) -> bool:
        return src.split("?")[0].replace(SITE, "").lstrip("/") in IMAGES_RETIREES
    figure = r'<figure[^>]*><img[^>]*?src="([^"]+)"[^>]*>(?:(?!</figure>).)*</figure>'
    def sans_retirees(bloc: str) -> str:
        return re.sub(figure, lambda m: "" if retiree(m.group(1)) else m.group(0),
                      bloc, flags=re.S)
    def galerie_nettoyee(m):
        bloc = sans_retirees(m.group(0))
        # une galerie amputée qui garde moins de quatre photos n'a plus de sens
        # (deux chambres d'Essonne sous une page Marrakech) : elle disparaît
        return "" if bloc != m.group(0) and bloc.count("<figure") < 4 else bloc
    html = re.sub(
        r'<section class="wrap"><h2>[^<]*</h2>(?:<p[^>]*>[^<]*</p>)?<div class="hscroll-wrap">'
        r'<div class="hscroll" id="[^"]*">.*?</script></section>',
        galerie_nettoyee, html, flags=re.S)
    html = sans_retirees(html)
    html = re.sub(
        r'<div class="hero-media"><img[^>]*?src="([^"]+)"[^>]*></div>',
        lambda m: "" if retiree(m.group(1)) else m.group(0), html)
    logo = LOGO
    for b in IMAGES_RETIREES:
        html = html.replace(SITE + "/" + b, logo)
    return html


def write(slug: str, parts: list, auto: bool = False) -> pathlib.Path:
    p = OUT / f"{slug}.html"
    # Les blocs optionnels (galerie ville…) renvoient "" quand ils n'ont rien à
    # afficher : on les écarte pour ne pas laisser de ligne vide dans le HTML.
    corps = "\n".join(x for x in parts if x) + "\n" + TAIL
    if auto:
        corps = MARQUEUR_AUTO + "\n" + corps
    p.write_text(nettoyer(corps), encoding="utf-8")
    return p
