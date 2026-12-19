# Reflect report (pre-execution) for TASK-WF-followUpToMerged-20261130-025728

- Mode: pre (UC-1). Tier reached: 2 (forced by the sparse-labels rule: 14 inferred requirement rows against 0 labeled ones).
- Plan: /home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/tasks/to-do/TASK-WF-followUpToMerged-20261130-025728/TASK-WF-followUpToMerged-20261130-025728.md
- Source: /home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/tasks/to-do/TASK-WF-followUpToMerged-20261130-025728/source.md
- Coverage: union 13 of 14 requirement rows mapped (0.9286); the parsed-only number is null (no labeled IDs). The one unmapped row, INF-004 (update the reason lists in docs/designs/issue-watcher.md), is conditional in the source and the condition does not hold, so it is not counted as a defect (see M-02). Matrix: /home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/reflect/pre-followUpToMerged-20261130030500/reflection-card.md
- Calibrated confidence: 0.79 (blind calibration of the Tier 1 card only; the two reviewer cards were not calibrated).
- Adversarial merge: convergence 0.67, depth quick, no advocate rounds (see Limits).
- Evidence validator: ran; 3 claims dropped, 1 partly dropped, several qualified (listed under Limits). The drops are already applied below.

## What the plan gets right
The actor check goes after the advance-marker check and before `record.rearm` (cycle.py:1031-1038), so a refusal leaves the store untouched. A failed read becomes a skip with the read's reason through `_val` (cycle.py:877). The `rearmed_at` strict comparison is at cycle.py:934. The helper and test anchors the tasks name were spot-checked and exist. The predicate order (filter by project, newest wins, then User, not automated, approver) is correct. Task order is right.

## Blocking findings (1)
- **M-01 Task 2, Decision.** The plan's list of fields for the new Status events query leaves out the event-level `__typename`, but the plan has the parser reject a node of the wrong type. The existing approval query asks for it (github.py:137). The type check cannot be satisfied from the listed fields, so an implementer following the list would likely have every real read refused as `events_unreadable`, while the fake-world tests pass because they carry the key. Whether it fails depends on how the check is written, which the plan does not say. Fix: add `__typename` to the node selection in Task 2.

## Medium findings (4, follow-up candidates, not repaired)
- **M-02 Task 6.** Operator docs say a person's move re-arms with no approver rule (docs/designs/issue-watcher.md:15, docs/designs/issue-watcher-setup.md:181); Task 6 edits only the status-pipelines design note, so those two sentences become wrong. The source's own instruction (update the reason lists in docs/designs/issue-watcher.md "if they enumerate the reasons") is conditional, and that file does not list the `implement_*` reasons; its "59 names" count was already stale before this change.
- **M-03 Task 2.** Task 2 names only the argv dict in tests/issue_watch/test_github.py; the GraphQL-kind tuple at line 313 must also name the new query or `test_every_argv_carries_the_passed_repo_and_not_the_default` fails on the first run. The bad-repo builder list (lines 331-339) should name it too, for coverage.
- **M-04.** docs/designs/issue-watcher-status-pipelines.md:204 states the per-cycle read count without the new read, and the test helper `_approval_calls` (test_cycle.py:2437-2443) counts every call containing `timelineItems`, so the new read is counted as an approval read.
- **M-05.** A refused mover leaves the entry claimed, so each cycle likely repeats two reads for it; the design note does not say so. The effect on the call budget was not measured.

## Notes (5)
Task 1 says to keep a one-second-before test that does not exist; its rename instruction is vacuous; it says `rearmed[9]` where the tests use a local variable; `_ISSUE_KEYS` is a frozenset, so "key tuple" is loose wording; the two name lists in test_audit.py must stay in the same order (asserted at test_audit.py:230).

## Recommendation
Revise the plan for M-01 before `/sc:implement`: one added field in Task 2. Fold M-02 and M-03 into the same edit (one more Task 6 step and one more test list in Task 2); they are cheap and each saves a failing run or a stale doc.

## Limits (what this review did not do)
- No test or command was run; existing-suite success is unverified.
- The live field set of `ProjectV2ItemStatusChangedEvent` was not re-checked (the source says it was verified against issue 891).
- The adversarial step ran at depth quick with no advocate agents; the orchestrator resolved the one contradiction (M-01) by reading the code. Reviewer classes were sonnet and haiku only, one vendor; the calibrator ran on the session's default model. Diversity is degraded.
- Validator corrections applied: the "new reason words table" claim (issue-watcher.md:974-983) and the "source asks for a reason-list update" premise were dropped, so the old M-02 was re-graded from Blocking to Medium; the test_audit.py:38 order claim now cites line 230; the test_cycle.py:5805 citation was removed from N-01.
- Not checked by the validator: every other test and helper anchor named in the plan, and the M-05 budget effect.
