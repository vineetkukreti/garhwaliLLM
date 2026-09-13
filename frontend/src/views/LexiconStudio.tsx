import React, { useState, useEffect } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Pagination } from '../components/common/Pagination';
import { INITIAL_LEXEMES } from '../data/lexiconData';
import { fetchLexicon, fetchCorpusRecords } from '../services/api';

interface CorpusRecord {
  id: string;
  hindi: string;
  garhwali: string;
  split: 'train' | 'val' | 'test';
  version: string;
  score: number;
  status: string;
  dialect: string;
  domain: string;
}

const INITIAL_CORPUS_RECORDS: CorpusRecord[] = [
  {
    id: 'GBM-0491',
    hindi: 'हम कल सुबह बद्रीनाथ धाम जाएँगे।',
    garhwali: 'हमि भोल ब्याळ बद्रीनाथ धाम जाला।',
    split: 'train',
    version: 'v4_gold',
    score: 94.2,
    status: 'Verified',
    dialect: 'Srinagariya',
    domain: 'culture'
  },
  {
    id: 'GBM-0824',
    hindi: 'गाँव में बहुत तेज बारिश हो रही है।',
    garhwali: 'गौं मा भौत तेज बरखा हूणी च।',
    split: 'val',
    version: 'v4_gold',
    score: 91.8,
    status: 'Verified',
    dialect: 'Tehri',
    domain: 'weather'
  },
  {
    id: 'GBM-1102',
    hindi: 'उसने खाना खा लिया था।',
    garhwali: 'वेन भात खै ले छौ।',
    split: 'train',
    version: 'v3_gold',
    score: 88.5,
    status: 'Approved',
    dialect: 'Pauri',
    domain: 'daily_life'
  },
  {
    id: 'GBM-1405',
    hindi: 'तुम कहाँ जा रहे हो?',
    garhwali: 'तुमि कख जाणा छाँ?',
    split: 'test',
    version: 'v4_gold',
    score: 96.0,
    status: 'Held-out',
    dialect: 'Central Standard',
    domain: 'daily_life'
  },
  {
    id: 'GBM-2018',
    hindi: 'यह रास्ता बहुत कठिन है।',
    garhwali: 'यो बाटो भौत औखो च।',
    split: 'train',
    version: 'v4_gold',
    score: 89.4,
    status: 'Verified',
    dialect: 'Chamoli',
    domain: 'geography'
  },
  {
    id: 'GBM-2250',
    hindi: 'पेड़ पर मीठे सेब लगे हैं।',
    garhwali: 'रुख पर मीठा सेब लग्यां छन।',
    split: 'train',
    version: 'v2_synth',
    score: 72.1,
    status: 'Flagged Leak',
    dialect: 'Salani',
    domain: 'nature'
  }
];

