# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-25T04:16:40Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1646
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1646
- access: mcp
- tokens: graph:unresolved (the status reports 231747 pending references from an interrupted index run, so caller and impact edges may be missing; callers and dependents below were found with Grep and Read, the permanent floor)

## Resolved symbols

- `build_command` (the `build` subcommand of `decide_group`): src/superclaude/cli/asks/decide_commands.py:257-324; the inner `run()` at 283-322 makes the time-based folder at 298-304.
- `_read_json` (regular, non-symlink JSON reader): src/superclaude/cli/asks/decide_commands.py:155-171.
- `_request_of` (route-side request identity check): src/superclaude/cli/asks/decide_commands.py:342-354.
- `_finish` (prints the JSON object, maps `_Stop` and `LockTimeout`): src/superclaude/cli/asks/decide_commands.py:214-237.
- `_Stop(code, reason, detail=None, extra=None)`: src/superclaude/cli/asks/decision_commands.py:432-444.
- `make_run_id`, `build_request`, `build_refusal`: src/superclaude/cli/asks/decision_decide.py:209-211, 232-286, 173-206. Not changed by this plan.
- `locked(path, lock_name, timeout)` (exclusive flock on a sidecar file): src/superclaude/cli/engine/state.py:32-62.
- Build row of the reference doc: docs/reference/decision-ledger.md:155.

## Dependents

- The only caller of `build_command` in code is the click group (`decide_group`); no Python module calls it. Found with Grep over `src` and `tests`.
- The written caller is src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:25-31 (the coordinator runs `superclaude asks decide build <ask id>`, then starts one helper on the printed `request.json`, then `route`). Its line 31 already says to reuse the printed folder after an interruption. Not changed by this plan.
- Tests that run `build`: tests/asks/test_decision_decide_commands.py (helpers `build` at 119 and `build_at` at 870; `test_build_never_follows_an_existing_run_folder` at 371 expects `run_dir_exists` for a planted link; `test_one_second_holds_two_run_folders_of_two_depths` at 930; the as-shipped tests at 1179-1208), tests/asks/test_decision_shadow.py, tests/skills/test_coordinator_decide_step.py:91 (pins the words `superclaude asks decide build` in watch.md).
- tests/asks/test_decision_decide_docs.py pins the nine `BUILD_REFUSALS` tokens against the doc section; this plan adds no token to that tuple.

## Pre-check

- Task 1 and Task 3: tests/asks/test_decision_decide_commands.py exists; the helpers `seeded`, `dispatch_ask`, `classified`, `build`, `build_at`, `route_at`, `write_result`, `result_at`, `as_shipped` and the pinned clock fixture were Read at lines 42-134, 870-881 and 1166-1168.
- Task 2: src/superclaude/cli/asks/decide_commands.py exists; `build_command`, `_read_json`, `_finish` and `locked` resolve at the lines named under Resolved symbols (Read, not graph rows).
- Task 4: docs/reference/decision-ledger.md line 155 is the `build` row (Read with sed); tests/asks/test_decision_decide_docs.py exists.
- Dependents no task names: `_built` (src/superclaude/cli/asks/decide_commands.py:909-919) lists every entry of the out-root with `glob("*")` and skips any entry without a readable `request.json`, so the `build.lock` file Task 2 adds there does not change it. tests/asks/test_decision_shadow.py is not named by a task; it is covered by the `tests/asks` run before the commit.
- Count: 4 tasks checked, 0 missing files, 0 unresolved symbols, 1 unnamed dependent (`_built`, unaffected).
