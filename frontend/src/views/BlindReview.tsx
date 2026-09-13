import React, { useState, useEffect } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Drawer } from '../components/common/Drawer';
import { submitReviewDecision, claimQueueItem } from '../services/api';

interface BlindReviewProps {
  onNavigate?: (route: Route) => void;
}

const BLIND_SAMPLE_RECORDS = [
  {
    id: 'V3-B02-0088',
    direction: 'Hindi → Garhwali',
    hindi: 'वह घर पर था।',
    garhwali: 'उ घौर पर छौ।',
    batch: 'B-02',
    dialect: 'Pauri',
    sourceHash: 'sha256:7f8a92b...1c',
    reviewer1Vote: 'correct' as const
  },
  {
    id: 'V3-B03-0142',
    direction: 'Hindi → Garhwali',
    hindi: 'हम घर जा रहे हैं।',
    garhwali: 'हम घौर जाणा छां।',
    batch: 'B-03',
    dialect: 'Tehri',
    sourceHash: 'sha256:3e4b18c...9a',
    reviewer1Vote: 'needs_correction' as const
  },
  {
    id: 'V3-B03-0150',
    direction: 'Hindi → Garhwali',
    hindi: 'बच्चे स्कूल गए।',
    garhwali: 'नौना स्कूल गैनि।',
    batch: 'B-03',
    dialect: 'Srinagariya',
    sourceHash: 'sha256:9c1a04d...5f',
    reviewer1Vote: 'correct' as const
  }
];

