# Codegraph grounding: TASK-WF-plan01Runner-20261226-132233

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-26T13:23:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- access mode: MCP (`codegraph_status`), one check for this run
- tokens: none for the readiness check. The lookups below were done with Grep and Read (the floor), because every symbol was already located and read for the design document in this session; no graph row is used as a citation.

## Resolved symbols

Every row was confirmed by Grep for the definition line and, where a body is relied on, by Read.

| Symbol | File and line | Read |
|---|---|---|
| `ClaudeProcess` | `src/superclaude/cli/pipeline/process.py:72` | lines 72 to 186 |
| `ClaudeProcess.build_command` | `src/superclaude/cli/pipeline/process.py:134` | adds `--no-session-persistence` at line 152; drops the permission bypass and `--tools default` when `reviewer_profile` is true (lines 150 to 154) |
| `ClaudeProcess.build_env` | `src/superclaude/cli/pipeline/process.py:168` | starts from `os.environ.copy()` at line 178 |
| `build_call_env` | `src/superclaude/cli/review/decide/eval/runner_env.py:329` | lines 329 to 363; sets all model variables to one id at line 358 |
| `gateway_credentials` | `src/superclaude/cli/review/decide/eval/runner_env.py:319` | lines 319 to 323 |
| `ISOLATION_ARGS` | `src/superclaude/cli/review/decide/eval/runner_env.py:66` | definition line |
| `RETRY_DELAYS` | `src/superclaude/cli/review/decide/eval/runner_env.py:41` | definition line |
| `sha256_file`, `atomic_write`, `write_json_atomic`, `redact`, `resolve_upstream` | `src/superclaude/cli/review/decide/eval/runner_env.py:155`, `:159`, `:175`, `:210`, `:248` | definition lines |
| `open_proxy`, `start`, `stop`, `ProxyHandle` | `src/superclaude/cli/review/decide/eval/proxy.py:192`, `:252`, `:270`, `:45` | definition lines only; the bodies are not read yet (the task that uses them reads them) |
| `_persisting`, `_launch` | `src/superclaude/cli/review/decide/eval/decide_arm.py:334`, `:349` | read for the design document earlier in this session |

Files that do not exist yet (all new): everything under `.dev/eval-workspaces/exp-autonomy-suite/`.

## Dependents

The plan changes no existing symbol, so no caller or dependent of existing code needs an update. The new code imports the symbols above and must keep working against them as they are at commit c57711dc0. `pyproject.toml:103` sets `testpaths = ["tests"]`, so `make test` does not collect the suite's own tests; they are run by path.

## Pre-check

Checked with Grep and Read (no new readiness check).

- Existing files the tasks name: `src/superclaude/cli/pipeline/process.py`, `src/superclaude/cli/review/decide/eval/runner_env.py`, `src/superclaude/cli/review/decide/eval/proxy.py`, `pyproject.toml`: all exist.
- Existing symbols the tasks name: 12 of 12 resolve at the cited lines (table above), including `open_proxy` at `proxy.py:192` and `stop` at `proxy.py:270`.
- New files the tasks create: all under `.dev/eval-workspaces/exp-autonomy-suite/`, none exists yet.
- Dependents of touched symbols that no task names: none, because no existing symbol is changed.
- Not checked: the bodies of `open_proxy` and `stop`; Task 8 tells its executor to read them first.

Simple plan: no (from `remediate.py complexity`, output `{"simple": false}`).
