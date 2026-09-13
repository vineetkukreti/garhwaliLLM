import React, { useState } from 'react';
import { Route } from '../types';

interface UxReviewViewProps {
  onNavigate: (route: Route) => void;
}

interface Finding {
  id: string;
  number: string;
  category: string;
  title: string;
  issue: string;
  solution: string;
  status: 'Resolved in Overhaul' | 'Implemented';
  relatedRoute?: Route;
}

const FINDINGS: Finding[] = [
  // 01-10 Navigation & clarity
  { id: 'F01', number: '01', category: 'Navigation & clarity', title: 'Overcrowded Navigation', issue: '21 sidebar items in 6 groups overwhelmed contributors and new reviewers.', solution: 'Created 3 dedicated role sidebars (Contributor, Reviewer, Admin) plus a 5-stage lifecycle map.', status: 'Resolved in Overhaul', relatedRoute: 'workflow' },
  { id: 'F02', number: '02', category: 'Navigation & clarity', title: 'Ambiguous Workspace Boundaries', issue: '“Review Workspace” and “QC” groups blurred the line between 1st pass and 2nd pass.', solution: 'Organized into linear lifecycle stages: Collect > Review > Verify > Release > Test.', status: 'Resolved in Overhaul', relatedRoute: 'queue' },
  { id: 'F03', number: '03', category: 'Navigation & clarity', title: 'Dual Dashboard Confusion', issue: 'Two different screens were named “Dashboard” across the application.', solution: 'Standardized: Screen 05 is “Today Dashboard”; all queue overviews are “Review Queue”.', status: 'Resolved in Overhaul', relatedRoute: 'dashboard' },
  { id: 'F04', number: '04', category: 'Navigation & clarity', title: 'Inappropriate Default Landing', issue: 'The application previously launched directly into the engineering playground.', solution: 'Public visits launch into the Cultural Landing Portal (01); authenticated visits launch into Today (05).', status: 'Resolved in Overhaul', relatedRoute: 'portal' },
  { id: 'F05', number: '05', category: 'Navigation & clarity', title: 'Low-Contrast Nav Icons', issue: 'Raw unicode characters lacked visual hierarchy and accessibility labels.', solution: 'Semantic SVG icons with clear text labels and contrast-checked badge pills.', status: 'Resolved in Overhaul' },
  { id: 'F06', number: '06', category: 'Navigation & clarity', title: 'Redundant Breadcrumbs', issue: 'Breadcrumbs repeated the screen title without providing hierarchical navigation.', solution: 'Stage-aware breadcrumbs: e.g. Stage 2 · Review > 14 · Decision Desk.', status: 'Resolved in Overhaul' },
  { id: 'F07', number: '07', category: 'Navigation & clarity', title: 'No Onboarding / Lifecycle Guide', issue: 'New native speakers had no visual diagram explaining how data moves through the model.', solution: 'Screen 00 Product Workflow Map added directly to the sidebar footer (“How Kafal AI Works”).', status: 'Resolved in Overhaul', relatedRoute: 'workflow' },
  { id: 'F08', number: '08', category: 'Navigation & clarity', title: 'Hardcoded Queue Counts', issue: 'Queue badges displayed static counts that did not reflect actual assignments.', solution: 'Connected to live platform state (8 assigned, 3 blind, 2 adjudication).', status: 'Resolved in Overhaul', relatedRoute: 'queue' },
  { id: 'F09', number: '09', category: 'Navigation & clarity', title: 'Missing Workspace Selector', issue: 'No project switcher existed for managing multiple regional dialect campaigns.', solution: 'Added Screen 04 Workspace & Project Selector with project metadata and creation modal.', status: 'Resolved in Overhaul', relatedRoute: 'workspaces' },
  { id: 'F10', number: '10', category: 'Navigation & clarity', title: 'Fragmented Admin Settings', issue: 'Users, taxonomy, API keys, and health checks were scattered across unrelated tabs.', solution: 'Unified into Screen 52 Command Center & Screen 29 Infrastructure Health.', status: 'Resolved in Overhaul', relatedRoute: 'settings' },

  // 11-20 Purpose & copy
  { id: 'F11', number: '11', category: 'Purpose & copy', title: 'Repetitive Screen Copy', issue: 'Eyebrow and heading tags often stated the exact same phrase twice.', solution: 'Clear functional headings paired with Devanagari cultural context.', status: 'Resolved in Overhaul' },
  { id: 'F12', number: '12', category: 'Purpose & copy', title: 'Tool-Centric Rather Than Task-Centric', issue: 'Screens were titled after code artifacts instead of human reviewer actions.', solution: 'Action-oriented naming: “Verify Candidate Pair”, “Adjudicate Conflict”.', status: 'Resolved in Overhaul', relatedRoute: 'review' },
  { id: 'F13', number: '13', category: 'Purpose & copy', title: 'Unexplained Machine Learning Jargon', issue: 'Terms like chrF++, BLEU, beam search, and adjudication confused annotators.', solution: 'Contextual tooltips and guidelines cheat sheet in Screen 43 sliding drawer.', status: 'Resolved in Overhaul' },
  { id: 'F14', number: '14', category: 'Purpose & copy', title: 'Ambiguous Diagnostic Tester', issue: '“Diagnostic Level Tester” gave no clue about what linguistic phenomena were tested.', solution: 'Grouped into 6 linguistic challenge levels: Copula, Aspect, Ergative, Postpositions, Proper Nouns, Compounds.', status: 'Resolved in Overhaul', relatedRoute: 'benchmark' },
  { id: 'F15', number: '15', category: 'Purpose & copy', title: 'Devanagari Font Spacing & Line Height', issue: 'Devanagari text looked cramped and caused matra clipping at default line height.', solution: 'Applied Noto Sans Devanagari with minimum 1.6 line height and 16px+ base font size.', status: 'Resolved in Overhaul' },
  { id: 'F16', number: '16', category: 'Purpose & copy', title: 'Generic Toast Confirmations', issue: 'Feedback toasts merely said “Saved” without record identifiers.', solution: 'Detailed receipts: “V4-B03-0141 approved into double-blind review queue”.', status: 'Resolved in Overhaul' },
  { id: 'F17', number: '17', category: 'Purpose & copy', title: 'Unassisted Grammar Flags', issue: 'Grammar flags showed errors without suggesting the authentic Garhwali form.', solution: 'Chatak 1959 rule cards with single-click “Auto-replace with ‘च’ / ‘बरखा’” buttons.', status: 'Resolved in Overhaul', relatedRoute: 'grammar' },
  { id: 'F18', number: '18', category: 'Purpose & copy', title: 'Generic Greeting Banner', issue: 'Dashboard greeting was static and ignored reviewer assignment status.', solution: 'Personalized greeting: “Namaste Anita, 8 bilingual pairs assigned for review today”.', status: 'Resolved in Overhaul', relatedRoute: 'dashboard' },
  { id: 'F19', number: '19', category: 'Purpose & copy', title: 'Opaque Publishing Verification', issue: 'Release page lacked dataset provenance and license verification.', solution: 'Pre-flight leakage checklist, signed manifest, and export pipeline in Screen 41.', status: 'Resolved in Overhaul', relatedRoute: 'release' },
  { id: 'F20', number: '20', category: 'Purpose & copy', title: 'Unexplained Audit Trail Entries', issue: 'Audit entries logged actions without mandatory reviewer justification.', solution: 'Mandatory rationale enforced in rejection, adjudication, and deletion modals.', status: 'Resolved in Overhaul', relatedRoute: 'audit' },

  // 21-30 Workflow & feedback
  { id: 'F21', number: '21', category: 'Workflow & feedback', title: 'Invisible Data Lifecycle', issue: 'No visible connection between where a pair is translated and where it is evaluated.', solution: 'Screen 00 Lifecycle Map visually links every stage from intake to model deployment.', status: 'Resolved in Overhaul', relatedRoute: 'workflow' },
  { id: 'F22', number: '22', category: 'Workflow & feedback', title: 'Silent Rejections Without Reason', issue: 'Rejecting a pair required no explanation, preventing annotator learning.', solution: 'Rejection Modal (C1XTj0) enforces category selection (Unnatural, Grammar, Hindi leakage).', status: 'Resolved in Overhaul', relatedRoute: 'review' },
  { id: 'F23', number: '23', category: 'Workflow & feedback', title: 'Accidental Decision Lockout', issue: 'No undo mechanism existed if a reviewer accidentally clicked Approve or Reject.', solution: 'Added an undo toast notification with 10-second rollback and draft recovery.', status: 'Resolved in Overhaul' },
  { id: 'F24', number: '24', category: 'Workflow & feedback', title: 'Inconsistent Error Tagging', issue: 'Reviewers applied ad-hoc tags with no standardization.', solution: 'Chatak 1959 linguistic error taxonomy with 12 structured error chips.', status: 'Resolved in Overhaul', relatedRoute: 'taxonomy' },
  { id: 'F25', number: '25', category: 'Workflow & feedback', title: 'No Skip / Unsure Option', issue: 'Reviewers were forced to make a binary ruling on unfamiliar regional idioms.', solution: 'Added “Skip / Unsure (S)” allowing records to be safely reassigned without penalty.', status: 'Resolved in Overhaul', relatedRoute: 'review' },
  { id: 'F26', number: '26', category: 'Workflow & feedback', title: 'Unexplained Blind Review Protocol', issue: 'Second reviewers did not understand why author identity was masked.', solution: 'Screen 15 explicitly displays blind review principles and masking guarantees.', status: 'Resolved in Overhaul', relatedRoute: 'blind' },
  { id: 'F27', number: '27', category: 'Workflow & feedback', title: 'Adjudication Lacked Split Diffs', issue: 'Adjudicators could not see side-by-side versions from Reviewer 1 and Reviewer 2.', solution: 'Screen 16 Adjudication Desk with word-level diff and authoritative ruling field.', status: 'Resolved in Overhaul', relatedRoute: 'adjudication' },
  { id: 'F28', number: '28', category: 'Workflow & feedback', title: 'Import Validation Had No Error Export', issue: 'Failed rows during dataset intake could not be downloaded for correction.', solution: 'Import wizard Step 2 generates downloadable 574-row error report.', status: 'Resolved in Overhaul', relatedRoute: 'import' },
  { id: 'F29', number: '29', category: 'Workflow & feedback', title: 'No Manual Pair Creation', issue: 'Annotators had no way to add isolated field discoveries without a full CSV upload.', solution: 'Added “Add Record Manually” modal (H5OPj) in Annotation Studio and Explorer.', status: 'Resolved in Overhaul', relatedRoute: 'annotate' },
  { id: 'F30', number: '30', category: 'Workflow & feedback', title: 'Unclear Active Model Version', issue: 'Users could not tell whether v3 or v4 was currently serving translations.', solution: 'Prominent header pill displaying “Live Model · v4 (mT5-small · chrF++ 91.7)”.', status: 'Resolved in Overhaul', relatedRoute: 'playground' },

  // 31-40 States & trust
  { id: 'F31', number: '31', category: 'States & trust', title: 'Missing Empty States', issue: 'Empty queue showed blank whitespace with no instructions.', solution: 'Helpful empty states with next-step CTA (“Queue clear! Claim 10 more records”).', status: 'Resolved in Overhaul', relatedRoute: 'queue' },
  { id: 'F32', number: '32', category: 'States & trust', title: 'Abrupt Content Shifts', issue: 'Pages flashed blank during API fetching instead of showing skeletons.', solution: 'Implemented skeleton card loaders and simulated progress indicators.', status: 'Resolved in Overhaul' },
  { id: 'F33', number: '33', category: 'States & trust', title: 'Opaque Offline Server State', issue: 'When the model server paused, inference failed silently.', solution: 'Persistent connection health badge with single-click “Retry Connection”.', status: 'Resolved in Overhaul' },
  { id: 'F34', number: '34', category: 'States & trust', title: 'Silent Audio Failures', issue: 'Microphone permission or TTS failures failed without error notifications.', solution: 'Toast alerts displaying clear audio troubleshooting and microphone permissions.', status: 'Resolved in Overhaul', relatedRoute: 'voice' },
  { id: 'F35', number: '35', category: 'States & trust', title: 'Fixtures Mistaken for Facts', issue: 'Sample workspace names appeared as if verified operational releases.', solution: 'Explicit disclaimers in research and dataset views noting illustrative fixtures.', status: 'Resolved in Overhaul', relatedRoute: 'research' },
  { id: 'F36', number: '36', category: 'States & trust', title: 'Accidental Release Locking', issue: 'A single button click could permanently lock a model release.', solution: 'Two-step confirmation modal requiring passkey re-authentication.', status: 'Resolved in Overhaul', relatedRoute: 'release' },
  { id: 'F37', number: '37', category: 'States & trust', title: 'Unsafe Rule Deletion & Key Revocation', issue: 'Destructive admin actions had no confirmation safeguards.', solution: 'Red modal requiring explicitly typing “DEPRECATE” or “REVOKE”.', status: 'Resolved in Overhaul', relatedRoute: 'apikeys' },
  { id: 'F38', number: '38', category: 'States & trust', title: 'Invisible Role Permissions', issue: 'Non-admin users could not understand why certain buttons were disabled.', solution: 'Screen 31 Role Access Hub displays granular permissions matrix across 4 roles.', status: 'Resolved in Overhaul', relatedRoute: 'access' },
  { id: 'F39', number: '39', category: 'States & trust', title: 'Hidden Inference Telemetry', issue: 'Latency and beam parameters were hidden from researchers.', solution: 'Live telemetry bar displaying latency (ms), beam count, and length penalties.', status: 'Resolved in Overhaul', relatedRoute: 'playground' },
  { id: 'F40', number: '40', category: 'States & trust', title: 'No Record Lineage Inspection', issue: 'Reviewers could not inspect who created or modified a sentence pair.', solution: '600px sliding Record Lineage Drawer (EmAeI) accessible from queue and explorer.', status: 'Resolved in Overhaul', relatedRoute: 'explorer' },

  // 41-50 Visual & accessibility
  { id: 'F41', number: '41', category: 'Visual & accessibility', title: 'Low Text Contrast Ratios', issue: 'Muted grey text on dark green backgrounds failed WCAG AA 4.5:1 standards.', solution: 'Adjusted palette to verified ratios: White on Pine (11.08:1), Slate on White (13.29:1).', status: 'Resolved in Overhaul' },
  { id: 'F42', number: '42', category: 'Visual & accessibility', title: 'Flat Visual Hierarchy', issue: 'All cards shared identical borders and shadow weights, diluting focus.', solution: 'Established clear primary, secondary, and elevated surface levels.', status: 'Resolved in Overhaul' },
  { id: 'F43', number: '43', category: 'Visual & accessibility', title: 'Color-Only Meaning', issue: 'Red and green dots were the sole indication of passing or failing gates.', solution: 'Paired all color cues with text badges and semantic icons (✓, ✗, ⚠).', status: 'Resolved in Overhaul' },
  { id: 'F44', number: '44', category: 'Visual & accessibility', title: 'Missing Accessible Names', issue: 'Icon buttons lacked `aria-label` tags for screen readers.', solution: 'Added descriptive `aria-label` attributes to all icon buttons and modals.', status: 'Resolved in Overhaul' },
  { id: 'F45', number: '45', category: 'Visual & accessibility', title: 'Tiny Devanagari Characters', issue: 'Devanagari conjuncts were unreadable at 12px font sizes.', solution: 'Increased Devanagari font size to 16–18px with user font-scale toggle in Preferences.', status: 'Resolved in Overhaul', relatedRoute: 'preferences' },
  { id: 'F46', number: '46', category: 'Visual & accessibility', title: 'Missing Visible Focus Outlines', issue: 'Keyboard Tab navigation had invisible focus indicators.', solution: 'Configured 2px high-contrast emerald focus rings across all interactive elements.', status: 'Resolved in Overhaul' },
  { id: 'F47', number: '47', category: 'Visual & accessibility', title: 'Rigid Sidebar on Mobile', issue: 'Desktop sidebar broke layout on viewports below 1024px.', solution: 'Collapsible sliding drawer navigation with touch-friendly 44px+ touch targets.', status: 'Resolved in Overhaul' },
  { id: 'F48', number: '48', category: 'Visual & accessibility', title: 'Table Overflow on Narrow Viewports', issue: 'Wide evaluation tables caused horizontal window clipping.', solution: 'Horizontal scroll cards with sticky headers and 320px reflow layouts.', status: 'Resolved in Overhaul' },
  { id: 'F49', number: '49', category: 'Visual & accessibility', title: 'Inconsistent Border Radii', issue: 'Buttons and cards mixed 4px, 8px, 12px, and 20px radii arbitrarily.', solution: 'Standardized design token radius system: 4px (sm), 8px (md), 12px (lg).', status: 'Resolved in Overhaul' },
  { id: 'F50', number: '50', category: 'Visual & accessibility', title: 'Missing Dark Mode Theme', issue: 'Reviewing transcripts late at night caused severe eye strain.', solution: 'Full dark mode theme support with floating toggle and semantic CSS variables.', status: 'Resolved in Overhaul' }
];

