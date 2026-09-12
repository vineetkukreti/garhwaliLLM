import React from 'react';
import { Route, NavGroup } from '../../types';

type SidebarProps = {
  currentRoute: Route;
  onNavigate: (route: Route) => void;
  mobileOpen: boolean;
  onCloseMobile: () => void;
  queueCount?: string;
  adjudicationCount?: string;
  secondReviewCount?: string;
};

export const Sidebar: React.FC<SidebarProps> = ({
  currentRoute,
  onNavigate,
  mobileOpen,
  onCloseMobile,
  queueCount = '8',
  adjudicationCount = '2',
  secondReviewCount = '3'
}) => {
  const navGroups: NavGroup[] = [
    {
      label: 'MODEL & TESTING',
      items: [
        { route: 'playground', label: 'Model Playground', icon: '⚡', badgeTone: 'green' },
        { route: 'benchmark', label: 'Diagnostic Level Tester', icon: '📊' },
        { route: 'comparison-model', label: 'Model Comparison', icon: '⇄' }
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
      label: 'ADMIN & RELEASE',
      items: [
        { route: 'analytics', label: 'Quality Analytics', icon: '◒' },
        { route: 'import', label: 'Import Data', icon: '⇧' },
        { route: 'users', label: 'Users & Roles', icon: '♙' },
        { route: 'taxonomy', label: 'Tag Taxonomy', icon: '⌘' },
        { route: 'release', label: 'Release Preview', icon: '✓' }
      ]
    }
  ];

  return (
    <aside className={`sidebar ${mobileOpen ? 'mobile-open' : ''}`}>
      <div className="brand">
        <span className="brand-mark">प</span>
        <div>
          <strong>Kafal AI</strong>
          <small>Garhwali MT Platform</small>
        </div>
        <button className="mobile-close" onClick={onCloseMobile} aria-label="Close menu">
          ×
        </button>
      </div>

      <div className="workspace-switch">
        <span className="workspace-dot" />
        <div>
          <strong>Garhwali MT · v3.0</strong>
          <small>Unified Research Hub</small>
        </div>
        <span>⌄</span>
      </div>

      <nav>
        {navGroups.map((group) => (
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
        <div className="support">
          <span>?</span>
          <div>
            <strong>Documentation</strong>
            <small>Linguistic Guidelines</small>
          </div>
        </div>
        <div className="profile">
          <span className="avatar avatar-coral">VR</span>
          <div>
            <strong>Vineet Rawat</strong>
            <small>Lead Researcher · Active</small>
          </div>
          <span>···</span>
        </div>
      </div>
    </aside>
  );
};