export const BlindReview: React.FC<BlindReviewProps> = ({ onNavigate }) => {
  const reviewerId = window.sessionStorage.getItem('kafal-active-reviewer') || 'priya.rawat@kafal.ai';

  const [currentIndex, setCurrentIndex] = useState(0);
  const currentItem = BLIND_SAMPLE_RECORDS[currentIndex] || BLIND_SAMPLE_RECORDS[0];

  const [decision, setDecision] = useState<'correct' | 'needs_correction' | 'reject'>('correct');
  const [correctedText, setCorrectedText] = useState('');
  const [rejectReason, setRejectReason] = useState('Unnatural phrasing');
  const [remarks, setRemarks] = useState('');
  const [selectedTags, setSelectedTags] = useState<string[]>(['MORPHOLOGY']);

  // Results & Drawers
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submittedOutcome, setSubmittedOutcome] = useState<{
    consensus: 'gold' | 'conflict';
    message: string;
    reviewer1Decision: string;
    yourDecision: string;
  } | null>(null);

  const [isBlindLineageOpen, setIsBlindLineageOpen] = useState(false);

  // Reset form when changing items
  useEffect(() => {
    setDecision('correct');
    setCorrectedText(currentItem.garhwali);
    setRemarks('');
    setSelectedTags(['MORPHOLOGY']);
    setSubmittedOutcome(null);
  }, [currentIndex, currentItem.garhwali]);

  const toggleTag = (t: string) => {
    setSelectedTags((curr) =>
      curr.includes(t) ? curr.filter((x) => x !== t) : [...curr, t]
    );
  };

  // Matrix control: Submit independent decision (e9wvBj)
  const handleSubmitDecision = async () => {
    setIsSubmitting(true);
    try {
      await submitReviewDecision(currentItem.id, reviewerId, {
        decision,
        corrected_text: decision === 'needs_correction' ? correctedText : undefined,
        tags: decision === 'reject' ? ['REJECTED', rejectReason.toUpperCase().replace(/\s+/g, '_')] : selectedTags,
        notes: decision === 'reject' ? `Reject: ${rejectReason}. ${remarks}` : remarks || undefined,
        reviewer_name: 'Priya Rawat',
        reviewer_role: 'Blind Second Reviewer'
      });
    } catch {
      // offline fallback
    }

    setIsSubmitting(false);

    // Evaluate consensus with Reviewer 1 (blind reveal)
    const isAgreement = decision === currentItem.reviewer1Vote;
    if (isAgreement && decision === 'correct') {
      setSubmittedOutcome({
        consensus: 'gold',
        message: 'Consensus Achieved! Double-verified Certified Gold 🏆. Both independent reviews match.',
        reviewer1Decision: 'Looks Correct (Approve)',
        yourDecision: 'Looks Correct (Approve)'
      });
    } else {
      setSubmittedOutcome({
        consensus: 'conflict',
        message: 'Linguistic Disagreement Detected! Reviewer 1 and Reviewer 2 reached divergent decisions. Automatically escalated to Adjudication Desk.',
        reviewer1Decision: currentItem.reviewer1Vote === 'correct' ? 'Approved' : 'Suggested Correction',
        yourDecision: decision === 'correct' ? 'Approved' : decision === 'needs_correction' ? 'Suggested Correction' : 'Rejected'
      });
    }
  };

  // Matrix control: Next Blind Record (259j5)
  const handleNextBlindRecord = async () => {
    try {
      await claimQueueItem(reviewerId, 'independent_second_pass');
    } catch {
      // offline fallback
    }
    if (currentIndex < BLIND_SAMPLE_RECORDS.length - 1) {
      setCurrentIndex(currentIndex + 1);
    } else {
      if (onNavigate) onNavigate('queue');
    }
  };

  // Keyboard shortcut for Next (Enter)
  useEffect(() => {
    const handleKey = (e: KeyboardEvent) => {
      if (['INPUT', 'TEXTAREA'].includes((e.target as HTMLElement)?.tagName || '')) return;
      if (e.key === 'Enter' && submittedOutcome) {
        handleNextBlindRecord();
      }
    };
    window.addEventListener('keydown', handleKey);
    return () => window.removeEventListener('keydown', handleKey);
  }, [submittedOutcome, currentIndex]);

  return (
    <div className="blind-review-view">
      <PageTitle
        eyebrow={`15 · BLIND SECOND REVIEW · RECORD 0${currentIndex + 1} OF 0${BLIND_SAMPLE_RECORDS.length}`}
        title="Double-Blind Independent Verification"
        subtitle="A fresh reviewer inspects the candidate without seeing the first reviewer's decision or identity to eliminate confirmation bias."
        purpose="Independent review ensures dataset integrity. If you disagree with Reviewer 1, this item automatically routes to Adjudication."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Badge tone="violet">{BLIND_SAMPLE_RECORDS.length - currentIndex} Assigned to you</Badge>
            <Button variant="secondary" onClick={() => setIsBlindLineageOpen(true)}>
              Blind-Safe Lineage ℹ️
            </Button>
          </div>
        }
      />

      {/* Blind Review Notice Banner */}
      <div
        className="blind-banner"
        style={{
          background: 'linear-gradient(135deg, var(--c-1e1b4b, #1e1b4b), var(--c-0f172a, #0f172a))',
          color: '#fff',
          borderRadius: '12px',
          padding: '16px 20px',
          marginBottom: '20px',
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: '12px',
          boxShadow: '0 4px 14px rgba(0,0,0,0.15)'
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: '14px' }}>
          <div
            style={{
              width: '38px',
              height: '38px',
              borderRadius: '50%',
              background: 'rgba(168, 85, 247, 0.25)',
              border: '2px solid var(--c-a855f7, #a855f7)',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '18px'
            }}
          >
            ◉
          </div>
          <div>
            <strong style={{ fontSize: '14px', letterSpacing: '0.02em' }}>Blind Review Mode Active · Double-Blind Protocol</strong>
            <p style={{ margin: '2px 0 0 0', fontSize: '12px', opacity: 0.85 }}>
              Prior reviewer identities, notes, and confidence metrics remain strictly masked until you submit your independent verdict.
            </p>
          </div>
        </div>
        <Badge tone="violet">⌘ Protected Double-Blind</Badge>
      </div>

      {/* Outcome Reveal State (AK7dA) */}
      {submittedOutcome && (
        <div
          role="region"
          aria-label="Blind review consensus outcome"
          style={{
            background: submittedOutcome.consensus === 'gold' ? 'var(--c-f0fdf4, #f0fdf4)' : 'var(--c-fffbeb, #fffbeb)',
            border: submittedOutcome.consensus === 'gold' ? '2px solid var(--forest)' : '2px solid var(--amber)',
            borderRadius: '12px',
            padding: '20px',
            marginBottom: '20px',
            boxShadow: '0 4px 12px rgba(0,0,0,0.08)'
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '10px' }}>
            <span style={{ fontSize: '24px' }}>
              {submittedOutcome.consensus === 'gold' ? '🏆' : '⚖️'}
            </span>
            <div>
              <h3 style={{ margin: 0, fontSize: '16px', color: submittedOutcome.consensus === 'gold' ? 'var(--forest)' : 'var(--amber)' }}>
                {submittedOutcome.message}
              </h3>
              <p style={{ margin: '4px 0 0 0', fontSize: '13px', color: 'var(--ink)' }}>
                Item ID: <b>{currentItem.id}</b> · Double-Blind Review Pass Complete
              </p>
            </div>
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '12px', margin: '14px 0' }}>
            <div style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '8px', padding: '10px 14px' }}>
              <small style={{ color: 'var(--muted)', fontSize: '11px', textTransform: 'uppercase' }}>Reviewer 1 Decision</small>
              <div style={{ fontSize: '14px', fontWeight: 600, color: 'var(--ink)', marginTop: '2px' }}>
                {submittedOutcome.reviewer1Decision}
              </div>
            </div>

            <div style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '8px', padding: '10px 14px' }}>
              <small style={{ color: 'var(--muted)', fontSize: '11px', textTransform: 'uppercase' }}>Your Independent Decision</small>
              <div style={{ fontSize: '14px', fontWeight: 600, color: 'var(--forest)', marginTop: '2px' }}>
                {submittedOutcome.yourDecision}
              </div>
            </div>
          </div>

          <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px', marginTop: '14px' }}>
            {submittedOutcome.consensus === 'conflict' && onNavigate && (
              <Button variant="secondary" onClick={() => onNavigate('adjudication')}>
                Open Adjudication Desk →
              </Button>
            )}
            <Button variant="primary" onClick={handleNextBlindRecord}>
              Next Blind Record (Enter) →
            </Button>
          </div>
        </div>
      )}

      {/* Main Review Card */}
      {!submittedOutcome && (
        <div className="blind-card" style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '12px', padding: '24px' }}>
          <div className="review-meta" style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '16px' }}>
            <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
              <Badge tone="blue">{currentItem.direction}</Badge>
              <span className="mono" style={{ fontWeight: 700 }}>{currentItem.id}</span>
              <Badge tone="teal">{currentItem.dialect}</Badge>
            </div>
            <span style={{ fontSize: '12px', color: 'var(--muted)' }}>
              Second Review Pass · Batch {currentItem.batch}
            </span>
          </div>

          <div className="blind-pair" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', padding: '16px', background: 'var(--c-f8faf9, #f8faf9)', borderRadius: '10px', marginBottom: '20px' }}>
            <div>
              <span className="language-label" style={{ display: 'block', fontSize: '11px', textTransform: 'uppercase', color: 'var(--muted)', fontWeight: 600, marginBottom: '6px' }}>
                <span className="language-dot hi" /> Hindi Source
              </span>
              <p className="devanagari" style={{ fontSize: '20px', lineHeight: 1.6, margin: 0, color: 'var(--ink)' }}>
                {currentItem.hindi}
              </p>
            </div>
            <div>
              <span className="language-label" style={{ display: 'block', fontSize: '11px', textTransform: 'uppercase', color: 'var(--muted)', fontWeight: 600, marginBottom: '6px' }}>
                <span className="language-dot gbm" /> Garhwali Candidate
              </span>
              <p className="devanagari" style={{ fontSize: '20px', lineHeight: 1.6, margin: 0, color: 'var(--forest)', fontWeight: 600 }}>
                {currentItem.garhwali}
              </p>
            </div>
          </div>

          {/* Form */}
          <div className="blind-form">
            <h3 style={{ fontSize: '16px', margin: '0 0 12px 0', color: 'var(--ink)' }}>Your Independent Judgment</h3>

            {/* Matrix Choice buttons: c0uSt3, J7IlNl, mhyzO */}
            <div className="choice-line" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))', gap: '10px', marginBottom: '18px' }}>
              <button
                type="button"
                className={`outline-choice ${decision === 'correct' ? 'selected' : ''}`}
                onClick={() => setDecision('correct')}
                style={{
                  padding: '12px 14px',
                  borderRadius: '8px',
                  border: decision === 'correct' ? '2px solid var(--forest)' : '1px solid var(--line)',
                  background: decision === 'correct' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
                  cursor: 'pointer',
                  textAlign: 'left'
                }}
              >
                <strong style={{ display: 'block', color: 'var(--forest)', fontSize: '13px' }}>✓ Approve independently</strong>
                <small style={{ color: 'var(--muted)', fontSize: '11px' }}>Correct meaning and grammar</small>
              </button>

              <button
                type="button"
                className={`outline-choice ${decision === 'needs_correction' ? 'selected' : ''}`}
                onClick={() => {
                  setDecision('needs_correction');
                  if (!correctedText) setCorrectedText(currentItem.garhwali);
                }}
                style={{
                  padding: '12px 14px',
                  borderRadius: '8px',
                  border: decision === 'needs_correction' ? '2px solid var(--amber)' : '1px solid var(--line)',
                  background: decision === 'needs_correction' ? 'var(--c-fef3c7, #fef3c7)' : '#fff',
                  cursor: 'pointer',
                  textAlign: 'left'
                }}
              >
                <strong style={{ display: 'block', color: 'var(--amber)', fontSize: '13px' }}>✎ Disagree — needs change</strong>
                <small style={{ color: 'var(--muted)', fontSize: '11px' }}>Opens text box for your version</small>
              </button>

              <button
                type="button"
                className={`outline-choice ${decision === 'reject' ? 'selected' : ''}`}
                onClick={() => setDecision('reject')}
                style={{
                  padding: '12px 14px',
                  borderRadius: '8px',
                  border: decision === 'reject' ? '2px solid var(--c-dc2626, #dc2626)' : '1px solid var(--line)',
                  background: decision === 'reject' ? 'var(--c-fee2e2, #fee2e2)' : '#fff',
                  cursor: 'pointer',
                  textAlign: 'left'
                }}
              >
                <strong style={{ display: 'block', color: 'var(--c-dc2626, #dc2626)', fontSize: '13px' }}>✕ Reject with reason</strong>
                <small style={{ color: 'var(--muted)', fontSize: '11px' }}>Not usable as training data</small>
              </button>
            </div>

            {/* Editable translation input when correction chosen */}
            {decision === 'needs_correction' && (
              <div style={{ marginBottom: '16px' }}>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
                  Your Corrected Garhwali Version:
                </label>
                <input
                  type="text"
                  className="devanagari"
                  value={correctedText}
                  onChange={(e) => setCorrectedText(e.target.value)}
                  style={{ width: '100%', padding: '10px 14px', borderRadius: '8px', border: '1.5px solid var(--forest)', fontSize: '16px' }}
                />
              </div>
            )}

            {/* Rejection reason dropdown when reject chosen */}
            {decision === 'reject' && (
              <div style={{ marginBottom: '16px' }}>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
                  Rejection Reason Code * ▾
                </label>
                <select
                  value={rejectReason}
                  onChange={(e) => setRejectReason(e.target.value)}
                  style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px' }}
                >
                  <option value="Unnatural phrasing">Unnatural phrasing</option>
                  <option value="Grammar error">Grammar error (Copula / Agreement)</option>
                  <option value="Incorrect dialect tag">Incorrect dialect tag</option>
                  <option value="Hallucination">Hallucination / Semantic drift</option>
                  <option value="Offensive content">Offensive content</option>
                </select>
              </div>
            )}

            {/* Tag cloud */}
            <div style={{ marginBottom: '14px' }}>
              <span style={{ display: 'block', fontSize: '11px', color: 'var(--muted)', textTransform: 'uppercase', marginBottom: '6px' }}>
                Applicable Linguistic Tags:
              </span>
              <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
                {['MORPHOLOGY', 'GENDER_NUMBER', 'COPULA_CONCORD', 'POSTPOSITION', 'LEXICAL_ACCURACY'].map((t) => (
                  <button
                    key={t}
                    type="button"
                    onClick={() => toggleTag(t)}
                    style={{
                      padding: '4px 8px',
                      borderRadius: '6px',
                      border: selectedTags.includes(t) ? '1.5px solid var(--forest)' : '1px solid var(--line)',
                      background: selectedTags.includes(t) ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
                      cursor: 'pointer',
                      fontSize: '11px'
                    }}
                  >
                    <Tag name={t} color={selectedTags.includes(t) ? 'green' : 'amber'} />
                  </button>
                ))}
              </div>
            </div>

            {/* Rationale remarks */}
            <div style={{ marginBottom: '18px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
                Independent Reviewer Rationale (Optional):
              </label>
              <textarea
                className="remarks"
                placeholder="Explain your independent decision rationale…"
                value={remarks}
                onChange={(e) => setRemarks(e.target.value)}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px', minHeight: '60px' }}
              />
            </div>
          </div>

          <div className="decision-footer" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderTop: '1px solid var(--line)', paddingTop: '16px' }}>
            <span className="required-note" style={{ fontSize: '12px', color: 'var(--muted)' }}>
              If your decision conflicts with Reviewer 1, this item will automatically route to Adjudication.
            </span>
            <Button
              variant="primary"
              onClick={handleSubmitDecision}
              disabled={isSubmitting}
            >
              {isSubmitting ? 'Registering…' : 'Submit independent decision →'}
            </Button>
          </div>
        </div>
      )}

      {/* Blind-Safe Lineage Drawer (CTIcR / ckoCz) */}
      <Drawer
        isOpen={isBlindLineageOpen}
        onClose={() => setIsBlindLineageOpen(false)}
        title="Blind-Safe Lineage Inspector"
      >
        <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <div style={{ background: 'var(--c-fef3c7, #fef3c7)', border: '1px solid var(--c-fde68a, #fde68a)', borderRadius: '8px', padding: '12px' }}>
            <strong style={{ display: 'block', fontSize: '12px', color: 'var(--c-92400e, #92400e)' }}>
              Double-Blind Masking Protocol
            </strong>
            <p style={{ margin: '4px 0 0 0', fontSize: '12px', color: 'var(--c-92400e, #92400e)', lineHeight: 1.4 }}>
              Submit an independent decision before seeing outcomes. Prior reviewer identity, reviewer notes, and automated model confidence recommendations are strictly masked.
            </p>
          </div>

          <Section title="Safe Non-Biasing Metadata">
            <dl style={{ margin: 0, display: 'grid', gridTemplateColumns: '130px 1fr', gap: '8px 10px', fontSize: '13px' }}>
              <dt style={{ color: 'var(--muted)' }}>Record ID:</dt>
              <dd style={{ margin: 0, fontFamily: 'DM Mono, monospace' }}>{currentItem.id}</dd>
              <dt style={{ color: 'var(--muted)' }}>Ingestion Batch:</dt>
              <dd style={{ margin: 0 }}>{currentItem.batch}</dd>
              <dt style={{ color: 'var(--muted)' }}>Dialect Category:</dt>
              <dd style={{ margin: 0, fontWeight: 600 }}>{currentItem.dialect}</dd>
              <dt style={{ color: 'var(--muted)' }}>Source Text Hash:</dt>
              <dd style={{ margin: 0, fontFamily: 'DM Mono, monospace', fontSize: '11px' }}>{currentItem.sourceHash}</dd>
            </dl>
          </Section>

          <div style={{ display: 'flex', justifyContent: 'flex-end', marginTop: '16px' }}>
            <Button variant="secondary" onClick={() => setIsBlindLineageOpen(false)}>
              Return to blind review
            </Button>
          </div>
        </div>
      </Drawer>
    </div>
  );
};
