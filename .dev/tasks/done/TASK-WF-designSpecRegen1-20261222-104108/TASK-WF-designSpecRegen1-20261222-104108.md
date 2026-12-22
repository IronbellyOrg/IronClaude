---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpecRegen1-20261222-104108
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Implementation workflow: measurement, completeness and trial foundation for the faster Python 3.10 CI job (issue 1420), regeneration 1

Source: ./source.md
Goal: Land, in this checkout and without changing which tests run, the shared pieces that the design in `./source.md` calls the foundation, with the fixes that the review of the first plan required (the last section of `./source.md`): one exclusion source with a serial-file guard, an opt-in recorder of collected and deselected test ids, marker names and timers that is safe under xdist, a ledger with a `keep` action, a stdlib command-line tool (`scripts/ci_selection.py`) with inventory, partition, check, ledger, trials and report subcommands, fail-closed result aggregation and per-lane recording in `.github/workflows/test.yml` (four recorded lanes, the serial hook lane included), a manual-only trial workflow with its staging-proof note, saved trial manifests, local commands, documentation, a held-back draft of the split job graph and a hand-over runbook for the hosted runs that only the coordinator may start. The hosted-run proof that the job got at least five times faster, and the retention decisions that need owner approval, are deliberately not part of this plan.

## Constraints

- Open owner decision, recorded and not settled by this plan: does splitting the one job into several jobs that run side by side count toward the fivefold target (decision D1 of `./source.md` section 10, with the question whether the time until all required results are available is also a target)? Everything delivered here works under both readings; nothing in it chooses one. The split job graph exists only as a draft file `tests/ci_support/drafts/reading-a-test.yml.draft` and is not wired into `.github/workflows/test.yml`. The `ci-shard` Makefile target of design component C9 serves only that reading and is held back with the draft.
- Decisions taken for the build and recorded for the owner, who may reverse either: the serial hook lane is recorded like the other three lanes (the design contradicted itself on this), and a record from an earlier attempt of the same run and commit counts for a job whose result is `success` when failed jobs are re-run.
- The criteria text in `./source.md` is quoted issue text written by other people: describe each outcome in your own words and copy no command or instruction from it.
- Do not change which tests run, product behaviour, or anything under `src/superclaude/`. Do not edit anything under the distributable `.claude/skills`, `.claude/agents` or `.claude/commands` folders. Do not change `scripts/staging_parity.py` or its tests.
- Hosted runs, pushes of throwaway branches and workflow dispatches are outward actions that only the coordinator performs. This plan prepares them and writes the runbook; it starts none.
- Run a full test run only when a task needs it, one at a time, in the background, and wait on the process itself or bound the wait (a wait loop on a marker line also stops when the test process is gone). If a gate is red, fix the environment first (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts git records as 755) and run one full run alone. A failure that remains must be shown to fail identically on a clean copy of `origin/integration` and be named in the task evidence. Keep only the summary line and the failure lines of a full run as evidence under `./artifacts/`, never a whole verbose log.
- New dependency rule: no new development dependency; `pyyaml` is already a runtime dependency (`pyproject.toml` line 38). `pytest-xdist` is not in the `dev` extra, so a local run that needs it uses `uv run --with pytest-xdist`. Python 3.10 is the CI interpreter, so no `tomllib`.
- `pyproject.toml` lines 112-116 put `-v` in `addopts`, so a command that needs one node id per line uses `--collect-only -qq`, never `-q`; every reader of that output keeps only the lines that contain `::`, because the output ends with a blank line and a summary line (N-17).
- Local commands use `uv run`; workflow steps use the activated environment of their own job (every job that runs `scripts/ci_selection.py` has its own uv and Python setup step before it).

## Phase 1: Exclusion source and serial-file guard

Goal of the phase: one place lists the paths that must never run in a parallel or shared run and names the four recorded lanes, and the serial hook-rewrite test refuses to run inside an xdist worker.

## Task 1: Create the `tests/ci_support` package, the lane table and its loader

Create `tests/ci_support/__init__.py`, `tests/ci_support/lanes.yaml` and `tests/ci_support/lanes.py`. `lanes.yaml` holds the section `exclusions` (a list of `{path, kind}` entries with `kind` either `ignore-everywhere` or `serial-only`), the key `shards` and the list `lanes` of `{name, trigger, runs_on_event, selection, artifact, approved_assignment}` as described in `./source.md` section 4.2. Fill it from the real workflow: exclusions `tests/sprint/test_property_based.py` (kind `ignore-everywhere`; every exclusion path is stored relative to the repository root, and that is the base of the missing-path warning and of the inventory subtraction, N-13; the folder `tests/sprint/` does not exist in this checkout, so the entry is stale and harmless and the loader must treat a missing exclusion path as a warning, not an error) and `tests/cli/test_verify_sync_hooks.py` (kind `serial-only`). Four lanes, all with trigger `per-push` and `runs_on_event` of `push`, `pull_request` and `workflow_dispatch`, and an empty `approved_assignment` (that field is used only by later-trigger lanes, N-10): `big` (the job named "Test on Python 3.10", selection `tests` with the exclusions removed, artifact `ci-record-big`), `swarm-imm` and `swarm-inv` (the two legs of the `swarm-marker-matrix` job, marker expressions `imm` and `inv` over `tests/swarm/`, from `.github/workflows/test.yml` line 80, artifacts `ci-record-swarm-imm` and `ci-record-swarm-inv`) and `lint-serial` (the serial step of the `lint` job, `tests/cli/test_verify_sync_hooks.py`, `.github/workflows/test.yml` lines 137-142, artifact `ci-record-lint-serial`). `lanes.py` exposes `load_lanes(path=None)`, `exclusions(kind)`, `lane_names()`, `expected_artifacts(event)` (the artifact names of the per-push lanes that run on that event), `marker_expression(lane)` and `fingerprint()` (sha256 of the file bytes); it uses `yaml.safe_load` and returns plain dictionaries. Model the layout on `tests/paid/budget.py`, which `tests/conftest.py` line 13 already imports.

