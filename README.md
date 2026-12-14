# Design Orchestrator

**Familiar foundations. Exceptional execution.**

A modular [Codex](https://github.com/openai/codex) skill for taking website and product-design requests from a natural-language brief through research, design-system-aware implementation, visual craftsmanship, quality assurance, review and explicitly authorized publishing.

Design Orchestrator **routes each request before acting**. A padding edit receives a targeted fix; a full checkout redesign receives research, structural review, component governance and testing. It coordinates relevant *installed* skills rather than requiring one fixed design stack.

## What it does

- **Classifies requests:** audit, surgical edit, visual refinement, layout, UX redesign, responsive, exploration, new design and design-system work.
- **Scales effort and risk:** avoids overengineering small requests and protects business-critical journeys.
- **Grounds decisions in evidence:** studies relevant shipped products and interaction patterns when research is warranted.
- **Fights AI slop:** prioritizes hierarchy, readable typography, coherent composition, familiar patterns and justified effects.
- **Reuses your design system:** discovers tokens and components before creating new ones; supports Storybook when already installed.
- **Adds an Experience & Craft pass:** purposeful microinteractions, transitions, motion tokens, visual rhythm and optional expressive showcase work.
- **Checks quality:** responsive, accessibility, interaction, performance and build validation proportional to the task.
- **Separates approval from publishing:** “looks good” is **not** permission to push, merge or deploy.
- **Supports GitHub/Vercel releases:** only when explicitly authorized, with production verification and rollback planning.

## Install globally (macOS / Linux)

Requires Bash and Python 3.

```bash
git clone https://github.com/sichengw21/design-orchestrator.git
cd design-orchestrator
bash install.sh
```

The installer copies the skill to `~/.agents/skills/design-orchestrator/` and adds a marked activation block to `${CODEX_HOME:-~/.codex}/AGENTS.md`. It backs up previous files, preserves unrelated configuration and is safe to rerun without duplicating the activation block.

**Restart Codex** or open a new session after installation. The installer does **not** connect accounts, publish code or deploy anything.

### Manual installation

```bash
mkdir -p ~/.agents/skills/design-orchestrator ~/.codex
cp -R design-orchestrator/. ~/.agents/skills/design-orchestrator/
# Append AGENTS-design-snippet.md to ~/.codex/AGENTS.md once.
```

The global skill is available across projects on the same machine. Automatic skill selection is best-effort; explicitly invoke `$design-orchestrator` whenever needed. For consistent behavior, keep the global activation block in `AGENTS.md`.

## Try it

```text
$design-orchestrator

Audit this dashboard. Identify usability and visual issues;
do not modify code.
```

```text
Redesign this checkout experience. Preserve our pricing,
business rules and existing component library.
Research comparable checkout patterns and validate mobile.
```

```text
Polish this portfolio site with purposeful motion and
microinteractions. Avoid generic fade-ups and respect reduced motion.
```

```text
I've reviewed and approved the design. Prepare a GitHub
pull request for review, but do not merge or deploy.
```

## How routing works

| Request | Default path |
| --- | --- |
| “Reduce card padding” | Inspect → edit → verify |
| “Make this landing page cleaner” | Critique → refine → validate |
| “Redesign checkout” | Discover → research → design system → implement → QA |
| “Elevate my portfolio” | Design → Experience & Craft → browser review |
| “Publish my approved redesign” | Confirm authorization/target → release checks → deploy → verify |

### Release safeguards

Design approval and deployment approval are **separate**. The skill must confirm the repository, branch, remote and consequences of a push (including automated deployments). It must not silently change authentication, database schema, production data, infrastructure, environment variables or DNS.

## Repository structure

- [`design-orchestrator/SKILL.md`](design-orchestrator/SKILL.md) — entry point and progressive module routing
- [`design-orchestrator/references/`](design-orchestrator/references/) — focused protocols for intake, research, design systems, code, craftsmanship, QA, approvals and publishing
- [`design-orchestrator/templates/`](design-orchestrator/templates/) — optional product, design, component, reference, decision and release notes
- [`install.sh`](install.sh) — non-destructive global installer
- [`AGENTS-design-snippet.md`](AGENTS-design-snippet.md) — global activation block

## Philosophy

**Familiar foundations, exceptional execution.** Use established interaction conventions for clarity and trust. Earn distinctiveness through typography, composition, art direction, appropriate motion and attention to detail. Choose the least complex implementation that solves the actual user problem.

This is an orchestration skill, not a replacement for your design tools. It discovers available skills such as Impeccable or Mobbin and follows their prerequisites when relevant. It does not guarantee access to a browser, repository or deployment platform; validation and actions must be reported truthfully.

## Version

V3.1 adds three levels of effort. Fast handles small local fixes. Focused checks the parts affected by a revision. Full covers substantial design work and high-risk changes. The workflow reuses verified evidence and starts with one independent reviewer across design, UX and engineering.

New designs include original imagery and assets by default. Mobbin is optional and used only on explicit request. Design approval and production authorization remain separate.

## Validate the package

Run the static checks from the repository root with Python 3.

```sh
python3 design-orchestrator/scripts/validate.py
```

These checks cover module links, templates, routing instructions and rubric weights. They do not run live design tasks or measure usage.
