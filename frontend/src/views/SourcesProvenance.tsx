import React from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { SOURCES_DATA } from '../data/sourcesData';

export const SourcesProvenance: React.FC = () => {
  return (
    <div className="sources-provenance-view">
      <PageTitle
        eyebrow="ADMIN & PROVENANCE / SOURCE REGISTRY"
        title="Sources & Data Provenance"
        subtitle="Trace every dataset record back to its license, creator, citation, and validation manifest."
      />

      <div className="source-grid">
        {SOURCES_DATA.map((src) => (
          <article className="source-card" key={src.name}>
            <div className="source-icon">⌁</div>
            <div className="source-card-head">
              <div>
                <h2>{src.name}</h2>
                <p className="mono">{src.path}</p>
              </div>
              <Badge tone={src.tone as any}>{src.status}</Badge>
            </div>

            <div className="source-count">
              <strong>{src.records.toLocaleString()}</strong>
              <span>records</span>
            </div>

            <div className="source-foot">
              <span>{src.license}</span>
              <span className="verified">✓ Manifest linked</span>
            </div>
          </article>
        ))}
      </div>

      <Section title="Data Governance & License Compliance Rules">
        <div className="policy-grid">
          <div className="hint-line"><span>✓</span> Only native-reviewed and adjudicated records enter Gold training data.</div>
          <div className="hint-line"><span>✓</span> IndicGenBench is strictly evaluation-only and prohibited from training.</div>
          <div className="hint-line"><span>✓</span> AI-generated candidate batches remain SILVER until human verification.</div>
          <div className="hint-line"><span>✓</span> Every edit preserves raw source text and an append-only audit event.</div>
        </div>
      </Section>
    </div>
  );
};
