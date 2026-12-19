---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-driverFixesVerif-20261217-074054
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Driver fixes after the second independent check of the iteration planning skill: B-1, M-1 and B-2

Source: ./source.md
Goal: A `live/plan-facts.tsv` made before the columns `pr_authors` and `branches` existed is no longer read as holding no authors and no branches (no false drift from `live`, no loss of authors and branches in a rebuild) (B-1), the `status` report no longer says "0 differences" while a drift is unanswered (M-1), and the design page no longer holds two false sentences in DV15 (B-2), each with a test that fails on the old code, on the branch of pull request 1429.

## Constraints

- Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. No new error code, hook, agent or template; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it, except a paired control: it is the one kind of new test that passes before and after the change, and the task's report names it as such. Tests live in `tests/skills/iteration_plan/` and `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.
- Do not push and do not touch GitHub: the session does that after the tasks.

## Phase 1: An older projection file is read for what it holds and no more

## Task 1: Name the added columns that a table file lacks (B-1, first part)

`src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py` reads a file whose header lacks columns of the schema's `added` list and fills the missing cells with an empty value, so a caller cannot tell "empty" from "the file did not have the column". Add `lacked(path, name=None)` in that module: it returns, in schema order, the columns of the schema's `added` list (from `data/tsv-schemas.json`, found as `read` finds it) that the header of the file lacks; it reads only the first line, and returns an empty list for a file that does not exist or has every column. In `scripts/lib/live.py`, add `lacked_columns(run)` returning `tables.lacked(run.p("live", "plan-facts.tsv"))` (next to `previous_projection`). Update the module docstring at the top of `tables.py`, which still says the header must equal the schema's columns, so that it names the `added` columns.

Add tests to `tests/skills/iteration_plan/test_tables.py`, next to the tests of the `added` list: `tables.lacked` returns `["pr_authors"]` for a `plan-facts.tsv` whose header lacks only that column, `["pr_authors", "branches"]` for one that lacks both, `["branches"]` for one that lacks only that one, an empty list for a file with the full header, and an empty list for a path that does not exist. Reproduce first on the old code and record that they fail.

Acceptance criteria:
- `tables.lacked` and `live.lacked_columns` exist and return the lacked `added` columns of a file as described (empty for a missing or a complete file); `tables.read` and `tables.write` are unchanged; the docstring of `tables.py` names the `added` columns.
- The new tests fail on the code before the change and pass after it; the existing tests of `tests/skills/iteration_plan/test_tables.py` still pass.

## Task 2: Keep what an old projection file does not hold (B-1, second part)

Depends on: Task 1

A `live/plan-facts.tsv` made before `pr_authors` and `branches` were added is read with those cells empty and the empty cells are taken as facts. In `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py`, `load_inputs` (its loop over the rows of `live/plan-facts.tsv`) removes the snapshot's authors of a key when the row's `pr_authors` is empty (`authors.pop`) and replaces the key's `branches` with the cell. In `scripts/lib/live.py`, `drift` compares the empty old cells with the real values of a fresh read, since both columns are in `DRIFT_COLUMNS`, so the first `live` after the upgrade reports a false drift (`E-ITER-LIVE-DRIFT`, then `E-ITER-LIVE-STALE` for `--require-fresh`). Fix it so:

- `selection.load_inputs` computes `lacked = tables.lacked(run.p("live", "plan-facts.tsv"))` once before the loop. For a live row, when `pr_authors` is in `lacked` it leaves the snapshot's authors of the key as they are (no overlay, no `pop`); when `branches` is in `lacked` it keeps the `branches` that the snapshot's `ongoing` row of the key holds (empty when it has none) and not the empty cell. With a full header nothing changes.
- `live.drift` takes a new parameter `skip` (a collection of column names, default empty): a column in `skip` is not compared. `_live` in `scripts/iterplan.py` and `live_text` in `scripts/lib/closeout.py` pass `skip=live.lacked_columns(run)`, computed before `live.write` rewrites the file (only the read of that old file skips; the next `live` compares everything).
- `live.write` fills, for the rows it keeps from the previous projection (keys that left the plan), the columns in `lacked` with the value that `live.snapshot_projection` holds for the key, so that the rewrite with the full header does not turn missing values into empty facts. `lacked` is computed before the file is written.

