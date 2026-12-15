<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Raise the default Review Repair budget of pr-submit from 2 to 4 rounds and its hard cap from 5 to 6.

## Problem Statement

The default repair budget is 2 rounds (hard cap 5), so a PR review stops after two repair cycles unless the person passes `--max-rounds`.

## User Story

As a PR author, I want four default repair rounds and room up to six so that additional confirmed review findings can be fixed automatically.

## Proposed Solution

Set the default of `--max-rounds` to 4 and raise its hard cap to 6. Keep `--monitor 3` as the separate full-autonomy setting. The checked-in code currently sets the rounds default to 2 and the hard cap to 5; the monitor default of 3 is a different setting. Owner answer, 2026-12-02 (chat, to the question on this contradiction): "Default 4 and cap 6".

## Acceptance Criteria

- [ ] With no `--max-rounds`, four repair rounds can run when findings persist.
- [ ] The rounds hard cap is 6: `--max-rounds 6` is accepted and 7 or more is rejected with an error that names 6.
- [ ] A real-world test observes a fourth repair round, and the run stops when clean or after four rounds (the new default) if findings remain.
- [ ] `--monitor` retains its existing autonomy levels.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/pr_submit/fsm.py:31-33,45,85-88,123-137` — monitor level 3 is separate from rounds default 2 and hard cap 5; parser and error enforce the cap.
- `src/superclaude/pr_submit/loop_guard.py:19-20,47-48` — independently declared rounds default and cap, and counter default.
- `src/superclaude/commands/pr-submit.md:8,25,38,46-47,64` — command options, example and limits.
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:233-235` and `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md:17-24` — protocol defaults, cap and cycle counting; preserve fallback clamp in `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md:43-46`.
- `tests/pr_submit/test_skill_parse.py:27-41,61-63` — monitor choices and both defaults and cap; `tests/pr_submit/test_loop_guard.py:46-53,89-107` and `tests/pr_submit/test_edge_cases.py:227-232` — cycle and cap coverage. Existing explicit smaller-budget fixtures need not change solely because the default changes.
- `docs/user-guide/flags.md:179` and `docs/user-guide/commands.md:497,508` — current public option descriptions; `docs/testing/v5.0.0/user/D07-pr-submit.md:36-44,221-226` is a historical release test that pins the old values; assess it without rewriting historical results.
- Quick pass used Grep and Read; codegraph and Auggie MCP tools were unavailable. No complete repository-wide proof of absence is claimed.

## Related Issues/PRs

Possible search match, not a confirmed duplicate: #1047.

## Priority

Medium: planned feature; the existing explicit `--max-rounds 4` provides a workaround for the default budget.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:implement` directly from this issue; then `/sc:pr-submit --monitor 3`. Do not run `/sc:workflow`. The explicit monitor level is the current full-autonomy setting, not a round count.

Steps, in order:

- Step 1: Update the rounds default and hard cap in `src/superclaude/pr_submit/fsm.py` and `src/superclaude/pr_submit/loop_guard.py`, including validation and error text. Preserve monitor levels, the counter gate and the fallback clamp in `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md`.
- Step 2: Update `src/superclaude/commands/pr-submit.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md`, `docs/user-guide/flags.md` and `docs/user-guide/commands.md`; assess the historical `docs/testing/v5.0.0/user/D07-pr-submit.md` without changing historical claims. Change distributable primitives in `src/superclaude` only, then run `make sync-dev`; never stage `.claude/`.
- Step 3: Update `tests/pr_submit/test_skill_parse.py`, `tests/pr_submit/test_loop_guard.py` and `tests/pr_submit/test_edge_cases.py` for the new default and boundary; perform the live test below and regression gate. Owner decision 2026-12-02: default 4 and hard cap 6 (replacing the current default 2 and cap 5); explicit budgets from 1 to 6 remain valid.

## Test plan

- Tests to add or change: pin `parse_args([]).max_rounds == 4`, acceptance of 4 and 6 and rejection of 7 in `tests/pr_submit/test_skill_parse.py`; exercise four successive repair cycles and halt with residual findings in `tests/pr_submit/test_loop_guard.py` and move the 5-round boundary case in `tests/pr_submit/test_edge_cases.py` to the new cap of 6. Preserve tests of lower explicit budgets and fallback behavior.
- Real-world test: in a disposable test branch on the fork, create a PR marked do-not-merge containing at least four independently verifiable, repairable defects. Arrange with an available configured reviewer for one new valid medium-or-higher finding after each of the first three fix pushes, and a fourth finding after the third push; do not supply `--max-rounds`. With the updated command installed and the PR branch checked out at its head, run `/sc:pr-submit --pr <number>` in a normal session. Observe the round counter and PR history: a fourth fix commit and push must occur, not a stop at round 3; after a clean review it stops clean, or with further residual findings it stops after the fourth round (the new default budget). Close the disposable PR after recording evidence; do not merge. Assumption: an available reviewer can be arranged to deliver distinct attributable findings sequentially; if not, record the live test as blocked rather than claiming success. Avoid the silent-review fallback, which clamps the budget to one.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync` must pass.
- How a reviewer verifies: inspect the test results, the run's counter/status and the disposable PR's four fix commits and review sequence; confirm the run used no `--max-rounds` override.

<!-- sc:issue:create template=issue-feature-simple -->
