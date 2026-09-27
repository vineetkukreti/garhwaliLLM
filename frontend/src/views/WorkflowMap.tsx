import React from 'react';
import { Route } from '../types';

interface WorkflowMapProps {
  onNavigate: (route: Route) => void;
}

export const WorkflowMap: React.FC<WorkflowMapProps> = ({ onNavigate }) => {
  return (
    <div className="view-container animate-fade-in" style={{ padding: '24px 32px', maxWidth: '1440px', margin: '0 auto' }}>
      {/* Header */}
      <div style={{ marginBottom: '32px', borderBottom: '1px solid var(--border)', paddingBottom: '24px' }}>
        <div style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: '8px',
          padding: '4px 12px',
          borderRadius: '999px',
          background: 'rgba(16, 185, 129, 0.1)',
          color: '#10b981',
          fontSize: '12px',
          fontWeight: 600,
          textTransform: 'uppercase',
          letterSpacing: '0.05em',
          marginBottom: '12px'
        }}>
          <span>✦</span> START HERE · THE KAFAL AI LIFECYCLE
        </div>
        <h1 style={{ fontSize: '28px', fontWeight: 800, color: 'var(--text-main)', margin: '0 0 8px 0', letterSpacing: '-0.02em' }}>
          The 5-Stage Lifecycle of Garhwali MT
        </h1>
        <p style={{ fontSize: '15px', color: 'var(--text-muted)', margin: 0, maxWidth: '820px', lineHeight: '1.6' }}>
          Every screen in Kafal AI maps directly to an audited stage in the data lifecycle. Data enters through field extraction, gets scrutinized by bilingual native speakers, undergoes double-blind verification, passes strict Chatak 1959 quality gates, and feeds the fine-tuned foundation model.
        </p>
      </div>

      {/* 5 Stages Flow */}
      <div style={{ marginBottom: '40px' }}>
        <div style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '16px' }}>
          Core Production Pipeline (Stages 1 – 5)
        </div>
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))',
          gap: '16px',
          position: 'relative'
        }}>
          {/* Stage 1 */}
          <div className="card" style={{ padding: '20px', borderTop: '4px solid #3b82f6', display: 'flex', flexDirection: 'column' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px' }}>
              <span style={{ fontSize: '11px', fontWeight: 700, background: 'rgba(59, 130, 246, 0.15)', color: '#3b82f6', padding: '2px 8px', borderRadius: '4px' }}>
                STAGE 1
              </span>
              <span style={{ fontSize: '12px', color: 'var(--text-muted)' }}>Input: Raw text/audio</span>
            </div>
            <h3 style={{ fontSize: '17px', fontWeight: 700, margin: '0 0 8px 0', color: 'var(--text-main)' }}>Collect & Intake</h3>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', lineHeight: '1.5', flexGrow: 1, margin: '0 0 16px 0' }}>
              Raw field notes, elder oral recordings, community contributions, and historical manuscript scans are ingested, parsed, and tokenized into candidate sentence pairs.
            </p>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', borderTop: '1px solid var(--border)', paddingTop: '12px' }}>
              <button
                onClick={() => onNavigate('import')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                06 · Import Data Wizard →
              </button>
              <button
                onClick={() => onNavigate('annotate')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                09 · Annotation Studio (Live) →
              </button>
            </div>
          </div>

          {/* Stage 2 */}
          <div className="card" style={{ padding: '20px', borderTop: '4px solid #f59e0b', display: 'flex', flexDirection: 'column' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px' }}>
              <span style={{ fontSize: '11px', fontWeight: 700, background: 'rgba(245, 158, 11, 0.15)', color: '#f59e0b', padding: '2px 8px', borderRadius: '4px' }}>
                STAGE 2
              </span>
              <span style={{ fontSize: '12px', color: 'var(--text-muted)' }}>1st-Pass Review</span>
            </div>
            <h3 style={{ fontSize: '17px', fontWeight: 700, margin: '0 0 8px 0', color: 'var(--text-main)' }}>Linguistic Review</h3>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', lineHeight: '1.5', flexGrow: 1, margin: '0 0 16px 0' }}>
              Bilingual native reviewers verify semantic equivalence, enforce Srinagariya/Tehri morphological paradigms, and filter out Hindi syntactic leakage.
            </p>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', borderTop: '1px solid var(--border)', paddingTop: '12px' }}>
              <button
                onClick={() => onNavigate('queue')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                11 · My Review Queue (8) →
              </button>
              <button
                onClick={() => onNavigate('review')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                14 · Decision Desk & Fixes →
              </button>
              <button
                onClick={() => onNavigate('grammar')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                19 · Grammar Rules & Probes →
              </button>
            </div>
          </div>

          {/* Stage 3 */}
          <div className="card" style={{ padding: '20px', borderTop: '4px solid #8b5cf6', display: 'flex', flexDirection: 'column' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px' }}>
              <span style={{ fontSize: '11px', fontWeight: 700, background: 'rgba(139, 92, 246, 0.15)', color: '#8b5cf6', padding: '2px 8px', borderRadius: '4px' }}>
                STAGE 3
              </span>
              <span style={{ fontSize: '12px', color: 'var(--text-muted)' }}>2nd-Pass Blind</span>
            </div>
            <h3 style={{ fontSize: '17px', fontWeight: 700, margin: '0 0 8px 0', color: 'var(--text-main)' }}>Double-Blind & Vetting</h3>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', lineHeight: '1.5', flexGrow: 1, margin: '0 0 16px 0' }}>
              An independent second reviewer audits the text with masked identity and prior decisions. Disagreements trigger formal arbitration at the Adjudication Desk.
            </p>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', borderTop: '1px solid var(--border)', paddingTop: '12px' }}>
              <button
                onClick={() => onNavigate('blind')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                15 · Blind Second Review (3) →
              </button>
              <button
                onClick={() => onNavigate('adjudication')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                16 · Adjudication Desk (2) →
              </button>
            </div>
          </div>

          {/* Stage 4 */}
          <div className="card" style={{ padding: '20px', borderTop: '4px solid #10b981', display: 'flex', flexDirection: 'column' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px' }}>
              <span style={{ fontSize: '11px', fontWeight: 700, background: 'rgba(16, 185, 129, 0.15)', color: '#10b981', padding: '2px 8px', borderRadius: '4px' }}>
                STAGE 4
              </span>
              <span style={{ fontSize: '12px', color: 'var(--text-muted)' }}>Cryptographic Lock</span>
            </div>
            <h3 style={{ fontSize: '17px', fontWeight: 700, margin: '0 0 8px 0', color: 'var(--text-main)' }}>Quality Gates & Release</h3>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', lineHeight: '1.5', flexGrow: 1, margin: '0 0 16px 0' }}>
              Rigorous gates enforce 0% train/val/test data leakage, 95%+ double-review consensus, and Chatak orthography before generating signed Hugging Face & Kaggle bundles.
            </p>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', borderTop: '1px solid var(--border)', paddingTop: '12px' }}>
              <button
                onClick={() => onNavigate('release')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                28 · Quality Gates & Checklist →
              </button>
              <button
                onClick={() => onNavigate('export')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                41 · Dataset Publishing Pipeline →
              </button>
              <button
                onClick={() => onNavigate('audit')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                32 · Cryptographic Audit Trail →
              </button>
            </div>
          </div>

          {/* Stage 5 */}
          <div className="card" style={{ padding: '20px', borderTop: '4px solid #ec4899', display: 'flex', flexDirection: 'column' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px' }}>
              <span style={{ fontSize: '11px', fontWeight: 700, background: 'rgba(236, 72, 153, 0.15)', color: '#ec4899', padding: '2px 8px', borderRadius: '4px' }}>
                STAGE 5
              </span>
              <span style={{ fontSize: '12px', color: 'var(--text-muted)' }}>Serving & Telemetry</span>
            </div>
            <h3 style={{ fontSize: '17px', fontWeight: 700, margin: '0 0 8px 0', color: 'var(--text-main)' }}>Model Evaluation & Test</h3>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', lineHeight: '1.5', flexGrow: 1, margin: '0 0 16px 0' }}>
              Fine-tuned mT5 checkpoints undergo live multi-model duels, latency profiling, and evaluation across 27 synthetic and dialectal diagnostic challenge sets.
            </p>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', borderTop: '1px solid var(--border)', paddingTop: '12px' }}>
              <button
                onClick={() => onNavigate('playground')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                23 · Model Playground & TTS →
              </button>
              <button
                onClick={() => onNavigate('benchmark')}
                style={{ textAlign: 'left', background: 'var(--bg-subtle)', border: '1px solid var(--border)', padding: '8px 12px', borderRadius: '6px', fontSize: '12px', fontWeight: 600, color: 'var(--text-main)', cursor: 'pointer' }}
              >
                25 · Compare Checkpoints (v1–v4) →
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Closed-Loop Feedback Banner */}
      <div style={{
        background: 'linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(59, 130, 246, 0.08) 100%)',
        border: '1px solid rgba(16, 185, 129, 0.25)',
        borderRadius: '12px',
        padding: '24px',
        marginBottom: '40px',
        display: 'flex',
        alignItems: 'center',
        gap: '20px'
      }}>
        <div style={{
          width: '52px',
          height: '52px',
          borderRadius: '50%',
          background: 'var(--color-primary-pine, #1F4D36)',
          color: '#fff',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontSize: '24px',
          flexShrink: 0
        }}>
          ↻
        </div>
        <div>
          <h4 style={{ fontSize: '16px', fontWeight: 700, margin: '0 0 6px 0', color: 'var(--text-main)' }}>
            The Self-Correcting Feedback Loop
          </h4>
          <p style={{ fontSize: '13.5px', color: 'var(--text-muted)', margin: 0, lineHeight: '1.6' }}>
            When a wrong translation is caught in the <strong>Model Playground</strong>, a single click converts it into an intake task in the <strong>Annotation Studio</strong>. When a diagnostic benchmark fails, a targeted rule is authored in the <strong>Grammar Studio</strong>. When two reviewers disagree, the case is routed directly to the <strong>Adjudication Desk</strong>, continuously lifting the model's chrF++ ceiling.
          </p>
        </div>
      </div>

      {/* 4 Participant Roles */}
      <div style={{ marginBottom: '40px' }}>
        <div style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '16px' }}>
          Role-Based Governance
        </div>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '16px' }}>
          <div className="card" style={{ padding: '16px 20px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '8px' }}>
              <div style={{ width: '36px', height: '36px', borderRadius: '8px', background: 'rgba(59, 130, 246, 0.1)', color: '#3b82f6', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 700 }}>✎</div>
              <div>
                <strong style={{ fontSize: '14px', color: 'var(--text-main)' }}>Annotator / Contributor</strong>
                <div style={{ fontSize: '11px', color: 'var(--text-muted)' }}>Daily quota: 50 sentence pairs</div>
              </div>
            </div>
            <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: 0, lineHeight: '1.5' }}>
              Submits authentic Garhwali phrases, aligns Hindi seeds, and records audio pronunciations.
            </p>
          </div>

          <div className="card" style={{ padding: '16px 20px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '8px' }}>
              <div style={{ width: '36px', height: '36px', borderRadius: '8px', background: 'rgba(245, 158, 11, 0.1)', color: '#f59e0b', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 700 }}>≡</div>
              <div>
                <strong style={{ fontSize: '14px', color: 'var(--text-main)' }}>Linguistic Reviewer</strong>
                <div style={{ fontSize: '11px', color: 'var(--text-muted)' }}>First-pass & double-blind verification</div>
              </div>
            </div>
            <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: 0, lineHeight: '1.5' }}>
              Vets dialect fidelity, rectifies postposition usage (मा, कु, तैं), and flags Hindi borrowing.
            </p>
          </div>

          <div className="card" style={{ padding: '16px 20px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '8px' }}>
              <div style={{ width: '36px', height: '36px', borderRadius: '8px', background: 'rgba(139, 92, 246, 0.1)', color: '#8b5cf6', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 700 }}>⚖</div>
              <div>
                <strong style={{ fontSize: '14px', color: 'var(--text-main)' }}>Adjudicator</strong>
                <div style={{ fontSize: '11px', color: 'var(--text-muted)' }}>Authoritative conflict resolution</div>
              </div>
            </div>
            <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: 0, lineHeight: '1.5' }}>
              Resolves split decisions between Reviewer 1 and Reviewer 2, producing verified Gold records.
            </p>
          </div>

          <div className="card" style={{ padding: '16px 20px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '8px' }}>
              <div style={{ width: '36px', height: '36px', borderRadius: '8px', background: 'rgba(239, 68, 68, 0.1)', color: '#ef4444', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 700 }}>🛡</div>
              <div>
                <strong style={{ fontSize: '14px', color: 'var(--text-main)' }}>Lead / Release Manager</strong>
                <div style={{ fontSize: '11px', color: 'var(--text-muted)' }}>Infrastructure & model release</div>
              </div>
            </div>
            <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: 0, lineHeight: '1.5' }}>
              Monitors quality gates, trains checkpoints, triggers pre-flight leakage checks, and signs releases.
            </p>
          </div>
        </div>
      </div>

      {/* Frontiers & Specialized Centers */}
      <div>
        <div style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '16px' }}>
          Frontiers & Specialized Hubs
        </div>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: '20px' }}>
          <div className="card" style={{ padding: '20px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '10px' }}>
              <span style={{ fontSize: '18px' }}>✦</span>
              <h4 style={{ fontSize: '15px', fontWeight: 700, margin: 0, color: 'var(--text-main)' }}>Multimodal Studios & AI Copilot</h4>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', margin: '0 0 16px 0', lineHeight: '1.5' }}>
              Expanding beyond parallel text into Himalayan speech preservation, manuscript OCR, and copilot query assistance.
            </p>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
              <button onClick={() => onNavigate('copilot')} className="btn btn-secondary" style={{ fontSize: '12px' }}>45 · Copilot Desk</button>
              <button onClick={() => onNavigate('voice')} className="btn btn-secondary" style={{ fontSize: '12px' }}>46 · Voice & Folk Studio</button>
              <button onClick={() => onNavigate('vision')} className="btn btn-secondary" style={{ fontSize: '12px' }}>47 · Manuscript & OCR Lab</button>
            </div>
          </div>

          <div className="card" style={{ padding: '20px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '10px' }}>
              <span style={{ fontSize: '18px' }}>🌐</span>
              <h4 style={{ fontSize: '15px', fontWeight: 700, margin: 0, color: 'var(--text-main)' }}>Public Heritage Sanctuary</h4>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', margin: '0 0 16px 0', lineHeight: '1.5' }}>
              Open-access public portal, linguistic specifications, cultural manifesto, and public benchmark models.
            </p>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
              <button onClick={() => onNavigate('portal')} className="btn btn-secondary" style={{ fontSize: '12px' }}>01 · Public Landing</button>
              <button onClick={() => onNavigate('manifesto')} className="btn btn-secondary" style={{ fontSize: '12px' }}>50 · Cultural Manifesto</button>
              <button onClick={() => onNavigate('research')} className="btn btn-secondary" style={{ fontSize: '12px' }}>51 · Open Research</button>
              <button onClick={() => onNavigate('about')} className="btn btn-secondary" style={{ fontSize: '12px' }}>48 · About Researcher</button>
            </div>
          </div>

          <div className="card" style={{ padding: '20px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '10px' }}>
              <span style={{ fontSize: '18px' }}>⚙</span>
              <h4 style={{ fontSize: '15px', fontWeight: 700, margin: 0, color: 'var(--text-main)' }}>Governance & Interaction Auditing</h4>
            </div>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', margin: '0 0 16px 0', lineHeight: '1.5' }}>
              Multi-tenant workspace selector, 450-control event matrix, UX findings audit, and live modal/drawer gallery.
            </p>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
              <button onClick={() => onNavigate('workspaces')} className="btn btn-secondary" style={{ fontSize: '12px' }}>04 · Workspace Selector</button>
              <button onClick={() => onNavigate('matrix')} className="btn btn-secondary" style={{ fontSize: '12px' }}>39 · Event Matrix</button>
              <button onClick={() => onNavigate('ux-review')} className="btn btn-secondary" style={{ fontSize: '12px' }}>40 · 50 UX Findings</button>
              <button onClick={() => onNavigate('states')} className="btn btn-secondary" style={{ fontSize: '12px' }}>33–38 · UI States Gallery</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
