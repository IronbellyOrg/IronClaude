---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261204-062107
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Raise the pr-submit default Review Repair rounds from 2 to 4 and the hard cap from 5 to 6

Source: ./source.md
Goal: `/sc:pr-submit` runs four automatic repair rounds by default, accepts `--max-rounds` up to 6 and rejects 7 with an error that names 6, while the monitor levels (0 to 3, default 3) behave exactly as before; the code, the agent-facing instructions, the current user guides and the regression tests all say the same numbers, and a real fork PR run shows a fourth repair push without a budget override.

## Constraints

- Change only the round default (2 to 4) and the hard cap (5 to 6). The monitor ordinal choices 0 to 3, the default monitor 3, `--conflict-max-tier`, `--merge-guard`, the `>=` halt gate, the attributed monotonic counting, zero-budget mode (`--max-rounds 0`) and the independent one-round clamp of the oversized-PR decline fallback stay as they are.
- The one-round clamp is triggered by the oversized-PR decline of the Augment review, not by reviewer silence. Any wording written or kept by this plan must say so.
- Edit the canonical files under `src/superclaude/`, `docs/` and `tests/` only. Development copies under `.claude/` are produced by `make sync-dev`; never edit them by hand and never stage anything under `.claude/`.
- Do not bundle issue 1047 (the whole-run draft merge-guard bug); it shares `src/superclaude/commands/pr-submit.md` but is a separate defect.
- Do not rewrite recorded release results in `docs/testing/v5.0.0/`.
- The live run in the last task opens a disposable PR on `IronbellyOrg/IronClaude` only. It never targets `SuperClaude-Org/SuperClaude_Framework`, never merges, and uses no `--max-rounds` override.
- Reviewer availability for the live run is unknown. If a fourth attributable repair round cannot be obtained, the result is recorded as blocked and never reported as success.
- The feature PR itself (the implementation branch, opened with `/sc:pr-submit --monitor 3`) is not a task of this plan: the implementation stage submits it after the last task. The disposable PR of Task 14 is evidence only and is never the feature PR.
- No security or data-migration change is needed: a larger budget authorizes more of the same repair work and no new permission.

## Phase 1: Round budget in the Python core

## Task 1: Set the FSM round defaults, hard cap and parser error to 4, 6 and 6

In `src/superclaude/pr_submit/fsm.py` change `DEFAULT_MAX_ROUNDS` (line 32) from 2 to 4, `HARD_CAP_MAX_ROUNDS` (line 33) from 5 to 6, and `MAX_ROUNDS_ERROR` (line 45) to `"--max-rounds hard cap is 6"`. Update the `parse_args` docstring (line 128) that says "hard cap of 5". `SkillArgs.max_rounds` (line 61), the `--max-rounds` argument default in `build_arg_parser` (line 88), `RunConfig.max_rounds` (line 915) and the two `ctx.get("max_rounds", DEFAULT_MAX_ROUNDS)` fallbacks in `transition` (lines 810 and 819) already read `DEFAULT_MAX_ROUNDS`; leave them reading the constant. Leave `clamp_max_rounds` (line 185, default `hard=1`), `should_halt_rounds`, `DEFAULT_MONITOR` and the monitor `choices=[0, 1, 2, 3]` unchanged.

Acceptance criteria:
- `parse_args([]).max_rounds` and `SkillArgs().max_rounds` and `RunConfig().max_rounds` are 4; `parse_args(["--max-rounds", "6"]).max_rounds` is 6; `parse_args(["--max-rounds", "7"])` raises `ValueError` whose message is exactly `--max-rounds hard cap is 6`.
- `parse_args(["--max-rounds", "0"]).max_rounds` is 0 and `parse_args(["--max-rounds", "-1"])` still raises the `>= 0` error; `parse_args([]).monitor` is still 3.
- No other text in `src/superclaude/pr_submit/fsm.py` still states a default of 2 or a cap of 5 (a Grep for `hard cap` and `default` over the file finds only the new numbers).
- Dependents that read the constants keep working: `tests/pr_submit/test_skill_parse.py` and `tests/pr_submit/test_conflict_e2e.py` import `DEFAULT_MAX_ROUNDS` from this module and are updated in Tasks 9 and 12.

