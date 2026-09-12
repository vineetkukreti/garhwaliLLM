import React from 'react';
import { Route } from '../../types';

type TopbarProps = {
  currentRoute: Route;
  onOpenMobile: () => void;
  onNavigate: (route: Route) => void;
  modelLoaded?: boolean;
  modelVersion?: string;
};

export const Topbar: React.FC<TopbarProps> = ({
  currentRoute,
  onOpenMobile,
  onNavigate,
  modelLoaded = true,
  modelVersion = 'v3.0-best (mT5-small)'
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
      default: return 'Workspace / Overview';
    }
  };

  return (
    <header className="topbar">
      <div className="topbar-left">
        <button className="mobile-menu" onClick={onOpenMobile} aria-label="Open sidebar menu">
          ☰
        </button>
        <div className="crumb">
          {getBreadcrumb(currentRoute)}
        </div>
      </div>

      <div className="top-actions">
        <div className="model-status-pill" title={`Active checkpoint: ${modelVersion}`}>
          <span className={`status-indicator ${modelLoaded ? 'online' : 'offline'}`} />
          <span className="model-label">{modelLoaded ? modelVersion : 'Model Offline'}</span>
        </div>

        <button className="icon-button" onClick={() => onNavigate('playground')} title="Open Live Model Playground">
          ⚡
        </button>
        <button className="icon-button" onClick={() => onNavigate('explorer')} title="Search Entire Corpus">
          ⌕
        </button>
        <button className="icon-button notification" title="2 adjudication conflicts pending">
          ♧<i />
        </button>
        <span className="top-avatar" title="Vineet Rawat (Lead Researcher)">VR</span>
      </div>
    </header>
  );
};
