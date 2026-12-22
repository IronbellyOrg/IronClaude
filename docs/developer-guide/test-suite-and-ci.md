# Test Suite Layout and CI

This page says how `tests/` is laid out, which tests pin text byte for byte, what the paid-test switches are, and what CI runs. It is for an engineer who changes a primitive and needs to know which test will fail and why. How to run and debug tests is in [Testing and Debugging](testing-debugging.md); the paid suite is in [Paid Tests](paid-tests.md).

Every line reference is to tag `v6.4.0` (commit `f06c16c61`). Anything not read at the tag is marked `[UNVERIFIED]`.

## Layout

`tests/` holds three top-level files (`__init__.py`, `conftest.py`, `test_precommit_evidence_exclusions.py`) and 37 folders (`ls -d tests/*/`, `__pycache__` not counted). The baseline commit `51f0c9a1` had 31 (`git ls-tree -d`). The six folders added since are:

| Folder | What it pins | Evidence |
|---|---|---|
| `tests/adversarial/` | The scoring contract of `sc-adversarial-protocol`, including the new `scripts/validate_scoring.py` | `tests/adversarial/test_scoring_contract_376.py:115-131` |
| `tests/coord_watch/` | The change-watcher module of the sweep engine (changes, observation, pending, send, state, target) | file names in `tests/coord_watch/`; module doc in [Sweep Engine](sweep-engine.md) |
| `tests/engine/` | `superclaude engine`: module allow-lists, call-site inventory, clock and identity, import boundaries, CLI | `tests/engine/test_import_boundaries.py:1-4`; file names in `tests/engine/` |
| `tests/identity/` | The branch roles file, the literal lists that must agree with it, and the staging parity script | `tests/identity/test_roles_file.py:1`, `test_github_files_and_floors.py:1-5`, `test_staging_parity.py:1`; see [Branch Roles and the Release Pipeline](release-pipeline.md) |
| `tests/lifecycle/` | The process-level lifecycle matrix of the ask-relay automation, against a strict fake of the Orca CLI | `tests/lifecycle/test_launch_paths.py:1-5`; [Lifecycle Matrix](lifecycle-matrix.md) |
| `tests/release_prep/` | `scripts/release_prep.py`, and agreement of its repeated logic with `release.sh` and `branch_roles.py` | `tests/release_prep/test_parity.py:1-14` |

The other 31 folders are `agents`, `asks`, `audit`, `audit-trail`, `cli`, `commands`, `complexity_facts`, `contracts`, `core`, `docs`, `estimate`, `hooks`, `integration`, `issue_pipeline`, `issue_watch`, `merged_pr_log`, `observe`, `org_rulesets`, `paid`, `pipeline`, `pr_submit`, `recommend`, `review`, `run_ledger`, `skills`, `swarm`, `sweep`, `troubleshoot`, `unit`, `vcs` and `worktree_cleanup`. The largest by test-file count are `cli` (139), `swarm` (119), `skills` (93), `audit` (71), `pr_submit` (52) and `troubleshoot` (43). The folder name follows the subsystem; this page does not describe the 31 older folders one by one `[UNVERIFIED: purpose of each older folder not read]`.

## Runner settings

- `testpaths = ["tests"]`; `--strict-markers` is on, so a marker that is not registered fails the run (`pyproject.toml:108,112-116`). Register a new marker in the `markers` list (line 117 onward).
- Two lanes of the swarm suite have their own markers, `imm` and `inv` (`pyproject.toml:141-142`).
- `observe_real_process` marks an observer test that may start a real child process and lifts the subprocess guard (`pyproject.toml:148`).

### The paid-test switches

`paid_real` tests start real model sessions that cost money. They run only when both switches are on: the pytest option `--paid-run` and the environment variable `IRONCLAUDE_PAID_RUN=1`. One switch alone skips them (`tests/conftest.py:31-49`; `tests/paid/budget.py:28-31`; marker at `pyproject.toml:149`). The caps and their environment overrides are in `tests/paid/budget.py:33-49` and in [Paid Tests](paid-tests.md).

