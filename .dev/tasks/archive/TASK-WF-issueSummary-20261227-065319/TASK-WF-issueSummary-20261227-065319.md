---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-065319
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Refuse a coordinator's actions on another project's sessions, worktrees, logs and issues

Source: ./source.md
Goal: A coordinator session is refused, with one line naming the rule, when it starts or stops a worker, removes a worktree, sends to or closes a terminal, reads session logs or writes on an issue of another project. The same actions inside its own project still work.

## Constraints

- A coordinator session is one whose own Orca worktree (the path part of the `ORCA_WORKTREE_ID` environment value `<repo id>::<path>`, else `CLAUDE_PROJECT_DIR`) is `.../worktrees/<project>/Coordinator`. This is the same folder name `src/superclaude/cli/asks/decide_worker.py` (`COORDINATOR_DIR`) already uses. Every other session is never refused. A coordinator run from any other folder is not covered, and the rule text says so.
- The project is decided as `src/superclaude/cli/sweep/scope.py` does: the main checkout M and the folder `M.parent/worktrees/M.name` are both inside. Paths are compared resolved, never by string prefix.
- In a coordinator session, anything guarded whose target cannot be read is refused.
- The read-only question to another project's coordinator (WC-18) stays allowed.
- The guard is one standalone Python 3 file using only the standard library. It never reads another project's session log content; to find whose log folder it is, it reads only the recorded working folder field.
- No pull request from this plan is merged before the owner has reviewed the guard.

## Phase 1: Guard script

## Task 1: Refuse foreign worker, worktree and terminal commands

Create `src/superclaude/hooks/scripts/coordinator-project-guard.py`, a PreToolUse hook (exit 0 allow, exit 2 refuse with one stderr line that starts `COORDINATOR PROJECT GUARD:` and names rule WC-19). For Bash calls it splits the command into simple commands with `shlex` (quoted text stays one word) and, for a command word `orca` or `orca-ide` (bare or as a path), judges `orchestration worker-start`, `orchestration worker-stop`, `worktree rm`, `terminal send` and `terminal close`. A `--worktree` value is inside the project when it is `current` or `new-child`, or `path:<folder>` or `<id>::<folder>` with the folder inside the project; `name:`, `branch:`, `issue:`, a value with `$` or a backtick, and an unknown form are refused. A `--repo` value on `worker-start` is judged the same way (`path:` only). A terminal handle is looked up in `orca terminal list --json` (`worktreePath`), and a Dispatch or Task id in every page of `orca orchestration worker-list --json` (`resource.worktreeId`), both read-only with a short timeout; not found, cut short or failed means refused. A terminal send or close with no `--terminal` acts on the session's own terminal and is allowed. A terminal send whose text starts `Read-only question for the open coordinator of` to a terminal in another project's `Coordinator` worktree is allowed.

Covers: REQ-1968001, REQ-1968002

Acceptance criteria:
- A new `tests/hooks/test_coordinator_project_guard.py` runs the hook as a subprocess with a fake `orca` on `PATH` and temporary project folders. For each of the five commands: a foreign target is refused with exit 2 and exactly one stderr line, and an own-project target is allowed. Each refusal test fails before this task (the file does not exist).
- An unreadable target is refused; a `worktrees/<project>-x` path is refused; a symlink that leaves the project is refused; a foreign command after `;` or `&&` is refused; the quoted text `echo "orca worktree rm"` is allowed; a session outside a `Coordinator` worktree is allowed.
- The WC-18 question to a peer `Coordinator` terminal is allowed; any other text to that terminal is refused.
- Start state: coordinator session, hook start; id: worktree id from env `ORCA_WORKTREE_ID`; lookups: 0; expected: unset value falls back to `CLAUDE_PROJECT_DIR`, and with neither the session is not treated as a coordinator; evidence: ./artifacts/t1-test.md

## Task 2: Refuse foreign session-log reads and foreign issue writes

Depends on: Task 1

