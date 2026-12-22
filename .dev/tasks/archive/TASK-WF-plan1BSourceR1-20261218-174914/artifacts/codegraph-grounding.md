# Codegraph grounding, TASK-WF-plan1BSourceR1-20261218-174914

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-18T16:46:30Z (the single check of this run, made for the package this one replaces; a regeneration does not repeat it)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
- Tokens: graph:stale for the files this run changed after the check (none of the product files named below were edited by this run); every claim below was confirmed by Read of the range, as the guide requires.

## Resolved symbols

Confirmed by Read in `src/superclaude/cli/review/decide/eval/` on 2026-12-18: `harvest.select_main`, `harvest.draw(rows, seed, n=N)` with `N = 30`, `harvest.fetch_comments` (harvest.py:472), `harvest.s4_candidates` (harvest.py:486), `probes.build_probe_set`, `probes.SET_COUNTS`, `probes.build_probes_main`, `runner_judge.MIN_CORRECT`, `runner_judge.evaluate_calibration`, `runner.calibrate_main`, `runner.open_study` (runner.py:222; `--study` is a folder path), `runner.score_main` (runner.py:916; `--isolation-ok` is opt-in), `report.limits_text`, `report.LIMITS_HEADING`, `report.render_study`, `freeze.LAUNCHERS`, `leak.guard_staged`, `leak._ESCAPE_RE`, `cases.strip_recommendation`, `cases.build_case` (cases.py:697; transcript-only form), `cases.validate_key` (cases.py:276; kind `comment` allowed), `cases._issue_excerpts` (cases.py:624), `cases.snapshot_commit` (cases.py:534), `cases.build_case_main` (`--study` is a study id under the private data root), `case_audit.case_audit_main` (scaffold). Data file `eval/data/limits-text.md` exists and is a copy of requirements section 10. Subcommand table: `eval/cli.py` (`_forward` rows) and `tests/review/decide/test_layers.py` `EVAL_SUBCOMMANDS`.

## Dependents

- `runner_judge.evaluate_calibration`: callers `runner.calibrate_main` (runner.py:843).
- `probes.build_probe_set`: callers `probes.build_probes_main` (probes.py:216), `tests/review/decide/eval/fixtures/runner_fakes.py:418` (`write_probes`), and the tests of `tests/review/decide/eval/test_probes.py`.
- `report.limits_text`, `LIMITS_FILE`, `LIMITS_HEADING`: caller `report._limits_block` (report.py:146 and 147) and the tests in `tests/review/decide/eval/test_report.py` (lines 143, 144, 154, 159 and 181); the shared six-case fixture `build` (test_report.py:37, `n_cases=6` at line 53) and the `scored` fixture render through `report.render_study`.
- `leak.guard_staged`: caller `leak.leak_guard_main` (leak.py:462).
- `cases.strip_recommendation`: callers `cases.build_case` (cases.py:697) and `cases._transcript_excerpts` (cases.py:574).
- `cases.build_case`: caller `cases.build_case_main` (cases.py:862) and the tests of `tests/review/decide/eval/test_cases.py` (lines 107 to 440); registered in the key-opener table at cases.py:64.
- `harvest.draw`: caller `harvest.select_main` (harvest.py:949) and the harvest tests (quota tests at test_harvest.py:494 to 573).
- `freeze.collect_items`/`freeze_study`: callers `freeze_main`, `verify_main`, `verify_study` and the runner's `verify` calls; the case-file count comes from `cases/*.public.json` (freeze.py:586).

## Pre-check

Run after the plan passed the gate (read-only; Grep and Read floor plus the callers above): every file and symbol the 20 tasks name exists (all test files, `runner_fakes.py`, `data/leak-audit-prompt.md`, `data/limits-text.md`, `judge.leak_audit_prompts`, `.dev/issues/917/criteria.md`, `tests/skills/test_model_alias_policy.py` `REFUSED_EFFORTS`). Dependents added in this regeneration because the first draft missed them (the seven blocking findings of the first review): the shared report fixtures (Task 5), the `--study` path forms of `runner.open_study`, `freeze_main`, `report_main`, `audit_main` (Constraints), the `--isolation-ok` switch of `runner.score_main` (Task 19), the comment form of `build_case` and the `eval/cli.py` row and `EVAL_SUBCOMMANDS` entry for `fetch-comments` (Task 8), the pilot `judges` of `runner._judges` (Task 15), and the `cases/*.public.json` count of `freeze` against a dropped case (Task 13). Count: 7 dependents added, 0 unresolved.
