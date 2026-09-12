import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Pagination } from '../components/common/Pagination';
import { fetchAuditEvents } from '../services/api';

const DEFAULT_EVENTS = [
  { time: '12:42', user: 'Anita Sharma', action: 'needs_correction', id: 'V3-B03-0142', tags: 'MORPHOLOGY, HINDI_LEAKAGE' },
  { time: '12:10', user: 'Rakesh Kandari', action: 'approved_morphology', id: 'MORPH-COPULA-PRESENT / 1sg', tags: 'PARADIGM_VERIFIED' },
  { time: '11:56', user: 'Priya Mehta', action: 'adjudication_opened', id: 'V3-B02-0088', tags: 'CONFLICT_DETECTED' },
  { time: '10:38', user: 'Vineet Kukreti', action: 'imported_staging_batch', id: 'ai_pool_v3_batch_003', tags: '1,000 RECORDS' },
  { time: '09:15', user: 'Anita Sharma', action: 'draft_saved', id: 'LEX-00042', tags: 'LEXEME_FIELD_CHECK' }
];

export const AuditTrail: React.FC = () => {
  const [events, setEvents] = useState(DEFAULT_EVENTS);
  const [totalCount, setTotalCount] = useState(DEFAULT_EVENTS.length);
  const [filterAction, setFilterAction] = useState('all');
  const [searchQuery, setSearchQuery] = useState('');
  const [dbLoaded, setDbLoaded] = useState(false);

  // Pagination state
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(25);
  const [totalPages, setTotalPages] = useState(1);
  const [isLoading, setIsLoading] = useState(false);

  const handleFilterClick = (action: string) => {
    setFilterAction(action);
    setPage(1);
  };

  const handleSearchChange = (val: string) => {
    setSearchQuery(val);
    setPage(1);
  };

  useEffect(() => {
    setIsLoading(true);
    fetchAuditEvents({
      page,
      pageSize,
      search: searchQuery.trim() || undefined,
      action: filterAction !== 'all' ? filterAction : undefined
    }).then((res) => {
      setIsLoading(false);
      if (res && res.records && res.records.length > 0) {
        setTotalCount(res.total);
        setTotalPages(res.total_pages || Math.ceil(res.total / pageSize));
        const mapped = res.records.map((d: any) => ({
          time: new Date(d.occurred_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }),
          user: d.actor?.id || 'system',
          action: d.action || 'event',
          id: d.entity?.id || (d.event_id ? d.event_id.slice(0, 12) : '—'),
          tags: d.entity?.type ? `${d.entity.type.toUpperCase()}` : 'AUDIT_RECORD'
        }));
        setEvents(mapped);
        setDbLoaded(true);
      } else if (res && res.records && res.records.length === 0) {
        setTotalCount(0);
        setTotalPages(1);
        setEvents([]);
      }
    }).catch(() => setIsLoading(false));
  }, [page, pageSize, filterAction, searchQuery]);

  return (
    <div className="audit-trail-view">
      <PageTitle
        eyebrow="QUALITY CONTROL / AUDIT TRAIL"
        title="Immutable Audit Trail"
        subtitle="Every decision, edit, tag, and import event is append-only and cryptographically auditable."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Badge tone={dbLoaded ? 'green' : 'blue'}>
              {dbLoaded ? `MongoDB Live (${totalCount.toLocaleString()} events)` : 'Default Mock Log'}
            </Badge>
            <Button variant="secondary">Export Audit Log (JSONL) ↓</Button>
          </div>
        }
      />

      <div className="audit-filters">
        <button
          type="button"
          className={`filter-chip ${filterAction === 'all' ? 'active' : ''}`}
          onClick={() => handleFilterClick('all')}
        >
          All Events
        </button>
        <button
          type="button"
          className={`filter-chip ${filterAction === 'review_decisions' ? 'active' : ''}`}
          onClick={() => handleFilterClick('review_decisions')}
        >
          Review Decisions
        </button>
        <button
          type="button"
          className={`filter-chip ${filterAction === 'adjudications' ? 'active' : ''}`}
          onClick={() => handleFilterClick('adjudications')}
        >
          Adjudications
        </button>
        <button
          type="button"
          className={`filter-chip ${filterAction === 'feedback' ? 'active' : ''}`}
          onClick={() => handleFilterClick('feedback')}
        >
          User Feedback
        </button>
        <button
          type="button"
          className={`filter-chip ${filterAction === 'state_saves' ? 'active' : ''}`}
          onClick={() => handleFilterClick('state_saves')}
        >
          State Saves
        </button>
        <label className="search">
          <span>⌕</span>
          <input
            placeholder="Search audit event by user or ID…"
            value={searchQuery}
            onChange={(e) => handleSearchChange(e.target.value)}
          />
        </label>
      </div>

      <Section title={`Audit Log · ${totalCount.toLocaleString()} events recorded`}>
        <div className="audit-list">
          {events.length === 0 ? (
            <div style={{ padding: '32px', textAlign: 'center', color: 'var(--muted)' }}>
              No audit events found matching the selected filter.
            </div>
          ) : (
            events.map((e, idx) => (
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
            ))
          )}
        </div>

        <Pagination
          currentPage={page}
          totalPages={totalPages}
          totalItems={totalCount}
          pageSize={pageSize}
          onPageChange={(p) => setPage(p)}
          onPageSizeChange={(sz) => {
            setPageSize(sz);
            setPage(1);
          }}
          loading={isLoading}
        />
      </Section>
    </div>
  );
};
