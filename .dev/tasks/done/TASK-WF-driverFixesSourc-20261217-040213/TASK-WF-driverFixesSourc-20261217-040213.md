---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-driverFixesSourc-20261217-040213
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Driver fixes D-1 to D-4 and the three Medium text items M-17 to M-19 of the iteration planning skill

Source: ./source.md
Goal: The four driver defects (a `status` call that makes a worker wave end check refuse, a rebuild after one replacement worker that stalls, a `person` ruling that is never checked against the candidates, a drift that disappears on the second `live`) are fixed, each with a test that fails on the old code, and the three text items are corrected, all on the branch of pull request 1429, with the skill's own checks passing.

## Constraints

- Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Do not touch the worker guard hook, the worker agent, the templates, or any file outside the skill (`src/superclaude/skills/sc-iteration-plan-protocol/`), its tests under `tests/skills/`, the design page `docs/designs/sc-iteration-plan.md`, the command `src/superclaude/commands/iteration-plan.md` and the user guide `docs/user-guide/commands.md`.
- No new error code is added: D-3 uses the existing `E-ITER-RULING-INVALID`; `data/error-codes.json` and its test stay as they are.
- Every new test for D-1 to D-4 is run on the code before the fix and shown to fail (the task's report says which defects reproduced and which did not), then run after the fix.
- Tests live in `tests/skills/iteration_plan/` and are run with `uv run pytest`; the driver is imported as `iterplan` and the modules as `lib.*` (see the top of `tests/skills/iteration_plan/test_worker_preflight.py`).
- Closing checks of the source, run by the executor before the plan is finished (F1): `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, `uv run ruff format --check` on every changed file, and, through `uv run pytest`, `tests/skills/iteration_plan/`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/`, `tests/skills/test_release_testing_coverage.py`, `tests/skills/test_release_testing_step_files.py`, the data-file and error-code tests, and the whole suite as CI runs it (`uv run pytest -n 16 --ignore=tests/cli/test_verify_sync_hooks.py`). The known local failures that need this machine's real `claude` binary, `ruff` inside a throwaway environment or a `git add` of an ignored file are not caused by this work.

## Phase 1: A worker wave survives a status call and a rebuild

## Task 1: Make the end check of a worker wave ignore the status folder (D-1)

The `status` verb writes `status/<stamp>.md` into the run folder (`new_status_path` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py`). `DRIVER_OWN_DIRS` in `scripts/lib/workers.py` is `("receipts", "guard", "backup", "tmp")`, so `_compared_files` (called by `start_wave` and by `end_check`) counts a file under `status/` as foreign: a `status` call between a wave's start and its end check makes `end_check` raise `E-ITER-OVERWRITE-REFUSED` with the file listed as new, appends a STOP line to `record.md` and the wave has to be rebuilt. Add `status` to `DRIVER_OWN_DIRS` so that the folder is never compared. Do not change what `status` writes or where, and do not change `DRIVER_OWN`.

Add a test to `tests/skills/iteration_plan/test_worker_preflight.py`, with the `box` fixture: start worker `w1` on `cards/batch-01.md`, write the filled stub (`FILLED`) and the guard log (`box.guard_log()`), call the verb `status` for the run with `box.drive(capsys, "status")`, then call `box.drive(capsys, "worker", "--end-check", "--wave", "2")`. Reproduce first: run it on the old code and record that it fails with `E-ITER-OVERWRITE-REFUSED`.

Acceptance criteria:
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py` has `status` in `DRIVER_OWN_DIRS`, and `_compared_files` skips a file under `status/`.
- The new test in `tests/skills/iteration_plan/test_worker_preflight.py` fails on the code before the change with `E-ITER-OVERWRITE-REFUSED` and passes after it: the end check returns exit 0 with `filled=1` and the file under `status/` is still there.
- The existing test `test_a_foreign_change_or_a_new_file_stops_the_wave_and_the_file_is_restored` in the same file still passes, so a new foreign file such as `notes.md` still stops the wave; `uv run pytest tests/skills/iteration_plan/test_worker_preflight.py` passes.

## Task 2: Let a rebuilt wave forget the replacements of its earlier build (D-2)

A stub may be replaced once: `register_worker` in `scripts/lib/workers.py` raises `E-ITER-WORKER-STALLED` when the rows of the stub already hold a `replaced` row, and `failed_jobs_stall` raises it when a failed stub has a `replaced` row. `reset_wave` (called by `_prepare`, `_prepare_merge`, `_pairs` and `_qa_round` in `scripts/iterplan.py` when a wave is rebuilt with `--rebuild`) sets only rows in state `started` or `filled` to `abandoned`, so the `replaced` row of the earlier build stays and the first worker of the rebuilt wave for that stub stops the wave at once. In `reset_wave` also set the rows of that wave in state `replaced` to `abandoned`; rows stay in `workers.tsv` so a worker id is never reused. Update the docstring of `reset_wave` to say so.

Add a test to `tests/skills/iteration_plan/test_worker_preflight.py`: worker `w1` starts, its stub keeps a marker, the end check fails it, the replacement `w1b` (new prompt name `prompts/p1b.md`) starts, then `workers.reset_wave(box.run, 2, box.home)` (what the rebuild calls) and a stub rewritten to `STUB`, then a new worker `w1c` with a new prompt name (write `prompts/p1c.md` first) starts on the same stub and must be accepted. Then let `w1c` fail its end check and check that a replacement of it is accepted once, as for a first failure. Reproduce first: run it on the old code and record whether it fails with `E-ITER-WORKER-STALLED`. If it does not reproduce at this level, say so and add a test through `prepare merge --rebuild` itself.

Acceptance criteria:
- `reset_wave` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py` also sets the `replaced` rows of the rebuilt wave to `abandoned`; no row is deleted from `workers.tsv`.
- The new test fails on the code before the change with `E-ITER-WORKER-STALLED` (or the report says it did not reproduce and names the test through `prepare merge --rebuild` that does), and passes after the change.
- The existing test `test_a_stub_still_holding_a_marker_is_replaced_once_then_the_wave_stalls` still passes, so a second replacement inside one build is still refused; `test_take_over_restubs_unfinished_jobs_abandons_them_and_moves_the_lock` and `tests/skills/iteration_plan/test_review_loop.py::test_a_second_failed_report_after_a_replacement_stops_the_wave` still pass.

## Phase 2: Rulings and the live read tell the truth

## Task 3: Check a person ruling against the candidates of the story (D-3)

`_check_value` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py` refuses a `person` ruling whose value is not in `ctx["candidates"][key]` when that entry exists, but `ruling_context` in `scripts/iterplan.py` builds `"candidates": {}` and never fills it, so a `person` ruling that selection rule 15 (`no-writer`) or assignment will drop is accepted silently. Add one function to `scripts/lib/selection.py`, for example `writer_candidates(run, cfg, facts)`, that returns for each story key of the run's cards the person ids that pass the candidate filter of `writers` (active, `write` access on the repository by the config and the live read, every capability of the card's `needs`) and, for each person who does not pass, the one line of `writers` that says why; it builds the inputs with `load_inputs` and ignores every `person` ruling (replace `inp.rulings` by the rulings of other kinds, for example with `dataclasses.replace`). When `manifest.tsv`, `keys.tsv` or `cards/batch-*.md` is missing it returns empty maps and nothing is refused. Change `ruling_context(run)` to `ruling_context(run, cfg=None, facts=None)`: with both given it fills `ctx["candidates"]` and a `ctx["candidate_why"]` map from that function (facts are read like `_facts(ctx)` does, from `facts.json`, and are empty when the file is missing); called with the run only (as `tests/skills/iteration_plan/test_map.py::test_the_proposals_of_the_map_feed_the_task_merge_ruling_check` does) it behaves as before. `_ruling_add` passes `cfg` and the facts. In `_check_value` keep the existing refusal and make its message `person: <id> is not a candidate for <key>` followed by ` (<why>)` when `ctx["candidate_why"]` holds a reason for that person; it stays `E-ITER-RULING-INVALID`, exit 2, and the order of the other checks does not change.

Add tests in `tests/skills/iteration_plan/test_rulings.py` (use its existing run fixtures, `plan_box` or `live_box`, after cards exist) : `ruling add --kind person --key WEB-12 --value <person>` for a person whose config access on the repository of WEB-12 is not `write`, for an inactive person, and for a person who lacks a capability that the card of WEB-12 lists in `needs` is refused with `E-ITER-RULING-INVALID`, the reason in the message, and no row is written to `rulings.tsv`; the same command for a person who passes is accepted (the paired case); and on a run where `cards/` does not exist yet, the same command is not refused by the candidate check. Reproduce first: run the refused cases on the old code and record that the ruling is accepted.

Acceptance criteria:
- `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py` has the candidate function, `ruling_context` in `scripts/iterplan.py` fills `candidates` and `candidate_why` when it is given the config and the facts, and `_ruling_add` passes them; `scripts/lib/rulings.py` shows the reason in its message; `data/error-codes.json` is unchanged.
- The new refused cases fail on the code before the change (the ruling is accepted) and pass after it; the accepted pair and the no-cards case pass on both.
- `uv run pytest tests/skills/iteration_plan/test_rulings.py tests/skills/iteration_plan/test_select.py tests/skills/iteration_plan/test_assign.py tests/skills/iteration_plan/test_map.py` still pass, including `test_the_proposals_of_the_map_feed_the_task_merge_ruling_check`.

## Task 4: Keep an unanswered live drift visible until the map is rebuilt (D-4)

`_live` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` compares a new read with `live/plan-facts.tsv`, then `live.write` (in `scripts/lib/live.py`) rewrites that projection from the new read even when there is drift, so a second `live` compares with the rewritten projection, exits 0, and `stale_reason` (called by `_live` with `--require-fresh`, `_plan_writes`, `_approve`, `_brief` and `check_approved` in `scripts/lib/apply.py`) does not know the first read found drift. Keep writing the projection (a rebuild reads it, and it is written only when its bytes change), but do not let an unanswered drift disappear: in `_live`, before the new read is written, take the newest earlier read with `live.reads_in_order`; when its `live/<stamp>.json` records a non-empty `drift` and its `plan_digest` (the `map` and `rulings` hashes from `live._digest`) equals the digest of now, and the new comparison found no drift of its own, report the earlier lines again as drift (exit 1, `E-ITER-LIVE-DRIFT`, each line marked as not yet answered by a rebuild or a ruling) and record them in the new read's `drift` list so the chain continues. In `stale_reason` add the same condition: the newest read recorded drift and the map and rulings are unchanged since, so it returns a reason that names the first drift line and says to rebuild the map or add a ruling, then run `live` again. A change of `plan/map.json` or of `rulings.tsv` changes the digest and clears it, after which `live` is judged against the new projection.

Add a test to `tests/skills/iteration_plan/test_ongoing_live.py` with `live_box` (its helpers `run_live` and `world`): change the board so the first `live` reports drift (for example `world.board[0] = item(12, "sample-org/web", "Iteration 5")`), then a second `live` with nothing else changed must still exit 1 with `E-ITER-LIVE-DRIFT`; `run_live(live_box, capsys, "--require-fresh")` must exit 4 with `E-ITER-LIVE-STALE`; after `plan/map.json` is rewritten with one changed byte, `live` is judged afresh (exit 0 when nothing else drifts). Reproduce first: run it on the old code and record that the second `live` exits 0. Then run the whole folder `tests/skills/iteration_plan/` and change every existing test that relied on a second `live` being clean after a drift, naming each such change in the report.

Acceptance criteria:
- `scripts/iterplan.py` `_live` reports an unanswered earlier drift again, `scripts/lib/live.py` `stale_reason` refuses with a reason that names the drift while the map and rulings are unchanged, and `live/plan-facts.tsv` is still written only when its bytes change.
- The new test fails on the code before the change (the second `live` exits 0) and passes after it; the change of `plan/map.json` clears the refusal.
- `uv run pytest tests/skills/iteration_plan/ tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py` passes, and the report lists each existing test that had to change and why (none is changed only to make it pass without a reason).

## Phase 3: The three text items

## Task 5: Correct the two lines of the design page (M-17)

In `docs/designs/sc-iteration-plan.md`, the R17 row of the rule table (line 833) reads "| R17 never a worker | On the never-as-worker list (D3) | `test_worker_contract.py`; command test |": drop "; command test", because the command test has no check of the worker stop and `test_worker_contract.py` is what enforces the never-as-worker list. On line 844 (the line that lists what is copied from `sc-coordinator-protocol`), drop "with paired negatives" after "static tests", because this skill's protocol and command tests have none. Change nothing else on the page.

Acceptance criteria:
- `docs/designs/sc-iteration-plan.md` has the R17 row ending with the cell "`test_worker_contract.py`" and the coordinator line ending "...`DECISION NEEDED:` on waits; static tests. Not copied: its unbuilt waves and its Orca table."; a search of the page for "; command test" and for "paired negatives" finds nothing.
- `git diff` of the file shows exactly those two lines changed; `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py` passes.

## Task 6: Correct the `--resume` cell in the command and the user guide (M-18)

The `--resume` row of the options table says "a stopped or closed run is not continued or taken over": `src/superclaude/commands/iteration-plan.md` line 34 (cell text: "continues that run at its first unfinished or stale wave; a stopped or closed run is not continued or taken over") and `docs/user-guide/commands.md` line 589 (cell text: "Continues that run at its first unfinished or stale wave, never with `--config`; a stopped or closed run is not continued or taken over."). "Stopped" is wrong: only a run stopped for good by a changed installed file or team file (the stop mark that `check_install` writes in `scripts/lib/state.py`) or closed with `status --final` is not continued; a verb that stops for any other cause leaves the run resumable. In both cells replace "a stopped or closed run is not continued or taken over" with "a run stopped for good by a changed installed file or team file, or closed with `status --final`, is not continued or taken over", leaving the rest of each cell as it is.

Acceptance criteria:
- Both cells carry the new wording and no file of the repository still holds "a stopped or closed run" (search `src/`, `docs/` and `tests/`).
- `uv run pytest tests/commands/test_iteration_plan_command.py` passes (every flag is still named once in the options table) and the user guide tests under `tests/docs/` pass.

## Task 7: Put the config default parenthesis back (M-19)

The Will Not bullet "Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`." appears in `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` (line 163) and in `src/superclaude/commands/iteration-plan.md` (line 74). The config loader gives each field a default when it is absent (`DEFAULT_PUBLISH_SKILL` and `DEFAULT_CLICKUP_SKILL` in `scripts/lib/config.py`), so add the parenthesis "(the config loader gives each field a default when it is absent)" after "`clickup_skill`" in both files, before the final full stop. Change nothing else in either file.

Acceptance criteria:
- Both files carry the parenthesis in that bullet and `git diff` of each shows that line only.
- After `make sync-dev`, `make verify-sync` passes, and `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py` passes.
