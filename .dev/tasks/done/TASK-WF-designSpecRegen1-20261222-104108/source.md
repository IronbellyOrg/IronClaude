# Component design: faster "Test on Python 3.10" CI job (issue 1420)

Grounding: index_state: fresh (checked_at 2026-12-22T08:00:17Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1420, projectPath the same). Codegraph tools used: `codegraph_status`, `codegraph_search`, `codegraph_node` (symbolsOnly), `codegraph_callers`, `codegraph_files`. Lines read in this run before they are quoted: `tests/conftest.py` 1-52; `tests/hooks/test_launch_level_guard.py` 1026-1106; `tests/cli/test_verify_sync_hooks.py` 1-60; `src/superclaude/pytest_plugin.py` 195-235; `tests/identity/test_github_files_and_floors.py` 28-70; lines 18 of `tests/identity/conftest.py`, 292 and 334 of `tests/identity/test_staging_parity.py`, 138 of `docs/developer-guide/branch-protection.md`; `pyproject.toml` 108-113; `Makefile` 11-16; `.github/workflows/test.yml` (job layout, lines 70-80, 137-142, 186-202). Quoted from the merged spec and not re-read here: guard file lines 1197-1359, 2573, 3025 and 3357, the `_pytest/main.py` lines in the local uv cache, and the per-file timings. Graph rows were used only to locate code. Search result for `_spd_time` callers: 4 (`test_speed_empty_store`, `test_speed_stale_store`, `test_speed_governed`, `test_speed_large_commands`); the graph shows call edges only, so "no other consumer" is not concluded from it.

Input: `.dev/brainstorms/20261222-060229-ci-py310-speedup/merged-requirements.md` (38 requirements FR-001..FR-023, NFR-001..NFR-015; 10 strategies S-01..S-10; decisions D1..D15). Type: component. Format: spec. No implementation code is written here; names, files, contracts and order are.

## In plain words

Background: the "Test on Python 3.10" check runs about 45,000 tests in one 16 to 20 minute job. The owner wants it at least five times faster and allows dropping tests whose value is too low. This document says which small pieces to build, where they live and in what order, so that every speed-up is measured, every lost or moved test is on record, and a skipped or missing test job can never turn the check green by accident.

What each answer does: the open owner question D1 ("does splitting the job into several parallel jobs count toward 5x?") is not answered here. If the owner says yes (Reading A), the design adds a shard planner and a job matrix on top of the shared pieces. If the owner says no (Reading B), the shared pieces and the ten test-level strategies are all there is, and the design says plainly that the one-job target may not be reachable (FR-018). Nothing in the shared pieces depends on the answer, so they can be built first.

Risks: the biggest are a completeness check that is red on day one (closed by the `keep` ledger action, FR-013), a split that breaks name-keyed identity tests (FR-019), explicit file lists that bypass the serial hook-rewrite test (FR-015), and numbers taken from log timestamps instead of timers. Several mechanics (GitHub output limits, how xdist workers record, pytest version in CI) are UNVERIFIED and are listed in section 10 with the dry run that settles each.

## 1. Design summary

| # | Decision | Why (requirement) | Alternative considered |
|---|---|---|---|
| DD-1 | One shared core used by both readings: recorder, exclusion source, ledger, completeness check, fail-closed aggregation, serial-file guard, trial workflow. Reading A adds a shard planner and a matrix on top; Reading B adds nothing. | D1 is open; FR-001 forbids passing one reading with the other's result | Build the matrix first: rejected, it bakes in Reading A |
| DD-2 | The recorder lives in `tests/conftest.py` hooks plus a helper module `tests/ci_support/record.py`, switched on only by a new option `--ci-record DIR`. Without the option nothing changes (local `make test`, plugin users). | FR-013 (no second collection), G4; `tests/conftest.py` already owns `pytest_addoption` (line 31) and `pytest_collection_modifyitems` (line 42) | Put it in the shipped plugin `src/superclaude/pytest_plugin.py` (its `pytest_collection_modifyitems` is at line 206): rejected, CI scaffolding must not ship in the product package. A `-p` plugin module: rejected until a dry run shows `tests` is importable at plugin load (UNVERIFIED) |
| DD-3 | Machine-read data are YAML (lane table, ledger) and JSON (records, timings). `pyyaml>=6.0` is already a runtime dependency (`pyproject.toml` line 38); Python 3.10 has no `tomllib` (added in 3.11, from the Python docs, not read in this run). | NFR-006 (no new dependency) | TOML: rejected for 3.10. A Markdown table parsed by a script: rejected, fragile |
| DD-4 | Helper code goes in a new non-test package `tests/ci_support/` (precedent: `tests/paid/budget.py` is imported by `tests/conftest.py` line 13). The command-line tool is `scripts/ci_selection.py` (precedent: `scripts/verify_deps.py`), stdlib plus pyyaml, run as a plain script in CI (`python scripts/ci_selection.py ...`; locally `uv run python scripts/ci_selection.py ...`). | NFR-009, NFR-006 | Put everything under `src/superclaude/`: rejected (not product) |
| DD-5 | Shards compute their own file list from committed inputs, so no big job output is passed around: the planner job emits only the shard count and an assignment hash; each shard recomputes its list and fails if its hash differs. | FR-022; avoids GitHub output size limits (1 MB per output, UNVERIFIED) | Pass full lists as matrix JSON: rejected as fragile |
| DD-6 | Only whole files are assigned to shards; no node-id slices. | S-02 mechanism, C-015 | `pytest-split` with deselection: allowed only as D11 alternative, each shard then collects everything |
| DD-7 | The committed timing record holds per-file totals plus per-item entries only for items at or above 1 s; the full per-item timers are a run artifact linked from the evidence file. | FR-022, FR-020; a full per-item file for about 45,000 items would be megabytes (estimate, not measured) | Commit everything: open to the maintainer (D16 below) |
| DD-8 | The trial workflow is a separate manual-only file `.github/workflows/ci-trial.yml` so the baseline workflow stays unchanged for comparison. | NFR-013, section 6 of the spec | Add inputs to `test.yml`'s `workflow_dispatch` (line 8): rejected, it changes the baseline |