## Task 2: Set the loop guard defaults to 4 and 6 and fix its docstring

In `src/superclaude/pr_submit/loop_guard.py` change `DEFAULT_MAX_ROUNDS` (line 19) from 2 to 4 and `HARD_CAP_MAX_ROUNDS` (line 20) from 5 to 6; `RoundCounter.max_rounds` (line 48) reads the constant. The `should_halt` docstring (lines 26 to 28) uses `max_rounds=2` only as a worked example of the `>=` gate; keep the gate unchanged and keep the example as an explicit-budget example, worded so it does not read as the default. Do not touch `should_halt`, `user_label`, `on_rereview` or `vanished_rereview`.

Acceptance criteria:
- `loop_guard.DEFAULT_MAX_ROUNDS == fsm.DEFAULT_MAX_ROUNDS == 4` and `loop_guard.HARD_CAP_MAX_ROUNDS == fsm.HARD_CAP_MAX_ROUNDS == 6`, so the two independently declared copies agree.
- `RoundCounter().max_rounds` is 4, and `RoundCounter(max_rounds=2)` still behaves as in `test_t_vanished_mono_irrevocable` in `tests/pr_submit/test_loop_guard.py` (line 128).
- `should_halt(4, 4)` is true and `should_halt(3, 4)` is false.

## Phase 2: Agent-facing instructions

## Task 3: Update the pr-submit command file option default, cap and argument hint

Depends on: Task 1

In `src/superclaude/commands/pr-submit.md` change the `argument-hint` (line 8) from `[--max-rounds N≤5]` to `[--max-rounds N≤6]` and the options table row (line 47) from default 2 and "hard cap 5 (reject >5)" to default 4 and "hard cap 6 (reject >6)". Keep the example on line 38 (`--monitor 3 --max-rounds 3`), which is an explicit smaller budget. Leave every `--monitor` row (default 3, levels 0 to 3) and the `status` enum text untouched.

Acceptance criteria:
- `src/superclaude/commands/pr-submit.md` shows `N≤6` in `argument-hint` and a `--max-rounds N` row with default 4 and hard cap 6 (reject >6); a Grep for `hard cap 5`, `N≤5` and `reject >5` over the file finds nothing.
- The `--monitor` rows still read default 3 with levels 0 to 3, so the monitor levels are unchanged.
- The text agrees with `MAX_ROUNDS_ERROR` and the defaults of Task 1.

## Task 4: Update the protocol skill option bounds

Depends on: Task 1

In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` change the `--max-rounds` row of the inputs table (line 235) from "No (default 2, hard cap 5)" and "Reject `> 5`" to "No (default 4, hard cap 6)" and "Reject `> 6`". Read the other round statements in the file (lines 85, 262, 270, 308 to 312) and change only a statement that names the old default or cap; the invariants `push_count <= max_rounds + 1`, `rereview_request_count <= max_rounds` and "HALT at `round_counter >= max_rounds`" are expressed in terms of `max_rounds` and stay as written.

Acceptance criteria:
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` states default 4, hard cap 6 and "Reject `> 6`" on the `--max-rounds` row, and a Grep for `hard cap 5` and ``Reject `> 5` `` over the file finds nothing.
- The pinned wording that `tests/skills/test_worker_contract.py` and the pr-submit protocol tests under `tests/pr_submit/` (for example `test_merge_guard_protocol.py` and `test_conflict_sync_protocol.py`) read from this file is unchanged, so those tests still pass.
- The monitor ordinal text (L0 to L3, default 3) is unchanged.

## Task 5: Update the loop-guard reference default and cap and keep the fallback reference unchanged

Depends on: Task 1

In `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md` change the sentence "Default 2, hard cap 5." (line 18) to "Default 4, hard cap 6." Keep the worked example of the `>=` gate (lines 24 to 26, "At `max_rounds=2` the counter reaches exactly 2 and exactly 2 pushes occur") but make clear it is an explicit-budget example. Do not edit `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md`: its clamp to one round (lines 43 to 46 and 63) is the oversized-PR decline fallback and stays independent of the default.

