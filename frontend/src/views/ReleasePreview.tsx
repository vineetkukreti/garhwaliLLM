import React, { useState } from 'react';
import { Route } from '../types';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Button } from '../components/common/Button';
import { Badge } from '../components/common/Badge';
import { StatCard } from '../components/common/StatCard';
import { Progress } from '../components/common/Progress';

interface PublishedSnapshot {
  version: string;
  tagline: string;
  pairs: string;
  splitDetail: string;
  leakage: string;
  formats: string;
  date: string;
  sha256: string;
}

const PUBLISHED_SNAPSHOTS: PublishedSnapshot[] = [
  {
    version: 'v4.1-gold',
    tagline: 'production-curated',
    pairs: '13,580 pairs',
    splitDetail: '10,864 / 1,358 / 1,358',
    leakage: '✓ 0.00% Leakage',
    formats: 'JSONL, TSV, HF',
    date: 'Sep 06, 2026',
    sha256: '9f8b72c1a4e03d...'
  },
  {
    version: 'v4.0-release',
    tagline: 'full-corpus-freeze',
    pairs: '12,400 pairs',
    splitDetail: '9,920 / 1,240 / 1,240',
    leakage: '✓ 0.00% Leakage',
    formats: 'JSONL, TSV',
    date: 'Aug 30, 2026',
    sha256: '4e2a188f6c990b...'
  },
  {
    version: 'v3.2-prod',
    tagline: 'checkpoint-v3-train',
    pairs: '8,950 pairs',
    splitDetail: '7,160 / 895 / 895',
    leakage: '✓ 0.00% Leakage',
    formats: 'JSONL, HF',
    date: 'Aug 15, 2026',
    sha256: 'c3d8199a0f412e...'
  },
  {
    version: 'v3.0-baseline',
    tagline: 'pilot-extraction',
    pairs: '5,200 pairs',
    splitDetail: '4,160 / 520 / 520',
    leakage: '✓ Passed (0.01%)',
    formats: 'JSONL',
    date: 'Jul 28, 2026',
    sha256: '1a90c4118f773b...'
  }
];

