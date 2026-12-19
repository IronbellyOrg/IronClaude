# Driver fixes of the iteration planning skill: D-1 to D-4 and M-17 to M-19

Worktree `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2`, branch `clayphi/iteration-plan-build-i2` (pull request 1429 on `IronbellyOrg/IronClaude`, base `integration`). Order from Clay, relayed by the coordinator: fix on this branch, with a test for each driver defect that FAILS on the old code. Reproduce each defect first. D-1 was read in the code by the second independent check and not run; D-2, D-3 and D-4 were found by readers only and never run. Say in the result which defects could not be reproduced.

The skill is `src/superclaude/skills/sc-iteration-plan-protocol/` (driver `scripts/iterplan.py`, modules `scripts/lib/*.py`, data `data/*.json`). Its tests are in `tests/skills/iteration_plan/` and `tests/skills/`. Run Python only with `uv run`. Edit under `src/`, then `make sync-dev`; never stage anything under `.claude/`. No new hook, agent or template change. If a code is added, keep `data/error-codes.json` and its test consistent (the plan below needs no new code: D-3 uses the existing `E-ITER-RULING-INVALID`).

## Part A. Driver defects (each: reproduce first, fix, add a test that fails on the old code)

### D-1. `status` makes the end check of a worker wave refuse

Defect: the `status` verb writes `status/<stamp>.md` into the run folder (`lib/closeout.py` `new_status_path`). `lib/workers.py` `DRIVER_OWN_DIRS` is `("receipts", "guard", "backup", "tmp")`, so `_compared_files` counts a file under `status/` as foreign. A `status` call between a worker wave's start (`worker --wave N` start, which snapshots the driver-written files) and its end check (`worker --end-check --wave N`) makes the end check raise `E-ITER-OVERWRITE-REFUSED` ("new: status/...md"), appends a STOP line to the record and the wave has to be rebuilt.

Fix: the end check must ignore the `status/` folder (add `status` to `DRIVER_OWN_DIRS`, or equivalent), so that `status` can be called mid-wave. Do not change what `status` writes or where.

Test (in `tests/skills/iteration_plan/test_worker_preflight.py`, with the `box` fixture): start a worker, fill its stub, write the guard log, call the verb `status` for the run (the `drive` helper), then the end check; expect `code == 0` and `filled=1`, the file under `status/` still there. It must fail on the old code with `E-ITER-OVERWRITE-REFUSED`. Also keep the existing test that a new foreign file (`notes.md`) still stops the wave.

### D-2. `prepare merge --rebuild` after one replacement worker raises `E-ITER-WORKER-STALLED`

Defect (reader only): a stub may be replaced once (`register_worker` in `lib/workers.py` refuses a second replacement with `E-ITER-WORKER-STALLED`). A replacement leaves the earlier worker's row in `workers.tsv` as state `replaced`. `reset_wave` (called by `prepare ... --rebuild` for the wave, for example `iterplan.py` before the cards and merge stubs are rewritten) abandons only rows in state `started` or `filled`, so the `replaced` row stays, and the first worker of the rebuilt wave for the same stub finds a `replaced` row in `previous` and the wave stops at once. `failed_jobs_stall` also looks for a `replaced` row of the stub, so one failure after the rebuild would stall too.

Fix: a rebuilt wave starts over, so `reset_wave` must also settle the `replaced` rows of that wave (mark them `abandoned`); rows stay in the file so a worker id is never reused.

Test (in `tests/skills/iteration_plan/test_worker_preflight.py`): worker `w1` starts, its stub keeps a marker, the end check fails it, the replacement `w1b` (new prompt name) starts, then `workers.reset_wave(box.run, 2)` (what `prepare --rebuild` calls), then a new worker `w1c` with a new prompt name starts on the same stub: expect it starts (`code == 0`) and a later failure of `w1c` is replaced once again as for a first failure. It must fail on the old code with `E-ITER-WORKER-STALLED`. If the old code does not reproduce at this level, say so and test through `prepare merge --rebuild` itself.

### D-3. `ruling add` never applies its candidate check

Defect (reader only): `lib/rulings.py` `_check_value` refuses a `person` ruling whose value is not among `ctx["candidates"][key]` when that entry exists, but `ruling_context` in `iterplan.py` builds `ctx` with `"candidates": {}` and never fills it, so a `person` ruling that selection (rule 15, `no-writer`) or assignment will drop is accepted silently: the person may be inactive on the config, have no write access on the story's repository, or lack a capability the card's `needs` names.

Fix: `ruling_context` must fill `candidates` with, for each story key of the run's cards, the person ids that pass the candidate filter of `lib/selection.py` `writers` (active, `write` access on the repository by the config and the live read, every capability of the card's `needs`) without the effect of an earlier `person` ruling. Do it with one small function in `lib/selection.py` (reuse `writers` and `load_inputs`, ignore `person` rulings) and call it from `ruling_context`; when the run has no cards or no keys yet (`manifest.tsv`, `keys.tsv`, `cards/batch-*.md` absent) the map stays empty and nothing is refused. A `person` ruling that names someone outside the list is then refused by the existing check with `E-ITER-RULING-INVALID` (exit 2) and the message `person: <id> is not a candidate for <key>`; make the message say why (the `why` line of `writers`: not active, no write access, lacks a capability) when it is known. Do not add a new error code. Do not change the order of the other checks.

