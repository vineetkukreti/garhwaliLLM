import React, { useState } from 'react';
import { Route } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';
import kafalBrandLogo from '../assets/kafal_brand_logo.png';

interface Props {
  onNavigate: (route: Route) => void;
}

export const ContactUs: React.FC<Props> = ({ onNavigate }) => {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [category, setCategory] = useState('audio_contribution');
  const [message, setMessage] = useState('');
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!name.trim() || !email.trim()) return;
    setSubmitted(true);
  };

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
          <button className="public-nav-link" onClick={() => onNavigate('about')}>About Researcher</button>
          <button className="public-nav-link active" onClick={() => onNavigate('contact')}>Contact</button>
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
          <span>Community Research & Oral Heritage Archive</span>
        </div>

        <h1 className="public-hero-title">
          Contact the कafal AI Initiative
        </h1>
        <p className="public-hero-subtitle">
          Collaborate on Himalayan language preservation, donate oral audio from village elders, or report dialect nuances.
        </p>

        <div className="contact-grid">
          {/* Form */}
          <div className="contact-form-card">
            {submitted ? (
              <div className="contact-success-state">
                <div className="success-icon">✓</div>
                <h3>धन्यवाद! Thank you for reaching out.</h3>
                <p>Vineet Kukreti or a research associate will respond to <strong>{email}</strong> within 48 hours.</p>
                <button className="public-cta-secondary" onClick={() => setSubmitted(false)}>
                  Send Another Message
                </button>
              </div>
            ) : (
              <form onSubmit={handleSubmit}>
                <h3>Send an Inquiry or Feedback</h3>
                <div className="field-group">
                  <label>Your Name <i className="req">*</i></label>
                  <input
                    type="text"
                    required
                    value={name}
                    onChange={(e) => setName(e.target.value)}
                    placeholder="जैसे: अमित नेगी या Anita Sharma"
                  />
                </div>

                <div className="field-group">
                  <label>Email Address <i className="req">*</i></label>
                  <input
                    type="email"
                    required
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    placeholder="your.email@university.edu"
                  />
                </div>

                <div className="field-group">
                  <label>Inquiry Category</label>
                  <select value={category} onChange={(e) => setCategory(e.target.value)}>
                    <option value="audio_contribution">Donate Elder Oral Audio / Folk Ballads</option>
                    <option value="academic_partner">Academic Research Partnership (WILP / University)</option>
                    <option value="dialect_feedback">Dialect & Grammar Rule Feedback</option>
                    <option value="dataset_access">Evaluation Benchmark & Dataset Request</option>
                    <option value="general">General Inquiry</option>
                  </select>
                </div>

                <div className="field-group">
                  <label>Message / Dialect Details</label>
                  <textarea
                    rows={5}
                    value={message}
                    onChange={(e) => setMessage(e.target.value)}
                    placeholder="Describe your village dialect, audio format, research topic, or feedback..."
                  />
                </div>

                <button type="submit" className="public-cta-primary full-width">
                  Send to Research Team →
                </button>
              </form>
            )}
          </div>

          {/* Direct Channels */}
          <div className="contact-channels-column">
            <div className="channel-card">
              <div className="channel-icon">🎙</div>
              <h4>Elder Audio Drive: oral-archive@kafal.ai</h4>
              <p>Have voice notes, WhatsApp audio of folk songs, or recordings of village elders? Email them directly to our linguistic archive coordinator.</p>
            </div>

            <div className="channel-card">
              <div className="channel-icon">✉</div>
              <h4>Direct Contact: <a href="mailto:vineetkukreti34@gmail.com" style={{ color: 'inherit' }}>vineetkukreti34@gmail.com</a></h4>
              <p>For model weights access, paper citations, joint publications, and Kaggle/HuggingFace checkpoints.</p>
            </div>

            <div className="channel-card">
              <div className="channel-icon">🏔</div>
              <h4>Field Offices & Base</h4>
              <p><strong>Dehradun / Pauri Garhwal</strong>, Uttarakhand, India. Serving the Central Himalayan linguistic belt.</p>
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
            <button onClick={() => onNavigate('about')}>About Researcher</button>
          </div>
        </div>
        <div className="public-footer-bottom">
          <p>© 2024–2026 कafal AI Initiative. Curated by Vineet Kukreti.</p>
        </div>
      </footer>
    </div>
  );
};
