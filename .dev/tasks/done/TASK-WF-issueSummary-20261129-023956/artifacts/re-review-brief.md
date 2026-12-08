# Regeneration re-review brief

## Roles

CANDIDATE: .dev/tasks/to-do/TASK-WF-issueSummary-20261129-023956/TASK-WF-issueSummary-20261129-023956.md
Candidate sha256: 99c3707e86f8fe9e33960932a896081afdae895d72a10e0d46c1e95bf5eb5178
BASELINE: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/TASK-WF-issueSummary-20261129-000145.md
Baseline sha256: 39c65b085e8c807858719d33bd0fb8cf4a810f04bc62004d205d14546686dc69
PRIOR: .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145/artifacts/reflect-pre/REPORT.md
Prior sha256: ae1e5f38ffcae31cab13b8049f5f53bf1f3789b234c1dc11b41d82f5bd38bbcd
Prior round: 1 of3. Current review: 2 of3. Prior blocking IDs: M1,M2,M3,M4 only.

## Supplied diff evidence

The coordinator ran diff -w BASELINE CANDIDATE and preserved its complete output in this brief's companion ./plan.diff. Read that whole file as the supplied evidence block; lines beginning < are BEFORE baseline, > are AFTER candidate. Both paths above were hashed after the diff. You have no Bash; this supplied output stands in for Run diff -w. Verify quoted lines with Read/Grep in the corresponding file, not commands. The diff is nonempty.

## Re-review prompt

Review the revised candidate against the baseline, the plan as it was before revision, using the prior report, review2 of3. Do Step1, the evidence block, before any finding: copy changed lines verbatim under BEFORE (baseline) and AFTER (candidate). Re-check each prior blocking finding as resolved, open or regressed against the revised candidate. Inspect changed behavior and the dependencies it touches; for inherited text, cite the changed line it depends on. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. Record a severe defect you newly discover even if it is older, and say where it came from. If an input is missing or unreadable, return incomplete. Run the quote self-check before the verdict through Grep/Read. Do not edit the candidate and do not start another review. State what you covered.

Use the reflect-reviewer severity rule, including its broken-plan-check clause. M1's Decision/Missing criterion conflict is documented; either remains blocking if still open. Do not recheck M5-M8 or start fixes for minor findings. End with the registered findings-v1 block, one prior status row per M1-M4 and one finding row per new finding. Binary PASS/FAIL, plus explicit finding_counts {blocking,label_high,medium,note}. Zero findings is valid with coverage explanation, not bare approval.

## Governing inputs and limits

Read the candidate's sibling source.md, .dev/iterations/iteration-3/stories/915.md, prior REPORT.md and only cited dependencies needed to evaluate corrections. This is workflow regeneration cycle1, not implementation. The route helper selected regenerate from4/3/2/2. Under refs/remediation.md section5, regeneration source appended blockers and high/medium do-not-repeat feedback; refs/return-contract.md says replacement reflect_status records changed-lines/prior-blocker re-review, not a whole-plan second audit. No new skill setup or full ensemble is requested. No product edits or gateway calls exist.

Archive references: historical citations inside the archived package retain their original to-do prefix. Mechanically map that exact old prefix to .dev/tasks/archive/TASK-WF-issueSummary-20261129-000145 for on-disk reading; do not reinterpret its basename or invent evidence. The reference audit found37 matches, all inside that archived package; .dev/issues/915 contained no such operational reference. All new operational references name actual archived paths above.

Codegraph run state: index_state fresh, checked_at2026-11-29T00:03:08Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-915. This is old recorded readiness; use the permanent Grep/Read floor for this narrow re-review, no new readiness/index command. Resolve all relative paths from that repository root except ./plan.diff, which is relative to this brief.

## Return artifact

You are read-only. Parent has already created ./re-review.md using the registered reflect-reviewer skeleton plus required evidence/prior/findings sections. Return its complete replacement content in-band for parent persistence, first line exactly review: 2 of 3. Keep returned report concise enough to avoid transport truncation, while retaining exact evidence, all4 prior statuses, scope, binary verdict and findings block. Do not claim you wrote a file.
