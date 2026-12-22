# -*- coding: utf-8 -*-
"""Pages de service pour les propriétaires : /menage-airbnb et /linge-airbnb.

Issues de la veille des mots-clés du 20 décembre 2026 (docs/seo/veille-mots-cles-2026-12.md) :
le ménage et le linge sont les deux services les plus cherchés par les propriétaires,
et le site n'avait aucune page dédiée.

Même habillage épuré que la page Cannes (gen_cannes.py) : peu de blocs, le détail
dans la FAQ.

Faits de la marque uniquement : ménage et linge entre deux séjours, forfait payé par
le voyageur et hors commission de 10 %, ménage organisé avec BNB Cleaning, passage
tracé par des photos et une liste de contrôle. Aucun tarif de ménage ou de linge
n'est écrit : il n'en existe pas de validé.

Lancer : python3 scripts/gen_services_proprietaires.py  puis  python3 scripts/build_seo_index.py
"""
from __future__ import annotations

import gen_cannes as CN
import gen_proprietaires_sud as SUD
import seo_common as C

BNB = "https://bnbcleaning.fr"

STYLE = """<style>
.cn .pas.p5{grid-template-columns:repeat(5,1fr)}
.cn .bnb{max-width:760px;margin:0 auto;text-align:center}
.cn .bnb p{color:#55514A;font-size:1.02rem;margin:0 auto 14px;max-width:40rem}
.cn .bnb .trio{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin:34px 0 30px;text-align:left}
.cn .bnb .trio div{border-top:1px solid #D5C69F;padding-top:14px}
.cn .bnb .trio b{display:block;color:#2C2418;margin-bottom:4px}
.cn .bnb .trio span{color:#6B655B;font-size:.93rem;line-height:1.5}
.cn .bnb a.lien{color:#7C561D;font-weight:600;text-decoration:underline;text-underline-offset:3px}
.cn .bnb .logo{display:block;width:260px;max-width:70%;height:auto;margin:6px auto 22px}
.cn .bnb .aller{display:inline-flex;align-items:center;gap:10px;background:#144473;color:#fff;font-weight:600;padding:15px 28px;border-radius:999px;text-decoration:none;transition:background .2s,transform .2s}
.cn .bnb .aller:hover{background:#0E3358;transform:translateY(-1px)}
.cn .bnb .aller span{transition:transform .2s}
.cn .bnb .aller:hover span{transform:translateX(3px)}
.cn .bnb .seul{font-family:'Playfair Display',Georgia,serif;font-size:1.35rem;color:#2C2418;margin:0 auto 8px}
.cn .tete .avec{display:inline-flex;align-items:center;gap:12px;margin-top:22px;color:#6B655B;font-size:.95rem;text-decoration:none}
.cn .tete .avec img{height:34px;width:auto;display:block}
.cn .tete .avec:hover{color:#2C2418}
.cn #faq .ans a{color:#7C561D}
@media(max-width:820px){.cn .bnb .trio{grid-template-columns:1fr;gap:18px}.cn .pas.p5{grid-template-columns:1fr}}
</style>"""

NAV = [("Propriétaires", "/proprietaires"), ("Ménage", "/menage-airbnb"),
       ("Linge", "/linge-airbnb"), ("Simulateur", "/simulateur-revenus-airbnb")]

FOOTER = [("Nos services", [("Ménage Airbnb", "/menage-airbnb"),
                            ("Linge Airbnb", "/linge-airbnb"),
                            ("Notre offre de gestion", "/proprietaires"),
                            ("Combien coûte une conciergerie", "/combien-coute-une-conciergerie-airbnb"),
                            ("Simulateur de revenus", "/simulateur-revenus-airbnb")]),
          ("Où nous intervenons", [("Conciergerie Airbnb Paris", "/conciergerie-airbnb-paris"),
                                   ("Conciergerie Essonne", "/conciergerie-essonne"),
                                   ("Conciergerie Côte d'Azur", "/conciergerie-cote-d-azur"),
                                   ("Toutes nos villes", "/conciergerie-airbnb-france"),
                                   ("Blog propriétaires", "/blog")])]

VILLES = ("Paris", "Hauts-de-Seine", "Val-de-Marne", "Seine-Saint-Denis", "Côte d'Azur")


