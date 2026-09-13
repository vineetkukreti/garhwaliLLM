import React, { useState } from 'react';
import { Route } from '../types';

interface Props {
  onNavigate: (route: Route) => void;
}

const COLLABORATION_DOMAINS = [
  { id: 'academic', label: 'Academic / Ph.D. Research' },
  { id: 'elder_audio', label: 'Elder Audio Donation (STT)' },
  { id: 'manuscript', label: 'Manuscript / Aipan Art Scan' },
  { id: 'reviewer', label: 'Volunteer Linguist Reviewer' }
];

export const ContactUs: React.FC<Props> = ({ onNavigate }) => {
  const [selectedDomain, setSelectedDomain] = useState<string>('academic');
  const [fullName, setFullName] = useState<string>('Dr. Rajeshwar Semwal');
  const [email, setEmail] = useState<string>('r.semwal@hnbgu.ac.in');
  const [affiliation, setAffiliation] = useState<string>(
    'Department of Linguistics, HNB Garhwal University, Srinagar'
  );
  const [message, setMessage] = useState<string>(
    "We have 40 hours of recorded folk oral songs from Chamoli elders and would like to integrate them into कafal AI's STT corpus..."
  );
  const [consent, setConsent] = useState<boolean>(true);
  const [isSubmitted, setIsSubmitted] = useState<boolean>(false);
  const [submitting, setSubmitting] = useState<boolean>(false);
  const [receiptId, setReceiptId] = useState<string>('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!fullName.trim() || !email.trim() || !consent) return;

    setSubmitting(true);
    setTimeout(() => {
      setReceiptId(`KAFAL-INQ-${Math.floor(100000 + Math.random() * 900000)}`);
      setIsSubmitted(true);
      setSubmitting(false);
    }, 600);
  };

  return (
    <div className="public-page-container" style={{ maxWidth: '1440px', margin: '0 auto', padding: '18px 28px 80px' }}>
      {/* ============ Public Header (Node: 1OHNpl) ============ */}
      <header
        id="1OHNpl"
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
        {/* Logo Group (Node: pmUFul) */}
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

        {/* Nav Links (Node: Ai85BL) */}
        <nav style={{ display: 'flex', alignItems: 'center', gap: '6px' }} aria-label="Contact Page Navigation">
          <button
            id="DNRa0C"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('portal')}
          >
            Home (01)
          </button>
          <button
            id="0CPT5h"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('about')}
          >
            About the Founder (48)
          </button>
          <button
            id="yNbfBP"
            className="lp-btn solid sm"
            style={{ background: '#1B4332', color: '#FFFFFF' }}
            onClick={() => onNavigate('contact')}
          >
            Contact &amp; Community (49)
          </button>
          <button
            id="wCnXmx"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('manifesto')}
          >
            Cultural Manifesto (50)
          </button>
          <button
            id="Mepa3A"
            className="lp-btn quiet sm"
            onClick={() => onNavigate('research')}
          >
            Open Research &amp; Data (51)
          </button>
        </nav>

        {/* Nav CTA (Node: F1IpCE / 84jZhX) */}
        <div>
          <button
            id="84jZhX"
            className="lp-btn solid sm"
            style={{ background: '#1B4332', color: '#FFFFFF', display: 'inline-flex', alignItems: 'center', gap: '6px' }}
            onClick={() => onNavigate('portal')}
          >
            <span>▶</span>
            <span>Open Playground</span>
          </button>
        </div>
      </header>

      {/* ============ Header Block (Node: dCriZm) ============ */}
      <section style={{ marginBottom: '24px' }}>
        <span id="aYMGak" style={{ fontSize: '11px', fontWeight: 700, letterSpacing: '0.1em', color: '#1B4332', textTransform: 'uppercase', display: 'block', marginBottom: '6px' }}>
          COMMUNITY COLLABORATION &amp; INQUIRIES
        </span>
        <h1 id="MabJzL" style={{ margin: '0 0 8px', fontSize: '26px', fontWeight: 800, color: '#081C15' }}>
          Contact the कafal AI Initiative &amp; Vineet Kukreti
        </h1>
        <p id="sjVSUv" style={{ margin: 0, fontSize: '14px', color: '#64748B', maxWidth: '820px', lineHeight: 1.5 }}>
          Connect for academic collaborations, native speaker elder audio recordings, manuscript donations, or linguistic inquiries.
        </p>
      </section>

      {/* ============ Contact Split (Node: GdwTmz) ============ */}
      <section style={{ display: 'grid', gridTemplateColumns: 'minmax(0, 1.2fr) minmax(0, 0.8fr)', gap: '24px', alignItems: 'start' }}>
        {/* Contact Form Card (Node: u0xkgl) */}
        <article
          id="u0xkgl"
          style={{
            background: '#FFFFFF',
            border: '1px solid #E2E8F0',
            borderRadius: '14px',
            padding: '24px 28px',
            boxShadow: '0 2px 10px rgba(0,0,0,0.03)'
          }}
        >
          {isSubmitted ? (
            /* Success Receipt (Node: Shared · Success receipt / Public · Access request receipt) */
            <div style={{ textAlign: 'center', padding: '32px 16px' }}>
              <div style={{ width: '52px', height: '52px', borderRadius: '50%', background: '#DCFCE7', color: '#15803D', display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 16px', fontSize: '24px', fontWeight: 800 }}>
                ✓
              </div>
              <span style={{ fontSize: '11px', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.08em', color: '#1B4332', background: '#E8F5E9', padding: '4px 10px', borderRadius: '4px' }}>
                Receipt Reference: {receiptId}
              </span>
              <h3 style={{ margin: '14px 0 8px', fontSize: '20px', color: '#081C15', fontWeight: 800 }}>
                Collaboration Proposal Received
              </h3>
              <p style={{ margin: '0 auto 24px', fontSize: '14px', color: '#64748B', maxWidth: '480px', lineHeight: 1.6 }}>
                धन्यवाद! Thank you, <strong>{fullName}</strong>. Your proposal in <em>{COLLABORATION_DOMAINS.find(d => d.id === selectedDomain)?.label}</em> has been securely logged for the Himalayan Linguistic Archive. Vineet Kukreti or a senior researcher will respond to <strong>{email}</strong> within 48 hours.
              </p>

              <div style={{ display: 'flex', gap: '12px', justifyContent: 'center' }}>
                <button
                  id="Nd8km"
                  className="lp-btn solid sm"
                  style={{ background: '#1B4332', color: '#FFFFFF' }}
                  onClick={() => onNavigate('portal')}
                >
                  Return home
                </button>
                <button
                  className="lp-btn outline sm"
                  onClick={() => setIsSubmitted(false)}
                >
                  Submit another inquiry
                </button>
              </div>
            </div>
          ) : (
            <form onSubmit={handleSubmit}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '16px', flexWrap: 'wrap', gap: '8px' }}>
                <h2 id="OFvzzA" style={{ margin: 0, fontSize: '17px', fontWeight: 700, color: '#081C15' }}>
                  Send a Message or Propose a Collaboration
                </h2>
                <span id="9RiFvc" style={{ background: '#E8F5E9', color: '#1B4332', fontSize: '11px', fontWeight: 600, padding: '3px 8px', borderRadius: '4px' }}>
                  Direct to Vineet Kukreti
                </span>
              </div>

              {/* Inquiry Chips (Node: G1iOrU) */}
              <div style={{ marginBottom: '18px' }}>
                <label id="yo5Fxn" style={{ fontSize: '12px', fontWeight: 700, color: '#334155', display: 'block', marginBottom: '8px' }}>
                  Select Collaboration Domain:
                </label>
                <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
                  {COLLABORATION_DOMAINS.map(domain => {
                    const isSelected = selectedDomain === domain.id;
                    return (
                      <button
                        key={domain.id}
                        type="button"
                        style={{
                          background: isSelected ? '#1B4332' : '#F8F9FA',
                          color: isSelected ? '#FFFFFF' : '#334155',
                          border: `1px solid ${isSelected ? '#1B4332' : '#CBD5E1'}`,
                          borderRadius: '6px',
                          padding: '6px 12px',
                          fontSize: '12px',
                          fontWeight: isSelected ? 600 : 400,
                          cursor: 'pointer'
                        }}
                        onClick={() => setSelectedDomain(domain.id)}
                      >
                        {isSelected ? '● ' : ''}{domain.label}
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* Input Row 1: Name & Email */}
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: '14px', marginBottom: '14px' }}>
                <div id="lsvgnl">
                  <label htmlFor="contact-name" style={{ fontSize: '12px', fontWeight: 600, color: '#334155', display: 'block', marginBottom: '4px' }}>
                    Your Full Name *
                  </label>
                  <input
                    id="contact-name"
                    type="text"
                    required
                    value={fullName}
                    onChange={(e) => setFullName(e.target.value)}
                    placeholder="Dr. Rajeshwar Semwal"
                    style={{ width: '100%', padding: '9px 12px', borderRadius: '6px', border: '1px solid #CBD5E1', fontSize: '13px', boxSizing: 'border-box' }}
                  />
                </div>

                <div id="G7BiWY">
                  <label htmlFor="contact-email" style={{ fontSize: '12px', fontWeight: 600, color: '#334155', display: 'block', marginBottom: '4px' }}>
                    Email Address *
                  </label>
                  <input
                    id="contact-email"
                    type="email"
                    required
                    value={email}
                    onChange={(e) => setEmail(e.target.value)}
                    placeholder="r.semwal@hnbgu.ac.in"
                    style={{ width: '100%', padding: '9px 12px', borderRadius: '6px', border: '1px solid #CBD5E1', fontSize: '13px', boxSizing: 'border-box' }}
                  />
                </div>
              </div>

              {/* Field Affiliation (Node: j7x0sT) */}
              <div id="j7x0sT" style={{ marginBottom: '14px' }}>
                <label htmlFor="contact-inst" style={{ fontSize: '12px', fontWeight: 600, color: '#334155', display: 'block', marginBottom: '4px' }}>
                  Affiliation / University / Village
                </label>
                <input
                  id="contact-inst"
                  type="text"
                  value={affiliation}
                  onChange={(e) => setAffiliation(e.target.value)}
                  placeholder="Department of Linguistics, HNB Garhwal University, Srinagar"
                  style={{ width: '100%', padding: '9px 12px', borderRadius: '6px', border: '1px solid #CBD5E1', fontSize: '13px', boxSizing: 'border-box' }}
                />
              </div>

              {/* Field Message (Node: cpeNY4) */}
              <div id="cpeNY4" style={{ marginBottom: '16px' }}>
                <label htmlFor="contact-msg" style={{ fontSize: '12px', fontWeight: 600, color: '#334155', display: 'block', marginBottom: '4px' }}>
                  Proposed Collaboration or Linguistic Query *
                </label>
                <textarea
                  id="contact-msg"
                  rows={4}
                  required
                  value={message}
                  onChange={(e) => setMessage(e.target.value)}
                  placeholder="We have 40 hours of recorded folk oral songs from Chamoli elders and would like to integrate them into कafal AI's STT corpus..."
                  style={{ width: '100%', padding: '10px 12px', borderRadius: '6px', border: '1px solid #CBD5E1', fontSize: '13px', lineHeight: 1.5, boxSizing: 'border-box' }}
                />
              </div>

              {/* Checkbox Consent (Node: BFf0ar) */}
              <div id="BFf0ar" style={{ display: 'flex', alignItems: 'flex-start', gap: '10px', marginBottom: '20px' }}>
                <input
                  id="contact-consent"
                  type="checkbox"
                  required
                  checked={consent}
                  onChange={(e) => setConsent(e.target.checked)}
                  style={{ marginTop: '3px' }}
                />
                <label htmlFor="contact-consent" style={{ fontSize: '12px', color: '#475569', lineHeight: 1.45, cursor: 'pointer' }}>
                  I consent to sharing non-commercial linguistic data for the Uttarakhand public heritage corpus.
                </label>
              </div>

              {/* Submit Button (Node: VveeRh) */}
              <button
                id="VveeRh"
                type="submit"
                className="lp-btn solid"
                disabled={submitting}
                style={{
                  width: '100%',
                  background: '#1B4332',
                  borderColor: '#1B4332',
                  color: '#FFFFFF',
                  padding: '11px 16px',
                  fontSize: '13.5px',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  gap: '8px'
                }}
              >
                <span>{submitting ? 'Submitting proposal...' : 'Submit Collaboration Proposal'}</span>
                <span>→</span>
              </button>
            </form>
          )}
        </article>

        {/* Right Channels Column (Node: HnAylD) */}
        <aside id="HnAylD" style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          {/* Elder Oral Audio Donation Card (Node: bXt2Cf) */}
          <div
            id="bXt2Cf"
            style={{
              background: '#E8F5E9',
              border: '1px solid #A7F3D0',
              borderRadius: '12px',
              padding: '18px 20px'
            }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px', flexWrap: 'wrap', gap: '6px' }}>
              <h3 style={{ margin: 0, fontSize: '15px', fontWeight: 700, color: '#1B4332' }}>
                Elder Oral Audio Donation Drive
              </h3>
              <span style={{ background: '#1B4332', color: '#FFFFFF', fontSize: '10px', fontWeight: 600, padding: '2px 8px', borderRadius: '4px' }}>
                Active Community Call
              </span>
            </div>
            <p style={{ margin: '0 0 12px', fontSize: '12.5px', color: '#166534', lineHeight: 1.55 }}>
              Are you visiting your village or do you have elder grandparents speaking pure Garhwali, Kumaoni, or Jaunsari? We provide guidance and recording kits to capture their stories before they are lost.
            </p>
            <div style={{ fontSize: '12px', fontWeight: 600, color: '#1B4332', display: 'flex', alignItems: 'center', gap: '6px' }}>
              <span>🎙</span>
              <span>Oral Archive Helpline: <strong>oral-archive@kafal.ai</strong></span>
            </div>
          </div>

          {/* Academic Partnerships Card (Node: NWgSUT) */}
          <div
            id="NWgSUT"
            style={{
              background: '#FFFFFF',
              border: '1px solid #E2E8F0',
              borderRadius: '12px',
              padding: '18px 20px',
              boxShadow: '0 2px 8px rgba(0,0,0,0.02)'
            }}
          >
            <h3 style={{ margin: '0 0 6px', fontSize: '15px', fontWeight: 700, color: '#081C15' }}>
              Academic Partnerships &amp; Research Grants
            </h3>
            <p style={{ margin: '0 0 10px', fontSize: '12.5px', color: '#64748B', lineHeight: 1.55 }}>
              Open to joint research papers, Ph.D. co-supervision, benchmark replication, and computational linguistics workshops with Indian and international universities.
            </p>
            <div style={{ fontSize: '11.5px', color: '#1B4332', fontFamily: 'monospace', fontWeight: 600 }}>
              Direct Email: research@kafal.ai / vineet@kafal.ai
            </div>
          </div>

          {/* Field Research Bases Card (Node: Ekbc4Z) */}
          <div
            id="Ekbc4Z"
            style={{
              background: '#FFFFFF',
              border: '1px solid #E2E8F0',
              borderRadius: '12px',
              padding: '18px 20px',
              boxShadow: '0 2px 8px rgba(0,0,0,0.02)'
            }}
          >
            <h3 style={{ margin: '0 0 10px', fontSize: '15px', fontWeight: 700, color: '#081C15' }}>
              Field Research Bases &amp; Virtual Hours
            </h3>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', fontSize: '12px', color: '#475569' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <span>🏔</span>
                <span><strong>Field Work:</strong> Srinagar Garhwal &amp; Dehradun, Uttarakhand</span>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <span>💻</span>
                <span><strong>Compute &amp; Lab:</strong> Delhi NCR / Remote</span>
              </div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <span>🕒</span>
                <span style={{ color: '#1B4332', fontWeight: 600 }}><strong>Weekly Open Office Hours:</strong> Saturdays 4:00 – 6:00 PM IST</span>
              </div>
            </div>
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
          <button style={{ background: 'none', border: 'none', color: '#64748B', cursor: 'pointer' }} onClick={() => onNavigate('research')}>Open Datasets</button>
        </div>
      </footer>
    </div>
  );
};
