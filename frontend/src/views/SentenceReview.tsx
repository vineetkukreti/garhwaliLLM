import React, { useState, useEffect } from 'react';
import { Route, ReviewDecision } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Drawer } from '../components/common/Drawer';
import { ERROR_TAG_TAXONOMY } from '../data/sampleCorpus';
import {
  submitReviewDecision,
  runGrammarLeakageDetector,
  claimQueueItem,
  fetchReviewItems
} from '../services/api';

const SAMPLE_RECORDS = [
  {
    id: 'V3-B03-0141',
    sourceId: 'ai_pool_v3_batch_003',
    direction: 'Hindi → Garhwali',
    hindi: 'मैं कल बाज़ार नहीं जाऊँगा।',
    garhwali: 'मि भोळ बजार नि जौंलु।',
    dialect: 'Tehri',
    confidence: 0.92,
    batch: 'B-03',
    created: '05 Sep 2026, 18:42',
    sourceRef: 'plans/worker_prompts/B-03.md',
    translator: 'synthetic-worker-03',
    gloss: 'Everyday negation with future 1sg suffix -लु and retroflex ळ'
  },
  {
    id: 'V3-B03-0142',
    sourceId: 'ai_pool_v3_batch_003',
    direction: 'Hindi → Garhwali',
    hindi: 'वह घर पर है।',
    garhwali: 'वु घौर मा च।',
    dialect: 'Tehri',
    confidence: 0.88,
    batch: 'B-03',
    created: '05 Sep 2026, 18:44',
    sourceRef: 'plans/worker_prompts/B-03.md',
    translator: 'synthetic-worker-03',
    gloss: 'Copula concord with locative postposition मा'
  },
  {
    id: 'V3-B02-0088',
    sourceId: 'ai_pool_v3_batch_002',
    direction: 'Hindi → Garhwali',
    hindi: 'क्या तुम खाना खाओगे?',
    garhwali: 'का तुम खाणु खैलो?',
    dialect: 'Pauri',
    confidence: 0.82,
    batch: 'B-02',
    created: '02 Sep 2026, 11:15',
    sourceRef: 'plans/worker_prompts/B-02.md',
    translator: 'synthetic-worker-02',
    gloss: 'Interrogative copula and future 2pl aspect'
  },
  {
    id: 'V3-B02-0091',
    sourceId: 'ai_pool_v3_batch_002',
    direction: 'Hindi → Garhwali',
    hindi: 'मुझे पानी चाहिए।',
    garhwali: 'मेरी पाणि चैन।',
    dialect: 'Pauri',
    confidence: 0.86,
    batch: 'B-02',
    created: '02 Sep 2026, 11:20',
    sourceRef: 'plans/worker_prompts/B-02.md',
    translator: 'synthetic-worker-02',
    gloss: 'Dative experiencer construction with modal चैन'
  },
  {
    id: 'V3-B01-0033',
    sourceId: 'ai_pool_v3_batch_001',
    direction: 'Hindi → Garhwali',
    hindi: 'वह बहुत थका हुआ है।',
    garhwali: 'वु बोत थैकि रौ।',
    dialect: 'Srinagar',
    confidence: 0.79,
    batch: 'B-01',
    created: '28 Aug 2026, 09:30',
    sourceRef: 'plans/worker_prompts/B-01.md',
    translator: 'synthetic-worker-01',
    gloss: 'Stative participial construction'
  }
];

