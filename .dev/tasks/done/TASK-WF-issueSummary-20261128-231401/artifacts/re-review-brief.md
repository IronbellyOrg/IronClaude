# Re-review brief

## Roles and pinned inputs
CANDIDATE: .dev/tasks/to-do/TASK-WF-issueSummary-20261128-231401/TASK-WF-issueSummary-20261128-231401.md
CANDIDATE SHA256: 0279b9307c88a53cf7085df3eb35d041c55f257804fc0ca478f16b1c6f88f2bb
BASELINE: .dev/tasks/archive/TASK-WF-issueSummary-20261128-212940/TASK-WF-issueSummary-20261128-212940.md
BASELINE SHA256: 9628d486f3380fb9faebf8c07e734efd79bbec48b581a480d2ca2177eeb8f852
PRIOR: .dev/reflect/pre-issueSummary-20261128213309/REPORT.md
PRIOR SHA256: 8cb4cfce86c1e279006f2b32da211fc38aa5af00852641bc04eb96a8c0dee097
Root: /home/coder/workspaces/worktrees/IronClaude/issue-901
Prior blocker: M1 only. First review was the initial workflow advisory audit; this is review 2 of 3, fix cycle 1. Its general report template lacks a review-number field; no history is invented.

## Coordinator-supplied diff -w
```diff
6c6
< slug: TASK-WF-issueSummary-20261128-212940
---
> slug: TASK-WF-issueSummary-20261128-231401
35c35
< - The existing L2 table remains the sole numeric cap authority, and API continuation consumes that same allowance. Record incident identity, Task/Dispatch and lineage, evidence times, send intent and receipt in run notes before input; retain the allowance across sweeps/resumes. No turn-start or ambiguous receipt still spends the allowance. A new incident requires substantive resumed work followed by a distinct terminal error, not time or another sweep. Repeated error/no progress or exhausted allowance goes to L5, never a second L3 text or retry loop.
---
> - The existing L2 table remains the sole numeric cap authority, and API continuation consumes that same allowance. Before input, record incident identity, Task/Dispatch and lineage, evidence times, send intent and the spent allowance in run notes; after the attempt, append the receipt or unknown. Retain the allowance across sweeps/resumes; interruption never refunds it (M1). No turn-start or ambiguous receipt still spends the allowance. A new incident requires substantive resumed work followed by a distinct terminal error, not time or another sweep. Repeated error/no progress or exhausted allowance goes to L5, never a second L3 text or retry loop.
48c48
< - Positive checks read the actual contract and fail when required error-plus-idle evidence, automatic-failover exclusion, input vetoes, shared L2 cap, allowance persistence, incident identity/reset rule, no-repeat semantics, timeout reporting, same-brief boundary or read-only observer rule is removed. Individual safety-clause removal is checked, not only deletion of an entire heading/group. No new dependency is introduced.
---
> - Positive checks read the actual contract and fail when required error-plus-idle evidence, automatic-failover exclusion, input vetoes, shared L2 cap, allowance persistence, incident identity/reset rule, no-repeat semantics, timeout reporting, same-brief boundary or read-only observer rule is removed. Individual safety-clause removal is checked, including the before-input record clause and the after-attempt receipt-or-unknown clause (M1), not only deletion of an entire heading/group. No new dependency is introduced.
```

## Review assignment
Review the revised candidate against the baseline, the spec as it was before the revision, using the prior report, review 2 of 3. Do Step 1, the evidence block, before any finding. Re-check each prior blocking finding as resolved, open or regressed against the revised candidate. Inspect changed behavior and the dependencies it touches; for inherited text, cite the changed line it depends on. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. Record a severe defect you newly discover even if it is older, and say where it came from. If an input is missing or unreadable, return incomplete. Run the self-check before the verdict. Do not edit the candidate and do not start another review. State what you covered.

Read-only adaptation mandated by workflow: coordinator already executed the diff above; run no commands. Use Read/Grep to confirm each quoted BEFORE and AFTER line in its named file, never swap roles. Read ~/.claude/rules/prompts/document_review_loop_prompts.md RE-REVIEW and findings-v1 shape. Return report starting exactly review: 2 of 3, evidence block, scope, M1 resolution and binary PASS/FAIL, and findings-v1 with prior M1 status. Parent persists return in artifacts/re-review.md; no file writes by reviewer. No Medium/Note rechecks or extra full-plan review. Source snapshot and prior original are immutable evidence. Later local probe research is not part of this changed-lines re-review.
