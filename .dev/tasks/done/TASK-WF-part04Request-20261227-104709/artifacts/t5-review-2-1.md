**Earlier blocking findings**

- F1.1 resolved. The third decision entry now says a case counts only when the reader answers `yes` (`.dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md:102`). The code does the same (`.dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py:146-148`).
- F1.2 resolved. The limit now says no catch or clean-case label is asked, but an `unproven` finding on a planted security case still needs its label (`LEFT-OUT-RULES.md:115`). This matches `ftd/robustness.py:136-148`.
- F1.3 resolved. The text now says "a label whose finding id names two claims" (`LEFT-OUT-RULES.md:101`), which matches `ftd/catch.py:54-57`.
- F1.4 open. The saved run grew from 18 to 55 checks, but some statements still have no check (script `/tmp/ic1671/impl6/doc_checks.py`):
  - **Record formats:** no check for "`count` and `verdict` do not check record formats" (`LEFT-OUT-RULES.md:113`).
  - **B-today numbers:** no check for "The B-today numbers are not computed yet" (`LEFT-OUT-RULES.md:115`).
  - **Stand-in for a timed-out call** (`LEFT-OUT-RULES.md:104`): only the "served by the requested model" condition is exercised (script lines 60-63). "Largest", "same arm and step", "in a scored row", "did not time out" and "has all four counters" are not.
  - **Pass-rule numbers being data** (`LEFT-OUT-RULES.md:107`): the check never changes a number, so it would also pass if the numbers were fixed in the code (script line 82).
  - **Which file holds the run:** the acceptance criterion names `./artifacts/t5-doc-checks.md`, but that file still holds the old 18-check run (`artifacts/t5-doc-checks.md:8-25`). The 55-check run is in `artifacts/t5-doc-checks-2.md`.

I read the unchecked statements against the code and found none of them false. The gap is in the required evidence, not in the rules text.

**Acceptance criteria**

- T5.AC1 met. The test rejects a copy with `import os`, a copy that calls `formats.read_records`, and a copy with a model name added (`.dev/eval-workspaces/exp-find-then-disprove/tests/test_score_purity.py:99-109`).
- T5.AC2 unmet (F1.4). The README does name each new file (`.dev/eval-workspaces/exp-find-then-disprove/README.md:35-43`).
- T5.AC3 met. All five files hold a run or the quoted message (`.dev/tasks/to-do/TASK-WF-part04Request-20261227-104709/artifacts/t5-make-test.md:5`). The sync check failed with exit code 2 and is recorded as a failure (`artifacts/t5-verify-sync.md:2-3`).
- T5.AC4 met. The file records 1167 added, 0 deleted, 1167 total against a limit of 1500, plus the scope check (`artifacts/t5-counts.md:16-23`).
- T5.AC5 met. The saved run of the new test file fails (`artifacts/t5-red.md:2-18`).

**New findings:** none.

I ran nothing. I relied on the saved run outputs and on reading the code and the check script.