## 2. Components

### C1. Exclusion source (FR-015, FR-007)
- Data: `tests/ci_support/lanes.yaml`, section `exclusions`: list of entries `{path, kind}` with `kind: ignore-everywhere` (today one entry, `sprint/test_property_based.py` relative to `tests/`, "requires hypothesis", from `tests/conftest.py` lines 16-18; checked in this checkout: there is no `tests/sprint/` folder, so the entry is stale and harmless; the inventory treats a missing exclusion path as a warning, not a failure, and the migration keeps or drops the entry in the change that creates the file) or `kind: serial-only` (today `tests/cli/test_verify_sync_hooks.py`).
- `tests/conftest.py` builds `collect_ignore` from the `ignore-everywhere` entries (relative to `tests/`), replacing the literal list at lines 16-18. The `--ignore=tests/cli/test_verify_sync_hooks.py` literal stays in the workflow (`test.yml` line 47) as the second guard.
- Static test (C8) asserts that every `serial-only` path appears as a literal `--ignore` in every parallel pytest command of `test.yml`, and that it appears in no shard list.
- Serial-file self-guard: at import, `tests/cli/test_verify_sync_hooks.py` (header lines 7-15 already warn about xdist) raises a named error when `PYTEST_XDIST_WORKER` is set, before `REPO_ROOT`-relative files are touched (lines 38-44). The serial step (`test.yml` line 142) is unaffected.
- Why both: pytest does not apply `--ignore` or `collect_ignore` to paths named on the command line (FR-015; local-cache pytest `_pytest/main.py` lines 584-586, CI version UNVERIFIED). The list builders filter (C4); the import guard catches a builder that forgets.

### C2. Recorder (FR-013 parts 2 and 3, FR-002, NFR-005)
- Files: option `--ci-record DIR` registered in `tests/conftest.py` `pytest_addoption`; hooks `pytest_deselected(items)`, `pytest_collection_finish(session)`, `pytest_runtest_logreport(report)` and `pytest_sessionfinish` in `tests/conftest.py`, thin wrappers over `tests/ci_support/record.py`.
- Behaviour: with the option set, collect (a) final collected node ids, (b) deselected node ids, (c) per-item setup, call and teardown seconds with outcome, (d) run identity (commit, `GITHUB_RUN_ID`, `GITHUB_RUN_ATTEMPT`, job name, shard id, pytest and xdist versions, worker count, resolved selection arguments, hashes of `lanes.yaml`, the timing record and the ledger). It adds no collection pass and no `--collect-only`.
- xdist: every worker collects the whole selection and the controller checks the lists match (pytest-xdist "How it works", read through the research enrichment), so only worker `gw0` (or the single process when xdist is off) writes the collected and deselected lists; each worker writes its own timing file `timing-<worker>.json`. How to detect "worker gw0" (`PYTEST_XDIST_WORKER`) is documented in the xdist search result of the research enrichment; behaviour inside CI is UNVERIFIED until the dry run of section 8, step 1.
- Output: `DIR/record.json` (schema in section 4.1) and `DIR/timing-*.json`; the workflow uploads `DIR` as artifact `ci-record-<job>` (transfer and checkout cost counts per NFR-014).
- Cost: the budget for the in-job step is fixed before candidate timing results (proposed 10 s, D13). The baseline runs carry the same option, or are measured with and without (spec section 6).

### C3. Ledger (FR-014, section 7)
- `tests/ci_support/ledger.yaml`: one list of rows, also the human table (rendered by `scripts/ci_selection.py ledger --markdown` for the pull-request description; there is no second copy in git).
- Row fields: `node_ids` (or `files` with the full list attached), `action` (`drop|merge|move|reduce|keep`), `destination` (for `move`: lane name and trigger; for `merge`: target test; for `keep`: the lanes that both run it), `keep_reason_and_end` (only for `keep`), `time_saved` (measured worker-seconds, estimated critical-path effect, observed job effect, each with run links), `protection_lost`, `why_roi_too_low`, `still_covered_by`, `strategy` (S-01..S-10), `implementer`, `reviewer`, `approver`, `approval_link`, `triggers_affected`, `revert_path`. For `keep` the fields `protection_lost`, `why_roi_too_low` and `revert_path` hold the literal `not applicable (keep)`.
- The first change that lands C5 carries one `keep` row for every node id that the big job and a swarm lane both collect today (to be listed by running the inventory once; the count is not known here), or one `move` row each if S-05 already removed them. Baseline runs record but do not evaluate the check.

