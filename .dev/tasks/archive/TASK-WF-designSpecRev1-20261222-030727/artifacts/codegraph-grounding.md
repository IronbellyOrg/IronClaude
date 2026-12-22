# Codegraph grounding: TASK-WF-designSpecRev1-20261222-030727

## Run state

- index_state: fresh
- checked_at: 2026-12-22T03:08:10Z (regeneration run of the same workflow; status answer: 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-22T03:05:26Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-618
- access: mcp (lookup tools listed)
- tokens: none (the configuration, workflow, Makefile and Markdown files the plan edits are not indexed; Glob, Grep and Read carried them)

## Resolved symbols

The symbol resolution of the first plan of this run (package TASK-WF-designSpec-20261222-022013, archived when this plan passes its gate) is reused: the source names the same symbols, no tracked file changed since, and the index shows 0 changes.

| Source names | Resolved by | Result |
|---|---|---|
| `_run_ruff` in `tests/cli/eval/test_ban_import_rule.py` | `codegraph_node` outline | function at :39; module constants `REPO_ROOT` :34, `EVAL_PKG` :35, `PROBE_DIR` :36 |
| the two ruff-running tests of `tests/cli/eval/test_claude_process_adapter.py` | `codegraph_node` outline | `test_ruff_flags_synthetic_anthropic_import_under_cli_eval` :417, `test_ruff_passes_on_real_adapter_module` :463; `REPO_ROOT` :59, `EVAL_DIR` :60 |
| docstring of `run_validation_gates` in `src/superclaude/pr_submit/fsm.py` | `codegraph_node` outline, then Read of :538-557 | function at :542; `VALIDATION_GATES` :533, `MANDATORY_GATES` :539 |

## Dependents

| Symbol | Rows (shown/total) | resolution | Effect of the planned change |
|---|---|---|---|
| `_run_ruff` | 3/3: `test_clean_tree_passes_ruff_check` :79, `test_synthetic_import_anthropic_is_flagged_by_ruff` :99, `test_ban_message_references_fr_g1` :137, all in `tests/cli/eval/test_ban_import_rule.py` | def-line (call sites not confirmed) | the helper keeps its signature `(target: Path)` and its return type; only the command list inside it changes |
| `run_validation_gates` | 7/7: `conflict_validation_status` in `src/superclaude/pr_submit/conflicts.py:1215`, four tests in `tests/pr_submit/test_validation_gate.py` (:50, :55, :94, :111), plus two file-level import rows | def-line | docstring text only; no signature, constant or behaviour changes, so no dependent is edited |
| the two adapter tests | 0 (no other indexed file depends on `tests/cli/eval/test_claude_process_adapter.py`) | n/a | only the command list inside each test changes |

An empty or short row never means "no callers"; the lists above are call edges only.

## Pre-check

Run after the gate passed, read-only (Glob, Grep and Read; no second readiness check beyond the one status call recorded above). Result: 12 tasks checked, 0 problems.

- Files: all 28 existing files that the 12 tasks name exist (the edit targets, the seven reformat paths, the frozen scorer `src/superclaude/cli/review/decide/eval/_proc.py`, the two model scripts under `scripts/`, `tests/skills/test_worker_contract.py` and `tests/unit/test_cli_install.py`); the two new files `.ruff-version` and `scripts/ruff.sh` are absent, as they must be before Tasks 1 and 2.
- Anchors: `pyproject.toml` lines 49 (`scipy`) and 55 (`mypy`); `.gitignore` line 184 (`.ruff_cache/`); `Makefile` lines 2 (`SHELL := /bin/bash`), 50 (`uv run ruff check .`) and 55 (`uv run ruff format .`); `.github/workflows/test.yml` lines 102 and 106 (the two ruff run commands); `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` line 356 (item VG-4); `src/superclaude/pr_submit/fsm.py` line 551 (the docstring text naming `uv run ruff format --check`); `.pre-commit-config.yaml` lines 126 to 134 (comment through `files: '^(src|tests)/'`).
- Symbols and dependents: unchanged from the sections above; every dependent of a touched symbol is either unchanged by the plan or is itself a task. `tests/skills/test_worker_contract.py` and `tests/pr_submit/test_validation_gate.py` are named in Task 8 as the tests to keep green when the skill and docstring text change, and the full `make test` run in Task 11 covers any other ruff caller the search missed.
- Not covered by the graph: configuration, Makefile and Markdown files (not indexed); their line anchors were confirmed with Read, Grep and `sed -n`.
