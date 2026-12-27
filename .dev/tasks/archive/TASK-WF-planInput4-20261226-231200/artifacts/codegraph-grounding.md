# Codegraph grounding

## Run state

- index_state: stale (carried from the one readiness check of this run, made for the first package `TASK-WF-planInput3-20261226-221102`: the status call answered "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)")
- checked_at: 2026-12-26T22:11:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1264
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1264
- access: mcp
- token: graph:stale. No codegraph lookup was made; Grep and Read served every step.
- The worktree is at merge commit 1724d02ba, 230 commits behind origin/integration. Line numbers in the plan are those of that commit.

## Resolved symbols

| Name | Where (read in this run) |
|---|---|
| `_RequestRunTracker` and its rule that an `assistant` or `user` record ends the run | `src/superclaude/cli/sweep/probes.py:1292`, `:1306` to `:1311` |
| `tail_complete` (true only when the read reached the first byte) | `src/superclaude/cli/sweep/probes.py:1647` to `:1655` |
| `_tab_map` (reads the terminal record files; a file read, no terminal command) | `src/superclaude/cli/sweep/probes.py:1699` |
| `retry_of` | `src/superclaude/cli/sweep/classify.py:724` |
| `_person_origin` (person only when no terminal record) | `src/superclaude/cli/sweep/classify.py:1140` to `:1145` |
| `_lifecycle`, `_rule_waiting_signal` | `src/superclaude/cli/sweep/classify.py:1175`, `:394` to `:416` |
| Row ids (worker row id is the assignment) | `src/superclaude/cli/sweep/classify.py:1307`, `:1357` |
| Mark constants | `src/superclaude/cli/sweep/models.py:286` to `:299` |
| `TabMapEntry` | `src/superclaude/cli/sweep/models.py:360` |
| `WATCH_CONSUMED_FIELDS`, `QUIET_FINGERPRINT_FIELDS` | `src/superclaude/cli/sweep/contract.py:50`, `:75` |
| `REQUEST_LOOP_HEADING`, `REQUEST_LOOP_LIMITS` | `src/superclaude/cli/sweep/report.py:687`, `:699` |
| Quiet fingerprint use; degraded reasons | `src/superclaude/cli/sweep/module.py:319` to `:328`, `:356` to `:362` |
| `ProjectScope.folders`, `.main` | `src/superclaude/cli/sweep/scope.py:34` to `:43` |
| `MODULES`, `TICK_BUDGET_S`, `TICK_OVERHEAD_S` | `src/superclaude/cli/engine/registry.py:13`, `:19`, `:20` |
| Job time limits: asks 45 s, watcher 60 s | `src/superclaude/cli/asks/module.py:441`, `src/superclaude/cli/coord_watch/module.py:150` |
| `ModuleContext`, `call_timeout` | `src/superclaude/cli/engine/contract.py:60`, `:103` |
| Per-job duration in the tick summary | `src/superclaude/cli/engine/worker.py:305` to `:321` |
| Shared runner time limit `ORCA_TIMEOUT_SECONDS = 30` | the runner file under `src/superclaude/cli/engine/`, lines 16 and 138 |
| `find_coordinator_run` | `src/superclaude/cli/coord_watch/target.py:66` |
| `send_wake` | `src/superclaude/cli/coord_watch/send.py:32` |
| `_retry_of` (watcher) | `src/superclaude/cli/coord_watch/observation.py:212` |
| `session_moved`, `typed_record`, `idle_prompt` | `src/superclaude/cli/asks/decide_worker.py:191`, `:210`, `:222` |
| `_read_screen`, typed line, refusal on a moved session | `src/superclaude/cli/asks/decide_commands.py:741` to `:760`, `:801` to `:802` |
| Harness busy check, Escape step, `type_line`, options | `tests/skills/api_retry_hang_harness.py:437` to `:446`, `:645`, `:347`, `:697` |
| Kept screen pictures | `tests/asks/fixtures/decide_screen/` (8 files) |
| Contract rules | `src/superclaude/core/WORKER-CONTRACT.md:160`, `:192`, `:202`, `:207`, `:234`, `:238` |

## Dependents

| Changed thing | Dependents that must keep working |
|---|---|
| Shared runner (new optional `timeout` parameter) | every job that calls it: `tests/engine/`, `tests/asks/`, `tests/sweep/`, `tests/coord_watch/` |
| `registry.MODULES` and the sum of time limits | `tests/engine/test_registry_modules.py` (asserts 235 s), `tests/engine/test_import_boundaries.py`, `tests/engine/test_allowlist_isolation.py`, `tests/engine/test_callsite_inventory.py`, `tests/engine/test_callsite_static.py` |
| Published sweep row (new object `detail.request_loop`) and the request-loop report section | `src/superclaude/cli/coord_watch/observation.py:212`, `src/superclaude/cli/sweep/contract.py`, `tests/sweep/test_watch_contract.py`, `tests/sweep/test_api_retry.py`, `tests/coord_watch/test_observation.py`, `tests/skills/test_decide_pipeline_suite.py` |
| Harness (new option) | `tests/skills/test_api_retry_hang_harness.py`, `tests/skills/fixtures/api_retry_hang/PROVENANCE.md` |
| `WORKER-CONTRACT.md`, coordinator skill and command | every test file under `tests/` that reads the contract (Task 8 lists them), `make verify-sync`, a `plugins/superclaude/` copy if one exists |
| Runbook | `tests/engine/test_runbook.py` |

## Pre-check

Done with Grep and Read (index stale). 9 tasks checked.

- Every existing file the tasks name exists in the checkout; the cited lines of `registry.py`, `asks/module.py`, `coord_watch/module.py`, `engine/worker.py`, `sweep/module.py`, `sweep/scope.py`, `engine/contract.py`, `coord_watch/target.py`, `sweep/report.py`, `sweep/contract.py`, `coord_watch/observation.py`, `asks/decide_worker.py` and `sweep/probes.py` were re-read on 2026-12-26 and hold what the plan says.
- New paths (`src/superclaude/cli/unstick/`, `tests/unstick/`, `tests/engine/test_allowlist_unstick.py`, `tests/core/test_request_loop_recovery_contract.py`, `tests/skills/fixtures/unstick_probe/`) do not exist yet, as intended.
- Not confirmed, and left to a task that ends blocked when the answer is no: whether the installed terminal program has a bare-Escape form and a clearing form (Task 1, Task 2); whether its screen read reports unsent text while a session is busy (Task 2); how long its calls take (Task 2); whether the asks and watcher jobs can give up to 45 s (Task 6); whether a replaced attempt can still read `running` (Task 3); whether the sweep can tell a coordinator session from data it has (Task 3).
- Not confirmed: whether `tests/engine/test_import_boundaries.py` lets the new job package import from the sweep, watcher and asks packages (Tasks 5 and 7 say "reuse"); the executor reads that test first.
- Dependents no task names: none found beyond the table above.
