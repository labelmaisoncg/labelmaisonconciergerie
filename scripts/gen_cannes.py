# -*- coding: utf-8 -*-
"""Page « Conciergerie Airbnb à Cannes » (/conciergerie-airbnb-cannes).

Page écrite à la main pour Cannes, priorité de l'été 2027. Elle remplace la page
du gabarit national (gen_seo_france.py ne génère plus Cannes).

Tout ce qui est chiffré ou réglementaire vient d'une source publique, relevée le
3 décembre 2026 et liée dans la page : mairie de Cannes, portail de la taxe de
séjour de la Ville, service-public, INSEE, Palais des Festivals. Ce qui n'a pas pu
être confirmé à la source (changement d'usage, quotas, dates exactes de certains
salons) est écrit comme tel, jamais comme acquis.

Faits de la marque : commission de 10 % hors forfait ménage, ménage payé par le
voyageur, co-hôte sur Airbnb, aucune promesse de revenus, aucun avis inventé.

Lancer : python3 scripts/gen_cannes.py  puis  python3 scripts/build_seo_index.py
"""
from __future__ import annotations

import gen_proprietaires_sud as SUD
import gen_seo_france as F
import seo_common as C

SLUG = "conciergerie-airbnb-cannes"
PATH = "/" + SLUG
TITLE = "Conciergerie Airbnb à Cannes : commission de 10 %"
DESC = ("Conciergerie Airbnb à Cannes : annonce, prix, voyageurs, ménage. Commission de 10 %, "
        "sans frais d'entrée. Règles de la mairie et congrès 2027 expliqués.")
RELEVE = "décembre 2026"

# Sources publiques (relevées le 3 décembre 2026).
S_MAIRIE = ("https://www.cannes.com/fr/mairie/renseignements-et-demarches-administratives/"
            "location-tourisme/declaration-d-un-meuble-de-tourisme.html")
S_TELESERVICE = "https://taxedesejour.ofeaweb.fr/ts/cannes"
S_TARIFS = "https://taxedesejour.ofeaweb.fr/ts/cannes/LienTarifs/Index/"
S_SP_MEUBLE = "https://www.service-public.gouv.fr/particuliers/vosdroits/F2043"
S_SP_120 = "https://www.service-public.gouv.fr/particuliers/vosdroits/F33175"
S_SP_FISC = "https://www.service-public.gouv.fr/particuliers/actualites/A18880"
S_INSEE = "https://www.insee.fr/fr/statistiques/2011101?geo=COM-06029"
S_PALAIS = ("https://www.palaisdesfestivals.com/app/uploads/cannes-palais/2026/07/"
            "CP_societe_a_mission_VF.pdf")
S_AGENDA = "https://www.palaisdesfestivals.com/agenda/"


def src(url: str, label: str) -> str:
    return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'


STYLE = """<style>
.tabwrap{overflow-x:auto;margin-top:22px;border:1px solid #ECE3D0;border-radius:14px;background:#fff}
.tab{width:100%;border-collapse:collapse;font-size:.95rem;min-width:520px}
.tab th,.tab td{padding:12px 16px;text-align:left;border-bottom:1px solid #ECE3D0;vertical-align:top}
.tab th{font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:#8A7A52;background:#F4F1EA}
.tab tr:last-child td{border-bottom:0}
.tab td:first-child{font-weight:600;color:#2C2418}
.source{font-size:.82rem;color:#6B655B;margin-top:12px}
.source a{color:#7C561D}
</style>"""


def tableau(titre: str, lead: str, entetes: list, lignes: list, note: str, ident: str = "") -> str:
    th = "".join(f"<th scope=\"col\">{h}</th>" for h in entetes)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in lignes)
    i = f' id="{ident}"' if ident else ""
    return (f'<section class="wrap"{i}><h2>{titre}</h2><p class="lead">{lead}</p>'
            f'<div class="tabwrap"><table class="tab"><thead><tr>{th}</tr></thead>'
            f'<tbody>{tr}</tbody></table></div><p class="source">{note}</p></section>')