In the same script: for `Read`, `Grep` and `Glob` calls and for Bash words that name a path under a Claude config folder's `projects/` directory (`~/.claude/projects` and `$CLAUDE_CONFIG_DIR/projects`), allow only a log folder whose name equals the encoding (every non-alphanumeric character becomes `-`, as `src/superclaude/cli/asks/relay.py` `_project_key` does) of M or of a folder in the worktree folder, or whose log files record a working folder inside the project; a read of `projects/` itself, a wildcard folder name or an unknown folder is refused. For `gh issue` with a writing verb (`create`, `comment`, `edit`, `close`, `reopen`, `delete`, `lock`, `unlock`, `pin`, `unpin`, `transfer`, `develop`) and for a writing `gh api` call on `repos/<owner>/<repo>/issues`, allow only the repository of M's `origin` remote; the repository comes from `--repo`/`-R`, an issue URL or the api path, and with none of these from the command's folder (following a leading `cd`), which must be inside the project.

Acceptance criteria:
- Tests: a foreign log folder read is refused through `Read`, `Grep`, `Glob` and Bash; an own log folder, including one of a removed own worktree, is allowed; `projects/` as a whole is refused; a look-alike folder of `<project>-x` is refused.
- Tests: a foreign `gh issue comment` (by `--repo`, by URL, by `cd`) and a foreign `gh api` issue write are refused; `gh issue view` of a foreign repository and an own-repository comment are allowed.
- Files outside `projects/` and tool calls outside a `Coordinator` session are allowed.

## Phase 2: Registration and the cleanup script

## Task 3: Register, install and mirror the hook

Depends on: Task 2

Register the script in `src/superclaude/hooks/hooks.json` and `plugins/superclaude/hooks/hooks.json` under PreToolUse with matcher `^(Bash|Read|Grep|Glob)$`, run as `python3 "$HOME/.claude/hooks/coordinator-project-guard.py"` (the form `pragmatic-subagent.js` uses with `node`), add it to `_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py`, and copy it to `plugins/superclaude/hooks/scripts/coordinator-project-guard.py`.

Acceptance criteria:
- `tests/cli/test_install_hooks.py` asserts the script is in the install list, equals its plugin copy and is registered in both `hooks.json` files.
- The existing tests under `tests/hooks/`, `tests/cli/test_install_hooks.py`, `tests/cli/test_settings_write_safety.py`, `tests/cli/test_verify_sync_hooks.py` and `tests/unit/test_cli_install.py` pass.
- Start state: hook registration, new session after install; id: none passed by the registration; lookups: 0; expected: the installed file runs for the four tools; evidence: ./artifacts/t3-test.md

## Task 4: Refuse `worktree_cleanup.py retire` for another project

In `scripts/worktree_cleanup.py`, before `main` runs a verb that removes worktrees (`retire`, and `prune` if it removes any), refuse in a coordinator session (same definition as in Constraints, read from the `env` argument) when the checkout the script acts on is not inside the coordinator's project. Refusal: one line on stderr naming WC-19, non-zero exit, no command run.

Covers: REQ-1968003

Acceptance criteria:
- Tests in `tests/worktree_cleanup/test_safety.py` with a mocked runner: foreign checkout refused with no command run; own checkout and a non-coordinator session unchanged. The refusal test fails before the change.
- `tests/worktree_cleanup/` passes.

## Phase 3: Rule text

## Task 5: State the enforced boundary and its gaps

Depends on: Task 2

In `src/superclaude/core/WORKER-CONTRACT.md` section WC-19, add bullets: the hook enforces the listed refusals in a `Coordinator` worktree session; `/sc:closeout` is not checked (its helper `settle.sh` calls Orca itself) and a coordinator MUST NOT run it for another project; other gaps: a coordinator outside a `Coordinator` worktree, commands run inside another program or script (`bash -c`, `xargs`, variables), tools other than Bash, Read, Grep and Glob, and MCP GitHub tools. Add one matching sentence to the coordinator-scope text of `src/superclaude/core/HOW-WE-WORK.md` and copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.

Covers: REQ-1968003

Acceptance criteria:
- WC-19 states each enforced refusal, the closeout gap and the other gaps, and keeps its existing clauses word for word.
- `tests/skills/test_worker_contract.py`, `tests/commands/test_routing_plugin_parity.py`, `tests/core/test_how_we_work_routing_table.py` and `tests/core/test_how_we_work_worktree_policy.py` pass.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:402
