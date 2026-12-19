review: 3 of 3

# Third re-review of the repaired Task 8 (reflect, mode pre, Tier 1, one read-only reviewer)

Saved by the orchestrator from the reviewer's reply (verbatim BEFORE/AFTER hunk quotes omitted; they equal `/tmp/clk-diff-4.txt`, the `diff -w` of the archived plan `TASK-WF-resultStripClick-20261216-200450` against this package's plan).
Candidate: `.dev/tasks/to-do/TASK-WF-resultStripClick-20261216-201033/TASK-WF-resultStripClick-20261216-201033.md` (sha256 1722ec267c323099a28e7b9658dede78b27ec75252b29fbcc0e259ce01187785)
Prior: `.dev/tasks/archive/TASK-WF-resultStripClick-20261216-200450/artifacts/final-review-REPORT.md`

verdict: FAIL (1 blocking finding, N1). Prior F1 and F2 are resolved. This was review 3 of 3, so the loop ends here and escalates.

## Prior blocking findings
- F1: resolved. The Task 8 body removes `test_a_file_named_only_in_the_run_file_table_is_not_a_skill_file` by name.
- F2: resolved. The body and the second acceptance bullet agree: the SKILL.md-editing negatives of the name and tools, files table and template rows checkers go; the scanner and template negatives stay.

## Blocking
- N1 Blocking (Decision), origin=unchanged but inside the changed Task 8 line 114, newly found in this round. Affected action: Task 8 acceptance `uv run pytest tests/skills/test_iteration_clickup_protocol.py -q` passes. The Retarget sentence says "every kept negative that edits `refs/read.md` or `refs/derive.md`". Three kept tests are positives (they pass instead of raising) and each appends to `refs/read.md`: `test_a_variable_repo_argument_passes_the_no_literal_check` (`tests/skills/test_iteration_clickup_protocol.py:1136-1138`), `test_the_word_orca_in_prose_is_not_a_command` (`:1155-1157`), `test_a_refusal_and_a_ref_to_read_pass_the_owner_file_check` (`:1226-1229`). No removal clause matches them. Task 2 deletes `refs/read.md`, `_append` calls `_text(path)` (`:144-145`, `:690-691`), so each fails with FileNotFoundError and the Task 8 acceptance cannot pass as written. One-line correction: change "every kept negative that edits" to "every kept test that edits" (or name the three positive tests).

## Follow-up candidates (Medium and Note; never blocking)
- N2 Medium, origin=changed. The F2 clause says the negatives of name and tools, files table and template rows "edit SKILL.md"; three of them do not (`test_an_unlisted_file_fails_the_file_table` 748, `test_a_listed_file_that_is_gone_fails_the_file_table` 754, `test_a_template_file_that_is_gone_fails_the_template_rows` 795), and the same line still says R22 removes only the tests of a removed checker. Nothing fails either way.
- N3 Note. The text does not say whether the negatives of the kept half of `check_error_codes` (898-952, 973) stay; either choice passes.
- N4 Medium. `source.md` R22 removes "every copy-and-break test of SKILL.md or a ref" but the plan keeps the scanner negatives by the earlier R2:M1 decision; no check fails.
- F3 to F6 of the previous report are unchanged and not rechecked.

## Coverage
All 3 diff hunks and the prior blockers F1 and F2; the real test file at lines 140-150 and 660-1331 and a grep of every `refs/` use; candidate Tasks 1 to 8; `source.md` R22. No command was run.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "Retarget every kept negative that edits `refs/read.md` or `refs/derive.md` (Task 2 deletes both) to `refs/intake.md` (B1).", "refs": ["tests/skills/test_iteration_clickup_protocol.py:1136-1138", "tests/skills/test_iteration_clickup_protocol.py:1155-1157", "tests/skills/test_iteration_clickup_protocol.py:1226-1229", "tests/skills/test_iteration_clickup_protocol.py:144-145", "Task 2"], "claim": "Three kept positive tests append to refs/read.md, which Task 2 deletes, and the retarget names only kept negatives, so they fail with FileNotFoundError and the Task 8 pytest acceptance cannot pass as written."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "except that the negatives of the name and tools, files table and template rows checkers (they edit SKILL.md) are removed (F2)", "refs": ["tests/skills/test_iteration_clickup_protocol.py:748", "tests/skills/test_iteration_clickup_protocol.py:754", "tests/skills/test_iteration_clickup_protocol.py:795"], "claim": "Three of the removed negatives do not edit SKILL.md, and the same line still says R22 removes only the tests of a removed checker."}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the refs/errors.md half of `check_error_codes` (keep the matrix against data both ways, no duplicate code, and no code outside the table in prose or templates)", "refs": ["tests/skills/test_iteration_clickup_protocol.py:898-952"], "claim": "The text does not say whether the negatives of the kept half of check_error_codes stay or go."}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "negatives of the kept scanner and template checkers stay", "refs": ["source.md:73"], "claim": "The spec removes every copy-and-break test of SKILL.md or a ref, while the plan keeps the scanner negatives; no check fails."}
```