export const LexiconStudio: React.FC<{ onNavigate?: (route: Route) => void }> = ({ onNavigate }) => {
  const [viewTab, setViewTab] = useState<'corpus' | 'lexemes'>('corpus');

  // Corpus Table State (Screen 17)
  const [corpusRecords, setCorpusRecords] = useState<CorpusRecord[]>(INITIAL_CORPUS_RECORDS);
  const [totalCorpusCount, setTotalCorpusCount] = useState<number>(8642);
  const [corpusSearch, setCorpusSearch] = useState('');
  const [splitFilter, setSplitFilter] = useState('all');
  const [versionFilter, setVersionFilter] = useState('all');
  const [dialectFilter, setDialectFilter] = useState('all');
  const [leakageOnly, setLeakageOnly] = useState(false);
  const [corpusPage, setCorpusPage] = useState<number>(1);
  const [corpusPageSize, setCorpusPageSize] = useState<number>(25);

  // Inspector Drawer State (EmAeI)
  const [selectedRecord, setSelectedRecord] = useState<CorpusRecord | null>(null);

  // Modals & Conflict Flag
  const [showAddModal, setShowAddModal] = useState(false);
  const [showFlagModal, setShowFlagModal] = useState<CorpusRecord | null>(null);
  const [toastMessage, setToastMessage] = useState<string | null>(null);

  // New Record Form
  const [newHindi, setNewHindi] = useState('');
  const [newGarhwali, setNewGarhwali] = useState('');
  const [newDialect, setNewDialect] = useState('Srinagariya');

  // Lexicon Review Mode State
  const [lexemes, setLexemes] = useState(INITIAL_LEXEMES);
  const [selectedLexemeId, setSelectedLexemeId] = useState(INITIAL_LEXEMES[0].id);
  const [lexemeSearch, setLexemeSearch] = useState('');

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 3600);
  };

  useEffect(() => {
    fetchCorpusRecords({
      search: corpusSearch,
      split: splitFilter,
      dialect: dialectFilter,
      page: corpusPage,
      pageSize: corpusPageSize
    }).then((res) => {
      if (res && res.records && res.records.length > 0) {
        setTotalCorpusCount(res.total);
        const mapped: CorpusRecord[] = res.records.map((r: any) => ({
          id: r.pair_id || r.id || r._id,
          hindi: r.source || r.source_text_raw || r.hindi || '',
          garhwali: r.target || r.target_text_raw || r.garhwali || '',
          split: (r.split || 'train') as any,
          version: r.version || r.release || 'v4_gold',
          score: Math.round((r.confidence || 0.92) * 1000) / 10,
          status: r.status === 'gold' ? 'Verified' : (r.status || 'Approved'),
          dialect: r.dialect || 'Srinagariya',
          domain: r.domain || 'general'
        }));
        setCorpusRecords(mapped);
      }
    });
  }, [corpusSearch, splitFilter, dialectFilter, corpusPage, corpusPageSize]);

  const filteredCorpus = corpusRecords.filter((r) => {
    if (leakageOnly && !r.status.toLowerCase().includes('leak') && r.score >= 80) {
      return false;
    }
    if (versionFilter !== 'all' && r.version !== versionFilter) return false;
    return true;
  });

  const handleExportJsonl = () => {
    showToast('Export manifest generated · Downloading dataset release artifact: kafal_v4_corpus_export.jsonl');
  };

  const handleCreateRecord = () => {
    if (!newGarhwali.trim()) return;
    const newRec: CorpusRecord = {
      id: `GBM-${Math.floor(2500 + Math.random() * 5000)}`,
      hindi: newHindi || 'नया वाक्य',
      garhwali: newGarhwali.trim(),
      split: 'train',
      version: 'v4_candidate',
      score: 95.0,
      status: 'Candidate',
      dialect: newDialect,
      domain: 'daily_dialogue'
    };
    setCorpusRecords([newRec, ...corpusRecords]);
    setTotalCorpusCount((prev) => prev + 1);
    setShowAddModal(false);
    showToast(`Record #${newRec.id} created and committed to Candidate review pool`);
  };

  const currentLexeme = lexemes.find((x) => x.id === selectedLexemeId) || lexemes[0];

  return (
    <div className="lexicon-studio-view" style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
      {/* Dismissible Toast Banner */}
      {toastMessage && (
        <div
          role="status"
          aria-live="polite"
          style={{
            background: 'var(--forest)',
            color: '#fff',
            border: '1px solid var(--teal)',
            borderRadius: 8,
            padding: '10px 16px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'space-between',
            fontSize: 12,
            fontWeight: 600
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            <span style={{ width: 8, height: 8, borderRadius: '50%', background: 'var(--teal)' }} />
            <span>{toastMessage}</span>
          </div>
          <button
            onClick={() => setToastMessage(null)}
            style={{ background: 'none', border: 'none', color: '#fff', cursor: 'pointer', fontSize: 13, padding: 0 }}
          >
            ✕ Dismiss
          </button>
        </div>
      )}

      {/* Screen Mode Switcher */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid var(--line)', paddingBottom: 12 }}>
        <div style={{ display: 'flex', gap: 8 }}>
          <button
            onClick={() => setViewTab('corpus')}
            style={{
              padding: '8px 16px',
              borderRadius: 8,
              border: viewTab === 'corpus' ? '1px solid var(--forest)' : '1px solid transparent',
              background: viewTab === 'corpus' ? 'var(--mint)' : 'transparent',
              color: viewTab === 'corpus' ? 'var(--forest)' : 'var(--muted)',
              fontWeight: 600,
              fontSize: 13,
              cursor: 'pointer'
            }}
          >
            17 · Corpus Explorer & Lexicon Browser (डेटाबेस व लेक्सिकॉन)
          </button>
          <button
            onClick={() => setViewTab('lexemes')}
            style={{
              padding: '8px 16px',
              borderRadius: 8,
              border: viewTab === 'lexemes' ? '1px solid var(--forest)' : '1px solid transparent',
              background: viewTab === 'lexemes' ? 'var(--mint)' : 'transparent',
              color: viewTab === 'lexemes' ? 'var(--forest)' : 'var(--muted)',
              fontWeight: 600,
              fontSize: 13,
              cursor: 'pointer'
            }}
          >
            Lexeme Deep Review (शब्दकोश सत्यापन)
          </button>
        </div>

        {onNavigate && (
          <Button variant="secondary" onClick={() => onNavigate('queue')} style={{ fontSize: 12 }}>
            ← Back to Queue
          </Button>
        )}
      </div>

      {/* VIEW TAB 1: Screen 17 · Corpus Explorer & Lexicon Browser */}
      {viewTab === 'corpus' && (
        <div style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
          {/* Header Row */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: 12 }}>
            <div>
              <div style={{ color: 'var(--teal)', fontSize: 11, fontWeight: 700, letterSpacing: 1.2, textTransform: 'uppercase' }}>
                EXPLORE · {totalCorpusCount.toLocaleString()} RECORD REPOSITORY
              </div>
              <h1 style={{ fontSize: 24, fontWeight: 700, margin: '4px 0 6px 0', color: 'var(--ink)' }}>
                Corpus Explorer & Lexicon Browser
              </h1>
              <p style={{ margin: 0, fontSize: 13, color: 'var(--muted)' }}>
                Full search and inspection across V1, V2, V3, and V4 Gold bilingual splits with dialect flags.
              </p>
            </div>

            {/* Actions Bar */}
            <div style={{ display: 'flex', gap: 10, alignItems: 'center' }}>
              <Button
                id="L5ePQ"
                variant="secondary"
                onClick={() => {
                  setLeakageOnly(!leakageOnly);
                  showToast(leakageOnly ? 'Filter reset: showing all records' : 'Filter active: showing 6.8% flagged leakage records');
                }}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: 6,
                  fontSize: 12.5,
                  padding: '8px 14px',
                  background: leakageOnly ? 'var(--amber-soft)' : undefined,
                  borderColor: leakageOnly ? 'var(--amber)' : undefined
                }}
              >
                ⚠️ Filter Leakage (6.8%)
              </Button>

              <Button
                id="fIozJ"
                variant="primary"
                onClick={handleExportJsonl}
                style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12.5, padding: '8px 14px' }}
              >
                ⬇ Export JSONL
              </Button>

              <Button
                id="Lbj92"
                variant="secondary"
                onClick={() => setShowAddModal(true)}
                style={{ fontSize: 12.5, padding: '8px 14px' }}
              >
                + Add Record
              </Button>
            </div>
          </div>

          {/* Search & Filter Strip */}
          <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 12, display: 'flex', gap: 12, flexWrap: 'wrap', alignItems: 'center' }}>
            <input
              id="Mo0mk"
              type="text"
              placeholder="Search Hindi or Garhwali keywords (e.g. बद्रीनाथ, बरखा)..."
              value={corpusSearch}
              onChange={(e) => {
                setCorpusSearch(e.target.value);
                setCorpusPage(1);
              }}
              style={{ flex: 1, minWidth: 260, padding: '8px 14px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 13 }}
            />

            <select
              value={splitFilter}
              onChange={(e) => setSplitFilter(e.target.value)}
              style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
            >
              <option value="all">Split: All ({totalCorpusCount.toLocaleString()})</option>
              <option value="train">Train</option>
              <option value="val">Validation</option>
              <option value="test">Test (Held-out)</option>
            </select>

            <select
              value={versionFilter}
              onChange={(e) => setVersionFilter(e.target.value)}
              style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
            >
              <option value="all">Version: All Releases</option>
              <option value="v4_gold">V4 Gold</option>
              <option value="v3_gold">V3 Gold</option>
              <option value="v2_synth">V2 Synthetic</option>
            </select>

            <select
              value={dialectFilter}
              onChange={(e) => setDialectFilter(e.target.value)}
              style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
            >
              <option value="all">Dialect: All</option>
              <option value="Srinagariya">Srinagariya (Central)</option>
              <option value="Tehri">Tehri</option>
              <option value="Pauri">Pauri / Salani</option>
              <option value="Chamoli">Chamoli / Badhani</option>
            </select>
          </div>

          {/* Records Table */}
          <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, overflow: 'hidden' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: 13 }}>
              <thead>
                <tr style={{ background: 'var(--surface-alt)', borderBottom: '1px solid var(--line)', color: 'var(--muted)', fontSize: 11, fontWeight: 700, textTransform: 'uppercase' }}>
                  <th style={{ padding: '12px 16px', width: 110 }}>Record ID</th>
                  <th style={{ padding: '12px 16px' }}>Hindi Source</th>
                  <th style={{ padding: '12px 16px' }}>Garhwali Translation</th>
                  <th style={{ padding: '12px 14px', width: 80 }}>Split</th>
                  <th style={{ padding: '12px 14px', width: 90 }}>Version</th>
                  <th style={{ padding: '12px 14px', width: 70 }}>Score</th>
                  <th style={{ padding: '12px 14px', width: 110 }}>Status</th>
                  <th style={{ padding: '12px 16px', width: 140, textAlign: 'right' }}>Actions</th>
                </tr>
              </thead>
              <tbody>
                {filteredCorpus.map((row) => (
                  <tr
                    key={row.id}
                    style={{
                      borderBottom: '1px solid var(--line)',
                      background: selectedRecord?.id === row.id ? 'var(--mint)' : 'transparent',
                      cursor: 'pointer'
                    }}
                    onClick={() => setSelectedRecord(row)}
                  >
                    <td style={{ padding: '14px 16px', fontFamily: 'monospace', fontWeight: 600, color: 'var(--ink)' }}>
                      {row.id}
                    </td>
                    <td className="devanagari" style={{ padding: '14px 16px', color: 'var(--ink)', fontWeight: 500 }}>
                      {row.hindi}
                    </td>
                    <td className="devanagari" style={{ padding: '14px 16px', color: 'var(--forest)', fontWeight: 600 }}>
                      {row.garhwali}
                    </td>
                    <td style={{ padding: '14px 14px' }}>
                      <Badge tone={row.split === 'test' ? 'violet' : row.split === 'val' ? 'amber' : 'neutral'}>
                        {row.split}
                      </Badge>
                    </td>
                    <td style={{ padding: '14px 14px', fontSize: 11, color: 'var(--muted)' }}>
                      {row.version}
                    </td>
                    <td style={{ padding: '14px 14px', fontWeight: 600, color: row.score >= 90 ? 'var(--forest)' : row.score >= 80 ? 'var(--amber)' : 'var(--red)' }}>
                      {row.score}
                    </td>
                    <td style={{ padding: '14px 14px' }}>
                      <Badge tone={row.status === 'Verified' ? 'green' : row.status === 'Approved' ? 'blue' : row.status === 'Flagged Leak' ? 'red' : 'neutral'}>
                        {row.status}
                      </Badge>
                    </td>
                    <td style={{ padding: '14px 16px', textAlign: 'right' }}>
                      <button
                        onClick={(e) => {
                          e.stopPropagation();
                          setSelectedRecord(row);
                        }}
                        style={{
                          background: 'none',
                          border: 'none',
                          color: 'var(--forest)',
                          fontWeight: 600,
                          fontSize: 12,
                          cursor: 'pointer'
                        }}
                      >
                        Inspect Drawer →
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>

            {/* Pagination Controls */}
            <div id="KDtU8" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '14px 20px', background: 'var(--surface-alt)', borderTop: '1px solid var(--line)' }}>
              <span style={{ fontSize: 12, color: 'var(--muted)' }}>
                Showing records 1–{filteredCorpus.length} of {totalCorpusCount.toLocaleString()} total bilingual pairs
              </span>
              <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
                <Button
                  id="itPwn"
                  variant="secondary"
                  onClick={() => setCorpusPage((p) => Math.max(1, p - 1))}
                  disabled={corpusPage === 1}
                  style={{ fontSize: 12, padding: '4px 10px' }}
                >
                  Previous
                </Button>
                <span style={{ fontSize: 12, color: 'var(--ink)' }}>
                  Page <b>{corpusPage}</b> of {Math.ceil(totalCorpusCount / corpusPageSize)}
                </span>
                <Button
                  id="Q0vxe"
                  variant="secondary"
                  onClick={() => setCorpusPage((p) => p + 1)}
                  style={{ fontSize: 12, padding: '4px 10px' }}
                >
                  Next
                </Button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* VIEW TAB 2: Lexeme Deep Inspector Mode */}
      {viewTab === 'lexemes' && (
        <div style={{ display: 'grid', gridTemplateColumns: '320px minmax(0, 1fr)', gap: 20 }}>
          {/* Left Column: Lexeme List */}
          <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 16, display: 'flex', flexDirection: 'column', gap: 12 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <span style={{ fontSize: 13, fontWeight: 700, color: 'var(--ink)' }}>Lexeme Queue ({lexemes.length})</span>
              <Badge tone="green">Curated</Badge>
            </div>
            <input
              type="text"
              placeholder="Filter lexemes..."
              value={lexemeSearch}
              onChange={(e) => setLexemeSearch(e.target.value)}
              style={{ padding: '6px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', fontSize: 12 }}
            />
            <div style={{ display: 'flex', flexDirection: 'column', gap: 6, maxHeight: 520, overflowY: 'auto' }}>
              {lexemes.map((item) => (
                <button
                  key={item.id}
                  onClick={() => setSelectedLexemeId(item.id)}
                  style={{
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'center',
                    padding: '10px 12px',
                    borderRadius: 8,
                    border: '1px solid var(--line)',
                    background: selectedLexemeId === item.id ? 'var(--mint)' : 'var(--bg)',
                    cursor: 'pointer',
                    textAlign: 'left'
                  }}
                >
                  <div>
                    <div className="devanagari" style={{ fontSize: 15, fontWeight: 700, color: 'var(--forest)' }}>{item.gbm}</div>
                    <div style={{ fontSize: 11, color: 'var(--muted)' }}>{item.hi}</div>
                  </div>
                  <Badge tone={item.status === 'curated' ? 'green' : 'amber'}>
                    {item.status}
                  </Badge>
                </button>
              ))}
            </div>
          </div>

          {/* Right Column: Lexeme Detail & Decision */}
          <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 24, display: 'flex', flexDirection: 'column', gap: 18 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
              <div>
                <span style={{ fontSize: 11, fontFamily: 'monospace', color: 'var(--muted)' }}>{currentLexeme.id} · {currentLexeme.dialect}</span>
                <h2 className="devanagari" style={{ fontSize: 28, margin: '4px 0', color: 'var(--ink)' }}>{currentLexeme.gbm}</h2>
                <p style={{ margin: 0, fontSize: 14, color: 'var(--muted)' }}>{currentLexeme.gloss}</p>
              </div>
              <Badge tone="amber">Needs bilingual field review</Badge>
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: 14 }}>
              <div style={{ background: 'var(--bg)', padding: 12, borderRadius: 8, border: '1px solid var(--line)' }}>
                <span style={{ fontSize: 11, color: 'var(--muted)', display: 'block' }}>Hindi Meaning</span>
                <strong className="devanagari" style={{ fontSize: 14, color: 'var(--ink)' }}>{currentLexeme.hi}</strong>
              </div>
              <div style={{ background: 'var(--bg)', padding: 12, borderRadius: 8, border: '1px solid var(--line)' }}>
                <span style={{ fontSize: 11, color: 'var(--muted)', display: 'block' }}>Part of Speech</span>
                <strong style={{ fontSize: 14, color: 'var(--ink)' }}>{currentLexeme.pos}</strong>
              </div>
              <div style={{ background: 'var(--bg)', padding: 12, borderRadius: 8, border: '1px solid var(--line)' }}>
                <span style={{ fontSize: 11, color: 'var(--muted)', display: 'block' }}>Dialect Distribution</span>
                <strong style={{ fontSize: 14, color: 'var(--ink)' }}>{currentLexeme.dialect}</strong>
              </div>
              <div style={{ background: 'var(--bg)', padding: 12, borderRadius: 8, border: '1px solid var(--line)' }}>
                <span style={{ fontSize: 11, color: 'var(--muted)', display: 'block' }}>Collection Source</span>
                <strong style={{ fontSize: 14, color: 'var(--ink)' }}>Chatak 1959 & Grierson LSI</strong>
              </div>
            </div>

            {/* Example Usage */}
            {currentLexeme.examples && currentLexeme.examples.length > 0 && (
              <div style={{ background: 'var(--surface-alt)', border: '1px solid var(--line)', borderRadius: 8, padding: 16 }}>
                <div style={{ fontSize: 11, fontWeight: 700, color: 'var(--forest)', letterSpacing: 1, textTransform: 'uppercase', marginBottom: 6 }}>
                  EXAMPLE USAGE IN CORPUS
                </div>
                <p className="devanagari" style={{ fontSize: 18, fontWeight: 600, color: 'var(--ink)', margin: '0 0 4px 0' }}>
                  {currentLexeme.examples[0].gbm}
                </p>
                <p style={{ margin: 0, fontSize: 13, color: 'var(--muted)' }}>
                  {currentLexeme.examples[0].hi}
                </p>
              </div>
            )}

            {/* Record Lexeme Decision */}
            <div style={{ borderTop: '1px solid var(--line)', paddingTop: 16 }}>
              <h3 style={{ fontSize: 14, fontWeight: 700, color: 'var(--ink)', margin: '0 0 12px 0' }}>
                Record Lexeme Decision
              </h3>
              <div style={{ display: 'flex', gap: 12 }}>
                <Button
                  variant="primary"
                  onClick={() => showToast(`Lexeme ${currentLexeme.gbm} approved and promoted to Gold lexicon`)}
                  style={{ fontSize: 13 }}
                >
                  ✓ Approve Lexeme
                </Button>
                <Button
                  variant="secondary"
                  onClick={() => showToast(`Edit mode opened for ${currentLexeme.gbm}`)}
                  style={{ fontSize: 13 }}
                >
                  ✎ Edit Gloss
                </Button>
                <Button
                  variant="danger"
                  onClick={() => showToast(`Lexeme ${currentLexeme.gbm} rejected from candidates`)}
                  style={{ fontSize: 13 }}
                >
                  ✕ Reject
                </Button>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* DRAWER: Record Lineage & Provenance Inspector (EmAeI) */}
      {selectedRecord && (
        <div
          role="dialog"
          aria-modal="true"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.4)',
            display: 'flex',
            justifyContent: 'flex-end',
            zIndex: 1000
          }}
          onClick={() => setSelectedRecord(null)}
        >
          <div
            style={{
              width: '100%',
              maxWidth: 580,
              height: '100%',
              background: 'var(--panel)',
              boxShadow: '-10px 0 30px rgba(0,0,0,0.15)',
              padding: 28,
              boxSizing: 'border-box',
              display: 'flex',
              flexDirection: 'column',
              gap: 16,
              overflowY: 'auto'
            }}
            onClick={(e) => e.stopPropagation()}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid var(--line)', paddingBottom: 12 }}>
              <div>
                <span style={{ fontSize: 11, fontFamily: 'monospace', color: 'var(--teal)' }}>RECORD PROVENANCE</span>
                <h3 style={{ margin: '2px 0 0 0', fontSize: 18, fontWeight: 700, color: 'var(--ink)' }}>
                  {selectedRecord.id}
                </h3>
              </div>
              <Button variant="secondary" onClick={() => setSelectedRecord(null)} style={{ fontSize: 12 }}>
                ✕ Close Drawer
              </Button>
            </div>

            <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 14 }}>
                <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase' }}>HINDI SOURCE</span>
                <div className="devanagari" style={{ fontSize: 18, color: 'var(--ink)', marginTop: 4 }}>
                  {selectedRecord.hindi}
                </div>
              </div>

              <div style={{ background: 'var(--mint)', border: '1px solid var(--line)', borderRadius: 8, padding: 14 }}>
                <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--forest)', textTransform: 'uppercase' }}>GARHWALI TRANSLATION</span>
                <div className="devanagari" style={{ fontSize: 18, fontWeight: 600, color: 'var(--ink)', marginTop: 4 }}>
                  {selectedRecord.garhwali}
                </div>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: 10, fontSize: 12 }}>
                <div><span style={{ color: 'var(--muted)' }}>Split:</span> <b>{selectedRecord.split}</b></div>
                <div><span style={{ color: 'var(--muted)' }}>Version:</span> <b>{selectedRecord.version}</b></div>
                <div><span style={{ color: 'var(--muted)' }}>Confidence:</span> <b>{selectedRecord.score}%</b></div>
                <div><span style={{ color: 'var(--muted)' }}>Dialect:</span> <b>{selectedRecord.dialect}</b></div>
                <div><span style={{ color: 'var(--muted)' }}>Domain:</span> <b>{selectedRecord.domain}</b></div>
                <div><span style={{ color: 'var(--muted)' }}>Status:</span> <b>{selectedRecord.status}</b></div>
              </div>

              <div style={{ background: 'var(--surface-alt)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                <span style={{ fontSize: 11, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase', display: 'block', marginBottom: 6 }}>
                  Review History & Blind Audits
                </span>
                <ul style={{ margin: 0, paddingLeft: 18, fontSize: 12, lineHeight: 1.6, color: 'var(--ink)' }}>
                  <li>First Pass: Approved by Anita (Linguist, Pauri)</li>
                  <li>Blind Second Review: Verified independent agreement (Kafal Adjudication Gate)</li>
                  <li>Machine Checks: 0 grammar leakage violations detected</li>
                </ul>
              </div>
            </div>

            <div style={{ display: 'flex', gap: 10, marginTop: 'auto', paddingTop: 16, borderTop: '1px solid var(--line)' }}>
              <Button
                variant="primary"
                onClick={() => {
                  showToast(`Record ${selectedRecord.id} verified`);
                  setSelectedRecord(null);
                }}
                style={{ flex: 1 }}
              >
                ✓ Confirm Gold Status
              </Button>
              <Button
                variant="danger"
                onClick={() => {
                  setShowFlagModal(selectedRecord);
                  setSelectedRecord(null);
                }}
              >
                Flag Conflict
              </Button>
            </div>
          </div>
        </div>
      )}

      {/* MODAL: Add Record Manually (H5OPj) */}
      {showAddModal && (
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
            padding: 20
          }}
          onClick={() => setShowAddModal(false)}
        >
          <div
            style={{
              background: 'var(--panel)',
              border: '1px solid var(--line)',
              borderRadius: 14,
              width: '100%',
              maxWidth: 540,
              padding: 24,
              display: 'flex',
              flexDirection: 'column',
              gap: 16
            }}
            onClick={(e) => e.stopPropagation()}
          >
            <h2 style={{ fontSize: 18, fontWeight: 700, margin: 0, color: 'var(--ink)' }}>
              Add Corpus Record (POST /api/corpus/records)
            </h2>

            <label style={{ display: 'grid', gap: 4 }}>
              <span style={{ fontSize: 12, fontWeight: 600 }}>Hindi Source Sentence:</span>
              <input
                type="text"
                value={newHindi}
                onChange={(e) => setNewHindi(e.target.value)}
                placeholder="हिंदी वाक्य..."
                style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 13 }}
              />
            </label>

            <label style={{ display: 'grid', gap: 4 }}>
              <span style={{ fontSize: 12, fontWeight: 600 }}>Garhwali Translation *:</span>
              <textarea
                className="devanagari"
                value={newGarhwali}
                onChange={(e) => setNewGarhwali(e.target.value)}
                placeholder="गढ़वळि अनुवाद..."
                rows={3}
                style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 14 }}
              />
            </label>

            <label style={{ display: 'grid', gap: 4 }}>
              <span style={{ fontSize: 12, fontWeight: 600 }}>Dialect:</span>
              <select
                value={newDialect}
                onChange={(e) => setNewDialect(e.target.value)}
                style={{ padding: '8px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', fontSize: 12 }}
              >
                <option value="Srinagariya">Srinagariya (Central)</option>
                <option value="Tehri">Tehri</option>
                <option value="Pauri">Pauri / Salani</option>
                <option value="Chamoli">Chamoli / Badhani</option>
              </select>
            </label>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 8 }}>
              <Button variant="secondary" onClick={() => setShowAddModal(false)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={handleCreateRecord} disabled={!newGarhwali.trim()}>
                Save Record →
              </Button>
            </div>
          </div>
        </div>
      )}

      {/* MODAL: Flag Conflict (JWCSK) */}
      {showFlagModal && (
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
            padding: 20
          }}
          onClick={() => setShowFlagModal(null)}
        >
          <div
            style={{
              background: 'var(--panel)',
              border: '1px solid var(--line)',
              borderRadius: 14,
              width: '100%',
              maxWidth: 480,
              padding: 24,
              display: 'flex',
              flexDirection: 'column',
              gap: 16
            }}
            onClick={(e) => e.stopPropagation()}
          >
            <h2 style={{ fontSize: 18, fontWeight: 700, margin: 0, color: 'var(--red)' }}>
              Flag Record Conflict ({showFlagModal.id})
            </h2>
            <p style={{ margin: 0, fontSize: 13, color: 'var(--muted)' }}>
              Routing this pair to the Adjudication Desk. What is the issue?
            </p>
            <textarea
              placeholder="Describe dialect disagreement, unnatural phrasing or token leakage..."
              rows={3}
              style={{ padding: 10, borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', fontSize: 13 }}
            />
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10 }}>
              <Button variant="secondary" onClick={() => setShowFlagModal(null)}>Cancel</Button>
              <Button
                variant="danger"
                onClick={() => {
                  showToast(`Record ${showFlagModal.id} routed to Adjudication Desk`);
                  setShowFlagModal(null);
                }}
              >
                Send to Adjudication Desk →
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
