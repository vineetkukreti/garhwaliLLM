import React, { useState } from 'react';
import { Route, UserRole } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';

type LoginProps = {
  onLogin: (email: string, role?: UserRole) => void;
  onNavigate: (route: Route) => void;
};

type ViewMode = 'signin' | 'request' | 'forgot_password' | 'receipt_request' | 'receipt_password';

type PersonaOption = {
  role: UserRole;
  name: string;
  email: string;
  title: string;
  badge: string;
  badgeTone: 'coral' | 'violet' | 'blue';
  icon: string;
  description: string;
  unlockedFeatures: string[];
  restrictedFeatures: string[];
};

const PERSONA_OPTIONS: PersonaOption[] = [
  {
    role: 'admin',
    name: 'Vineet Kukreti',
    email: 'vineet@kafal.ai',
    title: 'Lead Researcher & Admin',
    badge: '👑 Full Platform Admin',
    badgeTone: 'coral',
    icon: '👑',
    description: 'Full unconstrained system authority: training checkpoints, HuggingFace dataset publication, zero-leakage split verification, and GPU secret keys.',
    unlockedFeatures: [
      'All 27 Modules Unlocked',
      'Model Checkpoint Promotion',
      'HuggingFace Release Gates',
      'Zero-Leakage Split Gating',
      'Kaggle Dual-T4 & Sarvam API Keys',
      'User Management & Team RBAC'
    ],
    restrictedFeatures: []
  },
  {
    role: 'reviewer',
    name: 'Anita Sharma',
    email: 'anita.sharma@garhwali-review.org',
    title: 'Bilingual Native Reviewer',
    badge: '✍ Native Reviewer',
    badgeTone: 'violet',
    icon: '✍',
    description: 'Linguistic curation tier: triage incoming parallel sentences, vote on dialect variants, curate vernacular lexicon paradigms, and run blind reviews.',
    unlockedFeatures: [
      'Annotation Studio (IME keyboard)',
      'Review Queue (Approve / Reject)',
      'Sentence Pair Deep Review',
      'Lexicon & Morphology Studios',
      'Blind Quality Review',
      'Adjudication Desk',
      'Voice & Song Studio',
      'Data Reviewer AI Copilot'
    ],
    restrictedFeatures: [
      'Release Preview & HF Publication 🔒',
      'API Keys & Cloud Secrets 🔒',
      'User Management & Permissions 🔒',
      'Audit Trail Export 🔒'
    ]
  },
  {
    role: 'explorer',
    name: 'Priya Rawat',
    email: 'priya.explorer@gmail.com',
    title: 'Community Explorer & Guest',
    badge: '🔍 Community Explorer',
    badgeTone: 'blue',
    icon: '🔍',
    description: 'Community & guest tier: test interactive translations En/Hi ↔ Garhwali, experiment with Sarvam voice synthesis, and browse the public manifesto.',
    unlockedFeatures: [
      'Model Playground (Translate En/Hi ↔ Garhwali)',
      'Voice & Song Audio Studio',
      'Overview Dashboard',
      'Public Heritage Portal',
      'Open Research & Cultural Manifesto'
    ],
    restrictedFeatures: [
      'Annotation Studio 🔒',
      'Review Queue & Adjudication 🔒',
      'Lexicon & Morphology Editing 🔒',
      'Quality Analytics Dashboard 🔒',
      'Release Preview Gates 🔒',
      'API Keys & Secrets 🔒'
    ]
  }
];

