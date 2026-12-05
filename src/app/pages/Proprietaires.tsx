import { motion } from 'motion/react';
import { Helmet } from 'react-helmet-async';
import {
  Home as HomeIcon,
  TrendingUp,
  Shield,
  Clock,
} from 'lucide-react';
import {
  PageHero,
  SectionHeader,
  FeatureCard,
  FinalCta,
  MediaCarousel,
  Section,
} from '../components/sections/PageBlocks';

const benefits = [
  {
    icon: <HomeIcon size={22} />,
    title: 'Gestion complète',
    description: "De l'entretien à la location, nous nous occupons absolument de tout.",
  },
  {
    icon: <TrendingUp size={22} />,
    title: 'Rentabilité optimale',
    description: 'Maximisez le rendement de votre patrimoine immobilier grâce à un pricing dynamique.',
  },
  {
    icon: <Shield size={22} />,
    title: 'Sécurité garantie',
    description: "Protection et surveillance de vos biens 24/7, contrôle d'identité voyageurs systématique.",
  },
  {
    icon: <Clock size={22} />,
    title: 'Sérénité totale',
    description: 'Profitez de votre bien sans aucune contrainte de gestion. Reporting mensuel inclus.',
  },
];

export function Proprietaires() {
  return (
    <div className="bg-white text-neutral-900">
      <Helmet>
        <title>Gestion de biens immobiliers clé en main · Label Maison Conciergerie</title>
        <meta
          name="description"
          content="Confiez la gestion de votre patrimoine immobilier à une conciergerie privée haut de gamme à Paris. Annonce, voyageurs, ménage, revenus : tout est géré pour vous."
        />
      </Helmet>

      <PageHero
        badge="Notre cœur de métier"
        titleStart="Gestion clé en main de biens immobiliers"
        titleAccent="d'exception"
        subtitle="Confiez la gestion de votre patrimoine immobilier à une conciergerie privée haut de gamme et profitez d'un service sur mesure, discret et performant."
        imageUrl="/images/logements/sejour-escalier-verriere.jpg"
        imageAlt="Séjour d'un logement géré par Label Maison"
        ctas={[
          {
            label: 'Audit gratuit propriétaires',
            href: 'https://audit.labelmaisoncg.fr/a5ea1983',
            primary: true,
            external: true,
          },
          { label: 'Nous contacter', href: '/#contact' },
        ]}
      />

      {/* Benefits */}
      <Section bg="white">
        <SectionHeader
          eyebrow="Nos engagements"
          titleStart="Un service de gestion immobilière"
          titleAccent="clé en main"
          subtitle="Notre gestion locative premium vous garantit une optimisation des revenus maximale tout en vous assurant une sérénité totale, à chaque étape."
        />
        <div className="mt-12 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-5">
          {benefits.map((b) => (
            <FeatureCard key={b.title} {...b} />
          ))}
        </div>
      </Section>

      {/* Résultats — le même mois, à un an d'écart */}
      <Section bg="zinc">
        <SectionHeader
          eyebrow="Performance mesurée"
          titleStart="Des résultats"
          titleAccent="concrets"
          titleEnd="en gestion immobilière"
          subtitle="Les revenus Airbnb du même mois, à un an d'écart."
        />

        <div className="mt-12 grid grid-cols-1 md:grid-cols-2 gap-10 md:gap-16 items-center">
          <dl className="text-[22px] md:text-[28px] text-[#2C2418]" style={{ fontFamily: "'Playfair Display', Georgia, serif" }}>
            <div className="flex items-baseline justify-between gap-6 py-2.5">
              <dt>Novembre 2025</dt>
              <dd className="font-semibold tabular-nums">1 243 €</dd>
            </div>
            <div className="flex items-baseline justify-between gap-6 border-b border-[#2C2418]/20 pb-4 pt-2.5">
              <dt>Novembre 2026</dt>
              <dd className="font-semibold tabular-nums text-[#A97C30]">2 452 €</dd>
            </div>
          </dl>
          <motion.div
            initial={{ opacity: 0, y: 16 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="md:text-center"
          >
            <p className="font-serif-italic text-[88px] md:text-[128px] leading-[0.95] text-[#A97C30]">+97 %</p>
            <p className="mt-2 font-serif-italic text-[18px] md:text-[20px] text-[#2C2418]/75">de revenus, sur le même mois</p>
          </motion.div>
        </div>
      </Section>

      <MediaCarousel
        eyebrow="Biens gérés en images"
        titleStart="Des biens"
        titleAccent="sélectionnés et préparés"
        subtitle="Chaque logement est inspecté et préparé par nos soins avant chaque voyageur. Faites glisser pour explorer."
        items={[
          { type: 'video', src: '/videos/proof-logement.mp4', poster: '/images/real/proof-logement-poster.jpg', label: "Visite d'un bien" },
          { type: 'video', src: '/videos/logement-salon.mp4', poster: '/images/real/logement-salon-poster.jpg', label: 'Salon' },
          { type: 'video', src: '/videos/logement-chambre2.mp4', poster: '/images/real/logement-chambre2-poster.jpg', label: 'Chambre' },
          { type: 'video', src: '/videos/logement-sdb.mp4', poster: '/images/real/logement-sdb-poster.jpg', label: 'Salle de bain' },
          { type: 'video', src: '/videos/logement-riad.mp4', poster: '/images/real/logement-riad-poster.jpg', label: 'Riad' },
          { type: 'image', src: '/images/logements/sejour-cuisine-clair.jpg', label: 'Séjour' },
          { type: 'image', src: '/images/logements/chambre-lumineuse.jpg', label: 'Chambre' },
          { type: 'image', src: '/images/logements/cuisine-equipee.jpg', label: 'Cuisine' },
        ]}
        cta={{ label: 'Audit gratuit propriétaires', href: 'https://audit.labelmaisoncg.fr/a5ea1983', external: true }}
      />

      <FinalCta
        titleStart="Confiez-nous la gestion de votre"
        titleAccent="patrimoine immobilier"
        subtitle="Profitez d'une gestion immobilière premium qui allie tranquillité, performance et accompagnement sur le long terme."
        ctaLabel="Audit gratuit propriétaires"
        ctaHref="https://audit.labelmaisoncg.fr/a5ea1983"
        external
      />
    </div>
  );
}
