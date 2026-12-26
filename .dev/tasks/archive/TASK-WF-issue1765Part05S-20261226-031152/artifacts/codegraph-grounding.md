# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-26T03:10:28Z)
- checked_at: 2026-12-26T03:12Z
- access: mcp
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- commit read: 8188dc558
- tokens: none

## Resolved symbols

Every row was located with codegraph or Grep and then Read at the lines given.

| Symbol or passage | File | Lines |
|---|---|---|
| `EXIT_OK`, `EXIT_INVALID`, `EXIT_USAGE` | src/superclaude/cli/swarm/commands.py | 222 to 224 |
| `_finish_run` | src/superclaude/cli/swarm/commands.py | 857 to 877 |
| `_finish_failed_start` (calls `reduce_wave3` at 914, returns nothing) | src/superclaude/cli/swarm/commands.py | 880 to 947 |
| `run_cmd` | src/superclaude/cli/swarm/commands.py | 1768 |
| empty-model-list ending (`_finish_failed_start` call, shared exit) | src/superclaude/cli/swarm/commands.py | 2098, 2135 |
| failed transport ending | src/superclaude/cli/swarm/commands.py | 2261, 2281 |
| interrupted exit 130 | src/superclaude/cli/swarm/commands.py | 2443 |
| new run: result, ending, stdout line, exit | src/superclaude/cli/swarm/commands.py | 2467, 2556, 2580, 2589 to 2594 |
| `_run_resume_branch` | src/superclaude/cli/swarm/commands.py | 2820 |
| resume: result, ending, stdout line, exit | src/superclaude/cli/swarm/commands.py | 3326, 3346, 3353 to 3359 |
| `swarm status` exit rule | src/superclaude/cli/swarm/commands.py | 3513 to 3514 |
| `reduce_wave3` (accepts `started`, `finished`, `elapsed_ms`) | src/superclaude/cli/swarm/reduce.py | 536, 544 to 546, 699 to 701 |
| `ResultStatus` | src/superclaude/cli/swarm/models.py | 68 |
| `StatusPolicy` | src/superclaude/cli/swarm/models.py | 515 |
| result fields `started`, `finished`, `elapsed_ms` | src/superclaude/cli/swarm/models.py | 999 to 1001 |
| `_utc_now_iso` | src/superclaude/cli/swarm/state.py | 127 |
| skill bullets to replace | src/superclaude/skills/sc-bare-review/SKILL.md | 41 to 43 |
| wizard exit code list | src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md | 10 |
| global convention; exit code table | docs/swarm/command-reference.md | 7 to 8; 65 to 72 |
| global convention | docs/swarm/operator-runbook.md | 28 |
| completion marker passage | docs/swarm/README.md | 126 to 137 |

## Dependents

- `reduce_wave3`: codegraph shows 53 callers, 40 listed. Production callers: `run_cmd`, `_finish_failed_start`, `_run_resume_branch` (all in commands.py). `src/superclaude/cli/reflect/ensemble.py` line 405 calls it too (found by Grep; it passes no times and is not changed). The rest are tests under tests/swarm. The signature is not changed by this plan.
- `_finish_failed_start`: 1 caller, `run_cmd` (two call sites, lines 2098 and 2261).
- `_finish_run`: 3 callers, `run_cmd`, `_finish_failed_start`, `_run_resume_branch`. Not changed by this plan.
- `state.py` imports only `models` at module level (line 48), so `commands.py` can import `_utc_now_iso` at module level without a cycle.
- Callers of the command that read its exit code, found by Grep over src and scripts: the bare-review skill (SKILL.md line 41) and the wizard reference (cli-contract.md line 10; run-monitor-summarize.md lines 16 and 24 and the wizard SKILL.md line 131 expect exit 0 from a stub run that succeeds, which stays true). `scripts/run_swarm_real_e2e.sh` runs under `set -euo pipefail` and so stops on exit 3; it spends real tokens and is not run or changed here; named as a follow-up in the notes.
- Tests that pin exit 0 for a run that did not succeed: measured, 38 tests in 8 files, listed in Reference 3 of source.md. Measured on a scratch copy of src/ (removed afterwards); the checkout was not changed.
- CI lanes: none of the test files this plan edits carries the `imm` or `inv` marker (Grep for `pytestmark` and `pytest.mark.(imm|inv)` in the nine files: no hit), so no new test id is collected by two lanes unless a test is added to a marked module.

## Pre-check

Advisory, read-only, no new readiness check. Tasks 7; files named 27; all exist. Symbols named and resolved: `EXIT_OK`, `EXIT_INVALID`, `EXIT_USAGE`, `_finish_run`, `_finish_failed_start`, `run_cmd`, `_run_resume_branch`, `reduce_wave3`, `determine_status`, `ResultStatus`, `StatusPolicy`, `_utc_now_iso`, `RESULT_CONTRACT_FILENAME`, `dispatch_wave1`, `emit_contract`, `emit_done_sentinel`, `_write_swarm_state`. New names the plan introduces (not in the code today, checked with Grep): `EXIT_PARTIAL`, `RUN_STATUS_EXIT_CODES`, `_exit_run`, `_attempt_times`, `_monotonic`.

- Test names and lines the plan cites were taken from the measured run (Reference 3 of source.md) and the files: `test_commands_run.py` 333, 430, 579, 1000; `test_swarm_run_inputs.py` 185, 275, 303, 352, 428; `test_tmux_fallback.py` 228, 237; `test_raw_retention.py` 90; `test_parse_error_salvage.py` 403, 451; `test_bare_review_parity.py` 272; `test_battle_resume_20261120.py` 188, 354; `test_resume_crash_recovery.py` 693; `test_done_sentinel.py` 290, 381.
- Dependents of touched symbols that no task names: `src/superclaude/cli/reflect/ensemble.py` line 405 calls `reduce_wave3` without times. It is not a `swarm run` path and the signature does not change, so no task is needed; `tests/cli/reflect` passed in the measured run.
- A status policy with `floor` 1 alone does not make 1 of 3 partial: `determine_status` (reduce.py line 212) uses the larger of `floor` and `partial_threshold`. Task 1 names both fields.
- No test file under `tests/docs` reads `docs/swarm` (Grep: no hit).