def grille(ident: str, surtitre: str, titre: str, chapo: str, items: list, doux: bool = False) -> str:
    blocs = "".join(f"<div><b>{t}</b><span>{d}</span></div>" for t, d in items)
    corps = (f'<span class="eyebrow">{surtitre}</span><h2 class="t">{titre}</h2>'
             f'<p class="chapo">{chapo}</p><div class="inclus">{blocs}</div>')
    if doux:
        return f'<section class="doux rv" id="{ident}"><div class="wrap">{corps}</div></section>'
    return f'<section class="wrap rv" id="{ident}">{corps}</section>'


def etapes(surtitre: str, titre: str, items: list) -> str:
    blocs = "".join(f"<div><b>{t}</b><span>{d}</span></div>" for t, d in items)
    return (f'<section class="wrap rv"><span class="eyebrow">{surtitre}</span>'
            f'<h2 class="t">{titre}</h2><div class="pas p5">{blocs}</div></section>')


LOGO_BNB = "/images/partenaires/bnb-cleaning.png"


def lien_bnb(campagne: str) -> str:
    return f"{BNB}/?utm_source=labelmaisoncg.fr&amp;utm_medium=referral&amp;utm_campaign={campagne}"


def bloc_bnb(campagne: str, objet: str = "le ménage") -> str:
    trio = [
        ("Un seul métier", "Le ménage et le linge des locations courte durée, rien d'autre."),
        ("Des intervenantes indépendantes", "La plateforme les met en relation avec les logements."),
        ("Pour les conciergeries et les hôtes", "Elle travaille avec les deux."),
    ]
    blocs = "".join(f"<div><b>{t}</b><span>{d}</span></div>" for t, d in trio)
    return ('<section class="doux rv" id="bnb-cleaning"><div class="wrap bnb">'
            '<span class="eyebrow">Notre partenaire ménage</span>'
            f'<img class="logo" src="{LOGO_BNB}" alt="BNB Cleaning" width="720" height="200" loading="lazy">'
            '<h2 class="t">Organisé avec BNB Cleaning</h2>'
            '<p>BNB Cleaning est une plateforme de ménage dédiée à la location courte durée, '
            f'créée par l\'équipe de Label Maison. C\'est avec elle que nous organisons {objet} '
            'des logements que nous gérons.</p>'
            f'<div class="trio">{blocs}</div>'
            '<p class="seul">Vous ne cherchez que le&nbsp;ménage&nbsp;?</p>'
            '<p>Vous gérez vous-même votre logement, ou vous êtes une conciergerie : '
            'BNB Cleaning travaille en direct avec vous.</p>'
            f'<a class="aller" href="{lien_bnb(campagne)}" target="_blank" rel="noopener">'
            'Aller sur bnbcleaning.fr <span aria-hidden="true">→</span></a></div></section>')


def page(p: dict) -> str:
    path = "/" + p["slug"]
    url = C.SITE + path
    trail = [("Accueil", "/"), ("Propriétaires", "/proprietaires"), (p["crumb"], path)]
    puces = "".join(f'<span class="badge">{x}</span>' for x in p["puces"])
    parts = [
        C.head(p["title"], p["desc"], path,
               [C.ld_service(p["service"], "France", url, p["desc"], p["offres"]),
                C.ld_faq([(q, C.strip_tags(a)) for q, a in p["faq"]]), C.ld_breadcrumb(trail)]),
        C.header(NAV),
        C.crumb(trail),
        CN.STYLE, STYLE,
        '<main class="cn">',
        f'<section class="wrap tete"><span class="hero-badge">{p["badge"]}</span>'
        f'<h1>{p["h1"]}</h1><p>{p["sub"]}</p><div class="badges">{puces}</div>'
        '<a class="avec" href="#bnb-cleaning">Organisé avec '
        f'<img src="{LOGO_BNB}" alt="BNB Cleaning" width="720" height="200"></a></section>',
        SUD.formulaire_etapes(villes=VILLES, message=p["message"], page_title=p["title"],
                              exemple="Par exemple : Paris, Évry, Cannes"),
    ]
    parts += p["blocs"]
    parts += [
        '<div class="rv">' + C.faq(p["faq_titre"], p["faq"]) + "</div>",
        C.zones("Pour aller plus loin", "Label Maison intervient partout en France.",
                p["liens"], extra=p["extra"]),
        "</main>",
        CN.SCRIPT,
        C.footer(FOOTER, p["tagline"], "Partout en France"),
        C.mobcta("Recevoir mon estimation"),
    ]
    C.write(p["slug"], parts)
    return path


