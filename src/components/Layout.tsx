import { ReactNode, useEffect } from 'react';
import { useLocation } from 'react-router-dom';
import Header from './Header';
import Footer from './Footer';
import SEO from './SEO';
import { pokemonArticle } from '../data/writing';
import site from '../data/site';

interface LayoutProps {
  children: ReactNode;
}

export default function Layout({ children }: LayoutProps) {
  const { pathname } = useLocation();
  const pageTitle = getPageTitle(pathname);
  const isPokemonDraft = import.meta.env.DEV && pathname === '/writing/pokemon-coupon-collector';

  usePhoneViewportClass();

  return (
    <>
      <SEO
        title={isPokemonDraft ? pokemonArticle.title : pageTitle}
        description={isPokemonDraft ? 'How many packs to complete a 196-card Pokémon collection? Coupon collector theory, a six-slot probability model, and Monte Carlo sensitivity analysis.' : undefined}
        article={isPokemonDraft ? { url: `https://mperryman.com${pokemonArticle.href}`, author: site.author } : undefined}
        noIndex={isPokemonDraft}
      />
      <Header />
      <main>{children}</main>
      <Footer />
    </>
  );
}

function usePhoneViewportClass() {
  useEffect(() => {
    const updateMode = () => {
      const width = window.innerWidth;
      const height = window.innerHeight;
      const shortestSide = Math.min(width, height);
      const isPhone = shortestSide <= 480 || (width <= 760 && height <= 960);

      document.body.classList.toggle('phone-mode', isPhone);
      document.body.dataset.viewportMode = isPhone ? 'phone' : 'desktop';
    };

    updateMode();
    window.addEventListener('resize', updateMode);
    window.addEventListener('orientationchange', updateMode);

    return () => {
      window.removeEventListener('resize', updateMode);
      window.removeEventListener('orientationchange', updateMode);
      document.body.classList.remove('phone-mode');
      delete document.body.dataset.viewportMode;
    };
  }, []);
}

function getPageTitle(pathname: string) {
  if (pathname === '/') {
    return undefined;
  }

  if (pathname.startsWith('/writing/')) {
    return 'Writing';
  }

  if (pathname.startsWith('/projects/')) {
    return 'Projects';
  }

  const page = pathname.split('/').filter(Boolean)[0];
  return page ? page.charAt(0).toUpperCase() + page.slice(1) : undefined;
}
