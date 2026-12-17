# Description given to /sc:issue --create

Bug: worker sessions pushed plan packages that had failed review (review_verdict FAIL, open blocking findings) into pull requests, and those pull requests were merged. Plans must never be pushed with any blocking finding open. A plan with more than six blocking findings must automatically trigger a full regenerate (owner rule, 2026-12-03).

Owner's words (2026-12-03): "Plans are strictly prohibited from being pushed with any blockers, more than six blockers automatically triggers a full Regen."

What happened (all on 2026-12-03, repo IronbellyOrg/IronClaude, base branch integration):

Issue 881 (/sc:worktrees handles finished worktrees with no merged pull request, and generated .superclaude files), worker in worktree issue-881, launched by /sc:issue --claim at level full with --submit:
1. First plan package was reviewed by /sc:reflect --mode pre: FAIL with 6 blocking findings. The /sc:workflow Wave 4R route rule (`remediate.py route`: blocking 0 is none, blocking 1 to 3 with label_high 5 or less and medium 9 or less is surgical, anything else is regenerate, and a second regenerate in the same run becomes escalate) chose regenerate.
2. The regenerated package `TASK-WF-regenerateSource-20261203-095536` (11 tasks) was re-reviewed: still 10 blocking findings (D1 to D5, R2-01, R2-02, R2-03, R2-07, R2-08). Because a regenerate had already run, the route became escalate: the package was marked review_verdict FAIL and the run ended partial.
3. The worker then committed the FAIL package and opened pull request 1129 ("task plan for issue 881"), whose body itself says the re-review still finds 10 blocking items and /sc:implement refuses it. The owner merged 1129 at 11:57Z, not realising it held a failed plan.
4. The owner told the coordinator "881 revise". `/sc:workflow --revise` ran: package `TASK-WF-regenerateSource-20261203-121217` (surgical route) still FAIL with 6 blockers (F1, F2, F3, N2, R3-QA-01, R3-QA-02). The worker pushed it as pull request 1132 ("revised task plan for issue 881 after review blockers"), merged at 13:01Z, again with review_verdict FAIL.
5. Later revise runs: `TASK-WF-regenerateSource-20261203-124916` FAIL 8 blockers (NB1 to NB8, regenerate), `TASK-WF-regenerateSource-20261203-130342` FAIL 6 (B1 to B3, R1 to R3), and the latest `TASK-WF-regenerateSource-20261203-133034` (surgical). The count went 6, 10, 6, 8, 6: each repair pass added new defects in the text it added.

Issue 706 (observer follow-up), worker in worktree issue-706: plan package `TASK-WF-designSpec-20261203-123603` carried review_verdict FAIL with 6 blockers (M2-01 to M2-06) and was pushed as pull request 1137, merged at 13:18Z.

So the gap is not one worker: at least two workers, three merged pull requests (1129, 1132, 1137), all carrying plan packages whose own contract says review_verdict FAIL.

Why it matters: a merged plan looks approved; the owner merged three failed plans because nothing stopped the push or flagged it clearly; /sc:implement then refuses the merged plan, so the merge bought nothing and cost review cycles. The route rule also lets a 10-blocker plan end as escalate instead of a second full regenerate, and lets a surgical pass run on 6 blockers.

Relevant files:
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (Wave 4R, Wave 5 contract, review_verdict and open_blockers)
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (`route`, lines about 62 to 83: thresholds and the once-per-run regenerate)
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` and `refs/claim.md` (what a full-submit agent does after a failed plan review), and the next-steps chain written by the claim
- `src/superclaude/skills/sc-pr-submit-protocol/` (no check that refuses a pull request carrying a FAIL plan package)
- `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` (E-MANAGED-REVIEW-FAIL: implement already refuses a FAIL package)
- Pull requests 1129, 1132 and 1137; the issue-881 and issue-706 worktrees' `.dev/tasks/archive/` packages with their return-contract.yaml files

Expected:
- A plan package whose contract carries review_verdict FAIL or any open_blockers is never committed into a pull request as a finished plan (refused by the pipeline or by /sc:pr-submit, with a clear message), unless the owner explicitly orders it in chat.
- More than six blocking findings always triggers a full regenerate, not surgical and not escalate.
- The full-submit agent's instructions stop and report on a failed plan instead of opening a pull request.

The fix approach must come from a troubleshoot run: after this issue is filed, a worker runs /sc:troubleshoot on how these plans reached pull requests without the gates stopping them, writes its final report and remediation proposal as markdown files, and those files are added to this issue.
