# 29-skill UI/UX playbook

This is an operational, project-focused interpretation of the 29 competencies in Supercharge Design's article, [29 UI/UX Design Skills You Need to Have](https://supercharge.design/blog/29-ui-ux-design-skills-you-need-to-have), updated June 2, 2026. It is not a claim that the article alone establishes standards or proves design quality.

## Core design skills

| # | Competency | Apply it in agent work | Primary owner |
|---|---|---|---|
| 1 | UI typography | Define a readable type scale, clear hierarchy, suitable line lengths, and robust Devanagari rendering. Test dense and long content. | Visual systems |
| 2 | UI color | Use semantic tokens and sufficient contrast. Give status and interaction meaning through labels/icons as well as color. | Visual systems |
| 3 | Layout and visual hierarchy | Make the primary task immediately apparent; group related content; use a responsive grid and deliberate whitespace. | Visual systems |
| 4 | Wireframing and prototyping | Resolve information architecture and task flow at low fidelity, then prototype risky interactions before polishing. | Interaction/prototyping |
| 5 | Interaction design | Make controls predictable, provide immediate feedback, prevent errors, and cover every meaningful state. | Interaction/prototyping |
| 6 | User research and usability testing | Identify user groups and risky assumptions; use representative tasks and observable success criteria. Distinguish evidence from hypotheses. | Research/accessibility |
| 7 | Human psychology | Reduce cognitive load, support recognition over recall, establish trust, and avoid manipulative patterns. | Research/accessibility |
| 8 | UX laws | Use Hick's Law to focus choices, Fitts's Law for reachable targets, proximity for grouping, limited chunks for working memory, and familiar conventions under Jakob's Law. Treat these as heuristics, not substitutes for testing. | Research/accessibility |

## Technical skills

| # | Competency | Apply it in agent work | Primary owner |
|---|---|---|---|
| 9 | Design tools | Use the repository's actual toolchain efficiently and preserve editable source, components, tokens, and inspectable handoff artifacts. | Visual systems |
| 10 | Responsive design | Define reflow and priority across mobile, tablet, and desktop. Avoid shrinking desktop layouts into unusable mobile screens. | Interaction/prototyping |
| 11 | Design systems and UI libraries | Reuse tokens and components; document variants and states; avoid one-off controls with duplicate semantics. | Visual systems |
| 12 | Basic HTML and CSS | Design within layout, semantic HTML, content, localization, and browser constraints; make handoff implementable. | Visual systems |
| 13 | Animation and micro-interaction | Use short, purposeful feedback to clarify causality or state; maintain focus and reduced-motion support. | Interaction/prototyping |
| 14 | Accessibility guidelines | Check semantic structure, keyboard operation, visible focus, contrast, labels, errors, target size, zoom/reflow, and assistive-technology meaning. Report checks performed; do not claim compliance from visual inspection alone. | Research/accessibility |

## Collaboration and problem-solving skills

| # | Competency | Apply it in agent work | Primary owner |
|---|---|---|---|
| 15 | Problem-solving | Frame the user problem and constraints before selecting a visual solution; compare options against success criteria. | Product strategy |
| 16 | Communication | Explain decisions in user and product terms, maintain a shared vocabulary, and make handoff details explicit. | Design lead |
| 17 | Time management | Prioritize the critical path and highest-risk unknowns; separate must-have usability from polish and future enhancements. | Product strategy |
| 18 | Feedback | Ask for critique against goals, synthesize conflicts, record what changed and why, and validate significant revisions. | Product strategy |
| 19 | Negotiation | Surface user, engineering, schedule, and business tradeoffs; protect accessibility and core task success while finding feasible scope. | Product strategy |
| 20 | Empathy | Account for language proficiency, disability, device constraints, anxiety, domain knowledge, and the consequences of user mistakes. Validate with people when possible. | Research/accessibility |

## Growth and adaptability

| # | Competency | Apply it in agent work | Primary owner |
|---|---|---|---|
| 21 | Adaptability | Update the solution when evidence or constraints change without losing the original user outcome or system consistency. | Product strategy |
| 22 | Trend awareness | Track useful patterns but adopt them only when they improve comprehension, trust, accessibility, or efficiency for this product. | Product strategy |
| 23 | Data-driven design | Define measurable signals, interpret analytics in context, and combine behavioral data with qualitative evidence. Avoid vanity metrics. | Research/accessibility |
| 24 | Continuous learning | Record new constraints, reusable patterns, test findings, and implementation lessons in the appropriate project artifacts. | Product strategy |

## Advanced product design skills

| # | Competency | Apply it in agent work | Primary owner |
|---|---|---|---|
| 25 | Client and stakeholder management | Establish scope, decision owners, review points, constraints, and acceptance evidence. Communicate risk early. | Design lead |
| 26 | Active listening | Restate needs and constraints, separate requested solutions from underlying problems, and resolve contradictions with evidence. | Design lead |
| 27 | Business acumen | Tie design to adoption, task completion, quality, operational effort, trust, retention, or another relevant product outcome. | Product strategy |
| 28 | Mentoring and knowledge sharing | Leave rationale, reusable patterns, examples, and review feedback that help the next contributor make consistent decisions. | Design lead |
| 29 | Innovation | Explore differentiated solutions for real unmet needs, prototype cheaply, and keep only ideas that outperform simpler approaches. | Product strategy |

## Minimum review gates

A design is not ready for implementation or release review until the team can answer:

1. What user and task is this for, and what evidence supports the framing?
2. Is the primary action and information hierarchy clear?
3. Are system components and tokens reused consistently?
4. Do interactions cover error, empty, loading, success, disabled, and long-content cases where applicable?
5. Does it reflow across relevant widths and work with keyboard, focus, contrast, and non-color cues?
6. Has it been compared visually and behaviorally with the intended source or specification?
7. Are assumptions, limitations, and unresolved tradeoffs explicit?
