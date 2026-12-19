# Step 3 qualitative scoring, pass 2 (Variant 2 first, then Variant 1)

PLAN = /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-072839/TASK-WF-design-20261201-072839.md

Spot-checks against PLAN (V2): M1 (PLAN:98 lists only direct-call and exit-2 cases for T10; PLAN:140 asks for the refusal part; Task 9 edits no tests) true. M3 (PLAN:15 vs PLAN:150 six files; PLAN:155 passed-to-failed only) true. M4 (PLAN:161 "new issue ... pending ruling R4" vs PLAN:165 "each deferred item with its issue number") true. N3 (PLAN:111 "only if nothing else cites it") true. N5 (PLAN:103, :109, :123) true.
Spot-checks against PLAN (V1): F1 PLAN:42, F2 PLAN:27 and :70, F4 PLAN:68, F5 PLAN:98, N7 PLAN:21, N11 PLAN:29, N12 PLAN:116, N6 PLAN:154 all resolve to the text claimed. 48 units = 6+12+18+8+4, arithmetic right.

## Variant 2

| dimension.criterion | verdict | evidence (one line) |
|---|---|---|
| completeness.1 | 1 | Earlier findings F1-F5, N1-N12 each decided ("Earlier findings") plus fresh walk of Tasks 1-11 giving M1-M4, N1-N5. |
| completeness.2 | 1 | M1 (refusal case missing, T10 fails at Task 8), M2 (T13 at level worktree cannot pass), N3 (rename condition unmeetable). |
| completeness.3 | 1 | Checked list: task-order walk and "every Depends-on names a lower task"; M1 ties Tasks 6, 8, 9. |
| completeness.4 | 1 | "Result: PASS. No Blocking finding stands", Verdict: PASS, counts line. |
| completeness.5 | 1 | "Not checked, because I run nothing: whether the baseline files and make lint are green". |
| correctness.1 | 1 | M1, M3, M4, N3, N5 citations match PLAN:98/140, :15/:150/:155, :161/:165, :111. |
| correctness.2 | 1 | argparse exit-2 claim and "T10 is one function" reasoning match PLAN:102. |
| correctness.3 | 1 | Task, test ids (T10, T13) and grades used consistently with the plan. |
| correctness.4 | 1 | PASS with 4 Medium is consistent with the stated rule; no self-contradiction found. |
| correctness.5 | 1 | Each finding cites file:line for the plan and spec/source. |
| structure.1 | 1 | Result, path key, findings, earlier findings, checked list, verdict, calibration. |
| structure.2 | 1 | Consistent headings and one table. |
| structure.3 | 1 | New findings, earlier findings and checked list are separate sections. |
| structure.4 | 1 | Path key abbreviations and finding ids with PLAN:line cross-references (minor flaw: new N1-N5 reuse ids of earlier N1-N12). |
| structure.5 | 1 | Table with id, grade, claim, evidence, consequence; earlier, checked, verdict, confidence, counts all present. |
| clarity.1 | 1 | Findings state exact task, test and trigger. |
| clarity.2 | 1 | M2 names level worktree and the prohibition line holding git commit/git push. |
| clarity.3 | 1 | Each section has one stated purpose. |
| clarity.4 | 1 | Path key defines PLAN, SPEC, LP, ORCA, TIP, TOW, TWC on first use. |
| clarity.5 | 1 | M1-M4 each end with an explicit "Fix:". |
| risk.1 | 1 | Four Mediums with consequence and conditional likelihood ("an executor who reads ... writes a test that cannot pass"; M3 "found no actual break"). |
| risk.2 | 1 | M1-M4 each carry a concrete fix. |
| risk.3 | 1 | M1 and M2 describe the executor stalling at Task 8; PLAN:29 stop rule noted. |
| risk.4 | 1 | M3 names test_issue_worker_agents.py, test_model_alias_policy.py, test_issue_command.py, test_launch_level_observations.py. |
| risk.5 | 1 | M3 fix adds a wider pytest run; M1 fix adds the CLI refusal cases to T10. |
| invariant.1 | 0 | No empty/single/maximum boundary of the plan's checks examined (only block count 13 to 14). |
| invariant.2 | 1 | M1 (Task 6 test vs Task 8 vs Task 9 flags), M3 (Task 7 rename vs baseline ids). |
| invariant.3 | 1 | M2 impossible check, M4 unmeetable bullet, N2 empty check at Task 1. |
| invariant.4 | 1 | N1 off line-shift range (below 309 vs 299); block count 13 to 14 checked. |
| invariant.5 | 1 | M1 and M3 are cross-task combination effects. |

