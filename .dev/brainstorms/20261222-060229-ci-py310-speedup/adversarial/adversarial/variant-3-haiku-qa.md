# Requirements specification: faster Python 3.10 checks, quality assurance variant

## 1. Problem and Goals
The check named "Test on Python 3.10" delays feedback on pushes and pull requests.
The goal is at least a fivefold reduction in elapsed job time without silently losing regression protection.
This is a specification for later design and experiments, not permission to implement changes or remove tests.
The smallest plausible solution preserves the tests and improves scheduling; the alternative is cheaper tests with explicit coverage trade-offs.
Neither alternative is assumed sufficient before measurement.

Evidence used in this specification:
- Seed brief: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/seed-brief.md`.
- Code context: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/enrichment/codebase-context.md`.
- Research: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/enrichment/research-deep.md`.
- Issue summary and quoted acceptance criteria: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/issues/1420/issue-summary.md`.
- Workflow checked directly: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml`.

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
The owner has not decided whether splitting counts. Keep separate verdicts for both readings throughout design and measurement.
Let B be comparable baseline job elapsed time, J be candidate single-job elapsed time, and L be the longest candidate shard job elapsed time.
The historical reference is 20m19s; converting that source value gives 1,219 s and a one-fifth limit of 243.8 s, approximately 244 s.
Do not round a failing result down to pass. A fresh comparable baseline determines the actual limit.

- Reading A, parallel jobs count: success requires L <= B/5, with every required shard completing successfully.
- Reading A permits a duration-balanced matrix and workers inside each shard; repeated setup and collection still count in each job.
- Reading A must also report queue delay, first-shard-start to last-shard-finish and total runner time; short shards alone can hide slow feedback.
- Reading B, splitting does not count: success requires J <= B/5 in one job on a comparable runner.
- Reading B cannot credit another runner's work as faster execution in that job; approved moved work is reported separately as a coverage change.
- Reading B makes cheaper collection and cheaper retained tests central; any drop or move still needs its ledger entry and approval.

The seed estimates about 130 s fixed cost, leaving about 115 s execution against about 1,085 s today for Reading B.
These rounded values explain difficulty; they are not a measured lower bound and need stage-level timing.
Under Reading A, extra runners may preserve more coverage; under Reading B, preserving the same cases may require substantial test rewrites.
The research's claim that no shard count helps without rewriting the long tests is too strong as a universal claim.
A roughly 100 s item is below the approximately 244 s limit; whether it fits with setup, collection and other work requires measurement.
Likewise, the reported 544 s file cost is accumulated estimated work, not a verified single-worker wall-time floor.
Keeping a file together can create a tail, but an item-level schedule need not keep it together.
Breaking up the long benchmark and costly grids remains required experimentation under both readings, not a predetermined deletion decision.

## 3. Functional Requirements
Each requirement applies to both readings unless its text distinguishes them.

- **FR-001, target evaluation:** Report the Reading A and Reading B ratios separately; do not choose the owner's interpretation.
  Acceptance check: the evidence contains B/L and B/J, or marks the unavailable reading NOT DEMONSTRATED, never PASS by substitution.
- **FR-002, comparable profiling:** Measure job setup, collection/startup, execution and teardown on GitHub runners before optimization.
  Acceptance check: baseline metadata, test timers, complete outcomes and run links exist; a developer-machine result cannot satisfy this requirement.
- **FR-003, distinct experiments:** Try exactly 10 strategies on different primary test batches, recording unfavorable results as well as wins.
  Acceptance check: each portfolio entry has a distinct saved node-identifier manifest, a before/after result, risk and retain/reject decision.
- **FR-004, retained-test protection:** Preserve each retained behavior's positive, negative, boundary and failure cases, not merely a similar item count.
  Acceptance check: unchanged items reconcile exactly; rewritten or merged items have an old-to-new assertion map and checked failure sensitivity.
- **FR-005, exhaustive accounting:** Account for every dropped, merged, moved, newly skipped or newly deselected test or check.
  Acceptance check: the manifest comparison has no unexplained disappearance or outcome change and all authorized differences link to the ledger.
- **FR-006, shard completeness:** Any Reading A matrix must assign every retained parallel-safe item and propagate every required result.
  Acceptance check: union equals the expected item set, intersections show no unintended duplicates, and missing or failed shards cannot yield success.
- **FR-007, serial mutation lane:** Preserve serial execution of `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/cli/test_verify_sync_hooks.py` outside all parallel workers.
  Acceptance check: its own collected identifiers and outcomes reconcile, no concurrent reader shares its checkout, and the workflow reports its failures.
- **FR-008, benchmark integrity:** Changes to the large-command timing tests must retain the large-input behavior, timing assertion and slow negative control.
  Acceptance check: real cases pass, a deliberately over-limit implementation fails, and any reduced sampling has an approved loss-of-sensitivity entry.
- **FR-009, duplicate execution:** Remove swarm duplication only after verifying the marker lanes cover the actual candidate node identifiers and outcomes.
  Acceptance check: uncovered, multiply marked and unmarked cases are explicitly handled; moving them cannot silently disable a required pull-request gate.
- **FR-010, tiered execution:** Any merge-only or nightly move must define its trigger, owner, failure response and retained early-feedback protection.
  Acceptance check: destination run evidence proves moved cases actually execute; Reading A and Reading B reports identify their removal from the target job.
- **FR-011, regression verification:** Preserve local entry points and complete `make test`, `make lint` and `make verify-sync` before final acceptance.
  Acceptance check: later implementation evidence records successful command results, with the serial hook lane counted separately rather than omitted.
- **FR-012, combined-candidate proof:** Re-measure the selected combination rather than adding isolated experiment savings.
  Acceptance check: final hosted-runner links demonstrate the selected reading's target and complete retained-test reconciliation on the final candidate.

## 4. Non-Functional Requirements
- **NFR-001, honest uncertainty:** Label unmeasured gains UNVERIFIED and separate observed job time from aggregate test-work estimates.
  Acceptance check: every reported number has a source, calculation or run link; projections cannot satisfy either reading's target.
- **NFR-002, repeatability:** Compare repeated hosted runs using an agreed sample count and summary rule fixed before seeing candidate results.
  Acceptance check: raw samples, spread, reruns and exclusions are disclosed; neither reading passes from a cherry-picked fast run.
- **NFR-003, flakiness:** Do not introduce unexplained intermittent failures or relax timing limits merely because workers contend.
  Acceptance check: identical retained inputs pass repeated runs under the final scheduling load; failures remain visible without automatic retry masking.
- **NFR-004, isolation:** Keep temporary homes, files, ports, processes and model-data state independent; retain the shared pollution safeguards.
  Acceptance check: shuffled placement and concurrent safe batches leave the checkout and user state unchanged, including after failed tests.
- **NFR-005, runner capacity:** Record actual CPU and memory, worker counts, matrix concurrency and queue delay instead of assuming runner capacity.
  Acceptance check: Reading A documents runner availability and saturation; Reading B stays on the baseline class without uncredited resource expansion.
- **NFR-006, dependency discipline:** No new development dependency without updating `/home/coder/workspaces/worktrees/IronClaude/issue-1420/uv.lock` and `/home/coder/workspaces/worktrees/IronClaude/issue-1420/scripts/dependency_baseline.txt`.
  Acceptance check: dependency verification passes; a workflow-only tool is explicitly declared with its reproducibility impact rather than hidden in setup.
- **NFR-007, mirror correctness:** Materialize and verify mirrors before any consuming test; do not cache stale mirrors to claim setup savings.
  Acceptance check: mirror checks pass from a fresh checkout under Reading A shards and the Reading B single job.
- **NFR-008, safe execution:** Preserve paid-test opt-in rules and optional-dependency exclusions, and keep experiments offline where their fixtures promise it.
  Acceptance check: before/after skip reasons match unless approved, with no real credentials, external writes or real model calls introduced.
- **NFR-009, maintainability:** Prefer existing tools or explicit file lists over a new scheduling service; selection must handle new tests safely.
  Acceptance check: absent or stale duration data cannot omit tests; new or renamed cases get execution and visible assignment under either reading.
- **NFR-010, reliable workflow result:** Preserve trigger coverage and required-check behavior when changing job names or dependencies.
  Acceptance check: successful, failed, skipped, cancelled and incomplete candidate jobs produce the intended overall result, not a false green.

## 5. Strategy Portfolio
Exactly 10 strategies follow. Their primary batches must be disjoint at saved test-identifier level.
A strategy may be rejected after a real trial; rejection still needs measured results and a reason.
Effects on unmodified tests and the final combined suite are validation, not additional strategies.
Expected savings are hypotheses expressed as measurable differences, not promised speedups.

### S-01, share uneven work between workers
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/skills/test_closeout_protocol.py`.
- Mechanism: compare the current scheduler with xdist `--dist worksteal` on identical items and worker capacity.
- Expected saving: UNVERIFIED; current tail time minus candidate tail time, with no assumed reduction in total test work.
- Basis: seed reports about 264 worker-seconds for this file; research describes stealing pending items, not eliminating collection.
- Fair alternative: keep the current scheduler if its balance is already good; changing a flag without a measured benefit is unnecessary.
- Risk: different execution order exposes shared state; repeated fixtures and timing-sensitive checks can erase the gain.
- Measure: hosted batch elapsed time, last-worker tail, outcomes and setup/call/teardown timers.
- Reading A: may improve balance inside shards. Reading B: eligible in-job saving, but cannot by itself prove the full target.

