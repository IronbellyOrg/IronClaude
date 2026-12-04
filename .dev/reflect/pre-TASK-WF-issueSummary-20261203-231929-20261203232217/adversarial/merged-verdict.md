<!--
Merged review verdict (second review of the regenerated plan for issue 823)
Plan under review: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-231929/TASK-WF-issueSummary-20261203-231929.md (plan:N = line N)
Base: variant 3 (adversarial/variant-3-original.md, card 3, refactorer)
Incorporated: variant 2 (Change 3, Change 6), variant 1 (Changes 4 to 6), invariant probe (Changes 1, 8), debate positions (Change 2)
Plan executed: adversarial/refactor-plan.md, Changes 1 to 8
merge_method: adversarial; status: partial; produced by: merge-executor
-->

# Merged review verdict

<!-- Source: base original (variant 3 table shape: id | grade | label | location | claim | consequence if corrected); the "sources" column is added, base modified, to carry per-row provenance per Changes 1 to 8 -->
## Findings

| id | grade | label | location | claim | consequence if corrected | sources |
|---|---|---|---|---|---|---|
| M2-1 | Blocking (Missing) | HIGH | plan:136-141; plan:138; .dev/issues/823/launch-prompt.md:13-18; source.md:42 | Task 9 cannot finish inside a run. Its check (plan:141) needs a pull request whose changed files include the runbook, and nothing in the plan commits or pushes the runbook edits before Task 9 runs, so no such pull request can exist at that point; this stands on plan:138 and plan:141 alone. launch-prompt.md:13-18 shows the plan-stage run commits and pushes only after its last step (its line 20 says "Stage: plan"; the implement-stage prompt is not written yet, so how an implement run pushes is inferred, not read). The fallback ("added in a follow-up commit ... once that pull request exists", plan:138) has no task (source.md:42 says "the follow-up fallback had no task"); the proposed prose fallback still lacks an owner and a check the plan can verify (probe INV-001 to INV-004). | Replace Task 9 with a re-runnable task. List the branch's pull requests with state. A pull request qualifies when `gh pr diff <n> --repo IronbellyOrg/IronClaude --name-only` lists docs/designs/issue-watcher-setup.md (never `gh api`). One open qualifying pull request: add the line. Two open, or only merged: blocked. None: write ./artifacts/task9-pending.md and end partial, with the same task re-run after the push as the named follow-up with its own acceptance check. | V3 R3-1, V1 R1-1, probe INV-001, INV-002, INV-003, INV-004 (merged per Change #1) |
| M2-2 | Blocking (Decision) | HIGH | plan:141; docs/designs/issue-watcher-live-test.md:93 | plan:141 requires "exactly one line naming a pull request", but docs/designs/issue-watcher-live-test.md:93 already names pull request 1027, so the check cannot pass. | Count only a line that starts "Runbook rewrite for issue 823:" and pin line 93 unchanged. | V2 QA-1 (incorporated per Change #3) |
| M2-3 | Medium | MEDIUM | plan:106; plan:104-105; tests/issue_watch/test_auto_retry_gate.py:49-50 | plan:106 says passing the retry-gate test "shows AUTO_RETRY_ALLOWED and the record agree"; the test returns at once while the gate is False (test_auto_retry_gate.py:49-50). plan:104-105 carry the real comparison. | Reword the rationale at plan:106; the check stands. | V2 QA-2, V1 R1-5 (merged per Change #6); QA-2's Blocking grade not kept |
| M2-4 | Medium | MEDIUM | plan:24; plan:53; src/superclaude/cli/issue_watch/dispatch.py:435-443 | The option (b) scope (plan:24) omits dispatch.py and its test, while Task 2's check (plan:53) requires dispatch.py to handle the new failed reason (dispatch.py:435-443). | Add dispatch.py and its test to the option (b) scope, or word the check as "the existing retry handles the refusal". | V1 R1-2, V3 R3-4 (merged per Change #7) |
| M2-5 | Medium | MEDIUM | plan:114; plan:117; docs/designs/issue-watcher-live-test.md:52, :94, :95 | The live-test record cites runbook line numbers at lines 52, 94 and 95 (the text now sits in sections at runbook lines 838, 857 and 884). Task 7 limits its edits to section citations (plan:114, plan:117). | Add the three line cites to Task 7's edit list, re-point them to sections or drop the line numbers, and extend the check at plan:117. | V1 R1-3 (incorporated per Change #4) |
| M2-6 | Medium (consumer-unknown) | LOW | plan:61; plan:66; src/superclaude/cli/issue_watch/dispatch.py:435-443 | `"enabled": false` as a switch-off does not hold when a failed first-run report exists (dispatch.py:435-443). Task 3's checks (plan:66, plan:67) cover commands and a reader following sections 0 and 9; no check covers the failed-report case. | State in Task 3 that the switch-off holds after a passed first run, name the failed-report case, or recommend `DISABLED` as the durable switch; check against dispatch.py. | V1 R1-4 (incorporated per Change #5) |
| M2-7 | Medium | MEDIUM | plan:74; docs/designs/issue-watcher-setup.md:917; :922 | Task 4 orders the owner's list as cron install, read first-run.txt, then `run-all --dry-run`. A passing first-run check sets `enabled` to true (runbook:917), so the dry run (runbook:922, "without changing anything") must come first. | Put `run-all --dry-run` and reading its output before the cron install in Task 4's list. | V3 R3-3 (kept per Change #7) |
| N2-1 | Note | LOW | plan:21; plan:23; plan:100 | The M-16 residue and the wording "Tasks 6 to 9 did not start": Task 6 has already started when it writes gate.md. | Wording only. | V3 R3-2, R3-7, V1 R1-6 (merged per Change #2) |
| N2-2 | Note | LOW | plan:61; plan:67; plan:77; plan:125 | Task 3 does not name the target heading text, and its check at plan:67 names sections 0 and 9 without saying which holds the switch-on text and which the switch-off text; Task 4's anchor list omits #2-the-configuration-file. | Name the heading text and the section that holds the on and off text in Task 3; add the anchor to Task 4's list. | V1 R1-7, V3 R3-5, R3-6 (listed per Change #8) |
| N2-3 | Note | LOW | .dev/reflect/pre-TASK-WF-issueSummary-20261203-231929-20261203232217/t1-card.md:14-21 | The T1 coverage matrix omits rows for the corrected line 838, U2's PASS and M-5 to M-16. | Add the rows; this changes the coverage record, not the planned work. | V2 QA-3 (listed per Change #8) |
| N2-4 | Note | LOW | plan:138 | The fixed prefix "Runbook rewrite for issue 823:" does not say where the decision 3 name goes; a name before the colon would fail the prefix check. | Say where the decision 3 name goes relative to the prefix. | probe INV-005 (listed per Change #8) |
| N2-5 | Note | LOW | plan:24; plan:114 | The Scope sentence "one line of the live-test record" becomes false after Task 7's line-cite edits and Task 9's line. | Reword the Scope sentence. | probe INV-006 (listed per Change #8) |

<!-- Source: incorporated from debate positions, per Change #2 and the "Changes NOT Being Made" table of the plan -->
### Rejected after debate

- QA-2's Blocking grade (C-003): the check itself stands and plan:104-105 carry the real comparison; Medium 3 of 3 (kept as M2-3).
- V3 R3-2 as a Medium (C-007): graded Note 3 of 3 in Round 2 (folded into N2-1).
- The demand that a blocked run "pushes nothing": no source text; plan:23 "reports partial" meets source.md:53.

<!-- Source: base modified (variant 3 coverage verdict), reasons: INF-003 and INF-008 follow M2-1 and M2-2; gap ids moved to the merged finding ids per Changes 1 to 8 -->
## Coverage verdict

- INF-001 covered (Tasks 3 to 6); gap M2-6, M2-7.
- INF-002 covered (Tasks 2, 5); gap M2-4.
- INF-003 not covered within the run (Task 9); M2-1, M2-2.
- INF-004 covered (Constraints plan:19-22, Task 1, Task 6 gate).
- INF-005 covered (plan:21, 100-105).
- INF-006 covered (plan:25, 87, 104).
- INF-007 covered with a gap (Task 7); M2-5.
- INF-008 covered in its check; delivery depends on M2-1.

<!-- Source: base modified (counts recomputed from the merged table; the base card had no counts section) -->
## Finding counts

- blocking: 2 (M2-1, M2-2)
- label_high: 2 (M2-1, M2-2)
- medium: 5 (M2-3 to M2-7)
- note: 5 (N2-1 to N2-5)

<!-- Source: incorporated from the invariant probe (Change #8) -->
## Unaddressed invariants

- INV-004 (HIGH, UNADDRESSED): the coordinator's follow-up is prose with no check the plan can verify (see M2-1).
- Convergence was BLOCKED_BY_INVARIANTS; standard depth has no Round 3.

<!-- Source: incorporated from the debate files (diff-analysis.md, debate-transcript.md, round-2-v1.md to round-2-v3.md, base-selection.md) -->
## Debate result

- convergence_score: 1.0 (17 of 17 diff points agreed after Round 2)
- base variant: 3
- status: partial
- merge_method: adversarial
