---
spec: merged requirements for issue 1420, faster "Test on Python 3.10" job
date: 2026-12-22
sources: [seed-brief.md, enrichment/codebase-context.md, enrichment/research-deep.md, .dev/issues/1420/issue-summary.md, .github/workflows/test.yml]
checked_in_debate: [".github/workflows/test.yml lines 8, 26-30, 47, 72, 80, 116-123, 137-142, 151-152, 191-200", "tests/identity/conftest.py lines 18, 48-57", "tests/identity/test_staging_parity.py lines 292, 334", "tests/identity/test_github_files_and_floors.py lines 30-66", "docs/developer-guide/branch-protection.md line 138", "tests/hooks/test_launch_level_guard.py lines 1029-1046, 1060, 1089-1096, 1299-1359, 2573, 3025, 3357", "tests/conftest.py lines 16-18, 42-49, 52-103", "tests/cli/test_verify_sync_hooks.py lines 7-15, 38-44", "pyproject.toml line 113", "_pytest/main.py in the local uv cache (Python 3.10), not the CI version"]
---
<!-- Source: Variant B, front matter (lines 1-16) - merged per Change #1 -->
<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant C -->
<!-- Merge date: 2026-12-22T07:29:49Z -->

<!-- Source: Base (original, modified) - review fix M9 (neutral title, blind label removed) -->
# Requirements specification: faster Python 3.10 CI checks (issue 1420)

## 1. Problem and Goals
<!-- Source: Base (original, modified) - Changes #2, #3 -->
The check named "Test on Python 3.10" delays feedback on pushes and pull requests.
The goal is at least a fivefold reduction in elapsed job time without silently losing regression protection.
This is a specification for later design and experiments, not permission to implement changes or remove tests.
The smallest plausible solution preserves the tests and improves scheduling; the alternative is cheaper tests with explicit coverage trade-offs.
Neither alternative is assumed sufficient before measurement.

<!-- Source: Variant A, Section 1 Goals G1-G4 (with Variant B, Section 1 G2 as the constraint) - merged per Change #2 -->
Goals:
- G1. Reach at least 5x lower elapsed time under whichever reading of section 2 the owner confirms; until then report both verdicts.
- G2. Lose no protection silently: every dropped, merged, moved or reduced test is in the ledger (section 7), and everything kept still passes.
- G3. Keep the speed-up from decaying: the completeness check (FR-013) runs on every push under both readings; under Reading A a new test file is placed automatically (FR-022); under Reading B durability rests on the completeness check and the per-item ceiling (FR-020). This does not promise that arbitrary suite growth always fits a fixed budget.
- G4. Keep local and CI behaviour explainable: `make test` (`uv run pytest`, no xdist) still runs the full kept suite.
- Constraint: remove waste and duplicated work before adding CI machinery; new machinery such as a job matrix must be justified by measured need.

