import type { ReactNode } from 'react';
import { Helmet } from 'react-helmet-async';
import { FormulaireProprietaire } from '../components/FormulaireProprietaire';

// Page « Confiez-nous votre logement ». Chaque phrase vient de la fiche de la
// marque ou d'un texte déjà publié. Rien n'est affiché sur la durée du contrat,
// l'assurance, le prix d'une villa ou un délai de réponse tant que ce n'est pas
// tranché. Titre et description : à garder identiques dans scripts/spa-shells.mjs.

const WHATSAPP = 'https://wa.me/33749548355';
const LIEN = 'font-semibold text-[#7C561D] underline underline-offset-4 hover:text-[#2C2418]';

const NOUS = [
  "L'annonce : textes, photos, mise à jour",
  'Les prix, suivis selon la saison et la demande',
  'Les messages des voyageurs, avant, pendant et après le séjour',
  'Les arrivées, les départs, le ménage et le linge',
  'Un relevé chaque mois',
];
const VOUS = [
  'Vos dates : vous bloquez celles que vous voulez',
  'Vos revenus : sur Airbnb, la plateforme vous les verse directement',
  "Le choix final : rien n'est mis en ligne sans votre accord",
];

const PRIX: { titre: string; texte: string }[] = [
  {
    titre: 'Pour un appartement',
    texte:
      "10 % du montant de vos réservations, hors forfait ménage. Pas de frais d'entrée, pas d'abonnement. Le forfait ménage et linge est payé par le voyageur.",
  },
  { titre: 'Pour une maison ou une villa', texte: 'Nous vous donnons le prix par écrit, avant tout accord.' },
  {
    titre: 'Les réparations',
    texte:
      "Leur coût n'est pas compris dans la commission. Demandez-nous comment nous procédons avant une intervention.",
  },
];

const PHOTOS = [
  { src: '/images/resultats/sejour-cuisine.jpg', alt: 'Séjour avec cuisine ouverte du logement' },
  { src: '/images/resultats/chambre-double.jpg', alt: 'Chambre avec lit double du logement' },
];

const ETAPES = [
  'Vous remplissez le formulaire ou vous nous écrivez.',
  'Nous parlons du logement, de vos dates et de la règle de votre commune.',
  'Nous vous remettons une première estimation, fondée sur des logements comparables. Une visite, quand elle est possible, la précise.',
  "Vous décidez. Rien n'est signé avant.",
];

const SITUATIONS = [
  { label: "Une villa sur la Côte d'Azur", href: '/gestion-villa-cote-d-azur' },
  { label: 'Un logement à Cannes', href: '/conciergerie-airbnb-cannes' },
  { label: 'Un appartement à Paris', href: '/conciergerie-airbnb-paris' },
  { label: "Un changement d'usage à vérifier", href: '/changement-usage-meuble-tourisme' },
  { label: "Envie d'un premier calcul", href: '/simulateur-revenus-airbnb' },
];

const FAQ: { q: string; r: ReactNode }[] = [
  {
    q: "Qui encaisse l'argent ?",
    r: 'Les voyageurs paient sur la plateforme. Sur Airbnb, nous sommes co-hôte : la plateforme vous verse vos revenus et nous verse notre commission, sans que vos fonds passent par nous.',
  },
  {
    q: "Puis-je louer toute l'année ?",
    r: (
      <>
        Cela dépend du logement et de la commune. Une résidence principale est limitée à 120 jours par an, ou 90 si la
        commune l'a décidé, comme à Paris. Pour un autre logement, certaines communes demandent un changement d'usage.
        Vous avez déjà l'autorisation ? Dites-le dans votre message.{' '}
        <a
          href="https://www.service-public.gouv.fr/particuliers/actualites/A18880"
          target="_blank"
          rel="noopener noreferrer"
          className={LIEN}
        >
          La règle sur service-public
        </a>
      </>
    ),
  },
  {
    q: 'Promettez-vous un revenu ?',
    r: "Non. L'estimation s'appuie sur des logements comparables, et elle reste une estimation.",
  },
  { q: 'Puis-je utiliser mon logement ?', r: 'Oui. Vous bloquez vos dates.' },
  {
    q: "J'ai déjà une conciergerie. Et après ?",
    r: 'Vérifiez la durée et le préavis de votre contrat, puis dites-nous dans votre message à quelle date votre logement sera libre.',
  },
  {
    q: 'Intervenez-vous partout ?',
    r: "Oui, partout en France. Avant tout accord, nous vous disons qui s'occupera du logement sur place.",
  },
];

