import { Helmet } from 'react-helmet-async';
import { Car } from 'lucide-react';
import {
  PageHero,
  SectionHeader,
  ColonnesSobres,
  FinalCta,
  Section,
} from '../components/sections/PageBlocks';

const vehicles = [
  {
    title: 'Mercedes Classe G',
    description: "L'icône tout-terrain de luxe. Présence, confort et sécurité pour vos déplacements en ville comme en escapade.",
    label: 'Iconique',
  },
  {
    title: 'Lamborghini Urus',
    description: 'Le super-SUV. Sensations et prestige pour ceux qui veulent marquer chaque arrivée.',
    label: 'Sport',
  },
  {
    title: 'McLaren',
    description: "L'exception à l'état pur. Une supercar pour les occasions qui ne se répètent pas.",
    label: 'Supercar',
  },
  {
    title: 'Ferrari',
    description: 'Le mythe italien. Louez la légende, avec chauffeur ou pour vous-même.',
    label: 'Exclusif',
  },
  {
    title: 'Berline & intérieur VIP',
    description: "L'élégance discrète pour vos trajets professionnels et transferts, dans un habitacle soigné.",
    label: 'Élégance',
  },
  {
    title: 'Van premium',
    description: 'Pour vos déplacements en groupe ou avec bagages. Espace, confort et discrétion.',
    label: 'Groupe',
  },
];

const services = [
  {
    title: 'Transferts aéroport VIP',
    description: 'Accueil personnalisé, prise en charge des bagages, fast track aéroport selon les compagnies.',
  },
  {
    title: 'Mise à disposition',
    description: 'Chauffeur dédié à la journée ou à la demi-journée pour vos rendez-vous et obligations.',
  },
  {
    title: 'Événementiel',
    description: 'Mariages, soirées, conférences. Une flotte coordonnée pour vos invités VIP.',
  },
  {
    title: 'Location longue durée',
    description: 'Véhicule + chauffeur pour vos séjours à Paris, sur la Côte d\'Azur ou à l\'international.',
  },
  {
    title: 'Circuits privés',
    description: 'Découverte de Paris, châteaux de la Loire, Provence. Itinéraires sur mesure avec guide.',
  },
  {
    title: 'Convoyage',
    description: 'Transfert de véhicules entre vos résidences, domiciles, garages. Discrétion garantie.',
  },
];

export function Transport() {
  return (
    <div className="bg-white text-neutral-900">
      <Helmet>
        <title>Transport privé · Berlines, SUV, véhicules blindés · Label Maison</title>
        <meta
          name="description"
          content="Chauffeur privé à Paris et international : berlines de luxe, SUV premium, véhicules blindés. Disponibilité 24/7."
        />
      </Helmet>

      <PageHero
        badge="Mobilité haut de gamme"
        badgeIcon={<Car size={14} />}
        titleStart="Chaque déplacement devient"
        titleAccent="un privilège"
        subtitle="Arrivez avec élégance. Une flotte premium, des chauffeurs formés et une coordination parfaite pour tous vos trajets, à Paris comme à l'international."
        ctas={[{ label: 'Réserver un chauffeur', href: '/#contact', primary: true }]}
      />


      <Section bg="white">
        <SectionHeader
          eyebrow="Notre flotte"
          titleStart="Le véhicule adapté à"
          titleAccent="chaque mission"
        />
        <ColonnesSobres items={vehicles} />
      </Section>

      <Section bg="zinc">
        <SectionHeader
          eyebrow="Nos prestations"
          titleStart="Six services pour"
          titleAccent="chaque besoin"
          subtitle="Réservation 24/7, chauffeur dédié, véhicules entretenus selon les standards premium."
        />
        <ColonnesSobres items={services} />
      </Section>



      <FinalCta
        titleStart="Réservez votre"
        titleAccent="chauffeur"
        subtitle="Précisez votre besoin : trajet ponctuel, mise à disposition, transfert aéroport ou événement. Nous coordonnons toute la prestation."
        ctaLabel="Nous contacter"
        ctaHref="/#contact"
      />
    </div>
  );
}
