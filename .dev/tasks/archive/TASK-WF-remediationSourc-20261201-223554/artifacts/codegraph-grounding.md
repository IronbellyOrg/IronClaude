# Codegraph grounding

## Run state

- index_state: stale (the last index run never finished; 297,551 unresolved references; `codegraph status` checked 2026-12-01T22:03:02Z; no init or index process running at 2026-12-01T22:34:06Z)
- checked_at: 2026-12-01T22:34:06Z (reused from the impact check that ran earlier in this same troubleshoot run; this workflow run does not repeat the readiness check)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1030
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1030
- access: cli (codegraph MCP server disconnected in this session)
- tokens: graph:stale, graph:unlisted, graph:empty (the index holds no exact match for the bash functions named below)
- Consequence: codegraph is not used in this run; Glob, Grep and Read are the floor and count as normal evidence.

## Resolved symbols

All read directly in `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` during the diagnosis (Read, not graph):

- `load_pr` (:759-769), called at :801 (`cmd_issue`) and :875 (`cmd_audit`)
- `cmd_evidence` (:921-1078), dispatched at :1265; its PR read `tpr` at :956-958
- `cmd_entry` (:1084-1137), dispatched at :1266
- `cmd_task` (:1158-1253), dispatched at :1267; `not_reached` branch at :1194-1197
- `ev_fail` (:906-913), `issue_out` (:219-230), `task_out` (:1144-1154), `resolve_repo` (:107-121)

## Dependents

From `.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/impact/impact.md` (text search, advisory, rows are leads):

- `load_pr`: callers `cmd_issue` and `cmd_audit` in `settle.sh`; test references at `tests/skills/test_closeout_protocol.py:4100` and `:4104` (the source scan that reads function bodies by name)
- `cmd_evidence`, `cmd_entry`, `cmd_task`: each dispatched once in `settle.sh` (:1265-1267) and once in the plugin twin `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` (:1193-1195); the twin has no `load_pr`
- Other dependents of the closed token set: `check` (`settle.sh:127-158`) reads the `why` rows of `refs/settle.md` at run time; `AUDIT_WHY_TOKENS` and the four-file token test at `tests/skills/test_closeout_protocol.py:4026-4034` and `:4058-4095`; callers of `settle.sh entry` at `SKILL.md:66`, `refs/result.md:66`, `docs/designs/sc-closeout.md` (:180, :232, :359, :497, :629, :690) and `settle.sh:17`

## Pre-check

Advisory pre-check run with Glob, Grep and Read (index stale, no graph lookups), 2026-12-01 after the plan gate passed. The plan was not edited by this step.

- Files named by the tasks: all 10 exist (settle.sh, branch-landed.sh, SKILL.md, refs/settle.md, refs/result.md, templates/result.md, docs/designs/sc-closeout.md, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, the plugin settle.sh).
- Symbols named: all resolve once in `settle.sh` (`load_pr`, `cmd_evidence`, `cmd_entry`, `cmd_task`, `ev_fail`, `issue_out`, `task_out`, `resolve_repo`, `parse_pr`, `make_work`).
- Test names and helpers named: all resolve once in the test file (seven named tests, `make_world`, `update_calls`, `writes`, `install_orca`, `install_superclaude`, `clear_calls`, `orca_calls_list`, `AUDIT_WHY_TOKENS`, `EXPECTED_EVIDENCE_CALLS`, `TASK_ROW`, `WORKER_ROW`) and the parity test resolves once in `tests/commands/test_closeout_command.py`.
- Call-site counts: `SETTLE, "entry"` appears 10 times (8 get `--pr`, 2 are the unchanged `--match differs` calls: matches Task 5); `SETTLE, "task"` appears 21 times (Task 4 updates those with `--dispatch` or `--issue-done`).
- Make targets: `lint`, `sync-dev` and `verify-sync` exist in the Makefile.
- Dependents of the touched symbols that no task names: none found beyond the plugin twin (Task 7) and the design document anchors (Task 6).
- Counts: 7 tasks, 10 named files, 0 unresolved names, 0 unnamed dependents.
