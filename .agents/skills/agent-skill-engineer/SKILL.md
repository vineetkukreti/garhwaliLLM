---
name: agent-skill-engineer
description: Create, audit, or improve project skills and reusable agent profiles so LLMs receive focused instructions, correct tools, clear routing, and verifiable output contracts. Use when adding agent capabilities, converting knowledge into a skill, fixing skill discovery or agent overlap, or evaluating whether an existing skill or profile should be revised. Do not use merely to complete the domain task itself.
metadata:
  version: "1.0"
---

# Agent and Skill Engineer

Build the smallest reusable capability that materially improves future LLM work. A skill supplies task knowledge and workflow; an agent profile supplies a bounded role, responsibilities, and output contract. Prefer improving an existing artifact over creating a duplicate.

## First classify the request

Choose one or more only when justified:

- **Skill:** reusable domain knowledge, decision rules, workflow, scripts, or references should load for relevant requests.
- **Agent profile:** a specialist role needs bounded ownership, inputs, constraints, and a predictable handoff.
- **Skill plus profile:** the knowledge should be shared while a specialist owns applying it.
- **Improve existing:** an applicable artifact already exists but is unclear, incomplete, stale, overlapping, or failing realistic use.
- **No new artifact:** the request is one-off, generic model knowledge is sufficient, or another skill/profile already covers it.

Read [references/architecture-and-quality.md](references/architecture-and-quality.md) before creating a new capability or substantially restructuring an existing one.

## Discovery before editing

1. Read the repository's `AGENTS.md` and applicable nested instructions.
2. Inventory `.agents/skills`, `.agents/agents`, their callers, and similarly named capabilities.
3. Read every selected `SKILL.md` completely and only the supporting references relevant to the change.
4. Inspect current behavior, prior failures, user examples, and tool availability. Distinguish verified needs from assumptions.
5. Preserve unrelated work in a dirty worktree and maintain compatibility paths unless removal is explicitly requested.

## Design rules

### Skills

- Use a concise lowercase hyphenated name and a discriminating description that says when it applies and, when useful, when it does not.
- Put common purpose, critical decisions, constraints, and routing in `SKILL.md`; move conditional detail into focused references.
- Include only non-obvious information that changes decisions or improves results. Do not teach generic LLM competence.
- Add scripts only for repeatable deterministic operations; test every new or changed script.
- Keep implicit discovery enabled unless the user explicitly requests explicit-only invocation.
- If UI metadata is useful, make `agents/openai.yaml` consistent with the skill and include a default prompt naming `$skill-name`.

### Agent profiles

- State purpose, owned decisions, required context, boundaries, and output contract.
- Assign one accountable primary owner per decision. Other roles may contribute or verify, but should not claim the same ownership.
- Use exact repository-relative paths for required skills and references.
- Give the role only the tools and context its task requires; do not broaden user authorization.
- Say whether the file is a reusable delegation profile, a UI-registered agent, or a live process. Never imply persistence or registration without evidence.
- Require evidence proportional to the claim. Agent agreement is not user research, stakeholder approval, security certification, accessibility conformance, or native-language review.

## Improve rather than accumulate

When improving an existing capability:

1. Identify a demonstrated failure, ambiguity, gap, duplication, or discoverability problem.
2. Trace which instruction caused or failed to prevent it.
3. Make the narrowest correction that generalizes to similar cases.
4. Preserve valid metadata, invocation policy, dependencies, assets, callers, and unrelated guidance.
5. Remove contradictory or redundant wording only after checking its purpose.

Do not append a universal rule for every isolated mistake. Prefer clearer decision criteria, routing, or observable checks.

## Validation

For every changed capability:

- run the official skill validator when available;
- check YAML/frontmatter, naming, exact paths, local Markdown links, placeholders, and duplicate ownership;
- verify discovery from the repository's instruction structure;
- test scripts and important deterministic invariants;
- forward-test a realistic request when the capability is complex or high impact and independent evaluation is authorized;
- record what was tested, what remains untested, and whether the result is mechanically usable versus behaviorally proven.

Never claim that schema validation proves the skill will reason well. Do not claim that a Markdown profile is a registered or continuously running agent.

## Handoff

Report:

- whether a skill, profile, improvement, or no new artifact was chosen and why;
- exact files created or changed;
- intended triggers, exclusions, ownership, and routing;
- validation performed and results;
- remaining limitations, especially registration/runtime status;
- which independent agents actually contributed, if any.
