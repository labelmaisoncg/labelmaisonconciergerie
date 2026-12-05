import { Helmet } from 'react-helmet-async';
import { ShoppingBag } from 'lucide-react';
import {
  PageHero,
  SectionHeader,
  ColonnesSobres,
  FinalCta,
  Section,
} from '../components/sections/PageBlocks';

const categories = [
  {
    title: 'Haute horlogerie',
    description: 'Rolex, Patek Philippe, Audemars Piguet, Richard Mille. Pièces rares, éditions limitées, sourcing international.',
    label: 'Montres',
  },
  {
    title: 'Mode & maroquinerie',
    description: 'Hermès, Chanel, Louis Vuitton. Birkin sur liste d\'attente, créations exclusives, sur mesure haute couture.',
    label: 'Mode',
  },
  {
    title: 'Joaillerie',
    description: 'Cartier, Van Cleef & Arpels, Bulgari. Diamants certifiés GIA, pièces d\'exception, créations sur mesure.',
    label: 'Bijoux',
  },
  {
    title: 'Sur mesure',
    description: 'Tout ce qui fait l\'objet de votre désir, nous le trouvons. Dites-nous, nous sourçons.',
    label: 'À la demande',
  },
];

const expertise = [
  {
    title: 'Sourcing pièces rares',
    description: "Recherche internationale, accès aux waiting lists, éditions limitées et pièces collector.",
  },
  {
    title: 'Négociation discrète',
    description: 'Acquisition au juste prix, sans révéler votre identité. Anonymat préservé tout au long.',
  },
  {
    title: 'Authentification',
    description: 'Expertise par horlogers, joailliers et maisons certifiées avant toute transaction.',
  },
  {
    title: 'Livraison sécurisée',
    description: 'Transport assuré jusqu\'à votre domicile, n\'importe où dans le monde.',
  },
  {
    title: 'Service après-vente',
    description: 'Entretien, polissage, révisions périodiques avec les ateliers officiels des maisons.',
  },
  {
    title: 'Conseil investissement',
    description: 'Pièces à fort potentiel de plus-value, marché secondaire, valorisation patrimoniale.',
  },
];

export function Shopping() {
  return (
    <div className="bg-white text-neutral-900">
      <Helmet>
        <title>Personal Shopping · Horlogerie, mode, joaillerie · Label Maison</title>
        <meta
          name="description"
          content="Sourcing de pièces rares : Rolex, Hermès Birkin, Patek Philippe, Cartier. Authentification, négociation discrète, livraison sécurisée mondiale."
        />
      </Helmet>

      <PageHero
        badge="Acquisitions discrètes"
        badgeIcon={<ShoppingBag size={14} />}
        titleStart="L'exclusivité"
        titleAccent="sur demande"
        subtitle="Ce que vous désirez, nous le trouvons. Pièces rares, éditions limitées, sur-mesure : notre réseau international source les acquisitions les plus exigeantes."
        ctas={[{ label: 'Demande personnalisée', href: '/#contact', primary: true }]}
      />



      <Section bg="white">
        <SectionHeader
          eyebrow="Nos spécialités"
          titleStart="Quatre univers,"
          titleAccent="un même savoir-faire"
        />
        <ColonnesSobres items={categories} cols={4} />
      </Section>

      <Section bg="zinc">
        <SectionHeader
          eyebrow="Notre expertise"
          titleStart="Six étapes pour"
          titleAccent="une acquisition parfaite"
          subtitle="De la recherche à la livraison, chaque étape est gérée par nos experts pour vous garantir authenticité, prix juste et discrétion."
        />
        <ColonnesSobres items={expertise} />
      </Section>


      <FinalCta
        titleStart="Confiez-nous"
        titleAccent="vos recherches"
        subtitle="Décrivez la pièce de vos rêves : marque, modèle, référence si connue. Nous activons notre réseau et revenons vers vous sous 48h. Discrétion garantie."
        ctaLabel="Demande personnalisée"
        ctaHref="/#contact"
      />
    </div>
  );
}
