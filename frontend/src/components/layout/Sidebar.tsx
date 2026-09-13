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
          label: 'CONTRIBUTOR STUDIO',
          items: [
            { route: 'dashboard', label: 'Today', icon: '⌂' },
            { route: 'annotate', label: 'Annotation studio', icon: '✎', count: 'Live', badgeTone: 'violet' },
            { route: 'voice', label: 'Voice studio', icon: '∿' },
            { route: 'vision', label: 'Manuscripts & OCR', icon: '⊡' },
            { route: 'preferences', label: 'Preferences', icon: '⚙' }
          ]
        }
      ];
    }

    if (userRole === 'reviewer') {
      return [
        {
          label: 'LINGUISTIC REVIEW',
          items: [
            { route: 'queue', label: 'My review queue', icon: '≡', count: queueCount, badgeTone: 'amber' },
            { route: 'dashboard', label: 'Assigned records', icon: '⌂' },
            { route: 'review', label: 'Decision desk', icon: '↔' },
            { route: 'blind', label: 'Blind second review', icon: '◉', count: secondReviewCount, badgeTone: 'violet' },
            { route: 'adjudication', label: 'Adjudication', icon: '⚖', count: adjudicationCount, badgeTone: 'red' },
            { route: 'explorer', label: 'Corpus & lexicon', icon: '⌕' },
            { route: 'morphology', label: 'Morphology', icon: '▦' },
            { route: 'grammar', label: 'Grammar rules', icon: '✦' },
            { route: 'preferences', label: 'Preferences', icon: '⚙' }
          ]
        }
      ];
    }

    return [
      {
        label: 'ADMIN & INFRASTRUCTURE',
        items: [
          { route: 'import', label: 'Import data', icon: '⇧' },
          { route: 'analytics', label: 'Corpus analytics', icon: '◒' },
          { route: 'release', label: 'Quality & releases', icon: '✓' },
          { route: 'playground', label: 'Model playground', icon: '▶', badgeTone: 'green' },
          { route: 'benchmark', label: 'Benchmarks', icon: '◒' },
          { route: 'users', label: 'Users & permissions', icon: '♙' },
          { route: 'audit', label: 'Audit log', icon: '◷' },
          { route: 'apikeys', label: 'Keys & integrations', icon: '🔑' },
          { route: 'settings', label: 'System health', icon: '⚙' }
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
