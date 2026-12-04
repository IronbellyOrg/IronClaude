# Codegraph grounding: TASK-WF-issueSummary-20261204-053833

## Run state

- index_state: fresh (one `codegraph_status` call after a bounded wait for a running `codegraph init --yes` of this worktree to end; answer: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-04T05:40:24Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1102
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1102
- access: mcp (search, node, callers, callees, impact and files tools were listed)
- tokens: none for lookups. Markdown (command, protocol, refs, user guides) is not indexed, so those files were located with Grep and Read (the floor), which is normal evidence.
- Earlier in the run, before the build ended, the same files were located with Grep and Read. Every graph row below was cross-checked against those Read results.

## Resolved symbols

- `DEFAULT_MAX_ROUNDS` = 2: `src/superclaude/pr_submit/fsm.py:32` and independently `src/superclaude/pr_submit/loop_guard.py:19`
- `HARD_CAP_MAX_ROUNDS` = 5: `src/superclaude/pr_submit/fsm.py:33` and independently `src/superclaude/pr_submit/loop_guard.py:20`
- `MAX_ROUNDS_ERROR` = "--max-rounds hard cap is 5": `src/superclaude/pr_submit/fsm.py:45` (raised at fsm.py:136-137 in `parse_args`)
- `SkillArgs.max_rounds`, `RunConfig.max_rounds`, `build_arg_parser` (`--max-rounds` default) and the two `ctx.get("max_rounds", DEFAULT_MAX_ROUNDS)` fallbacks in `transition` (fsm.py:61, 88, 810, 819, 915) read `fsm.DEFAULT_MAX_ROUNDS`
- `loop_guard.RoundCounter.max_rounds` default reads `loop_guard.DEFAULT_MAX_ROUNDS` (loop_guard.py:48); `loop_guard.should_halt` is the shared `>=` gate
- `clamp_max_rounds(effective, hard=1)`: `fsm.py:185`, the independent single-shot decline clamp; it takes no default budget and must stay unchanged
- `conflict_action`: `src/superclaude/pr_submit/conflicts.py:1029`, with `max_rounds - round_counter < 2` at conflicts.py:974 (Tier 2 needs two remaining rounds); it takes the budget as an argument and holds no default

## Dependents

Rows are leads; the definition lines below were confirmed by Read or Grep before the plan names them. Resolution `def-line` for every graph row; no row is cited as a call site.

- `fsm.DEFAULT_MAX_ROUNDS` impact (depth 1): `build_arg_parser` fsm.py:81, `transition` fsm.py:781, `tests/pr_submit/test_conflict_e2e.py` (import at line 52, used at lines 560, 643, 809, 824, 936), `tests/pr_submit/test_skill_parse.py` (import at line 13, used at line 40)
- `loop_guard.py` is used by 2 files: `src/superclaude/pr_submit/fsm.py` (imports `should_halt` only, fsm.py:26) and `tests/pr_submit/test_loop_guard.py`
- `RoundCounter`: `tests/pr_submit/test_loop_guard.py:128` (instantiation with an explicit `max_rounds=2`)
- `parse_args`: shown 22 of 22 after one re-query at limit 100, so no truncation. Tests in `tests/pr_submit/test_skill_parse.py`, `test_monitor_arm.py:46`, `test_timeout.py` (23 and 45), `test_silence.py:147`; also `src/superclaude/pr_submit/__init__.py:1` via import
- Hard-coded budget literals in tests (Grep): `tests/pr_submit/test_skill_parse.py:38-43` (default 2, accept 5, reject 6), `tests/pr_submit/test_loop_guard.py:107` (hard cap 5 row of the fence-post matrix), `:198` (`max_rounds=5` clamp to 1), `:231` (`[1, 2, 5]`), `tests/pr_submit/test_edge_cases.py:226-238` (EC-13, `max_rounds=5`)
- Markdown that states the old numbers (Grep): `src/superclaude/commands/pr-submit.md:8` and `:47`; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:235`; `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md:18`; `docs/user-guide/flags.md:182`; `docs/user-guide/commands.md:497`; historical `docs/testing/v5.0.0/user/D07-pr-submit.md` (lines 19, 21, 36, 44, 57, 64, 216-226, 320) and `docs/testing/v5.0.0/README.md:41`
- Not touched by the change: `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md` (clamp to 1, lines 43-46, 63), `plugins/superclaude/` (has no pr-submit command or skill)

## Pre-check

Run after the Wave 3 gate passed (14 tasks, 6 phases). Advisory only; the plan was not edited by this step.

- Files named by the 14 tasks: all 19 exist in the worktree (fsm.py, loop_guard.py, conflicts.py, the command file, the protocol SKILL.md, refs/loop-guard.md, refs/auggie-fallback.md, flags.md, commands.md, D07, the v5.0.0 README, 6 test files, the residual fixture, test_worker_contract.py).
- Symbols named: `DEFAULT_MAX_ROUNDS`, `HARD_CAP_MAX_ROUNDS`, `MAX_ROUNDS_ERROR`, `clamp_max_rounds`, `conflict_action`, `RoundCounter` and the 9 named tests all resolve (one definition each).
- Dependents real: `test_conflict_e2e.py` and `test_skill_parse.py` import `fsm.DEFAULT_MAX_ROUNDS` (graph impact plus Grep); `test_conflict_sync_protocol.py:344` pins the `push_count` line of the protocol SKILL.md, which the plan leaves unchanged.
- Dependents of the touched symbols that no task edits by name: tests that build `RunConfig` without `max_rounds` (`test_autonomy_gates.py`, `test_reply_resolve.py`, `test_crash_recovery.py`, `test_finding_verify.py`, `test_run_log.py`, `test_review_retrigger.py`, `test_auggie_fallback.py`). They are covered by the full-suite run of Task 12 and the plan's rule to pin `max_rounds=2` only where a test fails because of the new default. Not yet run, so unknown whether any fails.
- Result: 0 missing files, 0 unresolved symbols, 7 test files listed as run-only dependents.
