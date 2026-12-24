import { useEffect, useRef, useState, type FormEvent, type KeyboardEvent, type MouseEvent } from 'react';

// =============================================================================
// Demande d'estimation d'un propriétaire, en trois étapes.
// Mêmes champs et même API que les pages de ville (public/js/audit-form.js).
// Le HTML prérendu fonctionne sans JavaScript : les trois étapes sont alors
// visibles (voir <noscript>) et le formulaire est posté directement.
// =============================================================================

const BIENS = [
  'Studio',
  'Appartement 1 chambre',
  'Appartement 2 chambres',
  'Appartement 3 chambres ou plus',
  'Maison',
  'Villa',
  'Autre logement',
];
const QUESTIONS = ['Où se trouve votre logement\u00a0?', 'Quel logement\u00a0?', 'Où envoyer votre estimation\u00a0?'];
const EMAIL_OK = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const PAGE = '/proprietaires';

const CHAMP =
  'mt-1.5 block w-full min-h-[48px] rounded-xl border border-[#E2D7BD] bg-white px-4 py-3 text-[16px] font-normal text-[#2C2418] placeholder:text-[#8A8377] focus:outline-none focus:border-[#A97C30] focus:ring-2 focus:ring-[#A97C30]/25';
const LIBELLE = 'block text-[14px] font-semibold text-[#2C2418]';
const BOUTON =
  'inline-flex items-center justify-center min-h-[48px] rounded-full bg-[#8A6424] px-7 py-3 text-[15px] font-bold text-white transition-colors hover:bg-[#7C561D] disabled:opacity-60 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#8A6424]';
const RETOUR = 'min-h-[48px] px-2 text-[15px] font-semibold text-[#55514A] underline underline-offset-4';

