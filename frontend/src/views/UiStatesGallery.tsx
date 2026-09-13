import React, { useState } from 'react';
import { Route } from '../types';

interface UiStatesGalleryProps {
  onNavigate: (route: Route) => void;
}

export const UiStatesGallery: React.FC<UiStatesGalleryProps> = ({ onNavigate }) => {
  const [activeTab, setActiveTab] = useState<'modals' | 'drawers' | 'toasts' | 'reactions'>('modals');
  const [activeModal, setActiveModal] = useState<string | null>(null);
  const [activeDrawer, setActiveDrawer] = useState<string | null>(null);
  const [activeToast, setActiveToast] = useState<string | null>(null);
  const [confirmInput, setConfirmInput] = useState('');

  const triggerToast = (msg: string) => {
    setActiveToast(msg);
    setTimeout(() => setActiveToast(null), 3500);
  };

  return (
    <div className="view-container animate-fade-in" style={{ padding: '24px 32px', maxWidth: '1440px', margin: '0 auto' }}>
      {/* Floating Toast Simulator */}
      {activeToast && (
        <div style={{
          position: 'fixed',
          bottom: '30px',
          right: '30px',
          background: 'var(--bg-card)',
          border: '1px solid var(--border)',
          boxShadow: '0 10px 25px rgba(0,0,0,0.2)',
          padding: '14px 20px',
          borderRadius: '10px',
          display: 'flex',
          alignItems: 'center',
          gap: '12px',
          zIndex: 2000,
          animation: 'slideUp 0.3s ease-out'
        }}>
          <span style={{ fontSize: '18px' }}>🔔</span>
          <div style={{ fontSize: '13.5px', color: 'var(--text-main)', fontWeight: 600 }}>{activeToast}</div>
          <button
            onClick={() => setActiveToast(null)}
            style={{ background: 'transparent', border: 'none', color: 'var(--text-muted)', cursor: 'pointer', marginLeft: '8px', fontSize: '16px' }}
          >
            ×
          </button>
        </div>
      )}

      {/* Header */}
      <div style={{ marginBottom: '28px', borderBottom: '1px solid var(--border)', paddingBottom: '20px' }}>
        <div style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: '8px',
          padding: '4px 12px',
          borderRadius: '999px',
          background: 'rgba(236, 72, 153, 0.1)',
          color: '#ec4899',
          fontSize: '12px',
          fontWeight: 600,
          textTransform: 'uppercase',
          letterSpacing: '0.05em',
          marginBottom: '8px'
        }}>
          <span>❖</span> SCREENS 33–38 · UI STATES & POPUPS
        </div>
        <h1 style={{ fontSize: '26px', fontWeight: 800, color: 'var(--text-main)', margin: '0 0 6px 0' }}>
          Interactive UI States, Modals & Drawers Gallery
        </h1>
        <p style={{ fontSize: '14px', color: 'var(--text-muted)', margin: 0 }}>
          Live test bench for all 15A–15F popups, slide-out inspectors, empty queues, loading shimmers, and confirmation safeguards.
        </p>
      </div>

      {/* Tab Navigation */}
      <div style={{ display: 'flex', gap: '8px', marginBottom: '28px', borderBottom: '1px solid var(--border)', paddingBottom: '12px' }}>
        {[
          { id: 'modals', label: '33 · Modals & Dialogs (15A)' },
          { id: 'drawers', label: '34 · Drawers & Inspectors (15B)' },
          { id: 'toasts', label: '35 · Toasts & Empty States (15C)' },
          { id: 'reactions', label: '36-38 · Review & Import States (15D-15F)' }
        ].map(t => (
          <button
            key={t.id}
            onClick={() => setActiveTab(t.id as any)}
            style={{
              padding: '8px 16px',
              borderRadius: '6px',
              fontSize: '13px',
              fontWeight: 600,
              border: activeTab === t.id ? '1px solid #10b981' : '1px solid transparent',
              background: activeTab === t.id ? 'rgba(16, 185, 129, 0.15)' : 'transparent',
              color: activeTab === t.id ? '#10b981' : 'var(--text-muted)',
              cursor: 'pointer'
            }}
          >
            {t.label}
          </button>
        ))}
      </div>

      {/* Tab 1: Modals */}
      {activeTab === 'modals' && (
        <div>
          <div style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '16px' }}>
            Modal Dialogs Trigger Bench
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))', gap: '16px' }}>
            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Reject Record Dialog</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Enforces mandatory rejection reason (unnatural, grammar, leakage) before discarding.</p>
              <button onClick={() => setActiveModal('reject')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Reject Dialog (C1XTj0) →</button>
            </div>

            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Flag Conflict Dialog</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Escalates split interpretations to the Adjudication Desk with category and notes.</p>
              <button onClick={() => setActiveModal('flag')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Flag Conflict (JWCSK) →</button>
            </div>

            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Deprecate Grammar Rule</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Destructive action requiring explicit typing of "DEPRECATE" to prevent accidental removal.</p>
              <button onClick={() => setActiveModal('deprecate')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Deprecate Rule (MFG3B) →</button>
            </div>

            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Revoke API Key</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Requires typing "REVOKE" to terminate an active application integration secret.</p>
              <button onClick={() => setActiveModal('revoke')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Revoke Key (oBZHE) →</button>
            </div>

            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Release Gate Exception</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Administrative bypass form requiring re-authentication and signed justification.</p>
              <button onClick={() => setActiveModal('override')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Gate Override (NxcBe) →</button>
            </div>

            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Add Record Manually</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Field discovery form with Hindi seed, Garhwali translation, dialect, and rights attribution.</p>
              <button onClick={() => setActiveModal('add_record')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Add Record (H5OPj) →</button>
            </div>
          </div>
        </div>
      )}

      {/* Tab 2: Drawers */}
      {activeTab === 'drawers' && (
        <div>
          <div style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '16px' }}>
            600px Sliding Drawer Inspectors
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(320px, 1fr))', gap: '16px' }}>
            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Record Lineage Drawer</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Inspects ingestion file, annotator timestamp, Reviewer 1 decision, and license rights.</p>
              <button onClick={() => setActiveDrawer('lineage')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Lineage Drawer (EmAeI) →</button>
            </div>

            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Blind-Safe Lineage Drawer</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Specialized drawer for 2nd pass review with annotator identity and prior rulings masked.</p>
              <button onClick={() => setActiveDrawer('blind_lineage')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Blind Drawer (eiteC) →</button>
            </div>

            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Translation Guidelines Cheat Sheet</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Quick reference for retroflex ळ, postpositions (मा/कु/से), and honorific paradigms.</p>
              <button onClick={() => setActiveDrawer('guidelines')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Guidelines (LzLQs) →</button>
            </div>

            <div className="card" style={{ padding: '20px' }}>
              <h4 style={{ margin: '0 0 6px 0', fontSize: '15px' }}>Advanced Corpus Filters</h4>
              <p style={{ fontSize: '12.5px', color: 'var(--text-muted)', margin: '0 0 14px 0' }}>Filter by dialect, quality split, confidence score range, and leakage flags.</p>
              <button onClick={() => setActiveDrawer('filters')} className="btn btn-secondary" style={{ fontSize: '12px' }}>Open Filters Drawer (cLFNj) →</button>
            </div>
          </div>
        </div>
      )}

      {/* Tab 3: Toasts & Empty States */}
      {activeTab === 'toasts' && (
        <div>
          <div style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '16px' }}>
            Toast Notification & Banner Simulators
          </div>
          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '12px', marginBottom: '32px' }}>
            <button onClick={() => triggerToast('✓ V4-B03-0141 approved into double-blind review queue')} className="btn btn-primary" style={{ fontSize: '12px' }}>
              Trigger Success Toast (KcLF8)
            </button>
            <button onClick={() => triggerToast('✓ 16kHz audio captured & transcribed into Devanagari')} className="btn btn-secondary" style={{ fontSize: '12px' }}>
              Trigger Audio STT Toast
            </button>
            <button onClick={() => triggerToast('⚠ Grammar Warning: Rule G-04 retroflex ळ violation detected')} className="btn btn-secondary" style={{ fontSize: '12px', borderColor: '#f59e0b', color: '#f59e0b' }}>
              Trigger Grammar Rule Toast
            </button>
            <button onClick={() => triggerToast('✗ Connection timeout: Local mT5 inference server unreachable')} className="btn btn-secondary" style={{ fontSize: '12px', borderColor: '#ef4444', color: '#ef4444' }}>
              Trigger Error Toast
            </button>
          </div>

          <div style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '16px' }}>
            Empty & Loading States
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: '20px' }}>
            <div className="card" style={{ padding: '24px', textAlign: 'center' }}>
              <div style={{ fontSize: '36px', marginBottom: '8px' }}>🎉</div>
              <h4 style={{ margin: '0 0 6px 0' }}>Review Queue Empty (TOCuc)</h4>
              <p style={{ fontSize: '13px', color: 'var(--text-muted)', margin: '0 0 16px 0' }}>All 8 assigned sentence pairs have been vetted. Great job!</p>
              <button onClick={() => triggerToast('Claimed 10 new pairs from Srinagariya split')} className="btn btn-primary" style={{ fontSize: '12px' }}>
                Claim 10 More Records
              </button>
            </div>

            <div className="card" style={{ padding: '24px', textAlign: 'center' }}>
              <div style={{ fontSize: '36px', marginBottom: '8px' }}>🔍</div>
              <h4 style={{ margin: '0 0 6px 0' }}>No Matching Records Found (xW6AG)</h4>
              <p style={{ fontSize: '13px', color: 'var(--text-muted)', margin: '0 0 16px 0' }}>No candidate pairs match your active dialect and confidence filters.</p>
              <button onClick={() => triggerToast('Filters reset to Srinagariya standard')} className="btn btn-secondary" style={{ fontSize: '12px' }}>
                Clear All Filters
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Tab 4: Review & Import Reaction States */}
      {activeTab === 'reactions' && (
        <div>
          <div style={{ fontSize: '13px', fontWeight: 700, color: 'var(--text-muted)', textTransform: 'uppercase', letterSpacing: '0.08em', marginBottom: '16px' }}>
            Review Reaction States (15D)
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(340px, 1fr))', gap: '20px', marginBottom: '32px' }}>
            <div className="card" style={{ padding: '20px', borderLeft: '4px solid #f59e0b' }}>
              <span style={{ fontSize: '11px', fontWeight: 700, color: '#f59e0b' }}>ACTIVE EDIT STATE (C)</span>
              <h4 style={{ margin: '6px 0 10px 0' }}>Correcting: GBM-0491</h4>
              <textarea
                defaultValue="हमि भोल ब्याळ बद्रीनाथ धाम जाला।"
                style={{ width: '100%', height: '70px', padding: '10px', borderRadius: '6px', border: '1px solid var(--border)', background: 'var(--bg-subtle)', color: 'var(--text-main)', fontSize: '15px', fontFamily: "'Noto Sans Devanagari', sans-serif", marginBottom: '10px' }}
              />
              <div style={{ display: 'flex', gap: '8px' }}>
                <button onClick={() => triggerToast('Corrected sentence saved to queue')} className="btn btn-primary" style={{ fontSize: '11px' }}>Save & Next</button>
                <button onClick={() => triggerToast('Edit cancelled')} className="btn btn-secondary" style={{ fontSize: '11px' }}>Cancel</button>
              </div>
            </div>

            <div className="card" style={{ padding: '20px', borderLeft: '4px solid #8b5cf6' }}>
              <span style={{ fontSize: '11px', fontWeight: 700, color: '#8b5cf6' }}>BLIND REVEAL OUTCOME (15F)</span>
              <h4 style={{ margin: '6px 0 10px 0' }}>Consensus Result: V4-B03-0142</h4>
              <p style={{ fontSize: '13px', color: 'var(--text-muted)', margin: '0 0 12px 0' }}>
                Reviewer 1 marked: <strong>Approved</strong><br />
                You marked: <strong>Approved</strong><br />
                <span style={{ color: '#10b981', fontWeight: 700 }}>✓ Unanimous agreement → Promoted to Gold</span>
              </p>
              <button onClick={() => triggerToast('Next blind record loaded')} className="btn btn-secondary" style={{ fontSize: '11px' }}>Next Blind Record →</button>
            </div>
          </div>
        </div>
      )}

      {/* Render Active Modal */}
      {activeModal && (
        <div style={{
          position: 'fixed',
          inset: 0,
          background: 'rgba(0,0,0,0.55)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          zIndex: 1500,
          padding: '20px'
        }}>
          <div className="card" style={{ width: '100%', maxWidth: '520px', padding: '28px', borderRadius: '12px', background: 'var(--bg-card)' }}>
            <h3 style={{ fontSize: '18px', fontWeight: 700, margin: '0 0 8px 0', color: 'var(--text-main)' }}>
              {activeModal === 'reject' && 'Reject Record from Training Corpus'}
              {activeModal === 'flag' && 'Escalate Record to Adjudication Desk'}
              {activeModal === 'deprecate' && 'Deprecate Grammar Rule G-12'}
              {activeModal === 'revoke' && 'Revoke API Key: staging-export-v4'}
              {activeModal === 'override' && 'Request Quality Gate Exception'}
              {activeModal === 'add_record' && 'Add Bilingual Pair to Staging'}
            </h3>
            <p style={{ fontSize: '13px', color: 'var(--text-muted)', margin: '0 0 16px 0' }}>
              {activeModal === 'reject' && 'Mandatory rejection reason required by Kafal AI linguistic provenance rules.'}
              {activeModal === 'flag' && 'Explain the dialect or syntactic ambiguity requiring authoritative resolution.'}
              {activeModal === 'deprecate' && 'Type DEPRECATE to confirm rule retirement.'}
              {activeModal === 'revoke' && 'Type REVOKE to immediately invalidate this key across all clients.'}
              {activeModal === 'override' && 'Requires signed administrator justification and passkey.'}
              {activeModal === 'add_record' && 'Enter authentic Garhwali and Hindi seeds with source citation.'}
            </p>

            {(activeModal === 'deprecate' || activeModal === 'revoke') && (
              <div style={{ marginBottom: '16px' }}>
                <input
                  type="text"
                  placeholder={activeModal === 'deprecate' ? 'Type DEPRECATE' : 'Type REVOKE'}
                  value={confirmInput}
                  onChange={(e) => setConfirmInput(e.target.value)}
                  style={{ width: '100%', padding: '10px', borderRadius: '6px', border: '1px solid var(--border)', background: 'var(--bg-subtle)', color: 'var(--text-main)', fontSize: '14px' }}
                />
              </div>
            )}

            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px', marginTop: '20px' }}>
              <button
                onClick={() => { setActiveModal(null); setConfirmInput(''); }}
                className="btn btn-secondary"
                style={{ fontSize: '12px', padding: '8px 16px' }}
              >
                Cancel
              </button>
              <button
                onClick={() => {
                  triggerToast(`Operation confirmed: ${activeModal}`);
                  setActiveModal(null);
                  setConfirmInput('');
                }}
                className="btn btn-primary"
                style={{ fontSize: '12px', padding: '8px 18px', background: activeModal.includes('reject') || activeModal.includes('deprecate') || activeModal.includes('revoke') ? '#ef4444' : undefined }}
              >
                Confirm Action
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Render Active Drawer (600px desktop) */}
      {activeDrawer && (
        <div style={{
          position: 'fixed',
          top: 0,
          right: 0,
          bottom: 0,
          width: '100%',
          maxWidth: '600px',
          background: 'var(--bg-card)',
          borderLeft: '1px solid var(--border)',
          boxShadow: '-10px 0 30px rgba(0,0,0,0.3)',
          zIndex: 1600,
          display: 'flex',
          flexDirection: 'column',
          padding: '28px',
          animation: 'slideLeft 0.3s ease-out'
        }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px', borderBottom: '1px solid var(--border)', paddingBottom: '16px' }}>
            <h3 style={{ fontSize: '18px', fontWeight: 700, margin: 0, color: 'var(--text-main)' }}>
              {activeDrawer === 'lineage' && 'Record Lineage & Provenance (EmAeI)'}
              {activeDrawer === 'blind_lineage' && 'Blind-Safe Provenance (eiteC)'}
              {activeDrawer === 'guidelines' && 'Translation Guidelines Cheat Sheet (LzLQs)'}
              {activeDrawer === 'filters' && 'Advanced Search Filters (cLFNj)'}
            </h3>
            <button
              onClick={() => setActiveDrawer(null)}
              style={{ background: 'transparent', border: 'none', color: 'var(--text-muted)', fontSize: '22px', cursor: 'pointer' }}
            >
              ×
            </button>
          </div>

          <div style={{ flexGrow: 1, overflowY: 'auto', fontSize: '13.5px', color: 'var(--text-main)', lineHeight: '1.6' }}>
            {activeDrawer === 'lineage' && (
              <div>
                <p><strong>Record ID:</strong> V4-B03-0141</p>
                <p><strong>Intake Source:</strong> intake-042.jsonl (Sep 12, 2026)</p>
                <p><strong>Annotator:</strong> contributor-17 (Srinagariya)</p>
                <p><strong>Reviewer 1:</strong> Corrected postposition to ‘च’</p>
                <p><strong>Reviewer 2:</strong> Approved independently</p>
                <p><strong>Status:</strong> <span style={{ color: '#10b981', fontWeight: 700 }}>Gold Corpus Candidate</span></p>
              </div>
            )}
            {activeDrawer === 'blind_lineage' && (
              <div>
                <p><strong>Record ID:</strong> V4-B03-0142</p>
                <p><strong>Annotator Identity:</strong> <em style={{ color: 'var(--text-muted)' }}>[MASKED FOR BLIND PASS]</em></p>
                <p><strong>Reviewer 1 Rationale:</strong> <em style={{ color: 'var(--text-muted)' }}>[MASKED FOR BLIND PASS]</em></p>
                <p><strong>Dialect:</strong> Srinagariya</p>
                <p style={{ marginTop: '16px', color: 'var(--text-muted)' }}>Submit your independent decision before seeing consensus.</p>
              </div>
            )}
            {activeDrawer === 'guidelines' && (
              <div>
                <h4 style={{ margin: '0 0 8px 0' }}>Chatak 1959 Orthography Essentials</h4>
                <ul>
                  <li>Always use retroflex <strong>ळ</strong> in native phonemes (भोळ, डाळ, काळा).</li>
                  <li>Present copula uses <strong>छ</strong> / <strong>च</strong> (वु घर मा च).</li>
                  <li>Infinitive aspect takes <strong>-णु</strong> / <strong>-ण</strong> (खाणु, जाणु).</li>
                </ul>
              </div>
            )}
            {activeDrawer === 'filters' && (
              <div>
                <label style={{ display: 'block', marginBottom: '6px', fontWeight: 600 }}>Filter by Dialect:</label>
                <select style={{ width: '100%', padding: '8px', marginBottom: '16px', borderRadius: '6px', border: '1px solid var(--border)', background: 'var(--bg-subtle)', color: 'var(--text-main)' }}>
                  <option>All Dialects</option>
                  <option>Srinagariya (Central)</option>
                  <option>Tehriyali (Western)</option>
                  <option>Chamoli (Higher)</option>
                </select>
                <label style={{ display: 'block', marginBottom: '6px', fontWeight: 600 }}>Quality Split:</label>
                <select style={{ width: '100%', padding: '8px', marginBottom: '16px', borderRadius: '6px', border: '1px solid var(--border)', background: 'var(--bg-subtle)', color: 'var(--text-main)' }}>
                  <option>All Splits (8,642 pairs)</option>
                  <option>Gold Human Verified</option>
                  <option>Candidate Staging</option>
                </select>
              </div>
            )}
          </div>

          <div style={{ borderTop: '1px solid var(--border)', paddingTop: '16px', display: 'flex', justifyContent: 'flex-end' }}>
            <button onClick={() => setActiveDrawer(null)} className="btn btn-secondary" style={{ fontSize: '12px' }}>
              Close Drawer
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
