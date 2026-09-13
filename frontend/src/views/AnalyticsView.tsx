import React, { useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { StatCard } from '../components/common/StatCard';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';
import { saveScreenState } from '../services/api';

type TabKey = 'overview' | 'provenance' | 'duplicates' | 'conflicts' | 'leakage' | 'language_id' | 'lengths' | 'numbers';

interface AffectedSource {
  source: string;
  rows: string;
  rowCount: number;
  rights: string;
  eligibility: string;
  tone: 'red' | 'amber' | 'blue' | 'green' | 'neutral';
}

const AFFECTED_SOURCES: AffectedSource[] = [
  { source: 'chatgpt_extracted_docs', rows: '3,208', rowCount: 3208, rights: 'Unknown', eligibility: 'Do not train', tone: 'red' },
  { source: 'ai_pool_v3', rows: '2,368', rowCount: 2368, rights: 'Internal', eligibility: 'Human review', tone: 'amber' },
  { source: 'PahariLI-GBM', rows: '2,644', rowCount: 2644, rights: 'Apache-2.0', eligibility: 'Monolingual only', tone: 'blue' },
  { source: 'native_pilot_01', rows: '150', rowCount: 150, rights: 'Consent', eligibility: 'Review in progress', tone: 'green' },
  { source: 'grammar_templates', rows: '4,992', rowCount: 4992, rights: 'Internal', eligibility: 'Candidate', tone: 'neutral' },
];

export const AnalyticsView: React.FC = () => {
  const [activeTab, setActiveTab] = useState<TabKey>('overview');
  const [timeRange, setTimeRange] = useState<'30d' | '90d' | 'all'>('30d');
  const [isSaving, setIsSaving] = useState(false);
  const [showSaveToast, setShowSaveToast] = useState(false);
  const [showCleanupModal, setShowCleanupModal] = useState(false);
  const [cleanupActionStatus, setCleanupActionStatus] = useState<'idle' | 'processing' | 'done'>('idle');
  const [selectedSources, setSelectedSources] = useState<string[]>(['chatgpt_extracted_docs']);

  const handleSaveView = async () => {
    setIsSaving(true);
    try {
      await saveScreenState('data_quality_drilldown', {
        activeTab,
        timeRange,
        selectedSources,
        savedAt: new Date().toISOString()
      });
      setShowSaveToast(true);
      setTimeout(() => setShowSaveToast(false), 4000);
    } catch {
      // Graceful fallback
    } finally {
      setIsSaving(false);
    }
  };

  const handleCreateCleanupBatch = () => {
    setShowCleanupModal(true);
  };

  const handleConfirmCleanup = () => {
    setCleanupActionStatus('processing');
    setTimeout(() => {
      setCleanupActionStatus('done');
      setTimeout(() => {
        setShowCleanupModal(false);
        setCleanupActionStatus('idle');
      }, 1500);
    }, 900);
  };

  const toggleSourceSelection = (sourceName: string) => {
    setSelectedSources((prev) =>
      prev.includes(sourceName) ? prev.filter((s) => s !== sourceName) : [...prev, sourceName]
    );
  };

  return (
    <div className="analytics-view">
      {/* Toast Notification State */}
      {showSaveToast && (
        <div
          role="status"
          aria-live="polite"
          style={{
            position: 'fixed',
            top: '24px',
            right: '24px',
            background: 'var(--forest)',
            color: '#ffffff',
            padding: '12px 20px',
            borderRadius: '8px',
            boxShadow: '0 8px 24px rgba(27,67,50,0.25)',
            zIndex: 1000,
            display: 'flex',
            alignItems: 'center',
            gap: '12px',
            fontSize: '14px',
            fontWeight: 500
          }}
        >
          <span>✓</span>
          <span>View configuration saved to user UI state (PUT /v1/platform/ui-state/data_quality_drilldown)</span>
          <button
            onClick={() => setShowSaveToast(false)}
            style={{ background: 'none', border: 'none', color: '#ffffff', cursor: 'pointer', fontSize: '18px' }}
          >
            ×
          </button>
        </div>
      )}

      {/* Screen 22 Header */}
      <PageTitle
        eyebrow="ADMIN & INFRASTRUCTURE / 22 · DATA QUALITY DRILL-DOWN"
        title="Data quality analysis"
        subtitle="Investigate every failure class, affected row and remediation path before release."
        action={
          <div style={{ display: 'flex', gap: '10px', alignItems: 'center' }}>
            <Button
              variant="secondary"
              onClick={handleSaveView}
              disabled={isSaving}
            >
              {isSaving ? 'Saving…' : 'Save view'}
            </Button>
            <Button
              variant="primary"
              onClick={handleCreateCleanupBatch}
            >
              Create cleanup batch
            </Button>
          </div>
        }
      />

      {/* Analysis Tabs */}
      <nav aria-label="Quality Analysis Tabs" style={{ marginBottom: '24px', borderBottom: '1px solid var(--line)' }}>
        <div style={{ display: 'flex', gap: '4px', overflowX: 'auto' }}>
          {[
            { id: 'overview', label: 'Overview' },
            { id: 'provenance', label: 'Provenance' },
            { id: 'duplicates', label: 'Duplicates' },
            { id: 'conflicts', label: 'Conflicts' },
            { id: 'leakage', label: 'Leakage' },
            { id: 'language_id', label: 'Language ID' },
            { id: 'lengths', label: 'Lengths' },
            { id: 'numbers', label: 'Numbers' },
          ].map((tab) => (
            <button
              key={tab.id}
              role="tab"
              aria-selected={activeTab === tab.id}
              onClick={() => setActiveTab(tab.id as TabKey)}
              style={{
                padding: '10px 18px',
                border: 'none',
                background: 'none',
                borderBottom: activeTab === tab.id ? '2px solid var(--forest)' : '2px solid transparent',
                color: activeTab === tab.id ? 'var(--forest)' : 'var(--muted)',
                fontWeight: activeTab === tab.id ? 600 : 500,
                fontSize: '14px',
                cursor: 'pointer',
                whiteSpace: 'nowrap'
              }}
            >
              {tab.label}
            </button>
          ))}
        </div>
      </nav>

      {/* Quality Summary Ribbon */}
      <div className="stat-grid" style={{ marginBottom: '28px' }}>
        <StatCard
          label="Complete provenance"
          value="74.7%"
          hint="Verified chain of custody"
          tone="green"
        />
        <StatCard
          label="Explicit license"
          value="69.2%"
          hint="CC BY / Apache-2.0 / Consent"
          tone="blue"
        />
        <StatCard
          label="Human translation"
          value="0.03%"
          hint="Rigorous Gold-verified baseline"
          tone="amber"
        />
        <StatCard
          label="Train eligible"
          value="50.4%"
          hint="Passed zero-leakage check"
          tone="violet"
        />
      </div>

      {/* Quality Drilldown Body */}
      <div className="dashboard-grid" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '24px', marginBottom: '28px' }}>
        {/* Rows by provenance type Chart */}
        <Section title="Rows by provenance type">
          <p style={{ fontSize: '13px', color: 'var(--muted)', marginBottom: '16px' }}>
            Breakdown of active corpus rows by collection method. Synthetic and scraped data must be validated before inclusion.
          </p>
          <div style={{ display: 'flex', alignItems: 'flex-end', gap: '20px', height: '180px', padding: '16px 8px 8px', borderBottom: '1px solid var(--line)' }}>
            {[
              { label: 'Human', count: 6, height: '8%', color: 'var(--forest)', desc: 'Field-elicited native pairs' },
              { label: 'AI', count: 145, height: '95%', color: 'var(--coral)', desc: 'Synthetic model pool v3' },
              { label: 'Rule', count: 118, height: '78%', color: 'var(--teal)', desc: 'Grammar template expansion' },
              { label: 'Align', count: 92, height: '62%', color: 'var(--blue)', desc: 'Sentence-aligned documents' },
              { label: 'Unk', count: 38, height: '26%', color: 'var(--amber)', desc: 'Missing provenance tags' },
            ].map((col) => (
              <div key={col.label} style={{ flex: 1, display: 'flex', flexDirection: 'column', alignItems: 'center', height: '100%', justifyContent: 'flex-end' }}>
                <span style={{ fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>{col.count}k</span>
                <div
                  style={{
                    width: '100%',
                    maxWidth: '44px',
                    height: col.height,
                    background: col.color,
                    borderRadius: '4px 4px 0 0',
                    transition: 'height 0.3s ease'
                  }}
                  title={`${col.label}: ${col.count}k rows - ${col.desc}`}
                />
                <span style={{ fontSize: '12px', color: 'var(--muted)', marginTop: '8px' }}>{col.label}</span>
              </div>
            ))}
          </div>
          <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '11px', color: 'var(--muted)', marginTop: '8px' }}>
            <span>Native Gold vs Synthetic Pool Balance</span>
            <span>Total: 399k Indexed Rows</span>
          </div>
        </Section>

        {/* Recommended Remediation */}
        <Section title="Recommended Remediation">
          <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
            <div style={{ padding: '12px 14px', background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '8px' }}>
              <strong style={{ display: 'block', fontSize: '14px', color: 'var(--ink)', marginBottom: '4px' }}>
                Next actions for Gold promotion:
              </strong>
              <ol style={{ margin: 0, paddingLeft: '20px', fontSize: '13px', lineHeight: '1.7', color: 'var(--ink)' }}>
                <li><strong>Quarantine prohibited rows:</strong> Drop 3,208 rows from <code>chatgpt_extracted_docs</code> with unverified rights.</li>
                <li><strong>Fill immutable source/license fields:</strong> Require explicit CC BY 4.0 or speaker consent on upload.</li>
                <li><strong>Separate monolingual material:</strong> Move PahariLI-GBM (2,644 rows) to pre-training corpus only.</li>
                <li><strong>Route candidates to native review:</strong> Dispatch 2,368 AI pool rows to double-blind reviewer queue.</li>
                <li><strong>Rebuild leakage-safe splits:</strong> Compute 4-gram Bloom filter hashes across train/dev/test sets.</li>
              </ol>
            </div>
            <div style={{ display: 'flex', gap: '10px' }}>
              <div style={{ flex: 1 }}>
                <Button
                  variant="secondary"
                  onClick={() => setActiveTab('leakage')}
                >
                  Inspect Leakage Violations →
                </Button>
              </div>
              <div style={{ flex: 1 }}>
                <Button
                  variant="primary"
                  onClick={handleCreateCleanupBatch}
                >
                  Launch Quarantine Batch
                </Button>
              </div>
            </div>
          </div>
        </Section>
      </div>

      {/* Affected Sources Table */}
      <Section title="Affected Sources & Training Eligibility">
        <div style={{ overflowX: 'auto' }}>
          <table className="data-table" style={{ width: '100%', borderCollapse: 'collapse' }}>
            <thead>
              <tr style={{ borderBottom: '2px solid var(--line)', textAlign: 'left', fontSize: '12px', color: 'var(--muted)' }}>
                <th style={{ padding: '10px 14px', width: '36px' }}>
                  <span className="sr-only">Select</span>
                </th>
                <th style={{ padding: '10px 14px' }}>SOURCE REGISTRY ENTRY</th>
                <th style={{ padding: '10px 14px' }}>ROW COUNT</th>
                <th style={{ padding: '10px 14px' }}>RIGHTS & LICENSING</th>
                <th style={{ padding: '10px 14px' }}>TRAINING ELIGIBILITY</th>
                <th style={{ padding: '10px 14px' }}>ACTION</th>
              </tr>
            </thead>
            <tbody>
              {AFFECTED_SOURCES.map((item) => {
                const isSelected = selectedSources.includes(item.source);
                return (
                  <tr
                    key={item.source}
                    style={{
                      borderBottom: '1px solid var(--line)',
                      background: isSelected ? 'rgba(27,67,50,0.03)' : 'transparent',
                      fontSize: '13px'
                    }}
                  >
                    <td style={{ padding: '12px 14px' }}>
                      <input
                        type="checkbox"
                        checked={isSelected}
                        onChange={() => toggleSourceSelection(item.source)}
                        aria-label={`Select ${item.source}`}
                      />
                    </td>
                    <td style={{ padding: '12px 14px' }}>
                      <strong className="mono" style={{ fontSize: '13px' }}>{item.source}</strong>
                    </td>
                    <td style={{ padding: '12px 14px', fontWeight: 600 }}>{item.rows}</td>
                    <td style={{ padding: '12px 14px' }}>
                      <Badge tone={item.rights === 'Unknown' ? 'red' : item.rights === 'Internal' ? 'amber' : 'green'}>
                        {item.rights}
                      </Badge>
                    </td>
                    <td style={{ padding: '12px 14px' }}>
                      <Badge tone={item.tone}>{item.eligibility}</Badge>
                    </td>
                    <td style={{ padding: '12px 14px' }}>
                      <Button
                        variant="ghost"
                        onClick={() => {
                          setSelectedSources([item.source]);
                          setShowCleanupModal(true);
                        }}
                      >
                        Quarantine
                      </Button>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </Section>

      {/* Cleanup Batch Confirmation Modal */}
      {showCleanupModal && (
        <div
          role="dialog"
          aria-modal="true"
          aria-labelledby="cleanup-modal-title"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'grid',
            placeItems: 'center',
            zIndex: 1100,
            padding: '16px'
          }}
        >
          <div
            style={{
              background: 'var(--panel)',
              borderRadius: '12px',
              padding: '24px',
              maxWidth: '520px',
              width: '100%',
              boxShadow: '0 20px 40px rgba(0,0,0,0.2)'
            }}
          >
            <h3 id="cleanup-modal-title" style={{ margin: '0 0 8px 0', fontSize: '18px' }}>
              Create Data Cleanup Batch
            </h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
              Selected sources will be tagged for quarantine or routed for re-verification. This operation creates an audited task in the pipeline.
            </p>

            <div style={{ background: 'var(--mint)', padding: '12px 16px', borderRadius: '8px', marginBottom: '16px' }}>
              <div style={{ fontSize: '13px', fontWeight: 600, color: 'var(--forest)' }}>
                Selected Target Sources ({selectedSources.length}):
              </div>
              <div style={{ marginTop: '6px', display: 'flex', flexWrap: 'wrap', gap: '6px' }}>
                {selectedSources.map((s) => (
                  <span key={s} className="mono" style={{ fontSize: '12px', background: '#ffffff', padding: '2px 8px', borderRadius: '4px' }}>
                    {s}
                  </span>
                ))}
              </div>
            </div>

            <div style={{ marginBottom: '16px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                Remediation Strategy
              </label>
              <select
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
                defaultValue="quarantine"
              >
                <option value="quarantine">Quarantine rows (Exclude from training splits)</option>
                <option value="re_review">Route to Linguistic Review Queue (Double-blind)</option>
                <option value="license_fill">Request Rights Documentation from Contributor</option>
              </select>
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button
                variant="secondary"
                onClick={() => setShowCleanupModal(false)}
                disabled={cleanupActionStatus === 'processing'}
              >
                Cancel
              </Button>
              <Button
                variant="primary"
                onClick={handleConfirmCleanup}
                disabled={cleanupActionStatus === 'processing'}
              >
                {cleanupActionStatus === 'processing'
                  ? 'Dispatching Batch…'
                  : cleanupActionStatus === 'done'
                  ? '✓ Batch Created'
                  : 'Confirm & Dispatch Batch'}
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
