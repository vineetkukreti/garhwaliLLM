# Kafal AI production UI quality gates

Apply the gates relevant to the surface. Record `pass`, `fail`, or `not tested`; do not convert an untested gate into an assumption of compliance.

## Provenance and review authority

Corpus and review surfaces must expose, where relevant:

- provenance class and source identifier;
- review authority (unreviewed, machine-reviewed, human-reviewed, native-language-reviewed) without conflating them;
- rights/licensing or commercial-use status when known;
- audit history for status-changing actions;
- model/confidence information as model output, never as linguistic quality certification.

Gold, production, or commercially clear status requires the project's actual release rules and evidence. Visual labels, agent review, or model agreement cannot grant it.

## Garhwali and Hindi language behavior

- Test Unicode normalization, conjuncts, matras, font fallback, mixed scripts, numerals, punctuation, wrapping, selection, copy/paste, and search.
- Test input-method composition without premature validation or lost characters.
- Mark content language in implementation so assistive technology can pronounce it appropriately.
- Use native Garhwali/Hindi reviewers for linguistic validation. AI agents may find presentation risks but cannot certify language quality.

## Accessibility baseline

Target WCAG 2.2 AA unless a documented project requirement is stricter. Check the applicable criteria using:

- keyboard-only navigation and logical visible focus;
- automated testing plus manual inspection;
- a representative screen-reader/browser combination;
- accessible names, descriptions, error association, headings, landmarks, and status/live-region announcements;
- contrast, forced-colors/high-contrast behavior, non-color cues, text spacing, 200% zoom and 400% reflow;
- pointer alternatives and at least 24 by 24 CSS-pixel targets, with larger targets for primary touch actions when feasible;
- reduced-motion behavior.

Passing a visual or automated check alone is not an accessibility conformance claim.

## Workflow states

In addition to ordinary loading/empty/error/success states, cover where applicable: authentication, authorization or permission denial; offline, timeout and retry; stale model/data; queued or partial processing; concurrent-edit conflict; unsaved changes; destructive confirmation, undo and audit; and the distinction between truly empty data and filtered no-results.

## Responsive and input conditions

Test content-driven breakpoints including 320 CSS-pixel width, portrait/landscape orientation, zoom/reflow, on-screen keyboard, safe areas, touch and pointer input, long Devanagari content, and data-table transformation. Record the exact viewports used rather than assuming device labels prove coverage.

## Evidence ledger

For each readiness review, record:

- artifact path/version and requirement/design reference;
- check or command, browser, viewport, and assistive technology where applicable;
- pass/fail/not-tested result and screenshot or issue reference;
- unresolved blocker and decision owner.

Keep these evidence types separate: design inspection, implementation/runtime smoke, usability research, native-language validation, accessibility conformance assessment, and stakeholder approval.