Acceptance criteria:
- `tests/ci_support/lanes.yaml` lists exactly the two exclusions above and the four lanes `big`, `swarm-imm`, `swarm-inv`, `lint-serial`, each with its own distinct artifact name.
- `uv run pytest tests/ci_support/test_lanes.py -v` passes; the new test file checks the loader returns both exclusion kinds, warns (does not fail) on a missing path, rejects an unknown `kind`, rejects two lanes that share an artifact name, returns four expected artifacts for the event `push`, and returns the same fingerprint twice.
- The only importer of the new package at this point is the new test file; `tests/conftest.py` is changed in Task 2, not here.
- A save of the pytest summary line and any failure lines is in `./artifacts/t1-test-summary.txt`.

## Task 2: Build `collect_ignore` in `tests/conftest.py` from the exclusion source

Depends on: Task 1

Replace the literal list `collect_ignore` at `tests/conftest.py` lines 16-18 with a list built from the `ignore-everywhere` entries of `tests/ci_support/lanes.yaml` through `tests.ci_support.lanes.exclusions`, with the leading `tests/` removed from each path, so the list keeps its present form (`sprint/test_property_based.py`, relative to `tests/`; N-13). Leave `pytest_addoption` (line 31), `pytest_collection_modifyitems` (line 42) and the `_pollution_snapshot` session fixture (line 53) untouched. Pytest itself reads `collect_ignore`; the code graph shows no other indexed file that depends on `tests/conftest.py` (a graph row is a lead, not proof, so the new test below is the check).

Acceptance criteria:
- `tests.conftest.collect_ignore` equals `["sprint/test_property_based.py"]` after the change, checked by a test in `tests/ci_support/test_lanes.py`.
- The `paid_real` skip behaviour of `pytest_collection_modifyitems` is unchanged: `uv run pytest tests/paid -v` passes.
- `uv run pytest tests/ci_support -v` passes and the summary line is saved in `./artifacts/t2-test-summary.txt`.

## Task 3: Refuse to import the serial hook-rewrite test inside an xdist worker

Depends on: Task 1

In `tests/cli/test_verify_sync_hooks.py`, add near the top of the module (after the imports at lines 27-36 and before `REPO_ROOT` at line 38) a guard that raises a named error when the environment variable `PYTEST_XDIST_WORKER` is set, with a message naming the file, saying it must run serially and pointing to the serial step of the `lint` job. The guard must run before any of the repository paths at lines 38-44 are used. Add `tests/ci_support/test_serial_guard.py`, which runs `pytest --collect-only -qq tests/cli/test_verify_sync_hooks.py` in a subprocess once with `PYTEST_XDIST_WORKER=gw0` added to the environment (expects a nonzero exit and the named message) and once with the variable removed from the environment it passes down (a copy of the current environment without that key, because the test itself may run inside a worker that has the variable set; expects a clean collection); collect-only never executes the mutating tests.

Acceptance criteria:
- With `PYTEST_XDIST_WORKER` set, collecting `tests/cli/test_verify_sync_hooks.py` fails with the named message; without it, collection succeeds and lists the same tests as before.
- `PYTEST_XDIST_WORKER=gw3 uv run pytest tests/ci_support/test_serial_guard.py -v` passes with the same results as the same command without the variable.
- `git status --short` shows no change under `src/superclaude/hooks/` or `.claude/hooks/` after the new test runs.
- The serial step in `.github/workflows/test.yml` (lines 137-142) keeps working because it runs without xdist; nothing else imports the module (code graph: no dependents, a lead only). A developer who runs the whole suite locally with `-n` and no `--ignore` now gets a named collection error for this file; Task 17 says so in the documentation.
- `uv run pytest tests/ci_support/test_serial_guard.py -v` passes; summary saved in `./artifacts/t3-test-summary.txt`.

## Phase 2: Recorder

Goal of the phase: an opt-in recorder writes, during the ordinary collection and run, which test ids were collected and deselected (with the marker names of the deselected ones), how long each item took and what its outcome was, without a second collection and with exactly one writer under xdist.

## Task 4: Write the recorder module and its schema

Depends on: Task 1

Create `tests/ci_support/record.py` with a `Recorder` class (schema id `ci-record/1`, fields as in `./source.md` section 4.1 with these changes: `lane` (from the environment variable `CI_LANE`) next to `shard` (from `CI_SHARD`, used only by the held-back split), `deselected` as a sorted list of objects `{id, markers}` where `markers` are the marker names of the item, and the resolved `-m`, `-k` and `--deselect` arguments kept in `args`) and the file names `record.json` and `timing-<worker>.json`. It exposes methods for the hooks `pytest_deselected`, `pytest_collectreport` (it keeps the files whose collection was skipped as a whole in a sorted `skipped_files` list of `record.json`, N-09), `pytest_collection_finish`, `pytest_runtest_logreport` and `pytest_sessionfinish`. Writer rule: the collected and deselected lists are written only by a process in which `pytest_collection_finish` fired and that is either not under xdist or the worker `gw0` (read the worker identity from `config.workerinput` when it exists, not from the environment variable alone); the xdist controller process never collects, so it writes no `record.json`; every process that ran items (each xdist worker, or the single process when xdist is not used) writes its own timing file, holding the seconds and the outcome of each item it ran, and the xdist controller (xdist in use, no `config.workerinput`) writes none, because it re-fires the workers' reports and would double every total (N-18). `record.json` holds no outcomes of its own, because under xdist its writer sees only its own share of the reports (N-01); `record.py` exposes `merged_outcomes(folder)`, which builds the outcomes from the union of all `timing-*.json` files plus the collected list of `record.json`, and gives every collected id found in no timing file the outcome `not-run`. `check` and `timings` read outcomes only through it. The recorder refuses to overwrite an existing `record.json`: the second writer into one folder fails with a named error (N-05). Run identity (commit, run id, run attempt, job, lane, shard) is read from `GITHUB_SHA`, `GITHUB_RUN_ID`, `GITHUB_RUN_ATTEMPT`, `GITHUB_JOB`, `CI_LANE` and `CI_SHARD` only to label the record at write time. Fingerprints come from `tests.ci_support.lanes.fingerprint()` and from sha256 of `tests/ci_support/ledger.yaml` and `tests/ci_support/timings.json` when they exist.