### C4. Shard planner (Reading A only; FR-006, FR-022, FR-023, NFR-009)
- `scripts/ci_selection.py inventory`: files under `testpaths` (`pyproject.toml` line 108) matching `python_files` (line 109), found by directory walk without importing, minus all exclusions.
- `scripts/ci_selection.py partition --shards K [--index i]`: deterministic greedy longest-first assignment of whole files using per-file seconds from `tests/ci_support/timings.json`; ties by path; files with no timing get the mean of the recorded files; `K` is capped at the file count so no shard is empty (pytest exits with code 5 on an empty selection, `_pytest/main.py` line 392 in the local cache); approved later-lane files (ledger `move` rows with a later-trigger destination) are removed from the per-push assignment and listed under their lane.
- `--index i` prints the shard's file list (already filtered by C1); with no `--index` it prints the assignment hash and the per-shard totals.
- Shard count: set by FR-023 (K_pred from measured data; try K_pred-2, K_pred, K_pred+2). The count is one value in `lanes.yaml` (`shards`), never typed twice.
- New test files: placed by the same function with the default duration; a stale record never omits a test (FR-022).

### C5. Completeness check (FR-013, FR-014; both readings)
`scripts/ci_selection.py check --phase plan|job|summary`. It reads only files (never imports tests, never runs `--collect-only`).

| Phase | Where | Reads | Fails when |
|---|---|---|---|
| `plan` | Reading A: the planner job before any shard starts; Reading B: not used | `lanes.yaml`, ledger, file inventory | a test file is in no lane or in two (a file may be in the big job and a swarm lane only when ledger rows account for the overlap at node level); the shard count exceeds the file count; the expected shard list is empty |
| `job` | last step of each test-running job (shard, or the one job) | that job's `record.json`, lane table, ledger | a deselected id that the lane's own marker expression (listed in the lane table) does not account for has no ledger row; a new ignore is not in the exclusion source; the job's collected ids differ from its planned files |
| `summary` | "Test Summary", or a gate job that also needs the swarm lanes | every per-push job's `record.json` (artifacts), lane table, ledger | a node id was collected by two per-push lanes without a ledger row (the swarm duplicate case); a ledger row names a destination that runs on this event and did not collect the id; a later-trigger destination differs from the approved assignment in the lane table; a current-run record is missing or incomplete (commit, run attempt, shard) |

- Later-trigger lanes (merge-only, scheduled): per push only the ledger row versus the lane table's approved list is compared. Proof that the lane really ran is its destination run evidence (FR-017), checked at acceptance and on its own trigger, not by an invented run per pull request.
- Output: a short text report naming each failing file, id or row, exit code 1; exit code 2 for unreadable inputs. Every in-job phase prints its own elapsed seconds so FR-013's budget is checkable.
- Deletion detection after the issue closes is reviewer-held (D14); an independently versioned expected-id manifest is the recorded alternative and is not built.

### C6. Fail-closed aggregation (NFR-010, FR-019)
- `test-summary` (`test.yml` lines 191-200 today): `needs: [test, swarm-marker-matrix, lint, doctor-check]`, `if: always()`, fails only on `failure` or `cancelled` (line 199). Change to fail unless every needed job reports exactly `success`; add every new per-push job to `needs` (planner, shards, recording uploads are steps, not jobs).
- Reading A gate job: the job named "Test on Python 3.10" (display name kept) with `needs: [plan, shard]` and the same rule; the matrix job gets a different display name (`Test shard N of K`).
- A job designed to be absent on some events (a merge-only lane) is never in the `needs` of a per-push aggregator; it has an explicit event policy.
- The expected shard list is rejected when empty, and the gate requires one complete record per expected shard (artifact present and named for the commit, run attempt and shard).

### C7. Trial workflow (FR-002, FR-003, FR-012, NFR-002; spec section 6)
- `.github/workflows/ci-trial.yml`, name "CI trial", `on: workflow_dispatch` only (no branch lists, so `tests/identity/test_github_files_and_floors.py` lines 58-66 are not affected; its `_WORKFLOWS` tuple lists three other files).
- Inputs: `strategy` (`baseline|S-01..S-10|candidate`), `arm` (`baseline|candidate`), `manifest` (path of the saved node-id manifest under `tests/ci_support/trials/`), `dist` (`load|worksteal`), `shards` (Reading A search).
- Steps identical to the `test` job's install and mirror steps (`test.yml` lines 16-38: checkout, uv and Python 3.10, `uv pip install -e ".[dev]" "pytest-xdist>=3.5,<4"`, `make sync-dev`), then `pytest -v --tb=short --color=yes -n auto --durations=0 --ci-record ...` over the manifest filtered through C1. A static test (C8) asserts the install and sync steps equal those of the `test` job so the arms stay comparable.
- Runs are started only by an authorized launcher (the coordinator); run links are stored in the evidence file. The implementer never starts hosted runs at will (spec section 6).

