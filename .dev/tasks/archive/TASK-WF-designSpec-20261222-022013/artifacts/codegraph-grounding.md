# Codegraph grounding: TASK-WF-designSpec-20261222-022013

## Run state

- index_state: fresh
- checked_at: 2026-12-22T02:21:37Z (status answer: 0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-22T02:16:51Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-618
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-618
- access: mcp (lookup tools listed)
- tokens: none (the configuration, workflow, Makefile and Markdown files the plan edits are not indexed; Glob, Grep and Read carried them)

## Resolved symbols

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

Run after the gate passed, read-only (Glob, Grep, Read and one `codegraph_callers` pair; no second readiness check). Result: 12 tasks checked, 0 problems.

- Files: all 27 existing files that the 12 tasks name exist (the two new files `.ruff-version` and `scripts/ruff.sh` are absent, as they must be before Tasks 1 and 2). Named anchors checked: `pyproject.toml` lines 49 (`scipy`) and 55 (`mypy`), `.gitignore` line 184 (`.ruff_cache/`), `.github/workflows/README.md` line 20, `docs/developer-guide/test-suite-and-ci.md` line 55 (the `lint` row), the `run_validation_gates` import at `src/superclaude/pr_submit/conflicts.py:34`.
- Symbols: `_run_ruff`, the two ruff-running adapter tests, `run_validation_gates`, `REPO_ROOT` in both test files resolve as listed under Resolved symbols.
- Dependents: every dependent of the touched symbols is either unchanged by the plan (`conflict_validation_status`, the four tests in `tests/pr_submit/test_validation_gate.py`, the three callers of `_run_ruff`) or is itself a task (the two adapter tests, Task 6). `tests/unit/test_cli_install.py` (lines 111 and 301 name `release-spec-template.md`) is a dependent of the reformat set and is named in Task 11.
- Not covered by the graph: configuration, Makefile and Markdown files (not indexed); their line anchors were confirmed with Read and Grep.
