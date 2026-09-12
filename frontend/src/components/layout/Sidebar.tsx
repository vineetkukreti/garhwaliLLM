import kafalIcon from '../../assets/kafal_ai_icon.png';
import React from 'react';
import { Route, NavGroup, UserRole } from '../../types';

type SidebarProps = {
  currentRoute: Route;
  onNavigate: (route: Route) => void;
  mobileOpen: boolean;
  onCloseMobile: () => void;
  queueCount?: string;
  adjudicationCount?: string;
  secondReviewCount?: string;
  userRole?: UserRole;
  onRoleChange?: (role: UserRole) => void;
};

export const Sidebar: React.FC<SidebarProps> = ({
  currentRoute,
  onNavigate,
  mobileOpen,
  onCloseMobile,
  queueCount = '8',
  adjudicationCount = '2',
  secondReviewCount = '3',
  userRole = 'admin'
}) => {
  const getNavGroups = (): NavGroup[] => {
    if (userRole === 'explorer') {
      return [
        {
          label: 'COMMUNITY EXPLORER',
          items: [
            { route: 'dashboard', label: 'Overview Dashboard', icon: '⌂' },
            { route: 'playground', label: 'Model Playground', icon: '▶', badgeTone: 'green' },
            { route: 'voice', label: 'Voice & Song Studio', icon: '∿' },
            { route: 'access', label: 'Role Access Hub', icon: '🔐' }
          ]
        },
        {
          label: 'ACCOUNT & ACCESS',
          items: [
            { route: 'settings', label: 'Explorer Profile & Settings', icon: '⚙' }
          ]
        }
      ];
    }

    if (userRole === 'reviewer') {
      return [
        {
          label: 'MODEL & TESTING',
          items: [
            { route: 'playground', label: 'Model Playground', icon: '▶', badgeTone: 'green' },
            { route: 'benchmark', label: 'Diagnostic Level Tester', icon: '◒' }
          ]
        },
        {
          label: 'DATA ANNOTATION',
          items: [
            { route: 'annotate', label: 'Annotation Studio', icon: '✎', count: 'Live', badgeTone: 'violet' }
          ]
        },
        {
          label: 'EXPLORE ALL DATA',
          items: [
            { route: 'explorer', label: 'Corpus Explorer', icon: '⌕' }
          ]
        },
        {
          label: 'REVIEW WORKSPACE',
          items: [
            { route: 'dashboard', label: 'Overview', icon: '⌂' },
            { route: 'queue', label: 'Review Queue', icon: '≡', count: queueCount, badgeTone: 'amber' },
            { route: 'review', label: 'Sentence Pairs', icon: '↔' },
            { route: 'lexicon', label: 'Lexicon Studio', icon: '◈' },
            { route: 'morphology', label: 'Morphology', icon: '▦' },
            { route: 'grammar', label: 'Grammar Rules', icon: '✦' }
          ]
        },
        {
          label: 'QUALITY CONTROL',
          items: [
            { route: 'blind', label: 'Second Review', icon: '◉', count: secondReviewCount, badgeTone: 'violet' },
            { route: 'comparison', label: 'Compare Decisions', icon: '⇄' },
            { route: 'adjudication', label: 'Adjudication Desk', icon: '⚖', count: adjudicationCount, badgeTone: 'red' }
          ]
        },
        {
          label: 'SPEECH & TOOLS',
          items: [
            { route: 'voice', label: 'Voice & Song Studio', icon: '∿' },
            { route: 'copilot', label: 'Data Reviewer Copilot', icon: '⌥', count: 'AI', badgeTone: 'violet' }
          ]
        },
        {
          label: 'ACCOUNT & ACCESS',
          items: [
            { route: 'access', label: 'Role Access Hub', icon: '🔐' },
            { route: 'preferences', label: 'My Preferences', icon: '⚡' },
            { route: 'settings', label: 'Reviewer Settings & Preferences', icon: '⚙' }
          ]
        }
      ];
    }

    return [
      {
        label: 'MODEL & TESTING',
        items: [
          { route: 'playground', label: 'Model Playground', icon: '▶', badgeTone: 'green' },
          { route: 'benchmark', label: 'Diagnostic Level Tester', icon: '◒' },
          { route: 'comparison-model', label: 'Compare Checkpoints', icon: '⇄' }
        ]
      },
      {
        label: 'DATA ANNOTATION',
        items: [
          { route: 'annotate', label: 'Annotation Studio', icon: '✎', count: 'Live', badgeTone: 'violet' }
        ]
      },
      {
        label: 'EXPLORE ALL DATA',
        items: [
          { route: 'explorer', label: 'Corpus Explorer', icon: '⌕' },
          { route: 'sources', label: 'Sources & Provenance', icon: '⌁' }
        ]
      },
      {
        label: 'REVIEW WORKSPACE',
        items: [
          { route: 'dashboard', label: 'Overview', icon: '⌂' },
          { route: 'queue', label: 'Review Queue', icon: '≡', count: queueCount, badgeTone: 'amber' },
          { route: 'review', label: 'Sentence Pairs', icon: '↔' },
          { route: 'lexicon', label: 'Lexicon Studio', icon: '◈' },
          { route: 'morphology', label: 'Morphology', icon: '▦' },
          { route: 'grammar', label: 'Grammar Rules', icon: '✦' }
        ]
      },
      {
        label: 'QUALITY CONTROL',
        items: [
          { route: 'blind', label: 'Second Review', icon: '◉', count: secondReviewCount, badgeTone: 'violet' },
          { route: 'comparison', label: 'Compare Decisions', icon: '⇄' },
          { route: 'adjudication', label: 'Adjudication Desk', icon: '⚖', count: adjudicationCount, badgeTone: 'red' },
          { route: 'audit', label: 'Audit Trail', icon: '◷' }
        ]
      },
      {
        label: 'SPEECH & TOOLS',
        items: [
          { route: 'voice', label: 'Voice & Song Studio', icon: '∿' },
          { route: 'vision', label: 'Vision & Manuscript OCR', icon: '⊡' },
          { route: 'copilot', label: 'Data Reviewer Copilot', icon: '⌥', count: 'AI', badgeTone: 'violet' }
        ]
      },
      {
        label: 'ADMIN & RELEASE',
        items: [
          { route: 'analytics', label: 'Quality Analytics', icon: '◒' },
          { route: 'import', label: 'Import Data', icon: '⇧' },
          { route: 'users', label: 'Users & Roles', icon: '♙' },
          { route: 'taxonomy', label: 'Tag Taxonomy', icon: '⌘' },
          { route: 'release', label: 'Release Preview', icon: '✓' },
          { route: 'access', label: 'Role Access Hub', icon: '🔐' },
          { route: 'apikeys', label: 'API Keys & Integrations', icon: '🔑' },
          { route: 'settings', label: 'Settings & Health', icon: '⚙' },
          { route: 'preferences', label: 'My Preferences', icon: '⚡' }
        ]
      }
    ];
  };

  const profileMeta = {
    admin: { name: 'Vineet Kukreti', role: 'Founder & Lead Researcher', avatar: 'VK', color: 'coral' },
    reviewer: { name: 'Anita Sharma', role: 'Bilingual Native Reviewer', avatar: 'AS', color: 'violet' },
    explorer: { name: 'Priya Rawat', role: 'Community Explorer', avatar: 'PR', color: 'blue' }
  }[userRole];

  return (
    <aside className={`sidebar ${mobileOpen ? 'mobile-open' : ''}`}>
      <div className="brand">
        <img src={kafalIcon} alt="कafal AI" className="brand-logo-img" />
        <div>
          <strong>कafal AI</strong>
          <small>Himalayan Cultural AI</small>
        </div>
        <button className="mobile-close" onClick={onCloseMobile} aria-label="Close menu">
          ×
        </button>
      </div>

      <div className="workspace-switch" onClick={() => onNavigate('settings')} style={{ cursor: 'pointer' }}>
        <span className="workspace-dot" />
        <div>
          <strong>कafal AI · v4.0</strong>
          <small>{userRole === 'admin' ? 'Admin Mode' : userRole === 'reviewer' ? 'Reviewer Mode' : 'Explorer Mode'}</small>
        </div>
        <span style={{ marginLeft: 'auto', fontSize: '11px', color: 'var(--c-66766f, #66766F)' }}>⚙</span>
      </div>

      <nav>
        {getNavGroups().map((group) => (
          <div className="nav-group" key={group.label}>
            <span className="nav-label">{group.label}</span>
            {group.items.map((item) => (
              <button
                key={item.route}
                className={currentRoute === item.route ? 'active' : ''}
                onClick={() => {
                  onNavigate(item.route);
                  onCloseMobile();
                }}
              >
                <span className="nav-icon">{item.icon}</span>
                <span>{item.label}</span>
                {item.count && <b>{item.count}</b>}
              </button>
            ))}
          </div>
        ))}
      </nav>

      <div className="sidebar-bottom">
        <div
          className="support clickable"
          onClick={() => onNavigate('portal')}
          style={{ cursor: 'pointer' }}
          title="Learn how कafal AI works: Data collection, review, verification, release & evaluation"
        >
          <span>?</span>
          <div>
            <strong>How कafal AI Works</strong>
            <small>Lifecycle Map & Guides</small>
          </div>
        </div>
        <div
          className="profile"
          onClick={() => onNavigate('settings')}
          style={{ cursor: 'pointer' }}
          title="Click to open Settings & Bio"
        >
          <span className={`avatar avatar-${profileMeta.color}`}>{profileMeta.avatar}</span>
          <div>
            <strong>{profileMeta.name}</strong>
            <small>{profileMeta.role}</small>
          </div>
          <span style={{ fontSize: '14px' }}>⚙</span>
        </div>
      </div>
    </aside>
  );
};
