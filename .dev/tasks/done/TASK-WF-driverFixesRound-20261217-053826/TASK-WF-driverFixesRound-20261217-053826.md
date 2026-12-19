---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-driverFixesRound-20261217-053826
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Driver fixes round 2 of the iteration planning skill: B-1 and M-1 to M-4

Source: ./source.md
Goal: A person ruling is refused for a light person whose story is outside the light profile (B-1) and is not falsely refused while the cards are still unfilled stubs (M-1); a drift of one story is answered only by a rebuilt map that changed the file or by a ruling that names a story of the drift (M-3); the data file and the SKILL.md table say so (M-2, M-4). Each item has a test that fails on the old code, all on the branch of pull request 1429.

## Constraints

- Run Python only with `uv run`. Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`.
- Plain English in text, comments, tests and commit messages; no em dashes and no en dashes anywhere.
- Change only what the four tasks name. Keep the existing codes `E-ITER-RULING-INVALID`, `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE`; no new error code, hook, agent or template.
- Every existing test that does not assert the old behaviour keeps passing. A test that asserts the old behaviour changes only as far as the new behaviour needs, and the task's report names it.
- Every new test is run on the code before the change and shown to fail, then run after it. Tests live in `tests/skills/iteration_plan/` or `tests/skills/` and are run with `uv run pytest`.
- Closing checks, run by the executor before the plan is finished: `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check` on every changed `.py` file, and, through `uv run pytest`, the folder `tests/skills/iteration_plan/` and the files `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py` and `tests/commands/test_iteration_plan_command.py`.

## Phase 1: A person ruling is checked as assignment would check it

## Task 1: Refuse a person ruling for a light person whose story is outside the light profile (B-1)

`writer_candidates` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py` keeps the people that `writers` passes (active, write access, every capability of the card's `needs`). Assignment's own test `is_candidate` in `scripts/lib/assignment.py` also requires that a person whose `load` is `light` fits the light profile (`fits_light`: card size in the light sizes, no gate, no excluded tag), and `rules_1_to_4` honours a person ruling only for a person who passes it, so `ruling add` accepts a ruling that assignment drops silently. In `writer_candidates`, after `writers`, drop each person for whom `assignment.is_candidate` is false and add the reason `outside the light profile` to the why map of that story, so the existing refusal message (`E-ITER-RULING-INVALID`, in `scripts/lib/rulings.py` `_check_value`, which already appends the why text) names it. Build the helper `assignment.Inputs(sel=inp, selected=[], shared_scope=set(), assignees={})` as `map_13` does in `scripts/lib/mapcheck.py` (lines 270 to 273), and import `assignment` inside the function, because `assignment` imports `selection`. The only caller is `ruling_context` (`scripts/iterplan.py:426`).

Add tests to `tests/skills/iteration_plan/test_rulings.py`, using the helpers already in that file: with the sample team (`lou` has load `light`, light sizes XS and S), a run whose card for WEB-12 has size L: `ruling add --kind person --key WEB-12 --value lou` is refused with `E-ITER-RULING-INVALID`, the message names the light profile and no row is written to `rulings.tsv`; the same command for a story whose card has size S is accepted (paired). Reproduce first: run the L case on the old code and record that it is accepted (`ok id=R1`).

Acceptance criteria:
- `scripts/lib/selection.py` `writer_candidates` removes a light person who fails `assignment.is_candidate` from the candidates of that story and records `outside the light profile` in `candidate_why`; `assignment` is imported inside the function.
- The refusal test for the size L story fails on the code before the change (the ruling is accepted) and passes after it, with `E-ITER-RULING-INVALID`, the light profile named in the message and no row written; the paired size S case is accepted.
- The existing tests of `tests/skills/iteration_plan/test_rulings.py` (missing capability, no write access, a person who left, no cards yet, earlier person rulings ignored) and `tests/skills/iteration_plan/test_assign.py` still pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:426

## Task 2: Judge no story whose card file is still an unfilled stub (M-1)

`writer_candidates` only checks that `cards/batch-*.md` files exist. A stub file written by `prepare` still holds fill markers and its first line `Status: incomplete`, so a card field such as `needs` reads `{{RF_PLACEHOLDER:needs}}`, nobody has that capability and every person ruling is refused with `person: 'kim' is not a candidate for WEB-13 (lacks {{RF_PLACEHOLDER:needs}})`; the old code accepted it. In `writer_candidates` in `scripts/lib/selection.py`, find the batch files that are still stubs, that is a file whose text matches `FILL` (the fill-marker pattern of `scripts/lib/workers.py`, line 40) or whose first line equals `STUB_FIRST_LINE` (same file, line 45), parse each with `cards.parse_cards`, and give the stories of those files no entry in either returned map, so `_check_value` judges nothing for them. Stories of filled files are still judged. Reuse `workers.FILL` and `workers.STUB_FIRST_LINE`; if the import makes a cycle, import `workers` inside the function.

Add tests to `tests/skills/iteration_plan/test_rulings.py`: (a) a card file of the real stub shape (a fill marker in the `needs` field, first line `Status: incomplete`): a person ruling for a story of that file is accepted; (b) a file whose first line is `Status: incomplete` and which holds no fill marker is also treated as not yet existing, so the ruling is accepted; (c) paired: a filled and checked file in the same run (first line not `Status: incomplete`) is still judged, so a person without write access is refused. Reproduce first: run (a) and (b) on the old code and record the refusal.

Acceptance criteria:
- `writer_candidates` returns no entry for a story whose batch file matches `workers.FILL` or starts with `workers.STUB_FIRST_LINE`, and still returns entries for stories of filled files; `writer_candidates` is still empty while `manifest.tsv`, `keys.tsv` or the card files are missing.
- Tests (a) and (b) fail on the code before the change (the ruling is refused) and pass after it; test (c) passes before and after.
- The tests of Task 1 and the existing tests of `tests/skills/iteration_plan/test_rulings.py` pass.

## Phase 2: A drift is answered only by what answers it, and the text says so

## Task 3: Let a ruling clear only the drift of the stories it names (M-3)

`unanswered_drift` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py` returns the carried drift lines only while the digest of the map and the digest of the whole `rulings.tsv` equal those of the newest read, so a ruling about another story clears the drift of WEB-12 and the plan stays built on the old data. Make the answer narrow. In `live.write`, record `"rulings_seen"` in the live read json beside `drift` and `plan_digest`: the sorted list of every ruling `id` in `rulings.read_all(run)` at the time of the read. In `unanswered_drift`: if the map digest differs, return `[]`; if the rulings digest is equal, return all the lines; otherwise return the lines whose story (the text before the first colon) is not the `key` of any ruling whose `id` is not in the read's `rulings_seen`; a read file without `rulings_seen` keeps the old rule (any change of the rulings clears it). Keep `UNANSWERED` containing the words `not yet answered`. Update the docstring of `unanswered_drift` and change the message of `stale_reason` (same file) for an unanswered drift to say both halves of the answer (F-1): `a rebuild of the map that changes the file` and `a ruling for a story of the drift`. The `--require-fresh` help text in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py` names no remedy and is not changed (F-1). `stale_reason` still reports a changed rulings file as `run live again`. The only caller of `unanswered_drift` is `_live` (`scripts/iterplan.py:1731`); the five callers of `stale_reason` (`_plan_writes`, `_brief`, `_live`, `_approve` in `scripts/iterplan.py`, `check_approved` in `scripts/lib/apply.py`) only print its message.

Add a test to `tests/skills/iteration_plan/test_ongoing_live.py` (fixtures `world`, `live_box`, helper `run_live`; the ruling row shape is the one of `test_a_ruling_answers_a_drift_that_was_reported_before`): a drift on WEB-12 (`world.board[0] = item(12, "sample-org/web", "Iteration 5")`), a first `live` that exits 1, then a `note` ruling for `WEB-13`: the next `live` still exits 1 with `E-ITER-LIVE-DRIFT` and carries the WEB-12 lines marked `not yet answered`; then a `note` ruling for `WEB-12`: the next `live` exits 0 with `drift=0`. Reproduce first: run it on the old code and record that the `live` after the WEB-13 ruling exits 0. In the same file add one assertion (F-1) that the `stale_reason` message of an unanswered drift contains both `a rebuild of the map that changes the file` and `a ruling for a story of the drift`; it fails on the old message.

Acceptance criteria:
- `live.write` stores `rulings_seen` in `live/<stamp>.json`; `unanswered_drift` clears only the lines of stories named by a ruling added after the read, clears everything when the map digest changed, and keeps the old rule for a read without `rulings_seen`.
- The new test fails on the code before the change and passes after it; `test_a_ruling_answers_a_drift_that_was_reported_before`, `test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check` and `test_a_second_drift_of_another_story_does_not_hide_the_first_one` in the same file, and `tests/skills/iteration_plan/test_brief.py`, still pass.
- The `stale_reason` message of an unanswered drift says both `a rebuild of the map that changes the file` and `a ruling for a story of the drift` (F-1); one assertion in `tests/skills/iteration_plan/test_ongoing_live.py` checks both phrases and fails on the old message.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1731

## Task 4: Say in the data file and the SKILL.md table what answers a drift (M-2, M-4)

The SKILL.md table rows for `E-ITER-LIVE-DRIFT` and `E-ITER-LIVE-STALE` (`src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`, lines 133 and 134) changed their cause, but `data/error-codes.json` (lines 192 to 205), which `SKILL.md` line 102 calls the same table, still holds the old `when` text. In `data/error-codes.json` add to the `when` of `E-ITER-LIVE-DRIFT` that `live` also reports the drift an earlier live read found while the map and the rulings are unchanged since, that is drift that no rebuild of the map and no ruling for a drifted story has answered; and to the `when` of `E-ITER-LIVE-STALE` that the newest live read found drift that nothing has answered. Keep the JSON valid and the code names, waves, effects and exits unchanged. In the two SKILL.md rows say what answers a drift in the same two phrases as the `stale_reason` message of Task 3 (F-1): `a rebuild of the map that changes the file` (a rebuild that gives the same bytes does not clear it, and neither does putting GitHub back to the value the plan was built on), or `a ruling for a story of the drift`; keep the first row's `Not a stop; rebuild from the wave the drift touches`. `src/superclaude/commands/iteration-plan.md` and `docs/user-guide/commands.md` do not state the old remedy and are not changed. Run `make sync-dev` after editing.

Add tests to `tests/skills/test_iteration_plan_protocol.py`, next to the test that compares the codes of the table and of the data file (line 215): one that the `when` text of `E-ITER-LIVE-DRIFT` and of `E-ITER-LIVE-STALE` in `data/error-codes.json` names the drift that nothing has answered, and one that the two SKILL.md rows say a rebuild of the map must change the file. Reproduce first: run both on the old text and record that they fail.

Acceptance criteria:
- `data/error-codes.json` is valid JSON and the `when` text of both codes names the unanswered drift; `SKILL.md` lines for the two codes say that a rebuild must change the map file and that a ruling must name a story of the drift; code names, waves, effects and exits are unchanged.
- Both new tests fail on the text before the change and pass after it; the existing code-set comparison test in the same file still passes.
- `make sync-dev` and `make verify-sync` exit 0.