Evidence used in this specification:
- Seed brief: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/seed-brief.md`.
- Code context: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/enrichment/codebase-context.md`.
- Research: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/enrichment/research-deep.md`.
- Issue summary and quoted acceptance criteria: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/issues/1420/issue-summary.md`.
- Workflow checked directly: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml`.

<!-- Source: Base (original, modified) - added per Change #3 (base-selection weakness: undefined terms) -->
Terms used: **xdist** is the pytest-xdist plugin that runs tests in parallel worker processes (installed in the workflow only, not in the `dev` extra). **worksteal** is an xdist scheduling mode in which an idle worker takes pending tests from a busy one. **imm** and **inv** are pytest markers that select the swarm test groups run by the `swarm-marker-matrix` job. A **node identifier** (node id) is pytest's unique test name, `path::test[parameters]`. **Mirrors** are the `.claude/` copies of `src/superclaude/` built by `make sync-dev`, read by 89 test files. **ROI** is return on investment: the protection a test gives against its time cost. A **shard** is one of several parallel test jobs (Reading A); a **lane** is any separate job that runs tests; a **tier** is a lane on a later trigger (merge-only or scheduled); a **gate job** only combines other jobs' results.

The seed records run [50974996309](https://github.com/IronbellyOrg/IronClaude/actions/runs/50974996309) at 20m19s, with a 19m38s test step.
It reports about 39 s setup, about 90 s before the first result, 45,032 collected items and 44,876 passes.
These are source-reported historical observations, not measurements performed while writing this variant.
The first-result delay is not a clean measurement of collection alone.
The remaining outcomes must be recovered from logs, not guessed from the pass count.
The seed's approximately 3,130 matched worker-seconds and per-file costs are estimates from timestamps, not per-test timers.
All saving forecasts below are UNVERIFIED until comparable hosted-runner experiments exist.

In scope are test execution, collection, setup needed by those tests, selection, duplication and documented test-value decisions.
The affected surfaces include workflow jobs and summary checks, local test entry points, shared fixtures, test batches and dependency records.
Do not change product behavior to make its tests faster.
Do not weaken failure reporting, the serial hook lane, paid-test safeguards or mirror checks to obtain a green timing number.

## 2. The Two Readings of the 5x Target
<!-- Source: Base (original, modified) - Changes #4, #5 -->
The owner has not decided whether splitting counts. Keep separate verdicts for both readings throughout design and measurement.
Let B be comparable baseline job elapsed time, J be candidate single-job elapsed time, and L be the longest candidate shard job elapsed time.
<!-- Source: debate round3-C.md, notation for W and the gate job (scoring A-002) - merged per Change #4 -->
Let W be the time from the first required job's start until all required results are available (the end of "Test Summary"). All job times include setup and teardown. A short result-combining (gate) job is never L or J: under Reading A, L is the longest test-running shard, and the owner must still confirm that reading. Queue delay and submission-to-required-results time are reported separately from W (NFR-014).
The historical reference is 20m19s; converting that source value gives 1,219 s and a one-fifth limit of 243.8 s, approximately 244 s.
Do not round a failing result down to pass. A fresh comparable baseline determines the actual limit.

- Reading A, parallel jobs count: success requires L <= B/5, with every required shard completing successfully.
- Reading A permits a duration-balanced matrix and workers inside each shard; repeated setup and collection still count in each job.
- Reading A must also report queue delay, first-shard-start to last-shard-finish and total runner time; short shards alone can hide slow feedback.
- Reading B, splitting does not count: success requires J <= B/5 in one job on a comparable runner.
- Reading B cannot credit another runner's work as faster execution in that job; approved moved work is reported separately as a coverage change.
- Reading B makes cheaper collection and cheaper retained tests central; any drop or move still needs its ledger entry and approval.
<!-- Source: Variant A, Section 2 Reading B bullet 3 and D2 - merged per Change #5 -->
- Proposal for the owner (decision D2, Reading B only): moving tests into another job that still runs on every push and pull request is a split in disguise and earns no Reading B credit. Removing a verified true duplicate (S-05) or an approved move to a merge-only or scheduled lane may lower J, but each is reported as a coverage change with its lost early detection disclosed, never as intrinsically faster test execution. Until the owner rules, this is a proposal, not an acceptance rule.

The seed estimates about 130 s fixed cost, leaving about 115 s execution against about 1,085 s today for Reading B.
These rounded values explain difficulty; they are not a measured lower bound and need stage-level timing.
Under Reading A, extra runners may preserve more coverage; under Reading B, preserving the same cases may require substantial test rewrites.
The research's claim that no shard count helps without rewriting the long tests is too strong as a universal claim.
A roughly 100 s item is below the approximately 244 s limit; whether it fits with setup, collection and other work requires measurement.
Likewise, the reported 544 s file cost is accumulated estimated work, not a verified single-worker wall-time floor.
Keeping a file together can create a tail, but an item-level schedule need not keep it together.
Breaking up the long benchmark and costly grids remains required experimentation under both readings, not a predetermined deletion decision.

## 3. Functional Requirements
<!-- Source: Base (original, modified) - Changes #6 to #21 -->
Each requirement applies to both readings unless its text distinguishes them.

### Components
<!-- Source: Variant A, Section 3 (organising idea, boundary table, extension points) - merged per Change #6 -->
Three small, named components. (1) **Timing record**: per-test setup, call and teardown durations from a hosted run, kept as a committed file regenerated by one documented command (NFR-013). (2) **Partition, Reading A only**: which test files run in which shard and which run in an approved later lane, decided in one place a contributor can find from `pyproject.toml` or the Makefile; no file list is written twice (once in workflow YAML and once elsewhere). (3) **Completeness check, both readings**: proves on every push that no test was lost or run twice (FR-013, FR-014). Under Reading B there is no partition; durability rests on the completeness check and the per-item ceiling (FR-020). Alternative stated fairly: a hard-coded file list per shard inline in `test.yml` is fewer files on day one, but nothing notices when a new test file is added.

| Component | Input | Output | Read by |
|---|---|---|---|
| Timing record | a finished hosted run's timing artifact | per node id: setup, call and teardown duration, outcome | partition; evidence file; ledger time-saved field |
| Partition (Reading A) | non-importing inventory of `testpaths` files matching `python_files`, minus the exclusion source (FR-015); frozen timing record; ledger | per shard and per approved lane: a list of whole files | each shard; completeness check |
| Completeness check | the inputs listed in FR-013 | pass or fail, naming missing, duplicated or unledgered files and ids | the workflow (fails the run) |

### Requirements
<!-- Source: Base (original, modified) - heading added by the merge-executor so the requirement list is not nested under Components (Change #6 deviation, see merge-log) -->

<!-- Source: Base (original, modified) - Change #7 -->
- **FR-001, target evaluation:** Report the Reading A and Reading B ratios separately; do not choose the owner's interpretation.
  Check: the evidence contains B/L and B/J, or marks the unavailable reading NOT DEMONSTRATED, never PASS by substitution.
<!-- Source: Variant B, FR-002 (with Variant A, FR-003) - merged per Change #8 -->
- **FR-002, comparable profiling:** Measure job setup, collection/startup, execution and teardown on GitHub runners before optimization, and split the time before the first result by source: Python import time, parametrize generation, conftest work and xdist worker start (methods: `-X importtime` with `--collect-only`, and `--noconftest`; the methods themselves still need validation), for the whole suite and for `tests/hooks/test_launch_level_guard.py`.
  Check: baseline metadata, test timers, complete outcomes and run links exist, plus one table row per collection cost source with its seconds from a hosted run; a developer-machine result cannot satisfy this requirement.
<!-- Source: Base (original, modified) - Change #7 -->
- **FR-003, distinct experiments:** Try exactly 10 strategies on different primary test batches, recording unfavorable results as well as wins.
  Check: each portfolio entry has a distinct saved node-identifier manifest, a before/after result, risk and retain/reject decision.
<!-- Source: Base (original, modified) - Change #7 -->
- **FR-004, retained-test protection:** Preserve each retained behavior's positive, negative, boundary and failure cases, not merely a similar item count.
  Check: unchanged items reconcile exactly; rewritten or merged items have an old-to-new assertion map and checked failure sensitivity.
<!-- Source: Base (original, modified) - Change #13, Change #7 -->
- **FR-005, exhaustive accounting:** Account for every dropped, merged, moved, newly skipped or newly deselected test or check.
  Check: the manifest comparison has no unexplained disappearance or outcome change and all authorized differences link to the ledger. FR-013 enforces this on every run.
<!-- Source: debate round3-A.md, INV-017 (accepted in round3-B.md) - merged per Change #9; label per Change #7; modified - review fix M2 -->
- **FR-006, shard completeness:** Any Reading A matrix must assign every retained parallel-safe item and propagate every required result. The partition never emits an empty shard or lane: the shard count is capped at the number of files, and a lane left empty by a drop is removed in the same change (pytest exits with code 5, no tests collected, on an empty selection; `_pytest/main.py` line 392 in the local cache). NFR-010 enforces this on every run: an empty shard fails its own job, the aggregators turn red, and an empty expected shard list is rejected before the matrix launches.
  Check: union equals the expected item set, intersections show no unintended duplicates, and missing or failed shards cannot yield success; a dry run with a shard count larger than the file count produces no empty shard.
<!-- Source: Base (original, modified) - Change #15, Change #7 -->
- **FR-007, serial mutation lane:** Preserve serial execution of `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/cli/test_verify_sync_hooks.py` outside all parallel workers. FR-015 keeps it out of every parallel selection.
  Check: its own collected identifiers and outcomes reconcile, no concurrent reader shares its checkout, and the workflow reports its failures.
<!-- Source: Base (original, modified) - Change #10 (debate X-006 tie text), Change #7 -->
- **FR-008, benchmark integrity:** Changes to the large-command timing tests must retain the large-input behavior, timing assertion and slow negative control.
  Check: real cases pass, a deliberately over-limit implementation fails, and any reduced sampling has an approved loss-of-sensitivity entry; the real benchmark's own rejection path (its worst-call assertion, guard file lines 1321-1322) is exercised separately from the slow control (lines 1354-1359), because the control spins to a fixed 2x the limit after one guard run and does not depend on the run count; a sampling cut is a `reduce` ledger entry with owner approval.
<!-- Source: Variant A, Section 5 S-06 (swarm exclusion scope) - merged per Change #11; Base (original, modified) - review fix M6 -->
- **FR-009, duplicate execution:** Remove swarm duplication only for node identifiers the swarm marker lanes actually collect (the lanes run only `tests/swarm/`, `test.yml` line 80). Marked tests outside `tests/swarm/` (36 `imm` or `inv` marks in four `tests/pr_submit/` files, for example `tests/pr_submit/test_auggie_fallback.py:55`) are not duplicates and stay in the per-push test job. A global `imm`/`inv` marker exclusion is not allowed.
  Check: uncovered, multiply marked and unmarked cases are explicitly handled; because the lanes install `.[dev]` without xdist (`test.yml` line 72) and run without `-n` (line 80), equal outcomes per node id are shown, not assumed, before any duplicate is removed; moving them cannot silently disable a required pull-request gate.
<!-- Source: Base (original, modified) - Change #12, Change #7 -->
- **FR-010, tiered execution:** Any merge-only or nightly move must define its trigger, owner, failure response and retained early-feedback protection. Later lanes also satisfy FR-017.
  Check: destination run evidence proves moved cases actually execute; Reading A and Reading B reports identify their removal from the target job.
<!-- Source: Base (original, modified) - Change #7 -->
- **FR-011, regression verification:** Preserve local entry points and complete `make test`, `make lint` and `make verify-sync` before final acceptance.
  Check: later implementation evidence records successful command results, with the serial hook lane counted separately rather than omitted.
<!-- Source: Base (original, modified) - Change #7 -->
- **FR-012, combined-candidate proof:** Re-measure the selected combination rather than adding isolated experiment savings.
  Check: final hosted-runner links demonstrate the selected reading's target and complete retained-test reconciliation on the final candidate.
<!-- Source: debate round3-B.md, INV-019 (with round3-A.md and round3-C.md amendments; Variant A FR-006, C-007) - merged per Change #13; modified - review fixes B1, B2, M1, M4 (round3-C.md INV-019 later-trigger sentence); modified - review fixes N1, M-N1, M-N2, M-N3 (fix cycle 2) -->
- **FR-013, completeness check without a second collection:** On every push and pull request, under both readings, a check reads only: (1) the committed partition or lane table (which also lists the swarm lanes) and a file listing of `testpaths` matching `python_files` (`pyproject.toml` lines 108-109), made without importing, minus the exclusion source (FR-015); (2) the collected and deselected node ids each test job records in-process during its ordinary collection (deselected ids through a `pytest_deselected` hook), recorded explicitly rather than inferred from an executed-test report; (3) the collected node ids recorded under (2) by every per-push test job (the one big job or each shard, and the swarm lanes), read together in one comparison so that a node id collected by two per-push lanes is visible; the swarm lanes write no such record today (`test.yml` line 80 has no report option), so each gets the same recording step, and its cost counts in that lane's time; (4) the machine-readable ledger (FR-014), including the approved destination of each moved id. It fails when a test file is in no lane or in two (a file may sit in the big job and a swarm lane only when ledger rows account for the overlap at node level), when a deselected id that the lane's own marker expression, listed in the lane table, does not account for has no ledger row, when a node id runs in two per-push lanes without a ledger row, or when a ledger row names a destination lane that runs on the current event and that lane did not collect the id. For a destination on a later trigger (merge-only or scheduled lane), the per-push comparison checks the ledger rows against the approved assignment (the lane table's list for that lane) only; the lane's actual execution is proved by its destination run evidence (FR-017) at acceptance and on the lane's own trigger, not by an invented destination run for every pull request. It never runs a whole-suite `--collect-only`. The check lands in the same change as one ledger row, action `keep` (a deliberately retained overlap, with the reason and approver), for every node id that the big job and a swarm lane both collect today, or after S-05 has removed those ids from the big job (their rows then being `move`); baseline runs record ids but do not evaluate the check.
  Placement, Reading A: part (1) runs in the step that builds the shard lists, before any shard starts; part (2) runs as the last step of each shard and counts in that shard's time; part (3) runs in "Test Summary", or in a "Test on Python 3.10" gate job that also needs the swarm lanes, outside L and inside W.
  Placement, Reading B: parts (1) and (2) run as the last step of the one job and count in J; only part (3), a report comparison that runs no tests and no collection, runs in "Test Summary", outside J and inside W.
  The check-cost budget for each in-job step is fixed before candidate timing results; this specification proposes at most 10 s (its own number, not sourced; the owner may change it, D13). The recording hook and flags also run in the baseline runs, or are measured with and without, so their cost is not hidden in the after time. The transfer (upload and download of the records) and the checkout the reading job needs are measured too and charged to their actual jobs and to W.
  Check: in every final run each in-job check step's time is recorded and within the fixed budget; the transfer and checkout times are recorded per job and included in W; no per-push job runs a whole-suite collection; the baseline runs carry the same recording hook and flags; dry runs (one file removed from every lane, one file in two lanes without node-level ledger rows, one identifier collected by two per-push lanes without a ledger row, for example the big job and a swarm lane, one unledgered explicit `--deselect`, one ledger destination that runs on the current event and does not collect its id, one ledger row for a later-trigger lane that differs from the approved assignment (the lane table's list for that lane), one withheld current-run report, including a swarm lane's) each fail the required result; each later-trigger lane's destination run evidence (FR-017) exists at acceptance and for each run on its own trigger; the change that lands the check carries one `keep` row (or, after S-05, one `move` row) for every node id that the big job and a swarm lane both collect, and its first run passes; baseline runs carry the recording but report no check verdict.
<!-- Source: debate round3-A.md, INV-010 (with round3-B.md one-source amendment) - merged per Change #14; modified - review fix M3 -->
- **FR-014, ledger as machine input:** The ledger (section 7) is one machine-readable file that is also the human table, with no second copy; one row per node id or file, with action and destination. FR-013 reads it, and any new ignore not in the exclusion source (FR-015), any deselected id that the lane's own marker expression (listed in the lane table) does not account for, or unassigned file, without a matching row fails the check. The acceptance-time comparison against the frozen baseline node-id list (FR-005, section 6) stays. A test file or function deleted in a later ordinary pull request is outside this per-push check; that risk is held by that pull request's reviewer (decision D14 records the alternative).
  Check: a dry run adding one `--deselect` with no ledger row fails; the same with a row passes.
<!-- Source: debate round3-A.md, INV-015 (check from round3-C.md, hook alternative from round3-B.md) - merged per Change #15; modified - review fix M5 -->
- **FR-015, one exclusion source that also binds explicit paths:** Paths that must never run in a parallel or shared run (today `tests/cli/test_verify_sync_hooks.py`, plus the `collect_ignore` entries of `tests/conftest.py`, lines 16-18) are listed in one place. Every command that passes explicit files or node ids to pytest for a parallel or shared selection (shard lists under Reading A; tier or lane lists under either reading) builds its list with those paths removed, because pytest does not apply `--ignore` or `collect_ignore` to paths named on the command line (in the local-cache pytest, `_pytest/main.py` lines 584-586 call the ignore hook only for paths that are not initial command-line paths; the CI pytest version is not pinned, so the exact CI behaviour is UNVERIFIED). The one legitimate exception is the isolated serial step, which names the serial file explicitly (`test.yml` line 142). As a second, mechanical guard, `tests/cli/test_verify_sync_hooks.py` fails at import with a named message when it is loaded inside an xdist worker (the `PYTEST_XDIST_WORKER` environment variable is set), before any hook file is touched; it executes only in its isolated serial step with no concurrent reader of that checkout. An ignore-collection hook over the committed partition (keeping recursion from `tests/`) may replace the filtered lists only after it proves equivalent exclusion, import-boundary and timing behaviour with the CI-resolved pytest version.
  Check: for both readings, poisoned file and identifier inputs containing the serial file are rejected before parallel launch; optional excluded files (`sprint/test_property_based.py`) remain uncollected; a separate, deliberately bypassed worker import of the serial file fails with the named message before mutation, and `git status` shows no change under `src/superclaude/hooks/` or `.claude/hooks/`; the legitimate serial step keeps its identifiers and outcomes, with source and mirrors unchanged after failure cleanup.
<!-- Source: debate round3-C.md, FR stable identities before pruning (INV-016) - merged per Change #16 -->
- **FR-016, stable identities before pruning:** Freeze the baseline manifest and replace positional grid identifiers (loop-index ids in `tests/hooks/test_launch_level_guard.py` at lines 2573, 3025 and 3357) with stable case keys in a separate behaviour-preserving change; generate a complete one-to-one old-to-new map from parameter values plus stable occurrence keys where equal rows repeat, reject unmatched or colliding mappings, and remap or invalidate timing data before pruning. The prune change follows.
  Check: the identity-only change preserves parameter values, assertions, outcomes and multiplicity, and its machine-made map has no unmatched or colliding ids; the later prune's missing identifiers equal exactly its approved ledger entries under either reading.
<!-- Source: debate round3-A.md, INV-007 (round3-B.md simplest form, round3-C.md check) - merged per Change #12 -->
- **FR-017, later-lane branch coverage:** Every approved later lane names its tested branch, trigger, responsible person and failure response. A merge-only lane triggers on push to `integration` (and `master`, `staging`, as `test.yml` lines 4-5 do); the simplest form is a job in `test.yml` with `if: github.event_name == 'push'`, which is never in the `needs` of a per-push aggregator (NFR-010), but no particular workflow-file layout is required. A cron schedule alone is not allowed, because GitHub runs scheduled workflows on the latest commit of the default branch (`master` per the project's branch structure; not read from `origin/HEAD`, UNVERIFIED), not on `integration`; a scheduled run, if added, checks out `integration` explicitly and records the commit it tested.
  Check: after a merge to `integration`, the lane has a run on that commit, linked in the evidence file and containing the moved identifiers; the later-lane result stays visible and owned even though it is absent from the pull-request summary.
<!-- Source: debate round3-B.md, INV-027 (A's FR-016 with B's and round3-C.md amendments; Variant A Section 5 arithmetic; Variant B's R10, not merged R10) - merged per Change #17; id prefix - review fix M8 -->
- **FR-018, budget-closing gate:** After the baseline profile (FR-002), before any retained change lands, and again after the isolated trials, the evidence file holds a budget table from measured numbers only: required per-push work removal R = measured total worker-seconds minus workers x (B/5 minus measured setup minus measured collection and worker start); the measured ceiling of each strategy on its batch and on any further files it applies to; the gap R minus the sum of ceilings; and the remainder files ranked by measured cost with the cumulative share of R they hold. Savings are counted once: repeated setup, overlapping strategy effects and different execution loads are not added twice, and demonstrated savings are kept apart from optimistic ceilings. The ten strategy trials are required under both readings and are never by themselves the delivery plan.
  Reading B: if the gap is positive, the owner is shown the table and work on remainder files starts only after the owner picks one route, quoted in the evidence file: (a) apply an already-tested mechanism to named remainder files (recorded per file, not an eleventh strategy); (b) ledgered moves or drops under section 7 and the owner's D2 boundary, or an explicitly approved collection-strategy replacement (section 5); (c) stop and report Reading B NOT DEMONSTRATED with the numbers. No route credits test work moved to another per-push runner as a single-job saving.
  Reading A: the same table is computed for L at the chosen shard count; a positive gap is closed by the shard count (FR-023) and the large-item strategies, not by drops.
  Orientation only (seed log-timestamp estimates, UNVERIFIED): R is about 3,130 - 460 = 2,670 worker-seconds against about 2,000 in the ten slowest files, so under Reading B the gap is at least about 670 even if all ten were removed (about 412 s, about 2.96x).
  Check: the table exists with measured inputs and run links at both points; under Reading B with a positive gap, the owner's quoted route predates any change to remainder files; only final full-candidate hosted runs that satisfy the selected reading can produce PASS.
<!-- Source: Variant A, FR-010 and D5 (with Variant B FR-011 and R3; scoring A-006; invariant-probe INV-009, INV-021) - merged per Change #18 -->
- **FR-019, stable check names and workflow identity:** "Test on Python 3.10" keeps reporting one final pass or fail result per run, and "Test Summary" still depends on all per-push test work. Under Reading A, shards get their own names and a gate job carrying the old name aggregates them under NFR-010; under Reading B the name stays on the single test job. A rename instead changes, in the same pull request, `tests/identity/conftest.py` (line 18, `CHECKS`), `tests/identity/test_staging_parity.py` (lines 292 and 334), `docs/developer-guide/branch-protection.md` (line 138, which compares the job names of the `Tests` workflow for equality with the latest merged pull request; six names today) and the live ruleset (UNVERIFIED; `.github/rulesets` holds no required-check entries). Any new or split workflow keeps every branch role in `on.push.branches` and `on.pull_request.branches` (`tests/identity/test_github_files_and_floors.py` lines 30-66) and a top-level `name` (`tests/identity/conftest.py` lines 48-57); that test lists only three workflows, so a new workflow file's branch lists are not checked automatically and need review.
  Check: the pull request's `Tests` job-name list still contains "Test on Python 3.10" and "Test Summary"; `tests/identity/` passes; the branch-protection job-name comparison passes or its one expected change (the first change that adds jobs) is approved; the live required-check rules are verified before merge protection is claimed preserved.
<!-- Source: Variant B, FR-009 (per-item ceiling) - merged per Change #19 -->
- **FR-020, per-item ceiling:** No single test item in the measured job, or in any shard under Reading A, runs longer than a ceiling derived from the target after subtracting measured setup and collection overhead; the derivation is fixed before candidate runs (decision D15). A long item is a scheduling limit measured against that ceiling, not a predetermined floor that forces a rewrite.
  Check: the after `--durations` artifact has no item above the recorded ceiling.
<!-- Source: Variant A, FR-014 (check from Variant B, FR-012) - merged per Change #20 -->
- **FR-021, local reproduction:** `make test` (today `uv run pytest`, no xdist, `Makefile` line 15) still runs the full kept suite. Under Reading A a developer can rerun one shard, and under either reading one approved tier lane, with one documented command named in `docs/developer-guide/test-suite-and-ci.md`.
  Check: the documented command collects the same node ids as the CI shard or lane; `make test` collects the same node ids as the union of all CI lanes plus the serial file, minus `paid_real` skips.
<!-- Source: Variant A, Section 3 FR-004, FR-005 and extension points - merged per Change #6 -->
- **FR-022, partition and new-file placement (Reading A only):** Shard and lane membership is computed from the frozen timing record in one place; a test file with no timing data is still run on every push and placed by a stated default (for example the mean duration); stale timing data may unbalance shards but never omits a test.
  Check: a dry run of the partition step with one throwaway new test file places it in exactly one shard; a run with a deliberately stale timing file still passes FR-013; a reviewer can name the one file that decides where a given test runs.
<!-- Source: debate round3-A.md, INV-024 (round3-B.md amendment, round3-C.md no-infeasibility clause) - merged per Change #21 -->
- **FR-023, evidence-led shard search (Reading A):** S-02 chooses the shard count from measured data. K_pred is the smallest count whose predicted L, from FR-002 totals plus per-shard setup and collection measured at each count tried (not assumed to be 90 s, because file-level selection changes it), is at most 0.9 x B/5 (0.9 is this specification's number, not sourced; the owner may change it, D13). The search tries K_pred - 2, K_pred and K_pred + 2 with valid nonempty assignments, capped by the concurrency limit recorded under NFR-005. Reading A is reported NOT DEMONSTRATED only if the largest count tried gains less than the run-to-run spread over the next smaller one, or a recorded concurrency cap or indivisible item stops the search; a truncated search never claims infeasibility. Reading B receives no target credit from this search.
  Check: the K_pred arithmetic, the measured collection for each count tried and at least one count above K_pred (or the recorded reason it was unavailable) appear in the evidence file.

## 4. Non-Functional Requirements
<!-- Source: Base (original, modified) - Changes #7, #22 to #32 -->
<!-- Source: Base (original, modified) - Change #7 -->
- **NFR-001, honest uncertainty:** Label unmeasured gains UNVERIFIED and separate observed job time from aggregate test-work estimates.
  Check: every reported number has a source, calculation or run link; projections cannot satisfy either reading's target.
<!-- Source: debate round3-A.md, INV-025 (with round3-C.md additions; Variant B Section 6 comparable-baseline rule) - merged per Change #22 -->
- **NFR-002, repeatability:** Before candidate results, fix matched baseline and final sample counts (proposed: at least 3 runs of the unchanged workflow on one fixed commit, the branch point, and the same number of final runs; decision D5), the summary statistic (proposed: median, with spread), exclusions and a finite extension rule. L stays the maximum over shards; its upward bias is conservative and is not corrected. The verdict states the margin (B/5 minus the median L or J) and the spread of the final and baseline values; if the margin is smaller than the larger spread, the verdict is BORDERLINE, and a run extension fixed with this rule before any result (for example 3 more final runs) decides it; if the extension cannot resolve it, the verdict is NOT DEMONSTRATED. The same rule applies to J under Reading B.
  Check: raw samples, median, spread, margin, classification, reruns, exclusions and all extension runs are disclosed; neither reading passes from a cherry-picked fast run or a favourable historical baseline.
<!-- Source: Variant B, NFR-001 and NFR-002 (with Variant A, NFR-002) - merged per Change #23 -->
- **NFR-003, flakiness:** Do not introduce unexplained intermittent failures or relax timing limits merely because workers contend. No `--reruns`, retry plugin or `continue-on-error` is added to make a job pass. The known timing-sensitive tests are `test_speed_large_commands` (guard file; worst observed CI maximum 1,166 ms against its 3.5 s limit, lines 1033-1045), `tests/audit/test_wiring_gate.py::test_50_file_under_5_seconds` and `tests/pipeline/test_gate_performance.py`. Proposed flake bar: 5 consecutive green runs of the final configuration (this specification's number, not sourced; decision D9).
  Check: identical retained inputs pass repeated runs under the final scheduling load; the workflow diff contains no rerun, retry or `continue-on-error`; failures remain visible without automatic retry masking.
<!-- Source: Base (original, modified) - Change #7 -->
- **NFR-004, isolation:** Keep temporary homes, files, ports, processes and model-data state independent; retain the shared pollution safeguards.
  Check: shuffled placement and concurrent safe batches leave the checkout and user state unchanged, including after failed tests.
<!-- Source: Base (original, modified) - Change #24 (scoring A-007), Change #7 -->
- **NFR-005, runner capacity:** Record actual CPU and memory, worker counts, matrix concurrency and queue delay instead of assuming runner capacity. Runner labels prove neither public visibility, free billing nor unrestricted capacity; runner class, authorization, resources and queueing are recorded per run. The 4 vCPU and 16 GB figures for standard runners come from research and are UNVERIFIED (no GitHub runner page was read).
  Check: Reading A documents runner availability and saturation; Reading B stays on the baseline class without uncredited resource expansion.
<!-- Source: Base (original, modified) - Change #25 (factual correction; Variant B NFR-005 order, Variant A NFR-001 script preference), Change #7 -->
- **NFR-006, dependency discipline:** No new development dependency without updating `/home/coder/workspaces/worktrees/IronClaude/issue-1420/uv.lock` and `/home/coder/workspaces/worktrees/IronClaude/issue-1420/scripts/dependency_baseline.txt`. Preference order: no new package, then a workflow-only install, then the `dev` extra with both files updated; a small repository script is preferred over a new plugin when both do the job. A workflow-only tool gets a pinned range, as the existing `"pytest-xdist>=3.5,<4"` line does (`test.yml` line 29), and its resolved version is recorded from the `uv pip list` output the install step already prints (line 30). `make verify-deps` checks a separate environment resolved from `uv.lock` (`test.yml` lines 116-123), so its pass is not evidence about workflow-only installs.
  Check: dependency verification passes for the `dev` extra; each workflow-only tool is declared with its reproducibility impact, pinned range and recorded resolved version, matched across paired runs.
<!-- Source: Base (original, modified) - Change #26 (Variant A FR-008, Variant B NFR-004), Change #7 -->
- **NFR-007, mirror correctness:** Materialize and verify mirrors before any consuming test; do not cache stale mirrors to claim setup savings.
  Check: mirror checks pass from a fresh checkout under Reading A shards and the Reading B single job. Every test-running job or shard in the changed workflow runs `make sync-dev` before pytest (89 test files read the `.claude/` mirrors).
<!-- Source: Base (original, modified) - Change #7 -->
- **NFR-008, safe execution:** Preserve paid-test opt-in rules and optional-dependency exclusions, and keep experiments offline where their fixtures promise it.
  Check: before/after skip reasons match unless approved, with no real credentials, external writes or real model calls introduced.
<!-- Source: Base (original, modified) - Change #27 (round3-A.md INV-022), Change #7 -->
- **NFR-009, maintainability:** Prefer existing tools or explicit file lists over a new scheduling service; selection must handle new tests safely.
  Check: absent or stale duration data cannot omit tests; new or renamed cases get execution and visible assignment under either reading; stale timing data is handled by the committed record's documented regeneration command, never by an automatic cross-run refresh.
<!-- Source: debate round3-B.md, INV-006 (A's NFR-010a plus B's static assertion and empty-list case, with round3-C.md amendments) - merged per Change #28 -->
- **NFR-010, fail-closed result propagation:** Every job that turns other jobs' results into one required result ("Test Summary" under both readings; "Test on Python 3.10" when it is a gate job under Reading A) runs with `if: always()` and fails unless every job it needs reports exactly `success`; `failure`, `cancelled` and `skipped` all fail it. "Test Summary" needs every per-push job (every shard or the one job, any job that builds shard lists, both swarm lanes, `lint` with its serial hook step, `doctor-check`), directly or through a gate that follows the same rule. A job designed to be absent on some events (for example a merge-only lane) is never in the `needs` of a per-push aggregator; it has an explicit event policy instead of a blanket skipped-result exemption. A matrix's combined result is not proof that every expected shard existed: the gate also requires one complete current-run report (identified by commit, run attempt and shard) for each expected test execution, and an empty expected shard list is rejected before the matrix launches. A test in the existing workflow-parsing test file (`tests/identity/test_github_files_and_floors.py`, which already loads `test.yml` with `yaml.safe_load` at line 62) asserts these properties for every aggregator job in `test.yml`. Today `test.yml` line 199 rejects only `failure` and `cancelled`; the hole is latent because none of the four needed jobs has an `if`, and GitHub reports a job skipped by a condition as success.
  Check: the static assertion passes on the changed workflow and fails on a copy with `skipped` removed from the condition; on a throwaway branch started through the coordinator, each induced case turns the affected required checks red, with run links in the evidence file. Reading A cases: one shard fails; one shard is cancelled; the list-building job fails; the list-building job emits an empty list; one shard report is missing or incomplete; one needed job is skipped by an `if`. Reading B cases: one needed job is cancelled; one needed job is skipped by an `if`; "Test Summary" turns red for every required dependency failure, while "Test on Python 3.10" (the single test job itself) turns red only for its own failure. A cancelled run is never counted as a passing measurement.
<!-- Source: debate round3-B.md, INV-004 (A's NFR-004a amended, with round3-C.md guard) - merged per Change #29 -->
- **NFR-011, placement regression screening:** Every red result of a kept test in any run of the experiment window (baseline, trials, shard-count search, final runs) is logged with its run link and is either explained (a real regression fixed, or a named infrastructure failure) or blocks acceptance as a flake. Outcomes and cleanup for the same candidate are compared per node id under at least two declared placements: under Reading A the shard-count search supplies them; under Reading B one correctness run uses a different worker count. A placement-varied run is a correctness run; it enters a final timing sample only if it has exactly that arm's declared resources, placement and inputs. Process-local state exists today (the module global `_SPD_ROWS`, guard file line 1060; `sys.modules["worktree_cleanup"]`, `tests/worktree_cleanup/conftest.py` line 29). The report states the detection power: 5 green runs miss a test that fails 10 percent of the time with probability 0.9^5, about 59 percent; rarer flakes stay a documented risk held by the owner (D9).
  Check: the flake log has zero unexplained red results; placement-varied runs are equal per node id, including failure cleanup; the final timing arm keeps fixed resources and placement.
<!-- Source: Variant B, NFR-008 (with Variant A, FR-009 and NFR-007) - merged per Change #30 -->
- **NFR-012, failure signal and early stop:** `--maxfail=3` early stop and `--tb=short` failure output stay available within each job or shard, or their replacement is recorded. A failure in any shard or lane names the failing test and its shard or lane in the job log, with its traceback, without downloading artifacts.
  Check: a deliberately failing test on a throwaway branch, started through the coordinator, shows its name, shard or lane and traceback in the job log, and the early stop is visible.
<!-- Source: debate round3-A.md, INV-022 (revised NFR-006, accepted in round3-B.md, with round3-C.md fingerprint list) - merged per Change #27 -->
- **NFR-013, frozen comparisons:** The timing record is a file committed to the repository, regenerated by one documented command from a run's timing artifact and landed by an ordinary pull request; it is never fetched across runs at run time, so no cross-run token or fork access is needed. From the first baseline run to the last final run it is frozen. Every measured run records the fingerprints (hashes) of the test tree, timing record, assignment algorithm, resulting assignment and resolved tools, and all runs within one comparison arm share them. No automatic refresh or unrelated suite change may occur within an arm; differences between arms are only declared experimental changes (a shard-count trial may change the count, not its timing input or membership between repeat samples), and a new matched baseline is required after unrelated changes.
  Check: fingerprints are listed per run and identical across the repeated final samples; shard-count trials share the frozen timing input; any regenerated timing input starts a new declared comparison rather than joining the old sample set.
<!-- Source: debate round3-A.md, INV-026 (with round3-B.md and round3-C.md amendments) - merged per Change #31 -->
- **NFR-014, separate feedback-time claims:** Under both readings, publish L or J, W, submission-to-required-results time, queue delay, each sibling job's duration and total runner work, all from the same baseline and final runs (no extra baseline runs). Report a fivefold verdict (PASS, FAIL or NOT DEMONSTRATED) for each comparable measure separately, W against one fifth of the same measure on the baseline runs, and name the job or queue that bounds W. W does not replace the L or J verdict; whether W is also an acceptance target is part of the owner's D1 question.
  Check: each final run has three verdict lines (L or J, W, and the bounding job); a passing L or J with a failing W is labelled a test-job speedup, not fivefold faster developer feedback; later-trigger lanes are reported separately from per-event waiting.
<!-- Source: Variant B, Section 5 ordering principle and NFR-006 (with Variant A, NFR-008) - merged per Change #32 -->
- **NFR-015, landing order and separable changes:** Isolated trials (FR-003) may all run against the same baseline in any order. Retained changes land waste removal first and restructuring last: retained simplifications such as duplicate removal (S-05), the benchmark (S-03), grids (S-04) and a collection replacement, if one is swapped in, land before final matrix balancing under Reading A, because a matrix balanced against durations those changes are about to alter is balanced twice; the one-flag S-01 change needs no ordering. This order requires no coverage reduction. Each retained strategy lands as its own change with its own before/after runs and can be reverted alone; no change mixes a test cut with a CI restructure.
  Check: each strategy row links its own change and runs; the landing sequence and any deviation are recorded.

## 5. Strategy Portfolio
<!-- Source: Base (original, modified) - Changes #33, #34, #35, #10, #11, #16, #21 -->
Exactly 10 strategies follow. Their primary batches must be disjoint at saved test-identifier level.
A strategy may be rejected after a real trial; rejection still needs measured results and a reason.
Effects on unmodified tests and the final combined suite are validation, not additional strategies.
Expected savings are hypotheses expressed as measurable differences, not promised speedups.

<!-- Source: debate round2-A/B/C swap rule (invariant-probe INV-028; scoring X-007), Variant A batch table and combination arithmetic - merged per Change #33 -->
If FR-002 profiling shows a large, separable collection cost, a collection strategy replaces one of the ten entries with its own disjoint batch; the portfolio stays at exactly ten real trials and never gains an eleventh. A trial that cannot run safely stays blocked and is recorded as not yet tested; it is never counted among the ten tested strategies until it has a real bounded trial. A test is counted once even if it would fit two batches.

Orientation only (log-timestamp estimates of run 50974996309 from the seed, not timers; the primary batches are the saved manifests below):

| File or group | Approx. worker-seconds | Strategy |
|---|---|---|
| `test_launch_level_guard.py`, four speed cases | about 402 | S-03 |
| `test_launch_level_guard.py`, rest | about 142 | S-04 |
| `test_closeout_protocol.py` | 264 | S-01 |
| `test_ccsession_tag.py` | 238 | S-02 |
| `test_launch_level_pre_push.py`, `test_release_protocol.py`, `test_issue_orca_worktree.py` | 228 + 107 + 90 = 425 | S-08 |
| `test_ccsession_tiers.py` | 176 | S-10 |
| `test_release_testing_record.py` | 157 | S-06 |
| `test_release_testing_file_tests.py` | 105 | S-07 |
| `test_shadow_exit_script.py` | 91 | S-09 |
| ten slowest files, total | 2,000 | |
| remainder (about 996 files, including `tests/swarm/`) | about 3,130 - 2,000 = 1,130, about 282 s on 4 workers | S-05 (`tests/swarm/`), S-01 and S-02 added files, FR-018 routes |

### S-01, share uneven work between workers
<!-- Source: Base (original, modified) - Change #34 (Batch replaced, Risk appended; Variants A and B multi-file manifests) -->
- Batch: `tests/skills/test_closeout_protocol.py` plus a saved set of remainder files (outside the ten slowest files, outside `tests/swarm/` and never the serial hook file), chosen from the FR-002 profile and saved before the trial; disjoint from every other strategy's manifest. Whole-suite effects are recorded as validation, not as the batch result.
- Mechanism: compare the current scheduler with xdist `--dist worksteal` on identical items and worker capacity.
- Expected saving: UNVERIFIED; current tail time minus candidate tail time, with no assumed reduction in total test work.
- Basis: seed reports about 264 worker-seconds for this file; research describes stealing pending items, not eliminating collection.
- Fair alternative: keep the current scheduler if its balance is already good; changing a flag without a measured benefit is unnecessary.
- Risk: different execution order exposes shared state; repeated fixtures and timing-sensitive checks can erase the gain; work-stealing splits a file's items across workers, so module-scoped fixtures repeat per worker.
- Measure: hosted batch elapsed time, last-worker tail, outcomes and setup/call/teardown timers.
- Reading A: may improve balance inside shards. Reading B: eligible in-job saving, but cannot by itself prove the full target.

### S-02, assign timed work across parallel jobs
<!-- Source: Base (original, modified) - Change #34 (Batch, Mechanism, Fair alternative replaced), Change #21 (Measure appended) -->
- Batch: `tests/unit/test_ccsession_tag.py` plus a different saved set of remainder files under the same rules, disjoint from S-01's and from all other manifests. Whole-suite effects are recorded as validation, not as the batch result.
- Mechanism: trial a job matrix whose shards receive whole files through explicit file lists built from the recorded durations and filtered through the exclusion source (FR-015); a file is never split across shards by node-id slices.
- Expected saving: UNVERIFIED; baseline batch time minus longest shard time, including repeated setup and collection.
- Basis: seed reports about 238 worker-seconds; ideal execution is work divided by total workers, with long items and overhead added.
- Fair alternative: full-suite collection with deselection (for example `pytest-split`) is simpler, but each shard then collects the whole suite; an ignore-collection hook over the committed partition is allowed only under FR-015's equivalence condition.
- Risk: stale timings, new tests, empty shards, matrix-axis multiplication, startup overhead and queue saturation.
- Measure: assignment completeness, longest shard, queue delay, aggregate runner time and actual per-shard collection. Choose shard counts by FR-023.
- Reading A: direct target candidate. Reading B: diagnostic only, with no target credit for parallel jobs.

### S-03, make the long benchmark cheaper without falsifying it
<!-- Source: Base (original, modified) - Change #10 (Basis replaced; Measure and Risk appended; debate X-006 tie text, Variant B S-03) -->
- Batch: the four `test_speed_large_commands` cases and their slow controls in `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_guard.py`.
- Mechanism: separate behavior checks from repeated timing samples, and trial independently schedulable sample groups or an approved sampling reduction.
- Expected saving: UNVERIFIED; measure old repeated-call work minus new work and report any new startup cost.
- Basis: the seed estimates roughly 402 s for the four cases (log timestamps). The code makes 1 untimed warm-up plus `runs` timed runs per case (guard file lines 1089-1096), 404 runs in all; the file comment states 0.5 to 0.9 s per 64 KB run and "about 4 minutes" for the four cases (lines 1030-1031); the worst observed CI maximum was 1,166 ms against the 3.5 s limit (lines 1033-1045). The cause of the 402 s figure is unresolved, and no requirement depends on it.
- Fair alternative: retain full sampling in a dedicated benchmark lane; that is a move requiring approval, not equivalent coverage in the fast job.
- Risk: shorter sampling misses rare slow calls; splitting samples can hide the worst call or lose module-local report rows; `LARGE_RUNS = SPD_RUNS` (line 1032) ties the large cases' count to the shared count that feeds the other speed cases and the ratio loop (lines 1197-1275); a targeted reduction changes only the large cases' sampling.
- Measure: total samples, maximum call time, preserved input shapes and rejection of the deliberately slow control; merge worker-local evidence explicitly; fresh per-case setup/call/teardown timers with the warm-up counted; the `1MB-big` case measured on its own; the slow control (about 4 x 7 s) counted as a fixed cost that this strategy does not remove.
- Reading A: reduces shard tails. Reading B: reduces work only if repetition falls; partitioning unchanged work alone does not save CPU work.

### S-04, reduce collection and redundant grid expansion
<!-- Source: Base (original, modified) - Change #16 (Measure appended) -->
- Batch: non-benchmark items in `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_guard.py`, excluding the speed section.
- Mechanism: compare semantic decision classes with generated parameter grids and trial a smaller, explicitly mapped representative set.
- Expected saving: UNVERIFIED; collection-time reduction plus removed repeated-case execution, measured separately.
- Basis: seed estimates about 4,420 file items and about 544 worker-seconds overall; the benchmark and remaining batch must not double-count these totals.
- Fair alternative: keep the full grid when its interactions are meaningful; fewer items are not automatically equal protection.
- Risk: omitted combinations hide permission, parser or malformed-input regressions; unstable parameter generation breaks assignment consistency.
- Measure: import/parameter generation timing, collected identifiers and a decision-class coverage map with negative and boundary cases. Follow FR-016 before any prune.
- Reading A: lowers each affected shard's collection/work. Reading B: directly lowers both major costs, with a documented coverage trade-off.

### S-05, stop executing the same swarm checks twice
<!-- Source: Base (original, modified) - Change #11 (Mechanism appended; Variant A S-06 scope) -->
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/swarm/`.
- Mechanism: retain the existing marker lanes and remove only the corresponding verified duplicate identifiers from the target job. The exclusion covers only node ids the lanes collect; marked tests outside `tests/swarm/` stay where they are.
- Expected saving: UNVERIFIED; timers of the duplicate items estimate removed work, while job elapsed saving depends on the critical path.
- Basis: workflow directly shows an unfiltered full-suite job and separate `imm` and `inv` selections; exact overlap remains UNVERIFIED.
- Fair alternative: keep duplication if the lanes prove different settings or behavior; registry comments alone are insufficient evidence of equivalence. If S-05 is rejected after its trial, the overlapping node ids keep their `keep` ledger rows (section 7, FR-013).<!-- Source: Base (original, modified) - review fix N1 -->
- Risk: unmarked cases disappear, doubly marked cases still duplicate, or a marker lane ceases to be required.
- Measure: compare actual collected sets and outcomes across all lanes, then the complete workflow's result.
- Reading A and Reading B: eligible duplicate-removal saving only with the same required protection still executing elsewhere.

