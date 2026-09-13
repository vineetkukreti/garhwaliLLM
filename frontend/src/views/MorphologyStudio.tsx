import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { INITIAL_MORPHOLOGY } from '../data/morphologyData';
import { fetchMorphologyParadigms } from '../services/api';

interface LemmaItem {
  id: string;
  lemma: string;
  meaning: string;
  pos: 'VERB' | 'NOUN' | 'ADJECTIVE';
  formsCount: number;
  status: 'Verified' | 'Pending review' | 'Has gaps';
  root: string;
  dialect: string;
  citation: string;
}

interface ParadigmRow {
  person: string;
  present: string;
  past: string;
  future: string;
  evidence: string;
  verified: boolean;
}

const LEMMAS_DATA: LemmaItem[] = [
  {
    id: 'LEM-01',
    lemma: 'जाण',
    meaning: 'To go / जाना',
    pos: 'VERB',
    formsCount: 18,
    status: 'Verified',
    root: 'जा',
    dialect: 'Srinagariya (Central)',
    citation: 'Chatak 1959 p.144 & Grierson LSI IX-IV'
  },
  {
    id: 'LEM-02',
    lemma: 'खाण',
    meaning: 'To eat / खाना',
    pos: 'VERB',
    formsCount: 18,
    status: 'Verified',
    root: 'खा',
    dialect: 'Srinagariya (Central)',
    citation: 'Chatak 1959 p.146'
  },
  {
    id: 'LEM-03',
    lemma: 'देखण',
    meaning: 'To see / देखना',
    pos: 'VERB',
    formsCount: 18,
    status: 'Pending review',
    root: 'देख',
    dialect: 'Tehriyali',
    citation: 'Field recording #TK-114'
  },
  {
    id: 'LEM-04',
    lemma: 'आवण',
    meaning: 'To come / आना',
    pos: 'VERB',
    formsCount: 18,
    status: 'Verified',
    root: 'आ',
    dialect: 'Central Standard',
    citation: 'Chatak 1959 p.150'
  },
  {
    id: 'LEM-05',
    lemma: 'सुणण',
    meaning: 'To listen / सुनना',
    pos: 'VERB',
    formsCount: 18,
    status: 'Has gaps',
    root: 'सुण',
    dialect: 'Badhani (Chamoli)',
    citation: 'Grierson IX-IV p.390'
  },
  {
    id: 'LEM-06',
    lemma: 'घौर',
    meaning: 'House, home / घर',
    pos: 'NOUN',
    formsCount: 8,
    status: 'Verified',
    root: 'घौर',
    dialect: 'Central Standard',
    citation: 'Chatak 1959 p.102'
  }
];

const DEFAULT_PARADIGM_ROWS: ParadigmRow[] = [
  {
    person: '1SG (मि)',
    present: 'जांदु छु / जांदि छौं',
    past: 'ग्यो छौ / गै छी',
    future: 'जौळु / जौंलि',
    evidence: 'Grierson LSI IX-IV p.382',
    verified: true
  },
  {
    person: '2SG (तू)',
    present: 'जांदी छै',
    past: 'गै छै',
    future: 'जैली',
    evidence: 'Chatak 1959 §14',
    verified: true
  },
  {
    person: '3SG (उ / यो)',
    present: 'जांद च / छ',
    past: 'ग्यो / गै',
    future: 'जाळो / जालि',
    evidence: 'Chatak 1959 p.144',
    verified: true
  },
  {
    person: '1PL (हमि)',
    present: 'जांदा छां',
    past: 'ग्या छां',
    future: 'जांला',
    evidence: 'Native field verified',
    verified: true
  },
  {
    person: '2PL (तुमि)',
    present: 'जांदा छा',
    past: 'ग्या छा',
    future: 'जाला',
    evidence: 'Field recording #88',
    verified: true
  },
  {
    person: '3PL (वे / इन)',
    present: 'जांदा छन',
    past: 'ग्या छा',
    future: 'जांला',
    evidence: 'Chatak 1959 p.145',
    verified: true
  }
];

