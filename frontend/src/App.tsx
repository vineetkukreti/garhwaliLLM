import React, { useState, useEffect } from 'react';
import { Route, UserRole } from './types';
import { Shell } from './components/layout/Shell';
import { ThemeToggle } from './theme/ThemeToggle';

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
import { WorkflowMap } from './views/WorkflowMap';
import { WorkspaceSelector } from './views/WorkspaceSelector';
import { InteractionMatrixView } from './views/InteractionMatrixView';
import { UxReviewView } from './views/UxReviewView';
import { UiStatesGallery } from './views/UiStatesGallery';
import { DatasetExport } from './views/DatasetExport';
import { PermissionDenied } from './views/PermissionDenied';
import { checkRouteAccess, logoutUser, getSessionAccount, homeForRole } from './auth/authService';
import { saveScreenState } from './services/api';

const AUTH_KEY = 'kafal-workspace-session';
const ROLE_KEY = 'kafal-user-role';
const PUBLIC_ROUTES: Route[] = ['portal', 'about', 'contact', 'manifesto', 'research', 'login'];

const VALID_ROUTES: Route[] = [
  'dashboard', 'queue', 'review', 'lexicon', 'morphology', 'grammar',
  'playground', 'benchmark', 'comparison-model', 'annotate',
  'explorer', 'sources', 'blind', 'comparison', 'adjudication',
  'audit', 'analytics', 'import', 'users', 'taxonomy', 'release',
  'voice', 'vision', 'copilot', 'settings', 'apikeys', 'preferences',
  'access', 'workflow', 'workspaces', 'export', 'states', 'matrix', 'ux-review',
  'portal', 'about', 'contact', 'manifesto', 'research', 'login'
];

/**
 * Extracts the current Route from the browser URL.
 * Checks both HTML5 pathname (/dashboard) and legacy hash (#/dashboard or #dashboard).
 */