MENAGE = dict(
    slug="menage-airbnb",
    crumb="Ménage Airbnb",
    title="Ménage Airbnb entre chaque séjour, contrôlé en photos",
    desc="Ménage Airbnb après chaque départ, contrôlé en photos et organisé avec BNB Cleaning. "
         "Le forfait est payé par le voyageur : il ne réduit pas vos revenus.",
    service="Ménage de location courte durée entre deux séjours",
    offres=["Ménage entre deux séjours", "Changement du linge", "Contrôle par photos",
            "Liste de contrôle à chaque passage"],
    badge="Service aux propriétaires",
    h1="Le ménage <em>Airbnb</em>, entre chaque séjour",
    sub="Après chaque départ, votre logement est nettoyé, le linge changé et le passage contrôlé "
        "en photos. Vous n'avez personne à appeler.",
    puces=["Payé par <b>le voyageur</b>", "Contrôlé <b>en photos</b>"],
    message="Propriétaire · Ménage Airbnb",
    faq_titre="Vos questions sur le ménage",
    tagline="Ménage Airbnb — <span class=\"font-serif-italic\">un bien confié mérite le même soin "
            "qu'un bien habité</span>.",
    liens=[("Linge Airbnb", "/linge-airbnb"),
           ("Notre offre de gestion", "/proprietaires"),
           ("Combien coûte une conciergerie", "/combien-coute-une-conciergerie-airbnb"),
           ("Avant de choisir une conciergerie", "/questions-avant-de-choisir-une-conciergerie"),
           ("Simulateur de revenus", "/simulateur-revenus-airbnb")],
    extra=("Le ménage est organisé dans le cadre de notre gestion complète. Notre "
           "<a href=\"/proprietaires\"><strong>commission est de 10 %</strong></a> des "
           "réservations, hors forfait ménage."),
    faq=[
        ("Qui paie le ménage ?",
         "Le voyageur. Un forfait ménage et linge est ajouté à chaque réservation. Il ne vient pas "
         "en déduction de vos revenus, et il n'entre pas dans le calcul de notre commission de 10 %."),
        ("Quel est le tarif du ménage ?",
         "Le montant du forfait est fixé par Label Maison. Il est payé par le voyageur : il ne vous "
         "est pas facturé."),
        ("Comment le ménage est-il contrôlé ?",
         "Chaque passage est tracé avec des photos et une liste de contrôle. Le ménage est organisé "
         f"avec <a href=\"{BNB}\" target=\"_blank\" rel=\"noopener\">BNB Cleaning</a>, notre partenaire."),
        ("Comment le ménage est-il déclenché entre deux séjours ?",
         "Automatiquement. L'intervention est déclenchée entre deux séjours, sans appel de votre part."),
        ("Le linge est-il compris ?",
         "Oui. Le linge est renouvelé à chaque rotation. Le détail est sur la page "
         "<a href=\"/linge-airbnb\">Linge Airbnb</a>."),
        ("Proposez-vous le ménage seul, sans la gestion ?",
         "Chez Label Maison, le ménage fait partie de la gestion complète du logement. Pour le "
         f"ménage seul, <a href=\"{BNB}\" target=\"_blank\" rel=\"noopener\">BNB Cleaning</a> "
         "travaille en direct avec les hôtes et les conciergeries."),
        ("Et si un voyageur veut un ménage pendant son séjour ?",
         "C'est possible. Le ménage en cours de séjour est un service facturé au voyageur, pas au "
         "propriétaire."),
        ("Intervenez-vous dans ma ville ?",
         "Label Maison intervient partout en France. Dites-nous où se trouve votre logement dans "
         "le formulaire."),
    ],
)
MENAGE["blocs"] = [
    grille("passage", "À chaque départ", "Ce qui est fait, à chaque fois",
           "Le même passage après chaque séjour, que vous soyez sur place ou à l'autre bout du monde.",
           [("Le logement nettoyé", "Après chaque départ, avant l'arrivée suivante."),
            ("Le linge changé", "Il est renouvelé à chaque rotation."),
            ("Les produits d'accueil", "Ils font partie de la rotation."),
            ("Une liste de contrôle", "Chaque passage est vérifié avec une liste de contrôle."),
            ("Des photos", "Chaque passage est tracé en photos."),
            ("Rien à déclencher", "L'intervention est prévue automatiquement entre deux séjours.")]),
    etapes("Entre deux séjours", "Du départ à l'arrivée suivante",
           [("Le départ", "Le voyageur quitte le logement."),
            ("L'intervention", "Elle est déjà prévue, sans appel de votre part."),
            ("Ménage et linge", "Le logement est nettoyé, le linge changé."),
            ("Le contrôle", "Liste de contrôle et photos du passage."),
            ("L'arrivée", "Le voyageur suivant entre dans un logement prêt.")]),
    bloc_bnb("menage-airbnb"),
]

