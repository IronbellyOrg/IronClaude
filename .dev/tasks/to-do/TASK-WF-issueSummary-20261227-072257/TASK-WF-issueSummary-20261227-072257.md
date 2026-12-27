---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-072257
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Refuse a coordinator's actions on another project's sessions, worktrees, logs and issues

Source: ./source.md
Goal: A coordinator session is refused, with one line naming the rule, when it starts or stops a worker, removes a worktree, sends to or closes a terminal, reads session logs or writes on an issue of another project. The same actions inside its own project still work.

## Constraints

- A coordinator session is one whose own Orca worktree (the path part of the `ORCA_WORKTREE_ID` environment value `<repo id>::<path>`, else `CLAUDE_PROJECT_DIR`) is `.../worktrees/<project>/Coordinator`, the folder name `src/superclaude/cli/asks/decide_worker.py` (`COORDINATOR_DIR`) already uses. Every other session is never refused. A coordinator run from any other folder is not covered, and the rule text says so.
- The project is decided as `src/superclaude/cli/sweep/scope.py` does: the main checkout M and the folder `M.parent/worktrees/M.name` are both inside. Paths are compared resolved, never by string prefix.
- In a coordinator session a guarded action whose target cannot be read is refused, and so is any internal error, crash or lookup time-out while judging it (exit 2).
- The read-only question to another project's coordinator (WC-18) stays allowed.
- The guard is one standalone Python 3 file using only the standard library.
- No pull request from this plan is merged before the owner has reviewed the guard.

## Phase 1: Guard script

## Task 1: Refuse foreign worker, worktree and terminal commands

Create `src/superclaude/hooks/scripts/coordinator-project-guard.py`, a PreToolUse hook (exit 0 allow, exit 2 refuse with one stderr line `COORDINATOR PROJECT GUARD (WC-19 project scope): <what>`).

Reading a Bash command: drop heredoc bodies, but for an unquoted marker (`<<EOF`) judge each `$(...)` and backtick command in the body, which Bash runs; tests refuse one of each (F9). Then tokenize with `shlex` with the newline and `;&|()<>` as separate punctuation and quoted text kept as one word. In each simple command, find a word `orca` or `orca-ide` (bare or a path) anywhere, so `timeout`, `env`, `X=1`, `if ... then`, `(...)` and `$(...)` forms are read. Follow `cd` earlier in the command to get the folder a later command runs in; a `cd` to an unreadable folder makes that folder unknown. A command that does not tokenize and mentions `orca` is refused. A command inside `$(...)` or backticks within double quotes is judged like any other; tests refuse `out="$(orca worktree rm --worktree <foreign>)"`, its backtick form and, with Task 2, the same for a foreign `gh issue` write (F2).

Judged: `orchestration worker-start`, `orchestration worker-stop`, `worktree rm`, `terminal send`, `terminal close`. A selector (`--worktree x`, `--worktree=x`, every repeat) is inside when it is `current`, `active`, `new-child` or absent and the folder the command runs in is inside; `new-top-level` is judged by `--repo`, or without one by that folder; `path:<folder>`, `<repo id>::<folder>` or `id:<repo id>::<folder>` with the folder inside; `name:<n>` when exactly one row of `orca worktree list --json` has that name and its path is inside. Anything else (`branch:`, `issue:`, `$`, a backtick, an unknown form) is refused. `--repo` (`id:<repo id>`, `name:<n>` or `path:<folder>`) on `worker-start` is inside when exactly one row of `orca repo list --json` matches and its path is inside. A terminal handle is looked up in `orca terminal list --json` (`worktreePath`); a Dispatch or Task id in every page of `orca orchestration worker-list --json` (`resource.worktreeId`); not found, cut short or failed is refused. On `worker-start`, `--terminal <handle>` and `--retry-of <dispatch>` are looked up the same way, with or without `--worktree`, and every target named must be inside. A terminal send or close with neither `--terminal` nor `--worktree` acts on the session's own terminal and is allowed when the folder it runs in is inside; with `--worktree` that selector is judged. The one foreign send allowed: `--terminal` of a terminal in another project's `Coordinator` worktree, with no other flag than `--enter`, `--json` or `--wait-submit <s>`, whose `--text` is exactly the five-line question of `src/superclaude/core/WORKER-CONTRACT.md` section WC-18 with only the project name and the one-line question varying.

