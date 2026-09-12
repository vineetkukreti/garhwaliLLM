import React, { useState, useEffect } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Pagination } from '../components/common/Pagination';
import {
  fetchReviewItems,
  submitReviewDecision,
  fetchConsensusStats,
  syncWorkspaceAssets,
  runGrammarLeakageDetector
} from '../services/api';

export interface ReviewerPersona {
  id: string;
  name: string;
  role: string;
  badge: string;
}

export const REVIEWER_PERSONAS: ReviewerPersona[] = [
  { id: 'vineet@kafal.ai', name: 'Vineet Kukreti', role: 'Lead Admin & PI', badge: '👑 Admin' },
  { id: 'anita.sharma@kafal.ai', name: 'Dr. Anita Sharma', role: 'Senior Garhwali Linguist', badge: '🎓 Linguist' },
  { id: 'priya.rawat@kafal.ai', name: 'Priya Rawat', role: 'Native Speaker / Community Reviewer', badge: '🏔 Native' },
  { id: 'suresh.bhatt@kafal.ai', name: 'Suresh Bhatt', role: 'Dialect Field Annotator', badge: '🌾 Field' },
];

const ASSET_CATEGORIES = [
  { id: 'all', label: 'All Workspace Assets' },
  { id: 'sentence_pair', label: 'Corpus Sentences' },
  { id: 'lexeme', label: 'Lexicon Master' },
  { id: 'morphology', label: 'Morphology Paradigms' },
  { id: 'grammar_rule', label: 'Grammar Rules' },
  { id: 'challenge', label: 'Benchmark Challenges' },
];

const CONSENSUS_FILTERS = [
  { id: 'unreviewed_by_me', label: 'Pending My Review' },
  { id: 'waiting_second_review', label: 'Needs 2nd Review (1/2)' },
  { id: 'reviewed_by_me', label: 'Reviewed by Me' },
  { id: 'consensus_gold', label: 'Consensus Gold (2/2)' },
  { id: 'conflicts', label: 'Conflicts (In Adjudication)' },
  { id: 'all', label: 'All Records' },
];