Test (in `tests/skills/iteration_plan/test_rulings.py` or a new small file next to it): a run with cards and a person who has no write access on the story's repository (config) or lacks a needed capability: `ruling add --kind person --key WEB-12 --value <that person>` is refused with `E-ITER-RULING-INVALID` and writes no row; the same command for a candidate is accepted (paired). Add a case for a run before cards exist (nothing refused by the new check). It must fail on the old code (the ruling is accepted).

### D-4. `live` rewrites `plan-facts.tsv` when it reports drift, so a second `live` is clean

Defect (reader only): `_live` in `iterplan.py` computes the drift lines against `live/plan-facts.tsv` (the last projection), then `live.write` rewrites that projection from the new read even when there is drift. The map was built on the old data, but a second `live` compares with the rewritten projection and exits 0, and `stale_reason` does not know the first read found drift, so `plan-writes` and the later steps go on with a map built on old data.

Fix: the projection must still be written (a rebuild of the selection reads it), but a drift that has not been answered by a rebuild must not disappear: when the newest earlier live read recorded drift lines (its `live/<stamp>.json` key `drift`) and the map and rulings digests (`plan_digest`) are still the same as now, a new `live` reports that drift again (exit 1, `E-ITER-LIVE-DRIFT`, lines marked as not yet rebuilt) even when its own comparison is clean, and records the lines in its own read; and `stale_reason` (used by `live --require-fresh` and the verbs after `live`) reports that the last read found drift and the map was not rebuilt since. A rebuild of the map or a new ruling changes the digest and clears it (the next `live` is then judged against the new projection). Keep `live/plan-facts.tsv` written only when its bytes change.

Test (in `tests/skills/iteration_plan/test_ongoing_live.py`, `live_box`): change the world so the first `live` reports drift (for example an issue moved to another iteration on the board); a second `live` with nothing else changed must still exit 1 with `E-ITER-LIVE-DRIFT`; `live --require-fresh` must refuse with `E-ITER-LIVE-STALE`; after the map changes (rewrite `plan/map.json` with a new byte) `live` is judged afresh. It must fail on the old code (second live exit 0). Run the whole `tests/skills/iteration_plan/` folder: a test that relied on the second `live` being clean must be changed to match, and the change named in the result.

## Part B. Three Medium text items of `verification-strip-planning-3.md` (text only, no code change)

- M-17, `docs/designs/sc-iteration-plan.md`: in the R17 row of the rule table (`:833`) the checks cell reads "`test_worker_contract.py`; command test": drop "; command test" (the command test has no check of the worker stop; `test_worker_contract.py` enforces the never-as-worker list). At `:844` ("the structure" line copied from the coordinator) drop "with paired negatives" after "static tests": this skill's protocol and command tests have none.
- M-18, `src/superclaude/commands/iteration-plan.md:34` and `docs/user-guide/commands.md:589` (the `--resume` cell): "a stopped or closed run is not continued or taken over" is wrong in the word "stopped": only a run stopped for good by a changed installed file or team file (the stop mark `check_install` writes) or closed with `status --final` is not continued. Say: "a run stopped for good by a changed installed file or team file, or closed with `status --final`, is not continued or taken over". Keep the command test (`tests/skills/test_iteration_plan_command.py`... the one under `tests/commands/`) passing: every flag still named once.
- M-19, `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:163` and `src/superclaude/commands/iteration-plan.md:74`: the Will Not bullet says the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`; the loader gives each field a default when it is absent (`config.py`, `DEFAULT_PUBLISH_SKILL`, `DEFAULT_CLICKUP_SKILL`). Put the parenthesis back in both files: "(the config loader gives each field a default when it is absent)".

## Checks to run at the end (all must pass)

`make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/`, `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`, the data-file and error-code tests, and the whole suite as CI runs it (`pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`); the known local failures that need this machine's real `claude` binary, `ruff` inside a throwaway environment or a `git add` of an ignored file are not caused by this work.

## Constraints

- Plain English in docs and text; no em dashes and no en dashes anywhere (code comments, docs, tests, commit messages).
- Do not touch the hook, the worker agent, the templates, or any file outside the skill, its tests, the design page, the command and the user guide.
- Do not stage `.claude/`. Stage `.dev/tasks` (`git add .dev/tasks`).
- Every new test must be shown to fail on the code before the fix (state which defects were reproduced and which were not).

## Revision 1

- Replaces package: TASK-WF-driverFixesSourc-20261217-035445 (archived under .dev/tasks/archive/TASK-WF-driverFixesSourc-20261217-035445/)
- Review report: .dev/reflect/pre-driverFixesPlan-20261217035819/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
