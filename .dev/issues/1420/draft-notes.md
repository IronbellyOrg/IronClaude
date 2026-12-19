# Draft notes

## New material

- Verified runner, base revision, workflow triggers, pytest settings, test layout, make targets, parallel execution, and separately run hook test: `git show origin/integration:.github/workflows/test.yml`, `git show origin/integration:pyproject.toml`, `git show origin/integration:tests/conftest.py`, `git show origin/integration:Makefile`, and `git ls-tree --name-only origin/integration:tests`.
- Verified run timings and successful outcomes: `gh run view 49810470205 --repo IronbellyOrg/IronClaude --json jobs` and `gh run view 49876463915 --repo IronbellyOrg/IronClaude --json jobs`.
- Root cause remains unidentified; the Run tests step dominates the two observed jobs. Codegraph MCP and Auggie were unavailable; guarded CLI status reported a fresh index, so the pass used base-branch file inspection.
- Severity, impact and medium priority: inferred delay to feedback, with waiting as a workaround based on the successful runs above; priority rule in `~/.claude/skills/sc-issue-protocol/refs/create.md:90-99`.
- Assumption: measure the requested 5x reduction as elapsed job time on comparable GitHub runners Corrected by the owner on 2026-12-16 ("tests or checks should be able to be dropped if the ROI is not sufficient"): a test or check may be dropped when its return on investment is too low, with the reason recorded.
- Assumption: allowed files are `.github/workflows/test.yml`, `Makefile`, `pyproject.toml`, and affected files under `tests/`; the estimated diff is 500 lines. Stop for scope expansion, GitHub writes or broken wording-pinning tests.
- Assumption: record the results and risks of the 10 strategy experiments, baseline and run links; use a duration acceptance check that fails against the current baseline before optimization, plus batch coverage and isolation tests selected during implementation.
- Added proposed planning, implementation and submission commands, regression checks, reviewer verification, resource-contention drawback and rollback by reverting the change set; workflow and Makefile inspected as above.
- `pytest.ini` and root `conftest.py` were not present in `origin/integration`; verified with `git show` for each. Test configuration instead appears in `pyproject.toml` and `tests/conftest.py`.

## Contradictions

- None
