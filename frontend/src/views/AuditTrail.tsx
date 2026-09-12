import React from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';

export const AuditTrail: React.FC = () => {
  const events = [
    { time: '12:42', user: 'Anita Sharma', action: 'needs_correction', id: 'V3-B03-0142', tags: 'MORPHOLOGY, HINDI_LEAKAGE' },
    { time: '12:10', user: 'Rakesh Kandari', action: 'approved_morphology', id: 'MORPH-COPULA-PRESENT / 1sg', tags: 'PARADIGM_VERIFIED' },
    { time: '11:56', user: 'Priya Mehta', action: 'adjudication_opened', id: 'V3-B02-0088', tags: 'CONFLICT_DETECTED' },
    { time: '10:38', user: 'Vineet Kukreti', action: 'imported_staging_batch', id: 'ai_pool_v3_batch_003', tags: '1,000 RECORDS' },
    { time: '09:15', user: 'Anita Sharma', action: 'draft_saved', id: 'LEX-00042', tags: 'LEXEME_FIELD_CHECK' }
  ];

  return (
    <div className="audit-trail-view">
      <PageTitle
        eyebrow="QUALITY CONTROL / AUDIT TRAIL"
        title="Immutable Audit Trail"
        subtitle="Every decision, edit, tag, and import event is append-only and cryptographically auditable."
        action={<Button variant="secondary">Export Audit Log (JSONL) ↓</Button>}
      />

      <div className="audit-filters">
        <span className="filter-chip active">All Events</span>
        <span className="filter-chip">Decisions</span>
        <span className="filter-chip">Edits</span>
        <span className="filter-chip">Imports</span>
        <label className="search">
          <span>⌕</span>
          <input placeholder="Search audit event by user or ID…" />
        </label>
      </div>

      <Section title="Today · 18 Audit Events">
        <div className="audit-list">
          {events.map((e, idx) => (
            <div className="audit-row" key={idx}>
              <time>{e.time}</time>
              <span className="audit-dot" />
              <div>
                <strong>{e.user}</strong>
                <span> performed <i>{e.action.replace(/_/g, ' ')}</i> on </span>
                <b className="mono">{e.id}</b>
                <small>{e.tags}</small>
              </div>
              <button className="text-button">View Event JSON ↗</button>
            </div>
          ))}
        </div>
      </Section>
    </div>
  );
};
