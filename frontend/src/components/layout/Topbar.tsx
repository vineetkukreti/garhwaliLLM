import React from 'react';
import { Route, UserRole } from '../../types';
import kafalIcon from '../../assets/kafal_ai_icon.png';
import kafalBrandLogo from '../../assets/kafal_brand_logo.png';
import { ThemeToggle } from '../../theme/ThemeToggle';

type TopbarProps = {
  currentRoute: Route;
  onOpenMobile: () => void;
  onNavigate: (route: Route) => void;
  onLogout: () => void;
  modelLoaded?: boolean;
  modelVersion?: string;
  userRole?: UserRole;
};

export const Topbar: React.FC<TopbarProps> = ({
  currentRoute,
  onOpenMobile,
  onNavigate,
  onLogout,
  modelLoaded = true,
  modelVersion = 'v4.0-production (IndicTrans2)',
  userRole = 'admin'
}) => {
  const getBreadcrumb = (route: Route): string => {
    switch (route) {
      case 'playground': return 'Model & Testing / Interactive Playground';
      case 'benchmark': return 'Model & Testing / Diagnostic Level Tester';
      case 'comparison-model': return 'Model & Testing / Model Checkpoint Comparison';
      case 'annotate': return 'Data Annotation / Annotation Studio';
      case 'explorer': return 'Explore All Data / Unified Corpus Browser';
      case 'sources': return 'Explore All Data / Sources & Provenance';
      case 'dashboard': return 'Review Workspace / Overview Dashboard';
      case 'queue': return 'Review Workspace / Review Queue';
      case 'review': return 'Review Workspace / Sentence Pair Review';
      case 'lexicon': return 'Review Workspace / Lexicon Studio';
      case 'morphology': return 'Review Workspace / Morphology Paradigms';
      case 'grammar': return 'Review Workspace / Grammar Rules';
      case 'blind': return 'Quality Control / Second Review';
      case 'comparison': return 'Quality Control / Decision Comparison';
      case 'adjudication': return 'Quality Control / Adjudication Desk';
      case 'audit': return 'Quality Control / Immutable Audit Log';
      case 'analytics': return 'Admin & Release / Quality Analytics';
      case 'import': return 'Admin & Release / Batch Import Wizard';
      case 'users': return 'Admin & Release / Users & Permissions';
      case 'taxonomy': return 'Admin & Release / Error Tag Taxonomy';
      case 'release': return 'Admin & Release / Release Preview & Gates';
      case 'settings': return 'System / Settings Command Center';
      case 'preferences': return 'Settings / Reviewer Preferences';
      case 'apikeys': return 'Settings / API Keys & Integrations';
      case 'access': return 'Account & Governance / Role Access Hub';
      case 'export': return 'Admin & Release / Dataset Export Pipeline';
      case 'workflow': return 'Contributor Studio / Workflow Guidelines';
      case 'workspaces': return 'Workspace / Selector';
      default: return 'Workspace / Overview';
    }
  };

  const roleMeta = {
    admin: { label: 'Admin', title: 'Administrator: Full platform access', avatar: 'VK' },
    reviewer: { label: 'Reviewer', title: 'Reviewer: Verification & annotation', avatar: 'AS' },
    explorer: { label: 'Explorer', title: 'Community Explorer: Public guest', avatar: 'E' }
  }[userRole];

  return (
    <header className="topbar">
      <div className="topbar-left">
        <button className="mobile-menu" onClick={onOpenMobile} aria-label="Open sidebar menu">
          ☰
        </button>
        <div className="topbar-brand-chip" onClick={() => onNavigate('dashboard')} title="कafal AI · Dashboard">
          <img src={kafalBrandLogo} alt="कafal AI" className="topbar-logo-img" />
        </div>
        <span className="topbar-divider">/</span>
        <div className="crumb">
          {getBreadcrumb(currentRoute)}
        </div>
      </div>

      <div className="top-actions">
        {/* Clickable Role Pill */}
        <button
          className="model-brand-pill clickable"
          onClick={() => onNavigate('access')}
          title={`${roleMeta.title} · Click to inspect Role Access & Permissions Hub`}
          style={{ cursor: 'pointer', border: '1px solid var(--c-b7dfc8, #b7dfc8)', display: 'inline-flex', alignItems: 'center', gap: '6px' }}
        >
          <span style={{ width: '6px', height: '6px', borderRadius: '50%', background: 'var(--c-17443d, #17443D)' }} />
          <span>{roleMeta.label}</span>
        </button>

        <div className="model-status-pill" title={`Active checkpoint: ${modelVersion}`}>
          <span className={`status-indicator ${modelLoaded ? 'online' : 'offline'}`} />
          <span className="model-label">{modelLoaded ? modelVersion : 'Model Offline'}</span>
        </div>

        <button className="icon-button" onClick={() => onNavigate('playground')} title="Open Live Model Playground">
          ▶
        </button>
        <button className="icon-button" onClick={() => onNavigate('explorer')} title="Search Entire Corpus">
          ⌕
        </button>
        <button className="icon-button" onClick={() => onNavigate('settings')} title="Settings, Preferences & API Integrations">
          ⚙
        </button>
        <ThemeToggle />
        <button className="logout-button" onClick={onLogout} title="Sign out of workspace">Sign out</button>
        <span
          className="top-avatar clickable"
          onClick={() => onNavigate('settings')}
          style={{ cursor: 'pointer' }}
          title={`Active Persona: ${roleMeta.label} · Click to open Settings`}
        >
          {roleMeta.avatar}
        </span>
      </div>
    </header>
  );
};
