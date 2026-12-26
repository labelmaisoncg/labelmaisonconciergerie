# -*- coding: utf-8 -*-
"""Conciergerie dans douze destinations de villas, chalets et maisons de vacances.

Demande de Kamel (26/12/2026) : être présent dans tous les secteurs touristiques. Ces lieux
n'avaient aucune page. Règles et faits locaux : pages officielles lues le 26/12/2026, citées dans
chaque page. Quand la règle locale n'est pas confirmée, la page dit qu'elle est vérifiée en mairie.
Aucun chiffre de revenus, aucune équipe ni adresse locale, pas de photo d'un autre lieu.
"""
from __future__ import annotations

from gen_seo_services import build

HUB = "/conciergerie-airbnb-france"
NAV = [("France", HUB), ("Paris", "/conciergerie-airbnb-paris"),
       ("Côte d'Azur", "/conciergerie-cote-d-azur"), ("Propriétaires", "/proprietaires")]
SP = ("https://www.service-public.gouv.fr/particuliers/actualites/A18880?lang=fr", "Service-Public")

ENREGISTREMENT = ("Un enregistrement national est annoncé pour le premier trimestre 2027, résidences principales comprises (<a href=\"https://www.service-public.gouv.fr/particuliers/actualites/A18880?lang=fr\" target=\"_blank\" rel=\"noopener\">Service-Public</a>).")

