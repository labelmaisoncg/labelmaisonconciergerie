#!/usr/bin/env python3
"""Page voyageurs : les deux logements avec baignoire balnéo de Bergerac.

Une seule page pour les deux annonces, avec un bouton de réservation vers Airbnb
pour chacune. Tout ce qui est écrit ici vient des deux annonces (relevé du
5 décembre 2026) : rien n'est ajouté, ni prix, ni avis, ni adresse, ni nom de
propriétaire. Les photos sont celles des annonces, contrôlées une par une.

    python3 scripts/gen_bergerac_balneo.py
"""
from __future__ import annotations

import seo_article as ART
import seo_common as C

SLUG = "location-balneo-bergerac"
PATH = "/" + SLUG
TITLE = "Location avec baignoire balnéo à Bergerac | Label Maison"
DESC = ("Deux logements pour deux avec baignoire balnéo au centre de Bergerac : un studio et "
        "un appartement, arrivée autonome, à deux pas de la vieille ville.")

AIRBNB = "https://www.airbnb.fr/rooms/"
LOGEMENTS = [
    {
        "id": "studio",
        "annonce": AIRBNB + "1824018796830420401",
        "nom": "Le studio",
        "accroche": "25 m² en une pièce, pour une escapade à deux.",
        "photos": [("bergerac/studio-lit.jpg", "Lit double du studio avec baignoire balnéo à Bergerac"),
                   ("bergerac/studio-chambre.jpg", "Studio à Bergerac, lit double et décoration murale")],
        "points": [
            ("Baignoire balnéo", "Dans la pièce, à côté du lit."),
            ("Lit double et coin repas", "Une table pour deux, une télévision avec Netflix."),
            ("Kitchenette équipée", "Plaques, réfrigérateur, micro-ondes, cafetière, vaisselle, "
                                    "et un lave-linge."),
            ("Salle de bains", "Douche, draps, serviettes et produits de base fournis."),
        ],
    },
    {
        "id": "appartement",
        "annonce": AIRBNB + "1824014995451025515",
        "nom": "L'appartement",
        "accroche": "Une chambre et un salon séparés, pour prendre son temps.",
        "photos": [("bergerac/appartement-balneo.jpg", "Baignoire balnéo de l'appartement à Bergerac"),
                   ("bergerac/appartement-salon.jpg", "Salon de l'appartement à Bergerac, canapé et fauteuil")],
        "points": [
            ("Baignoire balnéo", "Dans la chambre, au pied du lit double."),
            ("Un vrai salon", "Canapé, fauteuil, télévision avec Netflix."),
            ("Kitchenette équipée", "Plaques, réfrigérateur, micro-ondes, cafetière, vaisselle, "
                                    "et un lave-linge."),
            ("Salle de bains", "Douche, draps, serviettes et produits de base fournis."),
        ],
    },
]

A_SAVOIR = [
    ("Arrivée et départ", "Arrivée autonome à partir de 16 h avec une boîte à clés : les "
                          "instructions vous sont envoyées avant votre arrivée. Départ avant 11 h."),
    ("Rez-de-chaussée", "La lumière du jour arrive par des puits de lumière. Il n'y a pas de "
                        "fenêtre ouvrante : nous préférons vous le dire avant."),
    ("Deux voyageurs", "Chaque logement accueille deux personnes. Non-fumeur, animaux non "
                       "admis, fêtes et événements interdits."),
    ("Stationnement", "Parkings publics à quelques minutes à pied. Immeuble de centre-ville : "
                      "quelques bruits de rue ou de voisinage sont possibles."),
]

FAQ = [
    ("Comment réserver ?",
     "La réservation se fait sur Airbnb, avec le bouton « Réserver sur Airbnb » de chaque "
     "logement. Les dates libres et le prix s'y affichent en direct."),
    ("Quelle différence entre le studio et l'appartement ?",
     "Le studio tient en une pièce de 25 m² : lit, baignoire balnéo, coin repas et kitchenette. "
     "L'appartement sépare la chambre, où se trouve la baignoire balnéo, du salon."),
    ("Les logements ont-ils des fenêtres ?",
     "Ils sont au rez-de-chaussée et éclairés par des puits de lumière. Il n'y a pas de fenêtre "
     "ouvrante."),
    ("Le linge est-il fourni ?",
     "Oui : draps, serviettes et produits de base sont fournis dans les deux logements."),
    ("Y a-t-il la climatisation ?",
     "Non. Les logements sont chauffés pour les mois d'hiver, sans climatisation."),
    ("Peut-on venir avec un animal ?",
     "Non, les animaux ne sont pas admis. Les logements sont aussi non-fumeurs."),
]

