import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Pagination } from '../components/common/Pagination';
import { INITIAL_MORPHOLOGY } from '../data/morphologyData';
import { fetchMorphologyParadigms } from '../services/api';

export const MorphologyStudio: React.FC = () => {
  const [cells, setCells] = useState(INITIAL_MORPHOLOGY);
  const [dbLoaded, setDbLoaded] = useState(false);

  // Pagination state
  const [page, setPage] = useState<number>(1);
  const [pageSize, setPageSize] = useState<number>(10);

  useEffect(() => {
    fetchMorphologyParadigms().then((data) => {
      if (data && data.length > 0) {
        const rows: any[] = [];
        data.forEach((p: any) => {
          if (p.paradigms && Array.isArray(p.paradigms)) {
            p.paradigms.forEach((entry: any, idx: number) => {
              rows.push({
                id: `${p.id}-${idx}`,
                feature: p.feature?.replace(/_/g, ' ').toUpperCase() || p.id,
                slot: entry.base || entry.person || entry.tense || `Slot ${idx + 1}`,
                hindi: entry.hindi || entry.base || '—',
                expected: entry.masc_sg || entry.gbm || entry.expected || '—',
                candidate: entry.fem_sg || entry.candidate || entry.masc_sg || '—',
                state: p.verification_status === 'verified' ? 'verified' : 'conflict'
              });
            });
          } else {
            rows.push({
              id: p.id,
              feature: p.feature || p.id,
              slot: p.description || 'Inflection slot',
              hindi: p.hindi || '—',
              expected: p.expected || '—',
              candidate: p.candidate || '—',
              state: p.verification_status === 'verified' ? 'verified' : 'conflict'
            });
          }
        });
        if (rows.length > 0) {
          setCells(rows);
          setDbLoaded(true);
        }
      }
    });
  }, []);

  const updateState = (id: string, state: 'verified' | 'conflict') => {
    setCells((prev) =>
      prev.map((c) => (c.id === id ? { ...c, state } : c))
    );
  };

  const totalPages = Math.max(1, Math.ceil(cells.length / pageSize));
  const pagedCells = cells.slice((page - 1) * pageSize, page * pageSize);

  return (
    <div className="morphology-studio-view">
      <PageTitle
        eyebrow="LINGUISTIC DATA / MORPHOLOGY"
        title="Morphology Paradigm Grid"
        subtitle="Review inflectional feature slots against reference grammars (Chatak 1959 & Grierson LSI)."
        action={
          <Badge tone={dbLoaded ? 'green' : 'blue'}>
            {dbLoaded ? `MongoDB Live (${cells.length} slots)` : 'Default Specification'}
          </Badge>
        }
      />

      <div className="notice">
        <span>ⓘ</span>
        <div>
          <strong>Field verification required</strong>
          <p>
            These paradigms define the ground-truth morphological rules for the neural model.
            Cells marked correct are appended to the immutable audit log.
          </p>
        </div>
      </div>

      <Section title="MORPH-PARADIGMS · Present & Past Copula, Aspect, Future, Imperative">
        <div className="morph-grid" role="grid">
          <div className="morph-header">
            <span>FEATURE / SLOT</span>
            <span>HINDI EQUIVALENT</span>
            <span>EXPECTED GARHWALI</span>
            <span>CANDIDATE FORM</span>
            <span>DECISION</span>
          </div>

          {pagedCells.map((row) => (
            <div className="morph-row" role="row" key={row.id}>
              <span>
                <b>{row.feature}</b>
                <small>{row.slot}</small>
              </span>
              <span>{row.hindi}</span>
              <span className="devanagari expected">{row.expected}</span>
              <span>
                <input
                  defaultValue={row.candidate}
                  className="devanagari"
                  aria-label={`Form ${row.feature} ${row.slot}`}
                />
              </span>
              <span>
                <div className="cell-actions">
                  <button
                    className={row.state === 'verified' ? 'cell-active yes' : ''}
                    onClick={() => updateState(row.id, 'verified')}
                    title="Mark Verified"
                  >
                    ✓
                  </button>
                  <button
                    className={row.state === 'conflict' ? 'cell-active no' : ''}
                    onClick={() => updateState(row.id, 'conflict')}
                    title="Flag Conflict"
                  >
                    ×
                  </button>
                </div>
              </span>
            </div>
          ))}
        </div>

        <Pagination
          currentPage={page}
          totalPages={totalPages}
          pageSize={pageSize}
          totalItems={cells.length}
          pageSizeOptions={[5, 10, 20, 50]}
          onPageChange={(newPage) => setPage(newPage)}
          onPageSizeChange={(newSize) => {
            setPageSize(newSize);
            setPage(1);
          }}
          itemName="morphological paradigm slots"
        />

        <div className="morph-footer">
          <span>
            <i className="legend-dot green" /> Verified <i className="legend-dot amber" /> Pending <i className="legend-dot red" /> Conflict
          </span>
          <Button variant="primary">Save Paradigm Audit <span>→</span></Button>
        </div>
      </Section>
    </div>
  );
};
