# Capability architecture and quality checks

Use this reference when deciding structure, reviewing an existing capability, or preparing a substantial new one.

## Artifact decision table

| Need | Best artifact |
|---|---|
| Knowledge or workflow should activate across relevant requests | Skill |
| A bounded specialist should own a portion of multi-agent work | Agent profile |
| Several specialists need the same domain rules | Shared skill plus thin profiles |
| Repeated mechanical transformation or validation | Skill script |
| Large conditional rules needed only for one mode | Skill reference |
| Human-facing discovery label/default invocation | `agents/openai.yaml` |
| One-off task with no expected reuse | No new capability |

## Skill quality rubric

A strong skill has:

- **Discoverability:** the name and description route appropriate requests without attracting unrelated work.
- **Decision value:** instructions change meaningful decisions rather than restating generic best practice.
- **Progressive disclosure:** the entrypoint stays focused; conditional or bulky material is routed to references.
- **Operational clarity:** prerequisites, tool choices, stopping conditions, authorization boundaries, and output evidence are clear where needed.
- **Compatibility:** existing callers, metadata, invocation policy, dependencies, and project conventions are preserved.
- **Verification:** syntax, links, scripts, invariants, and realistic behavior are checked in proportion to risk.

## Agent-profile quality rubric

A strong profile defines:

- a narrow purpose and trigger;
- owned decisions versus contributing or verifying responsibilities;
- exact required context and artifact paths;
- boundaries against adjacent roles;
- expected evidence and stopping conditions;
- a concise output contract suitable for synthesis;
- honest runtime status and escalation points.

## Common failure modes

- One profile per buzzword, creating overlapping roles with no clear owner.
- A catch-all skill description that activates for nearly every request.
- Copying source material instead of translating it into project decisions.
- Huge entrypoints that force irrelevant context into every invocation.
- References that exist but are never routed from `SKILL.md`.
- Generic rules such as “be accurate” without an observable check.
- Rigid workflows for open-ended work where judgment is more useful.
- Profiles that claim to be registered, persistent, independent, or certified without evidence.
- Cross-agent consensus presented as user, expert, native-speaker, security, or accessibility validation.
- Validator success presented as behavioral proof.

## Review severity

- **Blocker:** misleading runtime/authorization claim, broken required path, invalid skill structure, or contradictory instructions that prevent safe use.
- **Major:** wrong triggering, missing owner, unavailable required tool, missing critical evidence boundary, or unusable handoff.
- **Moderate:** avoidable duplication, unclear routing, excessive context, incomplete states, or weak verification.
- **Minor:** wording, formatting, or metadata issue with low behavioral impact.

Approve only when blockers and majors are resolved or explicitly accepted by the decision owner with rationale.