CONGRES = [
    ("MIDEM", "19 au 21 janvier 2027", "Musique"),
    ("Canneseries", "11 au 16 février 2027", "Séries"),
    ("Festival International des Jeux", "26 au 28 février 2027", "Grand public"),
    ("MIPIM", "16 au 19 mars 2027", "Immobilier"),
    ("Festival de Cannes", "11 au 22 mai 2027", "Cinéma"),
    ("Cannes Lions", "21 au 25 juin 2027", "Publicité"),
    ("Cannes Yachting Festival", "Septembre 2027", "Nautisme"),
    ("TFWA World Exhibition", "Automne 2027, dates non publiées", "Commerce hors taxes"),
    ("MIPCOM", "18 au 21 octobre 2027", "Audiovisuel"),
    ("MAPIC", "3 et 4 novembre 2027", "Immobilier commercial"),
    ("ILTM", "Fin novembre ou début décembre, dates non publiées", "Voyage de luxe"),
]

TAXE = [
    ("Meublé 5 étoiles", "3,30 €", "4,42 €"),
    ("Meublé 4 étoiles", "2,50 €", "3,35 €"),
    ("Meublé 3 étoiles", "1,60 €", "2,14 €"),
    ("Meublé 2 étoiles", "0,95 €", "1,27 €"),
    ("Meublé 1 étoile", "0,80 €", "1,07 €"),
    ("Meublé non classé", "5 % du prix de la nuit par personne, plafonné à 4,60 €",
     "6,16 € au plafond"),
]

QUARTIERS = [
    ("La Croisette",
     "Le front de mer. Sa partie ouest est à quelques minutes à pied du Palais des Festivals. "
     "C'est l'adresse que cherchent les "
     "congressistes : ils veulent rejoindre leur salon sans voiture. Un logement ici se loue "
     "d'abord sur son emplacement, puis sur sa vue."),
    ("La Banane et le Carré d'Or",
     "Le centre commerçant, entre la rue d'Antibes et la mer. Tout se fait à pied : Palais, "
     "plages, restaurants. Les studios et les deux-pièces conviennent bien aux voyageurs seuls "
     "ou à deux pendant les salons. C'est l'un des quartiers cités dans l'annonce de quotas "
     "de la Ville : à vérifier avant tout projet."),
    ("Le Suquet",
     "La vieille ville, au-dessus du vieux port et du marché Forville. Du charme, des ruelles "
     "et des escaliers. L'annonce doit dire clairement l'accès : étage, marches, stationnement. "
     "Le Suquet est aussi cité dans l'annonce de quotas de la Ville."),
    ("La Californie",
     "La colline résidentielle à l'est : villas, résidences avec piscine, vue sur la baie. "
     "La voiture est souvent nécessaire. Ces biens se louent à la semaine, à des familles ou à des "
     "groupes, et demandent un entretien suivi (piscine, jardin)."),
    ("Palm Beach et la Pointe Croisette",
     "Le bout de la Croisette, entre deux plages. Plus calme que le centre, avec la mer des "
     "deux côtés. Un secteur qui plaît autant l'été qu'aux congressistes prêts à marcher un peu."),
    ("Cannes La Bocca",
     "L'ouest de la ville, le long des plages du Midi. Des prix à la nuit souvent plus doux, "
     "des logements souvent plus grands, une clientèle de familles en été. Le Palais est plus loin : "
     "l'annonce doit donner le temps de trajet réel."),
    ("Le Petit Juas, Prado et République",
     "Les quartiers d'habitation derrière le centre. On y vit à l'année, les immeubles sont "
     "des copropriétés classiques. Ici comme ailleurs à Cannes, lisez le règlement de "
     "copropriété avant tout projet de location."),
    ("La Croix-des-Gardes",
     "La colline à l'ouest du centre, autour du parc naturel. Du calme, de la verdure, des "
     "vues. Comme à la Californie, la voiture est souvent nécessaire et le stationnement doit être "
     "prévu dans l'annonce."),
]

