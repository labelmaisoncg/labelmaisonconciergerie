# -*- coding: utf-8 -*-
"""Page « Propriétaires sur la Côte d'Azur » (/proprietaires-cote-d-azur).

Page de conversion : trouver des logements à gérer dans le Sud pour la saison 2027
(Nice, Cannes, Antibes, Saint-Tropez et alentour). Une seule action : demander une
estimation, en trois étapes, tout en haut de la page.

Faits repris de la fiche de la marque et du site : commission de 10 %, ménage payé
par le voyageur, co-hôte sur Airbnb, obligation de moyens. Aucun chiffre de revenu,
aucun avis, photo réelle uniquement.

Lancer : python3 scripts/gen_proprietaires_sud.py  puis  python3 scripts/build_seo_index.py
"""
from __future__ import annotations

import seo_article as ART
import seo_common as C

PATH = "/proprietaires-cote-d-azur"
SLUG = "proprietaires-cote-d-azur"
TITLE = "Propriétaires sur la Côte d'Azur : confiez votre logement"
DESC = ("Appartement ou villa à Nice, Cannes, Antibes ou Saint-Tropez : Label Maison le gère "
        "pour la saison 2027. Commission de 10 %. Estimation gratuite.")

VILLES = [
    ("Nice", "/conciergerie-airbnb-nice"),
    ("Cannes", "/conciergerie-airbnb-cannes"),
    ("Antibes", "/conciergerie-airbnb-antibes"),
    ("Juan-les-Pins", "/conciergerie-airbnb-juan-les-pins"),
    ("Saint-Tropez", "/conciergerie-airbnb-saint-tropez"),
    ("Menton", "/conciergerie-airbnb-menton"),
    ("Cagnes-sur-Mer", "/conciergerie-airbnb-cagnes-sur-mer"),
    ("Villeneuve-Loubet", "/conciergerie-airbnb-villeneuve-loubet"),
    ("Mandelieu-la-Napoule", "/conciergerie-airbnb-mandelieu-la-napoule"),
    ("Grasse", "/conciergerie-airbnb-grasse"),
    ("Fréjus", "/conciergerie-airbnb-frejus"),
    ("Saint-Raphaël", "/conciergerie-airbnb-saint-raphael"),
    ("Gestion de villa", "/gestion-villa-cote-d-azur"),
    ("Toute la Côte d'Azur", "/conciergerie-cote-d-azur"),
]

FAQ = [
    ("Combien coûte la conciergerie ?",
     "Notre commission est de 10 % du montant de vos réservations, hors forfait ménage. Il n'y a "
     "ni frais d'entrée ni abonnement : un mois sans réservation ne vous coûte aucune commission. "
     "Pour une maison ou une villa, le prix vous est donné par écrit, avant tout accord."),
    ("Qui paie le ménage et le linge ?",
     "Le voyageur. Un forfait ménage et linge est ajouté à chaque réservation. Il ne vient pas en "
     "déduction de vos revenus."),
    ("J'occupe mon logement une partie de l'été. Est-ce possible ?",
     "Oui. Vous ouvrez les périodes que vous voulez louer, et nous ne gérons que celles-là. Vos "
     "dates restent vos dates."),
    ("Qui encaisse l'argent des réservations ?",
     "Les voyageurs paient sur la plateforme. Sur Airbnb, Label Maison intervient comme co-hôte : "
     "la plateforme vous verse vos revenus et nous verse notre commission, sans que vos fonds "
     "passent par nous."),
    ("Dois-je déclarer ma location ?",
     "Oui. Un meublé de tourisme se déclare, avec un numéro d'enregistrement à afficher sur "
     "l'annonce là où la commune le délivre. Les règles changent d'une ville à l'autre : nous "
     "vérifions celles de votre commune avant la mise en ligne."),
    ("Promettez-vous un niveau de revenus ?",
     "Non. Les revenus d'un logement dépendent de son emplacement, de la saison et de la demande. "
     "Nous nous engageons sur les moyens : une annonce soignée, un prix suivi, un logement prêt à "
     "chaque arrivée. L'estimation que nous vous remettons s'appuie sur des logements comparables, "
     "et elle reste une estimation."),
    ("Quand faut-il vous contacter pour la saison 2027 ?",
     "Le plus tôt est le mieux. Une saison se prépare en hiver : annonce, photos, prix, "
     "organisation du ménage. Un logement confié avant le printemps 2027 peut être prêt pour la "
     "haute saison."),
]

