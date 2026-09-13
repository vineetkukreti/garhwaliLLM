import React, { useState } from 'react';
import { Route } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';

interface Props {
  onNavigate: (route: Route) => void;
}

export const AboutFounder: React.FC<Props> = ({ onNavigate }) => {
  const [downloadNotice, setDownloadNotice] = useState<string | null>(null);

  const handleDownloadCV = () => {
    setDownloadNotice('Research Curriculum Vitae (PDF) generated. Download initiated.');
    // Create simulated file download
    const blob = new Blob(
      [
        'Vineet Kukreti — Curriculum Vitae\nLead AI Researcher & Founder, Kafal AI\nEducation: BITS Pilani WILP (M.Tech), Graphic Era University (B.Tech)\nSpecialization: Low-Resource Neural Machine Translation & Himalayan Ethnomusicology\nGitHub: github.com/vineetkukreti/garhwaliLLM\nHugging Face: huggingface.co/vineetkukreti'
      ],
      { type: 'text/plain' }
    );
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'Vineet_Kukreti_Research_CV.txt';
    a.click();
    URL.revokeObjectURL(url);
    setTimeout(() => setDownloadNotice(null), 4000);
  };

  return (
    <div className="public-page-container" style={{ maxWidth: '1440px', margin: '0 auto', padding: '18px 28px 80px' }}>
      {/* ============ Public Header (Node: saDwGF) ============ */}
      <header
        id="saDwGF"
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
        {/* Logo Group (Node: DsFfzG) */}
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

        {/* Nav Links (Node: UfvDmA) */}
        <nav style={{ display: 'flex', alignItems: 'center', gap: '6px' }} aria-label="Founder Page Navigation">
          <button
            id="BldGXC"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('portal')}
          >
            Home (01)
          </button>
          <button
            id="YVWVJ6"
            className="lp-btn solid sm"
            style={{ background: '#1B4332', color: '#FFFFFF' }}
            onClick={() => onNavigate('about')}
          >
            About the Founder (48)
          </button>
          <button
            id="bI3RtD"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('contact')}
          >
            Contact &amp; Community (49)
          </button>
          <button
            id="mGiJfr"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('manifesto')}
          >
            Cultural Manifesto (50)
          </button>
          <button
            id="PEK5xy"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('research')}
          >
            Open Research &amp; Data (51)
          </button>
        </nav>

        {/* Nav CTA (Node: 71dRPG / NULsb3) */}
        <div>
          <button
            id="NULsb3"
            className="lp-btn solid sm"
            style={{ background: '#1B4332', color: '#FFFFFF', display: 'inline-flex', alignItems: 'center', gap: '6px' }}
            onClick={() => onNavigate('portal')}
          >
            <span>▶</span>
            <span>Open Playground</span>
          </button>
        </div>
      </header>

      {/* ============ Header Block (Node: lOQkEi) ============ */}
      <section style={{ marginBottom: '24px' }}>
        <span id="TiFNPa" style={{ fontSize: '11px', fontWeight: 700, letterSpacing: '0.1em', color: '#1B4332', textTransform: 'uppercase', display: 'block', marginBottom: '6px' }}>
          FOUNDER STORY &amp; NON-COMMERCIAL PLEDGE
        </span>
        <h1 id="dB8DjF" style={{ margin: '0 0 8px', fontSize: '26px', fontWeight: 800, color: '#081C15' }}>
          About the Founder: Vineet Kukreti &amp; The कafal AI Mission
        </h1>
        <p id="pxJHso" style={{ margin: 0, fontSize: '14px', color: '#64748B', maxWidth: '820px', lineHeight: 1.5 }}>
          A dedicated research initiative to give Uttarakhand's languages, mountain voices, and sacred songs an enduring digital voice.
        </p>
      </section>

      {downloadNotice && (
        <div style={{ background: '#DCFCE7', border: '1px solid #86EFAC', borderRadius: '8px', padding: '10px 16px', color: '#14532D', fontSize: '13px', marginBottom: '18px' }}>
          ✓ {downloadNotice}
        </div>
      )}

      {/* ============ Top Profile Row (Node: 0gmyIg) ============ */}
      <section style={{ display: 'grid', gridTemplateColumns: 'minmax(360px, 420px) minmax(0, 1fr)', gap: '20px', marginBottom: '24px' }}>
        {/* Founder Bio Card (Node: ejwGP4) */}
        <article
          id="ejwGP4"
          style={{
            background: '#FFFFFF',
            border: '1px solid #E2E8F0',
            borderRadius: '14px',
            padding: '22px 24px',
            boxShadow: '0 2px 10px rgba(0,0,0,0.03)',
            display: 'flex',
            flexDirection: 'column',
            gap: '16px'
          }}
        >
          {/* Bio Header */}
          <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
            <div style={{ width: '48px', height: '48px', borderRadius: '10px', background: '#1B4332', color: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '20px', fontWeight: 700 }}>
              VK
            </div>
            <div>
              <h2 id="kgTVta" style={{ margin: '0 0 2px', fontSize: '19px', color: '#081C15', fontWeight: 800 }}>Vineet Kukreti</h2>
              <span id="KgUKy6" style={{ fontSize: '13px', fontWeight: 600, color: '#1B4332', display: 'block' }}>AI Researcher &amp; Founder</span>
              <span id="hEibXk" style={{ fontSize: '11.5px', color: '#64748B' }}>Himalayan Roots: Pauri &amp; Tehri Garhwal</span>
            </div>
          </div>

          {/* Credentials Box (Node: Jce33n) */}
          <div
            id="Jce33n"
            style={{
              background: '#F8F9FA',
              border: '1px solid #E2E8F0',
              borderRadius: '8px',
              padding: '12px 14px',
              fontSize: '12px',
              lineHeight: 1.7,
              color: '#334155'
            }}
          >
            <div>• <strong>Background:</strong> BITS Pilani WILP M.Tech · Low-Resource NLP</div>
            <div>• <strong>Focus:</strong> Neural MT, Ethnomusicology &amp; Himalayan Heritage AI</div>
            <div>• <strong>Compute:</strong> Kaggle Dual-T4 GPU Cluster &amp; IndicTrans2 Fine-Tuning</div>
            <div>• <strong>Linguistic Standards:</strong> Dr. Govind Chatak (1959) &amp; CIIL Mysore</div>
          </div>

          {/* Channels & Research Profiles (Node: 32RBKC) */}
          <div>
            <span id="32RBKC" style={{ fontSize: '12px', fontWeight: 700, color: '#081C15', display: 'block', marginBottom: '8px' }}>
              Channels &amp; Research Profiles:
            </span>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '6px', fontSize: '12px', color: '#334155' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <span style={{ color: '#1B4332' }}>🗄</span>
                <span>Hugging Face: <strong>@vineetkukreti</strong> (Open Checkpoints)</span>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <span style={{ color: '#1B4332' }}>⚡</span>
                <span>Kaggle: <strong>vineetkukreti</strong> (indictrans2-gbm-v4)</span>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <span style={{ color: '#1B4332' }}>📖</span>
                <span>GitHub: <strong>@vineetkukreti/garhwaliLLM</strong></span>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <span style={{ color: '#1B4332' }}>✉</span>
                <span style={{ fontWeight: 600, color: '#1B4332' }}>Email: vineet@kafal.ai</span>
              </div>
            </div>
          </div>

          {/* Download CV CTA (Node: XWQONW) */}
          <button
            id="XWQONW"
            type="button"
            className="lp-btn outline sm"
            style={{ width: '100%', justifyContent: 'center', display: 'flex', alignItems: 'center', gap: '8px', padding: '9px 12px' }}
            onClick={handleDownloadCV}
          >
            <span>📥</span>
            <span>Download Research Curriculum Vitae</span>
          </button>
        </article>

        {/* Manifesto & Non-Commercial Pledge Card (Node: a7jd5F) */}
        <article
          id="a7jd5F"
          style={{
            background: '#FFFFFF',
            border: '1.5px solid #1B4332',
            borderRadius: '14px',
            padding: '24px 28px',
            boxShadow: '0 4px 20px rgba(27,67,50,0.06)',
            display: 'flex',
            flexDirection: 'column',
            justifyContent: 'space-between'
          }}
        >
          <div>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '14px', flexWrap: 'wrap', gap: '8px' }}>
              <h2 id="yZHtX0" style={{ margin: 0, fontSize: '18px', fontWeight: 800, color: '#081C15' }}>
                The Non-Commercial Cultural Pledge
              </h2>
              <span id="5iNnlX" style={{ background: '#E8F5E9', color: '#1B4332', fontSize: '11px', fontWeight: 700, padding: '4px 10px', borderRadius: '4px' }}>
                Public Heritage Sanctuary
              </span>
            </div>

            <p style={{ fontSize: '14px', lineHeight: 1.7, color: '#334155', margin: '0 0 14px' }}>
              “I did not build कafal AI as a commercial tech venture. I built it because our grandmothers’ folk ballads, sacred village Jagars, and everyday mountain sayings are slipping away with each passing generation. While major tech companies build tools for dominant global languages, our Central Pahadi heritage is left behind in the AI revolution.”
            </p>

            <p id="yGOF0T" style={{ fontSize: '13.5px', lineHeight: 1.65, color: '#475569', margin: '0 0 16px' }}>
              Kafal AI explores Garhwali–Hindi translation and cultural preservation through community contribution, independent linguistic review and reproducible evaluation. By uniting open weights, elder oral consent, and strict Chatak (1959) grammatical verification, we are establishing an open digital sanctuary where mountain languages flourish without paywalls or proprietary capture.
            </p>
          </div>

          {/* Proverb Box (Node: fBIBHF) */}
          <div
            id="fBIBHF"
            style={{
              background: '#E8F5E9',
              border: '1px solid #A7F3D0',
              borderRadius: '8px',
              padding: '12px 16px',
              display: 'flex',
              alignItems: 'center',
              gap: '12px'
            }}
          >
            <span style={{ fontSize: '18px' }}>✨</span>
            <span
              id="eFWffq"
              className="font-indic"
              style={{ fontSize: '13px', fontWeight: 600, color: '#1B4332', lineHeight: 1.6 }}
            >
              “काफल पाको मैल नी चाखो — Our mountain culture must not remain a fading memory, but become a living digital heritage for the next 100 years.”
            </span>
          </div>
        </article>
      </section>

      {/* ============ Pillars Row (Node: jEoB4Z) ============ */}
      <section id="jEoB4Z" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(280px, 1fr))', gap: '16px' }}>
        {/* Pillar 1 */}
        <div id="O3aEW7" style={{ background: '#FFFFFF', border: '1px solid #E2E8F0', borderRadius: '12px', padding: '18px 20px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
            <span>📖</span>
            <h3 style={{ margin: 0, fontSize: '15px', color: '#081C15', fontWeight: 700 }}>1. Scientific Rigor</h3>
          </div>
          <p style={{ margin: 0, fontSize: '12.5px', color: '#64748B', lineHeight: 1.55 }}>
            Adherence to Dr. Govind Chatak (1959) linguistic standards, strict 0.00% train/test split isolation, and verified release evidence.
          </p>
        </div>

        {/* Pillar 2 */}
        <div id="HsuUBE" style={{ background: '#FFFFFF', border: '1px solid #E2E8F0', borderRadius: '12px', padding: '18px 20px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
            <span>🎙</span>
            <h3 style={{ margin: 0, fontSize: '15px', color: '#081C15', fontWeight: 700 }}>2. Speech, Vision &amp; Cultural Scope</h3>
          </div>
          <p style={{ margin: 0, fontSize: '12.5px', color: '#64748B', lineHeight: 1.55 }}>
            Parallel advancement across Neural Text LLMs, Sarvam Speech STT/TTS for mountain voice, ancient manuscript vision OCR, and generative folk song composition.
          </p>
        </div>

        {/* Pillar 3 */}
        <div id="wNdKxb" style={{ background: '#FFFFFF', border: '1px solid #E2E8F0', borderRadius: '12px', padding: '18px 20px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
            <span>🧭</span>
            <h3 style={{ margin: 0, fontSize: '15px', color: '#081C15', fontWeight: 700 }}>3. Non-Commercial Trust</h3>
          </div>
          <p style={{ margin: 0, fontSize: '12.5px', color: '#64748B', lineHeight: 1.55 }}>
            No paywalls, no proprietary lock-in. Open checkpoints, open datasets, and open collaboration with universities (HNBGU, Graphic Era, BITS) across Uttarakhand.
          </p>
        </div>
      </section>

      {/* ============ Footer ============ */}
      <footer style={{ marginTop: '48px', paddingTop: '24px', borderTop: '1px solid #E2E8F0', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '16px', fontSize: '12px', color: '#94A3B8' }}>
        <div>
          © 2024–2026 कafal AI Foundation · Curated by Vineet Kukreti
        </div>
        <div style={{ display: 'flex', gap: '14px' }}>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('portal')}>Home</button>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('manifesto')}>Linguistic Manifesto</button>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('research')}>Open Datasets</button>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('contact')}>Contact Us</button>
        </div>
      </footer>
    </div>
  );
};
