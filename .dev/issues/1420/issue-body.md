## Bug Summary

The Python 3.10 workflow job takes about 19 minutes and needs optimization. This is a performance problem, not necessarily a functional bug.

## Environment (OS, version)

- OS: VERIFIED: `ubuntu-latest` GitHub runner, `.github/workflows/test.yml:12`; the exact OS version is not known yet.
- Version: VERIFIED: `origin/integration` at `35c13f457b947d1e3dd6d6b90abe7381bcc41261`, inspected 2026-12-16; Python 3.10.

## Current Behavior

VERIFIED: In [run 49810470205](https://github.com/IronbellyOrg/IronClaude/actions/runs/49810470205/job/153465859581), the Python 3.10 job took 19 minutes 7 seconds, of which Run tests took 18 minutes 20 seconds. In [run 49876463915](https://github.com/IronbellyOrg/IronClaude/actions/runs/49876463915/job/153700295715), the job took 16 minutes 32 seconds and Run tests took 15 minutes 45 seconds. Both succeeded. Timing varies; the individual slow tests have not been identified.

## Expected Behavior

Reduce the time by at least 5x. Tests and checks may be dropped when their return on investment is too low; the owner's words (2026-12-16): "tests or checks should be able to be dropped if the ROI is not sufficient".

## Acceptance Criteria

- [ ] Measure the Python 3.10 job before and after on comparable GitHub runners and demonstrate at least a 5x reduction in job elapsed time, with the measurement and run links recorded.
- [ ] Every test or check that is dropped, merged or moved out of the Python 3.10 job is listed with its time saved and the reason its return on investment is too low; everything kept still passes. Compare collected tests and outcomes before and after, including the separately run serial hook tests.
- [ ] Record the results and risks of testing 10 strategies on different batches.

## Steps to Reproduce

1. Inspect a completed Tests workflow run for the Python 3.10 job and its Run tests step.

Re-check: `gh run view 49810470205 --repo IronbellyOrg/IronClaude --json jobs` reports the timestamps above. This command is read-only.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium. INFERRED: slow automated checks delay feedback; successful runs show the checks can finish.
- Blast Radius: VERIFIED: the job runs on pushes and pull requests targeting master, integration and staging, and on manual dispatch (`.github/workflows/test.yml:3-8`).

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- VERIFIED: `.github/workflows/test.yml:10-39` installs dependencies including pytest-xdist, syncs mirrors, and runs pytest with automatic parallel workers and a three-failure limit; `tests/cli/test_verify_sync_hooks.py` is excluded and run serially by the lint job (`.github/workflows/test.yml:104-108`).
- VERIFIED: `pyproject.toml:104-115` selects `tests` and configures pytest; `tests/conftest.py:11-15` excludes an optional-dependency test and `tests/conftest.py:46-55` defines a session-wide pollution guard. The test tree contains numerous component directories (`git ls-tree --name-only origin/integration:tests`).
- VERIFIED: `Makefile:11-13` runs pytest for `make test`; `Makefile:98` begins `sync-dev`, which the workflow runs before tests.
- Codegraph: index_state=fresh, checked_at=2026-12-16T19:15:16Z; degraded: graph:unlisted. MCP lookup tools were unavailable; base-branch files were inspected with `git show` instead. Auggie was unavailable.

## Root Cause (from /sc:analyze)

Not known yet. VERIFIED: the Run tests step dominates the observed job time (`.github/workflows/test.yml:32-39` and the run timestamps above), but the expensive tests or underlying cause have not been measured.

## Related Issues

Not known yet

## Priority

Medium: degraded behaviour with a workaround, because the job completes successfully if developers wait for it.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Assumption: allowed files are `.github/workflows/test.yml`, `Makefile`, `pyproject.toml`, and affected files under `tests/`; estimate 500 changed lines. Stop and ask first if work needs files outside this scope, a GitHub write, or a change that breaks a test pinning existing wording.

Commands, in order: `/sc:brainstorm --depth quick`, `/sc:workflow` for a checked implementation plan, `/sc:implement` with the plan path, then `/sc:pr-submit --monitor 3`.

Steps, in order:

1. Break the workflow and its test work down locally into as many logically grouped sub-steps as possible, covering `.github/workflows/test.yml`, its setup and `tests/`. Measure batches and a comparable baseline.
2. Fan out sub-agents using ponytail in normal or ultra mode on each batch to find simplification and optimization potential. Run a global ponytail pass to propose changes across all batches.
3. Run `/sc:brainstorm --depth quick` to propose 10 optimization strategies; implement each on a different batch to test the results. Implement and test small batches in parallel to evaluate impact and assess risk.
4. Apply the evidence-backed changes to the allowed workflow, configuration, and test files. Target a 5x or greater reduction in the job time. A test or check may be dropped when its return on investment is too low, with the reason recorded (acceptance criterion 2).

Drawback: parallel batches can contend for resources or expose shared-state conflicts, so measured local gains may not transfer to GitHub runners. Rollback: revert the resulting change set to restore the previous workflow and tests.

## Test plan

- Tests to add or change: Assumption: before optimization, add a measured job-duration acceptance check against a comparable baseline that fails on the present 19-minute run because it exceeds one-fifth of that baseline; keep timing measurement separate from correctness assertions to avoid a flaky unit test. Add or adjust batch coverage and isolation tests for the selected approach once the affected batches are identified.
- Regression gate: `make sync-dev`, `uv run pytest`, `make lint`, `uv run ruff format --check src/ tests/`, `make verify-sync`, and `make verify-deps`.
- How a reviewer verifies:
  - [ ] `gh run view <completed-run-id> --repo IronbellyOrg/IronClaude --json jobs` shows a successful Python 3.10 job at or below one-fifth of the documented comparable baseline; compare job timestamps, not only the Run tests step.
  - [ ] `uv run pytest --collect-only -q` and the recorded baseline collection differ only by the dropped or moved tests listed under acceptance criterion 2, accounting for the hook tests run serially; the full suite and regression commands above pass.
  - [ ] `git diff --cached --name-only` lists only allowed files.

<!-- sc:issue:create template=issue-bug-simple -->