Acceptance criteria:
- `refs/loop-guard.md` says "Default 4, hard cap 6." and a Grep for `Default 2` and `hard cap 5` over `src/superclaude/skills/sc-pr-submit-protocol/` finds nothing.
- `refs/auggie-fallback.md` is byte-identical to its state before this plan, and the `effective_max_rounds := min(effective_max_rounds, 1)` clamp text in `refs/loop-guard.md` (line 50) is unchanged.
- A Grep for `src/superclaude` over the three edited primitive files adds no new hit (the repository rule against hardcoded `src/superclaude/` paths in installed primitives).

## Phase 3: Current user documentation

## Task 6: Update the flags guide option row

Depends on: Task 1

In `docs/user-guide/flags.md` change the `--max-rounds` row (line 182) from "Number (default `2`, hard cap `5`)" to "Number (default `4`, hard cap `6`)". Read the paragraph on line 187 and keep it unchanged unless it names the old default or cap: its statements that Tier 2 conflict resolution needs "at least two remaining rounds" and that `--max-rounds 1` cannot fund Tier 2 resolution remain true and are about explicit budgets.

Acceptance criteria:
- The row at the `--max-rounds` entry of `docs/user-guide/flags.md` reads default `4` and hard cap `6`, and no other line of the file names a default of 2 or a cap of 5 for `--max-rounds`.
- The monitor default (`3`) and the conflict cap default (`0`) sentences on line 187 are unchanged.

## Task 7: Update the commands guide synopsis

Depends on: Task 1

In `docs/user-guide/commands.md` change the `/sc:pr-submit` synopsis (line 497) from `[--max-rounds N≤5]` to `[--max-rounds N≤6]`. Keep the example on line 517 (`--max-rounds 2`), an explicit budget used with `--conflict-max-tier 2`.

Acceptance criteria:
- The synopsis in `docs/user-guide/commands.md` shows `N≤6` and matches the `argument-hint` written in Task 3.
- The line 517 example is unchanged and still valid, because 2 is within the accepted range.

## Task 8: Mark the v5.0.0 release checks as historical without rewriting their results

Depends on: Task 1

`docs/testing/v5.0.0/user/D07-pr-submit.md` (lines 19, 21, 36, 44, 57, 64, 216 to 226, 320) and the D07 row of `docs/testing/v5.0.0/README.md` (line 41) record the v5.0.0 behavior: default 2, hard cap 5, `--max-rounds 6` refused. Leave every step, command and expected result as recorded. Add one short note near the top of `docs/testing/v5.0.0/user/D07-pr-submit.md` saying that its expected values describe the v5.0.0 release and that later releases use a default of 4 and a hard cap of 6 (issue 1102), so a re-run against a newer install must use the new values.

Acceptance criteria:
- `git diff` of `docs/testing/v5.0.0/user/D07-pr-submit.md` shows only the added note, and `git diff` of `docs/testing/v5.0.0/README.md` shows no change.
- The added note names the old values (default 2, cap 5) and the new values (default 4, cap 6) and the issue number 1102.

## Phase 4: Regression tests

## Task 9: Update the parser tests for the new default and cap

Depends on: Task 1

