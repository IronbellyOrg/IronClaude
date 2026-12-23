# Batch 23 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `src/superclaude/cli/review/manifest.py` — [wiring] Live, but `publish_files` takes optional `commit` callable defaulting to None; CLI (`manifest_cmd.py:260`) passes none.

## Keep (verified legitimate)
- `src/superclaude/cli/reflect/panel_lint.py` — scripts/reflect_shadow_exit.py:50
- `src/superclaude/cli/reflect/runner.py` — src/superclaude/cli/reflect/commands.py:363
- `src/superclaude/cli/review/__init__.py` — src/superclaude/cli/main.py:617
- `src/superclaude/cli/review/card_convert.py` — scripts/reflect_cluster_pairs.py:75
- `src/superclaude/cli/review/cluster.py` — scripts/reflect_cluster_pairs.py:76
- `src/superclaude/cli/review/cluster_cmd.py` — src/superclaude/cli/review/__init__.py:26 (loaded by name)
- `src/superclaude/cli/review/decide/__init__.py` — src/superclaude/cli/review/decide/eval/cases.py:36
- `src/superclaude/cli/review/decide/commands.py` — src/superclaude/cli/review/decide_cmd.py:5
- `src/superclaude/cli/review/decide/contract.py` — src/superclaude/cli/review/decide/commands.py:97 (loaded by name)
- `src/superclaude/cli/review/decide/eval/__init__.py` — src/superclaude/cli/review/decide/eval/case_audit.py:69
- `src/superclaude/cli/review/decide/eval/_proc.py` — src/superclaude/cli/review/decide/eval/cases.py:37
- `src/superclaude/cli/review/decide/eval/calls.py` — src/superclaude/cli/review/decide/eval/runner.py:59
- `src/superclaude/cli/review/decide/eval/case_audit.py` — src/superclaude/cli/review/decide/eval/cli.py:71 (loaded by name)
- `src/superclaude/cli/review/decide/eval/case_view.py` — src/superclaude/cli/review/decide/eval/runner.py:68
- `src/superclaude/cli/review/decide/eval/cases.py` — src/superclaude/cli/review/decide/eval/case_view.py:36
- `src/superclaude/cli/review/decide/eval/cli.py` — src/superclaude/cli/review/decide/commands.py:19
- `src/superclaude/cli/review/decide/eval/evidence.py` — src/superclaude/cli/review/decide/eval/runner.py:59
- `src/superclaude/cli/review/decide/eval/freeze.py` — src/superclaude/cli/review/decide/eval/runner.py:59
- `src/superclaude/cli/review/decide/eval/harvest.py` — src/superclaude/cli/review/decide/eval/cli.py:38 (loaded by name)
- `src/superclaude/cli/review/decide/eval/judge.py` — src/superclaude/cli/review/decide/eval/runner.py:59
- `src/superclaude/cli/review/decide/eval/leak.py` — src/superclaude/cli/review/decide/eval/cli.py:57 (loaded by name)
- `src/superclaude/cli/review/decide/eval/probes.py` — src/superclaude/cli/review/decide/eval/runner_judge.py:32
- `src/superclaude/cli/review/decide/eval/proxy.py` — src/superclaude/cli/review/decide/eval/runner_env.py:38
- `src/superclaude/cli/review/decide/eval/report.py` — src/superclaude/cli/review/decide/eval/cli.py:78 (loaded by name)
- `src/superclaude/cli/review/decide/eval/runner.py` — src/superclaude/cli/review/decide/eval/cli.py:67 (loaded by name)
- `src/superclaude/cli/review/decide/eval/runner_env.py` — src/superclaude/cli/review/decide/eval/case_view.py:37
- `src/superclaude/cli/review/decide/eval/runner_judge.py` — src/superclaude/cli/review/decide/eval/runner.py:67
- `src/superclaude/cli/review/decide/eval/runner_supervisor.py` — src/superclaude/cli/review/decide/eval/case_audit.py:79
- `src/superclaude/cli/review/decide/eval/score.py` — src/superclaude/cli/review/decide/eval/report.py:36
- `src/superclaude/cli/review/decide/eval/stats.py` — src/superclaude/cli/review/decide/eval/score.py:69
- `src/superclaude/cli/review/decide_cmd.py` — src/superclaude/cli/review/__init__.py:31 (loaded by name; index wrongly showed zero referrers)
- `src/superclaude/cli/review/findings.py` — src/superclaude/cli/review/findings_v2.py:15
- `src/superclaude/cli/review/findings_v2.py` — src/superclaude/cli/review/cluster_cmd.py:25
- `src/superclaude/cli/review/fixcheck.py` — src/superclaude/cli/review/fixcheck_cmd.py:14
- `src/superclaude/cli/review/fixcheck_cmd.py` — src/superclaude/cli/review/__init__.py:30 (loaded by name)
- `src/superclaude/cli/review/ledger.py` — src/superclaude/cli/review/ledger_cmd.py:11
- `src/superclaude/cli/review/ledger_cmd.py` — src/superclaude/cli/review/__init__.py:22 (loaded by name)
- `src/superclaude/cli/review/manifest_cmd.py` — src/superclaude/cli/review/__init__.py:28 (loaded by name)
- `src/superclaude/cli/review/merge_cmd.py` — src/superclaude/cli/review/__init__.py:21 (loaded by name)
- `src/superclaude/cli/review/panel.py` — src/superclaude/cli/review/panel_cmd.py:10
- `src/superclaude/cli/review/panel_cmd.py` — src/superclaude/cli/review/__init__.py:20 (loaded by name)
- `src/superclaude/cli/review/safety_cmd.py` — src/superclaude/cli/review/__init__.py:29 (loaded by name)
- `src/superclaude/cli/review/safety_route.py` — src/superclaude/cli/review/safety_cmd.py:11
- `src/superclaude/cli/review/telemetry.py` — src/superclaude/cli/review/telemetry_cmd.py:10
- `src/superclaude/cli/review/telemetry_cmd.py` — src/superclaude/cli/review/__init__.py:23 (loaded by name)
- `src/superclaude/cli/review/verify_cmd.py` — src/superclaude/cli/review/__init__.py:27 (loaded by name)
- `src/superclaude/cli/swarm/__init__.py` — src/superclaude/cli/main.py:572
- `src/superclaude/cli/swarm/atomic.py` — src/superclaude/cli/swarm/reduce.py:108
- `src/superclaude/cli/swarm/commands.py` — src/superclaude/cli/swarm/__init__.py:136

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
