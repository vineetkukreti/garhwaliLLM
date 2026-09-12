import React, { useState, useEffect } from 'react';
import { Route, ReviewDecision } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { ERROR_TAG_TAXONOMY } from '../data/sampleCorpus';

export const SentenceReview: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  const [decision, setDecision] = useState<ReviewDecision | 'skip'>(null);
  const [selectedTags, setSelectedTags] = useState<string[]>([]);
  const [correction, setCorrection] = useState('');
  const [remarks, setRemarks] = useState('');
  const [saved, setSaved] = useState(false);
  const [undoActive, setUndoActive] = useState(false);
  const [undoTimer, setUndoTimer] = useState<any>(null);

  const pair = {
    id: 'V3-B03-0142',
    sourceId: 'ai_pool_v3_batch_003',
    direction: 'Hindi → Garhwali',
    hindi: 'मैं कल गाँव जा रहा हूँ।',
    garhwali: 'मि काल गौं जाणु छौं।',
    confidence: 0.84,
    flags: ['HINDI_LEAKAGE', 'PROGRESSIVE_ASPECT'],
    provenance: 'ai_generated_candidate',
    batch: 'B-03',
    created: '05 Sep 2026, 18:42',
    sourceRef: 'plans/worker_prompts/B-03.md',
    translator: 'synthetic-worker-03'
  };

  const toggleTag = (tag: string) => {
    setSelectedTags((curr) =>
      curr.includes(tag) ? curr.filter((x) => x !== tag) : [...curr, tag]
    );
  };

  const canSubmit =
    decision === 'correct' ||
    (decision === 'needs' && correction.trim().length > 0 && selectedTags.length > 0) ||
    (decision === 'reject' && selectedTags.length > 0) ||
    decision === 'skip';

  const handleSave = () => {
    setSaved(true);
    setUndoActive(true);
    const timer = setTimeout(() => {
      onNavigate('queue');
    }, 4500);
    setUndoTimer(timer);
  };

  const handleUndo = () => {
    if (undoTimer) clearTimeout(undoTimer);
    setSaved(false);
    setUndoActive(false);
  };

  useEffect(() => {
    const handleKey = (e: KeyboardEvent) => {
      if (['INPUT', 'TEXTAREA'].includes((e.target as HTMLElement)?.tagName || '')) return;
      const k = e.key.toLowerCase();
      if (k === '1' || k === 'a') setDecision('correct');
      if (k === '2' || k === 'c') {
        setDecision('needs');
        if (!correction) setCorrection(pair.garhwali);
      }
      if (k === '3' || k === 'r') setDecision('reject');
      if (k === 's') setDecision('skip');
      if (k === 'enter' && canSubmit) {
        e.preventDefault();
        handleSave();
      }
    };
    window.addEventListener('keydown', handleKey);
    return () => window.removeEventListener('keydown', handleKey);
  }, [correction, pair.garhwali, canSubmit]);

  return (
    <div className="sentence-review-view">
      <PageTitle
        eyebrow="SENTENCE PAIR REVIEW · 01 OF 05"
        title="Check the Translation"
        subtitle="Read both sides, verify meaning and grammar against Chatak 1959 standards, then record a decision."
        purpose="Verify Hindi → Garhwali translation accuracy, check ergative -n suffix and copula concord, and assign error taxonomy tags."
        action={
          <div className="save-state">
            <span className={saved ? 'saved' : ''}>●</span>
            {saved ? 'Decision saved to Gold pipeline' : 'Autosave on'}
          </div>
        }
      />

      <div className="review-layout">
        <main>
          <div className="review-meta">
            <span>
              <Badge tone="blue">Hindi → Garhwali</Badge> <span className="mono">{pair.id}</span>
            </span>
            <span>
              Source <b>{pair.sourceId}</b> · {pair.created}
            </span>
          </div>

          <div className="pair-card">
            <div className="language-block">
              <div className="language-label">
                <span className="language-dot hi" /> Hindi <span>source</span>
              </div>
              <p className="devanagari">{pair.hindi}</p>
            </div>

            <div className="pair-divider">↓</div>

            <div className="language-block">
              <div className="language-label">
                <span className="language-dot gbm" /> Garhwali <span>candidate translation</span>
              </div>
              <p className="devanagari">{pair.garhwali}</p>

              <div className="translation-edit">
                <label htmlFor="corrected">Corrected Garhwali translation</label>
                <textarea
                  id="corrected"
                  value={correction}
                  onChange={(e) => setCorrection(e.target.value)}
                  placeholder="Only required when you choose 'Needs correction'…"
                  disabled={decision !== 'needs'}
                />
              </div>
            </div>
          </div>

          <div className="decision-panel">
            <div className="decision-head">
              <div>
                <h2>What is your decision?</h2>
                <p>Choosing “Looks correct” verifies the candidate as-is.</p>
              </div>
              <span className="keyboard-hint">
                Shortcuts: <kbd>A</kbd> <kbd>C</kbd> <kbd>R</kbd> <kbd>S</kbd> + <kbd>Enter</kbd>
              </span>
            </div>

            <div className="decision-buttons four-col">
              <button
                className={`decision correct ${decision === 'correct' ? 'selected' : ''}`}
                onClick={() => setDecision('correct')}
              >
                <span>✓</span>
                <div>
                  <strong>Looks correct (A)</strong>
                  <small>Accurate & verified</small>
                </div>
              </button>

              <button
                className={`decision needs ${decision === 'needs' ? 'selected' : ''}`}
                onClick={() => {
                  setDecision('needs');
                  if (!correction) setCorrection(pair.garhwali);
                }}
              >
                <span>✎</span>
                <div>
                  <strong>Correction (C)</strong>
                  <small>Edit Garhwali + tags</small>
                </div>
              </button>

              <button
                className={`decision reject ${decision === 'reject' ? 'selected' : ''}`}
                onClick={() => setDecision('reject')}
              >
                <span>×</span>
                <div>
                  <strong>Reject (R)</strong>
                  <small>Unusable in corpus</small>
                </div>
              </button>

              <button
                className={`decision skip ${decision === 'skip' ? 'selected' : ''}`}
                onClick={() => setDecision('skip')}
              >
                <span>↷</span>
                <div>
                  <strong>Skip (S)</strong>
                  <small>Unsure / reassign</small>
                </div>
              </button>
            </div>

            {decision && decision !== 'correct' && (
              <div className="tag-picker">
                <div className="picker-title">
                  <strong>What went wrong?</strong>
                  <span>{selectedTags.length} selected · at least 1 required</span>
                </div>
                <div className="tag-cloud">
                  {ERROR_TAG_TAXONOMY.map((tag) => (
                    <button
                      key={tag.name}
                      className={selectedTags.includes(tag.name) ? 'tag-selected' : ''}
                      onClick={() => toggleTag(tag.name)}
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
                />
              </div>
            )}

            {undoActive && (
              <div className="undo-toast-inline">
                <span>✓ Decision recorded: <strong>{decision?.toUpperCase()}</strong>. Advancing in 4s…</span>
                <button className="undo-btn" onClick={handleUndo}>
                  ↺ Undo Decision
                </button>
              </div>
            )}

            <div className="decision-footer">
              <span className="required-note">
                {decision === 'correct'
                  ? 'Ready: Marks record verified by you (press Enter).'
                  : decision === 'skip'
                  ? 'Skipped without penalty; returned to pool (press Enter).'
                  : decision
                  ? 'Correction + at least one error tag required.'
                  : 'Press A (Accept), C (Correct), R (Reject), or S (Skip).'}
              </span>
              <Button
                variant="primary"
                disabled={!canSubmit}
                onClick={handleSave}
              >
                Save & Next <span>→</span>
              </Button>
            </div>
          </div>
        </main>

        <aside className="review-aside">
          <Section title="Machine Checks">
            <div className="check-list">
              <div className="check-row check-warn">
                <span>!</span>
                <div>
                  <strong>Hindi leakage detected</strong>
                  <small>Possible Hindi auxiliary pattern in output</small>
                </div>
              </div>
              <div className="check-row check-ok">
                <span>✓</span>
                <div>
                  <strong>Length ratio looks healthy</strong>
                  <small>0.86 × source length</small>
                </div>
              </div>
              <div className="check-row check-ok">
                <span>✓</span>
                <div>
                  <strong>Named entities preserved</strong>
                  <small>No entity mismatch found</small>
                </div>
              </div>
            </div>
          </Section>

          <Section title="Record Provenance">
            <dl className="detail-list">
              <dt>Quality status</dt>
              <dd><Badge tone="amber">candidate / SILVER</Badge></dd>
              <dt>Generator</dt>
              <dd>{pair.translator}</dd>
              <dt>Batch</dt>
              <dd>{pair.batch}</dd>
              <dt>Source reference</dt>
              <dd className="linkish">{pair.sourceRef}</dd>
              <dt>Review policy</dt>
              <dd>Independent bilingual native review</dd>
            </dl>
          </Section>

          <Section title="Keyboard Shortcuts">
            <div className="shortcut-list">
              <span><kbd>1</kbd> Looks correct</span>
              <span><kbd>2</kbd> Needs correction</span>
              <span><kbd>3</kbd> Reject</span>
              <span><kbd>J</kbd> Next record</span>
            </div>
          </Section>
        </aside>
      </div>
    </div>
  );
};
