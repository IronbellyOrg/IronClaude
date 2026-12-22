# Spec variant 1 (architect): make the "Test on Python 3.10" job at least 5x faster

Issue 1420 (the bug report that the Python 3.10 CI test job takes 16 to 20 minutes), https://github.com/IronbellyOrg/IronClaude/issues/1420.
Persona: architect. Emphasis: keep the result maintainable and give later changes a clear place to plug in.
Sources: `.dev/brainstorms/20261222-060229-ci-py310-speedup/seed-brief.md` (the brief), `enrichment/codebase-context.md`, `enrichment/research-deep.md`, `.dev/issues/1420/issue-summary.md`, plus direct reads listed in section 1. A fact not checked by this author is marked UNVERIFIED.

## 1. Problem and Goals

**Problem.** The `test` job ("Test on Python 3.10") in `.github/workflows/test.yml` runs one step that matters: `pytest -v --tb=short --color=yes -n auto --maxfail=3 --ignore=tests/cli/test_verify_sync_hooks.py` (read directly, `.github/workflows/test.yml` line 47). In run 50974996309 (2026-12-22) the job took 20m19s: checkout 23 s, uv setup 9 s, install 2 s, `make sync-dev` 4 s, Run tests 19m38s (codebase-context step table). pytest reported 45,032 items, 44,876 passed, 1,174 s, with about 90 s before the first result (brief). Earlier baselines: 19m07s (run 49810470205) and 16m32s (run 49876463915) (issue summary).

**Where the time goes (approximate, from log timestamps, not timers).** Ten files hold about 2,000 of about 3,130 matched worker-seconds; `tests/hooks/test_launch_level_guard.py` alone is about 544 s, of which the four `test_speed_large_commands` cases are about 402 s (brief). Direct read of that file: each of those cases runs the hook `LARGE_RUNS = SPD_RUNS = 100` times (lines 1029, 1032) and asserts every run is under `LARGE_LIMIT_S = 3.5` s (line 1046); the file's own report text says each run takes 0.5 to 0.9 s (line 1146).

**Why this is an architecture problem, not just a tuning problem.** Fixed cost (about 39 s setup plus about 90 s collection and worker start) is about 130 s, and every xdist worker collects the whole suite itself (research finding 1). Scheduling cannot beat the largest single items (about 100 s each). Dropping the ten slowest files still leaves about 280 s of ideal 4-worker time plus 130 s fixed (brief). So no single knob reaches 5x; the result is a combination, and the combination has to stay correct as tests are added.

**Goals.**
- G1. Reach at least 5x lower elapsed time under whichever reading of section 2 the owner confirms.
- G2. Lose no protection silently: every dropped, merged or moved test is in a ledger (section 7); everything kept still passes.
- G3. Keep the speed-up from decaying: a new slow test or a new test file must land in the right place (shard, tier) without a person editing a list by hand.
- G4. Keep local and CI behaviour explainable: `make test` (today `uv run pytest`, no xdist, per codebase-context) still runs the full kept suite.