### S-02, assign timed work across parallel jobs
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/unit/test_ccsession_tag.py`.
- Mechanism: trial a job matrix whose assignments use recorded durations, splitting this batch by test identifier where needed.
- Expected saving: UNVERIFIED; baseline batch time minus longest shard time, including repeated setup and collection.
- Basis: seed reports about 238 worker-seconds; ideal execution is work divided by total workers, with long items and overhead added.
- Fair alternative: explicit file lists avoid collecting unrelated files; identifier slices of this single file may still pay full module import cost.
- Risk: stale timings, new tests, empty shards, matrix-axis multiplication, startup overhead and queue saturation.
- Measure: assignment completeness, longest shard, queue delay, aggregate runner time and actual per-shard collection.
- Reading A: direct target candidate. Reading B: diagnostic only, with no target credit for parallel jobs.

### S-03, make the long benchmark cheaper without falsifying it
- Batch: the four `test_speed_large_commands` cases and their slow controls in `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_guard.py`.
- Mechanism: separate behavior checks from repeated timing samples, and trial independently schedulable sample groups or an approved sampling reduction.
- Expected saving: UNVERIFIED; measure old repeated-call work minus new work and report any new startup cost.
- Basis: seed estimates roughly 402 s across the four approximately 100 s cases; direct code shows warm-up and repeated real subprocess calls.
- Fair alternative: retain full sampling in a dedicated benchmark lane; that is a move requiring approval, not equivalent coverage in the fast job.
- Risk: shorter sampling misses rare slow calls; splitting samples can hide the worst call or lose module-local report rows.
- Measure: total samples, maximum call time, preserved input shapes and rejection of the deliberately slow control; merge worker-local evidence explicitly.
- Reading A: reduces shard tails. Reading B: reduces work only if repetition falls; partitioning unchanged work alone does not save CPU work.

### S-04, reduce collection and redundant grid expansion
- Batch: non-benchmark items in `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_guard.py`, excluding the speed section.
- Mechanism: compare semantic decision classes with generated parameter grids and trial a smaller, explicitly mapped representative set.
- Expected saving: UNVERIFIED; collection-time reduction plus removed repeated-case execution, measured separately.
- Basis: seed estimates about 4,420 file items and about 544 worker-seconds overall; the benchmark and remaining batch must not double-count these totals.
- Fair alternative: keep the full grid when its interactions are meaningful; fewer items are not automatically equal protection.
- Risk: omitted combinations hide permission, parser or malformed-input regressions; unstable parameter generation breaks assignment consistency.
- Measure: import/parameter generation timing, collected identifiers and a decision-class coverage map with negative and boundary cases.
- Reading A: lowers each affected shard's collection/work. Reading B: directly lowers both major costs, with a documented coverage trade-off.

### S-05, stop executing the same swarm checks twice
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/swarm/`.
- Mechanism: retain the existing marker lanes and remove only the corresponding verified duplicate identifiers from the target job.
- Expected saving: UNVERIFIED; timers of the duplicate items estimate removed work, while job elapsed saving depends on the critical path.
- Basis: workflow directly shows an unfiltered full-suite job and separate `imm` and `inv` selections; exact overlap remains UNVERIFIED.
- Fair alternative: keep duplication if the lanes prove different settings or behavior; registry comments alone are insufficient evidence of equivalence.
- Risk: unmarked cases disappear, doubly marked cases still duplicate, or a marker lane ceases to be required.
- Measure: compare actual collected sets and outcomes across all lanes, then the complete workflow's result.
- Reading A and Reading B: eligible duplicate-removal saving only with the same required protection still executing elsewhere.