## Tests that pin text

A change to these files fails a test even when the behaviour is fine. Change the pinned text and the pin together.

| Pinned text | Test | What it does |
|---|---|---|
| The five ABSOLUTE RULE sections and the worktree section of `CLAUDE.md`; the four-backtick fences of `technical-architecture.md` | `tests/core/test_project_claude_md_absolute_rules.py` | Compares the sha256 of each section with a stored hash (`:33-34,63-70`); the fences are hashed too (comment at `:111`). Refreshing a pin needs the owner's yes of issue 769 (`:20`) |
| The review severity rule S1 to S5 and the 3-fix-cycle cap | `tests/skills/test_review_severity_rule.py` | Static assertions over tracked primitive text; the two edit tables under `fixtures/` must stay applied (`:1-9`). Detail in [Review Severity Rule](review-severity-rule.md) |
| The plugin drift list and the plugin counts; the repo name on every `gh` call | `tests/skills/test_release_testing_baselines.py` | Compares live drift and counts with `docs/testing/release/plugin-drift.md`, and the `gh` scan with `docs/testing/release/a6-baseline.md` (`:1-12`). See [The Plugin Mirror](plugin-mirror.md) |
| The `sc-recommend` plugin copy and the routing guide | `tests/commands/test_routing_plugin_parity.py` | Every file of the plugin skill must be a byte copy of the source, and the guide ships as `refs/HOW-WE-WORK.md` (`:1-6`) |
| Seven plugin hook scripts | `tests/cli/test_install_hooks.py` | Byte equality of each mirror with its source (`:733,792,858,869,977,1142,1160`) |
| The role values in the literal lists | `tests/identity/test_github_files_and_floors.py` | See [Branch Roles and the Release Pipeline](release-pipeline.md) |
| Repeated logic in `release_prep.py` | `tests/release_prep/test_parity.py` | Runs the shell and Python copies on the same fixtures (`:1-14`) |
| The pr-submit command, skill and state-machine text for `--frozen-head` | `tests/pr_submit/test_static_grep.py` | `:900-957`; see [pr-submit Merge Guard and `--frozen-head`](pr-submit-merge-guard.md) |

## CI

`.github/workflows/test.yml` runs on pushes and pull requests to `master`, `integration` and `staging`, and on manual dispatch (`:3-8`). It never runs on tags (`release-procedure.md`, intro). Jobs:

| Job | What it runs | Evidence |
|---|---|---|
| `test` (Python 3.10) | Installs `.[dev]` and `pytest-xdist`, runs `make sync-dev`, then `pytest -n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py` | `test.yml:11-47` |
| `swarm-marker-matrix` | `pytest tests/swarm/ -m imm` and `-m inv`, one lane each | `test.yml:49-80` |
| `lint` ("Lint, Plugin, Sync and Dependency Checks") | `scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`, the plugin-loaded and fixtures checks, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture`, then `tests/cli/test_verify_sync_hooks.py` serially | `test.yml:82-142` |
| `doctor-check` | Installs the Claude CLI, runs `superclaude install` and `superclaude doctor --verbose` | `test.yml:144-189` |
| `test-summary` | Needs the four jobs above; fails if any failed or was cancelled | `test.yml:191-200` |

Two rules follow from the file:

- `make sync-dev` runs before pytest in CI because several audit tests assert byte parity between `src/superclaude/` and the gitignored `.claude/` mirrors (`test.yml:32-36`). Locally, run `make sync-dev` before the suite for the same reason.
- `tests/cli/test_verify_sync_hooks.py` rewrites hook files in place, so it is excluded from the parallel job and runs last and serially in `lint` (`test.yml:44-45,137-142`).

The workflow `branches:` lists are literal and must hold every role value of `.github/branch-roles.conf` (`.github/workflows/README.md:5`).
