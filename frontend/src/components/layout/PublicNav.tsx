import React from 'react';
import { Route } from '../../types';
import kafalBrandLogo from '../../assets/kafal_brand_logo.png';

export interface PublicNavLink {
  label: string;
  route: Route;
}

/** Shared label/route pairs for the public-facing nav, reused by LandingPortal's sidebar nav too. */
export const PUBLIC_NAV_LINKS: PublicNavLink[] = [
  { label: 'Home', route: 'portal' },
  { label: 'Vision & Ethos', route: 'manifesto' },
  { label: 'About Researcher', route: 'about' },
  { label: 'Open Research', route: 'research' },
  { label: 'Contact Us', route: 'contact' },
];

interface Props {
  current: Route;
  onNavigate: (route: Route) => void;
}

export const PublicNav: React.FC<Props> = ({ current, onNavigate }) => {
  return (
    <header className="public-nav">
      <div className="public-nav-left" onClick={() => onNavigate('portal')}>
        <div className="public-brand-wrap">
          <img src={kafalBrandLogo} alt="कafal AI" className="public-brand-logo-img" />
          <div className="public-brand-sub">Uttarakhand Cultural AI Foundation</div>
        </div>
      </div>

      <nav className="public-nav-links">
        {PUBLIC_NAV_LINKS.map((link) => (
          <button
            key={link.route}
            className={`public-nav-link${current === link.route ? ' active' : ''}`}
            onClick={() => onNavigate(link.route)}
            aria-current={current === link.route ? 'page' : undefined}
          >
            {link.label}
          </button>
        ))}
      </nav>

      <div className="public-nav-right">
        <button className="public-cta-primary" onClick={() => onNavigate('playground')}>
          Launch Playground
        </button>
      </div>
    </header>
  );
};
