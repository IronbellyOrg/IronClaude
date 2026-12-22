# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-22T01:31:07Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-560
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-560
- access: mcp (codegraph_status answered "Changes since index: 0 added, 0 modified, 0 removed"; lookup tools listed)
- cli_version / pin: 1.6.2 / 1.6.2
- graph tokens: none for this readiness check (the earlier impact call recorded graph:ambiguous and graph:unresolved for the fixture copy of the function)

## Resolved symbols

| symbol | file:lines | how resolved |
|---|---|---|
| _format_coverage_missing_roster | src/superclaude/cli/eval/commands.py:642-647 | codegraph_search (2 definitions) and Read of the lines; the second definition, .dev/eval-workspaces/sc-troubleshoot/evals/fixtures/real-bug-scratch-root/commands.py:606, is an eval fixture copy outside the plan |
| doctor | src/superclaude/cli/eval/commands.py:821 (call to the helper at line 920, Read) | codegraph_callers, then Read |
| eval_run | src/superclaude/cli/eval/commands.py:1655 (call to the helper at line 1828, Read) | codegraph_callers, then Read |
| test_doctor_check_coverage_fails_when_fourth_matcher_uncovered | tests/cli/eval/test_coverage_gate_integration.py:144-163 | Read |
| test_run_exits_2_when_settings_has_uncovered_matcher | tests/cli/eval/test_coverage_gate_integration.py:238-266 | Read |

## Dependents

- Direct (call-site verified by Read): doctor (commands.py:920) and eval_run (commands.py:1828). A Grep for the helper's name over src and tests finds only the definition and these two lines.
- Indirect (codegraph_impact, depth 2): _no_mcp_runtime_wired (tests/cli/eval/test_no_mcp_skip.py:438). It does not name the helper or the message (Grep of that file for coverage, eval doctor and the helper's name found only an unrelated comment), so no task updates it.
- Tests that pin the message text: tests/cli/eval/test_coverage_gate.py:406 and tests/cli/eval/test_coverage_gate_integration.py:163 and :265 assert only the substring `coverage gate FAILED`; the split on `uncovered matcher patterns:` at test_coverage_gate_integration.py:191 needs that text kept.
- Docs that quote the run message: docs/testing/v5.0.0/user/D15-eval-harness.md lines 28, 448, 459, 461 (in scope, Task 3). Out of scope and left alone: docs/testing/v6.4.0/user/D11-eval-harness.md, docs/testing/master-51f0c9a1/user/D11-eval-harness.md, docs/testing/v5.0.0/post-release-report.md.

## Pre-check

Advisory, read-only; no new readiness check (run state above).

- Task 1: src/superclaude/cli/eval/commands.py exists; `_format_coverage_missing_roster` resolves at lines 642-647; `doctor` (call line 920) and `eval_run` (call line 1828) are real call sites (Read). No dependent of the helper is unnamed by a task: Grep over src and tests finds only the definition and these two calls; the indirect test helper `_no_mcp_runtime_wired` does not name the helper or the message.
- Task 2: tests/cli/eval/test_coverage_gate_integration.py exists; both test names resolve at lines 144 and 238; fixtures `clean_host` (line 66), `allowlisted_output_dir` (conftest), `SETTINGS_MISSING` (line 51) and `SUITE_FIXTURE` (line 49) exist; the roster split at line 191 depends on the text `uncovered matcher patterns:` that Task 1 keeps.
- Task 3: docs/testing/v5.0.0/user/D15-eval-harness.md exists; lines 28, 448, 459 and 461 hold the text the task names (Read); line 543 is the doctor row that stays.
- Unnamed dependents: none found. Indexed files outside the plan that repeat the doctor-labelled run text (the v6.4.0 and master-51f0c9a1 D11 guides, post-release-report.md) are listed as out of scope in the plan constraints.
