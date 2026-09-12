import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { fetchReviewItems, submitAdjudication } from '../services/api';

interface AdjudicationDeskProps {
  onNavigate?: (route: string) => void;
}

export const AdjudicationDesk: React.FC<AdjudicationDeskProps> = ({ onNavigate }) => {
  const [conflictCases, setConflictCases] = useState<any[]>([]);
  const [selectedIndex, setSelectedIndex] = useState(0);
  const [isLoading, setIsLoading] = useState(true);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [successMessage, setSuccessMessage] = useState<string | null>(null);

  // Form states
  const [adjudicatedText, setAdjudicatedText] = useState('');
  const [rationale, setRationale] = useState('');
  const [selectedTags, setSelectedTags] = useState<string[]>(['MORPHOLOGY', 'GENDER_NUMBER']);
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
        setConflictCases([]);
      }
    } catch (err) {
      console.error('Failed to load conflict cases:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const initFormForCase = (item: any) => {
    if (!item) return;
    // Prefer any suggested correction from the reviews if available, or the item target
    const reviewWithCorrection = item.reviews?.find((r: any) => r.corrected_text);
    setAdjudicatedText(reviewWithCorrection?.corrected_text || item.target || '');
    
    // Default rationale based on reviews
    const hasNotes = item.reviews?.find((r: any) => r.notes)?.notes;
    setRationale(hasNotes ? `Adjudication confirmed: ${hasNotes}` : 'Confirmed against Dr. Govind Chatak (1959) standard grammar.');

    // Collect tags from reviews or defaults
    const combinedTags = new Set<string>(['MORPHOLOGY']);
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

  const handleRecordDecision = async () => {
    if (!currentCase) return;
    setIsSubmitting(true);
    try {
      const res = await submitAdjudication(currentCase.item_id, 'vineet@kafal.ai', {
        decision: finalChoice,
        adjudicated_text: adjudicatedText,
        rationale: rationale.trim(),
        tags: selectedTags,
        adjudicator_name: 'Vineet Kukreti (Chief Linguist)'
      });

      if (res && res.ok) {
        setSuccessMessage(`✓ Case ${currentCase.item_id} successfully adjudicated with status: ${res.status?.toUpperCase()}`);
        // Remove resolved case from local state
        const remaining = conflictCases.filter((_, idx) => idx !== selectedIndex);
        setConflictCases(remaining);
        if (remaining.length > 0) {
          const nextIdx = Math.min(selectedIndex, remaining.length - 1);
          setSelectedIndex(nextIdx);
          initFormForCase(remaining[nextIdx]);
        }
      }
    } catch (err) {
      console.error('Adjudication submission error:', err);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="adjudication-desk-view">
      <PageTitle
        eyebrow="QUALITY CONTROL / ADJUDICATION"
        title="Adjudication Desk"
        subtitle="Make the authoritative call on conflicts. Your decision is immutable and unlocks promotion to Gold."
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

      {successMessage && (
        <div style={{
          background: 'var(--c-e6f4ec, #e6f4ec)',
          border: '1px solid var(--c-92bfa5, #92bfa5)',
          color: 'var(--c-1b4332, #1b4332)',
          padding: '12px 16px',
          borderRadius: '8px',
          marginBottom: '16px',
          fontSize: '13px',
          fontWeight: 600
        }}>
          {successMessage}
        </div>
      )}

      {isLoading ? (
        <div style={{ padding: '60px', textAlign: 'center', color: 'var(--muted)' }}>
          Loading conflict cases from MongoDB…
        </div>
      ) : conflictCases.length === 0 ? (
        <div style={{
          background: 'var(--c-ffffff, #fff)',
          border: '1px solid var(--line)',
          borderRadius: '12px',
          padding: '48px 24px',
          textAlign: 'center'
        }}>
          <div style={{ fontSize: '36px', marginBottom: '12px' }}>✨</div>
          <h3 style={{ margin: '0 0 8px 0', fontSize: '18px', color: 'var(--ink)' }}>
            No Conflicts Pending Adjudication
          </h3>
          <p style={{ margin: '0 auto 20px auto', maxWidth: '480px', color: 'var(--muted)', fontSize: '13px', lineHeight: 1.5 }}>
            All reviewer submissions have either achieved multi-reviewer consensus or are progressing through independent review passes with zero disagreements.
          </p>
          {onNavigate && (
            <Button variant="primary" onClick={() => onNavigate('queue')}>
              Go to Collaborative Review Hub →
            </Button>
          )}
        </div>
      ) : (
        <div className="adjudication-layout">
          {/* Left Column: Conflict Case Details */}
          <Section title={`Conflict Case (${selectedIndex + 1} of ${conflictCases.length})`}>
            {/* Case Selector Carousel Tabs if multiple cases exist */}
            {conflictCases.length > 1 && (
              <div style={{
                display: 'flex',
                gap: '8px',
                overflowX: 'auto',
                paddingBottom: '12px',
                marginBottom: '14px',
                borderBottom: '1px solid var(--line)'
              }}>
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
                      background: idx === selectedIndex ? 'var(--c-e6f4ec, #e6f4ec)' : 'var(--c-ffffff, #fff)',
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

            <div className="adjudication-id">
              <span className="mono" style={{ fontWeight: 700 }}>{currentCase?.item_id}</span>
              <Badge tone="red">Reviewer Disagreement</Badge>
              <Badge tone="blue">{currentCase?.record_type?.toUpperCase() || 'ASSET'}</Badge>
              <span style={{ marginLeft: 'auto', color: 'var(--muted)' }}>
                {currentCase?.dialect || 'standard'} · {currentCase?.domain || 'general'}
              </span>
            </div>

            <div className="context-pair">
              <div>
                <span>HINDI SOURCE / INPUT</span>
                <p className="devanagari">{currentCase?.source || '—'}</p>
              </div>
              <div>
                <span>CONTEXT & GRAMMAR GLOSS</span>
                <p>{currentCase?.gloss || currentCase?.domain || 'General context'}</p>
              </div>
            </div>

            <h3 style={{ fontSize: '13px', margin: '16px 0 10px 0', color: 'var(--ink)' }}>
              Independent Reviewer Submissions ({currentCase?.reviews?.length || 0})
            </h3>

            {(!currentCase?.reviews || currentCase.reviews.length === 0) ? (
              <div className="decision-card">
                <div className="avatar avatar-blue">?</div>
                <div>
                  <strong>Preliminary Candidate</strong>
                  <small>Awaiting review submissions</small>
                  <p className="devanagari">{currentCase?.target}</p>
                </div>
              </div>
            ) : (
              currentCase.reviews.map((r: any, idx: number) => {
                const isCorrection = r.decision === 'needs_correction';
                const isReject = r.decision === 'reject' || r.decision === 'no';
                const isAccept = r.decision === 'correct' || r.decision === 'yes';
                const avatarClass = idx % 2 === 0 ? 'avatar avatar-coral' : 'avatar avatar-blue';
                const initials = r.reviewer_name
                  ? r.reviewer_name.split(' ').map((n: string) => n[0]).join('').slice(0, 2).toUpperCase()
                  : (r.reviewer_id ? r.reviewer_id.slice(0, 2).toUpperCase() : 'REV');

                return (
                  <div className="decision-card" key={r.review_id || idx} style={{
                    borderColor: isCorrection ? 'var(--c-fed7aa, #fed7aa)' : isReject ? 'var(--c-fca5a5, #fca5a5)' : 'var(--c-bbf7d0, #bbf7d0)'
                  }}>
                    <div className={avatarClass}>{initials}</div>
                    <div style={{ flex: 1 }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                        <strong>{r.reviewer_name || r.reviewer_id}</strong>
                        <Badge tone={isAccept ? 'green' : isCorrection ? 'amber' : 'red'}>
                          {isAccept ? '✓ Approved Correct' : isCorrection ? '✎ Needs Correction' : '✕ Rejected'}
                        </Badge>
                      </div>
                      <small>
                        {r.reviewer_role ? `${r.reviewer_role.toUpperCase()} · ` : ''}
                        {r.reviewed_at ? new Date(r.reviewed_at).toLocaleString() : 'Recent'}
                      </small>
                      <p className="devanagari">
                        {r.corrected_text || currentCase.target}
                      </p>
                      {r.tags && r.tags.length > 0 && (
                        <div style={{ display: 'flex', gap: '4px', flexWrap: 'wrap', marginBottom: '6px' }}>
                          {r.tags.map((t: string) => (
                            <Tag key={t} name={t} color={isAccept ? 'green' : 'amber'} />
                          ))}
                        </div>
                      )}
                      {r.notes && (
                        <div style={{
                          fontSize: '11px',
                          color: 'var(--c-4e6b61, #4e6b61)',
                          background: 'var(--c-f4f8f5, #f4f8f5)',
                          padding: '6px 8px',
                          borderRadius: '6px',
                          marginTop: '6px',
                          fontStyle: 'italic'
                        }}>
                          "{r.notes}"
                        </div>
                      )}
                    </div>
                  </div>
                );
              })
            )}
          </Section>

          {/* Right Column: Authoritative Resolution */}
          <Section title="Authoritative Adjudication Resolution">
            <p className="muted" style={{ fontSize: '12px', marginBottom: '14px', lineHeight: 1.4 }}>
              As Lead Adjudicator, your decision establishes the canonical ground truth and resolves reviewer disagreements with an immutable audit record.
            </p>

            <label className="field">
              <span style={{ fontWeight: 600, fontSize: '12px' }}>Canonical Garhwali Gold Form:</span>
              <input
                className="devanagari"
                style={{ fontSize: '16px', fontWeight: 600, padding: '10px 12px' }}
                value={adjudicatedText}
                onChange={(e) => setAdjudicatedText(e.target.value)}
                placeholder="Enter verified Garhwali sentence/word…"
              />
            </label>

            <div style={{ marginTop: '12px', marginBottom: '6px' }}>
              <span style={{ fontSize: '11px', fontWeight: 600, color: 'var(--muted)' }}>Linguistic Tags:</span>
              <div className="tag-cloud" style={{ display: 'flex', gap: '6px', flexWrap: 'wrap', marginTop: '6px' }}>
                {['MORPHOLOGY', 'GENDER_NUMBER', 'PAST_COPULA', 'VERIFIED_GOLD', 'HONORIFIC', 'CONCORD', 'LEXICAL_CHOICE'].map((tag) => {
                  const isSelected = selectedTags.includes(tag);
                  return (
                    <button
                      key={tag}
                      type="button"
                      onClick={() => toggleTag(tag)}
                      style={{
                        padding: '3px 8px',
                        borderRadius: '4px',
                        fontSize: '10px',
                        fontWeight: 600,
                        border: isSelected ? '1px solid var(--forest)' : '1px solid var(--c-d1d5db, #d1d5db)',
                        background: isSelected ? 'var(--forest)' : 'var(--c-f9fafb, #f9fafb)',
                        color: isSelected ? 'var(--c-ffffff, #fff)' : 'var(--c-4b5563, #4b5563)',
                        cursor: 'pointer'
                      }}
                    >
                      {isSelected ? `✓ ${tag}` : `+ ${tag}`}
                    </button>
                  );
                })}
              </div>
            </div>

            <label className="field" style={{ marginTop: '12px' }}>
              <span style={{ fontWeight: 600, fontSize: '12px' }}>
                Adjudicator Rationale & Citation <i>(Required for audit)</i>:
              </span>
              <textarea
                value={rationale}
                onChange={(e) => setRationale(e.target.value)}
                rows={3}
                placeholder="e.g. Verified masculine past copula छौ as per Chatak (1959) page 145."
              />
            </label>

            <div className="final-choice">
              <button
                type="button"
                className={finalChoice === 'accept' ? 'selected' : ''}
                onClick={() => setFinalChoice('accept')}
              >
                ✓ Accept canonical form into Gold (Status: GOLD)
              </button>
              <button
                type="button"
                className={finalChoice === 'route' ? 'selected' : ''}
                onClick={() => setFinalChoice('route')}
              >
                ↺ Route to native field elicitation
              </button>
              <button
                type="button"
                className={finalChoice === 'reject' ? 'selected' : ''}
                onClick={() => setFinalChoice('reject')}
              >
                × Reject candidate completely (Status: REJECTED)
              </button>
            </div>

            <Button
              variant="primary"
              onClick={handleRecordDecision}
              disabled={isSubmitting || !adjudicatedText.trim() || !rationale.trim()}
            >
              {isSubmitting ? 'Recording Decision…' : 'Record Immutable Gold Decision →'}
            </Button>

            <small className="immutable">
              🔒 This action creates an immutable SHA-256 audit entry with your digital signature and resolves the conflict permanently in the database.
            </small>
          </Section>
        </div>
      )}
    </div>
  );
};
