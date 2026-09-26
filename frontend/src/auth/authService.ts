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

export const ROLE_ROUTES: Record<UserRole, Route[]> = {
  admin: Object.keys(ROUTE_ZONES) as Route[],
  reviewer: [
    'portal', 'about', 'contact', 'manifesto', 'research', 'login',
    'queue', 'annotate', 'review', 'blind', 'adjudication', 'explorer', 'lexicon',
    'morphology', 'grammar', 'copilot', 'preferences', 'workflow', 'workspaces'
  ],
  explorer: [
    'portal', 'about', 'contact', 'manifesto', 'research', 'login',
    'playground', 'voice', 'vision', 'preferences', 'workflow', 'workspaces'
  ]
};

// Registered default profiles (metadata only — NO PASSWORDS stored in frontend code)
export const REGISTERED_USERS: Record<string, { account: UserAccount }> = {
  vineet: {
    account: {
      id: 'usr-admin-vineet',
      username: 'vineet',
      name: 'Vineet Kukreti',
      email: 'vineet@kafal.org',
      role: 'admin',
      roleTitle: 'Research Engineer & Lead Researcher',
      department: 'Garhwali Neural MT Core & Infrastructure',
      avatar: 'VK',
      color: 'coral',
      zoneAccess: ['Zone A', 'Zone B', 'Zone C', 'Zone D'],
      allowedRoutes: ROLE_ROUTES.admin,
      homeRoute: 'dashboard',
      bio: 'Research Engineer & Lead Researcher building open-source Himalayan language AI models for Devbhoomi Uttarakhand.'
    }
  },
  explorer: {
    account: {
      id: 'usr-explorer',
      username: 'explorer',
      name: 'Community Explorer',
      email: 'explorer@kafal.org',
      role: 'explorer',
      roleTitle: 'Community Explorer & Guest',
      department: 'Community Exploration & Evaluation Desk',
      avatar: 'E',
      color: 'blue',
      zoneAccess: ['Zone A', 'Zone B'],
      allowedRoutes: ROLE_ROUTES.explorer,
      homeRoute: 'playground',
      bio: 'Community explorer & guest evaluator testing Garhwali neural machine translation and interactive playground.'
    }
  },
  anita: {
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
      allowedRoutes: ROLE_ROUTES.reviewer,
      homeRoute: 'queue',
      bio: 'Native Srinagariya and Pauri Garhwali speaker. Accredited bilingual reviewer and adjudication desk senior editor.'
    }
  },
  priya: {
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
      allowedRoutes: ROLE_ROUTES.explorer,
      homeRoute: 'annotate',
      bio: 'Native Tehri Garhwali contributor. Transcribes folk narratives, village audio, and dialect speech samples.'
    }
  },
  amit: {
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
      allowedRoutes: ROLE_ROUTES.reviewer,
      homeRoute: 'lexicon',
      bio: 'Ph.D. in Central Pahari Phonetics. Leads morphology rule verification and lexeme etymology verification.'
    }
  }
};

const STORAGE_KEY_AUTH = 'kafal-workspace-session';
const STORAGE_KEY_USER = 'kafal-current-user-account';
const STORAGE_KEY_ROLE = 'kafal-user-role';
export const STORAGE_KEY_TOKEN = 'kafal-auth-token';

function persistAccount(account: UserAccount, token?: string): UserAccount {
  window.sessionStorage.setItem(STORAGE_KEY_AUTH, 'authenticated');
  window.sessionStorage.setItem(STORAGE_KEY_USER, JSON.stringify(account));
  window.sessionStorage.setItem(STORAGE_KEY_ROLE, account.role);
  if (token) {
    window.sessionStorage.setItem(STORAGE_KEY_TOKEN, token);
  }

  // Sync session event to server with auth header if token exists
  const headers: Record<string, string> = { 'Content-Type': 'application/json' };
  const currentToken = token || window.sessionStorage.getItem(STORAGE_KEY_TOKEN);
  if (currentToken) {
    headers['Authorization'] = `Bearer ${currentToken}`;
  }

  void fetch('/v1/platform/users/session', {
    method: 'POST',
    headers,
    body: JSON.stringify({
      user_id: account.id,
      username: account.username,
      name: account.name,
      email: account.email,
      role: account.role,
      role_title: account.roleTitle,
      department: account.department,
    }),
  }).catch(() => {
    // Offline resilience
  });

  return account;
}

/**
 * Authenticates user credentials securely via backend REST endpoint.
 * Zero plaintext passwords or hashes exist in client bundle.
 */
export async function authenticateUser(identifier: string, pass: string): Promise<UserAccount | null> {
  const cleanId = identifier.trim().toLowerCase();
  const cleanPass = pass.trim();

  try {
    const res = await fetch('/v1/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        identifier: cleanId,
        password: cleanPass
      })
    });

    if (res.ok) {
      const data = await res.json();
      const u = data.user;
      const account: UserAccount = {
        id: u._id || u.user_id || u.id || `usr-${u.role || 'user'}-${u.username}`,
        username: u.username,
        name: u.name,
        email: u.email,
        role: (u.role as UserRole) || 'explorer',
        roleTitle: u.role_title || u.roleTitle || u.role,
        department: u.department || '',
        avatar: u.avatar_initials || u.avatar || u.username.slice(0, 2).toUpperCase(),
        color: u.avatar_color || u.color || 'blue',
        avatarColor: u.avatar_color || u.color || 'blue',
        zoneAccess: u.zone_access || (u.role === 'admin' ? ['Zone A', 'Zone B', 'Zone C', 'Zone D'] : ['Zone A', 'Zone B']),
        allowedRoutes: u.allowed_routes || ROLE_ROUTES[(u.role as UserRole) || 'explorer'] || [],
        homeRoute: u.home_route || (u.role === 'admin' ? 'dashboard' : 'playground'),
        bio: u.bio || '',
      };
      return persistAccount(account, data.access_token);
    }
  } catch (err) {
    console.error('Remote authentication error:', err);
  }

  return null;
}

/**
 * Retrieves the currently active user account, or defaults to Explorer.
 */
export function getCurrentUser(): UserAccount {
  return getSessionAccount() || REGISTERED_USERS.explorer.account;
}

export function getSessionAccount(): UserAccount | null {
  try {
    if (sessionStorage.getItem(STORAGE_KEY_AUTH) !== 'authenticated') return null;
    const saved = JSON.parse(sessionStorage.getItem(STORAGE_KEY_USER) || 'null');
    return saved as UserAccount;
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
 * Clears authentication session and bearer token.
 */
export function logoutUser(): void {
  void fetch('/v1/auth/logout', { method: 'POST' }).catch(() => {});
  window.sessionStorage.removeItem(STORAGE_KEY_TOKEN);
  window.sessionStorage.removeItem('kafal-active-reviewer');
  window.sessionStorage.removeItem(STORAGE_KEY_AUTH);
  window.sessionStorage.removeItem(STORAGE_KEY_USER);
  window.sessionStorage.removeItem(STORAGE_KEY_ROLE);
}
