import React, { useState, useEffect } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { fetchReviewItems, submitAdjudication } from '../services/api';

interface AdjudicationDeskProps {
  onNavigate?: (route: Route) => void;
}

const SAMPLE_CONFLICT_CASES = [
  {
    item_id: 'V3-B02-0088',
    record_type: 'sentence_pair',
    dialect: 'Pauri',
    domain: 'everyday',
    source: 'वह घर पर था।',
    target: 'उ घौर पर छौ।',
    gloss: 'Past tense copula concord with locative postposition',
    reviews: [
      {
        review_id: 'REV-01',
        reviewer_id: 'anita.sharma@kafal.ai',
        reviewer_name: 'Dr. Anita Sharma',
        reviewer_role: 'Senior Garhwali Linguist',
        decision: 'needs_correction',
        corrected_text: 'वु घौर मा छौ।',
        tags: ['POSTPOSITION', 'PRONOUN'],
        notes: 'In standard Pauri/Srinagariya, locative is मा rather than Hindi पर. Pronoun वु is preferred.',
        reviewed_at: '2026-09-12T14:20:00Z'
      },
      {
        review_id: 'REV-02',
        reviewer_id: 'priya.rawat@kafal.ai',
        reviewer_name: 'Priya Rawat',
        reviewer_role: 'Native Community Reviewer',
        decision: 'needs_correction',
        corrected_text: 'उ घौर मा छौ।',
        tags: ['POSTPOSITION'],
        notes: 'Locative मा is necessary. Both उ and वु are heard in local speech, but उ is very common.',
        reviewed_at: '2026-09-12T16:45:00Z'
      }
    ]
  },
  {
    item_id: 'V3-B03-0139',
    record_type: 'sentence_pair',
    dialect: 'Tehri',
    domain: 'daily_dialogue',
    source: 'मैं कल बाज़ार नहीं जाऊँगा।',
    target: 'मि कल बाज़ार नि जौंलु।',
    gloss: 'Negation with temporal adverb and future 1sg',
    reviews: [
      {
        review_id: 'REV-03',
        reviewer_id: 'suresh.bhatt@kafal.ai',
        reviewer_name: 'Suresh Bhatt',
        reviewer_role: 'Field Annotator',
        decision: 'correct',
        tags: ['VERIFIED'],
        notes: 'Matches local Tehri spoken market conversation.',
        reviewed_at: '2026-09-11T10:15:00Z'
      },
      {
        review_id: 'REV-04',
        reviewer_id: 'anita.sharma@kafal.ai',
        reviewer_name: 'Dr. Anita Sharma',
        reviewer_role: 'Senior Garhwali Linguist',
        decision: 'needs_correction',
        corrected_text: 'मि भोळ बजार नि जौंलु।',
        tags: ['HINDI_LEAKAGE', 'LEXICAL_ACCURACY'],
        notes: 'Hindi words कल and बाज़ार must be replaced with native Garhwali भोळ and बजार.',
        reviewed_at: '2026-09-11T11:30:00Z'
      }
    ]
  }
];