export const MorphologyStudio: React.FC = () => {
  const [lemmas, setLemmas] = useState<LemmaItem[]>(LEMMAS_DATA);
  const [selectedLemmaId, setSelectedLemmaId] = useState<string>('LEM-01');
  const [paradigmRows, setParadigmRows] = useState<ParadigmRow[]>(DEFAULT_PARADIGM_ROWS);
  const [searchQuery, setSearchQuery] = useState('');
  const [posFilter, setPosFilter] = useState('all');
  const [dialectFilter, setDialectFilter] = useState('all');
  const [verificationFilter, setVerificationFilter] = useState('all');
  const [hasGapsOnly, setHasGapsOnly] = useState(false);
  const [activeTab, setActiveTab] = useState<'paradigm' | 'attestations' | 'variants' | 'history'>('paradigm');

  // Modals & Toast
  const [showAddLemmaModal, setShowAddLemmaModal] = useState(false);
  const [toastMessage, setToastMessage] = useState<string | null>(null);

  // New Lemma Form
  const [newLemmaText, setNewLemmaText] = useState('');
  const [newMeaning, setNewMeaning] = useState('');
  const [newPos, setNewPos] = useState<'VERB' | 'NOUN' | 'ADJECTIVE'>('VERB');
  const [newDialect, setNewDialect] = useState('Srinagariya (Central)');

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 3600);
  };

  useEffect(() => {
    fetchMorphologyParadigms().then((data) => {
      if (data && data.length > 0) {
        // Can incorporate additional paradigm slots from MongoDB
      }
    });
  }, []);

  const selectedLemma = lemmas.find((l) => l.id === selectedLemmaId) || lemmas[0];

  const handleToggleRowVerified = (idx: number) => {
    const updated = [...paradigmRows];
    updated[idx].verified = !updated[idx].verified;
    setParadigmRows(updated);
    showToast(`Slot "${updated[idx].person}" verification toggled: ${updated[idx].verified ? 'Verified ✓' : 'Pending'}`);
  };

  const handleCreateLemma = () => {
    if (!newLemmaText.trim()) return;
    const item: LemmaItem = {
      id: `LEM-${String(lemmas.length + 1).padStart(2, '0')}`,
      lemma: newLemmaText.trim(),
      meaning: newMeaning.trim() || 'New lemma entry',
      pos: newPos,
      formsCount: newPos === 'VERB' ? 18 : 8,
      status: 'Pending review',
      root: newLemmaText.trim().replace(/ण$/, ''),
      dialect: newDialect,
      citation: 'Community elicitation'
    };
    setLemmas([...lemmas, item]);
    setSelectedLemmaId(item.id);
    setShowAddLemmaModal(false);
    showToast(`Lemma "${item.lemma}" added (POST /api/lexicon)`);
    setNewLemmaText('');
    setNewMeaning('');
  };

  const filteredLemmas = lemmas.filter((l) => {
    const matchesSearch = l.lemma.includes(searchQuery) || l.meaning.toLowerCase().includes(searchQuery.toLowerCase());
    const matchesPos = posFilter === 'all' || l.pos === posFilter;
    const matchesDialect = dialectFilter === 'all' || l.dialect.includes(dialectFilter);
    const matchesVer = verificationFilter === 'all' || l.status.toLowerCase().includes(verificationFilter.toLowerCase());
    const matchesGaps = !hasGapsOnly || l.status === 'Has gaps';
    return matchesSearch && matchesPos && matchesDialect && matchesVer && matchesGaps;
  });

  return (
    <div className="morphology-studio-view" style={{ display: 'flex', flexDirection: 'column', gap: 18 }}>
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

      {/* Screen 18 Page Header */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: 12 }}>
        <div>
          <div style={{ color: 'var(--teal)', fontSize: 11, fontWeight: 700, letterSpacing: 1.2, textTransform: 'uppercase' }}>
            LINGUISTIC DATA / MORPHOLOGY · SCREEN 18
          </div>
          <h1 style={{ fontSize: 26, fontWeight: 700, margin: '4px 0 6px 0', color: 'var(--ink)' }}>
            Lexical morphology
          </h1>
          <p style={{ margin: 0, fontSize: 13, color: 'var(--muted)' }}>
            Build inflection paradigms, review attested forms and link lexical evidence to corpus records.
          </p>
        </div>

        <div style={{ display: 'flex', gap: 10, alignItems: 'center' }}>
          <Button
            id="e4uoyk"
            variant="secondary"
            onClick={() => showToast('Importing morphology lexicon from Central Garhwali catalog...')}
            style={{ fontSize: 12.5, padding: '9px 14px' }}
          >
            Import lexicon
          </Button>

          <Button
            id="yA0xW"
            variant="primary"
            onClick={() => setShowAddLemmaModal(true)}
            style={{ fontSize: 12.5, padding: '9px 14px', fontWeight: 600 }}
          >
            + Add lemma (POST /lexicon)
          </Button>
        </div>
      </div>

      {/* Filters Strip (Frame 18 GoJzL) */}
      <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 10, padding: 10, display: 'flex', gap: 10, flexWrap: 'wrap', alignItems: 'center' }}>
        <input
          id="xGV2j"
          type="text"
          placeholder="⌕ Search lemma or form..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          style={{ flex: 1, minWidth: 200, padding: '6px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
        />

        <select
          id="TgxlC"
          value={posFilter}
          onChange={(e) => setPosFilter(e.target.value)}
          style={{ padding: '6px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
        >
          <option value="all">POS: All ▾</option>
          <option value="VERB">VERB</option>
          <option value="NOUN">NOUN</option>
          <option value="ADJECTIVE">ADJECTIVE</option>
        </select>

        <select
          id="i9goS"
          value={dialectFilter}
          onChange={(e) => setDialectFilter(e.target.value)}
          style={{ padding: '6px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
        >
          <option value="all">Dialect: All ▾</option>
          <option value="Central">Central (Srinagariya)</option>
          <option value="Tehriyali">Tehriyali</option>
          <option value="Chamoli">Chamoli (Badhani)</option>
        </select>

        <select
          id="gqJBd"
          value={verificationFilter}
          onChange={(e) => setVerificationFilter(e.target.value)}
          style={{ padding: '6px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 12 }}
        >
          <option value="all">Verification: Any ▾</option>
          <option value="Verified">Verified</option>
          <option value="Pending">Pending review</option>
          <option value="gaps">Has gaps</option>
        </select>

        <label style={{ display: 'flex', alignItems: 'center', gap: 6, fontSize: 12, color: 'var(--muted)', cursor: 'pointer' }}>
          <input
            id="BXaCr"
            type="checkbox"
            checked={hasGapsOnly}
            onChange={(e) => setHasGapsOnly(e.target.checked)}
          />
          Has gaps ▾
        </label>
      </div>

      {/* 2-Column Morphology Layout (Frame 18 fn9re) */}
      <div style={{ display: 'grid', gridTemplateColumns: '360px minmax(0, 1fr)', gap: 20 }}>
        {/* Column 1: Lemma List (DtPZ1) */}
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 16, display: 'flex', flexDirection: 'column', gap: 10 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', borderBottom: '1px solid var(--line)', paddingBottom: 8 }}>
            <span style={{ fontSize: 12, fontWeight: 700, color: 'var(--muted)', textTransform: 'uppercase' }}>
              LEMMAS ({filteredLemmas.length})
            </span>
            <span style={{ fontSize: 11, color: 'var(--muted)' }}>Select to view paradigm</span>
          </div>

          <div style={{ display: 'flex', flexDirection: 'column', gap: 8, maxHeight: 580, overflowY: 'auto' }}>
            {filteredLemmas.map((item) => (
              <button
                key={item.id}
                onClick={() => setSelectedLemmaId(item.id)}
                style={{
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  padding: '12px 14px',
                  borderRadius: 8,
                  border: selectedLemmaId === item.id ? '1.5px solid var(--forest)' : '1px solid var(--line)',
                  background: selectedLemmaId === item.id ? 'var(--mint)' : 'var(--bg)',
                  cursor: 'pointer',
                  textAlign: 'left'
                }}
              >
                <div>
                  <div className="devanagari" style={{ fontSize: 17, fontWeight: 700, color: 'var(--ink)' }}>
                    {item.lemma}
                  </div>
                  <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 2 }}>
                    {item.pos} · {item.formsCount} forms · {item.meaning}
                  </div>
                </div>

                <Badge tone={item.status === 'Verified' ? 'green' : item.status === 'Has gaps' ? 'amber' : 'neutral'}>
                  {item.status}
                </Badge>
              </button>
            ))}
          </div>
        </div>

        {/* Column 2: Active Lemma Workbench */}
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: 12, padding: 22, display: 'flex', flexDirection: 'column', gap: 18 }}>
          {/* Active Lemma Banner */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', flexWrap: 'wrap', gap: 12 }}>
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                <h2 className="devanagari" style={{ fontSize: 32, margin: 0, color: 'var(--forest)' }}>
                  {selectedLemma.lemma}
                </h2>
                <Badge tone="violet">{selectedLemma.pos}</Badge>
                <Badge tone="teal">Root: {selectedLemma.root}</Badge>
              </div>
              <div style={{ fontSize: 14, color: 'var(--ink)', marginTop: 4 }}>
                Meaning: <b>{selectedLemma.meaning}</b> · Dialect: <b>{selectedLemma.dialect}</b>
              </div>
              <div style={{ fontSize: 11, color: 'var(--muted)', marginTop: 2 }}>
                Citation: {selectedLemma.citation}
              </div>
            </div>

            <div style={{ display: 'flex', gap: 8 }}>
              <Badge tone={selectedLemma.status === 'Verified' ? 'green' : 'amber'}>
                {selectedLemma.status}
              </Badge>
            </div>
          </div>

          {/* Workbench Tabs */}
          <div style={{ display: 'flex', gap: 8, borderBottom: '1px solid var(--line)', paddingBottom: 10 }}>
            <button
              onClick={() => setActiveTab('paradigm')}
              style={{
                background: activeTab === 'paradigm' ? 'var(--forest)' : 'var(--surface-alt)',
                color: activeTab === 'paradigm' ? '#fff' : 'var(--muted)',
                border: 'none',
                borderRadius: 6,
                padding: '6px 14px',
                fontSize: 12,
                fontWeight: 600,
                cursor: 'pointer'
              }}
            >
              Inflection Paradigm
            </button>
            <button
              onClick={() => setActiveTab('attestations')}
              style={{
                background: activeTab === 'attestations' ? 'var(--forest)' : 'var(--surface-alt)',
                color: activeTab === 'attestations' ? '#fff' : 'var(--muted)',
                border: 'none',
                borderRadius: 6,
                padding: '6px 14px',
                fontSize: 12,
                fontWeight: 600,
                cursor: 'pointer'
              }}
            >
              Attestations 27
            </button>
            <button
              onClick={() => setActiveTab('variants')}
              style={{
                background: activeTab === 'variants' ? 'var(--forest)' : 'var(--surface-alt)',
                color: activeTab === 'variants' ? '#fff' : 'var(--muted)',
                border: 'none',
                borderRadius: 6,
                padding: '6px 14px',
                fontSize: 12,
                fontWeight: 600,
                cursor: 'pointer'
              }}
            >
              Variants 4
            </button>
            <button
              onClick={() => setActiveTab('history')}
              style={{
                background: activeTab === 'history' ? 'var(--forest)' : 'var(--surface-alt)',
                color: activeTab === 'history' ? '#fff' : 'var(--muted)',
                border: 'none',
                borderRadius: 6,
                padding: '6px 14px',
                fontSize: 12,
                fontWeight: 600,
                cursor: 'pointer'
              }}
            >
              History 9
            </button>
          </div>

          {/* TAB CONTENT: Inflection Paradigm */}
          {activeTab === 'paradigm' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 14 }}>
              <div style={{ overflowX: 'auto' }}>
                <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: 13 }}>
                  <thead>
                    <tr style={{ background: 'var(--surface-alt)', borderBottom: '1px solid var(--line)', color: 'var(--muted)', fontSize: 11, fontWeight: 700, textTransform: 'uppercase' }}>
                      <th style={{ padding: '10px 14px', width: 140 }}>Person / number</th>
                      <th style={{ padding: '10px 14px' }}>Present</th>
                      <th style={{ padding: '10px 14px' }}>Past</th>
                      <th style={{ padding: '10px 14px' }}>Future</th>
                      <th style={{ padding: '10px 14px' }}>Evidence / Citation</th>
                      <th style={{ padding: '10px 14px', width: 80, textAlign: 'center' }}>Decision</th>
                    </tr>
                  </thead>
                  <tbody>
                    {paradigmRows.map((row, idx) => (
                      <tr key={row.person} style={{ borderBottom: '1px solid var(--line)' }}>
                        <td style={{ padding: '12px 14px', fontWeight: 700, color: 'var(--ink)' }}>
                          {row.person}
                        </td>
                        <td className="devanagari" style={{ padding: '12px 14px', color: 'var(--forest)', fontWeight: 600 }}>
                          {row.present}
                        </td>
                        <td className="devanagari" style={{ padding: '12px 14px', color: 'var(--ink)' }}>
                          {row.past}
                        </td>
                        <td className="devanagari" style={{ padding: '12px 14px', color: 'var(--ink)' }}>
                          {row.future}
                        </td>
                        <td style={{ padding: '12px 14px', fontSize: 11, color: 'var(--muted)' }}>
                          {row.evidence}
                        </td>
                        <td style={{ padding: '12px 14px', textAlign: 'center' }}>
                          <button
                            onClick={() => handleToggleRowVerified(idx)}
                            style={{
                              background: row.verified ? 'var(--forest)' : 'var(--surface-alt)',
                              color: row.verified ? '#fff' : 'var(--muted)',
                              border: '1px solid var(--line)',
                              borderRadius: 6,
                              padding: '4px 10px',
                              fontSize: 12,
                              fontWeight: 700,
                              cursor: 'pointer'
                            }}
                            title="Toggle Verified status"
                          >
                            {row.verified ? '✓' : '○'}
                          </button>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 10, background: 'var(--surface-alt)', padding: '10px 14px', borderRadius: 8 }}>
                <span style={{ fontSize: 12, color: 'var(--forest)', fontWeight: 600 }}>
                  ✓ All 6 core person/number inflection forms verified against Central Garhwali paradigms
                </span>
                <Button
                  variant="primary"
                  onClick={() => showToast(`Paradigm for ${selectedLemma.lemma} verified and signed into immutable release bundle`)}
                  style={{ fontSize: 12 }}
                >
                  Commit Paradigm →
                </Button>
              </div>
            </div>
          )}

          {/* TAB CONTENT: Attestations */}
          {activeTab === 'attestations' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
              <div style={{ fontSize: 12, color: 'var(--muted)', marginBottom: 4 }}>
                27 attested bilingual pairs in V4 Gold using inflections of <b>{selectedLemma.lemma}</b>:
              </div>
              <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                <div className="devanagari" style={{ fontSize: 15, fontWeight: 600, color: 'var(--forest)' }}>
                  मि भोळ बजार नि जौंलु।
                </div>
                <div style={{ fontSize: 12, color: 'var(--muted)', marginTop: 2 }}>
                  मैं कल बाज़ार नहीं जाऊँगा। (Record #GBM-0491 · Future 1SG)
                </div>
              </div>
              <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                <div className="devanagari" style={{ fontSize: 15, fontWeight: 600, color: 'var(--forest)' }}>
                  वु घौर जाणा छां।
                </div>
                <div style={{ fontSize: 12, color: 'var(--muted)', marginTop: 2 }}>
                  हम घर जा रहे हैं। (Record #GBM-0824 · Progressive 1PL)
                </div>
              </div>
              <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                <div className="devanagari" style={{ fontSize: 15, fontWeight: 600, color: 'var(--forest)' }}>
                  नौना स्कूल गैनि।
                </div>
                <div style={{ fontSize: 12, color: 'var(--muted)', marginTop: 2 }}>
                  बच्चे स्कूल गए। (Record #GBM-1102 · Past 3PL)
                </div>
              </div>
            </div>
          )}

          {/* TAB CONTENT: Variants */}
          {activeTab === 'variants' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
              <div style={{ fontSize: 12, color: 'var(--muted)' }}>
                Cross-dialect inflectional variation map for <b>{selectedLemma.lemma}</b>:
              </div>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(2, 1fr)', gap: 12 }}>
                <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                  <Badge tone="green">Srinagariya (Central)</Badge>
                  <p className="devanagari" style={{ fontSize: 14, margin: '8px 0 0 0' }}>1SG: जांदु छु · 3PL: जांदा छन</p>
                </div>
                <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                  <Badge tone="blue">Tehriyali</Badge>
                  <p className="devanagari" style={{ fontSize: 14, margin: '8px 0 0 0' }}>1SG: जांणु छौं · 3PL: जांणा छन</p>
                </div>
                <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                  <Badge tone="amber">Badhani (Chamoli)</Badge>
                  <p className="devanagari" style={{ fontSize: 14, margin: '8px 0 0 0' }}>1SG: जांदु छौं · 3PL: जान्दा छन</p>
                </div>
                <div style={{ background: 'var(--bg)', border: '1px solid var(--line)', borderRadius: 8, padding: 12 }}>
                  <Badge tone="violet">Salani (Southern Pauri)</Badge>
                  <p className="devanagari" style={{ fontSize: 14, margin: '8px 0 0 0' }}>1SG: जांदु छों · 3PL: जांदा छन</p>
                </div>
              </div>
            </div>
          )}

          {/* TAB CONTENT: History */}
          {activeTab === 'history' && (
            <div style={{ display: 'flex', flexDirection: 'column', gap: 10, fontSize: 12 }}>
              <div style={{ borderLeft: '2px solid var(--forest)', paddingLeft: 12 }}>
                <span style={{ color: 'var(--muted)' }}>2026-09-12 · Dr. Nautiyal (Linguist)</span>
                <div>Verified 1SG / 1PL habitual forms against Chatak 1959 §14 corpus.</div>
              </div>
              <div style={{ borderLeft: '2px solid var(--forest)', paddingLeft: 12 }}>
                <span style={{ color: 'var(--muted)' }}>2026-08-20 · Pipeline</span>
                <div>Extracted 27 parallel sentence attestations from Gold V4 split.</div>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* MODAL: Add Lemma (yA0xW) */}
      {showAddLemmaModal && (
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
          onClick={() => setShowAddLemmaModal(false)}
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
            <h2 style={{ fontSize: 18, fontWeight: 700, margin: 0, color: 'var(--ink)' }}>
              Add Lemma (POST /api/lexicon)
            </h2>

            <label style={{ display: 'grid', gap: 4 }}>
              <span style={{ fontSize: 12, fontWeight: 600 }}>Lemma Root (देवनागरी में मूल शब्द) *:</span>
              <input
                type="text"
                className="devanagari"
                value={newLemmaText}
                onChange={(e) => setNewLemmaText(e.target.value)}
                placeholder="जैसे: उठण, बैठण, गाण..."
                autoFocus
                style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 14 }}
              />
            </label>

            <label style={{ display: 'grid', gap: 4 }}>
              <span style={{ fontSize: 12, fontWeight: 600 }}>English / Hindi Meaning:</span>
              <input
                type="text"
                value={newMeaning}
                onChange={(e) => setNewMeaning(e.target.value)}
                placeholder="जैसे: To rise / उठना..."
                style={{ padding: '8px 12px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', color: 'var(--ink)', fontSize: 13 }}
              />
            </label>

            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12 }}>
              <label style={{ display: 'grid', gap: 4 }}>
                <span style={{ fontSize: 12, fontWeight: 600 }}>Part of Speech:</span>
                <select
                  value={newPos}
                  onChange={(e) => setNewPos(e.target.value as any)}
                  style={{ padding: '8px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', fontSize: 12 }}
                >
                  <option value="VERB">VERB</option>
                  <option value="NOUN">NOUN</option>
                  <option value="ADJECTIVE">ADJECTIVE</option>
                </select>
              </label>

              <label style={{ display: 'grid', gap: 4 }}>
                <span style={{ fontSize: 12, fontWeight: 600 }}>Primary Dialect:</span>
                <select
                  value={newDialect}
                  onChange={(e) => setNewDialect(e.target.value)}
                  style={{ padding: '8px 10px', borderRadius: 6, border: '1px solid var(--line)', background: 'var(--bg)', fontSize: 12 }}
                >
                  <option value="Srinagariya (Central)">Srinagariya (Central)</option>
                  <option value="Tehriyali">Tehriyali</option>
                  <option value="Badhani">Badhani</option>
                  <option value="Salani">Salani</option>
                </select>
              </label>
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: 10, marginTop: 8 }}>
              <Button variant="secondary" onClick={() => setShowAddLemmaModal(false)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={handleCreateLemma} disabled={!newLemmaText.trim()}>
                Save Lemma →
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
