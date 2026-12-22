# Codebase enrichment (quality_tier: primary, Augment code search on `integration`, plus direct reads)

Sources: two `mcp__litellm__augment_code-augment_code_search` queries on IronbellyOrg/IronClaude branch `integration`; direct reads of `.github/workflows/test.yml`, `pyproject.toml` and `Makefile`; `gh run view 50974996309 --json jobs` (read only).

## Job layout (`.github/workflows/test.yml`)

- `test` ("Test on Python 3.10", ubuntu-latest, public repo so 4 CPUs): checkout, `astral-sh/setup-uv@v10.3.2` with Python 3.10, `uv pip install -e ".[dev]" "pytest-xdist>=3.5,<4"`, `make sync-dev`, then `pytest -v --tb=short --color=yes -n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py`.
- `swarm-marker-matrix` (matrix imm, inv): installs `.[dev]`, `make sync-dev`, then `pytest tests/swarm/ -m <marker>`; these swarm tests also run inside the big job (no marker exclusion there), so they run twice.
- `lint`: ruff check and format check, plugin-loaded and fixtures checks, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture`, then `tests/cli/test_verify_sync_hooks.py` serially.
- `doctor-check`: installs the Claude CLI, runs `superclaude install` and `superclaude doctor --verbose`.
- Each job repeats checkout, uv setup, install and `make sync-dev` on its own runner.

## Measured step times of run 50974996309 (job "Test on Python 3.10", 2026-12-22)

| Step | Start (UTC) | End | Length |
|---|---|---|---|
| Checkout code | 04:46:55 | 04:47:18 | 23 s |
| Set up uv and Python 3.10 | 04:47:18 | 04:47:27 | 9 s |
| Install dependencies | 04:47:27 | 04:47:29 | 2 s |
| `make sync-dev` | 04:47:29 | 04:47:33 | 4 s |
| Run tests | 04:47:33 | 05:07:11 | 19m38s |
| Job total | 04:46:54 | 05:07:13 | 20m19s |

## pytest and test-suite facts

- `[tool.pytest.ini_options]` (`pyproject.toml:107`): `testpaths = ["tests"]`, `addopts = ["-v", "--strict-markers", "--tb=short"]`; markers include `slow`, `performance`, `nfr_benchmark`, `gate_performance`, `imm`, `inv`, `paid_real`. No `-m` filter and no `--durations` in CI. `-v` in CI prints one line per test (45,032 lines).
- `make test` is `uv run pytest` (no xdist).
- `tests/conftest.py`: `collect_ignore` for `sprint/test_property_based.py` (needs hypothesis); `pytest_collection_modifyitems` skips `paid_real`; `_pollution_snapshot` is a session autouse fixture (cheap per worker).
- `tests/hooks/test_launch_level_guard.py` (about 4,420 items): builds `pytest.param` grids at import (`_gh_params`, `_oracle_params`, `_grid_params`); each case runs `bash` hook subprocesses through `_run`/`_git_case`; contains `test_speed_large_commands` timing tests.
- Timing-based tests exist elsewhere (`tests/audit/test_wiring_gate.py::test_50_file_under_5_seconds`, `tests/pipeline/test_gate_performance.py` with a 50 ms median gate), so heavy parallel load can make them flaky.
- Per-package slow-test fixtures: `tests/lifecycle/conftest.py` builds temp project trees per row; `tests/swarm/conftest.py` carries the IMM and INV coverage maps used by the swarm matrix.
- Existing docs: `docs/developer-guide/test-suite-and-ci.md` describes the four jobs.

## Gaps (marked, not guessed)

- No per-test timer data exists; `--durations=0` has never been recorded for CI. Per-file times in the seed brief come from log timestamps.
- UNVERIFIED: whether subprocess spawning (bash hooks) or Python import time dominates collection.
- UNVERIFIED: whether `swarm-marker-matrix` and the big job overlap enough that moving swarm tests only to the matrix is safe.
