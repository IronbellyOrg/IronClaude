# Codegraph grounding, TASK-WF-plan1BSource-20261218-164607

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-18T16:46:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
- Index: 6081 files, 0 added, 0 modified, 0 removed at the check.
- Tokens: none.

## Resolved symbols

Confirmed by Grep (definitions) in `src/superclaude/cli/review/decide/eval/`: `harvest.select_main`, `harvest.draw(rows, seed, n=N)` with `N = 30`, `harvest.fetch_comments`, `harvest.stop_line`, `probes.build_probe_set`, `probes.SET_COUNTS`, `probes.build_probes_main`, `runner_judge.MIN_CORRECT`, `runner_judge.evaluate_calibration`, `runner.calibrate_main`, `report.limits_text`, `report.LIMITS_HEADING`, `report.render_study`, `freeze.LAUNCHERS`, `leak.guard_staged`, `leak._ESCAPE_RE`, `cases.strip_recommendation`, `case_audit.case_audit_main` (scaffold). Data file `eval/data/limits-text.md` exists and is a copy of requirements section 10.

## Dependents

- `runner_judge.evaluate_calibration`: callers `runner.calibrate_main` (runner.py:843).
- `probes.build_probe_set`: callers `probes.build_probes_main` (probes.py:216), `tests/review/decide/eval/fixtures/runner_fakes.py:418` (`write_probes`), and the 12 tests of `tests/review/decide/eval/test_probes.py`.
- `report.limits_text`: callers `report._limits_block` (report.py:146) and three tests in `tests/review/decide/eval/test_report.py` (lines 143, 154, 181).
- `leak.guard_staged`: caller `leak.leak_guard_main` (leak.py:462).
- `cases.strip_recommendation`: callers `cases.build_case` (cases.py:697) and `cases._transcript_excerpts` (cases.py:574).
- `harvest.draw`: caller `harvest.select_main` (harvest.py:949) and the harvest tests (quota tests at test_harvest.py:494 to 573).

## Pre-check

Run after the plan passed the gate (read-only, Grep and Read floor plus the callers above): every file and symbol the 19 tasks name exists (all test files, `runner_fakes.py`, `data/leak-audit-prompt.md`, `data/limits-text.md`, `judge.leak_audit_prompts`, `.dev/issues/917/criteria.md`, `tests/skills/test_model_alias_policy.py` `REFUSED_EFFORTS`). Dependents found that the first draft did not name and that the plan now names: `runner.py` (`calibrate_main`) and `runner_judge.py` (`counts_ok` in `evaluate_calibration`) compare loaded probes with `probes.SET_COUNTS` (Tasks 3 and 4); `report.py` line 147 and `test_report.py` lines 144 and 159 use `LIMITS_FILE` and `LIMITS_HEADING` (Task 5). Count: 2 dependents added, 0 unresolved.
