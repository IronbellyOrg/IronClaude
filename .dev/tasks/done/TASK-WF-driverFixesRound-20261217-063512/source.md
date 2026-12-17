# Driver fixes round 3 of the iteration planning skill: O-3, O-4 and O-5

Worktree `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2`, branch `clayphi/iteration-plan-build-i2` (pull request 1429 on `IronbellyOrg/IronClaude`, base `integration`). Order from the coordinator (on Clay's order): fix three items that stayed open after the cap of review cycles, with a test for each that FAILS on the old code. They are bug fixes, not review cycles. The items are listed in section 15 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` (O-3, O-4, O-5); O-1 and O-2 stay open and are not part of this work.

The skill is `src/superclaude/skills/sc-iteration-plan-protocol/` (driver `scripts/iterplan.py`, modules `scripts/lib/*.py`, data `data/*.json`). Tests are in `tests/skills/iteration_plan/` and `tests/skills/`. Run Python only with `uv run`. Edit under `src/`, then run `make sync-dev`; never stage anything under `.claude/`. No new error code, hook, agent or template. No em dash and no en dash anywhere (code, comments, docs, tests). Do not push and do not touch GitHub: the session pushes once, after the tasks.

## Constraints

- Change only what the three tasks below name. No new error code; `data/error-codes.json` stays as it is.
- Every existing test that does not assert the old behaviour keeps passing; a test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Each task changes a file and runs its own tests. After the last task (the session does it, not a task of its own): `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on the changed files, and the folders `tests/skills/iteration_plan`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py` must be green.

## Task 1. O-4: a run folder made before a column was added must still be read

Defect: `lib/tables.py` `read` refuses a file whose header differs from the schema in `data/tsv-schemas.json`. The column `pr_authors` was added to `live/plan-facts.tsv` in an earlier fix of this branch, so a run folder written before it holds a `plan-facts.tsv` without that column and `selection.load_inputs`, `selection.open_blocker_pairs` and `live.previous_projection` raise `TablesError` on resume.

Fix (the simplest that loses no run): a schema entry may carry `"added": [<column>, ...]`, the columns that were added after the first builds, in the order they sit in `columns`. In `tables.read`, a header that equals `columns` without the `added` ones (the old shape, in order) is accepted: every row gets the added columns with the value empty. A header that is neither the full shape nor the old shape is still refused with the same error. `write` is unchanged, so the next write of the file (the next `live`) writes the full header. Give `plan-facts.tsv` the entry `"added": ["pr_authors"]` in `data/tsv-schemas.json`. Document the key in the one place that already describes the schema file, if such a description exists (search `data/` and `refs/` for the word `closed` next to `columns`); if there is none, add nothing.

Test (in `tests/skills/iteration_plan/test_tables.py` for the reader, and one in `tests/skills/iteration_plan/test_select.py` for a resume): a `plan-facts.tsv` written with the old header (all columns except `pr_authors`) is read with `pr_authors` empty on every row; a file with a header that matches neither shape is still refused; and `selection.load_inputs` on a run whose `live/plan-facts.tsv` has the old header returns inputs (no `TablesError`) and `live.write` then rewrites the file with the full header. It must fail on the old code (`TablesError`).

## Task 2. O-3: a rebuild must see a branch that appeared after the snapshot

Defect: `live.projection` keeps the pull requests and their authors of each key but not the matching branch names, and `selection.load_inputs` overlays the work-in-progress evidence of each key from `live/plan-facts.tsv` without a `branches` value, so it keeps the snapshot's `branches`. An unassigned issue that gains a branch such as `stranger/wk1-fix` after the snapshot stays `in/ready` instead of `out/held-outside-team` (rule 7 reads the text before the first `/` of each branch through `selection.evidence_logins`).

Fix: add the column `branches` to `live.FACT_COLUMNS` after `pr_authors`, to the columns of `plan-facts.tsv` in `data/tsv-schemas.json` (and to its `added` list from Task 1, so an old file without it is still read), fill it in `live.projection` from `og.get("branches", "")`, and in `selection.load_inputs` set `"branches": r["branches"]` in the overlaid `ongoing` row of each live row. Update the docstring of `live.py` that lists the projection columns.

Test (in `tests/skills/iteration_plan/test_select.py`, next to `test_a_rebuild_reads_the_live_pull_request_authors_and_drops_an_issue_with_outside_work`): a live row with no assignee, `picked_up` yes, evidence `branch` and `branches` `stranger/wk1-fix` gives `out/held-outside-team`; the same row with a branch that starts with a team member's login does not hold the issue; and `live.projection` returns the branches of the snapshot row. It must fail on the old code.

## Task 3. O-5: `ruling add` must apply the shared-scope exclusion of the light profile

Defect: `selection.writer_candidates` builds the helper `assignment.Inputs(sel=inp, selected=[], shared_scope=set(), assignees={})`, so the light profile exclusion `shared-scope` (a light person is never given a story that sits in a merge-scope or same-owner pair) never applies to a `person` ruling: `ruling add` accepts a ruling that assignment drops.

Fix: in `scripts/lib/assignment.py`, move the computation of the shared scope out of `load_inputs` into one function, for example `shared_scope_of(run)`, that returns the same-owner pairs and the set of keys of the same-owner pairs and of the `merge-scope` rows of `plan/overlaps.tsv`, reading the files with `selection._read` as `load_inputs` does now (empty when the files are absent); `load_inputs` calls it and behaves as before. In `selection.writer_candidates`, call it (local import, as `assignment` is already imported there) and pass the set as `shared_scope`. `mapcheck.map_13` and `map_14` are not changed.

Test (in `tests/skills/iteration_plan/test_rulings.py`, with the helpers already there; the sample team lists only `dependency` in `light_profile.exclude`, so the test adds `shared-scope` to it with `_edit_team`): with `plan/same-owner.tsv` naming WEB-12 and WEB-13, `ruling add --kind person --key WEB-12 --value lou` (lou is light, the story is size S) is refused with `E-ITER-RULING-INVALID` and `outside the light profile` in the message; the same command with no pair file is accepted (paired). It must fail on the old code. The existing tests of `test_assign.py` keep passing.

## Revision 1

- Replaces package: TASK-WF-driverFixesRound-20261217-063104 (archived under .dev/tasks/archive/TASK-WF-driverFixesRound-20261217-063104/)
- Review report: .dev/reflect/pre-driverFixesRound3-20261217063201/artifacts/tier1-card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