### S-06, move expensive long-form checks to an explicit later tier
<!-- Source: Base (original) -->
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/skills/test_release_testing_record.py`.
- Mechanism: trial retaining an approved fast behavior subset while moving the measured expensive remainder to merge-only or nightly execution.
- Expected saving: UNVERIFIED; removed fast-lane execution and collection minus retained smoke coverage; total suite work is moved, not eliminated.
- Basis: seed reports about 157 worker-seconds; direct code exercises scratch repositories and fake command tools.
- Fair alternative: keep all cases on pull requests when late failure has serious release or secret-handling consequences.
- Risk: weaker early feedback, missed destination triggers and failures discovered only after merge.
- Measure: fast-lane elapsed change, destination execution evidence, and explicit identification of protections no longer exercised before merge.
- Reading A and Reading B: requires the same owner-approved coverage decision; a tier move is never reported as intrinsically faster test execution.

### S-07, remove low-value repeated assertions
<!-- Source: Base (original) -->
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/skills/test_release_testing_file_tests.py`.
- Mechanism: trial merging or dropping cases only after showing another retained test detects the same failure, or documenting an accepted coverage loss.
- Expected saving: UNVERIFIED; before/after batch timers, bounded by actual removable cases rather than a guessed percentage.
- Basis: seed reports about 105 worker-seconds for the file; it does not prove any particular case is low value.
- Fair alternative: keep a cheap duplicate when its separate failure message or scenario is useful; duplication of wording is not duplication of behavior.
- Risk: different refusal paths, malformed inputs or cleanup failures look similar but protect different behavior.
- Measure: old-to-new assertion mapping, controlled faulty-fixture checks and collection/outcome differences.
- Reading A and Reading B: reduces work only after approval; neither reading justifies unexplained deletion.

