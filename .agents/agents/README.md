# Kafal AI UI/UX agent team

These Markdown files are reusable delegation profiles, not persistent autonomous processes or UI-registered selectors. The lead can instantiate them as task-specific subagents when delegation is available. They share the project skill at `../skills/ui-ux-product-design/SKILL.md`, its 29-skill playbook, and its production quality gates. For Pencil files they must also use `../skills/pencil-design/SKILL.md`.

| Agent | Use for | Profile |
|---|---|---|
| Agent and skill engineer | Create, audit, or improve reusable LLM capabilities | [agent-skill-engineer.md](agent-skill-engineer.md) |
| UI/UX design lead | Scope, task framing, orchestration, synthesis, final readiness | [ui-ux-design-lead.md](ui-ux-design-lead.md) |
| Visual systems designer | Typography, color, layout, components, tokens, implementation feasibility | [visual-systems-designer.md](visual-systems-designer.md) |
| UX research and accessibility specialist | Research plans, usability, psychology, accessibility, evidence | [ux-research-accessibility.md](ux-research-accessibility.md) |
| Interaction and prototype designer | Flows, wireframes, prototypes, responsive states, motion | [interaction-prototype-designer.md](interaction-prototype-designer.md) |
| Product design strategist | Product outcomes, prioritization, feedback, tradeoffs, adaptation | [product-design-strategist.md](product-design-strategist.md) |
| Frontend design implementer | Production UI implementation and design-system integration | [frontend-design-implementer.md](frontend-design-implementer.md) |
| Design QA reviewer | Independent visual, interaction, responsive, and accessibility review | [design-qa-reviewer.md](design-qa-reviewer.md) |

The lead is required for multi-specialist work; a focused single-discipline task may use one specialist directly. Common routes: full screen = lead + interaction + visual, consulting research/accessibility when evidence or accessibility is material; design-system change = visual + QA; usability study = research/accessibility + lead; implementation = frontend implementer + QA; `.pen` work = relevant design role + Pencil skill. The lead owns framing; strategy advises prioritization and product tradeoffs. Interaction owns responsive specifications; visual systems contributes layout constraints; QA verifies both.

Specialists return evidence and actionable recommendations; the lead resolves conflicts and owns the integrated result. QA runs after integration and must not co-author the artifact it reviews. A lead may accept or defer a QA blocker only with a recorded rationale and decision owner. Multiple-agent agreement is not user research, stakeholder approval, native-language review, or accessibility certification; obtain external native Garhwali/Hindi review when language correctness matters.
