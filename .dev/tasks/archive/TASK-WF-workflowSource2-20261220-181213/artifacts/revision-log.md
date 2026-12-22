# Revision 1 log

- old package: TASK-WF-workflowSource2-20261220-171408
- new package: TASK-WF-workflowSource2-20261220-181213
- old plan sha256: 44a0c4f50521f740821650c636b3b400b13a38511b3824703b4ce5e1300c803a
- review report: .dev/reflect/pre-workflowSource2-20261220171904/REPORT.md
- finding_counts: {"blocking": 7, "label_high": 7, "medium": 6, "note": 4}

## Fix map

# Fix map (workflow-reviser, pass_kind: blocking, review .dev/reflect/pre-workflowSource2-20261220171904/REPORT.md)

Net change: about +1,422 bytes (1,532 added, 110 deleted), hand-counted by the reviser (no shell): D-001 +124/-54; D-002 +4/-0; D-003 +162/-0; D-004 +277/-4; D-005 +293/-28; D-006 +598/-24; D-007 +74/-0. Measured file size after: 39,907 bytes (before: 38,485).

Coordinator checks: the sha256 of the original plan and of the review report are unchanged; the checkout content digest changed only because the coordinator appended one status line to `.dev/issues/1479/worker-status.md` at 18:12:46 UTC, after recording the digest at 18:12:30 (a `find -newermt '2026-12-20 18:12:30'` over the checkout, `.git` and `.venv` excluded, lists only that file); the fixmap ids equal the brief's ids D-001 to D-007 with no extra, missing or duplicate id.

## Fix map

```fixmap-v1
{"id": "D-001", "action": "applied", "reason": "Task 4 clause on the G01 presence loop now puts `scripts/live-session.sh` before `scripts/record.sh`, so the loop still ends `scripts/record.sh scripts/build-template.sh` as the test at line 1770 asserts."}
{"id": "D-002", "action": "applied", "reason": "Task 8 first acceptance grep is now anchored as `\\[PERSON\\]`, so `~/.claude/PERSONAS.md` on G01 line 28 no longer matches."}
{"id": "D-003", "action": "applied", "reason": "Task 9 'Update line 17 and line 171' sentence now also drops 'or is a person's step' from line 5 and the closing sentence of line 305."}
{"id": "D-004", "action": "applied", "reason": "Task 5 pin delete list now also deletes the assert at lines 1048-1051 of `test_skill_md_and_run_md_carry_the_same_once_per_cycle_rule` and keeps its two phrase pins."}
{"id": "D-005", "action": "applied", "reason": "Task 4 `common.sh` loading clause now keeps only `usage_error` (exit 2, not a verb result), has the script read its own flags in a short loop with `--shell` taking no value, and print its own `LIVE refuse <token>: <text>` line."}
{"id": "D-006", "action": "applied", "reason": "Task 6 gains a bullet running one `check` per reused block (G01 Step 5, G02 Step 3, G04 Step 3, G17 Step 4) after every `ready` with the real HOME and never inside `run-test.sh`, and the Task 12 G01 bullet now makes `/tmp/d05` that way and checks `real.cksum` has 5 lines before Step 8."}
{"id": "D-007", "action": "applied", "reason": "Task 12 second acceptance bullet now reads `LIVE idle` after each `send` except the `/exit` `send` of G01 Step 8, which ends `LIVE exited`."}
```
