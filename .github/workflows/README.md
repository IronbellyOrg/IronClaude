# GitHub Actions Workflows

This directory contains CI/CD workflows for SuperClaude Framework.

The `branches:` lists in `test.yml`, `boundary-guard.yml` and `contract3-generator-constraint-lint.yml` are literal (GitHub does not read the roles file), and each must cover every role in `.github/branch-roles.conf`: the development, staging and release branches. `tests/identity/test_github_files_and_floors.py` checks this and names the file and the missing value.

## Workflows

### 1. **test.yml** - Test Suite

**Triggers**: Push/PR to the development, staging and release branches, manual dispatch (the dispatch has a boolean input `baseline`, default `false`: a baseline run records what every lane collected and passes `--baseline` to each `check` step, which then prints that the run was recorded and not evaluated)
**Jobs**:

- **test**: Run the test suite on Python 3.10, except `tests/cli/test_verify_sync_hooks.py`
  - Set up uv and Python 3.10, install dependencies
  - Sync `src/superclaude/` → `.claude/` mirrors
  - Run the suite once, in parallel (`-n auto`), stopping after 3 failures; `tests/cli/test_verify_sync_hooks.py` is excluded because it rewrites hook files in place, and runs serially in the lint job
  - Lane `big`: the run writes its record with `--ci-record`, uploads it as the artifact `ci-record-big` and ends with `scripts/ci_selection.py check --phase job`
- **swarm-marker-matrix**: Run the swarm `imm` and `inv` acceptance lanes
  - Lanes `swarm-imm` and `swarm-inv`: each leg records, uploads `ci-record-swarm-<marker>` and runs the job check
- **lint**: Lint, plugin, sync and dependency checks in one job
  - `ruff check` and `ruff format --check`, run through the launcher `scripts/ruff.sh`; `.ruff-version` is the one place the ruff version is set
  - Verify the pytest plugin loads and its fixtures are available
  - `make verify-deps` (dependency allow-list)
  - `make sync-dev`, then `make verify-sync`
  - `make lint-architecture`
  - `pytest tests/cli/test_verify_sync_hooks.py`, serially, as the last test step (runs even if an earlier lint step failed)
  - Lane `lint-serial`: that serial step records, then the job uploads `ci-record-lint-serial` and runs the job check
- **doctor-check**: Run `superclaude install` and `superclaude doctor` health check
- **test-summary**: Aggregate check ("Test Summary") that fails unless every job above succeeded: a failed, cancelled or skipped job fails it
  - Downloads the records of the four lanes (`actions/download-artifact`, no merging) and runs `scripts/ci_selection.py check --phase summary`, which needs a current record for every lane
  - Every upload step sets `overwrite: true`, so a re-run of a failed job can upload the same artifact name again; the lane table is `tests/ci_support/lanes.yaml`

**Status Badge**:

```markdown
[![Tests](https://github.com/IronbellyOrg/IronClaude/actions/workflows/test.yml/badge.svg)](https://github.com/IronbellyOrg/IronClaude/actions/workflows/test.yml)
```

### 2. **boundary-guard.yml** - Mechanical-merge Boundary Guard

Flags PRs that touch the swarm mechanical-merge boundary (`src/superclaude/cli/swarm/merge.py` and its four guard tests) with a warning and a reviewer-checklist job summary. The job is advisory: it cannot block a merge.

### 3. **contract3-generator-constraint-lint.yml** - Contract #3 PR-body Check

Runs only on PRs that touch `gates.py`, `structural_checkers.py` or `*_validator.py` (paths filter), and fails if the PR body lacks a `## Generator-Constraint Considered` section.

## Local Testing

Before pushing, run these commands locally:

```bash
# Run full test suite
uv run pytest -v

# Run with coverage
uv run pytest --cov=superclaude --cov-report=term

# Run linter
scripts/ruff.sh check src/ tests/

# Check formatting
scripts/ruff.sh format --check src/ tests/

# Auto-fix formatting
scripts/ruff.sh format src/ tests/

# Verify plugin loads
uv run pytest --trace-config | grep superclaude

# Run doctor check
uv run superclaude doctor --verbose
```

## CI/CD Pipeline

```
┌─────────────────────┐
│   Push/PR Created   │
└──────────┬──────────┘
           │
    ┌──────▼─────────────────────┐
    │  test.yml (Python 3.10)    │
    │                            │
    │ • test (suite minus hook   │
    │   tests, parallel)         │
    │ • swarm imm / inv lanes    │
    │ • lint (ruff, plugin,      │
    │   deps, sync, arch,        │
    │   hook tests)              │
    │ • doctor-check             │
    │ • test-summary             │
    └────────────────────────────┘
```

## Coverage Reporting

CI does not generate coverage reports (nothing consumed them).

To view coverage locally:

```bash
uv run pytest --cov=superclaude --cov-report=html
open htmlcov/index.html
```

## Troubleshooting

### Workflow fails with "UV not found"

- uv and Python are set up in each job by the `astral-sh/setup-uv` action (with `activate-environment: true`)
- If setup fails, check the action's release tag and UV's status page

### Tests fail locally but pass in CI (or vice versa)

- Check Python version: `python --version`
- Reinstall dependencies: `uv pip install -e ".[dev]"`
- Clear caches: `rm -rf .pytest_cache .venv`

### Plugin not loading in CI

- Verify entry point in `pyproject.toml`: `[project.entry-points.pytest11]`
- Check plugin is installed: `uv run pytest --trace-config`

## Maintenance

### Adding a New Workflow

1. Create new `.yml` file in this directory
2. Follow existing structure (checkout, astral-sh/setup-uv)
3. Add status badge to README.md if needed
4. Document in this file

### Updating Python Versions

1. Edit the setup-uv `python-version` input in `test.yml`
2. Update `pyproject.toml` classifiers
3. Test locally with new version first

### Modifying Test Strategy

- **test.yml**: For comprehensive validation (full suite on Python 3.10)

## Best Practices

1. **Keep workflows fast**: Use caching, parallel jobs
2. **Clear names**: Job and step names should be descriptive
3. **Version pinning**: Pin action versions (@v4, @v5)
4. **Python version**: Test on the minimum supported Python (3.10)
5. **Manual triggers**: Add `workflow_dispatch` for debugging

## Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [UV Documentation](https://github.com/astral-sh/uv)
- [Pytest Documentation](https://docs.pytest.org/)
- [SuperClaude Testing Guide](../../docs/developer-guide/testing-debugging.md)
