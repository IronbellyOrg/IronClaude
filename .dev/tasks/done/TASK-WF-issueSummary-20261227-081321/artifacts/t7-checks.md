# Final checks

| Check | Result |
|-------|--------|
| The plan's full test command on the final code (`./artifacts/t7-test-full-set.md`) | 13159 passed, 19 skipped, 2 xfailed |
| `make lint` | architecture policy passed with 5 warnings; ruff: all checks passed |
| `make sync-dev` | exit 0 |
| `make verify-sync` | all components in sync |
| Test run before any change (`./artifacts/t1-baseline.md`) | 13069 passed, 19 skipped, 2 xfailed |

`make test` (the whole suite) was not run locally: the coordinator said on 2026-12-27 that the hosted checks are the full gate.

## Staged files (`git diff --cached --name-only`)

| Path | Outside the allowed list? |
|------|---------------------------|
| `.dev/tasks/archive/TASK-WF-issueSummary-20261227-075549/TASK-WF-issueSummary-20261227-075549.md` | yes: task files are always staged in this repository |
| `.dev/tasks/archive/TASK-WF-issueSummary-20261227-075549/artifacts/archive-undo.txt` | yes: task files |
| `.dev/tasks/archive/TASK-WF-issueSummary-20261227-075549/artifacts/codegraph-grounding.md` | yes: task files |
| `.dev/tasks/archive/TASK-WF-issueSummary-20261227-075549/return-contract.yaml` | yes: task files |
| `.dev/tasks/archive/TASK-WF-issueSummary-20261227-075549/source.md` | yes: task files |
| `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-081321/TASK-WF-issueSummary-20261227-081321.md` | yes: task files |
| `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-081321/artifacts/codegraph-grounding.md` | yes: task files |
| `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-081321/return-contract.yaml` | yes: task files |
| `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-081321/source.md` | yes: task files |
| `docs/developer-guide/release-procedure.md` | no |
| `docs/memory/README.md` | no |
| `docs/memory/WORKFLOW_METRICS_SCHEMA.md` | no |
| `docs/memory/last_session.md` | no |
| `docs/memory/next_actions.md` | no |
| `docs/reference/complexity-consumer-inventory.md` | yes: it names a removed script, so it says the script was removed |
| `pyproject.toml` | no |
| `scripts/README.md` | no |
| `scripts/ab_test_workflows.py` | no |
| `scripts/analyze_workflow_metrics.py` | no |
| `scripts/cleanup.sh` | no |
| `scripts/complexity_facts.py` | no |
| `scripts/dependency_baseline.txt` | no |
| `scripts/gen_retired_install_data.py` | no |
| `scripts/githubhttps.sh` | no |
| `scripts/release_prep_write.py` | no |
| `tests/cli/test_install_retired_files.py` | no |
| `tests/complexity_facts/test_complexity_facts.py` | no |
| `tests/release_prep/test_check.py` | no |
| `tests/skills/test_decide_pipeline_suite.py` | no |
| `tests/skills/test_scripts_folder_index.py` | yes: new test that keeps the README index true and the removed scripts gone |
