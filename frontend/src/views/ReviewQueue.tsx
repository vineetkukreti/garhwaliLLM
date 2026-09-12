import React, { useState } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';

export const ReviewQueue: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  const [filter, setFilter] = useState('All assigned');
  const [searchTerm, setSearchTerm] = useState('');

  const rows = [
    { id: 'V3-B03-0142', type: 'Sentence pair', content: 'मैं कल गाँव जा रहा हूँ।', reason: 'Hindi leakage · progressive', priority: 'High', source: 'B-03', targetRoute: 'review' as Route },
    { id: 'LEX-00042', type: 'Lexeme', content: 'ब्वै → माँ', reason: 'Gender / honorific usage', priority: 'Medium', source: 'core_117', targetRoute: 'lexicon' as Route },
    { id: 'MORPH-COPULA-03', type: 'Morphology', content: '3sg · छ / च', reason: 'Dialect variant', priority: 'Medium', source: 'Chatak 1959', targetRoute: 'morphology' as Route },
    { id: 'V3-B02-0088', type: 'Sentence pair', content: 'उ घौर पर छौ।', reason: 'Conflicting decisions', priority: 'High', source: 'B-02', targetRoute: 'adjudication' as Route },
    { id: 'RULE-007', type: 'Grammar rule', content: 'Genitive postposition कु/की/का', reason: 'Field example needed', priority: 'Low', source: 'grammar_rules', targetRoute: 'grammar' as Route },
    { id: 'V3-B01-0031', type: 'Sentence pair', content: 'बालक स्कूल जान्दा छन।', reason: 'Ready for second review', priority: 'Low', source: 'B-01', targetRoute: 'blind' as Route }
  ];

  return (
    <div className="review-queue-view">
      <PageTitle
        eyebrow="WORKSPACE / REVIEW QUEUE"
        title="Your Review Queue"
        subtitle="One decision at a time. Every human correction becomes traceable training data."
        action={
          <Button variant="secondary" onClick={() => onNavigate('explorer')}>
            Browse all data <span>⌕</span>
          </Button>
        }
      />

      <div className="queue-summary">
        <div>
          <strong>8</strong>
          <span>assigned to you</span>
        </div>
        <div>
          <strong>5</strong>
          <span>sentence pairs</span>
        </div>
        <div>
          <strong>3</strong>
          <span>linguistic records</span>
        </div>
        <div className="queue-note">
          ✓ Already completed items are hidden from your queue.<br />
          <small>Second review is assigned to a different reviewer.</small>
        </div>
      </div>

      <div className="toolbar">
        <div className="segmented">
          {['All assigned', 'Needs review', 'Second review', 'Saved drafts'].map((item) => (
            <button
              key={item}
              className={filter === item ? 'active' : ''}
              onClick={() => setFilter(item)}
            >
              {item}
            </button>
          ))}
        </div>

        <label className="search">
          <span>⌕</span>
          <input
            placeholder="Search ID, text, or tag…"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </label>
      </div>

      <Section title={`${filter} · ${rows.length} items`} action={<button className="text-button">Sort: priority ↓</button>}>
        <div className="queue-table">
          <div className="table-head">
            <span>ITEM</span>
            <span>TYPE</span>
            <span>CONTENT</span>
            <span>REASON / TAGS</span>
            <span>PRIORITY</span>
            <span>SOURCE</span>
          </div>
          {rows.map((r) => (
            <button
              className="table-row"
              key={r.id}
              onClick={() => onNavigate(r.targetRoute)}
            >
              <strong>{r.id}</strong>
              <span>
                <Badge tone={r.type === 'Sentence pair' ? 'blue' : r.type === 'Lexeme' ? 'violet' : 'teal'}>
                  {r.type}
                </Badge>
              </span>
              <span className="truncate devanagari">{r.content}</span>
              <span>
                <Tag name={r.reason} color={r.priority === 'High' ? 'red' : r.priority === 'Medium' ? 'amber' : 'gray'} />
              </span>
              <span>
                <Badge tone={r.priority === 'High' ? 'red' : r.priority === 'Medium' ? 'amber' : 'neutral'}>
                  {r.priority}
                </Badge>
              </span>
              <span className="muted">
                {r.source} <i>→</i>
              </span>
            </button>
          ))}
        </div>
      </Section>
    </div>
  );
};