INCLUS = [
    ("L'annonce",
     "Nous rédigeons l'annonce, choisissons l'ordre des photos et tenons la description à jour. "
     "À Cannes, elle dit ce que le voyageur veut savoir tout de suite : le temps à pied "
     "jusqu'au Palais, l'étage, l'ascenseur, le stationnement."),
    ("Les prix",
     "Le prix de chaque nuit est ajusté selon la saison et le calendrier du Palais. Une semaine "
     "de salon ne se vend pas comme une semaine de novembre, et elle se prépare des mois avant."),
    ("Les voyageurs",
     "Nous répondons aux demandes avant, pendant et après le séjour. Vous n'avez aucun message "
     "à traiter, y compris le soir et le week-end."),
    ("Les arrivées et les départs",
     "Chaque arrivée est préparée, chaque départ est contrôlé. Les consignes d'accès sont "
     "envoyées au voyageur avant son séjour."),
    ("Le ménage et le linge",
     "Le logement est nettoyé et le linge changé entre deux séjours. Ce forfait est payé par "
     "le voyageur : il ne vient pas en déduction de vos revenus."),
    ("Le relevé mensuel",
     "Chaque mois, vous recevez le détail des réservations et des revenus de votre logement."),
]

FAQ = [
    ("Combien coûte votre conciergerie à Cannes ?",
     "Notre commission est de 10 % du montant de vos réservations, hors forfait ménage. Il n'y a "
     "ni frais d'entrée ni abonnement : un mois sans réservation ne vous coûte aucune commission."),
    ("Qui paie le ménage et le linge ?",
     "Le voyageur. Un forfait ménage et linge est ajouté à chaque réservation. Il ne vient pas en "
     "déduction de vos revenus."),
    ("Faut-il déclarer son logement à la mairie de Cannes ?",
     "Oui, dans tous les cas : logement classé ou non, résidence principale ou secondaire. La "
     "déclaration se fait sur le téléservice de la Ville. Elle donne un numéro d'enregistrement "
     "de 13 caractères, à afficher sur chaque annonce. La mairie indique une amende pouvant aller "
     "jusqu'à 5 000 € à défaut de déclaration. Un téléservice national doit remplacer cette "
     "démarche : nous suivons sa mise en service."),
    ("Combien de nuits puis-je louer ma résidence principale ?",
     "120 jours par an, selon la page de la mairie de Cannes consultée en décembre 2026. La loi "
     "permet à une commune d'abaisser ce plafond à 90 jours. Nous vérifions la "
     "règle en vigueur avant chaque mise en ligne."),
    ("Y a-t-il des quotas ou un changement d'usage à Cannes ?",
     "C'est à vérifier logement par logement. La Ville a annoncé en août 2025 des quotas dans "
     "les quartiers les plus tendus (la Banane, le Suquet), pour une application prévue en 2026. "
     "Nous n'avons pas trouvé le texte voté à la date de rédaction. Avant de prendre un "
     "logement, nous vérifions donc sa situation auprès de la mairie."),
    ("Puis-je louer seulement pendant les congrès et garder l'été pour moi ?",
     "Oui. Vous ouvrez les périodes que vous voulez louer, et nous ne gérons que celles-là. "
     "Vous pouvez garder vos semaines d'été et louer le reste de l'année."),
    ("Qui collecte la taxe de séjour ?",
     "Les plateformes qui encaissent le séjour, comme Airbnb ou Booking, la collectent auprès du "
     "voyageur. À Cannes, le loueur doit quand même transmettre à la Ville, chaque trimestre, le "
     "détail de ses locations. Nous préparons ce détail avec vous."),
    ("Mon règlement de copropriété peut-il m'interdire de louer ?",
     "Oui. Une clause d'habitation « exclusivement bourgeoise » interdit le meublé de tourisme, "
     "et les règlements établis depuis le 21 novembre 2024 doivent dire s'il est autorisé. Vous "
     "devez aussi informer le syndic que votre logement est déclaré en meublé de tourisme. Nous lisons le règlement "
     "avec vous avant de commencer."),
    ("Faut-il faire classer son meublé ?",
     "Ce n'est pas obligatoire, mais c'est souvent utile à Cannes. Un meublé classé paie une "
     "taxe de séjour fixe, souvent plus basse dès que le prix de la nuit monte, et il ouvre "
     "droit à un abattement fiscal plus élevé. Le classement est payant et valable cinq ans."),
    ("Qui encaisse l'argent des réservations ?",
     "Les voyageurs paient sur la plateforme. Sur Airbnb, Label Maison intervient comme co-hôte : "
     "la plateforme vous verse vos revenus et nous verse notre commission, sans que vos fonds "
     "passent par nous."),
    ("Promettez-vous un niveau de revenus ?",
     "Non. Les revenus d'un logement dépendent de son adresse, de sa surface, de la saison et de "
     "la demande. Nous nous engageons sur les moyens : une annonce soignée, un prix suivi, un "
     "logement prêt à chaque arrivée. L'estimation que nous vous remettons s'appuie sur des "
     "logements comparables, et elle reste une estimation."),
    ("Gérez-vous aussi les villas ?",
     "Oui : appartements, villas, résidences avec piscine. Pour une villa, l'entretien de la "
     "piscine et du jardin s'organise avant la saison. Voir aussi notre page sur la "
     "<a href=\"/gestion-villa-cote-d-azur\">gestion de villa sur la Côte d'Azur</a>."),
    ("Quand faut-il vous contacter pour la saison 2027 ?",
     "Le plus tôt est le mieux. Le premier grand salon de l'année arrive dès janvier et le "
     "Festival en mai. Annonce, photos, prix, déclaration, ménage : un logement confié cet hiver "
     "est prêt pour les salons du printemps."),
]


