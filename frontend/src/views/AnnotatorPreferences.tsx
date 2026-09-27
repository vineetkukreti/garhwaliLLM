import React, { useEffect, useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';
import { saveScreenState } from '../services/api';
import { Route } from '../types';

const STORAGE_KEY = 'kafal-annotator-preferences';

export interface UserPreferences {
  dialect: string;
  fontSize: string;
  enforceOrthography: boolean;
  phoneticIme: boolean;
  ttsSpeaker: string;
  ttsSpeed: string;
  autoPlayTts: boolean;
  dailyTarget: number;
  slaAlerts: boolean;
  blindModeDefault: boolean;
}

interface AnnotatorPreferencesProps {
  onNavigate?: (route: Route) => void;
}

const DEFAULT_PREFS: UserPreferences = {
  dialect: 'Srinagariya (Standard Literary Garhwali — Pauri/Tehri)',
  fontSize: '16px (Comfortable)',
  enforceOrthography: true,
  phoneticIme: true,
  ttsSpeaker: 'Himalayan Native 01 (F)',
  ttsSpeed: '1.0x',
  autoPlayTts: false,
  dailyTarget: 50,
  slaAlerts: true,
  blindModeDefault: false
};

const SHORTCUTS = [
  { key: 'Ctrl + Enter', label: 'Approve & Advance', desc: 'Saves your decision; independent review and release gates still apply.' },
  { key: 'Ctrl + Space', label: 'Play Synthetic TTS Audio', desc: 'Synthesizes Garhwali audio via Kafal Voice Engine.' },
  { key: 'Ctrl + Shift + A', label: 'Flag for Adjudication Desk', desc: 'Routes contested translation to senior linguist.' },
  { key: 'Ctrl + R', label: 'Reject Sentence', desc: 'Opens revision feedback modal with reason tags.' },
  { key: 'Ctrl + L', label: "Insert Retroflex 'ळ' (U+0933)", desc: 'Enforces Chatak 1959 intervocalic orthography.' },
  { key: 'Ctrl + G', label: 'Toggle Guidelines Drawer', desc: 'Opens slide-out grammar cheat sheet overlay.' },
  { key: 'Ctrl + 1 .. 5', label: 'Confidence Rating', desc: 'Sets 1 to 5 star linguist confidence rating.' },
  { key: 'J / K', label: 'Previous / Next Sentence', desc: 'Speed-skimming navigation in Review Queue.' }
];

export const AnnotatorPreferences: React.FC<AnnotatorPreferencesProps> = ({ onNavigate }) => {
  const [prefs, setPrefs] = useState<UserPreferences>(DEFAULT_PREFS);
  const [savedToast, setSavedToast] = useState(false);
  const [showResetModal, setShowResetModal] = useState(false);

  useEffect(() => {
    try {
      const stored = window.localStorage.getItem(STORAGE_KEY);
      if (stored) {
        setPrefs({ ...DEFAULT_PREFS, ...JSON.parse(stored) });
      }
    } catch {
      // Graceful fallback
    }
  }, []);

  const handleSave = async () => {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(prefs));
    } catch {}
    await saveScreenState('annotator_preferences', prefs as unknown as Record<string, unknown>);
    setSavedToast(true);
    setTimeout(() => setSavedToast(false), 3500);
  };

  const handleResetDefaults = () => {
    setPrefs(DEFAULT_PREFS);
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(DEFAULT_PREFS));
    } catch {}
    setShowResetModal(false);
    setSavedToast(true);
    setTimeout(() => setSavedToast(false), 3500);
  };

  return (
    <div className="annotator-preferences-view">
      {/* Toast Feedback */}
      {savedToast && (
        <div style={{ padding: '10px 16px', background: 'var(--forest)', color: '#fff', borderRadius: '8px', marginBottom: '16px', fontSize: '13px', fontWeight: 600 }}>
          ✓ Annotator preferences and shortcuts saved to user UI state.
        </div>
      )}

      {/* Screen 42 Header */}
      <PageTitle
        eyebrow="USER PREFERENCES & PRODUCTIVITY / 42 · ANNOTATOR PREFERENCES & SHORTCUTS"
        title="Annotator Preferences & Keyboard Shortcuts"
        subtitle="Personalize your translation workspace, dialect defaults, Kafal Voice Engine audio playback, and speed-mode keyboard controls."
        action={
          <div style={{ display: 'flex', gap: '8px', alignItems: 'center' }}>
            <Button variant="secondary" onClick={() => setShowResetModal(true)}>
              Reset to Factory Defaults
            </Button>
            <Button variant="primary" onClick={handleSave}>
              Save Preferences
            </Button>
          </div>
        }
      />

      {/* Speed Mode Keyboard Shortcuts Card (Screen 42 gqXBwf) */}
      <Section title="Keyboard Shortcuts (Speed Mode · Profile: Expert Linguist)">
        <p style={{ fontSize: '13px', color: 'var(--muted)', marginBottom: '14px' }}>
          Execute end-to-end annotation actions without lifting hands from the keyboard. Speed Mode increases throughput by 2.4x.
        </p>

        <div style={{ background: 'var(--panel)', border: '1px solid var(--line)', borderRadius: '10px', overflow: 'hidden', marginBottom: '28px' }}>
          <table className="data-table" style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left' }}>
            <thead>
              <tr style={{ background: 'var(--panel)', borderBottom: '2px solid var(--line)', fontSize: '12px', color: 'var(--muted)' }}>
                <th style={{ padding: '12px 16px', width: '180px' }}>KEY COMBINATION</th>
                <th style={{ padding: '12px 16px', width: '240px' }}>ACTION</th>
                <th style={{ padding: '12px 16px' }}>EFFECT & QUALITY SAFETY NOTE</th>
              </tr>
            </thead>
            <tbody>
              {SHORTCUTS.map((sc) => (
                <tr key={sc.key} style={{ borderBottom: '1px solid var(--line)' }}>
                  <td style={{ padding: '12px 16px' }}>
                    <kbd className="mono" style={{ background: 'var(--mint)', padding: '3px 8px', borderRadius: '4px', border: '1px solid var(--forest)', color: 'var(--forest)', fontSize: '12px', fontWeight: 600 }}>
                      {sc.key}
                    </kbd>
                  </td>
                  <td style={{ padding: '12px 16px', fontWeight: 600 }}>{sc.label}</td>
                  <td style={{ padding: '12px 16px', fontSize: '13px', color: 'var(--muted)' }}>{sc.desc}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </Section>

      {/* Workstation Configuration Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '24px', marginBottom: '28px' }}>
        {/* Dialect & Orthography Defaults */}
        <Section title="Dialect & Orthography Defaults">
          <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
            <div>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                Default Dialect Variant
              </label>
              <select
                value={prefs.dialect}
                onChange={(e) => setPrefs({ ...prefs, dialect: e.target.value })}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              >
                <option value="Srinagariya (Standard Literary Garhwali — Pauri/Tehri)">Srinagariya (Standard Literary Garhwali — Pauri/Tehri)</option>
                <option value="Salani (Southern Garhwal — Kotdwar / Lansdowne)">Salani (Southern Garhwal — Kotdwar / Lansdowne)</option>
                <option value="Tihriyali (Western Tehri — Pratapnagar)">Tihriyali (Western Tehri — Pratapnagar)</option>
                <option value="Badhani (Chamoli / Upper Alaknanda)">Badhani (Chamoli / Upper Alaknanda)</option>
              </select>
            </div>

            <div>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                Devanagari Font Size (Noto Sans)
              </label>
              <select
                value={prefs.fontSize}
                onChange={(e) => setPrefs({ ...prefs, fontSize: e.target.value })}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              >
                <option value="16px (Comfortable)">16px (Comfortable)</option>
                <option value="18px (Large)">18px (Large)</option>
                <option value="20px (Extra Large)">20px (Extra Large)</option>
              </select>
              <span style={{ display: 'block', fontSize: '11px', color: 'var(--muted)', marginTop: '4px' }}>
                UX Rule F45: Minimum 15px recommended for complex conjuncts (e.g. ष्ट्र, ङ्क, ळ).
              </span>
            </div>

            <div style={{ display: 'flex', flexDirection: 'column', gap: '10px', paddingTop: '8px', borderTop: '1px solid var(--line)' }}>
              <label style={{ display: 'flex', alignItems: 'center', gap: '10px', fontSize: '13px', cursor: 'pointer' }}>
                <input
                  type="checkbox"
                  checked={prefs.enforceOrthography}
                  onChange={(e) => setPrefs({ ...prefs, enforceOrthography: e.target.checked })}
                />
                <div>
                  <strong>Enforce Chatak 1959 Orthography</strong>
                  <span style={{ display: 'block', fontSize: '11px', color: 'var(--muted)' }}>
                    Automatic retroflex 'ळ' validation and copula concord on submit.
                  </span>
                </div>
              </label>

              <label style={{ display: 'flex', alignItems: 'center', gap: '10px', fontSize: '13px', cursor: 'pointer' }}>
                <input
                  type="checkbox"
                  checked={prefs.phoneticIme}
                  onChange={(e) => setPrefs({ ...prefs, phoneticIme: e.target.checked })}
                />
                <div>
                  <strong>Phonetic Roman-to-Devanagari Input Helper</strong>
                  <span style={{ display: 'block', fontSize: '11px', color: 'var(--muted)' }}>
                    Typing 'garhwali' renders 'गढ़वाळी' automatically.
                  </span>
                </div>
              </label>
            </div>
          </div>
        </Section>

        {/* Kafal Speech Engine & Daily Targets */}
        <Section title="Kafal Speech Engine & Daily Target">
          <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
            <div>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                TTS Voice & Himalayan Pitch Modulation
              </label>
              <select
                value={prefs.ttsSpeaker}
                onChange={(e) => setPrefs({ ...prefs, ttsSpeaker: e.target.value })}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              >
                <option value="shubh (Garhwali accent tuned)">shubh (Garhwali accent tuned · bulbul:v3)</option>
                <option value="ratan (Elder male cadence)">ratan (Elder male cadence)</option>
                <option value="neerja (Folk song pitch)">neerja (Folk song pitch)</option>
              </select>
            </div>

            <div>
              <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, marginBottom: '6px' }}>
                Audio Playback Speed
              </label>
              <select
                value={prefs.ttsSpeed}
                onChange={(e) => setPrefs({ ...prefs, ttsSpeed: e.target.value })}
                style={{ width: '100%', padding: '8px 12px', borderRadius: '6px', border: '1px solid var(--line)' }}
              >
                <option value="0.8x (Slow)">0.8x (Slow cadence for phonetic check)</option>
                <option value="1.0x (Normal)">1.0x (Normal conversational speed)</option>
                <option value="1.2x (Fast)">1.2x (Fast review)</option>
              </select>
            </div>

            <div style={{ background: 'var(--mint)', padding: '12px 16px', borderRadius: '8px' }}>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '6px' }}>
                <strong style={{ fontSize: '12px', color: 'var(--forest)' }}>DAILY ANNOTATION TARGET & SLA</strong>
                <Badge tone="green">Target: {prefs.dailyTarget} / Day</Badge>
              </div>
              <div style={{ fontSize: '13px' }}>
                Today's Progress: <strong>24 of 35 verified</strong> (68% Completed)
              </div>
            </div>

            <label style={{ display: 'flex', alignItems: 'center', gap: '10px', fontSize: '13px', cursor: 'pointer' }}>
              <input
                type="checkbox"
                checked={prefs.slaAlerts}
                onChange={(e) => setPrefs({ ...prefs, slaAlerts: e.target.checked })}
              />
              <div>
                <strong>Notify in-app when assigned review records approach 24h SLA limit</strong>
              </div>
            </label>
          </div>
        </Section>
      </div>

      {/* Reset Confirmation Modal */}
      {showResetModal && (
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
          <div style={{ background: 'var(--panel)', borderRadius: '12px', padding: '24px', maxWidth: '440px', width: '100%', boxShadow: '0 20px 40px rgba(0,0,0,0.2)' }}>
            <h3 style={{ margin: '0 0 8px 0', fontSize: '18px' }}>Reset to Factory Defaults?</h3>
            <p style={{ fontSize: '13px', color: 'var(--muted)', margin: '0 0 16px 0' }}>
              This will restore all font sizes, keyboard shortcuts, dialect presets, and TTS speeds to system defaults.
            </p>
            <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
              <Button variant="secondary" onClick={() => setShowResetModal(false)}>
                Cancel
              </Button>
              <Button variant="danger" onClick={handleResetDefaults}>
                Reset All Settings
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
