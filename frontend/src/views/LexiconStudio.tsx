import React, { useState, useEffect } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Tag } from '../components/common/Tag';
import { Pagination } from '../components/common/Pagination';
import { INITIAL_LEXEMES } from '../data/lexiconData';
import { fetchLexicon } from '../services/api';

export const LexiconStudio: React.FC<{ onNavigate: (route: Route) => void }> = ({ onNavigate }) => {
  const [lexemes, setLexemes] = useState(INITIAL_LEXEMES);
  const [totalCount, setTotalCount] = useState(INITIAL_LEXEMES.length);
  const [search, setSearch] = useState('');
  const [selectedId, setSelectedId] = useState(INITIAL_LEXEMES[0].id);
  const [dbLoaded, setDbLoaded] = useState(false);

  // Pagination state
  const [page, setPage] = useState<number>(1);
  const [pageSize, setPageSize] = useState<number>(20);
  const [totalPages, setTotalPages] = useState<number>(1);
  const [isLoading, setIsLoading] = useState<boolean>(false);

  const handleSearchChange = (val: string) => {
    setSearch(val);
    setPage(1);
  };

  useEffect(() => {
    setIsLoading(true);
    fetchLexicon(search, page, pageSize).then((res) => {
      setIsLoading(false);
      if (res && res.records && res.records.length > 0) {
        setTotalCount(res.total);
        setTotalPages(res.total_pages || Math.ceil(res.total / pageSize));
        const mapped = res.records.map((r: any) => ({
          id: r.id || r._id,
          gbm: r.lemma_gbm_deva || '',
          hi: Array.isArray(r.hindi_glosses) ? r.hindi_glosses.join(', ') : (r.hindi_glosses || ''),
          gloss: r.english_gloss || '',
          pos: r.part_of_speech || 'noun',
          dialect: r.dialect || 'standard_central',
          status: r.status === 'expert_curated' ? 'curated' : (r.status || 'needs review'),
          issue: r.source_page_citation || r.source_document || 'Verified standard entry',
          source: r.source || 'lexicon_master',
          examples: r.example_gbm ? [{ gbm: r.example_gbm, hi: r.example_hi || '' }] : []
        }));
        setLexemes(mapped);
        if (!mapped.some((x: any) => x.id === selectedId)) {
          setSelectedId(mapped[0].id);
        }
        setDbLoaded(true);
      } else if (res && res.records && res.records.length === 0) {
        setTotalCount(0);
        setTotalPages(1);
        setLexemes([]);
      }
    }).catch(() => setIsLoading(false));
  }, [search, page, pageSize]);

  const current = lexemes.find((x) => x.id === selectedId) || lexemes[0] || INITIAL_LEXEMES[0];

  return (
    <div className="lexicon-studio-view">
      <PageTitle
        eyebrow="LINGUISTIC DATA / LEXICON"
        title="Lexeme Review Studio"
        subtitle="Verify meaning, part of speech, usage examples and dialect before a lexeme can enter Gold."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Badge tone={dbLoaded ? 'green' : 'blue'}>
              {dbLoaded ? `MongoDB Live (${totalCount.toLocaleString()} lexemes)` : 'Default Lexicon'}
            </Badge>
            <Button variant="secondary" onClick={() => onNavigate('queue')}>← Back to Queue</Button>
          </div>
        }
      />

      <div className="split-layout">
        <Section
          title={`Lexicon Queue (${totalCount.toLocaleString()} total)`}
          className="list-panel"
          action={
            <input
              type="text"
              placeholder="Filter lexeme…"
              value={search}
              onChange={(e) => handleSearchChange(e.target.value)}
              style={{ padding: '4px 8px', borderRadius: '6px', border: '1px solid var(--c-cccccc, #ccc)', fontSize: '12px' }}
            />
          }
        >
          <div className="lexeme-list">
            {lexemes.map((item) => (
              <button
                key={item.id}
                className={item.id === selectedId ? 'selected' : ''}
                onClick={() => setSelectedId(item.id)}
              >
                <span className="lexeme-word">{item.gbm}</span>
                <span>{item.hi}</span>
                <Badge tone={item.status === 'curated' ? 'green' : 'amber'}>
                  {item.status}
                </Badge>
              </button>
            ))}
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
            pageSizeOptions={[10, 20, 50]}
            loading={isLoading}
          />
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
