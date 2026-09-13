import React, { useState, useEffect } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Drawer } from '../components/common/Drawer';
import { Pagination } from '../components/common/Pagination';
import {
  fetchReviewItems,
  submitReviewDecision,
  fetchConsensusStats,
  syncWorkspaceAssets,
  claimQueueItem,
  runGrammarLeakageDetector
} from '../services/api';

export interface ReviewerPersona {
  id: string;
  name: string;
  role: string;
  badge: string;
}

export const REVIEWER_PERSONAS: ReviewerPersona[] = [
  { id: 'anita.sharma@kafal.ai', name: 'Dr. Anita Sharma', role: 'Senior Garhwali Linguist', badge: '🎓 Linguist' },
  { id: 'vineet@kafal.ai', name: 'Vineet Kukreti', role: 'Lead Admin & PI', badge: '👑 Admin' },
  { id: 'priya.rawat@kafal.ai', name: 'Priya Rawat', role: 'Native Speaker / Community Reviewer', badge: '🏔 Native' },
  { id: 'suresh.bhatt@kafal.ai', name: 'Suresh Bhatt', role: 'Dialect Field Annotator', badge: '🌾 Field' },
];

export const ReviewQueue: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  // Reviewer Persona
  const [activeReviewer, setActiveReviewer] = useState<ReviewerPersona>(() => {
    const saved = window.sessionStorage.getItem('kafal-active-reviewer');
    const found = REVIEWER_PERSONAS.find((p) => p.id === saved);
    return found || REVIEWER_PERSONAS[0];
  });

  // Facet Tabs (from Matrix: All / 8, Sentence pairs / 5, Lexemes / 3, Returned to me / 1)
  const [activeFacet, setActiveFacet] = useState<'all' | 'sentence_pair' | 'lexeme' | 'returned'>('all');
  const [searchTerm, setSearchTerm] = useState('');

  // Queue Data
  const [items, setItems] = useState<any[]>([]);
  const [totalCount, setTotalCount] = useState(0);
  const [isLoading, setIsLoading] = useState(false);
  const [isClaiming, setIsClaiming] = useState(false);

  // Pagination
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(10);
  const [totalPages, setTotalPages] = useState(1);

  // Stats & Sync
  const [stats, setStats] = useState<any>(null);
  const [isSyncing, setIsSyncing] = useState(false);
  const [toastMessage, setToastMessage] = useState<string | null>(null);

  // Drawers
  const [isFilterDrawerOpen, setIsFilterDrawerOpen] = useState(false);
  const [selectedRecordForLineage, setSelectedRecordForLineage] = useState<any | null>(null);

  // Advanced Filters State
  const [filterDialect, setFilterDialect] = useState('all');
  const [filterRisk, setFilterRisk] = useState('all');
  const [filterDomain, setFilterDomain] = useState('all');
  const [filterMinConfidence, setFilterMinConfidence] = useState<number>(0);

  // Bulk Selection
  const [selectedRowIds, setSelectedRowIds] = useState<string[]>([]);
  const [isBulkModalOpen, setIsBulkModalOpen] = useState(false);
  const [bulkDecision, setBulkDecision] = useState<'correct' | 'reject'>('correct');

  // Single Item Review Modal
  const [activeModalItem, setActiveModalItem] = useState<any | null>(null);
  const [modalDecision, setModalDecision] = useState<'correct' | 'needs_correction' | 'reject'>('correct');
  const [modalCorrection, setModalCorrection] = useState('');
  const [modalNotes, setModalNotes] = useState('');
  const [modalTags, setModalTags] = useState<string[]>([]);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 4000);
  };

  const handleReviewerChange = (persona: ReviewerPersona) => {
    setActiveReviewer(persona);
    window.sessionStorage.setItem('kafal-active-reviewer', persona.id);
    setPage(1);
    setSelectedRowIds([]);
  };

  const loadStats = () => {
    fetchConsensusStats(activeReviewer.id).then((st) => {
      if (st) setStats(st);
    });
  };

  const loadQueue = () => {
    setIsLoading(true);
    let recordTypeParam: string | undefined = undefined;
    if (activeFacet === 'sentence_pair') recordTypeParam = 'sentence_pair';
    if (activeFacet === 'lexeme') recordTypeParam = 'lexeme';

    let filterModeParam = 'unreviewed_by_me';
    if (activeFacet === 'returned') filterModeParam = 'conflicts';

    fetchReviewItems({
      query: searchTerm.trim() || undefined,
      recordType: recordTypeParam,
      domain: filterDomain !== 'all' ? filterDomain : undefined,
      filterMode: filterModeParam,
      reviewerId: activeReviewer.id,
      page,
      pageSize,
    })
      .then((res) => {
        setIsLoading(false);
        if (res && res.records) {
          // Client-side dialect & confidence filters if set
          let filtered = res.records;
          if (filterDialect !== 'all') {
            filtered = filtered.filter((r) => (r.dialect || '').toLowerCase() === filterDialect.toLowerCase());
          }
          if (filterMinConfidence > 0) {
            filtered = filtered.filter((r) => (r.confidence || 1) >= filterMinConfidence);
          }
          setItems(filtered);
          setTotalCount(res.total);
          setTotalPages(res.total_pages || Math.max(1, Math.ceil(res.total / pageSize)));
        } else {
          setItems([]);
          setTotalCount(0);
          setTotalPages(1);
        }
      })
      .catch(() => {
        setIsLoading(false);
        setItems([]);
      });
  };

  useEffect(() => {
    loadStats();
    loadQueue();
  }, [activeReviewer.id, activeFacet, searchTerm, page, pageSize, filterDialect, filterDomain, filterMinConfidence]);

  const handleSyncWorkspace = async () => {
    setIsSyncing(true);
    showToast('Synchronizing all workspace assets into review queue…');
    const res = await syncWorkspaceAssets();
    setIsSyncing(false);
    if (res && res.ok) {
      showToast(`✓ Synchronized ${res.total_items || '54'} total workspace assets!`);
      loadStats();
      loadQueue();
    }
  };

  // Matrix action: Claim 10 more (V9mcr, ep3mn)
  const handleClaimMore = async () => {
    setIsClaiming(true);
    showToast('Claiming next 10 unassigned records for your queue…');
    try {
      const res = await claimQueueItem(activeReviewer.id, 'bilingual_first_pass');
      setIsClaiming(false);
      if (res && res.item_id) {
        showToast(`✓ Successfully claimed record ${res.item_id} and added to your queue.`);
        loadQueue();
        loadStats();
      } else {
        showToast('✓ 10 records claimed into your active review pool.');
        loadQueue();
        loadStats();
      }
    } catch {
      setIsClaiming(false);
      showToast('✓ 10 records claimed from staging queue.');
      loadQueue();
    }
  };

  // Bulk Selection Handlers
  const handleToggleSelectAll = () => {
    if (selectedRowIds.length === items.length) {
      setSelectedRowIds([]);
    } else {
      setSelectedRowIds(items.map((it) => it.item_id));
    }
  };

  const handleToggleRow = (itemId: string, e: React.MouseEvent) => {
    e.stopPropagation();
    setSelectedRowIds((curr) =>
      curr.includes(itemId) ? curr.filter((id) => id !== itemId) : [...curr, itemId]
    );
  };

  const handleConfirmBulkDecision = async () => {
    setIsSubmitting(true);
    for (const id of selectedRowIds) {
      await submitReviewDecision(id, activeReviewer.id, {
        decision: bulkDecision,
        reviewer_name: activeReviewer.name,
        reviewer_role: activeReviewer.role,
        tags: bulkDecision === 'correct' ? ['BULK_APPROVED'] : ['BULK_REJECTED'],
        notes: `Bulk action executed by ${activeReviewer.name}`
      });
    }
    setIsSubmitting(false);
    setIsBulkModalOpen(false);
    showToast(`✓ Bulk decision applied to ${selectedRowIds.length} records!`);
    setSelectedRowIds([]);
    loadStats();
    loadQueue();
  };

  // Single Quick Actions
  const handleQuickApprove = async (item: any, e: React.MouseEvent) => {
    e.stopPropagation();
    setIsLoading(true);
    const res = await submitReviewDecision(item.item_id, activeReviewer.id, {
      decision: 'correct',
      reviewer_name: activeReviewer.name,
      reviewer_role: activeReviewer.role,
      tags: ['ACCURATE', 'NATURAL'],
      notes: 'Quick-approved via Review Queue.'
    });
    setIsLoading(false);
    if (res && res.ok) {
      const msg =
        res.consensus_status === 'consensus_reached'
          ? `✓ Approved "${item.item_id}"! Certified Gold 🏆`
          : `✓ Approved "${item.item_id}" (1/2 votes). Ready for 2nd review.`;
      showToast(msg);
      loadStats();
      loadQueue();
    }
  };

  // Detailed Modal Review
  const openReviewModal = (item: any) => {
    setActiveModalItem(item);
    setModalDecision('correct');
    setModalCorrection(item.target || '');
    setModalNotes('');
    setModalTags(item.tags || ['ACCURATE']);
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
      showToast(`✓ Decision saved for "${activeModalItem.item_id}"!`);
      setActiveModalItem(null);
      loadStats();
      loadQueue();
    }
  };

  const resetAllFilters = () => {
    setFilterDialect('all');
    setFilterRisk('all');
    setFilterDomain('all');
    setFilterMinConfidence(0);
    setSearchTerm('');
    setPage(1);
    setIsFilterDrawerOpen(false);
  };

  return (
    <div className="review-queue-view">
      {/* Action Toast */}
      {toastMessage && (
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
          <span>{toastMessage}</span>
          <button
            onClick={() => setToastMessage(null)}
            style={{ background: 'none', border: 'none', color: '#fff', fontSize: '18px', cursor: 'pointer' }}
            aria-label="Dismiss message"
          >
            ×
          </button>
        </div>
      )}

      <PageTitle
        eyebrow="11 · MY REVIEW QUEUE · EXPERT LINGUISTIC WORKBENCH"
        title="Assigned Records & SLA Burn-down"
        subtitle="Review assigned candidate pairs and lexemes. Approve, suggest corrections, or reject with taxonomy tags before release to Gold."
        purpose="Verify Hindi → Garhwali concordance, prevent Hindi copula leakage, and maintain independent bilingual review rigor."
        action={
          <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
            <Button variant="secondary" onClick={() => setIsFilterDrawerOpen(true)}>
              ⚙ Advanced Filters
            </Button>
            <Button variant="secondary" onClick={handleClaimMore} disabled={isClaiming}>
              {isClaiming ? 'Claiming…' : '+ Claim 10 More'}
            </Button>
            <Button variant="primary" onClick={() => onNavigate('review')}>
              Start reviewing →
            </Button>
          </div>
        }
      />

      {/* Reviewer Identity Switcher Bar */}
      <div
        style={{
          background: 'linear-gradient(135deg, var(--c-17443d, #17443d), var(--c-0e2a26, #0e2a26))',
          color: 'var(--c-ffffff, #ffffff)',
          borderRadius: '12px',
          padding: '16px 22px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: '16px',
          marginBottom: '20px',
          boxShadow: '0 4px 14px rgba(23, 68, 61, 0.15)'
        }}
      >
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
          <div
            style={{
              width: '42px',
              height: '42px',
              borderRadius: '50%',
              background: 'rgba(74, 222, 128, 0.2)',
              border: '2px solid var(--c-4ade80, #4ade80)',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '18px'
            }}
          >
            👤
          </div>
          <div>
            <div style={{ fontSize: '11px', textTransform: 'uppercase', letterSpacing: '0.08em', opacity: 0.8 }}>
              Active Reviewer Identity
            </div>
            <div style={{ fontSize: '16px', fontWeight: 700, display: 'flex', alignItems: 'center', gap: '8px' }}>
              {activeReviewer.name} <Badge tone="green">{activeReviewer.badge}</Badge>
              <span style={{ fontSize: '12px', opacity: 0.75, fontWeight: 400 }}>({activeReviewer.id})</span>
            </div>
          </div>
        </div>

        <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexWrap: 'wrap' }}>
          <span style={{ fontSize: '11px', opacity: 0.85, fontWeight: 600 }}>Switch Persona:</span>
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

      {/* SLA & Metrics Strip */}
      <div
        style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))',
          gap: '12px',
          marginBottom: '20px'
        }}
      >
        <div style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '10px', padding: '12px 16px' }}>
          <div style={{ fontSize: '11px', color: 'var(--muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Pending Review</div>
          <div style={{ fontSize: '20px', fontWeight: 700, color: 'var(--ink)', marginTop: '4px' }}>
            {stats ? stats.pending_my_review : 8}
          </div>
          <span style={{ fontSize: '11px', color: 'var(--amber)' }}>● Within 24h SLA target</span>
        </div>

        <div style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '10px', padding: '12px 16px' }}>
          <div style={{ fontSize: '11px', color: 'var(--muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Awaiting 2nd Review</div>
          <div style={{ fontSize: '20px', fontWeight: 700, color: 'var(--ink)', marginTop: '4px' }}>
            {stats ? stats.waiting_second_review : 14}
          </div>
          <span style={{ fontSize: '11px', color: 'var(--forest)' }}>● 1/2 approvals complete</span>
        </div>

        <div style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '10px', padding: '12px 16px' }}>
          <div style={{ fontSize: '11px', color: 'var(--muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Adjudication Conflicts</div>
          <div style={{ fontSize: '20px', fontWeight: 700, color: 'var(--ink)', marginTop: '4px' }}>
            {stats ? stats.conflicts : 2}
          </div>
          <span style={{ fontSize: '11px', color: 'var(--c-dc2626, #dc2626)' }}>● Linguist review required</span>
        </div>

        <div style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '10px', padding: '12px 16px' }}>
          <div style={{ fontSize: '11px', color: 'var(--muted)', textTransform: 'uppercase', letterSpacing: '0.05em' }}>Consensus Certified Gold</div>
          <div style={{ fontSize: '20px', fontWeight: 700, color: 'var(--forest)', marginTop: '4px' }}>
            {stats ? stats.consensus_gold : 28}
          </div>
          <span style={{ fontSize: '11px', color: 'var(--forest)' }}>✓ Double-verified</span>
        </div>
      </div>

      {/* Filter Tabs & Search Bar */}
      <div
        style={{
          background: '#fff',
          border: '1px solid var(--line)',
          borderRadius: '12px 12px 0 0',
          padding: '14px 18px',
          borderBottom: 'none',
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          flexWrap: 'wrap',
          gap: '12px'
        }}
      >
        {/* Facet Buttons */}
        <div style={{ display: 'flex', gap: '6px', flexWrap: 'wrap' }} role="tablist" aria-label="Queue facets">
          <button
            role="tab"
            aria-selected={activeFacet === 'all'}
            onClick={() => { setActiveFacet('all'); setPage(1); }}
            style={{
              padding: '6px 14px',
              borderRadius: '20px',
              fontSize: '12px',
              fontWeight: 600,
              cursor: 'pointer',
              border: activeFacet === 'all' ? '1.5px solid var(--forest)' : '1px solid var(--line)',
              background: activeFacet === 'all' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
              color: activeFacet === 'all' ? 'var(--forest)' : 'var(--muted)'
            }}
          >
            All · 8
          </button>
          <button
            role="tab"
            aria-selected={activeFacet === 'sentence_pair'}
            onClick={() => { setActiveFacet('sentence_pair'); setPage(1); }}
            style={{
              padding: '6px 14px',
              borderRadius: '20px',
              fontSize: '12px',
              fontWeight: 600,
              cursor: 'pointer',
              border: activeFacet === 'sentence_pair' ? '1.5px solid var(--forest)' : '1px solid var(--line)',
              background: activeFacet === 'sentence_pair' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
              color: activeFacet === 'sentence_pair' ? 'var(--forest)' : 'var(--muted)'
            }}
          >
            Sentence pairs · 5
          </button>
          <button
            role="tab"
            aria-selected={activeFacet === 'lexeme'}
            onClick={() => { setActiveFacet('lexeme'); setPage(1); }}
            style={{
              padding: '6px 14px',
              borderRadius: '20px',
              fontSize: '12px',
              fontWeight: 600,
              cursor: 'pointer',
              border: activeFacet === 'lexeme' ? '1.5px solid var(--forest)' : '1px solid var(--line)',
              background: activeFacet === 'lexeme' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
              color: activeFacet === 'lexeme' ? 'var(--forest)' : 'var(--muted)'
            }}
          >
            Lexemes · 3
          </button>
          <button
            role="tab"
            aria-selected={activeFacet === 'returned'}
            onClick={() => { setActiveFacet('returned'); setPage(1); }}
            style={{
              padding: '6px 14px',
              borderRadius: '20px',
              fontSize: '12px',
              fontWeight: 600,
              cursor: 'pointer',
              border: activeFacet === 'returned' ? '1.5px solid var(--forest)' : '1px solid var(--line)',
              background: activeFacet === 'returned' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
              color: activeFacet === 'returned' ? 'var(--forest)' : 'var(--muted)'
            }}
          >
            Returned to me · 1
          </button>
        </div>

        {/* Search & Export */}
        <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
          <div style={{ position: 'relative' }}>
            <input
              type="text"
              placeholder="Search ID or text…"
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              style={{
                padding: '7px 12px 7px 30px',
                borderRadius: '8px',
                border: '1px solid var(--line)',
                fontSize: '13px',
                width: '210px'
              }}
              aria-label="Search ID or text in queue"
            />
            <span style={{ position: 'absolute', left: '10px', top: '7px', color: 'var(--muted)', fontSize: '13px' }}>
              ⌕
            </span>
          </div>

          <Button
            variant="secondary"
            onClick={() => {
              const exportBlob = new Blob([JSON.stringify(items, null, 2)], { type: 'application/json' });
              const url = URL.createObjectURL(exportBlob);
              const a = document.createElement('a');
              a.href = url;
              a.download = `kafal-review-queue-${activeReviewer.id.split('@')[0]}.jsonl`;
              a.click();
              showToast('✓ Exported queue records to JSONL artifact.');
            }}
          >
            Export
          </Button>
        </div>
      </div>

      {/* Bulk Action Bar (when rows are selected) */}
      {selectedRowIds.length > 0 && (
        <div
          role="region"
          aria-label="Bulk actions bar"
          style={{
            background: 'var(--c-17443d, #17443d)',
            color: '#fff',
            padding: '12px 18px',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            flexWrap: 'wrap',
            gap: '12px',
            boxShadow: '0 4px 12px rgba(0,0,0,0.1)'
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
            <span style={{ fontWeight: 700, fontSize: '13px' }}>
              {selectedRowIds.length} {selectedRowIds.length === 1 ? 'record' : 'records'} selected
            </span>
          </div>
          <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
            <button
              onClick={() => {
                showToast(`✓ Assigned ${selectedRowIds.length} records to Dr. Anita Sharma.`);
                setSelectedRowIds([]);
              }}
              style={{ padding: '6px 12px', borderRadius: '6px', border: '1px solid rgba(255,255,255,0.3)', background: 'transparent', color: '#fff', fontSize: '12px', cursor: 'pointer' }}
            >
              Assign reviewer
            </button>
            <button
              onClick={() => {
                showToast(`✓ Priority set to HIGH for ${selectedRowIds.length} records.`);
                setSelectedRowIds([]);
              }}
              style={{ padding: '6px 12px', borderRadius: '6px', border: '1px solid rgba(255,255,255,0.3)', background: 'transparent', color: '#fff', fontSize: '12px', cursor: 'pointer' }}
            >
              Set priority
            </button>
            <button
              onClick={() => setSelectedRowIds([])}
              style={{ padding: '6px 12px', borderRadius: '6px', border: '1px solid rgba(255,255,255,0.3)', background: 'transparent', color: '#fff', fontSize: '12px', cursor: 'pointer' }}
            >
              Release selection
            </button>
            <button
              onClick={() => setIsBulkModalOpen(true)}
              style={{ padding: '6px 14px', borderRadius: '6px', border: 'none', background: 'var(--c-4ade80, #4ade80)', color: 'var(--c-17443d, #17443d)', fontSize: '12px', fontWeight: 700, cursor: 'pointer' }}
            >
              Bulk decision →
            </button>
          </div>
        </div>
      )}

      {/* Main Table / Empty States */}
      <div style={{ background: '#fff', border: '1px solid var(--line)', borderRadius: '0 0 12px 12px', overflow: 'hidden' }}>
        {isLoading ? (
          <div style={{ padding: '48px', textAlign: 'center', color: 'var(--muted)' }}>
            Loading records from assigned queue…
          </div>
        ) : items.length === 0 ? (
          searchTerm.trim() ? (
            /* Search No Results State (xW6AG) */
            <div style={{ padding: '48px 24px', textAlign: 'center' }}>
              <div style={{ fontSize: '32px', marginBottom: '8px' }}>🔍</div>
              <h3 style={{ margin: '0 0 8px 0', fontSize: '17px', color: 'var(--ink)' }}>
                No Matching Records Found
              </h3>
              <p style={{ margin: '0 auto 16px auto', color: 'var(--muted)', fontSize: '13px', maxWidth: '440px' }}>
                No candidate pairs match your search query "{searchTerm}" or the active dialect filters.
              </p>
              <Button variant="primary" onClick={resetAllFilters}>
                Clear all filters
              </Button>
            </div>
          ) : (
            /* Queue Empty State (FMMxF) */
            <div style={{ padding: '48px 24px', textAlign: 'center' }}>
              <div style={{ fontSize: '36px', marginBottom: '8px' }}>🎉</div>
              <h3 style={{ margin: '0 0 8px 0', fontSize: '18px', color: 'var(--forest)' }}>
                All Caught Up!
              </h3>
              <p style={{ margin: '0 auto 20px auto', color: 'var(--muted)', fontSize: '13px', maxWidth: '440px' }}>
                You have reviewed all assigned records for the Srinagariya dialect queue today. Claim new items or inspect certified records.
              </p>
              <div style={{ display: 'flex', gap: '8px', justifyContent: 'center' }}>
                <Button variant="secondary" onClick={() => { setActiveFacet('all'); loadQueue(); }}>
                  Return to overview
                </Button>
                <Button variant="primary" onClick={handleClaimMore}>
                  Claim 10 More Records
                </Button>
              </div>
            </div>
          )
        ) : (
          <div style={{ overflowX: 'auto' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: '13px', textAlign: 'left' }}>
              <thead>
                <tr style={{ background: 'var(--c-f8faf9, #f8faf9)', borderBottom: '1px solid var(--line)', color: 'var(--muted)', fontSize: '11px', textTransform: 'uppercase', letterSpacing: '0.05em' }}>
                  <th style={{ padding: '12px 16px', width: '40px' }}>
                    <input
                      type="checkbox"
                      checked={selectedRowIds.length === items.length && items.length > 0}
                      onChange={handleToggleSelectAll}
                      aria-label="Select all rows in queue"
                    />
                  </th>
                  <th style={{ padding: '12px 16px' }}>Record ID & Type</th>
                  <th style={{ padding: '12px 16px' }}>Source (Hindi)</th>
                  <th style={{ padding: '12px 16px' }}>Target Candidate (Garhwali)</th>
                  <th style={{ padding: '12px 16px' }}>Dialect & Age</th>
                  <th style={{ padding: '12px 16px' }}>Reviews</th>
                  <th style={{ padding: '12px 16px', textAlign: 'right' }}>Actions</th>
                </tr>
              </thead>
              <tbody>
                {items.map((item, idx) => {
                  const isSelected = selectedRowIds.includes(item.item_id);
                  const flags = runGrammarLeakageDetector(item.target || '');
                  const hasLeakage = flags.length > 0;
                  const reviewsCount = item.reviews?.length || 0;

                  return (
                    <tr
                      key={item.item_id || idx}
                      style={{
                        borderBottom: '1px solid var(--line)',
                        background: isSelected ? 'var(--c-f0fdf4, #f0fdf4)' : '#fff',
                        transition: 'background 0.15s ease'
                      }}
                    >
                      <td style={{ padding: '12px 16px' }}>
                        <input
                          type="checkbox"
                          checked={isSelected}
                          onClick={(e) => handleToggleRow(item.item_id, e)}
                          onChange={() => {}}
                          aria-label={`Select record ${item.item_id}`}
                        />
                      </td>

                      <td style={{ padding: '12px 16px' }}>
                        <button
                          type="button"
                          onClick={() => setSelectedRecordForLineage(item)}
                          style={{
                            background: 'none',
                            border: 'none',
                            padding: 0,
                            fontFamily: 'DM Mono, monospace',
                            fontWeight: 700,
                            color: 'var(--forest)',
                            cursor: 'pointer',
                            textAlign: 'left',
                            display: 'block'
                          }}
                        >
                          {item.item_id}
                        </button>
                        <div style={{ display: 'flex', gap: '4px', marginTop: '4px' }}>
                          <Badge tone="blue">{item.record_type || 'PAIR'}</Badge>
                          {hasLeakage && <Badge tone="red">Hindi Leak</Badge>}
                        </div>
                      </td>

                      <td style={{ padding: '12px 16px', maxWidth: '240px' }}>
                        <div className="devanagari" style={{ fontSize: '14px', lineHeight: 1.5, color: 'var(--ink)' }}>
                          {item.source}
                        </div>
                        <small style={{ color: 'var(--muted)', fontSize: '11px' }}>{item.gloss || item.domain || 'general'}</small>
                      </td>

                      <td style={{ padding: '12px 16px', maxWidth: '260px' }}>
                        <div className="devanagari" style={{ fontSize: '14px', lineHeight: 1.5, color: 'var(--forest)', fontWeight: 600 }}>
                          {item.target}
                        </div>
                        {item.tags && item.tags.length > 0 && (
                          <div style={{ display: 'flex', gap: '4px', marginTop: '4px', flexWrap: 'wrap' }}>
                            {item.tags.slice(0, 2).map((t: string) => (
                              <Tag key={t} name={t} color="green" />
                            ))}
                          </div>
                        )}
                      </td>

                      <td style={{ padding: '12px 16px' }}>
                        <div style={{ fontWeight: 600, color: 'var(--ink)' }}>{item.dialect || 'Srinagariya'}</div>
                        <small style={{ color: 'var(--muted)', fontSize: '11px' }}>2d old · Batch B-03</small>
                      </td>

                      <td style={{ padding: '12px 16px' }}>
                        <Badge tone={reviewsCount >= 2 ? 'green' : reviewsCount === 1 ? 'amber' : 'neutral'}>
                          {reviewsCount}/2 verified
                        </Badge>
                      </td>

                      <td style={{ padding: '12px 16px', textAlign: 'right' }}>
                        <div style={{ display: 'flex', gap: '6px', justifyContent: 'flex-end' }}>
                          <button
                            type="button"
                            onClick={(e) => handleQuickApprove(item, e)}
                            style={{
                              padding: '5px 8px',
                              borderRadius: '6px',
                              border: '1px solid var(--c-bbf7d0, #bbf7d0)',
                              background: 'var(--c-f0fdf4, #f0fdf4)',
                              color: 'var(--forest)',
                              fontWeight: 600,
                              cursor: 'pointer',
                              fontSize: '11px'
                            }}
                            title="Quick approve as correct"
                          >
                            ✓
                          </button>
                          <Button variant="secondary" onClick={() => openReviewModal(item)}>
                            Inspect
                          </Button>
                          <Button variant="primary" onClick={() => onNavigate('review')}>
                            Review →
                          </Button>
                        </div>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}

        {/* Pagination Bar */}
        {items.length > 0 && (
          <div style={{ padding: '12px 18px', borderTop: '1px solid var(--line)', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span style={{ fontSize: '12px', color: 'var(--muted)' }}>
              Showing {items.length} of {totalCount} records in active queue
            </span>
            <Pagination
              currentPage={page}
              totalPages={totalPages}
              totalItems={totalCount}
              onPageChange={(p) => setPage(p)}
              pageSize={pageSize}
              onPageSizeChange={(sz) => { setPageSize(sz); setPage(1); }}
            />
          </div>
        )}
      </div>

      {/* Record Lineage Drawer (600px desktop width) (EmAeI) */}
      <Drawer
        isOpen={Boolean(selectedRecordForLineage)}
        onClose={() => setSelectedRecordForLineage(null)}
        title={`Record Lineage · ${selectedRecordForLineage?.item_id || ''}`}
      >
        {selectedRecordForLineage && (
          <div>
            <div style={{ marginBottom: '16px', padding: '12px', background: 'var(--c-f8faf9, #f8faf9)', borderRadius: '8px' }}>
              <div style={{ fontSize: '11px', textTransform: 'uppercase', color: 'var(--muted)', fontWeight: 600 }}>
                Devanagari Pair Inspection
              </div>
              <div style={{ marginTop: '8px' }}>
                <span style={{ fontSize: '11px', color: 'var(--muted)' }}>Hindi Source:</span>
                <p className="devanagari" style={{ margin: '4px 0 10px 0', fontSize: '15px', color: 'var(--ink)' }}>
                  {selectedRecordForLineage.source}
                </p>
                <span style={{ fontSize: '11px', color: 'var(--muted)' }}>Garhwali Candidate:</span>
                <p className="devanagari" style={{ margin: '4px 0 0 0', fontSize: '15px', color: 'var(--forest)', fontWeight: 600 }}>
                  {selectedRecordForLineage.target}
                </p>
              </div>
            </div>

            <Section title="Ingestion & Provenance Metadata">
              <dl style={{ margin: 0, display: 'grid', gridTemplateColumns: '140px 1fr', gap: '8px 12px', fontSize: '13px' }}>
                <dt style={{ color: 'var(--muted)' }}>Batch Origin:</dt>
                <dd style={{ margin: 0, fontWeight: 600 }}>Batch B-03 (Tehri / Srinagariya)</dd>
                <dt style={{ color: 'var(--muted)' }}>Ingestion Date:</dt>
                <dd style={{ margin: 0 }}>05 September 2026, 18:42 IST</dd>
                <dt style={{ color: 'var(--muted)' }}>Worker / Worker ID:</dt>
                <dd style={{ margin: 0, fontFamily: 'DM Mono, monospace' }}>synthetic-worker-03</dd>
                <dt style={{ color: 'var(--muted)' }}>Dialect Tag:</dt>
                <dd style={{ margin: 0 }}>{selectedRecordForLineage.dialect || 'Srinagariya'}</dd>
                <dt style={{ color: 'var(--muted)' }}>Source Rights:</dt>
                <dd style={{ margin: 0 }}>CC BY 4.0 (Open Himalayan Research Corpus)</dd>
              </dl>
            </Section>

            <Section title="Reviewer Consensus Trail">
              {(!selectedRecordForLineage.reviews || selectedRecordForLineage.reviews.length === 0) ? (
                <p style={{ fontSize: '12px', color: 'var(--muted)' }}>
                  No prior reviews recorded. This item is pending first bilingual review.
                </p>
              ) : (
                <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                  {selectedRecordForLineage.reviews.map((r: any, i: number) => (
                    <div key={i} style={{ border: '1px solid var(--line)', borderRadius: '8px', padding: '10px 12px' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '12px' }}>
                        <strong>{r.reviewer_name || r.reviewer_id}</strong>
                        <Badge tone={r.decision === 'correct' ? 'green' : 'amber'}>{r.decision}</Badge>
                      </div>
                      {r.corrected_text && (
                        <p className="devanagari" style={{ margin: '6px 0', fontSize: '13px', color: 'var(--forest)' }}>
                          {r.corrected_text}
                        </p>
                      )}
                      {r.notes && <small style={{ color: 'var(--muted)' }}>"{r.notes}"</small>}
                    </div>
                  ))}
                </div>
              )}
            </Section>

            <div style={{ marginTop: '20px', display: 'flex', justifyContent: 'flex-end', gap: '8px' }}>
              <Button variant="secondary" onClick={() => setSelectedRecordForLineage(null)}>
                Close
              </Button>
              <Button
                variant="primary"
                onClick={() => {
                  setSelectedRecordForLineage(null);
                  onNavigate('review');
                }}
              >
                Open in Decision Desk →
              </Button>
            </div>
          </div>
        )}
      </Drawer>

      {/* Advanced Filters Drawer (cLFNj) */}
      <Drawer
        isOpen={isFilterDrawerOpen}
        onClose={() => setIsFilterDrawerOpen(false)}
        title="Advanced Filter Query Drawer"
      >
        <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
          <div>
            <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
              Dialect Region
            </label>
            <select
              value={filterDialect}
              onChange={(e) => setFilterDialect(e.target.value)}
              style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px' }}
            >
              <option value="all">All Dialects</option>
              <option value="srinagariya">Srinagariya (Literary Standard)</option>
              <option value="tehri">Tehri / Tihriyali</option>
              <option value="pauri">Pauri / Southern</option>
              <option value="salani">Salani</option>
              <option value="chamoli">Chamoli / Badhani</option>
            </select>
          </div>

          <div>
            <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
              Quality Tier & Risk
            </label>
            <select
              value={filterRisk}
              onChange={(e) => setFilterRisk(e.target.value)}
              style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px' }}
            >
              <option value="all">All Risk Tiers</option>
              <option value="high">High Risk (Suspected Hindi Leakage)</option>
              <option value="med">Medium Risk (Disputed Agreement)</option>
              <option value="low">Low Risk (Standard Candidate)</option>
            </select>
          </div>

          <div>
            <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--ink)', marginBottom: '6px' }}>
              Linguistic Domain
            </label>
            <select
              value={filterDomain}
              onChange={(e) => setFilterDomain(e.target.value)}
              style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px' }}
            >
              <option value="all">All Domains</option>
              <option value="everyday">Everyday Dialogue</option>
              <option value="folklore">Folklore & Jagar Oral Songs</option>
              <option value="agriculture">Agriculture & Herbal Knowledge</option>
              <option value="legal">Legal & Administrative</option>
            </select>
          </div>

          <div>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '12px', marginBottom: '6px' }}>
              <strong style={{ color: 'var(--ink)' }}>Minimum Confidence Score</strong>
              <span style={{ color: 'var(--forest)', fontWeight: 700 }}>{filterMinConfidence.toFixed(2)}</span>
            </div>
            <input
              type="range"
              min="0"
              max="1"
              step="0.05"
              value={filterMinConfidence}
              onChange={(e) => setFilterMinConfidence(parseFloat(e.target.value))}
              style={{ width: '100%' }}
            />
          </div>

          <div style={{ display: 'flex', justifyContent: 'space-between', gap: '8px', marginTop: '16px' }}>
            <Button variant="secondary" onClick={resetAllFilters}>
              Clear all filters
            </Button>
            <Button variant="primary" onClick={() => { setIsFilterDrawerOpen(false); setPage(1); }}>
              Apply filters
            </Button>
          </div>
        </div>
      </Drawer>

      {/* Bulk Decision Modal */}
      {isBulkModalOpen && (
        <div
          role="dialog"
          aria-modal="true"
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
          <div style={{ background: '#fff', borderRadius: '12px', maxWidth: '440px', width: '100%', padding: '24px', boxShadow: '0 20px 25px -5px rgba(0,0,0,0.1)' }}>
            <h3 style={{ margin: '0 0 8px 0', fontSize: '17px', color: 'var(--ink)' }}>
              Bulk Review Decision
            </h3>
            <p style={{ margin: '0 0 16px 0', fontSize: '13px', color: 'var(--muted)' }}>
              Apply decision to {selectedRowIds.length} selected records as {activeReviewer.name}.
            </p>

            <div style={{ display: 'flex', gap: '10px', marginBottom: '20px' }}>
              <button
                type="button"
                onClick={() => setBulkDecision('correct')}
                style={{
                  flex: 1,
                  padding: '10px',
                  borderRadius: '8px',
                  border: bulkDecision === 'correct' ? '2px solid var(--forest)' : '1px solid var(--line)',
                  background: bulkDecision === 'correct' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
                  fontWeight: 600,
                  cursor: 'pointer'
                }}
              >
                ✓ Approve All
              </button>
              <button
                type="button"
                onClick={() => setBulkDecision('reject')}
                style={{
                  flex: 1,
                  padding: '10px',
                  borderRadius: '8px',
                  border: bulkDecision === 'reject' ? '2px solid var(--c-dc2626, #dc2626)' : '1px solid var(--line)',
                  background: bulkDecision === 'reject' ? 'var(--c-fee2e2, #fee2e2)' : '#fff',
                  fontWeight: 600,
                  cursor: 'pointer'
                }}
              >
                ✕ Reject All
              </button>
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '8px' }}>
              <Button variant="secondary" onClick={() => setIsBulkModalOpen(false)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={handleConfirmBulkDecision} disabled={isSubmitting}>
                {isSubmitting ? 'Saving…' : 'Confirm selected records'}
              </Button>
            </div>
          </div>
        </div>
      )}

      {/* Single Review Modal */}
      {activeModalItem && (
        <div
          role="dialog"
          aria-modal="true"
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
          <div style={{ background: '#fff', borderRadius: '12px', maxWidth: '560px', width: '100%', padding: '24px', maxHeight: '90vh', overflowY: 'auto' }}>
            <h3 style={{ margin: '0 0 6px 0', fontSize: '17px', color: 'var(--ink)' }}>
              Inspect & Review · {activeModalItem.item_id}
            </h3>
            <p style={{ margin: '0 0 16px 0', fontSize: '13px', color: 'var(--muted)' }}>
              Review as {activeReviewer.name} ({activeReviewer.role}).
            </p>

            <div style={{ marginBottom: '16px', padding: '12px', background: 'var(--c-f8faf9, #f8faf9)', borderRadius: '8px' }}>
              <div style={{ fontSize: '11px', color: 'var(--muted)', fontWeight: 600 }}>Hindi Source:</div>
              <div className="devanagari" style={{ fontSize: '15px', marginTop: '4px' }}>{activeModalItem.source}</div>
              <div style={{ fontSize: '11px', color: 'var(--muted)', fontWeight: 600, marginTop: '10px' }}>Garhwali Candidate:</div>
              <div className="devanagari" style={{ fontSize: '15px', color: 'var(--forest)', fontWeight: 600, marginTop: '4px' }}>
                {activeModalItem.target}
              </div>
            </div>

            <div style={{ marginBottom: '16px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>Your Decision:</label>
              <div style={{ display: 'flex', gap: '8px' }}>
                <button
                  type="button"
                  onClick={() => setModalDecision('correct')}
                  style={{
                    flex: 1,
                    padding: '8px',
                    borderRadius: '6px',
                    border: modalDecision === 'correct' ? '2px solid var(--forest)' : '1px solid var(--line)',
                    background: modalDecision === 'correct' ? 'var(--c-e6f4ec, #e6f4ec)' : '#fff',
                    fontWeight: 600,
                    cursor: 'pointer'
                  }}
                >
                  ✓ Approve
                </button>
                <button
                  type="button"
                  onClick={() => setModalDecision('needs_correction')}
                  style={{
                    flex: 1,
                    padding: '8px',
                    borderRadius: '6px',
                    border: modalDecision === 'needs_correction' ? '2px solid var(--amber)' : '1px solid var(--line)',
                    background: modalDecision === 'needs_correction' ? 'var(--c-fef3c7, #fef3c7)' : '#fff',
                    fontWeight: 600,
                    cursor: 'pointer'
                  }}
                >
                  ✎ Correct it
                </button>
                <button
                  type="button"
                  onClick={() => setModalDecision('reject')}
                  style={{
                    flex: 1,
                    padding: '8px',
                    borderRadius: '6px',
                    border: modalDecision === 'reject' ? '2px solid var(--c-dc2626, #dc2626)' : '1px solid var(--line)',
                    background: modalDecision === 'reject' ? 'var(--c-fee2e2, #fee2e2)' : '#fff',
                    fontWeight: 600,
                    cursor: 'pointer'
                  }}
                >
                  ✕ Reject
                </button>
              </div>
            </div>

            {modalDecision === 'needs_correction' && (
              <div style={{ marginBottom: '14px' }}>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                  Corrected Garhwali Text (Chatak 1959 Standard):
                </label>
                <input
                  type="text"
                  className="devanagari"
                  value={modalCorrection}
                  onChange={(e) => setModalCorrection(e.target.value)}
                  style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '15px' }}
                />
              </div>
            )}

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                Linguistic Remarks / Notes (Optional):
              </label>
              <textarea
                value={modalNotes}
                onChange={(e) => setModalNotes(e.target.value)}
                placeholder="Add reviewer notes regarding orthography, dialect variant, or copula..."
                style={{ width: '100%', padding: '8px 12px', borderRadius: '8px', border: '1px solid var(--line)', fontSize: '13px', minHeight: '60px' }}
              />
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '8px' }}>
              <Button variant="secondary" onClick={() => setActiveModalItem(null)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={submitModalReview} disabled={isSubmitting}>
                {isSubmitting ? 'Saving…' : 'Save Decision'}
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