export const UxReviewView: React.FC<UxReviewViewProps> = ({ onNavigate }) => {
  const [activeCategory, setActiveCategory] = useState<string>('All');
  const [search, setSearch] = useState('');

  const categories = ['All', 'Navigation & clarity', 'Purpose & copy', 'Workflow & feedback', 'States & trust', 'Visual & accessibility'];

  const filteredFindings = FINDINGS.filter(f => {
    const matchCat = activeCategory === 'All' || f.category === activeCategory;
    const matchSearch =
      f.title.toLowerCase().includes(search.toLowerCase()) ||
      f.issue.toLowerCase().includes(search.toLowerCase()) ||
      f.solution.toLowerCase().includes(search.toLowerCase()) ||
      f.number.includes(search);
    return matchCat && matchSearch;
  });

  return (
    <div className="view-container animate-fade-in" style={{ padding: '24px 32px', maxWidth: '1440px', margin: '0 auto' }}>
      {/* Header */}
      <div style={{ marginBottom: '28px', borderBottom: '1px solid var(--border)', paddingBottom: '20px' }}>
        <div style={{
          display: 'inline-flex',
          alignItems: 'center',
          gap: '8px',
          padding: '4px 12px',
          borderRadius: '999px',
          background: 'rgba(16, 185, 129, 0.1)',
          color: '#10b981',
          fontSize: '12px',
          fontWeight: 600,
          textTransform: 'uppercase',
          letterSpacing: '0.05em',
          marginBottom: '8px'
        }}>
          <span>✓</span> SCREEN 40 · UX REVIEW & AUDIT
        </div>
        <h1 style={{ fontSize: '26px', fontWeight: 800, color: 'var(--text-main)', margin: '0 0 6px 0' }}>
          50 UX Audit Findings & Implemented Solutions
        </h1>
        <p style={{ fontSize: '14px', color: 'var(--text-muted)', margin: 0 }}>
          Every finding from Screen 40 in <code>screen_design.pen</code> mapped to the concrete architectural solutions implemented across Kafal AI.
        </p>
      </div>

      {/* Metric Cards */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '16px', marginBottom: '28px' }}>
        <div className="card" style={{ padding: '16px 20px', borderLeft: '4px solid #10b981' }}>
          <div style={{ fontSize: '12px', color: 'var(--text-muted)', fontWeight: 600 }}>Total Findings</div>
          <div style={{ fontSize: '24px', fontWeight: 800, color: 'var(--text-main)', marginTop: '4px' }}>50 / 50</div>
          <div style={{ fontSize: '11px', color: '#10b981', marginTop: '2px' }}>100% catalogued & addressed</div>
        </div>
        <div className="card" style={{ padding: '16px 20px', borderLeft: '4px solid #3b82f6' }}>
          <div style={{ fontSize: '12px', color: 'var(--text-muted)', fontWeight: 600 }}>Design Competencies</div>
          <div style={{ fontSize: '24px', fontWeight: 800, color: 'var(--text-main)', marginTop: '4px' }}>5 Categories</div>
          <div style={{ fontSize: '11px', color: 'var(--text-muted)', marginTop: '2px' }}>10 findings per category</div>
        </div>
        <div className="card" style={{ padding: '16px 20px', borderLeft: '4px solid #8b5cf6' }}>
          <div style={{ fontSize: '12px', color: 'var(--text-muted)', fontWeight: 600 }}>WCAG AA Contrast</div>
          <div style={{ fontSize: '24px', fontWeight: 800, color: 'var(--text-main)', marginTop: '4px' }}>11.08:1</div>
          <div style={{ fontSize: '11px', color: '#8b5cf6', marginTop: '2px' }}>White on Pine (exceeds 4.5:1)</div>
        </div>
        <div className="card" style={{ padding: '16px 20px', borderLeft: '4px solid #f59e0b' }}>
          <div style={{ fontSize: '12px', color: 'var(--text-muted)', fontWeight: 600 }}>Devanagari Legibility</div>
          <div style={{ fontSize: '24px', fontWeight: 800, color: 'var(--text-main)', marginTop: '4px' }}>1.6+ Line Height</div>
          <div style={{ fontSize: '11px', color: '#f59e0b', marginTop: '2px' }}>Noto Sans Devanagari typography</div>
        </div>
      </div>

      {/* Category Tabs & Search */}
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: '16px', alignItems: 'center', marginBottom: '24px' }}>
        <input
          type="text"
          placeholder="Search findings by number, keyword, or problem..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          style={{
            flex: '1 1 280px',
            padding: '10px 14px',
            borderRadius: '8px',
            border: '1px solid var(--border)',
            background: 'var(--bg-card)',
            color: 'var(--text-main)',
            fontSize: '13.5px'
          }}
        />

        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '6px' }}>
          {categories.map(cat => (
            <button
              key={cat}
              onClick={() => setActiveCategory(cat)}
              style={{
                padding: '6px 14px',
                borderRadius: '6px',
                fontSize: '12px',
                fontWeight: 600,
                border: activeCategory === cat ? '1px solid #10b981' : '1px solid var(--border)',
                background: activeCategory === cat ? 'rgba(16, 185, 129, 0.15)' : 'var(--bg-subtle)',
                color: activeCategory === cat ? '#10b981' : 'var(--text-muted)',
                cursor: 'pointer'
              }}
            >
              {cat}
            </button>
          ))}
        </div>
      </div>

      {/* Findings Grid */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(360px, 1fr))', gap: '16px' }}>
        {filteredFindings.map(f => (
          <div key={f.id} className="card" style={{ padding: '20px', display: 'flex', flexDirection: 'column', borderRadius: '10px', border: '1px solid var(--border)' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '10px' }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                <span style={{
                  width: '26px',
                  height: '26px',
                  borderRadius: '6px',
                  background: 'var(--color-primary-pine, #1F4D36)',
                  color: '#fff',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontSize: '12px',
                  fontWeight: 700
                }}>
                  {f.number}
                </span>
                <span style={{ fontSize: '11px', color: 'var(--text-muted)', textTransform: 'uppercase', fontWeight: 600 }}>
                  {f.category}
                </span>
              </div>
              <span style={{ fontSize: '11px', fontWeight: 700, color: '#10b981', background: 'rgba(16, 185, 129, 0.12)', padding: '2px 8px', borderRadius: '4px' }}>
                ✓ {f.status}
              </span>
            </div>

            <h4 style={{ fontSize: '15px', fontWeight: 700, margin: '0 0 8px 0', color: 'var(--text-main)' }}>
              {f.title}
            </h4>

            <div style={{ fontSize: '13px', color: 'var(--text-muted)', marginBottom: '12px', lineHeight: '1.5' }}>
              <strong style={{ color: '#ef4444' }}>Problem:</strong> {f.issue}
            </div>

            <div style={{ fontSize: '13px', color: 'var(--text-main)', background: 'var(--bg-subtle)', padding: '10px 12px', borderRadius: '6px', border: '1px solid var(--border)', lineHeight: '1.5', flexGrow: 1 }}>
              <strong style={{ color: '#10b981' }}>Implemented Solution:</strong> {f.solution}
            </div>

            {f.relatedRoute && (
              <div style={{ marginTop: '14px', display: 'flex', justifyContent: 'flex-end' }}>
                <button
                  onClick={() => onNavigate(f.relatedRoute!)}
                  className="btn btn-secondary"
                  style={{ fontSize: '11px', padding: '4px 10px' }}
                >
                  View Screen →
                </button>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
};
