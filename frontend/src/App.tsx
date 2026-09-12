import React, { useState, useEffect } from 'react';
import { Route, UserRole } from './types';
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
import { LandingPortal } from './views/LandingPortal';
import { AboutFounder } from './views/AboutFounder';
import { ContactUs } from './views/ContactUs';
import { CulturalManifesto } from './views/CulturalManifesto';
import { OpenResearch } from './views/OpenResearch';
import { Login } from './views/Login';
import { VoiceStudio } from './views/VoiceStudio';
import { VisionLab } from './views/VisionLab';
import { CopilotDesk } from './views/CopilotDesk';
import { SystemSettings } from './views/SystemSettings';
import { ApiKeys } from './views/ApiKeys';
import { AnnotatorPreferences } from './views/AnnotatorPreferences';
import { AccessPermissions } from './views/AccessPermissions';
import { saveScreenState } from './services/api';

const AUTH_KEY = 'kafal-workspace-session';
const ROLE_KEY = 'kafal-user-role';
const PUBLIC_ROUTES: Route[] = ['portal', 'about', 'contact', 'manifesto', 'research', 'login'];

const routeFromHash = (): Route => {
  const hash = window.location.hash.replace('#/', '') as Route;
  const validRoutes: Route[] = [
    'dashboard', 'queue', 'review', 'lexicon', 'morphology', 'grammar',
    'playground', 'benchmark', 'comparison-model', 'annotate',
    'explorer', 'sources', 'blind', 'comparison', 'adjudication',
    'audit', 'analytics', 'import', 'users', 'taxonomy', 'release',
    'voice', 'vision', 'copilot', 'settings', 'apikeys', 'preferences',
    'access',
    'portal', 'about', 'contact', 'manifesto', 'research', 'login'
  ];
  return validRoutes.includes(hash) ? hash : 'portal';
};

export const App: React.FC = () => {
  const [route, setRouteState] = useState<Route>(routeFromHash());
  const [isAuthenticated, setIsAuthenticated] = useState(
    () => window.sessionStorage.getItem(AUTH_KEY) === 'authenticated'
  );
  const [userRole, setUserRole] = useState<UserRole>(
    () => (window.sessionStorage.getItem(ROLE_KEY) as UserRole) || 'admin'
  );

  const handleRoleChange = (nextRole: UserRole) => {
    window.sessionStorage.setItem(ROLE_KEY, nextRole);
    setUserRole(nextRole);
  };

  const setRoute = (next: Route) => {
    const destination = !isAuthenticated && !PUBLIC_ROUTES.includes(next) ? 'login' : next;
    window.location.hash = `/${destination}`;
    setRouteState(destination);
  };

  useEffect(() => {
    const onHashChange = () => {
      const next = routeFromHash();
      if (!isAuthenticated && !PUBLIC_ROUTES.includes(next)) {
        window.location.hash = '/login';
        setRouteState('login');
        return;
      }
      setRouteState(next);
    };
    window.addEventListener('hashchange', onHashChange);
    return () => window.removeEventListener('hashchange', onHashChange);
  }, [isAuthenticated]);

  useEffect(() => {
    if (isAuthenticated && !PUBLIC_ROUTES.includes(route)) {
      void saveScreenState('navigation', { last_route: route, visited_at: new Date().toISOString() });
    }
  }, [isAuthenticated, route]);

  useEffect(() => {
    if (!window.location.hash) {
      setRoute(isAuthenticated ? 'dashboard' : 'portal');
    } else if (!isAuthenticated && !PUBLIC_ROUTES.includes(route)) {
      setRoute('login');
    }
  }, [isAuthenticated]);

  const login = (_email: string, role?: UserRole) => {
    const nextRole = role || (
      _email.toLowerCase().includes('anita') || _email.toLowerCase().includes('reviewer') ? 'reviewer' :
      _email.toLowerCase().includes('priya') || _email.toLowerCase().includes('explorer') ? 'explorer' :
      'admin'
    );
    window.sessionStorage.setItem(AUTH_KEY, 'authenticated');
    window.sessionStorage.setItem(ROLE_KEY, nextRole);
    setUserRole(nextRole);
    setIsAuthenticated(true);
    const targetRoute: Route = nextRole === 'reviewer' ? 'queue' : nextRole === 'explorer' ? 'playground' : 'dashboard';
    window.location.hash = `/${targetRoute}`;
    setRouteState(targetRoute);
  };

  const logout = () => {
    window.sessionStorage.removeItem(AUTH_KEY);
    window.sessionStorage.removeItem(ROLE_KEY);
    setUserRole('admin');
    setIsAuthenticated(false);
    window.location.hash = '/portal';
    setRouteState('portal');
  };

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
        return <ReleasePreview onNavigate={setRoute} />;
      case 'voice':
        return <VoiceStudio />;
      case 'vision':
        return <VisionLab />;
      case 'copilot':
        return <CopilotDesk />;
      case 'settings':
        return <SystemSettings defaultTab="profile" userRole={userRole} onRoleChange={handleRoleChange} onNavigate={setRoute} />;
      case 'preferences':
        return <SystemSettings defaultTab="preferences" userRole={userRole} onRoleChange={handleRoleChange} onNavigate={setRoute} />;
      case 'apikeys':
        return <SystemSettings defaultTab="integrations" userRole={userRole} onRoleChange={handleRoleChange} onNavigate={setRoute} />;
      case 'access':
        return <AccessPermissions userRole={userRole} onRoleChange={handleRoleChange} onNavigate={setRoute} />;
      case 'portal':
        return <LandingPortal onNavigate={setRoute} />;
      case 'about':
        return <AboutFounder onNavigate={setRoute} />;
      case 'contact':
        return <ContactUs onNavigate={setRoute} />;
      case 'manifesto':
        return <CulturalManifesto onNavigate={setRoute} />;
      case 'research':
        return <OpenResearch onNavigate={setRoute} />;
      case 'login':
        return <Login onLogin={login} onNavigate={setRoute} />;
      default:
        return <Dashboard onNavigate={setRoute} />;
    }
  };

  if (!isAuthenticated && !PUBLIC_ROUTES.includes(route)) {
    return <Login onLogin={login} onNavigate={setRoute} />;
  }

  if (PUBLIC_ROUTES.includes(route)) {
    return renderActiveView();
  }

  return (
    <Shell
      route={route}
      setRoute={setRoute}
      onLogout={logout}
      userRole={userRole}
      onRoleChange={handleRoleChange}
    >
      {renderActiveView()}
    </Shell>
  );
};