const getRouteFromUrl = (): Route => {
  // 1. Check hash first to support hash-based navigation & automated tests
  if (window.location.hash) {
    const rawHash = window.location.hash.replace(/^#\/?/, '').split('?')[0].trim();
    if (VALID_ROUTES.includes(rawHash as Route)) {
      return rawHash as Route;
    }
  }

  // 2. Check HTML5 clean pathname (e.g. /dashboard or /benchmark)
  const pathPart = window.location.pathname.replace(/^\/+/, '').split('/')[0].split('?')[0].trim();
  if (VALID_ROUTES.includes(pathPart as Route)) {
    return pathPart as Route;
  }

  return 'portal';
};

/**
 * Converts a Route enum to a clean browser URL path.
 */
const getPathForRoute = (r: Route): string => {
  return r === 'portal' ? '/' : `/${r}`;
};

export const App: React.FC = () => {
  const [isAuthenticated, setIsAuthenticated] = useState(
    () => !!getSessionAccount()
  );
  const [userRole, setUserRole] = useState<UserRole>(
    () => getSessionAccount()?.role || 'explorer'
  );

  const [route, setRouteState] = useState<Route>(() => {
    const initial = getRouteFromUrl();
    const authed = !!getSessionAccount();
    if (!authed && !PUBLIC_ROUTES.includes(initial)) {
      return 'login';
    }
    if (authed && (initial === 'portal' && (window.location.pathname === '/' || window.location.hash === '#/portal' || window.location.hash === ''))) {
      return homeForRole(getSessionAccount()!.role);
    }
    return initial;
  });


  const setRoute = (next: Route, replace = false) => {
    const destination = !isAuthenticated && !PUBLIC_ROUTES.includes(next) ? 'login' : next;

    // Check if the current session is using hash-based routing
    if (window.location.hash || window.location.pathname === '/') {
      const targetHash = `#/${destination}`;
      if (window.location.hash !== targetHash) {
        if (replace) {
          window.location.replace(targetHash);
        } else {
          window.location.hash = targetHash;
        }
      }
    } else {
      const targetPath = getPathForRoute(destination);
      if (window.location.pathname !== targetPath) {
        if (replace) {
          window.history.replaceState({ route: destination }, '', targetPath);
        } else {
          window.history.pushState({ route: destination }, '', targetPath);
        }
      }
    }
    setRouteState(destination);
  };

  // Sync state with browser Back/Forward navigation (popstate) and hashchange
  useEffect(() => {
    const onLocationChange = () => {
      const isAuthed = !!getSessionAccount();
      if (window.location.hash) {
        const rawHash = window.location.hash.replace(/^#\/?/, '').split('?')[0].trim() as Route;
        if (VALID_ROUTES.includes(rawHash)) {
          const dest = !isAuthed && !PUBLIC_ROUTES.includes(rawHash) ? 'login' : rawHash;
          if (dest !== rawHash) {
            window.location.hash = `#/${dest}`;
          }
          setRouteState(dest);
          return;
        }
      }

      const next = getRouteFromUrl();
      if (!isAuthed && !PUBLIC_ROUTES.includes(next)) {
        if (window.location.hash) {
          window.location.hash = '#/login';
        } else {
          window.history.replaceState({ route: 'login' }, '', '/login');
        }
        setRouteState('login');
        return;
      }
      setRouteState(next);
    };

    window.addEventListener('popstate', onLocationChange);
    window.addEventListener('hashchange', onLocationChange);
    return () => {
      window.removeEventListener('popstate', onLocationChange);
      window.removeEventListener('hashchange', onLocationChange);
    };
  }, []);

  // Initial load sanitization
  useEffect(() => {
    const isAuthed = !!getSessionAccount();
    if (window.location.hash) {
      const rawHash = window.location.hash.replace(/^#\/?/, '').split('?')[0].trim() as Route;
      const target = VALID_ROUTES.includes(rawHash) ? rawHash : (isAuthed ? homeForRole(getSessionAccount()!.role) : 'portal');
      const dest = !isAuthed && !PUBLIC_ROUTES.includes(target) ? 'login' : target;
      if (dest !== rawHash) {
        window.location.hash = `/${dest}`;
      }
      setRouteState(dest);
    } else {
      const current = getRouteFromUrl();
      if (!isAuthed && !PUBLIC_ROUTES.includes(current)) {
        window.history.replaceState({ route: 'login' }, '', '/login');
        setRouteState('login');
      } else if (isAuthed && window.location.pathname === '/') {
        const home = homeForRole(getSessionAccount()!.role);
        window.history.replaceState({ route: home }, '', getPathForRoute(home));
        setRouteState(home);
      }
    }
  }, []);

  useEffect(() => {
    if (isAuthenticated && !PUBLIC_ROUTES.includes(route)) {
      void saveScreenState('navigation', { last_route: route, visited_at: new Date().toISOString() });
    }
  }, [isAuthenticated, route]);

  const login = (_email: string, role?: UserRole) => {
    const account = getSessionAccount();
    if (!account) return;
    const nextRole = account.role;
    window.sessionStorage.setItem(AUTH_KEY, 'authenticated');
    window.sessionStorage.setItem(ROLE_KEY, nextRole);
    setUserRole(nextRole);
    setIsAuthenticated(true);
    const targetRoute: Route = nextRole === 'reviewer'
      ? 'queue'
      : (_email.includes('explorer') || _email.includes('explore') ? 'playground' : (nextRole === 'explorer' ? 'annotate' : 'dashboard'));
    if (window.location.hash) {
      window.location.hash = `/${targetRoute}`;
    } else {
      window.history.pushState({ route: targetRoute }, '', getPathForRoute(targetRoute));
    }
    setRouteState(targetRoute);
  };

  const logout = () => {
    logoutUser();
    window.sessionStorage.removeItem(AUTH_KEY);
    window.sessionStorage.removeItem(ROLE_KEY);
    setUserRole('admin');
    setIsAuthenticated(false);
    if (window.location.hash) {
      window.location.hash = '#/portal';
    } else {
      window.history.pushState({ route: 'portal' }, '', '/');
    }
    setRouteState('portal');
  };

  const renderActiveView = () => {
    // Enforce Zone & Role segregation across all private screens
    if (!PUBLIC_ROUTES.includes(route)) {
      const access = checkRouteAccess(route, userRole);
      if (!access.allowed) {
        return (
          <PermissionDenied
            attemptedRoute={route}
            requiredZone={access.requiredZone}
            zoneName={access.zoneName}
            minRole={access.minRole}
            currentRole={userRole}
            onNavigate={setRoute}
            onSwitchUser={() => logout()}
          />
        );
      }
    }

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
        return <BlindReview onNavigate={setRoute} />;
      case 'comparison':
        return <ComparisonDesk onOpenAdjudication={() => setRoute('adjudication')} />;
      case 'adjudication':
        return <AdjudicationDesk onNavigate={setRoute} />;
      case 'audit':
        return <AuditTrail />;
      case 'analytics':
        return <AnalyticsView />;
      case 'import':
        return <ImportWizard onNavigate={setRoute} />;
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
        return <SystemSettings defaultTab="profile" userRole={userRole} onNavigate={setRoute} />;
      case 'preferences':
        return <AnnotatorPreferences onNavigate={setRoute} />;
      case 'apikeys':
        return <ApiKeys onNavigate={setRoute} />;
      case 'access':
        return <AccessPermissions userRole={userRole} onNavigate={setRoute} />;
      case 'export':
        return <DatasetExport onNavigate={setRoute} />;
      case 'workflow':
        return <WorkflowMap onNavigate={setRoute} />;
      case 'workspaces':
        return <WorkspaceSelector onNavigate={setRoute} />;
      case 'matrix':
        return <InteractionMatrixView onNavigate={setRoute} />;
      case 'ux-review':
        return <UxReviewView onNavigate={setRoute} />;
      case 'states':
        return <UiStatesGallery onNavigate={setRoute} />;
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

  // Public and login routes render outside the Shell, so they get their own
  // floating toggle rather than the one in the Topbar.
  if (!isAuthenticated && !PUBLIC_ROUTES.includes(route)) {
    return (
      <>
        <Login onLogin={login} onNavigate={setRoute} />
        <ThemeToggle floating />
      </>
    );
  }

  if (PUBLIC_ROUTES.includes(route)) {
    return (
      <>
        {renderActiveView()}
        <ThemeToggle floating />
      </>
    );
  }

  return (
    <Shell
      route={route}
      setRoute={setRoute}
      onLogout={logout}
      userRole={userRole}
     
    >
      {renderActiveView()}
    </Shell>
  );
};
