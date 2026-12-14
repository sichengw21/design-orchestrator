# Iteration loop
For substantial builds and substantial revisions, start with the first working result. Use a short in-session list or templates/REVIEW.md when a written record is authorized.
1. Capture the current revision, run design review and quality checks, and prioritize reproducible findings by severity. Freeze approved regions. Report out-of-scope issues separately.
2. Batch the smallest compatible fixes within scope. Each fix must have an expected result. Preserve a recoverable previous revision and unrelated user changes.
3. Recapture equivalent affected states on the new revision. Rerun failed checks, affected flows and adjacent regression checks. Mark resolved only with current evidence. Reopen regressions and discard only your own unsuccessful changes when safe.
4. Reuse the same reviewer for focused follow-up when needed. Repeat for up to three correction passes by default per review cycle. Stop earlier when criteria pass, remaining suggestions are subjective, a blocker requires input, or another pass brings no improvement. Do not churn or approve a failing result at the cap.
5. Present the revision, changes, evidence, outstanding findings and unverified checks. New feedback reopens the affected scope. A requested integration starts a fresh comparison against the approved preview. For read-only work never enter the correction loop.
