import React, { useState, useMemo, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Drawer } from '../components/common/Drawer';
import { Pagination } from '../components/common/Pagination';
import { SAMPLE_CORPUS } from '../data/sampleCorpus';
import { UniversalCorpusItem, RecordType, DatasetSplit } from '../types';
import { fetchCorpusRecords } from '../services/api';

export const DataExplorer: React.FC = () => {
  const [corpusData, setCorpusData] = useState<UniversalCorpusItem[]>(SAMPLE_CORPUS);
  const [releaseFilter, setReleaseFilter] = useState<string>('v4_1');
  const [totalDatabaseCount, setTotalDatabaseCount] = useState<number>(31548);
  const [searchTerm, setSearchTerm] = useState('');
  const [typeFilter, setTypeFilter] = useState<string>('all');
  const [splitFilter, setSplitFilter] = useState<string>('all');
  const [dialectFilter, setDialectFilter] = useState<string>('all');
  const [statusFilter, setStatusFilter] = useState<string>('all');
  const [selectedRecord, setSelectedRecord] = useState<UniversalCorpusItem | null>(null);

  // Pagination state
  const [page, setPage] = useState<number>(1);
  const [pageSize, setPageSize] = useState<number>(25);
  const [totalPages, setTotalPages] = useState<number>(1);
  const [isLoading, setIsLoading] = useState<boolean>(false);

  // Reset page to 1 when filters or search change
  const handleFilterChange = (setter: React.Dispatch<React.SetStateAction<any>>, val: string) => {
    setter(val);
    setPage(1);
  };

  useEffect(() => {
    setIsLoading(true);
    fetchCorpusRecords({
      release: releaseFilter,
      split: splitFilter,
      dialect: dialectFilter,
      status: statusFilter,
      search: searchTerm,
      page: page,
      pageSize: pageSize,
    }).then((res) => {
      setIsLoading(false);
      if (res && res.records && res.records.length > 0) {
        setTotalDatabaseCount(res.total);
        setTotalPages(res.total_pages || Math.ceil(res.total / pageSize));
        const mapped: UniversalCorpusItem[] = res.records.map((r: any) => ({
          id: r.pair_id || r._id,
          type: 'sentence_pair' as RecordType,
          split: (r.split || 'train') as DatasetSplit,
          sourceText: r.source || r.source_text_raw || '',
          targetText: r.target || r.target_text_raw || '',
          glossEnglish: r.gloss_en || r.domain || '',
          status: (r.quality_status === 'reviewed' ? 'reviewed' : r.quality_status === 'gold' ? 'gold' : 'candidate') as any,
          dialect: r.dialect || 'srinagariya',
          sourceId: r.source_id || r.source_document_id || 'corpus',
          provenance: r._dataset?.quality_tier || 'silver',
          tags: r.tags || [r.domain || 'general'],
          createdAt: r._dataset?.imported_at || new Date().toISOString(),
          rawJson: r
        }));
        setCorpusData(mapped);
      } else if (res && res.records && res.records.length === 0) {
        setTotalDatabaseCount(0);
        setTotalPages(1);
        setCorpusData([]);
      }
    }).catch(() => setIsLoading(false));
  }, [releaseFilter, splitFilter, dialectFilter, statusFilter, searchTerm, page, pageSize]);

  const filteredData = useMemo(() => {
    return corpusData.filter((item) => {
      // Type match
      if (typeFilter !== 'all' && item.type !== typeFilter) return false;
      // Split match
      if (splitFilter !== 'all' && item.split !== splitFilter) return false;
      // Dialect match
      if (dialectFilter !== 'all' && item.dialect !== dialectFilter) return false;
      // Status match
      if (statusFilter !== 'all' && item.status !== statusFilter) return false;

      // Text search match
      if (searchTerm.trim()) {
        const query = searchTerm.toLowerCase();
        const matchesId = item.id.toLowerCase().includes(query);
        const matchesSource = item.sourceText.toLowerCase().includes(query);
        const matchesTarget = item.targetText.toLowerCase().includes(query);
        const matchesGloss = item.glossEnglish?.toLowerCase().includes(query);
        const matchesTags = item.tags.some((t) => t.toLowerCase().includes(query));
        return matchesId || matchesSource || matchesTarget || matchesGloss || matchesTags;
      }

      return true;
    });
  }, [corpusData, searchTerm, typeFilter, splitFilter, dialectFilter, statusFilter]);

  const handleExportCSV = () => {
    const headers = ['ID', 'Type', 'Split', 'Source_Text', 'Target_Text', 'Gloss_English', 'Status', 'Dialect', 'Tags'];
    const rows = filteredData.map((d) => [
      d.id,
      d.type,
      d.split,
      `"${d.sourceText.replace(/"/g, '""')}"`,
      `"${d.targetText.replace(/"/g, '""')}"`,
      `"${(d.glossEnglish || '').replace(/"/g, '""')}"`,
      d.status,
      d.dialect,
      `"${d.tags.join(';')}"`
    ]);

    const csvContent = 'data:text/csv;charset=utf-8,\uFEFF' + [headers.join(','), ...rows.map((e) => e.join(','))].join('\n');
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', `garhwali_corpus_export_${new Date().toISOString().slice(0, 10)}.csv`);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  };

  return (
    <div className="data-explorer-view">
      <PageTitle
        eyebrow="QUALITY CONTROL & DATA EXPLORATION"
        title="Universal Corpus Explorer"
        subtitle="Search, inspect, and verify all linguistic assets across sentence pairs, lexicons, morphology paradigms, and grammar rules."
        action={
          <Button variant="secondary" onClick={handleExportCSV}>
            Download Filtered CSV ({filteredData.length}) ↓
          </Button>
        }
      />

      {/* Filter and Search Bar */}
      <div className="explorer-filters-bar">
        <label className="search-input-wrap">
          <span className="search-icon">⌕</span>
          <input
            type="text"
            placeholder="Search Devanagari text, English gloss, record ID, or error tag…"
            value={searchTerm}
            onChange={(e) => handleFilterChange(setSearchTerm, e.target.value)}
          />
          {searchTerm && (
            <button className="clear-search-btn" onClick={() => handleFilterChange(setSearchTerm, '')}>×</button>
          )}
        </label>

        <div className="filter-dropdowns-group">
          <select
            value={releaseFilter}
            onChange={(e) => handleFilterChange(setReleaseFilter, e.target.value)}
            className="filter-select"
            style={{ fontWeight: 600, color: 'var(--brand-forest, var(--c-17443d, #17443D))' }}
          >
            <option value="v4_1">Release v4.1 (Gold Production)</option>
            <option value="v4">Release v4 (Production Candidate)</option>
            <option value="v3">Release v3 (Grammar Candidate)</option>
            <option value="v2">Release v2 (Defensible Silver)</option>
            <option value="v1">Release v1 (Baseline Synthetic)</option>
          </select>

          <select
            value={typeFilter}
            onChange={(e) => handleFilterChange(setTypeFilter, e.target.value)}
            className="filter-select"
          >
            <option value="all">All Asset Types</option>
            <option value="sentence_pair">Sentence Pairs</option>
            <option value="lexeme">Lexeme Items</option>
            <option value="morphology">Morphology Paradigms</option>
            <option value="grammar_rule">Grammar Rules</option>
          </select>

          <select
            value={splitFilter}
            onChange={(e) => handleFilterChange(setSplitFilter, e.target.value)}
            className="filter-select"
          >
            <option value="all">All Dataset Splits</option>
            <option value="gold_human">Gold (Human Verified)</option>
            <option value="staging_ai">Staging (AI Generated)</option>
            <option value="indicgenbench">IndicGenBench (Eval Only)</option>
          </select>

          <select
            value={statusFilter}
            onChange={(e) => handleFilterChange(setStatusFilter, e.target.value)}
            className="filter-select"
          >
            <option value="all">All Quality Tiers</option>
            <option value="gold">Gold-Ready</option>
            <option value="reviewed">Human Reviewed</option>
            <option value="candidate">Candidate / Staging</option>
            <option value="curated">Expert Curated</option>
          </select>

          <select
            value={dialectFilter}
            onChange={(e) => handleFilterChange(setDialectFilter, e.target.value)}
            className="filter-select"
          >
            <option value="all">All Dialects</option>
            <option value="standard_central">Standard Central</option>
            <option value="srinagariya">Srinagariya</option>
            <option value="tehriyali">Tehriyali</option>
          </select>
        </div>
      </div>

      {/* Main Results Table */}
      <Section
        title={`Corpus Records · ${filteredData.length} matches`}
        action={<span className="muted-count">Showing {filteredData.length} records</span>}
      >
        <div className="corpus-table-container">
          <div className="corpus-table-head">
            <span>RECORD ID</span>
            <span>TYPE / SPLIT</span>
            <span>HINDI / SOURCE</span>
            <span>GARHWALI / TARGET</span>
            <span>STATUS</span>
            <span>TAGS & PROVENANCE</span>
          </div>

          <div className="corpus-table-body">
            {filteredData.length === 0 ? (
              <div className="empty-results-box">
                <p>No records match your search and filter criteria.</p>
              </div>
            ) : (
              filteredData.map((row) => (
                <div
                  key={row.id}
                  className="corpus-table-row"
                  onClick={() => setSelectedRecord(row)}
                  title="Click to inspect full record JSON and provenance"
                >
                  <div className="row-id-cell">
                    <strong>{row.id}</strong>
                    <small>{row.dialect}</small>
                  </div>

                  <div className="row-type-cell">
                    <Badge
                      tone={
                        row.type === 'sentence_pair'
                          ? 'blue'
                          : row.type === 'lexeme'
                          ? 'violet'
                          : 'teal'
                      }
                    >
                      {row.type}
                    </Badge>
                    <small className="split-label">{row.split}</small>
                  </div>

                  <div className="row-source-cell">
                    <p className="devanagari truncate">{row.sourceText}</p>
                    {row.glossEnglish && <small className="gloss-text">{row.glossEnglish}</small>}
                  </div>

                  <div className="row-target-cell">
                    <p className="devanagari truncate">{row.targetText}</p>
                  </div>

                  <div className="row-status-cell">
                    <Badge
                      tone={
                        row.status === 'gold'
                          ? 'green'
                          : row.status === 'reviewed'
                          ? 'blue'
                          : row.status === 'candidate'
                          ? 'amber'
                          : 'neutral'
                      }
                    >
                      {row.status}
                    </Badge>
                  </div>

                  <div className="row-tags-cell">
                    <div className="tags-stack">
                      {row.tags.slice(0, 2).map((t) => (
                        <Tag key={t} name={t} color="gray" />
                      ))}
                      {row.tags.length > 2 && <small>+{row.tags.length - 2}</small>}
                    </div>
                  </div>
                </div>
              ))
            )}
          </div>
        </div>

        <Pagination
          currentPage={page}
          totalPages={totalPages}
          totalItems={totalDatabaseCount}
          pageSize={pageSize}
          onPageChange={(p) => setPage(p)}
          onPageSizeChange={(sz) => {
            setPageSize(sz);
            setPage(1);
          }}
          loading={isLoading}
        />
      </Section>

      {/* Record Inspector Drawer */}
      <Drawer
        isOpen={!!selectedRecord}
        onClose={() => setSelectedRecord(null)}
        title={`Record Inspector · ${selectedRecord?.id || ''}`}
      >
        {selectedRecord && (
          <div className="drawer-record-details">
            <div className="drawer-section">
              <span className="drawer-eyebrow">Bilingual Content</span>
              <div className="bilingual-inspect-box">
                <div className="inspect-lang">
                  <span className="inspect-label">HINDI / SOURCE:</span>
                  <p className="devanagari">{selectedRecord.sourceText}</p>
                </div>
                <div className="inspect-lang">
                  <span className="inspect-label">GARHWALI / TARGET:</span>
                  <p className="devanagari garhwali-bold">{selectedRecord.targetText}</p>
                </div>
                {selectedRecord.glossEnglish && (
                  <div className="inspect-lang">
                    <span className="inspect-label">ENGLISH GLOSS:</span>
                    <p>{selectedRecord.glossEnglish}</p>
                  </div>
                )}
              </div>
            </div>

            <div className="drawer-section">
              <span className="drawer-eyebrow">Metadata & Provenance</span>
              <dl className="inspect-meta-grid">
                <div>
                  <dt>Asset Type</dt>
                  <dd>{selectedRecord.type}</dd>
                </div>
                <div>
                  <dt>Dataset Split</dt>
                  <dd>{selectedRecord.split}</dd>
                </div>
                <div>
                  <dt>Quality Gate</dt>
                  <dd><Badge tone="green">{selectedRecord.status}</Badge></dd>
                </div>
                <div>
                  <dt>Dialect</dt>
                  <dd>{selectedRecord.dialect}</dd>
                </div>
                <div>
                  <dt>Source Collection</dt>
                  <dd>{selectedRecord.sourceId}</dd>
                </div>
                <div>
                  <dt>Created Timestamp</dt>
                  <dd>{selectedRecord.createdAt}</dd>
                </div>
              </dl>
            </div>

            <div className="drawer-section">
              <span className="drawer-eyebrow">Error Tags & Quality Flags</span>
              <div className="drawer-tags-list">
                {selectedRecord.tags.map((t) => (
                  <Tag key={t} name={t} color="blue" />
                ))}
              </div>
            </div>

            <div className="drawer-section">
              <span className="drawer-eyebrow">Raw JSON Representation</span>
              <pre className="json-inspector">
                {JSON.stringify(selectedRecord.rawJson || selectedRecord, null, 2)}
              </pre>
            </div>
          </div>
        )}
      </Drawer>
    </div>
  );
};