### C8. Static and unit tests (verification, NFR-003, NFR-010, FR-019)
New files under `tests/identity/` and `tests/ci_support/` (names proposed): `tests/identity/test_workflow_aggregators.py` (parse `test.yml` with `yaml.safe_load` as `tests/identity/test_github_files_and_floors.py` line 62 does; assert every aggregator has `if: always()`, rejects `skipped`, lists every per-push job, and that the serial file is `--ignore`d in every parallel command and the install steps of `ci-trial.yml` equal the `test` job's); `tests/ci_support/test_selection.py` (inventory, partition determinism, empty-shard cap, default duration for unknown files, `keep` rows, every dry run listed in FR-013); `tests/ci_support/test_record.py` (the recorder via pytest's `pytester` on a tiny tree: selected, deselected, duplicated ids; xdist off). The workflow-name test: "Test on Python 3.10" and "Test Summary" stay in the `Tests` job-name list (`tests/identity/test_staging_parity.py` lines 292 and 334 and `docs/developer-guide/branch-protection.md` line 138 are the other consumers; the equality check at line 138 changes once, in the change that adds jobs, and must be approved).

### C9. Local reproduction and docs (FR-021)
- `make test` stays `uv run pytest` (Makefile line 15) and runs the full kept suite with no recorder.
- New Makefile targets (names proposed): `ci-shard SHARD=i` (Reading A: prints and runs one shard through `scripts/ci_selection.py`), `ci-lane LANE=name` (one approved tier lane), `ci-check` (inventory plus plan-phase check).
- `docs/developer-guide/test-suite-and-ci.md` (exists; its table of jobs is at its line 53) documents the commands, the ledger, the lane table and the regeneration command for the timing record.

## 3. Job graphs

### 3.1 Common edits (both readings)
1. Every test-running job gets `--ci-record "$RUNNER_TEMP/ci-record"`, an upload step for that folder and, as last step, `python scripts/ci_selection.py check --phase job` (swarm lanes too: they write no record today, `test.yml` line 80 has no report option, so each gets the recording step and its cost counts in that lane).
2. `test-summary` gets a checkout step, a download of the records and `check --phase summary`, then the fail-closed rule (C6). These steps run after the tests, so they count in W (time to all required results), not in L or J (NFR-014).
3. The existing `lint` job's serial hook step (`test.yml` lines 137-142) is unchanged.

### 3.2 Reading B shape (one job)
```
test ("Test on Python 3.10")  -> pytest [-n auto --dist worksteal if S-01 retained] --ci-record ...; check --phase job
swarm-marker-matrix, lint, doctor-check unchanged except recording
test-summary (needs all)      -> check --phase summary; fail-closed
```
The ten strategies change tests, flags or collection. Nothing is added to the per-push critical path except the recording hook and a check step of at most the fixed budget; both also run in the baseline arm.

### 3.3 Reading A shape (split counts)
```
plan   (checkout, python)     -> check --phase plan; emit shards K and assignment hash
shard  (matrix 1..K)          -> "Test shard i of K": partition --index i; hash must equal plan's; pytest; check --phase job
test   ("Test on Python 3.10")-> gate job, needs [plan, shard], if: always(), success-only rule, requires K records
test-summary (needs all)      -> check --phase summary
```
Shards repeat checkout, uv setup, install and `make sync-dev` (NFR-007: no stale mirror caches). L is the longest test-running shard; the gate job is never L (FR-001, spec section 2). Queue delay, first-shard-start to last-shard-finish and total runner time are reported beside L (NFR-014).

## 4. Data contracts

### 4.1 `record.json` (schema id `ci-record/1`)
`schema`, `commit`, `run_id`, `run_attempt`, `job`, `shard` (or null), `args` (resolved pytest arguments), `versions` {python, pytest, xdist}, `workers`, `fingerprints` {lanes, timings, ledger}, `collected` (sorted node ids), `deselected` (sorted node ids), `counts` {collected, deselected, by outcome: passed, failed, skipped, xfailed, xpassed, error}, `elapsed_seconds` {collection_to_first_result, session}. Execution multiplicity is derivable (each id once per record); the summary phase counts ids across records.

### 4.2 `lanes.yaml`
`exclusions` (C1), `shards` (K, Reading A), `lanes` list: `{name, trigger: per-push|merge-only|scheduled, runs_on_event: [..], selection: {paths|marker_expression}, approved_assignment: [files or node ids]}` (the swarm lanes carry `marker_expression: imm` and `inv` over `tests/swarm/`, from `test.yml` line 80). Later-trigger lanes name branch, owner and failure response (FR-017).

### 4.3 `timings.json` (schema `ci-timings/1`)
`source_run` (link), `commit`, `files` {path: {seconds, items}}, `slow_items` {node id: {setup, call, teardown}} for items at or above 1 s. Regenerated by one documented command from a run's `timing-*.json`, landed by an ordinary pull request; never fetched at run time (NFR-013, no cross-run token). Frozen from the first baseline to the last final run; every run records the fingerprints of test tree, record, algorithm, assignment and resolved tools.

### 4.4 CLI contract (`scripts/ci_selection.py`)
Subcommands `inventory`, `partition`, `check`, `timings` (regenerate), `ledger`, `trials` (verify the ten manifests are disjoint and saved before use), `report` (compute B/J, B/L, W and the FR-018 budget table from saved `gh run view --json jobs` files). Exit codes: 0 ok, 1 check failed, 2 unreadable input. Output is text for people; `--json` for machines.