### S-06, move expensive long-form checks to an explicit later tier
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/skills/test_release_testing_record.py`.
- Mechanism: trial retaining an approved fast behavior subset while moving the measured expensive remainder to merge-only or nightly execution.
- Expected saving: UNVERIFIED; removed fast-lane execution and collection minus retained smoke coverage; total suite work is moved, not eliminated.
- Basis: seed reports about 157 worker-seconds; direct code exercises scratch repositories and fake command tools.
- Fair alternative: keep all cases on pull requests when late failure has serious release or secret-handling consequences.
- Risk: weaker early feedback, missed destination triggers and failures discovered only after merge.
- Measure: fast-lane elapsed change, destination execution evidence, and explicit identification of protections no longer exercised before merge.
- Reading A and Reading B: requires the same owner-approved coverage decision; a tier move is never reported as intrinsically faster test execution.

### S-07, remove low-value repeated assertions
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/skills/test_release_testing_file_tests.py`.
- Mechanism: trial merging or dropping cases only after showing another retained test detects the same failure, or documenting an accepted coverage loss.
- Expected saving: UNVERIFIED; before/after batch timers, bounded by actual removable cases rather than a guessed percentage.
- Basis: seed reports about 105 worker-seconds for the file; it does not prove any particular case is low value.
- Fair alternative: keep a cheap duplicate when its separate failure message or scenario is useful; duplication of wording is not duplication of behavior.
- Risk: different refusal paths, malformed inputs or cleanup failures look similar but protect different behavior.
- Measure: old-to-new assertion mapping, controlled faulty-fixture checks and collection/outcome differences.
- Reading A and Reading B: reduces work only after approval; neither reading justifies unexplained deletion.

