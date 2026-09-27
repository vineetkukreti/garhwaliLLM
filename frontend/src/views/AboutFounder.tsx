import React from 'react';
import { Route } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';
import kafalLogo from '../assets/kafal_ai_logo.jpg';
import kafalBrandLogo from '../assets/kafal_brand_logo.png';
import { PublicNav } from '../components/layout/PublicNav';
import { RESEARCHER_PROFILES, RESEARCHER_EMAIL } from '../constants/researcherProfiles';

interface Props {
  onNavigate: (route: Route) => void;
}

export const AboutFounder: React.FC<Props> = ({ onNavigate }) => {
  return (
    <div className="public-page-container">
      {/* Public Header */}
      <PublicNav current="about" onNavigate={onNavigate} />

      {/* Main Content */}
      <section className="public-hero-section">
        <div className="public-hero-badge">
          <span>Vineet Kukreti &lt;AI/ML Engineer&gt; · Building for Uttarakhand</span>
        </div>

        <h1 className="public-hero-title">
          Vineet Kukreti
        </h1>
        <p className="public-hero-subtitle">
          AI/ML Engineer · Researching Garhwali &amp; Himalayan Languages · Devbhoomi Uttarakhand
        </p>

        <div className="about-grid">
          {/* Left Column: Personal Narrative */}
          <div className="about-story-card">
            <div className="quote-block">
              <p>
                “I don’t claim to have everything figured out. Right now, our model isn’t 100% accurate, and giant foundation models exist that can do all kinds of things. People might even ask why bother, or think it’s just a timepass. But to me, what matters is that I am actively doing it — taking whatever knowledge and skills I have learned and applying them where they count: to give back to my state, preserve our mother tongue, and honor our roots. If you care about this too, let’s learn and build it together.”
              </p>
              <span>— Vineet Kukreti &lt;AI/ML Engineer&gt;</span>
            </div>

            <h3>Why I Am Building कafal AI</h3>
            <p>
              Growing up with family roots in the hills of Pauri Garhwal and studying computer science in Dehradun, I watched mountain languages like Garhwali (gbm), Kumaoni, and Jaunsari slowly fade from everyday conversations among our generation. Major tech giants routinely neglect our languages, grouping them merely as “dialects of Hindi” and leaving them out of modern AI breakthroughs.
            </p>
            <p>
              I am an engineer learning every day. The current model (v4) still has edge cases and imperfections, but waiting for big corporations to care about our culture is not an option. At least by building open datasets, verifying gold sentence pairs with native speakers, and training dedicated models, we are taking tangible action to safeguard our heritage.
            </p>
            <p>
              Every small contribution counts — whether it is correcting a word, sharing a folk song recording, or improving the tokenization. This is an open initiative for anyone who loves Uttarakhand.
            </p>

            <h3>Academic &amp; Engineering Background</h3>
            <ul className="about-list">
              <li>
                <strong>BITS Pilani WILP MTech</strong> — Work Integrated Learning Programme in Artificial Intelligence &amp; Machine Learning.
              </li>
              <li>
                <strong>B.Tech in Computer Science</strong> — Graphic Era University, Dehradun (Alumni Network).
              </li>
              <li>
                <strong>Focus Areas</strong> — Low-Resource NLP, Subword Tokenization for Morphologically Rich Languages, Speech &amp; Acoustic Tuning, and Open Cultural Data Pipelines.
              </li>
            </ul>

            <div className="about-actions">
              <button className="public-cta-primary" onClick={() => onNavigate('contact')}>
                Collaborate &amp; Build Together 🤝
              </button>
              <button className="public-cta-secondary" onClick={() => onNavigate('playground')}>
                Test Model in Playground ↗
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
              <h4>Research Profiles &amp; Connect</h4>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', margin: '12px 0' }}>
                {RESEARCHER_PROFILES.map((profile) => (
                  <a
                    key={profile.label}
                    href={profile.href}
                    target="_blank"
                    rel="noopener noreferrer"
                    style={{ display: 'inline-flex', alignItems: 'center', gap: '8px', color: 'var(--forest)', fontWeight: 600, textDecoration: 'none', fontSize: '13px' }}
                  >
                    <span style={{ fontSize: '16px' }}>{profile.icon}</span> <span>{profile.label}: {profile.handle}</span> <span style={{ opacity: 0.7 }}>↗</span>
                  </a>
                ))}
                <a
                  href={`mailto:${RESEARCHER_EMAIL}`}
                  style={{ display: 'inline-flex', alignItems: 'center', gap: '8px', color: 'var(--forest)', fontWeight: 600, textDecoration: 'none', fontSize: '13px' }}
                >
                  <span style={{ fontSize: '16px' }}>✉</span> <span>Email: {RESEARCHER_EMAIL}</span>
                </a>
              </div>
              <div style={{ marginTop: '12px', paddingTop: '10px', borderTop: '1px solid var(--line)', fontSize: '12px', color: 'var(--muted)', lineHeight: 1.5 }}>
                <p style={{ margin: '0 0 4px 0' }}><strong>Location:</strong> Dehradun &amp; Pauri Garhwal, Uttarakhand</p>
                <p style={{ margin: 0 }}><strong>Open Invitation:</strong> Happy to connect, exchange knowledge, or collaborate with anyone who wants to contribute.</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="public-footer">
        <div className="public-footer-top">
          <div className="footer-brand">
            <img src={kafalBrandLogo} alt="कafal AI" className="footer-brand-logo-img" style={{ height: '32px' }} />
            <div>
              <strong>कafal AI Initiative</strong>
              <p>Uttarakhand Cultural AI &amp; Himalayan Languages Initiative</p>
            </div>
          </div>
          <div className="footer-links">
            <button onClick={() => onNavigate('portal')}>Home</button>
            <button onClick={() => onNavigate('manifesto')}>Linguistic Manifesto</button>
            <button onClick={() => onNavigate('research')}>Open Datasets</button>
            <button onClick={() => onNavigate('about')}>About Researcher</button>
            <button onClick={() => onNavigate('contact')}>Contact &amp; Contribute</button>
          </div>
        </div>
        <div className="public-footer-bottom">
          <p>© 2024–2026 कafal AI Initiative. Curated by Vineet Kukreti.</p>
        </div>
      </footer>
    </div>
  );
};
