# Design review
For substantial work review the rendered revision against the brief, protected behavior, baseline and acceptance checks. Prepare a minimal packet with the target, revision, constraints, allowed evidence and known limitations. Avoid telling a reviewer the desired verdict.

When permitted and available, delegate read-only independent review to a separate reviewer agent covering the three perspectives below. Default to one independent reviewer. Add another only for a distinct unresolved risk requiring a specialist or an explicit request. Confirm the reviewer can inspect the evidence before delegation. Share only relevant authorized material. Reviewers must not edit, publish, contact others, recursively orchestrate or delegate. If unavailable, do separate self-review passes and label them self-review. A second pass by the author is not independent.
- Creative director: hierarchy, originality, composition, typographic rhythm, imagery and consistency with the chosen direction.
- Senior UX designer: complete the main task, check wayfinding, errors, recovery, empty states, keyboard, touch, accessibility and content accuracy.
- Design engineer: check component reuse, behavior at breakpoints, focus, motion interruption, loading, performance and regressions.

Return findings ordered by impact. For each include ID, affected revision, location and state, evidence or reproduction, impact, severity, smallest remedy and retest. P0 blocks a critical task or risks data. P1 materially impairs use or accessibility. P2 is a localized defect. P3 is optional polish. Flag subjective suggestions separately. Reconcile disagreements using evidence and the brief. Report untested areas even if there are no findings. For audits stop here with the report.
