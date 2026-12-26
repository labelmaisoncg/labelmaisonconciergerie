# -*- coding: utf-8 -*-
"""Textes propres aux grandes villes poussées en priorité (gen_seo_france.py).

Chaque règle vient d'une page officielle lue le 26/12/2026, citée dans la page.
Quand la source officielle n'a pas pu être lue (Marseille : plafond ; Toulon : plafond et
autorisation), la page le dit prudemment et n'affirme rien.
Aucun chiffre de revenus, aucune équipe ni adresse locale.
"""
from __future__ import annotations

import seo_common as C

LU = "lu le 26 décembre 2026"
PRIX = ("Pour un appartement, 10 % du montant de vos réservations, hors forfait ménage. Il n'y a "
        "ni frais d'entrée ni abonnement. Pour une maison ou une villa, le prix vous est donné "
        "par écrit, avant tout accord.")


def src(url: str, nom: str) -> str:
    return f"Source : <a href=\"{url}\" target=\"_blank\" rel=\"noopener\">{nom}</a>, {LU}."


def ville(nom, a, desc, intro, ouverture, cas, annee, regl, faq) -> dict:
    """Contenu d'une ville. `a` = « à Bordeaux »."""
    return dict(
        titre=f"Conciergerie {a} : Airbnb et courte durée",
        desc=desc,
        h1=f'Conciergerie à <span class="font-serif-italic">{nom}</span>',
        intro=intro, prix=PRIX, regl=regl, faq=faq, ouverture=ouverture,
        blocs=[
            C.cartes(f"Quel est votre cas {a} ?",
                     "La règle change selon le logement. Voici ce que nous pouvons gérer.", cas),
            C.texte(["<strong>Pour un appartement : 10 %</strong> du montant de vos réservations, "
                     "hors forfait ménage. Ni frais d'entrée, ni abonnement.",
                     "<strong>Pour une maison ou une villa</strong>, le prix vous est donné par "
                     "écrit, avant tout accord."], titre="Combien ça coûte"),
            C.cartes(f"Une année de location {a}", "", annee),
        ])


