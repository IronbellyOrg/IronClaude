---
card: tier-1 reflection card (UC-1, pre-execution), second plan for issue 1452
hypothesis_source: inline-orchestrator (coverage by script plus reading)
spec: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md
tasklist: .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/TASK-WF-remediationSourc-20261218-202752.md
self_reported_confidence: 0.82
---

# Verdict

This plan replaces one that a Tier 2 review failed on two Blocking findings (the reply test that cannot pass at sweep level, and the missing pull request description duties). Both are addressed in the text. The review feedback section of the source (source.md lines 59 to 86) asks for twelve Medium fixes; the matrix below maps 26 of 30 requirement rows to a task, and the four unmatched rows are carried by the Constraints or by task text that the containment rule scores below 0.6. No requirement is contradicted. Two clarity problems remain in Task 5 and in the size estimate.

# Coverage (spec has no labeled IDs: parsed 0, inferred 30; full matrix in artifacts/coverage-matrix.json)

- Matched by containment (ratio >= 0.6): 26 of 30, coverage_pct_union 0.8667, S_dev_density 0.1333.
- Unmatched: INF-004 (source.md line 36, new tests carry the word stale; the plan names the tests by id instead and says why, plan line 25), INF-017 (source.md line 66, the pull request description duties; carried by the Constraints bullet at plan line 26, which the matcher does not read because it only compares task items), INF-023 and INF-024 (source.md lines 75 and 76, the two `shortcut:` comments; carried in Task 1 and Task 5 text at plan lines 32 and 121, below the 0.6 ratio).
- Review feedback rows M1, M2, M3 to M14 map as: M1 Task 1 (plan lines 30 to 52) and Constraints (plan line 21); M2 and M3 Constraints (plan lines 24 to 26); M4 and M5 the closing acceptance of Task 4 (plan lines 112 and 113) and Task 1's run command (plan line 52); M6 and M14 Task 4 tests (plan lines 98 to 104); M7 Task 5's fourth test (plan line 127); M8 and M9 the two `shortcut:` comments; M10 `_marker_key` (plan line 32); M11 `_is_expired` and `expired_rows` (plan line 92); M12 the test ids; M13 Task 1 tests (plan lines 42 and 43).

# Findings

F1 (Medium) Task 5 reuses Task 1's key helper, but `_marker_key(ask)` takes an ask and the cursor `pending` view of Task 5 is a dict that holds the raw question text (src/superclaude/cli/asks/decision_ingest.py:820). `_block_text` needs only `ask.question` (src/superclaude/cli/sweep/asks.py:153 to 157). Task 5 leaves the signature to the implementer ("read `_block_text` ... to see what the helper needs", plan line 121), so Task 1 and Task 5 can disagree on it. Fix: define `_marker_key(question)` over the question text in Task 1.

F2 (Note) The expected diff size "460 to 530 lines" (plan line 23) has no recorded basis; the source's own estimate is 410 to 470 (source.md line 9) before the new tests. The size rule does not depend on it because Task 4 counts the real diff.

F3 (Note) The Task 4 test "test_stale_transcript_row_is_skipped_when_the_sweep_names_it_as_orca" (plan line 100) does not say which ids it builds; the Task 4 text (plan line 92) gives the rule (a row stored as `transcript:S` while the payload names it `orca:D` with an ask id `ask1:S:...`).

F4 (Note) Task 4's closing acceptance counts the diff "against the integration branch" (plan line 112) without naming the ref; the repository's pull request base is `origin/integration`.

F5 (Medium, unverified lead from the calibrator) The merge keeps the earliest copy, so the surviving ask keeps that copy's `record_ts` and `moved_on`. The report ages an ask from `record_ts` (src/superclaude/cli/sweep/report.py:345 to 350) and `_marker_asks` sets `moved_on` true for every copy that has a later assistant record (src/superclaude/cli/sweep/asks.py:110). The plan does not name this change of reading and no test asserts it beyond `moved_on` true in the five-copy case.

F6 (Note, from the calibrator) A merged-away later copy that was already stored as a row closes as `reply_observed` on the next complete scan (src/superclaude/cli/asks/store.py:229 to 241). The plan lists this as a pull request description limit (plan line 26) but no task test covers it.

# Checked and found consistent

- `_block_text`, `ask_format.check(text, source=...)` and the `is_copy` filter exist where the plan says (src/superclaude/cli/sweep/asks.py:153, src/superclaude/cli/sweep/ask_format.py:488, src/superclaude/cli/sweep/asks.py:723 to 728).
- `ask_format.parse` reads a key line only at column 0 (src/superclaude/cli/sweep/ask_format.py:210), so the check part of the merge key is needed to keep an indentation-only repair apart.
- `tests/asks` holds three older tests whose names contain "stale" (tests/asks/test_decision_matching.py:296 and :1191, tests/asks/test_decision_rollup.py:902), as plan line 25 says.
- Task order and `Depends on` lines point to lower tasks only; every task has acceptance criteria; four phases, within the standard cap.

# Gaps in grounding

- The test names and helpers in tests/sweep and tests/asks that the plan quotes by line (for example tests/sweep/test_asks.py:1609, 1397, 612) were verified in the first run's review; the new test ids are not checked against the repository.