# slug, lieu (h1), a (« à … »), dept (code, nom, page), region, type, biens, desc, sub, intro,
# sections, regle, source(url, nom), faq
D = [
    dict(slug="val-d-isere", nom="Val d'Isère", a="à Val d'Isère", dept=("73", "Savoie"),
         region="Auvergne-Rhône-Alpes", type="montagne", titre="Conciergerie à Val d'Isère : chalets et appartements",
         sub="Chalet au Fornet ou appartement à La Daille : nous louons votre bien l'hiver et nous le "
             "surveillons le reste de l'année.",
         intro=["À Val d'Isère, la saison d'hiver est longue : de fin novembre à début mai pour "
                "2026-2027. Un chalet y enchaîne les séjours pendant des mois, avec de la neige, des "
                "chaussures mouillées et un chauffage qui ne s'arrête jamais.",
                "Nous gérons l'annonce, les prix, les voyageurs, le ménage et le linge, au centre comme "
                "à La Daille, au Laisinant, au Joseray et au Fornet."],
         sections=[("Décembre commence avant Noël", [
             "Le Critérium de la Première Neige se tient en décembre et ferme une partie du centre "
             "certains soirs. Les voyageurs qui arrivent ces jours-là doivent savoir par où passer et "
             "où se garer. Nous le leur écrivons avant le départ."]),
             ("Une seule route en hiver", [
             "Le col de l'Iseran est fermé tout l'hiver : on n'arrive que par la vallée. Le linge et "
             "les produits doivent donc être sur place avant les samedis chargés. Les parkings sont "
             "payants en hiver, nous l'indiquons dans l'annonce."])],
         regle="Une déclaration est obligatoire et donne un numéro à afficher sur l'annonce. Les "
               "déclarations faites avant le 1er décembre 2023 sont à refaire. Une résidence principale "
               "se loue 120 jours par an au maximum, sauf décision plus stricte de la commune. Pour une "
               "résidence secondaire, nous vérifions auprès de la mairie si un changement d'usage est "
               "demandé.",
         source=("https://www.mairie-valdisere.fr/toutes-mes-demarches/demarches-professionnels/meubles-de-tourisme/declaration-meubles-de-tourisme/", "mairie de Val d'Isère"),
         faq=[("Ma déclaration date d'avant décembre 2023, est-elle valable ?",
               "Non, la mairie de Val d'Isère demande de la refaire. Nous préparons la nouvelle "
               "déclaration avec vous.")]),
    dict(slug="meribel", nom="Méribel", a="à Méribel", dept=("73", "Savoie"),
         region="Auvergne-Rhône-Alpes", type="montagne", titre="Conciergerie à Méribel : chalets et appartements",
         sub="À Méribel, Mottaret ou Méribel Village, nous louons votre chalet ou votre appartement et "
             "nous le gardons en état toute l'année.",
         intro=["Méribel, ce sont plusieurs villages à des altitudes différentes. Un appartement à "
                "Mottaret, au pied des pistes, et un chalet à Morel ou à Hauteville ne s'adressent pas "
                "aux mêmes familles, ni au même prix.",
                "Nous écrivons l'annonce selon l'endroit exact, puis nous gérons les voyageurs, le "
                "ménage, le linge et les petites réparations."],
         sections=[("Déneigement : 48 heures pour déplacer une voiture", [
             "La commune annonce le déneigement par des panneaux 48 heures à l'avance. Un voyageur "
             "distrait peut bloquer l'opération. Nous le prévenons à l'arrivée et nous lui indiquons "
             "les navettes gratuites, qui évitent souvent de reprendre la voiture."]),
             ("Avant décembre, après avril", [
             "Le domaine ouvre du 5 décembre 2026 au 18 avril 2027. Les réglages de chauffage, les "
             "photos et les petits travaux se font à l'automne. Au printemps, nous faisons le tour de "
             "la maison et nous listons ce qui est à reprendre."])],
         regle="Une résidence principale se loue librement jusqu'à 120 jours par an. Pour tout autre "
               "logement, la commune des Allues demande une <strong>autorisation temporaire de changement "
               "d'usage de 3 ans</strong>, même si le bien est déjà loué. Le règlement de copropriété "
               "ne doit pas s'y opposer. Un numéro d'enregistrement est obligatoire.",
         source=("https://www.mairiedesallues.fr/actualites/nouvelle-procedure-pour-les-loueurs-de-meubles/", "mairie des Allues"),
         faq=[("Mon chalet est déjà loué depuis des années : suis-je concerné ?",
               "Oui. À Méribel, l'autorisation vaut aussi pour les biens déjà loués, sauf la résidence "
               "principale louée 120 jours au plus.")]),
    dict(slug="alpe-d-huez", nom="Alpe d'Huez", a="à l'Alpe d'Huez", dept=("38", "Isère"),
         region="Auvergne-Rhône-Alpes", type="montagne", titre="Conciergerie à l'Alpe d'Huez : chalets, appartements",
         h1="Conciergerie à l'",
         sub="Des Bergers au village d'Huez, nous louons votre appartement ou votre chalet et nous "
             "suivons son entretien.",
         intro=["À l'Alpe d'Huez, on monte par une route de lacets connue des cyclistes. L'hiver, elle "
                "demande des équipements et du temps. L'été, elle amène une autre clientèle, avec des "
                "vélos à ranger au sec.",
                "Nous préparons votre logement pour les deux saisons, aux Bergers, à l'Éclose, au Vieil "
                "Alpe, aux Passeaux et au village d'Huez."],
         sections=[("Prévoir l'accès, vraiment", [
             "Les routes qui montent à la station sont exposées aux avalanches, selon le document de "
             "la commune sur les risques. Une arrivée peut être retardée de plusieurs heures : nous "
             "gardons une solution d'entrée possible tard le soir."]),
             ("Le stationnement change selon la rue", [
             "Près des commerces, la zone bleue est limitée à 1 h 30, et certains parkings gratuits "
             "sont interdits la nuit. Nous écrivons aux voyageurs où décharger, où laisser la voiture "
             "et quelle navette gratuite prendre."])],
         regle="Une résidence principale se loue 120 jours par an au maximum, sauf décision plus stricte "
               "de la commune. La location d'un autre logement se déclare en mairie. Nous vérifions "
               "auprès de la mairie d'Huez si un changement d'usage est demandé avant de publier l'annonce.",
         source=SP,
         faq=[("Louez-vous aussi l'été à l'Alpe d'Huez ?",
               "Oui. Un local à vélos fermé, une cuisine complète et un prix à la semaine aident à louer "
               "l'été. Vous choisissez les saisons ouvertes.")]),
    dict(slug="la-clusaz", nom="La Clusaz", a="à La Clusaz", dept=("74", "Haute-Savoie"),
         region="Auvergne-Rhône-Alpes", type="montagne", titre="Conciergerie à La Clusaz : chalets et appartements",
         sub="Au village, aux Confins ou à Beauregard, nous louons votre chalet et nous le tenons prêt, "
             "pour les voyageurs et pour vous.",
         intro=["Vous venez vous-même à La Clusaz plusieurs fois par an ? La location se glisse entre vos "
                "séjours, pas l'inverse.",
                "Nous bloquons d'abord vos semaines, puis nous ouvrons le reste : annonce, prix, "
                "voyageurs, ménage, linge et visites quand la maison est vide."],
         sections=[("Les gros travaux se font avant décembre", [
             "Du 1er décembre au 1er avril, la commune fait démonter les grues et les grosses "
             "installations de chantier. Toiture, balcon, façade : nous vous aidons à caler ces travaux "
             "à la belle saison, entre deux périodes de location."]),
             ("Mars se loue encore", [
             "Le Radio Meuh Circus Festival a lieu fin mars. C'est l'occasion d'ouvrir "
             "quelques nuits en fin de saison, avec des règles de maison claires."])],
         regle="Une résidence principale se loue 120 jours par an au maximum. La déclaration du meublé "
               "est obligatoire. D'après la note de la mairie de 2025, le changement d'usage n'est pas "
               "instauré dans la commune : nous vérifions que c'est toujours le cas avant de publier.",
         source=("https://www.laclusaz.org/taxe-de-sejour-meubles/", "mairie de La Clusaz"),
         faq=[("Puis-je garder mes week-ends au dernier moment ?",
               "Oui, tant que la date n'est pas réservée. Vos semaines sont bloquées en premier, avant "
               "l'ouverture du calendrier.")]),
    dict(slug="ile-de-re", nom="Île de Ré", a="sur l'île de Ré", dept=("17", "Charente-Maritime"),
         region="Nouvelle-Aquitaine", type="mer", titre="Conciergerie sur l'île de Ré : maisons et villas",
         h1="Conciergerie sur l'",
         sub="Vous avez déjà votre autorisation ? Nous louons votre maison, nous l'entretenons et nous "
             "vous évitons de traverser le pont à chaque problème.",
         intro=["Sur l'île de Ré, une maison autorisée à la location est devenue rare : au 4 décembre "
                "2026, les quotas étaient atteints dans les dix communes, avec une liste d'attente. "
                "Celle que vous avez mérite d'être bien tenue.",
                "Nous gérons l'annonce, les voyageurs, le ménage, le linge et le jardin, de Rivedoux aux "
                "Portes, en passant par La Flotte, Saint-Martin, Le Bois-Plage et Ars."],
         sections=[("Le pont change l'organisation", [
             "Le pont est à péage et la circulation est dense autour du 15 août. Un oubli de linge un "
             "samedi peut coûter une demi-journée. Nous constituons une réserve dans la maison avant "
             "l'été : draps, serviettes, ampoules, produits."]),
             ("Une maison près des bois se prépare", [
             "À moins de 200 mètres d'un massif à risque, le débroussaillement est obligatoire sur "
             "50 mètres autour des bâtiments. Nous le programmons au printemps, avec la remise en état "
             "du jardin et des vélos."])],
         regle="Une résidence principale se loue librement jusqu'à 120 jours par an. Pour tout autre "
               "logement, il faut une <strong>autorisation de 3 ans</strong>, dans la limite d'un quota "
               "de 3 475 meublés sur l'île et de deux autorisations par foyer fiscal ou société. Au "
               "4 décembre 2026, les quotas étaient atteints dans les dix communes. Le numéro "
               "d'enregistrement est obligatoire pour tous.",
         source=("https://cdciledere.fr/comment-effectuer-mes-demarches/", "Communauté de communes de l'île de Ré", "https://cdciledere.fr/app/uploads/2024/12/Reglement-2-VDEF.pdf"),
         faq=[("Je n'ai pas encore d'autorisation : que faire ?",
               "Vous pouvez demander à entrer sur la liste d'attente auprès de la Communauté de communes. "
               "En attendant, nous pouvons entretenir la maison et la préparer avant vos venues."),
              ("Mon autorisation arrive à sa fin, vous en occupez-vous ?",
               "Elle ne se renouvelle que sur demande. Nous notons la date et nous préparons le dossier "
               "avec vous à l'avance.")]),
    dict(slug="cap-ferret", nom="Cap Ferret", a="au Cap Ferret", dept=("33", "Gironde"),
         region="Nouvelle-Aquitaine", type="mer", titre="Conciergerie au Cap Ferret : villas et maisons",
         h1="Conciergerie au ",
         sub="Du Canon à la pointe, nous louons votre maison de la presqu'île et nous veillons sur elle "
             "toute l'année.",
         intro=["Sur la presqu'île, une maison vit avec le sable, les pins et l'océan. Terrasse à "
                "balayer, aiguilles dans les gouttières, bois qui grise : l'entretien commence bien "
                "avant l'arrivée des voyageurs.",
                "Nous nous occupons de la location et de la maison ensemble, au Cap Ferret, à L'Herbe, "
                "au Canon, à Piraillan et à Claouey."],
         sections=[("L'été, la route décide de l'heure", [
             "La route de la presqu'île est régulièrement bloquée en saison, la mairie le dit "
             "elle-même. Nous évitons les passages en milieu de journée, et le linge est livré avant "
             "les jours d'arrivée."]),
             ("Pins, tempêtes et débroussaillement", [
             "La commune est exposée aux feux de forêt et aux tempêtes. Le débroussaillement est "
             "obligatoire sur 50 mètres autour des constructions. Nous le planifions, et nous passons "
             "voir la maison après un coup de vent."])],
         regle="À Lège-Cap-Ferret, une <strong>résidence principale se loue 90 jours par an au "
               "maximum</strong> depuis le 1er janvier 2026. Pour tout autre logement, une "
               "<strong>autorisation de changement d'usage de 3 ans</strong> est obligatoire. Depuis le "
               "1er avril 2026, les SCI et les autres sociétés sont aussi concernées. Le numéro "
               "d'enregistrement est obligatoire pour tous.",
         source=("https://www.ville-lege-capferret.fr/wp-content/uploads/2026/04/Scan_20260408_114913.pdf", "procès-verbal du conseil municipal du 11 décembre 2025"),
         faq=[("Ma maison est au nom d'une SCI, que dois-je faire ?",
               "Depuis le 1er avril 2026, une SCI doit aussi demander l'autorisation de changement "
               "d'usage pour louer en courte durée. Nous préparons le dossier avec vous.")]),
    dict(slug="luberon", nom="Luberon", a="dans le Luberon", dept=("84", "Vaucluse"),
         region="Provence-Alpes-Côte d'Azur", type="campagne", titre="Conciergerie dans le Luberon : mas et villas",
         h1="Conciergerie dans le ",
         sub="Mas près de Gordes ou maison de village : nous louons votre bien et nous gardons la "
             "piscine, le jardin et la maison en ordre.",
         intro=["Un mas dans le Luberon se loue pour ses pierres, sa piscine et son silence. Il demande "
                "aussi un suivi que peu de propriétaires peuvent assurer depuis Paris, Bruxelles ou "
                "Genève.",
                "Nous prenons en charge l'annonce, les voyageurs, le ménage, le linge, la piscine et le "
                "jardin, à Gordes, aux Imberts et dans les villages voisins."],
         sections=[("De juin à septembre, le feu impose ses règles", [
             "Du 15 juin au 15 septembre, l'accès aux massifs est réglementé et les travaux y sont "
             "limités ou interdits selon le risque. La taille, le débroussaillage et les réparations "
             "bruyantes se font donc au printemps. Nous tenons ce calendrier."]),
             ("À Gordes, le mardi matin", [
             "Le marché occupe le centre le mardi matin et la mairie déconseille de traverser le "
             "village. Les parkings sont payants. Ce sont de petits détails, mais un voyageur prévenu "
             "arrive de bonne humeur."])],
         regle="Une résidence principale se loue 120 jours par an au maximum, ou 90 si la commune l'a "
               "décidé. La location d'une résidence secondaire se déclare en mairie. Dans le Luberon, chaque commune a ses propres "
               "règles : nous vérifions celles de la vôtre, dont le changement d'usage, avant de publier "
               "l'annonce.",
         source=SP,
         faq=[("Dans quels villages du Luberon intervenez-vous ?",
               "Dans tout le Luberon. Indiquez la commune et l'accès dans votre demande : nous "
               "organisons la visite."),
              ("Faites-vous seulement l'entretien, sans louer ?",
               "Oui. Piscine, jardin, visites et préparation avant vos venues : la location peut venir "
               "plus tard, ou jamais.")]),
    dict(slug="saint-remy-de-provence", nom="Saint-Rémy-de-Provence", a="à Saint-Rémy-de-Provence",
         dept=("13", "Bouches-du-Rhône"), region="Provence-Alpes-Côte d'Azur", type="campagne",
         titre="Conciergerie à Saint-Rémy-de-Provence : mas, villas",
         sub="Maison du centre ancien ou mas au pied des Alpilles : nous louons, nous entretenons, vous "
             "profitez de vos semaines.",
         intro=["À Saint-Rémy, on vient pour marcher dans le centre ancien le matin et rentrer à la "
                "piscine l'après-midi. Les voyageurs comparent donc deux choses : la distance à pied et "
                "l'état des extérieurs.",
                "Nous écrivons une annonce exacte sur ces deux points, puis nous gérons les séjours, le "
                "ménage, le linge, la piscine et le jardin."],
         sections=[("Au pied des Alpilles, le débroussaillement est obligatoire", [
             "Près de la moitié de la commune est concernée : 50 mètres autour des constructions et "
             "10 mètres le long des accès privés. Du 1er juin au 30 septembre, les travaux en zone à "
             "risque sont réglementés. Nous faisons le nécessaire avant l'été."]),
             ("Une saison qui commence en mai", [
             "La Fête de la Transhumance a lieu en mai. Le printemps et le début de l'automne plaisent "
             "à ceux qui fuient la chaleur : la maison doit être prête avant l'été, piscine comprise."])],
         regle="Une résidence principale se loue 120 jours par an au maximum. Le numéro d'enregistrement "
               "est obligatoire et doit figurer dans l'annonce. Pour une résidence secondaire, nous "
               "vérifions auprès de la mairie si un changement d'usage est demandé.",
         source=("https://www.mairie-saintremydeprovence.com/vos-demarches/demarches-mairie/taxes-de-sejour/", "mairie de Saint-Rémy-de-Provence"),
         faq=[("Intervenez-vous dans les autres villages des Alpilles ?",
               "Oui, par exemple à Eygalières, à Maussane ou aux Baux. Les règles de location changent "
               "selon la commune : nous les vérifions une par une.")]),
    dict(slug="hossegor", nom="Hossegor", a="à Hossegor", dept=("40", "Landes"),
         region="Nouvelle-Aquitaine", type="mer", titre="Conciergerie à Hossegor : villas et maisons",
         sub="Entre le lac, le golf et l'océan, nous louons votre villa et nous gérons le sable, le "
             "linge et les arrivées.",
         intro=["À Hossegor, une maison près du lac attire des familles, une maison près de l'océan "
                "attire des surfeurs. Les premiers demandent du calme, les seconds un endroit pour les "
                "planches et une douche extérieure.",
                "Nous adaptons l'annonce et l'équipement à l'emplacement, puis nous nous occupons des "
                "voyageurs, du ménage et du linge, y compris à Soorts."],
         sections=[("Juillet et août : pas de travaux bruyants", [
             "Du 1er juillet au 31 août, la commune interdit les chantiers et les travaux bruyants, "
             "sauf exceptions. Ce qui doit être réparé l'est avant. Nous faisons une visite complète au "
             "printemps et nous gardons l'été pour les séjours."]),
             ("Se garer au centre", [
             "Le stationnement du centre est payant de mai à fin septembre, de 10 h à 19 h. Nous "
             "l'indiquons aux voyageurs, avec la place prévue à la maison."])],
         regle="Une résidence principale se loue 120 jours par an au maximum, sauf décision plus stricte "
               "de la commune. Le numéro d'enregistrement est obligatoire, pour une résidence principale "
               "comme pour une résidence secondaire. Nous vérifions auprès de la mairie si un changement "
               "d'usage est demandé pour votre bien.",
         source=("https://soortshossegor.taxesejour.fr/portail/homepage-declaloc", "portail de la commune de Soorts-Hossegor"),
         faq=[("Intervenez-vous aussi à Capbreton et à Seignosse ?",
               "Oui. Indiquez la commune dans votre demande : les règles de déclaration peuvent être "
               "différentes d'une ville à l'autre.")]),
    dict(slug="bonifacio", nom="Bonifacio", a="à Bonifacio", dept=("2A", "Corse-du-Sud"),
         region="Corse", type="mer", titre="Conciergerie à Bonifacio : villas et maisons",
         sub="Villa à Sperone, maison à Piantarella ou appartement dans la Haute-Ville : nous louons "
             "votre bien et nous le surveillons l'hiver.",
         intro=["Bonifacio a deux visages. Dans la Haute-Ville, on loue un appartement au-dessus des "
                "falaises, sans voiture. À Sperone, à Piantarella ou à Sant'Amanza, on loue une villa, "
                "avec un jardin, une piscine et des accès à expliquer.",
                "Nous gérons les deux : annonce, voyageurs, ménage, linge et entretien des extérieurs."],
         sections=[("Arriver dans une ville piétonne", [
             "L'été, les quais et le centre historique sont fermés aux voitures à certaines périodes et "
             "à certaines heures. Nous donnons aux voyageurs le bon parking, l'heure à éviter et le "
             "chemin à pied avec des bagages."]),
             ("Prêt avant le 1er juillet", [
             "Le débroussaillement obligatoire doit être terminé avant le 1er juillet. Nous le "
             "programmons au printemps, avec la mise en route de la piscine et le contrôle de la "
             "climatisation. L'hiver, nous passons après les coups de vent."])],
         regle="Une résidence principale se loue librement jusqu'à 120 jours par an. Pour une résidence "
               "secondaire, une <strong>autorisation de changement d'usage est obligatoire dès la "
               "première nuit</strong> : elle dure 2 ans, puis une nouvelle demande est nécessaire. Le "
               "numéro d'enregistrement est obligatoire pour tous.",
         source=("https://bonifacio.declaloc.fr/", "portail de la commune de Bonifacio", "https://bonifacio.declaloc.fr/documents/bonifacio-reglement.pdf"),
         faq=[("Que se passe-t-il après les 2 ans d'autorisation ?",
               "Il faut déposer une nouvelle demande. Nous notons l'échéance et nous préparons le "
               "dossier avec vous avant la saison.")]),
    dict(slug="calvi", nom="Calvi", a="à Calvi", dept=("2B", "Haute-Corse"),
         region="Corse", type="mer", titre="Conciergerie à Calvi : villas et appartements",
         sub="De la Marine à la Revellata, nous louons votre appartement ou votre villa et nous gérons "
             "la maison quand vous êtes sur le continent.",
         intro=["Être propriétaire à Calvi en vivant sur le continent, c'est gérer une fuite, un retard "
                "de bateau ou une clé perdue au téléphone. C'est là qu'une conciergerie sert vraiment.",
                "Nous nous occupons de l'annonce, des voyageurs, du ménage, du linge et des petites "
                "réparations, à la Citadelle, à la Marine, au Mozello et autour de la ville."],
         sections=[("La saison commence au printemps", [
             "Le tournoi de tennis féminin de Calvi se joue en avril, et le stationnement devient "
             "payant du 1er avril au 31 octobre. Ouvrir la maison dès avril demande de la préparer en "
             "mars : eau, chauffage, linge, jardin."]),
             ("Le maquis est tout près", [
             "Si votre propriété est à moins de 200 mètres d'une zone boisée, le débroussaillement est "
             "obligatoire sur 50 mètres autour des constructions. Nous le faisons faire avant l'été et "
             "nous gardons les photos des travaux."])],
         regle="Une résidence principale se loue librement jusqu'à 120 jours par an. Pour une résidence "
               "secondaire ou un investissement, une <strong>autorisation de changement d'usage est "
               "obligatoire dès le premier jour</strong> : elle est personnelle et dure 2 ans. Le numéro "
               "d'enregistrement est obligatoire pour tous.",
         source=("https://ville-calvi.corsica/meubles-de-tourisme-demarches-obligatoires-au-1er-janvier-2025/", "Ville de Calvi"),
         faq=[("Intervenez-vous dans le reste de la Balagne ?",
               "Oui, par exemple à Lumio, à Algajola et à L'Île-Rousse. Indiquez la commune dans votre "
               "demande : les règles changent d'une mairie à l'autre.")]),
    dict(slug="quiberon", nom="Quiberon", a="à Quiberon", dept=("56", "Morbihan"),
         region="Bretagne", type="mer", titre="Conciergerie à Quiberon : maisons et appartements",
         sub="Face à la Grande Plage ou près de Port Haliguen, nous louons votre logement et nous le "
             "protégeons du sel et du vent.",
         intro=["Quiberon est une presqu'île : une route, un train l'été, et la mer partout. Les "
                "voyageurs viennent pour la plage ou le bateau vers Belle-Île, souvent "
                "avec des horaires serrés.",
                "Nous calons les arrivées et les départs sur ces horaires, puis nous gérons l'annonce, "
                "le ménage, le linge et l'entretien."],
         sections=[("Un bateau à prendre, une valise à laisser", [
             "Port Maria est la gare maritime pour Belle-Île, Houat et Hoëdic. Beaucoup de voyageurs "
             "dorment à Quiberon la veille ou le lendemain. Une arrivée tardive possible et des "
             "consignes simples leur changent la vie."]),
             ("Dire où l'on peut se baigner", [
             "La baignade est interdite sur toute la Côte Sauvage. Nous l'écrivons dans le livret "
             "d'accueil, avec les plages conseillées. Pour la maison, nous surveillons les volets, les "
             "joints et les façades exposés au sel."])],
         regle="D'après le règlement municipal de 2024, une résidence principale se loue librement "
               "jusqu'à 120 jours par an. Pour une résidence secondaire, une <strong>autorisation de "
               "changement d'usage est obligatoire dès la première nuit</strong> : elle dure 3 ans, et "
               "leur nombre est limité par foyer fiscal. Ces règles peuvent changer : nous les vérifions "
               "auprès de la mairie avant de publier l'annonce.",
         source=("https://www.ville-quiberon.fr/declaration-des-meubles-de-tourisme/", "Ville de Quiberon"),
         faq=[("Intervenez-vous aussi à Carnac et à Saint-Pierre-Quiberon ?",
               "Oui. Chaque commune a son règlement : indiquez la vôtre dans la demande.")]),
]

