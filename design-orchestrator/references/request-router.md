## 1. Preflight router
Before editing, inspect the target and classify the request internally:
- Intent: audit, surgical edit, refinement, layout, visual direction, UX redesign, new design, exploration, responsive or design system.
- Surface: marketing, commerce, application, dashboard, editorial or portfolio.
- Scope: element, component, section, page, flow or system.
- Complexity: surgical, refinement, structural or foundational.
- Constraints: brand, content, business logic, accessibility, technical requirements and existing design system.
- Autonomy: permitted changes, preserved elements and decisions requiring approval.

Read applicable repository instructions, PRODUCT.md, DESIGN.md and existing implementation. Inspect the current render when available. Ask only when unresolved ambiguity materially changes the outcome. Do not turn the assessment into a lengthy user-facing report unless requested.

## 2. Route and scale effort
Discover installed skills by their actual names and descriptions. Load only relevant instructions and follow their prerequisites. The following are routing suggestions, not assumptions that commands exist.

| Intent | Default route |
|---|---|
| Audit | Read-only critique using Impeccable criteria where applicable, report without edits |
| Surgical edit | Inspect, targeted change, verify |
| Refinement | Impeccable distill/layout/typeset/polish as needed |
| Layout | Research comparable layouts, use Hallmark for new website pages, validate responsive behavior |
| Visual direction | References, shape, new-work or typeset, polish |
| UX redesign | Inspect the current flow, research comparable public flows, shape, implement, critique |
| New design | Research, choose the lead workflow, plan and generate assets, implement, verify imagery and audit |
| Asset or image creation | Follow `references/assets.md`, create the requested files and verify their intended use |
| Component polish | `emil-design-eng` for behavior and details, then verify relevant states |
| Motion | Consult `references/experience-craft.md`, choose the relevant motion skill and verify interactions |
| Exploration | Research, distinct directions, generate when appropriate |
| Responsive | Adapt, audit, viewport checks |
| Design system | Document/extract, standardize, audit |

- Level 1 surgical: inspect, edit, verify; no mandatory competitor research.
- Level 2 refinement: inspect, critique, refine, validate; research when useful.
- Level 3 structural: research, shape, implement, critique, validate.
- Level 4 foundational: discovery, research, strategy, design, build, audit.

Route pattern and flow research through `references/research.md`. No paid plugin is required. Skip Mobbin entirely unless explicitly requested for this task, even when installed. Use Impeccable for visual refinement, accessibility, critique and quality checks where relevant.

### Asset creation across routes
For every new website, page, app, screen, feature, component, prototype or design system, apply `references/assets.md` alongside the lead workflow. This includes new work inside an existing product. The user has requested original images and assets by default. No separate image prompt is needed. Respect explicit exclusions. Audits and planning alone create no assets. Keep unrelated fixes surgical.

### Choosing the design workflow
- New websites, landing pages, portfolios and editorial pages: prefer `hallmark` for layout and art direction. Follow its prerequisites and consult its anatomy, macrostructures and layout guidance for the visitor's task, page structure and section composition. Use public sources for evidence of shipped patterns. Treat internal layout suggestions as design options.
- Existing designs: use Hallmark only if the user names it for this task. Otherwise preserve established patterns and use targeted Impeccable layout or refinement guidance. Keep audits read-only.
- Apps, dashboards and transactional flows: prioritize task completion, existing components and Impeccable's Operate guidance. Respect explicit skill selections.
- Choose one lead workflow per surface. Avoid duplicating discovery, direction selection or full design passes. Apply `emil-design-eng` to substantial interactive work for component behavior, feedback and polish. Keep surgical edits proportional.
- Apply other installed skills only when relevant. Avoid recursive invocation of this orchestrator. If a skill is unavailable, disclose the limitation and continue with permitted alternatives where appropriate; do not claim it ran.


## Risk and execution mode
Assess risk independently of effort: low (local styling), medium (layout/navigation/shared components), high (checkout/auth/payment), critical (production/data/infrastructure). Confirm high-risk scope and require separate authorization for critical changes. Map surface to Impeccable modes: Persuade, Operate, Read, Experience. Audit is read-only; exploration does not silently select a direction when user selection is required. Ask only about consequential unresolved decisions. For substantial work define success criteria and preserve list before editing. Reclassify when scope changes.

## Execution precedence
Resolve scope before choosing a specialist. Apply explicit exclusions and paused items first. A new instruction can revise just one part of a task. Never infer permission for a larger scope from an earlier phase.
- Audit or review only: read-only report. Skip generation, fixes, saved reports and project writes. Check `references/skill-conflicts.md` for tools with side effects.
- Planning only: return a plan. A request for alternatives keeps the choice open.
- Feedback or approval: consult `references/feedback.md`. Keep prior scope and protected decisions. A pause stops that item immediately. Continue unrelated authorized work.
- Preview only, standalone concept, or existing site redesign without explicit implementation: isolated preview first. Read `references/preview.md` before any output. A new prototype can be built directly in its standalone location.
- Requested implementation or integration: edit the intended local target. Respect any preview-first instruction. Targeted fixes stay surgical. New builds use the requested project.
- Release request: check authorization separately for each remote action and target using `references/approval.md` and `references/publishing.md`. Unclear deployment effects require clarification.
- Substantial work: run the review and iteration loop. For a small refinement use just the relevant checks. If browser verification fails, report incomplete verification and withhold any unsupported readiness claim.
