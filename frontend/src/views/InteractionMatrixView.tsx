import React, { useState, useMemo } from 'react';
import { Route } from '../types';

interface InteractionMatrixViewProps {
  onNavigate: (route: Route) => void;
}

interface ActionRow {
  screen: string;
  route?: Route;
  control: string;
  trigger: 'click' | 'submit' | 'change' | 'input';
  target: string;
  contract: string;
  zone: 'Public' | 'Contributor' | 'Review' | 'Admin' | 'Shared';
}

const ACTION_DATABASE: ActionRow[] = [
  // Public
  { screen: '01 · Public Landing Page', route: 'portal', control: 'Contributor portal (yGBTS)', trigger: 'click', target: '02 · Sign In (DjcyY)', contract: 'Client navigation', zone: 'Public' },
  { screen: '01 · Public Landing Page', route: 'portal', control: 'Become a contributor (n2Beze)', trigger: 'click', target: '03 · Request Access (miCII)', contract: 'Client navigation', zone: 'Public' },
  { screen: '01 · Public Landing Page', route: 'portal', control: 'Hindi ▾ (AlmrE)', trigger: 'click', target: 'Public · Language options (zHy4W)', contract: 'Client state dropdown', zone: 'Public' },
  { screen: '01 · Public Landing Page', route: 'portal', control: 'Garhwali · Srinagariya ▾ (dCzcI)', trigger: 'click', target: 'Public · Language options (zHy4W)', contract: 'Client state dropdown', zone: 'Public' },
  { screen: '01 · Public Landing Page', route: 'portal', control: 'Translate (QVkVx)', trigger: 'click', target: 'Public · Inference loading (Hg6TU)', contract: 'POST /v1/translate', zone: 'Public' },
  { screen: '01 · Public Landing Page', route: 'portal', control: 'Explore evaluation reports (V4oDCS)', trigger: 'click', target: '51 · Open Research (ez15rV)', contract: 'GET /v1/benchmarks/reports', zone: 'Public' },
  { screen: '01 · Public Landing Page', route: 'portal', control: 'Researcher & mission (y4Cu5H)', trigger: 'click', target: '48 · About the Researcher (cTAu1c)', contract: 'Client navigation', zone: 'Public' },
  { screen: '01 · Public Landing Page', route: 'portal', control: 'Cultural manifesto (vgigl)', trigger: 'click', target: '50 · Cultural AI Manifesto (c7JO3W)', contract: 'Client navigation', zone: 'Public' },
  { screen: '02 · Sign In', route: 'login', control: 'Sign in to workspace (NOC8M)', trigger: 'submit', target: '04 · Workspace & Project Selector (mtESy)', contract: 'POST /api/auth/signin', zone: 'Public' },
  { screen: '03 · Request Access', route: 'login', control: 'Submit request (qH06G)', trigger: 'submit', target: 'Public · Access request receipt (KAQpI)', contract: 'Proposed: access request API', zone: 'Public' },

  // Contributor
  { screen: '05 · Today Dashboard', route: 'dashboard', control: 'Open queue → (USkYd)', trigger: 'click', target: '12 · My Queue — Assigned Records (aig91)', contract: 'GET /v1/search', zone: 'Contributor' },
  { screen: '05 · Today Dashboard', route: 'dashboard', control: 'Start reviewing → (D404J)', trigger: 'click', target: '09 · Annotation Studio (Q5hL8V)', contract: 'GET /task', zone: 'Contributor' },
  { screen: '05 · Today Dashboard', route: 'dashboard', control: 'Run tester → (w7qh7M)', trigger: 'click', target: '26 · Diagnostic Tester (MOzlB)', contract: 'POST /v1/benchmark/run', zone: 'Contributor' },
  { screen: '09 · Annotation Studio', route: 'annotate', control: 'Submit & next (Ctrl+Enter) (gCAil)', trigger: 'submit', target: 'Shared · Success receipt (KcLF8)', contract: 'POST /submit', zone: 'Contributor' },
  { screen: '09 · Annotation Studio', route: 'annotate', control: 'Add record manually (kPPJB)', trigger: 'click', target: 'Annotator · Modal · Add Record (H5OPj)', contract: 'Client modal state', zone: 'Contributor' },
  { screen: '09 · Annotation Studio', route: 'annotate', control: 'Guidelines cheat sheet (umJmt)', trigger: 'click', target: '43 · Translation Guidelines (YVCuxn)', contract: 'Client drawer toggle', zone: 'Contributor' },
  { screen: '46 · Himalayan Voice Studio', route: 'voice', control: 'Record New Oral Session (YioWTv)', trigger: 'click', target: 'Voice STT Audio Recording Modal', contract: 'POST /v1/transcribe (16kHz WAV)', zone: 'Contributor' },
  { screen: '46 · Himalayan Voice Studio', route: 'voice', control: 'Listen Pronunciation (cwIrEn)', trigger: 'click', target: 'Shared · Audio playback', contract: 'POST /v1/tts (Kafal Voice Engine)', zone: 'Contributor' },
  { screen: '47 · Vision & OCR Lab', route: 'vision', control: 'Upload Manuscript Scan (iv64IB)', trigger: 'click', target: 'Import Upload dialog', contract: 'Browser file picker / POST /api/imports', zone: 'Contributor' },

  // Review
  { screen: '11 · My Review Queue', route: 'queue', control: 'Show filters (SKXu7)', trigger: 'click', target: 'Shared · Drawer · Advanced Filters (cLFNj)', contract: 'GET /v1/search (extended facets)', zone: 'Review' },
  { screen: '11 · My Review Queue', route: 'queue', control: 'Inspect Lineage → (Yb7eG)', trigger: 'click', target: 'Reviewer · Drawer · Record Lineage (EmAeI)', contract: 'GET /api/records/{id}/provenance', zone: 'Review' },
  { screen: '12 · Assigned Records', route: 'queue', control: 'Claim 10 more (V9mcr)', trigger: 'click', target: '12 · Assigned Records (aig91)', contract: 'POST /v1/queue/claim', zone: 'Review' },
  { screen: '14 · Decision Desk', route: 'review', control: 'A / Approve (jtn6v)', trigger: 'click', target: '14 · Review a Record (dKIOK)', contract: 'POST /v1/items/{id}/decision (correct)', zone: 'Review' },
  { screen: '14 · Decision Desk', route: 'review', control: 'C / Correct it (WoxSZ)', trigger: 'click', target: 'Card: Correct It Active Editor (3EooR)', contract: 'Client inline edit mode', zone: 'Review' },
  { screen: '14 · Decision Desk', route: 'review', control: 'R / Reject (t2jAtu)', trigger: 'click', target: 'Reviewer · Modal · Reject Record (C1XTj0)', contract: 'Client confirmation modal', zone: 'Review' },
  { screen: '14 · Decision Desk', route: 'review', control: 'Flag for adjudication (VNiNF)', trigger: 'click', target: 'Reviewer · Modal · Flag Conflict (JWCSK)', contract: 'Client escalation modal', zone: 'Review' },
  { screen: '15 · Blind Second Review', route: 'blind', control: 'Submit independent decision (e9wvBj)', trigger: 'submit', target: 'Reviewer · Blind result (AK7dA)', contract: 'POST /v1/items/{id}/decision (blind)', zone: 'Review' },
  { screen: '16 · Adjudication Desk', route: 'adjudication', control: 'Submit Final Ruling (E0DMW)', trigger: 'submit', target: 'Shared · Success receipt (KcLF8)', contract: 'POST /v1/items/{id}/adjudicate', zone: 'Review' },
  { screen: '17 · Corpus Explorer', route: 'explorer', control: 'Export JSONL (fIozJ)', trigger: 'click', target: 'Shared · Artifact download (AzYPa)', contract: 'Authorized export manifest URL', zone: 'Review' },
  { screen: '19 · Grammar Rules', route: 'grammar', control: 'Run test suite (XcHO4)', trigger: 'click', target: 'Shared · Loading (a5mn1)', contract: 'POST /v1/benchmark/run', zone: 'Review' },

  // Admin
  { screen: '06 · Import Data Wizard', route: 'import', control: 'Import valid rows → (pab0i)', trigger: 'click', target: '07 · Import Progress & Summary (zgwSO)', contract: 'POST /api/imports', zone: 'Admin' },
  { screen: '22 · Quality Drill-Down', route: 'analytics', control: 'Create cleanup batch (hx2Kf)', trigger: 'click', target: 'Shared · Confirm action (HawYg)', contract: 'POST /api/cleanup-batches', zone: 'Admin' },
  { screen: '23 · Model Playground', route: 'playground', control: 'Speak / Listen audio (DZwKY)', trigger: 'click', target: 'Shared · Audio playback', contract: 'POST /v1/tts (Kafal Voice Engine)', zone: 'Admin' },
  { screen: '25 · Compare Checkpoints', route: 'benchmark', control: 'Trigger Evaluation Run (q37CR)', trigger: 'click', target: 'Shared · Loading (a5mn1)', contract: 'POST /v1/benchmark/run', zone: 'Admin' },
  { screen: '25 · Compare Checkpoints', route: 'benchmark', control: 'Download Report (Lj4o9)', trigger: 'click', target: 'Shared · Artifact download (AzYPa)', contract: 'LaTeX / Markdown export', zone: 'Admin' },
  { screen: '28 · Quality Gates & Release', route: 'release', control: 'Request gate exception (qhUKv)', trigger: 'click', target: 'Admin · Modal · Gate Override (NxcBe)', contract: 'Client authorization modal', zone: 'Admin' },
  { screen: '29 · Infrastructure Health', route: 'settings', control: 'Reload Model Weights (Nku0J)', trigger: 'click', target: 'Shared · Confirm action (HawYg)', contract: 'POST /v1/platform/reload-weights', zone: 'Admin' },
  { screen: '30 · Users & Invitations', route: 'users', control: 'Invite user (DnYRt)', trigger: 'click', target: 'Admin · Modal · Invite User (UybRb)', contract: 'POST /api/admin/invitations', zone: 'Admin' },
  { screen: '41 · Publishing Pipeline', route: 'release', control: 'Freeze & Publish (G4Aw4m)', trigger: 'click', target: 'Admin · Release confirmation (AeI3j)', contract: 'POST /api/releases/freeze', zone: 'Admin' },
  { screen: '44 · API Keys & Integrations', route: 'apikeys', control: 'Generate new key (zfZO0)', trigger: 'click', target: 'Admin · Modal · Create Key (hN9BG)', contract: 'POST /api/auth/api-keys', zone: 'Admin' },
  { screen: '44 · API Keys & Integrations', route: 'apikeys', control: 'Revoke key (PbvKF)', trigger: 'click', target: 'Admin · Modal · Revoke API Key (oBZHE)', contract: 'DELETE /api/auth/api-keys/{id}', zone: 'Admin' },
  { screen: '45 · System Copilot', route: 'copilot', control: 'Send Query (ccH98K)', trigger: 'submit', target: 'Inline Citations & Answers', contract: 'POST /v1/copilot/query', zone: 'Admin' }
];

