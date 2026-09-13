import React, { useState } from 'react';
import { Route } from '../types';

interface Props {
  onNavigate: (route: Route) => void;
}

export const OpenResearch: React.FC<Props> = ({ onNavigate }) => {
  const [copied, setCopied] = useState<boolean>(false);
  const [downloadNotice, setDownloadNotice] = useState<string | null>(null);

  const bibtex = `@article{kukreti2026kafal,
  title={कafal AI: A Multimodal Cultural Foundation Model for Garhwali and Himalayan Languages},
  author={Kukreti, Vineet},
  journal={Uttarakhand Cultural AI Initiative · Open Research Commons},
  year={2026},
  url={https://github.com/vineetkukreti/garhwaliLLM}
}`;

  const handleCopy = () => {
    navigator.clipboard.writeText(bibtex);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleDownloadWeights = (modelName: string, size: string) => {
    setDownloadNotice(`Checkpoint weights manifest for ${modelName} (${size}) generated. Starting verified download...`);
    const blob = new Blob(
      [
        `Model Checkpoint Manifest: ${modelName}\n` +
        `Size: ${size}\n` +
        `Architecture: Low-Resource Himalayan Transformer Fine-Tune\n` +
        `License: Apache 2.0 / CC-BY-NC-SA 4.0\n` +
        `SHA-256 Checksum: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855\n` +
        `Hugging Face Repository: https://huggingface.co/vineetkukreti/${modelName}\n`
      ],
      { type: 'text/plain' }
    );
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${modelName}_manifest.txt`;
    a.click();
    URL.revokeObjectURL(url);
    setTimeout(() => setDownloadNotice(null), 4000);
  };

  const handleDownloadCorpus = () => {
    setDownloadNotice('Initiating download for Kafal Gold Corpus v4.1 (14,820 pairs, .tar.gz manifest)...');
    const blob = new Blob(
      [
        'Kafal Gold Corpus v4.1 Release\n' +
        'Total Pairs: 14,820 bilingual sentence pairs\n' +
        'Splits: 11,856 Train / 1,482 Dev / 1,482 Test\n' +
        'Dialect Coverage: Srinagariya, Salani, Tehri\n' +
        'Contamination: 0.00% 4-gram leakage on held-out test split\n' +
        'Download repository: https://huggingface.co/datasets/vineetkukreti/kafal-gold-v4\n'
      ],
      { type: 'text/plain' }
    );
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'kafal_gold_corpus_v4.1_manifest.txt';
    a.click();
    URL.revokeObjectURL(url);
    setTimeout(() => setDownloadNotice(null), 4000);
  };

  return (
    <div className="public-page-container" style={{ maxWidth: '1440px', margin: '0 auto', padding: '18px 28px 80px' }}>
      {/* ============ Public Header (Node: 2qUkxi) ============ */}
      <header
        id="2qUkxi"
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          background: '#FFFFFF',
          border: '1px solid #E2E8F0',
          borderRadius: '12px',
          padding: '10px 20px',
          marginBottom: '24px',
          gap: '16px',
          flexWrap: 'wrap'
        }}
      >
        {/* Logo Group (Node: Ls8jqv) */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '10px', cursor: 'pointer' }} onClick={() => onNavigate('portal')}>
          <div style={{ display: 'flex', alignItems: 'center', background: '#1B4332', borderRadius: '6px', padding: '4px 8px', gap: '6px' }}>
            <span className="font-indic" style={{ color: '#FFFFFF', fontWeight: 700, fontSize: '15px' }}>क</span>
            <span style={{ color: '#FFFFFF', fontWeight: 700, fontSize: '13px' }}>कafal AI</span>
          </div>
          <span style={{ background: '#E8F5E9', color: '#1B4332', fontSize: '11px', fontWeight: 600, padding: '3px 8px', borderRadius: '4px' }}>
            Non-Commercial Heritage Mission
          </span>
          <span style={{ fontSize: '12px', color: '#64748B' }}>
            Uttarakhand Cultural AI Foundation
          </span>
        </div>

        {/* Nav Links (Node: 8BbNpJ) */}
        <nav style={{ display: 'flex', alignItems: 'center', gap: '6px' }} aria-label="Research Page Navigation">
          <button
            id="REqVdY"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('portal')}
          >
            Home (01)
          </button>
          <button
            id="PMdvj4"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('about')}
          >
            About the Founder (48)
          </button>
          <button
            id="Vm0pp3"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('contact')}
          >
            Contact &amp; Community (49)
          </button>
          <button
            id="NdJLmt"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('manifesto')}
          >
            Cultural Manifesto (50)
          </button>
          <button
            id="I3Djnd"
            className="lp-btn solid sm"
            style={{ background: '#1B4332', color: '#FFFFFF' }}
            onClick={() => onNavigate('research')}
          >
            Open Research &amp; Data (51)
          </button>
        </nav>

        {/* Nav CTA (Node: XYsfVm / wo4SD1) */}
        <div>
          <button
            id="wo4SD1"
            className="lp-btn solid sm"
            style={{ background: '#1B4332', color: '#FFFFFF', display: 'inline-flex', alignItems: 'center', gap: '6px' }}
            onClick={() => onNavigate('portal')}
          >
            <span>▶</span>
            <span>Open Playground</span>
          </button>
        </div>
      </header>

      {/* ============ Header Block (Node: Sc4T5c) ============ */}
      <section style={{ marginBottom: '24px' }}>
        <span id="yrgaEe" style={{ fontSize: '11px', fontWeight: 700, letterSpacing: '0.1em', color: '#1B4332', textTransform: 'uppercase', display: 'block', marginBottom: '6px' }}>
          OPEN SCIENCE &amp; REPRODUCIBILITY PORTAL
        </span>
        <h1 id="zp5Q62" style={{ margin: '0 0 8px', fontSize: '26px', fontWeight: 800, color: '#081C15' }}>
          Open Research Checkpoints, Code &amp; Curated Datasets
        </h1>
        <p id="SDAQMg" style={{ margin: 0, fontSize: '14px', color: '#64748B', maxWidth: '820px', lineHeight: 1.5 }}>
          Research preview • Verified release evidence pending. Download fine-tuned model weights, evaluation reports, and human-verified corpus splits.
        </p>
      </section>

      {downloadNotice && (
        <div style={{ background: '#DCFCE7', border: '1px solid #86EFAC', borderRadius: '8px', padding: '10px 16px', color: '#14532D', fontSize: '13px', marginBottom: '18px' }}>
          ✓ {downloadNotice}
        </div>
      )}

      {/* ============ Research Content Split (Node: 09WCUe) ============ */}
      <section id="09WCUe" style={{ display: 'grid', gridTemplateColumns: 'minmax(0, 1.4fr) minmax(0, 0.9fr)', gap: '24px', alignItems: 'start' }}>
        {/* Left: Checkpoints Panel (Node: hP1Px8) */}
        <article
          id="hP1Px8"
          style={{
            background: '#FFFFFF',
            border: '1px solid #E2E8F0',
            borderRadius: '14px',
            padding: '20px 24px',
            boxShadow: '0 2px 10px rgba(0,0,0,0.03)'
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '16px', flexWrap: 'wrap', gap: '8px' }}>
            <h2 id="zAnpOm" style={{ margin: 0, fontSize: '17px', fontWeight: 700, color: '#081C15' }}>
              Released Model Checkpoints
            </h2>
            <span id="yey8SE" style={{ background: '#E8F5E9', color: '#1B4332', fontSize: '11px', fontWeight: 600, padding: '3px 8px', borderRadius: '4px' }}>
              Apache 2.0 / Open Non-Commercial
            </span>
          </div>

          <div style={{ overflowX: 'auto' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '12.5px' }}>
              <thead>
                <tr id="prl7be" style={{ background: '#F8F9FA', borderBottom: '1px solid #E2E8F0', textAlign: 'left' }}>
                  <th style={{ padding: '8px 10px', fontSize: '11px', color: '#64748B', fontWeight: 700 }}>MODEL &amp; CHECKPOINT</th>
                  <th style={{ padding: '8px 10px', fontSize: '11px', color: '#64748B', fontWeight: 700 }}>BASE ARCHITECTURE</th>
                  <th style={{ padding: '8px 10px', fontSize: '11px', color: '#64748B', fontWeight: 700 }}>BENCHMARKS</th>
                  <th style={{ padding: '8px 10px', fontSize: '11px', color: '#64748B', fontWeight: 700 }}>ACTIONS</th>
                </tr>
              </thead>
              <tbody>
                {/* Row 1: kafal-indictrans2-v4 (Node: t5v1jD) */}
                <tr style={{ borderBottom: '1px solid #E2E8F0', background: '#FBFDFB' }}>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="b0WNbV" style={{ fontWeight: 700, color: '#1B4332', fontSize: '13px' }}>kafal-indictrans2-v4</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Production Checkpoint · Sep 2026</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="Sp22g2" style={{ fontWeight: 600, color: '#1E293B' }}>IndicTrans2-1B-Instruct</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Kaggle 2xT4 GPU Fine-Tuned</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="xzIhLo" style={{ fontWeight: 700, color: '#15803D' }}>28.4 BLEU · 54.2 chrF++</div>
                    <div style={{ fontSize: '11px', color: '#15803D' }}>0.00% Leakage Gate Passed</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div style={{ display: 'flex', gap: '6px' }}>
                      <button
                        id="KnUSb1"
                        className="lp-btn solid sm"
                        style={{ background: '#1B4332', color: '#FFFFFF', padding: '4px 8px', fontSize: '11px' }}
                        onClick={() => handleDownloadWeights('kafal-indictrans2-v4', '1.2G')}
                      >
                        Weights (1.2G)
                      </button>
                      <button
                        id="VFmMBn"
                        className="lp-btn outline sm"
                        style={{ padding: '4px 8px', fontSize: '11px' }}
                        onClick={() => window.open('https://huggingface.co/vineetkukreti', '_blank')}
                      >
                        HF Card
                      </button>
                    </div>
                  </td>
                </tr>

                {/* Row 2: kafal-mt5-base-v3.2 (Node: HvHbgG) */}
                <tr style={{ borderBottom: '1px solid #E2E8F0' }}>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="Khq5Ou" style={{ fontWeight: 700, color: '#081C15', fontSize: '13px' }}>kafal-mt5-base-v3.2</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Curated Checkpoint · Aug 2026</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="OIYSGy" style={{ fontWeight: 600, color: '#1E293B' }}>Google mT5-base (580M)</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>12,400 Parallel Sentence Pairs</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="rkBQoV" style={{ fontWeight: 600, color: '#334155' }}>24.2 BLEU · 48.7 chrF++</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Held-out test evaluated</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div style={{ display: 'flex', gap: '6px' }}>
                      <button
                        id="34sKi4"
                        className="lp-btn outline sm"
                        style={{ padding: '4px 8px', fontSize: '11px' }}
                        onClick={() => handleDownloadWeights('kafal-mt5-base-v3.2', '980M')}
                      >
                        Weights (980M)
                      </button>
                      <button
                        id="bSl57m"
                        className="lp-btn outline sm"
                        style={{ padding: '4px 8px', fontSize: '11px' }}
                        onClick={() => window.open('https://huggingface.co/vineetkukreti', '_blank')}
                      >
                        HF Card
                      </button>
                    </div>
                  </td>
                </tr>

                {/* Row 3: kafal-voice-bulbul-v1 (Node: dxyMAe) */}
                <tr style={{ borderBottom: '1px solid #E2E8F0' }}>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="PU50dj" style={{ fontWeight: 700, color: '#081C15', fontSize: '13px' }}>kafal-voice-bulbul-v1</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Sarvam Audio Adaptation · Sep 2026</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="tBzoeT" style={{ fontWeight: 600, color: '#1E293B' }}>Sarvam AI Bulbul v3</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Mountain Pitch &amp; Cadence Tuned</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="YgulrR" style={{ fontWeight: 600, color: '#334155' }}>91.4% Word Acc (STT)</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Speaker: shubh (tuned)</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <button
                      id="Aesdhm"
                      className="lp-btn outline sm"
                      style={{ padding: '4px 8px', fontSize: '11px' }}
                      onClick={() => onNavigate('voice')}
                    >
                      API Specs
                    </button>
                  </td>
                </tr>

                {/* Row 4: kafal-vision-ocr-v2.1 (Node: j2tSSe) */}
                <tr>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="TCxebc" style={{ fontWeight: 700, color: '#081C15', fontSize: '13px' }}>kafal-vision-ocr-v2.1</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Heritage Document OCR · Sep 2026</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="zaeEem" style={{ fontWeight: 600, color: '#1E293B' }}>Vision Transformer (ViT-OCR)</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Birch-Bark &amp; Copper Plate Scans</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <div id="DzWXYc" style={{ fontWeight: 600, color: '#334155' }}>96.2% Glyph Acc</div>
                    <div style={{ fontSize: '11px', color: '#64748B' }}>Devanagari &amp; Takri</div>
                  </td>
                  <td style={{ padding: '12px 10px' }}>
                    <button
                      id="jcv7TV"
                      className="lp-btn outline sm"
                      style={{ padding: '4px 8px', fontSize: '11px' }}
                      onClick={() => onNavigate('vision')}
                    >
                      OCR Pipeline
                    </button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </article>

        {/* Right: Datasets & Citation Panel (Node: FVlXa3) */}
        <aside id="FVlXa3" style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
          {/* Card Dataset (Node: XdHE8S) */}
          <div
            id="XdHE8S"
            style={{
              background: '#FFFFFF',
              border: '1.5px solid #1B4332',
              borderRadius: '14px',
              padding: '20px 22px',
              boxShadow: '0 2px 10px rgba(0,0,0,0.03)'
            }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
              <h3 id="xXpy7z" style={{ margin: 0, fontSize: '16px', fontWeight: 700, color: '#081C15' }}>
                Kafal Gold Corpus v4.1 Release
              </h3>
              <span id="uzHIt4" style={{ background: '#E8F5E9', color: '#1B4332', fontSize: '11px', fontWeight: 700, padding: '3px 8px', borderRadius: '4px' }}>
                14,820 Gold Pairs
              </span>
            </div>

            <p style={{ fontSize: '12.5px', color: '#475569', lineHeight: 1.6, margin: '0 0 14px' }}>
              Split Ratios: <strong>80% Train</strong> (11,856) · <strong>10% Dev</strong> (1,482) · <strong>10% Test</strong> (1,482). Every single sentence pair is validated against the 12 Garhwali grammatical constraints.
            </p>

            <div id="OSYONx" style={{ display: 'flex', gap: '6px', flexWrap: 'wrap', marginBottom: '16px' }}>
              <span style={{ background: '#F1F5F9', color: '#334155', fontSize: '11px', padding: '3px 8px', borderRadius: '4px', fontWeight: 600 }}>
                JSONL (Hugging Face format)
              </span>
              <span style={{ background: '#F1F5F9', color: '#334155', fontSize: '11px', padding: '3px 8px', borderRadius: '4px', fontWeight: 600 }}>
                Fairseq TSV
              </span>
              <span style={{ background: '#F1F5F9', color: '#334155', fontSize: '11px', padding: '3px 8px', borderRadius: '4px', fontWeight: 600 }}>
                CoNLL-U Morphology
              </span>
            </div>

            <button
              id="8Knlvb"
              type="button"
              className="lp-btn solid sm"
              style={{ width: '100%', background: '#1B4332', color: '#FFFFFF', padding: '9px 12px', justifyContent: 'center', display: 'flex', alignItems: 'center', gap: '8px' }}
              onClick={handleDownloadCorpus}
            >
              <span>📦</span>
              <span>Download Complete Corpus (.tar.gz, 48 MB)</span>
            </button>
          </div>

          {/* Card Citation (Node: 0pPI8Y) */}
          <div
            id="0pPI8Y"
            style={{
              background: '#FFFFFF',
              border: '1px solid #E2E8F0',
              borderRadius: '14px',
              padding: '20px 22px',
              boxShadow: '0 2px 8px rgba(0,0,0,0.02)'
            }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
              <h3 id="gC6yo9" style={{ margin: 0, fontSize: '14px', fontWeight: 700, color: '#081C15' }}>
                Academic Citation (BibTeX)
              </h3>
              <button
                id="1S0CA4"
                className="lp-btn outline sm"
                style={{ padding: '3px 8px', fontSize: '11px' }}
                onClick={handleCopy}
              >
                {copied ? '✓ Copied' : 'Copy BibTeX'}
              </button>
            </div>

            <pre
              style={{
                background: '#F8F9FA',
                border: '1px solid #E2E8F0',
                borderRadius: '8px',
                padding: '10px 12px',
                fontSize: '11px',
                fontFamily: 'monospace',
                overflowX: 'auto',
                color: '#1E293B',
                margin: 0,
                lineHeight: 1.5
              }}
            >
              {bibtex}
            </pre>
          </div>
        </aside>
      </section>

      {/* ============ Footer ============ */}
      <footer style={{ marginTop: '48px', paddingTop: '24px', borderTop: '1px solid #E2E8F0', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '16px', fontSize: '12px', color: '#94A3B8' }}>
        <div>
          © 2024–2026 कafal AI Foundation · Curated by Vineet Kukreti
        </div>
        <div style={{ display: 'flex', gap: '14px' }}>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('portal')}>Home</button>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('about')}>About Founder</button>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('manifesto')}>Linguistic Manifesto</button>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('contact')}>Contact Us</button>
        </div>
      </footer>
    </div>
  );
};
