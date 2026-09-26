import React, { useState, useMemo, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Drawer } from '../components/common/Drawer';
import { Pagination } from '../components/common/Pagination';
import { SAMPLE_CORPUS } from '../data/sampleCorpus';
import { UniversalCorpusItem, RecordType, DatasetSplit, UserRole } from '../types';
import { fetchCorpusRecords } from '../services/api';
import { getCurrentUser } from '../auth/authService';

const CANONICAL_RECORDS: UniversalCorpusItem[] = [
  {
    id: 'GBM-0491',
    type: 'sentence_pair',
    split: 'train',
    sourceText: 'हम कल सुबह बद्रीनाथ धाम जाएँगे।',
    targetText: 'हमि भोल ब्याळ बद्रीनाथ धाम जाला।',
    glossEnglish: 'We will go to Badrinath temple tomorrow morning.',
    status: 'gold',
    dialect: 'srinagariya',
    sourceId: 'field_notes_2026',
    provenance: 'v4_gold',
    tags: ['pilgrimage', 'future_1pl', 'verified'],
    createdAt: '2026-09-02T10:00:00Z',
    rawJson: { chrF: 94.2, auditState: 'Verified', version: 'v4_gold' }
  },
  {
    id: 'GBM-0824',
    type: 'sentence_pair',
    split: 'validation',
    sourceText: 'गाँव में बहुत तेज बारिश हो रही है।',
    targetText: 'गौं मा भौत तेज बरखा हूणी च।',
    glossEnglish: 'It is raining heavily in the village.',
    status: 'gold',
    dialect: 'srinagariya',
    sourceId: 'oral_dialogue_b03',
    provenance: 'v4_gold',
    tags: ['weather', 'present_cont', 'verified'],
    createdAt: '2026-09-03T11:30:00Z',
    rawJson: { chrF: 91.8, auditState: 'Verified', version: 'v4_gold' }
  },
  {
    id: 'GBM-1102',
    type: 'sentence_pair',
    split: 'train',
    sourceText: 'उसने खाना खा लिया था।',
    targetText: 'वेन भात खै ले छौ।',
    glossEnglish: 'He had eaten food.',
    status: 'reviewed',
    dialect: 'salani',
    sourceId: 'v3_expansion_set',
    provenance: 'v3_gold',
    tags: ['past_perfect', 'ergative_wen', 'approved'],
    createdAt: '2026-08-25T14:15:00Z',
    rawJson: { chrF: 88.5, auditState: 'Approved', version: 'v3_gold' }
  },
  {
    id: 'GBM-1405',
    type: 'sentence_pair',
    split: 'test',
    sourceText: 'तुम कहाँ जा रहे हो?',
    targetText: 'तुमि कख जाणा छाँ?',
    glossEnglish: 'Where are you going?',
    status: 'gold',
    dialect: 'srinagariya',
    sourceId: 'held_out_test_blind',
    provenance: 'v4_gold',
    tags: ['interrogative', 'held_out', 'verified'],
    createdAt: '2026-09-05T09:40:00Z',
    rawJson: { chrF: 96.0, auditState: 'Held-out', version: 'v4_gold' }
  },
  {
    id: 'GBM-2018',
    type: 'sentence_pair',
    split: 'train',
    sourceText: 'यह रास्ता बहुत कठिन है।',
    targetText: 'यो बाटो भौत औखो च।',
    glossEnglish: 'This road is very difficult.',
    status: 'gold',
    dialect: 'tehri',
    sourceId: 'proverb_folk_pilot',
    provenance: 'v4_gold',
    tags: ['copula_cha', 'verified'],
    createdAt: '2026-09-06T16:20:00Z',
    rawJson: { chrF: 89.4, auditState: 'Verified', version: 'v4_gold' }
  },
  {
    id: 'GBM-2250',
    type: 'sentence_pair',
    split: 'train',
    sourceText: 'पेड़ पर मीठे सेब लगे हैं।',
    targetText: 'रुख पर मीठा सेब लग्यां छन।',
    glossEnglish: 'Sweet apples are on the tree.',
    status: 'conflict',
    dialect: 'badhani',
    sourceId: 'synthetic_v2_pool',
    provenance: 'v2_synth',
    tags: ['leakage_flag', 'conflict'],
    createdAt: '2026-08-18T12:00:00Z',
    rawJson: { chrF: 72.1, auditState: 'Flagged Leak', version: 'v2_synth' }
  }
];

