import React, { useState, useEffect } from 'react';
import { Route, ReviewDecision } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { ERROR_TAG_TAXONOMY } from '../data/sampleCorpus';

export const SentenceReview: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  const [decision, setDecision] = useState<ReviewDecision>(null);
  const [selectedTags, setSelectedTags] = useState<string[]>([]);
  const [correction, setCorrection] = useState('');
  const [remarks, setRemarks] = useState('');
  const [saved, setSaved] = useState(false);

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

  useEffect(() => {
    const handleKey = (e: KeyboardEvent) => {
      if (['INPUT', 'TEXTAREA'].includes((e.target as HTMLElement)?.tagName || '')) return;
      if (e.key === '1') setDecision('correct');
      if (e.key === '2') {
        setDecision('needs');
        if (!correction) setCorrection(pair.garhwali);
      }
      if (e.key === '3') setDecision('reject');
    };
    window.addEventListener('keydown', handleKey);
    return () => window.removeEventListener('keydown', handleKey);
  }, [correction, pair.garhwali]);

  const canSubmit =
    decision === 'correct' ||
    (decision === 'needs' && correction.trim().length > 0 && selectedTags.length > 0) ||
    (decision === 'reject' && selectedTags.length > 0);

  const handleSave = () => {
    setSaved(true);
    setTimeout(() => {
      onNavigate('queue');
    }, 600);
  };

  return (
    <div className="sentence-review-view">
      <PageTitle
        eyebrow="SENTENCE PAIR REVIEW · 01 OF 05"
        title="Check the Translation"
        subtitle="Read both sides, verify meaning and grammar against Chatak 1959 standards, then record a decision."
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
                Shortcut: <kbd>1</kbd> <kbd>2</kbd> <kbd>3</kbd>
              </span>
            </div>

            <div className="decision-buttons">
              <button
                className={`decision correct ${decision === 'correct' ? 'selected' : ''}`}
                onClick={() => setDecision('correct')}
              >
                <span>✓</span>
                <div>
                  <strong>Looks correct</strong>
                  <small>Meaning and morphology are accurate</small>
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
                  <strong>Needs correction</strong>
                  <small>Edit the Garhwali and select error tags</small>
                </div>
              </button>

              <button
                className={`decision reject ${decision === 'reject' ? 'selected' : ''}`}
                onClick={() => setDecision('reject')}
              >
                <span>×</span>
                <div>
                  <strong>Reject record</strong>
                  <small>Not usable in training, explain why</small>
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

            <div className="decision-footer">
              <span className="required-note">
                {decision === 'correct'
                  ? 'This will mark the record verified by you.'
                  : decision
                  ? 'Correction + at least one tag required.'
                  : 'Select a decision (1, 2, or 3) to continue.'}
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