function Bloc({ titre, fond = 'white', children }: { titre: string; fond?: 'white' | 'ivoire'; children: ReactNode }) {
  return (
    <section className={`py-[56px] md:py-[88px] ${fond === 'ivoire' ? 'bg-[#FBF9F4]' : 'bg-white'}`}>
      <div className="mx-auto max-w-[1080px] px-6">
        <h2 className="font-serif-title text-[28px] leading-[1.12] text-[#2C2418] md:text-[38px]">{titre}</h2>
        {children}
      </div>
    </section>
  );
}

function Liste({ titre, items }: { titre: string; items: string[] }) {
  return (
    <div>
      <h3 className="text-[17px] font-bold text-[#2C2418]">{titre}</h3>
      <ul className="mt-3 divide-y divide-[#ECE3D0] border-t border-[#ECE3D0]">
        {items.map((t) => (
          <li key={t} className="py-3.5 text-[16px] leading-relaxed text-neutral-700">
            {t}
          </li>
        ))}
      </ul>
    </div>
  );
}

export function Proprietaires() {
  return (
    <div className="bg-white text-neutral-900">
      <Helmet>
        <title>Confier son logement en location courte durée | Label Maison</title>
        <meta
          name="description"
          content="Annonce, voyageurs, ménage, prix : nous gérons votre logement en location courte durée. Appartement : 10 % des réservations, hors forfait ménage."
        />
      </Helmet>

      {/* Titre et formulaire, dès le premier écran */}
      <section className="bg-[#FBF9F4]">
        <div className="mx-auto grid max-w-[1080px] grid-cols-1 gap-x-16 gap-y-7 px-6 pb-[56px] pt-[104px] md:grid-cols-[1fr_1.05fr] md:grid-rows-[auto_1fr] md:pb-[88px] md:pt-[152px]">
          <div className="md:self-end">
            <h1 className="font-serif-title text-[34px] leading-[1.06] text-[#2C2418] md:text-[52px]">
              Confiez-nous votre logement
            </h1>
            <p className="mt-4 text-[16px] leading-relaxed text-neutral-700 md:text-[18px]">
              Nous nous occupons de la location courte durée, de l'annonce au relevé mensuel. Vous gardez vos dates.
            </p>
          </div>

          <div
            id="estimation"
            className="scroll-mt-28 rounded-[20px] border border-[#ECE3D0] bg-white p-5 shadow-[0_18px_50px_-24px_rgba(64,49,24,0.28)] md:col-start-2 md:row-span-2 md:row-start-1 md:self-center md:p-8"
          >
            <FormulaireProprietaire />
            <p className="mt-5 border-t border-[#ECE3D0] pt-4 text-[15px] text-neutral-700">
              Vous préférez en parler ?{' '}
              <a href={WHATSAPP} target="_blank" rel="noopener noreferrer" className={LIEN}>
                Écrire sur WhatsApp
              </a>
            </p>
          </div>

          <ul className="space-y-2.5 text-[16px] leading-relaxed text-[#2C2418] md:self-start">
            <li>
              <strong className="font-semibold">Appartement :</strong> 10 % du montant de vos réservations, hors forfait
              ménage
            </li>
            <li>
              <strong className="font-semibold">Maison ou villa :</strong> un prix écrit, avant tout accord
            </li>
            <li>
              <strong className="font-semibold">Estimation gratuite,</strong> qui ne vous engage à rien
            </li>
          </ul>
        </div>
      </section>

      <Bloc titre="Ce que nous faisons, ce que vous gardez">
        <div className="mt-8 grid grid-cols-1 gap-10 md:grid-cols-2 md:gap-16">
          <Liste titre="Nous" items={NOUS} />
          <Liste titre="Vous" items={VOUS} />
        </div>
      </Bloc>

      <Bloc titre="Combien ça coûte" fond="ivoire">
        <dl className="mt-8 divide-y divide-[#E2D7BD] border-y border-[#E2D7BD]">
          {PRIX.map((p) => (
            <div key={p.titre} className="grid grid-cols-1 gap-1.5 py-5 md:grid-cols-[260px_1fr] md:gap-8">
              <dt className="text-[17px] font-bold text-[#2C2418]">{p.titre}</dt>
              <dd className="text-[16px] leading-relaxed text-neutral-700">{p.texte}</dd>
            </div>
          ))}
        </dl>
        <p className="mt-6 text-[16px]">
          <a href="/combien-coute-une-conciergerie-airbnb" className={LIEN}>
            Comprendre le prix d'une conciergerie
          </a>
        </p>
      </Bloc>

      <Bloc titre="Qui s'en occupe">
        <div className="mt-8 flex flex-col gap-6 sm:flex-row sm:items-center sm:gap-10">
          <img
            src="/images/real/portrait-abdel.jpg"
            alt="Abdel, fondateur de Label Maison Conciergerie"
            loading="lazy"
            className="aspect-[4/5] w-[160px] shrink-0 rounded-[16px] object-cover object-top md:w-[200px]"
          />
          <p className="max-w-xl text-[17px] leading-relaxed text-neutral-700">
            <strong className="font-semibold text-[#2C2418]">Abdel</strong>, fondateur de Label Maison, pilote la gestion
            des logements et la relation avec les propriétaires.{' '}
            <strong className="font-semibold text-[#2C2418]">Kamel</strong> développe l'activité et les partenariats.
          </p>
        </div>
      </Bloc>

      <Bloc titre="Un exemple réel" fond="ivoire">
        <div className="mt-8 grid grid-cols-1 items-center gap-10 md:grid-cols-2 md:gap-16">
          <div>
            <p className="text-[16px] text-neutral-700">Un appartement que nous gérons. Ses revenus Airbnb :</p>
            <dl className="mt-4 font-serif-title text-[22px] text-[#2C2418] md:text-[26px]">
              <div className="flex items-baseline justify-between gap-6 border-b border-[#E2D7BD] py-3">
                <dt>Novembre 2025</dt>
                <dd className="tabular-nums">1 243 €</dd>
              </div>
              <div className="flex items-baseline justify-between gap-6 border-b border-[#E2D7BD] py-3">
                <dt>Novembre 2026</dt>
                <dd className="tabular-nums">2 452 €</dd>
              </div>
            </dl>
            <p className="mt-4 text-[15px] leading-relaxed text-neutral-700">
              C'est un seul logement, sur un seul mois. Ce n'est pas une promesse pour le vôtre.
            </p>
          </div>
          <div className="grid grid-cols-2 gap-3">
            {PHOTOS.map((p) => (
              <img
                key={p.src}
                src={p.src}
                alt={p.alt}
                loading="lazy"
                className="aspect-[3/4] w-full rounded-[14px] object-cover"
              />
            ))}
          </div>
        </div>
      </Bloc>

      <Bloc titre="Comment ça commence">
        <ol className="mt-8 divide-y divide-[#ECE3D0] border-y border-[#ECE3D0]">
          {ETAPES.map((t, i) => (
            <li key={t} className="flex gap-6 py-5 text-[16px] leading-relaxed text-neutral-700 md:text-[17px]">
              <span aria-hidden className="w-5 shrink-0 font-serif-title text-[22px] leading-[1.2] text-[#A97C30]">
                {i + 1}
              </span>
              {t}
            </li>
          ))}
        </ol>
      </Bloc>

      <Bloc titre="Votre situation" fond="ivoire">
        <ul className="mt-8 divide-y divide-[#E2D7BD] border-y border-[#E2D7BD]">
          {SITUATIONS.map((s) => (
            <li key={s.href}>
              <a
                href={s.href}
                className="flex min-h-[56px] items-center justify-between gap-4 py-3 text-[17px] font-semibold text-[#2C2418] hover:text-[#7C561D]"
              >
                {s.label}
                <span aria-hidden className="text-[#A97C30]">
                  →
                </span>
              </a>
            </li>
          ))}
        </ul>
      </Bloc>

      <Bloc titre="Questions fréquentes">
        <div className="mt-8 divide-y divide-[#ECE3D0] border-y border-[#ECE3D0]">
          {FAQ.map((f) => (
            <details key={f.q} className="group">
              <summary className="flex min-h-[56px] cursor-pointer list-none items-center justify-between gap-4 py-3 text-[17px] font-semibold text-[#2C2418] [&::-webkit-details-marker]:hidden">
                {f.q}
                <span aria-hidden className="text-[22px] leading-none text-[#A97C30] transition-transform group-open:rotate-45">
                  +
                </span>
              </summary>
              <p className="max-w-2xl pb-5 text-[16px] leading-relaxed text-neutral-700">{f.r}</p>
            </details>
          ))}
        </div>
        <a
          href="#estimation"
          className="mt-12 inline-flex min-h-[48px] items-center justify-center rounded-full bg-[#8A6424] px-7 py-3 text-[15px] font-bold text-white transition-colors hover:bg-[#7C561D]"
        >
          Recevoir mon estimation
        </a>
      </Bloc>
    </div>
  );
}