### S-08, reuse immutable fixture preparation
<!-- Source: Base (original, modified) - Change #35 (Batch replaced; Basis and Risk appended; Variant B and round2-B/C evidence); Basis first sentence - review fix observation iii -->
- Batch: `tests/skills/test_issue_orca_worktree.py`, `tests/hooks/test_launch_level_pre_push.py` and `tests/skills/test_release_protocol.py` (about 90 + 228 + 107 = 425 worker-seconds, log-timestamp estimates).
- Mechanism: trial preparing immutable repository seed data once, with a private writable copy for every test that changes it.
- Expected saving: UNVERIFIED; repeated initialization cost removed minus copy/reset cost, derived from fixture timing.
- Basis: seed reports about 90 worker-seconds for `test_issue_orca_worktree.py` (the original single-file estimate) and about 90 + 228 + 107 = 425 for the three-file batch; direct fixture code initializes bare and working repositories, commits and fetches per fixture. The pre-push `repo` fixture (lines 387-404) builds a bare remote, a clone, commits and a push per test; the release `scratch` fixture (lines 587-592) calls `_make_repositories()` (line 242), which runs a bare init, a clone and a checkout. Whether time is spent in setup or test bodies is UNVERIFIED until setup timers exist.
- Fair alternative: keep function-scoped initialization if copying is not faster or tests depend on distinct repository histories.
- Risk: shared mutable state, stale hooks, leaked configuration and worker-dependent fixture behavior. The pre-push `reset()` (lines 200-205) restores remote refs only, while cases delete the state directory and alter selector and data files (lines 797-828), so a shared instance plus reset is not isolation; `test_release_protocol.py` chooses stub or real record behaviour from the test name (lines 587-592), so preparation reuse preserves both modes and checks each independently.
- Measure: setup timers, per-case repository independence, failure cleanup and outcomes under changed execution order.
- Reading A: preparation may repeat per worker/shard. Reading B: reduces in-job setup without needing to remove cases.

