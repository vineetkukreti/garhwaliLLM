import React from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { Progress } from '../components/common/Progress';

export const ReleasePreview: React.FC<{ onNavigate?: (route: Route) => void }> = ({ onNavigate }) => {
  return (
    <div className="release-preview-view">
      <PageTitle
        eyebrow="ADMIN & RELEASE / GOLD SNAPSHOT"
        title="Release Preview & Quality Gates"
        subtitle="A release snapshot can only be locked when all quality gates and provenance audits pass."
        action={<Button variant="secondary">Compare Past Snapshots</Button>}
      />

      <div className="release-hero">
        <div>
          <Badge tone="amber">DRAFT SNAPSHOT CANDIDATE</Badge>
          <h2>Garhwali MT · v4.0 Production Candidate Snapshot</h2>
          <p>Prepared 11 Sep 2026 by Vineet Kukreti · Ready for final adjudication lock</p>
        </div>
        <Button variant="primary" disabled>
          Lock & Export Gold Snapshot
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
