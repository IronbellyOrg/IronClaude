# Reviewer card 2 (persona: qa; requested class: haiku; reviewer_model_self_report: GPT-5.5)

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222116/TASK-WF-issueSummary-20261203-222116.md` (plan line numbers below refer to it).

## Findings

| id | grade | label | location (file:line) | claim | consequence if corrected |
|---|---|---|---|---|---|
| QA-1 | Blocking (Decision) | HIGH | plan:20 and plan:92 | The live-test gate already passes without the live test being finished. It requires only a "result line" for U5, U9 and U11, but all three already have NOT RUN result lines in docs/designs/issue-watcher-live-test.md:112-114; Task 6 permits retaining NOT RUN. The gate applies only to Tasks 6 to 9, leaving Tasks 2 to 5 free to rewrite the runbook beforehand. This does not enforce "after the live test is finished" (source.md:11). | Require evidence that the pending tests ran, not merely result lines, and apply the prerequisite to the rewrite tasks; an owner-approved exception stays a separate, explicit authorization. |
| QA-2 | Blocking (Missing) | HIGH | plan:117-122 | Task 8 verifies that a pull request exists for the branch, not that it merged. Its acceptance can pass for an open or closed-unmerged pull request; no later task checks the merge. The source requires a merged pull request to be named in the record (source.md:11); the plan repeats that goal at plan:15. | Add a completion check that the recorded pull request merged and contains the runbook rewrite; adding its number before the merge is reasonable preparation but cannot alone satisfy final acceptance. This need not grant the executor authority to merge. |
| QA-3 | Note | LOW | .dev/reflect/pre-TASK-WF-issueSummary-20261203-222116-20261203223100/reviewer-briefs/reviewer-2.md:12-17 | The four-row coverage matrix omits two accuracy requirements from source.md:11 (use the corrected section 14.2 location; preserve U2's existing PASS). They are covered at plan:23, :79 and :95. | Matrix omission only; no change to planned work. |

## Coverage verdict

- INF-001 not covered in full: the rewrite work is addressed (plan:43, :55, :79, :92) but the required timing is not enforced (QA-1).
- INF-002 covered (plan:68-83).
- INF-003 not covered in full: naming a PR is covered, establishing that it merged is missing (QA-2).
- INF-004 covered as stated current facts (plan:19-23, :30-35); the ineffective live-test prerequisite is reported under INF-001.

## Scope checked

Entire source and nine-task plan with every acceptance bullet; relevant parts of the runbook and live-test record, first-run implementation, sweep dispatcher, retry-gate test and docs wording tests; confirmed all existing test files named in acceptance criteria exist (the new docs test is created by Task 9); lint target and watcher commands exist. Static review: no commands run; owner answers and live-test completion unverified.
