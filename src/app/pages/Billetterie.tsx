import { Helmet } from 'react-helmet-async';
import { Plane } from 'lucide-react';
import {
  PageHero,
  SectionHeader,
  ColonnesSobres,
  FinalCta,
  Section,
} from '../components/sections/PageBlocks';

const benefits = [
  {
    title: 'Vols privés',
    description: 'Jets privés et hélicoptères pour vos déplacements en toute discrétion.',
  },
  {
    title: 'Première classe',
    description: 'Les meilleures cabines du monde : Emirates, Qatar Airways, Singapore Airlines.',
  },
  {
    title: 'Priorité totale',
    description: 'Fast track aéroport, salons VIP, transferts limousine inclus à chaque voyage.',
  },
  {
    title: 'Disponibilité 24/7',
    description: 'Réservation instantanée, même à la dernière minute. Notre équipe est joignable en permanence.',
  },
];

const cabins = [
  {
    title: 'Business Class',
    description: "Sièges lie-flat, lounges privés, transferts inclus. Le confort premium pour vos voyages d'affaires.",
    label: 'Emirates · Qatar',
  },
  {
    title: 'Première Classe',
    description: "Suites privées, douche en vol, champagne Krug. L'expérience aérienne ultime.",
    label: 'Qatar Airways',
  },
  {
    title: 'Jet Privé',
    description: "Vol sur mesure, départ quand vous voulez, depuis l'aéroport de votre choix. Discrétion totale.",
    label: 'Sur mesure',
  },
];

export function Billetterie() {
  return (
    <div className="bg-white text-neutral-900">
      <Helmet>
        <title>Billetterie d'avion · Vols privés et première classe · Label Maison</title>
        <meta
          name="description"
          content="Réservation de vols premium : jets privés, première classe Emirates, Qatar Airways. Notre équipe orchestre vos voyages 24/7 avec discrétion."
        />
      </Helmet>

      <PageHero
        badge="Voyage premium"
        badgeIcon={<Plane size={14} />}
        titleStart="Voyager n'est plus"
        titleAccent="une contrainte"
        subtitle="Du sol au ciel, tout est orchestré. Jets privés, première classe et business sur les meilleures compagnies du monde. Réservation en quelques heures."
        ctas={[{ label: 'Réserver mon vol', href: '/#contact', primary: true }]}
      />


      <Section bg="white">
        <SectionHeader
          eyebrow="Notre expertise"
          titleStart="Tout est"
          titleAccent="orchestré"
          titleEnd="pour votre confort"
          subtitle="De la sélection de la compagnie au transfert depuis l'aéroport, chaque détail est anticipé."
        />
        <ColonnesSobres items={benefits} cols={4} />
      </Section>

      <Section bg="zinc">
        <SectionHeader
          eyebrow="Nos cabines"
          titleStart="Trois façons de"
          titleAccent="prendre les airs"
        />
        <ColonnesSobres items={cabins} />
      </Section>


      <FinalCta
        titleStart="Réservez votre"
        titleAccent="prochain voyage"
        subtitle="Notre équipe vous propose les meilleures options selon votre destination, vos dates et votre budget. Réponse sous 2 heures."
        ctaLabel="Nous contacter"
        ctaHref="/#contact"
      />
    </div>
  );
}