Covers: REQ-1968001, REQ-1968002

Acceptance criteria:
- `tests/hooks/test_coordinator_project_guard.py` runs the hook as a subprocess with a fake `orca` on `PATH` and temporary project folders. For each of the five commands a foreign target gives exit 2 and exactly one stderr line containing `WC-19 project scope`, and an own-project target is allowed. These fail before the change.
- Tests refuse: a second line after `cd`, `cd <foreign> && orca worktree rm --worktree current`, the wrapper forms above, `terminal close --worktree <foreign> --all`, a `<project>-x` path, a symlink leaving the project, an unreadable selector, `worker-start --terminal <foreign>` and `--retry-of <foreign dispatch>` without `--worktree`, a foreign `--repo id:` or `name:`, a lookup that fails or hangs, the peer question with any added line or word or `--interrupt`.
- Tests allow: `echo "orca worktree rm"`, a quoted-marker heredoc (F9) that quotes such a command, `id:<repo>::<own folder>`, an own `name:`, `worker-start` with `--worktree new-top-level` or `active` and with an own `--repo id:` or `name:`, the exact peer question, and any command in a session outside a `Coordinator` worktree.
- Start state: coordinator session, hook start; id: worktree id from env `ORCA_WORKTREE_ID`; lookups: 0; expected: unset falls back to `CLAUDE_PROJECT_DIR`, with neither the session is not a coordinator; evidence: ./artifacts/t1-test.md

## Task 2: Refuse foreign session-log reads and foreign issue writes

Depends on: Task 1

Log reads (`Read`, `Grep`, `Glob`, and Bash words that are paths, after expanding `~`, `$HOME`, `$CLAUDE_CONFIG_DIR`, a leading `cd` and a relative base): for `~/.claude` and `$CLAUDE_CONFIG_DIR`, a path inside `projects/<folder>` is allowed only when `<folder>` is one of the project's own. Only the folder the call names is judged, by one record per log: each log is read only up to its first record with a `cwd` field (the folder the session started in), at most the first 64 KB, and no other field is used. A folder is own when every `cwd` so read is inside the project, or, for a folder with no readable record, when its name equals the encoding (`relay.py` `_project_key`) of an existing own worktree folder. A name match alone never allows a folder whose records name a foreign path. Refused: a `Grep` or recursive Bash search whose root is `projects/` or an ancestor of it (`~`, `~/.claude`), a `Glob` whose path or pattern can reach a foreign folder, and a path with an unreadable variable that names `.claude`. The script keeps its own deadline, shorter than the registered timeout, and refuses when it passes, so a slow check never ends in an allow.

Issue writes: `gh issue` `create` (alias `new`, F4), `comment`, `edit`, `close`, `reopen`, `delete`, `lock`, `unlock`, `pin`, `unpin`, `transfer`, `develop`, and `gh api` writing calls (a non-GET method, or `-f`/`-F`/`--field`/`--raw-field`/`--input` with no method (F3)) on `repos/<owner>/<repo>/issues`. Every repository named (`--repo`/`-R` anywhere, `GH_REPO=`, issue URL, api path, the `transfer` destination) must be the repository of M's `origin` remote; with none named, the folder the command runs in must be inside the project.

Acceptance criteria:
- Tests refuse a foreign log read through each of `Read`, `Grep`, `Glob` and Bash, including a `Grep` of `~/.claude`, `cd` plus a relative path, and a foreign folder whose encoded name equals an own one; they allow an own folder, including a removed own worktree's. A test with an own folder of 500 logs, one of them 50 MB, is allowed within 2 seconds, and a check that passes the deadline exits 2.
- Tests refuse a foreign `gh issue comment` by `--repo`, `-R` before `issue`, `GH_REPO`, URL and `cd`, a `transfer` to another repository and a `gh api` write; they allow a foreign `gh issue view` and an own comment. Each refusal line contains `WC-19 project scope`.

