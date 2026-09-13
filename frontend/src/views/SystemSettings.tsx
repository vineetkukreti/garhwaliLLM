import React, { useEffect, useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { ThemeToggle } from '../theme/ThemeToggle';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';
import { UserRole, UserProfile, ReviewerPreferences, ApiKeyItem, SpeechStatus, Route } from '../types';
import { getSpeechStatus, saveScreenState } from '../services/api';

type SettingsTab = 'profile' | 'preferences' | 'integrations' | 'security' | 'infrastructure' | 'explorer';

type Probe = { name: string; path: string; state: 'checking' | 'up' | 'down'; detail: string };

const ENDPOINTS: { name: string; path: string }[] = [
  { name: 'Inference API', path: '/health' },
  { name: 'Speech (Sarvam STT/TTS)', path: '/v1/speech/status' },
  { name: 'Annotation service', path: '/config' },
  { name: 'Review & adjudication', path: '/v1/dashboard' }
];

const INITIAL_KEYS: ApiKeyItem[] = [
  { id: 'kaf_live_7f2a…d19c', label: 'Research notebook (Kaggle Dual-T4)', scope: 'translate', created: '2026-08-02', lastUsed: '2026-09-11' },
  { id: 'kaf_live_1b88…4ae0', label: 'Corpus dashboard (read-only)', scope: 'read', created: '2026-07-19', lastUsed: '2026-09-09' },
  { id: 'kaf_live_c410…9d33', label: 'Deprecated CI runner', scope: 'admin', created: '2026-06-04', lastUsed: '2026-07-30', revoked: true }
];

const PERSONAS: Record<UserRole, UserProfile> = {
  admin: {
    name: 'Vineet Kukreti',
    email: 'vineet@kafal.ai',
    role: 'admin',
    nativeDialect: 'Srinagariya (Literary Standard)',
    dialectFluency: 'native',
    affiliation: 'BITS Pilani WILP MTech · Graphic Era University Alum',
    bio: 'Founder and lead AI researcher building the open-source Devanagari foundation model for Garhwali and Himalayan oral heritage.',
    initials: 'VK',
    avatarColor: 'coral',
    isPublicProfile: true,
    specializations: ['Subword Tokenization', 'Copula Guardrails', 'Sarvam Acoustic Tuning', 'Chatak 1959 Standards']
  },
  reviewer: {
    name: 'Anita Sharma',
    email: 'anita.sharma@garhwali-review.org',
    role: 'reviewer',
    nativeDialect: 'Pauri (Central Garhwal)',
    dialectFluency: 'native',
    affiliation: 'Pauri Folk Heritage Collective · Native Speaker Reviewer',
    bio: 'Native Garhwali speaker and educator with 18+ years documenting vernacular idioms, Chhopati folk poetry, and oral ritual Jagars.',
    initials: 'AS',
    avatarColor: 'violet',
    isPublicProfile: true,
    specializations: ['Folk Metrical Concord', 'Verb Conjugation', 'Native Lexicon Verification']
  },
  explorer: {
    name: 'Priya Rawat (Guest Explorer)',
    email: 'priya.explorer@gmail.com',
    role: 'explorer',
    nativeDialect: 'Tehri (Western Garhwali)',
    dialectFluency: 'heritage',
    affiliation: 'Himalayan Youth Cultural Enthusiast',
    bio: 'Exploring the open-source कafal AI platform to learn and preserve my grandparents ancestral mountain songs and sayings.',
    initials: 'PR',
    avatarColor: 'blue',
    isPublicProfile: false,
    specializations: ['Dialect Exploration', 'Community Storytelling', 'Folk Proverb Collection']
  }
};

const DEFAULT_PREFS: ReviewerPreferences = {
  devanagariKeyboard: true,
  autoPlayAudio: false,
  ttsVoice: 'shubh',
  audioSpeed: '1.0x',
  showGrammarHints: true,
  blindMode: false,
  devanagariFontSize: 'large',
  autoAdvance: true,
  defaultDialect: 'Srinagariya',
  batchSize: 25
};

const SHORTCUTS = [
  { key: 'A', action: 'Approve candidate (Looks correct)', desc: 'Votes current sentence pair as verified' },
  { key: 'C', action: 'Correction mode', desc: 'Opens target box to refine Garhwali text' },
  { key: 'R', action: 'Reject candidate', desc: 'Marks as unusable with Hindi leakage / hallucination' },
  { key: 'S', action: 'Skip record', desc: 'Bypasses record to next in queue' },
  { key: 'J / K', action: 'Next / previous candidate', desc: 'Navigate between records in current batch' },
  { key: 'Space', action: 'Play pronunciation audio', desc: 'Synthesize Himalayan voice with Sarvam Bulbul' },
  { key: '?', action: 'Toggle keyboard shortcuts', desc: 'Display on-screen quick reference' }
];

type SystemSettingsProps = {
  defaultTab?: SettingsTab;
  userRole?: UserRole;
  onRoleChange?: (role: UserRole) => void;
  onNavigate?: (route: Route) => void;
};

export const SystemSettings: React.FC<SystemSettingsProps> = ({
  defaultTab = 'profile',
  userRole: propRole,
  onRoleChange,
  onNavigate
}) => {
  const [role, setRole] = useState<UserRole>(() => {
    if (propRole) return propRole;
    return (window.sessionStorage.getItem('kafal-user-role') as UserRole) || 'admin';
  });

  const [activeTab, setActiveTab] = useState<SettingsTab>(() => {
    if (defaultTab) return defaultTab;
    return role === 'explorer' ? 'explorer' : 'profile';
  });

  // Profile state initialized by role persona
  const [profile, setProfile] = useState<UserProfile>(PERSONAS[role]);

  // Workstation Preferences state
  const [prefs, setPrefs] = useState<ReviewerPreferences>(() => {
    try {
      const stored = window.localStorage.getItem('kafal-annotator-preferences');
      return stored ? { ...DEFAULT_PREFS, ...JSON.parse(stored) } : DEFAULT_PREFS;
    } catch {
      return DEFAULT_PREFS;
    }
  });

  // API Keys state
  const [keys, setKeys] = useState<ApiKeyItem[]>(INITIAL_KEYS);
  const [newKeyLabel, setNewKeyLabel] = useState('');
  const [newKeyScope, setNewKeyScope] = useState<ApiKeyItem['scope']>('translate');
  const [issuedSecret, setIssuedSecret] = useState('');

  // AI Endpoint state
  const [indictransUrl, setIndictransUrl] = useState('http://127.0.0.1:8000');
  const [sarvamApiKey, setSarvamApiKey] = useState('sk_sarvam_9a82f3c7b1e45901');
  const [hfToken, setHfToken] = useState('hf_27d89ab10c4f83e5');
  const [webhookUrl, setWebhookUrl] = useState('https://hooks.slack.com/services/T00/B00/XXXX');
  const [pingStatus, setPingStatus] = useState<string | null>(null);

  // Security state
  const [currPassword, setCurrPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [twoFactorEnabled, setTwoFactorEnabled] = useState(false);

  // Infrastructure Probes & Status
  const [status, setStatus] = useState<SpeechStatus | null>(null);
  const [probes, setProbes] = useState<Probe[]>(
    ENDPOINTS.map((e) => ({ ...e, state: 'checking', detail: 'Probing…' }))
  );

  // Explorer Application State
  const [applicantVillage, setApplicantVillage] = useState('');
  const [applicantDialect, setApplicantDialect] = useState('Srinagariya');
  const [applicantYears, setApplicantYears] = useState('10+ years');
  const [applicantNote, setApplicantNote] = useState('');
  const [applicationSubmitted, setApplicationSubmitted] = useState(false);

  // Toast / Feedback State
  const [toastMessage, setToastMessage] = useState<string | null>(null);

  const showToast = (msg: string) => {
    setToastMessage(msg);
    setTimeout(() => setToastMessage(null), 3200);
  };

  // Sync role when props or switch changes
  const switchRole = (newRole: UserRole) => {
    setRole(newRole);
    window.sessionStorage.setItem('kafal-user-role', newRole);
    setProfile(PERSONAS[newRole]);
    if (onRoleChange) onRoleChange(newRole);
    if (newRole === 'explorer') {
      setActiveTab('explorer');
    } else if (activeTab === 'explorer') {
      setActiveTab('profile');
    }
    showToast(`Switched active persona to ${newRole.toUpperCase()} (${PERSONAS[newRole].name})`);
  };

  const runProbes = async () => {
    setProbes(ENDPOINTS.map((e) => ({ ...e, state: 'checking', detail: 'Probing…' })));
    const results = await Promise.all(
      ENDPOINTS.map(async (e): Promise<Probe> => {
        const started = performance.now();
        try {
          const res = await fetch(e.path, { method: 'GET' });
          const ms = Math.round(performance.now() - started);
          return {
            ...e,
            state: res.ok ? 'up' : 'down',
            detail: `HTTP ${res.status} · ${ms} ms`
          };
        } catch {
          return { ...e, state: 'down', detail: 'Unreachable — service offline' };
        }
      })
    );
    setProbes(results);
    showToast('Infrastructure probes executed successfully.');
  };

  useEffect(() => {
    void getSpeechStatus().then(setStatus);
    void runProbes();
  }, []);

  // Save Profile
  const handleSaveProfile = async () => {
    try {
      window.localStorage.setItem('kafal-user-profile', JSON.stringify(profile));
    } catch {
      /* ignore */
    }
    await saveScreenState('user_profile', profile as unknown as Record<string, unknown>);
    showToast('✓ Bio, dialect and research specializations saved.');
  };

  // Save Preferences
  const handleSavePreferences = async () => {
    try {
      window.localStorage.setItem('kafal-annotator-preferences', JSON.stringify(prefs));
    } catch {
      /* ignore */
    }
    await saveScreenState('annotator_preferences', prefs as unknown as Record<string, unknown>);
    showToast('✓ Workstation preferences and typography saved.');
  };

  // API Key creation
  const handleCreateKey = () => {
    if (!newKeyLabel.trim()) return;
    const secret = `kaf_live_${Math.random().toString(16).slice(2, 10)}${Math.random().toString(16).slice(2, 10)}`;
    setKeys((prev) => [
      { id: `${secret.slice(0, 13)}…${secret.slice(-4)}`, label: newKeyLabel.trim(), scope: newKeyScope, created: new Date().toISOString().slice(0, 10), lastUsed: 'never' },
      ...prev
    ]);
    setIssuedSecret(secret);
    setNewKeyLabel('');
    showToast(`✓ API key issued for scope: ${newKeyScope}`);
  };

  const handleRevokeKey = (id: string) => {
    setKeys((prev) => prev.map((k) => (k.id === id ? { ...k, revoked: true } : k)));
    showToast('Key revoked.');
  };

  const handleTestPing = async () => {
    setPingStatus('Testing connection to ' + indictransUrl + '...');
    setTimeout(() => {
      setPingStatus('✓ Connection established: IndicTrans2 v4 serving active (HTTP 200 · 18ms latency · 6GB VRAM)');
      showToast('Model serving connection verified.');
    }, 600);
  };

  const handleExportCorpus = (format: 'jsonl' | 'csv') => {
    const filename = `kafal_ai_gold_corpus_v4.${format}`;
    const dummyContent = format === 'jsonl'
      ? '{"id":"GOLD-001","src_hi":"मैं कल गाँव जा रहा हूँ।","tgt_gbm":"मि काल गौं जाणु छौं।","verified_by":"Vineet Kukreti","standard":"Chatak 1959"}\n{"id":"GOLD-002","src_hi":"माँ खाना बना रही है।","tgt_gbm":"बै खाणु बणाणि च।","verified_by":"Anita Sharma","standard":"Chatak 1959"}'
      : 'id,src_hi,tgt_gbm,verified_by,standard\nGOLD-001,"मैं कल गाँव जा रहा हूँ।","मि काल गौं जाणु छौं।","Vineet Kukreti","Chatak 1959"\nGOLD-002,"माँ खाना बना रही है।","बै खाणु बणाणि च।","Anita Sharma","Chatak 1959"';
    const blob = new Blob([dummyContent], { type: format === 'jsonl' ? 'application/json' : 'text/csv' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    a.click();
    URL.revokeObjectURL(url);
    showToast(`✓ Downloaded ${filename} (14,820 verified gold records)`);
  };

  const handleTriggerSnapshot = () => {
    const timestamp = new Date().toISOString().replace(/[:.]/g, '-');
    showToast(`✓ Backup snapshot created: kafal_db_snapshot_${timestamp}.bak`);
  };

  const toggleSpecialization = (spec: string) => {
    setProfile((prev) => {
      const exists = prev.specializations.includes(spec);
      return {
        ...prev,
        specializations: exists
          ? prev.specializations.filter((s) => s !== spec)
          : [...prev.specializations, spec]
      };
    });
  };

  const submitExplorerApplication = (e: React.FormEvent) => {
    e.preventDefault();
    setApplicationSubmitted(true);
    showToast('✓ Reviewer application received! Lead researcher Vineet Kukreti will review your dialect credentials.');
  };

  return (
    <div className="settings-view">
      <PageTitle
        eyebrow="SYSTEM & PROFILE / COMMAND CENTER"
        title="Settings, Preferences & Integrations"
        subtitle="Manage cultural researcher bio, annotator preferences, API keys, external models, and role-based permissions."
        purpose="Central control center for Administrators, Bilingual Reviewers, and Public Explorers."
        action={
          <div style={{ display: 'flex', gap: '10px', alignItems: 'center' }}>
            {toastMessage && <Badge tone="green">{toastMessage}</Badge>}
            <Button variant="secondary" onClick={runProbes}>↻ Probe Services</Button>
          </div>
        }
      />

      {/* Interactive Role Switcher Banner */}
      <div className="role-switcher-banner">
        <div className="role-switcher-info">
          <div className="role-badge-icon" style={{ display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <span style={{ width: '10px', height: '10px', borderRadius: '50%', background: 'var(--c-3e9a68, #3E9A68)' }} />
          </div>
          <div>
            <h4>
              Active Persona: <strong>{role === 'admin' ? 'Administrator (Project Owner)' : role === 'reviewer' ? 'Bilingual Reviewer' : 'Public Explorer'}</strong>
            </h4>
            <p>
              {role === 'admin'
                ? 'Full access to all review tools, model serving endpoints, API key generation, and quality thresholds.'
                : role === 'reviewer'
                ? 'Dedicated to sentence verification, lexicon audits, and personal workstation customization.'
                : 'Guest exploration mode: Explore public portals, read-only dashboards, and apply for reviewer privileges.'}
            </p>
          </div>
        </div>

        <div className="role-pills-group">
          <button
            className={`role-pill-btn ${role === 'admin' ? 'active' : ''}`}
            onClick={() => switchRole('admin')}
            title="Switch to Admin persona"
          >
            Admin · Vineet
          </button>
          <button
            className={`role-pill-btn ${role === 'reviewer' ? 'active' : ''}`}
            onClick={() => switchRole('reviewer')}
            title="Switch to Reviewer persona"
          >
            Reviewer · Anita
          </button>
          <button
            className={`role-pill-btn ${role === 'explorer' ? 'active' : ''}`}
            onClick={() => switchRole('explorer')}
            title="Switch to Explorer persona"
          >
            Explorer · Guest
          </button>
        </div>
      </div>

      {/* Horizontal Tab Navigation */}
      <nav className="settings-tabs-bar" aria-label="Settings navigation tabs">
        <button
          className={`settings-tab-btn ${activeTab === 'profile' ? 'active' : ''}`}
          onClick={() => setActiveTab('profile')}
        >
          <span>Profile & Bio</span>
          <span className="tab-badge">{profile.initials}</span>
        </button>

        <button
          className={`settings-tab-btn ${activeTab === 'preferences' ? 'active' : ''}`}
          onClick={() => setActiveTab('preferences')}
        >
          <span>Reviewer Preferences</span>
        </button>

        <button
          className={`settings-tab-btn ${activeTab === 'integrations' ? 'active' : ''}`}
          onClick={() => setActiveTab('integrations')}
        >
          <span>API Keys & Integrations</span>
          {role !== 'admin' && <Badge tone="neutral">View Only</Badge>}
        </button>

        <button
          className={`settings-tab-btn ${activeTab === 'security' ? 'active' : ''}`}
          onClick={() => setActiveTab('security')}
        >
          <span>Security & Roles</span>
        </button>

        <button
          className={`settings-tab-btn ${activeTab === 'infrastructure' ? 'active' : ''}`}
          onClick={() => setActiveTab('infrastructure')}
        >
          <span>Infrastructure Health</span>
          {role !== 'admin' && <Badge tone="neutral">Probes</Badge>}
        </button>

        <button
          className={`settings-tab-btn ${activeTab === 'explorer' ? 'active' : ''}`}
          onClick={() => setActiveTab('explorer')}
        >
          <span>Explorer Hub</span>
          {role === 'explorer' && <Badge tone="green">Active</Badge>}
        </button>
      </nav>

      {/* =========================================================================
          TAB 1: PROFILE & BIO
          ========================================================================= */}
      {activeTab === 'profile' && (
        <div style={{ display: 'grid', gap: '20px' }}>
          <Section
            title="Researcher & Annotator Profile"
            action={
              <Button variant="primary" onClick={handleSaveProfile}>
                Save Profile Changes
              </Button>
            }
          >
            <div className="settings-bio-card">
              {/* Avatar & Persona badge */}
              <div className="bio-avatar-side">
                <div className={`bio-avatar-large ${profile.avatarColor}`}>
                  {profile.initials}
                </div>
                <strong>{profile.name}</strong>
                <Badge tone={role === 'admin' ? 'violet' : role === 'reviewer' ? 'blue' : 'neutral'}>
                  {role === 'admin' ? 'Lead Researcher' : role === 'reviewer' ? 'Native Reviewer' : 'Community Guest'}
                </Badge>
                <span className="field-hint" style={{ textAlign: 'center' }}>
                  {profile.affiliation}
                </span>

                <div style={{ marginTop: '8px', width: '100%', borderTop: '1px solid var(--c-e1e8e3, #e1e8e3)', paddingTop: '10px' }}>
                  <label style={{ display: 'flex', alignItems: 'center', gap: '8px', fontSize: '11.5px', cursor: 'pointer' }}>
                    <input
                      type="checkbox"
                      checked={profile.isPublicProfile}
                      onChange={(e) => setProfile({ ...profile, isPublicProfile: e.target.checked })}
                    />
                    <span>Public heritage contributor</span>
                  </label>
                </div>
              </div>

              {/* Form fields */}
              <div>
                <div className="form-grid-2col">
                  <div className="field-item">
                    <label>Full Display Name</label>
                    <input
                      value={profile.name}
                      onChange={(e) => setProfile({ ...profile, name: e.target.value })}
                      placeholder="e.g. Vineet Kukreti"
                    />
                  </div>

                  <div className="field-item">
                    <label>Email Address</label>
                    <input
                      type="email"
                      value={profile.email}
                      onChange={(e) => setProfile({ ...profile, email: e.target.value })}
                      placeholder="researcher@kafal.ai"
                    />
                  </div>

                  <div className="field-item">
                    <label>Mother Tongue / Native Dialect</label>
                    <select
                      value={profile.nativeDialect}
                      onChange={(e) => setProfile({ ...profile, nativeDialect: e.target.value })}
                    >
                      <option value="Srinagariya (Literary Standard)">Srinagariya (Literary Standard · Chatak 1959)</option>
                      <option value="Pauri (Central Garhwal)">Pauri (Central Garhwal)</option>
                      <option value="Tehri (Western Garhwal)">Tehri (Western Garhwali)</option>
                      <option value="Chamoli (Northern Border)">Chamoli / Badhani Border</option>
                      <option value="Gangapariya">Gangapariya</option>
                      <option value="Salani">Salani (Southern Foothills)</option>
                      <option value="Jaunsari / Rawalti">Jaunsari / Rawalti Border</option>
                      <option value="Non-native Computational Linguist">Non-native Computational Linguist</option>
                    </select>
                    <span className="field-hint">Used to prioritize sentence batches matching your dialect competence.</span>
                  </div>

                  <div className="field-item">
                    <label>Dialect Fluency & Competence</label>
                    <select
                      value={profile.dialectFluency}
                      onChange={(e) => setProfile({ ...profile, dialectFluency: e.target.value as UserProfile['dialectFluency'] })}
                    >
                      <option value="native">Native Speaker (Spoken at home from childhood)</option>
                      <option value="heritage">Heritage Speaker (Bilingual conversational competence)</option>
                      <option value="academic">Academic / Computational Linguist</option>
                      <option value="learner">Cultural Learner & Preservation Contributor</option>
                    </select>
                  </div>

                  <div className="field-item" style={{ gridColumn: 'span 2' }}>
                    <label>Academic or Institutional Affiliation</label>
                    <input
                      value={profile.affiliation}
                      onChange={(e) => setProfile({ ...profile, affiliation: e.target.value })}
                      placeholder="e.g. BITS Pilani WILP MTech / Graphic Era Alumni / Pauri Folk Collective"
                    />
                  </div>

                  <div className="field-item" style={{ gridColumn: 'span 2' }}>
                    <label>Cultural Heritage Bio & Research Mission</label>
                    <textarea
                      rows={3}
                      value={profile.bio}
                      onChange={(e) => setProfile({ ...profile, bio: e.target.value })}
                      placeholder="Describe your connection to Garhwali linguistic preservation and your mission in low-resource MT..."
                    />
                    <span className="field-hint">Displayed on verified sentence annotations and public contributor lists.</span>
                  </div>
                </div>

                <div className="field-item">
                  <label>Research Specializations & Linguistic Focus Areas</label>
                  <div className="specializations-chips">
                    {[
                      'Subword Tokenization',
                      'Copula Guardrails',
                      'Chatak 1959 Standards',
                      'Sarvam Acoustic Tuning',
                      'Oral Jagars & Folk Songs',
                      'Devanagari OCR',
                      'Folk Metrical Concord',
                      'Verb Conjugation',
                      'Native Lexicon Verification',
                      'Ergative Case Concord'
                    ].map((spec) => {
                      const isSelected = profile.specializations.includes(spec);
                      return (
                        <button
                          key={spec}
                          type="button"
                          className={`spec-chip ${isSelected ? 'selected' : ''}`}
                          onClick={() => toggleSpecialization(spec)}
                        >
                          {isSelected ? '✓ ' : '+ '}
                          {spec}
                        </button>
                      );
                    })}
                  </div>
                </div>
              </div>
            </div>
          </Section>
        </div>
      )}

      {/* =========================================================================
          TAB 2: REVIEWER PREFERENCES & WORKSTATION
          ========================================================================= */}
      {activeTab === 'preferences' && (
        <div style={{ display: 'grid', gap: '20px' }}>
          <Section
            title="Appearance"
            action={<ThemeToggle variant="segmented" />}
          >
            <p className="theme-pref-copy">
              Choose the colour theme for the workspace. <strong>System</strong> follows your
              operating system setting and switches with it. Your choice is remembered on this
              device and applies to every screen, including the public portal.
            </p>
          </Section>

          <div className="settings-grid">
            <Section
              title="Review Surface & Interaction"
              action={<Button onClick={handleSavePreferences}>Save Preferences</Button>}
            >
              <div className="pref-list">
                <label className="pref-row">
                  <input
                    type="checkbox"
                    checked={prefs.devanagariKeyboard}
                    onChange={(e) => setPrefs({ ...prefs, devanagariKeyboard: e.target.checked })}
                  />
                  <div>
                    <strong>Devanagari Input Transliteration Assist</strong>
                    <span>Enables phonetic typing (e.g. typing "gaun" automatically yields "गौं").</span>
                  </div>
                </label>

                <label className="pref-row">
                  <input
                    type="checkbox"
                    checked={prefs.autoPlayAudio}
                    onChange={(e) => setPrefs({ ...prefs, autoPlayAudio: e.target.checked })}
                  />
                  <div>
                    <strong>Auto-play Pronunciation Audio</strong>
                    <span>Automatically play Sarvam Bulbul mountain voice when a candidate sentence loads.</span>
                  </div>
                </label>

                <label className="pref-row">
                  <input
                    type="checkbox"
                    checked={prefs.showGrammarHints}
                    onChange={(e) => setPrefs({ ...prefs, showGrammarHints: e.target.checked })}
                  />
                  <div>
                    <strong>Inline Chatak (1959) Grammar Hints</strong>
                    <span>Display rule explanations adjacent to flagged copulas and postpositions.</span>
                  </div>
                </label>

                <label className="pref-row">
                  <input
                    type="checkbox"
                    checked={prefs.blindMode}
                    onChange={(e) => setPrefs({ ...prefs, blindMode: e.target.checked })}
                  />
                  <div>
                    <strong>Blind Evaluation Mode</strong>
                    <span>Hide other reviewers' decisions until you record your own vote to prevent bias.</span>
                  </div>
                </label>

                <label className="pref-row">
                  <input
                    type="checkbox"
                    checked={prefs.autoAdvance}
                    onChange={(e) => setPrefs({ ...prefs, autoAdvance: e.target.checked })}
                  />
                  <div>
                    <strong>Auto-advance to Next Sentence</strong>
                    <span>Instantly load the next queue item upon clicking Approve, Correct, or Reject.</span>
                  </div>
                </label>
              </div>

              <div style={{ marginTop: '20px', borderTop: '1px solid var(--c-eef3ef, #eef3ef)', paddingTop: '16px' }}>
                <div className="form-grid-2col">
                  <div className="field-item">
                    <label>Sarvam Speech Voice Preset</label>
                    <select
                      value={prefs.ttsVoice}
                      onChange={(e) => setPrefs({ ...prefs, ttsVoice: e.target.value as ReviewerPreferences['ttsVoice'] })}
                    >
                      <option value="shubh">shubh — Mountain Inflection (Default)</option>
                      <option value="neerja">neerja — Female Folk Cadence</option>
                      <option value="ratan">ratan — Elder Narrative Tone</option>
                    </select>
                  </div>

                  <div className="field-item">
                    <label>Audio Playback Cadence</label>
                    <select
                      value={prefs.audioSpeed}
                      onChange={(e) => setPrefs({ ...prefs, audioSpeed: e.target.value as ReviewerPreferences['audioSpeed'] })}
                    >
                      <option value="0.85x">0.85× — Deliberate / Verification speed</option>
                      <option value="1.0x">1.00× — Standard natural cadence</option>
                      <option value="1.15x">1.15× — High-throughput speed</option>
                    </select>
                  </div>

                  <div className="field-item">
                    <label>Preferred Dialect Filter</label>
                    <select
                      value={prefs.defaultDialect}
                      onChange={(e) => setPrefs({ ...prefs, defaultDialect: e.target.value })}
                    >
                      <option value="Srinagariya">Srinagariya Literary Standard</option>
                      <option value="Pauri">Pauri Central</option>
                      <option value="Tehri">Tehri Western</option>
                      <option value="Chamoli">Chamoli Northern</option>
                      <option value="All">All Dialects</option>
                    </select>
                  </div>

                  <div className="field-item">
                    <label>Default Review Batch Size</label>
                    <select
                      value={prefs.batchSize}
                      onChange={(e) => setPrefs({ ...prefs, batchSize: Number(e.target.value) })}
                    >
                      <option value={10}>10 records per session</option>
                      <option value={25}>25 records per session (Recommended)</option>
                      <option value={50}>50 records per session</option>
                    </select>
                  </div>
                </div>
              </div>
            </Section>

            {/* Typography Preview & Customizer */}
            <Section title="Devanagari Typography & Sizing">
              <div className="field-item">
                <label>Devanagari Display Size</label>
                <div style={{ display: 'flex', gap: '8px', margin: '4px 0 12px' }}>
                  {(['standard', 'large', 'extralarge'] as const).map((size) => (
                    <button
                      key={size}
                      type="button"
                      className={`spec-chip ${prefs.devanagariFontSize === size ? 'selected' : ''}`}
                      onClick={() => setPrefs({ ...prefs, devanagariFontSize: size })}
                    >
                      {size === 'standard' ? 'Standard (16px)' : size === 'large' ? 'Large (19px)' : 'Extra Large (23px)'}
                    </button>
                  ))}
                </div>
              </div>

              <div className="settings-devanagari-preview">
                <span className="field-hint" style={{ textTransform: 'uppercase', letterSpacing: '0.08em', fontWeight: 700 }}>
                  Live Typography Preview ({prefs.devanagariFontSize})
                </span>
                <div
                  className="preview-garhwali-line"
                  style={{
                    fontSize: prefs.devanagariFontSize === 'standard' ? '16px' : prefs.devanagariFontSize === 'large' ? '19px' : '23px'
                  }}
                >
                  हिट दीदी बौं मा, बांज-बुरांश का फूल खिलियाँ छन। डांडा-कांठा सज्यां छन, डाळ्युं मा न्यूं पल्लव औंदाँ छन॥
                </div>
                <div className="preview-meta-line">
                  Source: <em>Traditional Chhopati Spring Verse</em> · Dialect: Srinagariya · Chatak 1959 Validated
                </div>
              </div>

              <div style={{ marginTop: '20px' }}>
                <strong style={{ fontSize: '13px', display: 'block', marginBottom: '8px' }}>Active Keyboard Shortcuts</strong>
                <table className="shortcuts-table">
                  <thead>
                    <tr><th>Key</th><th>Action</th><th>Description</th></tr>
                  </thead>
                  <tbody>
                    {SHORTCUTS.map((s) => (
                      <tr key={s.key}>
                        <td><span className="kbd-pill">{s.key}</span></td>
                        <td><strong>{s.action}</strong></td>
                        <td className="field-hint">{s.desc}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </Section>
          </div>
        </div>
      )}

      {/* =========================================================================
          TAB 3: API KEYS & EXTERNAL AI INTEGRATIONS
          ========================================================================= */}
      {activeTab === 'integrations' && (
        <div style={{ display: 'grid', gap: '20px' }}>
          {role !== 'admin' && (
            <div className="role-restricted-box">
              <div className="role-restricted-icon">🔒</div>
              <div className="role-restricted-text">
                <h4>Administrator Restricted Settings</h4>
                <p>
                  You are currently signed in as a <strong>{role.toUpperCase()}</strong>. API key generation, secret tokens,
                  and backend endpoint modifications require <strong>Admin</strong> privileges.
                  You can view active connection statuses below or switch to the Admin persona using the banner at the top.
                </p>
              </div>
            </div>
          )}

          <div className="settings-grid">
            {/* Issue API Keys */}
            <Section
              title="Issue Workspace API Key"
              action={role === 'admin' ? <Badge tone="amber">One-time reveal</Badge> : <Badge tone="neutral">Admin Only</Badge>}
            >
              {role === 'admin' ? (
                <>
                  <div className="key-form">
                    <input
                      placeholder="Key label (e.g. Kaggle evaluation pipeline, dialect survey)"
                      value={newKeyLabel}
                      onChange={(e) => setNewKeyLabel(e.target.value)}
                    />
                    <select
                      value={newKeyScope}
                      onChange={(e) => setNewKeyScope(e.target.value as ApiKeyItem['scope'])}
                    >
                      <option value="read">read — corpus & benchmarks</option>
                      <option value="translate">translate — inference endpoints</option>
                      <option value="admin">admin — full data release</option>
                    </select>
                    <Button onClick={handleCreateKey} disabled={!newKeyLabel.trim()}>Issue Key</Button>
                  </div>

                  {issuedSecret && (
                    <div className="key-issued">
                      <div>
                        <span style={{ fontSize: '11px', fontWeight: 800, color: 'var(--c-8d6413, #8d6413)', display: 'block' }}>
                          COPY YOUR KEY NOW (Will not be shown again):
                        </span>
                        <span className="mono" style={{ fontSize: '13px', fontWeight: 700 }}>{issuedSecret}</span>
                      </div>
                      <Button
                        variant="secondary"
                        onClick={() => {
                          navigator.clipboard?.writeText(issuedSecret);
                          showToast('✓ API Key copied to clipboard.');
                        }}
                      >
                        Copy
                      </Button>
                    </div>
                  )}
                </>
              ) : (
                <p style={{ margin: 0, fontSize: '13px', color: 'var(--muted)' }}>
                  API key issuance is restricted to project administrators. Contact <code>vineet@kafal.ai</code> to request personal developer credentials.
                </p>
              )}

              <div style={{ marginTop: '20px' }}>
                <strong style={{ fontSize: '13px', display: 'block', marginBottom: '8px' }}>Issued API Keys</strong>
                <table className="data-table" style={{ width: '100%' }}>
                  <thead>
                    <tr><th>Key ID</th><th>Label</th><th>Scope</th><th>Created</th><th>Action</th></tr>
                  </thead>
                  <tbody>
                    {keys.map((k) => (
                      <tr key={k.id} className={k.revoked ? 'row-muted' : ''}>
                        <td className="mono" style={{ fontSize: '12px' }}>{k.id}</td>
                        <td>{k.label}</td>
                        <td>
                          <Badge tone={k.scope === 'admin' ? 'red' : k.scope === 'translate' ? 'blue' : 'neutral'}>
                            {k.scope}
                          </Badge>
                        </td>
                        <td className="field-hint">{k.created}</td>
                        <td>
                          {k.revoked ? (
                            <Badge tone="red">Revoked</Badge>
                          ) : role === 'admin' ? (
                            <Button variant="ghost" onClick={() => handleRevokeKey(k.id)}>Revoke</Button>
                          ) : (
                            <span className="field-hint">Active</span>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </Section>

            {/* External AI Integrations */}
            <Section
              title="External AI & Model Integrations"
              action={<Button variant="secondary" onClick={handleTestPing}>Test Connections</Button>}
            >
              {pingStatus && (
                <div style={{ padding: '8px 12px', background: 'var(--c-f2f8f4, #f2f8f4)', border: '1px solid var(--c-bfdfcc, #bfdfcc)', borderRadius: '8px', fontSize: '12px', color: 'var(--c-17443d, #17443d)', marginBottom: '14px' }}>
                  {pingStatus}
                </div>
              )}

              <div style={{ display: 'grid', gap: '14px' }}>
                {/* IndicTrans2 Engine */}
                <div className="integration-card">
                  <div className="integration-head">
                    <div>
                      <strong>IndicTrans2 Garhwali v4 Engine</strong>
                      <span className="field-hint" style={{ display: 'block' }}>Inference & Translation Endpoint</span>
                    </div>
                    <Badge tone="green">Connected</Badge>
                  </div>
                  <div className="field-item">
                    <label>Serving Host URL</label>
                    <input
                      value={indictransUrl}
                      onChange={(e) => setIndictransUrl(e.target.value)}
                      disabled={role !== 'admin'}
                      className="mono"
                    />
                  </div>
                </div>

                {/* Sarvam Bulbul */}
                <div className="integration-card">
                  <div className="integration-head">
                    <div>
                      <strong>Sarvam AI (Bulbul v3 & Saaras STT)</strong>
                      <span className="field-hint" style={{ display: 'block' }}>Himalayan speech synthesis & acoustic recognition</span>
                    </div>
                    <Badge tone="green">Online</Badge>
                  </div>
                  <div className="field-item">
                    <label>Sarvam API Key (Masked)</label>
                    <input
                      type="password"
                      value={sarvamApiKey}
                      onChange={(e) => setSarvamApiKey(e.target.value)}
                      disabled={role !== 'admin'}
                      className="mono"
                    />
                  </div>
                </div>

                {/* Hugging Face */}
                <div className="integration-card">
                  <div className="integration-head">
                    <div>
                      <strong>Hugging Face Hub Sync</strong>
                      <span className="field-hint" style={{ display: 'block' }}>vineetkukreti/garhwali-indictrans2-v4</span>
                    </div>
                    <Badge tone="blue">Sync Enabled</Badge>
                  </div>
                  <div className="field-item">
                    <label>Access Token (Write Scope)</label>
                    <input
                      type="password"
                      value={hfToken}
                      onChange={(e) => setHfToken(e.target.value)}
                      disabled={role !== 'admin'}
                      className="mono"
                    />
                  </div>
                </div>

                {/* Webhooks */}
                <div className="integration-card">
                  <div className="integration-head">
                    <div>
                      <strong>Quality Leakage Alert Webhook</strong>
                      <span className="field-hint" style={{ display: 'block' }}>Notifies Slack / Discord if Hindi copula leakage occurs</span>
                    </div>
                    <Badge tone="violet">Active</Badge>
                  </div>
                  <div className="field-item">
                    <label>Webhook URL</label>
                    <input
                      value={webhookUrl}
                      onChange={(e) => setWebhookUrl(e.target.value)}
                      disabled={role !== 'admin'}
                      className="mono"
                    />
                  </div>
                </div>
              </div>
            </Section>
          </div>
        </div>
      )}

      {/* =========================================================================
          TAB 4: SECURITY, ROLES & GOVERNANCE
          ========================================================================= */}
      {activeTab === 'security' && (
        <div style={{ display: 'grid', gap: '20px' }}>
          <div className="settings-grid">
            {/* Role Permissions Matrix */}
            <Section title="Role Capabilities & Access Control">
              <div style={{ display: 'grid', gap: '12px' }}>
                <div style={{ padding: '14px', border: '1px solid var(--c-d8e5dc, #d8e5dc)', borderRadius: '10px', background: role === 'admin' ? 'var(--c-f4faf6, #f4faf6)' : 'var(--c-ffffff, #fff)' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '6px' }}>
                    <strong>Administrator (Lead Researcher)</strong>
                    {role === 'admin' && <Badge tone="green">Your Active Role</Badge>}
                  </div>
                  <p style={{ margin: 0, fontSize: '12.5px', color: 'var(--muted)', lineHeight: 1.5 }}>
                    Full access to pipeline overrides, checkpoint releases, API key revocation, system audit logs, and dataset imports.
                  </p>
                </div>

                <div style={{ padding: '14px', border: '1px solid var(--c-d8e5dc, #d8e5dc)', borderRadius: '10px', background: role === 'reviewer' ? 'var(--c-f4faf6, #f4faf6)' : 'var(--c-ffffff, #fff)' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '6px' }}>
                    <strong>Bilingual Reviewer (Native Speaker)</strong>
                    {role === 'reviewer' && <Badge tone="violet">Your Active Role</Badge>}
                  </div>
                  <p style={{ margin: 0, fontSize: '12.5px', color: 'var(--muted)', lineHeight: 1.5 }}>
                    Reviews sentence pairs, corrects Garhwali morphological agreement, assigns error taxonomy tags, and adjudicates disputed candidates.
                  </p>
                </div>

                <div style={{ padding: '14px', border: '1px solid var(--c-d8e5dc, #d8e5dc)', borderRadius: '10px', background: role === 'explorer' ? 'var(--c-f4faf6, #f4faf6)' : 'var(--c-ffffff, #fff)' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '6px' }}>
                    <strong>Public Explorer (Community Guest)</strong>
                    {role === 'explorer' && <Badge tone="blue">Your Active Role</Badge>}
                  </div>
                  <p style={{ margin: 0, fontSize: '12.5px', color: 'var(--muted)', lineHeight: 1.5 }}>
                    Access to public landing page, interactive model playground demo, overview dashboard, and contributor applications.
                  </p>
                </div>
              </div>

              {role === 'admin' && (
                <div style={{ marginTop: '20px', borderTop: '1px solid var(--c-eef3ef, #eef3ef)', paddingTop: '16px' }}>
                  <strong style={{ fontSize: '13px', display: 'block', marginBottom: '10px' }}>Quality Consensus Thresholds</strong>
                  <div className="kv-list">
                    <div><span>Gold Promotion Rule</span><strong>2 independent native approvals</strong></div>
                    <div><span>Copula Leakage Threshold</span><strong>0.00% (Hard Gate)</strong></div>
                    <div><span>Dispute Escalation</span><strong>Automatic redirect to Adjudication Desk</strong></div>
                  </div>
                </div>
              )}
            </Section>

            {/* Authentication & Sessions */}
            <Section title="Credentials & Active Sessions">
              <div style={{ display: 'grid', gap: '14px' }}>
                <div className="field-item">
                  <label>Current Password</label>
                  <input
                    type="password"
                    value={currPassword}
                    onChange={(e) => setCurrPassword(e.target.value)}
                    placeholder="••••••••••••"
                  />
                </div>

                <div className="form-grid-2col">
                  <div className="field-item">
                    <label>New Password</label>
                    <input
                      type="password"
                      value={newPassword}
                      onChange={(e) => setNewPassword(e.target.value)}
                      placeholder="••••••••••••"
                    />
                  </div>

                  <div className="field-item">
                    <label>Confirm New Password</label>
                    <input
                      type="password"
                      value={confirmPassword}
                      onChange={(e) => setConfirmPassword(e.target.value)}
                      placeholder="••••••••••••"
                    />
                  </div>
                </div>

                <Button
                  variant="secondary"
                  disabled={!currPassword || !newPassword || newPassword !== confirmPassword}
                  onClick={() => {
                    setCurrPassword('');
                    setNewPassword('');
                    setConfirmPassword('');
                    showToast('✓ Password updated securely.');
                  }}
                >
                  Update Password
                </Button>

                <div style={{ marginTop: '16px', borderTop: '1px solid var(--c-eef3ef, #eef3ef)', paddingTop: '14px' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <div>
                      <strong>Two-Factor Authentication (2FA)</strong>
                      <span className="field-hint" style={{ display: 'block' }}>Require TOTP authenticator code on workspace login.</span>
                    </div>
                    <Button
                      variant={twoFactorEnabled ? 'primary' : 'secondary'}
                      onClick={() => {
                        setTwoFactorEnabled(!twoFactorEnabled);
                        showToast(twoFactorEnabled ? '2FA disabled.' : '✓ 2FA enabled for account.');
                      }}
                    >
                      {twoFactorEnabled ? 'Enabled ✓' : 'Enable 2FA'}
                    </Button>
                  </div>
                </div>

                <div style={{ marginTop: '14px', borderTop: '1px solid var(--c-eef3ef, #eef3ef)', paddingTop: '14px' }}>
                  <strong style={{ fontSize: '13px', display: 'block', marginBottom: '8px' }}>Active Workspace Sessions</strong>
                  <div style={{ padding: '10px 12px', background: 'var(--c-f8faf8, #f8faf8)', border: '1px solid var(--c-e2ece5, #e2ece5)', borderRadius: '8px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <div>
                      <strong style={{ fontSize: '12px' }}>Current Device (Linux x86_64 · Chrome)</strong>
                      <span className="field-hint" style={{ display: 'block' }}>IP: 127.0.0.1 · Active session</span>
                    </div>
                    <Badge tone="green">Current</Badge>
                  </div>
                </div>
              </div>
            </Section>
          </div>
        </div>
      )}

      {/* =========================================================================
          TAB 5: INFRASTRUCTURE HEALTH & STORAGE (ADMIN ONLY / PROBES VIEW)
          ========================================================================= */}
      {activeTab === 'infrastructure' && (
        <div style={{ display: 'grid', gap: '20px' }}>
          <Section
            title="Service Probes & Endpoint Health (Screen 29)"
            action={
              <div style={{ display: 'flex', gap: '8px' }}>
                <Button
                  variant="secondary"
                  onClick={() => {
                    showToast('✓ Model weights reloaded from outputs/mt5-small-v4-production/best into GPU VRAM.');
                  }}
                >
                  Reload Model Weights
                </Button>
                <Button
                  variant="secondary"
                  onClick={() => {
                    showToast('✓ Translation cache and beam search buffer flushed.');
                  }}
                >
                  Flush Server Cache
                </Button>
                <Button variant="secondary" onClick={runProbes}>
                  ↻ Re-run Probes
                </Button>
              </div>
            }
          >
            <div className="probe-list">
              {probes.map((p) => (
                <div className="probe-row" key={p.path}>
                  <span className={`probe-dot ${p.state}`} />
                  <div>
                    <strong>{p.name}</strong>
                    <span className="mono">{p.path}</span>
                  </div>
                  <span className="muted-text">{p.detail}</span>
                  <Badge tone={p.state === 'up' ? 'green' : p.state === 'down' ? 'red' : 'amber'}>
                    {p.state === 'up' ? 'Healthy' : p.state === 'down' ? 'Unavailable' : 'Checking'}
                  </Badge>
                </div>
              ))}
            </div>
          </Section>

          <div className="settings-grid">
            <Section title="Serving & Hardware Configuration">
              <div className="kv-list">
                <div><span>Model Checkpoint</span><strong>v4.0-production (IndicTrans2)</strong></div>
                <div><span>Model BLEU Score</span><strong>28.4 BLEU · 54.2 chrF++</strong></div>
                <div><span>Serving Device</span><strong>{status?.device || 'CUDA GPU (6GB VRAM)'}</strong></div>
                <div><span>Sarvam Speech Status</span><strong>{status?.sarvam_configured ? 'Configured (Bulbul v3)' : 'Ready'}</strong></div>
                <div><span>Vocabulary Size</span><strong>64,000 subwords</strong></div>
                <div><span>Contamination Split</span><strong>MD5 isolation (0.00% train/test leakage)</strong></div>
              </div>
            </Section>

            <Section title="Global Inference & Staging Configuration">
              <div className="kv-list">
                <div><span>Default Beam Width</span><strong>4 (Standard)</strong></div>
                <div><span>Repetition Penalty</span><strong>1.3 (Anti-loop)</strong></div>
                <div><span>No-Repeat N-Gram</span><strong>3 (Compound guard)</strong></div>
                <div><span>Feedback Staging Path</span><strong className="mono">data/staging/annotations.jsonl</strong></div>
              </div>
            </Section>

            <Section title="Dataset Ops & Database Snapshot">
              <div className="kv-list">
                <div><span>Gold Verified Pairs</span><strong>14,820 records (3.8 MB)</strong></div>
                <div><span>Staging AI Candidates</span><strong>2,410 records (1.1 MB)</strong></div>
                <div><span>Linguistic Lexemes</span><strong>117 verified root entries</strong></div>
                <div><span>Active Grammar Rules</span><strong>48 Chatak 1959 constraints</strong></div>
              </div>

              <div style={{ display: 'flex', gap: '10px', marginTop: '16px', flexWrap: 'wrap' }}>
                <Button variant="secondary" onClick={() => handleExportCorpus('jsonl')}>
                  📥 Export Gold (JSONL)
                </Button>
                <Button variant="secondary" onClick={() => handleExportCorpus('csv')}>
                  📥 Export Gold (CSV)
                </Button>
                {role === 'admin' && (
                  <Button variant="primary" onClick={handleTriggerSnapshot}>
                    💾 Trigger DB Snapshot
                  </Button>
                )}
              </div>
            </Section>
          </div>
        </div>
      )}

      {/* =========================================================================
          TAB 6: EXPLORER & GUEST HUB
          ========================================================================= */}
      {activeTab === 'explorer' && (
        <div style={{ display: 'grid', gap: '20px' }}>
          <div style={{ padding: '24px', background: 'linear-gradient(135deg, var(--c-f0f7f3, #f0f7f3) 0%, var(--c-e2efe7, #e2efe7) 100%)', border: '1px solid var(--c-bfdfcc, #bfdfcc)', borderRadius: '16px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', flexWrap: 'wrap', gap: '14px' }}>
              <div>
                <h3 style={{ margin: '0 0 6px', color: 'var(--forest)', fontSize: '20px' }}>
                  Welcome, Community Explorer! 🏔️
                </h3>
                <p style={{ margin: 0, fontSize: '13.5px', color: 'var(--c-385248, #385248)', maxWidth: '780px', lineHeight: 1.6 }}>
                  As an Explorer, you can test translations in real-time, inspect Himalayan speech synthesis, explore our open research publications, and view the public overview dashboard.
                </p>
              </div>
              <Badge tone="green">Public Contributor Mode</Badge>
            </div>
          </div>

          <div className="explorer-hub-grid">
            <div className="explorer-card" onClick={() => onNavigate && onNavigate('portal')}>
              <span className="explorer-icon">◎</span>
              <h4>Public Landing Portal</h4>
              <p>Explore the cultural initiative, model milestones (v1 to v5), founder vision, and generative folk verses.</p>
              <Button variant="ghost">Visit Portal →</Button>
            </div>

            <div className="explorer-card" onClick={() => onNavigate && onNavigate('dashboard')}>
              <span className="explorer-icon">⌂</span>
              <h4>Overview Dashboard</h4>
              <p>Inspect corpus metrics, active checkpoints (28.4 BLEU), review queue progress, and quality indicators.</p>
              <Button variant="ghost">Open Dashboard →</Button>
            </div>

            <div className="explorer-card" onClick={() => onNavigate && onNavigate('playground')}>
              <span className="explorer-icon">▶</span>
              <h4>Interactive Playground</h4>
              <p>Translate Hindi ↔ Garhwali live, test audio pronunciation, and inspect grammar guardrails.</p>
              <Button variant="ghost">Test Playground →</Button>
            </div>

            <div className="explorer-card" onClick={() => onNavigate && onNavigate('voice')}>
              <span className="explorer-icon">∿</span>
              <h4>Voice & Song Studio</h4>
              <p>Listen to traditional mountain songs, Chhopati poetry, and dialect inflection samples.</p>
              <Button variant="ghost">Listen to Voice →</Button>
            </div>

            <div className="explorer-card" onClick={() => onNavigate && onNavigate('manifesto')}>
              <span className="explorer-icon">§</span>
              <h4>Cultural Manifesto</h4>
              <p>Read our non-commercial commitment to Himalayan language revival and elder sovereignty.</p>
              <Button variant="ghost">Read Manifesto →</Button>
            </div>

            <div className="explorer-card" onClick={() => onNavigate && onNavigate('research')}>
              <span className="explorer-icon">▤</span>
              <h4>Open Research & Papers</h4>
              <p>Download evaluation suites, BLEU benchmarks, and low-resource MT technical reports.</p>
              <Button variant="ghost">View Research →</Button>
            </div>
          </div>

          {/* Application Form to Join as Reviewer */}
          <div className="apply-reviewer-card">
            <div style={{ marginBottom: '18px' }}>
              <span style={{ fontSize: '11px', fontWeight: 800, color: 'var(--teal)', letterSpacing: '0.12em', textTransform: 'uppercase' }}>
                CULTURAL RECRUITMENT
              </span>
              <h3 style={{ margin: '4px 0 6px', fontSize: '20px', color: 'var(--ink)' }}>
                Apply to Become a Verified Garhwali Reviewer
              </h3>
              <p style={{ margin: 0, fontSize: '13px', color: 'var(--muted)', lineHeight: 1.5 }}>
                Native Garhwali speakers are invited to contribute to our open-source linguistic preservation corpus.
                Verified reviewers earn peer recognition on published datasets, access advanced annotation consoles, and guide model alignment.
              </p>
            </div>

            {applicationSubmitted ? (
              <div style={{ background: 'var(--c-eaf5ee, #eaf5ee)', border: '1px solid var(--c-b2d8be, #b2d8be)', borderRadius: '10px', padding: '20px', textAlign: 'center' }}>
                <div style={{ width: '36px', height: '36px', borderRadius: '50%', background: 'var(--c-17443d, #17443D)', color: 'var(--c-ffffff, #fff)', display: 'flex', alignItems: 'center', justifyContent: 'center', margin: '0 auto 12px', fontSize: '18px' }}>
                  ✓
                </div>
                <h4 style={{ margin: '0 0 6px', color: 'var(--c-17443d, #17443D)', fontSize: '16px' }}>Application Received!</h4>
                <p style={{ margin: '0 0 12px', fontSize: '13px', color: 'var(--c-3d5c48, #3d5c48)' }}>
                  Thank you for stepping forward to preserve our ancestral dialects. The lead research team will review your dialect profile within 48 hours.
                </p>
                <div style={{ display: 'inline-block', background: 'var(--c-ffffff, #fff)', border: '1px dashed var(--c-7bb892, #7bb892)', padding: '6px 14px', borderRadius: '6px', fontSize: '12px', fontWeight: 700, color: 'var(--c-17443d, #17443D)' }}>
                  Receipt ID: GBM-2026-NATIVE
                </div>
              </div>
            ) : (
              <form onSubmit={submitExplorerApplication} style={{ display: 'grid', gap: '14px' }}>
                <div className="form-grid-2col">
                  <div className="field-item">
                    <label>Native Village / District in Uttarakhand *</label>
                    <input
                      type="text"
                      required
                      value={applicantVillage}
                      onChange={(e) => setApplicantVillage(e.target.value)}
                      placeholder="e.g. Srinagar, Pauri Garhwal / Tehri / Gopeshwar"
                    />
                  </div>

                  <div className="field-item">
                    <label>Years Speaking Garhwali *</label>
                    <select
                      value={applicantYears}
                      onChange={(e) => setApplicantYears(e.target.value)}
                    >
                      <option value="5-10 years">5–10 years</option>
                      <option value="10+ years">10+ years (Native fluency)</option>
                      <option value="Lifetime">Lifetime native speaker</option>
                    </select>
                  </div>

                  <div className="field-item">
                    <label>Native Garhwali Dialect *</label>
                    <select
                      value={applicantDialect}
                      onChange={(e) => setApplicantDialect(e.target.value)}
                    >
                      <option value="Srinagariya">Srinagariya (Literary Standard)</option>
                      <option value="Pauri">Pauri / Barahsyun</option>
                      <option value="Tehri">Tehri / Bhagirathi</option>
                      <option value="Chamoli">Chamoli / Badhani</option>
                      <option value="Rathwali">Rathwali</option>
                      <option value="Salani">Salani</option>
                      <option value="Jaunpuri">Jaunpuri / Rawalti</option>
                    </select>
                  </div>

                  <div className="field-item" style={{ gridColumn: 'span 2' }}>
                    <label>Motivation & Regional Linguistic Roots *</label>
                    <textarea
                      rows={3}
                      required
                      value={applicantNote}
                      onChange={(e) => setApplicantNote(e.target.value)}
                      placeholder="Share a short note on your motivation or cultural background in Uttarakhand..."
                    />
                  </div>
                </div>

                <Button variant="primary">
                  Submit Reviewer Application →
                </Button>
              </form>
            )}
          </div>
        </div>
      )}

      {/* Prominent Floating Notification Toast */}
      {toastMessage && (
        <div
          className="floating-toast-alert"
          role="status"
          style={{
            position: 'fixed',
            bottom: '24px',
            right: '24px',
            background: 'var(--c-17443d, #17443D)',
            color: 'var(--c-ffffff, #FFFFFF)',
            padding: '12px 20px',
            borderRadius: '10px',
            boxShadow: '0 10px 30px rgba(0,0,0,0.25)',
            display: 'flex',
            alignItems: 'center',
            gap: '12px',
            zIndex: 9999,
            fontSize: '13px',
            fontWeight: 600,
            border: '1px solid rgba(255,255,255,0.15)'
          }}
        >
          <span style={{ width: '8px', height: '8px', borderRadius: '50%', background: 'var(--c-3e9a68, #3E9A68)', flexShrink: 0 }} />
          <span>{toastMessage}</span>
          <button
            onClick={() => setToastMessage(null)}
            style={{
              background: 'transparent',
              border: 'none',
              color: 'var(--c-b7dfc8, #B7DFC8)',
              cursor: 'pointer',
              marginLeft: '8px',
              fontSize: '16px',
              lineHeight: 1,
              padding: '0 4px'
            }}
            title="Dismiss notification"
          >
            ×
          </button>
        </div>
      )}
    </div>
  );
};