### S-09, avoid unnecessary import-time test work
<!-- Source: Base (original) -->
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/cli/reflect/test_shadow_exit_script.py`.
- Mechanism: trial lazy, scoped preparation instead of resolving command output at module import, preserving results needed by every consumer.
- Expected saving: UNVERIFIED; import work avoided across collectors minus fixture work added during execution.
- Basis: direct code invokes the command runner at module scope; seed's roughly 91 worker-seconds is file work, not an import-time estimate.
- Fair alternative: retain eager work if every worker needs it and deferral merely shifts the same cost into execution.
- Risk: changed initialization order or shared mutable return values; collection can look faster while the job is unchanged.
- Measure: collection separately from setup/call time and complete batch/job elapsed time; preserve plugin loading.
- Reading A: may avoid repeated imports across collectors. Reading B: counts only a net single-job improvement.

### S-10, synchronize on readiness rather than incidental waiting
<!-- Source: Base (original) -->
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/unit/test_ccsession_tiers.py`.
- Mechanism: trial explicit bounded readiness signals for waits intended only to ensure a stream has started, retaining actual timeout/cooldown tests.
- Expected saving: UNVERIFIED; incidental sleep time replaced by observed readiness time minus synchronization overhead.
- Basis: direct code contains both stream-start sleeps and intentional cooldown waits; seed estimates about 176 worker-seconds for the whole file.
- Fair alternative: keep real elapsed waits when elapsed time is the behavior under test; do not globally shorten sleeps or deadlines.
- Risk: a signal sent too early bypasses the race being tested, or an unbounded wait hangs the job.
- Measure: stream-state assertion, timeout behavior, repeated loaded-run outcomes and before/after batch elapsed time.
- Reading A and Reading B: eligible work reduction while preserving real process and timeout coverage.