export const Login: React.FC<LoginProps> = ({ onLogin, onNavigate }) => {
  const [mode, setMode] = useState<ViewMode>('signin');
  const [selectedRole, setSelectedRole] = useState<UserRole>('admin');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [rememberDevice, setRememberDevice] = useState(true);
  const [showPassword, setShowPassword] = useState(false);
  const [showPersonaTray, setShowPersonaTray] = useState(false);
  const [error, setError] = useState('');

  // Password recovery form state
  const [recoveryEmail, setRecoveryEmail] = useState('');
  const [recoveryError, setRecoveryError] = useState('');

  // Request access form state
  const [reqFullName, setReqFullName] = useState('Vineet Kukreti');
  const [reqInstitution, setReqInstitution] = useState('BITS Pilani');
  const [reqEmail, setReqEmail] = useState('vineet@example.org');
  const [reqRole, setReqRole] = useState('Reviewer');
  const [reqProficiency, setReqProficiency] = useState('Garhwali: Native · Hindi: Fluent');
  const [reqReason, setReqReason] = useState('I will review Garhwali translations and annotate dialect variation.');
  const [reqTrackingCode, setReqTrackingCode] = useState('');
  const [reqError, setReqError] = useState('');

  const activePersona = PERSONA_OPTIONS.find(p => p.role === selectedRole) || PERSONA_OPTIONS[0];

  const handleSelectPersona = (p: PersonaOption) => {
    setSelectedRole(p.role);
    setEmail(p.email);
    setPassword('password123');
    setError('');
  };

  const handleEmailChange = (val: string) => {
    setEmail(val);
    const lower = val.toLowerCase();
    if (lower.includes('anita') || lower.includes('reviewer')) {
      setSelectedRole('reviewer');
    } else if (lower.includes('priya') || lower.includes('explorer')) {
      setSelectedRole('explorer');
    } else if (lower.includes('vineet') || lower.includes('admin') || lower.includes('kafal.ai')) {
      setSelectedRole('admin');
    }
  };

  const handleSignIn = (event: React.FormEvent) => {
    event.preventDefault();
    if (!email.trim()) {
      setError('Please enter your approved email address.');
      return;
    }
    if (!password) {
      setError('Please enter your password.');
      return;
    }
    setError('');

    const lower = email.toLowerCase();
    const effectiveRole: UserRole =
      lower.includes('anita') || lower.includes('reviewer') ? 'reviewer' :
      lower.includes('priya') || lower.includes('explorer') ? 'explorer' :
      lower.includes('vineet') || lower.includes('admin') || lower.includes('kafal.ai') ? 'admin' :
      selectedRole;

    onLogin(email.trim(), effectiveRole);
  };

  const handleRecoverySubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!recoveryEmail.trim() || !recoveryEmail.includes('@')) {
      setRecoveryError('Please enter a valid reviewer email address.');
      return;
    }
    setRecoveryError('');
    setMode('receipt_password');
  };

  const handleRequestSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!reqFullName.trim()) {
      setReqError('Full name is required.');
      return;
    }
    if (!reqEmail.trim() || !reqEmail.includes('@')) {
      setReqError('A valid work email is required.');
      return;
    }
    if (!reqReason.trim()) {
      setReqError('Please explain why you need access to the corpus.');
      return;
    }
    setReqError('');
    const code = `KAFAL-ACC-${Math.floor(1000 + Math.random() * 9000)}-${Math.random().toString(36).substring(2, 6).toUpperCase()}`;
    setReqTrackingCode(code);
    setMode('receipt_request');
  };

  /* -------------------------------------------------------------------------- */
  /* SCREEN 02: SIGN IN (DjcyY)                                                 */
  /* -------------------------------------------------------------------------- */
  if (mode === 'signin') {
    return (
      <main className="login-page" style={{ padding: '40px 20px', minHeight: '100vh', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        {/* Top return bar */}
        <button
          type="button"
          className="login-back"
          onClick={() => onNavigate('portal')}
          style={{
            position: 'absolute',
            top: '24px',
            left: '32px',
            display: 'inline-flex',
            alignItems: 'center',
            gap: '8px',
            background: 'transparent',
            border: 'none',
            color: '#1B4332',
            fontWeight: 600,
            fontSize: '14px',
            cursor: 'pointer'
          }}
        >
          ← Back to public portal
        </button>

        {/* Two-column Authentication Shell (Km41C) */}
        <section
          className="login-auth-shell"
          aria-labelledby="login-title"
          style={{
            width: 'min(100%, 1060px)',
            background: '#FFFFFF',
            borderRadius: '24px',
            border: '1px solid #E2E8F0',
            boxShadow: '0 25px 70px rgba(8, 28, 21, 0.12)',
            overflow: 'hidden',
            display: 'grid',
            gridTemplateColumns: 'minmax(320px, 460px) minmax(340px, 1fr)',
            minHeight: '620px'
          }}
        >
          {/* Left Column: Auth Story (lSWDK) */}
          <aside
            id="lSWDK"
            style={{
              background: 'linear-gradient(165deg, #1B4332 0%, #081C15 100%)',
              color: '#FFFFFF',
              padding: '48px 40px',
              display: 'flex',
              flexDirection: 'column',
              justifyContent: 'space-between',
              position: 'relative'
            }}
          >
            <div>
              {/* Logo pill (MRzaG) */}
              <div
                id="MRzaG"
                style={{
                  display: 'inline-flex',
                  alignItems: 'center',
                  gap: '10px',
                  background: 'rgba(82, 183, 136, 0.15)',
                  border: '1px solid rgba(82, 183, 136, 0.35)',
                  padding: '6px 14px',
                  borderRadius: '100px',
                  marginBottom: '32px'
                }}
              >
                <span
                  id="Dk6P6"
                  className="font-indic"
                  style={{
                    display: 'inline-flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    width: '26px',
                    height: '26px',
                    background: '#52B788',
                    color: '#081C15',
                    borderRadius: '50%',
                    fontWeight: 800,
                    fontSize: '14px',
                    lineHeight: 1.6
                  }}
                >
                  क
                </span>
                <span style={{ fontSize: '13px', fontWeight: 700, letterSpacing: '0.04em', color: '#D8F3DC' }}>
                  कafal AI Research
                </span>
              </div>

              {/* Story Title (x3J18N) */}
              <h2
                id="x3J18N"
                style={{
                  fontSize: '32px',
                  fontWeight: 800,
                  lineHeight: '1.25',
                  color: '#FFFFFF',
                  margin: '0 0 16px 0',
                  letterSpacing: '-0.02em'
                }}
              >
                Every decision leaves evidence.
              </h2>

              {/* Story Text (q0rhVe) */}
              <p
                id="q0rhVe"
                style={{
                  fontSize: '15px',
                  lineHeight: '1.65',
                  color: '#B7E4C7',
                  margin: '0 0 28px 0'
                }}
              >
                Reviewers see the sentence, provenance, grammar flags and prior decisions—without losing the context needed for trustworthy annotation.
              </p>

              {/* Rigor Guarantees */}
              <div style={{ display: 'grid', gap: '12px', marginBottom: '28px' }}>
                <div style={{ display: 'flex', alignItems: 'flex-start', gap: '10px' }}>
                  <span style={{ color: '#52B788', fontSize: '16px', lineHeight: '1.2' }}>✓</span>
                  <span style={{ fontSize: '13px', color: '#E8F5E9', lineHeight: '1.4' }}>
                    <strong>Cryptographic Provenance:</strong> Every pair traced to village base, collector, and audio timestamp.
                  </span>
                </div>
                <div style={{ display: 'flex', alignItems: 'flex-start', gap: '10px' }}>
                  <span style={{ color: '#52B788', fontSize: '16px', lineHeight: '1.2' }}>✓</span>
                  <span style={{ fontSize: '13px', color: '#E8F5E9', lineHeight: '1.4' }}>
                    <strong>Double-Blind Consensus:</strong> Inter-annotator agreement score (Cohen's κ) before promotion.
                  </span>
                </div>
                <div style={{ display: 'flex', alignItems: 'flex-start', gap: '10px' }}>
                  <span style={{ color: '#52B788', fontSize: '16px', lineHeight: '1.2' }}>✓</span>
                  <span style={{ fontSize: '13px', color: '#E8F5E9', lineHeight: '1.4' }}>
                    <strong>Dialect Invariance:</strong> Srinagar, Tehri, Chamoli, Pauri, Uttarkashi, and Rudraprayag standards.
                  </span>
                </div>
              </div>
            </div>

            {/* Quick Persona Selector Drawer */}
            <div
              style={{
                borderTop: '1px solid rgba(255,255,255,0.15)',
                paddingTop: '20px'
              }}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
                <span style={{ fontSize: '11px', textTransform: 'uppercase', letterSpacing: '0.08em', color: '#95D5B2', fontWeight: 700 }}>
                  Demo / Quick Role Fill
                </span>
                <button
                  type="button"
                  onClick={() => setShowPersonaTray(!showPersonaTray)}
                  style={{
                    background: 'transparent',
                    border: 'none',
                    color: '#D8F3DC',
                    fontSize: '11px',
                    textDecoration: 'underline',
                    cursor: 'pointer'
                  }}
                >
                  {showPersonaTray ? 'Hide selector' : 'Switch persona'}
                </button>
              </div>

              {/* Persona Buttons */}
              <div style={{ display: 'flex', gap: '8px', flexWrap: 'wrap' }}>
                {PERSONA_OPTIONS.map((p) => {
                  const isSelected = selectedRole === p.role;
                  return (
                    <button
                      key={p.role}
                      type="button"
                      onClick={() => handleSelectPersona(p)}
                      style={{
                        padding: '6px 12px',
                        borderRadius: '8px',
                        border: isSelected ? '1px solid #52B788' : '1px solid rgba(255,255,255,0.18)',
                        background: isSelected ? 'rgba(82, 183, 136, 0.25)' : 'rgba(255,255,255,0.06)',
                        color: isSelected ? '#FFFFFF' : '#D8F3DC',
                        fontSize: '12px',
                        fontWeight: isSelected ? 700 : 500,
                        cursor: 'pointer',
                        display: 'inline-flex',
                        alignItems: 'center',
                        gap: '6px',
                        transition: 'all 0.15s ease'
                      }}
                    >
                      <span>{p.icon}</span>
                      <span>{p.name.split(' ')[0]}</span>
                    </button>
                  );
                })}
              </div>

              {showPersonaTray && (
                <div
                  style={{
                    marginTop: '12px',
                    padding: '12px',
                    borderRadius: '8px',
                    background: 'rgba(0,0,0,0.25)',
                    fontSize: '11px',
                    color: '#D8F3DC'
                  }}
                >
                  <p style={{ margin: '0 0 6px 0', fontWeight: 600 }}>Active Role: {activePersona.title}</p>
                  <p style={{ margin: 0, color: '#B7E4C7', lineHeight: 1.4 }}>{activePersona.description}</p>
                </div>
              )}
            </div>
          </aside>

          {/* Right Column: Sign In Form Area (L8YHRt) */}
          <div
            id="L8YHRt"
            style={{
              padding: '52px 48px',
              display: 'flex',
              flexDirection: 'column',
              justifyContent: 'center'
            }}
          >
            {/* Header copy */}
            <div style={{ marginBottom: '28px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '10px', marginBottom: '8px' }}>
                <img src={kafalIcon} alt="कafal AI" style={{ width: '36px', height: '36px', objectFit: 'contain', borderRadius: '8px' }} />
                <span style={{ fontSize: '11px', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.08em', color: '#1B4332' }}>
                  Secure Workspace Sign In
                </span>
              </div>
              <h1
                id="To7E5"
                style={{
                  fontSize: '28px',
                  fontWeight: 800,
                  color: '#081C15',
                  margin: '0 0 6px 0',
                  letterSpacing: '-0.02em'
                }}
              >
                Welcome back
              </h1>
              <p
                id="n8IStd"
                style={{
                  fontSize: '14px',
                  color: '#64748B',
                  margin: 0,
                  lineHeight: '1.5'
                }}
              >
                Sign in with your approved reviewer account.
              </p>
            </div>

            {/* Credentials Form */}
            <form onSubmit={handleSignIn} style={{ display: 'grid', gap: '16px' }}>
              {/* Email Address Field (PoSIf) */}
              <div
                id="PoSIf"
                style={{
                  display: 'flex',
                  flexDirection: 'column',
                  gap: '6px'
                }}
              >
                <label
                  htmlFor="login-email"
                  id="OllGR"
                  style={{
                    fontSize: '12px',
                    fontWeight: 700,
                    color: '#334155',
                    textTransform: 'uppercase',
                    letterSpacing: '0.04em'
                  }}
                >
                  Email address
                </label>
                <input
                  id="login-email"
                  type="email"
                  value={email}
                  onChange={(e) => handleEmailChange(e.target.value)}
                  autoComplete="email"
                  placeholder="reviewer@example.org"
                  style={{
                    width: '100%',
                    border: '1px solid #CBD5E1',
                    borderRadius: '10px',
                    padding: '12px 14px',
                    fontSize: '14px',
                    color: '#081C15',
                    background: '#F8FAFC',
                    outline: 'none',
                    boxSizing: 'border-box'
                  }}
                />
              </div>

              {/* Password Field (l70Uu) */}
              <div
                id="l70Uu"
                style={{
                  display: 'flex',
                  flexDirection: 'column',
                  gap: '6px'
                }}
              >
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <label
                    htmlFor="login-password"
                    id="Qurix"
                    style={{
                      fontSize: '12px',
                      fontWeight: 700,
                      color: '#334155',
                      textTransform: 'uppercase',
                      letterSpacing: '0.04em'
                    }}
                  >
                    Password
                  </label>
                  <button
                    type="button"
                    onClick={() => setShowPassword(!showPassword)}
                    style={{
                      background: 'none',
                      border: 'none',
                      color: '#64748B',
                      fontSize: '12px',
                      cursor: 'pointer',
                      padding: 0
                    }}
                  >
                    {showPassword ? 'Hide' : 'Show'}
                  </button>
                </div>
                <input
                  id="login-password"
                  type={showPassword ? 'text' : 'password'}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  autoComplete="current-password"
                  placeholder="••••••••••••"
                  style={{
                    width: '100%',
                    border: '1px solid #CBD5E1',
                    borderRadius: '10px',
                    padding: '12px 14px',
                    fontSize: '14px',
                    color: '#081C15',
                    background: '#F8FAFC',
                    outline: 'none',
                    boxSizing: 'border-box'
                  }}
                />
              </div>

              {/* Options row (ma6Ci) */}
              <div
                id="ma6Ci"
                style={{
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  marginTop: '2px'
                }}
              >
                <label
                  id="z9etdA"
                  style={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: '8px',
                    fontSize: '13px',
                    color: '#475569',
                    cursor: 'pointer',
                    userSelect: 'none'
                  }}
                >
                  <input
                    type="checkbox"
                    checked={rememberDevice}
                    onChange={(e) => setRememberDevice(e.target.checked)}
                    style={{ width: '15px', height: '15px', accentColor: '#1B4332' }}
                  />
                  <span>Remember this device</span>
                </label>

                <button
                  type="button"
                  id="rl9mM"
                  onClick={() => setMode('forgot_password')}
                  style={{
                    background: 'none',
                    border: 'none',
                    color: '#1B4332',
                    fontSize: '13px',
                    fontWeight: 600,
                    cursor: 'pointer',
                    textDecoration: 'none'
                  }}
                >
                  Forgot password?
                </button>
              </div>

              {error && (
                <div
                  role="alert"
                  style={{
                    color: '#B91C1C',
                    background: '#FEF2F2',
                    border: '1px solid #FCA5A5',
                    borderRadius: '8px',
                    padding: '10px 14px',
                    fontSize: '13px',
                    display: 'flex',
                    alignItems: 'center',
                    gap: '8px'
                  }}
                >
                  <span>⚠️</span>
                  <span>{error}</span>
                </div>
              )}

              {/* Sign In Submit (NOC8M) */}
              <button
                type="submit"
                id="NOC8M"
                style={{
                  marginTop: '6px',
                  background: '#1B4332',
                  color: '#FFFFFF',
                  border: 'none',
                  borderRadius: '10px',
                  padding: '13px 20px',
                  fontSize: '14px',
                  fontWeight: 700,
                  cursor: 'pointer',
                  display: 'flex',
                  justifyContent: 'center',
                  alignItems: 'center',
                  gap: '8px',
                  transition: 'background 0.15s ease'
                }}
              >
                <span>Sign in</span>
                <span>→</span>
              </button>
            </form>

            {/* Access Help / Request access link (d6VRa / asprs) */}
            <div
              id="d6VRa"
              style={{
                marginTop: '28px',
                paddingTop: '20px',
                borderTop: '1px solid #E2E8F0',
                display: 'flex',
                flexDirection: 'column',
                gap: '8px',
                fontSize: '13px',
                color: '#64748B'
              }}
            >
              <div>
                <span>New collaborator? </span>
                <button
                  type="button"
                  id="asprs"
                  onClick={() => setMode('request')}
                  style={{
                    background: 'none',
                    border: 'none',
                    color: '#1B4332',
                    fontWeight: 700,
                    cursor: 'pointer',
                    padding: 0,
                    textDecoration: 'underline'
                  }}
                >
                  Request access from your workspace administrator →
                </button>
              </div>
              <p style={{ margin: 0, fontSize: '11.5px', color: '#94A3B8', lineHeight: 1.4 }}>
                Reviewer and annotator seats are issued upon community provenance verification to ensure academic rigor.
              </p>
            </div>
          </div>
        </section>
      </main>
    );
  }

  /* -------------------------------------------------------------------------- */
  /* SCREEN 03: REQUEST ACCESS & ACCOUNT SETUP (miCII)                          */
  /* -------------------------------------------------------------------------- */
  if (mode === 'request') {
    return (
      <main
        id="miCII"
        style={{
          minHeight: '100vh',
          background: '#F8FAFC',
          padding: '40px 24px',
          display: 'flex',
          justifyContent: 'center'
        }}
      >
        <div style={{ width: 'min(100%, 1120px)' }}>
          {/* Top navigation actions */}
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '28px' }}>
            <button
              type="button"
              onClick={() => setMode('signin')}
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: '8px',
                background: 'transparent',
                border: 'none',
                color: '#1B4332',
                fontWeight: 700,
                fontSize: '14px',
                cursor: 'pointer'
              }}
            >
              ← Back to sign in
            </button>

            <button
              type="button"
              onClick={() => onNavigate('portal')}
              style={{
                display: 'inline-flex',
                alignItems: 'center',
                gap: '6px',
                background: 'transparent',
                border: 'none',
                color: '#64748B',
                fontSize: '13px',
                cursor: 'pointer'
              }}
            >
              Public portal ↗
            </button>
          </div>

          {/* Page Header (XfcgV / asprs) */}
          <div id="XfcgV" style={{ marginBottom: '32px' }}>
            <div id="asprs">
              <span style={{ fontSize: '11px', fontWeight: 800, textTransform: 'uppercase', letterSpacing: '0.1em', color: '#1B4332' }}>
                CONTRIBUTOR GOVERNANCE
              </span>
              <h1
                id="c0asAe"
                style={{
                  fontSize: '32px',
                  fontWeight: 800,
                  color: '#081C15',
                  margin: '6px 0 8px 0',
                  letterSpacing: '-0.02em'
                }}
              >
                Request access
              </h1>
              <p
                id="z5Jrls"
                style={{
                  fontSize: '15px',
                  color: '#64748B',
                  margin: 0,
                  maxWidth: '720px',
                  lineHeight: '1.55'
                }}
              >
                Accounts are invitation-based so corpus provenance remains attributable.
              </p>
            </div>
          </div>

          {/* Request Access Layout (K4iYeg) */}
          <div
            id="K4iYeg"
            style={{
              display: 'grid',
              gridTemplateColumns: 'minmax(400px, 1fr) minmax(300px, 380px)',
              gap: '28px',
              alignItems: 'start'
            }}
          >
            {/* Left Card: Access Request Form (EBBXz) */}
            <div
              id="EBBXz"
              style={{
                background: '#FFFFFF',
                borderRadius: '16px',
                border: '1px solid #E2E8F0',
                boxShadow: '0 4px 20px rgba(0,0,0,0.03)',
                padding: '32px'
              }}
            >
              <form onSubmit={handleRequestSubmit} style={{ display: 'grid', gap: '20px' }}>
                {/* Full name Input (RTEJa) */}
                <div id="RTEJa" style={{ display: 'grid', gap: '6px' }}>
                  <label
                    htmlFor="req-fullname"
                    id="O6QNiT"
                    style={{ fontSize: '12px', fontWeight: 700, color: '#334155', textTransform: 'uppercase', letterSpacing: '0.04em' }}
                  >
                    Full name
                  </label>
                  <input
                    id="req-fullname"
                    type="text"
                    value={reqFullName}
                    onChange={(e) => setReqFullName(e.target.value)}
                    placeholder="Vineet Kukreti"
                    style={{
                      width: '100%',
                      border: '1px solid #CBD5E1',
                      borderRadius: '8px',
                      padding: '11px 14px',
                      fontSize: '14px',
                      color: '#081C15',
                      background: '#F8FAFC',
                      outline: 'none',
                      boxSizing: 'border-box'
                    }}
                  />
                </div>

                {/* Institution / organisation Input (i3uB0n) */}
                <div id="i3uB0n" style={{ display: 'grid', gap: '6px' }}>
                  <label
                    htmlFor="req-institution"
                    id="vvVB0"
                    style={{ fontSize: '12px', fontWeight: 700, color: '#334155', textTransform: 'uppercase', letterSpacing: '0.04em' }}
                  >
                    Institution / organisation
                  </label>
                  <input
                    id="req-institution"
                    type="text"
                    value={reqInstitution}
                    onChange={(e) => setReqInstitution(e.target.value)}
                    placeholder="BITS Pilani / Independent Scholar"
                    style={{
                      width: '100%',
                      border: '1px solid #CBD5E1',
                      borderRadius: '8px',
                      padding: '11px 14px',
                      fontSize: '14px',
                      color: '#081C15',
                      background: '#F8FAFC',
                      outline: 'none',
                      boxSizing: 'border-box'
                    }}
                  />
                </div>

                {/* Work email Input (ony4W) */}
                <div id="ony4W" style={{ display: 'grid', gap: '6px' }}>
                  <label
                    htmlFor="req-email"
                    id="aeuqU"
                    style={{ fontSize: '12px', fontWeight: 700, color: '#334155', textTransform: 'uppercase', letterSpacing: '0.04em' }}
                  >
                    Work email
                  </label>
                  <input
                    id="req-email"
                    type="email"
                    value={reqEmail}
                    onChange={(e) => setReqEmail(e.target.value)}
                    placeholder="vineet@example.org"
                    style={{
                      width: '100%',
                      border: '1px solid #CBD5E1',
                      borderRadius: '8px',
                      padding: '11px 14px',
                      fontSize: '14px',
                      color: '#081C15',
                      background: '#F8FAFC',
                      outline: 'none',
                      boxSizing: 'border-box'
                    }}
                  />
                </div>

                {/* Requested role Input (ahmJK) */}
                <div id="ahmJK" style={{ display: 'grid', gap: '6px' }}>
                  <label
                    htmlFor="req-role"
                    id="VMmXJ"
                    style={{ fontSize: '12px', fontWeight: 700, color: '#334155', textTransform: 'uppercase', letterSpacing: '0.04em' }}
                  >
                    Requested role
                  </label>
                  <select
                    id="req-role"
                    value={reqRole}
                    onChange={(e) => setReqRole(e.target.value)}
                    style={{
                      width: '100%',
                      border: '1px solid #CBD5E1',
                      borderRadius: '8px',
                      padding: '11px 14px',
                      fontSize: '14px',
                      color: '#081C15',
                      background: '#F8FAFC',
                      outline: 'none',
                      boxSizing: 'border-box'
                    }}
                  >
                    <option value="Reviewer">Reviewer (Curate, validate, and blind review)</option>
                    <option value="Annotator">Annotator (Create translations and parallel labels)</option>
                    <option value="Adjudicator">Adjudicator (Resolve inter-annotator disagreements)</option>
                    <option value="Data Engineer">Data Engineer (Corpus imports and schema validation)</option>
                    <option value="Explorer">Explorer (Academic read-only & playground testing)</option>
                  </select>
                </div>

                {/* Language proficiency Input (c8X1W) */}
                <div id="c8X1W" style={{ display: 'grid', gap: '6px' }}>
                  <label
                    htmlFor="req-proficiency"
                    id="qLL6Y"
                    style={{ fontSize: '12px', fontWeight: 700, color: '#334155', textTransform: 'uppercase', letterSpacing: '0.04em' }}
                  >
                    Language proficiency
                  </label>
                  <select
                    id="req-proficiency"
                    value={reqProficiency}
                    onChange={(e) => setReqProficiency(e.target.value)}
                    style={{
                      width: '100%',
                      border: '1px solid #CBD5E1',
                      borderRadius: '8px',
                      padding: '11px 14px',
                      fontSize: '14px',
                      color: '#081C15',
                      background: '#F8FAFC',
                      outline: 'none',
                      boxSizing: 'border-box'
                    }}
                  >
                    <option value="Garhwali: Native · Hindi: Fluent">Garhwali: Native · Hindi: Fluent</option>
                    <option value="Garhwali: Fluent · Hindi: Native · English: Fluent">Garhwali: Fluent · Hindi: Native · English: Fluent</option>
                    <option value="Garhwali: Heritage/Intermediate · Hindi: Fluent">Garhwali: Heritage/Intermediate · Hindi: Fluent</option>
                    <option value="Linguist / Academic Researcher (Non-native)">Linguist / Academic Researcher (Non-native)</option>
                  </select>
                </div>

                {/* Why do you need access? Input (Ac3fG) */}
                <div id="Ac3fG" style={{ display: 'grid', gap: '6px' }}>
                  <label
                    htmlFor="req-reason"
                    id="pLZkn"
                    style={{ fontSize: '12px', fontWeight: 700, color: '#334155', textTransform: 'uppercase', letterSpacing: '0.04em' }}
                  >
                    Why do you need access?
                  </label>
                  <textarea
                    id="req-reason"
                    rows={4}
                    value={reqReason}
                    onChange={(e) => setReqReason(e.target.value)}
                    placeholder="I will review Garhwali translations and annotate dialect variation."
                    style={{
                      width: '100%',
                      border: '1px solid #CBD5E1',
                      borderRadius: '8px',
                      padding: '11px 14px',
                      fontSize: '14px',
                      color: '#081C15',
                      background: '#F8FAFC',
                      outline: 'none',
                      boxSizing: 'border-box',
                      fontFamily: 'inherit',
                      resize: 'vertical'
                    }}
                  />
                </div>

                {reqError && (
                  <div
                    role="alert"
                    style={{
                      color: '#B91C1C',
                      background: '#FEF2F2',
                      border: '1px solid #FCA5A5',
                      borderRadius: '8px',
                      padding: '10px 14px',
                      fontSize: '13px'
                    }}
                  >
                    ⚠️ {reqError}
                  </div>
                )}

                {/* Submit Request (qH06G) */}
                <button
                  type="submit"
                  id="qH06G"
                  style={{
                    background: '#1B4332',
                    color: '#FFFFFF',
                    border: 'none',
                    borderRadius: '10px',
                    padding: '13px 20px',
                    fontSize: '14px',
                    fontWeight: 700,
                    cursor: 'pointer',
                    display: 'flex',
                    justifyContent: 'center',
                    alignItems: 'center',
                    gap: '8px',
                    transition: 'background 0.15s ease'
                  }}
                >
                  <span id="jVXqc">Submit request</span>
                  <span>→</span>
                </button>
              </form>
            </div>

            {/* Right Column: Role Guidance Panel (ytfT1) */}
            <aside
              id="ytfT1"
              style={{
                background: '#FFFFFF',
                borderRadius: '16px',
                border: '1px solid #E2E8F0',
                padding: '24px',
                display: 'grid',
                gap: '20px'
              }}
            >
              <div>
                <h3
                  id="DvagV"
                  style={{
                    fontSize: '17px',
                    fontWeight: 800,
                    color: '#081C15',
                    margin: '0 0 6px 0'
                  }}
                >
                  Choose the minimum role you need
                </h3>
                <p style={{ fontSize: '13px', color: '#64748B', margin: 0, lineHeight: 1.4 }}>
                  Seats are partitioned to prevent accidental schema corruption and enforce strict zero-leakage test protocols.
                </p>
              </div>

              {/* Roles Breakdown */}
              <div style={{ display: 'grid', gap: '16px' }}>
                <div style={{ borderLeft: '3px solid #52B788', paddingLeft: '12px' }}>
                  <strong id="so0Bo" style={{ fontSize: '13px', color: '#1B4332', display: 'block', marginBottom: '2px' }}>
                    Annotator
                  </strong>
                  <span id="H2v8kU" style={{ fontSize: '12.5px', color: '#64748B', lineHeight: 1.4, display: 'block' }}>
                    Create translations and labels.
                  </span>
                </div>

                <div style={{ borderLeft: '3px solid #1B4332', paddingLeft: '12px' }}>
                  <strong id="twg1v" style={{ fontSize: '13px', color: '#1B4332', display: 'block', marginBottom: '2px' }}>
                    Reviewer
                  </strong>
                  <span id="QADTe" style={{ fontSize: '12.5px', color: '#64748B', lineHeight: 1.4, display: 'block' }}>
                    Approve, correct or reject assigned records.
                  </span>
                </div>

                <div style={{ borderLeft: '3px solid #6C5CE7', paddingLeft: '12px' }}>
                  <strong id="ChqNi" style={{ fontSize: '13px', color: '#1B4332', display: 'block', marginBottom: '2px' }}>
                    Adjudicator
                  </strong>
                  <span id="npKeL" style={{ fontSize: '12.5px', color: '#64748B', lineHeight: 1.4, display: 'block' }}>
                    Resolve reviewer disagreements.
                  </span>
                </div>

                <div style={{ borderLeft: '3px solid #C84B31', paddingLeft: '12px' }}>
                  <strong id="e3qOu9" style={{ fontSize: '13px', color: '#1B4332', display: 'block', marginBottom: '2px' }}>
                    Data engineer
                  </strong>
                  <span id="zFgkA" style={{ fontSize: '12.5px', color: '#64748B', lineHeight: 1.4, display: 'block' }}>
                    Import, validate and export corpus versions.
                  </span>
                </div>
              </div>

              <div
                style={{
                  background: '#F0FDF4',
                  border: '1px solid #BBF7D0',
                  borderRadius: '10px',
                  padding: '14px',
                  fontSize: '12px',
                  color: '#166534',
                  lineHeight: 1.5
                }}
              >
                <strong>Provenance Guarantee:</strong>
                <p style={{ margin: '4px 0 0 0' }}>
                  All contributions receive an immutable cryptographic signature linked to your verified institution or village fieldwork log.
                </p>
              </div>
            </aside>
          </div>
        </div>
      </main>
    );
  }

  /* -------------------------------------------------------------------------- */
  /* RECEIPT: ACCESS REQUEST RECEIPT (Shared · Success receipt / Nd8km)         */
  /* -------------------------------------------------------------------------- */
  if (mode === 'receipt_request') {
    return (
      <main
        id="Nd8km"
        style={{
          minHeight: '100vh',
          background: '#F8FAFC',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          padding: '32px 20px'
        }}
      >
        <section
          style={{
            maxWidth: '560px',
            width: '100%',
            background: '#FFFFFF',
            borderRadius: '20px',
            border: '1px solid #E2E8F0',
            boxShadow: '0 20px 60px rgba(8, 28, 21, 0.08)',
            padding: '40px',
            textAlign: 'center'
          }}
        >
          <div
            style={{
              width: '56px',
              height: '56px',
              borderRadius: '50%',
              background: '#D8F3DC',
              color: '#1B4332',
              fontSize: '26px',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              margin: '0 auto 20px auto'
            }}
          >
            ✓
          </div>

          <span style={{ fontSize: '11px', fontWeight: 800, textTransform: 'uppercase', letterSpacing: '0.08em', color: '#1B4332' }}>
            APPLICATION DISPATCHED
          </span>

          <h2 style={{ fontSize: '26px', fontWeight: 800, color: '#081C15', margin: '6px 0 12px 0' }}>
            Access request received
          </h2>

          <p style={{ fontSize: '14px', color: '#64748B', lineHeight: '1.6', margin: '0 0 24px 0' }}>
            Thank you, <strong>{reqFullName}</strong>. Your application for the <strong>{reqRole}</strong> role has been registered.
            Our editorial board verifies academic affiliations and native language provenance within 48 hours.
          </p>

          <div
            style={{
              background: '#F8FAFC',
              border: '1px dashed #CBD5E1',
              borderRadius: '12px',
              padding: '16px',
              marginBottom: '28px',
              textAlign: 'left'
            }}
          >
            <div style={{ fontSize: '11px', textTransform: 'uppercase', fontWeight: 700, color: '#94A3B8', marginBottom: '6px' }}>
              Reference Tracking Number
            </div>
            <div style={{ fontSize: '16px', fontWeight: 800, color: '#1B4332', letterSpacing: '0.05em', fontFamily: 'monospace' }}>
              {reqTrackingCode || 'KAFAL-ACC-4912-X8'}
            </div>
            <div style={{ fontSize: '12px', color: '#64748B', marginTop: '6px' }}>
              Confirmation sent to: <strong>{reqEmail}</strong> ({reqInstitution})
            </div>
          </div>

          <div style={{ display: 'grid', gap: '10px' }}>
            <button
              type="button"
              id="Nd8km"
              onClick={() => onNavigate('portal')}
              style={{
                background: '#1B4332',
                color: '#FFFFFF',
                border: 'none',
                borderRadius: '10px',
                padding: '12px 20px',
                fontSize: '14px',
                fontWeight: 700,
                cursor: 'pointer'
              }}
            >
              Return home →
            </button>
            <button
              type="button"
              onClick={() => setMode('signin')}
              style={{
                background: 'transparent',
                border: '1px solid #CBD5E1',
                borderRadius: '10px',
                padding: '11px 20px',
                fontSize: '13px',
                color: '#475569',
                cursor: 'pointer',
                fontWeight: 600
              }}
            >
              Back to reviewer sign in
            </button>
          </div>
        </section>
      </main>
    );
  }

  /* -------------------------------------------------------------------------- */
  /* MODAL / SUBFLOW: PASSWORD RECOVERY (s2DeDC)                                */
  /* -------------------------------------------------------------------------- */
  if (mode === 'forgot_password') {
    return (
      <main
        id="s2DeDC"
        style={{
          minHeight: '100vh',
          background: '#F8FAFC',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          padding: '32px 20px'
        }}
      >
        <section
          style={{
            maxWidth: '460px',
            width: '100%',
            background: '#FFFFFF',
            borderRadius: '20px',
            border: '1px solid #E2E8F0',
            boxShadow: '0 20px 60px rgba(8, 28, 21, 0.08)',
            padding: '36px'
          }}
        >
          <button
            type="button"
            onClick={() => setMode('signin')}
            style={{
              background: 'transparent',
              border: 'none',
              color: '#1B4332',
              fontSize: '13px',
              fontWeight: 600,
              cursor: 'pointer',
              marginBottom: '16px',
              padding: 0
            }}
          >
            ← Back to sign in
          </button>

          <h2 style={{ fontSize: '24px', fontWeight: 800, color: '#081C15', margin: '0 0 8px 0' }}>
            Reset your password
          </h2>
          <p style={{ fontSize: '13.5px', color: '#64748B', lineHeight: '1.5', margin: '0 0 24px 0' }}>
            Enter your approved reviewer email address and we'll dispatch an authorized recovery token.
          </p>

          <form onSubmit={handleRecoverySubmit} style={{ display: 'grid', gap: '16px' }}>
            <div style={{ display: 'grid', gap: '6px' }}>
              <label htmlFor="recovery-email" style={{ fontSize: '12px', fontWeight: 700, color: '#334155', textTransform: 'uppercase' }}>
                Account Email
              </label>
              <input
                id="recovery-email"
                type="email"
                value={recoveryEmail}
                onChange={(e) => setRecoveryEmail(e.target.value)}
                placeholder="reviewer@example.org"
                style={{
                  width: '100%',
                  border: '1px solid #CBD5E1',
                  borderRadius: '10px',
                  padding: '12px 14px',
                  fontSize: '14px',
                  color: '#081C15',
                  background: '#F8FAFC',
                  outline: 'none',
                  boxSizing: 'border-box'
                }}
              />
            </div>

            {recoveryError && (
              <div role="alert" style={{ color: '#B91C1C', background: '#FEF2F2', border: '1px solid #FCA5A5', borderRadius: '8px', padding: '10px', fontSize: '12px' }}>
                ⚠️ {recoveryError}
              </div>
            )}

            <button
              type="submit"
              id="h0g9pZ"
              style={{
                background: '#1B4332',
                color: '#FFFFFF',
                border: 'none',
                borderRadius: '10px',
                padding: '13px 20px',
                fontSize: '14px',
                fontWeight: 700,
                cursor: 'pointer'
              }}
            >
              Send recovery link →
            </button>
          </form>
        </section>
      </main>
    );
  }

  /* -------------------------------------------------------------------------- */
  /* RECEIPT: PASSWORD RECOVERY RECEIPT (KcLF8)                                 */
  /* -------------------------------------------------------------------------- */
  return (
    <main
      id="KcLF8"
      style={{
        minHeight: '100vh',
        background: '#F8FAFC',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '32px 20px'
      }}
    >
      <section
        style={{
          maxWidth: '460px',
          width: '100%',
          background: '#FFFFFF',
          borderRadius: '20px',
          border: '1px solid #E2E8F0',
          boxShadow: '0 20px 60px rgba(8, 28, 21, 0.08)',
          padding: '36px',
          textAlign: 'center'
        }}
      >
        <div
          style={{
            width: '52px',
            height: '52px',
            borderRadius: '50%',
            background: '#D8F3DC',
            color: '#1B4332',
            fontSize: '24px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            margin: '0 auto 16px auto'
          }}
        >
          ✉️
        </div>

        <h2 style={{ fontSize: '22px', fontWeight: 800, color: '#081C15', margin: '0 0 8px 0' }}>
          Recovery link dispatched
        </h2>
        <p style={{ fontSize: '13.5px', color: '#64748B', lineHeight: '1.5', margin: '0 0 24px 0' }}>
          If an account exists for <strong>{recoveryEmail}</strong>, an authorized reset link with a 15-minute validity window has been sent.
        </p>

        <button
          type="button"
          onClick={() => setMode('signin')}
          style={{
            width: '100%',
            background: '#1B4332',
            color: '#FFFFFF',
            border: 'none',
            borderRadius: '10px',
            padding: '12px 20px',
            fontSize: '14px',
            fontWeight: 700,
            cursor: 'pointer'
          }}
        >
          Back to sign in →
        </button>
      </section>
    </main>
  );
};
