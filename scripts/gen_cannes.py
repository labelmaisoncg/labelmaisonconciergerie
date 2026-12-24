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
.cn section{padding:56px 0}
.cn h2.t,.cn #faq h2,.cn #zones h2{max-width:none;font-family:'Playfair Display',Georgia,serif;font-weight:600;font-size:clamp(1.7rem,3.4vw,2.4rem);line-height:1.15;letter-spacing:-.01em;margin:0 0 10px;color:#2C2418;text-align:center}
.cn .eyebrow::after{display:none}
.cn .eyebrow{display:block;text-align:center;font-size:.72rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#A97C30;margin-bottom:12px}
.cn .chapo{max-width:38rem;margin:0 auto;text-align:center;color:#55514A;font-size:1.05rem}
.cn .tete{padding:64px 24px 28px;text-align:center}
.cn .tete h1{font-family:'Playfair Display',Georgia,serif;font-weight:600;font-size:clamp(2.2rem,6vw,3.8rem);line-height:1.08;letter-spacing:-.02em;margin:18px auto 16px;max-width:16ch;color:#2C2418}
.cn .tete h1 em{font-style:italic;color:#A97C30}
.cn .tete p{max-width:34rem;margin:0 auto 24px;color:#55514A;font-size:1.1rem}
.cn .tete .hero-badge{align-self:auto}
.cn .tete .badges{justify-content:center}
.cn .chiffres{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;max-width:920px;margin:0 auto}
.cn .chiffre{text-align:center;padding:8px 18px}
.cn .chiffre+.chiffre{border-left:1px solid #ECE3D0}
.cn .chiffre b{display:block;font-family:'Playfair Display',Georgia,serif;font-weight:600;font-size:clamp(2.4rem,6vw,3.6rem);line-height:1;color:#A97C30}
.cn .chiffre span{display:block;margin-top:10px;color:#2C2418;font-weight:600}
.cn .chiffre small{display:block;margin-top:4px;color:#8A8377;font-size:.8rem}
.cn .chiffre small a{color:inherit}
.cn .frise{display:grid;grid-template-columns:repeat(12,minmax(84px,1fr));gap:0;margin-top:36px;overflow-x:auto;padding-bottom:10px;scroll-snap-type:x proximity}
.cn .mois{scroll-snap-align:start;padding:0 6px;min-height:150px}
.cn .mois i{display:block;font-style:normal;font-size:.7rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#8A8377;padding-bottom:12px;border-bottom:1px solid #ECE3D0;position:relative}
.cn .mois i:after{content:"";position:absolute;left:0;bottom:-4px;width:7px;height:7px;border-radius:50%;background:#ECE3D0}
.cn .mois.plein i{color:#2C2418}
.cn .mois.plein i:after{background:#A97C30}
.cn .ev{margin-top:12px;background:#fff;border:1px solid #ECE3D0;border-radius:12px;padding:9px 10px}
.cn .ev b{display:block;font-size:.84rem;line-height:1.2;color:#2C2418}
.cn .ev span{display:block;font-size:.74rem;color:#8A8377;margin-top:3px;line-height:1.3}
.cn .note{max-width:44rem;margin:18px auto 0;text-align:center;font-size:.8rem;color:#8A8377}
.cn .note a{color:#7C561D}
.cn .onglets{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:30px auto 0;max-width:820px}
.cn .onglets button{font:inherit;font-weight:600;font-size:.9rem;padding:10px 16px;border-radius:999px;border:1px solid #ECE3D0;background:#fff;color:#55514A;cursor:pointer;transition:.2s}
.cn .onglets button[aria-selected=true]{background:#403118;border-color:#403118;color:#fff}
.cn .panneaux{max-width:640px;margin:26px auto 0;text-align:center;min-height:9.5em}
.cn .panneau h3{font-family:'Playfair Display',Georgia,serif;font-weight:600;font-size:1.5rem;margin:0 0 10px;color:#2C2418}
.cn .panneau p{margin:0;color:#55514A;font-size:1.02rem}
.cn .panneaux.js .panneau{display:none}
.cn .panneaux.js .panneau.on{display:block;animation:cnfade .35s ease}
.cn .panneaux:not(.js) .panneau+.panneau{margin-top:26px}
@keyframes cnfade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.cn .inclus{display:grid;grid-template-columns:repeat(3,1fr);gap:34px 40px;max-width:940px;margin:38px auto 0}
.cn .inclus div{border-top:1px solid #ECE3D0;padding-top:16px}
.cn .inclus b{display:block;color:#2C2418;font-size:1rem;margin-bottom:4px}
.cn .inclus span{color:#6B655B;font-size:.93rem;line-height:1.5}
.cn .pas{display:grid;grid-template-columns:repeat(5,1fr);gap:22px;max-width:1000px;margin:40px auto 0;counter-reset:pas}
.cn .pas div{counter-increment:pas;text-align:center}
.cn .pas div:before{content:counter(pas);display:flex;align-items:center;justify-content:center;width:38px;height:38px;margin:0 auto 12px;border-radius:50%;border:1px solid #A97C30;color:#A97C30;font-family:'Playfair Display',Georgia,serif;font-size:1.05rem}
.cn .pas b{display:block;color:#2C2418;margin-bottom:4px}
.cn .pas span{color:#6B655B;font-size:.9rem;line-height:1.45}
.cn .guide{max-width:820px;margin:30px auto 0}
.cn .guide .ans p{margin:0 0 12px}
.cn .guide .ans p:last-child{margin-bottom:0}
.cn .guide .ans a{color:#7C561D}
.cn .tabwrap{overflow-x:auto;margin:6px 0 12px;border:1px solid #ECE3D0;border-radius:12px;background:#fff}
.cn .tab{width:100%;border-collapse:collapse;font-size:.9rem;min-width:460px}
.cn .tab th,.cn .tab td{padding:10px 14px;text-align:left;border-bottom:1px solid #ECE3D0;vertical-align:top}
.cn .tab th{font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:#8A7A52;background:#F4F1EA}
.cn .tab tr:last-child td{border-bottom:0}
.cn #faq{max-width:820px;margin:0 auto}
.cn #zones{text-align:center}
.cn #zones .zones{justify-content:center}
.cn #zones .lead{margin:0 auto}
.cn .doux{background:#F4F1EA}
.cn .rv{opacity:0;transform:translateY(14px);transition:opacity .7s ease,transform .7s ease}
.cn .rv.vu{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.cn .rv{opacity:1;transform:none;transition:none}}
@media(max-width:820px){
.cn section{padding:44px 0}
.cn .frise{grid-template-columns:repeat(12,118px)}
.cn .chiffres{grid-template-columns:1fr;gap:26px}
.cn .chiffre+.chiffre{border-left:0;border-top:1px solid #ECE3D0;padding-top:26px}
.cn .inclus{grid-template-columns:1fr 1fr;gap:24px}
.cn .pas{grid-template-columns:1fr;gap:20px;max-width:340px}
.cn .panneaux{min-height:13em}
.cn .onglets{flex-wrap:nowrap;justify-content:flex-start;overflow-x:auto;padding:0 4px 6px;scrollbar-width:none}
.cn .onglets button{white-space:nowrap}
}
@media(max-width:480px){.cn .inclus{grid-template-columns:1fr}}
</style>"""

SCRIPT = """<script>
(function(){
  var racine=document.querySelector('.cn'); if(!racine) return;
  // Apparition douce des sections.
  var rv=[].slice.call(racine.querySelectorAll('.rv'));
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('vu');io.unobserve(e.target);}});},{threshold:.12});
    rv.forEach(function(el){io.observe(el);});
  } else { rv.forEach(function(el){el.classList.add('vu');}); }
  // Quartiers : un seul panneau visible.
  var px=racine.querySelector('.panneaux'), bs=[].slice.call(racine.querySelectorAll('.onglets button'));
  if(px&&bs.length){
    var ps=[].slice.call(px.querySelectorAll('.panneau')); px.classList.add('js');
    var montrer=function(i){ps.forEach(function(p,k){p.classList.toggle('on',k===i);});bs.forEach(function(b,k){b.setAttribute('aria-selected',k===i?'true':'false');});};
    bs.forEach(function(b,i){b.addEventListener('click',function(){montrer(i);});});
    montrer(0);
  }
  // Frise : se place sur le prochain mois chargé.
  var fr=racine.querySelector('.frise');
  if(fr){var m=new Date().getMonth(), c=fr.children[m>=11?0:m]; if(c&&fr.scrollWidth>fr.clientWidth) fr.scrollLeft=c.offsetLeft-fr.offsetLeft;}
})();
</script>"""

MOIS = ["Janv.", "Févr.", "Mars", "Avril", "Mai", "Juin", "Juil.", "Août", "Sept.", "Oct.", "Nov.", "Déc."]


def chiffres() -> str:
    items = [
        ("10 %", "de commission", "hors forfait ménage, sans frais d'entrée", ""),
        ("168", "événements au Palais en 2025", "sur 340 jours d'activité", S_PALAIS),
        ("44,2 %", "de résidences secondaires", "INSEE, recensement 2023", S_INSEE),
    ]
    blocs = "".join(
        f'<div class="chiffre"><b>{n}</b><span>{t}</span><small>'
        + (f'<a href="{u}" target="_blank" rel="noopener">{d}</a>' if u else d)
        + "</small></div>" for n, t, d, u in items)
    return ('<section class="wrap rv"><span class="eyebrow">Cannes en trois chiffres</span>'
            '<h2 class="t">Une ville qui reçoit toute l\'année</h2>'
            '<p class="chapo">Près d\'un logement sur deux est une résidence secondaire, et le '
            'Palais des Festivals tourne presque toute l\'année. Vacanciers l\'été, congressistes '
            'le reste du temps : c\'est ce double calendrier que nous gérons pour vous.</p>'
            f'<div class="chiffres" style="margin-top:40px">{blocs}</div></section>')


def frise() -> str:
    cols = []
    for m, nom in enumerate(MOIS, start=1):
        evs = [e for e in CONGRES if e[3] == m]
        pills = "".join(f'<div class="ev"><b>{C.esc(e[0])}</b><span>{C.esc(e[1])}</span></div>'
                        for e in evs)
        cols.append(f'<div class="mois{" plein" if evs else ""}"><i>{nom}</i>{pills}</div>')
    return ('<section class="doux rv" id="congres"><div class="wrap">'
            '<span class="eyebrow">Calendrier 2027</span>'
            '<h2 class="t">Les congrès qui font l\'année</h2>'
            '<p class="chapo">Ces semaines se réservent tôt, souvent plusieurs mois avant. '
            'Le prix et la durée de séjour se préparent en amont.</p>'
            f'<div class="frise">{"".join(cols)}</div>'
            f'<p class="note">Dates relevées en {RELEVE} sur '
            f'{src(S_AGENDA, "l’agenda du Palais des Festivals")} et les sites des organisateurs. '
            'Vérifiez-les avant de bloquer votre calendrier.</p></div></section>')


def quartiers() -> str:
    boutons = "".join(
        f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}">'
        f'{C.esc(n)}</button>' for i, (n, _) in enumerate(QUARTIERS))
    panneaux = "".join(
        f'<div class="panneau{" on" if i == 0 else ""}" role="tabpanel"><h3>{C.esc(n)}</h3>'
        f'<p>{d}</p></div>' for i, (n, d) in enumerate(QUARTIERS))
    return ('<section class="wrap rv" id="quartiers"><span class="eyebrow">Quartier par quartier</span>'
            '<h2 class="t">Où se trouve votre logement ?</h2>'
            '<p class="chapo">Un même logement ne se loue pas de la même façon selon son adresse.</p>'
            f'<div class="onglets" role="tablist">{boutons}</div>'
            f'<div class="panneaux">{panneaux}</div></section>')


def inclus() -> str:
    blocs = "".join(f"<div><b>{t}</b><span>{d}</span></div>" for t, d in INCLUS_COURT)
    return ('<section class="doux rv" id="commission"><div class="wrap">'
            '<span class="eyebrow">Tout compris</span>'
            '<h2 class="t">Une seule commission : 10 %</h2>'
            '<p class="chapo">Calculée sur le montant de vos réservations, hors forfait ménage. '
            'Ni frais d\'entrée, ni abonnement. Pour une maison ou une villa, le prix vous est donné par écrit, avant tout accord.</p>'
            f'<div class="inclus">{blocs}</div></div></section>')


def pas() -> str:
    blocs = "".join(f"<div><b>{t}</b><span>{d}</span></div>" for t, d in PAS)
    return ('<section class="wrap rv"><span class="eyebrow">Démarrer</span>'
            '<h2 class="t">Cinq étapes, et c\'est lancé</h2>'
            f'<div class="pas">{blocs}</div></section>')


def tableau(entetes: list, lignes: list) -> str:
    th = "".join(f'<th scope="col">{h}</th>' for h in entetes)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in lignes)
    return (f'<div class="tabwrap"><table class="tab"><thead><tr>{th}</tr></thead>'
            f'<tbody>{tr}</tbody></table></div>')


def guide() -> str:
    def bloc(q: str, paras: list) -> str:
        return (f"<details><summary>{C.esc(q)}</summary><div class=\"ans\">"
                + "".join(x if x.startswith("<div") else f"<p>{x}</p>" for x in paras)
                + "</div></details>")
    d = "".join(bloc(q, p) for q, p in GUIDE())
    return ('<section class="wrap rv" id="guide"><span class="eyebrow">Le guide du propriétaire</span>'
            '<h2 class="t">Louer à Cannes, dans les règles</h2>'
            '<p class="chapo">Tout ce que nous avons vérifié à la source. Ouvrez le sujet qui '
            'vous concerne.</p>'
            f'<div class="guide">{d}</div></section>')


CONGRES = [
    ("MIDEM", "19 au 21 janvier 2027", "Musique", 1),
    ("Canneseries", "11 au 16 février 2027", "Séries", 2),
    ("Festival International des Jeux", "26 au 28 février 2027", "Grand public", 2),
    ("MIPIM", "16 au 19 mars 2027", "Immobilier", 3),
    ("Festival de Cannes", "11 au 22 mai 2027", "Cinéma", 5),
    ("Cannes Lions", "21 au 25 juin 2027", "Publicité", 6),
    ("Cannes Yachting Festival", "Septembre 2027", "Nautisme", 9),
    ("TFWA World Exhibition", "Automne 2027, dates à venir", "Commerce hors taxes", 10),
    ("MIPCOM", "18 au 21 octobre 2027", "Audiovisuel", 10),
    ("MAPIC", "3 et 4 novembre 2027", "Immobilier commercial", 11),
    ("ILTM", "Fin d'année, dates à venir", "Voyage de luxe", 12),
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

FAQ = [
    ("Combien coûte votre conciergerie à Cannes ?",
     "Notre commission est de 10 % du montant de vos réservations, hors forfait ménage. Il n'y a "
     "ni frais d'entrée ni abonnement : un mois sans réservation ne vous coûte aucune commission. "
     "Pour une maison ou une villa, le prix vous est donné par écrit, avant tout accord."),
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
     "<a href=\"/gestion-villa-cannes\">gestion de villa à Cannes</a>."),
    ("Quand faut-il vous contacter pour la saison 2027 ?",
     "Le plus tôt est le mieux. Le premier grand salon de l'année arrive dès janvier et le "
     "Festival en mai. Annonce, photos, prix, déclaration, ménage : un logement confié cet hiver "
     "est prêt pour les salons du printemps."),
]


INCLUS_COURT = [
    ("L'annonce", "Rédigée, illustrée et tenue à jour : étage, accès, temps à pied jusqu'au Palais."),
    ("Les prix", "Ajustés chaque nuit selon la saison et le calendrier du Palais."),
    ("Les voyageurs", "Nous répondons avant, pendant et après le séjour, soir et week-end compris."),
    ("Les arrivées et les départs", "Chaque arrivée est préparée, chaque départ est contrôlé."),
    ("Le ménage et le linge", "Entre deux séjours. Ce forfait est payé par le voyageur."),
    ("Le relevé mensuel", "Le détail de vos réservations et de vos revenus, chaque mois."),
]

PAS = [
    ("Premier contact", "Le formulaire ou WhatsApp. Nous parlons du logement et de vos dates."),
    ("Estimation", "Fondée sur des logements comparables à Cannes. Elle est gratuite."),
    ("Démarches", "Déclaration, numéro, copropriété : chaque point est vérifié avec vous."),
    ("Mise en ligne", "Photos, annonce, prix, ménage : tout est prêt avant la première réservation."),
    ("La saison", "Nous gérons le quotidien. Vous recevez votre relevé chaque mois."),
]


def GUIDE() -> list:
    return [
        ("La déclaration à la mairie de Cannes", [
            "Elle est obligatoire pour tous : logement classé ou non, résidence principale ou "
            "secondaire. Vous recevez un numéro d'enregistrement de 13 caractères, à afficher sur "
            "chaque annonce. La mairie indique une amende pouvant aller jusqu'à 5 000 € à défaut "
            f"de déclaration. {src(S_MAIRIE, 'Source : Ville de Cannes')}.",
            f"À ce jour, la démarche se fait sur {src(S_TELESERVICE, 'le téléservice de la Ville')}. "
            "Un téléservice national doit la remplacer : les numéros délivrés par la Ville devront "
            f"être renouvelés, puis ne seront plus valables. {src(S_SP_FISC, 'Source : service-public')}.",
        ]),
        ("Résidence principale : 120 jours par an", [
            "C'est le plafond indiqué par la mairie. La loi permet à une commune de l'abaisser à "
            f"90 jours. {src(S_SP_120, 'Source : service-public')}. Nous vérifions la règle en "
            "vigueur avant chaque mise en ligne.",
        ]),
        ("Quotas et changement d'usage", [
            "À vérifier logement par logement. La Ville a annoncé en août 2025 des quotas dans les "
            "quartiers les plus tendus (la Banane, le Suquet), pour une application prévue en 2026. "
            f"Nous n'avons pas trouvé le texte voté à la date de rédaction ({RELEVE}). Nous "
            "vérifions donc la situation de chaque logement auprès de la mairie avant de le prendre.",
        ]),
        ("La copropriété", [
            "Les règlements établis depuis le 21 novembre 2024 doivent dire si le meublé de tourisme "
            "est autorisé. Dans les règlements plus anciens, une clause d'habitation « exclusivement "
            "bourgeoise » l'interdit. Vous devez aussi informer le syndic que le logement est déclaré "
            f"en meublé de tourisme. {src(S_SP_MEUBLE, 'Source : service-public')}.",
        ]),
        ("La taxe de séjour à Cannes en 2026", [
            "Elle est payée par le voyageur, par personne et par nuit. Une taxe additionnelle de "
            "34 % s'ajoute au tarif voté par la Ville.",
            tableau(["Catégorie", "Tarif de la Ville", "Total"], TAXE),
            "Un meublé classé paie un tarif fixe. Pour un non classé, la taxe suit le prix de la "
            "nuit : le classement devient intéressant dès que ce prix monte, ce qui est le cas "
            "pendant les salons.",
            "Même quand Airbnb ou Booking collecte la taxe, le loueur doit transmettre à la Ville, "
            "chaque trimestre, le détail de ses locations. Les mineurs sont exonérés.",
            f"Tarifs 2026, délibération du 27 juin 2025. {src(S_TARIFS, 'Source : portail de la taxe de séjour de la Ville de Cannes')}. "
            "Les tarifs 2027 n'étaient pas publiés à la date de rédaction.",
        ]),
        ("La fiscalité depuis la loi du 19 novembre 2024", [
            "Pour les revenus de 2026, au régime micro-BIC : un meublé non classé a droit à un "
            "abattement de 30 %, jusqu'à 15 000 € de recettes par an ; un meublé classé, à un "
            "abattement de 50 %, jusqu'à 83 600 €. Au-delà, c'est le régime réel. "
            f"{src(S_SP_FISC, 'Source : service-public')}.",
            "Nous vous signalons les points à vérifier ; votre expert-comptable tranche.",
        ]),
        ("Ce qu'un congrès change pour votre logement", [
            "Avant le salon, le prix et la durée minimale de séjour se règlent des mois à l'avance. "
            "Un logement ouvert trop tard, ou à un prix d'été, passe à côté de la semaine.",
            "Pendant le salon, un congressiste arrive tard, repart tôt et n'a pas de temps à perdre. "
            "Wi-Fi qui fonctionne, accès simple, réponse rapide : c'est ce qu'il note.",
            "Entre deux salons, les semaines calmes se remplissent avec des séjours plus longs et "
            "un prix adapté.",
        ]),
        ("10 %, à comparer avec ce qui se pratique à Cannes", [
            "Nous avons relevé les pages publiques d'une dizaine de conciergeries présentes à "
            f"Cannes ({RELEVE}). La commission affichée y est le plus souvent autour de 20 %, "
            "parfois plus, parfois avec des frais d'entrée. La nôtre est de 10 %.",
            "Comparez toujours à périmètre égal : ce que la commission comprend, sur quelle base "
            "elle est calculée, et qui paie le ménage.",
        ]),
    ]


def main() -> str:
    url = C.SITE + PATH
    v = next(x for x in F.V if x[1] == "cannes")
    voisines = F.by_region(v)
    trail = [("Accueil", "/"), ("Côte d'Azur", "/conciergerie-cote-d-azur"), ("Cannes", PATH)]
    puces = "".join(f'<span class="badge">{p}</span>' for p in
                    ["Commission de <b>10 %</b>", "Ni frais d'entrée <b>ni abonnement</b>",
                     "Estimation <b>gratuite</b>"])

    parts = [
        C.head(TITLE, DESC, PATH,
               [C.ld_service("Conciergerie Airbnb et gestion de location courte durée à Cannes",
                             "Cannes", url, DESC,
                             ["Création et tenue de l'annonce", "Tarification",
                              "Accueil des voyageurs", "Ménage et linge", "Relevé mensuel"]),
                C.ld_faq([(q, C.strip_tags(a)) for q, a in FAQ]), C.ld_breadcrumb(trail)]),
        C.header([("Côte d'Azur", "/conciergerie-cote-d-azur"), ("France", F.HUB),
                  ("Simulateur", "/simulateur-revenus-airbnb"),
                  ("Propriétaires", "/proprietaires-cote-d-azur")]),
        C.crumb(trail),
        STYLE,
        '<main class="cn">',
        '<section class="wrap tete">'
        '<span class="hero-badge">Cannes · Alpes-Maritimes</span>'
        '<h1>Conciergerie Airbnb à <em>Cannes</em></h1>'
        '<p>Votre appartement ou votre villa, loué et géré congrès après congrès. '
        'Vous gardez vos dates, vous recevez vos revenus.</p>'
        f'<div class="badges">{puces}</div></section>',
        SUD.formulaire_etapes(
            villes=("Cannes", "Le Cannet", "Mandelieu-la-Napoule", "Mougins", "Antibes"),
            message="Propriétaire · Cannes", page_title=TITLE, ville_defaut="Cannes",
            exemple="Par exemple : Cannes, Le Cannet"),
        chiffres(),
        frise(),
        quartiers(),
        inclus(),
        pas(),
        guide(),
        '<div class="rv">' + C.faq("Questions de propriétaires à Cannes", FAQ) + "</div>",
        C.zones("Autour de Cannes",
                "Nous intervenons partout sur la Côte d'Azur et en France.",
                [("Nice", "/conciergerie-airbnb-nice"),
                 ("Antibes", "/conciergerie-airbnb-antibes"),
                 ("Mandelieu-la-Napoule", "/conciergerie-airbnb-mandelieu-la-napoule"),
                 ("Juan-les-Pins", "/conciergerie-airbnb-juan-les-pins"),
                 ("Grasse", "/conciergerie-airbnb-grasse"),
                 ("Saint-Tropez", "/conciergerie-airbnb-saint-tropez")]
                + [("Toute la Côte d'Azur", "/conciergerie-cote-d-azur"),
                   ("Gestion de villa", "/gestion-villa-cote-d-azur"),
                   ("Propriétaires sur la Côte d'Azur", "/proprietaires-cote-d-azur")],
                extra=("Voir aussi : le <a href=\"/simulateur-revenus-airbnb\"><strong>simulateur "
                       "de revenus</strong></a>, la <a href=\"/conciergerie-luxe-cannes\">"
                       "conciergerie de luxe à Cannes</a> et le "
                       "<a href=\"/cerclelabelmaison\">Cercle Label Maison</a>.")),
        "</main>",
        SCRIPT,
        C.footer([("Côte d'Azur", [(f"Conciergerie {x[0]}", f"/conciergerie-airbnb-{x[1]}")
                                   for x in voisines] + [("Toutes nos villes", F.HUB)]),
                  ("Nos services", [("Propriétaires Côte d'Azur", "/proprietaires-cote-d-azur"),
                                    ("Gestion de villa", "/gestion-villa-cote-d-azur"),
                                    ("Ménage Airbnb", "/menage-airbnb"),
                                    ("Linge Airbnb", "/linge-airbnb"),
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