export const ReviewQueue: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  // Reviewer Persona
  const [activeReviewer, setActiveReviewer] = useState<ReviewerPersona>(() => {
    const saved = window.sessionStorage.getItem('kafal-active-reviewer');
    const found = REVIEWER_PERSONAS.find((p) => p.id === saved);
    return found || REVIEWER_PERSONAS[0];
  });

  // Grouping & Filtering
  const [activeCategory, setActiveCategory] = useState('all');
  const [consensusFilter, setConsensusFilter] = useState('unreviewed_by_me');
  const [searchTerm, setSearchTerm] = useState('');

  // Queue Data
  const [items, setItems] = useState<any[]>([]);
  const [totalCount, setTotalCount] = useState(0);
  const [isLoading, setIsLoading] = useState(false);

  // Pagination
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(10);
  const [totalPages, setTotalPages] = useState(1);

  // Metrics
  const [stats, setStats] = useState<any>(null);
  const [isSyncing, setIsSyncing] = useState(false);
  const [syncFeedback, setSyncFeedback] = useState<string | null>(null);

  // Detailed Review Modal State
  const [activeModalItem, setActiveModalItem] = useState<any | null>(null);
  const [modalDecision, setModalDecision] = useState<'correct' | 'needs_correction' | 'reject'>('correct');
  const [modalCorrection, setModalCorrection] = useState('');
  const [modalNotes, setModalNotes] = useState('');
  const [modalTags, setModalTags] = useState<string[]>([]);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [successToast, setSuccessToast] = useState<string | null>(null);

  const handleReviewerChange = (persona: ReviewerPersona) => {
    setActiveReviewer(persona);
    window.sessionStorage.setItem('kafal-active-reviewer', persona.id);
    setPage(1);
  };

  const loadStats = () => {
    fetchConsensusStats(activeReviewer.id).then((st) => {
      if (st) setStats(st);
    });
  };

  const loadQueue = () => {
    setIsLoading(true);
    fetchReviewItems({
      query: searchTerm.trim() || undefined,
      recordType: activeCategory !== 'all' ? activeCategory : undefined,
      filterMode: consensusFilter,
      reviewerId: activeReviewer.id,
      page,
      pageSize,
    }).then((res) => {
      setIsLoading(false);
      if (res && res.records) {
        setItems(res.records);
        setTotalCount(res.total);
        setTotalPages(res.total_pages || Math.max(1, Math.ceil(res.total / pageSize)));
      } else {
        setItems([]);
        setTotalCount(0);
        setTotalPages(1);
      }
    }).catch(() => setIsLoading(false));
  };

  useEffect(() => {
    loadStats();
    loadQueue();
  }, [activeReviewer.id, activeCategory, consensusFilter, searchTerm, page, pageSize]);

  const handleSyncWorkspace = async () => {
    setIsSyncing(true);
    setSyncFeedback('Synchronizing all workspace assets into review queue…');
    const res = await syncWorkspaceAssets();
    setIsSyncing(false);
    if (res && res.ok) {
      setSyncFeedback(`Successfully synchronized ${res.total_items} total workspace assets!`);
      loadStats();
      loadQueue();
      setTimeout(() => setSyncFeedback(null), 4000);
    }
  };

  const handleQuickApprove = async (item: any, e: React.MouseEvent) => {
    e.stopPropagation();
    setIsLoading(true);
    const res = await submitReviewDecision(item.item_id, activeReviewer.id, {
      decision: 'correct',
      reviewer_name: activeReviewer.name,
      reviewer_role: activeReviewer.role,
      tags: ['ACCURATE', 'NATURAL'],
      notes: 'Quick-approved via Consensus Review Hub.'
    });
    setIsLoading(false);
    if (res && res.ok) {
      const msg = res.consensus_status === 'consensus_reached'
        ? `✓ Approved "${item.item_id}"! Consensus target reached: Certified Gold 🏆`
        : `✓ Approved "${item.item_id}" (1/2 votes). Ready for 2nd reviewer!`;
      setSuccessToast(msg);
      setTimeout(() => setSuccessToast(null), 3500);
      loadStats();
      loadQueue();
    }
  };

  const handleQuickFlag = async (item: any, e: React.MouseEvent) => {
    e.stopPropagation();
    setIsLoading(true);
    const res = await submitReviewDecision(item.item_id, activeReviewer.id, {
      decision: 'reject',
      reviewer_name: activeReviewer.name,
      reviewer_role: activeReviewer.role,
      tags: ['HINDI_LEAKAGE', 'DISAGREEMENT'],
      notes: 'Flagged for review due to linguistic discord or leakage.'
    });
    setIsLoading(false);
    if (res && res.ok) {
      setSuccessToast(`✕ Flagged "${item.item_id}". Escalated to Adjudication Desk.`);
      setTimeout(() => setSuccessToast(null), 3500);
      loadStats();
      loadQueue();
    }
  };

  const openReviewModal = (item: any) => {
    setActiveModalItem(item);
    setModalDecision('correct');
    setModalCorrection(item.target || '');
    setModalNotes('');
    setModalTags(item.tags || []);
  };

  const submitModalReview = async () => {
    if (!activeModalItem) return;
    setIsSubmitting(true);
    const res = await submitReviewDecision(activeModalItem.item_id, activeReviewer.id, {
      decision: modalDecision,
      corrected_text: modalDecision === 'needs_correction' ? modalCorrection : undefined,
      reviewer_name: activeReviewer.name,
      reviewer_role: activeReviewer.role,
      tags: modalTags,
      notes: modalNotes || undefined
    });
    setIsSubmitting(false);
    if (res && res.ok) {
      const msg = res.consensus_status === 'consensus_reached'
        ? `✓ Decision saved for "${activeModalItem.item_id}": Multi-Reviewer Consensus Reached (Gold)!`
        : res.consensus_status === 'conflict'
        ? `⚠ Conflict detected on "${activeModalItem.item_id}": Routed to Adjudication Desk.`
        : `✓ Decision registered for "${activeModalItem.item_id}" (${res.approvals_count}/2 approvals).`;
      setSuccessToast(msg);
      setTimeout(() => setSuccessToast(null), 4000);
      setActiveModalItem(null);
      loadStats();
      loadQueue();
    }
  };

  const toggleModalTag = (tag: string) => {
    setModalTags((curr) => curr.includes(tag) ? curr.filter((t) => t !== tag) : [...curr, tag]);
  };

  return (
    <div className="review-queue-view">
      <PageTitle
        eyebrow="MULTI-REVIEWER CONSENSUS & AUDIT HUB"
        title="Collaborative Workspace Audit"
        subtitle="Every asset in the platform requires independent human reviews. Multiple positive reviews strengthen the dataset into Certified Gold."
        action={
          <div style={{ display: 'flex', gap: '8px' }}>
            <Button variant="secondary" onClick={handleSyncWorkspace} disabled={isSyncing}>
              {isSyncing ? 'Syncing…' : '🔄 Sync Workspace Datasets'}
            </Button>
            <Button variant="secondary" onClick={() => onNavigate('adjudication')}>
              Adjudication Desk <span>→</span>
            </Button>
          </div>
        }
      />

      {/* Reviewer Identity Switcher Bar */}
      <div style={{
        background: 'linear-gradient(135deg, var(--c-17443d, #17443d), var(--c-0e2a26, #0e2a26))',
        color: 'var(--c-ffffff, #ffffff)',
        borderRadius: '12px',
        padding: '16px 22px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        flexWrap: 'wrap',
        gap: '16px',
        boxShadow: '0 4px 14px rgba(23, 68, 61, 0.15)'
      }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
          <div style={{
            width: '42px',
            height: '42px',
            borderRadius: '50%',
            background: 'rgba(74, 222, 128, 0.2)',
            border: '2px solid var(--c-4ade80, #4ade80)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            fontSize: '18px'
          }}>
            👤
          </div>
          <div>
            <div style={{ fontSize: '11px', textTransform: 'uppercase', letterSpacing: '0.08em', opacity: 0.8 }}>
              Active Reviewer Identity (Deduplicated View)
            </div>
            <div style={{ fontSize: '16px', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '8px' }}>
              {activeReviewer.name} <Badge tone="green">{activeReviewer.badge}</Badge>
              <span style={{ fontSize: '12px', opacity: 0.75, fontWeight: 400 }}>({activeReviewer.id})</span>
            </div>
          </div>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexWrap: 'wrap' }}>
          <span style={{ fontSize: '11px', opacity: 0.85, fontWeight: 600 }}>Switch Persona to Test:</span>
          {REVIEWER_PERSONAS.map((persona) => (
            <button
              key={persona.id}
              onClick={() => handleReviewerChange(persona)}
              style={{
                background: activeReviewer.id === persona.id ? 'var(--c-4ade80, #4ade80)' : 'rgba(255, 255, 255, 0.12)',
                color: activeReviewer.id === persona.id ? 'var(--c-17443d, #17443d)' : 'var(--c-ffffff, #ffffff)',
                border: '1px solid rgba(255, 255, 255, 0.2)',
                borderRadius: '8px',
                padding: '6px 12px',
                fontSize: '11px',
                fontWeight: 600,
                cursor: 'pointer',
                transition: 'all 0.15s ease'
              }}
            >
              {persona.name.split(' ')[0]} ({persona.badge.split(' ')[1] || persona.badge})
            </button>
          ))}
        </div>
      </div>

      {syncFeedback && (
        <div style={{
          background: 'var(--c-dcfce7, #dcfce7)',
          color: 'var(--c-166534, #166534)',
          padding: '12px 18px',
          borderRadius: '8px',
          border: '1px solid var(--c-bbf7d0, #bbf7d0)',
          fontWeight: 600,
          fontSize: '13px'
        }}>
          {syncFeedback}
        </div>
      )}

      {successToast && (
        <div style={{
          background: 'var(--c-eff6ff, #eff6ff)',
          color: 'var(--c-1e40af, #1e40af)',
          padding: '12px 18px',
          borderRadius: '8px',
          border: '1px solid var(--c-bfdbfe, #bfdbfe)',
          fontWeight: 600,
          fontSize: '13px'
        }}>
          {successToast}
        </div>
      )}

      {/* Workspace Metric Summary Cards */}
      <div className="queue-summary">
        <div>
          <strong>{stats?.unreviewed_by_me ?? totalCount}</strong>
          <span>waiting for your review</span>
        </div>
        <div>
          <strong>{stats?.waiting_second_review ?? 0}</strong>
          <span>needs 2nd review (1/2)</span>
        </div>
        <div>
          <strong>{stats?.consensus_gold ?? 0}</strong>
          <span>consensus gold (2/2)</span>
        </div>
        <div>
          <strong style={{ color: (stats?.conflicts ?? 0) > 0 ? 'var(--c-b91c1c, #b91c1c)' : 'inherit' }}>
            {stats?.conflicts ?? 0}
          </strong>
          <span>in adjudication</span>
        </div>
        <div className="queue-note">
          <strong>✓ Anti-Duplication Guaranteed:</strong> Items you review are immediately hidden from your queue.<br />
          <small>Other reviewers will see them until {stats?.consensus_target || 2} independent approvals certify Gold.</small>
        </div>
      </div>

      {/* Asset Category Grouping Tabs */}
      <div style={{
        display: 'flex',
        gap: '8px',
        borderBottom: '1px solid var(--line, var(--c-dee7e1, #dee7e1))',
        paddingBottom: '10px',
        overflowX: 'auto'
      }}>
        {ASSET_CATEGORIES.map((cat) => (
          <button
            key={cat.id}
            onClick={() => {
              setActiveCategory(cat.id);
              setPage(1);
            }}
            style={{
              padding: '8px 16px',
              borderRadius: '8px',
              border: 'none',
              background: activeCategory === cat.id ? 'var(--forest, var(--c-17443d, #17443d))' : 'transparent',
              color: activeCategory === cat.id ? 'var(--c-ffffff, #ffffff)' : 'var(--c-556e63, #556e63)',
              fontSize: '12px',
              fontWeight: activeCategory === cat.id ? 700 : 500,
              cursor: 'pointer',
              whiteSpace: 'nowrap',
              transition: 'all 0.15s ease'
            }}
          >
            {cat.label} {stats?.by_type && stats.by_type[cat.id] !== undefined ? `(${stats.by_type[cat.id]})` : ''}
          </button>
        ))}
      </div>

      {/* Consensus Filter Toolbar */}
      <div className="toolbar">
        <div className="segmented">
          {CONSENSUS_FILTERS.map((f) => (
            <button
              key={f.id}
              className={consensusFilter === f.id ? 'active' : ''}
              onClick={() => {
                setConsensusFilter(f.id);
                setPage(1);
              }}
            >
              {f.label}
            </button>
          ))}
        </div>

        <label className="search">
          <span>⌕</span>
          <input
            placeholder="Search Devanagari, English gloss, ID, or tag…"
            value={searchTerm}
            onChange={(e) => {
              setSearchTerm(e.target.value);
              setPage(1);
            }}
          />
        </label>
      </div>

      {/* Main Review Items List */}
      <Section
        title={`${ASSET_CATEGORIES.find((c) => c.id === activeCategory)?.label} · ${totalCount.toLocaleString()} items in view`}
        action={
          <span style={{ fontSize: '12px', color: 'var(--c-556e63, #556e63)' }}>
            Reviewer: <strong>{activeReviewer.name}</strong>
          </span>
        }
      >
        <div className="queue-table">
          <div className="table-head" style={{ gridTemplateColumns: '150px 120px 2.2fr 1.6fr 150px 170px' }}>
            <span>ASSET ID</span>
            <span>TYPE</span>
            <span>CONTENT (SOURCE → TARGET)</span>
            <span>CONTEXT / NOTES</span>
            <span>CONSENSUS</span>
            <span>AUDIT ACTIONS</span>
          </div>

          {items.length === 0 ? (
            <div style={{ padding: '48px 24px', textAlign: 'center', color: 'var(--c-6b7280, #6b7280)' }}>
              <div style={{ fontSize: '28px', marginBottom: '8px' }}>🎉</div>
              <strong style={{ display: 'block', fontSize: '15px', color: 'var(--c-17443d, #17443d)' }}>
                {consensusFilter === 'unreviewed_by_me'
                  ? `No pending items for ${activeReviewer.name} in this section!`
                  : 'No items matching current filter.'}
              </strong>
              <p style={{ fontSize: '12px', margin: '6px 0 16px', color: 'var(--c-4b665c, #4b665c)' }}>
                {consensusFilter === 'unreviewed_by_me'
                  ? 'You have reviewed all available items here, or switch to another reviewer persona above to see items waiting for their approval.'
                  : 'Try selecting a different filter chip or synchronizing workspace datasets.'}
              </p>
              <Button variant="secondary" onClick={() => setConsensusFilter('all')}>
                Show All Records
              </Button>
            </div>
          ) : (
            items.map((item) => {
              const approvals = item.approvals_count || 0;
              const target = item.consensus_target || 2;
              const isGold = item.consensus_status === 'consensus_reached' || item.status === 'gold';
              const isConflict = item.consensus_status === 'conflict' || item.status === 'conflict';
              const reviewedByMe = Array.isArray(item.reviewed_by) && item.reviewed_by.includes(activeReviewer.id);

              return (
                <div
                  key={item.item_id}
                  className="table-row"
                  style={{ gridTemplateColumns: '150px 120px 2.2fr 1.6fr 150px 170px' }}
                  onClick={() => openReviewModal(item)}
                >
                  <div>
                    <strong>{item.item_id}</strong>
                    {reviewedByMe && (
                      <span style={{ display: 'block', fontSize: '10px', color: 'var(--c-059669, #059669)', fontWeight: 600 }}>
                        ✓ Reviewed by you
                      </span>
                    )}
                  </div>

                  <span>
                    <Badge tone={
                      item.record_type === 'sentence_pair' ? 'blue' :
                      item.record_type === 'lexeme' ? 'violet' :
                      item.record_type === 'morphology' ? 'teal' :
                      item.record_type === 'grammar_rule' ? 'amber' : 'neutral'
                    }>
                      {item.record_type?.replace('_', ' ') || 'Record'}
                    </Badge>
                  </span>

                  <div>
                    <div className="devanagari truncate" style={{ fontWeight: 600 }}>
                      {item.source}
                    </div>
                    <div className="devanagari truncate" style={{ color: 'var(--c-17443d, #17443d)', fontSize: '13px' }}>
                      → {item.target}
                    </div>
                  </div>

                  <div>
                    <small style={{ display: 'block', color: 'var(--c-4b665c, #4b665c)' }}>
                      {item.gloss || item.domain || 'Verified linguistic entry'}
                    </small>
                    {item.tags && item.tags.length > 0 && (
                      <div style={{ display: 'flex', gap: '4px', marginTop: '4px', flexWrap: 'wrap' }}>
                        {item.tags.slice(0, 2).map((t: string) => (
                          <Tag key={t} name={t} color="gray" />
                        ))}
                      </div>
                    )}
                  </div>

                  <div>
                    {isGold ? (
                      <Badge tone="green">🟢 {approvals}/{target} Gold</Badge>
                    ) : isConflict ? (
                      <Badge tone="red">🔴 Conflict</Badge>
                    ) : approvals > 0 ? (
                      <Badge tone="amber">🟡 {approvals}/{target} Votes</Badge>
                    ) : (
                      <Badge tone="neutral">⚪ 0/{target} Pending</Badge>
                    )}
                    {Array.isArray(item.reviews) && item.reviews.length > 0 && (
                      <small style={{ display: 'block', fontSize: '10px', color: 'var(--c-6b7280, #6b7280)', marginTop: '2px' }}>
                        {item.reviews.length} reviewer{item.reviews.length > 1 ? 's' : ''}
                      </small>
                    )}
                  </div>

                  <div style={{ display: 'flex', gap: '6px' }} onClick={(e) => e.stopPropagation()}>
                    <button
                      title="Quick Approve (Vote Yes)"
                      onClick={(e) => handleQuickApprove(item, e)}
                      style={{
                        background: 'var(--c-10b981, #10b981)',
                        color: 'var(--c-ffffff, #ffffff)',
                        border: 'none',
                        borderRadius: '6px',
                        padding: '6px 10px',
                        fontSize: '11px',
                        fontWeight: 700,
                        cursor: 'pointer'
                      }}
                    >
                      ✓ Yes
                    </button>
                    <button
                      title="Detailed Review"
                      onClick={() => openReviewModal(item)}
                      style={{
                        background: 'var(--c-f3f4f6, #f3f4f6)',
                        color: 'var(--c-1f2937, #1f2937)',
                        border: '1px solid var(--c-d1d5db, #d1d5db)',
                        borderRadius: '6px',
                        padding: '6px 10px',
                        fontSize: '11px',
                        fontWeight: 600,
                        cursor: 'pointer'
                      }}
                    >
                      ✎ Review
                    </button>
                    <button
                      title="Flag Conflict"
                      onClick={(e) => handleQuickFlag(item, e)}
                      style={{
                        background: 'var(--c-fee2e2, #fee2e2)',
                        color: 'var(--c-991b1b, #991b1b)',
                        border: '1px solid var(--c-fca5a5, #fca5a5)',
                        borderRadius: '6px',
                        padding: '6px 8px',
                        fontSize: '11px',
                        fontWeight: 700,
                        cursor: 'pointer'
                      }}
                    >
                      ✕
                    </button>
                  </div>
                </div>
              );
            })
          )}
        </div>

        <Pagination
          currentPage={page}
          totalPages={totalPages}
          pageSize={pageSize}
          totalItems={totalCount}
          pageSizeOptions={[10, 25, 50]}
          onPageChange={(p) => setPage(p)}
          onPageSizeChange={(sz) => {
            setPageSize(sz);
            setPage(1);
          }}
          loading={isLoading}
          itemName="workspace assets"
        />
      </Section>

      {/* Full Side-by-Side Detailed Review Modal */}
      {activeModalItem && (
        <div style={{
          position: 'fixed',
          inset: 0,
          background: 'rgba(15, 23, 42, 0.65)',
          backdropFilter: 'blur(3px)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          zIndex: 9999,
          padding: '20px'
        }}>
          <div style={{
            background: 'var(--c-ffffff, #ffffff)',
            borderRadius: '16px',
            width: '100%',
            maxWidth: '780px',
            maxHeight: '90vh',
            overflowY: 'auto',
            padding: '28px',
            boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.2), 0 8px 10px -6px rgba(0, 0, 0, 0.1)',
            display: 'flex',
            flexDirection: 'column',
            gap: '20px'
          }}>
            {/* Modal Header */}
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
              <div>
                <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                  <span style={{ fontFamily: 'monospace', fontWeight: 700, color: 'var(--forest)' }}>
                    {activeModalItem.item_id}
                  </span>
                  <Badge tone="blue">{activeModalItem.record_type}</Badge>
                  <Badge tone="neutral">{activeModalItem.domain || 'general'}</Badge>
                </div>
                <h3 style={{ margin: '6px 0 0', fontSize: '18px', color: 'var(--c-111827, #111827)' }}>
                  Collaborative Quality Audit
                </h3>
              </div>
              <button
                onClick={() => setActiveModalItem(null)}
                style={{
                  background: 'var(--c-f3f4f6, #f3f4f6)',
                  border: 'none',
                  borderRadius: '50%',
                  width: '32px',
                  height: '32px',
                  cursor: 'pointer',
                  fontSize: '16px',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center'
                }}
              >
                ✕
              </button>
            </div>

            {/* Source & Target Comparison Block */}
            <div style={{
              display: 'grid',
              gridTemplateColumns: '1fr 1fr',
              gap: '14px',
              background: 'var(--c-f8fafc, #f8fafc)',
              padding: '16px',
              borderRadius: '10px',
              border: '1px solid var(--c-e2e8f0, #e2e8f0)'
            }}>
              <div>
                <span style={{ fontSize: '11px', fontWeight: 700, color: 'var(--c-64748b, #64748b)', textTransform: 'uppercase' }}>
                  Hindi Source / Lemma
                </span>
                <p className="devanagari" style={{ fontSize: '16px', margin: '6px 0 0', fontWeight: 600 }}>
                  {activeModalItem.source}
                </p>
              </div>

              <div>
                <span style={{ fontSize: '11px', fontWeight: 700, color: 'var(--c-64748b, #64748b)', textTransform: 'uppercase' }}>
                  Garhwali Target / Form
                </span>
                <p className="devanagari" style={{ fontSize: '16px', margin: '6px 0 0', fontWeight: 600, color: 'var(--c-15803d, #15803d)' }}>
                  {activeModalItem.target}
                </p>
              </div>
            </div>

            {/* Context & Meaning */}
            {activeModalItem.gloss && (
              <div style={{ fontSize: '13px', color: 'var(--c-475569, #475569)', background: 'var(--c-f1f5f9, #f1f5f9)', padding: '10px 14px', borderRadius: '8px' }}>
                <strong>Linguistic Meaning / Context:</strong> {activeModalItem.gloss}
              </div>
            )}

            {/* Past Reviewer History Timeline */}
            <div>
              <h4 style={{ margin: '0 0 8px', fontSize: '13px', color: 'var(--c-334155, #334155)' }}>
                Multi-Reviewer Consensus History ({activeModalItem.reviews?.length || 0} reviews recorded)
              </h4>
              {Array.isArray(activeModalItem.reviews) && activeModalItem.reviews.length > 0 ? (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
                  {activeModalItem.reviews.map((r: any, idx: number) => (
                    <div
                      key={idx}
                      style={{
                        padding: '10px 14px',
                        borderRadius: '8px',
                        background: r.decision === 'correct' ? 'var(--c-f0fdf4, #f0fdf4)' : r.decision === 'reject' ? 'var(--c-fef2f2, #fef2f2)' : 'var(--c-fffbeb, #fffbeb)',
                        border: `1px solid ${r.decision === 'correct' ? 'var(--c-bbf7d0, #bbf7d0)' : r.decision === 'reject' ? 'var(--c-fecaca, #fecaca)' : 'var(--c-fef3c7, #fef3c7)'}`,
                        display: 'flex',
                        justifyContent: 'space-between',
                        alignItems: 'center'
                      }}
                    >
                      <div>
                        <strong>{r.reviewer_name || r.reviewer_id}</strong>
                        <span style={{ fontSize: '11px', color: 'var(--c-64748b, #64748b)', marginLeft: '6px' }}>
                          ({r.reviewer_role || 'reviewer'})
                        </span>
                        {r.notes && (
                          <div style={{ fontSize: '12px', marginTop: '2px', color: 'var(--c-334155, #334155)' }}>
                            "{r.notes}"
                          </div>
                        )}
                      </div>
                      <Badge tone={r.decision === 'correct' ? 'green' : r.decision === 'reject' ? 'red' : 'amber'}>
                        {r.decision === 'correct' ? '✓ Approved' : r.decision === 'reject' ? '✕ Rejected' : '✎ Correction'}
                      </Badge>
                    </div>
                  ))}
                </div>
              ) : (
                <div style={{ fontSize: '12px', color: 'var(--c-94a3b8, #94a3b8)', fontStyle: 'italic' }}>
                  No prior reviews recorded. You are the primary reviewer for this item.
                </div>
              )}
            </div>

            {/* Decision Selection */}
            <div>
              <h4 style={{ margin: '0 0 10px', fontSize: '13px', color: 'var(--c-334155, #334155)' }}>
                Your Review Decision as {activeReviewer.name} ({activeReviewer.badge}):
              </h4>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '10px' }}>
                <button
                  type="button"
                  onClick={() => setModalDecision('correct')}
                  style={{
                    padding: '12px',
                    borderRadius: '8px',
                    border: modalDecision === 'correct' ? '2px solid var(--c-16a34a, #16a34a)' : '1px solid var(--c-e2e8f0, #e2e8f0)',
                    background: modalDecision === 'correct' ? 'var(--c-f0fdf4, #f0fdf4)' : 'var(--c-ffffff, #ffffff)',
                    fontWeight: 700,
                    color: modalDecision === 'correct' ? 'var(--c-166534, #166534)' : 'var(--c-475569, #475569)',
                    cursor: 'pointer',
                    textAlign: 'center'
                  }}
                >
                  ✓ Approve (Yes)
                  <small style={{ display: 'block', fontWeight: 400, marginTop: '2px' }}>Authentic Garhwali</small>
                </button>

                <button
                  type="button"
                  onClick={() => setModalDecision('needs_correction')}
                  style={{
                    padding: '12px',
                    borderRadius: '8px',
                    border: modalDecision === 'needs_correction' ? '2px solid var(--c-d97706, #d97706)' : '1px solid var(--c-e2e8f0, #e2e8f0)',
                    background: modalDecision === 'needs_correction' ? 'var(--c-fffbeb, #fffbeb)' : 'var(--c-ffffff, #ffffff)',
                    fontWeight: 700,
                    color: modalDecision === 'needs_correction' ? 'var(--c-92400e, #92400e)' : 'var(--c-475569, #475569)',
                    cursor: 'pointer',
                    textAlign: 'center'
                  }}
                >
                  ✎ Suggest Edit
                  <small style={{ display: 'block', fontWeight: 400, marginTop: '2px' }}>Improve phrasing</small>
                </button>

                <button
                  type="button"
                  onClick={() => setModalDecision('reject')}
                  style={{
                    padding: '12px',
                    borderRadius: '8px',
                    border: modalDecision === 'reject' ? '2px solid var(--c-dc2626, #dc2626)' : '1px solid var(--c-e2e8f0, #e2e8f0)',
                    background: modalDecision === 'reject' ? 'var(--c-fef2f2, #fef2f2)' : 'var(--c-ffffff, #ffffff)',
                    fontWeight: 700,
                    color: modalDecision === 'reject' ? 'var(--c-991b1b, #991b1b)' : 'var(--c-475569, #475569)',
                    cursor: 'pointer',
                    textAlign: 'center'
                  }}
                >
                  ✕ Flag Conflict
                  <small style={{ display: 'block', fontWeight: 400, marginTop: '2px' }}>Hindi leakage / invalid</small>
                </button>
              </div>
            </div>

            {/* Correction input if 'needs_correction' */}
            {modalDecision === 'needs_correction' && (
              <div>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 700, color: 'var(--c-334155, #334155)', marginBottom: '6px' }}>
                  Proposed Standard Garhwali Target:
                </label>
                <input
                  className="devanagari"
                  value={modalCorrection}
                  onChange={(e) => setModalCorrection(e.target.value)}
                  style={{
                    width: '100%',
                    padding: '10px 14px',
                    borderRadius: '8px',
                    border: '1px solid var(--c-cbd5e1, #cbd5e1)',
                    fontSize: '15px'
                  }}
                />
              </div>
            )}

            {/* Tag Selection */}
            <div>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 700, color: 'var(--c-334155, #334155)', marginBottom: '6px' }}>
                Linguistic / Error Taxonomy Tags:
              </label>
              <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }}>
                {['ACCURATE', 'NATURAL', 'HINDI_LEAKAGE', 'ERGATIVE_CONCORD', 'POSTPOSITION', 'CHATAK_VERIFIED', 'DIALECT_VARIANT'].map((tag) => (
                  <button
                    key={tag}
                    type="button"
                    onClick={() => toggleModalTag(tag)}
                    style={{
                      padding: '4px 10px',
                      borderRadius: '6px',
                      border: modalTags.includes(tag) ? '1px solid var(--c-16a34a, #16a34a)' : '1px solid var(--c-cbd5e1, #cbd5e1)',
                      background: modalTags.includes(tag) ? 'var(--c-dcfce7, #dcfce7)' : 'var(--c-f8fafc, #f8fafc)',
                      color: modalTags.includes(tag) ? 'var(--c-166534, #166534)' : 'var(--c-475569, #475569)',
                      fontSize: '11px',
                      fontWeight: 600,
                      cursor: 'pointer'
                    }}
                  >
                    {modalTags.includes(tag) ? '✓ ' : ''}{tag}
                  </button>
                ))}
              </div>
            </div>

            {/* Remarks */}
            <div>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 700, color: 'var(--c-334155, #334155)', marginBottom: '6px' }}>
                Review Notes / Rationale (Appended to Immutable Audit Trail):
              </label>
              <textarea
                rows={2}
                placeholder="Reference grammar, dialect note, or rationale for this decision…"
                value={modalNotes}
                onChange={(e) => setModalNotes(e.target.value)}
                style={{
                  width: '100%',
                  padding: '10px 14px',
                  borderRadius: '8px',
                  border: '1px solid var(--c-cbd5e1, #cbd5e1)',
                  fontSize: '13px',
                  fontFamily: 'inherit'
                }}
              />
            </div>

            {/* Actions */}
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px', marginTop: '10px' }}>
              <Button variant="secondary" onClick={() => setActiveModalItem(null)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={submitModalReview} disabled={isSubmitting}>
                {isSubmitting ? 'Recording Vote…' : 'Submit & Register Vote →'}
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
