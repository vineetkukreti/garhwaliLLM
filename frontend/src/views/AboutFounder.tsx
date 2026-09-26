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
          <button className="public-nav-link active" onClick={() => onNavigate('about')}>About Researcher</button>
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
          <span>Research Engineer · Learning in Public &amp; Building for Uttarakhand</span>
        </div>

        <h1 className="public-hero-title">
          Vineet Kukreti
        </h1>
        <p className="public-hero-subtitle">
          Research Engineer &amp; Lead Researcher · Dedicated to the Languages &amp; Cultural Heritage of Devbhoomi Uttarakhand
        </p>

        <div className="about-grid">
          {/* Left Column: Personal Narrative */}
          <div className="about-story-card">
            <div className="quote-block">
              <p>
                “I don’t call myself a founder or claim to have everything figured out. Right now, our model isn’t 100% accurate, and giant foundation models exist that can do all kinds of things. People might even ask why bother, or think it’s just a timepass. But to me, what matters is that I am actively doing it — taking whatever knowledge and skills I have learned and applying them where they count: to give back to my state, preserve our mother tongue, and honor our roots. If you care about this too, let’s learn and build it together.”
              </p>
              <span>— Vineet Kukreti (Research Engineer &amp; Lead Researcher)</span>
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
              <h4>Direct Inquiries &amp; Collaborations</h4>
              <p><strong>Email:</strong> <a href="mailto:vineetkukreti34@gmail.com">vineetkukreti34@gmail.com</a></p>
              <p><strong>Location:</strong> Dehradun &amp; Pauri Garhwal, Uttarakhand</p>
              <p><strong>Open Door:</strong> Always happy to connect with anyone who wants to learn, share feedback, or contribute data for Uttarakhand.</p>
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
