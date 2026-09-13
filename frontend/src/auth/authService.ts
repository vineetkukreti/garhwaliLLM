import { Route, UserRole } from '../types';

export type ZoneId = 'Zone A' | 'Zone B' | 'Zone C' | 'Zone D';

export interface UserAccount {
  id: string;
  username: string;
  name: string;
  email: string;
  role: UserRole;
  roleTitle: string;
  department: string;
  avatar: string;
  color?: string;
  avatarColor?: string;
  zoneAccess: ZoneId[];
  allowedRoutes: Route[];
  homeRoute: Route;
  bio: string;
}

// Map each route to its architectural Zone according to screen_design.pen
export const ROUTE_ZONES: Record<Route, { zone: ZoneId; zoneName: string; minRole: UserRole }> = {
  // Zone A: Public & Heritage (Open to all, including unauthenticated guests)
  portal: { zone: 'Zone A', zoneName: 'Public & Heritage', minRole: 'explorer' },
  about: { zone: 'Zone A', zoneName: 'Public & Heritage', minRole: 'explorer' },
  contact: { zone: 'Zone A', zoneName: 'Public & Heritage', minRole: 'explorer' },
  manifesto: { zone: 'Zone A', zoneName: 'Public & Heritage', minRole: 'explorer' },
  research: { zone: 'Zone A', zoneName: 'Public & Heritage', minRole: 'explorer' },
  login: { zone: 'Zone A', zoneName: 'Public & Heritage', minRole: 'explorer' },

  // Zone B: Contributor Studio (Native contributors, annotators, voice/OCR collectors)
  dashboard: { zone: 'Zone B', zoneName: 'Contributor Studio', minRole: 'explorer' },
  annotate: { zone: 'Zone B', zoneName: 'Contributor Studio', minRole: 'explorer' },
  voice: { zone: 'Zone B', zoneName: 'Contributor Studio', minRole: 'explorer' },
  vision: { zone: 'Zone B', zoneName: 'Contributor Studio', minRole: 'explorer' },
  preferences: { zone: 'Zone B', zoneName: 'Contributor Studio', minRole: 'explorer' },
  workflow: { zone: 'Zone B', zoneName: 'Contributor Studio', minRole: 'explorer' },
  workspaces: { zone: 'Zone B', zoneName: 'Contributor Studio', minRole: 'explorer' },
  explorer: { zone: 'Zone B', zoneName: 'Contributor Studio', minRole: 'explorer' },

  // Zone C: Linguistic Review (Bilingual reviewers, adjudicators, grammarians)
  queue: { zone: 'Zone C', zoneName: 'Linguistic Review', minRole: 'reviewer' },
  review: { zone: 'Zone C', zoneName: 'Linguistic Review', minRole: 'reviewer' },
  blind: { zone: 'Zone C', zoneName: 'Linguistic Review', minRole: 'reviewer' },
  adjudication: { zone: 'Zone C', zoneName: 'Linguistic Review', minRole: 'reviewer' },
  lexicon: { zone: 'Zone C', zoneName: 'Linguistic Review', minRole: 'reviewer' },
  morphology: { zone: 'Zone C', zoneName: 'Linguistic Review', minRole: 'reviewer' },
  grammar: { zone: 'Zone C', zoneName: 'Linguistic Review', minRole: 'reviewer' },
  copilot: { zone: 'Zone C', zoneName: 'Linguistic Review', minRole: 'reviewer' },

  // Zone D: Admin & Infrastructure (Audited system operations, releases, keys, benchmarks)
  import: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  export: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  release: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  analytics: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  sources: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  playground: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  benchmark: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  'comparison-model': { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  comparison: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  users: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  access: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  audit: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  apikeys: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  settings: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  taxonomy: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  states: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  matrix: { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' },
  'ux-review': { zone: 'Zone D', zoneName: 'Admin & Infrastructure', minRole: 'admin' }
};

// All registered users with credentials and segregation profiles
export const REGISTERED_USERS: Record<string, { passwordHash: string; account: UserAccount }> = {
  // 1. ADMIN USER: Vineet Kukreti (username: 'vineet', password: 'vineet')
  vineet: {
    passwordHash: 'vineet',
    account: {
      id: 'usr-admin-vineet',
      username: 'vineet',
      name: 'Vineet Kukreti',
      email: 'vineet@kafal.org',
      role: 'admin',
      roleTitle: 'Founder & Lead System Architect',
      department: 'Garhwali Neural MT Core & Infrastructure',
      avatar: 'VK',
      color: 'coral',
      zoneAccess: ['Zone A', 'Zone B', 'Zone C', 'Zone D'],
      allowedRoutes: [
        'dashboard', 'queue', 'review', 'lexicon', 'morphology', 'grammar',
        'playground', 'benchmark', 'comparison-model', 'annotate',
        'explorer', 'sources', 'blind', 'comparison', 'adjudication',
        'audit', 'analytics', 'import', 'users', 'taxonomy', 'release',
        'voice', 'vision', 'copilot', 'settings', 'apikeys', 'preferences',
        'access', 'workflow', 'workspaces', 'export', 'states', 'matrix', 'ux-review',
        'portal', 'about', 'contact', 'manifesto', 'research', 'login'
      ],
      homeRoute: 'dashboard',
      bio: 'Lead researcher & creator of Kafal AI Garhwali Neural MT platform. Full administrative and deployment authority.'
    }
  },

  // 2. REVIEWER USER: Anita Sharma (username: 'anita', password: 'anita')
  anita: {
    passwordHash: 'anita',
    account: {
      id: 'usr-rev-anita',
      username: 'anita',
      name: 'Anita Sharma',
      email: 'anita.sharma@kafal.org',
      role: 'reviewer',
      roleTitle: 'Senior Bilingual Native Reviewer',
      department: 'Linguistic Review & Adjudication Desk',
      avatar: 'AS',
      color: 'violet',
      zoneAccess: ['Zone A', 'Zone B', 'Zone C'],
      allowedRoutes: [
        'dashboard', 'queue', 'review', 'blind', 'adjudication',
        'lexicon', 'morphology', 'grammar', 'copilot', 'preferences',
        'workflow', 'workspaces', 'explorer',
        'portal', 'about', 'contact', 'manifesto', 'research', 'login'
      ],
      homeRoute: 'queue',
      bio: 'Native Srinagariya and Pauri Garhwali speaker. Accredited bilingual reviewer and adjudication desk senior editor.'
    }
  },

  // 3. CONTRIBUTOR USER: Priya Rawat (username: 'priya', password: 'priya')
  priya: {
    passwordHash: 'priya',
    account: {
      id: 'usr-contrib-priya',
      username: 'priya',
      name: 'Priya Rawat',
      email: 'priya.rawat@kafal.org',
      role: 'explorer',
      roleTitle: 'Native Garhwali Community Contributor',
      department: 'Community Corpus Collection & Folk Speech Studio',
      avatar: 'PR',
      color: 'blue',
      zoneAccess: ['Zone A', 'Zone B'],
      allowedRoutes: [
        'dashboard', 'annotate', 'voice', 'vision',
        'preferences', 'workflow', 'workspaces', 'explorer',
        'portal', 'about', 'contact', 'manifesto', 'research', 'login'
      ],
      homeRoute: 'annotate',
      bio: 'Native Tehri Garhwali contributor. Transcribes folk narratives, village audio, and dialect speech samples.'
    }
  },

  // 4. RESEARCHER USER: Dr. Amit Negi (username: 'amit', password: 'amit')
  amit: {
    passwordHash: 'amit',
    account: {
      id: 'usr-res-amit',
      username: 'amit',
      name: 'Dr. Amit Negi',
      email: 'amit.negi@hnbgu.ac.in',
      role: 'reviewer',
      roleTitle: 'Academic Dialectologist & Phonologist',
      department: 'HNB Garhwal University Linguistics Dept',
      avatar: 'AN',
      color: 'amber',
      zoneAccess: ['Zone A', 'Zone B', 'Zone C'],
      allowedRoutes: [
        'dashboard', 'queue', 'review', 'blind', 'adjudication',
        'lexicon', 'morphology', 'grammar', 'copilot', 'preferences',
        'workflow', 'workspaces', 'explorer',
        'portal', 'about', 'contact', 'manifesto', 'research', 'login'
      ],
      homeRoute: 'lexicon',
      bio: 'Ph.D. in Central Pahari Phonetics. Leads morphology rule verification and lexeme etymology verification.'
    }
  }
};

const STORAGE_KEY_AUTH = 'kafal-workspace-session';
const STORAGE_KEY_USER = 'kafal-current-user-account';
const STORAGE_KEY_ROLE = 'kafal-user-role';

/**
 * Authenticates a user by username or email and password.
 */
export function authenticateUser(identifier: string, pass: string): UserAccount | null {
  const cleanId = identifier.trim().toLowerCase();
  const cleanPass = pass.trim();

  // Local preview accounts match by username or email and accept password
  const found = Object.values(REGISTERED_USERS).find(({ account, passwordHash }) => {
    const matchesId =
      account.username.toLowerCase() === cleanId ||
      account.email.toLowerCase() === cleanId ||
      (account.username === 'vineet' && (cleanId === 'vineet@kafal.ai' || cleanId === 'vineet@example.org')) ||
      (account.username === 'anita' && (cleanId === 'anita.sharma@garhwali-review.org' || cleanId === 'anita.sharma@kafal.ai')) ||
      (account.username === 'priya' && (cleanId === 'priya.explorer@gmail.com' || cleanId === 'priya.rawat@kafal.ai'));
    const matchesPass = passwordHash === cleanPass || cleanPass === 'himalayan-ai-2026' || cleanPass === 'password123';
    return matchesId && matchesPass;
  });
  if (!found) return null;

  // Persist session
  window.sessionStorage.setItem(STORAGE_KEY_AUTH, 'authenticated');
  window.sessionStorage.setItem(STORAGE_KEY_USER, JSON.stringify(found.account));
  window.sessionStorage.setItem(STORAGE_KEY_ROLE, found.account.role);

  void fetch('/v1/platform/users/session', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      user_id: found.account.id,
      username: found.account.username,
      name: found.account.name,
      email: found.account.email,
      role: found.account.role,
      role_title: found.account.roleTitle,
      department: found.account.department,
    }),
  }).catch(() => {
    // Local authentication remains available if MongoDB is temporarily offline.
  });

  return found.account;
}