## 5. Strategy trials (FR-003, section 5 of the spec)
Each trial: saved manifest `tests/ci_support/trials/S-xx.txt` (node ids or whole files), disjoint from every other (`trials` subcommand), a baseline arm and a candidate arm of `ci-trial.yml` on the same commit apart from the change under test, `--durations=0` plus `--ci-record`, outcome comparison per node id, risk and retain/reject decision in the ledger (every `reduce`, `move`, `drop` needs its row and approval, section 7; no change mixes a test cut with a CI restructure, NFR-015). Whole-suite effects are recorded as validation only.

| S | Batch (from the spec) | Code touched by the candidate | Measured in the trial |
|---|---|---|---|
| S-01 | `tests/skills/test_closeout_protocol.py` plus a saved remainder set | workflow flag `--dist worksteal` only | last-worker tail, outcomes, repeated fixtures |
| S-02 | `tests/unit/test_ccsession_tag.py` plus a different remainder set (Reading A) | C4 planner and a matrix in the trial workflow | longest shard, queue delay, per-shard collection at each K |
| S-03 | four `test_speed_large_commands` cases in `tests/hooks/test_launch_level_guard.py` | sampling constant `LARGE_RUNS = SPD_RUNS` (line 1032) or a move to a benchmark lane; `_spd_time` (line 1089) is called by four tests, so only the large cases change | fresh per-case timers with the warm-up counted (1 untimed plus `runs` timed per case, lines 1089-1096), `1MB-big` alone, the slow control as fixed cost; the real assertion keeps its rejection path (lines 1321-1322, control 1354-1359) |
| S-04 | non-speed items of the same file | identity-only change first (FR-016: ids built from loop indexes at lines 2573, 3025, 3357 become stable keys, with a machine-made one-to-one map), then the prune | import and parametrize time, decision-class map |
| S-05 | `tests/swarm/` | exclusion limited to the ids the lanes collect (not a global `imm` or `inv` filter: 36 such marks sit in four `tests/pr_submit/` files) | collected sets and outcomes across lanes; the lanes run without xdist (`test.yml` lines 72, 80) |
| S-06 | `tests/skills/test_release_testing_record.py` | move the expensive remainder to a later lane (ledger `move`, approved) | fast-lane time, destination run evidence |
| S-07 | `tests/skills/test_release_testing_file_tests.py` | merge or drop proven duplicates (ledger) | old-to-new assertion map, faulty-fixture checks |
| S-08 | `tests/skills/test_issue_orca_worktree.py`, `tests/hooks/test_launch_level_pre_push.py`, `tests/skills/test_release_protocol.py` | immutable seed repository once, private copy per test | setup timers, independence, cleanup after failure |
| S-09 | `tests/cli/reflect/test_shadow_exit_script.py` | lazy preparation instead of work at import | collection time separate from setup and call time |
| S-10 | `tests/unit/test_ccsession_tiers.py` | bounded readiness signals for start-up waits, real cooldown waits kept | stream-state assertions, timeouts, loaded repeats |

If FR-002 profiling shows a separable collection cost, a collection strategy replaces one entry; the portfolio stays at exactly ten. A trial that cannot run safely stays "not yet tested" and is not counted.

## 6. Retained-change landing order (NFR-015)
Isolated trials run in any order against the same baseline. Retained changes land: foundation first (section 8 step 1), then waste removal (S-05, S-03, S-04, a collection replacement if one is swapped in), then the one-flag S-01, then, Reading A only, planner and matrix last (balanced against settled durations). Each retained strategy is its own change with its own before/after runs and is revertable alone.

## 7. Requirement traceability

| Requirement | Component or section |
|---|---|
| FR-001, NFR-002, NFR-014 | C4/C7 `report`, section 3, evidence file |
| FR-002, NFR-005 | C2, C7 |
| FR-003, NFR-015 | section 5, C7 |
| FR-004, FR-008, NFR-003 | section 5 S-03/S-04, C8 |
| FR-005, FR-014, section 7 | C3, C5 |
| FR-006, FR-022, FR-023 | C4 |
| FR-007, FR-015 | C1, C8 |
| FR-009, FR-010, FR-017 | C5 later-trigger rule, C3 `move`/`keep` rows, S-05, S-06 |
| FR-011, FR-021 | C9, regression gate before acceptance (`make test`, `make lint`, `make verify-sync`) |
| FR-012, FR-018, FR-020 | C7, `report`, budget table |
| FR-013 | C2, C5, section 3.1 |
| FR-016 | S-04 first change |
| FR-019, NFR-010 | C6, C8, section 3 |
| NFR-001 | all numbers in the evidence file carry a source or run link; UNVERIFIED stays marked |
| NFR-004, NFR-011 | C8 placement-varied correctness runs (Reading A shard-count search; Reading B one run with a different worker count) |
| NFR-006 | DD-3, DD-4: no new development dependency; any workflow-only tool (for example `pytest-split` under D11) is pinned and its resolved version recorded from the `uv pip list` line (`test.yml` line 30) |
| NFR-007, NFR-008 | section 3.3 (mirrors per shard), C8 (paid and optional-dependency skips compared before and after) |
| NFR-009, NFR-012 | C4 defaults; `--maxfail=3` and `--tb=short` stay in every job |
| NFR-013 | 4.3, fingerprints in 4.1 |

