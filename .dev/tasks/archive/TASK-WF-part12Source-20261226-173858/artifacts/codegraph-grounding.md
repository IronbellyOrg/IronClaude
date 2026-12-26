# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index)
- access: mcp
- checked_at: 2026-12-26T17:39:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- tokens: none

## Resolved symbols

All confirmed by Read at commit eb9e8aec5.

- `check_binary_available` : src/superclaude/cli/install_mcp.py:176 (runs `[binary_name, "--version"]` through `_run_command`, no name check)
- `_run_command` : src/superclaude/cli/install_mcp.py:123 (Windows: `cmd /c`)
- `_SERVER_NAME` : src/superclaude/cli/install_mcp.py:609 (`[A-Za-z0-9][A-Za-z0-9_.-]*`), used by `_run_mcp_get` at line 621
- `_parse_mcp_get_command` : src/superclaude/cli/install_mcp.py:638
- `_parse_mcp_get_headers` : src/superclaude/cli/install_mcp.py:675
- `_http_signature` : src/superclaude/cli/install_mcp.py:691
- the re-register lines: src/superclaude/cli/install_mcp.py:1265 to 1273 (`old_display`, "Re-registering", "[DRY RUN] Would re-register"), inside `install_mcp_server`
- the part 05 changelog entry: CHANGELOG.md:7 to 15
- test file: tests/cli/test_mcp_honest_results.py (the only test file that names the re-register lines, at lines 406 and 407; no test names `check_binary_available`)

## Dependents

`check_binary_available` (codegraph_callers, 4 rows; each call site confirmed by Grep and Read):

- `ensure_global_binary` : src/superclaude/cli/install_mcp.py:229 and :246, name from `req["binary"]` (today only `auggie`, line 87)
- `check_prerequisites` : src/superclaude/cli/install_mcp.py:578 (`"npx"`), :583 (the auggie requirement's `binary`), :585 (`"npm"`)
- `check_precondition` : src/superclaude/cli/recommend/plugin_eval.py:51, name from `precondition.get("binary", "")` (read from a file)

`_parse_mcp_get_command` and `_http_signature` keep their return values: the comparison at src/superclaude/cli/install_mcp.py:1248 to 1251 uses them unmasked.

## Pre-check

Checked 2026-12-26 with Glob, Grep and Read (no new readiness check).

- Task 1: `src/superclaude/cli/install_mcp.py` and `tests/cli/test_mcp_honest_results.py` exist; the block at lines 1263 to 1274 and the comparison at lines 1248 to 1251 read as the task says; `tests/cli/test_install_mcp_cli.py` and `tests/cli/test_install_mcp_registry.py` exist.
- Task 2: `check_binary_available` (line 176) and `_SERVER_NAME` (line 609) resolve; the five call sites and the one outside caller are as listed under Dependents; `tests/recommend` exists.
- Task 3: `CHANGELOG.md` holds the entry at lines 7 to 15.
- Dependents of the touched symbols that no task names: none (0).
- Count: 3 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
