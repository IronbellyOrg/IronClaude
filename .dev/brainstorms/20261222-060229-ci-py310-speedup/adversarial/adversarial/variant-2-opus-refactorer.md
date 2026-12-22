---
variant: 2
persona: refactorer
focus: technical debt, simplification, minimal-risk transformation paths
issue: 1420
date: 2026-12-22
sources:
  - .dev/brainstorms/20261222-060229-ci-py310-speedup/seed-brief.md
  - .dev/brainstorms/20261222-060229-ci-py310-speedup/enrichment/codebase-context.md
  - .dev/brainstorms/20261222-060229-ci-py310-speedup/enrichment/research-deep.md
  - .dev/issues/1420/issue-summary.md
checked_by_this_variant:
  - .github/workflows/test.yml (read in full)
  - pyproject.toml lines 107-139 (pytest settings and markers)
  - tests/hooks/test_launch_level_guard.py lines 1016-1087 and 1296-1324 (speed section)
  - scripts/dependency_baseline.txt (grep for pytest-split, pytest-testmon, xdist: no match)
  - tests/ (grep for pytest.mark.slow: 1 occurrence, tests/pr_submit/test_conflict_scripts.py)
---

# Spec variant 2 (refactorer): Python 3.10 CI job at least 5x faster

## 1. Problem and Goals

**Problem.** The "Test on Python 3.10" job (the `test` job in `.github/workflows/test.yml`) is one pytest step that runs the whole suite on one 4-CPU runner. Run 50974996309 (2026-12-22) took 20m19s: 23 s checkout, 9 s uv setup, 2 s install, 4 s `make sync-dev`, then 19m38s of `pytest -v --tb=short --color=yes -n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py` (step table in codebase-context.md; command checked in `test.yml` line 47). pytest collected 45,032 items in 1,006 files, 44,876 passed, and pytest reported 1,174 s, about 90 s of it before the first result (seed brief, issue summary). Two earlier runs took 19m07s (49810470205) and 16m32s (49876463915) (issue summary).

**Where the time goes (approximate, from log timestamps, not timers).** About 3,130 matched worker-seconds; ten files hold about 2,000 of them. One file, `tests/hooks/test_launch_level_guard.py`, holds about 544 s and 4,420 items, and four `test_speed_large_commands` cases in it hold about 402 s (seed brief). No `--durations` data exists for CI (codebase-context.md, Gaps).

**The refactorer's reading of the problem.** The slowness is mostly accumulated test debt, not missing infrastructure:

- A performance benchmark runs inside the correctness job. I checked the code: `SPD_RUNS = 100` and `LARGE_RUNS = SPD_RUNS` (`tests/hooks/test_launch_level_guard.py` lines 1029-1032), and the comment there says each 64 KB run takes 0.5 to 0.9 s, "so the four T-SPD-5 cases add about 4 minutes to a run of this section". That is 400 serial bash subprocesses to check one ceiling (`LARGE_LIMIT_S = 3.5`, line 1046).
- Decision grids are built at import time with thousands of parameters (`_gh_params`, `_oracle_params`, `_grid_params`, codebase-context.md), so they cost collection time in every xdist worker and run time per row.
- The swarm test files marked `imm` or `inv` (15 per the seed brief, UNVERIFIED count) run twice: in the big job and in `swarm-marker-matrix`. I confirmed the big job has no marker filter (`test.yml` line 47) and the matrix runs `pytest tests/swarm/ -m <marker>` (line 80).
- CI prints one line per test (`-v`, 45,032 lines). The cost of that output is UNVERIFIED.

**Goals.**

- G1. Cut the elapsed time of the Python 3.10 test job by at least 5x against a comparable baseline, measured on GitHub runners, under whichever reading of "5x" the owner confirms (section 2).
- G2. Get there mainly by removing waste and duplicated work in the tests themselves, in small reversible steps, before adding new CI machinery. New machinery (a job matrix) is allowed but must be justified by measured need.
- G3. Leave the suite simpler than it is now: fewer redundant rows, no benchmark in the correctness path, no double runs. Every removed, merged or moved test is recorded (section 7).
- G4. Keep `make test` (`uv run pytest`, no xdist) as the one full local suite, and keep `tests/cli/test_verify_sync_hooks.py` serial.

