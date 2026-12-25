# Batch 24 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete
(none)

## Need Decision
- [ ] `src/superclaude/cli/review/decide/eval/canary.py` — standalone key-leak canary tool with its own `__main__` (line 130); not in the `decide eval` command table (decide/eval/cli.py:37-78); grep `eval\.canary|eval/canary|canary\.py` in src, docs, scripts, plugins: 0; only importer is tests/review/decide/test_canary.py:9.
- [ ] `src/superclaude/cli/review/decide/pipeline/sensitivity.py` — sensitivity stage helpers (brief builder, reply validator); no command row in decide/commands.py:119-204 and no src importer (grep `pipeline import .*sensitivity|pipeline\.sensitivity`: 0 in src); only tests/skills/test_decide_debate.py:11 imports it; run.py:51 names the stage as a string only.
- [ ] `src/superclaude/cli/review/grader_eval/freeze.py` — [wiring] dataclass `Layout` has field `head: Callable[[], str] | None = None` (line 87), an injectable callable with None default; otherwise used (grader_eval/runner.py:39); requires wiring path verification.

## Keep (verified legitimate)
- `src/superclaude/cli/review/decide/eval/case_audit.py` — `eval case-audit` command (referenced by: src/superclaude/cli/review/decide/eval/cli.py:71, loaded by importlib at cli.py:27)
- `src/superclaude/cli/review/decide/eval/case_view.py` — links the case folders for the score call (referenced by: src/superclaude/cli/review/decide/eval/runner.py:69)
- `src/superclaude/cli/review/decide/eval/cases.py` — case schemas, loader, `select` and `build-case` (referenced by: src/superclaude/cli/review/decide/eval/cli.py:41)
- `src/superclaude/cli/review/decide/eval/cli.py` — the `decide eval` click group (referenced by: src/superclaude/cli/review/decide/commands.py:19)
- `src/superclaude/cli/review/decide/eval/decide_arm.py` — the `decide` arm kind of the eval (referenced by: src/superclaude/cli/review/decide/eval/freeze.py:792)
- `src/superclaude/cli/review/decide/eval/evidence.py` — served-model evidence per call (referenced by: src/superclaude/cli/review/decide/eval/runner_env.py:38)
- `src/superclaude/cli/review/decide/eval/freeze.py` — hash freeze and verify of a study (referenced by: src/superclaude/cli/review/decide/eval/cli.py:59)
- `src/superclaude/cli/review/decide/eval/harvest.py` — harvest of past decisions (referenced by: src/superclaude/cli/review/decide/eval/cli.py:38)
- `src/superclaude/cli/review/decide/eval/judge.py` — judge prompt builder and reply parser (referenced by: src/superclaude/cli/review/decide/eval/score.py:69)
- `src/superclaude/cli/review/decide/eval/leak.py` — leak checks and private-root guard (referenced by: src/superclaude/cli/review/decide/eval/cli.py:57)
- `src/superclaude/cli/review/decide/eval/probes.py` — calibration probes, `build-probes` (referenced by: src/superclaude/cli/review/decide/eval/cli.py:55)
- `src/superclaude/cli/review/decide/eval/proxy.py` — per-call gateway proxy (referenced by: src/superclaude/cli/review/decide/eval/runner_env.py:38)
- `src/superclaude/cli/review/decide/eval/report.py` — private and public study reports (referenced by: src/superclaude/cli/review/decide/eval/cli.py:78)
- `src/superclaude/cli/review/decide/eval/runner.py` — `run`, `calibrate`, `judge`, `score` commands (referenced by: src/superclaude/cli/review/decide/eval/cli.py:67)
- `src/superclaude/cli/review/decide/eval/runner_env.py` — call environment and injectable deps (referenced by: src/superclaude/cli/review/decide/eval/runner.py:70)
- `src/superclaude/cli/review/decide/eval/runner_judge.py` — judge calls and calibration (referenced by: src/superclaude/cli/review/decide/eval/runner.py:68)
- `src/superclaude/cli/review/decide/eval/runner_supervisor.py` — study lock, run state, retries (referenced by: src/superclaude/cli/review/decide/eval/runner.py:84)
- `src/superclaude/cli/review/decide/eval/score.py` — score formulas and score-time guards (referenced by: src/superclaude/cli/review/decide/eval/report.py:36)
- `src/superclaude/cli/review/decide/eval/stats.py` — statistics for the scores (referenced by: src/superclaude/cli/review/decide/eval/score.py:69)
- `src/superclaude/cli/review/decide/invoke/__init__.py` — package marker of `invoke` (package convention; its module is named at src/superclaude/cli/review/decide/commands.py:188)
- `src/superclaude/cli/review/decide/invoke/shadow.py` — `review decide shadow-tally` (referenced by: src/superclaude/cli/review/decide/commands.py:188)
- `src/superclaude/cli/review/decide/pipeline/__init__.py` — package marker of the Decide pipeline (package convention; referenced by: src/superclaude/cli/review/decide/commands.py:114)
- `src/superclaude/cli/review/decide/pipeline/blindread.py` — `review decide blind-score` (referenced by: src/superclaude/cli/review/decide/commands.py:164)
- `src/superclaude/cli/review/decide/pipeline/cards.py` — `review decide pack` card gate (referenced by: src/superclaude/cli/review/decide/commands.py:152)
- `src/superclaude/cli/review/decide/pipeline/claims.py` — `review decide claims` (referenced by: src/superclaude/cli/review/decide/commands.py:146)
- `src/superclaude/cli/review/decide/pipeline/collision.py` — model independence report of a run (referenced by: src/superclaude/cli/review/decide/pipeline/run.py:31)
- `src/superclaude/cli/review/decide/pipeline/debate.py` — debate stage briefs and checks (referenced by: src/superclaude/cli/review/decide/pipeline/cards.py:22)
- `src/superclaude/cli/review/decide/pipeline/deps.py` — `review decide deps` (referenced by: src/superclaude/cli/review/decide/commands.py:140)
- `src/superclaude/cli/review/decide/pipeline/evidence.py` — `review decide evidence` (referenced by: src/superclaude/cli/review/decide/commands.py:134)
- `src/superclaude/cli/review/decide/pipeline/legend.py` — `review decide legend` (referenced by: src/superclaude/cli/review/decide/commands.py:128)
- `src/superclaude/cli/review/decide/pipeline/models.py` — call ledger, `models-ledger` (referenced by: src/superclaude/cli/review/decide/commands.py:194)
- `src/superclaude/cli/review/decide/pipeline/preflight.py` — `review decide preflight` (referenced by: src/superclaude/cli/review/decide_cmd.py:6)
- `src/superclaude/cli/review/decide/pipeline/quick.py` — `review decide quick-run` (referenced by: src/superclaude/cli/review/decide/commands.py:200)
- `src/superclaude/cli/review/decide/pipeline/record.py` — `answer` and `record-plan` commands (referenced by: src/superclaude/cli/review/decide/commands.py:170)
- `src/superclaude/cli/review/decide/pipeline/render.py` — `review decide render` (referenced by: src/superclaude/cli/review/decide/commands.py:158)
- `src/superclaude/cli/review/decide/pipeline/resolve.py` — resolves a Decide panel (referenced by: src/superclaude/cli/review/decide/pipeline/preflight.py:37)
- `src/superclaude/cli/review/decide/pipeline/run.py` — `review decide contract` and run state (referenced by: src/superclaude/cli/review/decide/commands.py:122)
- `src/superclaude/cli/review/decide_cmd.py` — registration shim of `review decide` (referenced by: src/superclaude/cli/review/__init__.py:31, loaded by importlib at __init__.py:35)
- `src/superclaude/cli/review/findings.py` — findings-v1 block, fix map, fingerprints (referenced by: src/superclaude/cli/review/ledger.py:21)
- `src/superclaude/cli/review/findings_v2.py` — findings-v2 block checks (referenced by: src/superclaude/cli/review/card_convert.py:58)
- `src/superclaude/cli/review/fixcheck.py` — mechanical checks on fixed lines (referenced by: src/superclaude/cli/review/fixcheck_cmd.py:14)
- `src/superclaude/cli/review/fixcheck_cmd.py` — `superclaude review fixcheck` command (referenced by: src/superclaude/cli/review/__init__.py:30, loaded by importlib at __init__.py:35)
- `src/superclaude/cli/review/grader.py` — aggregation of grader verdicts (referenced by: src/superclaude/cli/review/panel_cmd.py:264)
- `src/superclaude/cli/review/grader_eval/__init__.py` — package marker of the grader evaluation (package convention; referenced by: src/superclaude/cli/review/grader_eval_cmd.py:16)
- `src/superclaude/cli/review/grader_eval/arms.py` — arms and offline panel composition (referenced by: src/superclaude/cli/review/grader_eval/runner.py:37)
- `src/superclaude/cli/review/grader_eval/batches.py` — builds and checks grading batches (referenced by: src/superclaude/cli/review/grader_eval/arms.py:20)
- `src/superclaude/cli/review/grader_eval/runner.py` — live runner of the grader evaluation (referenced by: src/superclaude/cli/review/grader_eval_cmd.py:97)

## Add to .gitignore
(none)

## Remaining / Not Audited
(none) Method note: the first 20-40 lines of all 50 files were read; references were searched with import-pattern greps over `src/`, `tests/`, `scripts/` (plus `docs/` and `plugins/` for the two unreferenced modules); `.dev/` was not searched.

## Summary
- DELETE: 0 | REVIEW: 3 | KEEP: 47 | .gitignore: 0
