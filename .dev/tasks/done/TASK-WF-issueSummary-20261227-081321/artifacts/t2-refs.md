# Reference searches made before removing the two analysis scripts and scipy

Command form: `git grep -n -F '<name>' -- . ':!.dev' ':!.claude-audit'` (`uv.lock` left out of the `scipy` search). Run before the files were deleted.

| Name | Hits | What happens to them |
|------|------|----------------------|
| `ab_test_workflows.py` | `tests/skills/test_decide_pipeline_suite.py:712,717` | entries removed |
| `ab_test_workflows.py` | the script itself, line 8 | deleted with the script |
| `ab_test_workflows.py` | `docs/memory/WORKFLOW_METRICS_SCHEMA.md:7,217`, `docs/memory/last_session.md:106,119,279`, `docs/memory/next_actions.md:131,263` | documents corrected |
| `analyze_workflow_metrics.py` | the script itself, lines 8-10 | deleted with the script |
| `analyze_workflow_metrics.py` | `docs/memory/WORKFLOW_METRICS_SCHEMA.md:7,203,241`, `docs/memory/last_session.md:87,102,103,278`, `docs/memory/next_actions.md:92,262`, `docs/reference/complexity-consumer-inventory.md:259,268` | documents corrected |
| `scipy` | `pyproject.toml:49,55`, `scripts/dependency_baseline.txt:61` | lines removed |
| `scipy` | `scripts/ab_test_workflows.py:20` | deleted with the script |
| `scipy` | `docs/memory/last_session.md:219,263,265,266`, `docs/memory/next_actions.md:22,27,33,296,317` | documents corrected |
| `scipy` | `tests/swarm/test_no_scoring_engine.py:24,100` | stays: a list of banned imports |