Add tests to `tests/skills/iteration_plan/test_ongoing_live.py` (fixtures `world`, `build_live_box`, `run_live`, `facts_rows`; build the box inside the test with `build_live_box(world, tmp_path, monkeypatch, capsys)` after putting an outside pull request in the world, for example `world.pulls["sample-org/web"] = [{**pr(40, "Fix", "Closes #13"), "user": {"login": "someone-outside"}}]` and `world.branches["sample-org/web"] = []`): run `live` once (exit 0, `drift=0`), cut `live/plan-facts.tsv` back to the old header (all columns except `pr_authors` and `branches`), write a branch name into the `branches` cell of WEB-13 in `ongoing.tsv`, then check (i) `selection.load_inputs` still gives `authors["WEB-13"] == ["someone-outside"]` and keeps that branch name in the `ongoing` row of WEB-13, (ii) `live` exits 0 with `drift=0` and `live --require-fresh` exits 0, (iii) the file now has the full header and WEB-13 has `pr_authors` `someone-outside`. A second test puts the pull request on WEB-12 and takes WEB-12 out of `plan/selection.tsv` before the second `live`: the kept row of WEB-12 then holds the snapshot's author and not an empty cell. A paired control in `tests/skills/iteration_plan/test_select.py` or the same file: a file with the full header and an empty `pr_authors` cell still removes the snapshot's authors (the existing test `test_a_rebuild_reads_the_live_pull_request_authors_and_drops_an_issue_with_outside_work` and its siblings keep passing). Reproduce first on the old code and record the false drift and the lost authors.

Acceptance criteria:
- A run over an old-header `live/plan-facts.tsv` that holds an outside pull request: `selection.load_inputs` keeps the snapshot's authors and branches, `live` and `live --require-fresh` exit 0 with no drift, the file is rewritten with the full header, and a kept row holds the snapshot's values; with a full header every behaviour is as before (callers `assignment.load_inputs`, `writeplan.load_inputs`, `workmap.load_inputs` and `selection.writer_candidates` keep working).
- The new tests fail on the code before the change and pass after it, except the paired control, which passes before and after and is named as such in the task's report; the tests of `test_ongoing_live.py`, `test_select.py` and `test_tables.py` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1731

## Task 3: Count the unanswered drift in the status report (M-1)

Depends on: Task 2

`live_text` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py` (called only by `status_text` in the same file) compares a fresh read with the projection and does not carry the earlier unanswered drift as `_live` in `scripts/iterplan.py` does, so after a drift `status` says "N stories read now; 0 differences from what the plan stands on" while `live --require-fresh` exits 4. In `live_text`, after the drift lines are computed (and after Task 2 has added `skip`), apply `live.with_unanswered(lines, live.unanswered_drift(run))` as `_live` does, so the count and the bullets include the unanswered lines (each marked as not yet answered).

Add a test to `tests/skills/iteration_plan/test_ongoing_live.py`: after a live read that found a drift (a board value changed, as in `test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check`), `closeout.live_text(run, cfg, facts, stamp)` (cfg from `iterplan.Ctx(args=None, run=run, session="s1").config()`, facts read from `facts.json` of the run) does not contain "0 differences", names the drifted story and holds "not yet answered"; with no drift it still says "0 differences". Reproduce first on the old code and record the failure.

Acceptance criteria:
- `closeout.live_text` includes the earlier unanswered drift lines in its count and bullets; with no unanswered drift the text is as before; `closeout.status_text` still builds the report.
- The new test fails on the code before the change and passes after it; the tests that call `status` or `closeout` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:408

## Phase 2: The design page tells what the code does

## Task 4: Remove two false sentences from DV15 of the design page (B-2)

`docs/designs/sc-iteration-plan.md` line 77 (DV15, the list of places where the code differs from the requirements) says "the `person` ruling (`ruling add` checks only that the person is active; its candidate check never runs)" and "the code reads the picked-up mark from `ongoing.tsv` only, not from the picked-up column of `live/plan-facts.tsv`". Both are false: `ruling add` runs the candidate check (`rulings._check_value` through `selection.writer_candidates`), and `selection.load_inputs` reads the picked-up mark of every row of `live/plan-facts.tsv`. Remove the whole person-ruling item (the text from `the `person` ruling (` to its closing parenthesis and the semicolon that separates it from the next item), and change the picked-up clause to say that a rebuild reads the picked-up mark of `live/plan-facts.tsv` for the stories the last live read covers and the one of `ongoing.tsv` for the rest. Change nothing else on the page: the other items of DV15, among them work-map checks 13 and 14, stay as they are.

Add a test to `tests/skills/test_iteration_plan_protocol.py` (it already holds `REPO_ROOT`): the page `docs/designs/sc-iteration-plan.md` no longer contains "its candidate check never runs" nor "from `ongoing.tsv` only", and the DV15 item holds the new picked-up wording. Reproduce first on the old text and record the failure.

Acceptance criteria:
- `docs/designs/sc-iteration-plan.md` line 77 has no person-ruling item and says that a rebuild reads the picked-up mark of `live/plan-facts.tsv` for the stories the last live read covers and the one of `ongoing.tsv` for the rest; the rest of the page is unchanged (`git diff` of the page shows only line 77).
- The new test fails on the old text and passes after the change; the tests of `tests/skills/test_iteration_plan_protocol.py` still pass.