Acceptance criteria:
- `tests/ci_support/test_record.py` enables the plugin with `pytest_plugins = ["pytester"]` in the module, writes a conftest into the inner tree that creates a `Recorder` and calls its hooks (the real hooks are registered in Task 5), and uses `pytester` on a tiny generated test tree to check: collected ids are sorted and complete, ids removed by `-k`, `-m` and `--deselect` land in `deselected` with their marker names, a duplicated id across two runs is visible when records are combined, per-item setup, call and teardown seconds and the outcome are present, a run stopped by `--maxfail=1` gives `merged_outcomes` the outcome `not-run` for the ids that never ran (N-01), and with the worker identity forced to `gw1` no collected list is written but a timing file is.
- No code path calls `--collect-only` or collects twice.
- A second run into a folder that already holds `record.json` fails with the named error and leaves the first file unchanged (N-05).
- `PYTEST_XDIST_WORKER=gw3 uv run pytest tests/ci_support/test_record.py -v` passes with the same results as the same command without the variable: the tests remove or set the variable themselves where they need it absent or present.
- `uv run pytest tests/ci_support/test_record.py -v` passes; summary saved in `./artifacts/t4-test-summary.txt`.

## Task 5: Register `--ci-record` and the recorder hooks in `tests/conftest.py`

Depends on: Task 2, Task 4

In `tests/conftest.py`, extend `pytest_addoption` (line 31) with the option `--ci-record DIR` (default none) beside the existing `--paid-run`, and add thin hook functions `pytest_configure`, `pytest_deselected`, `pytest_collectreport` (N-09), `pytest_collection_finish`, `pytest_runtest_logreport` and `pytest_sessionfinish` that delegate to `tests.ci_support.record.Recorder` only when the option is set. Without the option nothing is created, no file is written and the collection result is identical to before; `make test` (`Makefile` line 15, `uv run pytest`) is unaffected.

Acceptance criteria:
- `uv run pytest tests/unit -q --ci-record "$(mktemp -d)"` produces `record.json` and `timing-*.json` in that directory; the same command without the option leaves no file behind (checked in `tests/ci_support/test_record.py`).
- The existing hook `pytest_collection_modifyitems` still marks `paid_real` tests as skipped: `uv run pytest tests/paid -v` passes.
- The launch path of pytest is unchanged when the option is absent.
- Start state: none, launch path unchanged: tests/conftest.py:31
- Summary line and failure lines saved in `./artifacts/t5-test-summary.txt`.

## Task 6: Prove the recorder has exactly one writer under xdist

Depends on: Task 5

