# Tier 1 card (reflect-reviewer, independent, read-only)

Spec: .dev/tasks/to-do/TASK-WF-driverFixesRound-20261217-063104/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-driverFixesRound-20261217-063104/TASK-WF-driverFixesRound-20261217-063104.md

## Findings

F1. Blocking (Decision). An old-shape header that is only partly old is still refused, so a run made between the `pr_authors` fix and this fix still raises `TablesError`.
- Evidence: plan lines 31 and 36 (Task 1) and plan line 43 (Task 2, the `added` list); source lines 17 and 25. `read` is to accept only the exact header `columns` minus all of `added`, and refuse everything else. After Task 2 the `added` list is `["pr_authors","branches"]`, so the only accepted old header has neither column.
- A `plan-facts.tsv` written by the current branch head (commit d232acee3 added `pr_authors`) has `pr_authors` but no `branches`. That header matches neither the full shape nor the exact old shape, so it is refused. The source says Task 2 adds `branches` to `added` "so an old file without it is still read" (source line 25); that promise fails for the most likely old file.
- The Task 1 test writes a header of "every column except `pr_authors`" (plan line 33). Once Task 2 puts `branches` in `columns`, that header is neither shape, so the Task 2 acceptance line "tests of test_select.py and test_tables.py still pass" (plan line 49) would fail.
- If corrected: `read` accepts a header equal to `columns` with any in-order subset of the `added` columns removed (missing added columns get an empty value); any other header is still refused. Task 1 acceptance criteria and tests add the case where the file has `pr_authors` and lacks `branches`, and the "neither shape" refusal test uses a header that matches no subset (an extra column or swapped order).

F2. Medium. `branches` joins the drift comparison and the plan does not say so: `live.py:33` derives `DRIFT_COLUMNS` from `FACT_COLUMNS` minus `evidence`, and `drift()` (live.py:149) compares each; `iterplan.py:1773` and `closeout.py:384` compare against `previous_projection`. After resuming from an old-shape file every key with a branch reports "branches was empty and is X" on the first `live`. Already so for `pr_authors`. The plan should state whether branch drift is intended.

F3. Medium. The plan sets `"branches": r["branches"]` unconditionally in the overlay (selection.py:425-434), so a row read from an old-shape file (branches empty only because the column was absent) overwrites the snapshot's `ongoing.tsv` branches for that key. The existing `pr_authors` code (selection.py:435-439) behaves the same way, so it is consistent.

F4. Note. The plan does not show how the Task 1 select test builds its inputs: `facts_world` (test_select.py:687-753) returns decisions, not the `Inputs`; call `facts_world(box)`, write the file by hand, then `selection.load_inputs` with the same facts dict and `iterplan_config(box)`, then `live.write(...)` as test_select.py:850-856 does.

## What was checked

Source coverage (tasks 1 to 3 and Constraints), the cited code of tables.py (read 63-86, write, check_row, schema), live.py (FACT_COLUMNS 19-32, projection 62-106, snapshot_projection, read 260, previous_projection 409, docstring 3-5), selection.py (load_inputs 391, overlay 414-439, evidence_logins 59-69, rule 7 at 218-228, _read 328, writer_candidates 151-166), assignment.py (load_inputs 373-406, excluded_by line 82), vocabulary.json:140, iterplan.py:426 and :1731, mapcheck.py:273 and 289. No other code or test iterates the schema keys or compares `columns` with FACT_COLUMNS, so an `added` key is harmless; all real readers of plan-facts.tsv go through tables.read; no doc describes the schema keys, so adding nothing is right. Task 3 extraction keeps `assignment.load_inputs` behaviour; helpers `_stories`, `_edit_team`, `_person`, `_refused_for_the_candidates` fit; same-owner.tsv columns key_a, key_b, evidence match. Plan format: no checkbox or numbered lines, no verification-only task.

Verdict: FAIL (one Blocking finding, F1, Decision).
