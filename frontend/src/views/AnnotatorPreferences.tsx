import React, { useEffect, useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';
import { saveScreenState } from '../services/api';

const STORAGE_KEY = 'kafal-annotator-preferences';

type Prefs = {
  devanagariKeyboard: boolean;
  autoPlayAudio: boolean;
  showGrammarHints: boolean;
  blindMode: boolean;
  largeDevanagari: boolean;
  autoAdvance: boolean;
  dialect: string;
  batchSize: number;
};

const DEFAULTS: Prefs = {
  devanagariKeyboard: true,
  autoPlayAudio: false,
  showGrammarHints: true,
  blindMode: false,
  largeDevanagari: true,
  autoAdvance: true,
  dialect: 'Srinagariya',
  batchSize: 25
};

const TOGGLES: { key: keyof Prefs; label: string; hint: string }[] = [
  { key: 'devanagariKeyboard', label: 'Devanagari input assist', hint: 'Transliteration helper while typing Garhwali.' },
  { key: 'autoPlayAudio', label: 'Auto-play pronunciation', hint: 'Speak each candidate as it loads.' },
  { key: 'showGrammarHints', label: 'Inline grammar hints', hint: 'Show Chatak (1959) rule hints next to flagged tokens.' },
  { key: 'blindMode', label: 'Blind mode by default', hint: 'Hide other reviewers’ decisions until you submit.' },
  { key: 'largeDevanagari', label: 'Large Devanagari type', hint: 'Increase source/target text size for legibility.' },
  { key: 'autoAdvance', label: 'Auto-advance after submit', hint: 'Jump straight to the next queue record.' }
];

const SHORTCUTS = [
  ['A', 'Approve current record'],
  ['R', 'Reject and add a note'],
  ['E', 'Edit the Garhwali target'],
  ['F', 'Flag for adjudication'],
  ['J / K', 'Next / previous record'],
  ['Space', 'Play pronunciation audio'],
  ['G then R', 'Open the grammar rule library'],
  ['?', 'Show this shortcut sheet']
];

export const AnnotatorPreferences: React.FC = () => {
  const [prefs, setPrefs] = useState<Prefs>(DEFAULTS);
  const [saved, setSaved] = useState(false);

  useEffect(() => {
    try {
      const raw = window.localStorage.getItem(STORAGE_KEY);
      if (raw) setPrefs({ ...DEFAULTS, ...JSON.parse(raw) });
    } catch {
      /* ignore unreadable storage */
    }
  }, []);

  const update = (patch: Partial<Prefs>) => {
    setPrefs((p) => ({ ...p, ...patch }));
    setSaved(false);
  };

  const save = async () => {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(prefs));
    } catch {
      /* ignore unwritable storage */
    }
    await saveScreenState('annotator_preferences', prefs as unknown as Record<string, unknown>);
    setSaved(true);
  };

  return (
    <div className="prefs-view">
      <PageTitle
        eyebrow="WORKSPACE / 42 · ANNOTATOR PREFERENCES & SHORTCUTS"
        title="Annotator Preferences & Shortcuts"
        subtitle="Tune the review surface to how you work, and keep the keyboard reference close."
        purpose="Preferences are per-reviewer and never change what the quality gates enforce."
        action={
          <div className="voice-status-pills">
            {saved && <Badge tone="green">Saved</Badge>}
            <Button onClick={save}>Save Preferences</Button>
          </div>
        }
      />

      <div className="settings-grid">
        <Section title="Review Surface">
          <div className="pref-list">
            {TOGGLES.map((t) => (
              <label key={t.key} className="pref-row">
                <input
                  type="checkbox"
                  checked={Boolean(prefs[t.key])}
                  onChange={(e) => update({ [t.key]: e.target.checked } as Partial<Prefs>)}
                />
                <div>
                  <strong>{t.label}</strong>
                  <span>{t.hint}</span>
                </div>
              </label>
            ))}
          </div>
        </Section>

        <Section title="Queue Defaults">
          <div className="pref-fields">
            <label className="field-label">Primary dialect</label>
            <select value={prefs.dialect} onChange={(e) => update({ dialect: e.target.value })}>
              {['Srinagariya', 'Salani', 'Badhani', 'Tehri', 'Rathi', 'Jaunsari'].map((d) => (
                <option key={d} value={d}>{d}</option>
              ))}
            </select>

            <label className="field-label">Records per batch</label>
            <input
              type="number"
              min={5}
              max={100}
              step={5}
              value={prefs.batchSize}
              onChange={(e) => update({ batchSize: Number(e.target.value) })}
            />

            <div className="hint-line">
              <span>✓</span> Your dialect selection routes matching records to your queue first — it never hides
              records from other dialects.
            </div>
          </div>
        </Section>
      </div>

      <Section title="Keyboard Shortcuts">
        <table className="data-table">
          <thead><tr><th>Keys</th><th>Action</th></tr></thead>
          <tbody>
            {SHORTCUTS.map(([k, a]) => (
              <tr key={k}><td><kbd className="mono">{k}</kbd></td><td>{a}</td></tr>
            ))}
          </tbody>
        </table>
      </Section>
    </div>
  );
};