TYPES = {
    "montagne": dict(
        puces=["Saison d'<b>hiver et d'été</b>", "Ménage & <b>linge</b>", "Visites <b>hors saison</b>",
               "Estimation <b>gratuite</b>"],
        cards=("Ce que nous faisons pour votre bien", "Tout, ou seulement ce dont vous avez besoin.", [
            ("La location", "Annonce, photos, prix, réservations et messages des voyageurs."),
            ("Les jours d'arrivée", "Ménage complet, lits faits, chauffage remis en route avant l'entrée."),
            ("Le local à skis et les entrées", "Sols protégés, chaussures au sec, clés de casier vérifiées."),
            ("Le froid", "Contrôle du chauffage et des arrivées d'eau quand le logement est vide."),
            ("Les réparations", "Un artisan passe, avec votre accord avant toute dépense importante."),
            ("L'intersaison", "Grand ménage, inventaire, liste de ce qu'il faut remplacer."),
        ]),
        etape="Chalet ou appartement, nombre de couchages, semaines à garder."),
    "mer": dict(
        puces=["Location <b>saisonnière</b>", "Ménage & <b>linge</b>", "Jardin & <b>extérieurs</b>",
               "Suivi <b>l'hiver</b>"],
        cards=("De l'annonce à la fermeture des volets", "Vous choisissez tout, ou une partie.", [
            ("Remplir le calendrier", "Annonce, photos, prix, réservations et échanges avec les voyageurs."),
            ("Entre deux séjours", "Ménage, linge, sable et terrasse : la maison est refaite entièrement."),
            ("Les extérieurs", "Jardin, piscine s'il y en a une, mobilier : les passages se font entre les séjours."),
            ("Le sel et le vent", "Volets, serrures, climatisation : nous contrôlons ce qui s'abîme."),
            ("Les imprévus", "Un artisan intervient, avec votre accord avant toute dépense importante."),
            ("La maison fermée", "Visites, aération et photos quand personne n'y dort."),
        ]),
        etape="Commune, chambres, extérieurs, semaines à garder."),
    "campagne": dict(
        puces=["Location <b>saisonnière</b>", "Piscine & <b>jardin</b>", "Ménage & <b>linge</b>",
               "Suivi <b>toute l'année</b>"],
        cards=("Une maison tenue, louée ou non", "La location est possible, pas obligatoire.", [
            ("Les séjours", "Annonce, prix, réservations et réponses aux voyageurs."),
            ("La piscine", "Contrôle de l'eau avant chaque arrivée, avec votre pisciniste si vous en avez un."),
            ("Le jardin", "Arrosage, taille, terrasse : tout est calé entre deux séjours."),
            ("Le ménage et le linge", "Maison refaite, lits prêts, linge de piscine compris."),
            ("Les réparations", "Un artisan vient, avec votre accord avant toute dépense importante."),
            ("Vos venues", "Maison ouverte, aérée et prête quand vous arrivez."),
        ]),
        etape="Village, chambres, piscine, terrain, semaines à garder."),
}


