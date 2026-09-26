import React, { useState } from 'react';
import { Route } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';
import kafalBrandLogo from '../assets/kafal_brand_logo.png';

interface Props {
  onNavigate: (route: Route) => void;
}

export const OpenResearch: React.FC<Props> = ({ onNavigate }) => {
  const [copied, setCopied] = useState(false);

  const bibtex = `@article{kukreti2026kafal,
  title={कafal AI: A Multimodal Cultural Foundation Model for Garhwali and Himalayan Languages},
  author={Kukreti, Vineet},
  journal={Uttarakhand Cultural AI Initiative},
  year={2026}
}`;

  const handleCopy = () => {
    navigator.clipboard.writeText(bibtex);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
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
          <button className="public-nav-link active" onClick={() => onNavigate('research')}>Open Research</button>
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
          <span>Open Science & Reproducibility Portal</span>
        </div>

        <h1 className="public-hero-title">
          Open Research Checkpoints, Code & Curated Datasets
        </h1>
        <p className="public-hero-subtitle">
          Download fine-tuned weights, reproduction notebooks, and 14,820 verified parallel sentence pairs.
        </p>

        {/* Checkpoints Card */}
        <div className="research-card">
          <div className="research-card-header">
            <h3>Released Model Checkpoints</h3>
            <span className="badge-pill green">Apache 2.0 / Open Non-Commercial</span>
          </div>

          <div className="checkpoints-table-container">
            <table className="checkpoints-table">
              <thead>
                <tr>
                  <th>MODEL & CHECKPOINT</th>
                  <th>BASE ARCHITECTURE</th>
                  <th>BENCHMARKS</th>
                  <th>TRAINING TARGET</th>
                  <th>ACTIONS</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td>
                    <strong>kafal-indictrans2-v4</strong>
                    <small>Production Checkpoint · Sep 2026</small>
                  </td>
                  <td>IndicTrans2-1B-Instruct (Kaggle 2xT4 GPU)</td>
                  <td>
                    <span className="metric-tag green">28.4 BLEU · 54.2 chrF++</span>
                    <span className="metric-tag blue">0.00% Leakage</span>
                  </td>
                  <td>Primary Translation Engine</td>
                  <td>
                    <button className="table-action-btn" onClick={() => onNavigate('playground')}>
                      Test in Playground →
                    </button>
                  </td>
                </tr>
                <tr>
                  <td>
                    <strong>kafal-mt5-base-v3.2</strong>
                    <small>Curated Checkpoint · Aug 2026</small>
                  </td>
                  <td>Google mT5-base (580M params)</td>
                  <td>
                    <span className="metric-tag neutral">24.2 BLEU · 48.7 chrF++</span>
                  </td>
                  <td>Low-latency Edge Serving</td>
                  <td>
                    <button className="table-action-btn" onClick={() => onNavigate('benchmark')}>
                      Benchmark 📊
                    </button>
                  </td>
                </tr>
                <tr>
                  <td>
                    <strong>kafal-voice-bulbul-v1</strong>
                    <small>Sarvam Audio Adaptation · Sep 2026</small>
                  </td>
                  <td>Sarvam AI Bulbul v3 + Mountain Pitch Tuning</td>
                  <td>
                    <span className="metric-tag green">91.4% Word Acc (STT)</span>
                  </td>
                  <td>Oral Ballad & Speech Synthesis</td>
                  <td>
                    <button className="table-action-btn" onClick={() => onNavigate('playground')}>
                      Listen Audio 🎙
                    </button>
                  </td>
                </tr>
                <tr>
                  <td>
                    <strong>kafal-vision-ocr-v2.1</strong>
                    <small>Heritage Document OCR · Sep 2026</small>
                  </td>
                  <td>Vision Transformer (ViT-OCR)</td>
                  <td>
                    <span className="metric-tag violet">96.2% Glyph Acc</span>
                  </td>
                  <td>Birch-Bark & Copper Inscriptions</td>
                  <td>
                    <button className="table-action-btn" onClick={() => onNavigate('sources')}>
                      View Sources ⌁
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        {/* Dataset Card & BibTeX Citation */}
        <div className="manifesto-two-col">
          <div className="manifesto-col-card">
            <div className="col-header">
              <h3>Kafal Gold Corpus v4.1 Release</h3>
              <span className="badge-pill green">14,820 Gold Pairs</span>
            </div>
            <p>
              Stratified split: <strong>80% Train</strong> (11,856) · <strong>10% Dev</strong> (1,482) · <strong>10% Test</strong> (1,482).
              Every single sentence pair is validated against the 12 Garhwali grammatical constraints.
            </p>
            <div className="format-badges">
              <span className="format-badge">JSONL (Hugging Face format)</span>
              <span className="format-badge">Fairseq TSV</span>
              <span className="format-badge">CoNLL-U Morphology</span>
            </div>
            <div className="dataset-download-box">
              <button className="public-cta-primary" onClick={() => onNavigate('explorer')}>
                Explore Entire Corpus in Browser (21 Views) →
              </button>
            </div>
          </div>

          <div className="manifesto-col-card">
            <div className="col-header">
              <h3>Academic Citation (BibTeX)</h3>
              <button className="copy-btn" onClick={handleCopy}>
                {copied ? '✓ Copied!' : 'Copy BibTeX'}
              </button>
            </div>
            <pre className="bibtex-block">{bibtex}</pre>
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