## 6. Measurement and Evidence Plan
<!-- Source: Base (original, modified) - Changes #22, #31 -->
### Comparable baseline and candidate
<!-- Source: Base (original, modified) - Change #22 -->
Record commit, workflow revision, event, Python version, resolved packages, runner image, actual resources, workers and cache state for every run.
Use the same runner class, dependency resolutions and instrumentation for each paired before/after comparison.
Changing the test selection is the intended variable only in ledgered experiments; unrelated code changes invalidate a direct speed comparison.
Do not compare a warm candidate with a cold baseline without matched runs and disclosure.
Historical run 50974996309 is context, not a substitute for an instrumented comparable baseline.
Store GitHub run and individual job links with all raw timing and outcome evidence; never invent future links.
<!-- Source: Base (original, modified) - review fix M7 (definition of "evidence file") -->
The **evidence file** is the one record for the issue that holds these links and raw values together with the tables, quoted owner routes and verdicts that other requirements place there (for example FR-017, FR-018, FR-023 and NFR-010).
Record job start/end, every step boundary and time before the first test result.
Distinguish measured collection completion from worker startup and first-test setup, rather than calling their sum collection.
<!-- Source: Variant B, Section 6 comparable-baseline rule (round2-B U-009, C-020; scoring A-001, A-005) - merged per Change #22 -->
The baseline is a set of runs of the unchanged workflow on one fixed commit, started by `workflow_dispatch` (`test.yml` line 8). Hosted runs need an authorized launcher and a recorded publication route for their links; the brief reserves outward pushes for the coordinator, so the implementer does not start runs at will. The three historical runs (16m32s run 49876463915, 19m07s run 49810470205, 20m19s run 50974996309) differ by about 3.8 minutes, so a single run on either side cannot prove 5x; the target is one fifth of the agreed baseline summary (D5). After runs use the same trigger, runner label and number of runs, on the final commit, started close in time to the baseline runs where possible. The runner image version is read from each job's "Set up job" log and recorded. Timing output and completeness recording may themselves cost time, so the baseline uses the same reporting flags and hooks as the after runs, or is measured both with and without. Output flags (`-v` and `--color=yes` on the command line, with `-v` also in `addopts` at `pyproject.toml` line 113) are frozen before the instrumented baseline; changing them is an optional, separately attributed measurement, never one of the ten strategies and never buried in another trial. Per-item durations measured under one load are not transferred to another lane or shard; final configurations are remeasured.

