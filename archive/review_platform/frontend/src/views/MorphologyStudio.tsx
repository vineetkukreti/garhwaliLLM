import React, { useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { INITIAL_MORPHOLOGY } from '../data/morphologyData';

export const MorphologyStudio: React.FC = () => {
  const [cells, setCells] = useState(INITIAL_MORPHOLOGY);

  const updateState = (index: number, state: 'verified' | 'conflict') => {
    setCells((prev) =>
      prev.map((c, i) => (i === index ? { ...c, state } : c))
    );
  };

  return (
    <div className="morphology-studio-view">
      <PageTitle
        eyebrow="LINGUISTIC DATA / MORPHOLOGY"
        title="Morphology Paradigm Grid"
        subtitle="Review inflectional feature slots against reference grammars (Chatak 1959 & Grierson LSI)."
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

          {cells.map((row, i) => (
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
                    onClick={() => updateState(i, 'verified')}
                    title="Mark Verified"
                  >
                    ✓
                  </button>
                  <button
                    className={row.state === 'conflict' ? 'cell-active no' : ''}
                    onClick={() => updateState(i, 'conflict')}
                    title="Flag Conflict"
                  >
                    ×
                  </button>
                </div>
              </span>
            </div>
          ))}
        </div>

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
