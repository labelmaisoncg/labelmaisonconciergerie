# -*- coding: utf-8 -*-
"""« Gestion de villa à … » : six pages pour les propriétaires de villas du Sud.

Intention visée : « gestion de villa + ville » (faire tenir et louer une villa),
distincte de « conciergerie Airbnb + ville » (pages gen_seo_cotedazur) et de
« conciergerie de villa à Saint-Tropez » (page destinée aux vacanciers).
Aucune promesse de revenus, aucun chiffre, aucune équipe locale annoncée, et pas de
photo tant que nous n'avons pas d'image d'une villa de la ville.
"""
from __future__ import annotations

from gen_seo_cotedazur import FOOT_CA, HUB, NAV
from gen_seo_services import build

GESTION = "/gestion-villa-cote-d-azur"

# slug, nom, « à … », secteurs, description, accroche, intro, sections, faq propre, page Airbnb de la ville
VILLES = [
    dict(slug="cannes", nom="Cannes", airbnb="/conciergerie-airbnb-cannes",
         secteurs="la Californie, la Croix-des-Gardes, Super-Cannes et les hauteurs du Cannet",
         sub="Congrès au printemps, familles l'été : une villa cannoise a deux saisons. Nous "
             "préparons la maison pour chacune et nous l'entretenons le reste de l'année.",
         intro=[
             "À Cannes, une villa ne se loue pas seulement en juillet et en août. Le MIPIM en mars, "
             "le Festival en mai, les Cannes Lions en juin et le MIPCOM en octobre amènent des "
             "sociétés qui cherchent une maison entière, pour quelques nuits, avec un service "
             "impeccable.",
             "Nous gérons la villa de bout en bout : annonce, prix, voyageurs, ménage, linge, "
             "piscine, jardin et petites réparations. Vous gardez les semaines que vous voulez.",
         ],
         sections=[
             ("Congrès ou vacances : deux préparations différentes", [
                 "Une équipe de congrès veut des lits séparés, une connexion fiable, des bureaux "
                 "possibles et un départ simple. Une famille en août veut une piscine prête, du "
                 "linge de plage et une cuisine complète. La même villa peut servir aux deux, à "
                 "condition de changer la préparation et l'annonce.",
                 "Nous fixons avec vous les dates ouvertes à l'un et à l'autre, bien avant "
                 "l'ouverture des réservations.",
             ]),
             ("Sur les hauteurs, l'accès compte autant que la vue", [
                 "Rues en pente, portails, stationnement : à la Californie ou à la Croix-des-Gardes, "
                 "une arrivée ratée gâche le séjour. Nous préparons un plan d'accès clair, les codes "
                 "et le stationnement avant chaque venue.",
             ]),
         ],
         faq=[("Peut-on louer la villa seulement pendant les congrès ?",
               "Oui. Vous pouvez n'ouvrir que quelques semaines, par exemple le Festival et le "
               "MIPIM, et garder la maison le reste de l'année. Nous assurons l'entretien entre-temps.")]),
    dict(slug="antibes", nom="Antibes", airbnb="/conciergerie-airbnb-antibes",
         secteurs="le Cap d'Antibes, la Garoupe, la Salis et Juan-les-Pins",
         sub="Cap d'Antibes, Garoupe, Juan-les-Pins : l'air marin est un atout et une contrainte. "
             "Nous louons votre villa et nous veillons sur ce que le sel abîme.",
         intro=[
             "Au Cap d'Antibes, une villa se vit entre la mer et les pins. C'est ce que cherchent "
             "les voyageurs, et c'est aussi ce qui use la maison : sel sur les menuiseries, aiguilles "
             "dans la piscine, volets et climatisations exposés au vent.",
             "Nous prenons en charge la location et l'entretien ensemble. Une seule organisation "
             "suit le calendrier, les ménages, la piscine et les interventions.",
         ],
         sections=[
             ("Entretenir une villa en bord de mer", [
                 "Rinçage des extérieurs, contrôle des unités de climatisation, vérification des "
                 "volets et du mobilier de jardin : en bord de mer, ces gestes se programment. Les "
                 "oublier se paie au moment où la maison est pleine.",
                 "Nous établissons un calendrier d'entretien à la première visite, et chaque passage "
                 "donne lieu à un compte rendu avec photos.",
             ]),
             ("Une clientèle de séjours longs", [
                 "Entre le port Vauban, les plages de la Garoupe et le festival de jazz de Juan en "
                 "juillet, on vient souvent à Antibes pour une semaine ou plus. Moins de rotations, "
                 "c'est moins d'usure, mais une maison qui doit tenir sans incident pendant tout le "
                 "séjour.",
             ]),
         ],
         faq=[("Vous occupez-vous aussi du jardin et de la pinède ?",
               "Oui. Nous organisons l'entretien du jardin, avec votre jardinier s'il vous convient "
               "ou avec un professionnel choisi avec vous.")]),
    dict(slug="saint-tropez", nom="Saint-Tropez", airbnb="/conciergerie-airbnb-saint-tropez",
         secteurs="les Parcs, les Canebiers, les Salins, Ramatuelle et Gassin",
         sub="Une saison courte, des voyageurs exigeants, des routes saturées l'été. À "
             "Saint-Tropez, tout se joue dans la préparation. Nous nous en chargeons.",
         intro=[
             "Dans le golfe, l'essentiel de la saison tient en quelques semaines. Une panne de "
             "piscine ou un ménage en retard en plein mois d'août ne se rattrape pas : la semaine "
             "suivante est déjà occupée.",
             "Nous préparons la villa avant l'été, nous gérons les séjours pendant la saison, puis "
             "nous surveillons la maison l'hiver. Vous décidez des dates que vous gardez.",
         ],
         sections=[
             ("Anticiper, parce que la route est pleine", [
                 "L'été, la circulation vers la presqu'île rend chaque déplacement incertain. Le "
                 "linge, les produits et les pièces de rechange courantes doivent être sur place "
                 "avant les arrivées, pas dans un véhicule à l'arrêt.",
                 "Nous constituons ce stock avec vous au printemps et nous calons les passages de "
                 "ménage, de piscine et de jardin en dehors des heures chargées.",
             ]),
             ("L'arrière-saison vaut la peine", [
                 "Les Voiles de Saint-Tropez, à la charnière de septembre et d'octobre, prolongent "
                 "la saison. Ouvrir la villa hors du cœur de l'été permet de garder août pour vous "
                 "si vous le souhaitez.",
             ]),
         ],
         faq=[("Intervenez-vous aussi à Ramatuelle, Gassin et Grimaud ?",
               "Oui. Indiquez la commune et l'accès dans votre demande : nous organisons la visite.")]),
    dict(slug="sainte-maxime", nom="Sainte-Maxime", airbnb="/conciergerie-airbnb-sainte-maxime",
         secteurs="la Nartelle, Guerrevieille, le Sémaphore et les collines",
         sub="Face à Saint-Tropez, Sainte-Maxime accueille des familles qui reviennent. Nous "
             "tenons votre villa prête pour elles, et pour vous.",
         intro=[
             "Sainte-Maxime a les plages, le calme et la navette maritime vers Saint-Tropez. Les "
             "villas y accueillent surtout des familles et des groupes d'amis, pour une ou deux "
             "semaines, avec des attentes simples : une piscine propre, des lits confortables, une "
             "réponse rapide.",
             "Nous gérons l'annonce, les voyageurs, le ménage, le linge et les extérieurs. Vous "
             "recevez un relevé chaque mois.",
         ],
         sections=[
             ("Une villa pensée pour les familles", [
                 "Lit bébé, sécurité de la piscine, vaisselle en nombre suffisant, jeux d'extérieur : "
                 "ces détails décident une famille à réserver, puis à revenir. Nous les passons en "
                 "revue à la première visite et nous vous disons lesquels valent la dépense.",
                 "La sécurité de la piscine n'est pas un détail : un dispositif conforme est "
                 "obligatoire pour les piscines privées de plein air, enterrées ou semi-enterrées. Nous vérifions qu'il est en place.",
             ]),
             ("Une maison vide huit mois ne s'entretient pas seule", [
                 "Hors saison, une villa souffre du silence : humidité, orages d'automne, filtration "
                 "arrêtée. Nous passons régulièrement, nous aérons, nous contrôlons après les "
                 "intempéries et nous vous envoyons des photos.",
             ]),
         ],
         faq=[("Acceptez-vous les groupes ?",
               "Vous fixez la règle : nombre de personnes, fêtes interdites, âge minimum. Nous "
               "l'écrivons dans l'annonce et nous la rappelons avant chaque arrivée.")]),
    dict(slug="mougins", nom="Mougins", airbnb="/conciergerie-airbnb-mougins",
         secteurs="le vieux village, le Val de Mougins, Font de l'Orme et les abords des golfs",
         sub="Grand terrain, piscine, calme à quelques minutes de Cannes : une villa à Mougins "
             "demande un vrai suivi. Nous assurons la location et l'entretien.",
         intro=[
             "À Mougins, on choisit une maison pour son terrain autant que pour ses chambres. "
             "Piscine, oliviers, pelouse, portail, éclairage : les extérieurs représentent souvent "
             "plus de travail que l'intérieur.",
             "Nous coordonnons tout au même endroit. Le jardinier ne passe pas pendant la sieste "
             "des voyageurs, la piscine est contrôlée avant l'arrivée, et le ménage suit le départ.",
         ],
         sections=[
             ("Trois clientèles, un seul calendrier", [
                 "Des familles l'été, des golfeurs au printemps et à l'automne, des congressistes de "
                 "Cannes qui préfèrent dormir au calme : Mougins se loue sur une longue période. Nous "
                 "réglons les durées minimales et les prix selon ces trois publics.",
             ]),
             ("Débroussaillage, arrosage, piscine : le terrain d'abord", [
                 "Dans les secteurs proches des bois, le débroussaillage est une obligation du "
                 "propriétaire. Nous vous aidons à le programmer, avec l'arrosage et le traitement "
                 "de l'eau, pour que rien n'arrive en pleine saison.",
             ]),
         ],
         faq=[("Gérez-vous une villa que je ne loue pas ?",
               "Oui. Nous pouvons assurer seulement l'entretien, les visites et la préparation "
               "avant vos venues, puis ouvrir la location plus tard si vous changez d'avis.")]),
    dict(slug="saint-jean-cap-ferrat", nom="Saint-Jean-Cap-Ferrat",
         airbnb="/conciergerie-airbnb-saint-jean-cap-ferrat",
         secteurs="la pointe Saint-Hospice, Passable, Paloma et le centre du village",
         sub="Au Cap-Ferrat, la discrétion passe avant tout. Nous gérons votre villa sans bruit : "
             "séjours choisis, maison suivie, adresse jamais communiquée publiquement.",
         intro=[
             "Une presqu'île calme, beaucoup de résidences secondaires, des propriétaires souvent "
             "absents : à Saint-Jean-Cap-Ferrat, confier sa maison est d'abord une affaire de "
             "confiance.",
             "Nous vous proposons un seul interlocuteur, un calendrier que vous validez et un compte "
             "rendu après chaque passage. La villa peut être louée quelques semaines, ou simplement "
             "tenue prête pour vous.",
         ],
         sections=[
             ("Louer peu, choisir qui l'on reçoit", [
                 "Ici, mieux vaut quelques longs séjours bien choisis qu'un calendrier plein. Vous "
                 "pouvez demander à valider chaque réservation : nous vous présentons la demande, "
                 "vous décidez.",
                 "L'adresse exacte n'apparaît pas dans l'annonce. Elle est transmise aux voyageurs "
                 "une fois la réservation confirmée.",
             ]),
             ("Une maison prête, même à l'improviste", [
                 "Vous arrivez demain ? La maison est aérée, les lits sont faits, la piscine est "
                 "claire et le réfrigérateur rempli selon votre liste. C'est ce que permet un suivi "
                 "régulier toute l'année.",
             ]),
         ],
         faq=[("Pouvez-vous travailler avec mon personnel de maison ?",
               "Oui. Gardien, gouvernante, jardinier ou chef : nous nous coordonnons avec les "
               "personnes en place, sans rien changer à ce qui fonctionne.")]),
]


