import { Helmet } from 'react-helmet-async';
import { Bed } from 'lucide-react';
import {
  PageHero,
  SectionHeader,
  ColonnesSobres,
  FinalCta,
  Section,
} from '../components/sections/PageBlocks';

const benefits = [
  {
    title: 'Confort garanti',
    description: 'Literie haut de gamme, équipements modernes, propreté irréprochable à chaque arrivée.',
  },
  {
    title: 'Service premium',
    description: 'Accueil personnalisé ou autonome, assistance 7j/7, conciergerie sur place ou à distance.',
  },
  {
    title: 'Expérience complète',
    description: "Transfert privé, activités, billetterie d'avion : tout coordonné par notre équipe.",
  },
  {
    title: 'Sécurité & tranquillité',
    description: "Contrôle d'identité, assurance, assistance pendant tout votre séjour.",
  },
];

const residences = [
  {
    title: 'Studios & Appartements',
    description: 'Espaces raffinés pour vos séjours urbains, idéalement placés à Paris.',
    label: 'Citadin',
  },
  {
    title: 'Suites & Love Rooms',
    description: 'Jacuzzi, ambiance romantique, service discret. Pour des moments d\'exception.',
    label: 'Romantique',
  },
  {
    title: 'Villas & Penthouses',
    description: 'Piscine, terrasse, services personnalisés. Le grand luxe à votre image.',
    label: 'Prestige',
  },
];

export function Logement() {
  return (
    <div className="bg-white text-neutral-900">
      <Helmet>
        <title>Logements d'exception · Suites, villas et penthouses · Label Maison</title>
        <meta
          name="description"
          content="Studios élégants, suites avec jacuzzi, villas et penthouses : des lieux à la hauteur de votre style de vie. Service conciergerie inclus."
        />
      </Helmet>

      <PageHero
        badge="Résidences premium"
        badgeIcon={<Bed size={14} />}
        titleStart="Plus qu'un logement,"
        titleAccent="une signature"
        subtitle="Des lieux à la hauteur de votre style de vie. De l'appartement parisien au penthouse avec piscine, chaque résidence est sélectionnée et inspectée par nos soins."
        ctas={[{ label: 'Réserver un séjour', href: '/#contact', primary: true }]}
      />


      <Section bg="white">
        <SectionHeader
          eyebrow="Pourquoi nous"
          titleStart="L'excellence dans"
          titleAccent="chaque détail"
          subtitle="Chaque résidence est inspectée, équipée et entretenue selon nos standards premium pour garantir un séjour sans accroc."
        />
        <ColonnesSobres items={benefits} cols={4} />
      </Section>

      <Section bg="zinc">
        <SectionHeader
          eyebrow="Nos résidences"
          titleStart="Trois univers,"
          titleAccent="une même exigence"
        />
        <ColonnesSobres items={residences} />
      </Section>



      <FinalCta
        titleStart="Réservez votre"
        titleAccent="séjour signature"
        subtitle="Décrivez-nous votre projet : lieu, dates, ambiance recherchée. Nous vous proposons les résidences qui correspondent à vos envies."
        ctaLabel="Nous contacter"
        ctaHref="/#contact"
      />
    </div>
  );
}
