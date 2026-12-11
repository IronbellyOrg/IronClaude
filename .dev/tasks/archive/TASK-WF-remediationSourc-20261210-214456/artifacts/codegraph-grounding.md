# Codegraph grounding: TASK-WF-remediationSourc-20261210-214456

## Run state

| field | value |
|---|---|
| index_state | fresh for this checkout (HEAD 199aa3860), checked 2026-12-10T20:33Z, no changes since |
| worktree_root / projectPath | /home/coder/workspaces/worktrees/IronClaude/Coordinator |
| access | mcp (codegraph 1.6.2 = pin) |
| graph tokens | graph:ambiguous (observe, check, send; pinned by file) |
| base of this plan | origin/integration f4aa02101, which the index does not cover. Files unchanged between HEAD and integration (git diff --quiet): src/superclaude/cli/sweep/classify.py, report.py, src/superclaude/cli/asks/store.py, tests/sweep/test_classify.py, test_report.py, test_cli_contract.py. Changed: relay.py, models.py (comment at :233 only), WORKER-CONTRACT.md (lines 99-104 only), tests/asks/test_asks.py. Changed files were read from a `git archive origin/integration` extraction at /tmp/integ-src (Grep and Read floor). |

## Resolved symbols (line numbers at origin/integration)

| symbol | file:line | how resolved |
|---|---|---|
| `TranscriptTail.ask_coverage_unknown` / comment | src/superclaude/cli/sweep/models.py:244 / :242-243 | Grep on /tmp/integ-src |
| `SessionRow.ask_coverage_unknown` | src/superclaude/cli/sweep/models.py:281 | Grep on /tmp/integ-src |
| `classify_all` Orca rows / unjoined loop / `stale` / field | src/superclaude/cli/sweep/classify.py:1056-1059 / :1068-1093 / :1075 / :1090 | codegraph + Read (file unchanged) |
| `_ask_coverage` / report line / module docstring | src/superclaude/cli/sweep/report.py:899-919 / :406-414 / :23-26 | Read (unchanged) |
| `observe` closing loop | src/superclaude/cli/asks/store.py:85-147 (:135-145) | Read (unchanged) |
| `coverage_unknown` / `_scan` / `check` | src/superclaude/cli/asks/relay.py:70-97 / :308-323 / :326-342 | Read on /tmp/integ-src |
| contract S14 / answered / precheck rule | src/superclaude/core/WORKER-CONTRACT.md:145 / :150 / :157 | Grep on /tmp/integ-src |
| `payload_of` (scope.runs=[RUN]) | tests/asks/test_asks.py:44-56 | Read of `git show origin/integration:tests/asks/test_asks.py` |

## Dependents

From .dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/impact/impact.md (same symbols, same index):
- `classify_all`: production caller `run` in src/superclaude/cli/sweep/commands.py; 25 test callers (tests/sweep/test_probes_allowlist.py, test_report.py, test_classify.py, test_terminal_ask.py).
- `_ask_coverage`: `to_json` (report.py:1030); JSON shape pinned by tests/sweep/test_cli_contract.py:1051-1055 and three exact-dict tests in tests/sweep/test_report.py (:770-774, :783-787, :797-801).
- `observe`: `_scan` in relay.py; positional test callers in tests/asks/test_asks.py and tests/paid/test_terminal_asks_real.py.
- Resolution values: only src/superclaude/cli/asks/store.py reads or writes the ask-ledger `resolution` (Grep over src/ and tests/).

## Pre-check

Run 2026-12-10T21:52Z, same readiness record (no new check).

- Files named by tasks exist on origin/integration: the five source files, WORKER-CONTRACT.md, tests/sweep/test_classify.py, test_report.py, test_cli_contract.py, tests/asks/test_asks.py, tests/asks/test_run_discovery.py (git cat-file).
- Symbols and lines resolve as in "Resolved symbols"; probes.py:949 holds the coverage expression on integration; make_ctx at tests/sweep/test_classify.py:136-144 has a 6 h window.
- A type checker is configured on integration (pyproject.toml `[tool.mypy]`, mypy in dev dependencies), so Task 6's type-check criterion applies.
- Dependents not named by any task: `to_json` (report.py:1030) calls `_ask_coverage` and needs no change. None missing.
- Count: 6 tasks checked, 0 unresolved files, 0 unresolved symbols, 0 missing dependents.
