import React from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { StatCard } from '../components/common/StatCard';
import { Progress } from '../components/common/Progress';
import { Button } from '../components/common/Button';

export const AnalyticsView: React.FC = () => {
  return (
    <div className="analytics-view">
      <PageTitle
        eyebrow="ADMIN & RELEASE / ANALYTICS"
        title="Quality & Throughput Analytics"
        subtitle="Measure reviewer throughput, inter-annotator agreement rates, and model error distributions."
        action={<Button variant="secondary">Last 30 Days ▾</Button>}
      />

      <div className="stat-grid">
        <StatCard label="Reviewed this Month" value="214" hint="+18% vs previous batch" tone="green" />
        <StatCard label="Agreement Rate" value="86.7%" hint="Before adjudication" tone="blue" />
        <StatCard label="Correction Rate" value="31.8%" hint="68 records modified" tone="amber" />
        <StatCard label="Median Review Time" value="1m 42s" hint="Sentence pairs" tone="violet" />
      </div>

      <div className="dashboard-grid">
        <Section title="Decisions Recorded Over Time">
          <div className="chart-placeholder">
            <div className="chart-lines"><span /><span /><span /><span /></div>
            <div className="chart-bars">
              {[44, 62, 56, 72, 48, 80, 68, 92, 74, 88, 70, 96].map((h, i) => (
                <i key={i} style={{ height: `${h}%` }} />
              ))}
            </div>
            <div className="chart-labels">
              <span>Aug 11</span><span>Aug 18</span><span>Aug 25</span><span>Sep 01</span><span>Sep 11</span>
            </div>
          </div>
        </Section>

        <Section title="Top Error Categories">
          <div className="bar-list">
            <div className="bar-row"><div><span>HINDI_LEAKAGE</span><b>46%</b></div><Progress value={46} tone="red" /></div>
            <div className="bar-row"><div><span>MORPHOLOGY</span><b>28%</b></div><Progress value={28} tone="blue" /></div>
            <div className="bar-row"><div><span>DIALECT_VARIANT</span><b>16%</b></div><Progress value={16} tone="teal" /></div>
            <div className="bar-row"><div><span>ORTHOGRAPHY</span><b>10%</b></div><Progress value={10} tone="amber" /></div>
          </div>
        </Section>
      </div>
    </div>
  );
};
