# Codegraph grounding

## Run state

- index_state: stale (the status call answered "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)"; latest file indexed 2026-12-25T14:20:02Z)
- checked_at: 2026-12-26T22:11:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1264
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1264
- access: mcp
- token: graph:stale. No codegraph lookup was made in this run; Grep and Read served every step.
- The worktree is at merge commit 1724d02ba, 230 commits behind origin/integration. `git diff --stat HEAD origin/integration` over the files this plan names shows changes only in `src/superclaude/core/WORKER-CONTRACT.md` (3 lines, unrelated sections), `src/superclaude/cli/asks/decision_commands.py` and `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md`.

## Resolved symbols

| Name | Where (read in this run) |
|---|---|
| `_RequestRunTracker` | `src/superclaude/cli/sweep/probes.py:1292` |
| `_run_hung`, `hung_helpers`, `retry_of` | `src/superclaude/cli/sweep/classify.py:701`, `:714`, `:724` |
| `REQUEST_GAP_MAX_S`, `REQUEST_RUN_MIN`, `REQUEST_RUN_AGE_S`, `RETRY_HUNG`, `RETRY_HELPER_HUNG` | `src/superclaude/cli/sweep/models.py:286` to `:299` |
| `SessionRow.person_started`, `.retry`, `.request_run`; tab pairing `terminal_handle` | `src/superclaude/cli/sweep/models.py:370`, `:407`, `:410`, `:364` |
| Published row fields `rows[].person_started`, `rows[].detail.dimensions.retry` | `src/superclaude/cli/sweep/contract.py:61`, `:65` |
| `ModuleSpec`, `ModuleContext` (`upstream`, `params`, `state_dir`) | `src/superclaude/cli/engine/contract.py:45`, `:60` |
| `MODULES`, `TICK_BUDGET_S`, `TICK_OVERHEAD_S`, `validate` | `src/superclaude/cli/engine/registry.py:13`, `:19`, `:20`, `:35` |
| Watcher job spec (`needs=("sweep",)`, 60 s) | `src/superclaude/cli/coord_watch/module.py:146` |
| `WATCH_SEND`, `send_runner`, `checked_runner` | `src/superclaude/cli/coord_watch/policy.py:31`, `:59`; `src/superclaude/cli/asks/policy.py:97` |
| `send_wake` (ACCEPTED, REFUSED, UNCERTAIN, SKIPPED) | `src/superclaude/cli/coord_watch/send.py:34` |
| Existing terminal read and typed line | `src/superclaude/cli/asks/decide_commands.py:745`, `:759`; templates `src/superclaude/cli/asks/policy.py:85`, `:86` |
| Harness busy check (`esc to interrupt` after `STATUS_MARK`), Escape byte, `type_line`, options | `tests/skills/api_retry_hang_harness.py:438`, `:645`, `:347`, `:697` |
| Contract rules | `src/superclaude/core/WORKER-CONTRACT.md:160`, `:192`, `:202`, `:207`, `:234`, `:238` |
| Coordinator rule "Interrupt a worker..." (in a never list) | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md:115`, `src/superclaude/commands/coordinator.md:52` |

## Dependents

| Changed thing | Dependents that must keep working |
|---|---|
| `registry.MODULES` and the tick budget | `tests/engine/test_registry_modules.py:68` (asserts 235 s), `tests/engine/test_registry.py`, `tests/engine/test_import_boundaries.py`, `tests/engine/test_allowlist_isolation.py`, `tests/engine/test_callsite_inventory.py`, `tests/engine/test_callsite_static.py` |
| Published sweep row fields | `src/superclaude/cli/coord_watch/observation.py:212` (`_retry_of`), `src/superclaude/cli/sweep/contract.py`, `tests/sweep/test_api_retry.py`, `tests/coord_watch/test_observation.py` |
| `WORKER-CONTRACT.md` | 8 test files name it (for example `tests/issue_pipeline/test_brief.py`, `tests/core/test_how_we_work_routing_table.py`); `plugins/superclaude/` mirror if it holds a copy |
| Harness | `tests/skills/test_api_retry_hang_harness.py`, `tests/skills/fixtures/api_retry_hang/PROVENANCE.md` |

## Pre-check

Done with Grep, Glob and Read (index stale). 8 tasks checked.

- Every existing file the tasks name exists in the checkout. New paths (`src/superclaude/cli/unstick/`, `tests/unstick/`, `tests/engine/test_allowlist_unstick.py`, `tests/core/test_request_loop_recovery_contract.py`, `tests/skills/fixtures/api_retry_hang_clear/`) do not exist yet, as intended.
- `call_timeout` is at `src/superclaude/cli/engine/contract.py:103`; `find_coordinator_run` is at `src/superclaude/cli/coord_watch/target.py:66` (Task 6 names it through `coord_watch/module.py`, which calls it); `write_atomic` comes from `src/superclaude/cli/engine/state.py`.
- `plugins/superclaude/core/` exists, so Task 7's mirror step applies if it holds `WORKER-CONTRACT.md`.
- Not confirmed: whether `tests/engine/test_import_boundaries.py` lets one job package import another (`unstick` importing `coord_watch.target` and `sweep.probes`). Tasks 4 and 6 say "reuse"; the executor reads that test first.
- Not confirmed: the published name of the waiting, ask, lifecycle and unread fields in the sweep row (Task 3 points at `coord_watch/observation.py`, which reads them).
- Dependents no task names: none found beyond those in the table above.