## 8. Delivery sequence (input for the plan)
1. Foundation (no change to which tests run): C1 exclusion source and serial import guard; C2 recorder; C3 empty ledger plus `keep` rows; C5 `job` and `summary` phases; C6 fail-closed aggregation; C8 tests; C9 docs. Dry runs (FR-013 list) on a throwaway branch started by the coordinator. This also settles the UNVERIFIED items below.
2. Instrumented baseline on a fixed commit: at least 3 runs of the unchanged workflow plus the recorder, the frozen output flags and `--durations=0`; evidence file started; timing record regenerated (D5 fixes the sample rule before results).
3. FR-016 identity-only change for the three grid generators in the guard file.
4. FR-018 budget table (measured inputs), shown to the owner under Reading B if the gap is positive.
5. Ten isolated trials (section 5), disjoint manifests, results and risks recorded, retain/reject.
6. Retained changes in the order of section 6, each with its own runs and ledger rows.
7. Reading A only: planner, matrix, gate job, shard-count search (FR-023).
8. Final candidate runs under the agreed sampling rule; verdicts for L or J, W and the bounding job; regression gate; 5 consecutive green runs (D9 proposal).

## 9. Requirement and acceptance mapping
REQ-1420001 (5x with ROI-based drops): FR-001, FR-008, FR-012, FR-018, FR-020, NFR-002, NFR-014, ledger. REQ-1420002 (comparable hosted-runner proof): C2, C7, `report`, section 8 steps 2 and 8. REQ-1420003 (every drop, merge or move listed; kept tests pass; outcomes compared including the serial lane): C3, C5, C6, section 8 step 8. REQ-1420004 (10 strategies on different batches): section 5. The design does not claim any of these has been met.

## 10. Open decisions, UNVERIFIED items and risks
Owner decisions carried unchanged from the spec: D1 (does splitting count; is W a target), D2, D3, D4, D5 (baseline and sample rule), D6, D7, D8, D9, D13, D14. Design-level choices left open:
- D16 (maintainer): size of the committed timing record (DD-7). Per-file totals plus slow items proposed.
- D17 (design, settles in step 1 dry run): recorder delivery in `tests/conftest.py` versus a `-p` module; shard-list delivery by recomputation (DD-5) versus passing lists.
- D18 (design): the exact name and place of the gate job under Reading A; any rename needs the same-change updates of FR-019 (`tests/identity/conftest.py` line 18, `tests/identity/test_staging_parity.py` lines 292 and 334, `docs/developer-guide/branch-protection.md` line 138) and the live ruleset.

UNVERIFIED (each with the step that settles it): CI pytest version and its ignore behaviour for explicit paths (step 1 dry run: poisoned list); that `gw0` identification works as designed with `-n auto` on the hosted runner (step 1); GitHub job-output and artifact limits (step 1, not needed under DD-5); live required-check rules in the repository ruleset (read before any merge-protection claim); runner CPU, memory and concurrent-job limit (NFR-005, recorded per run); the per-file times in section 5, which are log-timestamp estimates from run 50974996309 and not timers; whether the swarm tests run in both places exactly as the spec says (the first inventory run produces the `keep` rows).

Risks that matter most and their guards: completeness check red on day one (`keep` rows, lands together with the first recording run); a skipped job reading as success (NFR-010 plus static test); bypass of the serial-file exclusion by explicit lists (C1 filter, import guard, poisoned-list dry run); stale or missing timings (default duration, never an omission); timing-sensitive tests failing under heavier parallel load (no reruns, no `continue-on-error`, NFR-003); per-shard repeated setup and queueing eating the Reading A gain (reported, not assumed).

Not in this design: any change to product behaviour, any implementation code, any decision on D1, and any claim that a measurement or regression command has passed.

## Review findings to fix (regeneration 1)

The first plan made from this design was reviewed (report `.dev/reflect/pre-TASK-WF-designSpec-20261222-080533-20261222081259/REPORT.md`, merged card `.dev/reflect/pre-TASK-WF-designSpec-20261222-080533-20261222081259/adversarial/merged-output.md`; 7 blocking, 11 medium and 5 note findings). The new plan must carry each fix below into the task text and its acceptance criteria. Where this section and the design above disagree, this section wins, because it was checked against the real files. Re-Read every file range before a task cites it.

### Blocking findings the new plan must fix

