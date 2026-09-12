import React, { useState } from 'react';
import { PageTitle } from '../components/common/PageTitle';
import { Section } from '../components/common/Section';
import { Badge } from '../components/common/Badge';
import { Button } from '../components/common/Button';
import { UserRole, Route } from '../types';

type AccessPermissionsProps = {
  userRole: UserRole;
  onRoleChange: (role: UserRole) => void;
  onNavigate: (route: Route) => void;
};

type MatrixRow = {
  category: string;
  feature: string;
  description: string;
  route: Route;
  admin: { status: 'full' | 'partial' | 'locked'; label: string };
  reviewer: { status: 'full' | 'partial' | 'locked'; label: string };
  explorer: { status: 'full' | 'partial' | 'locked'; label: string };
};

const RBAC_MATRIX: MatrixRow[] = [
  // Model & Testing
  {
    category: 'Model & Testing',
    feature: 'Interactive Model Playground',
    description: 'Real-time IndicTrans2 bilingual translation with dialect tuning & Sarvam audio playback.',
    route: 'playground',
    admin: { status: 'full', label: 'Full Access' },
    reviewer: { status: 'full', label: 'Full Access' },
    explorer: { status: 'full', label: 'Explore & Test' }
  },
  {
    category: 'Model & Testing',
    feature: 'Diagnostic Level Tester',
    description: 'Run targeted test suites across morphology, honorifics, proverbs, and copula verbs.',
    route: 'benchmark',
    admin: { status: 'full', label: 'Full Diagnostic Run' },
    reviewer: { status: 'full', label: 'Run Tests' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Model & Testing',
    feature: 'Checkpoint Comparison',
    description: 'Compare v1 vs v2 vs v3 vs v4-production checkpoints side-by-side with BLEU/chrF2++ metrics.',
    route: 'comparison-model',
    admin: { status: 'full', label: 'Inspect All Models' },
    reviewer: { status: 'locked', label: 'Restricted 🔒' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },

  // Data Annotation & Exploration
  {
    category: 'Data Annotation',
    feature: 'Annotation Studio',
    description: 'Curate, edit, and tokenize Garhwali sentence pairs with virtual Devanagari IME support.',
    route: 'annotate',
    admin: { status: 'full', label: 'Full Curate & Commit' },
    reviewer: { status: 'full', label: 'Annotate & Save' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Data Exploration',
    feature: 'Corpus Explorer',
    description: 'Filter and inspect 15,000+ verified parallel sentence pairs with dialect facets.',
    route: 'explorer',
    admin: { status: 'full', label: 'Full Search & Export' },
    reviewer: { status: 'partial', label: 'Search & Inspect' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Data Exploration',
    feature: 'Sources & Provenance',
    description: 'Track origins across folkloric archives, village recordings, and published literature.',
    route: 'sources',
    admin: { status: 'full', label: 'Audit Provenance' },
    reviewer: { status: 'locked', label: 'Restricted 🔒' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },

  // Review & Quality Control
  {
    category: 'Review Workspace',
    feature: 'Review Queue',
    description: 'Review pending volunteer and scraped sentences, vote to accept, revise, or reject.',
    route: 'queue',
    admin: { status: 'full', label: 'Full Triage' },
    reviewer: { status: 'full', label: 'Primary Queue Worker' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Review Workspace',
    feature: 'Sentence Pair Review',
    description: 'Fine-grained lexical alignment, grammar validation, and syntactic rating.',
    route: 'review',
    admin: { status: 'full', label: 'Full Review' },
    reviewer: { status: 'full', label: 'Review & Rate' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Review Workspace',
    feature: 'Lexicon & Morphology Studios',
    description: 'Maintain the 5,000-word vernacular dictionary, inflection paradigms, and POS tags.',
    route: 'lexicon',
    admin: { status: 'full', label: 'Approve & Publish' },
    reviewer: { status: 'full', label: 'Curate Paradigms' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Review Workspace',
    feature: 'Grammar Rules & Guardrails',
    description: 'Configure and test regex/CFG rules enforcing ergative postposition and copula agreement.',
    route: 'grammar',
    admin: { status: 'full', label: 'Manage Rules' },
    reviewer: { status: 'partial', label: 'Test & Suggest' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Quality Control',
    feature: 'Blind Review & Comparison',
    description: 'Dual-blind independent linguistic validation preventing confirmation bias.',
    route: 'blind',
    admin: { status: 'full', label: 'Administer Blinds' },
    reviewer: { status: 'full', label: 'Participate as Blind Reviewer' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Quality Control',
    feature: 'Adjudication Desk',
    description: 'Resolve disputes when two native reviewers disagree on grammar or lexical accuracy.',
    route: 'adjudication',
    admin: { status: 'full', label: 'Final Arbiter' },
    reviewer: { status: 'partial', label: 'Senior Reviewer Arbiter' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Quality Control',
    feature: 'Audit Trail',
    description: 'Cryptographically hashed timeline of all approvals, rejects, and model edits.',
    route: 'audit',
    admin: { status: 'full', label: 'View Audit Logs' },
    reviewer: { status: 'locked', label: 'Restricted 🔒' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },

  // Speech & Multimodal
  {
    category: 'Speech & Tools',
    feature: 'Voice & Song Studio',
    description: 'Sarvam AI speech synthesis (TTS) and speech-to-text (STT) for mountain folk chants.',
    route: 'voice',
    admin: { status: 'full', label: 'Full Audio Engine' },
    reviewer: { status: 'full', label: 'Synthesize & Validate' },
    explorer: { status: 'partial', label: 'Playback & Explore' }
  },
  {
    category: 'Speech & Tools',
    feature: 'Vision Lab (Manuscript OCR)',
    description: 'Extract handwritten Devanagari and Pahari lithographs from historical manuscripts.',
    route: 'vision',
    admin: { status: 'full', label: 'Full OCR Pipeline' },
    reviewer: { status: 'locked', label: 'Restricted 🔒' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Speech & Tools',
    feature: 'Data Reviewer Copilot',
    description: 'AI assistant analyzing syntactic consistency, dialect markers, and error patterns.',
    route: 'copilot',
    admin: { status: 'full', label: 'Full AI Copilot' },
    reviewer: { status: 'full', label: 'Linguistic Copilot' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },

  // Governance & Administration
  {
    category: 'Admin & Release',
    feature: 'Quality Analytics & Metrics',
    description: 'Inter-annotator agreement (Cohen kappa), throughput velocity, and dataset coverage.',
    route: 'analytics',
    admin: { status: 'full', label: 'Full Analytics' },
    reviewer: { status: 'locked', label: 'Restricted 🔒' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Admin & Release',
    feature: 'Batch Import Wizard',
    description: 'Ingest raw corpora, TSV pairs, and scraping feeds with automated deduplication.',
    route: 'import',
    admin: { status: 'full', label: 'Batch Import' },
    reviewer: { status: 'locked', label: 'Restricted 🔒' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Admin & Release',
    feature: 'Users & Permissions',
    description: 'Assign role-based access control, manage reviewer invites, and audit team activity.',
    route: 'users',
    admin: { status: 'full', label: 'Manage Team' },
    reviewer: { status: 'locked', label: 'Restricted 🔒' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Admin & Release',
    feature: 'Release Preview & Gold Gates',
    description: 'Publish HuggingFace datasets, freeze train/dev/test gold splits, and verify zero-leakage.',
    route: 'release',
    admin: { status: 'full', label: 'Publish & Gate' },
    reviewer: { status: 'locked', label: 'Restricted 🔒' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  },
  {
    category: 'Admin & Release',
    feature: 'API Keys & System Integrations',
    description: 'Generate bearer tokens, configure Kaggle dual-T4 GPUs, and connect HuggingFace repos.',
    route: 'apikeys',
    admin: { status: 'full', label: 'Manage Secrets' },
    reviewer: { status: 'locked', label: 'Restricted 🔒' },
    explorer: { status: 'locked', label: 'Restricted 🔒' }
  }
];

export const AccessPermissions: React.FC<AccessPermissionsProps> = ({
  userRole,
  onRoleChange,
  onNavigate
}) => {
  const [requestedRole, setRequestedRole] = useState<'admin' | 'reviewer' | 'export'>('reviewer');
  const [justification, setJustification] = useState('');
  const [requestSubmitted, setRequestSubmitted] = useState(false);
  const [filterCategory, setFilterCategory] = useState<string>('all');

  const roleMeta = {
    admin: {
      title: '👑 Lead AI Researcher & Administrator',
      personName: 'Vineet Kukreti',
      email: 'vineet@kafal.ai',
      badgeTone: 'coral' as const,
      affiliation: 'BITS Pilani WILP MTech · Graphic Era University Alum',
      dialect: 'Srinagariya (Literary Standard)',
      unlockedCount: '27 of 27 Modules Unlocked (100%)',
      primaryRoute: 'dashboard' as Route,
      primaryLabel: 'Open Lead Dashboard →',
      description: 'Full administrative rights across the foundation model pipeline, including model checkpoint promotion, Hugging Face release gates, zero-leakage split verification, and API key provisioning.'
    },
    reviewer: {
      title: '✍ Bilingual Native Reviewer & Linguist',
      personName: 'Anita Sharma',
      email: 'anita.sharma@garhwali-review.org',
      badgeTone: 'violet' as const,
      affiliation: 'Pauri Folk Heritage Collective · Native Speaker Reviewer',
      dialect: 'Pauri (Central Garhwal)',
      unlockedCount: '17 of 27 Modules Unlocked (63%)',
      primaryRoute: 'queue' as Route,
      primaryLabel: 'Open Review Queue →',
      description: 'Linguistic verification tier authorized to annotate parallel text, approve or reject sentence pairs in the triage queue, resolve adjudication ties, curate lexicon paradigms, and test with the AI copilot.'
    },
    explorer: {
      title: '🔍 Community Explorer & Cultural Guest',
      personName: 'Priya Rawat',
      email: 'priya.explorer@gmail.com',
      badgeTone: 'blue' as const,
      affiliation: 'Himalayan Youth Cultural Enthusiast',
      dialect: 'Tehri (Western Garhwali)',
      unlockedCount: '5 of 27 Modules Unlocked (19%)',
      primaryRoute: 'playground' as Route,
      primaryLabel: 'Open Model Playground →',
      description: 'Public community tier with interactive exploration privileges: test foundation model translations En/Hi ↔ Garhwali, experiment with Sarvam voice synthesis, and inspect cultural preservation manifests.'
    }
  }[userRole];

  const handleElevationSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!justification.trim()) return;
    setRequestSubmitted(true);
  };

  const categories = ['all', ...Array.from(new Set(RBAC_MATRIX.map(r => r.category)))];

  const filteredMatrix = filterCategory === 'all'
    ? RBAC_MATRIX
    : RBAC_MATRIX.filter(r => r.category === filterCategory);

  return (
    <div className="access-permissions-view">
      <PageTitle
        eyebrow="ACCESS CONTROL & RBAC"
        title="Role Access & Permissions Hub"
        subtitle="Review active credentials, test how your workspace adapts per role, and inspect module-level permissions."
        action={
          <div style={{ display: 'flex', gap: '8px' }}>
            <Button variant="secondary" onClick={() => onNavigate('settings')}>
              Account Settings ⚙
            </Button>
            <Button variant="primary" onClick={() => onNavigate(roleMeta.primaryRoute)}>
              {roleMeta.primaryLabel}
            </Button>
          </div>
        }
      />

      {/* Active Identity Hero Card */}
      <div className="identity-card" style={{
        background: 'var(--surface, var(--c-ffffff, #FFFFFF))',
        border: '1px solid var(--border, var(--c-e2e8f0, #E2E8F0))',
        borderRadius: '12px',
        padding: '24px',
        marginBottom: '24px',
        boxShadow: '0 2px 6px rgba(0,0,0,0.04)'
      }}>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '20px', alignItems: 'center', justifyContent: 'space-between' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '16px' }}>
            <div style={{
              width: '56px',
              height: '56px',
              borderRadius: '50%',
              background: userRole === 'admin' ? 'var(--c-e17055, #E17055)' : userRole === 'reviewer' ? 'var(--c-6c5ce7, #6C5CE7)' : 'var(--c-0984e3, #0984E3)',
              color: 'var(--c-ffffff, #FFFFFF)',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              fontSize: '20px',
              fontWeight: 700
            }}>
              {userRole === 'admin' ? 'VK' : userRole === 'reviewer' ? 'AS' : 'PR'}
            </div>
            <div>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '4px' }}>
                <h2 style={{ margin: 0, fontSize: '20px', fontWeight: 600 }}>{roleMeta.personName}</h2>
                <Badge tone={userRole === 'admin' ? 'amber' : userRole === 'reviewer' ? 'violet' : 'blue'}>
                  {userRole.toUpperCase()}
                </Badge>
              </div>
              <p style={{ margin: 0, color: 'var(--text-muted, var(--c-64748b, #64748B))', fontSize: '13px' }}>
                {roleMeta.email} · {roleMeta.affiliation}
              </p>
            </div>
          </div>

          <div style={{
            background: 'var(--surface-sunken, var(--c-f8fafc, #F8FAFC))',
            padding: '12px 18px',
            borderRadius: '8px',
            border: '1px solid var(--border-light, var(--c-eef2f6, #EEF2F6))',
            textAlign: 'right'
          }}>
            <div style={{ fontSize: '12px', color: 'var(--text-muted, var(--c-64748b, #64748B))', marginBottom: '2px' }}>
              Privilege Scope:
            </div>
            <div style={{ fontSize: '14px', fontWeight: 600, color: 'var(--brand-forest, var(--c-17443d, #17443D))' }}>
              {roleMeta.unlockedCount}
            </div>
          </div>
        </div>

        <div style={{
          marginTop: '16px',
          paddingTop: '16px',
          borderTop: '1px solid var(--border-light, var(--c-eef2f6, #EEF2F6))',
          fontSize: '13px',
          color: 'var(--text-body, var(--c-334155, #334155))',
          lineHeight: '1.6'
        }}>
          <strong>Active Privilege Tier:</strong> {roleMeta.title}. {roleMeta.description}
        </div>
      </div>

      {/* Interactive Role Switcher Banner */}
      <div className="role-switcher-banner" style={{
        background: 'linear-gradient(135deg, rgba(23, 68, 61, 0.05) 0%, rgba(225, 112, 85, 0.05) 100%)',
        border: '1px solid rgba(23, 68, 61, 0.15)',
        borderRadius: '12px',
        padding: '20px',
        marginBottom: '28px'
      }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '12px', marginBottom: '14px' }}>
          <div>
            <h3 style={{ margin: 0, fontSize: '16px', fontWeight: 600, color: 'var(--brand-forest, var(--c-17443d, #17443D))' }}>
              Simulate Workspace As Another Role
            </h3>
            <p style={{ margin: '4px 0 0 0', fontSize: '12px', color: 'var(--text-muted, var(--c-64748b, #64748B))' }}>
              Switch personas to observe how the left navigation, topbar badge, and module guards change instantly.
            </p>
          </div>
          <Badge tone={userRole === 'admin' ? 'amber' : userRole === 'reviewer' ? 'violet' : 'blue'}>
            Simulating: {userRole.toUpperCase()}
          </Badge>
        </div>

        <div className="role-switcher-buttons" style={{ display: 'flex', gap: '10px', flexWrap: 'wrap' }}>
          <button
            type="button"
            className={`role-persona-btn ${userRole === 'admin' ? 'active-persona' : ''}`}
            onClick={() => onRoleChange('admin')}
            style={{
              flex: '1 1 200px',
              padding: '12px 16px',
              borderRadius: '8px',
              border: userRole === 'admin' ? '2px solid var(--c-e17055, #E17055)' : '1px solid var(--c-cbd5e1, #CBD5E1)',
              background: userRole === 'admin' ? 'var(--c-fff5f3, #FFF5F3)' : 'var(--c-ffffff, #FFFFFF)',
              cursor: 'pointer',
              textAlign: 'left',
              transition: 'all 0.15s ease'
            }}
          >
            <div style={{ fontWeight: 600, fontSize: '14px', color: userRole === 'admin' ? 'var(--c-d63031, #D63031)' : 'var(--c-1e293b, #1E293B)' }}>
              👑 Lead Admin (Vineet)
            </div>
            <div style={{ fontSize: '12px', color: 'var(--c-64748b, #64748B)', marginTop: '3px' }}>
              All 27 tools · Full release gates · API Keys
            </div>
          </button>

          <button
            type="button"
            className={`role-persona-btn ${userRole === 'reviewer' ? 'active-persona' : ''}`}
            onClick={() => onRoleChange('reviewer')}
            style={{
              flex: '1 1 200px',
              padding: '12px 16px',
              borderRadius: '8px',
              border: userRole === 'reviewer' ? '2px solid var(--c-6c5ce7, #6C5CE7)' : '1px solid var(--c-cbd5e1, #CBD5E1)',
              background: userRole === 'reviewer' ? 'var(--c-f4f2ff, #F4F2FF)' : 'var(--c-ffffff, #FFFFFF)',
              cursor: 'pointer',
              textAlign: 'left',
              transition: 'all 0.15s ease'
            }}
          >
            <div style={{ fontWeight: 600, fontSize: '14px', color: userRole === 'reviewer' ? 'var(--c-5b4cc4, #5B4CC4)' : 'var(--c-1e293b, #1E293B)' }}>
              ✍ Bilingual Reviewer (Anita)
            </div>
            <div style={{ fontSize: '12px', color: 'var(--c-64748b, #64748B)', marginTop: '3px' }}>
              Annotation Studio · Review Queue · Copilot
            </div>
          </button>

          <button
            type="button"
            className={`role-persona-btn ${userRole === 'explorer' ? 'active-persona' : ''}`}
            onClick={() => onRoleChange('explorer')}
            style={{
              flex: '1 1 200px',
              padding: '12px 16px',
              borderRadius: '8px',
              border: userRole === 'explorer' ? '2px solid var(--c-0984e3, #0984E3)' : '1px solid var(--c-cbd5e1, #CBD5E1)',
              background: userRole === 'explorer' ? 'var(--c-f0f7ff, #F0F7FF)' : 'var(--c-ffffff, #FFFFFF)',
              cursor: 'pointer',
              textAlign: 'left',
              transition: 'all 0.15s ease'
            }}
          >
            <div style={{ fontWeight: 600, fontSize: '14px', color: userRole === 'explorer' ? 'var(--c-0984e3, #0984E3)' : 'var(--c-1e293b, #1E293B)' }}>
              🔍 Community Explorer (Priya)
            </div>
            <div style={{ fontSize: '12px', color: 'var(--c-64748b, #64748B)', marginTop: '3px' }}>
              Interactive playground · Voice & song studio
            </div>
          </button>
        </div>
      </div>

      {/* Recommended Tailored Workspaces for Active Role */}
      <Section
        title={`Tailored Workspaces for ${userRole.toUpperCase()}`}
        action={<span style={{ fontSize: '13px', color: 'var(--c-64748b, #64748B)' }}>Primary hubs ready for your session</span>}
      >
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))',
          gap: '16px',
          marginBottom: '24px'
        }}>
          {userRole === 'admin' && (
            <>
              <div className="access-workspace-card" style={{
                background: 'var(--c-ffffff, #FFFFFF)',
                border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                borderRadius: '10px',
                padding: '16px',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '12px'
              }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '20px' }}>⌂</span>
                    <Badge tone="green">Primary</Badge>
                  </div>
                  <strong style={{ fontSize: '15px', display: 'block', marginBottom: '4px' }}>Overview Dashboard</strong>
                  <p style={{ margin: 0, fontSize: '12px', color: 'var(--c-64748b, #64748B)', lineHeight: '1.5' }}>
                    Platform metrics, annotation throughput, model benchmark milestones, and pending queue items.
                  </p>
                </div>
                <Button variant="secondary" onClick={() => onNavigate('dashboard')}>Launch Dashboard →</Button>
              </div>

              <div className="access-workspace-card" style={{
                background: 'var(--c-ffffff, #FFFFFF)',
                border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                borderRadius: '10px',
                padding: '16px',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '12px'
              }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '20px' }}>✓</span>
                    <Badge tone="violet">Admin Only</Badge>
                  </div>
                  <strong style={{ fontSize: '15px', display: 'block', marginBottom: '4px' }}>Release Preview & Gates</strong>
                  <p style={{ margin: 0, fontSize: '12px', color: 'var(--c-64748b, #64748B)', lineHeight: '1.5' }}>
                    Verify train/dev/test splits for 0% data leakage and publish validated dataset versions to HuggingFace.
                  </p>
                </div>
                <Button variant="secondary" onClick={() => onNavigate('release')}>Inspect Release Gates →</Button>
              </div>

              <div className="access-workspace-card" style={{
                background: 'var(--c-ffffff, #FFFFFF)',
                border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                borderRadius: '10px',
                padding: '16px',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '12px'
              }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '20px' }}>♙</span>
                    <Badge tone="blue">Team RBAC</Badge>
                  </div>
                  <strong style={{ fontSize: '15px', display: 'block', marginBottom: '4px' }}>Users & Permissions</strong>
                  <p style={{ margin: 0, fontSize: '12px', color: 'var(--c-64748b, #64748B)', lineHeight: '1.5' }}>
                    Manage native speaker reviewers, assign batches, monitor agreement scores, and configure credentials.
                  </p>
                </div>
                <Button variant="secondary" onClick={() => onNavigate('users')}>Manage Roles →</Button>
              </div>
            </>
          )}

          {userRole === 'reviewer' && (
            <>
              <div className="access-workspace-card" style={{
                background: 'var(--c-ffffff, #FFFFFF)',
                border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                borderRadius: '10px',
                padding: '16px',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '12px'
              }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '20px' }}>≡</span>
                    <Badge tone="green">Primary</Badge>
                  </div>
                  <strong style={{ fontSize: '15px', display: 'block', marginBottom: '4px' }}>Review Queue</strong>
                  <p style={{ margin: 0, fontSize: '12px', color: 'var(--c-64748b, #64748B)', lineHeight: '1.5' }}>
                    Triage candidate Garhwali translations, flag dialect nuances, and approve gold standard pairs.
                  </p>
                </div>
                <Button variant="secondary" onClick={() => onNavigate('queue')}>Open Review Queue →</Button>
              </div>

              <div className="access-workspace-card" style={{
                background: 'var(--c-ffffff, #FFFFFF)',
                border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                borderRadius: '10px',
                padding: '16px',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '12px'
              }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '20px' }}>✎</span>
                    <Badge tone="violet">Linguistic</Badge>
                  </div>
                  <strong style={{ fontSize: '15px', display: 'block', marginBottom: '4px' }}>Annotation Studio</strong>
                  <p style={{ margin: 0, fontSize: '12px', color: 'var(--c-64748b, #64748B)', lineHeight: '1.5' }}>
                    Create new Devanagari sentence pairs, apply morphological markers, and align vernacular idioms.
                  </p>
                </div>
                <Button variant="secondary" onClick={() => onNavigate('annotate')}>Start Annotating →</Button>
              </div>

              <div className="access-workspace-card" style={{
                background: 'var(--c-ffffff, #FFFFFF)',
                border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                borderRadius: '10px',
                padding: '16px',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '12px'
              }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '20px' }}>⌥</span>
                    <Badge tone="blue">AI Assistant</Badge>
                  </div>
                  <strong style={{ fontSize: '15px', display: 'block', marginBottom: '4px' }}>Data Reviewer Copilot</strong>
                  <p style={{ margin: 0, fontSize: '12px', color: 'var(--c-64748b, #64748B)', lineHeight: '1.5' }}>
                    AI assistance for detecting missing copula verbs, ergative -न particles, and dialect anomalies.
                  </p>
                </div>
                <Button variant="secondary" onClick={() => onNavigate('copilot')}>Launch Copilot →</Button>
              </div>
            </>
          )}

          {userRole === 'explorer' && (
            <>
              <div className="access-workspace-card" style={{
                background: 'var(--c-ffffff, #FFFFFF)',
                border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                borderRadius: '10px',
                padding: '16px',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '12px'
              }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '20px' }}>▶</span>
                    <Badge tone="green">Primary</Badge>
                  </div>
                  <strong style={{ fontSize: '15px', display: 'block', marginBottom: '4px' }}>Model Playground</strong>
                  <p style={{ margin: 0, fontSize: '12px', color: 'var(--c-64748b, #64748B)', lineHeight: '1.5' }}>
                    Interactive foundation model translation En/Hi ↔ Garhwali with real-time audio playback.
                  </p>
                </div>
                <Button variant="secondary" onClick={() => onNavigate('playground')}>Open Playground →</Button>
              </div>

              <div className="access-workspace-card" style={{
                background: 'var(--c-ffffff, #FFFFFF)',
                border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                borderRadius: '10px',
                padding: '16px',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '12px'
              }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '20px' }}>∿</span>
                    <Badge tone="violet">Audio</Badge>
                  </div>
                  <strong style={{ fontSize: '15px', display: 'block', marginBottom: '4px' }}>Voice & Song Studio</strong>
                  <p style={{ margin: 0, fontSize: '12px', color: 'var(--c-64748b, #64748B)', lineHeight: '1.5' }}>
                    Listen to Garhwali folk chants, oral poems, and synthesized speech with Sarvam AI voices.
                  </p>
                </div>
                <Button variant="secondary" onClick={() => onNavigate('voice')}>Listen & Explore →</Button>
              </div>

              <div className="access-workspace-card" style={{
                background: 'var(--c-ffffff, #FFFFFF)',
                border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                borderRadius: '10px',
                padding: '16px',
                display: 'flex',
                flexDirection: 'column',
                justifyContent: 'space-between',
                gap: '12px'
              }}>
                <div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '8px' }}>
                    <span style={{ fontSize: '20px' }}>⌂</span>
                    <Badge tone="blue">Insights</Badge>
                  </div>
                  <strong style={{ fontSize: '15px', display: 'block', marginBottom: '4px' }}>Overview Dashboard</strong>
                  <p style={{ margin: 0, fontSize: '12px', color: 'var(--c-64748b, #64748B)', lineHeight: '1.5' }}>
                    High-level progress on the Garhwali corpus, vocabulary size, and community milestones.
                  </p>
                </div>
                <Button variant="secondary" onClick={() => onNavigate('dashboard')}>View Overview →</Button>
              </div>
            </>
          )}
        </div>
      </Section>

      {/* RBAC Capabilities Matrix Table */}
      <Section
        title="Role-Based Access Control (RBAC) Matrix"
        action={
          <div style={{ display: 'flex', gap: '6px', alignItems: 'center' }}>
            <span style={{ fontSize: '12px', color: 'var(--c-64748b, #64748B)' }}>Filter:</span>
            <select
              value={filterCategory}
              onChange={(e) => setFilterCategory(e.target.value)}
              style={{
                fontSize: '12px',
                padding: '4px 8px',
                borderRadius: '6px',
                border: '1px solid var(--c-cbd5e1, #CBD5E1)',
                background: 'var(--c-ffffff, #FFFFFF)'
              }}
            >
              {categories.map(c => (
                <option key={c} value={c}>{c === 'all' ? 'All Categories' : c}</option>
              ))}
            </select>
          </div>
        }
      >
        <div className="rbac-table-container" style={{
          overflowX: 'auto',
          background: 'var(--c-ffffff, #FFFFFF)',
          borderRadius: '10px',
          border: '1px solid var(--c-e2e8f0, #E2E8F0)'
        }}>
          <table className="rbac-table" style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', fontSize: '13px' }}>
            <thead>
              <tr style={{ background: 'var(--c-f8fafc, #F8FAFC)', borderBottom: '1px solid var(--c-e2e8f0, #E2E8F0)' }}>
                <th style={{ padding: '12px 16px', fontWeight: 600 }}>Feature / Module</th>
                <th style={{ padding: '12px 16px', fontWeight: 600, width: '18%' }}>Admin Access</th>
                <th style={{ padding: '12px 16px', fontWeight: 600, width: '18%' }}>Reviewer Access</th>
                <th style={{ padding: '12px 16px', fontWeight: 600, width: '18%' }}>Explorer Access</th>
                <th style={{ padding: '12px 16px', fontWeight: 600, width: '15%', textAlign: 'center' }}>Your Status</th>
              </tr>
            </thead>
            <tbody>
              {filteredMatrix.map((row) => {
                const currentStatus = row[userRole].status;
                const isLockedForCurrent = currentStatus === 'locked';

                return (
                  <tr
                    key={row.feature}
                    style={{
                      borderBottom: '1px solid var(--c-eef2f6, #EEF2F6)',
                      background: isLockedForCurrent ? 'rgba(241, 245, 249, 0.4)' : 'var(--c-ffffff, #FFFFFF)'
                    }}
                  >
                    <td style={{ padding: '12px 16px' }}>
                      <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                        <span style={{ fontSize: '11px', color: 'var(--c-64748b, #64748B)', fontWeight: 600, textTransform: 'uppercase' }}>
                          {row.category}
                        </span>
                        <span style={{ color: 'var(--c-cbd5e1, #CBD5E1)' }}>•</span>
                        <strong style={{ color: 'var(--c-1e293b, #1E293B)' }}>{row.feature}</strong>
                      </div>
                      <div style={{ fontSize: '12px', color: 'var(--c-64748b, #64748B)', marginTop: '2px' }}>
                        {row.description}
                      </div>
                    </td>

                    <td style={{ padding: '12px 16px' }}>
                      <span style={{
                        display: 'inline-block',
                        padding: '2px 8px',
                        borderRadius: '4px',
                        fontSize: '11px',
                        fontWeight: 600,
                        background: 'var(--c-dcfce7, #DCFCE7)',
                        color: 'var(--c-15803d, #15803D)'
                      }}>
                        {row.admin.label}
                      </span>
                    </td>

                    <td style={{ padding: '12px 16px' }}>
                      <span style={{
                        display: 'inline-block',
                        padding: '2px 8px',
                        borderRadius: '4px',
                        fontSize: '11px',
                        fontWeight: 600,
                        background: row.reviewer.status === 'full' ? 'var(--c-dcfce7, #DCFCE7)' : row.reviewer.status === 'partial' ? 'var(--c-fef3c7, #FEF3C7)' : 'var(--c-f1f5f9, #F1F5F9)',
                        color: row.reviewer.status === 'full' ? 'var(--c-15803d, #15803D)' : row.reviewer.status === 'partial' ? 'var(--c-b45309, #B45309)' : 'var(--c-64748b, #64748B)'
                      }}>
                        {row.reviewer.label}
                      </span>
                    </td>

                    <td style={{ padding: '12px 16px' }}>
                      <span style={{
                        display: 'inline-block',
                        padding: '2px 8px',
                        borderRadius: '4px',
                        fontSize: '11px',
                        fontWeight: 600,
                        background: row.explorer.status === 'full' ? 'var(--c-dcfce7, #DCFCE7)' : row.explorer.status === 'partial' ? 'var(--c-dbeafe, #DBEAFE)' : 'var(--c-f1f5f9, #F1F5F9)',
                        color: row.explorer.status === 'full' ? 'var(--c-15803d, #15803D)' : row.explorer.status === 'partial' ? 'var(--c-1d4ed8, #1D4ED8)' : 'var(--c-64748b, #64748B)'
                      }}>
                        {row.explorer.label}
                      </span>
                    </td>

                    <td style={{ padding: '12px 16px', textAlign: 'center' }}>
                      {isLockedForCurrent ? (
                        <span style={{
                          display: 'inline-block',
                          padding: '3px 10px',
                          borderRadius: '12px',
                          fontSize: '11px',
                          fontWeight: 600,
                          background: 'var(--c-f1f5f9, #F1F5F9)',
                          color: 'var(--c-64748b, #64748B)'
                        }}>
                          Locked 🔒
                        </span>
                      ) : (
                        <Button
                          variant="secondary"
                          onClick={() => onNavigate(row.route)}
                          title={`Open ${row.feature}`}
                        >
                          Open →
                        </Button>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </Section>

      {/* Privilege Elevation Request Section */}
      <Section
        title="Request Role Elevation / Special Permissions"
        action={<span style={{ fontSize: '13px', color: 'var(--c-64748b, #64748B)' }}>Audited by Lead Administrator</span>}
      >
        <div style={{
          background: 'var(--c-ffffff, #FFFFFF)',
          border: '1px solid var(--c-e2e8f0, #E2E8F0)',
          borderRadius: '10px',
          padding: '20px'
        }}>
          {requestSubmitted ? (
            <div style={{
              background: 'var(--c-f0fdf4, #F0FDF4)',
              border: '1px solid var(--c-bbf7d0, #BBF7D0)',
              borderRadius: '8px',
              padding: '16px',
              color: 'var(--c-15803d, #15803D)',
              fontSize: '14px'
            }}>
              <strong style={{ display: 'block', marginBottom: '4px' }}>
                ✓ Elevation Request #PRV-8841 Submitted Successfully
              </strong>
              <span>
                Your request to elevate access to <strong>{requestedRole.toUpperCase()}</strong> has been recorded in the audit log. The Lead Researcher (vineet@kafal.ai) has been notified.
              </span>
            </div>
          ) : (
            <form onSubmit={handleElevationSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '16px' }}>
                <div>
                  <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--c-475569, #475569)', marginBottom: '6px' }}>
                    Desired Role or Privilege Level
                  </label>
                  <select
                    value={requestedRole}
                    onChange={(e) => setRequestedRole(e.target.value as any)}
                    style={{
                      width: '100%',
                      padding: '8px 12px',
                      borderRadius: '6px',
                      border: '1px solid var(--c-cbd5e1, #CBD5E1)',
                      fontSize: '13px'
                    }}
                  >
                    <option value="reviewer">Bilingual Native Reviewer & Linguist (Queue & Studio Access)</option>
                    <option value="admin">Lead Administrator (Full Platform & Release Gate Access)</option>
                    <option value="export">HuggingFace Gold Split & Bulk Export Token</option>
                  </select>
                </div>

                <div>
                  <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--c-475569, #475569)', marginBottom: '6px' }}>
                    Your Verified Email
                  </label>
                  <input
                    type="email"
                    value={roleMeta.email}
                    readOnly
                    style={{
                      width: '100%',
                      padding: '8px 12px',
                      borderRadius: '6px',
                      border: '1px solid var(--c-e2e8f0, #E2E8F0)',
                      background: 'var(--c-f8fafc, #F8FAFC)',
                      fontSize: '13px',
                      color: 'var(--c-64748b, #64748B)'
                    }}
                  />
                </div>
              </div>

              <div>
                <label style={{ display: 'block', fontSize: '12px', fontWeight: 600, color: 'var(--c-475569, #475569)', marginBottom: '6px' }}>
                  Linguistic Background & Justification
                </label>
                <textarea
                  rows={3}
                  value={justification}
                  onChange={(e) => setJustification(e.target.value)}
                  placeholder="E.g., Native speaker of Srinagariya Garhwali documenting local folk tales; requesting reviewer access to triage community submissions."
                  style={{
                    width: '100%',
                    padding: '8px 12px',
                    borderRadius: '6px',
                    border: '1px solid var(--c-cbd5e1, #CBD5E1)',
                    fontSize: '13px',
                    fontFamily: 'inherit',
                    resize: 'vertical'
                  }}
                  required
                />
              </div>

              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '10px' }}>
                <Button type="submit" variant="primary">
                  Submit Elevation Request →
                </Button>
              </div>
            </form>
          )}
        </div>
      </Section>
    </div>
  );
};
