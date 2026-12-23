# Codegraph grounding

Carried over from the package this one replaces (`TASK-WF-inboxListing-20261223-150208`); the repair changed no file or symbol name.

## Run state

- index_state: fresh
- checked_at: 2026-12-23T15:02Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2
- access: mcp
- tokens: none

## Resolved symbols

| Symbol | Where (read in this run) |
|---|---|
| `inbox_peek_argv`, `parse`, `read`, `EXCLUDED_SENDERS` | `src/superclaude/cli/sweep/inbox_source.py:47`, `:73`, `:143`, `:42` |
| `ORCA_INBOX_PEEK`, `check_inbox_peek`, `check`, `_matches` | `src/superclaude/cli/engine/allowlist.py:91`, `:98`, `:50`, `:41` |
| `inbox_peek` (unchanged) | `src/superclaude/cli/sweep/probes.py:534` |
| add-only removal of inbox rows (unchanged) | `src/superclaude/cli/coord_watch/changes.py:452` |
| `inbox_argv`, its mutation test, the process-start test | `tests/engine/test_callsite_static.py:257`, `:284`, `:307` |
| `argv_literals` (resolves only the file's own constants) | `tests/engine/test_callsite_static.py:38` |

## Dependents

- `inbox_peek_argv` and `parse`: one caller each, `read` in the same file.
- `check_inbox_peek`: `probes.inbox_peek` and `tests/engine/test_allowlist_inbox.py`.
- `ORCA_INBOX_PEEK`: `src/superclaude/cli/sweep/module.py:414` and, in tests, `tests/engine/test_allowlist_sweep.py`, `tests/engine/test_registry_modules.py` (both splice the templates, no literal).
- `inbox_source.read`: `src/superclaude/cli/sweep/module.py:289`.

## Pre-check

- Task 1: the five files exist; the named symbols and line numbers were read. Dependents not named in the plan: `tests/engine/test_allowlist_sweep.py`, `tests/engine/test_registry_modules.py` (splice the templates) and a comment at `tests/sweep/test_module_stages.py:195`; none holds the old argv.
- Task 2: the runbook row exists at line 39.
- Count: 2 tasks checked, 0 missing files, 3 unnamed dependents, none needing a change.
