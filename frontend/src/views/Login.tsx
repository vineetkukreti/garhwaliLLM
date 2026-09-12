import React, { useState } from 'react';
import { Route, UserRole } from '../types';
import kafalIcon from '../assets/kafal_ai_icon.png';

type LoginProps = {
  onLogin: (email: string, role?: UserRole) => void;
  onNavigate: (route: Route) => void;
};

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
  const [selectedRole, setSelectedRole] = useState<UserRole>('admin');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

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

  const submit = (event: React.FormEvent) => {
    event.preventDefault();
    if (!email.trim() || !password) {
      setError('Enter your email and password to continue.');
      return;
    }
    const lower = email.toLowerCase();
    const effectiveRole: UserRole =
      lower.includes('anita') || lower.includes('reviewer') ? 'reviewer' :
      lower.includes('priya') || lower.includes('explorer') ? 'explorer' :
      lower.includes('vineet') || lower.includes('admin') || lower.includes('kafal.ai') ? 'admin' :
      selectedRole;

    onLogin(email.trim(), effectiveRole);
  };

  return (
    <main className="login-page">
      <button className="login-back" onClick={() => onNavigate('portal')}>← Back to home</button>

      <section className="login-card login-card-expanded" aria-labelledby="login-title">
        <div style={{ textAlign: 'center', marginBottom: '16px' }}>
          <img src={kafalIcon} alt="कafal AI" className="login-logo" style={{ margin: '0 auto 8px auto', display: 'block' }} />
          <span className="login-eyebrow">RESEARCH WORKSPACE AUTHENTICATION</span>
          <h1 id="login-title" style={{ margin: '4px 0 8px 0', fontSize: '24px' }}>Welcome back</h1>
          <p style={{ margin: 0, color: 'var(--text-muted, var(--c-64748b, #64748B))', fontSize: '13px' }}>
            Select your role persona to preview your authorized workspace access, or enter your credentials below.
          </p>
        </div>

        {/* Role Persona Cards */}
        <div className="login-personas-grid" style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))',
          gap: '10px',
          marginBottom: '20px'
        }}>
          {PERSONA_OPTIONS.map((p) => {
            const isSelected = selectedRole === p.role;
            const borderColor = isSelected
              ? (p.role === 'admin' ? 'var(--c-e17055, #E17055)' : p.role === 'reviewer' ? 'var(--c-6c5ce7, #6C5CE7)' : 'var(--c-0984e3, #0984E3)')
              : 'var(--c-e2e8f0, #E2E8F0)';
            const bgColor = isSelected
              ? (p.role === 'admin' ? 'var(--c-fff7f5, #FFF7F5)' : p.role === 'reviewer' ? 'var(--c-f7f6ff, #F7F6FF)' : 'var(--c-f0f8ff, #F0F8FF)')
              : 'var(--c-ffffff, #FFFFFF)';

            return (
              <div
                key={p.role}
                className={`login-persona-card ${isSelected ? 'selected' : ''}`}
                onClick={() => handleSelectPersona(p)}
                style={{
                  border: `2px solid ${borderColor}`,
                  background: bgColor,
                  borderRadius: '10px',
                  padding: '12px',
                  cursor: 'pointer',
                  transition: 'all 0.15s ease',
                  position: 'relative'
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '4px' }}>
                  <span style={{ fontSize: '18px' }}>{p.icon}</span>
                  {isSelected && (
                    <span style={{
                      fontSize: '10px',
                      fontWeight: 700,
                      textTransform: 'uppercase',
                      color: p.role === 'admin' ? 'var(--c-e17055, #E17055)' : p.role === 'reviewer' ? 'var(--c-6c5ce7, #6C5CE7)' : 'var(--c-0984e3, #0984E3)',
                      background: 'rgba(255,255,255,0.8)',
                      padding: '2px 6px',
                      borderRadius: '4px'
                    }}>
                      Active
                    </span>
                  )}
                </div>
                <strong style={{ fontSize: '13px', display: 'block', color: 'var(--c-1e293b, #1E293B)' }}>{p.title}</strong>
                <span style={{ fontSize: '11px', color: 'var(--c-64748b, #64748B)', display: 'block' }}>{p.name}</span>
                <span style={{ fontSize: '10px', color: 'var(--c-94a3b8, #94A3B8)', display: 'block', marginTop: '2px', wordBreak: 'break-all' }}>
                  {p.email}
                </span>
              </div>
            );
          })}
        </div>

        {/* Dynamic Access & Permissions Preview Box */}
        <div className="login-access-preview" style={{
          background: 'var(--surface-sunken, var(--c-f8fafc, #F8FAFC))',
          border: '1px solid var(--border-light, var(--c-e2e8f0, #E2E8F0))',
          borderRadius: '10px',
          padding: '14px 16px',
          marginBottom: '20px'
        }}>
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '8px', flexWrap: 'wrap', gap: '6px' }}>
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
              <span style={{ fontSize: '12px', fontWeight: 700, color: 'var(--brand-forest, var(--c-17443d, #17443D))' }}>
                {activePersona.badge}
              </span>
              <span style={{ fontSize: '11px', color: 'var(--c-64748b, #64748B)' }}>
                ({activePersona.role === 'admin' ? '27 modules' : activePersona.role === 'reviewer' ? '17 modules' : '5 modules'})
              </span>
            </div>
            <span style={{ fontSize: '11px', color: 'var(--c-64748b, #64748B)', fontStyle: 'italic' }}>
              Access Scope Preview
            </span>
          </div>

          <p style={{ margin: '0 0 10px 0', fontSize: '12px', color: 'var(--c-475569, #475569)', lineHeight: '1.4' }}>
            {activePersona.description}
          </p>

          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '10px' }}>
            <div>
              <span style={{ fontSize: '11px', fontWeight: 600, color: 'var(--c-15803d, #15803D)', display: 'block', marginBottom: '4px' }}>
                ✓ Unlocked Workspaces:
              </span>
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: '4px' }}>
                {activePersona.unlockedFeatures.slice(0, 4).map(f => (
                  <span key={f} style={{
                    fontSize: '10.5px',
                    padding: '2px 6px',
                    borderRadius: '4px',
                    background: 'var(--c-dcfce7, #DCFCE7)',
                    color: 'var(--c-15803d, #15803D)',
                    fontWeight: 500
                  }}>
                    {f}
                  </span>
                ))}
                {activePersona.unlockedFeatures.length > 4 && (
                  <span style={{ fontSize: '10.5px', color: 'var(--c-15803d, #15803D)', padding: '2px 4px' }}>
                    +{activePersona.unlockedFeatures.length - 4} more
                  </span>
                )}
              </div>
            </div>

            {activePersona.restrictedFeatures.length > 0 && (
              <div>
                <span style={{ fontSize: '11px', fontWeight: 600, color: 'var(--c-94a3b8, #94A3B8)', display: 'block', marginBottom: '4px' }}>
                  🔒 Restricted for this role:
                </span>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: '4px' }}>
                  {activePersona.restrictedFeatures.slice(0, 3).map(r => (
                    <span key={r} style={{
                      fontSize: '10.5px',
                      padding: '2px 6px',
                      borderRadius: '4px',
                      background: 'var(--c-f1f5f9, #F1F5F9)',
                      color: 'var(--c-64748b, #64748B)'
                    }}>
                      {r}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Credentials Form */}
        <form onSubmit={submit} className="login-form">
          <label htmlFor="login-email">Email address</label>
          <input
            id="login-email"
            type="email"
            value={email}
            onChange={(event) => handleEmailChange(event.target.value)}
            autoComplete="email"
            placeholder="researcher@kafal.ai"
          />

          <label htmlFor="login-password">Password</label>
          <input
            id="login-password"
            type="password"
            value={password}
            onChange={(event) => setPassword(event.target.value)}
            autoComplete="current-password"
            placeholder="Enter your password"
          />

          {error && <div className="login-error" role="alert">{error}</div>}

          <button type="submit" className="public-cta-primary login-submit" style={{ marginTop: '8px' }}>
            Sign in to workspace ({activePersona.title}) →
          </button>
        </form>

        <div className="login-notice" style={{ marginTop: '16px' }}>
          <strong>Role-Based Access Control (RBAC)</strong>
          <span>
            Signing in automatically equips your session with role-specific navigation, permissions, and tools. You can also view or switch role simulations in the <strong>Role Access Hub</strong> inside the workspace.
          </span>
        </div>
      </section>
    </main>
  );
};