In `tests/pr_submit/test_skill_parse.py` update `test_t102_max_rounds_default_and_cap` (lines 38 to 43): the default assertion becomes `parse_args([]).max_rounds == DEFAULT_MAX_ROUNDS == 4`, an explicit `--max-rounds 6` is accepted and returns 6, and `--max-rounds 7` raises `ValueError` whose message equals `--max-rounds hard cap is 6` (use `pytest.raises(ValueError, match=...)` as the file does). Also assert that `--max-rounds 5` is still accepted. Update the module docstring (lines 3 and 4) that says `default=2` and `hard cap=5, reject >5`. Leave `test_t_max_rounds_zero_allowed` (zero and negative budgets), `test_t101_monitor_choices_valid`, `test_t101_monitor_choice_invalid_rejected` and `test_t103_default_monitor_three_armed` unchanged so the monitor levels stay pinned.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_skill_parse.py -v` passes, including the changed test and the unchanged zero-budget and monitor tests.
- The tests fail if `DEFAULT_MAX_ROUNDS` is set back to 2 or the cap back to 5 (the 4, 6 and 7 assertions would break).

## Task 10: Add the four-round and six-round loop-guard cases

Depends on: Task 2

In `tests/pr_submit/test_loop_guard.py` add: a default-budget case that builds `RunConfig` without `max_rounds` and enough residual re-review cycles (using the existing `_run` helper at line 30 or the same pattern and the fixture `tests/pr_submit/fixtures/round-sequence-residual-x3.json` where it fits) and asserts `round_counter == 4`, `push_count == 4` and `state == MonitorState.HALT_MAX_ROUNDS`; a case where the findings clear on the third cycle under the default budget and the run ends `TERMINAL_CLEAN` before the budget is spent; and a new row for `max_rounds=6` with excess residuals asserting counter 6 and exactly 6 pushes, added to the fence-post matrix parametrization (lines 70 to 107) next to the existing `max_rounds=5` row, which stays. Add one assertion that `loop_guard.DEFAULT_MAX_ROUNDS == fsm.DEFAULT_MAX_ROUNDS` and `loop_guard.HARD_CAP_MAX_ROUNDS == fsm.HARD_CAP_MAX_ROUNDS` so the two copies cannot drift. Update the comment on line 107 ("hard cap max_rounds=5") so it no longer calls 5 the hard cap. Keep the explicit-budget cases (`max_rounds=1`, 2, 3 and 5), `test_t_vanished_mono_irrevocable`, the decline fallback clamp test (line 198, `max_rounds=5` clamped to 1) and `test_should_retrigger_zero_edit_pair` (line 231) as they are.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_loop_guard.py -v` passes with the new default, clean-exit, six-round and constant-agreement cases and with all previous cases.
- The default-budget case fails if the default is 2 (counter would stop at 2); the six-round row checks six-round execution, and Task 9's parser test is the check that 6 is accepted and 7 rejected.
- The decline fallback test still asserts `effective_max_rounds == 1`.

## Task 11: Move the residual-findings upper-bound edge case to the new hard cap

Depends on: Task 1