### S-08, reuse immutable fixture preparation
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/skills/test_issue_orca_worktree.py`.
- Mechanism: trial preparing immutable repository seed data once, with a private writable copy for every test that changes it.
- Expected saving: UNVERIFIED; repeated initialization cost removed minus copy/reset cost, derived from fixture timing.
- Basis: seed reports about 90 worker-seconds; direct fixture code initializes bare and working repositories, commits and fetches per fixture.
- Fair alternative: keep function-scoped initialization if copying is not faster or tests depend on distinct repository histories.
- Risk: shared mutable state, stale hooks, leaked configuration and worker-dependent fixture behavior.
- Measure: setup timers, per-case repository independence, failure cleanup and outcomes under changed execution order.
- Reading A: preparation may repeat per worker/shard. Reading B: reduces in-job setup without needing to remove cases.

### S-09, avoid unnecessary import-time test work
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/cli/reflect/test_shadow_exit_script.py`.
- Mechanism: trial lazy, scoped preparation instead of resolving command output at module import, preserving results needed by every consumer.
- Expected saving: UNVERIFIED; import work avoided across collectors minus fixture work added during execution.
- Basis: direct code invokes the command runner at module scope; seed's roughly 91 worker-seconds is file work, not an import-time estimate.
- Fair alternative: retain eager work if every worker needs it and deferral merely shifts the same cost into execution.
- Risk: changed initialization order or shared mutable return values; collection can look faster while the job is unchanged.
- Measure: collection separately from setup/call time and complete batch/job elapsed time; preserve plugin loading.
- Reading A: may avoid repeated imports across collectors. Reading B: counts only a net single-job improvement.

