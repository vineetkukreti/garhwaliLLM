import React from 'react';
import { Route } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';
import kafalLogo from '../assets/kafal_ai_logo.jpg';
import kafalBrandLogo from '../assets/kafal_brand_logo.png';

interface Props {
  onNavigate: (route: Route) => void;
}

export const AboutFounder: React.FC<Props> = ({ onNavigate }) => {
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
          <button className="public-nav-link" onClick={() => onNavigate('manifesto')}>Manifesto</button>
          <button className="public-nav-link" onClick={() => onNavigate('research')}>Open Research</button>
          <button className="public-nav-link active" onClick={() => onNavigate('about')}>About Founder</button>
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
          <span>Founder Profile & Cultural AI Vision</span>
        </div>

        <h1 className="public-hero-title">
          Vineet Kukreti
        </h1>
        <p className="public-hero-subtitle">
          Founder, Lead AI Researcher & Creator of the कafal AI Foundation Model
        </p>

        <div className="about-grid">
          {/* Left Column: Personal Narrative */}
          <div className="about-story-card">
            <div className="quote-block">
              <p>
                “I did not build कafal AI as a commercial product. I built it because our grandmothers’ songs,
                sacred Jagar epics, and childhood mountain proverbs are slipping away with each passing generation.
                AI must serve culture before commerce.”
              </p>
              <span>— Vineet Kukreti (Founder & Lead Researcher)</span>
            </div>

            <h3>The Vision Behind कafal AI</h3>
            <p>
              Growing up in the hills of Pauri Garhwal and studying computer science in Dehradun, Vineet realized that
              major tech giants consistently neglect mountain languages like Garhwali (gbm), classifying them merely
              as “dialects of Hindi.” This leads to devastating Hindi copula leakage, morphological erasure, and synthetic translation hallucinations.
            </p>
            <p>
              The <strong>कafal AI (काफल AI)</strong> project was born out of a commitment to give Garhwali and Himalayan languages
              a true native foundation model — built with strict grammatical guardrails, verified regional synsets, and double-blind elder review.
            </p>

            <h3>Academic & Engineering Background</h3>
            <ul className="about-list">
              <li>
                <strong>BITS Pilani WILP MTech</strong> — Work Integrated Learning Programme in Artificial Intelligence & Machine Learning.
              </li>
              <li>
                <strong>B.Tech in Computer Science</strong> — Graphic Era University, Dehradun (Alumni Network).
              </li>
              <li>
                <strong>Domain Specialization</strong> — Low-Resource NLP, Subword Tokenization for Morphologically Rich Languages, Audio Acoustic Tuning (Bulbul/Sarvam), and Cultural Preservation.
              </li>
            </ul>

            <div className="about-actions">
              <button className="public-cta-primary" onClick={() => onNavigate('manifesto')}>
                Read the 7 Linguistic Tenets →
              </button>
              <button className="public-cta-secondary" onClick={() => onNavigate('contact')}>
                Reach Out Directly ✉
              </button>
            </div>
          </div>

          {/* Right Column: Key Commitments & Visual Card */}
          <div className="about-side-column">
            <div className="about-visual-card">
              <img src={kafalLogo} alt="कafal AI Identity" className="about-logo-preview" />
              <div className="about-card-body">
                <h4>Non-Commercial Open Science Commitment</h4>
                <p>
                  All models, parallel datasets, linguistic specifications, and evaluation suites developed under कafal AI
                  are released under permissive non-commercial licenses for educators, native speakers, and researchers worldwide.
                </p>
                <div className="about-tags">
                  <span className="badge-pill green">Open Weights</span>
                  <span className="badge-pill blue">Open Datasets</span>
                  <span className="badge-pill violet">Elder Sovereignty</span>
                </div>
              </div>
            </div>

            <div className="about-contact-box">
              <h4>Direct Research Inquiries</h4>
              <p><strong>Email:</strong> <a href="mailto:vineet@kafal.ai">vineet@kafal.ai</a> / <a href="mailto:research@kafal.ai">research@kafal.ai</a></p>
              <p><strong>Location:</strong> Dehradun & Pauri Garhwal, Uttarakhand</p>
              <p><strong>Oral Archive Helpline:</strong> oral-archive@kafal.ai</p>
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
            <button onClick={() => onNavigate('manifesto')}>Linguistic Manifesto</button>
            <button onClick={() => onNavigate('research')}>Open Datasets</button>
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