def spec(v: dict) -> dict:
    nom, slug = v["nom"], f"gestion-villa-{v['slug']}"
    autres = [(f"Villa à {a['nom']}", f"/gestion-villa-{a['slug']}") for a in VILLES if a is not v]
    # « Saint-Tropez » ne se coupe pas en deux dans le titre.
    insecable = ' style="white-space:nowrap"' if len(nom) < 14 else ""
    return dict(
        slug=slug,
        title=(f"Gestion de villa à {nom} — location et entretien"
               if len(nom) < 18 else f"Gestion de villa à {nom}"),
        desc=f"Confiez votre villa à {nom} : location saisonnière, voyageurs, ménage, linge, "
             f"piscine, jardin et visites hors saison.",
        crumb=f"Gestion de villa à {nom}",
        trail=[("Accueil", "/"), ("Côte d'Azur", HUB), ("Gestion de villa", GESTION)], nav=NAV,
        service_type=f"Gestion de villa à {nom}", area=nom,
        offers=["Location saisonnière", "Accueil des voyageurs", "Ménage et linge",
                "Suivi de la piscine et du jardin", "Visites hors saison"],
        badge=f"{nom} · Villas",
        h1=f"Gestion de villa à <span class=\"font-serif-italic\"{insecable}>{nom}</span>",
        sub=v["sub"], cta="Confier ma villa", mobcta="Confier ma villa",
        puces=["Location <b>saisonnière</b>", "Piscine & <b>jardin</b>",
               "Ménage & <b>linge</b>", "Suivi <b>hors saison</b>"],
        intro=v["intro"] + [f"Secteurs concernés : {v['secteurs']}."],
        cards=("Ce que nous prenons en charge", "Vous choisissez tout, ou seulement une partie.", [
            ("La location", "Annonce, photos, prix, réservations et échanges avec les voyageurs."),
            ("Le ménage et le linge", "Remise en état complète entre deux séjours, linge compris."),
            ("La piscine et le jardin", "Passages programmés autour des séjours, avec vos "
             "prestataires si vous en êtes satisfait."),
            ("Les réparations", "Nous faisons intervenir un artisan et nous vous demandons votre "
             "accord avant toute dépense importante."),
            ("L'accueil", "Arrivée préparée, consignes claires, réponse aux voyageurs 7 j/7."),
            ("L'hiver", "Visites, aération, contrôle après intempérie, photos à l'appui."),
        ]),
        sections=v["sections"],
        steps=("Comment ça se passe", [
            ("1. Vous nous décrivez la villa", "Commune, chambres, piscine, semaines à garder."),
            ("2. Nous la visitons", "État de la maison, extérieurs, accès, prestataires en place."),
            ("3. Vous recevez une proposition", "Services, calendrier et prix, écrits noir sur blanc."),
            ("4. Nous préparons la saison", "Mise en état, photos, annonce, ouverture des dates."),
        ]),
        why=("Ce que vous gardez en main", [
            ("Vos dates", "Vous bloquez vos semaines avant l'ouverture des réservations."),
            ("Vos règles", "Nombre de personnes, animaux, fêtes, durée minimale : c'est vous qui fixez."),
            ("Vos dépenses", "Aucune dépense importante sans votre accord."),
            ("Votre discrétion", "Ni votre nom ni votre adresse ne sont publiés sur notre site."),
        ]),
        zones=("Nos autres secteurs", "", autres + [("Toute la Côte d'Azur", GESTION)],
               f"Vous avez plutôt un appartement ? Voir notre <a href=\"{v['airbnb']}\"><strong>"
               f"conciergerie Airbnb à {nom}</strong></a>."),
        faq_title=f"Questions fréquentes — villa à {nom}",
        faq=v["faq"] + [
            ("Combien coûte la gestion d'une villa ?",
             "Une commission sur les revenus locatifs, et un forfait pour l'entretien hors location "
             "si vous le demandez. Les deux sont chiffrés dans la proposition, après la visite."),
            ("Quelles démarches pour louer ma villa en saisonnier ?",
             "Une déclaration du meublé de tourisme et un numéro d'enregistrement à afficher sur "
             "l'annonce. Selon la commune, une autorisation de changement d'usage peut aussi être "
             "nécessaire : nous le vérifions avec vous auprès de la mairie avant de publier."),
            ("Puis-je garder mes prestataires ?",
             "Oui. Si votre piscinier ou votre jardinier vous convient, nous calons simplement ses "
             "passages sur le calendrier des séjours."),
        ],
        form=(f"Confiez-nous votre villa à {nom}",
              "Nombre de chambres, piscine, semaines que vous souhaitez garder : dites-nous "
              "l'essentiel, nous revenons vers vous avec une proposition.",
              nom, "Gestion de villa"),
        footer=FOOT_CA,
        tagline=f"Gestion de villa à {nom} : location, entretien et "
                "<span class=\"font-serif-italic\">suivi toute l'année</span>.",
        lieu="Paris · Côte d'Azur",
    )


def main() -> list:
    urls = [build(spec(v)) for v in VILLES]
    print(f"Villas du Sud : {len(urls)} pages")
    return urls


if __name__ == "__main__":
    main()