export const ReleasePreview: React.FC<{ onNavigate?: (route: Route) => void }> = ({ onNavigate }) => {
  const [isPackaging, setIsPackaging] = useState(false);
  const [downloadToast, setDownloadToast] = useState<string | null>(null);

  // Modals State
  const [showFreezeModal, setShowFreezeModal] = useState(false);
  const [freezeSuccess, setFreezeSuccess] = useState(false);
  const [showOverrideModal, setShowOverrideModal] = useState(false);
  const [overridePasskey, setOverridePasskey] = useState('');
  const [overrideJustification, setOverrideJustification] = useState('');
  const [overrideSubmitted, setOverrideSubmitted] = useState(false);

  // Selected formats
  const [selectedFormats, setSelectedFormats] = useState({
    hf: true,
    tsv: true,
    conllu: true,
    kaggle: true
  });

  const handleDownloadManifest = () => {
    const manifest = {
      release_id: 'v4.2-gold-release-20260911',
      date: new Date().toISOString(),
      total_pairs: 14820,
      splits: { train: 11856, dev: 1482, test: 1482 },
      leakage_rate: '0.00%',
      dialects: { Srinagariya: 0.62, Salani: 0.18, Tehri: 0.12, Badhani: 0.08 },
      quality_gates: 'All Passed (Double-blind consensus)',
      checksum_sha256: 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
    };
    const blob = new Blob([JSON.stringify(manifest, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'v4.2-release-manifest.json';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    URL.revokeObjectURL(url);
    setDownloadToast('Release manifest downloaded');
    setTimeout(() => setDownloadToast(null), 3000);
  };

  const handleDownloadTar = (version: string) => {
    setDownloadToast(`Initiated authorized download for ${version} bundle (.tar.gz)`);
    setTimeout(() => setDownloadToast(null), 3500);
  };

  const handleRunLeakageCheck = () => {
    setIsPackaging(true);
    setTimeout(() => {
      setIsPackaging(false);
      setDownloadToast('✓ Leakage Check Complete: 0 overlaps found across train/dev/test hash sets.');
      setTimeout(() => setDownloadToast(null), 4000);
    }, 1200);
  };

  const handleConfirmFreeze = () => {
    setFreezeSuccess(true);
    setTimeout(() => {
      setShowFreezeModal(false);
      setFreezeSuccess(false);
      setDownloadToast('✓ v4.2 Snapshot permanently frozen and locked to catalog.');
      setTimeout(() => setDownloadToast(null), 4000);
    }, 1400);
  };

  const handleSubmitOverride = () => {
    if (!overridePasskey.trim() || !overrideJustification.trim()) return;
    setOverrideSubmitted(true);
    setTimeout(() => {
      setShowOverrideModal(false);
      setOverrideSubmitted(false);
      setOverridePasskey('');
      setOverrideJustification('');
      setDownloadToast('Gate exception request submitted for security audit.');
      setTimeout(() => setDownloadToast(null), 4000);
    }, 1200);
  };

  return (
    <div className="release-preview-view">
      {/* Toast Feedback */}
      {downloadToast && (
        <div style={{ padding: '10px 18px', background: 'var(--forest)', color: '#fff', borderRadius: '8px', marginBottom: '16px', fontSize: '13px', fontWeight: 600 }}>
          {downloadToast}
        </div>
      )}

      {/* Screen 41 Header */}
      <PageTitle
        eyebrow="DATASET RELEASES & EXPORT / 41 · PUBLISHING PIPELINE"
        title="Dataset Export & Publishing Pipeline"
        subtitle="Freeze verified gold corpora into versioned release snapshots, run automated n-gram leakage gates, and export to ML training formats."
        action={
          <div style={{ display: 'flex', gap: '10px', alignItems: 'center' }}>
            <Badge tone="green">● Ready to Freeze v4.2</Badge>
            <Button variant="secondary" onClick={handleDownloadManifest}>
              Download Manifest
            </Button>
            <Button variant="primary" onClick={() => setShowFreezeModal(true)}>
              Freeze & Publish Snapshot
            </Button>
          </div>
        }
      />

      {/* Metric Cards Ribbon (Screen 41 mXfXGu) */}
      <div className="stat-grid" style={{ marginBottom: '24px' }}>
        <StatCard
          label="TOTAL GOLD RECORDS"
          value="14,820"
          hint="+1,240 verified pairs since v4.1"
          tone="green"
        />
        <StatCard
          label="SPLIT RATIO (TR / DEV / TE)"
          value="80% / 10% / 10%"
          hint="11,856 train · 1,482 dev · 1,482 test"
          tone="blue"
        />
        <StatCard
          label="LEAKAGE GATE STATUS"
          value="0 Overlaps"
          hint="✓ 0.00% 4-gram Bloom hash isolation"
          tone="green"
        />
        <StatCard
          label="DIALECT REPRESENTATION"
          value="4 Dialects"
          hint="Srinagariya 62% · Salani 18% · Tehri 12%"
          tone="violet"
        />
      </div>

      {/* New Release Packaging Panel */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', marginBottom: '28px' }}>
        <Section title="New Release Packaging (v4.2-rc1)">
          <div style={{ display: 'flex', flexDirection: 'column', gap: '14px' }}>
            <div>
              <label style={{ display: 'block', fontSize: '11px', fontWeight: 600, color: 'var(--muted)', marginBottom: '4px' }}>
                RELEASE TAG & IDENTIFIER
              </label>
              <input
                type="text"
                readOnly
                value="v4.2-gold-release-20260911"
                className="mono"
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)', background: 'var(--panel)', fontSize: '13px' }}
              />
            </div>

            <div>
              <label style={{ display: 'block', fontSize: '11px', fontWeight: 600, color: 'var(--muted)', marginBottom: '4px' }}>
                QUALITY INCLUSION GATES
              </label>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '6px', fontSize: '12px', background: 'var(--mint)', padding: '10px 14px', borderRadius: '6px' }}>
                <div>✓ Human Gold Only (2x human verified or adjudicated)</div>
                <div>✓ Confidence Score &gt;= 0.85 (exclude unvetted)</div>
                <div>✓ Zero Grammar Flags (Chatak 1959 compliant)</div>
              </div>
            </div>

            <div>
              <label style={{ display: 'block', fontSize: '11px', fontWeight: 600, color: 'var(--muted)', marginBottom: '4px' }}>
                TARGET EXPORT ARTIFACTS
              </label>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '8px', fontSize: '12px' }}>
                <label style={{ display: 'flex', alignItems: 'center', gap: '6px' }}>
                  <input
                    type="checkbox"
                    checked={selectedFormats.hf}
                    onChange={(e) => setSelectedFormats({ ...selectedFormats, hf: e.target.checked })}
                  />
                  Hugging Face Datasets (.jsonl)
                </label>
                <label style={{ display: 'flex', alignItems: 'center', gap: '6px' }}>
                  <input
                    type="checkbox"
                    checked={selectedFormats.tsv}
                    onChange={(e) => setSelectedFormats({ ...selectedFormats, tsv: e.target.checked })}
                  />
                  Fairseq / NLLB TSV
                </label>
                <label style={{ display: 'flex', alignItems: 'center', gap: '6px' }}>
                  <input
                    type="checkbox"
                    checked={selectedFormats.conllu}
                    onChange={(e) => setSelectedFormats({ ...selectedFormats, conllu: e.target.checked })}
                  />
                  CoNLL-U Morphology TSV
                </label>
                <label style={{ display: 'flex', alignItems: 'center', gap: '6px' }}>
                  <input
                    type="checkbox"
                    checked={selectedFormats.kaggle}
                    onChange={(e) => setSelectedFormats({ ...selectedFormats, kaggle: e.target.checked })}
                  />
                  Kaggle 2×T4 Bundle (.tar.gz)
                </label>
              </div>
            </div>

            <div style={{ marginTop: '8px' }}>
              <Button
                variant="primary"
                onClick={handleRunLeakageCheck}
                disabled={isPackaging}
                style={{ width: '100%' }}
              >
                {isPackaging ? 'Checking 4-gram Hashes…' : 'Run Pre-Flight Leakage Check & Package'}
              </Button>
            </div>
          </div>
        </Section>

        {/* Quality Gates Checklist (Screen 28 bgcni) */}
        <Section title="Quality Gates & Release Locks (Screen 28)">
          <div className="gate-list" style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
            <div className="gate-row" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <strong>Bilingual First Review</strong>
                <span style={{ fontSize: '12px', color: 'var(--muted)', display: 'block' }}>14,820 / 14,820 records</span>
              </div>
              <Badge tone="green">Passed (100%)</Badge>
            </div>
            <Progress value={100} tone="green" />

            <div className="gate-row" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <strong>Independent Second Review (Blind)</strong>
                <span style={{ fontSize: '12px', color: 'var(--muted)', display: 'block' }}>13,798 / 14,820 records (93.1%)</span>
              </div>
              <Badge tone="amber">Gate: &gt;= 90% Pass</Badge>
            </div>
            <Progress value={93} tone="green" />

            <div className="gate-row" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <strong>Dispute Adjudication Desk</strong>
                <span style={{ fontSize: '12px', color: 'var(--muted)', display: 'block' }}>Zero unresolved conflicts</span>
              </div>
              <Badge tone="green">0 Pending</Badge>
            </div>
            <Progress value={100} tone="green" />

            <div className="gate-row" style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <strong>N-Gram Hash Split Isolation</strong>
                <span style={{ fontSize: '12px', color: 'var(--muted)', display: 'block' }}>Seed 42 cryptographic hash check</span>
              </div>
              <Badge tone="green">0 Overlaps (0.00%)</Badge>
            </div>
            <Progress value={100} tone="green" />

            <div style={{ paddingTop: '8px', borderTop: '1px solid var(--line)', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <span style={{ fontSize: '12px', color: 'var(--muted)' }}>
                Locked release sign-off required for production deploy.
              </span>
              <Button variant="ghost" onClick={() => setShowOverrideModal(true)}>
                Request Gate Exception
              </Button>
            </div>
          </div>
        </Section>
      </div>

      {/* Published Release Snapshots Table (Screen 41 mXfXGu) */}
      <Section title="Published Release Snapshots (4 Frozen)">
        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', overflow: 'hidden' }}>
          <table className="data-table" style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead>
              <tr style={{ background: 'var(--panel)', borderBottom: '2px solid var(--line)', fontSize: '12px', color: 'var(--muted)' }}>
                <th style={{ padding: '12px 16px' }}>RELEASE VERSION</th>
                <th style={{ padding: '12px 16px' }}>PARALLEL PAIRS</th>
                <th style={{ padding: '12px 16px' }}>LEAKAGE GATE</th>
                <th style={{ padding: '12px 16px' }}>FORMATS</th>
                <th style={{ padding: '12px 16px' }}>RELEASED</th>
                <th style={{ padding: '12px 16px' }}>ACTION</th>
              </tr>
            </thead>
            <tbody>
              {PUBLISHED_SNAPSHOTS.map((snap) => (
                <tr
                  key={snap.version}
                  style={{ borderBottom: '1px solid var(--line)' }}
                >
                  <td style={{ padding: '14px 16px' }}>
                    <strong className="mono" style={{ fontSize: '14px', color: 'var(--forest)' }}>
                      {snap.version}
                    </strong>
                    <span style={{ display: 'block', fontSize: '11px', color: 'var(--muted)' }}>{snap.tagline}</span>
                  </td>
                  <td style={{ padding: '14px 16px' }}>
                    <strong>{snap.pairs}</strong>
                    <span style={{ display: 'block', fontSize: '11px', color: 'var(--muted)' }}>{snap.splitDetail}</span>
                  </td>
                  <td style={{ padding: '14px 16px' }}>
                    <Badge tone="green">{snap.leakage}</Badge>
                  </td>
                  <td style={{ padding: '14px 16px' }}>
                    <span className="mono" style={{ fontSize: '12px' }}>{snap.formats}</span>
                  </td>
                  <td style={{ padding: '14px 16px', fontSize: '13px' }}>
                    {snap.date}
                  </td>
                  <td style={{ padding: '14px 16px' }}>
                    <Button variant="secondary" onClick={() => handleDownloadTar(snap.version)}>
                      Download .tar.gz
                    </Button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div style={{ marginTop: '10px', fontSize: '12px', color: 'var(--muted)' }}>
          ℹ Releases are immutable once frozen. Run Leakage Validator to verify zero split contamination before packaging.
        </div>
      </Section>

      {/* Freeze & Publish Confirmation Modal */}
      {showFreezeModal && (
        <div
          role="dialog"
          aria-modal="true"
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
          <div style={{ background: 'var(--panel)', borderRadius: '12px', padding: '24px', maxWidth: '500px', width: '100%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>
              Confirm & Lock Release Snapshot (Permanent)
            </h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
              This will lock <strong>v4.2-gold-release-20260911</strong> with 14,820 verified pairs. Once frozen, dataset splits and parallel hashes cannot be modified.
            </p>

            <div style={{ background: 'var(--mint)', padding: '12px 14px', borderRadius: '6px', fontSize: '12px', marginBottom: '16px' }}>
              <div>✓ SHA-256 manifest will be cryptographically signed.</div>
              <div>✓ Automatic push to Hugging Face Hub: <code>vineetkukreti/garhwaliLLM-v4</code>.</div>
              <div>✓ Ready for Kaggle 2×T4 fine-tuning benchmark.</div>
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setShowFreezeModal(false)}>
                Cancel
              </Button>
              <Button variant="primary" onClick={handleConfirmFreeze}>
                {freezeSuccess ? '✓ Frozen & Published' : 'Confirm & Publish Release'}
              </Button>
            </div>
          </div>
        </div>
      )}

      {/* Gate Override Modal (Screen 28 NxcBe) */}
      {showOverrideModal && (
        <div
          role="dialog"
          aria-modal="true"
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
          <div style={{ background: 'var(--panel)', borderRadius: '12px', padding: '24px', maxWidth: '500px', width: '100%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>
              Quality Gate Exception Request
            </h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 14px 0' }}>
              Requires entering an administrative passkey and mandatory justification. Exception audits are immutably logged.
            </p>

            <div style={{ marginBottom: '12px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Gate and Impact *
              </label>
              <input
                type="text"
                readOnly
                value="Independent Second Review Pass (93.1% / 95.0% threshold)"
                style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)', background: 'var(--mint)', fontSize: '12px' }}
              />
            </div>

            <div style={{ marginBottom: '12px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Mandatory Justification *
              </label>
              <textarea
                rows={2}
                value={overrideJustification}
                onChange={(e) => setOverrideJustification(e.target.value)}
                placeholder="Explain why this threshold delta does not introduce linguistic error..."
                style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
              />
            </div>

            <div style={{ marginBottom: '18px' }}>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '4px' }}>
                Admin Confirmation Passkey *
              </label>
              <input
                type="password"
                value={overridePasskey}
                onChange={(e) => setOverridePasskey(e.target.value)}
                placeholder="Enter admin passkey"
                style={{ width: '100%', padding: '8px 10px', borderRadius: '6px', border: '1px solid var(--line)', fontSize: '13px' }}
              />
            </div>

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setShowOverrideModal(false)}>
                Cancel
              </Button>
              <Button
                variant="danger"
                onClick={handleSubmitOverride}
                disabled={overrideSubmitted || !overridePasskey.trim() || !overrideJustification.trim()}
              >
                {overrideSubmitted ? 'Logging Audit Exception…' : 'Submit Exception Request'}
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