- **M-01, swarm legs share one identity.** `.github/workflows/test.yml` lines 49-58 define one job `swarm-marker-matrix` with `matrix.marker` of `imm` and `inv`; both legs have the same `GITHUB_JOB`. Decision: every recorded job sets an environment variable `CI_LANE` to its lane name (`big`, `swarm-imm`, `swarm-inv`, `lint-serial`; for the swarm legs `swarm-${{ matrix.marker }}`); the recorder writes it as `lane` into `record.json` (replacing the `shard`-only labelling for non-shard jobs; `CI_SHARD` stays for Reading A); each upload uses the artifact name `ci-record-<lane>`; the summary job downloads without merging, one directory per artifact; Task text asserts the four artifact names and lane values are distinct and that a static test fails when two legs share a name. The collision behaviour of the upload action is not verified here, so rest the finding on the identical record identity.
- **M-02, the summary job has no Python setup.** `test.yml` lines 191-200: the `test-summary` job has one step and no checkout, no uv, no Python. The new plan adds to that job a checkout, a uv and Python 3.10 setup step with `activate-environment: true` (same pinned action as the other jobs) and `uv pip install pyyaml` before `python scripts/ci_selection.py check --phase summary`; a static test asserts every job that runs `scripts/ci_selection.py` has a setup step before it. Do not claim the runner image lacks PyYAML.
- **M-03, the serial hook lane has no record producer (decision taken).** The design says both "every test-running job records" (design section 3.1 item 1) and "the serial step is unchanged" (section 3.1 item 3). Decision: the serial step IS recorded. In the `lint` job the serial step (`test.yml` lines 137-142) gets `--ci-record "$RUNNER_TEMP/ci-record-serial"` appended (still no `-n`, still `if: ${{ !cancelled() }}`) and an upload step named `ci-record-lint-serial`; the lane table keeps four per-push lanes, and the summary phase expects four records. The serial step otherwise runs unchanged. Add an acceptance check that the serial record lists the tests of `tests/cli/test_verify_sync_hooks.py`.
- **M-04, a ledger row must never excuse a missing record.** The first plan's check task ended with "the same inputs with a matching ledger row exit 0" for all seven dry runs, including the withheld current-run record. The new plan separates the cases: the six selection cases (one file in no lane, one file in two lanes, one id collected twice, one unledgered `--deselect`, one ledger destination that runs on this event and did not collect its id, one ledger row for a later-trigger lane that differs from the approved assignment) pass again when a matching ledger row is added; the withheld or incomplete current-run record stays red whatever the ledger says and is restored only by its record.
- **M-05, the manual-only trial workflow and the staging parity item.** `scripts/staging_parity.py` lines 695-704 fail `ci-checks` with "workflows with no run" for a workflow on the staging branch that has no run on the proof head; a `workflow_dispatch`-only workflow never runs on a pull request head by itself. The `ran` set counts runs of any event on that head (lines 615-628), so a hand-started run of `CI trial` on the proof head satisfies it. Decision (cheapest fix, settled in the review debate): in `docs/developer-guide/branch-protection.md` the evidence row P3 (line 139) gets one sentence saying that once `.github/workflows/ci-trial.yml` is on the staging branch, the owner also starts `gh workflow run "CI trial" --repo IronbellyOrg/IronClaude --ref <the proof head branch>` and it must show in the run list of the proof head; the hosted-run runbook repeats it as an after-merge step. Do NOT add an exemption inside `scripts/staging_parity.py` (the pass text "every workflow ran" is pinned in `tests/identity/test_staging_parity.py`) and do NOT move the trial into `test.yml`. Acceptance: `uv run pytest tests/docs tests/identity -v` passes after the edit. The identity tests use a fake that answers a run for every workflow, so they cannot see this; say so in the task.
- **M-06, the xdist controller must not overwrite the record.** Under `-n auto` the controller process (no `PYTEST_XDIST_WORKER`) runs the conftest hooks and `pytest_sessionfinish` but never collects (it refuses collection), so a recorder rule of "single process or worker gw0 writes the lists, decided by the environment variable" would let the controller write an empty `collected` over gw0's. New rule for the recorder task: the collected and deselected lists are written only by a process in which `pytest_collection_finish` fired and that is either not under xdist or the worker `gw0` (read the worker identity from `config.workerinput` when it exists, not from the environment variable alone); the controller writes no `record.json`; each worker writes its own `timing-<worker>.json`. Acceptance adds a run with two workers (`uv run --with pytest-xdist pytest tests/ci_support/test_record_xdist.py -n 2`, since xdist is not in the dev extra) showing exactly one `record.json` with a non-empty `collected`.
- **M-07, the job check cannot evaluate marker expressions from ids alone.** `tests/swarm` collects 3,338 ids, `-m imm` keeps 84 and `-m inv` keeps 107 (counts from this checkout with pytest 9.2.0, so each swarm leg deselects about 3,250 ids); a check that reads only files and a record that holds only ids cannot tell which deselections the lane's own marker expression accounts for, so "the first run is green" would be vacuous or red. New rule: the recorder stores for every deselected item its marker names (taken from the item when `pytest_deselected` is called) and the record keeps the resolved `-m`, `-k` and `--deselect` arguments; the job phase accepts a deselected id when the lane's `marker_expression` (listed in the lane table) evaluates to false for that id's marker names (a small boolean evaluator over names, `and`, `or`, `not`), and requires a ledger row for every other deselected id (`-k` or `--deselect` causes are never accounted by a marker expression). State what this does not catch.

### Medium findings the new plan must not repeat