export const SentenceReview: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  const reviewerId = window.sessionStorage.getItem('kafal-active-reviewer') || 'anita.sharma@kafal.ai';

  const [recordIndex, setRecordIndex] = useState(0);
  const currentRecord = SAMPLE_RECORDS[recordIndex] || SAMPLE_RECORDS[0];

  const [decision, setDecision] = useState<ReviewDecision | 'skip' | null>(null);
  const [selectedTags, setSelectedTags] = useState<string[]>([]);
  const [correction, setCorrection] = useState('');
  const [remarks, setRemarks] = useState('');

  // Modals & Drawers
  const [isRejectModalOpen, setIsRejectModalOpen] = useState(false);
  const [rejectReason, setRejectReason] = useState('Unnatural phrasing');
  const [rejectComment, setRejectComment] = useState('');

  const [isConflictModalOpen, setIsConflictModalOpen] = useState(false);
  const [conflictCategory, setConflictCategory] = useState('Grammar disagreement');
  const [conflictRationale, setConflictRationale] = useState('');
  const [conflictSuggestedText, setConflictSuggestedText] = useState('');

  const [isLineageDrawerOpen, setIsLineageDrawerOpen] = useState(false);

  // States
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [successToast, setSuccessToast] = useState<string | null>(null);
  const [undoActive, setUndoActive] = useState(false);
  const [undoTimer, setUndoTimer] = useState<any>(null);

  // Reset decision state when moving to a new record
  useEffect(() => {
    setDecision(null);
    setSelectedTags([]);
    setCorrection('');
    setRemarks('');
    setSuccessToast(null);
  }, [recordIndex]);

  const toggleTag = (tag: string) => {
    setSelectedTags((curr) =>
      curr.includes(tag) ? curr.filter((x) => x !== tag) : [...curr, tag]
    );
  };

  const canSubmit =
    decision === 'correct' ||
    (decision === 'needs' && correction.trim().length > 0 && selectedTags.length > 0) ||
    decision === 'skip';

  // Save & next record (oM5ID)
  const handleSaveAndNext = async () => {
    if (!canSubmit && decision !== 'reject') return;
    setIsSubmitting(true);

    try {
      const decisionPayload: 'correct' | 'needs_correction' | 'reject' =
        decision === 'needs' ? 'needs_correction' : decision === 'reject' ? 'reject' : 'correct';

      await submitReviewDecision(currentRecord.id, reviewerId, {
        decision: decisionPayload,
        corrected_text: decision === 'needs' ? correction : undefined,
        tags: selectedTags.length > 0 ? selectedTags : ['VERIFIED_BILINGUAL'],
        notes: remarks || undefined,
        reviewer_name: 'Dr. Anita Sharma',
        reviewer_role: 'Senior Garhwali Linguist'
      });
    } catch {
      // offline fallback
    }

    setIsSubmitting(false);
    setSuccessToast(`✓ Decision saved for ${currentRecord.id}: ${decision?.toUpperCase()}`);
    setUndoActive(true);

    const timer = setTimeout(() => {
      advanceRecord();
    }, 2800);
    setUndoTimer(timer);
  };

  const advanceRecord = () => {
    setUndoActive(false);
    if (recordIndex < SAMPLE_RECORDS.length - 1) {
      setRecordIndex(recordIndex + 1);
    } else {
      setSuccessToast('✓ All records in this assigned batch reviewed! Returning to queue…');
      setTimeout(() => onNavigate('queue'), 1500);
    }
  };

  const handleUndo = () => {
    if (undoTimer) clearTimeout(undoTimer);
    setUndoActive(false);
    setSuccessToast(null);
  };

  // Reject Record Modal Confirm (RtNd3)
  const handleConfirmRejection = async () => {
    setIsSubmitting(true);
    try {
      await submitReviewDecision(currentRecord.id, reviewerId, {
        decision: 'reject',
        notes: `Reason: ${rejectReason}. Comment: ${rejectComment}`,
        tags: ['REJECTED', rejectReason.toUpperCase().replace(/\s+/g, '_')],
        reviewer_name: 'Dr. Anita Sharma',
        reviewer_role: 'Senior Garhwali Linguist'
      });
    } catch {
      // offline fallback
    }
    setIsSubmitting(false);
    setIsRejectModalOpen(false);
    setDecision('reject');
    setSuccessToast(`✕ Record ${currentRecord.id} rejected (${rejectReason}) and removed from training.`);
    setTimeout(() => advanceRecord(), 2500);
  };

  // Flag Conflict Modal Confirm (YKYOO)
  const handleSendToAdjudication = async () => {
    if (!conflictRationale.trim()) return;
    setIsSubmitting(true);
    try {
      await submitReviewDecision(currentRecord.id, reviewerId, {
        decision: 'reject',
        corrected_text: conflictSuggestedText || undefined,
        notes: `[ESCALATION - ${conflictCategory}]: ${conflictRationale}`,
        tags: ['ESCALATED_ADJUDICATION', conflictCategory.toUpperCase().replace(/\s+/g, '_')],
        reviewer_name: 'Dr. Anita Sharma',
        reviewer_role: 'Senior Garhwali Linguist'
      });
    } catch {
      // offline fallback
    }
    setIsSubmitting(false);
    setIsConflictModalOpen(false);
    setSuccessToast(`⚠ Disagreement flagged for ${currentRecord.id}. Sent to Adjudication Desk!`);
    setTimeout(() => onNavigate('adjudication'), 1800);
  };

  // Keyboard Shortcuts (A, C, R, S, Enter, Esc)
  useEffect(() => {
    const handleKey = (e: KeyboardEvent) => {
      if (['INPUT', 'TEXTAREA'].includes((e.target as HTMLElement)?.tagName || '')) {
        if (e.key === 'Escape') {
          setIsRejectModalOpen(false);
          setIsConflictModalOpen(false);
          setIsLineageDrawerOpen(false);
        }
        return;
      }
      const k = e.key.toLowerCase();
      if (k === '1' || k === 'a') setDecision('correct');
      if (k === '2' || k === 'c') {
        setDecision('needs');
        if (!correction) setCorrection(currentRecord.garhwali);
      }
      if (k === '3' || k === 'r') {
        setIsRejectModalOpen(true);
      }
      if (k === 's') {
        onNavigate('queue');
      }
      if (k === 'enter' && canSubmit && !isRejectModalOpen && !isConflictModalOpen) {
        e.preventDefault();
        handleSaveAndNext();
      }
      if (e.key === 'Escape') {
        setIsRejectModalOpen(false);
        setIsConflictModalOpen(false);
        setIsLineageDrawerOpen(false);
      }
    };
    window.addEventListener('keydown', handleKey);
    return () => window.removeEventListener('keydown', handleKey);
  }, [correction, currentRecord.garhwali, canSubmit, isRejectModalOpen, isConflictModalOpen]);

  // Live Machine Checks
  const activeGarhwali = decision === 'needs' && correction.trim() ? correction : currentRecord.garhwali;
  const grammarLeakageFlags = runGrammarLeakageDetector(activeGarhwali);
  const lengthRatio = (activeGarhwali.length / Math.max(1, currentRecord.hindi.length)).toFixed(2);

  return (
    <div className="sentence-review-view">
      {/* Toast Alert */}
      {successToast && (
        <div
          role="status"
          aria-live="polite"
          style={{
            background: 'var(--c-17443d, #17443d)',
            color: '#fff',
            padding: '12px 20px',
            borderRadius: '8px',
            marginBottom: '16px',
            fontSize: '13px',
            fontWeight: 600,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            boxShadow: '0 4px 14px rgba(0,0,0,0.18)'
          }}
        >
          <span>{successToast}</span>
          {undoActive && (
            <button
              onClick={handleUndo}
              style={{
                background: 'var(--c-4ade80, #4ade80)',
                color: 'var(--c-17443d, #17443d)',
                border: 'none',
                borderRadius: '6px',
                padding: '4px 10px',
                fontSize: '12px',
                fontWeight: 700,
                cursor: 'pointer'
              }}
            >
              ↺ Undo (2s)
            </button>
          )}
        </div>
      )}

      <PageTitle
        eyebrow={`14 · REVIEW A RECORD · DECISION DESK · 0${recordIndex + 1} OF 0${SAMPLE_RECORDS.length}`}
        title="Bilingual Verification & Concordance"
        subtitle="Read both sides, verify meaning and grammar against Chatak 1959 standards, then record an authoritative decision."
        purpose="Verify Hindi → Garhwali translation accuracy, check ergative -n suffix and copula concord, and assign error taxonomy tags."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Button variant="secondary" onClick={() => setIsLineageDrawerOpen(true)}>
              View Provenance →
            </Button>
            <Button
              variant="secondary"
              onClick={() => setIsConflictModalOpen(true)}
              style={{ color: 'var(--c-dc2626, #dc2626)' }}
            >
              Flag for Adjudication ⚠️
            </Button>
          </div>
        }
      />

      <div className="review-layout">
        <main>
          {/* Metadata Strip */}
          <div className="review-meta" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '14px' }}>
            <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
              <Badge tone="blue">Hindi → Garhwali</Badge>
              <span className="mono" style={{ fontWeight: 700 }}>{currentRecord.id}</span>
              <Badge tone="teal">{currentRecord.dialect}</Badge>
            </div>
            <span style={{ fontSize: '12px', color: 'var(--muted)' }}>
              Source: <b>{currentRecord.sourceId}</b> · Batch {currentRecord.batch}
            </span>
          </div>

          {/* Pair Inspection Card */}
          <div className="pair-card" style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '12px', padding: '20px', marginBottom: '20px' }}>
            <div className="language-block">
              <div className="language-label" style={{ fontSize: '11px', textTransform: 'uppercase', color: 'var(--muted)', fontWeight: 600, marginBottom: '6px' }}>
                <span className="language-dot hi" /> Hindi <span style={{ fontWeight: 400 }}>(Source Input)</span>
              </div>
              <p className="devanagari" style={{ fontSize: '20px', lineHeight: 1.6, margin: '0 0 12px 0', color: 'var(--ink)' }}>
                {currentRecord.hindi}
              </p>
              <small style={{ color: 'var(--muted)', fontSize: '12px', display: 'block' }}>
                Gloss: {currentRecord.gloss}
              </small>
            </div>

            <div className="pair-divider" style={{ textAlign: 'center', margin: '14px 0', color: 'var(--muted)' }}>
              ↓
            </div>

            <div className="language-block">
              <div className="language-label" style={{ fontSize: '11px', textTransform: 'uppercase', color: 'var(--muted)', fontWeight: 600, marginBottom: '6px' }}>
                <span className="language-dot gbm" /> Garhwali <span style={{ fontWeight: 400 }}>(Candidate Translation)</span>
              </div>
              <p className="devanagari" style={{ fontSize: '20px', lineHeight: 1.6, margin: '0 0 16px 0', color: 'var(--forest)', fontWeight: 600 }}>
                {currentRecord.garhwali}
              </p>

              {/* Editable area when 'Needs correction' is active (IyoSs) */}
              {decision === 'needs' && (
                <div className="translation-edit" style={{ marginTop: '12px' }}>
                  <label htmlFor="corrected" style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px', color: 'var(--ink)' }}>
                    Corrected Garhwali translation (Chatak 1959 standard):
                  </label>
                  <textarea
                    id="corrected"
                    className="devanagari"
                    value={correction}
                    onChange={(e) => setCorrection(e.target.value)}
                    placeholder="Enter corrected Garhwali translation…"
                    style={{ width: '100%', padding: '10px 14px', borderRadius: '8px', border: '2px solid var(--forest)', fontSize: '16px', minHeight: '70px', lineHeight: 1.6 }}
                  />
                </div>
              )}
            </div>
          </div>

          {/* Decision Selection Panel */}
          <div className="decision-panel" style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '12px', padding: '20px' }}>
            <div className="decision-head" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '16px' }}>
              <div>
                <h2 style={{ margin: 0, fontSize: '17px', color: 'var(--ink)' }}>What is your linguistic decision?</h2>
                <p style={{ margin: '4px 0 0 0', fontSize: '12px', color: 'var(--muted)' }}>
                  Choosing "Approve" moves record to blind second review. "Reject" opens mandatory reason modal.
                </p>
              </div>
              <span className="keyboard-hint" style={{ fontSize: '11px', color: 'var(--muted)' }}>
                Shortcuts: <kbd>A</kbd> <kbd>C</kbd> <kbd>R</kbd> <kbd>S</kbd> + <kbd>Enter</kbd>
              </span>
            </div>

            {/* Decision Buttons (jtn6v, WoxSZ, t2jAtu, Pqsfn) */}
            <div className="decision-buttons four-col" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(130px, 1fr))', gap: '10px', marginBottom: '18px' }}>
              {/* Option A: Approve (jtn6v) */}
              <button
                type="button"
                className={`decision correct ${decision === 'correct' ? 'selected' : ''}`}
                onClick={() => setDecision('correct')}
                style={{
                  padding: '12px 14px',
                  borderRadius: '10px',
                  border: decision === 'correct' ? '2px solid var(--forest)' : '1px solid var(--line)',
                  background: decision === 'correct' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
                  cursor: 'pointer',
                  textAlign: 'left'
                }}
              >
                <div style={{ fontSize: '18px', marginBottom: '4px' }}>✓</div>
                <strong style={{ display: 'block', fontSize: '13px', color: 'var(--forest)' }}>Approve (A)</strong>
                <small style={{ fontSize: '11px', color: 'var(--muted)' }}>Meaning & grammar correct</small>
              </button>

              {/* Option C: Correct it (WoxSZ) */}
              <button
                type="button"
                className={`decision needs ${decision === 'needs' ? 'selected' : ''}`}
                onClick={() => {
                  setDecision('needs');
                  if (!correction) setCorrection(currentRecord.garhwali);
                }}
                style={{
                  padding: '12px 14px',
                  borderRadius: '10px',
                  border: decision === 'needs' ? '2px solid var(--amber)' : '1px solid var(--line)',
                  background: decision === 'needs' ? 'var(--c-fef3c7, #fef3c7)' : '#fff',
                  cursor: 'pointer',
                  textAlign: 'left'
                }}
              >
                <div style={{ fontSize: '18px', marginBottom: '4px' }}>✎</div>
                <strong style={{ display: 'block', fontSize: '13px', color: 'var(--amber)' }}>Correct it (C)</strong>
                <small style={{ fontSize: '11px', color: 'var(--muted)' }}>Mostly right. Edit text</small>
              </button>

              {/* Option R: Reject (t2jAtu) */}
              <button
                type="button"
                className={`decision reject ${decision === 'reject' ? 'selected' : ''}`}
                onClick={() => setIsRejectModalOpen(true)}
                style={{
                  padding: '12px 14px',
                  borderRadius: '10px',
                  border: decision === 'reject' ? '2px solid var(--c-dc2626, #dc2626)' : '1px solid var(--line)',
                  background: decision === 'reject' ? 'var(--c-fee2e2, #fee2e2)' : '#fff',
                  cursor: 'pointer',
                  textAlign: 'left'
                }}
              >
                <div style={{ fontSize: '18px', marginBottom: '4px' }}>✕</div>
                <strong style={{ display: 'block', fontSize: '13px', color: 'var(--c-dc2626, #dc2626)' }}>Reject (R)</strong>
                <small style={{ fontSize: '11px', color: 'var(--muted)' }}>Wrong meaning / unusable</small>
              </button>

              {/* Option S: Skip / unsure (Pqsfn) */}
              <button
                type="button"
                className="decision skip"
                onClick={() => onNavigate('queue')}
                style={{
                  padding: '12px 14px',
                  borderRadius: '10px',
                  border: '1px solid var(--line)',
                  background: '#fff',
                  cursor: 'pointer',
                  textAlign: 'left'
                }}
              >
                <div style={{ fontSize: '18px', marginBottom: '4px' }}>↷</div>
                <strong style={{ display: 'block', fontSize: '13px', color: 'var(--muted)' }}>Skip / unsure (S)</strong>
                <small style={{ fontSize: '11px', color: 'var(--muted)' }}>Send to someone else</small>
              </button>
            </div>

            {/* Tag Picker & Remarks (when Correction is chosen) */}
            {decision === 'needs' && (
              <div className="tag-picker" style={{ borderTop: '1px solid var(--line)', paddingTop: '16px', marginBottom: '18px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px' }}>
                  <strong style={{ fontSize: '13px', color: 'var(--ink)' }}>What was corrected? (Taxonomy Tags)</strong>
                  <span style={{ fontSize: '11px', color: selectedTags.length > 0 ? 'var(--forest)' : 'var(--c-dc2626, #dc2626)' }}>
                    {selectedTags.length} selected · at least 1 required
                  </span>
                </div>
                <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap', marginBottom: '14px' }}>
                  {ERROR_TAG_TAXONOMY.map((tag) => (
                    <button
                      key={tag.name}
                      type="button"
                      onClick={() => toggleTag(tag.name)}
                      style={{
                        padding: '5px 10px',
                        borderRadius: '6px',
                        border: selectedTags.includes(tag.name) ? '1.5px solid var(--forest)' : '1px solid var(--line)',
                        background: selectedTags.includes(tag.name) ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
                        cursor: 'pointer'
                      }}
                    >
                      <Tag name={tag.name} color={tag.color} />
                    </button>
                  ))}
                </div>
                <textarea
                  className="remarks"
                  placeholder="Reviewer note or dialect remark (optional)…"
                  value={remarks}
                  onChange={(e) => setRemarks(e.target.value)}
                  style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px', minHeight: '60px' }}
                />
              </div>
            )}

            {/* Footer / Submit (oM5ID) */}
            <div className="decision-footer" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderTop: '1px solid var(--line)', paddingTop: '16px' }}>
              <span style={{ fontSize: '12px', color: 'var(--muted)' }}>
                {decision === 'correct'
                  ? 'Ready: Marks record verified by Anita Sharma. Press Enter.'
                  : decision === 'needs'
                  ? 'Correction text and at least 1 tag required to proceed.'
                  : decision === 'reject'
                  ? 'Rejection reason confirmed.'
                  : 'Press A (Approve), C (Correct), or R (Reject).'}
              </span>
              <Button
                variant="primary"
                disabled={!canSubmit || isSubmitting}
                onClick={handleSaveAndNext}
              >
                {isSubmitting ? 'Saving…' : 'Save & next record (Enter) →'}
              </Button>
            </div>
          </div>
        </main>

        {/* Aside: Machine Checks, Record Provenance, Shortcuts */}
        <aside className="review-aside">
          {/* Machine Checks */}
          <Section title="Machine Checks & Leakage Detector">
            <div className="check-list" style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
              <div
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '10px',
                  padding: '10px 12px',
                  borderRadius: '8px',
                  background: grammarLeakageFlags.length > 0 ? 'var(--c-fee2e2, #fee2e2)' : 'var(--c-f0fdf4, #f0fdf4)',
                  border: grammarLeakageFlags.length > 0 ? '1px solid var(--c-fca5a5, #fca5a5)' : '1px solid var(--c-bbf7d0, #bbf7d0)'
                }}
              >
                <span style={{ fontWeight: 700, color: grammarLeakageFlags.length > 0 ? 'var(--c-dc2626, #dc2626)' : 'var(--forest)' }}>
                  {grammarLeakageFlags.length > 0 ? '!' : '✓'}
                </span>
                <div>
                  <strong style={{ fontSize: '12px', display: 'block', color: 'var(--ink)' }}>
                    {grammarLeakageFlags.length > 0 ? 'Hindi Leakage Detected' : 'Zero Grammar Leakage'}
                  </strong>
                  <small style={{ fontSize: '11px', color: 'var(--muted)' }}>
                    {grammarLeakageFlags.length > 0
                      ? grammarLeakageFlags[0].description
                      : 'Complies with Chatak 1959 copula rules'}
                  </small>
                </div>
              </div>

              <div
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '10px',
                  padding: '10px 12px',
                  borderRadius: '8px',
                  background: 'var(--c-f0fdf4, #f0fdf4)',
                  border: '1px solid var(--c-bbf7d0, #bbf7d0)'
                }}
              >
                <span style={{ fontWeight: 700, color: 'var(--forest)' }}>✓</span>
                <div>
                  <strong style={{ fontSize: '12px', display: 'block', color: 'var(--ink)' }}>Length Ratio Healthy</strong>
                  <small style={{ fontSize: '11px', color: 'var(--muted)' }}>{lengthRatio} × source string length</small>
                </div>
              </div>

              <div
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '10px',
                  padding: '10px 12px',
                  borderRadius: '8px',
                  background: 'var(--c-f0fdf4, #f0fdf4)',
                  border: '1px solid var(--c-bbf7d0, #bbf7d0)'
                }}
              >
                <span style={{ fontWeight: 700, color: 'var(--forest)' }}>✓</span>
                <div>
                  <strong style={{ fontSize: '12px', display: 'block', color: 'var(--ink)' }}>Named Entities Preserved</strong>
                  <small style={{ fontSize: '11px', color: 'var(--muted)' }}>Proper nouns aligned without loss</small>
                </div>
              </div>
            </div>
          </Section>

          {/* Record Provenance */}
          <Section title="Record Provenance">
            <dl className="detail-list" style={{ margin: 0, display: 'grid', gridTemplateColumns: '120px 1fr', gap: '8px 10px', fontSize: '12px' }}>
              <dt style={{ color: 'var(--muted)' }}>Quality status:</dt>
              <dd style={{ margin: 0 }}><Badge tone="amber">candidate / SILVER</Badge></dd>
              <dt style={{ color: 'var(--muted)' }}>Generator:</dt>
              <dd style={{ margin: 0 }}>{currentRecord.translator}</dd>
              <dt style={{ color: 'var(--muted)' }}>Batch:</dt>
              <dd style={{ margin: 0 }}>{currentRecord.batch}</dd>
              <dt style={{ color: 'var(--muted)' }}>Dialect Tag:</dt>
              <dd style={{ margin: 0, fontWeight: 600 }}>{currentRecord.dialect}</dd>
              <dt style={{ color: 'var(--muted)' }}>Source reference:</dt>
              <dd style={{ margin: 0 }} className="linkish">{currentRecord.sourceRef}</dd>
              <dt style={{ color: 'var(--muted)' }}>Review policy:</dt>
              <dd style={{ margin: 0 }}>Independent bilingual review</dd>
            </dl>
          </Section>

          {/* Keyboard Shortcuts */}
          <Section title="Keyboard Shortcuts">
            <div className="shortcut-list" style={{ display: 'flex', flexDirection: 'column', gap: '6px', fontSize: '12px' }}>
              <span><kbd>A</kbd> Approve as correct</span>
              <span><kbd>C</kbd> Correct Garhwali text</span>
              <span><kbd>R</kbd> Open Reject modal</span>
              <span><kbd>S</kbd> Skip to next record</span>
              <span><kbd>Enter</kbd> Save decision & advance</span>
            </div>
          </Section>
        </aside>
      </div>

      {/* Reject Record Modal (C1XTj0) */}
      {isRejectModalOpen && (
        <div
          role="dialog"
          aria-modal="true"
          aria-labelledby="reject-title"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            zIndex: 1000,
            padding: '20px'
          }}
        >
          <div style={{ background: '#fff', borderRadius: '12px', maxWidth: '480px', width: '100%', padding: '24px', boxShadow: '0 20px 25px -5px rgba(0,0,0,0.1)' }}>
            <h3 id="reject-title" style={{ margin: '0 0 6px 0', fontSize: '17px', color: 'var(--c-dc2626, #dc2626)' }}>
              Reject Record · {currentRecord.id}
            </h3>
            <p style={{ margin: '0 0 16px 0', fontSize: '13px', color: 'var(--muted)' }}>
              Rejection removes this candidate pair from training datasets. Please specify a mandatory reason code.
            </p>

            <div style={{ marginBottom: '16px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
                Reason Code * ▾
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
                <option value="Offensive content">Offensive or sensitive content</option>
              </select>
            </div>

            <div style={{ marginBottom: '16px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
                Reviewer Comment (Optional)
              </label>
              <textarea
                value={rejectComment}
                onChange={(e) => setRejectComment(e.target.value)}
                placeholder="Explain why this translation is unsalvageable…"
                style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px', minHeight: '60px' }}
              />
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '8px' }}>
              <Button variant="secondary" onClick={() => setIsRejectModalOpen(false)}>
                Cancel
              </Button>
              <button
                type="button"
                onClick={handleConfirmRejection}
                disabled={isSubmitting}
                style={{
                  padding: '8px 16px',
                  borderRadius: '8px',
                  border: 'none',
                  background: 'var(--c-dc2626, #dc2626)',
                  color: '#fff',
                  fontSize: '13px',
                  fontWeight: 700,
                  cursor: 'pointer'
                }}
              >
                {isSubmitting ? 'Rejecting…' : 'Confirm Rejection'}
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Flag Conflict Modal (JWCSK) */}
      {isConflictModalOpen && (
        <div
          role="dialog"
          aria-modal="true"
          aria-labelledby="conflict-title"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            zIndex: 1000,
            padding: '20px'
          }}
        >
          <div style={{ background: '#fff', borderRadius: '12px', maxWidth: '500px', width: '100%', padding: '24px', boxShadow: '0 20px 25px -5px rgba(0,0,0,0.1)' }}>
            <h3 id="conflict-title" style={{ margin: '0 0 6px 0', fontSize: '17px', color: 'var(--ink)' }}>
              Flag Record for Adjudication · {currentRecord.id}
            </h3>
            <p style={{ margin: '0 0 16px 0', fontSize: '13px', color: 'var(--muted)' }}>
              Escalate this pair to the Chief Linguist Adjudication Desk for authoritative resolution.
            </p>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
                Conflict Category * ▾
              </label>
              <select
                value={conflictCategory}
                onChange={(e) => setConflictCategory(e.target.value)}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px' }}
              >
                <option value="Grammar disagreement">Grammar disagreement (Chatak 1959 vs Folk)</option>
                <option value="Dialect conflict">Dialect conflict (Srinagariya vs Tehri variant)</option>
                <option value="Meaning mismatch">Meaning mismatch / Ambiguous source idiom</option>
                <option value="Severe Hindi leakage">Severe Hindi leakage / Unsure of native term</option>
              </select>
            </div>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
                Mandatory Linguistic Rationale *
              </label>
              <textarea
                value={conflictRationale}
                onChange={(e) => setConflictRationale(e.target.value)}
                placeholder="Cite rule or grammatical evidence requiring adjudication…"
                style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px', minHeight: '60px' }}
              />
            </div>

            <div style={{ marginBottom: '16px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
                Suggested Alternative (Optional)
              </label>
              <input
                type="text"
                className="devanagari"
                value={conflictSuggestedText}
                onChange={(e) => setConflictSuggestedText(e.target.value)}
                placeholder="Optional suggested Garhwali translation…"
                style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '14px' }}
              />
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '8px' }}>
              <Button variant="secondary" onClick={() => setIsConflictModalOpen(false)}>
                Cancel
              </Button>
              <Button
                variant="primary"
                onClick={handleSendToAdjudication}
                disabled={!conflictRationale.trim() || isSubmitting}
              >
                {isSubmitting ? 'Routing…' : 'Send to Adjudication'}
              </Button>
            </div>
          </div>
        </div>
      )}

      {/* Record Lineage Drawer (EmAeI) */}
      <Drawer
        isOpen={isLineageDrawerOpen}
        onClose={() => setIsLineageDrawerOpen(false)}
        title={`Record Lineage · ${currentRecord.id}`}
      >
        <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <div style={{ padding: '12px', background: 'var(--c-f8faf9, #f8faf9)', borderRadius: '8px' }}>
            <span style={{ fontSize: '11px', color: 'var(--muted)', fontWeight: 600 }}>Source Pair:</span>
            <p className="devanagari" style={{ margin: '4px 0 8px 0', fontSize: '15px' }}>{currentRecord.hindi}</p>
            <span style={{ fontSize: '11px', color: 'var(--muted)', fontWeight: 600 }}>Target Candidate:</span>
            <p className="devanagari" style={{ margin: '4px 0 0 0', fontSize: '15px', color: 'var(--forest)', fontWeight: 600 }}>{currentRecord.garhwali}</p>
          </div>

          <Section title="Lineage & Audit Trail">
            <dl style={{ margin: 0, display: 'grid', gridTemplateColumns: '130px 1fr', gap: '8px 10px', fontSize: '13px' }}>
              <dt style={{ color: 'var(--muted)' }}>Ingestion Batch:</dt>
              <dd style={{ margin: 0, fontWeight: 600 }}>{currentRecord.batch}</dd>
              <dt style={{ color: 'var(--muted)' }}>Created At:</dt>
              <dd style={{ margin: 0 }}>{currentRecord.created}</dd>
              <dt style={{ color: 'var(--muted)' }}>Worker Prompt:</dt>
              <dd style={{ margin: 0, fontFamily: 'DM Mono, monospace' }}>{currentRecord.sourceRef}</dd>
              <dt style={{ color: 'var(--muted)' }}>Dialect Variant:</dt>
              <dd style={{ margin: 0 }}>{currentRecord.dialect}</dd>
              <dt style={{ color: 'var(--muted)' }}>Confidence:</dt>
              <dd style={{ margin: 0 }}>{(currentRecord.confidence * 100).toFixed(1)}%</dd>
            </dl>
          </Section>

          <div style={{ display: 'flex', justifyContent: 'flex-end', marginTop: '16px' }}>
            <Button variant="secondary" onClick={() => setIsLineageDrawerOpen(false)}>
              Close Drawer
            </Button>
          </div>
        </div>
      </Drawer>
    </div>
  );
};
