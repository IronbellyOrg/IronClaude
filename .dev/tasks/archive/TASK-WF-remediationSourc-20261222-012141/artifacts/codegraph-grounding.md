# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-22T01:20:52Z (shared with the troubleshoot run; codegraph_status showed 0 changes since index at 01:19)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-561
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-561
- access: mcp
- tokens: graph:ambiguous (three symbols named eval_run)

## Resolved symbols

- eval_run: src/superclaude/cli/eval/commands.py:1655 (click command; the target)
- resolve_suite_manifest: src/superclaude/cli/eval/commands.py:1085
- SuiteLoader.load: src/superclaude/cli/eval/loader.py:455 (class); read-only
- coverage_gate: src/superclaude/cli/eval/coverage.py (first consumer of the run folder, after the selection checks)
- compose_run_dir: src/superclaude/cli/eval/artifact_layout.py:174 (path composition only; mkdir is left to the caller)
- tests: tests/cli/eval/test_eval_run.py (test_suite_not_found_exits_2 at 384, test_unknown_eval_id_exits_2 at 405, test_output_dir_outside_allowlist_exits_scratch_root_violation at 351, test_run_real_suite_no_pty_skips_e1_and_exits_clean at 433)

## Dependents

- eval_run: 0 production callers; test dependents _no_mcp_runtime_wired (tests/cli/eval/test_no_mcp_skip.py:438) and test_eval_run_no_mcp_skips_mcp_evals_end_to_end (tests/cli/eval/test_no_mcp_skip.py:464). Both run valid selections, which keep creating their folders.
- Not to edit: .dev/eval-workspaces/sc-troubleshoot/evals/fixtures/real-bug-scratch-root/commands.py (fixture copy of an older eval_run) and src/superclaude/cli/recommend/commands.py (a different eval_run).

## Pre-check

Gate passed (schema, 3 phases, 5 tasks, no checkbox or numbered lines, no absolute paths). Files named by tasks exist (commands.py, test_eval_run.py, test_no_mcp_skip.py, test_coverage_gate_integration.py, loader.py). Symbols resolve: eval_run, resolve_suite_manifest, SuiteLoader, coverage_gate, resolve_scratch_root, compose_run_dir; the tests named in Tasks 2, 3 and 5 exist in test_eval_run.py. Dependents of the touched symbol: only the two tests in test_no_mcp_skip.py, named in Task 1. No unnamed dependents found.
