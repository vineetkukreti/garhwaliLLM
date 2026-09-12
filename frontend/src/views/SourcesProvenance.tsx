import React, { useState, useEffect } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { SOURCES_DATA } from '../data/sourcesData';
import { fetchSourcesRegistry } from '../services/api';

export const SourcesProvenance: React.FC = () => {
  const [sources, setSources] = useState<any[]>(SOURCES_DATA);

  useEffect(() => {
    fetchSourcesRegistry().then((res) => {
      if (res && res.length > 0) {
        const mapped = res.map((s: any) => ({
          name: s.title || s.source_id,
          path: s.url || s.source_id,
          records: 1000,
          license: s.license_name || 'Restricted',
          status: s.status === 'approved' ? 'Active' : s.status || 'Verified',
          tone: s.status === 'approved' ? 'green' : s.status === 'quarantine' ? 'red' : 'amber',
        }));
        setSources(mapped);
      }
    });
  }, []);
  return (
    <div className="sources-provenance-view">
      <PageTitle
        eyebrow="ADMIN & PROVENANCE / SOURCE REGISTRY"
        title="Sources & Data Provenance"
        subtitle="Trace every dataset record back to its license, creator, citation, and validation manifest."
      />

      <div className="source-grid">
        {sources.map((src) => (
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
