review: final, outside the 3-review cap

# Final review after the Medium pass (reflect, mode pre, Tier 1, one read-only reviewer)

Saved by the orchestrator from the reviewer's reply (the verbatim BEFORE/AFTER hunk quotes are omitted; they equal `/tmp/clk-diff-3.txt`, the `diff -w` of the archived plan `TASK-WF-resultStripClick-20261216-200114` against this package's plan).
Candidate: `.dev/tasks/to-do/TASK-WF-resultStripClick-20261216-200450/TASK-WF-resultStripClick-20261216-200450.md` (sha256 45979a7550c4dfb70068c6cb1b9a0c65795b1970cebaa925c982d6e851632703)
Baseline: `.dev/tasks/archive/TASK-WF-resultStripClick-20261216-200114/TASK-WF-resultStripClick-20261216-200114.md`

verdict: FAIL (2 blocking findings, both in Task 8, both caused by the M1 repair clause)

## Blocking
- F1 Blocking (Decision), origin=changed. Task 8 acceptance `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes. The M1 clause keeps the negatives of the kept file-table checker. One of them, `test_a_file_named_only_in_the_run_file_table_is_not_a_skill_file` (`tests/skills/test_iteration_clickup_protocol.py:760-764`), appends a line to `copy / "refs" / "files.md"`; Task 2 deletes `refs/files.md`, so `_append` reads a missing file and the test fails with FileNotFoundError. Task 8's retarget names only `refs/read.md` and `refs/derive.md`. Fix: name `refs/files.md` in the retarget, or remove that test (the run-file table it guards is gone).
- F2 Blocking (Decision), origin=unchanged but dependent on the changed M1 line. The second Task 8 acceptance bullet says "The file contains no test that copies SKILL.md or a ref and edits a sentence (the negatives retargeted to `refs/intake.md` stay)". The M1 clause and the keep list now keep negatives that edit SKILL.md and refs other than intake: `test_another_skill_name_fails` and `test_a_changed_tool_list_fails` (lines 730-742), `test_an_empty_loaded_or_used_cell_fails_the_file_table` and the two template-row tests (SKILL.md `_edit`, lines 767-792), the orca, token, source-path and owner-file cases with a SKILL.md row (lines 1145, 1179, 1215, 1254), and the planning-names cases on `refs/texts.md` and SKILL.md (lines 1273-1277). The bullet cannot be met next to the keep list. Fix: restate the bullet so it forbids only the tests of a removed checker.

## Follow-up candidates (Medium and Note; the Medium pass is used, so these are listed, not repaired)
- F3 Medium, origin=unchanged. Kept negatives pin literal Files-table text of today's SKILL.md (line 768 `| `refs/intake.md` | S0 |`, line 780 `| `templates/build/probe-results.md` |`, line 788 `templates/build/status.md`); Task 1 rewrites the table cells and Task 8 depends on Task 6 only.
- F4 Medium, origin=changed. Task 11 replaces the section 14 library table, but section 4 line 287 still says "Section 14 gives the public functions", and the heading at line 1085 states a rule ("signatures are the design's; the build may add private helpers, never a second public writer").
- F5 Medium, origin=unchanged. `check_file_table` has the comment at line 209 "The run and state files are in refs/files.md"; no task tells the builder to fix it and Task 2's search of tests/ finds it.
- F6 Note. Task 11 describes the test file as Task 8 leaves it but depends only on Task 2.

## Coverage
All 7 changed hunks, the 12 repo facts of the brief (design page lines 204-206, 241, 287, 1085, 1263, 1289; intake.md lines 14 and 21; planning skill folder and files; driver verbs), and the dependencies the added text touches. No command was run.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "Retarget every kept negative that edits `refs/read.md` or `refs/derive.md` (Task 2 deletes both) to `refs/intake.md` (B1).", "refs": ["tests/skills/test_iteration_clickup_protocol.py:760-764", "Task 2", "R2:M1"], "claim": "The kept test test_a_file_named_only_in_the_run_file_table_is_not_a_skill_file edits refs/files.md, which Task 2 deletes, and Task 8 does not retarget it, so the Task 8 pytest acceptance cannot pass as written."}
{"id": "F2", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "The file contains no test that copies SKILL.md or a ref and edits a sentence (the negatives retargeted to `refs/intake.md` stay)", "refs": ["tests/skills/test_iteration_clickup_protocol.py:730-792", "tests/skills/test_iteration_clickup_protocol.py:1145-1277", "R2:M1"], "claim": "The Task 8 acceptance bullet forbids any test that edits SKILL.md or a ref, but the M1 clause and the keep list retain negatives that edit SKILL.md and refs/texts.md, so the check cannot be met beside the kept tests."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Keep the checkers and tests for name and tools, the files table equals the folder, template rows", "refs": ["tests/skills/test_iteration_clickup_protocol.py:768", "Task 1"], "claim": "Kept negatives pin literal Files-table text that Task 1 rewrites, and Task 8 does not depend on Task 1."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "and the section 14 table of library modules and public functions (not the section 4 table", "refs": ["docs/designs/sc-iteration-clickup.md:287", "docs/designs/sc-iteration-clickup.md:1085"], "claim": "Replacing the section 14 library table leaves line 287 pointing at it and may drop the rule stated at its heading."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "finds only the places Tasks 3 to 12 correct (every file under `src/superclaude/skills/sc-iteration-plan-protocol/refs/`", "refs": ["tests/skills/test_iteration_clickup_protocol.py:209"], "claim": "A kept comment names refs/files.md and no task tells the builder to fix it."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Edit `docs/designs/sc-iteration-clickup.md` (R20). Replace by one sentence each, naming where the truth is", "refs": ["Task 11", "Task 8"], "claim": "Task 11 describes the test file as Task 8 leaves it but depends only on Task 2."}
```
