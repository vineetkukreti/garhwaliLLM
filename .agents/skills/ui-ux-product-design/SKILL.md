---
name: ui-ux-product-design
description: Plan, design, implement, or review Kafal AI product interfaces using user-centered UI/UX practice. Use for screen design, workflows, prototypes, design systems, responsive behavior, accessibility, usability evaluation, or design critique. Pair with pencil-design when editing a .pen file.
metadata:
  source: "Supercharge Design, 29 UI/UX Design Skills You Need to Have"
  version: "1.0"
---

# UI/UX Product Design

Create interfaces that are understandable, accessible, consistent, and useful for Kafal AI's real users. Treat visual polish as one part of product quality; task completion, error prevention, language clarity, responsive behavior, and implementation feasibility matter equally.

## Start with evidence

Before changing a design, inspect the relevant product specification, current screen or implementation, existing tokens/components, and any available user feedback. State assumptions when user evidence is missing. Do not invent research findings, usability results, analytics, stakeholder approval, or accessibility compliance.

For `.pen` work, also load `pencil-design` and follow its component reuse, token, overflow, and screenshot verification rules.

## Working method

1. Define the primary user, task, success outcome, constraints, and most important action.
2. Map the content and interaction flow before applying detailed visual styling.
3. Reuse the established design system. Introduce a new pattern only when existing patterns cannot express the need.
4. Design states, not just a static happy path: loading, empty, error, disabled, success, validation, long content, and unavailable services.
5. Check desktop and mobile behavior, keyboard access, focus visibility, contrast, readable type, target size, and non-color cues.
6. Verify the result against the source design or requirement and record unresolved tradeoffs.

For production-facing work, also read and apply [references/kafal-ai-quality-gates.md](references/kafal-ai-quality-gates.md). These gates define Kafal AI's provenance, language, accessibility, workflow-state, responsive, and evidence requirements.

## Kafal AI-specific constraints

- Support Hindi and Garhwali content without assuming equal string length. Test long Devanagari labels and translations.
- Keep translation direction, source language, model/version status, confidence or limitations, and destructive review actions unambiguous.
- Use plain, respectful language for annotators, researchers, administrators, and community reviewers.
- Never use visual styling to imply that candidate or machine-reviewed corpus data is native-reviewed Gold.
- Preserve existing application behavior and component contracts during design-to-code work unless the task explicitly changes them.

## Design decision rules

- Establish hierarchy with structure, spacing, type, and position before relying on color.
- Keep choices focused; group related controls and make frequent targets easy to reach.
- Prefer familiar interaction patterns unless a novel pattern provides a clear user benefit.
- Use motion to explain state change or provide feedback. Respect reduced-motion preferences and avoid decorative delay.
- Base trend adoption on product fit, accessibility, performance, and maintainability—not novelty.
- Connect design decisions to a user or business outcome that can be evaluated.

## Required handoff

Report in proportion to the task (a compact note is enough for a narrow review):

- user/task and evidence used;
- key decisions and rationale;
- components/tokens reused or introduced;
- interaction and responsive states covered;
- accessibility and usability checks performed;
- implementation notes, open questions, and verification evidence.

## Detailed reference and specialist routing

Read [references/29-skill-playbook.md](references/29-skill-playbook.md) when planning a full screen, conducting a design review, or assigning specialist work. It maps all 29 source competencies to concrete actions and project agent owners.

The project agent roster lives in [../../agents/README.md](../../agents/README.md). Use the smallest set of specialists needed for the task; the design lead integrates their findings.
