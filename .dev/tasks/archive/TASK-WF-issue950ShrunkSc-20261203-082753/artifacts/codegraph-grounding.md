# Codegraph grounding (TASK-WF-issue950ShrunkSc-20261203-082753)

## Run state

- index_state: stale (MCP `codegraph_status`: 5 added, 0 modified, 5 removed since the index, caused by this run moving the abandoned W0/W2 package under .dev/)
- checked_at: 2026-12-03T08:28:30Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950-wp
- access: mcp; tokens: graph:stale, graph:empty (the hook is bash and the contract is markdown; the index holds neither). Everything below was found by Read and Grep, the permanent floor.

## Resolved symbols

- src/superclaude/hooks/scripts/worker-stop-guard.sh (255 lines): `wsg_resolve_mode` (62), payload filter block (103-121), `wsg_append` (175-203), row builder (205-253; `signals.identity`, `task_id`, `dispatch_id`, `orca_exit` already exist as null/unknown).
- tests/hooks/test_worker_stop_guard.py: version test (line 103), text test (107-110), `FIELDS` and the exact-field-set test (about 233-263), `_bin` helper (29-36), `test_orca_on_path_yes_and_no_without_running_orca` (about 306-318).
- src/superclaude/core/WORKER-CONTRACT.md: S5 row (161), "Answers and acks" paragraph with A1 to A4 (172-179), typed copy (181-185).
- tests/skills/test_worker_contract.py: phrase pins that hold the Answers and acks text ("ONE copy" about line 412; "idle, empty prompt" about lines 4734 and 4820).
- Orca `worker-list --json` real shape (read-only call from this worktree, 2026-12-03): top level `{ok, result, id, _meta}`; `result` keys `counts, page, scope, warnings, workers`; a worker row has `agentTerminalHandle, dispatchId, dispatchStatus, projection, resource, runId, taskId, terminalState, workerState`; `result.page` has `limit, total, hasMore, nextCursor`. In the first 100 rows (newest first) `dispatchStatus` was only `completed` or `failed`; the value of an open dispatch is not among them (UNVERIFIED for worker-list; `dispatch-show` showed `dispatched` for a live worker on 2026-11-30 per the requirements spec).

## Dependents

The script is named by src/superclaude/cli/install_hooks.py, src/superclaude/hooks/hooks.json, tests/cli/test_install_hooks.py, tests/cli/test_verify_sync_hooks.py and tests/hooks/test_worker_stop_guard_registration.py; these read only its path. The contract text A2/A3 timing is restated in docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md (lines 816 to 866 and 1748 name the ack timeline); that doc is out of scope and goes into the PR note as drift to follow up.

## Pre-check

Floor (Read, Grep), no new readiness check. Checked: the script and its line ranges named in Tasks 4 and 5 (payload block 103-121, elapsed arithmetic 129-135, row builder 205-253), the three W1 tests Task 7 edits (lines 103, 107-110, 233-263, read), the contract paragraph Task 1 edits (172-185, read) and the S5 row (161), the pinned phrases Task 2 names (test_worker_contract.py lines 412, 4734, 4820), and the real `worker-list` shape Task 3 relies on (read-only call). Dependents of the touched script outside the plan's file list: tests/cli/test_install_hooks.py, tests/cli/test_verify_sync_hooks.py and tests/hooks/test_worker_stop_guard_registration.py read only its path (Task 7 runs them). Unnamed dependents: docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md restates the ack timeline (out of scope, named in Constraints). 7 tasks, 0 unresolved references.