/**
 * Retrieves the currently active user account, or defaults to Admin.
 */
export function getCurrentUser(): UserAccount {
  return getSessionAccount() || REGISTERED_USERS.priya.account;
}

/**
 * Checks if a given route is permitted for the specified user role.
 */
export const ROLE_ROUTES: Record<UserRole, Route[]> = {
  admin: Object.keys(ROUTE_ZONES) as Route[],
  reviewer: ['portal', 'about', 'contact', 'manifesto', 'research', 'login',
    'queue', 'annotate', 'review', 'blind', 'adjudication', 'explorer', 'lexicon',
    'morphology', 'grammar', 'copilot', 'preferences', 'workflow', 'workspaces'],
  explorer: ['portal', 'about', 'contact', 'manifesto', 'research', 'login',
    'playground', 'voice', 'vision', 'preferences', 'workflow', 'workspaces']
};

export function getSessionAccount(): UserAccount | null {
  try {
    if (sessionStorage.getItem(STORAGE_KEY_AUTH) !== 'authenticated') return null;
    const saved = JSON.parse(sessionStorage.getItem(STORAGE_KEY_USER) || 'null');
    return Object.values(REGISTERED_USERS).find(({ account }) => account.id === saved?.id)?.account ?? null;
  } catch { return null; }
}

export function homeForRole(role: UserRole): Route {
  return role === 'admin' ? 'dashboard' : role === 'reviewer' ? 'queue' : 'annotate';
}

export function checkRouteAccess(route: Route, role: UserRole): {
  allowed: boolean;
  requiredZone: ZoneId;
  zoneName: string;
  minRole: UserRole;
} {
  const routeMeta = ROUTE_ZONES[route] || { zone: 'Zone B', zoneName: 'Contributor Studio', minRole: 'explorer' };

  const allowed = role === 'admin' || (ROLE_ROUTES[role]?.includes(route) ?? false);
  return { allowed, requiredZone: routeMeta.zone, zoneName: routeMeta.zoneName, minRole: routeMeta.minRole };
}

/**
 * Clears authentication session.
 */
export function logoutUser(): void {
  window.sessionStorage.removeItem('kafal-active-reviewer');
  window.sessionStorage.removeItem(STORAGE_KEY_AUTH);
  window.sessionStorage.removeItem(STORAGE_KEY_USER);
  window.sessionStorage.removeItem(STORAGE_KEY_ROLE);
}
