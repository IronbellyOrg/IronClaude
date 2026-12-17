# Driver fixes after the second independent check of the iteration planning skill: B-1, B-2 and M-1

Worktree `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2`, branch `clayphi/iteration-plan-build-i2` (pull request 1429 on `IronbellyOrg/IronClaude`, base `integration`). Order from the coordinator: the second independent check (`/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-driver-fixes-2.md`, sections 5 and 7) failed on two blocking items and one medium item. This is verification fix cycle 2 of 3: bug fixes, not bot review cycles. Each fix needs a test that FAILS on the old code.

The skill is `src/superclaude/skills/sc-iteration-plan-protocol/` (driver `scripts/iterplan.py`, modules `scripts/lib/*.py`, data `data/*.json`). Tests are in `tests/skills/iteration_plan/` and `tests/skills/`. Run Python only with `uv run`. Edit under `src/` (the design page is under `docs/`), then run `make sync-dev`; never stage anything under `.claude/`. No new error code, hook, agent or template. No em dash and no en dash anywhere (code, comments, docs, tests). Do not push and do not touch GitHub: the session pushes once, after the tasks.

## Constraints

- Change only what the three tasks below name. No new error code; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing; a test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Each task changes files and runs its own tests. After the last task (the session does it, not a task of its own): `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on the changed files, and the folders `tests/skills/iteration_plan`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py` must be green.

## Task 1. B-1: an old `live/plan-facts.tsv` must not be read as holding no pull request authors and no branches

Defect: a `live/plan-facts.tsv` made before the columns `pr_authors` and `branches` existed is read (`tables.read`, schema key `added`) with those cells empty, and the empty cells are taken as facts. (a) `selection.load_inputs` (`scripts/lib/selection.py`, the loop over `_read(run, "live", "plan-facts.tsv")`) removes the authors of the first snapshot when the row's `pr_authors` is empty (`authors.pop`) and replaces the key's `branches` with the empty cell, so a rebuild no longer holds back an issue whose only evidence is a pull request or a branch of someone outside the team. (b) `live.drift` (`scripts/lib/live.py`) compares the empty old cells with the real values of a fresh read, so the first `live` after the upgrade reports a false drift (`E-ITER-LIVE-DRIFT`, then `E-ITER-LIVE-STALE` for `--require-fresh`) for every story that has a pull request or a branch.

Fix: add `tables.lacked(path, name=None)` in `scripts/lib/tables.py`: the columns of the schema's `added` list that the header of the file lacks, in schema order (empty for a file that is missing or complete); it reads only the first line. Add `live.lacked_columns(run)` = `tables.lacked(run.p("live", "plan-facts.tsv"))`. Then:

- `selection.load_inputs`: compute `lacked` once before the loop. For a live row, when `pr_authors` is in `lacked`, leave the snapshot's authors for the key as they are (no overlay, no `pop`); when `branches` is in `lacked`, keep the snapshot's `branches` of the key (from `ongoing`, empty when it has none) and not the empty cell. With a full header nothing changes.
- `live.drift`: new parameter `skip` (a collection of column names, default empty): a column in `skip` is not compared. `iterplan._live` and `closeout.live_text` pass `skip=live.lacked_columns(run)`, computed before `live.write` rewrites the file (it is only the read of that old file that skips; the next `live` compares everything).
- `live.write`: the rows kept from the previous projection (keys that left the plan) get, for the columns in `lacked`, the value the snapshot projection holds for the key (`live.snapshot_projection`), so that the rewrite with the full header does not turn missing values into empty facts. Compute `lacked` before the write.
- Update the module docstring of `scripts/lib/tables.py` (it still says the header must equal the schema's columns) to mention the `added` columns.

Tests: in `tests/skills/iteration_plan/test_tables.py`, `tables.lacked` returns the lacked added columns for a file without one of them, an empty list for a full file and for a missing file. In `tests/skills/iteration_plan/test_ongoing_live.py` (fixtures `world`, `build_live_box`, `run_live`, `facts_rows`; build the box inside the test with `build_live_box(world, tmp_path, monkeypatch, capsys)` after putting an outside pull request in the world, for example `world.pulls["sample-org/web"] = [{**pr(40, "Fix", "Closes #13"), "user": {"login": "someone-outside"}}]` and `world.branches["sample-org/web"] = []`): run `live` once (exit 0, `drift=0`), cut `live/plan-facts.tsv` back to the old header (all columns except `pr_authors` and `branches`), then (i) `selection.load_inputs` still gives `authors["WEB-13"] == ["someone-outside"]` and keeps the `branches` that `ongoing.tsv` holds for the key (write a branch name into that file first), (ii) `live` exits 0 with `drift=0`, and `live --require-fresh` exits 0, (iii) the file now has the full header and WEB-13 has `pr_authors` `someone-outside`; a second test where the pull request is on WEB-12 and WEB-12 is taken out of `plan/selection.tsv` before the second `live` shows that the kept row of WEB-12 gets the snapshot's author and not an empty cell. Each must fail on the old code (false drift, authors lost). Add a paired control: a file with the full header and an empty `pr_authors` cell still removes the snapshot's authors (the existing test `test_a_rebuild_reads_the_live_pull_request_authors_and_drops_an_issue_with_outside_work` and its siblings keep passing).

## Task 2. M-1: the status report must not say "0 differences" while a drift is unanswered

Defect: `closeout.live_text` (`scripts/lib/closeout.py`) compares a fresh read with the projection only and does not carry the earlier unanswered drift as `iterplan._live` does (`live.with_unanswered(lines, live.unanswered_drift(run))`), so after a drift `status` says "N stories read now; 0 differences from what the plan stands on" while `live --require-fresh` exits 4.

Fix: in `live_text`, after the drift lines are computed, apply `live.with_unanswered(lines, live.unanswered_drift(run))` the same way `_live` does, so the count and the bullets include the unanswered lines (each is marked as not yet answered).

Test (in `tests/skills/iteration_plan/test_ongoing_live.py`): after a live read that found a drift (a board value changed, as in `test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check`), `closeout.live_text(run, cfg, facts, stamp)` does not contain "0 differences", contains the drifted story and "not yet answered"; with no drift it still says "0 differences". It must fail on the old code.

## Task 3. B-2: two false sentences of the design page (DV15)

Defect: `docs/designs/sc-iteration-plan.md` line 77 (DV15, the list of places where the code differs from the requirements) says "the `person` ruling (`ruling add` checks only that the person is active; its candidate check never runs)" and "the code reads the picked-up mark from `ongoing.tsv` only, not from the picked-up column of `live/plan-facts.tsv`". Both are false: `ruling add` runs the candidate check (`rulings._check_value` through `selection.writer_candidates`), and `selection.load_inputs` reads the picked-up mark of every row of `live/plan-facts.tsv`.

Fix: remove the person-ruling clause (the whole item `the `person` ruling (...)` and its separating semicolon) and change the picked-up clause to say that a rebuild reads the picked-up mark of `live/plan-facts.tsv` for the stories the last live read covers, and the one of `ongoing.tsv` for the rest. Change nothing else on the page (the other items of DV15, among them work-map checks 13 and 14, stay as they are).

Test (in `tests/skills/test_iteration_plan_protocol.py`, which already holds `REPO_ROOT`): the design page no longer contains "its candidate check never runs" nor "from `ongoing.tsv` only", and the DV15 item holds the new picked-up wording. It must fail on the old text.

## Revision 1

- Replaces package: TASK-WF-driverFixesVerif-20261217-073530 (archived under .dev/tasks/archive/TASK-WF-driverFixesVerif-20261217-073530/)
- Review report: .dev/reflect/pre-driverFixesVerif-20261217073656/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