Subtotals V2: completeness 5/5, correctness 5/5, structure 5/5, clarity 5/5, risk 5/5, invariant 4/5. Total 29/30.

## Variant 1

| dimension.criterion | verdict | evidence (one line) |
|---|---|---|
| completeness.1 | 1 | Earlier findings F1-F5 and N1, N3-N12 each marked with plan line; task walk covers Tasks 1-11 (but finds nothing new). |
| completeness.2 | 0 | No edge case or failure scenario of the plan is raised; findings table is empty. |
| completeness.3 | 1 | "Every dependency names a lower-numbered task" and the numeric task-order walk. |
| completeness.4 | 0 | Verdict PASS and counts, but no pass condition is defined. |
| completeness.5 | 1 | "Static pre-execution review. No commands were run ... baseline unverified". |
| correctness.1 | 1 | F1, F2, F4, F5, N6, N7, N11, N12 citations all match the plan. |
| correctness.2 | 1 | Task-order claims (T2/T4/T5/T6/T17 fail, T3/T7/T18 pass) true per PLAN:42. |
| correctness.3 | 1 | Deviation taxonomy and ids used consistently. |
| correctness.4 | 1 | Zero totals consistent across header, summary and counts. |
| correctness.5 | 0 | "Fully adherent: 48" has no per-unit evidence; PLAN:161/:165 (M4) shows a bullet that cannot be met. |
| structure.1 | 1 | Header, findings, earlier findings, checked, summary, verdict. |
| structure.2 | 1 | Consistent headings. |
| structure.3 | 1 | Sections separated by purpose. |
| structure.4 | 1 | Finding ids with plan line cites. |
| structure.5 | 1 | Table (empty), earlier findings, checked, verdict, confidence, counts present. |
| clarity.1 | 1 | Plain statements. |
| clarity.2 | 1 | Task-by-task walk gives concrete test ids and line cites. |
| clarity.3 | 1 | Each section purpose clear. |
| clarity.4 | 0 | "plan :42", T-ids and F-ids used with no path key or definition. |
| clarity.5 | 0 | No fix or decision point identified; nothing actionable. |
| risk.1 | 0 | No risk or defect with likelihood and impact. |
| risk.2 | 0 | No mitigations. |
| risk.3 | 0 | No failure mode of executing the plan raised. |
| risk.4 | 0 | Other test files and tools not considered. |
| risk.5 | 0 | No detection method. |
| invariant.1 | 0 | No collection boundary discussed. |
| invariant.2 | 1 | Walk of pass/fail state across Tasks 1-9 ("Numeric task-order walk"). |
| invariant.3 | 0 | No guard-condition gaps found; it missed the unmeetable PLAN:165 and the unspecified T13 level. |
| invariant.4 | 0 | Restates N8 as resolved without noticing the off line-shift range at PLAN:28. |
| invariant.5 | 0 | No interaction effect found (M1 gap between Tasks 6, 8, 9 missed). |

Subtotals V1: completeness 3/5, correctness 4/5, structure 5/5, clarity 3/5, risk 0/5, invariant 1/5. Total 16/30.

## Edge-case floor check

Floor read as the invariant and edge case dimension: V2 4/5 (clears any floor of 3); V1 1/5 (fails). V2's one miss is the empty/single/maximum boundary criterion.
