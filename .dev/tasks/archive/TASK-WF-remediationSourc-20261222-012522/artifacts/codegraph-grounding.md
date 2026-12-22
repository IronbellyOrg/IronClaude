# Codegraph grounding (sc:workflow run, issue 564)

## Run state

- index_state: stale (graph:stale): `codegraph_status` for the worktree reported 0 file changes but 275570 references pending from an interrupted index run; no init or index process was running. Same state as the troubleshoot run that produced this source (checked 2026-12-22T01:11:27Z and again 2026-12-22T01:25:00Z by the impact report).
- checked_at: 2026-12-22T01:25:00Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-564
- access: mcp; codegraph version 1.6.2 (equals the guide pin)
- Rule applied: with a stale index, rows are leads only; every symbol and file named in the plan was confirmed with Grep and Read in this session.

## Resolved symbols

- `run` (Click command, src/superclaude/cli/reflect/commands.py:336): the crash handler is `except Exception as exc:` at line 444 with the bare `raise` at line 469 (Read).
- `_write_exit_sentinel` (src/superclaude/cli/reflect/commands.py:505): called by `run` at line 475 (Read).
- `TransportEnvError` (src/superclaude/cli/swarm/transports/openai_compat.py:149) and `ModelPoolTooSmallError` (src/superclaude/cli/swarm/commands.py:618), both `RuntimeError` subclasses.
- `Verdict.BLOCKED.exit_code` (src/superclaude/cli/reflect/models.py:48) equals 2.
- tests: tests/cli/reflect/test_cli_smoke.py (existing crash test at line 295), fixtures `cli_runner`, `temp_tasklist`, `patch_git` in tests/cli/reflect/conftest.py.
- docs: docs/testing/v6.4.0/user/D09-reflect.md (line 51, Step 17 at lines 661-686) and docs/testing/v5.0.0/user/D12-reflect.md (line 30, Step 16 at lines 548-572).

## Dependents

- `run`: imported by tests/cli/reflect/test_docs_cli_parity.py (impact report, partition test); the parity test compares the Click options of `run` with docs/guides/reflect-cli-tools-guide.md, so no option may be added or removed.
- `_write_exit_sentinel`: one production caller, `run` (call site line 475 confirmed).

## Pre-check

Checked with Grep, Glob and Read after the plan was written (stale index, so no graph rows were trusted):

- Every file the five tasks name exists: src/superclaude/cli/reflect/commands.py, tests/cli/reflect/test_cli_smoke.py, docs/testing/v6.4.0/user/D09-reflect.md, docs/testing/v5.0.0/user/D12-reflect.md.
- Every symbol resolves: `run`, `_write_exit_sentinel`, `blocked` (local variable built in the crash handler), `TransportEnvError(missing: tuple[str, ...])`, `ModelPoolTooSmallError(pool_size, workers_requested)`, fixtures `cli_runner`, `temp_tasklist`, `patch_git`.
- Dependents of the touched symbols: `run` is imported by tests/cli/reflect/test_docs_cli_parity.py (Task 1 and Task 3 name it); `_write_exit_sentinel` has the single caller `run` (named in Task 1). No other test in tests/cli/reflect asserts exit code 1 for missing proxy settings (Grep for `exit_code == 1` and `delenv` found none), so no existing test needs a change; `tests/skills/test_model_alias_policy.py` is the one test that mentions the reflect test guides and is named in Tasks 4 and 5.
- Dependents that no task names: none found. The `--tmux` outer reader `_launch_tmux` reads the same sentinel and already treats a missing one as blocked (exit 2), so the sentinel write needs no change there.