def main() -> str:
    url = C.SITE + PATH
    v = next(x for x in F.V if x[1] == "cannes")
    i = F.V.index(v)
    voisines = F.by_region(v)
    trail = [("Accueil", "/"), ("Côte d'Azur", "/conciergerie-cote-d-azur"), ("Cannes", PATH)]

    parts = [
        C.head(TITLE, DESC, PATH,
               [C.ld_service("Conciergerie Airbnb et gestion de location courte durée à Cannes",
                             "Cannes", url, DESC,
                             ["Création et tenue de l'annonce", "Tarification",
                              "Accueil des voyageurs", "Ménage et linge",
                              "Relevé mensuel"]),
                C.ld_faq([(q, C.strip_tags(a)) for q, a in FAQ]), C.ld_breadcrumb(trail)],
               image=f"{C.SITE}/images/real/gestion-villa.jpg"),
        C.header([("Côte d'Azur", "/conciergerie-cote-d-azur"), ("France", F.HUB),
                  ("Simulateur", "/simulateur-revenus-airbnb"),
                  ("Propriétaires", "/proprietaires-cote-d-azur")]),
        C.crumb(trail),
        C.hero("Cannes · Alpes-Maritimes",
               "Conciergerie Airbnb à <span class=\"font-serif-italic\">Cannes</span>",
               "Vous avez un appartement ou une villa à Cannes. Nous nous occupons de l'annonce, "
               "des prix, des voyageurs et du ménage, congrès après congrès. Vous gardez vos "
               "dates, vous recevez vos revenus.",
               "real/gestion-villa.jpg", "Villa avec piscine",
               ["Commission de <b>10 %</b>", "Ni frais d'entrée <b>ni abonnement</b>",
                "Estimation <b>gratuite</b>"]),
        STYLE,
        SUD.formulaire_etapes(
            villes=("Cannes", "Le Cannet", "Mandelieu-la-Napoule", "Mougins", "Antibes"),
            message="Propriétaire · Cannes", page_title=TITLE, ville_defaut="Cannes",
            exemple="Par exemple : Cannes, Le Cannet"),
        C.texte([
            "Cannes ne ressemble à aucune autre ville de la Côte. Selon l'INSEE, "
            "<strong>44,2 % de ses logements sont des résidences secondaires</strong> ou des "
            "logements occasionnels (recensement 2023). Beaucoup restent fermés une grande partie "
            f"de l'année. {src(S_INSEE, 'Source : INSEE')}.",
            "En face, le Palais des Festivals tourne presque toute l'année. En 2025, il a "
            "accueilli <strong>168 événements sur 340 jours d'activité</strong>, dont 79 "
            "professionnels, et près de 380 000 professionnels accrédités. "
            f"{src(S_PALAIS, 'Source : Palais des Festivals')}.",
            "Un logement à Cannes peut donc viser deux clientèles : les vacanciers l'été, les "
            "congressistes le reste de l'année. C'est ce double calendrier que nous gérons pour "
            "vous.",
        ], titre="Pourquoi Cannes attire des voyageurs toute l'année"),
        tableau(
            "Le calendrier 2027 des congrès à Cannes",
            "Ce sont ces semaines qui font l'année d'un logement cannois. Les voyageurs "
            "réservent tôt, souvent plusieurs mois avant.",
            ["Événement", "Dates 2027", "Public"], CONGRES,
            f"Dates relevées en {RELEVE} sur {src(S_AGENDA, 'l’agenda du Palais des Festivals')} "
            "et les sites des organisateurs. Quand le jour exact n'était pas confirmé à la "
            "source, seul le mois est indiqué. Vérifiez toujours les dates avant de bloquer "
            "votre calendrier.", ident="congres"),
        C.texte([
            "<strong>Avant le salon.</strong> Le prix et la durée minimale de séjour se règlent "
            "des mois à l'avance. Un logement ouvert trop tard, ou à un prix d'été, passe à côté "
            "de la semaine.",
            "<strong>Pendant le salon.</strong> Un congressiste arrive tard, repart tôt et n'a "
            "pas de temps à perdre. Wi-Fi qui fonctionne, accès simple, réponse rapide : c'est ce "
            "qu'il note.",
            "<strong>Entre deux salons.</strong> Les semaines calmes se remplissent avec des "
            "séjours plus longs et un prix adapté, plutôt qu'en laissant le logement vide.",
        ], titre="Ce qu'un congrès change pour votre logement"),
        C.cartes("Cannes, quartier par quartier",
                 "Un même logement ne se loue pas de la même façon selon son adresse. Voici ce "
                 "que chaque secteur change pour une location courte durée.",
                 QUARTIERS, cols="g2", ident="quartiers"),
        C.cartes("Ce que comprend la commission de 10 %",
                 "Une seule commission, calculée sur le montant de vos réservations, hors forfait "
                 "ménage. Ni frais d'entrée, ni abonnement.",
                 INCLUS, ident="commission"),
        C.texte([
            "Nous avons relevé les pages publiques d'une dizaine de conciergeries présentes à "
            f"Cannes ({RELEVE}). La commission affichée y est le plus souvent autour de 20 %, "
            "parfois plus, parfois avec des frais d'entrée.",
            "La nôtre est de <strong>10 %</strong>. Comparez toujours à périmètre égal : ce que "
            "la commission comprend, sur quelle base elle est calculée, et qui paie le ménage.",
        ], titre="10 %, à comparer avec ce qui se pratique à Cannes"),
        C.texte([
            "<strong>La déclaration est obligatoire pour tous.</strong> Logement classé ou non, "
            "résidence principale ou secondaire : un meublé de tourisme se déclare à la Ville de "
            "Cannes. Vous recevez un numéro d'enregistrement de 13 caractères, à afficher sur "
            "chaque annonce. La mairie indique une amende pouvant aller jusqu'à 5 000 € à défaut "
            f"de déclaration. {src(S_MAIRIE, 'Source : Ville de Cannes')}. À ce jour, la démarche se fait sur "
            f"{src(S_TELESERVICE, 'le téléservice de la Ville')}.",
            "<strong>Résidence principale : 120 jours par an.</strong> C'est le plafond indiqué "
            "par la mairie. La loi permet à une commune de l'abaisser à 90 jours. "
            f"{src(S_SP_120, 'Source : service-public')}.",
            "<strong>Changement d'usage et quotas : à vérifier logement par logement.</strong> "
            "La Ville a annoncé en août 2025 des quotas dans les quartiers les plus tendus (la "
            "Banane, le Suquet), pour une application prévue en 2026. Nous n'avons pas trouvé le "
            f"texte voté à la date de rédaction ({RELEVE}). Nous vérifions donc la situation de "
            "chaque logement auprès de la mairie avant de le prendre.",
            "<strong>Un enregistrement national arrive.</strong> Un téléservice national doit "
            "remplacer la déclaration en mairie. Les numéros délivrés par la Ville devront être "
            f"renouvelés, puis ne seront plus valables. {src(S_SP_FISC, 'Source : service-public')}. "
            "Nous suivons sa mise en service pour les logements que nous gérons.",
            "<strong>La copropriété.</strong> Les règlements établis depuis le 21 novembre 2024 "
            "doivent dire si le meublé de tourisme est autorisé. Dans les règlements plus "
            "anciens, une clause d'habitation « exclusivement bourgeoise » l'interdit. Vous devez "
            f"aussi informer le syndic que le logement est déclaré en meublé de tourisme. "
            f"{src(S_SP_MEUBLE, 'Source : service-public')}.",
        ], titre="Louer à Cannes : les règles de la mairie",
            lead="Ce que nous avons vérifié à la source, et ce qui ne l'est pas encore."),
        tableau(
            "La taxe de séjour à Cannes en 2026",
            "Elle est payée par le voyageur, par personne et par nuit. Une taxe additionnelle de "
            "34 % s'ajoute au tarif voté par la Ville.",
            ["Catégorie", "Tarif de la Ville", "Total avec la taxe additionnelle"], TAXE,
            f"Tarifs 2026, délibération du 27 juin 2025. {src(S_TARIFS, 'Source : portail de la taxe de séjour de la Ville de Cannes')}. "
            "Les tarifs 2027 n'étaient pas publiés à la date de rédaction.", ident="taxe"),
        C.texte([
            "<strong>Un meublé classé paie un tarif fixe.</strong> Pour un logement non classé, "
            "la taxe suit le prix de la nuit et peut atteindre 6,16 € par personne et par nuit. "
            "Pour un trois étoiles, elle reste à 2,14 €. Le classement devient donc intéressant "
            "dès que le prix de la nuit monte, ce qui est le cas pendant les salons.",
            "<strong>Même quand Airbnb collecte, il reste une démarche.</strong> Les plateformes "
            "qui encaissent le séjour collectent la taxe. À Cannes, le loueur doit quand même "
            "transmettre à la Ville, chaque trimestre, le détail de ses locations. C'est "
            "une obligation facile à oublier.",
            "Les mineurs sont exonérés.",
        ]),
        C.texte([
            "Les règles fiscales des meublés de tourisme ont changé avec la loi du 19 novembre "
            "2024. Pour les revenus de 2026, au régime micro-BIC :",
            "<strong>Meublé non classé :</strong> abattement de 30 %, jusqu'à 15 000 € de "
            "recettes par an.",
            "<strong>Meublé classé :</strong> abattement de 50 %, jusqu'à 83 600 € de recettes "
            "par an.",
            f"Au-delà de ces plafonds, c'est le régime réel. {src(S_SP_FISC, 'Source : service-public')}. "
            "Nous vous signalons les points à vérifier ; votre expert-comptable tranche.",
        ], titre="La fiscalité, en bref"),
        C.galerie("galcannes", [C.photo(i + k + 2) for k in range(6)]),
        C.etapes("Comment nous démarrons à Cannes", [
            ("1. Premier contact",
             "Vous remplissez le formulaire ou vous nous écrivez sur WhatsApp. Nous parlons de "
             "votre logement, de son quartier et des dates que vous gardez pour vous."),
            ("2. Étude et estimation",
             "Nous étudions le logement et des biens comparables à Cannes, puis nous vous "
             "remettons une estimation. Elle est gratuite."),
            ("3. Les démarches",
             "Déclaration à la Ville, numéro d'enregistrement, règlement de copropriété : nous "
             "vérifions chaque point avec vous avant la mise en ligne."),
            ("4. Mise en ligne",
             "Photos, annonce, prix, calendrier des congrès, organisation du ménage : tout est "
             "prêt avant la première réservation."),
            ("5. La saison",
             "Nous gérons les voyageurs, les arrivées, le ménage et les imprévus. Vous recevez "
             "votre relevé chaque mois."),
        ]),
        C.faq("Questions de propriétaires à Cannes", FAQ),
        C.zones("Autour de Cannes et sur la Côte d'Azur",
                "Nous intervenons partout sur la Côte. Votre ville n'est pas dans la liste ? "
                "Écrivez-nous quand même.",
                [(f"Conciergerie Airbnb {x[0]}", f"/conciergerie-airbnb-{x[1]}") for x in voisines]
                + [("Mandelieu-la-Napoule", "/conciergerie-airbnb-mandelieu-la-napoule"),
                   ("Juan-les-Pins", "/conciergerie-airbnb-juan-les-pins"),
                   ("Grasse", "/conciergerie-airbnb-grasse"),
                   ("Toute la Côte d'Azur", "/conciergerie-cote-d-azur"),
                   ("Gestion de villa", "/gestion-villa-cote-d-azur"),
                   ("Propriétaires sur la Côte d'Azur", "/proprietaires-cote-d-azur")],
                extra=("Pour estimer seul un ordre de grandeur, utilisez notre "
                       "<a href=\"/simulateur-revenus-airbnb\"><strong>simulateur de revenus"
                       "</strong></a>. Pour les séjours et services privés à Cannes, voir notre "
                       "<a href=\"/conciergerie-luxe-cannes\">conciergerie de luxe à Cannes</a>. "
                       "Vous connaissez un propriétaire ? Le "
                       "<a href=\"/cerclelabelmaison\">Cercle Label Maison</a> récompense votre "
                       "recommandation.")),
        C.footer([("Côte d'Azur", [(f"Conciergerie {x[0]}", f"/conciergerie-airbnb-{x[1]}")
                                   for x in voisines] + [("Toutes nos villes", F.HUB)]),
                  ("Nos services", [("Propriétaires Côte d'Azur", "/proprietaires-cote-d-azur"),
                                    ("Gestion de villa", "/gestion-villa-cote-d-azur"),
                                    ("Simulateur de revenus", "/simulateur-revenus-airbnb"),
                                    ("Conciergerie de luxe à Cannes", "/conciergerie-luxe-cannes"),
                                    ("Blog propriétaires", "/blog")])],
                 "Conciergerie Airbnb à Cannes — "
                 "<span class=\"font-serif-italic\">votre bien, géré comme une maison de confiance</span>.",
                 "Côte d'Azur · partout en France"),
        C.mobcta("Recevoir mon estimation"),
    ]
    C.write(SLUG, parts)
    print(f"Cannes : {PATH}")
    return PATH


if __name__ == "__main__":
    main()