### S-10, synchronize on readiness rather than incidental waiting
- Batch: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/unit/test_ccsession_tiers.py`.
- Mechanism: trial explicit bounded readiness signals for waits intended only to ensure a stream has started, retaining actual timeout/cooldown tests.
- Expected saving: UNVERIFIED; incidental sleep time replaced by observed readiness time minus synchronization overhead.
- Basis: direct code contains both stream-start sleeps and intentional cooldown waits; seed estimates about 176 worker-seconds for the whole file.
- Fair alternative: keep real elapsed waits when elapsed time is the behavior under test; do not globally shorten sleeps or deadlines.
- Risk: a signal sent too early bypasses the race being tested, or an unbounded wait hangs the job.
- Measure: stream-state assertion, timeout behavior, repeated loaded-run outcomes and before/after batch elapsed time.
- Reading A and Reading B: eligible work reduction while preserving real process and timeout coverage.

## 6. Measurement and Evidence Plan
### Comparable baseline and candidate
Record commit, workflow revision, event, Python version, resolved packages, runner image, actual resources, workers and cache state for every run.
Use the same runner class, dependency resolutions and instrumentation for each paired before/after comparison.
Changing the test selection is the intended variable only in ledgered experiments; unrelated code changes invalidate a direct speed comparison.
Do not compare a warm candidate with a cold baseline without matched runs and disclosure.
Historical run 50974996309 is context, not a substitute for an instrumented comparable baseline.
Store GitHub run and individual job links with all raw timing and outcome evidence; never invent future links.
Record job start/end, every step boundary and time before the first test result.
Distinguish measured collection completion from worker startup and first-test setup, rather than calling their sum collection.

### Test timers and batch trials
Use per-test `--durations` reporting, with `--durations=0` from the supplied research as the intended exhaustive profile.
Preserve node identifiers and setup, call and teardown costs; record reporting thresholds and missing timer entries.
Measure collection independently; test-body timers do not explain import and parameter-generation costs.
A sum of worker-seconds estimates work, not elapsed savings on the critical path.
Save each strategy's exact batch selection before its trial, compare it with its own baseline and record all outcomes.
Trial each strategy in isolation before combined validation; do not credit another batch's change to it.
A strategy that cannot safely meet coverage constraints still needs an actual bounded trial and a rejection record, not a forecast presented as a result.
No timers or experiments were run while writing this specification; all portfolio savings remain UNVERIFIED.

### Collection and outcome reconciliation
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
Reading A: compare B with the longest successful required shard, including its checkout, setup, collection and teardown.
Also publish total runner time, queue delay and elapsed time until all required test results are available, including serial and moved lanes.
Reading B: compare B with one successful candidate job on the comparable runner; do not sum improvements from extra jobs into its speedup.
For both readings, repeat the complete candidate under the agreed sampling rule and disclose failed runs and timing variation.
Publish observed improvements and any residual budget gap; never infer a full-suite fivefold gain from a small batch.
The final comparison must include the selected combination's interactions and the required regression commands' observed results.
Documentation limitation: the attempted Context7 lookup returned a monthly-quota error; no retry was made.
Current xdist documentation was not independently refreshed here; scheduling and collection descriptions rely on the supplied research and are UNVERIFIED against the installed version.
Repository checks used Read, Grep and Glob; no fresh-index brief was supplied, so Codegraph was not used.

## 7. Drop / Merge / Move Ledger Rules
Every dropped, merged or moved item needs its own identifiable record; a range is allowed only if its full item list is attached.
Reducing parameter grids or benchmark repetitions also needs an explicit record of lost cases or reduced detection sensitivity.
Required fields are old identifiers, check name, disposition, new identifiers or destination, and affected trigger conditions.
Record the retained behavior, removed behavior and why the removed work's return on investment is insufficient.
Record measured before/after item work, estimated critical-path effect and final observed job effect separately, with run links.
A moved check saves target-job time but not necessarily total runner work; state that plainly.
Record the replacement coverage and evidence that it catches the failures the old test caught, or identify the accepted coverage loss.
Record the implementer, reviewer, named approver, approval evidence and rollback condition.
Until the owner names a delegate, the owner approves coverage reduction, deletion, weakened sampling and later execution cadence.
Moving a verified duplicate to its existing required lane still needs ledger approval and selection proof; it is not silently exempt.
An ordinary speed rewrite with unchanged behavior still needs review and evidence, but does not invent owner approval for a coverage change.
Approval must come through the authorized conversation or dashboard, not an assumption inferred from the ledger itself.
Do not act on a proposed drop before approval; the owner's general permission to evaluate low-value tests is not approval of specific losses.
Reading A entries identify changed shard membership and aggregate work; Reading B entries identify work removed from or made cheaper within the one job.
Neither reading permits unexplained omissions, changed skips or moved failures to be counted as optimization.
The ledger is complete only when its identifier changes explain the manifest comparison and all kept checks pass.

## 8. Risks and Mitigations
- **Coverage disguised as speed:** Smaller case counts can miss real regressions. Require decision-class maps and visible approval under either reading.
- **Broken speed assertions:** Reducing repetitions or loosening limits can hide slow behavior. Retain actual assertions and slow negative controls under both readings.
- **Wrong floor arithmetic:** Aggregate file work is not single-item duration. Use actual item timers before rejecting or promising Reading A sharding or Reading B rewrites.
- **Repeated collection:** Research says workers collect independently; adding workers alone may leave startup unchanged. Measure explicit file selection and module import costs.
- **Shared checkout mutations:** Serial hook tests rewrite source and mirrors. Preserve their isolated last-step lane, restoration and separate outcomes in both readings.
- **Shared fixture contamination:** Faster initialization can leak state across cases. Keep private mutable copies and verify failure cleanup, regardless of shard count.
- **Scheduling races:** Greater concurrency changes timing and process pressure. Repeat under final load and preserve bounded waits and process cleanup.
- **Late test failures:** Merge-only or nightly tiers delay discovery. Define failure ownership and retain early checks for high-impact behavior before approving a move.
- **Queue-bound shards:** Reading A can shorten jobs without shortening feedback. Publish dispatch-to-completion timing and capacity limits; do not claim the user wait improved without evidence.
- **Wrong aggregate status:** A new matrix can be omitted from the summary or required checks. Exercise failure, cancellation, skip and missing-result handling.
- **Stale duration assignments:** Changed tests may be missed or badly balanced. Validate assignment completeness and refresh timings; missing timing data must not mean omitted execution.
- **Stale mirrors:** Shared cached setup may test old content. Build from the candidate source and verify parity on every consuming checkout.
- **Dependency drift:** Unlocked workflow tools can distort comparisons. Record resolved versions and keep paired trials comparable.
- **Unattainable Reading B budget:** The seed says even removing the ten slowest files leaves roughly 280 s ideal execution plus 130 s fixed cost.
  Treat that source arithmetic as a warning, not permission to delete more tests; report an unmet target if safe changes cannot reach it.

## 9. Open Decisions
- **Does splitting count?** The owner must choose Reading A or Reading B. Reading A favors retaining coverage across runners; Reading B demands lower cost within one job.
- **What coverage may move later?** Approve specific batches, destinations and failure response; moving everything out is not an acceptable unstated interpretation of either target.
- **Who may approve coverage losses?** Name a delegate if desired; otherwise the owner approves ledgered losses and sampling changes.
- **How much benchmark sampling is enough?** Retain the existing assertion strength until the owner approves a sensitivity trade-off supported by timer evidence.
- **What is the repeatability rule?** Agree sample count, summary statistic, variation allowance and exclusion rules before before/after runs.
- **Which resource limits apply?** Confirm practical hosted-runner concurrency for Reading A; larger or different runners need explicit comparability decisions for either reading.
- **Which checks must block merging?** Confirm shard, marker and serial-lane required-check behavior before changing the workflow shape.
- **What dominates startup?** Import cost, parameter expansion and worker startup are still UNVERIFIED separately; profiling, not a preference, must settle this.
No design may turn an unanswered decision into an assumed acceptance rule. An unresolved reading leaves final acceptance conditional.

## 10. Acceptance Criteria Mapping
The quoted criteria below come from the issue summary; the seed carries their constraints and leaves the split-counts question unanswered.
Requirement identifiers below are traceability labels, not additional requirements.

### Fivefold improvement and test-value choices (REQ-1420001)
> Reduce the time by at least 5x. Tests and checks may be dropped when their return on investment is too low; the owner's words (2026-12-16): "tests or checks should be able to be dropped if the ROI is not sufficient".
Maps to target evaluation (FR-001), benchmark integrity (FR-008), combined proof (FR-012), repeatability (NFR-002) and the ledger rules.
Acceptance evidence: Reading A reaches B/L >= 5 or Reading B reaches B/J >= 5, according to the owner's unresolved decision; all losses have approval.

### Comparable hosted-runner proof (REQ-1420002)
> Measure the Python 3.10 job before and after on comparable GitHub runners and demonstrate at least a 5x reduction in job elapsed time, with the measurement and run links recorded.
Maps to profiling (FR-002), combined proof (FR-012), honest uncertainty (NFR-001), repeatability (NFR-002), capacity (NFR-005) and the evidence plan.
Acceptance evidence: linked comparable runs include setup and teardown; Reading A uses longest required shard, while Reading B uses the single job, with both verdicts visible.

### Accounted coverage and retained correctness (REQ-1420003)
> Every test or check that is dropped, merged or moved out of the Python 3.10 job is listed with its time saved and the reason its return on investment is too low; everything kept still passes. Compare collected tests and outcomes before and after, including the separately run serial hook tests.
Maps to retained behavior (FR-004), accounting (FR-005), shard completeness (FR-006), serial protection (FR-007), duplicate proof (FR-009), tier execution (FR-010) and regression checks (FR-011).
Acceptance evidence: identifier/outcome reconciliation, approved per-item ledger and separate serial-lane results; no unexplained losses under Reading A or Reading B.

### Distinct measured strategy trials (REQ-1420004)
> Record the results and risks of testing 10 strategies on different batches.
Maps to distinct experiments (FR-003), honest uncertainty (NFR-001), the exactly 10 portfolio entries and batch-trial evidence rules.
Acceptance evidence: every strategy has a distinct primary batch, comparable trial links, measured result, risk and disposition; both readings' implications remain explicit.

This variant supplies requirements only. It does not claim any experiment, regression check or fivefold result has passed.
The main unresolved risk is achieving Reading B without discarding valuable protection; the owner decision must remain open.
