import React, { useState } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { INITIAL_LEXEMES } from '../data/lexiconData';

export const LexiconStudio: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  const [selectedId, setSelectedId] = useState(INITIAL_LEXEMES[0].id);
  const current = INITIAL_LEXEMES.find((x) => x.id === selectedId) || INITIAL_LEXEMES[0];

  return (
    <div className="lexicon-studio-view">
      <PageTitle
        eyebrow="LINGUISTIC DATA / LEXICON"
        title="Lexeme Review Studio"
        subtitle="Verify meaning, part of speech, usage examples and dialect before a lexeme can enter Gold."
        action={<Button variant="secondary" onClick={() => onNavigate('queue')}>← Back to Queue</Button>}
      />

      <div className="split-layout">
        <Section title="Lexicon Queue" className="list-panel">
          <div className="lexeme-list">
            {INITIAL_LEXEMES.map((item) => (
              <button
                key={item.id}
                className={item.id === selectedId ? 'selected' : ''}
                onClick={() => setSelectedId(item.id)}
              >
                <span className="lexeme-word">{item.gbm}</span>
                <span>{item.hi}</span>
                <Badge tone={item.status === 'needs review' ? 'amber' : 'green'}>
                  {item.status}
                </Badge>
              </button>
            ))}
          </div>
        </Section>

        <main className="lexeme-detail">
          <div className="detail-top">
            <div>
              <span className="eyebrow">{current.id} · {current.dialect}</span>
              <h2 className="devanagari">{current.gbm}</h2>
              <p>{current.gloss}</p>
            </div>
            <Badge tone="amber">Needs bilingual field review</Badge>
          </div>

          <div className="field-grid">
            <div className="field">
              <span>Hindi Meaning</span>
              <div>{current.hi}</div>
            </div>
            <div className="field">
              <span>Part of Speech</span>
              <div>{current.pos}</div>
            </div>
            <div className="field">
              <span>Dialect Distribution</span>
              <div>{current.dialect}</div>
            </div>
            <div className="field">
              <span>Collection Source</span>
              <div>lexicon_core_117 (Dhyani & Chatak)</div>
            </div>
          </div>

          {current.examples && current.examples.length > 0 && (
            <div className="example-box">
              <div className="eyebrow">EXAMPLE USAGE</div>
              <p className="devanagari">{current.examples[0].gbm}</p>
              <p>{current.examples[0].hi}</p>
              <div className="example-check">
                ✓ Example verified against Central Garhwali morphology paradigms
              </div>
            </div>
          )}

          <div className="review-form">
            <h3>Record Lexeme Decision</h3>
            <div className="decision-buttons compact">
              <button className="decision correct">
                <span>✓</span>
                <div>
                  <strong>Looks correct</strong>
                  <small>Accurate meaning and POS</small>
                </div>
              </button>
              <button className="decision needs selected">
                <span>✎</span>
                <div>
                  <strong>Needs correction</strong>
                  <small>Edit gloss or dialect</small>
                </div>
              </button>
              <button className="decision reject">
                <span>×</span>
                <div>
                  <strong>Reject</strong>
                  <small>Remove from candidate pool</small>
                </div>
              </button>
            </div>

            <div className="decision-footer">
              <Button variant="primary">Save Lexeme Review <span>→</span></Button>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
};
