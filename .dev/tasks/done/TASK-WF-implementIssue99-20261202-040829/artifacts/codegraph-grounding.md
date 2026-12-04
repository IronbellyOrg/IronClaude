# Codegraph grounding

## Run state

- index_state: stale (token `graph:stale`): `codegraph_status` reported 163654 references from an interrupted index run, so caller and impact edges may be missing.
- checked_at: 2026-12-02T04:08Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-997
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-997
- access: mcp (status only used); lookups done with Grep, Glob, Read, git (floor).

## Resolved symbols

- `CONTRACT_VERSIONS`: src/superclaude/cli/reflect/panel_lint.py (line 187 per the issue summary and analyze-reflect.md).
- Existing tests: tests/cli/reflect/test_panel_contract_lint.py, with `test_p1_legacy_fixture_passes` (line 123), `test_a_1_9_0_contract_with_finding_counts_passes` (line 165), `test_a_recorded_1_8_0_contract_passes_with_or_without_finding_counts` (line 173), `test_f3_f4_contract_version` (line 226).
- Fixture directory with a recorded 1.8.0 contract: tests/cli/reflect/fixtures/panel_lint_legacy (only one directory-form fixture; other YAML fixtures under tests/cli/reflect/fixtures are verdict-mapping inputs).
- origin/integration and HEAD are both 0a1a8f8de at plan time.

## Dependents

- `CONTRACT_VERSIONS` is read by panel_lint.py (the L1 check) and pinned by test_constant_sizes_and_load_bearing_import in test_panel_contract_lint.py. Open PR 953 moves other reflect fixtures but not panel_lint_legacy.

## Pre-check

Floor (Grep, Read, git), no codegraph lookup: all files named by the 5 tasks exist (test_panel_contract_lint.py with the five named tests at lines 107, 123, 165, 173, 226; fixtures/panel_lint_legacy; test_verdict_mapping.py; Makefile targets). Dependents of `CONTRACT_VERSIONS` named: panel_lint.py L1 check and the pinned-constant test. Unnamed dependents: none found. The 13 shadow-runs hashes come from analyze-reflect.md and are re-derived by Task 3.
