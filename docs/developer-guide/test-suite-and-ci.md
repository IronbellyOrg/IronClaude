# Test Suite Layout and CI

This page says how `tests/` is laid out, which tests pin text byte for byte, what the paid-test switches are, and what CI runs. It is for an engineer who changes a primitive and needs to know which test will fail and why. How to run and debug tests is in [Testing and Debugging](testing-debugging.md); the paid suite is in [Paid Tests](paid-tests.md).

Every line reference is to tag `v6.4.0` (commit `f06c16c61`). Anything not read at the tag is marked `[UNVERIFIED]`. The last section, "CI selection, recording and trials", describes the working tree of the change for issue 1420 instead; it names files and commands and gives no line numbers.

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
| `plan` ("Plan the shards") | Since the change for issue 1420: `scripts/ci_selection.py check --phase plan`, then `partition`, which reads the shard count from `tests/ci_support/lanes.yaml` and hands the count, the assignment hash and the shard indexes to the next jobs | `test.yml` (working tree, job `plan`; the tag has one job `test` at `test.yml:11-47`) |
| `shard` ("Test shard N of K", one job per shard) | Installs `.[dev]` and `pytest-xdist`, runs `make sync-dev`, recomputes the files of its shard and compares the assignment hash, then `pytest -n auto --dist worksteal --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py "@<file list>"` | `test.yml` (working tree, job `shard`) |
| `test` ("Test on Python 3.10", the gate) | Needs `plan` and `shard`, requires one record per expected shard and fails unless every needed job succeeded; it runs no pytest | `test.yml` (working tree, job `test`) |
| `swarm-marker-matrix` | `pytest tests/swarm/ -m imm` and `-m inv`, one lane each | `test.yml:49-80` |
| `lint` ("Lint, Plugin, Sync and Dependency Checks") | `scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`, the plugin-loaded and fixtures checks, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture`, then `tests/cli/test_verify_sync_hooks.py` serially | `test.yml:82-142` |
| `doctor-check` | Installs the Claude CLI, runs `superclaude install` and `superclaude doctor --verbose` | `test.yml:144-189` |
| `evidence-guard` ("Evidence guard") | Since the change for issue 1591: on a pull request, `superclaude evidence check --range origin/<base>...HEAD` over the full history, without secrets; on other events it checks nothing. The check step is also skipped, with one line saying why and a green job, when the head branch is in this repository (not a fork) and is a protected branch named in the target branch's `.github/branch-roles.conf` (a release or a merge-back). It protects a merge only when the repository owner makes it a required check | `test.yml` (working tree, job `evidence-guard`) |
| `test-summary` ("Test Summary") | At the tag it needs the four jobs above (`test`, `swarm-marker-matrix`, `lint`, `doctor-check`) and fails if any failed or was cancelled; since the change for issue 1420 it needs `plan`, `shard`, `swarm-marker-matrix`, `lint` and `doctor-check` (the gate `test` runs beside it), and `evidence-guard` since the change for issue 1591, fails unless every one succeeded (a skipped job fails it too) and checks the recorded lanes (see the last section) | `test.yml:191-200` (at the tag) |

Two rules follow from the file:

- `make sync-dev` runs before pytest in CI because several audit tests assert byte parity between `src/superclaude/` and the gitignored `.claude/` mirrors (`test.yml:32-36`). Locally, run `make sync-dev` before the suite for the same reason.
- `tests/cli/test_verify_sync_hooks.py` rewrites hook files in place, so it is excluded from the parallel job and runs last and serially in `lint` (`test.yml:44-45,137-142`).

The workflow `branches:` lists are literal and must hold every role value of `.github/branch-roles.conf` (`.github/workflows/README.md:5`).

## CI selection, recording and trials

This section describes how the Python 3.10 job is made faster (issue 1420). It adds measurement, a completeness check, a trial workflow and the split of the one `test` job into a planner, shard jobs and a gate job; it does not change which tests run. The goal of a five times faster job is a target of that issue, not a result of this change: the hosted runs that would show it are started separately by the coordinator.

### The job graph

The planner `plan` ("Plan the shards") checks the plan and runs `partition`; it hands the shard count `K`, the assignment hash and the list of shard indexes to the shard jobs. Each shard job "Test shard N of K" recomputes the files of its shard, fails if its assignment hash differs from the planner's or its list is empty, and runs those files through a pytest argument file (`"@<file>"`, which needs pytest 8.2 or later). The gate job `test`, which keeps the display name "Test on Python 3.10" that the staging parity script and the branch protection list, needs `plan` and `shard`, requires one record per expected shard, checks out nothing and runs no pytest. `test-summary` ("Test Summary") needs the planner, the shards, the swarm lanes, `lint`, `doctor-check` and `evidence-guard`, but not the gate: it runs beside the gate and has every need the gate has, so a red gate still turns the run red and a missing shard record still fails the summary. The planner and the summary check out only `tests` and `scripts` (with the top-level files). The shard count is written once, as `shards` in `tests/ci_support/lanes.yaml`; the workflow never types it. A change of `shards` changes the job names that the staging parity check compares between the proof head and the latest merged pull request head, so a new count is merged into the development branch before the next staging proof is cut.

### Recording and the lane table

- `pytest --ci-record DIR` (registered in `tests/conftest.py`, written by `tests/ci_support/record.py`) saves what a run collected and deselected in `DIR/record.json`, and the seconds of each test in `DIR/timing-*.json`. The environment variable `CI_LANE` names the lane in the record. Without the option nothing is recorded, so `make test` and `uv run pytest` record nothing. `make test` runs a parallel step (`-n auto --dist worksteal`) and then, alone, the serial files of the `Makefile` variable `SERIAL_TESTS`; set the environment variable `PYTEST_XDIST_AUTO_NUM_WORKERS` to use fewer workers. Under xdist only one process writes `record.json` and every worker writes its own timing file.
- `tests/ci_support/lanes.yaml` is the one place that lists the paths that must not run in a shared run (loaded by `tests/ci_support/lanes.py`). Entries of kind `ignore-everywhere` feed `collect_ignore` in `tests/conftest.py`; the one entry of kind `serial-only` is `tests/cli/test_verify_sync_hooks.py`. It also names the recorded lanes and their artifacts: one template lane `shard` that the loader expands into `shard-0` to `shard-<K-1>` (artifacts `ci-record-shard-<i>`), where `shards` is the one place the count K is written, and which together form the lane group `big` (the meaning of the old single lane: the job "Test on Python 3.10"); `swarm-imm` (`ci-record-swarm-imm`), `swarm-inv` (`ci-record-swarm-inv`) and `lint-serial` (`ci-record-lint-serial`). A ledger destination that names `big` is met by the union of the shard lanes' records.
- `tests/cli/test_verify_sync_hooks.py` raises `SerialOnlyError` when it is imported inside an xdist worker. Running the whole suite with `-n` and no `--ignore=tests/cli/test_verify_sync_hooks.py` therefore stops at that guard; the `shard` jobs pass the `--ignore`, and the serial step of the `lint` job runs the file alone.

### The command line tool

`scripts/ci_selection.py` uses only the standard library and PyYAML. Exit code 0 is ok, 1 is a failed check and 2 is an unreadable input; `--json` prints JSON for machines. Its subcommands:

- `scripts/ci_selection.py inventory` lists the test files that should run (the files under `testpaths`, minus the exclusions).
- `scripts/ci_selection.py check --phase plan|job|summary|compare` is the completeness check. `plan` needs every test file in exactly one lane, `job` compares one lane's record with its planned files, its marker expression and the ledger, `summary` needs a current record of every lane of the run, and `compare` checks a candidate's collected tests and their results against a baseline's. `--baseline` (job and summary) records the run and does not evaluate it. `compare` works on one unit at a time: the lanes of one group together are one unit, and a lane without a group is a unit of its own. The candidate side of a group is the merged records of its lanes. The baseline side of a group is the folder `ci-record-<group>` (the one-lane record of the unchanged workflow) when it holds a `record.json`, and the merged records of the same lanes otherwise. A test that is on only one side of a unit, or whose result changed, fails the check unless the `--expected FILE` or a ledger row accepts it, by these rules:
  - A ledger row counts only when its action is `drop`, `merge`, `move` or `reduce` and it names the test's id or its whole file (for a rename line that applies, the old or the new one). A `keep` row accepts no difference.
  - The expected file has one entry per line: a whole test file path, a full node id, or a rename written `old-id -> new-id` with two full node ids (for example `tests/a/test_a.py::test_old -> tests/a/test_a.py::test_new`), each optionally followed by a tab and a reason. Blank lines and lines that start with `#` are skipped. A test on only one side of a unit is accepted and printed as a note when its id or its whole file is listed, unless a rule below refuses it.
  - A rename line applies in a unit when the old id is only in the baseline side and the new id only in the candidate side of that unit. The two results are then compared. The same result is accepted and printed as a note, unless the last rule refuses it. A changed result needs a ledger row when the new result is `passed`, and is refused whatever the ledger says when it is not. A rename line that applies in no unit accepts nothing and is printed as unused. Two rename lines with the same old id, or the same new id, are an input error, even when the lines are identical.
  - The expected file never accepts a changed result of a test that has the same id on both sides of a unit, or of a rename line that applies. A ledger row still can, except for a rename whose new result is not `passed`. An old and a new id listed on two separate lines are not paired, so their results are not compared with each other.
  - A test that is only in the candidate side of a unit and whose result is not `passed` is refused whatever the expected file or the ledger says, unless a rename line that applies pairs it with an old test with the same result. So a skipped test that moves into a unit whose baseline does not hold its id is refused. A move between two lanes of one group is not a difference by itself.
  - The check fails when a candidate record lists the file of an expected entry (for a rename, the new id's file) as skipped as a whole, whatever the ledger says and whether or not a rename line applies, because that record holds no test ids for the file. A new file that is skipped as a whole and is not the file of such an entry is not reported.
- `scripts/ci_selection.py ledger --validate` checks the ledger, and `ledger --markdown` prints it as a table for a pull request.
- `scripts/ci_selection.py partition [--shards K] [--index i]` assigns whole files to shards from the timing record, through the one function `shard_bins`. With no option it reads `shards` from `tests/ci_support/lanes.yaml`; an explicit `--shards` still overrides it and never goes through the table. The planner and the shard jobs call it with no option.
- `scripts/ci_selection.py timings --from DIR` regenerates the timing record `tests/ci_support/timings.json` from the `timing-*.json` files of one or more runs, one folder per run (`--from` takes several folders and can be repeated); it is the one regeneration command, and the record stays frozen from the first matched baseline run to the last final run. See "The timing record" below.
- `scripts/ci_selection.py lane --name NAME` prints the pytest words of one lane; for a shard lane it prints the sorted files of that shard and an `--ignore` for the serial-only file.
- `scripts/ci_selection.py trials [--verify]` checks the saved trial manifests: every manifest is there, none overlaps another, and with `--verify` every listed id still collects.
- `scripts/ci_selection.py report --baseline FILE... --candidate FILE...` reads saved `gh run view <id> --json jobs` files and prints, for each reading, the ratio against one fifth of the baseline median, the time until all required results, the bounding job and a verdict.

Locally: `make ci-check` runs the inventory, `ledger --validate` and the plan phase of `check`; `make ci-lane LANE=<name>` runs one lane (`ARGS="--collect-only -q"` adds pytest arguments), so `make ci-lane LANE=shard-<i>` runs one shard locally.

### The timing record

`partition` splits the test files into shards by the seconds in `tests/ci_support/timings.json`. A file without an entry counts as the mean of the recorded files, so a slow new file can make one shard much longer than the others.

The "Test Summary" job (`check --phase summary`) names every test file that ran and has no entry, with its measured seconds, in the job log and on the run's summary page. A file over 60 seconds also gets a GitHub warning. The report is advice only: it never fails the run. A `--baseline` run reports nothing.

Rebuild the record when that warning appears, or when a change makes a recorded file much faster or slower. The freeze named in the `timings` bullet above still applies.

Build it from at least three full runs of one commit. For each test, `timings` takes the median of its seconds over the runs that have it, and a file's seconds are the sum of those medians. The runs must be separate, because a re-run of one run replaces its artifacts; a push run plus two manual starts of the `Tests` workflow is one way. Download each run into its own folder, then build the record and commit the new file:

```bash
gh run download <run-id> --repo IronbellyOrg/IronClaude --pattern 'ci-record-*' --dir <folder>/<run-id>   # once per run
uv run python scripts/ci_selection.py timings --from <folder>/<run-1> <folder>/<run-2> <folder>/<run-3> --source-run "<the run ids>"
```

### The ledger

`tests/ci_support/ledger.yaml` lists every test that is dropped, merged, moved, reduced or kept on purpose, so that a test that disappears from a lane is always explained. The five actions are `drop`, `merge`, `move`, `reduce` and `keep`. A row other than `keep` needs the protection lost, why the return on investment is too low, what still covers it, how to revert it, an approver, and the time saved (measured worker seconds and run links). The file starts with one `keep` row for every id that the big job and a swarm lane both collect today; the coordinator approved them on 2026-12-23 (approver `COORD-IronClaude, 2026-12-23`), and 21 more on 2026-12-25 for the new swarm tests (approver `COORD-IronClaude, 2026-12-25`). It also holds 23 `drop` rows for the test ids that pull requests 1653 and 1688 removed or changed, which the owner approved on 2026-12-23. On a `drop`, `merge`, `move` or `reduce` row the approver must read `owner: <name>, <date>`, and `ledger --validate` refuses anything else. That guards against mistakes only: the tool cannot tell who typed the text.

### Fail-closed aggregation and the artifacts

Each lane (every shard lane, `swarm-imm`, `swarm-inv` and `lint-serial`) writes its record, uploads it as its own artifact (each upload step sets `overwrite: true`, so a re-run of a failed job can upload again) and ends with `scripts/ci_selection.py check --phase job`. The `test-summary` job ("Test Summary") downloads the artifacts of every lane without merging, runs `check --phase summary`, and fails unless every job it needs succeeded. A manual `workflow_dispatch` run has the boolean input `baseline`; set to true it passes `--baseline` to every check step.

### The trial workflow

`.github/workflows/ci-trial.yml` ("CI trial") starts only by hand, with the inputs `strategy`, `arm` and `manifest`. It repeats the install steps of the `shard` job (the first four steps, which the gate job `test` no longer holds) and runs one saved batch of tests, from `tests/ci_support/trials/S-01.txt` to `tests/ci_support/trials/S-10.txt`, once per run. Run `uv run python scripts/ci_selection.py trials --verify` before every trial: the ids of a manifest can be renamed by a later change, and `--verify` reports any that no longer collect.

Because a workflow that only starts by hand has no run on a pull request head, the staging proof (row P3 of `docs/developer-guide/branch-protection.md`) has one extra step: once `ci-trial.yml` is on the staging branch, the owner starts `gh workflow run "CI trial" --repo IronbellyOrg/IronClaude --ref <the proof head branch>` and the run must show in the run list of the proof head.

### The owner's rules

On 2026-12-22 the owner answered the question whether splitting the one job into jobs that run side by side counts toward the five times target (decision D1 of the design): "9) yes - we also have the capacity to spin up more runners if needed". On 2026-12-23 the owner answered the remaining questions in chat: "everything approved except 10 - hold until 80%" (item 10 is not about this issue). The four rules that answer settles:

1. Sample rule: at least three runs before and at least three after, and the median is reported with its spread.
2. The total wait until every required result is in is also part of the five times target, beside the longest shard job.
3. The coordinator approves `keep` rows of the ledger; only the owner approves a row that drops, merges, moves or reduces a test.
4. No test moves to a later lane without the owner's own yes for that test.

The five times target is not claimed as a result of this change: a prediction from the timing record is not a result.