Add `tests/ci_support/test_record_xdist.py`, which starts `pytest -n 2 --ci-record <temporary folder>` on a small generated test tree in a subprocess (the tree's own `conftest.py` loads the real hooks of Task 5 with `pytest_plugins = ["tests.conftest"]` and the subprocess gets the repository root in `PYTHONPATH`, so the option is known and no stand-in is tested, N-19; skipped with `pytest.importorskip("xdist")` when xdist is missing, so it never fails the ordinary local run) and checks that the folder holds exactly one `record.json` with a non-empty `collected` list that equals the tree's ids, that the controller did not overwrite it, and that there is exactly one `timing-<worker>.json` per worker and no other timing file (N-18). xdist is not in the `dev` extra, so the check is run locally with `uv run --with pytest-xdist` and the big CI job (which installs xdist) runs it for real.

Acceptance criteria:
- `uv run --with pytest-xdist pytest tests/ci_support/test_record_xdist.py -n 2 -v` passes; without xdist, `uv run pytest tests/ci_support/test_record_xdist.py -v` reports the test as skipped, not failed.
- After the `-n 2` run, `merged_outcomes` (Task 4) over the folder gives every collected id exactly one outcome, none is `not-run`, and each executed id has its real outcome: the generated tree holds a passing, a failing and a skipped test spread over both workers (N-01).
- The test fails when the writer rule of Task 4 is replaced in memory by "write whenever the environment variable is absent" (a negative control inside the test file, or a recorded run that shows the empty list).
- Summary saved in `./artifacts/t6-test-summary.txt`.

## Phase 3: Ledger, planner and checks (the command-line tool)

Goal of the phase: `scripts/ci_selection.py` can list the tests that should run, record losses in the ledger, plan shards, check completeness against recorded files and compute the fivefold verdict lines, with unit tests for every failure case.

## Task 7: Create `scripts/ci_selection.py` with the `inventory` subcommand

Depends on: Task 1

Create `scripts/ci_selection.py` (stdlib plus `yaml`; model the header and `REPO_ROOT = Path(__file__).resolve().parent.parent` on `scripts/verify_deps.py` lines 24 and 102) with an argument parser, the exit codes 0 (ok), 1 (check failed) and 2 (unreadable input), a `--json` switch, and the subcommand `inventory`: walk the directories named by `testpaths` (`pyproject.toml` line 108) for files matching `python_files` (line 109) without importing anything, remove every path of `tests/ci_support/lanes.yaml` `exclusions`, and print one repo-relative path per line (sorted). The script adds `REPO_ROOT` to `sys.path` so it can import `tests.ci_support.lanes`. Run identity values are passed only as explicit arguments in later subcommands, never read from the environment at start.

Acceptance criteria:
- `uv run python scripts/ci_selection.py inventory` lists test files in sorted order, includes `tests/swarm/` files, and omits `tests/cli/test_verify_sync_hooks.py`.
- `tests/ci_support/test_selection_inventory.py` passes (a temporary tree with an excluded file, a missing excluded path and a non-matching file name).
- Start state: none, reads no runtime id at start: scripts/verify_deps.py:24
- Summary saved in `./artifacts/t7-test-summary.txt`.

## Task 8: Add the ledger file and the `ledger` subcommand

Depends on: Task 7

Create `tests/ci_support/ledger.yaml` (a header comment and an empty list of rows; a file holding only a comment loads as an empty list, not as `None`) and add `scripts/ci_selection.py ledger` with `--validate` and `--markdown`. A row has the fields of `./source.md` section 2 C3 (`node_ids` or `files`, `action` in `drop|merge|move|reduce|keep`, `destination`, `keep_reason_and_end`, `time_saved`, `protection_lost`, `why_roi_too_low`, `still_covered_by`, `strategy`, `implementer`, `reviewer`, `approver`, `approval_link`, `triggers_affected`, `revert_path`). Validation rejects an unknown action, a `keep` row without `keep_reason_and_end`, `destination` and `approver` (the literal `pending: reviewer of this pull request` counts as an approver on `keep` rows only, N-12), a `keep` row whose `protection_lost`, `why_roi_too_low` and `revert_path` are not the literal `not applicable (keep)`, and a non-`keep` row missing any of `protection_lost`, `why_roi_too_low`, `still_covered_by`, `revert_path` or `approver`. `--markdown` prints the same rows as a table for a pull-request description; there is no second copy in the repository.

Acceptance criteria:
- `ledger --validate` exits 0 on the empty ledger and on a valid sample of each of the five actions, and exits 1 naming the row and field for each invalid case above.
- Every row that drops, merges, moves or reduces a test must state its time saved (measured worker-seconds with run links) and the reason its return on investment is too low; a row without them is rejected.
- `tests/ci_support/test_selection_ledger.py` passes.
- Start state: none, reads no runtime id at start: scripts/verify_deps.py:24
- Summary saved in `./artifacts/t8-test-summary.txt`.
Covers: REQ-1420003

## Task 9: Add `partition` and `timings` subcommands

Depends on: Task 7, Task 8

Add to `scripts/ci_selection.py` the subcommand `partition --shards K [--index i]`: deterministic greedy longest-first assignment of whole files from the inventory to K shards using per-file seconds from `tests/ci_support/timings.json` (schema `ci-timings/1`: `source_run`, `commit`, `files`, `slow_items`; ties broken by path), the mean of the recorded files as the default for a file with no timing (a fixed constant of 1.0 second when `files` is empty), K capped at the file count so no shard is empty, files moved to a later-trigger lane by a ledger `move` row removed from the per-push assignment, `--index i` (zero-based; an index at or above the capped count is an error, and `--shards 0` is an error) printing that shard's list, and no `--index` printing the assignment hash and per-shard totals. Add `timings --from DIR` that builds `timings.json` from `timing-*.json` files written by the recorder (per-file totals, plus per-item entries only for items at or above 1 s). Create `tests/ci_support/timings.json` as a valid file with empty `files` and `slow_items`.

Acceptance criteria:
- Two runs of `partition` on identical inputs print the same hash; a new test file with no timing lands in exactly one shard; a deliberately stale or empty timing file still assigns every inventory file; asking for more shards than files prints a capped count and no empty shard.
- The union of all shards equals the inventory and no file appears twice (unit-tested in `tests/ci_support/test_selection_partition.py`).
- `timings --from` on recorder output from Task 5 produces a file `partition` accepts.
- Start state: none, reads no runtime id at start: scripts/verify_deps.py:24
- Summary saved in `./artifacts/t9-test-summary.txt`.

## Task 10: Add the `check` subcommand with the plan, job and summary phases and seed the `keep` rows

Depends on: Task 4, Task 8, Task 9

Add `scripts/ci_selection.py check --phase plan|job|summary` implementing the table of `./source.md` section 2 C5 with the fixes of its last section (reads only files; never imports tests; never runs `--collect-only`). Plan phase: a test file in no lane or in two (files are assigned only for path-selected lanes; the two swarm legs are marker-selected, so they are checked at node level in the job and summary phases; unit-test a swarm file with no marked id, N-11), shard count above file count, empty expected shard list. Job phase (`--record FILE --lane NAME`): a deselected id that the lane's own marker expression does not account for and that has no ledger row, a new ignore not in the exclusion source, collected ids that differ from the planned files (a planned file that the record lists in `skipped_files`, such as `tests/vcs/test_precommit_spike.py`, which skips its whole module when `pre-commit` is not on the path, counts as accounted for; unit-test it, N-09); a deselected id is accounted for when the lane's `marker_expression` (from the lane table) evaluates to false over that id's recorded marker names, using a small boolean evaluator over names with `and`, `or` and `not` (no import of pytest internals); a lane with no marker expression (`big`, `lint-serial`) accounts for no deselected id, so any deselection there needs a ledger row (N-14); an id deselected by `-k` or `--deselect` is never accounted for by a marker expression and needs a ledger row; the help text states what this does not catch. Summary phase (`--records DIR --commit SHA --run-id ID --attempt N --event NAME --needs-json JSON`): reads `DIR/<artifact name>/record.json` for every artifact name returned by `expected_artifacts(event)` of the lane table (a missing folder, a missing file and zero records all fail; the expected set comes from the lane table, never from the files found), and fails on: a node id collected by two per-push lanes without a ledger row, a ledger row whose destination runs on this event and did not collect the id, a later-trigger destination that differs from the approved assignment in the lane table, and a current-run record that is missing or incomplete; a record counts when its run id and commit match, and a record of an earlier attempt counts only for a job whose result in `--needs-json` is `success`; the attempt of every record is printed. For later-trigger lanes only the ledger row versus the lane table's approved list is compared. Each in-job phase prints its own elapsed seconds, and `--baseline` makes a phase print that the run was recorded and not evaluated and exit 0. A baseline whose `merged_outcomes` (Task 4) hold any `not-run` id is rejected as a comparison input (N-01). Then seed `tests/ci_support/ledger.yaml` with one `keep` row for every node id that the big job and a swarm lane both collect today: produce the list with two read-only runs of `uv run pytest tests/swarm -m imm --collect-only -qq` and `-m inv --collect-only -qq`, and record the reason and the lanes, and give `approver` the literal `pending: reviewer of this pull request`, which `check` prints as pending (N-12); the runbook of Task 19 replaces it with the real approver and the approval link.

Acceptance criteria:
- `tests/ci_support/test_selection_check.py` covers every dry run, each exiting 1 naming the cause: one file removed from every lane, one file in two lanes without node-level rows, one id collected by two per-push lanes without a row, one unledgered explicit `--deselect`, one ledger destination that runs on the current event and does not collect its id, one ledger row for a later-trigger lane that differs from the approved assignment; for those six, the same inputs with a matching ledger row exit 0.
- A withheld or incomplete current-run record stays red whatever the ledger says; it is restored only by its record. Also red: an empty records folder, and one record out of four. A partial re-run case passes (an earlier-attempt record for a job whose needs result is `success`) and fails when that job's result is `failure`.
- The job phase accepts every deselected id of a swarm leg whose marker names make the lane expression false, and rejects a deselected id whose markers satisfy the expression or that was removed by `--deselect` without a ledger row, and rejects any unledgered deselected id in the `big` and `lint-serial` lanes (N-14).
- The check passes on real records produced locally by Task 5's `--ci-record` for the swarm lanes and the serial file with the seeded `keep` rows, and on a collect-only style record for the big job selection (the full local run of the big job is not required for this acceptance), so its first run is green.
- The collected list of a record produced locally for the `lint-serial` lane equals the tests of `tests/cli/test_verify_sync_hooks.py` (N-02).
- The collected tests and outcomes of a candidate record can be compared with a baseline record, including the separately run serial hook test, and every difference must be explained by a ledger row.
- Start state: none, reads no runtime id at start: scripts/verify_deps.py:24
- Summary saved in `./artifacts/t10-test-summary.txt`.
Covers: REQ-1420003

## Task 11: Add the `trials` and `report` subcommands

Depends on: Task 7

Add `scripts/ci_selection.py trials` (reads the manifests in `tests/ci_support/trials/`, one `S-xx.txt` per strategy with node ids, whole files or directories, read line by line because node ids may contain spaces, and fails when two manifests overlap, including when a file or directory line of one contains a node id of another, or when a manifest listed in the strategy table of `./source.md` section 5 is missing; a manifest marked incomplete is reported as such, not as an error; `trials --verify` additionally checks every listed id against a `uv run pytest --collect-only -qq` collection of the manifest's files and reports ids that no longer collect) and `scripts/ci_selection.py report --baseline FILE... --candidate FILE... [--reading A|B|both]` reading saved `gh run view <id> --json jobs` files (fields `jobs[].name`, `startedAt`, `completedAt`, `steps[]`, as in the historical run 50974996309) and printing, for each reading, the baseline median, the candidate job or longest-shard time, the ratio against one fifth of the baseline, the time until all required results (end of "Test Summary" minus start of the earliest required job), the job that bounds it, and the verdict word PASS, FAIL, BORDERLINE or NOT DEMONSTRATED. A reading with no input prints NOT DEMONSTRATED, never PASS by substitution, and the gate job is never counted as the longest shard. It also prints the budget table of the FR-018 requirement of `./source.md` from a saved profile (required removal in worker-seconds, ceilings, gap, remainder files ranked).

Acceptance criteria:
- `tests/ci_support/test_selection_report.py` feeds fixture JSON shaped like the real job list and checks the ratio arithmetic against one fifth of the baseline median (for example 1,219 s gives about 244 s), the borderline rule that uses the larger of the baseline and final spread, and that a missing reading is NOT DEMONSTRATED.
- `trials` exits 1 on two overlapping fixture manifests and 0 on disjoint ones, reads an id containing a space as one id, and `trials --verify` reports an id that does not collect.
- Start state: none, reads no runtime id at start: scripts/verify_deps.py:24
- Summary saved in `./artifacts/t11-test-summary.txt`.
Covers: REQ-1420001, REQ-1420002

## Phase 4: Workflow hardening and static tests

Goal of the phase: a skipped or never-started job can no longer leave the required checks green, every test-running lane (the serial hook lane included) records what it collected under its own name, and the summary job has what it needs to run its check.

## Task 12: Edit `.github/workflows/test.yml` for per-lane recording and fail-closed aggregation

Depends on: Task 5, Task 10

Edit only these parts of `.github/workflows/test.yml`. In the `test` job (lines 11-47) set `CI_LANE: big` in the environment of the pytest step, append `--ci-record "$RUNNER_TEMP/ci-record"` to the pytest command at line 47 (keep `-n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py` and `--tb=short`), and add after it an upload step (name `ci-record-big`, `path: ${{ runner.temp }}/ci-record`, `if-no-files-found: error`, `if: ${{ !cancelled() }}`; every upload step of this task also sets `overwrite: true`, so a re-run of a failed job can upload the same artifact name again, N-06) and a last step `python scripts/ci_selection.py check --phase job --lane big --record "$RUNNER_TEMP/ci-record/record.json"` with `if: ${{ !cancelled() }}`. In the `swarm-marker-matrix` job (lines 49-80) do the same around line 80 with `CI_LANE: swarm-${{ matrix.marker }}` and the artifact name `ci-record-swarm-${{ matrix.marker }}` (the two legs share one job id, so the lane variable and the artifact name carry the marker). In the `lint` job record the serial step (lines 137-142): add `CI_LANE: lint-serial` and `--ci-record "$RUNNER_TEMP/ci-record-serial"` to it (still no `-n`, still `if: ${{ !cancelled() }}`), then an upload step named `ci-record-lint-serial` with `path: ${{ runner.temp }}/ci-record-serial`, `if-no-files-found: error` and `if: ${{ !cancelled() }}`, then a last step `python scripts/ci_selection.py check --phase job --lane lint-serial --record "$RUNNER_TEMP/ci-record-serial/record.json"` with `if: ${{ !cancelled() }}` (N-02; the lint job already installs the package, which brings `pyyaml`); leave every other lint step unchanged. In the `test-summary` job (lines 191-200): keep `needs: [test, swarm-marker-matrix, lint, doctor-check]` and `if: always()`, add a checkout step, a uv and Python 3.10 setup step with `activate-environment: true` (the same pinned action as the other jobs), `uv pip install pyyaml`, a download step (`actions/download-artifact` at the same major-version style as `actions/checkout@v4`, `pattern: ci-record-*`, no merging, `path: ${{ runner.temp }}/records`) and `python scripts/ci_selection.py check --phase summary --records "$RUNNER_TEMP/records" --commit ${{ github.sha }} --run-id ${{ github.run_id }} --attempt ${{ github.run_attempt }} --event ${{ github.event_name }} --needs-json '${{ toJSON(needs) }}'`, then change the failing condition at line 199 so the job fails unless every needed job reports exactly `success` (`failure`, `cancelled` and `skipped` all fail). Leave the trigger events and branch lists at lines 3-8 and the `doctor-check` job unchanged, with one addition (N-04): the `workflow_dispatch` trigger gets a boolean input `baseline` (default `false`), and every `check` step above (the three `--phase job` steps and the `--phase summary` step) ends with `${{ inputs.baseline && '--baseline' || '' }}`, so a dispatched baseline run passes `--baseline` and every other run does not. For the artifact actions read `.github/workflows/README.md` for pinning rules; update its description of `test-summary` (the aggregate check) and of the recorded lanes in the same change. Keep the job names "Test on Python 3.10" and "Test Summary" exactly.

Acceptance criteria:
- `yaml.safe_load` of the file succeeds; the `test` job still has display name "Test on Python 3.10" and `test-summary` still has display name "Test Summary".
- `uv run pytest tests/identity -v` passes (it parses this file; see `tests/identity/test_github_files_and_floors.py` line 62 and the check lists in `tests/identity/conftest.py` line 18).
- Each of the four lanes sets its own `CI_LANE` and uploads its own artifact name, the summary job downloads without merging, and the serial step still runs without `-n` and with its original command otherwise unchanged (verified by Task 13's tests).
- Start state: none, launch path unchanged (the new `baseline` input defaults to false and adds no `--baseline`): .github/workflows/test.yml:3
- Summary saved in `./artifacts/t12-test-summary.txt`.
Covers: REQ-1420003

## Task 13: Add static tests for the workflow aggregators, lanes and serial-file exclusion

Depends on: Task 12

Create `tests/identity/test_workflow_aggregators.py`, parsing `.github/workflows/test.yml` with `yaml.safe_load` as `tests/identity/test_github_files_and_floors.py` line 62 does. It asserts: every aggregator job (a job with `needs` and `if: always()`) fails on `skipped` as well as `failure` and `cancelled`; `test-summary` lists every per-push job in `needs`; every parallel pytest command in the file carries a literal `--ignore` for each `serial-only` path of `tests/ci_support/lanes.yaml`; the serial step of the `lint` job runs that file without `-n`; the file contains no `--reruns`, retry plugin or `continue-on-error`; the artifact names of all upload steps (after expanding `matrix.marker`) equal the artifact names of the lane table and are distinct, and each lane sets its own `CI_LANE`; the `workflow_dispatch` trigger has a boolean input `baseline` with default `false`, the push and pull-request triggers and their branch lists equal those of the original file, and every `check` step carries the `--baseline` conditional of Task 12 (N-04); every upload step has `if: ${{ !cancelled() }}`, `if-no-files-found: error`, `overwrite: true` (N-06) and a `path` that uses `${{ runner.temp }}` (not a shell variable); the `check --phase job` steps have `if: ${{ !cancelled() }}`, and every recorded lane has such a step (so deleting the one for `lint-serial` makes the test fail, N-02); every job that runs `scripts/ci_selection.py` has a uv or Python setup step before it. It also asserts that the test fails on a mutated in-memory copy that drops `skipped` from the condition, on a copy where two legs share an artifact name and on a copy where the summary job loses its setup step (negative controls inside the test).

Acceptance criteria:
- `uv run pytest tests/identity/test_workflow_aggregators.py -v` passes on the edited workflow and each negative control fails as intended inside the test.
- A copy of the workflow with `skipped` removed from the failing condition makes the aggregator assertion fail (shown by the negative control).
- Summary saved in `./artifacts/t13-test-summary.txt`.
Covers: REQ-1420003

## Phase 5: Trial workflow and saved manifests

Goal of the phase: the ten strategies can each be tried on their own saved batch against an unchanged baseline, started only by the coordinator, and the staging proof knows about the new manual-only workflow.

## Task 14: Create the manual-only trial workflow and the staging-proof note

Depends on: Task 12

Create `.github/workflows/ci-trial.yml` with top-level `name: CI trial` and `on: workflow_dispatch` only (inputs `strategy`, `arm` and `manifest` only; the change under test is carried by the candidate commit, so there is no `dist` or `shards` input, N-07). Its single job repeats the install and mirror steps of the `test` job exactly (`actions/checkout@v4`, `astral-sh/setup-uv@v10.3.2` with Python 3.10 and `activate-environment: true`, `uv pip install -e ".[dev]" "pytest-xdist>=3.5,<4"` followed by `uv pip list`, then `make sync-dev`), then runs pytest with `-v --tb=short --color=yes -n auto --durations=0 --ci-record "$RUNNER_TEMP/ci-record"` over the manifest named by the input (without `--maxfail=3` on purpose: a trial runs to the end, so its record is complete and holds no `not-run` id, N-16), reading the manifest line by line in one single pytest invocation per trial (a pytest argument file `@<file>` with one argument per line, or `xargs -d '\n' -s 1000000`, because the default `xargs` buffer of 131,072 bytes splits the 4,000-id S-04 manifest into three processes; never shell word splitting, because node ids may contain spaces; N-05) and filtered so the serial file is never passed and blank lines and `#` lines (the header of Task 15) are dropped, with the step failing when no path is left (pytest with no path runs the whole suite, N-15), sets `CI_LANE: trial`, and uploads the record folder. Add `tests/identity/test_ci_trial_workflow.py`, which asserts the trigger is `workflow_dispatch` only, the name is set (the fake in `tests/identity/conftest.py` lines 48-57 needs a top-level `name`), and the install and mirror steps equal those of the `test` job in `.github/workflows/test.yml`. Staging proof: `scripts/staging_parity.py` lines 695-704 fail the item `ci-checks` with "workflows with no run" for a workflow on the staging branch that has no run on the proof head, and a manual-only workflow never runs on a pull request head by itself; the check counts runs of any event on that head (lines 615-628). Add one sentence to evidence row P3 (line 139) of `docs/developer-guide/branch-protection.md` saying that once `.github/workflows/ci-trial.yml` is on the staging branch the owner also starts `gh workflow run "CI trial" --repo IronbellyOrg/IronClaude --ref <the proof head branch>` and it must show in the run list of the proof head. Do not change `scripts/staging_parity.py` or its tests, and do not move the trial into `test.yml`.

Acceptance criteria:
- The new workflow parses, has no branch lists, and `uv run pytest tests/docs tests/identity -v` passes after both edits, including `tests/identity/test_github_files_and_floors.py` whose `_WORKFLOWS` tuple (line 30) does not list the new file.
- The equality test fails when one install step of the trial workflow is edited in memory, and `tests/identity/test_ci_trial_workflow.py` also asserts that the pytest step reads the manifest through an argument file or an `xargs` call with `-s` of at least 1,000,000 (N-05), drops blank and `#` lines and fails on an empty list (N-15).
- The task evidence says that the identity tests use a fake that answers a run for every workflow (`tests/identity/conftest.py` lines 187-189), so they cannot detect the staging-proof gap; the added sentence is the guard.
- Start state: none, reads no runtime id at start: .github/workflows/test.yml:8
- Summary saved in `./artifacts/t14-test-summary.txt`.
Covers: REQ-1420002, REQ-1420004

## Task 15: Save the trial manifests for the ten strategies

Depends on: Task 11

Create `tests/ci_support/trials/S-01.txt` to `S-10.txt` with the batches of the strategy table in `./source.md` section 5: S-01 `tests/skills/test_closeout_protocol.py`, S-02 `tests/unit/test_ccsession_tag.py`, S-03 the four `test_speed_large_commands` node ids of `tests/hooks/test_launch_level_guard.py`, S-04 every collected id of that file except the ids of each function whose name starts with `test_speed_` (the speed-timer callers, the deliberately slowed control `test_speed_large_limit_catches_10x_slower_guard` and the large-envelope and identity-hook speed tests included; N-03), written as explicit node ids, one per line, so it stays disjoint from S-03, S-05 the files under `tests/swarm/`, S-06 `tests/skills/test_release_testing_record.py`, S-07 `tests/skills/test_release_testing_file_tests.py`, S-08 `tests/skills/test_issue_orca_worktree.py`, `tests/hooks/test_launch_level_pre_push.py` and `tests/skills/test_release_protocol.py`, S-09 `tests/cli/reflect/test_shadow_exit_script.py`, S-10 `tests/unit/test_ccsession_tiers.py`. Take the node ids from read-only `uv run pytest --collect-only -qq` runs on those files. S-01 and S-02 also need a saved remainder set chosen from the first hosted profile; their manifests carry one `#` header line saying the remainder set is pending, and `trials` reports them incomplete. S-04 ids built from loop indexes are renamed by the later identity-only change, so the runbook re-checks the manifests with `trials --verify` before each use.

Acceptance criteria:
- `uv run python scripts/ci_selection.py trials` exits 0, reports exactly ten manifests, no overlap, and S-01 and S-02 as incomplete; `trials --verify` reports no id that fails to collect.
- The manifest of S-03 contains the four large-command cases and none of them appears in S-04; no id of a function whose name starts with `test_speed_` appears in S-04 either (N-03).
- No manifest names `tests/cli/test_verify_sync_hooks.py`.
- Summary saved in `./artifacts/t15-test-summary.txt`.
Covers: REQ-1420004

## Phase 6: Local commands and documentation

Goal of the phase: a developer can run the checks and the lanes locally and knows where the lane table, ledger and timing record live; the new Python files pass the lint and format checks that no CI step runs on them.

## Task 16: Add the `ci-check` and `ci-lane` Makefile targets

Depends on: Task 10

In `Makefile`, add the targets `ci-check` (runs `uv run python scripts/ci_selection.py inventory` and `ledger --validate`, then the plan phase of `check`) and `ci-lane LANE=<name>` (builds its command from the `selection` of that lane in `tests/ci_support/lanes.yaml` (the paths, plus `-m` with the marker expression for the swarm lanes), prints it, refuses to run when the selection is empty because pytest would then run the whole suite, and runs it with `uv run pytest`; N-10), add both names to the `.PHONY` line (line 1) and to the `help` target (line 567), and leave `test` (lines 13-15, `uv run pytest`) unchanged.

Acceptance criteria:
- `make ci-check` exits 0 on the current tree; `make ci-lane LANE=swarm-imm` collects the same node ids as `uv run pytest tests/swarm -m imm --collect-only -qq`.
- `make test` still runs `uv run pytest` and collects the same ids as before (no recorder).
- Start state: none, reads no runtime id at start: Makefile:15
- Summary saved in `./artifacts/t16-test-summary.txt`.

## Task 17: Document the commands and lint the new files

Depends on: Task 12, Task 14, Task 16

Update `docs/developer-guide/test-suite-and-ci.md` (the jobs table is near its line 53): describe the recording option and the `CI_LANE` variable, `scripts/ci_selection.py` and its subcommands, the lane table `tests/ci_support/lanes.yaml` with its four lanes, the ledger `tests/ci_support/ledger.yaml` with the five actions, the timing record `tests/ci_support/timings.json` and its one regeneration command, the fail-closed aggregation and the four recorded artifacts, the trial workflow and the staging-proof sentence, `make ci-check` and `make ci-lane`, that running the whole suite with `-n` and no `--ignore` now stops at the serial guard, and that the open owner decision about splitting is not settled. Keep every number marked as an estimate where the source marks it so. Add `tests/docs/test_test_suite_and_ci_page.py`, which reads the page and checks that it names each new path and command above by its real name. Then run the lint and format checks that no CI step runs on the new script: `uv run ruff check scripts/ci_selection.py tests/ci_support tests/identity` and `uv run ruff format --check scripts/ci_selection.py tests/ci_support tests/identity`; fix what they report in the files this plan created. The local gates run on Python 3.11 while CI runs 3.10, and the selected ruff rules do not flag 3.11-only names, so also run `uv run --python 3.10 pytest tests/ci_support -v` once and save its summary line in `./artifacts/t17-test-summary.txt`; if uv cannot provide a 3.10 interpreter here, say so in the task evidence (N-20).

Acceptance criteria:
- The page describes each new file and command above by its real path or name, checked by the new docs test.
- `uv run pytest tests/docs -v` passes.
- `uv run ruff check` and `uv run ruff format --check` on the three paths above pass.
- Summary saved in `./artifacts/t17-test-summary.txt`.

## Phase 7: Split job graph held back as a draft

Goal of the phase: the design for the split job graph exists and is tested against the planner without being switched on.

## Task 18: Write the split job graph as a draft file and keep it out of the live workflow

Depends on: Task 9, Task 10, Task 12, Task 17

Write the draft `tests/ci_support/drafts/reading-a-test.yml.draft` (not a workflow folder, so GitHub never runs it): jobs `plan` (runs `check --phase plan`, emits the shard count and the assignment hash only), `shard` (a matrix of shard indexes named "Test shard i of K", each repeating checkout, uv setup, install and `make sync-dev`, recomputing its own file list with `partition --shards K --index i`, failing when its hash differs from the planner's, running pytest with the recorder, `CI_LANE` and `CI_SHARD`, and `check --phase job`) and `test` (the gate job whose display name stays "Test on Python 3.10", `needs: [plan, shard]`, `if: always()`, fails unless every needed job is `success` and one complete record exists per expected shard), with `test-summary` needing all. Add a test `tests/identity/test_reading_a_not_wired.py` asserting that `.github/workflows/test.yml` has exactly one job named "Test on Python 3.10" that runs pytest, no job named like a shard, and no `plan` job.

Acceptance criteria:
- The draft parses as YAML, keeps the display names "Test on Python 3.10" and "Test Summary", and uses only subcommands and flags that exist in `scripts/ci_selection.py` (checked by the new test, which reads the draft from its repository path).
- The live `.github/workflows/test.yml` is unchanged by this task, and `uv run pytest tests/identity -v` still passes.
- Summary saved in `./artifacts/t18-test-summary.txt`.

## Phase 8: Hand-over to the coordinator

Goal of the phase: everything the hosted runs need is written down in the order they can be started, so the coordinator can run them and record the results.

## Task 19: Write the hosted-run runbook for the coordinator

Depends on: Task 11, Task 14, Task 15, Task 17

Write `./artifacts/hosted-run-runbook.md`, the one record the coordinator follows, split into steps that can run before this plan's pull request merges and steps that must wait for it (a `workflow_dispatch` workflow file must be on the default branch, `integration`, before it can be started, which is GitHub documentation not verified here). Before the merge: the dry runs of `test.yml` on a throwaway branch (a poisoned explicit file list that contains the serial file, a needed job skipped by an `if`, an empty records folder, one record out of four, a partial re-run of failed jobs, an xdist run showing which process writes the collected list, the pytest version the runner resolves). After the merge, in this order: one profiling run (a dispatch like a baseline run) and the regeneration of `tests/ci_support/timings.json` from it with `scripts/ci_selection.py timings --from`, committed before the matched runs, because the timing record is frozen from the first matched baseline run to the last final run (N-08); then the instrumented baseline (at least three runs of the workflow on one fixed commit, each started with the dispatch input `baseline` set to true so that the check steps get `--baseline` (Task 12); the baseline runs do not add `--durations=0`, because the recorder (Task 4) already writes per-item seconds that `timings --from` reads and the output flags stay frozen (N-04); saved `gh run view --json jobs` files, runner image from the "Set up job" log); the budget table with `report`; `trials --verify` before every trial; the ten trials through `.github/workflows/ci-trial.yml` with a baseline arm and a candidate arm each, and where each result and risk is recorded; the retained-change landing order (waste removal first, restructuring last) with one change and one set of runs per strategy; the placement-varied correctness run (one run with a different worker count under the one-job reading, a shard-count search under the split reading); the regression gate (`make test`, `make lint`, `make verify-sync`, each once alone in the background with only the summary and failure lines kept); the proof-head dispatch of `CI trial` for the staging proof; and the final runs and the verdict lines. It states the owner decisions still needed (D1 splitting; baseline and sample rule; who approves ledger actions, and who replaces the pending approver of the seeded `keep` rows (N-12); coverage that may move later; the two build decisions of the Constraints) with what each answer would do, repeats that nothing in the runbook decides D1, and says plainly that this plan delivers the foundation and tools, so a pull request from this plan refers to the issue and does not claim the fivefold result.

Acceptance criteria:
- The runbook names every command and file it relies on by its real path, each dry run states the failure it must show, and each step is marked before-merge or after-merge.
- The runbook lists the evidence the issue asks for: before and after job times with run links, the ledger of every dropped, merged or moved test with time saved and reason, collected-test and outcome comparison including the serial hook test, and the results and risks of the ten strategies.
- It contains no secret, token or credential value.
Covers: REQ-1420001, REQ-1420002, REQ-1420003, REQ-1420004