CONTENU = {
    "bordeaux": ville(
        "Bordeaux", "à Bordeaux",
        "Conciergerie à Bordeaux pour propriétaires : annonce, prix, voyageurs, ménage et linge. "
        "10 % pour un appartement, sans frais d'entrée.",
        "Échoppe, appartement en pierre ou T2 près de la gare : nous louons votre logement et nous "
        "nous occupons de tout, de l'annonce au ménage.",
        ["À Bordeaux, la règle a changé deux fois en 2026 : 90 jours par an pour une résidence "
         "principale depuis janvier, et un nouveau règlement pour les autres logements depuis avril. "
         "Avant de parler de prix ou de photos, nous regardons donc ce que votre logement a le droit "
         "de faire.",
         "<strong>Label Maison Conciergerie</strong> gère ensuite la location aux Chartrons, à "
         "Saint-Pierre, à Saint-Michel, aux Bassins à flot ou à Caudéran : annonce, prix, voyageurs, "
         "ménage et linge."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences, dans la "
          "limite de 90 jours par an."),
         ("Le logement a déjà sa compensation", "L'autorisation est attachée au local et définitive : "
          "nous gérons la courte durée toute l'année."),
         ("C'est un investissement sans autorisation", "La compensation est demandée dès le premier "
          "logement. Le bail mobilité, de 1 à 10 mois, est souvent plus simple : nous le gérons aussi.")],
        [("Au printemps", "La Foire internationale se tient en mai. Les week-ends de ponts se "
          "réservent tôt : les dates s'ouvrent dès l'hiver."),
         ("En été et aux vendanges", "Séjours plus longs, visites de châteaux, familles : nous "
          "adaptons la durée minimale."),
         ("Le reste de l'année", "Marathon en novembre, quatre hôpitaux du CHU, déplacements "
          "professionnels : nous visons des séjours de semaine ou de plusieurs mois.")],
        "À Bordeaux, une <strong>résidence principale se loue 90 jours par an au maximum</strong> "
        "depuis le 1er janvier 2026. Pour tout autre logement, il faut une <strong>autorisation de "
        "changement d'usage avec compensation, dès le premier logement</strong>, que vous soyez un "
        "particulier ou une société. Entre les cours, la surface à compenser est doublée, sauf "
        "exception (<a href=\"https://www.bordeaux.fr/sites/bor-bdxfr-drupal/files/2026-04/reglement-changement-usage.pdf\" target=\"_blank\" rel=\"noopener\">règlement</a>). Le numéro d'enregistrement est obligatoire dans tous les cas. "
        + src("https://www.bordeaux.fr/location-touristique-bordeaux--guide-proprietaires", "Ville de Bordeaux"),
        [("Combien de jours par an puis-je louer à Bordeaux ?",
          "90 jours par an au maximum pour votre résidence principale, depuis le 1er janvier 2026."),
         ("Puis-je louer un investissement en courte durée à Bordeaux ?",
          "Seulement avec une autorisation de changement d'usage et une compensation, dès le premier "
          "logement. Sans elle, nous proposons le bail mobilité, de 1 à 10 mois.")]),

    "montpellier": ville(
        "Montpellier", "à Montpellier",
        "Conciergerie à Montpellier pour propriétaires : annonce, prix, voyageurs, ménage et linge. "
        "10 % pour un appartement, sans frais d'entrée.",
        "Studio près des facultés, appartement de l'Écusson ou T2 à Port-Marianne : nous louons "
        "votre logement et nous gérons le quotidien.",
        ["Montpellier vit à trois rythmes : l'université, les festivals et la mer. Un même logement "
         "peut accueillir un interne pendant l'hiver et des vacanciers en juillet, si le calendrier "
         "est préparé pour cela.",
         "<strong>Label Maison Conciergerie</strong> organise ce calendrier et s'occupe de l'annonce, "
         "des voyageurs, du ménage et du linge, de l'Écusson à Antigone, Boutonnet et Port-Marianne."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences, dans la "
          "limite de 90 jours par an."),
         ("Vous avez un seul logement à louer", "Un particulier peut demander une autorisation "
          "personnelle de 4 ans au plus, non renouvelable. Certaines zones ont un quota et une liste d'attente."),
         ("Vous passez par une société", "Une compensation est exigée. Sans elle, nous louons en bail "
          "mobilité, de 1 à 10 mois.")],
        [("De mai à juillet", "Comédie du Livre en mai, Montpellier Danse en juin, Festival Radio "
          "France en juillet : les prix se fixent plusieurs mois avant."),
         ("En août", "Le littoral est à côté : les familles cherchent un logement équipé, facile "
          "d'accès, avec une solution pour la voiture."),
         ("Dès la rentrée", "Étudiants, internes, stagiaires : le bail mobilité remplit les mois "
          "calmes sans changer de locataire chaque semaine.")],
        "À Montpellier, une <strong>résidence principale se loue 90 jours par an au maximum</strong> "
        "depuis le 1er janvier 2026. Pour un autre logement, une <strong>autorisation de changement "
        "d'usage</strong> est obligatoire. Un particulier peut l'obtenir sans compensation pour un "
        "seul logement par foyer fiscal, pour 4 ans au plus, sans renouvellement, et sous réserve du "
        "quota dans la zone concernée. Le diagnostic énergétique doit être classé de A à E. Dans les autres cas, une compensation est exigée. "
        + src("https://www.montpellier.fr/changement-usage", "Ville de Montpellier"),
        [("Combien de jours par an puis-je louer à Montpellier ?",
          "90 jours par an au maximum pour votre résidence principale, depuis le 1er janvier 2026. "
          "Les communes voisines peuvent avoir une autre règle : Lattes est restée à 120 jours."),
         ("L'autorisation est-elle définitive à Montpellier ?",
          "Non. Sans compensation, elle dure 4 ans au plus et ne se renouvelle pas. Nous préparons la "
          "suite avec vous, par exemple en bail mobilité.")]),

    "marseille": ville(
        "Marseille", "à Marseille",
        "Conciergerie à Marseille pour propriétaires : annonce, prix, voyageurs, ménage et linge. "
        "10 % pour un appartement, sans frais d'entrée.",
        "Vieux-Port, Panier, Endoume ou les Goudes : nous louons votre logement et nous gérons les "
        "arrivées, le ménage et les imprévus.",
        ["À Marseille, deux logements proches ne se louent pas de la même façon. Au Panier, on arrive "
         "à pied par des ruelles et des escaliers. Aux Goudes, il faut penser à la voiture et à "
         "l'accès l'été. Au Vieux-Port, c'est le bruit du soir qu'il faut annoncer.",
         "<strong>Label Maison Conciergerie</strong> écrit une annonce qui dit ces choses clairement, "
         "prépare un plan d'accès, puis s'occupe des voyageurs, du ménage et du linge."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences. Le nombre de "
          "jours autorisés est vérifié auprès de la mairie avant la mise en ligne."),
         ("Le logement a une autorisation", "Envoyez-nous le document : nous vérifions sa durée, puis "
          "nous gérons la location."),
         ("C'est une résidence secondaire", "Une compensation est demandée dès le premier logement. "
          "Le bail mobilité, de 1 à 10 mois, reste possible : nous le gérons.")],
        [("D'avril à juin", "Week-ends en ville et sorties dans les calanques : les courts séjours "
          "s'enchaînent, le ménage doit suivre."),
         ("En plein été", "Fraîcheur, ventilation, accès aux plages : ce sont les questions que "
          "posent les voyageurs. Nous y répondons dans l'annonce."),
         ("De septembre au printemps", "Foire internationale au Parc Chanot à la rentrée, campus et "
          "hôpitaux de la Timone : place aux séjours professionnels et aux baux mobilité.")],
        "À Marseille, tout logement qui n'est pas votre résidence principale demande une "
        "<strong>autorisation de changement d'usage, avec compensation dès le premier logement</strong>, "
        "pour un particulier comme pour une société. L'ancienne autorisation temporaire de 4 ans n'est "
        "plus délivrée. Pour une résidence principale, la limite est de 120 jours par an, ou 90 si la "
        "commune l'a décidé : nous vérifions la règle du moment auprès de la mairie avant de publier. "
        + src("https://deliberations.ampmetropole.fr/documents/metropole/deliberations/2025/02/27/DECISION/110622.pdf",
              "délibération de la Métropole Aix-Marseille-Provence du 27 février 2025"),
        [("Puis-je louer une résidence secondaire à Marseille ?",
          "Oui, avec une autorisation de changement d'usage et une compensation, dès le premier "
          "logement. Sans elle, le bail mobilité, de 1 à 10 mois, est possible."),
         ("Gérez-vous un logement sans parking à Marseille ?",
          "Oui. Nous indiquons les solutions de stationnement dans l'annonce et dans le message "
          "d'arrivée, pour que personne ne tourne une heure avec ses bagages.")]),

    "toulouse": ville(
        "Toulouse", "à Toulouse",
        "Conciergerie à Toulouse pour propriétaires : courte durée et bail mobilité, voyageurs, "
        "ménage et linge. 10 % pour un appartement, sans frais d'entrée.",
        "Du Capitole à Saint-Cyprien, nous louons votre logement à la nuit ou au mois, et nous nous "
        "occupons du reste.",
        ["À Toulouse, beaucoup de séjours sont liés au travail : missions dans l'aéronautique, "
         "stages, formations. Ces personnes cherchent un bureau, une bonne connexion et une arrivée "
         "possible tard le soir.",
         "<strong>Label Maison Conciergerie</strong> prépare votre logement pour elles en semaine et "
         "pour les visiteurs le week-end, au Capitole, aux Carmes, à Saint-Cyprien ou à Compans-Caffarelli."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences, dans la "
          "limite de 120 jours par an."),
         ("Vous avez un ou deux logements", "Un particulier peut demander une autorisation de 2 ans, "
          "renouvelable, pour deux logements au plus en dehors de sa résidence principale."),
         ("Vous passez par une société", "Une compensation est demandée dès le premier logement. Le "
          "bail mobilité, de 1 à 10 mois, reste possible.")],
        [("Au printemps", "La Foire internationale se tient en avril au MEETT, le festival Rio Loco en "
          "juin : les dates s'ouvrent en avance."),
         ("En semaine", "Missions et formations : nous acceptons les arrivées tardives et nous "
          "proposons un prix à la semaine."),
         ("À la rentrée", "Stagiaires et étudiants cherchent pour plusieurs mois : le bail mobilité "
          "évite les ménages répétés.")],
        "À Toulouse, une <strong>résidence principale se loue 120 jours par an au maximum</strong>. "
        "Pour un autre logement, une <strong>autorisation de changement d'usage</strong> est "
        "obligatoire : 2 ans renouvelables pour un particulier, deux logements au plus. À partir du "
        "troisième, ou dès le premier pour une société, une compensation est demandée. Le numéro "
        "d'enregistrement est obligatoire dès le premier jour. "
        + src("https://metropole.toulouse.fr/demarches/louer-un-local-meuble-pour-du-tourisme-ou-de-courtes-durees",
              "Toulouse Métropole"),
        [("Combien de jours par an puis-je louer à Toulouse ?",
          "120 jours par an au maximum pour votre résidence principale, d'après Toulouse Métropole."),
         ("Vaut-il mieux louer à la nuit ou au mois à Toulouse ?",
          "Cela dépend du quartier et du logement. Nous comparons les deux avec vous, à partir de "
          "logements semblables, avant de choisir.")]),

    "nantes": ville(
        "Nantes", "à Nantes",
        "Conciergerie à Nantes pour propriétaires : annonce, prix, voyageurs, ménage et linge. "
        "10 % pour un appartement, sans frais d'entrée.",
        "Appartement de Bouffay, maison de Chantenay ou T2 sur l'île de Nantes : nous louons votre "
        "logement, vous gardez vos dates.",
        ["La règle change à Nantes le 1er janvier 2027 : une résidence principale ne pourra plus être "
         "louée que 90 jours par an, contre 120 en 2026. Avec moins de jours, il faut mieux choisir "
         "lesquels.",
         "<strong>Label Maison Conciergerie</strong> repère avec vous les bonnes semaines, puis "
         "s'occupe de l'annonce, des voyageurs, du ménage et du linge, du centre à Talensac et à "
         "l'île de Nantes."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences : 90 jours "
          "par an au maximum à partir du 1er janvier 2027."),
         ("C'est une résidence secondaire", "Un particulier peut demander une autorisation de 4 ans, "
          "renouvelable une fois. Elle est obligatoire dès la première nuit."),
         ("Vous passez par une société", "Il faut créer un logement équivalent. Le bail mobilité, de "
          "1 à 10 mois, reste possible.")],
        [("En hiver", "La Folle Journée a lieu fin janvier. C'est une des semaines à garder "
          "dans vos 90 jours."),
         ("Au printemps", "Le carnaval se tient en avril : les week-ends se préparent dès l'hiver."),
         ("En été", "Familles et amateurs de culture suivent le Voyage à Nantes : nous préparons le "
          "logement pour des séjours plus longs.")],
        "À Nantes, une <strong>résidence principale se loue 90 jours par an au maximum à partir du "
        "1er janvier 2027</strong> (120 jours jusqu'au 31 décembre 2026). Pour un autre logement, une "
        "<strong>autorisation de changement d'usage</strong> est obligatoire dès la première nuit : "
        "4 ans, renouvelable une fois, pour un particulier. Une société doit créer un logement "
        "équivalent. Le numéro d'enregistrement est obligatoire dans tous les cas. "
        + src("https://metropole.nantes.fr/mes-services-mon-quotidien/declarer-une-chambre-d-hote-ou-un-meuble-de-tourisme",
              "Nantes Métropole") + " Date d'effet : délibération du conseil municipal du 4 décembre 2026.",
        [("Combien de jours par an puis-je louer à Nantes ?",
          "90 jours par an à partir du 1er janvier 2027 pour votre résidence principale. La limite "
          "est de 120 jours jusqu'au 31 décembre 2026."),
         ("Comment choisir mes 90 jours à Nantes ?",
          "Nous partons de vos absences et des grands rendez-vous de la ville. Vous validez le "
          "calendrier avant l'ouverture des réservations.")]),

    "lille": ville(
        "Lille", "à Lille",
        "Conciergerie à Lille pour propriétaires : annonce, prix, voyageurs, ménage et linge. "
        "10 % pour un appartement, sans frais d'entrée.",
        "Vieux-Lille, Wazemmes, Vauban ou Euralille : nous louons votre logement et nous accueillons "
        "vos voyageurs, venus de France ou de l'étranger.",
        ["Lille se rejoint en train depuis Paris, Bruxelles et Londres. On y vient souvent pour une "
         "ou deux nuits, avec une arrivée tardive et un départ matinal. Cela fait beaucoup de "
         "ménages, à des heures précises.",
         "<strong>Label Maison Conciergerie</strong> organise ces passages, répond aux "
         "voyageurs, et règle la durée minimale pour éviter les nuits isolées."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences, dans la "
          "limite de 120 jours par an."),
         ("Le logement a son autorisation", "Le changement d'usage est accordé : nous gérons la "
          "courte durée toute l'année."),
         ("C'est un investissement sans autorisation", "La compensation est demandée à tous, dès le "
          "premier logement. Le bail mobilité, de 1 à 10 mois, est l'autre solution.")],
        [("Début septembre", "La Braderie a lieu le premier week-end du mois. Les dates, les prix et "
          "les règles de la maison se fixent longtemps avant."),
         ("En fin d'année", "Les week-ends de décembre se réservent tôt : linge en double, chauffage "
          "vérifié, arrivée simple."),
         ("Toute l'année", "L'Université de Lille compte environ 80 000 étudiants : stages et études "
          "se prêtent au bail mobilité.")],
        "À Lille, Hellemmes et Lomme, une <strong>résidence principale se loue 120 jours par an au "
        "maximum</strong>. Pour tout autre logement, il faut une <strong>autorisation de changement "
        "d'usage avec compensation, dès le premier logement</strong>, depuis le 1er avril 2024. Le "
        "numéro d'enregistrement est obligatoire et ne remplace pas cette autorisation. "
        + src("https://www.lille.fr/Vivre-a-Lille/Mon-logement/Louer-acheter-faire-des-travaux/Changement-d-usage-et-location-de-courte-duree",
              "Ville de Lille"),
        [("Combien de jours par an puis-je louer à Lille ?",
          "120 jours par an au maximum pour votre résidence principale, d'après la Ville de Lille."),
         ("Le numéro d'enregistrement suffit-il pour louer à Lille ?",
          "Oui pour votre résidence principale, dans la limite de 120 jours. Non pour un autre "
          "logement : il faut aussi l'autorisation de changement d'usage.")]),

    "rennes": ville(
        "Rennes", "à Rennes",
        "Conciergerie à Rennes pour propriétaires : courte durée et bail mobilité, voyageurs, "
        "ménage et linge. 10 % pour un appartement, sans frais d'entrée.",
        "Près de la place des Lices, du Thabor ou des campus, nous louons votre logement et nous "
        "nous occupons de tout.",
        ["À Rennes, une seule autorisation est possible par foyer fiscal pour louer un logement qui "
         "n'est pas votre résidence principale, et les sociétés n'y ont pas droit. Le choix du "
         "logement et du type de location compte donc plus qu'ailleurs.",
         "<strong>Label Maison Conciergerie</strong> vous aide à choisir entre la nuit et le mois, "
         "puis gère l'annonce, les voyageurs, le ménage et le linge."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences, dans la "
          "limite de 120 jours par an."),
         ("Vous avez une résidence secondaire", "Une autorisation est nécessaire, même pour quelques "
          "nuits. Elle est personnelle et dure 4 ans."),
         ("Le logement appartient à une société", "L'autorisation est refusée aux sociétés. Nous "
          "louons en bail mobilité, de 1 à 10 mois.")],
        [("En septembre", "La rentrée et le SPACE, le salon de l'élevage au Parc-Expo, tombent le "
          "même mois : les prix se préparent avant l'été."),
         ("En décembre", "Les Trans Musicales amènent un public de festival : règles de la maison "
          "claires et arrivée simple."),
         ("Entre les deux", "Stages, formations et missions : le bail mobilité remplit "
          "les mois calmes, sans ménage chaque semaine.")],
        "À Rennes, une <strong>résidence principale se loue 120 jours par an au maximum</strong>. "
        "Pour une résidence secondaire, une <strong>autorisation de changement d'usage</strong> est "
        "obligatoire, même pour moins de 120 jours : une seule par foyer fiscal, 4 ans, et une "
        "nouvelle demande ensuite. Elle est refusée aux sociétés. Le numéro d'enregistrement est "
        "obligatoire depuis le 1er janvier 2025. "
        + src("https://logement.metropole.rennes.fr/demarches-urbanisme/", "Rennes Métropole"),
        [("Combien de jours par an puis-je louer à Rennes ?",
          "120 jours par an au maximum pour votre résidence principale, d'après Rennes Métropole."),
         ("Une SCI peut-elle louer en courte durée à Rennes ?",
          "Non, l'autorisation de changement d'usage est refusée aux personnes morales. Le bail "
          "mobilité, de 1 à 10 mois, reste possible.")]),

    "strasbourg": ville(
        "Strasbourg", "à Strasbourg",
        "Conciergerie à Strasbourg pour propriétaires : annonce, prix, voyageurs, ménage et linge. "
        "10 % pour un appartement, sans frais d'entrée.",
        "De la Petite France au quartier européen, nous louons votre logement et nous préparons "
        "chaque arrivée.",
        ["À Strasbourg, tout le monde pense au marché de Noël. Mais un logement qui ne vit qu'en "
         "décembre reste vide le reste de l'année. Il faut aussi parler aux visiteurs de l'été et à "
         "ceux qui viennent travailler au quartier européen.",
         "<strong>Label Maison Conciergerie</strong> prépare ces saisons une par une, de la Grande "
         "Île à la Krutenau : annonce, prix, voyageurs, ménage et linge."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences, dans la "
          "limite de 120 jours par an."),
         ("Votre logement est hors du centre élargi", "Un particulier peut demander une autorisation "
          "sans compensation pour un seul logement : 6 ans, prolongeable dans certains cas."),
         ("Votre logement est dans le centre élargi", "La compensation est demandée dès le premier "
          "logement. Sans elle, nous louons en bail mobilité, de 1 à 10 mois.")],
        [("Fin novembre et décembre", "Le marché de Noël dure environ quatre semaines. Durée "
          "minimale, linge en double, accès au centre : tout se règle à l'automne."),
         ("Pendant les sessions du Parlement européen", "Les séjours de travail au quartier européen demandent un bureau, "
          "une facture et une arrivée le soir."),
         ("En été", "Familles et cyclistes restent plus longtemps : nous ajustons la durée minimale "
          "et le prix à la semaine.")],
        "À Strasbourg, une <strong>résidence principale se loue 120 jours par an au maximum</strong>. "
        "Pour un autre logement, une <strong>autorisation de changement d'usage</strong> est "
        "obligatoire. Dans le centre élargi, elle demande toujours une compensation. Ailleurs, un "
        "particulier peut obtenir une seule autorisation personnelle de 6 ans sans compensation. Le "
        "diagnostic énergétique doit être classé de A à E. "
        + src("https://www.strasbourg.eu/documents/976405/1561571/Modification-n4-reglement-municipal-ville-Strasbourg.pdf",
              "règlement de la Ville de Strasbourg du 19 décembre 2025"),
        [("Combien de jours par an puis-je louer à Strasbourg ?",
          "120 jours par an au maximum pour votre résidence principale, d'après le règlement de la "
          "Ville de Strasbourg."),
         ("Puis-je louer seulement pendant le marché de Noël ?",
          "Oui, si c'est votre résidence principale et que vous vous absentez. Pour un autre "
          "logement, l'autorisation est nécessaire, même pour quelques nuits.")]),

    "aix-en-provence": ville(
        "Aix-en-Provence", "à Aix-en-Provence",
        "Conciergerie à Aix-en-Provence pour propriétaires : appartement, bastide ou villa. Annonce, "
        "voyageurs, ménage, linge et piscine.",
        "Appartement du quartier Mazarin, maison au Tholonet ou bastide avec piscine : nous louons "
        "votre bien et nous l'entretenons.",
        ["Aix réunit deux locations très différentes. En ville, des appartements anciens, sans "
         "ascenseur ni parking, pour des séjours courts. Autour, des maisons avec piscine et jardin, "
         "louées à la semaine à des familles.",
         "<strong>Label Maison Conciergerie</strong> gère les deux : annonce, voyageurs, ménage et "
         "linge en ville, avec en plus la piscine, le jardin et les visites hors saison à la campagne."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences, dans la "
          "limite de 120 jours par an."),
         ("C'est une résidence secondaire", "L'autorisation est obligatoire dès la première nuit. "
          "À partir du 21 janvier 2027, il n'y en aura qu'une par propriétaire."),
         ("Vous préférez louer au mois", "Étudiants, enseignants, missions : nous gérons le bail "
          "mobilité, de 1 à 10 mois.")],
        [("En juillet", "Le Festival d'Aix occupe les trois premières semaines du mois : un public qui "
          "réserve tôt et cherche le calme."),
         ("En août", "Les maisons avec piscine se louent à la semaine : entretien de l'eau, jardin et "
          "linge de bain sont prévus avant l'arrivée."),
         ("Dès septembre", "Les facultés sont en centre-ville : le bail mobilité prend le relais dans "
          "les appartements.")],
        "À Aix-en-Provence, une <strong>résidence principale se loue 120 jours par an au "
        "maximum</strong>. Pour un autre logement, une <strong>autorisation de changement "
        "d'usage</strong> est obligatoire dès la première nuit. Un nouveau règlement s'applique le "
        "<strong>21 janvier 2027</strong> : une seule autorisation par propriétaire, 3 ans, "
        "renouvelable deux fois. Les autorisations déjà accordées restent valables jusqu'à leur terme. "
        + src("https://www.aixenprovence.fr/Location-saisonniere-les-demarches", "Ville d'Aix-en-Provence"),
        [("Qu'est-ce qui change à Aix-en-Provence en janvier 2027 ?",
          "À partir du 21 janvier 2027, un propriétaire ne peut avoir qu'une autorisation de "
          "changement d'usage, pour 3 ans, renouvelable deux fois."),
         ("Gérez-vous les maisons avec piscine autour d'Aix ?",
          "Oui. Piscine, jardin, ménage et linge sont organisés autour des séjours. Le prix vous est "
          "donné par écrit, avant tout accord.")]),

    "toulon": ville(
        "Toulon", "à Toulon",
        "Conciergerie à Toulon pour propriétaires : appartement ou maison près de la mer. Annonce, "
        "voyageurs, ménage et linge. Estimation gratuite.",
        "Au Mourillon, au centre ou face à la rade, nous louons votre logement et nous nous "
        "occupons de tout.",
        ["Toulon se loue pour deux raisons : la plage l'été, le travail toute l'année. Un appartement "
         "du Mourillon peut passer des vacanciers d'août à une personne en mission dès septembre.",
         "<strong>Label Maison Conciergerie</strong> prépare ce passage : prix, durée des séjours, "
         "équipement, puis voyageurs, ménage et linge."],
        [("Vous y habitez", "Nous louons votre résidence principale pendant vos absences, dans la "
          "limite de jours fixée par la commune."),
         ("C'est une résidence secondaire", "La déclaration en mairie est obligatoire. Nous vérifions "
          "avec la mairie si une autorisation est aussi demandée."),
         ("Vous préférez louer au mois", "Missions, études, mutations : nous gérons le bail mobilité, "
          "de 1 à 10 mois.")],
        [("De juin à août", "Plages du Mourillon et bateaux pour les îles : climatisation, linge de "
          "plage et arrivée simple."),
         ("Fin juillet", "Le festival Jazz à Toulon anime la ville jusqu'au début d'août."),
         ("De septembre à mai", "Missions et études prennent le relais : nous passons à des séjours "
          "au mois.")],
        "À Toulon, la <strong>déclaration en mairie</strong> est obligatoire pour louer un logement "
        "qui n'est pas votre résidence principale. Pour une résidence principale, la limite est de "
        "120 jours par an, ou 90 si la commune l'a décidé. Les règles évoluent vite : nous "
        "vérifions auprès de la mairie si une autorisation de changement d'usage est demandée avant "
        "toute mise en ligne. "
        + src("https://demarches.toulon.fr/infos_demarches/declarations-de-meubles-de-tourisme-et-chambres-dhotes-en-ligne/",
              "Ville de Toulon"),
        [("Quelles démarches pour louer à Toulon ?",
          "Une déclaration en mairie si le logement n'est pas votre résidence principale. Nous "
          "vérifions avec la mairie les autres règles du moment avant de publier l'annonce."),
         ("Gérez-vous aussi les communes autour de Toulon ?",
          "Oui : Hyères, Sanary, Bandol et tout le littoral du Var. Indiquez la commune dans votre "
          "demande.")]),
}