## Phase 2: Registration and the cleanup script

## Task 3: Register, install and mirror the hook

Depends on: Task 2

Register the script in `src/superclaude/hooks/hooks.json` and `plugins/superclaude/hooks/hooks.json` under PreToolUse with matcher `^(Bash|Read|Grep|Glob)$`, run as `[ ! -f "$HOME/.claude/hooks/coordinator-project-guard.py" ] || python3 "$HOME/.claude/hooks/coordinator-project-guard.py"` so a missing file allows the call (a test runs that command with the file absent and expects exit 0, F1), placed before the last two PreToolUse entries, with a timeout longer than the script's own total lookup budget. Add it to `_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py`, copy it to `plugins/superclaude/hooks/scripts/`, and add `*.py` to the hook globs of the `sync-dev` and `verify-sync` targets in `Makefile`.

Acceptance criteria:
- `tests/cli/test_install_hooks.py` asserts the script is installed, equals its plugin copy and is registered in both `hooks.json` files.
- `make verify-sync` passes, and so do `tests/hooks/`, `tests/cli/test_install_hooks.py`, `tests/cli/test_settings_write_safety.py`, `tests/cli/test_verify_sync_hooks.py` and `tests/unit/test_cli_install.py`.
- Start state: hook registration, new session after install; id: none passed by the registration; lookups: 0; expected: the installed file runs for the four tools; evidence: ./artifacts/t3-test.md

## Task 4: Refuse cleanup of another project's worktrees

In `scripts/worktree_cleanup.py`, in a coordinator session (the definition in Constraints, read from the `env` argument of `main`), refuse each removal whose target worktree path is outside the coordinator's project: the target in `_one_worktree` (`retire`) and each entry of the `prune` removal loop. The script sees every repository Orca knows, so the checkout it runs from proves nothing. Refusal: one line naming `WC-19 project scope`, non-zero exit for `retire`, the entry skipped and reported for `prune`; no removal command runs for it.

Covers: REQ-1968003

Acceptance criteria:
- Tests in `tests/worktree_cleanup/test_safety.py` with a mocked runner, run from an own checkout: a foreign `retire` target and a foreign `prune --apply` entry run no removal command; own targets and non-coordinator sessions are unchanged. The refusal tests fail before the change.
- `tests/worktree_cleanup/` passes.

## Phase 3: Rule text

## Task 5: State the enforced boundary and its gaps

Depends on: Task 4

In `src/superclaude/core/WORKER-CONTRACT.md` section WC-19, add bullets: the refusals the hook and the cleanup script enforce in a `Coordinator` worktree session; `/sc:closeout` is not checked (its helper `settle.sh` calls Orca itself) and a coordinator MUST NOT run it for another project; other gaps: a coordinator outside a `Coordinator` worktree; commands run inside another program or script (`bash -c`, `eval`, `xargs`, `ssh`); other ways to start or steer a session (`worktree create --agent`, `terminal create`, `agent launch`, `dispatch`, `orchestration send`); `gh pr` writes and `gh api graphql`; other Claude config folders; tools other than Bash, Read, Grep and Glob, including the Monitor tool (it runs commands the guard never sees) and MCP GitHub tools. Add one matching sentence to the coordinator-scope text of `src/superclaude/core/HOW-WE-WORK.md` and copy that file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.

Covers: REQ-1968003

Acceptance criteria:
- WC-19 states each enforced refusal, the closeout gap and the other gaps, and keeps its existing clauses word for word.
- `tests/skills/test_worker_contract.py`, `tests/commands/test_routing_plugin_parity.py`, `tests/core/test_how_we_work_routing_table.py` and `tests/core/test_how_we_work_worktree_policy.py` pass.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:402
