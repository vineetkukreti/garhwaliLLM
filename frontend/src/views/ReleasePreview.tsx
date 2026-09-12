import React, { useState, useEffect } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Progress } from '../components/common/Progress';
import { fetchDatasetReleases } from '../services/api';

export const ReleasePreview: React.FC<{ onNavigate?: (route: Route) => void }> = ({ onNavigate }) => {
  const [releases, setReleases] = useState<any[]>([]);
  const [selectedRel, setSelectedRel] = useState<any>(null);

  useEffect(() => {
    fetchDatasetReleases().then((data) => {
      if (data && data.length > 0) {
        setReleases(data);
        const active = data.find((r: any) => r.release_id === 'v4.1' || r.status === 'current_production_gold') || data[data.length - 1];
        setSelectedRel(active);
      }
    });
  }, []);

  const totalPairs = selectedRel?.total_pairs || 31548;

  return (
    <div className="release-preview-view">
      <PageTitle
        eyebrow="ADMIN & RELEASE / GOLD SNAPSHOT"
        title="Release Preview & Quality Gates"
        subtitle="A release snapshot can only be locked when all quality gates and provenance audits pass."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Badge tone="green">MongoDB Catalog ({releases.length} releases)</Badge>
            <Button variant="secondary">Compare Past Snapshots</Button>
          </div>
        }
      />

      <div className="release-hero">
        <div>
          <Badge tone={selectedRel?.status === 'current_production_gold' ? 'green' : 'amber'}>
            {selectedRel?.status?.toUpperCase().replace(/_/g, ' ') || 'PRODUCTION GOLD'}
          </Badge>
          <h2>{selectedRel?.release_name || 'Garhwali MT · v4.1 Gold Production Release'}</h2>
          <p>{selectedRel?.description || 'Audited and verified multi-source Garhwali MT corpus.'} · Date: {selectedRel?.date || '2026-09-07'}</p>
        </div>
        <Button variant="primary">
          Lock & Export Gold Snapshot ({totalPairs.toLocaleString()} pairs)
        </Button>
      </div>

      <div className="release-grid">
        <Section title="Quality Gates Checklist">
          <div className="gate-list">
            <div className="gate-row">
              <div><strong>Bilingual First Review</strong><span>214 / 847 records</span></div>
              <Progress value={25} tone="amber" />
              <Badge tone="amber">In Progress</Badge>
            </div>
            <div className="gate-row">
              <div><strong>Independent Second Review</strong><span>32 / 214 records</span></div>
              <Progress value={15} tone="violet" />
              <Badge tone="violet">In Progress</Badge>
            </div>
            <div
              className="gate-row clickable"
              style={{ cursor: onNavigate ? 'pointer' : 'default' }}
              onClick={() => onNavigate && onNavigate('adjudication')}
              title="Click to resolve pending adjudications in Adjudication Desk"
            >
              <div><strong>Adjudication Gate</strong><span>0 / 2 resolved {onNavigate && '→ Go to Desk'}</span></div>
              <Progress value={0} tone="red" />
              <Badge tone="red">Blocked</Badge>
            </div>
            <div className="gate-row">
              <div><strong>Leakage & Duplicate Audit</strong><span>0 collisions</span></div>
              <Progress value={100} tone="green" />
              <Badge tone="green">Passed</Badge>
            </div>
          </div>
        </Section>

        <Section title="Snapshot Corpus Composition">
          <div className="snapshot-list">
            <div><span>Sentence Pairs (Staging Candidates)</span><b>10,000</b></div>
            <div><span>Lexicon Verified Records</span><b>751</b></div>
            <div><span>Morphology Paradigm Cells</span><b>32</b></div>
            <div><span>Grammar Rules & Regexes</span><b>20</b></div>
            <div><span>Training-Ready Verified Gold</span><b className="red-text">214 (In Progress)</b></div>
          </div>
          <div className="release-warning">
            ⚠ Snapshot export is blocked until all pending adjudications are signed off by the lead researcher.
          </div>
        </Section>
      </div>
    </div>
  );
};
