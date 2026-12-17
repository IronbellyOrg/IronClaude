---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-driverFixesRound-20261217-063512
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Driver fixes round 3 of the iteration planning skill: O-3, O-4 and O-5

Source: ./source.md
Goal: An older run folder whose `live/plan-facts.tsv` lacks a later column is still read (O-4), a rebuild sees a branch that appeared after the snapshot (O-3), and `ruling add` applies the shared-scope exclusion of the light profile (O-5), each with a test that fails on the old code, on the branch of pull request 1429.

## Constraints

- Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the three tasks name. No new error code, hook, agent or template; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it. Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
- Do not push and do not touch GitHub: the session does that after the tasks.

## Phase 1: The projection file is read in every shape and carries the branches

## Task 1: Read a table file that lacks the columns added later (O-4)

`read` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py` refuses a file whose header differs from its schema in `data/tsv-schemas.json`. `live/plan-facts.tsv` gained the column `pr_authors` in an earlier fix, so a run folder written before it makes `selection.load_inputs`, `selection.open_blocker_pairs` and `live.previous_projection` raise `TablesError` on resume. Let a schema entry carry `"added": [<column>, ...]`, the columns added after the first builds, in the order they sit in `columns`. In `read`, accept a header that equals `columns` with any subset of the `added` columns removed, the remaining columns in their order; every row gets each missing added column with an empty value; any other header (an extra column, a swapped order, a missing column that is not in `added`) is refused with the same error as now (F1). `write` does not change, so the next write of the file (the next `live`) writes the full header. Give the entry of `plan-facts.tsv` in `data/tsv-schemas.json` the key `"added": ["pr_authors"]`. Search `data/` and `refs/` for a description of the schema file's keys (the word `closed` next to `columns`); document `added` there only if such a description exists.

Add tests: in `tests/skills/iteration_plan/test_tables.py`, a `plan-facts.tsv` written with every added column missing reads with those columns empty on every row; a file with `pr_authors` present and the later added column absent also reads (F1: this is the header of a run made by the current branch head once Task 2 has added `branches`, so the case is written with the header text built from `columns` minus the added column `branches`, and Task 1 itself may build it by removing a column that is in `added`); and a file with a header that matches no subset (an extra column, or two columns swapped) is still refused; in `tests/skills/iteration_plan/test_select.py`, `selection.load_inputs` on a run whose `live/plan-facts.tsv` has the old header returns inputs, and `live.write` then rewrites the file with the full header (use `facts_world` and `fact` of that file; write the old-header text by hand). Reproduce first: run them on the old code and record that they fail with `TablesError`.

Acceptance criteria:
- `tables.read` accepts a header that equals `columns` with any subset of the `added` columns removed, in order, and still refuses any other header (F1); `data/tsv-schemas.json` has `"added": ["pr_authors"]` for `plan-facts.tsv`; `tables.write` is unchanged.
- The new tests fail on the code before the change with `TablesError` and pass after it; the existing tests of `tests/skills/iteration_plan/test_tables.py` and `test_select.py` still pass.

## Task 2: Keep the matching branches in the live projection and use them in a rebuild (O-3)

Depends on: Task 1

`live.projection` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py` keeps the pull requests and their authors of each key but not its matching branch names, and `selection.load_inputs` (`scripts/lib/selection.py`) overlays the work-in-progress evidence of each key from `live/plan-facts.tsv` without a `branches` value, so an unassigned issue that gains a branch such as `stranger/wk1-fix` after the snapshot stays `in/ready` instead of `out/held-outside-team` (rule 7 reads the text before the first `/` of each branch through `selection.evidence_logins`). Add the column `branches` to `live.FACT_COLUMNS` after `pr_authors`, to the columns of `plan-facts.tsv` in `data/tsv-schemas.json` and to its `added` list (so a file made before it is still read, and a file with `pr_authors` and without `branches` is read (F1)), fill it in `live.projection` from `og.get("branches", "")`, and set `"branches": r["branches"]` in the overlaid `ongoing` row of each live row in `selection.load_inputs`. Update the docstring at the top of `live.py` that lists the projection columns. The callers of `live.projection` are `live.snapshot_projection` (reads `ongoing.tsv`, which has `branches`) and `live.read`.

Add tests to `tests/skills/iteration_plan/test_select.py`, next to `test_a_rebuild_reads_the_live_pull_request_authors_and_drops_an_issue_with_outside_work`: a live row with no assignee, `picked_up` yes, evidence `branch` and `branches` `stranger/wk1-fix` gives `out/held-outside-team`; the same row with a branch whose first part is the login of a person of the team does not hold the issue; and `live.projection` called with an `ongoing` row that has `branches` returns it in the row. Reproduce first on the old code and record the failures.

Acceptance criteria:
- `live.FACT_COLUMNS`, the columns of `plan-facts.tsv` and its `added` list hold `branches` after `pr_authors`; a file with `pr_authors` and without `branches` is read (F1); `live.projection` fills it; `selection.load_inputs` overlays it; the schema file stays valid JSON.
- The new tests fail on the code before the change and pass after it; the tests of `test_ongoing_live.py`, `test_select.py` and `test_tables.py` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1731

## Phase 2: A person ruling follows the shared-scope rule of assignment

## Task 3: Give the ruling candidate check the shared scope of the plan (O-5)

`selection.writer_candidates` (`src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py`) builds `assignment.Inputs(sel=inp, selected=[], shared_scope=set(), assignees={})`, so the light-profile exclusion `shared-scope` (a light person is never given a story that sits in a merge-scope or same-owner pair, `assignment.excluded_by`) never applies to a `person` ruling that `ruling add` checks. In `scripts/lib/assignment.py`, move the computation of the shared scope out of `load_inputs` into one function, for example `shared_scope_of(run)`, that returns the same-owner pairs and the set of keys of the same-owner pairs and of the `merge-scope` rows of `plan/overlaps.tsv`, reading the files with `selection._read` as `load_inputs` does now (empty when the files are absent); `load_inputs` calls it and behaves as before. In `writer_candidates`, call it and pass its set as `shared_scope` (`assignment` is already imported there inside the function). `mapcheck.map_13` and `map_14` are not changed. The only caller of `writer_candidates` is `ruling_context` (`scripts/iterplan.py:426`).

Add tests to `tests/skills/iteration_plan/test_rulings.py`, with the helpers already there (`_stories`, `_edit_team`, `_person`, `_refused_for_the_candidates`; the sample team lists only `dependency` in `light_profile.exclude`, so add `shared-scope` to it with `_edit_team`): with a `plan/same-owner.tsv` (columns `key_a`, `key_b`, `evidence`) naming WEB-12 and WEB-13, `ruling add --kind person --key WEB-12 --value lou` (lou is light, the story is size S, `needs` none) is refused with `E-ITER-RULING-INVALID` and `outside the light profile` in the message and no row is written; the same command with no pair file is accepted (paired). Reproduce first on the old code and record that the refused case is accepted there.

Acceptance criteria:
- `assignment.load_inputs` and `selection.writer_candidates` both read the shared scope from the one new function in `scripts/lib/assignment.py`; `assignment.load_inputs` gives the same inputs as before.
- The refusal test fails on the code before the change (the ruling is accepted) and passes after it, with `E-ITER-RULING-INVALID`, `outside the light profile` in the message and no row written; the paired case is accepted; the tests of `test_assign.py` and `test_rulings.py` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:426