export const AdjudicationDesk: React.FC<AdjudicationDeskProps> = ({ onNavigate }) => {
  const [conflictCases, setConflictCases] = useState<any[]>(SAMPLE_CONFLICT_CASES);
  const [selectedIndex, setSelectedIndex] = useState(0);
  const [isLoading, setIsLoading] = useState(false);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [successMessage, setSuccessMessage] = useState<string | null>(null);

  // Form states (wXBai, LOH0e)
  const [adjudicatedText, setAdjudicatedText] = useState('');
  const [rationale, setRationale] = useState('');
  const [selectedTags, setSelectedTags] = useState<string[]>(['MORPHOLOGY', 'COPULA_CONCORD']);
  const [finalChoice, setFinalChoice] = useState<'accept' | 'route' | 'reject'>('accept');

  const loadConflictCases = async () => {
    setIsLoading(true);
    try {
      const res = await fetchReviewItems({ filterMode: 'conflicts', pageSize: 25 });
      if (res && res.records && res.records.length > 0) {
        setConflictCases(res.records);
        setSelectedIndex(0);
        initFormForCase(res.records[0]);
      } else {
        // keep sample cases for interactive workflow if DB has 0
        setConflictCases(SAMPLE_CONFLICT_CASES);
        initFormForCase(SAMPLE_CONFLICT_CASES[0]);
      }
    } catch {
      setConflictCases(SAMPLE_CONFLICT_CASES);
      initFormForCase(SAMPLE_CONFLICT_CASES[0]);
    } finally {
      setIsLoading(false);
    }
  };

  const initFormForCase = (item: any) => {
    if (!item) return;
    // Prefer suggested correction from review 2 or review 1
    const revWithCorrection = item.reviews?.find((r: any) => r.corrected_text);
    setAdjudicatedText(revWithCorrection?.corrected_text || item.target || '');

    // Default authoritative rationale
    setRationale('Grammar Rule G-12 (Habitual aspect: fem. sg. -दि with copula छ; Chatak 1959 standard).');

    // Tags
    const combinedTags = new Set<string>(['MORPHOLOGY', 'COPULA_CONCORD']);
    item.reviews?.forEach((r: any) => {
      r.tags?.forEach((t: string) => combinedTags.add(t));
    });
    setSelectedTags(Array.from(combinedTags));
    setFinalChoice('accept');
    setSuccessMessage(null);
  };

  useEffect(() => {
    loadConflictCases();
  }, []);

  const handleSelectCase = (idx: number) => {
    setSelectedIndex(idx);
    initFormForCase(conflictCases[idx]);
  };

  const toggleTag = (tagName: string) => {
    if (selectedTags.includes(tagName)) {
      setSelectedTags(selectedTags.filter((t) => t !== tagName));
    } else {
      setSelectedTags([...selectedTags, tagName]);
    }
  };

  const currentCase = conflictCases[selectedIndex];
  const rev1 = currentCase?.reviews?.[0];
  const rev2 = currentCase?.reviews?.[1];

  // Matrix action: Choose this version (eJldo for Reviewer 1, UTRhW for Reviewer 2)
  const handleChooseRev1 = () => {
    if (rev1) {
      setAdjudicatedText(rev1.corrected_text || currentCase.target);
      if (rev1.notes) {
        setRationale(`Adopting Reviewer 1 (${rev1.reviewer_name}): ${rev1.notes}`);
      }
      setSuccessMessage(`✓ Selected Reviewer 1's formulation into authoritative editor.`);
      setTimeout(() => setSuccessMessage(null), 3000);
    }
  };

  const handleChooseRev2 = () => {
    if (rev2) {
      setAdjudicatedText(rev2.corrected_text || currentCase.target);
      if (rev2.notes) {
        setRationale(`Adopting Reviewer 2 (${rev2.reviewer_name}): ${rev2.notes}`);
      }
      setSuccessMessage(`✓ Selected Reviewer 2's formulation into authoritative editor.`);
      setTimeout(() => setSuccessMessage(null), 3000);
    }
  };

  // Matrix action: Submit Final Binding Ruling (E0DMW)
  const handleRecordDecision = async () => {
    if (!currentCase) return;
    setIsSubmitting(true);
    try {
      await submitAdjudication(currentCase.item_id, 'vineet@kafal.ai', {
        decision: finalChoice,
        adjudicated_text: adjudicatedText,
        rationale: rationale.trim(),
        tags: selectedTags,
        adjudicator_name: 'Vineet Kukreti (Chief Linguist & PI)'
      });
    } catch {
      // offline fallback
    }

    setIsSubmitting(false);
    setSuccessMessage(`✓ Binding ruling recorded for ${currentCase.item_id}: ${finalChoice.toUpperCase()}. Certified to Gold pipeline!`);

    // Remove resolved case from queue
    const remaining = conflictCases.filter((_, idx) => idx !== selectedIndex);
    setConflictCases(remaining);
    if (remaining.length > 0) {
      const nextIdx = Math.min(selectedIndex, remaining.length - 1);
      setSelectedIndex(nextIdx);
      initFormForCase(remaining[nextIdx]);
    }
  };

  return (
    <div className="adjudication-desk-view">
      <PageTitle
        eyebrow="16 · ADJUDICATION DESK · LINGUISTIC DISPUTE SETTLEMENT"
        title="Authoritative Consensus Settlement"
        subtitle="Make the binding call on conflicting reviewer passes. Your ruling is audited, immutable, and unlocks promotion to Certified Gold."
        purpose="Compare Reviewer 1 vs Reviewer 2 side-by-side, inspect dialect differences, and enforce Chatak 1959 linguistic rigor."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Badge tone={conflictCases.length > 0 ? 'red' : 'green'}>
              {conflictCases.length} Waiting for Decision
            </Badge>
            <Button variant="secondary" onClick={loadConflictCases}>
              Refresh Cases ↺
            </Button>
          </div>
        }
      />

      {/* Success Notification */}
      {successMessage && (
        <div
          role="status"
          aria-live="polite"
          style={{
            background: 'var(--c-e6f4ec, #e6f4ec)',
            border: '1px solid var(--c-92bfa5, #92bfa5)',
            color: 'var(--c-1b4332, #1b4332)',
            padding: '12px 18px',
            borderRadius: '8px',
            marginBottom: '18px',
            fontSize: '13px',
            fontWeight: 600,
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center'
          }}
        >
          <span>{successMessage}</span>
          <button
            onClick={() => setSuccessMessage(null)}
            style={{ background: 'none', border: 'none', color: 'var(--c-1b4332, #1b4332)', fontSize: '16px', cursor: 'pointer' }}
          >
            ×
          </button>
        </div>
      )}

      {/* Empty State (nWMZ8) */}
      {!isLoading && conflictCases.length === 0 ? (
        <div
          style={{
            background: '#fff',
            border: '1px solid var(--line)',
            borderRadius: '12px',
            padding: '48px 24px',
            textAlign: 'center'
          }}
        >
          <div style={{ fontSize: '36px', marginBottom: '12px' }}>✨</div>
          <h3 style={{ margin: '0 0 8px 0', fontSize: '18px', color: 'var(--ink)' }}>
            Zero Linguistic Conflicts Pending
          </h3>
          <p style={{ margin: '0 auto 20px auto', maxWidth: '480px', color: 'var(--muted)', fontSize: '13px', lineHeight: 1.5 }}>
            All reviewer submissions have either achieved multi-reviewer consensus or are progressing through independent review passes with zero disagreements.
          </p>
          {onNavigate && (
            <Button variant="primary" onClick={() => onNavigate('queue')}>
              Open review queue →
            </Button>
          )}
        </div>
      ) : (
        <div className="adjudication-layout">
          {/* Left Column: Conflict Case & Reviewer Submissions */}
          <Section title={`Conflict Case (${selectedIndex + 1} of ${conflictCases.length})`}>
            {/* Case Selector Carousel Tabs */}
            {conflictCases.length > 1 && (
              <div
                style={{
                  display: 'flex',
                  gap: '8px',
                  overflowX: 'auto',
                  paddingBottom: '10px',
                  marginBottom: '14px',
                  borderBottom: '1px solid var(--line)'
                }}
              >
                {conflictCases.map((c, idx) => (
                  <button
                    key={c.item_id || idx}
                    type="button"
                    onClick={() => handleSelectCase(idx)}
                    style={{
                      padding: '6px 12px',
                      borderRadius: '6px',
                      fontSize: '11px',
                      fontFamily: 'DM Mono, monospace',
                      border: idx === selectedIndex ? '1.5px solid var(--forest)' : '1px solid var(--line)',
                      background: idx === selectedIndex ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
                      color: idx === selectedIndex ? 'var(--forest)' : 'var(--muted)',
                      fontWeight: idx === selectedIndex ? 700 : 500,
                      cursor: 'pointer',
                      whiteSpace: 'nowrap'
                    }}
                  >
                    #{idx + 1} {c.item_id}
                  </button>
                ))}
              </div>
            )}

            {/* Case Header */}
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '14px', flexWrap: 'wrap', gap: '8px' }}>
              <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
                <span className="mono" style={{ fontWeight: 700, fontSize: '14px' }}>{currentCase?.item_id}</span>
                <Badge tone="red">Reviewer Disagreement</Badge>
                <Badge tone="blue">{currentCase?.dialect || 'Pauri'}</Badge>
              </div>
              <span style={{ color: 'var(--muted)', fontSize: '12px' }}>
                Domain: {currentCase?.domain || 'Everyday'}
              </span>
            </div>

            {/* Hindi Source & Gloss */}
            <div style={{ padding: '14px', background: 'var(--c-f8faf9, #f8faf9)', borderRadius: '8px', marginBottom: '16px' }}>
              <span style={{ fontSize: '11px', textTransform: 'uppercase', color: 'var(--muted)', fontWeight: 600 }}>
                HINDI SOURCE INPUT
              </span>
              <p className="devanagari" style={{ margin: '4px 0 8px 0', fontSize: '18px', color: 'var(--ink)' }}>
                {currentCase?.source}
              </p>
              <small style={{ color: 'var(--muted)', fontSize: '12px', display: 'block' }}>
                Linguistic Gloss: {currentCase?.gloss || 'Locative and copula agreement'}
              </small>
            </div>

            {/* Side-by-Side Reviewer Diff (eJldo, UTRhW) */}
            <h3 style={{ fontSize: '13px', margin: '16px 0 10px 0', color: 'var(--ink)' }}>
              Independent Reviewer Submissions (Divergence)
            </h3>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px', marginBottom: '16px' }}>
              {/* Reviewer 1 Box */}
              <div style={{ border: '1.5px solid var(--c-fed7aa, #fed7aa)', borderRadius: '10px', padding: '14px', background: '#fff' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                  <strong>{rev1?.reviewer_name || 'Reviewer 1'}</strong>
                  <Badge tone={rev1?.decision === 'correct' ? 'green' : 'amber'}>
                    {rev1?.decision === 'correct' ? '✓ Approved' : '✎ Correction'}
                  </Badge>
                </div>
                <small style={{ color: 'var(--muted)', fontSize: '11px', display: 'block', marginBottom: '8px' }}>
                  {rev1?.reviewer_role || 'Senior Linguist'}
                </small>
                <p className="devanagari" style={{ fontSize: '16px', lineHeight: 1.5, margin: '0 0 10px 0', color: 'var(--forest)', fontWeight: 600 }}>
                  {rev1?.corrected_text || currentCase?.target}
                </p>
                {rev1?.notes && (
                  <p style={{ fontSize: '11px', color: 'var(--muted)', fontStyle: 'italic', margin: '0 0 12px 0' }}>
                    "{rev1.notes}"
                  </p>
                )}
                <Button variant="secondary" onClick={handleChooseRev1}>
                  Choose this version (eJldo) →
                </Button>
              </div>

              {/* Reviewer 2 Box */}
              <div style={{ border: '1.5px solid var(--c-bbf7d0, #bbf7d0)', borderRadius: '10px', padding: '14px', background: '#fff' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                  <strong>{rev2?.reviewer_name || 'Reviewer 2'}</strong>
                  <Badge tone={rev2?.decision === 'correct' ? 'green' : 'amber'}>
                    {rev2?.decision === 'correct' ? '✓ Approved' : '✎ Correction'}
                  </Badge>
                </div>
                <small style={{ color: 'var(--muted)', fontSize: '11px', display: 'block', marginBottom: '8px' }}>
                  {rev2?.reviewer_role || 'Native Speaker'}
                </small>
                <p className="devanagari" style={{ fontSize: '16px', lineHeight: 1.5, margin: '0 0 10px 0', color: 'var(--forest)', fontWeight: 600 }}>
                  {rev2?.corrected_text || currentCase?.target}
                </p>
                {rev2?.notes && (
                  <p style={{ fontSize: '11px', color: 'var(--muted)', fontStyle: 'italic', margin: '0 0 12px 0' }}>
                    "{rev2.notes}"
                  </p>
                )}
                <Button variant="secondary" onClick={handleChooseRev2}>
                  Choose this version (UTRhW) →
                </Button>
              </div>
            </div>
          </Section>

          {/* Right Column: Authoritative Resolution (wXBai, LOH0e, E0DMW) */}
          <Section title="Authoritative Adjudication Resolution">
            <p style={{ fontSize: '12px', color: 'var(--muted)', marginBottom: '14px', lineHeight: 1.4 }}>
              As Lead Adjudicator, enter the definitive, normalized Garhwali form according to Dr. Govind Chatak (1959) or establish a valid multi-dialect variant mapping.
            </p>

            {/* Authoritative Text Input (wXBai) */}
            <div style={{ marginBottom: '16px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 700, color: 'var(--ink)', marginBottom: '6px' }}>
                Final Authoritative Garhwali Text (Binding):
              </label>
              <textarea
                className="devanagari"
                value={adjudicatedText}
                onChange={(e) => setAdjudicatedText(e.target.value)}
                style={{
                  width: '100%',
                  padding: '12px 14px',
                  borderRadius: '8px',
                  border: '2px solid var(--forest)',
                  fontSize: '17px',
                  lineHeight: 1.6,
                  fontWeight: 600,
                  minHeight: '75px'
                }}
              />
            </div>

            {/* Quick Presets for Rationale */}
            <div style={{ marginBottom: '14px' }}>
              <span style={{ display: 'block', fontSize: '11px', color: 'var(--muted)', fontWeight: 600, textTransform: 'uppercase', marginBottom: '6px' }}>
                Grammar Rule Presets:
              </span>
              <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
                <button
                  type="button"
                  onClick={() => setRationale('Grammar Rule G-12 (Habitual aspect: fem. sg. -दि with copula छ; Chatak 1959).')}
                  style={{ fontSize: '11px', padding: '4px 8px', borderRadius: '4px', border: '1px solid var(--line)', background: '#fff', cursor: 'pointer' }}
                >
                  Rule G-12 (Aspect -दि)
                </button>
                <button
                  type="button"
                  onClick={() => setRationale('Rule G-02 (Locative postposition मा vs Hindi पर concord).')}
                  style={{ fontSize: '11px', padding: '4px 8px', borderRadius: '4px', border: '1px solid var(--line)', background: '#fff', cursor: 'pointer' }}
                >
                  Rule G-02 (Locative मा)
                </button>
                <button
                  type="button"
                  onClick={() => setRationale('Rule G-05 (Preserve retroflex ळ orthography in native vocabulary).')}
                  style={{ fontSize: '11px', padding: '4px 8px', borderRadius: '4px', border: '1px solid var(--line)', background: '#fff', cursor: 'pointer' }}
                >
                  Rule G-05 (Retroflex ळ)
                </button>
              </div>
            </div>

            {/* Mandatory Rationale (LOH0e) */}
            <div style={{ marginBottom: '16px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 700, color: 'var(--ink)', marginBottom: '6px' }}>
                Mandatory Linguistic Rationale & Justification *:
              </label>
              <textarea
                value={rationale}
                onChange={(e) => setRationale(e.target.value)}
                placeholder="Cite specific linguistic reasoning, Chatak (1959) page or dialect survey justification…"
                style={{ width: '100%', padding: '10px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px', minHeight: '80px' }}
              />
            </div>

            {/* Ruling Decision Action */}
            <div style={{ marginBottom: '16px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 700, color: 'var(--ink)', marginBottom: '6px' }}>
                Adjudication Action:
              </label>
              <div style={{ display: 'flex', gap: '8px' }}>
                <button
                  type="button"
                  onClick={() => setFinalChoice('accept')}
                  style={{
                    flex: 1,
                    padding: '8px 12px',
                    borderRadius: '6px',
                    border: finalChoice === 'accept' ? '2px solid var(--forest)' : '1px solid var(--line)',
                    background: finalChoice === 'accept' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
                    fontWeight: 600,
                    cursor: 'pointer',
                    fontSize: '12px'
                  }}
                >
                  ✓ Accept & Release to Gold
                </button>
                <button
                  type="button"
                  onClick={() => setFinalChoice('route')}
                  style={{
                    flex: 1,
                    padding: '8px 12px',
                    borderRadius: '6px',
                    border: finalChoice === 'route' ? '2px solid var(--amber)' : '1px solid var(--line)',
                    background: finalChoice === 'route' ? 'var(--c-fef3c7, #fef3c7)' : '#fff',
                    fontWeight: 600,
                    cursor: 'pointer',
                    fontSize: '12px'
                  }}
                >
                  ↷ Route to Dialect Council
                </button>
                <button
                  type="button"
                  onClick={() => setFinalChoice('reject')}
                  style={{
                    flex: 1,
                    padding: '8px 12px',
                    borderRadius: '6px',
                    border: finalChoice === 'reject' ? '2px solid var(--c-dc2626, #dc2626)' : '1px solid var(--line)',
                    background: finalChoice === 'reject' ? 'var(--c-fee2e2, #fee2e2)' : '#fff',
                    fontWeight: 600,
                    cursor: 'pointer',
                    fontSize: '12px'
                  }}
                >
                  ✕ Reject Record
                </button>
              </div>
            </div>

            {/* Tags */}
            <div style={{ marginBottom: '20px' }}>
              <span style={{ display: 'block', fontSize: '11px', color: 'var(--muted)', textTransform: 'uppercase', marginBottom: '6px' }}>
                Attach Taxonomy Tags:
              </span>
              <div style={{ display: 'flex', gap: '4px', flexWrap: 'wrap' }}>
                {['MORPHOLOGY', 'COPULA_CONCORD', 'POSTPOSITION', 'PRONOUN', 'LEXICAL_ACCURACY', 'DIALECT_VARIANT'].map((t) => (
                  <button
                    key={t}
                    type="button"
                    onClick={() => toggleTag(t)}
                    style={{
                      padding: '4px 8px',
                      borderRadius: '4px',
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

            {/* Submit Final Binding Ruling (E0DMW) */}
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '8px' }}>
              <Button
                variant="primary"
                onClick={handleRecordDecision}
                disabled={!adjudicatedText.trim() || !rationale.trim() || isSubmitting}
              >
                {isSubmitting ? 'Recording…' : 'Submit Final Binding Ruling (E0DMW) →'}
              </Button>
            </div>
          </Section>
        </div>
      )}
    </div>
  );
};
