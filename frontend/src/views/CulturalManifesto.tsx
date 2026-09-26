import React from 'react';
import { Route } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';
import kafalBrandLogo from '../assets/kafal_brand_logo.png';

interface Props {
  onNavigate: (route: Route) => void;
}

export const CulturalManifesto: React.FC<Props> = ({ onNavigate }) => {
  return (
    <div className="public-page-container">
      {/* Public Header */}
      <header className="public-nav">
        <div className="public-nav-left" onClick={() => onNavigate('portal')}>
          <div className="public-brand-wrap">
            <img src={kafalBrandLogo} alt="कafal AI" className="public-brand-logo-img" />
            <div className="public-brand-sub">Uttarakhand Cultural AI Foundation</div>
          </div>
        </div>

        <nav className="public-nav-links">
          <button className="public-nav-link" onClick={() => onNavigate('portal')}>Home</button>
          <button className="public-nav-link active" onClick={() => onNavigate('manifesto')}>Manifesto</button>
          <button className="public-nav-link" onClick={() => onNavigate('research')}>Open Research</button>
          <button className="public-nav-link" onClick={() => onNavigate('about')}>About Researcher</button>
          <button className="public-nav-link" onClick={() => onNavigate('contact')}>Contact</button>
        </nav>

        <div className="public-nav-right">
          <button className="public-cta-primary" onClick={() => onNavigate('playground')}>
            Launch Playground
          </button>
        </div>
      </header>

      {/* Main Content */}
      <section className="public-hero-section">
        <div className="public-hero-badge">
          <span>Ethnomusicology & Linguistic Sovereignty</span>
        </div>

        <h1 className="public-hero-title">
          The कafal Cultural AI Manifesto & Dialect Heritage Guide
        </h1>
        <p className="public-hero-subtitle">
          Five non-negotiable linguistic guardrails protecting Garhwali from synthetic dilution, Hindi dominance, and cultural loss.
        </p>

        {/* 5 Tenets Grid */}
        <div className="manifesto-tenets-card">
          <h2 className="tenet-heading">5 Non-Negotiable Tenets of Native Garhwali AI</h2>
          <div className="tenets-list">
            <div className="tenet-item">
              <span className="tenet-number">01</span>
              <div>
                <h4>Ergative -n (-न) Case Preservation</h4>
                <p>Garhwali transitive verbs in perfective aspect enforce the ergative suffix <code>-न</code> on 3rd person subjects (e.g., <em>उणन बोलि</em>, never Hindi <em>उसने बोला</em>). Automatic validation flags any absence as a hard failure.</p>
              </div>
            </div>

            <div className="tenet-item">
              <span className="tenet-number">02</span>
              <div>
                <h4>Aspectual Copula Concord</h4>
                <p>Past copula <code>छौ</code> vs present <code>छ</code> vs plural/honorific <code>छन</code> must be strictly preserved. Hindi copulas (<em>था, है, हैं</em>) are zero-tolerated in curated release candidate splits.</p>
              </div>
            </div>

            <div className="tenet-item">
              <span className="tenet-number">03</span>
              <div>
                <h4>Native Dative 'तैं' Preservation</h4>
                <p>Animate dative postposition <code>तैं</code> must never be substituted by Hindi <code>को</code>. Retain genuine inflectional suffixes across all declensions.</p>
              </div>
            </div>

            <div className="tenet-item">
              <span className="tenet-number">04</span>
              <div>
                <h4>Elder Sovereignty & Free Access</h4>
                <p>Oral stories donated by village elders belong to the cultural commons of Uttarakhand. They will never be locked behind commercial paywalls or proprietary monopolies.</p>
              </div>
            </div>

            <div className="tenet-item">
              <span className="tenet-number">05</span>
              <div>
                <h4>Human-Governed Gold Splits</h4>
                <p>No synthetic sentence enters release checkpoints without double-blind native speaker adjudication and 100% grammar rule leakage verification.</p>
              </div>
            </div>
          </div>
        </div>

        {/* Dialect Atlas & Folk Song Section */}
        <div className="manifesto-two-col">
          {/* Dialect Atlas */}
          <div className="manifesto-col-card">
            <div className="col-header">
              <h3>Uttarakhand Dialect Atlas</h3>
              <span className="badge-pill green">6 Dialects Tracked</span>
            </div>
            <div className="dialect-item">
              <strong>Srinagariya (Historical Central Standard)</strong>
              <p>Court standard of the Garhwal Kingdom. Follows Dr. Govind Chatak (1959) reference paradigm.</p>
            </div>
            <div className="dialect-item">
              <strong>Salani (Southern Pauri Garhwal)</strong>
              <p>Rich in folk ballads and agriculture vocabulary. Distinct past auxiliary forms and dental stops.</p>
            </div>
            <div className="dialect-item">
              <strong>Tehri / Gangapariya</strong>
              <p>Spoken across the Bhagirathi valley; characterized by elongated cadence and melodic tonal inflections.</p>
            </div>
            <div className="dialect-item">
              <strong>Badhani & Chamoli Mountain Dialects</strong>
              <p>High-altitude pastoral lexicon; alpine botanical and shepherd terminology preserved through seasonal transhumance.</p>
            </div>
            <div className="dialect-item">
              <strong>Kumaoni & Jaunsari (Expansion Roadmap)</strong>
              <p>Parallel dataset curation underway for the upcoming कafal AI v5 foundation model release.</p>
            </div>
          </div>

          {/* Sacred Meters & Folk Rhythms */}
          <div className="manifesto-col-card">
            <div className="col-header">
              <h3>Sacred Meters & Folk Song Rhythms</h3>
              <span className="badge-pill violet">Ethnomusicology AI</span>
            </div>
            <div className="meter-item">
              <strong>Jagar (जागर) — Spirit Invocations</strong>
              <p>Oral epics sung by Jagaris invoking mountain deities (Gorakhnath, Nanda Devi, Golu Devta) to the sacred beat of the Dhol-Damau.</p>
            </div>
            <div className="meter-item">
              <strong>Mangal Geet (मांगळ) — Ceremonial Blessings</strong>
              <p>Sung by women elders during sacred rites, childbirth, and weddings. Solemn, slow-tempo auspicious meter passed down entirely orally.</p>
            </div>
            <div className="meter-item">
              <strong>Chhopati (छोपती) — Hillside Duets</strong>
              <p>Rhyming couplets of wit, love, and seasonal work exchanged antiphonally across terraced mountain slopes.</p>
            </div>
            <div className="meter-item">
              <strong>Khuded (खुदेड़) — Songs of Distance & Longing</strong>
              <p>Expressing deep nostalgia (खुदेड़) for mountain homes, childhood streams, and wild red Kafal berries.</p>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="public-footer">
        <div className="public-footer-top">
          <div className="footer-brand">
            <img src={kafalIcon} alt="कafal AI" className="footer-brand-icon" />
            <div>
              <strong>कafal AI Foundation</strong>
              <p>Uttarakhand Cultural AI & Himalayan Languages Initiative</p>
            </div>
          </div>
          <div className="footer-links">
            <button onClick={() => onNavigate('portal')}>Home</button>
            <button onClick={() => onNavigate('research')}>Open Datasets</button>
            <button onClick={() => onNavigate('about')}>About Researcher</button>
            <button onClick={() => onNavigate('contact')}>Contact & Contribute</button>
          </div>
        </div>
        <div className="public-footer-bottom">
          <p>© 2024–2026 कafal AI Initiative. Curated by Vineet Kukreti.</p>
        </div>
      </footer>
    </div>
  );
};