In `tests/pr_submit/test_edge_cases.py` update EC-13 (`test_ec13_monitor3_maxrounds5_upper_bound`, lines 226 to 238) to use `max_rounds=6` and assert `round_counter == 6` and `push_count == 6`, and rename it and fix its docstring to `--max-rounds 6`. Leave `test_ec8_max_rounds_zero_never_remediates`, the explicit `max_rounds=2` cases (lines 83 and 88) and the fixture-driven case at line 147 unchanged.

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_edge_cases.py -v` passes and the upper-bound case runs six rounds.
- The case fails if the gate stops at 5 pushes; Task 9's parser test is the check that 6 is accepted and 7 rejected.

## Task 12: Fix every other pr_submit test that assumed the old default budget

Depends on: Task 1, Task 2

Run `uv run pytest tests/pr_submit -q` after Tasks 1 and 2. The tests that read `DEFAULT_MAX_ROUNDS` in `tests/pr_submit/test_conflict_e2e.py` (import at line 52, used at lines 560, 643, 809, 824 and 936, feeding `conflict_action` whose Tier 2 rule `max_rounds - round_counter < 2` is at `src/superclaude/pr_submit/conflicts.py:974`) are the known dependents. For any test in `tests/pr_submit/` that fails only because it assumed a default of 2, set `max_rounds=2` explicitly in that test, or change the expected value to match 4 when the test is about the default; do not change a production file to make a test pass. Tests that already pass an explicit `max_rounds` stay untouched.

Acceptance criteria:
- `uv run pytest tests/pr_submit -q` passes with no skipped or deleted test.
- `tests/pr_submit/test_conflict_e2e.py` still asserts the same action reasons (`tier1_sync`, `tier2_merge` and the sync push kinds) for its scenarios, and any edit there only pins the budget the scenario needs.
- A Grep for `DEFAULT_MAX_ROUNDS == 2` and `hard cap` over `tests/pr_submit/` finds no assertion of the old numbers.

## Phase 5: Development copies and full regression gates

## Task 13: Synchronize the development copies and run the full regression, lint and sync gates

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10, Task 11, Task 12

Run `make sync-dev` so the gitignored development copies under `.claude/` of the edited command file, protocol skill and loop-guard reference match `src/superclaude/`. Then run `make verify-sync`, `make lint` and `make test`. Fix any failure that the change caused in a file this plan edits; a failure that exists on `origin/integration` without this change is reported, not fixed. Leave everything under `.claude/` unstaged; stage the `src/`, `docs/` and `tests/` edits and `.dev/tasks` (the task package and its `artifacts/`) with `git add .dev/tasks`.

Acceptance criteria:
- `make verify-sync` reports that `src/superclaude/` and `.claude/` agree.
- `make lint` passes and `make test` passes, or each remaining failure is shown to fail identically on `origin/integration` and is named in the result.
- `git status --short` lists no path under `.claude/` as staged and no file outside `src/superclaude/pr_submit/`, `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/`, `docs/user-guide/`, `docs/testing/v5.0.0/user/D07-pr-submit.md`, `tests/pr_submit/` and `.dev/tasks` as modified by this plan.

## Phase 6: Live evidence

## Task 14: Run a disposable fork PR through four default repair rounds and record the evidence

Depends on: Task 13

Before the PR is opened, in the live session launched from this worktree, Read, read only, the command file and the protocol skill in both places the session may load them: the user-level copies `~/.claude/commands/sc/pr-submit.md` and `~/.claude/skills/sc-pr-submit-protocol/SKILL.md`, and the worktree copies under `.claude/commands/sc/` and `.claude/skills/sc-pr-submit-protocol/` that Task 13 synchronized. Do not run `superclaude install` or edit any copy outside the worktree. Confirm each copy says default 4 and hard cap 6, and record each copy read and the line read. If either user-level copy still says default 2 and hard cap 5, write `outcome: blocked` with the reason (a copy the session may load still says default 2 and hard cap 5; updating a user-level copy is outside this plan) and do not open the PR.

On a disposable branch, open a PR against the fork with `/sc:pr-submit --monitor 3` and no `--max-rounds` flag, with the repository named explicitly as `IronbellyOrg/IronClaude` on every `gh` call, so the run uses the new default of 4. Arrange sequential, distinct, verifiable review findings from the configured reviewers (Augment and Codex) so that each pushed fix is followed by an attributed re-review with a new finding, until a fourth fix push lands, then a clean re-review or the default budget ends the run. Do not use `--max-rounds`, do not merge, and close the disposable PR afterward. Write the record to `./artifacts/live-run.md`: the PR URL (it must be under `https://github.com/IronbellyOrg/IronClaude/pull/`), the branch, the exact command line, the run-log path, the sequence of fix commits and pushes with their SHAs, the final `status` value (`terminal_clean` or `terminal_max_rounds`), `round_counter`, `push_count` and the reviewers' `present`/`absent`/`incomplete` states. If a reviewer is unavailable or no fourth attributable finding can be obtained, write `outcome: blocked` with the reason and what was observed, and never describe it as a pass; do not confuse missing reviewer activity with the oversized-PR decline clamp. After the record is written, stage it with `git add .dev/tasks`, also when the outcome is `blocked`. This PR is evidence only; the feature PR is submitted separately by the implementation stage (see Constraints).

Acceptance criteria:
- `./artifacts/live-run.md` exists and records `outcome: succeeded` only if the run log shows four fix pushes (`push_count >= 4`, `round_counter == 4` or a clean exit after the fourth) with no `--max-rounds` override in the recorded command; otherwise it records `outcome: blocked` with the reason.
- The recorded PR URL is on `IronbellyOrg/IronClaude`, the PR is closed and not merged, and nothing was pushed to `master`, `main` or the upstream repository.
- The record states the final `status` and the reviewer states exactly as the run reported them.
- The record names each copy read before the PR was opened (the user-level `~/.claude/commands/sc/pr-submit.md` and `~/.claude/skills/sc-pr-submit-protocol/SKILL.md` and the worktree copies) and the line read in each; if either user-level copy shows 2 and 5, the record is `outcome: blocked` and no PR was opened.
- The record is staged (`git add .dev/tasks`) after it is written, whatever the outcome.
