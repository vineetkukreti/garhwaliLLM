import React, { useState, useEffect, useMemo } from 'react';
import { Route } from './types';
import { Shell } from './components/layout/Shell';

// Views
import { Dashboard } from './views/Dashboard';
import { ModelPlayground } from './views/ModelPlayground';
import { ModelBenchmark } from './views/ModelBenchmark';
import { ModelComparison } from './views/ModelComparison';
import { AnnotatorStudio } from './views/AnnotatorStudio';
import { DataExplorer } from './views/DataExplorer';
import { SourcesProvenance } from './views/SourcesProvenance';
import { ReviewQueue } from './views/ReviewQueue';
import { SentenceReview } from './views/SentenceReview';
import { LexiconStudio } from './views/LexiconStudio';
import { MorphologyStudio } from './views/MorphologyStudio';
import { GrammarStudio } from './views/GrammarStudio';
import { BlindReview } from './views/BlindReview';
import { ComparisonDesk } from './views/ComparisonDesk';
import { AdjudicationDesk } from './views/AdjudicationDesk';
import { AuditTrail } from './views/AuditTrail';
import { AnalyticsView } from './views/AnalyticsView';
import { ImportWizard } from './views/ImportWizard';
import { UserManagement } from './views/UserManagement';
import { TagTaxonomy } from './views/TagTaxonomy';
import { ReleasePreview } from './views/ReleasePreview';

const routeFromHash = (): Route => {
  const hash = window.location.hash.replace('#/', '') as Route;
  const validRoutes: Route[] = [
    'dashboard', 'queue', 'review', 'lexicon', 'morphology', 'grammar',
    'playground', 'benchmark', 'comparison-model', 'annotate',
    'explorer', 'sources', 'blind', 'comparison', 'adjudication',
    'audit', 'analytics', 'import', 'users', 'taxonomy', 'release'
  ];
  return validRoutes.includes(hash) ? hash : 'playground';
};

export const App: React.FC = () => {
  const [route, setRouteState] = useState<Route>(routeFromHash());

  const setRoute = (next: Route) => {
    window.location.hash = `/${next}`;
    setRouteState(next);
  };

  useEffect(() => {
    const onHashChange = () => setRouteState(routeFromHash());
    window.addEventListener('hashchange', onHashChange);
    return () => window.removeEventListener('hashchange', onHashChange);
  }, []);

  const renderActiveView = () => {
    switch (route) {
      case 'playground':
        return <ModelPlayground />;
      case 'benchmark':
        return <ModelBenchmark />;
      case 'comparison-model':
        return <ModelComparison />;
      case 'annotate':
        return <AnnotatorStudio />;
      case 'explorer':
        return <DataExplorer />;
      case 'sources':
        return <SourcesProvenance />;
      case 'dashboard':
        return <Dashboard onNavigate={setRoute} />;
      case 'queue':
        return <ReviewQueue onNavigate={setRoute} />;
      case 'review':
        return <SentenceReview onNavigate={setRoute} />;
      case 'lexicon':
        return <LexiconStudio onNavigate={setRoute} />;
      case 'morphology':
        return <MorphologyStudio />;
      case 'grammar':
        return <GrammarStudio />;
      case 'blind':
        return <BlindReview />;
      case 'comparison':
        return <ComparisonDesk onOpenAdjudication={() => setRoute('adjudication')} />;
      case 'adjudication':
        return <AdjudicationDesk />;
      case 'audit':
        return <AuditTrail />;
      case 'analytics':
        return <AnalyticsView />;
      case 'import':
        return <ImportWizard />;
      case 'users':
        return <UserManagement />;
      case 'taxonomy':
        return <TagTaxonomy />;
      case 'release':
        return <ReleasePreview />;
      default:
        return <ModelPlayground />;
    }
  };

  return (
    <Shell route={route} setRoute={setRoute}>
      {renderActiveView()}
    </Shell>
  );
};
