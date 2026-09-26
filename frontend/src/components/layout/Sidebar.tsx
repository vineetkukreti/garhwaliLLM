import React from 'react';
import { Route, UserRole } from '../../types';
import { DesignEmblem } from '../common/DesignEmblem';
import { ThemeToggle } from '../../theme/ThemeToggle';
import { checkRouteAccess, getSessionAccount } from '../../auth/authService';

type SidebarProps = {
  currentRoute: Route;
  onNavigate: (route: Route) => void;
  mobileOpen: boolean;
  onCloseMobile: () => void;
  onLogout: () => void;
  queueCount?: string;
  adjudicationCount?: string;
  secondReviewCount?: string;
  userRole?: UserRole;
};
const explorerItems: [Route, string][] = [
  ['playground', 'Model Playground'],
  ['voice', 'Voice & Song Studio'],
  ['vision', 'Vision & Manuscript OCR'],
  ['preferences', 'My Preferences']
];

const reviewerItems: [Route, string][] = [
  ['queue', 'Review Queue'],
  ['annotate', 'Annotation Studio'],
  ['review', 'Sentence Pairs'],
  ['blind', 'Second Review'],
  ['adjudication', 'Adjudication Desk'],
  ['explorer', 'Corpus Explorer'],
  ['lexicon', 'Lexicon Studio'],
  ['morphology', 'Morphology'],
  ['grammar', 'Grammar Rules'],
  ['copilot', 'Data Reviewer Copilot'],
  ['preferences', 'My Preferences']
];

const adminItems: [Route, string][] = [
  ['dashboard', 'Overview'],
  ['playground', 'Model Playground'],
  ['benchmark', 'Diagnostic Level Tester'],
  ['comparison-model', 'Compare Checkpoints'],
  ['annotate', 'Annotation Studio'],
  ['explorer', 'Corpus Explorer'],
  ['sources', 'Sources & Provenance'],
  ['queue', 'Review Queue'],
  ['review', 'Sentence Pairs'],
  ['lexicon', 'Lexicon Studio'],
  ['morphology', 'Morphology'],
  ['grammar', 'Grammar Rules'],
  ['blind', 'Second Review'],
  ['comparison', 'Compare Decisions'],
  ['adjudication', 'Adjudication Desk'],
  ['audit', 'Audit Trail'],
  ['voice', 'Voice & Song Studio'],
  ['vision', 'Vision & Manuscript OCR'],
  ['copilot', 'Data Reviewer Copilot'],
  ['analytics', 'Quality Analytics'],
  ['import', 'Import Data'],
  ['users', 'Users & Roles'],
  ['taxonomy', 'Tag Taxonomy'],
  ['release', 'Release Preview'],
  ['access', 'Role Access Hub'],
  ['apikeys', 'API Keys & Integrations'],
  ['settings', 'Settings & Health'],
  ['preferences', 'My Preferences']
];

export const Sidebar: React.FC<SidebarProps> = ({ currentRoute, onNavigate, mobileOpen, onCloseMobile, onLogout, userRole = 'admin' }) => {
  const items = userRole === 'admin'
    ? adminItems
    : userRole === 'reviewer'
      ? reviewerItems
      : explorerItems;
  const title = userRole === 'admin'
    ? 'Admin & infrastructure'
    : userRole === 'reviewer'
      ? 'Linguistic review'
      : 'Community Explorer';
  const subtitle = userRole === 'admin'
    ? 'v4 environment • Audit active'
    : userRole === 'reviewer'
      ? 'Independent review'
      : 'Native contribution';
  const navigate = (route: Route) => { onNavigate(route); onCloseMobile(); };
  const renderLink = ([route, label]: [Route, string]) => <button key={route} className={currentRoute === route ? 'active' : ''} aria-current={currentRoute === route ? 'page' : undefined} onClick={() => navigate(route)}>{label}</button>;
  const sessionUser = getSessionAccount();
  const profileMeta = {
    admin: { name: sessionUser?.name || 'Vineet Kukreti', role: 'Research Engineer & Lead Researcher', avatar: 'VK' },
    reviewer: { name: sessionUser?.name || 'Anita Sharma', role: 'Bilingual Native Reviewer', avatar: 'AS' },
    explorer: { name: sessionUser?.name || 'Community Explorer', role: 'Community Explorer', avatar: 'E' }
  }[userRole];

  return <aside className={'sidebar pen-sidebar ' + (mobileOpen ? 'mobile-open' : '')}>
    <div className="pen-sidebar-heading"><DesignEmblem /><button className="mobile-close" onClick={onCloseMobile} aria-label="Close menu">×</button></div>
    <h2>{title}</h2><p>{subtitle}</p>
    <nav aria-label={title}>{items.map(renderLink)}</nav>
    <p className="pen-sidebar-note">{userRole === 'explorer' ? <>Dialect: Srinagariya<br />Shortcuts: ? for guidelines</> : userRole === 'reviewer' ? <>Independent review<br />Blind mode hides prior decisions</> : <>Server permissions required<br />Release gates remain enforced</>}</p>
    <div className="pen-sidebar-user" style={{ padding: '10px 14px', margin: '8px 0', borderRadius: '8px', background: 'rgba(255,255,255,0.06)', display: 'flex', alignItems: 'center', gap: '10px' }}>
      <span className="pen-avatar" style={{ width: '28px', height: '28px', borderRadius: '50%', background: 'var(--c-17443d, #17443D)', color: '#FFFFFF', display: 'flex', alignItems: 'center', justifyContent: 'center', fontWeight: 700, fontSize: '11px', flexShrink: 0 }}>
        {profileMeta.avatar}
      </span>
      <div style={{ minWidth: 0, lineHeight: 1.2 }}>
        <strong style={{ display: 'block', fontSize: '12.5px', color: '#FFFFFF', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{profileMeta.name}</strong>
        <small style={{ color: 'rgba(255,255,255,0.7)', fontSize: '11px' }}>{profileMeta.role}</small>
      </div>
    </div>
    <div className="pen-session-controls"><ThemeToggle /><button onClick={onLogout}>Sign out</button></div>
  </aside>;
};
