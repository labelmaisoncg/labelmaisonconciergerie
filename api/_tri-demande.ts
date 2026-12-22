// =============================================================================
// Tri des demandes de propriétaires : à la réception d'un formulaire, l'e-mail
// envoyé à l'équipe dit d'un coup d'œil si le bien vaut un rappel rapide.
//
// Le formulaire ne change pas : on lit ce que la personne a écrit (ville, type
// de bien, chambres, message libre). Ce n'est pas une estimation de revenus,
// seulement un tri : « Prioritaire », « À étudier » ou « Peu rentable a priori ».
// Dans le doute, « À étudier » : le tri ne doit jamais faire rater un bon bien.
// Les seuils ci-dessous sont des réglages : les modifier ici suffit.
//
// Un fichier préfixé par « _ » n'est pas exposé comme route par Vercel.
// =============================================================================

export type NiveauTri = 'prioritaire' | 'a_etudier' | 'peu_rentable';

export interface TriDemande {
  niveau: NiveauTri;
  /** Libellé affiché dans l'e-mail et dans son objet. */
  libelle: string;
  /** Ce qui a pesé dans le tri, en clair. */
  raisons: string[];
  /** Ce que la demande ne dit pas et qu'il faut demander. */
  manque: string[];
}

export interface DonneesTri {
  ville?: unknown;
  typeBien?: unknown;
  chambres?: unknown;
  adresse?: unknown;
  message?: unknown;
  type?: unknown;
  /** Champ des pages de services (villa à louer, chauffeur…) : ce n'est pas un propriétaire. */
  service?: unknown;
}

/** Seuils du tri (réglages). */
export const SEUILS = {
  /** À partir de ce nombre de chambres, un bien est un « grand bien ». */
  chambresGrandBien: 3,
  /** À partir de cette surface (m²), un bien est un « grand bien ». */
  surfaceGrandBien: 90,
  /** En dessous de cette surface (m²), un bien est un « petit bien ». */
  surfacePetitBien: 30,
};

export const LIBELLE_TRI: Record<NiveauTri, string> = {
  prioritaire: 'Prioritaire',
  a_etudier: 'À étudier',
  peu_rentable: 'Peu rentable a priori',
};