# Formulaire en trois étapes. Il garde la classe « auditform » : l'envoi passe par
# /js/audit-form.js (même chemin que les autres pages, même suivi dans le CRM). Sans
# script, les trois étapes s'affichent l'une sous l'autre et le formulaire reste utilisable.
STYLE_ETAPES = """<style>
.etapes-form .barre{display:flex;gap:8px;margin:0 0 10px}
.etapes-form .barre span{flex:1;height:4px;border-radius:99px;background:#ECE3D0;transition:background .3s}
.etapes-form .barre span.on{background:#A97C30}
.etapes-form .compte{font-size:.72rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#8A7A52;margin:0}
.etapes-form .question{font-family:'Playfair Display',Georgia,serif;font-size:1.35rem;line-height:1.25;margin:10px 0 14px;color:#2C2418}
.etapes-form.js [data-etape]{display:none}
.etapes-form.js [data-etape].on{display:block}
.etapes-form .choix{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.etapes-form .choix label,.etapes-form .puces button{display:flex;align-items:center;min-height:44px;padding:9px 12px;border-radius:10px;border:1px solid #ECE3D0;background:#F4F1EA;color:#2C2418;font:inherit;font-weight:600;font-size:.92rem;cursor:pointer}
.etapes-form .choix label:hover,.etapes-form .puces button:hover{border-color:#A97C30}
.etapes-form .choix input{position:absolute;opacity:0;width:1px;height:1px}
.etapes-form .choix label:has(input:checked){border-color:#A97C30;background:rgba(169,124,48,.1);color:#7C561D}
.etapes-form .choix label:has(input:focus-visible){outline:2px solid #A97C30;outline-offset:2px}
.etapes-form .puces{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.etapes-form .puces button{min-height:44px;border-radius:99px;font-size:.85rem;background:#fff}
.etapes-form .suite{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:16px}
.etapes-form .retour{background:none;border:0;font:inherit;font-weight:600;color:#55514A;text-decoration:underline;text-underline-offset:4px;cursor:pointer;padding:10px 4px}
/* Sans script : tout s'affiche, les boutons d'étape n'ont pas lieu d'être. */
.etapes-form:not(.js) [data-suite],.etapes-form:not(.js) [data-retour],.etapes-form:not(.js) .barre,.etapes-form:not(.js) .compte{display:none}
.etapes-form.envoye [data-etape],.etapes-form.envoye .barre,.etapes-form.envoye .compte,.etapes-form.envoye .disc{display:none!important}
.etapes-form .question:focus{outline:none}
.etapes-form .alerte{color:#b00020;font-weight:600;font-size:.9rem;margin:10px 0 0;min-height:1.2em}
</style>"""

SCRIPT_ETAPES = """<script>
(function(){
  var f=document.querySelector('.etapes-form'); if(!f) return;
  f.classList.add('js');
  var pas=[].slice.call(f.querySelectorAll('[data-etape]')), barres=f.querySelectorAll('.barre span');
  var compte=f.querySelector('.compte'), alerte=f.querySelector('.alerte'), n=0;
  var ville=f.querySelector('[name=ville]');
  function bien(){return f.querySelector('[name=type]:checked');}
  function montrer(i,focus){
    n=i; alerte.textContent='';
    pas.forEach(function(p,k){p.classList.toggle('on',k===i);});
    [].forEach.call(barres,function(b,k){b.classList.toggle('on',k<=i);});
    compte.textContent='Étape '+(i+1)+' sur '+pas.length;
    if(focus){var q=pas[i].querySelector('.question'); if(q) q.focus();}
  }
  function controle(){
    if(n===0 && ville.value.trim().length<2){alerte.textContent='Indiquez la ville du logement.';return false;}
    if(n===1 && !bien()){alerte.textContent='Choisissez le type de logement.';return false;}
    return true;
  }
  f.addEventListener('click',function(e){
    var t=e.target.closest('button'); if(!t) return;
    if(t.hasAttribute('data-ville')){ville.value=t.getAttribute('data-ville');montrer(1,true);}
    else if(t.hasAttribute('data-suite')){if(controle()) montrer(n+1,true);}
    else if(t.hasAttribute('data-retour')){montrer(Math.max(n-1,0),true);}
  });
  f.addEventListener('change',function(e){
    if(e.target.name==='type' && e.target.checked) montrer(2,true);
  });
  // Après un envoi réussi (audit-form.js vide le formulaire) : on ne laisse que le message.
  f.addEventListener('reset',function(){f.classList.add('envoye');});
  f.addEventListener('keydown',function(e){
    if(e.key==='Enter' && n<pas.length-1 && e.target.tagName!=='BUTTON'){e.preventDefault();if(controle()) montrer(n+1,true);}
  });
  montrer(0,false);
})();
</script>"""


