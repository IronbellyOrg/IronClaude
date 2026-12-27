## Outcome of each finding

| Finding | Outcome |
|---------|---------|
| C-0003 | Fixed: `scripts/githubhttps.sh` deleted |
| C-0202 | Fixed: `scripts/ab_test_workflows.py` deleted |
| C-0203 | Fixed: `scripts/analyze_workflow_metrics.py` deleted |
| C-0204 | Fixed: `scripts/cleanup.sh` deleted |
| C-1006 (medium) | Fixed: the wrong promotion rule went with `scripts/ab_test_workflows.py`; `tests/skills/test_scripts_folder_index.py` fails while the file exists |
| C-1007 (medium) | Fixed: the generator counts only files git tracks; test `test_generator_ignores_untracked_leftovers_of_removed_items` |
| C-1022 | Fixed: the ignored `--task-type` option went with its script |
| C-1024 | Fixed: went with `scripts/cleanup.sh` |
| C-1025 | Fixed: went with `scripts/cleanup.sh` |
| C-1026 | Fixed: went with `scripts/githubhttps.sh` |
| C-1027 | Fixed: `release_prep_write.py edit` checks origin before any write and before reading tags |
| C-1028 | Fixed: `edit` refuses before it rewrites a version file |
| C-1031 | Fixed: the error message names the issue or pull request number |
| C-1143 | Fixed: `scripts/githubhttps.sh` deleted |
| C-1144 | Fixed: `scripts/cleanup.sh` deleted |
| C-1146 (medium) | Fixed: the script with the ignored option was deleted; `tests/skills/test_scripts_folder_index.py` fails while it exists |
| C-1147 | Fixed: both metrics scripts and `scipy` removed; nothing wrote their data |
| C-1149 | Fixed: `scripts/githubhttps.sh` deleted |
| C-1155 | Fixed: `scripts/README.md` is now an index of the folder |
| C-1158 | Not a defect: each script named is listed in `scripts/README.md` with what it does (`scripts/README.md:32-34` and `scripts/README.md:45-51`) |
| C-1162 | Fixed: the reference to the missing `validate_pypi_ready.py` went with `scripts/cleanup.sh` |

## Decision on workflow metrics (D1)

Option 1 (remove both analysis scripts and `scipy`, correct the documents) was chosen by the coordinator on 2026-12-27.

## Reference searches made before each removal

Command form: `git grep -n -F '<name>' -- . ':!.dev' ':!.claude-audit'`, run before the file was deleted.

| Name | Hits before removal |
|------|---------------------|
| `githubhttps.sh` | none |
| `cleanup.sh` | none |
| `ab_test_workflows.py` | the script itself; `tests/skills/test_decide_pipeline_suite.py:712,717`; `docs/memory/WORKFLOW_METRICS_SCHEMA.md`, `last_session.md`, `next_actions.md` |
| `analyze_workflow_metrics.py` | the script itself; the same three documents; `docs/reference/complexity-consumer-inventory.md:259,268` |
| `scipy` (`uv.lock` left out) | `pyproject.toml:49,55`; `scripts/dependency_baseline.txt:61`; `scripts/ab_test_workflows.py:20`; `docs/memory/last_session.md`, `next_actions.md`; `tests/swarm/test_no_scoring_engine.py:24,100` |

Every hit was removed or corrected, except `tests/swarm/test_no_scoring_engine.py`, which is a list of banned imports and stays.

## Known notes

- `uv.lock` is not tracked by git (`.gitignore:231`), so it is not part of this pull request. `uv lock` drops `scipy` and `numpy`, and `numpy` also left the dependency allow-list.
- A new command or skill now counts as shipped by the retire-data generator only once it is staged.
- If origin's tag list cannot be read, `release_prep_write.py edit` still leaves the versions and changelog written; a rerun finishes.
- Files outside the issue's allowed list: `tests/skills/test_scripts_folder_index.py` (new: tests the README index) and the documents that named the removed scripts.