/** Texte comparable : minuscules, sans accents, apostrophes et tirets unifiés. */
const normaliser = (v: unknown): string =>
  (typeof v === 'string' || typeof v === 'number' ? String(v) : '')
    .slice(0, 5000)
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[’‘`]/g, "'")
    .replace(/²/g, '2')
    .replace(/[\u00a0\u202f]/g, ' ')
    .replace(/label\s*maison/g, '');

// Zones où Label Maison cherche des biens. Villes écrites sans accent ni tiret.
const ZONES: { nom: string; departements: string[]; villes: string[] }[] = [
  {
    nom: 'Sud (Côte d’Azur, Var, Provence)',
    departements: ['06', '83', '13'],
    villes: [
      'cannes', 'nice', 'antibes', 'juan les pins', 'mougins', 'mouans sartoux', 'valbonne', 'biot', 'grasse', 'menton',
      'roquebrune', 'cap martin', 'cap ferrat', "cap d'ail", 'beausoleil', 'villefranche sur mer', 'beaulieu sur mer', 'eze',
      'mandelieu', 'theoule', 'le cannet', 'vallauris', 'golfe juan', 'villeneuve loubet', 'cagnes sur mer', 'saint paul de vence',
      'st paul de vence', 'vence', 'saint laurent du var', 'saint tropez', 'st tropez', 'ramatuelle', 'gassin', 'grimaud',
      'cogolin', 'la croix valmer', 'cavalaire', 'sainte maxime', 'ste maxime', 'les issambres', 'frejus', 'saint raphael',
      'st raphael', 'hyeres', 'porquerolles', 'le lavandou', 'bormes', 'bandol', 'sanary', 'toulon', 'draguignan', 'marseille',
      'cassis', 'la ciotat', 'aix en provence', 'saint remy de provence', "cote d'azur", 'riviera', 'alpes maritimes', 'dans le var',
    ],
  },
  {
    nom: 'Paris et Île-de-France',
    departements: ['75', '77', '78', '91', '92', '93', '94', '95'],
    villes: [
      'paris', 'ile de france', 'neuilly', 'boulogne billancourt', 'boulogne', 'levallois', 'versailles', 'vincennes', 'saint cloud',
      'issy les moulineaux', 'courbevoie', 'puteaux', 'la defense', 'saint denis', 'montreuil', 'evry', 'massy', 'marne la vallee',
      'disneyland', 'saint germain en laye',
    ],
  },
  { nom: 'Dubaï', departements: [], villes: ['dubai'] },
  { nom: 'Marrakech', departements: [], villes: ['marrakech'] },
];

const HORS_ZONE = 'hors';

/**
 * Zone citée dans un texte ; HORS_ZONE si un code postal d'ailleurs y figure.
 * Le code postal passe avant les noms : « avenue de Paris, 53000 Laval » est à Laval.
 */
function zoneDe(texte: string): string | undefined {
  const codes = [...texte.matchAll(/\b(\d{2})\d{3}\b(?!\s*(?:€|euros?|m2))/g)].map((m) => m[1]);
  for (const z of ZONES) if (codes.some((c) => z.departements.includes(c))) return z.nom;
  if (codes.length) return HORS_ZONE;
  const t = ` ${texte.replace(/[-,.;:()/\n]/g, ' ').replace(/\s+/g, ' ')} `
    .replace(/ (j'habite|je vis|j'habite a|nous habitons|je suis) (a |sur |au |en )?\S+/g, ' ')
    .replace(/ (rue|avenue|av|boulevard|bd|place|route|porte|quai) (de |du |d'|des )?\S+/g, ' ')
    .replace(/ boulogne sur mer| neuilly (plaisance|sur marne)/g, ' ');
  return ZONES.find((z) => z.villes.some((v) => new RegExp(`[^a-z]${v}[^a-z]`).test(t)))?.nom;
}

const NOMBRES: Record<string, number> = { un: 1, une: 1, deux: 2, trois: 3, quatre: 4, cinq: 5, six: 6, sept: 7, huit: 8, neuf: 9, dix: 10 };
const N = '(\\d{1,2}|un|une|deux|trois|quatre|cinq|six|sept|huit|neuf|dix)';
const nombre = (s: string): number => NOMBRES[s] ?? Number(s);

function chambresDe(t: string): number | undefined {
  const trouves = [
    ...[...t.matchAll(new RegExp(`\\b${N}\\s+(?:(?:grandes?|belles?|petites?|vraies?)\\s+)?(?:chambres?|ch)\\b`, 'g'))].map((m) => nombre(m[1])),
    ...[...t.matchAll(/\bchambres?\s*[:=]\s*(\d{1,2})\b/g)].map((m) => Number(m[1])),
    // « T4 », « F4 » ou « 4 pièces » : trois chambres.
    ...[...t.matchAll(/\b[tf]\s?(\d)\b/g)].map((m) => Math.max(0, Number(m[1]) - 1)),
    ...[...t.matchAll(new RegExp(`\\b${N}\\s+pieces?\\b`, 'g'))].map((m) => Math.max(0, nombre(m[1]) - 1)),
  ];
  if (trouves.length) return Math.max(...trouves);
  return /\bstudios?\b/.test(t) ? 0 : undefined;
}

function surfaceDe(t: string): number | undefined {
  const s = [...t.matchAll(/(\d{1,3}(?: \d{3})+|\d{1,5})(?:[.,]\d+)?\s*(?:m2|metres? carres?)/g)]
    // Le terrain n'est pas la surface habitable.
    .filter((m) => !/(terrain|jardin|parcelle|terrasse)[^.\n]{0,20}$/.test(t.slice(0, m.index)) && !/^\s*(de |d')?(terrain|jardin|terrasse)/.test(t.slice(m.index + m[0].length)))
    .map((m) => Number(m[1].replace(/ /g, '')));
  return s.length ? Math.max(...s) : undefined;
}

/** Le mot est-il présent sans être nié (« pas de piscine », « ce n'est pas une villa ») ? */
function present(t: string, mots: string): boolean {
  return new RegExp(`(?<!\\b(?:pas|sans|ni|aucune?)\\s(?:de\\s|d'|une?\\s)?)\\b(?:${mots})\\b`).test(t);
}

// « Votre besoin » est prérempli par la page avec un service, pas avec un bien :
// « Gestion de villa » ne prouve pas que la personne possède une villa.
const SERVICE_PROPRIETAIRE =
  /^(conciergerie( airbnb| de luxe)?|villa (&|et) conciergerie|gestion (de villa|locative)|estimation (de revenus|de rentabilite|location courte duree))$/;
const AUTRE_SERVICE =
  /\b(montres?|chauffeur|transport|transfert|quad|cascades|soirees|hammam|montgolfiere|riad privatise|desert|vallee|excursion|jet-ski|dromadaire|yachting|location de villa|conciergerie privee|investissement)\b/;

/** Voyageur, candidat ou démarcheur : pas un propriétaire. */
const PAS_PROPRIETAIRE =
  /\b(je (re)?cherche|nous (re)?cherchons|on cherche|je souhaite (louer une|reserver)|cherche (un )?(emploi|travail)|ma candidature|mon cv|referencement|backlinks?|agence web)\b/;
const PROPRIETAIRE =
  /\b(proprietaire|je possede|nous possedons|j'ai (un|une|deux|\d+)|nous avons (un|une|deux|\d+)|(mon|ma|mes|notre|nos) (bien|biens|villa|maison|appartement|appartements|studio|studios|logement|logements|residence)|(re)?cherche une conciergerie|cherchons une conciergerie|confier|gestion)\b/;

/**
 * Trie une demande de propriétaire ; `null` quand la demande n'en est pas une
 * (Cercle, voyageur, transport, montres…). Fonction pure : aucune donnée n'est
 * envoyée ailleurs, rien n'est écrit.
 */
export function trierDemande(d: DonneesTri): TriDemande | null {
  const besoin = normaliser(d.typeBien).trim();
  const message = normaliser(d.message);
  if (d.type === 'cercle' || d.service || AUTRE_SERVICE.test(besoin)) return null;
  const proprietaire = PROPRIETAIRE.test(message);
  if (PAS_PROPRIETAIRE.test(message) && !proprietaire) return null;
  if (d.type === 'contact' && !proprietaire && !d.adresse && !d.chambres) return null;

  const bien = SERVICE_PROPRIETAIRE.test(besoin) ? '' : besoin;
  const champChambres = normaliser(d.chambres).trim();
  const t = [bien, champChambres && (/^\d+$/.test(champChambres) ? `${champChambres} chambres` : champChambres), message]
    .filter(Boolean)
    .join(' . ');

  // La ville est souvent préremplie par la page : ce que dit le message l'emporte.
  const lieu = [normaliser(d.adresse), normaliser(d.ville)].join(' ').trim();
  const zoneMessage = zoneDe(message);
  const zoneChamp = lieu ? zoneDe(lieu) : undefined;
  const zoneTrouvee = zoneMessage ?? zoneChamp;
  const zone = zoneTrouvee === HORS_ZONE ? undefined : zoneTrouvee;
  const contradiction = !!zoneMessage && !!lieu && zoneMessage !== (zoneChamp ?? HORS_ZONE);

  const chambres = chambresDe(t);
  const surface = surfaceDe(t);
  const plusieurs = /\b(\d{1,2}|deux|trois|quatre|cinq|six|sept|huit|neuf|dix|plusieurs) (studios|appartements|biens|logements|maisons|villas)\b/.test(t);
  const petit =
    !((chambres ?? 0) >= 2 || (surface ?? 0) >= SEUILS.surfaceGrandBien) &&
    ((chambres !== undefined && chambres <= 1) || (surface !== undefined && surface < SEUILS.surfacePetitBien));
  const villa = !petit && present(t, 'villas?|bastides?|chalets?|riads?|penthouses?|hotel particulier|chateau');
  const maison = present(t, 'maisons?');
  const piscine = present(t, 'piscines?|jacuzzi');
  const vueMer = present(t, "vue mer|bord de mer|front de mer|pieds dans l'eau");
  const grand =
    villa ||
    (chambres !== undefined && chambres >= SEUILS.chambresGrandBien) ||
    (surface !== undefined && surface >= SEUILS.surfaceGrandBien);

  const raisons: string[] = [];
  if (villa) raisons.push('Villa ou bien de prestige');
  else if (maison) raisons.push('Maison');
  if (plusieurs) raisons.push('Plusieurs biens');
  if (chambres !== undefined) raisons.push(chambres === 0 ? 'Studio' : `${chambres} chambre${chambres > 1 ? 's' : ''}`);
  if (surface !== undefined) raisons.push(`${surface} m²`);
  if (piscine) raisons.push('Piscine');
  if (vueMer) raisons.push('Bord de mer');
  raisons.push(zone ? `Zone : ${zone}` : lieu || zoneTrouvee ? 'Hors de nos zones prioritaires' : 'Lieu non précisé');

  const manque: string[] = [];
  if (contradiction) manque.push('le lieu exact (la ville du formulaire et le message ne concordent pas)');
  else if (!lieu && !zone) manque.push('la ville');
  if (chambres === undefined && surface === undefined) manque.push('le nombre de chambres ou la surface');
  if (!villa && !maison && !/\b(appartements?|studios?|lofts?|duplex|[tf]\s?\d)\b/.test(t)) manque.push('le type de bien');

  let niveau: NiveauTri = 'a_etudier';
  if (zone && (grand || ((piscine || vueMer) && !petit))) niveau = 'prioritaire';
  else if (petit && !zone && !plusieurs && !contradiction && lieu) niveau = 'peu_rentable';

  return { niveau, libelle: LIBELLE_TRI[niveau], raisons, manque };
}