### Test timers and batch trials
<!-- Source: Base (original) -->
Use per-test `--durations` reporting, with `--durations=0` from the supplied research as the intended exhaustive profile.
Preserve node identifiers and setup, call and teardown costs; record reporting thresholds and missing timer entries.
Measure collection independently; test-body timers do not explain import and parameter-generation costs.
A sum of worker-seconds estimates work, not elapsed savings on the critical path.
Save each strategy's exact batch selection before its trial, compare it with its own baseline and record all outcomes.
Trial each strategy in isolation before combined validation; do not credit another batch's change to it.
A strategy that cannot safely meet coverage constraints still needs an actual bounded trial and a rejection record, not a forecast presented as a result.
No timers or experiments were run while writing this specification; all portfolio savings remain UNVERIFIED.

### Collection and outcome reconciliation
<!-- Source: Base (original) -->
Capture the complete collected identifiers and parameter identifiers before and after, including marker selection and exclusion reasons.
Compare both unique sets and execution multiplicities so duplicate removal does not look like coverage removal.
Reconcile passed, failed, skipped, expected-failure, unexpected-pass, deselected and collection-error outcomes separately.
The historical 45,032 collected and 44,876 passed counts come from the seed; they do not establish the other outcome categories.
An interrupted run or early failure is incomplete evidence, not a faster successful suite.
Use assertion maps for renamed, rewritten or merged items; preserve meaningful boundaries rather than forcing the old total count.
Reconcile serial hook tests independently in the lint lane, including prerequisite skips, restoration after failure and final lane status.
Confirm both marker lanes' actual selections before removing any swarm item from the large job.
For approved tier moves, show destination collection and successful execution, not just absence from the fast lane.

### Final timing verdicts
<!-- Source: Base (original, modified) - Change #31 -->
Reading A: compare B with the longest successful required shard, including its checkout, setup, collection and teardown.
Also publish total runner time, queue delay and elapsed time until all required test results are available, including serial and moved lanes.
Reading B: compare B with one successful candidate job on the comparable runner; do not sum improvements from extra jobs into its speedup.
For both readings, repeat the complete candidate under the agreed sampling rule and disclose failed runs and timing variation.
Publish observed improvements and any residual budget gap; never infer a full-suite fivefold gain from a small batch.
The final comparison must include the selected combination's interactions and the required regression commands' observed results.
<!-- Source: debate round3-A.md, INV-026 - merged per Change #31; moved to cover both readings - review fix M11 -->
Report W and its verdict under NFR-014.
Documentation limitation: the attempted Context7 lookup returned a monthly-quota error; no retry was made.
Current xdist documentation was not independently refreshed here; scheduling and collection descriptions rely on the supplied research and are UNVERIFIED against the installed version.
Repository checks used Read, Grep and Glob; no fresh-index brief was supplied, so Codegraph was not used.

## 7. Drop / Merge / Move Ledger Rules
<!-- Source: Base (original, modified) - Change #36 -->
Every dropped, merged or moved item needs its own identifiable record; a range is allowed only if its full item list is attached.
Reducing parameter grids or benchmark repetitions also needs an explicit record of lost cases or reduced detection sensitivity.
Required fields are old identifiers, check name, disposition, new identifiers or destination, and affected trigger conditions.
<!-- Source: Variant B, Section 7 (fields table, four actions) - merged per Change #36; modified - review fix N1 (fifth action `keep`) -->
Ledger actions are five: drop (deleted), merge (folded into another test or fewer rows), move (runs in another job, lane, trigger or schedule), reduce (still runs but checks less, such as fewer timed runs in S-03 or a smaller grid) and keep (a deliberately retained overlap: the node id still runs in two per-push lanes, for example the big job and a swarm lane, as FR-013 requires a row for). A `keep` row records the reason, the approver, the lanes that both run it and a review date or the condition that ends it (for example S-05 removing the id from the big job, which turns the row into `move`); the fields Protection lost, Why ROI is too low and Revert path do not apply to `keep` and read "not applicable (keep)", because nothing is removed. Pure renames with identical behaviour go in the FR-016 map, not the ledger.

| Field | Content |
|---|---|
| Node ids | exact node ids before; for merges, the node id it folded into |
| Action | drop, merge, move, reduce, keep |
| Destination | for move: job or lane and its trigger; for merge: target test; for keep: the lanes that both run it |
| Keep reason and end | for keep only: why the overlap is retained, and a review date or the condition that ends it |
| Time saved | measured worker-seconds from the baseline timers, the estimated critical-path effect and the observed job effect, each with run links; never an estimate alone |
| Protection lost | the failure no longer caught before merge, in one plain sentence |
| Why ROI is too low | the specific reason (duplicate of a named test, benchmark not correctness, same decision path as a named row) |
| Still covered by | the test or lane that still covers it, with proof, or "none" |
| Strategy | S-01 to S-10 |
| Implementer, reviewer, approver and evidence | names and a link to the approval |
| Trigger conditions affected | events on which the item no longer runs |
| Revert path | the commit to revert to restore it, and the rollback condition |

Record the retained behavior, removed behavior and why the removed work's return on investment is insufficient.
Record measured before/after item work, estimated critical-path effect and final observed job effect separately, with run links.
A moved check saves target-job time but not necessarily total runner work; state that plainly.
Record the replacement coverage and evidence that it catches the failures the old test caught, or identify the accepted coverage loss.
Record the implementer, reviewer, named approver, approval evidence and rollback condition.
Until the owner names a delegate, the owner approves coverage reduction, deletion, weakened sampling and later execution cadence.
<!-- Source: Variant B, Section 7 approval rules (with round2-C condition on behaviour, triggers, blocking status) - merged per Change #36 -->
Proposed approval split (decision D4): a move or reduction whose "Still covered by" cites proof (the destination lane collects the same node ids, they pass there, and behaviour, trigger coverage and blocking status are preserved even where execution settings differ, for example the swarm lanes run without xdist) is approved by the reviewer of the change that makes it. Drops with "none" in "Still covered by", any actual coverage loss, weaker guard or security-hook sampling (for example the launch-level guard) and later execution cadence need the owner's explicit approval in chat or on the dashboard, quoted in the ledger. Equal identifiers and green outcomes alone do not prove equivalent protection. No entry is approved on estimated time saved alone. The owner's words (2026-12-16) are permission for the category, not approval of each specific drop.
An ordinary speed rewrite with unchanged behavior still needs review and evidence, but does not invent owner approval for a coverage change.
Approval must come through the authorized conversation or dashboard, not an assumption inferred from the ledger itself.
Do not act on a proposed drop before approval; the owner's general permission to evaluate low-value tests is not approval of specific losses.
Reading A entries identify changed shard membership and aggregate work; Reading B entries identify work removed from or made cheaper within the one job.
Neither reading permits unexplained omissions, changed skips or moved failures to be counted as optimization.
The ledger is complete only when its identifier changes explain the manifest comparison and all kept checks pass.
<!-- Source: Variant B, Section 7 ledger hygiene - merged per Change #36 -->
One ledger for the whole issue, appended per strategy change; each change's description links its rows.

## 8. Risks and Mitigations
<!-- Source: Base (original, modified) - Change #37 (Variant B Section 8 layout: rows R1-R14 are the base bullets in order; R14 mitigation per Change #17; rows R15-R21 added from Changes #11-#18, #28, #31; R14 numbers - review fix observation ii) -->
| # | Risk | Reading | Mitigation |
|---|---|---|---|
| R1 | Coverage disguised as speed | A, B | Smaller case counts can miss real regressions. Require decision-class maps and visible approval under either reading. |
| R2 | Broken speed assertions | A, B | Reducing repetitions or loosening limits can hide slow behavior. Retain actual assertions and slow negative controls under both readings. |
| R3 | Wrong floor arithmetic | A, B | Aggregate file work is not single-item duration. Use actual item timers before rejecting or promising Reading A sharding or Reading B rewrites. |
| R4 | Repeated collection | A, B | Research says workers collect independently; adding workers alone may leave startup unchanged. Measure explicit file selection and module import costs. |
| R5 | Shared checkout mutations | A, B | Serial hook tests rewrite source and mirrors. Preserve their isolated last-step lane, restoration and separate outcomes in both readings. |
| R6 | Shared fixture contamination | A, B | Faster initialization can leak state across cases. Keep private mutable copies and verify failure cleanup, regardless of shard count. |
| R7 | Scheduling races | A, B | Greater concurrency changes timing and process pressure. Repeat under final load and preserve bounded waits and process cleanup. |
| R8 | Late test failures | A, B | Merge-only or nightly tiers delay discovery. Define failure ownership and retain early checks for high-impact behavior before approving a move. |
| R9 | Queue-bound shards | A | Reading A can shorten jobs without shortening feedback. Publish dispatch-to-completion timing and capacity limits; do not claim the user wait improved without evidence. |
| R10 | Wrong aggregate status | A, B | A new matrix can be omitted from the summary or required checks. Exercise failure, cancellation, skip and missing-result handling. |
| R11 | Stale duration assignments | A | Changed tests may be missed or badly balanced. Validate assignment completeness and refresh timings; missing timing data must not mean omitted execution. |
| R12 | Stale mirrors | A, B | Shared cached setup may test old content. Build from the candidate source and verify parity on every consuming checkout. |
| R13 | Dependency drift | A, B | Unlocked workflow tools can distort comparisons. Record resolved versions and keep paired trials comparable. |
| R14 | Unattainable Reading B budget | B | The seed says even removing the ten slowest files leaves about 282 s ideal execution (1,130 worker-seconds on 4 workers) plus about 130 s fixed cost, about 412 s. Report an unmet target with FR-018's table; the arithmetic is a warning, not permission to delete more tests. |
| R15 | A skipped or never-started job leaves required checks green | A, B | NFR-010 |
| R16 | Explicit file lists bypass the serial-file exclusion | A, and B for lanes | FR-015 |
| R17 | The completeness check costs a second collection | A, B | FR-013 |
| R18 | A split breaks name-keyed identity tests or the branch-protection comparison | A, B | FR-019 |
| R19 | Pruning renumbers loop-index ids and fakes drops | A, B | FR-016 |
| R20 | A scheduled lane tests the default branch instead of `integration` | A, B | FR-017 |
| R21 | A short shard while developers still wait as long | A, B | NFR-014 |