export function FormulaireProprietaire() {
  const [etape, setEtape] = useState(0);
  const [alerte, setAlerte] = useState('');
  const [envoi, setEnvoi] = useState<'attente' | 'cours' | 'envoye'>('attente');
  // Sans JavaScript, le navigateur contrôle lui-même l'e-mail ; ensuite, nos messages prennent le relais.
  const [pret, setPret] = useState(false);
  const verrou = useRef(false);
  const merci = useRef<HTMLDivElement>(null);
  useEffect(() => setPret(true), []);
  useEffect(() => {
    if (envoi === 'envoye') merci.current?.focus();
  }, [envoi]);

  const form = useRef<HTMLFormElement>(null);
  const questions = useRef<(HTMLHeadingElement | null)[]>([]);

  const valeur = (nom: string) => String(new FormData(form.current!).get(nom) ?? '').trim();

  const aller = (n: number) => {
    setAlerte('');
    setEtape(n);
    // Le lecteur d'écran et le clavier suivent la nouvelle question.
    window.setTimeout(() => questions.current[n]?.focus(), 0);
  };

  const suite = () => {
    if (etape === 0 && valeur('ville').length < 2) return setAlerte('Indiquez la ville du logement.');
    if (etape === 1 && !valeur('type')) return setAlerte('Choisissez le type de logement.');
    aller(etape + 1);
  };

  // Un toucher sur un logement passe à la suite. Les flèches du clavier (detail = 0) ne font que choisir.
  const choisir = (e: MouseEvent) => {
    if (e.detail > 0) window.setTimeout(() => aller(2), 0);
  };

  const touche = (e: KeyboardEvent<HTMLFormElement>) => {
    if (e.key !== 'Enter' || etape === 2 || (e.target as HTMLElement).tagName === 'BUTTON') return;
    e.preventDefault();
    suite();
  };

  const envoyer = async (e: FormEvent) => {
    e.preventDefault();
    if (verrou.current) return;
    if (etape < 2) return suite();
    const email = valeur('email');
    if (!EMAIL_OK.test(email)) return setAlerte('Indiquez une adresse e-mail valide.');
    setAlerte('');
    verrou.current = true; // immédiat : un double clic n'envoie qu'une demande
    setEnvoi('cours');
    try {
      const res = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          type: 'audit',
          ville: valeur('ville'),
          typeBien: valeur('type'),
          prenom: valeur('prenom'),
          tel: valeur('telephone'),
          email,
          // « Propriétaire » : le tri des e-mails (api/_tri-demande.ts) distingue ainsi un
          // propriétaire d'un voyageur, même si son message parle de séjour ou d'été.
          message: ['Propriétaire', valeur('message')].filter(Boolean).join(' · '),
          page: PAGE,
          website: valeur('website'),
        }),
      });
      const retour = await res.json().catch(() => ({}));
      if (!res.ok || !retour.ok) {
        setAlerte(retour.error || 'Une erreur est survenue. Réessayez ou écrivez-nous sur WhatsApp.');
        verrou.current = false;
        setEnvoi('attente');
        return;
      }
      setEnvoi('envoye');
      try {
        window.dispatchEvent(new CustomEvent('lm:lead', { detail: { type: 'audit' } }));
      } catch {
        /* la mesure ne doit jamais gêner l'envoi */
      }
    } catch {
      setAlerte('Connexion impossible. Réessayez ou écrivez-nous sur WhatsApp.');
      verrou.current = false;
      setEnvoi('attente');
    }
  };

  if (envoi === 'envoye') {
    return (
      <div ref={merci} role="status" tabIndex={-1} className="py-6 focus:outline-none">
        <p className="font-serif-title text-[24px] leading-tight text-[#2C2418]">Merci, votre demande est bien reçue.</p>
        <p className="mt-2 text-[16px] text-neutral-700">Nous revenons vers vous.</p>
      </div>
    );
  }

  const question = (n: number) => (
    <h2
      ref={(el) => {
        questions.current[n] = el;
      }}
      tabIndex={-1}
      className="font-serif-title text-[22px] leading-tight text-[#2C2418] focus:outline-none"
    >
      {QUESTIONS[n]}
    </h2>
  );

  return (
    <form ref={form} action="/api/contact" method="POST" noValidate={pret} onSubmit={envoyer} onKeyDown={touche}>
      <noscript>
        <style>{'[data-etape]{display:block!important;margin-top:20px}[data-js]{display:none!important}'}</style>
      </noscript>

      <div data-js className="mb-5">
        <div aria-hidden className="flex gap-2">
          {QUESTIONS.map((q, i) => (
            <span key={q} className={`h-1 flex-1 rounded-full ${i <= etape ? 'bg-[#A97C30]' : 'bg-[#ECE3D0]'}`} />
          ))}
        </div>
        <p className="mt-2.5 text-[13px] text-[#6B6252]">Étape {etape + 1} sur 3</p>
      </div>

      <div data-etape style={{ display: etape === 0 ? 'block' : 'none' }}>
        {question(0)}
        <label className={`${LIBELLE} mt-4`}>
          Ville
          <input name="ville" autoComplete="address-level2" placeholder="Par exemple : Cannes, Paris" className={CHAMP} />
        </label>
        <button data-js type="button" onClick={suite} className={`${BOUTON} mt-5 w-full sm:w-auto`}>
          Continuer
        </button>
      </div>

      <div data-etape style={{ display: etape === 1 ? 'block' : 'none' }}>
        {question(1)}
        <div role="radiogroup" aria-label={QUESTIONS[1]} className="mt-4 grid grid-cols-2 gap-2">
          {BIENS.map((b) => (
            <label
              key={b}
              onClick={choisir}
              className="relative flex min-h-[48px] cursor-pointer items-center rounded-xl border border-[#E2D7BD] bg-white px-3.5 py-2 text-[14px] font-semibold leading-snug text-[#2C2418] hover:border-[#A97C30] has-[:checked]:border-[#A97C30] has-[:checked]:bg-[#A97C30]/10 has-[:focus-visible]:outline has-[:focus-visible]:outline-2 has-[:focus-visible]:outline-[#8A6424]"
            >
              <input type="radio" name="type" value={b} className="absolute h-px w-px opacity-0" />
              {b}
            </label>
          ))}
        </div>
        <div data-js className="mt-5 flex items-center gap-4">
          <button type="button" onClick={suite} className={BOUTON}>
            Continuer
          </button>
          <button type="button" onClick={() => aller(0)} className={RETOUR}>
            Retour
          </button>
        </div>
      </div>

      <div data-etape style={{ display: etape === 2 ? 'block' : 'none' }}>
        {question(2)}
        <div className="mt-4 grid grid-cols-1 gap-3.5 sm:grid-cols-2">
          <label className={LIBELLE}>
            Prénom
            <input name="prenom" autoComplete="given-name" className={CHAMP} />
          </label>
          <label className={LIBELLE}>
            Téléphone
            <input name="telephone" type="tel" autoComplete="tel" className={CHAMP} />
          </label>
          <label className={`${LIBELLE} sm:col-span-2`}>
            E-mail (obligatoire)
            <input name="email" type="email" autoComplete="email" required className={CHAMP} />
          </label>
          <label className={`${LIBELLE} sm:col-span-2`}>
            Votre message (facultatif)
            <textarea
              name="message"
              rows={3}
              maxLength={2000}
              placeholder="Deux logements, une autorisation déjà obtenue, une conciergerie à quitter…"
              className={CHAMP}
            />
          </label>
        </div>
        <div className="mt-5 flex flex-wrap items-center gap-x-4 gap-y-1">
          <button type="submit" disabled={envoi === 'cours'} className={BOUTON}>
            {envoi === 'cours' ? 'Envoi en cours…' : 'Recevoir mon estimation'}
          </button>
          <button data-js type="button" onClick={() => aller(1)} className={RETOUR}>
            Retour
          </button>
        </div>
        <p className="mt-4 text-[13px] leading-relaxed text-[#6B6252]">
          En envoyant ce formulaire, vous acceptez d'être recontacté par Label Maison Conciergerie. Vos données ne sont
          jamais revendues.
        </p>
      </div>

      <input type="hidden" name="page" value={PAGE} />
      {/* Piège à robots : une personne ne voit pas ce champ. */}
      <input type="text" name="website" tabIndex={-1} autoComplete="off" aria-hidden className="absolute -left-[9999px]" />
      <p role="alert" className="mt-3 text-[14px] font-semibold text-[#B00020] empty:hidden">
        {alerte}
      </p>
    </form>
  );
}
