# Codegraph grounding (workflow run for issue 1402)

## Run state

- index_state: fresh (`codegraph_status`: Changes since index 0 added, 0 modified, 0 removed; 5,828 files, 74,575 nodes)
- checked_at: 2026-12-22T22:31:05Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1402
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1402
- access: mcp (`SUPERCLAUDE_CODEGRAPH_PRIMITIVES` unset)
- tokens: none

## Resolved symbols

Rows are leads; each path below was then read with Read before a task named it (the same files were read for the design step on the same index).

| Symbol or file | Location | Used by tasks as |
|---|---|---|
| `review_group`, module loop | `src/superclaude/cli/review/__init__.py:15, 19-39` | registration point for `handoff_cmd` (impact depth 1: `src/superclaude/cli/main.py` only) |
| `panel.resolve`, `validate_panel`, `select_env`, `_PANEL_KEYS`, `_SLOT_KEYS` | `src/superclaude/cli/review/panel.py:585, 160, 505, 37, 46` | reused unchanged |
| `manifest.new_manifest`, `advance_stage`, `record_attempt`, `publish_files`, `FROZEN_FIELDS`, `PUBLISH_FILES` | `src/superclaude/cli/review/manifest.py:111, 277, 359, 513, 55, 54` | reused unchanged |
| `findings_v2.parse_block`, `V1_FIELDS`; `findings.parse_block`, `annotate`, `locate` | `findings_v2.py:179, 29`; `findings.py:311, 533, 463` | reused unchanged |
| `verify_cmd.command`, `cluster_cmd.command`, `merge_cmd.command`, `ledger.merge_round` | `verify_cmd.py:76`, `cluster_cmd.py:133`, `merge_cmd.py:71`, `ledger.py:133` | started as subprocesses, unchanged |
| `credential_scanner._SECRET_PATTERNS`, `_PLACEHOLDER_PATTERNS`, `scan_content`, `redact_output` | `src/superclaude/cli/audit/credential_scanner.py:18, 52, 124, 157` | patterns imported unchanged |
| `calls.ROW_FIELDS`, `read_calls`; `evidence.capture`; `runner_env.build_call_env`, `InputGuard`; `proxy.open_proxy`, `MAX_SLOTS`; `stats.wilson` | `src/superclaude/cli/review/decide/eval/{calls,evidence,runner_env,proxy,stats}.py` | the only imports of the eval package from `decide/eval` |
| v0 command and its pins | `src/superclaude/commands/handoff.md`; `tests/commands/test_handoff_command.py:25-71` | changed only under the owner decisions OD-1 and OD-2 |
| suites folder | `src/superclaude/cli/eval/suites/*.yaml` (17 files, none for handoff) | new `handoff_command_smoke.yaml` |
| docs rows | `docs/user-guide/commands.md:47, 256-271` | changed only under OD-12 |
| packaging | `pyproject.toml:73-82` (`include = ["src/**", ...]`) | new data files under `src/` ship with the wheel (settles design check DC-7) |
| test layout | `tests/review/test_review_*.py` (flat, no `__init__.py` under `tests/review/`) | new test files use the flat `test_review_handoff_<area>.py` names |

## Dependents

- `src/superclaude/cli/review/__init__.py` module tuple: dependents are `src/superclaude/cli/main.py` (imports the group) and `tests/review/test_review_cli.py` (lists subcommands; per the design it asserts four names are present, not an exact list: a task re-reads it before the registration lands).
- `tests/commands/test_handoff_command.py`: pins `/sc:handoff <session-log-path> [--output <file>]`, the Prompt of at most 3 non-blank lines, six phrases, no `## Activation`, no `Skill sc:`, no `src/superclaude/` path.
- Tests that name `/sc:handoff` and stay untouched: `tests/skills/test_worker_contract.py`, `tests/cli/test_coordinator_standing_interface_doc.py:108`, `tests/recommend/test_routing_refresh.py`.
- `src/superclaude/cli/issue_pipeline/handoff.py` is a different feature (issue handoff records); no task touches it.

## Pre-check

Advisory, read-only; the plan was not edited by this step. Floor used: Grep, Glob and Read (no second readiness check).

- Files named by tasks and found: `src/superclaude/cli/review/__init__.py` (tuple at lines 19 to 32), `src/superclaude/cli/review/data/review-tiers.default.json`, `src/superclaude/cli/audit/credential_scanner.py`, `src/superclaude/cli/review/decide/eval/calls.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/commands/handoff.md`, `tests/review/test_review_cli.py`, `tests/skills/test_worker_contract.py`, `tests/cli/test_coordinator_standing_interface_doc.py`, `tests/recommend/test_routing_refresh.py`, `tests/skills/test_primitive_dual_surface_lookup.py`, `tests/cli/eval/test_describe.py`, `src/superclaude/cli/eval/suites/` (17 files).
- Symbols found: `ROW_FIELDS` (`calls.py:38`), `_row_form` (`calls.py:110`), `read_calls` (`calls.py:170`), `_SECRET_PATTERNS` (`credential_scanner.py:18`), `_PLACEHOLDER_PATTERNS` (`:52`), `REDACTION_MARKER` (`:64`), `V1_FIELDS` (`findings_v2.py:29`), `validate_tiers` (`panel.py:258`).
- Start-state citations checked: `src/superclaude/cli/review/__init__.py:19`, `src/superclaude/commands/handoff.md:17`, `src/superclaude/agents/reuse-auditor.md:6`.
- Files the plan creates (do not exist yet, by design): everything under `src/superclaude/cli/review/handoff/`, `handoff_cmd.py`, the template, roles file, the skill, the 8 agent files, the suite, the new test files.
- Dependents of touched symbols that no task names: none found. `runner_env.py` has its own `_SECRET_PATTERNS` (line 70) that the plan does not use; it is a separate tuple and is not a dependent of the scanner change (the scanner is not changed).
- Open point for the executor: `tests/review/test_review_cli.py` is re-read before Task 13 (named in that task).