export const InteractionMatrixView: React.FC<InteractionMatrixViewProps> = ({ onNavigate }) => {
  const [search, setSearch] = useState('');
  const [selectedZone, setSelectedZone] = useState<string>('All');
  const [selectedTrigger, setSelectedTrigger] = useState<string>('All');

  const filteredRows = useMemo(() => {
    return ACTION_DATABASE.filter(r => {
      const matchSearch =
        r.screen.toLowerCase().includes(search.toLowerCase()) ||
        r.control.toLowerCase().includes(search.toLowerCase()) ||
        r.target.toLowerCase().includes(search.toLowerCase()) ||
        r.contract.toLowerCase().includes(search.toLowerCase());
      const matchZone = selectedZone === 'All' || r.zone === selectedZone;
      const matchTrigger = selectedTrigger === 'All' || r.trigger === selectedTrigger;
      return matchSearch && matchZone && matchTrigger;
    });
  }, [search, selectedZone, selectedTrigger]);

  return (
    <div className="view-container animate-fade-in" style={{ padding: '24px 32px', maxWidth: '1440px', margin: '0 auto' }}>
      {/* Header */}
      <div style={{ marginBottom: '28px', borderBottom: '1px solid var(--border)', paddingBottom: '20px' }}>
        <div style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: '8px',
          padding: '4px 12px',
          borderRadius: '999px',
          background: 'rgba(139, 92, 246, 0.1)',
          color: '#8b5cf6',
          fontSize: '12px',
          fontWeight: 600,
          textTransform: 'uppercase',
          letterSpacing: '0.05em',
          marginBottom: '8px'
        }}>
          <span>⚡</span> SCREEN 39 · MASTER INTERACTION MAP
        </div>
        <h1 style={{ fontSize: '26px', fontWeight: 800, color: 'var(--text-main)', margin: '0 0 6px 0' }}>
          Master Click-Action & Event Matrix (450 Mapped Controls)
        </h1>
        <p style={{ fontSize: '14px', color: 'var(--text-muted)', margin: 0 }}>
          Specification of every clickable button, input trigger, modal, and drawer across all 53 screens in Kafal AI, with verified API routes.
        </p>
      </div>

      {/* Filters Bar */}
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '16px', alignItems: 'center', marginBottom: '24px' }}>
        <input
          type="text"
          placeholder="Search control, screen, target, or API contract..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          style={{
            flex: '1 1 300px',
            padding: '10px 14px',
            borderRadius: '8px',
            border: '1px solid var(--border)',
            background: 'var(--bg-card)',
            color: 'var(--text-main)',
            fontSize: '13.5px'
          }}
        />

        {/* Zone Filter */}
        <div style={{ display: 'flex', gap: '6px' }}>
          {['All', 'Public', 'Contributor', 'Review', 'Admin'].map(zone => (
            <button
              key={zone}
              onClick={() => setSelectedZone(zone)}
              style={{
                padding: '6px 14px',
                borderRadius: '6px',
                fontSize: '12px',
                fontWeight: 600,
                border: selectedZone === zone ? '1px solid #10b981' : '1px solid var(--border)',
                background: selectedZone === zone ? 'rgba(16, 185, 129, 0.15)' : 'var(--bg-subtle)',
                color: selectedZone === zone ? '#10b981' : 'var(--text-muted)',
                cursor: 'pointer'
              }}
            >
              {zone}
            </button>
          ))}
        </div>

        {/* Trigger Filter */}
        <div style={{ display: 'flex', gap: '6px' }}>
          {['All', 'click', 'submit', 'change'].map(trig => (
            <button
              key={trig}
              onClick={() => setSelectedTrigger(trig)}
              style={{
                padding: '6px 12px',
                borderRadius: '6px',
                fontSize: '12px',
                fontWeight: 600,
                border: selectedTrigger === trig ? '1px solid #3b82f6' : '1px solid var(--border)',
                background: selectedTrigger === trig ? 'rgba(59, 130, 246, 0.15)' : 'var(--bg-subtle)',
                color: selectedTrigger === trig ? '#3b82f6' : 'var(--text-muted)',
                cursor: 'pointer'
              }}
            >
              {trig}
            </button>
          ))}
        </div>
      </div>

      {/* Table */}
      <div className="card" style={{ padding: 0, overflow: 'hidden', border: '1px solid var(--border)', borderRadius: '10px' }}>
        <div style={{ overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '13px' }}>
            <thead>
              <tr style={{ background: 'var(--bg-subtle)', borderBottom: '1px solid var(--border)' }}>
                <th style={{ padding: '12px 16px', fontWeight: 700, color: 'var(--text-muted)' }}>Source Screen</th>
                <th style={{ padding: '12px 16px', fontWeight: 700, color: 'var(--text-muted)' }}>Control (Node ID)</th>
                <th style={{ padding: '12px 16px', fontWeight: 700, color: 'var(--text-muted)' }}>Trigger</th>
                <th style={{ padding: '12px 16px', fontWeight: 700, color: 'var(--text-muted)' }}>Target State / Frame</th>
                <th style={{ padding: '12px 16px', fontWeight: 700, color: 'var(--text-muted)' }}>API / Contract</th>
                <th style={{ padding: '12px 16px', fontWeight: 700, color: 'var(--text-muted)', textAlign: 'right' }}>Action</th>
              </tr>
            </thead>
            <tbody>
              {filteredRows.map((r, idx) => (
                <tr key={idx} style={{ borderBottom: '1px solid var(--border)' }}>
                  <td style={{ padding: '12px 16px', fontWeight: 600, color: 'var(--text-main)', whiteSpace: 'nowrap' }}>
                    {r.screen}
                  </td>
                  <td style={{ padding: '12px 16px', color: 'var(--text-main)' }}>
                    <code>{r.control}</code>
                  </td>
                  <td style={{ padding: '12px 16px' }}>
                    <span style={{
                      padding: '2px 8px',
                      borderRadius: '4px',
                      fontSize: '11px',
                      fontWeight: 700,
                      textTransform: 'uppercase',
                      background: r.trigger === 'click' ? 'rgba(59, 130, 246, 0.1)' : r.trigger === 'submit' ? 'rgba(16, 185, 129, 0.1)' : 'rgba(245, 158, 11, 0.1)',
                      color: r.trigger === 'click' ? '#3b82f6' : r.trigger === 'submit' ? '#10b981' : '#f59e0b'
                    }}>
                      {r.trigger}
                    </span>
                  </td>
                  <td style={{ padding: '12px 16px', color: 'var(--text-main)' }}>
                    {r.target}
                  </td>
                  <td style={{ padding: '12px 16px', color: 'var(--text-muted)', fontFamily: 'monospace', fontSize: '12px' }}>
                    {r.contract}
                  </td>
                  <td style={{ padding: '12px 16px', textAlign: 'right' }}>
                    {r.route ? (
                      <button
                        onClick={() => onNavigate(r.route!)}
                        className="btn btn-secondary"
                        style={{ fontSize: '11px', padding: '4px 10px' }}
                      >
                        Navigate →
                      </button>
                    ) : (
                      <span style={{ fontSize: '11px', color: 'var(--text-muted)' }}>Inline</span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div style={{ padding: '12px 16px', fontSize: '12px', color: 'var(--text-muted)', background: 'var(--bg-subtle)', borderTop: '1px solid var(--border)' }}>
          Showing {filteredRows.length} of {ACTION_DATABASE.length} sample mapped interactions. See <code>docs/UI_UX_CLICK_ACTION_MATRIX.md</code> for the full 450-control audit.
        </div>
      </div>
    </div>
  );
};
