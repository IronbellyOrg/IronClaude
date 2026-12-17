# Driver fixes round 2 of the iteration planning skill: B-1 and M-1 to M-4

Worktree `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2`, branch `clayphi/iteration-plan-build-i2` (pull request 1429 on `IronbellyOrg/IronClaude`, base `integration`). Order from the coordinator: the independent check of the driver fixes (commit b33dcc2a6) FAILED on one Blocking item; this is fix cycle 1 of 3. The check report is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-driver-fixes.md` (sections 1 and 6). Fix each item with a test that FAILS on the old code, then run the full checks. Do not push: the session pushes through `/sc:pr-submit`.

The skill is `src/superclaude/skills/sc-iteration-plan-protocol/` (driver `scripts/iterplan.py`, modules `scripts/lib/*.py`, data `data/*.json`, `SKILL.md`). Tests are in `tests/skills/iteration_plan/` and `tests/skills/`. Run Python only with `uv run`. Edit under `src/`, then run `make sync-dev`; never stage anything under `.claude/`. No new error code, hook, agent or template. No em dash and no en dash anywhere (code, comments, docs, tests).

## Constraints

- Change only what the five items below name. Keep the existing codes `E-ITER-RULING-INVALID`, `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE`.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the plan says which.
- Each task changes a file and runs its own tests. After the last task (the session does it, not a task of its own): `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on the changed files, and the folders `tests/skills/iteration_plan`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py` must be green.

## Task 1. B-1: `ruling add --kind person` must also refuse a light-profile person whose story is outside the light profile

Defect: `selection.writer_candidates` (`scripts/lib/selection.py`) keeps the people that `selection.writers` passes (active, write access, every capability of the card's `needs`). Assignment's own candidate test `assignment.is_candidate` (`scripts/lib/assignment.py`) adds a fourth condition: a person whose `load` is `light` must fit the light profile (`fits_light`: the card size is in the light sizes, no gate, no excluded tag). `rules_1_to_4` honours a person ruling only for a person in that candidate list, so a person ruling that fails the light profile is accepted by `ruling add` and dropped silently by assignment. Probe on the old code: in the sample team `lou` has load `light`, light sizes are XS and S; a card for WEB-12 with size L and `ruling add --kind person --key WEB-12 --value lou` returns `ok id=R1`.

Fix: in `writer_candidates`, after `writers`, also drop each person for whom `assignment.is_candidate` is false and add the reason "outside the light profile" to the why map of that story (the message of the existing refusal already appends the why text). Build the helper `assignment.Inputs(sel=inp, selected=[], shared_scope=set(), assignees={})` the way `scripts/lib/mapcheck.py` `map_13` does (lines 270 to 273 of that file). The import of `assignment` must be local inside the function, because `assignment` imports `selection`.

Test (in `tests/skills/iteration_plan/test_rulings.py`, with the helpers already there): a run whose card for WEB-12 has size L; `ruling add --kind person --key WEB-12 --value lou` is refused with `E-ITER-RULING-INVALID`, the message names the light profile, and no row is written. Paired: the same command for a story whose card has size S (inside the light profile) is accepted. It must fail on the old code (the L case is accepted there).

## Task 2. M-1: a card that is still an unfilled stub counts as not yet existing

Defect: `writer_candidates` only checks that `cards/batch-*.md` files exist. A stub file (written by `prepare`, before the workers fill it) still holds fill markers, and its card fields read `{{RF_PLACEHOLDER:needs}}`, so everyone "lacks" that capability and every person ruling is refused with `person: 'kim' is not a candidate for WEB-13 (lacks {{RF_PLACEHOLDER:needs}})`. The old code accepted it.

Fix: in `writer_candidates`, leave out the stories of every batch file that is still a stub, that is a file whose text matches the fill-marker pattern `workers.FILL` or whose first line is `workers.STUB_FIRST_LINE` (`Status: incomplete`). Those stories get no entry in either map, so `ruling add` judges nothing for them (the existing `_check_value` already does nothing for a key with no entry). Filled files in the same run are still judged. Reuse `workers.FILL` and `workers.STUB_FIRST_LINE`; if importing `workers` into `selection` makes an import cycle, import it locally inside the function.

Test (in `tests/skills/iteration_plan/test_rulings.py`): a run whose card file is the real stub shape (a fill marker in a field, first line `Status: incomplete`): a person ruling for a story of that file is accepted. A second case: a file whose first line is `Status: incomplete` but with no fill marker left is also treated as not yet existing. A third, paired case: a filled and checked file in the same run (first line not `Status: incomplete`) is still judged, so a person without write access is refused. It must fail on the old code.

## Task 3. M-3: the drift answer is narrow

Defect: `live.unanswered_drift` (`scripts/lib/live.py`) clears the carried drift when the digest of the whole `rulings.tsv` changes, so a ruling about another story clears the drift of WEB-12 (probe: drift on WEB-12, then a `note` ruling for WEB-99, then `live` returns exit 0 with `drift=0`; the plan stays built on the old WEB-12 data). The SKILL.md sentence says a ruling for the drift answers it.

Choice made (small change, so the narrow rule): a changed map still clears all carried drift; a changed `rulings.tsv` clears only the carried lines of the stories that a new ruling names by its `key`. Fix: `live.write` records `"rulings_seen"`, the sorted list of every ruling id in `rulings.read_all(run)` at the time of the read, in the live read json beside `drift` and `plan_digest`. `unanswered_drift` then: if the map digest differs, return `[]`; if the rulings digest is equal, return all the lines; otherwise return the lines whose story (the text before the first colon) is not the `key` of any ruling whose id is not in the read's `rulings_seen`. A read file without `rulings_seen` (an older run) keeps the old rule: any change of the rulings clears it. `stale_reason` is unchanged (a changed rulings file still says run `live` again). Update the `unanswered_drift` docstring and the text of the `stale_reason` message to say "add a ruling for a story of the drift".

Test (in `tests/skills/iteration_plan/test_ongoing_live.py`, `live_box`): the existing `test_a_ruling_answers_a_drift_that_was_reported_before` keeps passing (its ruling names WEB-12). New: drift on WEB-12, then a `note` ruling for another story (`WEB-13`): the next `live` still exits 1 with `E-ITER-LIVE-DRIFT` and the carried WEB-12 lines; then a ruling for WEB-12: the next `live` exits 0 with `drift=0`. It must fail on the old code (the first `live` after the WEB-13 ruling exits 0 there).

## Task 4. M-2 and M-4: data file and SKILL.md wording

M-2: add the new cause to the `when` field of `E-ITER-LIVE-DRIFT` and of `E-ITER-LIVE-STALE` in `data/error-codes.json`: `live` also finds the drift that an earlier live read found, while the map and the rulings are unchanged since (the newest read found drift that no rebuild of the map and no ruling for a drifted story has answered); for the stale code, the newest live read found drift that nothing has answered. Keep the JSON valid and the code names, waves, effects and exits unchanged.

M-4: in the `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE` rows of the SKILL.md table (lines 133 and 134), say what clears the drift: a rebuild of the map that changes the file (a rebuild that gives the same bytes does not clear it, and neither does putting GitHub back to the value the plan was built on), or a ruling that names a story of the drift. Use the same words in the `stale_reason` message and the `--require-fresh` help text where they name the remedy, and keep the first row's "Not a stop; rebuild from the wave the drift touches". Keep the same meaning in `src/superclaude/commands/iteration-plan.md` and `docs/user-guide/commands.md` only if either already states the old remedy (search for "no ruling has answered" and "rebuild the map or add a ruling" under `src/superclaude`, `docs` and `tests`); do not add new text there.

Tests: in `tests/skills/test_iteration_plan_protocol.py` (or the existing place that already reads `data/error-codes.json`), one test that the `when` text of both codes names the unanswered drift, and one that the SKILL.md rows for the two codes say a rebuild must change the map; in `test_ongoing_live.py`, one assertion that the `stale_reason` message of an unanswered drift says the rebuild must change the map and that a ruling must name a story of the drift. Each must fail on the old text.

## Revision 1

- Replaces package: TASK-WF-driverFixesRound-20261217-052722 (archived under .dev/tasks/archive/TASK-WF-driverFixesRound-20261217-052722/)
- Review report: .dev/reflect/pre-driverFixesRound-20261217052932/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
