review: 2 of 3

<!-- Saved by the orchestrator from the reply of the reflect-reviewer agent (re-reviewer t5a-1, model class sonnet, pin claude-sonnet-5-5). Brief: brief.md in this folder. Diff: diff-w.txt in this folder. -->

## Step 1: evidence block

Source: `.dev/reflect/rereview-TASK-WF-designSpecRegen1-20261213-082215-1/diff-w.txt`, 21 lines, five hunks. The long Task 2 and Task 21 lines are identical before and after except for the part marked "difference".

BEFORE (baseline):
- `slug: TASK-WF-designSpecRegen1-20261213-071027` (baseline line 6)
- Task 2 "File:" paragraph (line 55), ending "... (the `ValueError` of `route()` must be converted by `_cmd_route`). The contract-free example uses `--fix-cycles 0`."
- Task 6 acceptance bullet, line 109: "- The package-validation and chain-count tests of task 2 pass: every refusal case gives its code, a contract-free fresh package and a slug-free placed contract are accepted, and the chain count never defaults to zero on a missing ancestor."
- Task 6 acceptance bullet, line 110: "- The old-package case (a finished package with `regenerations: 3` and `remediation_route: regenerate`) counts 0 and reads as not first."
- Task 8 acceptance bullet, line 137: "- `uv run pytest tests/skills/test_workflow_remediation.py -q -k "test_route or cli or reader or package"` passes, and `cmp` reports the plugin twin equal."
- Task 19 acceptance bullet, line 287: "- Every other copy of the old wording named in source section 5 and MR section 5.3 has a recorded disposition in `./artifacts/pr-notes.md` (task 21): changed (tasks 11 to 17) or left alone with its reason (`document_review_loop_prompts.md` line 54, `pragmatic-helper.md`, the sweep fixture)."
- Task 21 "Files:" paragraph (line 310), saying "(changed in which task, or left alone with its reason: ...)".

AFTER (candidate):
- `slug: TASK-WF-designSpecRegen1-20261213-082215` (candidate line 6)
- Task 2 "File:" paragraph (candidate line 55), with the added sentence "Every CLI test of this task, the no-write and inconsistent-state tests included, is named with the prefix `test_cli_`."
- Task 8 acceptance bullet (candidate line 135): "- `uv run pytest tests/skills/test_workflow_remediation.py -q -k "test_route or test_cli"` passes (a name-prefix filter: the `test_remediation_ref_*` pins stay red until tasks 11 and 12 and are not selected), and `cmp` reports the plugin twin equal."
- Task 21 "Files:" paragraph (candidate line 307), saying "(changed in one of tasks 11 to 17, or in task 19 for `docs/designs/surgical-remediation.md` and `docs/developer-guide/review-severity-rule.md`, or left alone with its reason: ...)".
- The diff lists no added line for the Task 6 and Task 19 deletions.

Self-check: in the baseline the BEFORE lines were found (lines 137, 110, 287, 6); in the candidate none of them was found; the AFTER lines are at candidate lines 6, 55, 135 and 307. Roles are not swapped.

## Prior blocking findings

- F1: resolved. Task 6's acceptance is now only the `cmp` bullet (candidate lines 108-109). Task 8 still requires the CLI, no-write and inconsistent-state tests of task 2, "including the old-package case with `regenerations: 3`" (candidate line 134). The `-k "test_route or test_cli"` run selects task 2's package-validation and chain-count tests, because task 2 now names every CLI test with the `test_cli_` prefix (candidate line 55). Task 8 wires `--package` and `--fix-cycles`.
- F2: resolved. Task 19's acceptance (candidate lines 282-284) no longer mentions `./artifacts/pr-notes.md`. Task 21 writes the file, lists the dispositions, and its last bullet still reads "`./artifacts/pr-notes.md` exists and holds every item listed above" (candidate line 313). Task 21 depends on Task 19, so the clause that names task 19 refers only to earlier work.
- F3: resolved. The `-k "test_route or test_cli"` filter selects, checked with Grep on `^def test_` in tests/skills/test_workflow_remediation.py:
  - existing `test_route*` and `test_cli_*` tests: route tests at lines 47, 52, 112, 121, 127 (rewritten by task 1, green after task 7); `test_cli_*` at lines 132, 147, 159, 165, 182 (rewritten by task 2, green after task 8); `test_cli_mark_accepts_review_digest_flag` (line 800) and `test_cli_reserve_prepare_archive_flow` (line 874), which exercise code the plan does not change;
  - not selected: the pin `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` (line 1158), the other `test_remediation_ref_*` pins (lines 1091, 1100, 1113), `test_the_link_calls_of_a_regenerate_chain_reach_the_cap` (line 1172) and every `test_place_*` and `test_medium_ids_*` name;
  - new test names `test_remediation_ref_rows_match_route` and `test_place_medium_route_writes_route_and_marker` do not contain `test_route` as a substring, so they are not selected.

## New findings

None blocking. Two notes, neither changes the verdict:

- Note, origin=changed, task 6 (candidate lines 108-109). Task 6's own acceptance is now only `cmp`. The validator and chain-counter checks are covered only through task 8's `test_cli_*` bullet. A thin intermediate check, not a missing deliverable, because task 8 requires those tests.
- Note, origin=changed, task 21 (candidate line 307). The clause "changed ... in task 19" overstates what task 19 does (it only adds a dated note or paragraph and rewrites no existing row, candidate lines 280-283). Wording only.

The reviewer could not tell from the text whether the `test_cli_route_derives_the_cycle_count` fixture builds a `medium` link with `place --route medium` (task 9, after task 8). Task 2 describes hand-built contracts, so this is treated as a fixture detail and not a defect.

## Coverage

The reviewer read the candidate in full and the diff-w file, Grepped the baseline to confirm the BEFORE lines, listed every `def test_` in test_workflow_remediation.py to check which names the changed filter selects, checked the task 1 to 4 names against it, and checked the deleted Task 6 and Task 19 bullets against what Tasks 8 and 21 still cover.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v2
```