def formulaire_etapes(villes: tuple = ("Nice", "Cannes", "Antibes", "Saint-Tropez", "Menton", "Fréjus"),
                      message: str = "Propriétaire · Côte d'Azur · saison 2027",
                      page_title: str = TITLE, ville_defaut: str = "",
                      exemple: str = "Par exemple : Nice, Cannes, Antibes") -> str:
    """Formulaire d'estimation en trois étapes. Réutilisé par les pages de ville du Sud."""
    puces = "".join(f'<button type="button" data-ville="{C.esc(v)}">{C.esc(v)}</button>'
                    for v in villes)
    valeur = f' value="{C.esc(ville_defaut)}"' if ville_defaut else ""
    biens = "".join(f'<label><input type="radio" name="type" value="{C.esc(b)}">{C.esc(b)}</label>'
                    for b in ("Studio", "Appartement 1 chambre", "Appartement 2 chambres",
                              "Appartement 3 chambres ou plus", "Villa", "Autre logement"))
    return f"""{STYLE_ETAPES}
<section class="wrap" id="contact-form"><div class="band">
<div class="grid g2" style="gap:26px;align-items:center">
<div>
<h2>Recevez votre estimation en trois questions</h2>
<p style="color:rgba(255,255,255,.85)">Dites-nous où se trouve votre logement. Nous vous recontactons, puis nous vous remettons une estimation fondée sur des logements comparables. Elle est gratuite et ne vous engage à rien.</p>
<p style="color:rgba(255,255,255,.85)">Vous préférez en parler ? <a href="{C.WA}" target="_blank" rel="noopener" style="color:#fff;font-weight:700">{C.TEL}</a></p>
<p style="color:rgba(255,255,255,.85)"><a href="{C.WA}" rel="nofollow" style="color:#fff;text-decoration:underline">Ou écrivez-nous sur WhatsApp</a></p>
</div>
<div class="formcard">
<form class="auditform etapes-form" action="/api/contact" method="POST" novalidate data-merci="Merci ! Votre demande d’estimation est bien partie. Nous vous recontactons très vite.">
<div class="barre" aria-hidden="true"><span class="on"></span><span></span><span></span></div>
<p class="compte" aria-live="polite">Étape 1 sur 3</p>
<div data-etape class="on">
<p class="question" tabindex="-1">Où se trouve votre logement ?</p>
<label>Ville<input name="ville" autocomplete="address-level2" placeholder="{C.esc(exemple)}"{valeur}></label>
<div class="puces">{puces}</div>
<div class="suite"><button class="btn" type="button" data-suite>Continuer</button></div>
</div>
<div data-etape>
<p class="question" tabindex="-1" id="q-bien">Quel logement ?</p>
<div class="choix" role="radiogroup" aria-labelledby="q-bien">{biens}</div>
<div class="suite"><button class="retour" type="button" data-retour>Retour</button></div>
</div>
<div data-etape>
<p class="question" tabindex="-1">Où envoyer votre estimation ?</p>
<div class="formgrid">
<div><label for="pe-prenom">Prénom</label><input id="pe-prenom" name="prenom" autocomplete="given-name"></div>
<div><label for="pe-tel">Téléphone</label><input id="pe-tel" name="telephone" type="tel" autocomplete="tel"></div>
<div class="full"><label for="pe-email">E-mail (obligatoire)</label><input id="pe-email" name="email" type="email" autocomplete="email" required></div>
</div>
<div class="suite"><button class="btn" type="submit">Recevoir mon estimation</button><button class="retour" type="button" data-retour>Retour</button></div>
</div>
<input type="hidden" name="message" value="{C.esc(message)}">
<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
<input type="hidden" name="page" value="{C.esc(page_title)}">
<p class="alerte" role="alert"></p>
<p class="disc" style="margin-top:10px">En envoyant ce formulaire, vous acceptez d'être recontacté par Label Maison Conciergerie. Vos données ne sont jamais revendues.</p>
</form>
</div>
</div>
</div></section>
{SCRIPT_ETAPES}"""