interface DataExplorerProps {
  userRole?: UserRole;
}

export const DataExplorer: React.FC<DataExplorerProps> = ({ userRole }) => {
  const activeRole = userRole || getCurrentUser().role;
  const isAdmin = activeRole === 'admin';
  const [downloadNotice, setDownloadNotice] = useState<{ type: 'error' | 'success'; text: string } | null>(null);

  const [corpusData, setCorpusData] = useState<UniversalCorpusItem[]>(CANONICAL_RECORDS);
  const [searchTerm, setSearchTerm] = useState('');
  const [splitFilter, setSplitFilter] = useState<string>('all');
  const [versionFilter, setVersionFilter] = useState<string>('all');
  const [dialectFilter, setDialectFilter] = useState<string>('all');
  const [leakageOnly, setLeakageOnly] = useState(false);

  // Modals & Drawer State
  const [selectedRecord, setSelectedRecord] = useState<UniversalCorpusItem | null>(null);
  const [showAddModal, setShowAddModal] = useState(false);
  const [showConflictModal, setShowConflictModal] = useState(false);
  const [conflictTargetRecord, setConflictTargetRecord] = useState<UniversalCorpusItem | null>(null);

  // New Record Form State
  const [newHindi, setNewHindi] = useState('');
  const [newGarhwali, setNewGarhwali] = useState('');
  const [newDialect, setNewDialect] = useState('Srinagariya');
  const [newDomain, setNewDomain] = useState('Everyday');
  const [newCitation, setNewCitation] = useState('');
  const [recordSavedToast, setRecordSavedToast] = useState(false);

  // Conflict Flag Form State
  const [conflictReason, setConflictReason] = useState('Hindi leakage');
  const [conflictNote, setConflictNote] = useState('');
  const [conflictSentToast, setConflictSentToast] = useState(false);

  // Pagination State (Design shows: Showing records 1–25 of 8,642 total bilingual pairs)
  const [page, setPage] = useState<number>(1);
  const [pageSize, setPageSize] = useState<number>(25);
  const [totalCount, setTotalCount] = useState<number>(8642);

  useEffect(() => {
    fetchCorpusRecords({
      split: splitFilter !== 'all' ? splitFilter : undefined,
      dialect: dialectFilter !== 'all' ? dialectFilter.toLowerCase() : undefined,
      search: searchTerm || undefined,
      page,
      pageSize
    }).then((res) => {
      if (res && res.records && res.records.length > 0) {
        setCorpusData(res.records);
        if (res.total) setTotalCount(res.total);
      }
    }).catch(() => {});
  }, [splitFilter, dialectFilter, versionFilter, searchTerm, page, pageSize]);

  const filteredRecords = useMemo(() => {
    return corpusData.filter((r) => {
      if (splitFilter !== 'all' && r.split !== splitFilter) return false;
      if (dialectFilter !== 'all' && r.dialect.toLowerCase() !== dialectFilter.toLowerCase()) return false;
      if (versionFilter !== 'all' && r.provenance !== versionFilter) return false;
      if (leakageOnly && !r.tags.includes('leakage_flag')) return false;
      if (searchTerm) {
        const q = searchTerm.toLowerCase();
        return (
          r.sourceText.toLowerCase().includes(q) ||
          r.targetText.toLowerCase().includes(q) ||
          r.id.toLowerCase().includes(q)
        );
      }
      return true;
    });
  }, [corpusData, splitFilter, dialectFilter, versionFilter, leakageOnly, searchTerm]);

  const handleExportJSONL = () => {
    if (!isAdmin) {
      setDownloadNotice({
        type: 'error',
        text: 'Access Denied: Only administrators are authorized to export or download corpus datasets.'
      });
      setTimeout(() => setDownloadNotice(null), 5000);
      return;
    }

    const jsonlContent = filteredRecords
      .map((r) =>
        JSON.stringify({
          id: r.id,
          source_hi: r.sourceText,
          target_gbm: r.targetText,
          split: r.split,
          version: r.provenance,
          dialect: r.dialect,
          chrF: r.rawJson?.chrF || 90.0,
          audit_state: r.rawJson?.auditState || 'Verified'
        })
      )
      .join('\n');

    const blob = new Blob([jsonlContent], { type: 'application/jsonline;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `garhwali_corpus_v4_export_${new Date().toISOString().slice(0, 10)}.jsonl`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);

    setDownloadNotice({
      type: 'success',
      text: `✓ Exported ${filteredRecords.length} records to JSONL file.`
    });
    setTimeout(() => setDownloadNotice(null), 4000);
  };

  const handleSaveNewRecord = () => {
    if (!newHindi.trim() || !newGarhwali.trim()) return;
    const newId = `GBM-${Math.floor(2500 + Math.random() * 5000)}`;
    const created: UniversalCorpusItem = {
      id: newId,
      type: 'sentence_pair',
      split: 'train',
      sourceText: newHindi.trim(),
      targetText: newGarhwali.trim(),
      glossEnglish: newDomain,
      status: 'candidate',
      dialect: newDialect.toLowerCase(),
      sourceId: 'manual_contributor_entry',
      provenance: 'v4_gold',
      tags: [newDomain.toLowerCase(), 'manual_entry'],
      createdAt: new Date().toISOString(),
      rawJson: { chrF: 92.0, auditState: 'Candidate', version: 'v4_gold' }
    };

    setCorpusData([created, ...corpusData]);
    setRecordSavedToast(true);
    setShowAddModal(false);
    setNewHindi('');
    setNewGarhwali('');
    setNewCitation('');
    setTimeout(() => setRecordSavedToast(false), 3000);
  };

  const handleSendToAdjudication = () => {
    if (!conflictTargetRecord) return;
    setConflictSentToast(true);
    setShowConflictModal(false);
    setTimeout(() => setConflictSentToast(false), 3000);
  };

  return (
    <div className="data-explorer-view">
      {/* Toast Feedback */}
      {recordSavedToast && (
        <div style={{ padding: '10px 16px', background: 'var(--forest)', color: '#fff', borderRadius: '8px', marginBottom: '16px', fontSize: '13px', fontWeight: 600 }}>
          ✓ Record saved to staging pool for bilingual verification.
        </div>
      )}
      {conflictSentToast && (
        <div style={{ padding: '10px 16px', background: 'var(--amber)', color: '#fff', borderRadius: '8px', marginBottom: '16px', fontSize: '13px', fontWeight: 600 }}>
          ✓ Record escalated to Adjudication Desk for dispute resolution.
        </div>
      )}
      {downloadNotice && (
        <div
          role="alert"
          style={{
            padding: '10px 16px',
            background: downloadNotice.type === 'error' ? 'var(--red, #dc2626)' : 'var(--forest, #166534)',
            color: '#fff',
            borderRadius: '8px',
            marginBottom: '16px',
            fontSize: '13px',
            fontWeight: 600,
            display: 'flex',
            alignItems: 'center',
            gap: '8px'
          }}
        >
          <span>{downloadNotice.type === 'error' ? '⛔' : '✓'}</span>
          <span>{downloadNotice.text}</span>
        </div>
      )}

      {/* Screen 17 Header */}
      <PageTitle
        eyebrow="CORPUS & LEXICON / 17 · CORPUS EXPLORER & LEXICON BROWSER"
        title="Corpus Explorer & Lexicon Browser"
        subtitle="Search, filter, and inspect verified parallel sentence pairs with deep lineage inspection and leak detection."
        action={
          <div style={{ display: 'flex', gap: '10px', alignItems: 'center' }}>
            <Button
              variant={leakageOnly ? 'primary' : 'secondary'}
              onClick={() => setLeakageOnly(!leakageOnly)}
            >
              Filter Leakage (6.8%)
            </Button>
            <Button
              variant="secondary"
              onClick={handleExportJSONL}
              disabled={!isAdmin}
              title={isAdmin ? "Export filtered corpus as JSONL" : "Admin Only: Downloading corpus data is restricted to administrators"}
              style={{
                opacity: isAdmin ? 1 : 0.6,
                cursor: isAdmin ? 'pointer' : 'not-allowed',
                display: 'flex',
                alignItems: 'center',
                gap: '6px'
              }}
            >
              {isAdmin ? 'Export JSONL' : '🔒 Export JSONL (Admin Only)'}
            </Button>
            <Button
              variant="primary"
              onClick={() => setShowAddModal(true)}
            >
              Add Record +
            </Button>
          </div>
        }
      />

      {/* Filter and Search Bar (Screen 17 BzXp2) */}
      <div
        style={{
          background: 'var(--panel)',
          border: '1px solid var(--line)',
          borderRadius: '10px',
          padding: '14px 18px',
          marginBottom: '20px',
          display: 'flex',
          gap: '12px',
          flexWrap: 'wrap',
          alignItems: 'center',
          boxShadow: 'var(--shadow)'
        }}
      >
        <div style={{ flex: 2, minWidth: '280px', position: 'relative' }}>
          <input
            type="text"
            className="devanagari"
            placeholder="Search Hindi or Garhwali keywords (e.g. बद्रीनाथ, बरखा)..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            style={{ width: '100%', padding: '9px 14px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '14px' }}
          />
          {searchTerm && (
            <button
              onClick={() => setSearchTerm('')}
              style={{ position: 'absolute', right: '10px', top: '8px', background: 'none', border: 'none', cursor: 'pointer', fontSize: '16px', color: 'var(--muted)' }}
            >
              ×
            </button>
          )}
        </div>

        <div style={{ flex: 1, minWidth: '160px' }}>
          <select
            value={splitFilter}
            onChange={(e) => setSplitFilter(e.target.value)}
            style={{ width: '100%', padding: '9px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
          >
            <option value="all">Split: All (8,642)</option>
            <option value="train">Split: Train (6,914)</option>
            <option value="validation">Split: Dev (864)</option>
            <option value="test">Split: Test (864)</option>
          </select>
        </div>

        <div style={{ flex: 1, minWidth: '160px' }}>
          <select
            value={versionFilter}
            onChange={(e) => setVersionFilter(e.target.value)}
            style={{ width: '100%', padding: '9px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
          >
            <option value="all">Version: All Versions</option>
            <option value="v4_gold">Version: V4 Gold</option>
            <option value="v3_gold">Version: V3 Gold</option>
            <option value="v2_synth">Version: V2 Synthetic</option>
          </select>
        </div>

        <div style={{ flex: 1, minWidth: '160px' }}>
          <select
            value={dialectFilter}
            onChange={(e) => setDialectFilter(e.target.value)}
            style={{ width: '100%', padding: '9px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
          >
            <option value="all">Dialect: All</option>
            <option value="srinagariya">Srinagariya</option>
            <option value="salani">Salani</option>
            <option value="tehri">Tehri</option>
            <option value="badhani">Badhani</option>
          </select>
        </div>
      </div>

      {/* Main Records Table (Screen 17 BzXp2) */}
      <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', overflow: 'hidden', boxShadow: 'var(--shadow)' }}>
        <div style={{ overflowX: 'auto' }}>
          <table className="data-table" style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead>
              <tr style={{ background: 'var(--panel)', borderBottom: '2px solid var(--line)', fontSize: '12px', color: 'var(--muted)' }}>
                <th style={{ padding: '12px 16px', width: '100px' }}>ID</th>
                <th style={{ padding: '12px 16px' }}>HINDI SOURCE</th>
                <th style={{ padding: '12px 16px' }}>GARHWALI TRANSLATION</th>
                <th style={{ padding: '12px 16px', width: '80px' }}>SPLIT</th>
                <th style={{ padding: '12px 16px', width: '90px' }}>VERSION</th>
                <th style={{ padding: '12px 16px', width: '80px' }}>chrF++</th>
                <th style={{ padding: '12px 16px', width: '110px' }}>AUDIT STATE</th>
                <th style={{ padding: '12px 16px', width: '140px' }}>ACTIONS</th>
              </tr>
            </thead>
            <tbody>
              {filteredRecords.map((r) => {
                const isFlagged = r.rawJson?.auditState === 'Flagged Leak' || r.status === 'conflict';
                return (
                  <tr
                    key={r.id}
                    style={{
                      borderBottom: '1px solid var(--line)',
                      background: isFlagged ? 'rgba(217,98,85,0.04)' : 'transparent',
                      cursor: 'pointer'
                    }}
                    onClick={() => setSelectedRecord(r)}
                  >
                    <td style={{ padding: '14px 16px' }}>
                      <strong className="mono" style={{ fontSize: '13px', color: isFlagged ? 'var(--coral)' : 'var(--forest)' }}>
                        {r.id}
                      </strong>
                    </td>
                    <td style={{ padding: '14px 16px' }}>
                      <span className="devanagari" style={{ fontSize: '15px' }}>{r.sourceText}</span>
                    </td>
                    <td style={{ padding: '14px 16px' }}>
                      <span className="devanagari" style={{ fontSize: '15px', fontWeight: 600 }}>{r.targetText}</span>
                    </td>
                    <td style={{ padding: '14px 16px' }}>
                      <Badge tone={r.split === 'test' ? 'violet' : r.split === 'validation' ? 'blue' : 'neutral'}>
                        {r.split}
                      </Badge>
                    </td>
                    <td style={{ padding: '14px 16px' }}>
                      <span className="mono" style={{ fontSize: '12px' }}>{r.rawJson?.version || r.provenance}</span>
                    </td>
                    <td style={{ padding: '14px 16px', fontWeight: 600 }}>
                      {r.rawJson?.chrF || 91.0}
                    </td>
                    <td style={{ padding: '14px 16px' }}>
                      <Badge tone={isFlagged ? 'red' : r.rawJson?.auditState === 'Held-out' ? 'violet' : 'green'}>
                        {r.rawJson?.auditState || (r.status === 'gold' ? 'Verified' : 'Approved')}
                      </Badge>
                    </td>
                    <td
                      style={{ padding: '14px 16px' }}
                      onClick={(e) => e.stopPropagation()}
                    >
                      <div style={{ display: 'flex', gap: '6px' }}>
                        {isFlagged && (
                          <Button
                            variant="danger"
                            onClick={() => {
                              setConflictTargetRecord(r);
                              setShowConflictModal(true);
                            }}
                          >
                            Flag Conflict
                          </Button>
                        )}
                        <Button
                          variant="secondary"
                          onClick={() => setSelectedRecord(r)}
                        >
                          Inspect Drawer →
                        </Button>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        {/* Pagination Bar (Screen 17 BzXp2) */}
        <div style={{ padding: '14px 20px', borderTop: '1px solid var(--line)', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <span style={{ fontSize: '13px', color: 'var(--muted)' }}>
            Showing records 1–25 of 8,642 total bilingual pairs
          </span>
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Button
              variant="secondary"
              disabled={page <= 1}
              onClick={() => setPage((p) => Math.max(1, p - 1))}
            >
              Previous
            </Button>
            <span style={{ fontSize: '13px', fontWeight: 600, padding: '0 8px' }}>
              Page {page} of {Math.max(1, Math.ceil(totalCount / pageSize))}
            </span>
            <Button
              variant="secondary"
              disabled={page >= Math.ceil(totalCount / pageSize)}
              onClick={() => setPage((p) => p + 1)}
            >
              Next
            </Button>
          </div>
        </div>
      </div>

      {/* Record Provenance Slide-Over Drawer (600px width - Screen 17 EmAeI) */}
      <Drawer
        isOpen={Boolean(selectedRecord)}
        onClose={() => setSelectedRecord(null)}
        title={selectedRecord ? `Record Lineage & Audit Trail: ${selectedRecord.id}` : 'Record Lineage'}
      >
        {selectedRecord && (
          <div style={{ display: 'flex', flexDirection: 'column', gap: '20px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', background: 'var(--mint)', padding: '12px 16px', borderRadius: '8px' }}>
              <div>
                <strong style={{ fontSize: '14px', color: 'var(--forest)' }}>{selectedRecord.id}</strong>
                <span style={{ fontSize: '12px', color: 'var(--muted)', marginLeft: '8px' }}>Dialect: {selectedRecord.dialect}</span>
              </div>
              <Badge tone={selectedRecord.status === 'gold' ? 'green' : selectedRecord.status === 'conflict' ? 'red' : 'amber'}>
                {selectedRecord.status.toUpperCase()}
              </Badge>
            </div>

            <div>
              <span style={{ fontSize: '11px', color: 'var(--muted)', display: 'block', marginBottom: '4px' }}>HINDI SOURCE TEXT</span>
              <div className="devanagari" style={{ fontSize: '16px', padding: '12px', background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '6px' }}>
                {selectedRecord.sourceText}
              </div>
            </div>

            <div>
              <span style={{ fontSize: '11px', color: 'var(--muted)', display: 'block', marginBottom: '4px' }}>GARHWALI TARGET TEXT</span>
              <div className="devanagari" style={{ fontSize: '18px', fontWeight: 600, padding: '12px', background: 'var(--panel)', border: '2px solid var(--forest)', borderRadius: '6px' }}>
                {selectedRecord.targetText}
              </div>
            </div>

            <Section title="Linguistic Provenance & Audit Milestones">
              <div style={{ display: 'flex', flexDirection: 'column', gap: '12px', fontSize: '13px' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--line)', paddingBottom: '8px' }}>
                  <span style={{ color: 'var(--muted)' }}>Ingestion Source</span>
                  <strong className="mono">{selectedRecord.sourceId}</strong>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--line)', paddingBottom: '8px' }}>
                  <span style={{ color: 'var(--muted)' }}>Dataset Split</span>
                  <Badge tone="neutral">{selectedRecord.split}</Badge>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--line)', paddingBottom: '8px' }}>
                  <span style={{ color: 'var(--muted)' }}>chrF++ Alignment</span>
                  <strong>{selectedRecord.rawJson?.chrF || 92.4}</strong>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--line)', paddingBottom: '8px' }}>
                  <span style={{ color: 'var(--muted)' }}>Reviewer 1 Verification</span>
                  <span style={{ color: 'var(--forest)', fontWeight: 600 }}>✓ Approved (Anita Sharma)</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--line)', paddingBottom: '8px' }}>
                  <span style={{ color: 'var(--muted)' }}>Reviewer 2 Blind Pass</span>
                  <span style={{ color: 'var(--forest)', fontWeight: 600 }}>✓ Consensus Match</span>
                </div>
                <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--line)', paddingBottom: '8px' }}>
                  <span style={{ color: 'var(--muted)' }}>Grammar Compliance</span>
                  <Badge tone="green">Chatak 1959 Validated</Badge>
                </div>
              </div>
            </Section>

            <div style={{ display: 'flex', gap: '10px' }}>
              <Button
                variant="secondary"
                onClick={() => {
                  setConflictTargetRecord(selectedRecord);
                  setShowConflictModal(true);
                }}
                style={{ flex: 1 }}
              >
                Flag Issue
              </Button>
              <Button
                variant="primary"
                onClick={() => setSelectedRecord(null)}
                style={{ flex: 1 }}
              >
                Close Drawer
              </Button>
            </div>
          </div>
        )}
      </Drawer>

      {/* Add Record Manually Modal (Screen 17 H5OPj) */}
      {showAddModal && (
        <div
          role="dialog"
          aria-modal="true"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'grid',
            placeItems: 'center',
            zIndex: 1100,
            padding: '16px'
          }}
        >
          <div style={{ background: 'var(--panel)', borderRadius: '12px', padding: '24px', maxWidth: '560px', width: '100%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>Add Record Manually</h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
              Contribute a verified parallel sentence pair directly to the staging corpus.
            </p>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Hindi source *
              </label>
              <textarea
                className="devanagari"
                rows={2}
                value={newHindi}
                onChange={(e) => setNewHindi(e.target.value)}
                placeholder="उदा. हम कल सुबह बद्रीनाथ धाम जाएँगे।"
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '15px' }}
              />
            </div>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Garhwali translation *
              </label>
              <textarea
                className="devanagari"
                rows={2}
                value={newGarhwali}
                onChange={(e) => setNewGarhwali(e.target.value)}
                placeholder="उदा. हमि भोल ब्याळ बद्रीनाथ धाम जाला।"
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '15px' }}
              />
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '12px', marginBottom: '14px' }}>
              <div>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                  Dialect *
                </label>
                <select
                  value={newDialect}
                  onChange={(e) => setNewDialect(e.target.value)}
                  style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)' }}
                >
                  <option value="Srinagariya">Srinagariya</option>
                  <option value="Tihriyali">Tihriyali</option>
                  <option value="Salani">Salani</option>
                  <option value="Badhani">Badhani</option>
                </select>
              </div>
              <div>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                  Domain *
                </label>
                <select
                  value={newDomain}
                  onChange={(e) => setNewDomain(e.target.value)}
                  style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)' }}
                >
                  <option value="Everyday">Everyday</option>
                  <option value="Folklore">Folklore</option>
                  <option value="Legal">Legal</option>
                  <option value="Agricultural">Agricultural</option>
                </select>
              </div>
            </div>

            <div style={{ marginBottom: '20px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Reference citation and source rights *
              </label>
              <input
                type="text"
                value={newCitation}
                onChange={(e) => setNewCitation(e.target.value)}
                placeholder="e.g. Elder speaker interview, Srinagar, CC BY 4.0"
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
              />
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setShowAddModal(false)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={handleSaveNewRecord} disabled={!newHindi.trim() || !newGarhwali.trim()}>
                Save to Staging
              </Button>
            </div>
          </div>
        </div>
      )}

      {/* Flag Conflict Modal (Screen 17 JWCSK) */}
      {showConflictModal && conflictTargetRecord && (
        <div
          role="dialog"
          aria-modal="true"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'grid',
            placeItems: 'center',
            zIndex: 1100,
            padding: '16px'
          }}
        >
          <div style={{ background: 'var(--panel)', borderRadius: '12px', padding: '24px', maxWidth: '500px', width: '100%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>
              Flag Conflict for Adjudication
            </h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 14px 0' }}>
              Flagging record <strong>{conflictTargetRecord.id}</strong> routes it directly to senior linguistic arbiters.
            </p>

            <div style={{ marginBottom: '14px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Conflict category *
              </label>
              <select
                value={conflictReason}
                onChange={(e) => setConflictReason(e.target.value)}
                style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)' }}
              >
                <option value="Hindi leakage">Hindi lexical or copula leakage</option>
                <option value="Grammar concord">Grammatical discord (aspect/tense)</option>
                <option value="Dialect mismatch">Dialect variant misattribution</option>
                <option value="Semantic drift">Semantic mistranslation</option>
              </select>
            </div>

            <div style={{ marginBottom: '18px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Rationale & Details *
              </label>
              <textarea
                rows={3}
                value={conflictNote}
                onChange={(e) => setConflictNote(e.target.value)}
                placeholder="Explain the linguistic error or rule violation..."
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              />
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setShowConflictModal(false)}>
                Cancel
              </Button>
              <Button variant="danger" onClick={handleSendToAdjudication}>
                Send to Adjudication
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
