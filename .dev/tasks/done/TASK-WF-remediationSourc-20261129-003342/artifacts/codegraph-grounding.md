# Codegraph grounding (sc:workflow run for the issue 879 remediation)

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-11-28T22:27:52Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-879
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-879
- access: mcp (lookup tools listed); codegraph --version 1.6.2 equals the pin
- tokens: none for the Python files; graph:unlisted does not apply. The launcher `src/superclaude/skills/ccsession-tag/ccsession` is bash and is not indexed: it was read directly (Read) and by Grep.

## Resolved symbols

- `_real_launch` — tests/unit/test_ccsession_tiers.py:1951-1995 (also a second definition in a finished task's scratch artifacts under .dev/tasks/done, not part of the change)
- `_isolated` — tests/unit/test_ccsession_tiers.py:111-137 (autouse fixture; no call edges because pytest applies it implicitly)
- `shim_upstream_problem` — src/superclaude/skills/ccsession-tag/models.py:825-847 (not changed)
- `_launch_env` — tests/unit/test_ccsession_tiers.py:391 (exists already; the plan must not define a second one)
- `_free_local_port` — tests/unit/test_ccsession_tag.py:349 (defined above the refusal test)
- `test_launch_refuses_a_shim_address_as_upstream` — tests/unit/test_ccsession_tag.py:356 (pins the refusal text and exit 1, assertions 397-401)
- `setup_shim` — src/superclaude/skills/ccsession-tag/ccsession:1181 (branch under change at 1204-1208)

## Dependents

- `_real_launch` callers (codegraph_callers, def-line rows, read directly by the troubleshoot run): test_a_busy_shim_is_never_stopped_by_a_new_launch (tiers:2120), test_every_shim_launch_gets_the_port_for_its_settings (tiers:2506), test_tiers_off_launch_never_takes_over_a_tier_shim (tiers:2485), test_upgraded_code_starts_a_new_shim_and_keeps_the_old (tiers:2531); depth-2 dependent test_forced_in_window_shim_port_is_skipped (tiers:2093); two historical callers in .dev/tasks/done scratch artifacts, which are not part of the change.
- `_isolated`: every test in tests/unit/test_ccsession_tiers.py (autouse).
- `shim-upstream-check` CLI contract: one launcher consumer (ccsession:1202-1208); one pinned test (tests/unit/test_ccsession_tag.py:356, assertions 397-401).
- Full impact report: .dev/troubleshoot/bug-ccsession-test-helper-reallaunch-copies-20261128212052/impact/impact.md

## Pre-check

Checked 2026-11-28 by Read, Grep and the troubleshoot run's codegraph lookups (no new readiness check): every file the five tasks name exists (src/superclaude/skills/ccsession-tag/ccsession, local-gateway-alias-proxy.py, tests/unit/test_ccsession_tiers.py, tests/unit/test_ccsession_tag.py, CHANGELOG.md); the insertion anchors exist (`test_launch_refuses_a_shim_address_as_upstream` at tests/unit/test_ccsession_tag.py:356, followed by `test_nested_launch_forwards_to_the_gateway_not_the_parent_shim` at :406; `_real_launch` at tests/unit/test_ccsession_tiers.py:1951, followed by `test_free_port_clear_of_skips_a_port_in_the_shim_window` at :1998); exactly one `def _launch_env` exists (tiers:391); the Makefile targets `sync-dev` (line 109) and `verify-sync` (line 166) exist; `make lint` is `lint: lint-architecture` (Makefile line 48), so the ruff check named in the tasks runs through `uv run ruff check`. Dependents: the four `_real_launch` callers and the depth-2 `test_forced_in_window_shim_port_is_skipped` are named in Task 4; no dependent of the touched symbols is left unnamed. Out-of-plan sibling sites (same-shape `os.environ.copy()` uses in the test files; the `resolve` wording at ccsession:1387) are named in the Constraints as out of scope. A baseline run of tests/unit/test_ccsession_tiers.py before the change was started in the background at the story level (output outside the package).