def chemin(d: dict) -> str:
    return f"/conciergerie-{d['slug']}"


def liens(region: str = "", dept: str = "") -> list:
    """Liens vers les destinations d'une région ou d'un département (autres générateurs)."""
    return [(f"Conciergerie {d['a']}", chemin(d)) for d in D
            if (not region or d["region"] == region) and (not dept or d["dept"][0] == dept)]


def spec(d: dict) -> dict:
    t, a, nom = TYPES[d["type"]], d["a"], d["nom"]
    # Destinations du même type d'abord : ce sont celles qu'un propriétaire compare.
    autres = [x for x in D if x is not d and x["type"] == d["type"]][:5]
    voir = [(f"Conciergerie {x['a']}", chemin(x)) for x in autres]
    h1 = d.get("h1", "Conciergerie à ") + f'<span class="font-serif-italic">{nom if d["slug"] != "ile-de-re" else "île de Ré"}</span>'
    url, qui, *pdf = d["source"]
    reglement = (f' et <a href="{pdf[0]}" target="_blank" rel="noopener">règlement</a>' if pdf else "")
    return dict(
        slug=chemin(d)[1:], title=d["titre"],
        desc=f"Conciergerie {a} pour propriétaires : location, voyageurs, ménage, linge et entretien. "
             f"Vous gardez vos semaines. Estimation gratuite.",
        crumb=nom, trail=[("Accueil", "/"), ("Conciergerie en France", HUB)], nav=NAV,
        service_type=f"Conciergerie {a}", area=nom,
        offers=["Location saisonnière", "Accueil des voyageurs", "Ménage et linge",
                "Entretien et visites hors saison"],
        badge=f"{nom} · {d['dept'][1]}", h1=h1, sub=d["sub"],
        cta="Confier mon bien", mobcta="Confier mon bien", puces=t["puces"],
        intro=d["intro"], cards=t["cards"],
        sections=d["sections"] + [
            (f"Les règles pour louer {a}", [
                d["regle"] + f' Source : <a href="{url}" target="_blank" rel="noopener">{qui}</a>{reglement}, '
                "lu le 26 décembre 2026.", ENREGISTREMENT]),
            ("Combien ça coûte", [
                "<strong>Pour un appartement : 10 %</strong> du montant de vos réservations, hors "
                "forfait ménage. Ni frais d'entrée, ni abonnement.",
                "<strong>Pour une maison, un chalet ou une villa</strong>, le prix vous est donné par "
                "écrit, avant tout accord."])],
        steps=("Comment ça commence", [
            ("1. Vous décrivez le bien", t["etape"]),
            ("2. Nous le visitons", "État du logement, accès, équipement, prestataires déjà en place."),
            ("3. Vous recevez une proposition", "Services, calendrier et prix, par écrit."),
            ("4. Nous préparons la saison", "Remise en état, photos, annonce, ouverture des dates."),
        ]),
        why=("Ce que vous gardez en main", [
            ("Vos semaines", "Elles sont bloquées avant l'ouverture des réservations."),
            ("Vos règles", "Nombre de personnes, animaux, fêtes, durée minimale : vous décidez."),
            ("Vos dépenses", "Aucune dépense importante sans votre accord."),
            ("Vos prestataires", "Si votre artisan ou votre jardinier vous convient, il reste."),
        ]),
        zones=("Nos autres destinations", "", voir + [("Toutes nos villes en France", HUB)],
               "Vous voulez comprendre notre façon de travailler ? Voir la page "
               "<a href=\"/proprietaires\"><strong>Propriétaires</strong></a>."),
        faq_title=f"Questions fréquentes : conciergerie {a}",
        faq=d["faq"] + [
            ("Combien coûte la gestion ?",
             "Pour un appartement, 10 % du montant de vos réservations, hors forfait ménage. Pour une "
             "maison, un chalet ou une villa, le prix vous est donné par écrit, avant tout accord."),
            ("Qui s'occupera de mon bien sur place ?",
             "Nous vous le disons avant tout accord, avec ce que cette personne fait et quand."),
        ],
        form=(f"Parlez-nous de votre bien {a}",
              "Type de bien, chambres, semaines à garder : quelques lignes suffisent pour une première "
              "réponse.", nom, "Conciergerie Airbnb"),
        footer=[("Nos destinations", voir + [("Toutes nos villes", HUB)]),
                ("Propriétaires", [("Confier mon bien", "/proprietaires"),
                                   ("Combien ça coûte", "/combien-coute-une-conciergerie-airbnb"),
                                   ("Changement d'usage", "/changement-usage-meuble-tourisme"),
                                   ("Blog propriétaires", "/blog")])],
        tagline=f"Conciergerie {a} : location, ménage et "
                "<span class=\"font-serif-italic\">entretien</span>.",
        lieu=f"{nom} · {d['region']}")


def main() -> list:
    urls = [build(spec(d)) for d in D]
    print(f"Destinations : {len(urls)} pages")
    return urls


if __name__ == "__main__":
    main()
