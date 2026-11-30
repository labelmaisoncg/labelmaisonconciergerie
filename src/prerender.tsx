// Prérendu : produit le HTML des pages publiques qui doivent être lues par les
// moteurs sans exécuter le script (accueil, /proprietaires). Appelé une fois à la
// construction par scripts/spa-shells.mjs ; le navigateur, lui, monte l'application
// normalement par-dessus (src/main.tsx).
import { renderToString } from 'react-dom/server';
import { StaticRouter } from 'react-router-dom';
import { HelmetProvider } from 'react-helmet-async';
import type { ReactElement } from 'react';
import { Navigation } from './app/components/Navigation';
import { Footer } from './app/components/Footer';
import { Home } from './app/pages/Home';
import { Proprietaires } from './app/pages/Proprietaires';

const PAGES: Record<string, () => ReactElement> = {
  '/': () => <Home />,
  '/proprietaires': () => <Proprietaires />,
};

export const routesPrerendues = Object.keys(PAGES);

export function rendre(route: string): string {
  const page = PAGES[route];
  if (!page) throw new Error(`Route non prérendue : ${route}`);
  return renderToString(
    <HelmetProvider context={{}}>
      <StaticRouter location={route}>
        <div className="min-h-screen">
          <Navigation />
          {page()}
          <Footer />
        </div>
      </StaticRouter>
    </HelmetProvider>,
  );
}
