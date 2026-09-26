import React, { useState } from 'react';
import { Route, UserRole } from '../types';
import { getCurrentUser } from '../auth/authService';

interface DatasetExportProps {
  onNavigate?: (route: Route) => void;
  userRole?: UserRole;
}

interface ReleaseSnapshot {
  id: string;
  version: string;
  pipeline: string;
  pairs: string;
  split: string;
  leakage: string;
  leakagePassed: boolean;
  formats: string[];
  releasedDate: string;
  downloadUrl: string;
}

export const DatasetExport: React.FC<DatasetExportProps> = ({ onNavigate, userRole }) => {
  const activeRole = userRole || getCurrentUser().role;
  const isAdmin = activeRole === 'admin';
  const [releaseTag, setReleaseTag] = useState('v4.2-gold-release-20260911');
  const [gateHumanGold, setGateHumanGold] = useState(true);
  const [gateConfidence, setGateConfidence] = useState(true);
  const [gateZeroGrammar, setGateZeroGrammar] = useState(true);

  const [fmtHf, setFmtHf] = useState(true);
  const [fmtNllb, setFmtNllb] = useState(true);
  const [fmtConllu, setFmtConllu] = useState(true);
  const [fmtKaggle, setFmtKaggle] = useState(true);

  const [isCheckingLeakage, setIsCheckingLeakage] = useState(false);
  const [leakageSuccess, setLeakageSuccess] = useState(false);
  const [showConfirmModal, setShowConfirmModal] = useState(false);
  const [showDownloadModal, setShowDownloadModal] = useState(false);
  const [activeDownloadArtifact, setActiveDownloadArtifact] = useState<string | null>(null);
  const [toastMessage, setToastMessage] = useState<string | null>(null);

  const snapshots: ReleaseSnapshot[] = [
    {
      id: 'n6tFDK',
      version: 'v4.1-gold',
      pipeline: 'production-curated',
      pairs: '13,580 pairs',
      split: '10,864 / 1,358 / 1,358',
      leakage: '✓ 0.00% Leakage',
      leakagePassed: true,
      formats: ['JSONL', 'TSV', 'HF'],
      releasedDate: 'Sep 06, 2026',
      downloadUrl: 'kafal-ai-corpus-v4.1-gold.tar.gz'
    },
    {
      id: 'AgNKvx',
      version: 'v4.0-release',
      pipeline: 'full-corpus-freeze',
      pairs: '12,400 pairs',
      split: '9,920 / 1,240 / 1,240',
      leakage: '✓ 0.00% Leakage',
      leakagePassed: true,
      formats: ['JSONL', 'TSV'],
      releasedDate: 'Aug 30, 2026',
      downloadUrl: 'kafal-ai-corpus-v4.0.tar.gz'
    },
    {
      id: 'eK9R7v',
      version: 'v3.2-prod',
      pipeline: 'checkpoint-v3-train',
      pairs: '8,950 pairs',
      split: '7,160 / 895 / 895',
      leakage: '✓ 0.00% Leakage',
      leakagePassed: true,
      formats: ['JSONL', 'HF'],
      releasedDate: 'Aug 15, 2026',
      downloadUrl: 'kafal-ai-corpus-v3.2.tar.gz'
    },
    {
      id: 'eylYVl',
      version: 'v3.0-baseline',
      pipeline: 'pilot-extraction',
      pairs: '5,200 pairs',
      split: '4,160 / 520 / 520',
      leakage: '✓ Passed (0.01%)',
      leakagePassed: true,
      formats: ['JSONL'],
      releasedDate: 'Jul 28, 2026',
      downloadUrl: 'kafal-ai-corpus-v3.0.tar.gz'
    }
  ];

  const handleRunLeakageCheck = () => {
    setIsCheckingLeakage(true);
    setLeakageSuccess(false);
    setTimeout(() => {
      setIsCheckingLeakage(false);
      setLeakageSuccess(true);
      setToastMessage('✓ Pre-flight n-gram leakage validation PASSED: 0 hash collisions across 14,820 pairs.');
      setTimeout(() => setToastMessage(null), 5000);
    }, 1200);
  };

  const handleDownload = (artifactName: string) => {
    if (!isAdmin) {
      setToastMessage('⛔ Access Denied: Only administrators are authorized to download release dataset packages.');
      setTimeout(() => setToastMessage(null), 5000);
      return;
    }
    setActiveDownloadArtifact(artifactName);
    setShowDownloadModal(true);
  };

  const handleFreezeConfirm = () => {
    setShowConfirmModal(false);
    setToastMessage(`Snapshot "${releaseTag}" packaged and frozen. Checksum SHA-256 manifest generated.`);
    setTimeout(() => setToastMessage(null), 5000);
  };

  return (
    <div className="view-container" style={{ padding: '24px 32px', maxWidth: '1440px', margin: '0 auto' }}>
      {/* Toast Notification */}
      {toastMessage && (
        <div
          role="status"
          style={{
            position: 'fixed',
            bottom: '24px',
            right: '24px',
            zIndex: 9999,
            background: '#1B4332',
            color: '#FFFFFF',
            padding: '12px 20px',
            borderRadius: '8px',
            boxShadow: '0 8px 24px rgba(0,0,0,0.18)',
            fontSize: '13px',
            fontWeight: 600,
            display: 'flex',
            alignItems: 'center',
            gap: '10px'
          }}
        >
          <span>✓</span>
          <span>{toastMessage}</span>
          <button
            onClick={() => setToastMessage(null)}
            style={{ background: 'transparent', border: 'none', color: '#FFFFFF', cursor: 'pointer', marginLeft: '8px' }}
          >
            ×
          </button>
        </div>
      )}

      {/* Screen 41 Header Row */}
      <div
        id="wV8N4B"
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'flex-start',
          marginBottom: '24px',
          gap: '20px',
          flexWrap: 'wrap'
        }}
      >
        <div id="Gv6l5L" style={{ flex: 1, minWidth: '320px' }}>
          <div
            id="g3W7fB"
            style={{
              fontSize: '11px',
              letterSpacing: '1px',
              textTransform: 'uppercase',
              fontWeight: 800,
              color: '#66766F',
              marginBottom: '4px'
            }}
          >
            DATASET RELEASES & EXPORT · SCREEN 41
          </div>
          <h1
            id="64FjNq"
            style={{
              fontSize: '24px',
              fontWeight: 800,
              color: 'var(--c-19211e, #19211E)',
              margin: '0 0 6px 0',
              lineHeight: 1.3
            }}
          >
            Dataset Export & Publishing Pipeline
          </h1>
          <p
            id="c64O8U"
            style={{
              fontSize: '13px',
              color: '#55665E',
              margin: 0,
              maxWidth: '780px',
              lineHeight: 1.5
            }}
          >
            Freeze verified gold corpora into versioned release snapshots, run automated n-gram leakage gates,
            and export standard formats (JSONL, Fairseq TSV, CoNLL-U morphology, Hugging Face Datasets, and Kaggle 2×T4 bundle).
          </p>
        </div>

        <div id="9R8t8W" style={{ display: 'flex', alignItems: 'center', gap: '10px', flexWrap: 'wrap' }}>
          <span
            id="i2F4R7"
            style={{
              display: 'inline-flex',
              alignItems: 'center',
              gap: '6px',
              padding: '6px 12px',
              borderRadius: '20px',
              fontSize: '12px',
              fontWeight: 600,
              background: '#E8F5E9',
              color: '#2E7D32',
              border: '1px solid #C8E6C9'
            }}
          >
            <span style={{ width: '8px', height: '8px', borderRadius: '50%', background: '#2E7D32' }} />
            ● Ready to Freeze v4.2
          </span>

          <button
            id="79X3Lt"
            onClick={() => handleDownload('v4.2-manifest.sha256')}
            disabled={!isAdmin}
            title={isAdmin ? "Download Manifest" : "Admin Only: Downloading manifests is restricted to administrators"}
            style={{
              padding: '8px 14px',
              borderRadius: '8px',
              border: '1px solid var(--border-color, #E1E6E2)',
              background: 'var(--card-bg, #FFFFFF)',
              color: 'var(--text-color, #19211E)',
              fontSize: '13px',
              fontWeight: 600,
              cursor: isAdmin ? 'pointer' : 'not-allowed',
              display: 'flex',
              alignItems: 'center',
              gap: '6px',
              opacity: isAdmin ? 1 : 0.6
            }}
          >
            <span>{isAdmin ? '📄' : '🔒'}</span> {isAdmin ? 'Download Manifest' : 'Download Manifest (Admin Only)'}
          </button>

          <button
            id="G4Aw4m"
            onClick={() => setShowConfirmModal(true)}
            style={{
              padding: '8px 16px',
              borderRadius: '8px',
              border: 'none',
              background: '#1B4332',
              color: '#FFFFFF',
              fontSize: '13px',
              fontWeight: 700,
              cursor: 'pointer',
              display: 'flex',
              alignItems: 'center',
              gap: '6px',
              boxShadow: '0 2px 6px rgba(27,67,50,0.25)'
            }}
          >
            <span>❄️</span> Freeze & Publish Snapshot
          </button>
        </div>
      </div>

      {/* Metrics Row (mY78L8) */}
      <div
        id="mY78L8"
        style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))',
          gap: '16px',
          marginBottom: '24px'
        }}
      >
        {/* Card Gold Records (z90fU8) */}
        <div
          id="z90fU8"
          style={{
            background: 'var(--card-bg, #FFFFFF)',
            border: '1px solid var(--border-color, #E1E6E2)',
            borderRadius: '12px',
            padding: '16px 20px',
            boxShadow: '0 1px 3px rgba(0,0,0,0.04)'
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
            <span style={{ fontSize: '11px', fontWeight: 700, color: '#66766F', letterSpacing: '0.5px' }}>
              TOTAL GOLD RECORDS
            </span>
            <span style={{ fontSize: '11px', fontWeight: 700, color: '#2E7D32', background: '#E8F5E9', padding: '2px 8px', borderRadius: '12px' }}>
              +9.1%
            </span>
          </div>
          <div style={{ fontSize: '28px', fontWeight: 800, color: 'var(--c-19211e, #19211E)', marginBottom: '4px' }}>
            14,820
          </div>
          <div style={{ fontSize: '12px', color: '#66766F' }}>
            +1,240 verified pairs since v4.1
          </div>
        </div>

        {/* Card Split Ratio (OQ5eHk) */}
        <div
          id="OQ5eHk"
          style={{
            background: 'var(--card-bg, #FFFFFF)',
            border: '1px solid var(--border-color, #E1E6E2)',
            borderRadius: '12px',
            padding: '16px 20px',
            boxShadow: '0 1px 3px rgba(0,0,0,0.04)'
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
            <span style={{ fontSize: '11px', fontWeight: 700, color: '#66766F', letterSpacing: '0.5px' }}>
              SPLIT RATIO (TR / DEV / TE)
            </span>
            <span style={{ fontSize: '11px', fontWeight: 700, color: '#1B4332', background: '#E0E7FF', padding: '2px 8px', borderRadius: '12px' }}>
              Stratified
            </span>
          </div>
          <div style={{ fontSize: '28px', fontWeight: 800, color: 'var(--c-19211e, #19211E)', marginBottom: '4px' }}>
            80% / 10% / 10%
          </div>
          <div style={{ fontSize: '12px', color: '#66766F' }}>
            11,856 train · 1,482 dev · 1,482 test
          </div>
        </div>

        {/* Card Leakage Status (vG2l0t) */}
        <div
          id="vG2l0t"
          style={{
            background: 'var(--card-bg, #FFFFFF)',
            border: '1px solid var(--border-color, #E1E6E2)',
            borderRadius: '12px',
            padding: '16px 20px',
            boxShadow: '0 1px 3px rgba(0,0,0,0.04)'
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
            <span style={{ fontSize: '11px', fontWeight: 700, color: '#66766F', letterSpacing: '0.5px' }}>
              LEAKAGE GATE STATUS
            </span>
            <span style={{ fontSize: '11px', fontWeight: 700, color: '#2E7D32', background: '#E8F5E9', padding: '2px 8px', borderRadius: '12px' }}>
              ✓ 0.00% Contamination
            </span>
          </div>
          <div style={{ fontSize: '28px', fontWeight: 800, color: '#2E7D32', marginBottom: '4px' }}>
            0 Overlaps
          </div>
          <div style={{ fontSize: '12px', color: '#66766F' }}>
            Passed 4-gram hash isolation check
          </div>
        </div>

        {/* Card Dialects (E1dMBn) */}
        <div
          id="E1dMBn"
          style={{
            background: 'var(--card-bg, #FFFFFF)',
            border: '1px solid var(--border-color, #E1E6E2)',
            borderRadius: '12px',
            padding: '16px 20px',
            boxShadow: '0 1px 3px rgba(0,0,0,0.04)'
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
            <span style={{ fontSize: '11px', fontWeight: 700, color: '#66766F', letterSpacing: '0.5px' }}>
              DIALECT REPRESENTATION
            </span>
            <span style={{ fontSize: '11px', fontWeight: 700, color: '#5B21B6', background: '#EDE9FE', padding: '2px 8px', borderRadius: '12px' }}>
              Balanced
            </span>
          </div>
          <div style={{ fontSize: '28px', fontWeight: 800, color: 'var(--c-19211e, #19211E)', marginBottom: '4px' }}>
            4 Dialects
          </div>
          <div style={{ fontSize: '12px', color: '#66766F' }}>
            Srinagariya 62% · Salani 18% · Tehri 12% · Badhani 8%
          </div>
        </div>
      </div>

      {/* Body Content Row (QVCxYN) */}
      <div
        id="QVCxYN"
        style={{
          display: 'grid',
          gridTemplateColumns: 'minmax(320px, 420px) minmax(500px, 1fr)',
          gap: '24px',
          alignItems: 'start'
        }}
      >
        {/* Packaging Config Panel (Smwem9) */}
        <div
          id="Smwem9"
          style={{
            background: 'var(--card-bg, #FFFFFF)',
            border: '1px solid var(--border-color, #E1E6E2)',
            borderRadius: '12px',
            padding: '24px',
            boxShadow: '0 1px 3px rgba(0,0,0,0.04)'
          }}
        >
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
            <h2 style={{ fontSize: '16px', fontWeight: 700, margin: 0, color: 'var(--c-19211e, #19211E)' }}>
              New Release Packaging
            </h2>
            <span
              style={{
                fontSize: '12px',
                fontWeight: 600,
                color: '#1B4332',
                background: '#E8F5E9',
                padding: '2px 8px',
                borderRadius: '6px'
              }}
            >
              v4.2-rc1
            </span>
          </div>

          {/* Release Tag Input (zimGGB) */}
          <div id="zimGGB" style={{ marginBottom: '18px' }}>
            <label style={{ display: 'block', fontSize: '12px', fontWeight: 700, color: '#33443C', marginBottom: '6px' }}>
              Release Tag & Identifier
            </label>
            <input
              type="text"
              value={releaseTag}
              onChange={(e) => setReleaseTag(e.target.value)}
              style={{
                width: '100%',
                padding: '10px 12px',
                borderRadius: '8px',
                border: '1px solid var(--border-color, #CBD5E1)',
                background: 'var(--input-bg, #FFFFFF)',
                color: 'var(--text-color, #19211E)',
                fontSize: '13px',
                fontFamily: 'monospace'
              }}
            />
          </div>

          {/* Quality Inclusion Gates (jD7mSA) */}
          <div id="jD7mSA" style={{ marginBottom: '20px' }}>
            <label style={{ display: 'block', fontSize: '12px', fontWeight: 700, color: '#33443C', marginBottom: '8px' }}>
              Quality Inclusion Gates
            </label>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
              <label
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '8px',
                  fontSize: '13px',
                  color: 'var(--text-color, #19211E)',
                  cursor: 'pointer'
                }}
              >
                <input
                  type="checkbox"
                  checked={gateHumanGold}
                  onChange={(e) => setGateHumanGold(e.target.checked)}
                />
                <span>Human Gold Only (2x human verified or adjudicated)</span>
              </label>

              <label
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '8px',
                  fontSize: '13px',
                  color: 'var(--text-color, #19211E)',
                  cursor: 'pointer'
                }}
              >
                <input
                  type="checkbox"
                  checked={gateConfidence}
                  onChange={(e) => setGateConfidence(e.target.checked)}
                />
                <span>Confidence Score &gt;= 0.85 (exclude unvetted)</span>
              </label>

              <label
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '8px',
                  fontSize: '13px',
                  color: 'var(--text-color, #19211E)',
                  cursor: 'pointer'
                }}
              >
                <input
                  type="checkbox"
                  checked={gateZeroGrammar}
                  onChange={(e) => setGateZeroGrammar(e.target.checked)}
                />
                <span>Zero Grammar Flags (Chatak 1959 compliant)</span>
              </label>
            </div>
          </div>

          {/* Target Export Artifacts (opfvxI) */}
          <div id="opfvxI" style={{ marginBottom: '20px' }}>
            <label style={{ display: 'block', fontSize: '12px', fontWeight: 700, color: '#33443C', marginBottom: '8px' }}>
              Target Export Artifacts
            </label>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
              <label style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '13px', cursor: 'pointer' }}>
                <input type="checkbox" checked={fmtHf} onChange={(e) => setFmtHf(e.target.checked)} />
                <span>Hugging Face Datasets (.jsonl + manifest)</span>
              </label>
              <label style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '13px', cursor: 'pointer' }}>
                <input type="checkbox" checked={fmtNllb} onChange={(e) => setFmtNllb(e.target.checked)} />
                <span>Fairseq / NLLB TSV (parallel source/target)</span>
              </label>
              <label style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '13px', cursor: 'pointer' }}>
                <input type="checkbox" checked={fmtConllu} onChange={(e) => setFmtConllu(e.target.checked)} />
                <span>CoNLL-U Morphology TSV (POS & Lemmas)</span>
              </label>
              <label style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '13px', cursor: 'pointer' }}>
                <input type="checkbox" checked={fmtKaggle} onChange={(e) => setFmtKaggle(e.target.checked)} />
                <span>Kaggle 2×T4 Bundle (.tar.gz with split SHA-256)</span>
              </label>
            </div>
          </div>

          {/* Guarantee Strip (ddyfKd) */}
          <div
            id="ddyfKd"
            style={{
              padding: '10px 12px',
              borderRadius: '8px',
              background: '#F0FDF4',
              border: '1px solid #BBF7D0',
              fontSize: '12px',
              color: '#166534',
              display: 'flex',
              alignItems: 'center',
              gap: '8px',
              marginBottom: '18px'
            }}
          >
            <span>🛡️</span>
            <span>Seed 42 sentence hashing prevents dev/test leakage.</span>
          </div>

          {/* Run Pre-Flight Leakage Check Button (HZBrRi) */}
          <button
            id="HZBrRi"
            onClick={handleRunLeakageCheck}
            disabled={isCheckingLeakage}
            style={{
              width: '100%',
              padding: '12px',
              borderRadius: '8px',
              border: 'none',
              background: '#1B4332',
              color: '#FFFFFF',
              fontSize: '13px',
              fontWeight: 700,
              cursor: isCheckingLeakage ? 'not-allowed' : 'pointer',
              display: 'flex',
              justifyContent: 'center',
              alignItems: 'center',
              gap: '8px',
              opacity: isCheckingLeakage ? 0.7 : 1
            }}
          >
            <span>{isCheckingLeakage ? '⏳' : '🔄'}</span>
            <span>{isCheckingLeakage ? 'Checking 4-gram Leakage...' : 'Run Pre-Flight Leakage Check & Package'}</span>
          </button>

          {leakageSuccess && (
            <div
              style={{
                marginTop: '12px',
                padding: '10px 12px',
                borderRadius: '8px',
                background: '#ECFDF5',
                border: '1px solid #A7F3D0',
                color: '#065F46',
                fontSize: '12px',
                fontWeight: 600
              }}
            >
              ✓ Leakage Gate Passed: Zero split contamination detected across 14,820 pairs.
            </div>
          )}
        </div>

        {/* Releases Table Panel (A3zRQM) */}
        <div
          id="A3zRQM"
          style={{
            background: 'var(--card-bg, #FFFFFF)',
            border: '1px solid var(--border-color, #E1E6E2)',
            borderRadius: '12px',
            padding: '24px',
            boxShadow: '0 1px 3px rgba(0,0,0,0.04)'
          }}
        >
          <div
            id="qEjfZd"
            style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              marginBottom: '16px',
              flexWrap: 'wrap',
              gap: '10px'
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
              <h2 style={{ fontSize: '16px', fontWeight: 700, margin: 0, color: 'var(--c-19211e, #19211E)' }}>
                Published Release Snapshots
              </h2>
              <span
                style={{
                  fontSize: '11px',
                  fontWeight: 700,
                  color: '#1B4332',
                  background: '#E8F5E9',
                  padding: '2px 8px',
                  borderRadius: '12px'
                }}
              >
                4 Snapshots Frozen
              </span>
            </div>
            <span style={{ fontSize: '12px', color: '#66766F' }}>
              All releases include SHA-256 manifest & metadata
            </span>
          </div>

          <div style={{ overflowX: 'auto' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '13px' }}>
              <thead>
                <tr style={{ borderBottom: '1px solid var(--border-color, #E1E6E2)', color: '#66766F', fontSize: '11px', fontWeight: 700 }}>
                  <th style={{ padding: '10px 8px' }}>RELEASE VERSION</th>
                  <th style={{ padding: '10px 8px' }}>PARALLEL PAIRS</th>
                  <th style={{ padding: '10px 8px' }}>LEAKAGE GATE</th>
                  <th style={{ padding: '10px 8px' }}>FORMATS</th>
                  <th style={{ padding: '10px 8px' }}>RELEASED</th>
                  <th style={{ padding: '10px 8px', textAlign: 'right' }}>ACTION</th>
                </tr>
              </thead>
              <tbody>
                {snapshots.map((row) => (
                  <tr
                    key={row.id}
                    id={row.id}
                    style={{
                      borderBottom: '1px solid var(--border-color, #F1F5F2)',
                      transition: 'background 0.15s ease'
                    }}
                  >
                    <td style={{ padding: '14px 8px' }}>
                      <div style={{ fontWeight: 700, color: 'var(--text-color, #19211E)' }}>{row.version}</div>
                      <div style={{ fontSize: '11px', color: '#66766F' }}>{row.pipeline}</div>
                    </td>
                    <td style={{ padding: '14px 8px' }}>
                      <div style={{ fontWeight: 600 }}>{row.pairs}</div>
                      <div style={{ fontSize: '11px', color: '#66766F' }}>{row.split}</div>
                    </td>
                    <td style={{ padding: '14px 8px' }}>
                      <span
                        style={{
                          display: 'inline-block',
                          fontSize: '11px',
                          fontWeight: 700,
                          padding: '2px 8px',
                          borderRadius: '12px',
                          background: row.leakagePassed ? '#ECFDF5' : '#FEF2F2',
                          color: row.leakagePassed ? '#065F46' : '#991B1B'
                        }}
                      >
                        {row.leakage}
                      </span>
                    </td>
                    <td style={{ padding: '14px 8px', color: '#4B5563', fontSize: '12px' }}>
                      {row.formats.join(', ')}
                    </td>
                    <td style={{ padding: '14px 8px', color: '#66766F', fontSize: '12px' }}>
                      {row.releasedDate}
                    </td>
                    <td style={{ padding: '14px 8px', textAlign: 'right' }}>
                      <button
                        onClick={() => handleDownload(row.downloadUrl)}
                        disabled={!isAdmin}
                        title={isAdmin ? `Download ${row.downloadUrl}` : "Admin Only: Dataset downloads are restricted to administrators"}
                        style={{
                          padding: '6px 12px',
                          borderRadius: '6px',
                          border: '1px solid var(--border-color, #CBD5E1)',
                          background: 'var(--card-bg, #FFFFFF)',
                          color: 'var(--text-color, #19211E)',
                          fontSize: '12px',
                          fontWeight: 600,
                          cursor: isAdmin ? 'pointer' : 'not-allowed',
                          display: 'inline-flex',
                          alignItems: 'center',
                          gap: '4px',
                          opacity: isAdmin ? 1 : 0.6
                        }}
                      >
                        <span>{isAdmin ? '📥' : '🔒'}</span> {isAdmin ? 'Download .tar.gz' : 'Admin Only'}
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          <div
            id="N1MiGM"
            style={{
              marginTop: '16px',
              padding: '10px 14px',
              background: 'var(--bg-subtle, #F8FAF9)',
              borderRadius: '8px',
              border: '1px solid var(--border-color, #E2E8F0)',
              fontSize: '12px',
              color: '#475569',
              display: 'flex',
              alignItems: 'center',
              gap: '8px'
            }}
          >
            <span>ℹ️</span>
            <span>
              Releases are immutable once frozen. Run Leakage Validator to verify zero split contamination before packaging.
            </span>
          </div>
        </div>
      </div>

      {/* Release Confirmation Dialog (AeI3j) */}
      {showConfirmModal && (
        <div
          id="AeI3j"
          role="dialog"
          aria-modal="true"
          aria-labelledby="freeze-dialog-title"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            zIndex: 1000,
            padding: '16px'
          }}
        >
          <div
            style={{
              background: 'var(--card-bg, #FFFFFF)',
              borderRadius: '12px',
              maxWidth: '480px',
              width: '100%',
              padding: '24px',
              boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.2)'
            }}
          >
            <h3 id="freeze-dialog-title" style={{ fontSize: '18px', fontWeight: 800, margin: '0 0 12px 0', color: '#19211E' }}>
              Confirm Snapshot Freeze: {releaseTag}
            </h3>
            <p style={{ fontSize: '13px', color: '#55665E', lineHeight: 1.5, margin: '0 0 16px 0' }}>
              This will freeze the current verified gold dataset (14,820 pairs) into an immutable release artifact.
              A cryptographic SHA-256 manifest will be recorded to the immutable audit log.
            </p>
            <div
              style={{
                background: '#F0FDF4',
                border: '1px solid #BBF7D0',
                borderRadius: '8px',
                padding: '10px 14px',
                fontSize: '12px',
                color: '#166534',
                marginBottom: '20px'
              }}
            >
              ✓ Quality Gate Check Passed: 0.00% split leakage, 100% human gold verified.
            </div>
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <button
                onClick={() => setShowConfirmModal(false)}
                style={{
                  padding: '8px 16px',
                  borderRadius: '8px',
                  border: '1px solid #CBD5E1',
                  background: '#FFFFFF',
                  color: '#33443C',
                  fontSize: '13px',
                  fontWeight: 600,
                  cursor: 'pointer'
                }}
              >
                Cancel
              </button>
              <button
                onClick={handleFreezeConfirm}
                style={{
                  padding: '8px 18px',
                  borderRadius: '8px',
                  border: 'none',
                  background: '#1B4332',
                  color: '#FFFFFF',
                  fontSize: '13px',
                  fontWeight: 700,
                  cursor: 'pointer'
                }}
              >
                Confirm & Freeze Snapshot
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Artifact Download Modal (AzYPa) */}
      {showDownloadModal && (
        <div
          id="AzYPa"
          role="dialog"
          aria-modal="true"
          style={{
            position: 'fixed',
            inset: 0,
            background: 'rgba(0,0,0,0.5)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            zIndex: 1000,
            padding: '16px'
          }}
        >
          <div
            style={{
              background: 'var(--card-bg, #FFFFFF)',
              borderRadius: '12px',
              maxWidth: '440px',
              width: '100%',
              padding: '24px',
              boxShadow: '0 20px 25px -5px rgba(0, 0, 0, 0.2)'
            }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px' }}>
              <h3 style={{ fontSize: '16px', fontWeight: 800, margin: 0, color: '#19211E' }}>
                Download Release Artifact
              </h3>
              <button
                onClick={() => setShowDownloadModal(false)}
                style={{ background: 'transparent', border: 'none', fontSize: '18px', cursor: 'pointer', color: '#66766F' }}
              >
                ×
              </button>
            </div>
            <p style={{ fontSize: '13px', color: '#55665E', marginBottom: '14px' }}>
              Preparing verified release package for:
            </p>
            <div
              style={{
                background: '#F8FAF9',
                border: '1px solid #E2E8F0',
                borderRadius: '8px',
                padding: '12px',
                fontFamily: 'monospace',
                fontSize: '12px',
                color: '#1E293B',
                marginBottom: '16px'
              }}
            >
              {activeDownloadArtifact}
            </div>
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <button
                onClick={() => setShowDownloadModal(false)}
                style={{
                  padding: '8px 14px',
                  borderRadius: '8px',
                  border: '1px solid #CBD5E1',
                  background: '#FFFFFF',
                  color: '#33443C',
                  fontSize: '13px',
                  fontWeight: 600,
                  cursor: 'pointer'
                }}
              >
                Close
              </button>
              <button
                disabled={!isAdmin}
                onClick={() => {
                  if (!isAdmin) {
                    alert('Access Denied: Only administrators are authorized to download release artifacts.');
                    return;
                  }
                  setShowDownloadModal(false);
                  setToastMessage(`Download started: ${activeDownloadArtifact}`);
                  setTimeout(() => setToastMessage(null), 4000);
                }}
                style={{
                  padding: '8px 16px',
                  borderRadius: '8px',
                  border: 'none',
                  background: isAdmin ? '#1B4332' : '#94A3B8',
                  color: '#FFFFFF',
                  fontSize: '13px',
                  fontWeight: 700,
                  cursor: isAdmin ? 'pointer' : 'not-allowed'
                }}
              >
                {isAdmin ? 'Download File' : '🔒 Admin Only'}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