**Non-goals.** Paid larger runners (outside the worker's authority, research-deep.md finding 6). Changing product code to make tests faster, unless a test exposes real product slowness; that becomes a separate issue (the speed section already names such a follow-up, `GUARD_FOLLOW_UP`, line 1053).

## 2. The Two Readings of the 5x Target

The owner wrote "Target Should be reduction of 5x or more" (issue 1420, quoted in the seed brief). The acceptance wording "job elapsed time" and "comparable GitHub runners" was written by the filing agent, not the owner (seed brief, Open Question 1). Whether a split into parallel jobs counts is an OWNER DECISION. This spec does not choose; every later section states what each reading requires.

**Reading A: a split counts. The longest shard job is measured.**

- What must reach one fifth: the elapsed time of the slowest of the parallel test jobs (its setup plus its pytest step).
- Main tool: sharding the suite by recorded durations across a matrix of free standard runners (research-deep.md finding 4). Rough arithmetic from research-deep.md (not measured): 3,130 worker-seconds over K shards of 4 workers is about 196 s (K=4), 130 s (K=6), 98 s (K=8), before about 39 s setup and per-shard collection.
- What still has to be fixed anyway: any single item longer than the per-shard budget is a floor no shard count removes. The four ~100 s speed cases and the 544 s file must be split, reduced or moved first (research-deep.md, "Does sharding fit"). So the debt work in S-03 and S-04 is required under both readings.
- Cost the refactorer flags: a matrix adds moving parts (a durations file that goes stale, more job names, a combining job). It is more CI to maintain, not less.

**Reading B: a split does not count. One job must reach about one fifth.**

- What must reach one fifth: the one "Test on Python 3.10" job. Against 20m19s that is about 244 s (seed brief).
- Fixed cost is about 130 s (39 s setup plus about 90 s collection and worker start), leaving about 115 s for running tests against about 1,085 s today (seed brief). Even removing the ten slowest files leaves about 280 s of ideal 4-worker time plus 130 s fixed, above 244 s (issue summary, accuracy check row 10).
- So Reading B needs all of: cheaper collection (S-05), removing the benchmark and grid debt (S-03, S-04, S-09), removing double runs (S-06), moving timing tests to another lane (S-07) and dropping low-value tests (S-08). Whether that is reachable without gutting coverage is UNVERIFIED until per-test durations exist.
- Note on moving: under Reading B, moving tests to another job in the same workflow is itself a kind of split. Whether a moved test still counts as part of the job is part of the same owner decision (section 9, D2).

**Baseline choice matters under both readings.** One fifth of each recorded run (my arithmetic on the issue-summary times): 16m32s (992 s) gives about 198 s; 19m07s (1,147 s) gives about 229 s; 20m19s (1,219 s) gives about 244 s. Section 6 fixes a rule instead of picking the slowest run.

## 3. Functional Requirements

Requirements apply under both readings unless marked [A] or [B].

- **FR-001 Per-test timing profile.** A CI run of the unchanged job records per-test durations for every collected item (`--durations=0` or an equivalent JSON or JUnit XML file kept as a workflow artifact).
  Check: the artifact of the baseline run lists a duration for each of the collected node ids, and its count equals the collected count.
- **FR-002 Collection cost split.** The design measures how much of the about 90 s before the first result is Python import time, parametrize generation, conftest work and xdist worker start (method from research-deep.md finding 8: `-X importtime` with `--collect-only`, and `--noconftest`).
  Check: a table with one row per cost source and its seconds, from a GitHub runner, is recorded.
- **FR-003 Benchmark out of the correctness path.** The four `test_speed_large_commands` cases no longer run 100 subprocess runs each inside the job. They are either reduced to a run count whose job cost is recorded, or moved to a separate performance lane, with the 3.5 s ceiling still asserted somewhere that runs on a schedule or merge.
  Check: in the after run, no single item in the job takes more than the per-item ceiling set in FR-009, and the moved or reduced cases appear in the ledger.
- **FR-004 Grid reduction in `tests/hooks/test_launch_level_guard.py`.** Rows that repeat the same decision path (same hook branch, same exit code, differing only in data with no new branch) are merged into fewer rows or into one parametrized row per distinct path.
  Check: a mapping file lists old node ids to new node ids or to "merged into X", and the hook branches exercised before (by a coverage or branch listing taken once, locally or in CI) are still exercised after.
- **FR-005 No double runs.** A test runs in exactly one job of the workflow per event, unless the ledger records why a second run is worth its cost.
  Check: the union of node ids across all jobs in one after run has no duplicates except ledgered ones.
- **FR-006 Swarm marker lane is the single home of `imm` and `inv` tests.** The big job excludes them; the swarm matrix keeps running them.
  Check: the after big job collects zero items marked `imm` or `inv`, and the two swarm lanes collect the same node ids as before.
- **FR-007 Tiered lane for timing and benchmark tests.** Tests whose pass or fail depends on wall-clock speed (at least `test_speed_large_commands`, `tests/pipeline/test_gate_performance.py`, `tests/audit/test_wiring_gate.py::test_50_file_under_5_seconds`, from codebase-context.md) run in a named lane that is not the measured job, if the design moves them.
  Check: the lane exists, runs on a recorded trigger (merge, schedule or both), and its node ids are in the ledger.
- **FR-008 Durations-balanced sharding [A].** If the owner confirms Reading A and the debt work does not reach the target alone, the suite is split across a job matrix balanced by recorded durations, and each shard collects only its own files.
  Check: each shard's collected node ids are disjoint, their union equals the job's intended set, and the slowest shard is within the target.
- **FR-009 Per-item ceiling.** No single test item in the measured job (or in any shard under [A]) runs longer than a ceiling the design derives from the target (for example, a fraction of the per-worker run budget).
  Check: the after `--durations` artifact has no item above the ceiling.
- **FR-010 Serial hook tests stay serial and are compared.** `tests/cli/test_verify_sync_hooks.py` stays out of every xdist run and runs serially once per event, as today in the `lint` job (`test.yml` lines 137-142).
  Check: in the after run, the file is collected only in the serial step, and its collected count and outcomes match the before run.
- **FR-011 The check name "Test on Python 3.10" survives.** That name is referenced by `tests/identity/conftest.py` line 18 (`CHECKS = ["Test Summary", "Test on Python 3.10"]`), by `tests/identity/test_staging_parity.py`, and by the job-name comparison described in `docs/developer-guide/branch-protection.md` line 138. Any split [A] keeps a job with exactly that name (for example a combining job that passes only if every shard passed), or updates every reference in the same change.
  Check: after run's job list contains "Test on Python 3.10"; `tests/identity/` passes.
- **FR-012 Local parity.** `make test` still runs the full suite (every tier, every lane) with no xdist and no new local dependency.
  Check: `make test` collects the same node ids as the union of all CI lanes plus the serial file, minus `paid_real` skips.
- **FR-013 Before/after comparison artifact.** A machine-made comparison of collected node ids and outcomes, before against after, is produced for the job and for every lane a test moved to.
  Check: the comparison lists zero unexplained differences; every difference points to a ledger row.
- **FR-014 Ten strategy results.** Ten strategies (section 5), each on a different batch, have a recorded result (measured saving or "not tried, why") and risk.
  Check: a results table has ten rows with run links.

## 4. Non-Functional Requirements

- **NFR-001 Flakiness.** After the change, the job and every lane pass in each of several consecutive runs on the same commit with no rerun of failed tests (proposed parameter: 5 runs; the number is a spec choice, not a measured fact). Timing assertions are the known risk (codebase-context.md).
  Check: run links for the consecutive green runs are recorded.
- **NFR-002 No hidden retries.** No `--reruns`, retry plugin or `continue-on-error` is added to make the job pass.
  Check: the workflow diff contains none of these.
- **NFR-003 Runner capacity.** Only standard `ubuntu-latest` runners (4 vCPU, 16 GB on a public repo, free, research-deep.md finding 6; no GitHub page was fetched directly, so the spec is UNVERIFIED against GitHub's own docs). No paid or larger runner. Under [A], the design records how many jobs the workflow then starts per event and whether the account's concurrent-job limit makes shards queue (limit UNVERIFIED in the sources).
  Check: the workflow uses only `ubuntu-latest`; queue time of shards is recorded per run.
- **NFR-004 Isolation.** Tests that pass today in parallel still pass under any new scheduling or sharding. Session-scoped fixtures run once per worker and once per shard (research-deep.md, Risks); the design lists every session-scoped fixture and its per-shard cost. `make sync-dev` runs in every job that runs tests reading the `.claude/` mirrors (89 files, seed brief).
  Check: the fixture list exists; every test job in the after workflow runs `make sync-dev` before pytest.
- **NFR-005 Dependencies.** No new package in the `dev` extra without updating `uv.lock` and `scripts/dependency_baseline.txt` in the same change. The existing precedent is to install CI-only plugins in the workflow step (`test.yml` lines 26-29, for `pytest-xdist`). I grep-checked `scripts/dependency_baseline.txt`: it names neither `pytest-split`, `pytest-testmon` nor `xdist` today. Preferred order: no new package, then a workflow-only install, then the `dev` extra with both files updated.
  Check: `make verify-deps` passes; any workflow-only install is listed in the design.
- **NFR-006 Small, reversible steps.** Each strategy lands as its own change that can be reverted alone, with its own before/after run. No change mixes a test reduction with a CI restructure.
  Check: each strategy row in the results table links its own change and its own runs.
- **NFR-007 Maintenance cost does not grow unchecked.** Any added CI artifact that must be kept fresh (a durations file, a shard list) has a named refresh trigger and a failure mode that degrades gently (pytest-split gives unknown tests the mean duration, research-deep.md).
  Check: the design names the refresh trigger and what happens when the file is stale.
- **NFR-008 Failure signal kept.** `--maxfail=3` early stop and `--tb=short` failure output stay available, or their replacement is recorded. Whatever output reduction S-10 makes, a failing test's name and traceback are still printed in the job log.
  Check: a deliberately failing test in a throwaway branch shows its name and traceback in the after job log.

## 5. Strategy Portfolio

Ten strategies, each on a different batch. All savings below are estimates from the log-timestamp data in the seed brief or from the code I read; none is measured. Every estimate must be replaced by an FR-001 measurement before a strategy is kept. "Worker-seconds" means summed test time across the 4 workers; wall-clock saving is at best a quarter of it, and less when the item is on the critical path tail.

**Ordering principle (refactorer).** Remove waste first, restructure last: S-06, S-03, S-10, S-05 and S-04 are local and reversible and help under both readings; S-01 is one flag; S-02 adds machinery and is only for Reading A after the others are measured. Steelman of the opposite order: sharding first gives the biggest single gain under Reading A with almost no test edits, so it touches no test logic and cannot lose coverage. That is a fair argument. This spec still puts it later because the 544 s file and the ~100 s items are a floor sharding cannot beat (research-deep.md), so test work is needed first either way, and a matrix built before the debt is removed would be balanced against durations that are about to change.

- **S-01 `--dist worksteal`.**
  Batch: the 47 tests that take 5 s or more (seed brief), which set the tail of the run.
  Mechanism: change `-n auto` scheduling from the default to `--dist worksteal` so idle workers take pending single tests (xdist docs via research-deep.md). Never `loadfile`, `loadscope` or `loadgroup`, which pin the 544 s file to one worker.
  Expected saving: UNVERIFIED; it only shortens idle tail time. Upper bound is the idle time of the three workers that finish first, which FR-001 data will show.
  Risk: exposes ordering races (research-deep.md, Risks); low code risk (one flag).
  Measured: wall-clock of the pytest step and per-worker finish times, before vs after, same commit.
- **S-02 Durations-balanced sharding across a job matrix [A].**
  Batch: the long tail, about 996 files outside the ten slowest (1,006 files minus ten, issue summary).
  Mechanism: K matrix jobs, each given an explicit file list balanced by recorded durations (a short script or `pytest-split --splitting-algorithm least_duration`, research-deep.md). Explicit file lists make each shard collect only its own files. A combining job keeps the name "Test on Python 3.10" (FR-011).
  Expected saving: research-deep.md arithmetic, 3,130/(4K) s of run time plus about 39 s setup plus per-shard collection; K=6 about 130 s run time. Under Reading B this strategy does not count.
  Risk: stale durations file, empty groups with `duration_based_chunks` (pytest-split issue 26), a second matrix axis multiplying jobs, more CI to maintain.
  Measured: slowest shard job time, sum of shard times, shard queue time.
- **S-03 Take the benchmark out of `test_speed_large_commands`.**
  Batch: the four parametrized cases of `test_speed_large_commands` (`tests/hooks/test_launch_level_guard.py` line 1299).
  Mechanism: two options, both kept small. (a) Lower `LARGE_RUNS` in the job (for example from 100 to a handful) and keep the 3.5 s assertion, with the full 100-run measurement in the S-07 lane. (b) Move all four cases to the S-07 lane unchanged. Steelman for keeping 100 runs: the assertion is on the slowest run, and fewer samples make a rare slow run less likely to be seen. Counter: the code comment (lines 1033-1045) shows the worst observed CI max was 1,166 ms against a 3.5 s limit, so the job-level check catches a gross regression with few runs, while the tail-sensitive 100-run check belongs in a lane built for it.
  Expected saving: about 402 worker-seconds today (seed brief); option (a) keeps roughly (runs kept / 100) of it. These four items are also the longest single items, so removing them lowers the critical-path floor by about 100 s.
  Risk: weaker tail detection in the job; must be ledgered as "moved" or "reduced".
  Measured: per-item durations before/after; S-07 lane shows the 100-run check still runs.
- **S-04 Compress the decision grids in `tests/hooks/test_launch_level_guard.py`.**
  Batch: the rest of the file, about 4,416 items and about 142 s (544 s minus about 402 s, my arithmetic on seed-brief numbers).
  Mechanism: group grid rows by the hook decision they reach; keep one row per distinct path plus boundary rows; merge the rest (FR-004). Build the reduced grid lazily rather than at import, so collection cost falls too. Steelman for leaving grids alone: exhaustive grids catch combinations nobody thought to list as a boundary. Mitigation: keep the full grid in the S-07 lane if the mapping shows real loss.
  Expected saving: UNVERIFIED until rows are grouped; proportional to rows removed, both in run time and in collection in every worker.
  Risk: losing a combination that mattered; mitigated by the branch listing in FR-004.
  Measured: item count, file run time and collection time before/after.
- **S-05 Cut collection cost.**
  Batch: the collection phase of all 1,006 files (about 90 s before the first result).
  Mechanism: measure first (FR-002), then fix the top sources: heavy module-level imports moved into functions, parametrize grids built cheaply, conftest work deferred. Each xdist worker collects the full suite itself (research-deep.md finding 1), so this is the only strategy that shrinks the fixed cost under Reading B.
  Expected saving: UNVERIFIED. Context: research-deep.md puts this suite at about 2 s per 1,000 items against a public benchmark of about 1 s, so the plausible ceiling is about half of the 90 s.
  Risk: low; import moves are behaviour-neutral if tests still pass.
  Measured: time from pytest start to first result, and `--collect-only` time, on a runner.
- **S-06 Remove the swarm double run.**
  Batch: the `imm` and `inv` marked files under `tests/swarm/` (15 per the seed brief).
  Mechanism: add a marker exclusion for `imm` and `inv` to the big job; the swarm matrix stays their only CI home (FR-006).
  Expected saving: these files are not in the top ten, so the saving is UNVERIFIED and likely small; it is pure duplication removal with near-zero coverage risk.
  Risk: the matrix job installs `.[dev]` without xdist and could differ in environment from the big job; whether the overlap is exact is UNVERIFIED (codebase-context.md, Gaps).
  Measured: node-id diff of the big job and the two lanes, worker-seconds removed.
- **S-07 Tier timing and heavy tests to a merge-only or scheduled lane.**
  Batch: tests whose result depends on wall-clock speed or that are benchmarks: the `performance`, `nfr_benchmark` and `gate_performance` markers (registered in `pyproject.toml`), `tests/pipeline/test_gate_performance.py`, `tests/audit/test_wiring_gate.py::test_50_file_under_5_seconds`, and whatever S-03 and S-04 move.
  Mechanism: a separate job or workflow that runs on push to integration and master and on a schedule, selecting by marker. Steelman for test impact analysis (`pytest-testmon`) instead: it skips unaffected tests per pull request, but it needs a cached database and misses non-Python inputs such as hook scripts and `.claude/` mirrors (research-deep.md finding 7), which this repo depends on heavily; so marker tiers are the safer first step.
  Expected saving: the summed durations of the moved tests (FR-001). Timing tests also become less flaky when not run beside 4 busy workers.
  Risk: a regression in a moved test surfaces after merge, not before; under Reading B the owner must accept the move (D2).
  Measured: moved node ids, their summed durations, lane run links.
- **S-08 Drop low-value tests from the release and closeout protocol files.**
  Batch: `tests/skills/test_closeout_protocol.py` (264 s), `tests/skills/test_release_testing_record.py` (157 s), `test_release_protocol.py` (107 s), `test_release_testing_file_tests.py` (105 s) (seed brief).
  Mechanism: review each test for return on investment: tests that re-assert the same document text or same behaviour as another test, or that check prose wording rather than behaviour, are dropped or merged, each with a ledger row. Whether such duplicates exist in these files is UNVERIFIED (seed brief, Open Question 4).
  Expected saving: bounded by about 633 worker-seconds (sum of the four files); the real figure depends on what is found.
  Risk: dropping protection; needs owner-level approval per section 7.
  Measured: per-test durations of dropped and merged tests, before/after outcome diff.
- **S-09 Reuse expensive setup in subprocess-heavy files.**
  Batch: `tests/unit/test_ccsession_tag.py` (238 s), `tests/hooks/test_launch_level_pre_push.py` (228 s), `tests/unit/test_ccsession_tiers.py` (176 s), `tests/cli/reflect/test_shadow_exit_script.py` (91 s), `tests/skills/test_issue_orca_worktree.py` (90 s) (seed brief).
  Mechanism: where each row builds the same temp git repo, project tree or bin directory, build it once per module (fixture scope widened, then copied per test) instead of per row; replace sleeps with event waits where present. What these files spend their time on is UNVERIFIED; FR-001 must show it first.
  Expected saving: UNVERIFIED; bounded by about 823 worker-seconds (sum of the five files).
  Risk: shared state leaking between tests; each widened fixture must hand out a fresh copy.
  Measured: per-file durations before/after; outcomes unchanged.
- **S-10 Trim per-test output and reporting overhead.**
  Batch: the reporting path of the whole run (45,032 `-v` lines, `--color=yes`).
  Mechanism: replace `-v` in CI with quiet output plus a failure summary (`-q -rfE`) and add `--durations` reporting (needed by FR-001 anyway). Note `-v` is also in `addopts` in `pyproject.toml` line 113, so the CI command must override it. Steelman for keeping `-v`: the per-test lines make a log search for one test easy. Counter: the JUnit XML or durations artifact gives the same lookup.
  Expected saving: UNVERIFIED; it may be near zero. It is in the portfolio because it is the cheapest experiment and makes the job log readable.
  Risk: minimal; NFR-008 keeps failure output.
  Measured: pytest step time before/after, same commit, several runs to see past noise.

**What each reading needs from the portfolio.** Reading A: S-03 and S-04 (to remove the floor), S-06, then S-02 sized by measured durations; the rest are optional gains. Reading B: S-03 through S-10 all together, and the target is still UNVERIFIED as reachable until FR-001 and FR-002 data exist.

## 6. Measurement and Evidence Plan

**Where.** Only GitHub-hosted `ubuntu-latest` runs count as proof (REQ-1420002). Developer-machine numbers guide experiments but are never reported as results (seed brief, Constraints).

**Comparable-baseline rule.**

- The baseline is a set of runs of the unchanged workflow on one fixed commit (the branch point), started by `workflow_dispatch` (present in `test.yml` line 8), with FR-001 timing turned on. Proposed parameter: at least 3 runs; report the median and the spread.
- The three historical runs (16m32s, 19m07s, 20m19s) differ by about 3.8 minutes (my arithmetic), so a single run on either side cannot prove 5x. The target is one fifth of the baseline median.
- After runs use the same trigger, the same runner label and the same number of runs, on the final commit, started close in time to the baseline runs where possible. The runner image version is read from each job's "Set up job" log and recorded; a different image is noted next to the numbers.
- Turning on timing output (FR-001) may itself cost time; the baseline uses the same reporting flags as the after run, or is measured both with and without, so a flag change is not counted as a gain.

**What is measured, per reading.**

- Reading A: elapsed time of the slowest shard job (start to end, from the Actions API), plus, reported beside it, the time from the first test job's start to the combining job's end, and shard queue time. The 5x claim uses the slowest shard, as the brief defines Reading A.
- Reading B: elapsed time of the one "Test on Python 3.10" job, start to end.
- Both: per-step times (checkout, setup, install, `make sync-dev`, tests), time to first test result, per-test durations, total worker-seconds.

**Per-test data.** Each measured run uploads `--durations=0` output (or JUnit XML with times) as an artifact. A small comparison (script or table, no new dependency) ranks files and tests by duration and sums them per strategy batch. These replace the log-timestamp numbers in the seed brief.

**Collected tests and outcomes.**

- For the job, every lane a test moved to, and the serial step: the list of collected node ids and each node's outcome (passed, failed, skipped, xfailed, error), from JUnit XML or `--collect-only -q` plus the result report.
- Before and after lists are compared by node id. Every node that disappears, appears, changes lane or changes outcome must map to a ledger row (section 7) or a recorded rename in the FR-004 mapping. Zero unexplained differences is the pass condition.
- Counts are reported as: before total (45,032 items, 44,876 passed, run 50974996309), after total per job and lane, and the ledgered difference. `paid_real` skips (set by `tests/conftest.py`) are reported separately so they are not mistaken for drops.
- **Serial file:** `tests/cli/test_verify_sync_hooks.py` is compared on its own, from the `lint` job's serial step before and after. Its node ids and outcomes must match exactly, and it must appear in no xdist job or shard.

**Evidence record.** One table per measured run: run link, commit, runner image, job time, step times, collected count, outcome counts. One table per strategy: before run links, after run links, measured saving, risk seen. Kept with the issue's working files under `.dev/issues/1420/`, not as a new source document.

## 7. Drop / Merge / Move Ledger Rules

**What counts as an entry.** Any test or check that, compared with the baseline, is: dropped (deleted); merged (folded into another test or into fewer rows); moved (runs in another job, lane, trigger or schedule); or reduced (still runs but checks less, such as fewer timed runs in S-03). Pure renames with identical behaviour go in the FR-004 mapping, not the ledger.

**Fields recorded for every entry.**

| Field | Content |
|---|---|
| Node ids | Exact node id(s) before; for merges, the node id it folded into |
| Action | drop, merge, move, reduce |
| Destination | for move: job or lane name and its trigger; for merge: target test |
| Time saved | measured worker-seconds from the baseline FR-001 artifact, plus the estimated wall-clock effect; never an estimate alone |
| Protection lost | the failure the job no longer catches before merge, in one plain sentence |
| Why ROI is too low | the specific reason (duplicate of a named test, benchmark not correctness, prose-only check, same decision path as a named row) |
| Still covered by | the test or lane that still covers the behaviour, or "none" |
| Strategy | S-01 to S-10 |
| Approver and evidence | who approved, with a link to the approval |
| Revert path | the commit to revert to restore it |

**Approval rules.**

- The owner's words (2026-12-16): "tests or checks should be able to be dropped if the ROI is not sufficient". This spec reads that as permission for the category, not as approval of each specific drop.
- Proposed: moves and reductions with a "Still covered by" value are approved by the reviewer of the change that makes them. Drops with "none" in "Still covered by", and any reduction of tests for a guard or security hook (for example the launch-level guard), need the owner's explicit approval in chat or on the dashboard, quoted in the ledger. This split is an open decision (section 9, D4).
- No entry is approved on estimated time saved alone.

**Ledger hygiene.** One ledger for the whole issue, appended per strategy change; each change's description links its rows. A test cannot leave the job without a row, because FR-013 diffs node ids mechanically.

## 8. Risks and Mitigations

| # | Risk | Reading | Mitigation |
|---|---|---|---|
| R1 | Timing tests turn flaky under more parallel load or on shared runners (`test_speed_large_commands`, `test_gate_performance.py`, `test_wiring_gate.py`) | A, B | S-03 and S-07 take them off the busy job; NFR-001 consecutive green runs; no retries (NFR-002) |
| R2 | Grid compression (S-04) or drops (S-08) lose a combination that caught real bugs | A, B | FR-004 branch listing before and after; full grid kept in the S-07 lane when loss is unclear; ledger "Protection lost" field |
| R3 | Splitting the job renames or removes the "Test on Python 3.10" check, which `tests/identity/conftest.py` line 18, `tests/identity/test_staging_parity.py` and the job-name equality check in `docs/developer-guide/branch-protection.md` line 138 rely on | A (and B if lanes are added) | FR-011: keep a job with that exact name; any new job name (new lane, shard) is added to every reference in the same change; the branch-protection doc's job-name comparison against the last merged pull request will flag the first change that adds jobs, so plan that change knowingly |
| R4 | Stale durations file unbalances shards over time | A | `least_duration`-style balancing gives unknown tests the mean; NFR-007 names a refresh trigger |
| R5 | Each shard pays full collection (about 90 s) if it selects by deselection instead of file lists | A | FR-008 requires explicit file lists per shard; measured time to first result per shard |
| R6 | Shards queue behind the account's concurrent-job limit, so the slowest shard is short but the workflow is not faster | A | NFR-003 records queue time; report workflow span beside shard time |
| R7 | Moving tests to merge-only or scheduled lanes lets a regression merge before it is seen | A, B | Lanes run on push to integration and master; owner decides (D2, D3) whether that is acceptable |
| R8 | Widened fixtures (S-09) leak state between tests | A, B | Hand out fresh copies; outcomes compared node by node (FR-013); the existing session pollution guard `_pollution_snapshot` stays |
| R9 | The swarm lanes and the big job do not overlap exactly, so excluding `imm`/`inv` from the big job loses some tests | A, B | FR-006 node-id diff of lanes before excluding; overlap is UNVERIFIED today |
| R10 | Reading B is not reachable without dropping most heavy tests | B | Measure first (FR-001, FR-002); if the measured floor is above one fifth, report that to the owner with numbers before any large drop |
| R11 | The serial hook file is accidentally picked up by a shard or an xdist lane | A, B | FR-010 check; it stays `--ignore`d in every parallel command |
| R12 | A baseline of one noisy run makes 5x look met or missed by chance | A, B | Section 6 median-of-runs rule |
| R13 | The CI command and `make test` drift apart, so local runs no longer match CI | A, B | FR-012 parity check |

## 9. Open Decisions

- **D1 (owner). Does splitting into parallel jobs count toward 5x?** Reading A or Reading B (section 2). Unanswered; the brief forbids deciding it here. Effect: A makes S-02 the main lever after debt removal; B makes S-05 and heavy drops mandatory.
- **D2 (owner). Do tests moved to another job or lane in the same workflow count as removed from the job?** Under Reading B this decides whether S-07 helps at all. Under Reading A it decides whether a merge-only lane is acceptable.
- **D3 (owner). Which triggers must the moved-test lane run on?** Options: every pull request but not blocking the measured job; push to integration and master only; schedule only. Later triggers save more but find regressions later.
- **D4 (owner). Who approves each ledger entry?** Proposed split in section 7 (reviewer for covered moves and reductions; owner for uncovered drops and guard tests).
- **D5 (owner or coordinator). Which baseline is "comparable"?** This spec proposes the median of new runs at the branch point (section 6) rather than the slowest historical run (20m19s). The target moves between about 198 s and about 244 s depending on the choice.
- **D6 (design). Shard tool if A:** a short in-repo script over the durations artifact (no dependency, more code to own) or `pytest-split` installed in the workflow step like `pytest-xdist` today (less code, an outside tool). This spec prefers the script only if it stays very short; otherwise the workflow-only install, which keeps `uv.lock` and `scripts/dependency_baseline.txt` unchanged per the existing precedent.
- **D7 (design). S-03 option (a) reduce runs, or (b) move the cases whole.** Decided from FR-001 data and the owner's answer to D2.

## 10. Acceptance Criteria Mapping

- **REQ-1420001** "Reduce the time by at least 5x. Tests and checks may be dropped when their return on investment is too low; the owner's words (2026-12-16): 'tests or checks should be able to be dropped if the ROI is not sufficient'."
  Covered by: FR-003, FR-004, FR-005, FR-006, FR-007, FR-008 [A], FR-009; strategies S-01 to S-10; reading-dependent target in section 2; decisions D1, D2, D5.
- **REQ-1420002** "Measure the Python 3.10 job before and after on comparable GitHub runners and demonstrate at least a 5x reduction in job elapsed time, with the measurement and run links recorded."
  Covered by: FR-001, FR-002, section 6 (comparable-baseline rule, per-reading measured quantity, evidence record), NFR-001, NFR-003, decision D5.
- **REQ-1420003** "Every test or check that is dropped, merged or moved out of the Python 3.10 job is listed with its time saved and the reason its return on investment is too low; everything kept still passes. Compare collected tests and outcomes before and after, including the separately run serial hook tests."
  Covered by: section 7 (ledger fields and approval), FR-010, FR-012, FR-013, section 6 (collected tests and outcomes, serial file), NFR-002, decision D4.
- **REQ-1420004** "Record the results and risks of testing 10 strategies on different batches."
  Covered by: section 5 (S-01 to S-10, each on a distinct batch), FR-014, NFR-006 (one change and one run set per strategy), section 8.

Also from the seed brief's success criteria: the regression gate (`make test`, `make lint`, `make verify-sync`) passes after the change; FR-012 and NFR-005 (`make verify-deps`) cover the parts this spec touches.

---

Not checked by this variant: the per-file times (log timestamps from the seed brief), the swarm `imm`/`inv` file count of 15, the cost of `-v` output, the account's concurrent-job limit, and GitHub's own runner-spec page. All are marked UNVERIFIED where used.