def main() -> str:
    url = C.SITE + PATH
    trail = [("Accueil", "/"), ("Côte d'Azur", "/conciergerie-cote-d-azur"),
             ("Propriétaires", PATH)]
    parts = [
        C.head(TITLE, DESC, PATH,
               [C.ld_service("Conciergerie de location courte durée", "Côte d'Azur", url, DESC,
                             ["Création et tenue de l'annonce", "Tarification", "Accueil des voyageurs",
                              "Ménage et linge", "Maintenance", "Relevé mensuel"]),
                C.ld_faq(FAQ), C.ld_breadcrumb(trail)],
               image=f"{C.SITE}/images/logements/sejour-cuisine-clair.jpg"),
        C.header(ART.NAV),
        C.crumb(trail),
        C.hero(
            "Propriétaires · saison 2027",
            "Votre logement sur la Côte d'Azur, "
            "<span class=\"font-serif-italic\">loué et géré</span> pour l'été 2027.",
            "Appartement ou villa à Nice, Cannes, Antibes, Saint-Tropez et alentour : nous cherchons "
            "des logements à gérer pour la saison 2027. Annonce, voyageurs, ménage, prix : tout est "
            "pris en charge.",
            "logements/sejour-cuisine-clair.jpg",
            "Séjour et cuisine ouverte d'un appartement géré par Label Maison Conciergerie",
            ["Commission de 10 %", "Ni frais d'entrée ni abonnement", "Estimation gratuite"],
            cta1="Recevoir mon estimation", cta2="Nous écrire sur WhatsApp",
        ),
        formulaire_etapes(),
        C.cartes(
            "Ce que comprend la commission de 10 %",
            "Une seule commission, calculée sur le montant de vos réservations, hors forfait ménage. "
            "Pour une maison ou une villa, le prix vous est donné par écrit, avant tout accord.",
            [
                ("L'annonce",
                 "Nous rédigeons l'annonce, choisissons l'ordre des photos et tenons la description "
                 "à jour. Elle est diffusée sur les plateformes où vos voyageurs réservent."),
                ("Les prix",
                 "Le prix de chaque nuit est ajusté selon la saison, le jour de la semaine et la "
                 "demande. Sur la Côte, l'été ne se vend pas comme l'hiver."),
                ("Les voyageurs",
                 "Nous répondons aux demandes avant, pendant et après le séjour. Vous n'avez aucun "
                 "message à traiter."),
                ("Les arrivées et les départs",
                 "Chaque arrivée est préparée, chaque départ est contrôlé. Les consignes d'accès "
                 "sont envoyées au voyageur avant son séjour."),
                ("Le ménage et le linge",
                 "Le logement est nettoyé et le linge changé entre deux séjours. Ce forfait est "
                 "payé par le voyageur."),
                ("Le relevé mensuel",
                 "Chaque mois, vous recevez le détail des réservations et des revenus de votre "
                 "logement."),
            ],
        ),
        C.etapes(
            "Comment ça se passe",
            [
                ("Premier contact",
                 "Vous remplissez le formulaire ou vous nous appelez. Nous parlons de votre "
                 "logement et de vos dates."),
                ("Étude et estimation",
                 "Nous étudions le logement et des biens comparables, puis nous vous remettons une "
                 "estimation."),
                ("Mise en ligne",
                 "Photos, annonce, prix, organisation du ménage : tout est prêt avant la première "
                 "réservation."),
                ("La saison",
                 "Nous gérons les voyageurs, les arrivées, le ménage et les imprévus. Vous recevez "
                 "votre relevé chaque mois."),
            ],
        ),
        C.faq("Questions de propriétaires", FAQ),
        C.zones(
            "Les villes où nous cherchons des logements",
            "De Menton à Saint-Tropez. Votre ville n'est pas dans la liste ? Écrivez-nous quand même.",
            VILLES,
        ),
        C.footer(ART.FOOTER,
                 "Conciergerie Airbnb — "
                 "<span class=\"font-serif-italic\">votre bien, géré comme une maison de confiance</span>.",
                 "Côte d'Azur · Paris · France"),
        C.mobcta("Recevoir mon estimation"),
    ]
    C.write(SLUG, parts)
    print(f"Propriétaires Côte d'Azur : {PATH}")
    return PATH


if __name__ == "__main__":
    main()