## 9. Open Decisions
<!-- Source: Base (original, modified) - Change #38 (Variant B Section 9 numbered format; Variant A D1-D8; base wording kept where a base bullet exists) -->
- D1 (owner). Does splitting count? Reading A favours retaining coverage across runners; Reading B demands lower cost within one job. Also: is W (NFR-014) an acceptance target?
- D2 (owner, Reading B). Does a move to another per-push job count (section 2 proposal), and do approved later-lane moves count toward J?
- D3 (owner). What coverage may move later: specific batches, destinations, trigger (FR-017), who watches and failure response; moving everything out is not an acceptable unstated interpretation of either target.
- D4 (owner). Who approves which ledger actions (section 7 proposal); name a delegate if desired, otherwise the owner approves ledgered losses and sampling changes.
- D5 (owner). Baseline and repeatability rule: latest run 20m19s (about 244 s), median of the three known runs 19m07s (about 229 s), fastest 16m32s (about 198 s), or a fresh median of at least 3 runs on the branch point (proposed); sample count, summary statistic, variation allowance, exclusions and extension rule, all fixed before results.
- D6 (owner). How much benchmark sampling is enough? Retain the existing assertion strength until the owner approves a sensitivity trade-off supported by timer evidence.
- D7 (owner). Which resource limits apply? Confirm practical hosted-runner concurrency for Reading A; larger or different runners need explicit comparability decisions for either reading.
- D8 (owner). Which checks must block merging, and the check name under Reading A: a gate job keeping "Test on Python 3.10" (proposed) or a rename under FR-019. Confirm shard, marker and serial-lane required-check behavior before changing the workflow shape.<!-- Source: Base (original) - base D8 sentence restored, review fix observation i -->
- D9 (owner). Flake bar: 5 consecutive green runs is this specification's proposal; residual flake risk is held by the owner.
- D10 (design). What dominates startup? Import cost, parameter expansion and worker startup are UNVERIFIED separately; FR-002 profiling, not a preference, settles this.
- D11 (design, Reading A). Shard delivery: filtered explicit file lists (first design) or an ignore-collection hook after FR-015's equivalence proof; a small repository script or `pytest-split` installed in the workflow only (which collects the whole suite per shard).
- D12 (design). S-03 option: reduce the large cases' runs or move them whole, decided from FR-002 data and D2, D6.
- D13 (owner may change). Numbers chosen by this specification, not sourced: at most 10 s per in-job check step (FR-013) and the 0.9 margin in K_pred (FR-023).
- D14 (owner, design). Deleted-test detection after the issue closes: review-held risk (FR-014, adopted) or an independently versioned expected-identifier manifest compared on every run.
- D15 (design). Derivation of the per-item ceiling (FR-020).

### Assumptions and debate accounting
<!-- Source: debate round3-A.md, INV-012 (accepted in round3-B.md, round3-C.md separate-denominator wording; scoring A-001 to A-007) - merged per Change #38 -->
| Assumption | Status | Checked by or held by |
|---|---|---|
| Hosted runs can be started at will | qualified: only an authorized launcher (the coordinator) with a recorded publication route | section 6 |
| After a split, the gate job is the measured job | qualified: L is the longest test-running shard, never the gate job; owner confirms the reading | section 2, D1 |
| Sibling jobs finish inside the target | not assumed; measured | NFR-014 |
| 3,130 matched worker-seconds is the total test work | not assumed; timestamp estimate | FR-002, FR-018 |
| Per-item times measured under contention transfer to other lanes | not assumed; remeasured | section 6 |
| Restructuring CI is safe for the identity tests | qualified | FR-019 |
| Standard runners are free 4-vCPU public-repo runners | qualified; UNVERIFIED | NFR-005 |
| The owner will accept moving or dropping tests | open | D3, D4 |
| Sharding can keep the required check name | open; live ruleset UNVERIFIED | FR-019, NFR-010, D8 |
| Runner capacity is available without queueing | not assumed | NFR-005, NFR-014 |
| Node ids are stable | not assumed | FR-016 |
| Tests are independent of placement | not assumed | NFR-011 |
| The suite is static during the experiments | not assumed | NFR-013 |

Shared ties carry adopted text: the check label is `Check:`; the benchmark cost is settled by fresh per-case timers with the warm-up counted, the `1MB-big` case measured on its own and the slow control counted as a fixed cost (text in S-03 Measure).<!-- Source: debate round3-A.md, INV-012 - merged per Change #38; modified - review fix M10 --> The debate scored 54 voted rows, all agreed by at least two of three advocates, two of them by shared ties; the six stated assumptions in the last six rows were not voted, and unique contributions were voted separately. That score proves none of these assumptions and no runtime result.

<!-- Source: Base (original) -->
No design may turn an unanswered decision into an assumed acceptance rule. An unresolved reading leaves final acceptance conditional.

## 10. Acceptance Criteria Mapping
<!-- Source: Base (original, modified) - Change #39 (Variant A Section 10 table and maintainability list; base quotes and acceptance evidence kept verbatim) -->
The quoted criteria below come from the issue summary; the seed carries their constraints and leaves the split-counts question unanswered.
Requirement identifiers below are traceability labels, not additional requirements.

| Criterion (quoted) | Requirements | Acceptance evidence |
|---|---|---|
| **REQ-1420001, fivefold improvement and test-value choices:** Reduce the time by at least 5x. Tests and checks may be dropped when their return on investment is too low; the owner's words (2026-12-16): "tests or checks should be able to be dropped if the ROI is not sufficient". | FR-001, FR-008, FR-012, FR-018, FR-020; NFR-002, NFR-014; section 7; S-01 to S-10. | Reading A reaches B/L >= 5 or Reading B reaches B/J >= 5, according to the owner's unresolved decision; all losses have approval. |
| **REQ-1420002, comparable hosted-runner proof:** Measure the Python 3.10 job before and after on comparable GitHub runners and demonstrate at least a 5x reduction in job elapsed time, with the measurement and run links recorded. | FR-002, FR-012, FR-023; NFR-001, NFR-002, NFR-005, NFR-013, NFR-014; section 6. | linked comparable runs include setup and teardown; Reading A uses longest required shard, while Reading B uses the single job, with both verdicts visible. |
| **REQ-1420003, accounted coverage and retained correctness:** Every test or check that is dropped, merged or moved out of the Python 3.10 job is listed with its time saved and the reason its return on investment is too low; everything kept still passes. Compare collected tests and outcomes before and after, including the separately run serial hook tests. | FR-004, FR-005, FR-006, FR-007, FR-009, FR-010, FR-011, FR-013, FR-014, FR-015, FR-016, FR-017; NFR-003, NFR-010, NFR-011; section 7. | identifier/outcome reconciliation, approved per-item ledger and separate serial-lane results; no unexplained losses under Reading A or Reading B. |
| **REQ-1420004, distinct measured strategy trials:** Record the results and risks of testing 10 strategies on different batches. | FR-003, NFR-001, NFR-015; section 5 (exactly ten entries); section 8. | every strategy has a distinct primary batch, comparable trial links, measured result, risk and disposition; both readings' implications remain explicit. |

<!-- Source: Variant A, Section 10 maintainability list - merged per Change #39 -->
Requirements that serve maintainability rather than one criterion: FR-019, FR-021, FR-022, NFR-004, NFR-006, NFR-007, NFR-008, NFR-009, NFR-012. They keep the gain and its protections after the issue closes.

<!-- Source: Base (original, modified) - Change #39 ("This variant supplies" changed to "This specification supplies") -->
This specification supplies requirements only. It does not claim any experiment, regression check or fivefold result has passed.
The main unresolved risk is achieving Reading B without discarding valuable protection; the owner decision must remain open.

<!-- Source: Variant B, closing line 281 - merged per Change #1 -->
Not checked by this specification: the pytest version CI resolves (`pytest>=7.0.0` is not pinned), the live GitHub ruleset and required checks, the default branch as read from `origin/HEAD`, hosted-runner resources, repository visibility and the account's concurrent-job limit, any per-test CI timing, and current xdist and pytest-split documentation. All are marked UNVERIFIED where used.
