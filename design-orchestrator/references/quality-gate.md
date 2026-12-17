# Quality gate
Use targeted checks for surgical changes. For substantial redesigns use the following qualitative review after inspecting the rendered revision. Keep specialist scores separate.

| Dimension | Weight | Evidence |
|---|---:|---|
| Visual hierarchy | 12% | Focal point and reading order |
| Layout and composition | 12% | Alignment, spacing and grouping |
| Typography | 10% | Readability, measure and wrapping |
| Color and consistency | 8% | Tokens and states |
| UX and functionality | 15% | Primary journey and recovery |
| Responsive execution | 10% | Actual renders at relevant widths |
| Accessibility | 10% | Semantics, focus, keyboard and contrast |
| Interaction and motion | 8% | Feedback, interruption and reduced motion |
| Imagery and assets | 8% | Fidelity, crop, loading and attribution |
| Originality and restraint | 7% | Brief fit and unnecessary elements |

Rate verified applicable dimensions 0–10 with evidence. Mark genuinely irrelevant dimensions N/A with reasons. Missing evidence is unverified, never N/A. Report weighted coverage as verified applicable weight divided by all applicable weight. Show an overall score only at full applicable coverage with nonzero weight. Score = 100 × sum(weight × rating / 10) / applicable weight. The suggested review target is 85/100. It is advisory and cannot override blockers or substitute for user approval.

Before delivery list applicable checks and outcomes as passed, failed, not run or unavailable. Failures count as tested, never passed. For substantial work report checks executed versus planned and name outstanding critical checks. Inspect browser renders at relevant widths such as 375, 768 and 1440, compare baseline, test overflow, focus, contrast, keyboard, touch, reduced motion and critical states. Run existing build, lint, type and regression checks within scope. Inspect console, network and performance where available. Follow `references/visual-regression.md` and `references/performance.md` for relevant changes.

Broken critical flows, incorrect pricing or data, critical accessibility failures, mobile overflow, exposed secrets, build failures, critical performance regressions and unresolved release-critical verification block readiness. Distinguish baseline failures from new ones. Recheck fixes. Present preview, decisions, limitations, comparisons and evidence. Never infer readiness from a score.
## Asset checks
For new or changed visuals, follow `references/assets.md`. Check that files load from the actual deliverable, including standalone previews. Inspect desktop and mobile crops, focal points, contrast, alt text, SVG clarity, transparency, file weight and layout stability. Verify reduced motion for interactive assets. Check provenance and flag missing permissions, misleading imagery, broken paths and unfinished placeholders before release. Distinguish actual browser checks from file inspection.

## Calibrate substantial reviews
Anchor each applicable rating to observed evidence. 5 means usable with obvious friction, 7 coherent with minor weaknesses, 8 polished across tested states, 9 distinctly suited to this brief with a demonstrated advantage over the baseline or a relevant alternative, 10 exemplary against inspected professional references. Below 5 indicates major deficiencies. Explain important deductions and exceptional ratings. Avoid extra research just to justify a score.

Give separate concise conclusions for design (intended hierarchy versus render), product (task completion and recovery) and engineering (behavior across states and regressions). Reuse the same checks. Report unknowns independently. Never average away a blocker. For focused work report the relevant evidence without a scorecard.