LINGE = dict(
    slug="linge-airbnb",
    crumb="Linge Airbnb",
    title="Linge Airbnb : fourni, lavé et changé à chaque séjour",
    desc="Linge Airbnb fourni, lavé et changé entre chaque séjour, géré par notre conciergerie. "
         "Le forfait ménage et linge est payé par le voyageur.",
    service="Gestion du linge de location courte durée",
    offres=["Fourniture du linge", "Lavage du linge", "Changement à chaque séjour"],
    badge="Service aux propriétaires",
    h1="Le linge <em>Airbnb</em>, géré pour vous",
    sub="Fourni, lavé et changé entre chaque séjour. Vous n'avez ni lessive à faire, ni stock à suivre.",
    puces=["Linge <b>fourni</b>", "Changé <b>à chaque séjour</b>", "Payé par <b>le voyageur</b>"],
    message="Propriétaire · Linge Airbnb",
    faq_titre="Vos questions sur le linge",
    tagline="Linge Airbnb — <span class=\"font-serif-italic\">un bien confié mérite le même soin "
            "qu'un bien habité</span>.",
    liens=[("Ménage Airbnb", "/menage-airbnb"),
           ("Notre offre de gestion", "/proprietaires"),
           ("Combien coûte une conciergerie", "/combien-coute-une-conciergerie-airbnb"),
           ("Avant de choisir une conciergerie", "/questions-avant-de-choisir-une-conciergerie"),
           ("Simulateur de revenus", "/simulateur-revenus-airbnb")],
    extra=("Le linge est géré dans le cadre de notre gestion complète. Notre "
           "<a href=\"/proprietaires\"><strong>commission est de 10 %</strong></a> des "
           "réservations, hors forfait ménage."),
    faq=[
        ("Qui fournit le linge ?",
         "Le linge est fourni et blanchi dans le cadre de la gestion de votre logement."),
        ("Qui paie le linge ?",
         "Le voyageur. Un forfait ménage et linge est ajouté à chaque réservation. Il ne vient pas "
         "en déduction de vos revenus, et il n'entre pas dans le calcul de notre commission de 10 %."),
        ("À quelle fréquence le linge est-il changé ?",
         "À chaque rotation : après chaque départ, avant l'arrivée suivante."),
        ("Quel est le tarif du linge ?",
         "Aucun tarif séparé pour le propriétaire. Le linge est compris dans le forfait "
         "ménage et linge, payé par le voyageur."),
        ("Proposez-vous la location de linge seule ?",
         "Non. Chez Label Maison, le linge est géré avec le reste du logement, pas à part."),
        ("Comment le passage est-il contrôlé ?",
         "Chaque passage est tracé avec des photos et une liste de contrôle. Le détail est sur la "
         "page <a href=\"/menage-airbnb\">Ménage Airbnb</a>."),
        ("Intervenez-vous dans ma ville ?",
         "Label Maison intervient partout en France. Dites-nous où se trouve votre logement dans "
         "le formulaire."),
    ],
)
LINGE["blocs"] = [
    grille("linge", "À chaque séjour", "Un lit prêt pour chaque voyageur",
           "Le linge suit le rythme des réservations, sans rien vous demander.",
           [("Fourni", "Le linge de la location est fourni."),
            ("Lavé", "Il est blanchi après chaque séjour."),
            ("Changé", "À chaque rotation, avant l'arrivée suivante."),
            ("Contrôlé", "Le passage est tracé en photos, à chaque départ."),
            ("Payé par le voyageur", "Le forfait ménage et linge s'ajoute à sa réservation."),
            ("Rien à gérer", "Ni lessive, ni stock à suivre de votre côté.")]),
    bloc_bnb("linge-airbnb", "le ménage et le linge"),
]


def main() -> list:
    urls = [page(MENAGE), page(LINGE)]
    print(f"Services propriétaires : {', '.join(urls)}")
    return urls


if __name__ == "__main__":
    main()
