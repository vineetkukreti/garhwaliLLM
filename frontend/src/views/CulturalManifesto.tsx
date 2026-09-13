import React, { useState } from 'react';
import { Route } from '../types';

interface Props {
  onNavigate: (route: Route) => void;
}

export const CulturalManifesto: React.FC<Props> = ({ onNavigate }) => {
  const [downloadNotice, setDownloadNotice] = useState<string | null>(null);

  const handleDownloadPDF = () => {
    setDownloadNotice('Linguistic Specification PDF (Chatak 1959 Guardrails) download initiated.');
    const blob = new Blob(
      [
        'Kafal AI — Central Pahadi Linguistic Specification & Dialect Heritage Guide\n\n' +
        'Tenet 1: Retroflex ळ (U+0933) Enforcement\n' +
        'Tenet 2: Copula Concord (छौ vs छ vs छन)\n' +
        'Tenet 3: Dative तैं vs Genitive कु Differentiation\n' +
        'Tenet 4: Elder Oral Heritage Sovereignty\n' +
        'Tenet 5: Double-Blind Human Adjudication for Gold Splits\n\n' +
        'Dialect Atlas: Srinagariya, Salani, Tehri, Badhani, Kumaoni, Jaunsari\n' +
        'Rhythms & Meters: Jagar (4/4, 6/8 Hurka), Mangal Geet, Chhopati, Khuded'
      ],
      { type: 'text/plain' }
    );
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'Kafal_AI_Linguistic_Specification.txt';
    a.click();
    URL.revokeObjectURL(url);
    setTimeout(() => setDownloadNotice(null), 4000);
  };

  return (
    <div className="public-page-container" style={{ maxWidth: '1440px', margin: '0 auto', padding: '18px 28px 80px' }}>
      {/* ============ Public Header (Node: sizdiZ) ============ */}
      <header
        id="sizdiZ"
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
        {/* Logo Group (Node: pbe76E) */}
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

        {/* Nav Links (Node: E5AgFX) */}
        <nav style={{ display: 'flex', alignItems: 'center', gap: '6px' }} aria-label="Manifesto Page Navigation">
          <button
            id="4FiBiI"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('portal')}
          >
            Home (01)
          </button>
          <button
            id="E6BKJb"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('about')}
          >
            About the Founder (48)
          </button>
          <button
            id="JZFb6a"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('contact')}
          >
            Contact &amp; Community (49)
          </button>
          <button
            id="VlA8ST"
            className="lp-btn solid sm"
            style={{ background: '#1B4332', color: '#FFFFFF' }}
            onClick={() => onNavigate('manifesto')}
          >
            Cultural Manifesto (50)
          </button>
          <button
            id="STTAiC"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('research')}
          >
            Open Research &amp; Data (51)
          </button>
        </nav>

        {/* Nav CTA (Node: AqQQKm / JorPxv) */}
        <div>
          <button
            id="JorPxv"
            className="lp-btn solid sm"
            style={{ background: '#1B4332', color: '#FFFFFF', display: 'inline-flex', alignItems: 'center', gap: '6px' }}
            onClick={() => onNavigate('portal')}
          >
            <span>▶</span>
            <span>Open Playground</span>
          </button>
        </div>
      </header>

      {/* ============ Header Block (Node: OEpffc) ============ */}
      <section style={{ marginBottom: '24px' }}>
        <span id="lism5U" style={{ fontSize: '11px', fontWeight: 700, letterSpacing: '0.1em', color: '#1B4332', textTransform: 'uppercase', display: 'block', marginBottom: '6px' }}>
          ETHICAL AI &amp; LINGUISTIC SOVEREIGNTY
        </span>
        <h1 id="HyIHDX" style={{ margin: '0 0 8px', fontSize: '26px', fontWeight: 800, color: '#081C15' }}>
          The Kafal Cultural AI Manifesto &amp; Dialect Heritage Guide
        </h1>
        <p id="FZVgPY" style={{ margin: 0, fontSize: '14px', color: '#64748B', maxWidth: '820px', lineHeight: 1.5 }}>
          Our ethical charter to prevent Hindi language drift, protect ancestral oral wisdom, and celebrate Himalayan linguistic richness.
        </p>
      </section>

      {downloadNotice && (
        <div style={{ background: '#DCFCE7', border: '1px solid #86EFAC', borderRadius: '8px', padding: '10px 16px', color: '#14532D', fontSize: '13px', marginBottom: '18px' }}>
          ✓ {downloadNotice}
        </div>
      )}

      {/* ============ Manifesto 3-Column Grid (Node: Q8N5EZ) ============ */}
      <section id="Q8N5EZ" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(340px, 1fr))', gap: '20px', alignItems: 'start' }}>
        {/* Column 1: The 5 Linguistic Principles (Node: o9EQ16) */}
        <article
          id="o9EQ16"
          style={{
            background: '#FFFFFF',
            border: '1px solid #E2E8F0',
            borderRadius: '14px',
            padding: '20px 22px',
            boxShadow: '0 2px 10px rgba(0,0,0,0.02)',
            display: 'flex',
            flexDirection: 'column',
            gap: '14px'
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid #E2E8F0', paddingBottom: '10px' }}>
            <h2 id="9DmuKT" style={{ margin: 0, fontSize: '16px', fontWeight: 700, color: '#081C15' }}>
              The 5 Linguistic Principles
            </h2>
            <span id="1MDdhe" style={{ background: '#E8F5E9', color: '#1B4332', fontSize: '11px', fontWeight: 600, padding: '3px 8px', borderRadius: '4px' }}>
              Chatak Standard
            </span>
          </div>

          {/* Principle 1 */}
          <div style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 className="font-indic" style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
              1. Authentic Retroflex 'ळ' (U+0933)
            </h4>
            <p className="font-indic" style={{ margin: 0, fontSize: '12px', color: '#475569', lineHeight: 1.6 }}>
              No lazy substitution with Hindi 'ल'. Intervocalic 'ळ' is non-negotiable for Garhwali phonological fidelity.
            </p>
          </div>

          {/* Principle 2 */}
          <div style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
              2. Aspectual Copula Concord
            </h4>
            <p className="font-indic" style={{ margin: 0, fontSize: '12px', color: '#475569', lineHeight: 1.6 }}>
              Past copula 'छौ' vs present 'छ' vs plural/honorific 'छन' must be strictly preserved to prevent temporal drift.
            </p>
          </div>

          {/* Principle 3 */}
          <div style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 className="font-indic" style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
              3. Native Dative 'तैं' Preservation
            </h4>
            <p className="font-indic" style={{ margin: 0, fontSize: '12px', color: '#475569', lineHeight: 1.6 }}>
              Animate dative postposition 'तैं' must never be replaced by Hindi 'को'. Retain 'कु' strictly for genitive possession.
            </p>
          </div>

          {/* Principle 4 */}
          <div style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
              4. Elder Sovereignty &amp; Free Access
            </h4>
            <p style={{ margin: 0, fontSize: '12px', color: '#475569', lineHeight: 1.55 }}>
              Oral stories donated by village elders belong to the cultural commons of Uttarakhand and will never be monetized.
            </p>
          </div>

          {/* Principle 5 */}
          <div style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
              5. Human-Governed Gold Splits
            </h4>
            <p style={{ margin: 0, fontSize: '12px', color: '#475569', lineHeight: 1.55 }}>
              No synthetic sentence enters release checkpoints without double-blind native speaker verification.
            </p>
          </div>
        </article>

        {/* Column 2: Uttarakhand Dialect Atlas (Node: vpr2Ag) */}
        <article
          id="vpr2Ag"
          style={{
            background: '#FFFFFF',
            border: '1px solid #E2E8F0',
            borderRadius: '14px',
            padding: '20px 22px',
            boxShadow: '0 2px 10px rgba(0,0,0,0.02)',
            display: 'flex',
            flexDirection: 'column',
            gap: '12px'
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid #E2E8F0', paddingBottom: '10px' }}>
            <h2 id="y73P5K" style={{ margin: 0, fontSize: '16px', fontWeight: 700, color: '#081C15' }}>
              Uttarakhand Dialect Atlas
            </h2>
            <span id="HqrKQU" style={{ background: '#E8F5E9', color: '#1B4332', fontSize: '11px', fontWeight: 600, padding: '3px 8px', borderRadius: '4px' }}>
              6 Dialects Tracked
            </span>
          </div>

          {/* Srinagariya */}
          <div id="AU0n7H" style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 style={{ margin: '0 0 4px', fontSize: '13px', color: '#081C15', fontWeight: 700 }}>
              Srinagariya (Historical Central Standard)
            </h4>
            <p style={{ margin: 0, fontSize: '11.5px', color: '#64748B', lineHeight: 1.5 }}>
              Court standard of the Garhwal Kingdom. Dr. Chatak (1959) reference paradigm.
            </p>
          </div>

          {/* Salani */}
          <div id="kV2ZC4" style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 style={{ margin: '0 0 4px', fontSize: '13px', color: '#081C15', fontWeight: 700 }}>
              Salani (Southern Pauri Garhwal)
            </h4>
            <p style={{ margin: 0, fontSize: '11.5px', color: '#64748B', lineHeight: 1.5 }}>
              Rich in folk ballads and agriculture vocabulary. Distinct past auxiliary forms.
            </p>
          </div>

          {/* Tehri */}
          <div id="WX5w60" style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 style={{ margin: '0 0 4px', fontSize: '13px', color: '#081C15', fontWeight: 700 }}>
              Tehri / Gangapariya
            </h4>
            <p style={{ margin: 0, fontSize: '11.5px', color: '#64748B', lineHeight: 1.5 }}>
              Spoken across Bhagirathi valley; characterized by elongated cadence and melodic pitch.
            </p>
          </div>

          {/* Badhani */}
          <div id="wKCaVZ" style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 style={{ margin: '0 0 4px', fontSize: '13px', color: '#081C15', fontWeight: 700 }}>
              Badhani &amp; Chamoli Mountain Dialects
            </h4>
            <p style={{ margin: 0, fontSize: '11.5px', color: '#64748B', lineHeight: 1.5 }}>
              High-altitude pastoral lexicon; alpine botanical and shepherd terminology.
            </p>
          </div>

          {/* Kumaoni & Jaunsari */}
          <div id="qG1n4W" style={{ background: '#E8F5E9', border: '1px solid #A7F3D0', borderRadius: '8px', padding: '10px 12px' }}>
            <h4 style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
              Kumaoni &amp; Jaunsari (Expansion Roadmap)
            </h4>
            <p className="font-indic" style={{ margin: 0, fontSize: '11.5px', color: '#166534', lineHeight: 1.6 }}>
              Parallel dataset curation underway for कafal AI v5 foundation release.
            </p>
          </div>
        </article>

        {/* Column 3: Sacred Meters & Folk Song Rhythms (Node: ibCjgX) */}
        <article
          id="ibCjgX"
          style={{
            background: '#FFFFFF',
            border: '1px solid #E2E8F0',
            borderRadius: '14px',
            padding: '20px 22px',
            boxShadow: '0 2px 10px rgba(0,0,0,0.02)',
            display: 'flex',
            flexDirection: 'column',
            justifyContent: 'space-between',
            gap: '12px'
          }}
        >
          <div>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid #E2E8F0', paddingBottom: '10px', marginBottom: '12px' }}>
              <h2 id="xNZLSz" style={{ margin: 0, fontSize: '16px', fontWeight: 700, color: '#081C15' }}>
                Sacred Meters &amp; Folk Song Rhythms
              </h2>
              <span id="9s4LUf" style={{ background: '#E8F5E9', color: '#1B4332', fontSize: '11px', fontWeight: 600, padding: '3px 8px', borderRadius: '4px' }}>
                Ethnomusicology AI
              </span>
            </div>

            <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
              {/* Jagar */}
              <div id="EjNjnQ" style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
                <h4 className="font-indic" style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
                  Jagar (जागर) - Spirit Invocations
                </h4>
                <p style={{ margin: 0, fontSize: '11.5px', color: '#64748B', lineHeight: 1.5 }}>
                  Oral epics sung by Jagaris invoking mountain deities (Gorakhnath, Nanda Devi, Golu Devta). Hurka beat rhythm 4/4 and 6/8.
                </p>
              </div>

              {/* Mangal */}
              <div id="VghbM4" style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
                <h4 className="font-indic" style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
                  Mangal Geet (मांगळ) - Ceremonial Blessings
                </h4>
                <p style={{ margin: 0, fontSize: '11.5px', color: '#64748B', lineHeight: 1.5 }}>
                  Sung by women elders during sacred rites and weddings. Solemn, slow-tempo auspicious meter.
                </p>
              </div>

              {/* Chhopati */}
              <div id="xUCjJZ" style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
                <h4 className="font-indic" style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
                  Chhopati (छोपती) - Hillside Duets
                </h4>
                <p style={{ margin: 0, fontSize: '11.5px', color: '#64748B', lineHeight: 1.5 }}>
                  Rhyming couplets of wit, love, and seasonal work exchanged across terrace fields.
                </p>
              </div>

              {/* Khuded */}
              <div id="tRNQOV" style={{ background: '#F8F9FA', borderRadius: '8px', padding: '10px 12px' }}>
                <h4 className="font-indic" style={{ margin: '0 0 4px', fontSize: '13px', color: '#1B4332', fontWeight: 700 }}>
                  Khuded (खुदेड़) - Songs of Distance &amp; Longing
                </h4>
                <p className="font-indic" style={{ margin: 0, fontSize: '11.5px', color: '#64748B', lineHeight: 1.6 }}>
                  Expressing nostalgia (खुदेड़) for mountain homes, childhood streams, and wild Kafal berries.
                </p>
              </div>
            </div>
          </div>

          {/* Download PDF Button (Node: P1xpLI) */}
          <button
            id="P1xpLI"
            type="button"
            className="lp-btn solid sm"
            style={{
              width: '100%',
              background: '#1B4332',
              color: '#FFFFFF',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              gap: '8px',
              padding: '10px',
              marginTop: '10px'
            }}
            onClick={handleDownloadPDF}
          >
            <span>📖</span>
            <span>Read Linguistic Specification (PDF)</span>
          </button>
        </article>
      </section>

      {/* ============ Footer ============ */}
      <footer style={{ marginTop: '48px', paddingTop: '24px', borderTop: '1px solid #E2E8F0', display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '16px', fontSize: '12px', color: '#94A3B8' }}>
        <div>
          © 2024–2026 कafal AI Foundation · Curated by Vineet Kukreti
        </div>
        <div style={{ display: 'flex', gap: '14px' }}>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('portal')}>Home</button>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('about')}>About Founder</button>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('contact')}>Contact Us</button>
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('research')}>Open Datasets</button>
        </div>
      </footer>
    </div>
  );
};
