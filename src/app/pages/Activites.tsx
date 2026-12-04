import { Helmet } from 'react-helmet-async';
import { Compass } from 'lucide-react';
import {
  PageHero,
  SectionHeader,
  ColonnesSobres,
  FinalCta,
  Section,
} from '../components/sections/PageBlocks';

const destinations = [
  {
    title: 'Dubaï',
    description: 'Yacht privé au coucher du soleil, jet ski devant le Burj Al Arab, safari désert, hélicoptère sur la Palm. L\'exception à chaque instant.',
    label: 'Émirats',
  },
  {
    title: 'Marrakech',
    description: 'Hammam royal et spa traditionnel, quad et désert d\'Agafay, dîner en riad privatisé, escapades dans l\'Atlas.',
    label: 'Maroc',
  },
  {
    title: 'Ibiza',
    description: 'Sorties en mer, beach clubs privatisés, villas avec vue, soirées d\'exception. L\'île de tous les possibles.',
    label: 'Baléares',
  },
  {
    title: 'Rome',
    description: 'Visites privées hors foule, tables mythiques, chauffeur et guide dédiés. La dolce vita, orchestrée.',
    label: 'Italie',
  },
  {
    title: 'Paris',
    description: 'Croisière privée sur la Seine, rooftops avec vue Tour Eiffel, musées privés, accès aux restaurants emblématiques.',
    label: 'Capitale',
  },
];

const experiences = [
  {
    title: 'Aventure & adrénaline',
    description: 'Jet ski, parachute, héliski, courses sur circuit. Pour les amateurs de sensations fortes.',
  },
  {
    title: 'Luxe & détente',
    description: 'Spa, hammam, yacht privé, dîner étoilé. Le pur plaisir du temps suspendu.',
  },
  {
    title: 'Culture & découverte',
    description: 'Musées privés, châteaux, monuments avec guide expert. La culture sans la foule.',
  },
  {
    title: 'Sur mesure',
    description: "Un anniversaire, une demande en mariage, un événement intime. Dites-nous, nous l'organisons.",
  },
];

const steps = [
  { title: 'Choisissez votre destination', description: 'Et précisez vos envies, votre budget, vos dates.' },
  { title: 'Contactez-nous', description: 'Par message, formulaire ou téléphone. Nous répondons en quelques heures.' },
  { title: 'Recevez des propositions', description: 'Sur mesure, négociées, avec photos et programme détaillé.' },
  { title: 'Profitez sans souci', description: "Nous orchestrons, vous vivez l'instant. Notre équipe veille en coulisses." },
];

export function Activites() {
  return (
    <div className="bg-white text-neutral-900">
      <Helmet>
        <title>Activités exclusives VIP · Paris, Dubaï, Marrakech · Label Maison</title>
        <meta
          name="description"
          content="Yacht privé Dubaï, croisière Seine, hammam royal Marrakech, shooting Tour Eiffel : expériences exclusives orchestrées sur mesure."
        />
      </Helmet>

      <PageHero
        badge="Expériences VIP"
        badgeIcon={<Compass size={14} />}
        titleStart="Vivre ce que peu"
        titleAccent="peuvent s'offrir"
        subtitle="L'exception n'attend pas. Yacht privé, hammam royal, dîner étoilé, shooting privatif : nous orchestrons les expériences que vous n'oublierez pas."
        ctas={[{ label: 'Planifier une expérience', href: '/#contact', primary: true }]}
      />


      <Section bg="white">
        <SectionHeader
          eyebrow="Nos destinations"
          titleStart="Cinq destinations,"
          titleAccent="mille expériences"
        />
        <ColonnesSobres items={destinations} />
      </Section>

      <Section bg="zinc">
        <SectionHeader
          eyebrow="Vos envies"
          titleStart="Quatre univers, votre"
          titleAccent="signature"
        />
        <ColonnesSobres items={experiences} cols={4} />
      </Section>

      <Section bg="white">
        <SectionHeader
          eyebrow="Comment ça marche"
          titleStart="Quatre étapes,"
          titleAccent="zéro friction"
        />
        <ColonnesSobres items={steps} cols={4} numerotees />
      </Section>


      <FinalCta
        titleStart="Planifiez votre"
        titleAccent="expérience"
        subtitle="Décrivez-nous votre rêve : destination, ambiance, personnes, dates. Nous orchestrons l'expérience qui correspondra."
        ctaLabel="Nous contacter"
        ctaHref="/#contact"
      />
    </div>
  );
}