- **M-08** The record upload and the `check --phase job` step get `if: ${{ !cancelled() }}`; the original pytest failure stays the failing result; the static test asserts both conditions.
- **M-09** The recorder tests and the serial-guard test must pass with `PYTEST_XDIST_WORKER=gw3` set in the environment: they delete the variable themselves where they need it absent and set it where they need it present; acceptance: `PYTEST_XDIST_WORKER=gw3 uv run pytest tests/ci_support/test_record.py tests/ci_support/test_serial_guard.py -v` passes with the same results as the same command without the variable. How `pytester` is enabled (`pytest_plugins = ["pytester"]` in the new test module) and how the inner run loads the recorder are stated in the recorder task.
- **M-10** The hand-over runbook lists the regression gate (`make test`, `make lint`, `make verify-sync`, each run once alone in the background with only the summary and failure lines kept) and a placement-varied correctness run (design section 7, rows NFR-004 and NFR-011: one run with a different worker count under Reading B). `scripts/ci_selection.py` is linted by nothing in CI (the lint step covers `src/` and `tests/`, `test.yml` lines 102 and 106): the last code task runs `uv run ruff check scripts/ci_selection.py tests/ci_support` and `uv run ruff format --check` on the same paths locally.
- **M-11** Re-running failed jobs keeps the run id, raises the attempt and does not re-run passed jobs (GitHub behaviour, not verified here). Decision: the summary phase takes `--needs-json` (the `needs` results of the `test-summary` job, `${{ toJSON(needs) }}`) and accepts a record of an earlier attempt of the same run id and commit for a job whose result is `success`; the attempt of every record is printed; a dry run shows a partial re-run passing and a missing record failing.
- **M-12** Upload steps use `path: ${{ runner.temp }}/ci-record` (a `with:` input does not expand `$RUNNER_TEMP`) and `if-no-files-found: error`; the static test asserts both.
- **M-13** The summary phase takes `--records DIR`, expects `DIR/<artifact name>/record.json`, takes the expected artifact names from the lane table, and fails when fewer records than expected (including zero) are found. The download step does not merge. Add the empty-folder and one-of-four dry runs.
- **M-14** `pyproject.toml` lines 112-116 put `-v` in `addopts`, so `--collect-only -q` prints a tree; every planned command that needs node ids uses `-qq` (or the recorder).
- **M-15** A run stopped by `--maxfail=3` yields collected ids with no outcome: the record gets an outcome `not-run` for them and a baseline holding `not-run` ids is not a valid comparison input.
- **M-16** The summary phase takes `--event NAME`; the workflow passes `--commit ${{ github.sha }}`, `--run-id ${{ github.run_id }}`, `--attempt ${{ github.run_attempt }}` and `--event ${{ github.event_name }}`; the lane `runs_on_event` values include `workflow_dispatch`.
- **M-17** A `workflow_dispatch` workflow file must be on the default branch (`integration`) before it can be started (GitHub documentation, not verified here): the hand-over runbook is split into steps before the merge (dispatch of `test.yml` on the throwaway branch) and steps after it (`ci-trial.yml`, and the proof-head dispatch of M-05).
- **M-18** The trial workflow reads the manifest ids line by line (109 ids of the guard file contain a space; count from this checkout), and the runbook re-checks each manifest id against a `-qq` collection before use, because the identity-only change of design section 5 (S-04) renames ids.

### Notes (carry the fix, no separate task)

- **M-19** the baseline switch `--baseline` is wired in the runbook: baseline runs pass it. **M-20** the `ci-shard` Makefile target of design section C9 is held back with the Reading A draft; say so in the Constraints. **M-21** lane names are fixed as `big`, `swarm-imm`, `swarm-inv`, `lint-serial`; the documentation task adds a check that greps the page for each new path and command. **M-22** artifact names are per lane; a re-run of the same attempt may need `overwrite: true` and the task says whether it is set. **M-23** one-line rules for empty inputs: a ledger file with only a header comment loads as an empty list; the mean of an empty `files` is a stated constant; `--index` is zero-based and above the capped shard count is an error; `--shards 0` is an error.

### Decisions this plan still leaves open (record, do not settle)

- Whether splitting into parallel jobs counts toward the fivefold target (D1) stays an open owner decision; everything here works under both readings; the split job graph stays a held-back draft.
- Whether an earlier attempt's record may count (M-11) and whether the serial lane is recorded (M-03) are taken as stated above for the build; the owner may reverse either.

<!-- sc:issue:criteria v1 issue=1420 body_sha256=1f39193631fe40007ee26480aae18cef38a2db53ca8085c6edb854c3e85a654d items=4 items_sha256=e3dacfc77b60ada353b96edecd3f5df662b7d5db356ee8b21b1f87344466796a -->
## Acceptance criteria (quoted from issue #1420; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-1420001: Reduce the time by at least 5x. Tests and checks may be dropped when their return on investment is too low; the owner's words (2026-12-16): "tests or checks should be able to be dropped if the ROI is not sufficient".
- REQ-1420002: Measure the Python 3.10 job before and after on comparable GitHub runners and demonstrate at least a 5x reduction in job elapsed time, with the measurement and run links recorded.
- REQ-1420003: Every test or check that is dropped, merged or moved out of the Python 3.10 job is listed with its time saved and the reason its return on investment is too low; everything kept still passes. Compare collected tests and outcomes before and after, including the separately run serial hook tests.
- REQ-1420004: Record the results and risks of testing 10 strategies on different batches.
<!-- /sc:issue:criteria -->

## Revision 1

- Replaces package: TASK-WF-designSpecRegen1-20261222-090400 (archived under .dev/tasks/archive/TASK-WF-designSpecRegen1-20261222-090400/)
- Review report: .dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-designSpecRegen1-20261222-101948 (archived under .dev/tasks/archive/TASK-WF-designSpecRegen1-20261222-101948/)
- Review report: .dev/issues/1420/worker-plan/nested/medium-register/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