STYLE = """<style>
.lg{display:grid;gap:28px;align-items:start}
@media(min-width:880px){.lg{grid-template-columns:1.15fr 1fr;gap:56px}}
.lg-ph{display:grid;gap:10px}
.lg-ph img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:4px;display:block}
.lg ul{list-style:none;margin:0 0 26px;padding:0}
.lg li{border-top:1px solid rgba(40,34,22,.22);padding:16px 0}
.lg li strong{display:block;font-size:17px;font-weight:600;color:var(--ink)}
.lg li span{font-size:15px;color:var(--body)}
.hero.sans-photo .hero-copy{width:100%;max-width:46rem}
</style>"""


def bouton(l: dict) -> str:
    return (f'<a class="btn" href="{l["annonce"]}" target="_blank" rel="noopener">'
            "Réserver sur Airbnb</a>")


def entete() -> str:
    puces = "".join(f'<span class="badge">{p}</span>' for p in (
        "Baignoire <b>balnéo</b>", "Pour <b>deux</b>", "Arrivée <b>autonome</b>",
        "Centre de <b>Bergerac</b>"))
    return (
        '<section class="hero sans-photo"><div class="wrap hero-grid"><div class="hero-copy">'
        '<span class="hero-badge">Bergerac · Dordogne</span>'
        '<h1>Une nuit à Bergerac, avec <span class="font-serif-italic">baignoire balnéo</span></h1>'
        '<p class="sub">Deux logements rénovés pour deux personnes, au centre de Bergerac : '
        "un studio et un appartement. À deux pas de l'église Notre-Dame, de la vieille ville "
        "et des quais de la Dordogne.</p>"
        '<div class="cta"><a class="btn" href="#studio">Voir le studio</a>'
        '<a class="btn ghost" href="#appartement">Voir l\'appartement</a></div>'
        f'<div class="badges">{puces}</div></div></div></section>'
    )


def logement(l: dict) -> str:
    photos = "".join(
        f'<img src="/images/{f}" alt="{C.esc(alt)}" loading="lazy" decoding="async" '
        'width="1200" height="900">' for f, alt in l["photos"])
    points = "".join(f"<li><strong>{t}</strong><span>{d}</span></li>" for t, d in l["points"])
    return (f'<section class="wrap" id="{l["id"]}"><h2>{l["nom"]}</h2>'
            f'<p class="lead">{l["accroche"]}</p>'
            f'<div class="lg" style="margin-top:30px"><div class="lg-ph">{photos}</div>'
            f"<div><ul>{points}</ul>{bouton(l)}</div></div></section>")


def main() -> None:
    trail = [("Accueil", "/"), ("Bergerac", "/conciergerie-bergerac"),
             ("Location avec baignoire balnéo", PATH)]
    parts = [
        C.head(TITLE, DESC, PATH, [C.ld_faq(FAQ), C.ld_breadcrumb(trail)],
               image=f"{C.SITE}/images/bergerac/studio-lit.jpg"),
        STYLE,
        C.header(ART.NAV),
        C.crumb(trail),
        entete(),
        C.texte([
            "Les deux logements sont au centre de Bergerac. Ils ont été "
            "rénovés et pensés pour deux : un lit double, une baignoire balnéo, de quoi "
            "cuisiner et une arrivée autonome, à l'heure qui vous convient à partir de 16 h.",
            "Le studio convient pour une nuit ou un week-end. L'appartement, avec son salon "
            "séparé, est plus confortable pour rester quelques jours.",
        ], pad=True),
        logement(LOGEMENTS[0]),
        logement(LOGEMENTS[1]),
        C.cartes("À savoir avant de réserver", "Les mêmes règles pour les deux logements.",
                 A_SAVOIR, cols="g2"),
        C.texte([
            "L'église Notre-Dame, la vieille ville et les quais de la Dordogne sont à deux pas.",
            "Les vignobles de Monbazillac sont à dix minutes.",
        ], titre="Autour des logements"),
        C.faq("Questions fréquentes", FAQ),
        C.texte([
            "Vous êtes propriétaire à Bergerac ? Nous gérons ces deux logements, et nous "
            'pouvons gérer le vôtre : voir notre <a href="/conciergerie-bergerac">conciergerie '
            "à Bergerac</a>.",
        ]),
        C.footer(ART.FOOTER,
                 "Conciergerie Airbnb — "
                 "<span class=\"font-serif-italic\">votre bien, géré comme une maison de confiance</span>.",
                 "Bergerac · Paris · France"),
    ]
    C.write(SLUG, parts)
    print(f"✓ {SLUG}.html")


if __name__ == "__main__":
    main()