**Non-goals.** Paid larger runners (outside the worker's authority, research finding 6). Changing the `lint`, `doctor-check` or `swarm-marker-matrix` jobs except where a strategy moves work into or out of them. Coverage reporting (removed earlier; workflow comment lines 42-43).

**Repo facts checked for this spec (direct reads, 2026-12-22).**
- `test-summary` ("Test Summary") has `needs: [test, swarm-marker-matrix, lint, doctor-check]` and fails if any is failed or cancelled (`.github/workflows/test.yml` lines 191-200).
- `tests/identity/conftest.py` line 18 holds `CHECKS = ["Test Summary", "Test on Python 3.10"]`; `docs/developer-guide/branch-protection.md` line 138 describes a check that compares the job names of the `Tests` workflow for equality with the latest merged pull request (today six names). Whether the live GitHub ruleset marks "Test on Python 3.10" as a required status check is UNVERIFIED; the fixture strongly suggests the name is load-bearing.
- `pytest-xdist` is installed only in the workflow step, not in the `dev` extra (workflow lines 26-29); `pyproject.toml` has no `pytest-split`, `pytest-timeout` or `pytest-testmon` (grep, no match).

## 2. The Two Readings of the 5x Target

The owner wrote "Target Should be reduction of 5x or more" (issue 1420). The phrase "job elapsed time" in the acceptance criteria was written by the filing agent, not the owner (brief, open question 1). This spec does not choose. Both readings are carried through every section, tagged **[A]** or **[B]** where they differ.

**Reading A: splitting counts.** The single job may become several jobs that run side by side (a matrix of shards). The measured number is the elapsed time of the longest shard job. Target: longest shard at most one fifth of the comparable baseline (about 244 s against 20m19s; see FR-012 for the baseline rule).
- Implies: sharding (S-02) becomes the main lever, and fewer tests need dropping.
- Implies: the four about-100 s items and the 544 s file must be broken up first, or one shard is stuck above the target (research, sharding row).
- Implies: each shard pays its own setup (about 39 s) and its own collection (about 90 s with full collection, or less with explicit file lists per shard; research finding 5).
- Implies: the job name "Test on Python 3.10" changes or multiplies, which touches the name checks in section 1. The spec requires the name be kept stable (FR-010).
- Steelman for A: CPU on public-repo standard runners is free (research finding 6), and the thing a developer waits on is the slowest check, not the sum.

**Reading B: splitting does not count.** One job must finish in about 244 s.
- Implies: about 115 s is left for running tests, against about 1,085 s today (brief).
- Implies: dropping alone is not enough (about 280 s ideal remains without the ten slowest files, plus 130 s fixed), so B needs collection cuts (S-05), rewrites of the heavy grids (S-03, S-04, S-08) and tiering of heavy tests out of the per-push job (S-07), each ledgered.
- Implies a boundary rule this spec makes explicit: under B, moving tests into a different job that still runs on every push and pull request is a split in disguise and does not count toward the target. Moving to merge-only or nightly does count, but is a "move" in the ledger. The owner should confirm this rule (section 9, D2).
- Steelman for B: total runner time and the number of things that can fail both stay low; there is one log to read; it forces removing waste instead of spreading it.

**What both readings share.** The same measurement plan (section 6), the same ledger (section 7), the same ten strategies (section 5). Under A most strategies are enablers for sharding; under B they are the whole answer. A design that satisfies B also satisfies A; the reverse is false.

## 3. Functional Requirements

Each requirement has an acceptance check (AC). "Kept suite" means the tests still collected in the per-push run after the ledger is applied.

The architect's organising idea: three small, named components with one owner each, instead of logic spread across workflow YAML, conftest hooks and hand-kept lists. (1) A **timing record** (per-test durations from CI). (2) A **partition** (which test runs in which shard or tier), computed from the timing record and from markers already registered in `pyproject.toml`. (3) A **completeness check** that proves the partition lost nothing. Alternative, stated fairly: put everything inline in `test.yml` with a hard-coded file list per shard. That is fewer files on day one and is easy to read, but it rots the first time someone adds a test file, and nothing notices. This spec prefers the components, kept as small as the job allows.

Boundaries between the three components (what goes in and out; the design step picks file formats):

| Component | Input | Output | Who reads the output |
|---|---|---|---|
| Timing record | a finished test run | per node id: duration (setup and call), outcome | partition; evidence file; ledger "time saved" column |
| Partition | collected node ids, latest timing record, tier markers, ledger drops | per shard [A] or per lane: the list of files or node ids to run | each test job or shard; completeness check |
| Completeness check | full collected node-id list, partition output, ledger | pass or fail with the missing and duplicated node ids | the workflow (fails the run) |

Extension points this layout gives a later contributor, each a change in one place:
- Mark a new heavy test with an existing tier marker: it leaves the per-push path, and the completeness check expects it in the tier lane.
- Add a test file: the partition places it with the default duration until the next timing record.
- Change shard count [A]: one number, read by both the matrix and the partition.
- Drop a test: one ledger row; the completeness check then accepts its absence.
Under [B] the partition degenerates to "per-push list plus tier lanes", and the same three components still apply.

- **FR-001 Timing record.** Every run of the Python 3.10 test job (and every shard under [A]) produces per-test durations for all kept tests, saved as a run artifact.
  AC: the artifact of one green run lists a duration for every collected node id; count equals the collected count.
- **FR-002 Baseline profile.** Before any strategy is applied, one comparable baseline run records per-test durations (`--durations=0` or a JUnit XML report; the brief says none exists today) and a collect-only node-id list.
  AC: a baseline run link plus its durations file and node-id list are recorded in the evidence file (section 6).
- **FR-003 Collection split.** The baseline separates collection cost into import time and parametrize generation, for the whole suite and for `tests/hooks/test_launch_level_guard.py` (brief, open question 3).
  AC: a recorded `-X importtime` profile and a `--collect-only` timing exist for both, on a GitHub runner.
- **FR-004 Partition source of truth.** Which tests run per push, which run only on merge or nightly, and (under [A]) which shard each test lands in, is decided in one place that a later contributor can find from `pyproject.toml` or the Makefile. Tier membership uses pytest markers registered in `pyproject.toml` (existing ones such as `slow`, `performance`, `gate_performance` first; a new marker only if none fits).
  AC: a reviewer can name the one file or marker that decides where a given test runs; no file list is duplicated between workflow YAML and another file.
- **FR-005 New tests land automatically.** A test file added later, with no timing data yet, is still run per push and placed by a stated default (for example the mean duration, the documented pytest-split behaviour, research table row 3).
  AC: add a throwaway test file in a dry run of the partition step; it appears in exactly one shard or in the single job.
- **FR-006 Completeness check.** A check fails the workflow if the union of everything run per push plus everything in the moved tiers differs from the full collected suite minus the ledgered drops, or if any test runs in two shards.
  AC: deleting one test from the partition output makes the check fail; adding a duplicate makes it fail.
- **FR-007 Serial hook tests stay serial.** `tests/cli/test_verify_sync_hooks.py` keeps running alone (today the last step of `lint`, `.github/workflows/test.yml` lines 137-142) and is never placed inside an xdist run or a shard.
  AC: its collected count and outcomes before and after are equal and recorded (section 6).
- **FR-008 Mirrors before tests.** Every job or shard that runs tests runs `make sync-dev` before pytest, because 89 test files read the `.claude/` mirrors (brief).
  AC: each test-running job in `test.yml` has a `make sync-dev` step before its pytest step.
- **FR-009 Early stop kept per unit.** `--maxfail=3` (or its replacement) still stops a broken run early within each job or shard.
  AC: workflow inspection; one deliberately failing dry-run shows the stop.
- **FR-010 Stable check names.** The job name "Test on Python 3.10" keeps reporting one final pass or fail result per run, and "Test Summary" still depends on all test work. [A] shards get their own names, and a gate job carrying the old name depends on all of them. [B] the name is unchanged. If the owner prefers to rename checks instead, `tests/identity/conftest.py`, `tests/identity/test_staging_parity.py`, `docs/developer-guide/branch-protection.md` and the GitHub ruleset change in the same pull request.
  AC: the job-name list of the `Tests` workflow on the pull request still contains "Test on Python 3.10" and "Test Summary", and the branch-protection job-name comparison either passes or its change is approved.
- **FR-011 Swarm double run removed or justified.** Swarm tests marked `imm` or `inv` (15 files under `tests/swarm/`, brief) run once per push, not in both the big job and `swarm-marker-matrix`, unless the overlap check shows the two runs test different things.
  AC: node ids of swarm tests appear in one job only, or the ledger records why both are kept.
- **FR-012 Comparable baseline rule.** The baseline the 5x is measured against is fixed before experiments start (section 6).
  AC: the evidence file states the baseline runs, the rule and the resulting target in seconds.
- **FR-013 Target check.** A recorded comparison shows: [A] longest shard elapsed time, and [B] the single job's elapsed time, each at most one fifth of the baseline.
  AC: run links and job times in the evidence file; the arithmetic is shown.
- **FR-014 Local reproduction.** `make test` still runs the full kept suite locally, and a developer can rerun one shard [A] or one tier locally with one documented command.
  AC: `docs/developer-guide/test-suite-and-ci.md` names the command; running it collects the same node ids as the CI shard.
- **FR-015 Strategy record.** Each of the ten strategies in section 5 has a recorded result (measured before/after on its batch, with run link) and its risks.
  AC: a table with ten rows, none blank, each with a run link.

## 4. Non-Functional Requirements

- **NFR-001 No hidden dependency drift.** No new package in the `dev` extra without updating `uv.lock` and `scripts/dependency_baseline.txt` together. A CI-only install in the workflow step (the existing precedent for `pytest-xdist`, workflow lines 26-29) is allowed but must be named in the docs, because it makes local and CI tool sets differ. Preference: a small repo script over a new plugin when both do the job (research finding 5 says a file-list script also shrinks per-shard collection; `pytest-split` collects the whole suite then deselects).
  AC: `make verify-deps` passes; any CI-only install is listed in `docs/developer-guide/test-suite-and-ci.md`.
- **NFR-002 Flakiness.** The kept suite passes on 5 consecutive runs of the final configuration on GitHub runners with zero reruns. Timing tests (`test_speed_large_commands`, `tests/audit/test_wiring_gate.py::test_50_file_under_5_seconds`, `tests/pipeline/test_gate_performance.py`) are either isolated from heavy parallel load or rewritten (codebase-context). The number 5 is this spec's choice, not from the sources; the owner may change it.
  AC: 5 run links, all green, no `--reruns`-style plugin added.
- **NFR-003 Runner capacity.** Only standard `ubuntu-latest` runners (4 vCPU, 16 GB on a public repo, research finding 6; the runner spec page itself was not read, UNVERIFIED). [A] shard count is chosen from measured data, not maximised; each shard is a whole runner with its own setup.
  AC: workflow uses `ubuntu-latest` only; the shard count and its reason are in the evidence file.
- **NFR-004 Isolation.** No test may depend on running in the same process, worker or shard as another test. The session-scoped `_pollution_snapshot` guard in `tests/conftest.py` keeps working per worker and per shard.
  AC: the completeness check plus two runs with different shard orders give the same outcomes.
- **NFR-005 Fixed-cost honesty.** Setup and collection are counted in every reported time; no number may subtract them.
  AC: reported times are GitHub job elapsed times, not pytest's own summary.
- **NFR-006 Timing data freshness.** [A] The timing record used for partitioning is refreshed by a stated, automatic route (for example taken from the latest green run on the base branch), and partition quality degrades gracefully when it is stale (new tests get the default, FR-005).
  AC: a stated refresh route; a run with a deliberately stale file still passes the completeness check.
- **NFR-007 Readability of failures.** A failure in any shard or tier names the failing test and its shard or tier in the job log, without downloading artifacts.
  AC: one deliberate failure in a dry run is readable from the job log.
- **NFR-008 Reversibility.** Each strategy lands as a separable change so it can be reverted alone if it causes flakes.
  AC: the implementation plan lists one commit or step per retained strategy.
- **NFR-009 Scope.** No new CI features beyond what the chosen strategies need (no dashboards, no caching layers for the test job: install is 2 s and setup 9 s, so caching has almost nothing to save, research finding 9).
  AC: review of the final diff against this list.

## 5. Strategy Portfolio

Ten strategies, each tried on its own batch (REQ-1420004). Batch times are approximate worker-seconds from log timestamps of run 50974996309 (brief); FR-002 re-measures them before any strategy is judged. "Saving" is worker-seconds unless it says elapsed. Every expected saving is an upper bound or arithmetic on those numbers, not a prediction; the real number is whatever the measurement shows.

| Batch | Contents | Approx. worker-seconds |
|---|---|---|
| B1 | 4 `test_speed_large_commands` cases | about 402 |
| B2 | rest of `test_launch_level_guard.py` (about 4,416 items) + `tests/hooks/test_launch_level_pre_push.py` | about 142 + 228 = 370 |
| B3 | `tests/unit/test_ccsession_tag.py` + `tests/unit/test_ccsession_tiers.py` | 238 + 176 = 414 |
| B4 | `tests/skills/test_closeout_protocol.py`, `test_release_testing_record.py`, `test_release_protocol.py`, `test_release_testing_file_tests.py` | 264 + 157 + 107 + 105 = 633 |
| B5 | `tests/cli/reflect/test_shadow_exit_script.py` + `tests/skills/test_issue_orca_worktree.py` | 91 + 90 = 181 |
| B6 | swarm tests marked `imm` or `inv` (15 files) | not measured |
| B7 | collection and worker start, whole suite | about 90 s elapsed per worker |
| B8 | timing and benchmark tests: markers `performance`, `slow`, `nfr_benchmark`, `gate_performance` (registered, `pyproject.toml` lines 121-137), `test_wiring_gate.py::test_50_file_under_5_seconds`, `tests/pipeline/test_gate_performance.py` | not measured |
| B9 | remainder: every file outside the ten slowest | about 3,130 - 2,000 = 1,130 |
| B10 | the whole kept suite as input to a partition | about 3,130 |

B1 overlaps B8 if those cases carry a timing marker (UNVERIFIED); the ledger counts any test once.

**S-01 Work-stealing scheduler.** Batch B9. Mechanism: `--dist worksteal` instead of the default `load`; idle workers take pending single tests (research finding 2). Expected saving: not derivable from the data; bounded by the idle tail at the end of the run, and the about-100 s single items in B1 set a floor scheduling cannot beat. Risk: exposes order-dependent tests (research risks); cheap to revert. Measure: same commit, batch B9 alone, `load` vs `worksteal`, 3 runs each, compare step time. [A] and [B]: useful in both, small.

**S-02 Duration-balanced sharding across a job matrix.** Batch B10 (measured first on B9, then on the whole suite). Mechanism: K shards, each a runner with 4 xdist workers, test-to-shard assignment from the timing record (FR-001) with a least-duration rule (research finding 4); each shard receives an explicit file list so it collects only its share (research finding 5). Expected saving (research arithmetic): 3,130 / (4K) s ideal run time, about 196 s (K=4), 130 s (K=6), 98 s (K=8), plus about 39 s setup and per-shard collection. Risk: the 544 s file and the four about-100 s items cap the longest shard unless S-03 and S-04 land first; stale timing data; per-shard session fixtures repeat; check names change (FR-010). Measure: longest-shard elapsed time for K in {4, 6, 8}, 2 runs each. [A] main lever. [B] counts for nothing by definition.

**S-03 Rewrite the four large-command speed tests.** Batch B1. Mechanism: each case runs the hook 100 times at 0.5 to 0.9 s per run (file lines 1029, 1032, 1146) to assert a worst case under 3.5 s. Options, in order of preference: (a) fewer runs per push (N) with the 100-run version in the timing tier of S-07; (b) one run per push as a smoke check only. Expected saving: 402 x (1 - N/100), for example about 362 worker-seconds at N=10 (arithmetic); also removes the about-100 s single items that block S-01 and S-02. Risk: a worst-of-N is weaker evidence than worst-of-100; the negative control `test_speed_large_limit_catches_10x_slower_guard` (same file, line 1327) must still prove the comparison works. Measure: batch alone before and after, plus 5 repeat runs to check the assertion's stability under load.

**S-04 Prune and split the hook decision grids.** Batch B2. Mechanism: the guard file builds parameter grids at import (`_gh_params`, `_oracle_params`, `_grid_params`, codebase-context) and every case spawns `bash`. Group rows by the decision they reach; keep a stated minimum per group; split the remaining file so no single file is a hard floor for file-level sharding. Steelman for keeping the full grid: it is an exhaustive oracle and cheap to reason about; pruning needs proof that dropped rows add no distinct path. Expected saving: up to 370 worker-seconds (batch total) plus part of the import-time grid build in B7; the real share depends on how many rows repeat a decision, not yet counted. Risk: lost edge cases in a security-relevant guard. Measure: item count and batch time before and after; a mapping of each dropped row to the kept row covering the same decision goes in the ledger.

**S-05 Cut collection and start-up cost.** Batch B7. Mechanism: profile with `-X importtime` and `--collect-only` (FR-003), then move heavy module-level work out of import, and shrink import-time grids (overlaps S-04). Under [A], per-shard file lists also cut per-shard collection. Expected saving: at most the about 90 s per worker (research finding 1); real share UNVERIFIED until FR-003 runs. The research puts this suite at about 2 s per 1,000 items, inside the normal range, so a large cut is not expected. Risk: low; refactors in test helpers. Measure: time to first result in the job log, before and after.

**S-06 Remove the swarm double run.** Batch B6. Mechanism: tests that `swarm-marker-matrix` already runs with `-m imm` or `-m inv` (workflow line 80) are not run again in the big job. The exclusion is limited to node ids the matrix actually collects; marked tests outside `tests/swarm/` would otherwise be lost, because the matrix only runs `tests/swarm/`. Expected saving: the batch time, not yet measured. Risk: whether the two runs are truly the same is UNVERIFIED (codebase-context gap); the completeness check (FR-006) guards it. Measure: node-id intersection between the two jobs, then batch time. [B]: whether this counts is decision D2.

**S-07 Timing tier off the per-push path.** Batch B8. Mechanism: tests whose assertions measure wall time run in a separate serial lane on merge to integration or master, or nightly, not beside 3 other xdist workers. Reuses the registered markers; a new marker only if none fits (FR-004). Steelman for leaving them in: timing regressions are caught on the pull request that causes them, not after merge. Expected saving: the batch time (not measured) plus fewer timing flakes. Risk: late detection; a nightly lane nobody watches. Measure: batch time; flake count across NFR-002 runs before and after. [A] optional. [B] likely needed.

**S-08 Drop or merge low-value grid cases.** Batch B3. Mechanism: check whether the cases repeat the same decision many times (brief, open question 4); merge repeats into table-driven tests that keep every distinct assertion, or drop them under the ledger. Expected saving: up to 414 worker-seconds. Risk: lost protection; needs owner approval per drop (section 7). Measure: item count and batch time; per-row mapping in the ledger.

**S-09 Reuse expensive per-test setup in the protocol tests.** Batch B4. Mechanism (hypothesis, to be confirmed by the profile): build read-only fixtures once per module instead of once per test. Expected saving: up to 633 worker-seconds; the setup share is UNVERIFIED. Risk: shared state leaking between tests; NFR-004 order check guards it. Measure: `--durations` with setup and call split, before and after.

**S-10 Replace real subprocess or git setup with a prepared template.** Batch B5. Mechanism (hypothesis): if these files create a git repo or spawn scripts per test, copy a prepared template directory instead of rebuilding it. Expected saving: up to 181 worker-seconds; mechanism UNVERIFIED until profiled. Risk: template drifts from what the real code creates. Measure: as S-09.

**Combination arithmetic, for orientation only.** [B]: about 115 s of test time on 4 workers is an ideal budget of about 460 worker-seconds, against about 3,130 matched today. B1 to B5 together are 402 + 370 + 414 + 633 + 181 = 2,000 (the ten slowest files). Removing all of them still leaves about 1,130 (B9), about 282 s on 4 workers, matching the brief's about 280 s. So [B] cannot be met by working on the ten slowest files alone; it also needs cuts or tiering inside B9, plus S-05. [A]: S-03 and S-04 first remove the large single units, then S-02 with K chosen from measurement.

## 6. Measurement and Evidence Plan

**Where evidence lives.** One evidence file in the issue's task package (path set by the later plan), holding run links, the baseline rule, per-strategy results, the collected-test comparison and the ledger. Raw timing files are kept as run artifacts and as copies next to the evidence file. Developer-machine numbers may guide a choice but are never proof (REQ-1420002, brief constraints).

**Comparable-baseline rule (FR-012).** Runner noise is large: the three known baselines span 16m32s to 20m19s, a spread of 1,219 - 992 = 227 s (arithmetic on issue-summary numbers). Options, each with its target:
- Latest single run, 20m19s: target about 244 s (brief).
- Median of the three known runs, 19m07s = 1,147 s: target about 229 s (arithmetic).
- Fresh baseline (this spec's preference): 3 runs of the unchanged workflow on the experiment's base commit, started by `workflow_dispatch` (enabled, workflow line 8), median taken. It controls for suite growth since December and for runner noise.
The rule is chosen before the first experiment and never changed afterwards (decision D3).

**Comparable-run rule.** Before and after runs use the same workflow file except the change under test, the same runner label (`ubuntu-latest`), the same base commit for the tests, and the same output flags. `-v` prints one line per test (45,032 lines, codebase-context); if output flags change, that is measured as its own step inside S-01, not mixed into another strategy.

**What is recorded per run.**
- Run link and job link; for [A] every shard's job link.
- GitHub job elapsed time (the number that counts), plus step times: setup steps, time to first result (collection and worker start), test run.
- Per-test durations for every collected test with setup and call split (`--durations=0` or JUnit XML; the XML form also carries outcomes).
- Collected node-id list and outcome per node id (passed, failed, skipped, xfailed, xpassed, error).

**Target arithmetic, both readings, recorded every time.**
- [A] longest shard job elapsed time / baseline. Also recorded for information: whole-workflow wall time from the first shard's start to the "Test on Python 3.10" gate job's end, because that is what a developer waits for if the gate job adds time.
- [B] single job elapsed time / baseline.
- Pass: ratio at most 0.2 on the median of 3 final runs (3 is this spec's choice; the sources do not set a number).

**Collected-tests and outcome comparison (REQ-1420003).**
1. Before: node-id list and outcomes of the big job (45,032 items in run 50974996309), plus those of `tests/cli/test_verify_sync_hooks.py` from the `lint` job, plus those of both `swarm-marker-matrix` lanes.
2. After: the same lists from every job and shard, plus every moved tier's lane.
3. The set difference (before minus after) must equal exactly the ledger's dropped and merged node ids. Moved node ids must appear in their destination lane. Anything else fails the comparison.
4. Outcomes must match per node id for every kept test. Today 45,032 - 44,876 = 156 items did not pass (arithmetic; most are expected to be skips such as `paid_real`, UNVERIFIED); each of those keeps its outcome, and no new skip may appear without a ledger line.
5. The serial file `tests/cli/test_verify_sync_hooks.py` is compared on its own: same node ids, same outcomes, still run serially and still last in `lint`.

**Per-strategy measurement.** Each strategy is measured on its batch alone first (fast, low noise), then in the full job. A strategy that wins on its batch but not in the full job is recorded as such. Each row: batch time before and after, item count before and after, full-job effect, run links, risks seen.

## 7. Drop / Merge / Move Ledger Rules

The owner's words (2026-12-16): "tests or checks should be able to be dropped if the ROI is not sufficient". The ledger makes each such choice visible and reversible.

**One row per affected unit** (a node id, or a whole file when every test in it is treated the same). Each row records:
- Unit: node id or file path; batch id; strategy id.
- Action: drop, merge (into which test, keeping which assertions), or move (to which job, lane and trigger: per push, merge-only, nightly).
- Time saved: measured worker-seconds from the baseline timing record, and the measured change in job elapsed time when the action is applied alone or in its batch. No estimate in this column.
- What protection is lost: the behaviour or failure this unit would have caught that nothing kept catches; "none" only with the kept test that covers it named.
- Reason the return on investment is too low: concrete, for example "repeats the decision of row X for 40 equivalent inputs".
- Approver and date: who approved, and where the approval was given.
- Reversal: how to restore it (commit or marker to flip).

**Approval rules (proposed; decision D4).**
- Drop, and move off the per-push path: the owner approves.
- Merge that keeps every distinct assertion: the pull request reviewer may approve, with the merged-to test named.
- Move between per-push jobs (only meaningful under [A], or S-06): recorded but no extra approval, since protection is unchanged.

**Counting rules.** A test is counted once even if it sits in two batches. A move to merge-only or nightly saves per-push time but loses early detection; the row states that loss. Under [B], a move to another per-push job saves nothing toward the target (section 2).

## 8. Risks and Mitigations

| Risk | Where | Mitigation |
|---|---|---|
| Timing tests flake under more load | B1, B8, S-01, S-02 | S-03 and S-07 move or rewrite them; NFR-002 five-run check |
| Required check "Test on Python 3.10" stops reporting, pull requests block | [A] S-02 | FR-010 gate job keeps the name; or a same-PR rename approved by the owner |
| Branch-protection job-name equality check fails once the job set changes | [A] S-02, S-07 | Expect one failure; record the new name set with owner approval (D5) |
| A test silently never runs after partitioning | S-02, S-06, S-07 | FR-006 completeness check fails the workflow |
| Stale timing data unbalances shards | S-02 | FR-005 default for unknown tests; NFR-006 refresh route; least-duration rule (research: `duration_based_chunks` has an empty-group failure) |
| Per-shard setup and collection eat the gain | S-02 | File lists per shard (research finding 5); S-05; K chosen from measurement |
| Matrix axes multiply shard count by accident | S-02 | One matrix axis only (research risk on `job-total`) |
| Lost protection in a security-relevant guard | S-04, S-08 | Per-row mapping to a kept covering row; owner approval for drops |
| A merge-only or nightly lane fails and nobody looks | S-07 | Decision D6 names who watches it and what signal they get |
| Shared fixture state leaks | S-09, S-10 | NFR-004 order-shuffled runs |
| CI-only tools make local and CI differ | NFR-001 | Prefer a repo script; document any CI-only install |
| Runner noise hides or fakes a gain | all | Fixed baseline rule; median of 3; batch-alone runs |
| Developer-machine numbers taken as proof | all | Only GitHub runs count (section 6) |

## 9. Open Decisions

- **D1 (owner). Does splitting the job count toward 5x?** [A] yes: longest shard measured, sharding is the main lever, few drops. [B] no: one job at about one fifth, heavy rewrites, tiering and drops, larger ledger. Risk of deciding late: work on S-02 is wasted under [B]; work on S-07 and S-08 may be more than [A] needs. Neutral order that is useful either way: S-03, S-04, S-05 first.
- **D2 (owner, only if B). Does moving tests into another job that runs on every push count?** This spec's reading: no, except removing a true duplicate (S-06), since the swarm lanes already run those tests.
- **D3 (owner). Baseline rule:** latest run (target about 244 s), median of three known runs (about 229 s), or a fresh 3-run median on the base commit (preferred here).
- **D4 (owner). Who approves which ledger actions** (section 7 proposal).
- **D5 (owner). Check names under [A]:** keep "Test on Python 3.10" as a gate job over the shards (preferred here: no ruleset change), or rename and update the ruleset, `tests/identity/conftest.py`, `tests/identity/test_staging_parity.py` and `docs/developer-guide/branch-protection.md` together.
- **D6 (owner). Is a merge-only or nightly lane allowed, and who watches it?**
- **D7 (design step). Sharding mechanism:** a small repo script producing file lists (no dependency, smaller per-shard collection) or `pytest-split` installed in the workflow only (established tool, but each shard collects the whole suite).
- **D8 (owner). Flake bar:** 5 consecutive green runs is this spec's number; the owner may set another.

## 10. Acceptance Criteria Mapping

| Criterion (quoted, issue 1420) | Requirements that satisfy it | Evidence |
|---|---|---|
| REQ-1420001: "Reduce the time by at least 5x. Tests and checks may be dropped when their return on investment is too low" | FR-010, FR-012, FR-013; S-01 to S-10; section 7 | Target arithmetic under the reading set by D1 |
| REQ-1420002: "Measure the Python 3.10 job before and after on comparable GitHub runners and demonstrate at least a 5x reduction in job elapsed time, with the measurement and run links recorded." | FR-001, FR-002, FR-012, FR-013; NFR-003, NFR-005; section 6 | Baseline and final run links, median of 3 |
| REQ-1420003: "Every test or check that is dropped, merged or moved out of the Python 3.10 job is listed with its time saved and the reason its return on investment is too low; everything kept still passes. Compare collected tests and outcomes before and after, including the separately run serial hook tests." | FR-006, FR-007, FR-011; NFR-002, NFR-004; sections 6 and 7 | Ledger; node-id and outcome diff; serial-file comparison |
| REQ-1420004: "Record the results and risks of testing 10 strategies on different batches." | FR-015; section 5; section 8 | Ten-row strategy table with run links and risks |

Requirements that serve maintainability rather than one criterion: FR-004, FR-005, FR-014, NFR-001, NFR-006, NFR-007, NFR-008. They exist so the gain survives the next hundred test files; the design step may drop any of them if it shows a simpler way to keep G3.
