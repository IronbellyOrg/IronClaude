# Round 3: Variant C advocate, test quality

## HIGH findings and closing requirements

This is proposed requirement text for the final merged specification. It does not approve implementation, test removal or a change to the meaning of the speed target. Reading A means parallel jobs count and the longest test shard is measured. Reading B means one test job must meet the target. The owner still chooses between them.

Let B be the comparable baseline job time, L the longest candidate shard time, J the candidate single-job time, and W the time from the first required job starting until all required results are available. All job times include setup and teardown. A short result-combining job is not L or J. Queue delay and submission-to-required-results time are reported separately from W.

I read all requested debate statements, position files, variants, the comparison, the consensus table and the seed brief completely. I checked the repository with Read, Grep and Glob, not Codegraph, because no fresh-index brief was supplied. The requirement changes below close specification gaps; none is a claim that the proposed checks or speed target already pass.

The two proposals answered here are the architecture advocate's final statement at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/debate/round3-A.md` and the simplification advocate's final statement at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/debate/round3-B.md`.

### Required checks can conceal missing test work (INV-006)

**REAL.** The workflow at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml`, lines 191-200, runs Test Summary with `if: always()` but rejects only `failure` and `cancelled`, not `skipped`. Its dependencies are the main test job, swarm matrix, lint and doctor check. The proposed split adds another dependency boundary, where an ordinarily conditioned gate can be skipped after a prerequisite fails. Neither a dependency declaration nor preserving a display name proves correct failure propagation.

I also checked GitHub's public documentation, [Troubleshooting required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks). It explicitly says a conditionally skipped job reports Success and recommends `always()` with `needs` for a required dependent check. This confirms the mechanism independently of A's and B's statements. It does not verify this repository's live branch rules.

**Reaction:** Accept A's unconditional, success-only aggregation and B's permanent workflow regression test. Amend both: a matrix's combined job result is not proof that every expected shard existed. Require the expected shard list and complete reports as well. Also, do not promise that both named checks turn red for an unrelated sibling failure under Reading B: the single test job need not depend on lint, but Test Summary must reject lint's failure. Whole-workflow cancellation cannot guarantee that a gate runner starts; it must not be presented as successful evidence.

**Pasteable requirement text:**

> **NFR, required-result propagation:** Every required result-combining job shall run with `if: always()` and accept only an exact `success` result from every job required for that event, together with one complete, current-run report for each expected test execution; missing, skipped, failed, cancelled, duplicate or incomplete required work shall prevent success, and an empty expected shard list shall be rejected before launching a matrix. The required-for-event set shall cover the list builder, all shards or the single test job, both swarm executions, the serial hook step through lint, and the doctor check, directly or through equally strict combining jobs; intentionally absent later-tier jobs shall have an explicit event policy rather than a blanket skipped-result exemption.
> **Check:** A permanent regression test covers success, failure, cancellation, conditional skip, failed preparation, empty matrix, missing shard report and incomplete report; coordinator-triggered workflow examples show the Reading A test gate rejects failed or missing shard work and Test Summary rejects every required dependency failure under both readings, with cancellation never counted as a passing measurement.

Under Reading A the old Python 3.10 check name belongs to the strict test gate. Under Reading B it belongs to the actual single test job; Test Summary remains the strict cross-job gate. Report verification must identify the candidate commit, run attempt and shard or lane, so an old successful artifact cannot fill a missing current result. The later implementation must verify the live required-check rules before claiming merge protection is preserved.

### Explicit file arguments bypass the serial-file exclusion (INV-015)

**REAL.** The current parallel command excludes the hook-rewriting test file through `--ignore`, whereas the serial lint step names it directly. The file at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/cli/test_verify_sync_hooks.py`, lines 7-15 and 38-44, explicitly warns against parallel workers and points at real source and mirror paths. Its mutation helpers restore files in `finally`, which does not make simultaneous readers safe.

I read the Python 3.10 cached pytest source at `/home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/_pytest/main.py`. Lines 584-586 call the ignore hook only when the file is not an initial command-line path. Lines 440-464 apply both command-line ignore settings and configuration ignore lists inside that hook. Thus explicit file arguments bypass those protections in this inspected copy. The shared configuration at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/conftest.py`, lines 15-18, separately excludes the optional property-based test; it does not list the serial hook file. These are two different exclusions, not two existing guards for the serial file.

**Reaction:** Accept A's filtered explicit lists and its refusal to import the serial file inside a parallel worker. Do not make B's new collection hook mandatory without a measured need. B's hook is a viable alternative if it preserves all existing exclusions and avoids importing unowned files, but the bypass can be closed without adding another shared hook. Reject the proposed acceptance test that both excludes the serial file and expects its import to fail: successful exclusion means it is never imported. Test prevention and the last-resort refusal separately.

**Pasteable requirement text:**

> **FR, safe test selection:** Every parallel selector shall apply one authoritative set of normalized exclusions before passing explicit files or test identifiers to pytest, preserving both the serial-only hook file and existing optional-dependency exclusions; the serial-only file shall also refuse collection inside an xdist worker, the parallel test process, before any repository mutation, and shall execute only in its isolated serial step with no concurrent reader of that checkout.
> **Check:** For both readings, poisoned file and identifier inputs containing the serial file are rejected before parallel launch, optional excluded files remain uncollected, a separate deliberately bypassed worker import fails before mutation, and the legitimate serial step retains its identifiers and outcomes with source and mirrors unchanged after failure cleanup.

Reading A applies this to every shard list. Reading B applies it to any explicit tier or lane selection, while an unchanged recursive selection keeps its existing exclusions. A hook-based design may satisfy the same requirement, but must prove the equivalent behavior with the actual CI-resolved pytest version. The cached copy is not proof of that exact version.

### Completeness checking has an unspecified cost and placement (INV-019)

**REAL as a missing requirement, not proof that every implementation is too slow.** The consensus requires an ongoing comparison against the full collected suite but does not bound a second collection or place it in either measurement. The seed at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/seed-brief.md` reports about 90 seconds before the first result, not an isolated measurement of collection. A second full collection could consume a large part of Reading B's budget. Its exact cost still needs measurement.

The workflow source confirms that swarm jobs and the main test job are independent. The main job cannot inspect their finished reports without a new dependency or a wait. No existing step produces the proposed completeness record, so this is a requirement for later implementation, not a capability already present.

**Reaction:** Accept A's rule against collecting the whole suite a second time on every push. Accept B's placement of the cross-lane comparison in an existing combining job and its requirement to instrument the baseline too. Reject B's claim that file assignment alone proves completeness: deletion of one parameter row inside an assigned file still passes that check. Amend A's expectation that JUnit necessarily contains all collected or deselected items; the recorder must expressly capture collection, selection and completion, not infer them from an executed-test report. Replace the arbitrary ten-second bound with an explicit measured budget chosen before candidate timings.

**Pasteable requirement text:**

> **FR, bounded completeness checking:** On every push and pull request, completeness checking shall read a versioned expected-identifier manifest, the approved machine-readable change ledger, a non-importing file inventory and records emitted during each job's ordinary test collection and execution, rather than run another whole-suite collection; it shall reject unexplained missing identifiers, forbidden duplicates, unassigned eligible files, unauthorized deselection and incomplete required execution records, including loss of a parameter row inside an otherwise assigned file.
> **FR, check placement and timing:** Under Reading A, list validation shall precede shard launch and the combined identifier comparison shall run in the existing test gate or Test Summary; under Reading B, in-job validation and recording shall remain inside J, while only cross-lane report comparison may run in Test Summary, with no tests or full-suite collection moved there; all recording, transfer and checking costs shall be measured, charged to their actual jobs and W, and compared with a check-cost budget fixed before candidate timing results.
> **Check:** Each reading's evidence records check and recording overhead with matched baseline instrumentation; removing one file, removing one parameter row, duplicating one identifier, adding an unauthorized deselection or withholding one current-run report fails the required result, without a second per-push whole-suite collection.

The expected manifest is independent of the current selection, as specified below for disappearance detection. Existing optional exclusions are explicitly recorded as baseline policy. Later-trigger destinations use approved assignments in a per-push comparison and actual destination execution evidence at acceptance and on their defined trigger, not an invented destination run for every pull request. Putting only a report comparison in Test Summary is not moving test work out of J. It must nevertheless appear in W and cannot be concealed by a fast J verdict.

### Ten trials are not a demonstrated single-job delivery plan (INV-027)

**REAL as an unclosed feasibility gap, not a proved impossibility.** Rechecking the seed and A's arithmetic gives 3,130 minus 2,000 = 1,130 estimated worker-seconds outside the ten slowest files. At four workers that is about 282.5 seconds; adding the rounded 130-second fixed cost gives about 412.5 seconds, or only about 2.96 times faster than 1,219 seconds. With those fixed costs, a roughly 244-second job leaves about 456-460 worker-seconds, so roughly 670 more worker-seconds would still need removal from the remainder.

These are conditional estimates, not a measured lower bound: the 3,130 total is partial timestamp evidence, the 90 seconds includes startup, and collection can change. The probe's statement that no C mechanism targets the remainder is too broad. C's swarm-duplication trial explicitly targets tests outside the ten slowest files, and the corrected scheduling manifests also extend beyond one slow file. Nothing currently quantifies enough eligible Reading B saving there.

I checked the real guard benchmark at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_guard.py`, lines 1029-1046, 1089-1096 and 1299-1359. It has a shared sample-count alias, a real timing assertion and an independent slow control. Savings cannot assume free deletion of all benchmark work. I also rechecked repository-preparation behavior at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_pre_push.py`, lines 200-205 and 387-404, and `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/skills/test_release_protocol.py`, lines 587-592. A remote-reference reset is not private mutable state, and a test-name-dependent stub choice must survive preparation reuse. Those facts constrain safe savings; they do not supply runtime measurements.

**Reaction:** Accept A's early budget gate and B's ranked remainder and pre-landing owner escalation. Amend their arithmetic so repeated setup, overlapping strategy effects and different execution loads cannot be counted twice. Reject a promise that either sharding alone or all ten trial successes must close the target. Keep exactly ten distinct trial mechanisms, but do not confuse ten experiments with a fixed limit on the files to which a proven mechanism may later apply.

**Pasteable requirement text:**

> **FR, measured delivery feasibility:** After comparable baseline profiling and before retaining changes, and again after the ten trials, the evidence shall show each reading's measured fixed costs, retained setup/call/teardown work, available workers, indivisible-item limits, ranked remainder costs, non-overlapping demonstrated savings and optimistic ceilings separately, with any remaining time-budget gap; the ten trials shall remain required experiments rather than a claim that the ten slowest files alone form a sufficient delivery plan.
> **FR, conditional delivery routes:** If Reading A is selected, delivery shall choose and validate a feasible shard count and any needed large-item changes without assuming coverage loss is necessary; if Reading B is selected and a gap remains, the owner shall choose between applying an already-trialed mechanism to named remainder files, an explicitly approved collection-strategy replacement or ledgered coverage/cadence change, and stopping with Reading B NOT DEMONSTRATED, before work expands to those files or any new loss is retained; neither route shall credit test work moved to another per-push runner as a single-job execution saving.
> **Check:** The pre-landing and post-trial tables identify the residual gap with measured inputs and run links, any expanded scope or coverage change has the required recorded decision, and only final full-candidate hosted runs satisfying the selected reading can produce PASS.

For a single job, a useful necessary check is retained worker-seconds <= workers multiplied by (B/5 minus measured non-overlapping fixed overhead), provided the remaining time is positive. Passing that inequality is not sufficient: a long item, uneven scheduling or report overhead can still miss the target. For Reading A the same reasoning applies to each actual shard, with its own measured overhead and assignment. The owner need not answer the reading now to adopt these conditional requirements. Actual delivery acceptance remains blocked until that choice and the applicable coverage decisions are made. A safe stop closes the specification's escalation gap, not the unmet fivefold target.

## MEDIUM findings

All nine are real requirement or reporting gaps. The following checks are requirements for later execution, not tests run in this round.

### Changing worker placement can expose shared state (INV-004)

The guard benchmark's module-local result list and the module registration at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/worktree_cleanup/conftest.py`, lines 26-37, demonstrate process-local state, not an observed failure. Accept A's full failure log. Amend B's reuse of differently configured final runs: a different worker count cannot silently enter a final timing sample that promises fixed resources and placement.

> **NFR, placement regression screening:** Log every failed kept test throughout the experiment window and block acceptance on unexplained failures; compare outcomes and cleanup for the same candidate under at least two declared worker/shard placements, including failure cleanup, using separate correctness runs unless an already-planned run has exactly the required candidate and inputs.
> **Check:** Placement-varied runs reconcile per identifier, the final timing arm keeps fixed resources and placement, and no unexplained failure is hidden; five green runs are described as screening only, since a 10-percent independent failure can be missed with probability 0.9^5, about 59 percent, with residual flake risk held by the owner under the agreed repeatability rule.

### A later lane must test the target branch (INV-007)

The branch policy at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/CLAUDE.md`, lines 126-135, makes integration the pull-request target. The existing workflow triggers pushes to integration, master and staging. GitHub's [event documentation](https://docs.github.com/actions/using-workflows/events-that-trigger-workflows), independently searched and extracted, says schedules run on the default branch. I did not verify the live default branch. That is unnecessary to establish that an unspecified scheduled checkout does not promise integration coverage.

Accept A's explicit tested branch and B's push-based simple option; do not require one particular workflow-file layout merely to avoid an identity-test update.

> **FR, later-lane branch coverage:** Every approved later lane shall name its tested branch, trigger, responsible person and failure response; a merge-only replacement shall test the pushed integration commit, and any scheduled alternative shall explicitly check out the approved target branch and record the actual tested commit rather than rely on the default checkout.
> **Check:** Destination run evidence contains the intended integration commit and moved identifiers; a separate later-lane result remains visible and owned even when that lane is intentionally absent from a pull-request summary.

### Comparing two current selections cannot detect deleted tests (INV-010)

Accept the machine-readable ledger and B's single human-and-machine source. **Replace both advocates' exception for later deletions.** Their text acknowledges the reported hole but leaves it open: removing a test function or row from an existing file removes it from both current selections. Ordinary review is not the promised ongoing mechanical check.

> **FR, durable disappearance detection:** Keep the accepted expected-identifier manifest independently versioned and compare each run against it after only approved ledger and rename-map transformations; any missing known identifier, whether deleted, ignored, deselected or unassigned, shall fail unless its removal is explicitly recorded, and manifest updates shall be reviewed rather than automatically regenerated from the candidate selection.
> **Check:** Removing one test function or parameter row without changing the file assignment fails; an authorized ledger entry or one-to-one rename map explains that exact difference, while new collected identifiers are retained and incorporated through a reviewed manifest update.

This protects the previously accepted suite after the issue closes. It does not claim to detect every newly written function that never matches test discovery. Changes to discovery configuration, generators and manifest updates must remain visible in review; the non-importing file inventory separately catches eligible new files omitted by the selector.

### A perfect vote score is not complete requirement coverage (INV-012)

Accept A's and B's explicit assumption mapping, but extend the check to the actual denominator and adopted tie text. The comparison at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/diff-analysis.md` lists 60 structural/content/conflict/assumption rows, including six assumptions not promoted to votes. The score at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/debate/convergence-round2.md` covers 54. The calculator at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/debate/convergence.py` counts shared ties and excludes unique-contribution votes from that score.

> **NFR, complete decision accounting:** Report 54 voted rows separately from the six unscored assumptions, map all six assumptions to a checking requirement or an open owner decision, and give shared ties explicit adopted text rather than treat equal vote labels as implementation instructions.
> **Check:** The merged specification records approval/cadence, check-name continuity, runner availability, identifier stability, placement independence and suite stability, plus actual text for the check-label tie and fresh benchmark measurement tie; it makes no claim that the vote score proves these assumptions or runtime correctness.

### Pruning rows can rename all following identifiers (INV-016)

Accept A's rename-before-prune rule and B's collision check. Direct reads of the guard benchmark source found loop-index identifiers in all three generators for git commands, GitHub commands and escape payloads, not just the two named in the probe. Include repeated equal parameter values in the mapping policy rather than silently merging them.

> **FR, stable identities before pruning:** Freeze the baseline manifest and replace positional grid identifiers with stable case keys in a separate behavior-preserving change; generate a complete one-to-one old-to-new map from parameter values plus stable occurrence keys where equal rows repeat, reject unmatched or colliding mappings, and remap or invalidate timing data before pruning.
> **Check:** The identity-only change preserves parameter values, assertions, outcomes and multiplicity; the later prune's missing identifiers equal exactly its approved ledger entries under either reading.

### Automatic timing refresh can change the experiment (INV-022)

Accept A's committed timing input and B's documented manual regeneration command. Amend the freeze wording so a planned shard-count trial is allowed to change count, but not silently change its timing input or membership between repeat samples. Timing-input stability alone also does not prove the test tree stayed stable.

> **NFR, frozen comparisons:** Freeze and record the test-tree, timing-input, assignment-algorithm, resulting-assignment and resolved-tool fingerprints for every comparison arm; no automatic refresh or unrelated suite change may occur within an arm, and differences between arms shall be only declared experimental changes, with a new matched baseline required after unrelated changes.
> **Check:** Repeated final samples have identical fingerprints, shard-count trials share the frozen timing input with their declared count changes, and any regenerated timing input starts a new declared comparison rather than silently joining the old sample set.

### A fixed shard-count sweep can stop before a feasible count (INV-024)

Accept A's data-driven count and B's measured per-count collection. Replace A's fixed 0.9 prediction margin and its rule allowing NOT DEMONSTRATED only after marginal gains shrink. A hard concurrency bound or an indivisible item can stop the search while more hypothetical runners would still help. The seed arithmetic does not prove that eight shards suffice: using 3,130 estimated worker-seconds gives about 227 seconds with rounded 129-second overhead, whereas treating 4,340 worker-seconds of capacity as actual work gives about 265 seconds at eight and 238 seconds at ten. Neither is a measured total.

> **FR, evidence-led shard search:** Under Reading A, derive trial shard counts from measured work, per-shard setup/collection, indivisible-file/item limits and verified capacity; extend beyond four, six and eight when the data predict a feasible permitted count, or report the measured cost/capacity boundary and NOT DEMONSTRATED without claiming infeasibility from a truncated sweep.
> **Check:** The evidence shows the prediction, measured collection for each tried count, valid nonempty assignments and why the next useful count was tried or unavailable; Reading B receives no target credit from this search.

### Noise can flip a narrow target result (INV-025)

Accept A's and B's decision not to subtract a supposed maximum-of-shards bias: the longest shard is the actual Reading A quantity, and its extra variability is not a correction to deduct. Amend their borderline rule to express baseline uncertainty on the target scale, one fifth of baseline variation, rather than compare candidate margin with an unscaled baseline spread.

> **NFR, precommitted uncertainty rule:** Before candidate results, fix matched baseline/final sample counts, summary statistic, exclusions and a finite extension rule; report baseline variation divided by five alongside candidate-longest-shard variation, mark a result BORDERLINE when the observed ranges straddle the target boundary, and leave it NOT DEMONSTRATED if the predeclared extension cannot resolve it.
> **Check:** Raw samples, median, target margin, scaled baseline spread, candidate spread and all extension runs are published without selecting a favorable historical baseline, subtracting maximum-of-shards noise or changing shard membership within a final arm; apply the same rule to J under Reading B.

### A short shard does not prove shorter developer waiting (INV-026)

Accept A's and B's separate W verdict and bounding-job report. Amend the measurement boundary to include all required jobs, not just shards and their gate, and distinguish W from waiting that begins at submission. Do not silently make W a new acceptance target.

> **NFR, separate feedback-time claims:** Under both readings, publish L or J, W through the last required result, submission-to-required-results time, queue delay, each sibling job's duration and total runner work from the same baseline and final runs; report the fivefold verdict for each comparable measure separately and identify the job or queue that bounds overall feedback.
> **Check:** A passing L or J with failing W is labeled a test-job speedup, not fivefold faster developer feedback; whether W is also an acceptance target remains an explicit owner decision, and later-trigger lanes are reported separately from per-event waiting.

## Final position

Take the following into the merged specification:

- **From A, the architecture proposal:** one discoverable assignment source when Reading A is chosen, default placement for new files, filtered file-level shard inputs, local rerun parity, preserved named checks and ongoing completeness enforcement. Use a committed, frozen timing input, not a live cross-run refresh. Keep the measured residual-work argument as a feasibility gate, not a promise.
- **From B, the simplification proposal:** one readable and machine-readable four-action ledger, reversible changes that do not mix coverage reduction with workflow restructuring, matched baseline instrumentation, permanent workflow regression tests, ranked remainder costs and owner escalation before expanded losses. Land retained low-risk simplifications before final balancing; independent coverage-preserving trials need not wait.
- **From C, the test-quality proposal:** separate reading verdicts with NOT DEMONSTRATED instead of substitution, ten real mechanism trials with disjoint primary manifests and representative multi-file scheduling batches, behavior and failure-sensitivity proof, private mutable fixture state, real benchmark execution plus its actual rejection path, complete identifier/outcome/multiplicity accounting, destination execution evidence and no inferred coverage approval.
- **From this round:** the four HIGH closing requirements and all nine MEDIUM requirements above. The durable expected manifest and complete execution records are essential companions to the cheap file-assignment check. Requirements are not considered implemented merely because the debate votes FIX.

Drop the following:

- Unconditional acceptance of skipped or absent required work, name-only check preservation, count-only serial protection and reliance on `--ignore` for explicit arguments.
- A second whole-suite collection on every push, an unmeasured ten-second check promise, and the claim that file-level assignment detects loss of an individual row.
- The later-deletion exception to ongoing completeness enforcement and automatic replacement of the expected manifest from whatever the candidate happens to collect.
- Global swarm-marker exclusion, unused-marker-based tier selection, untried rows counted among ten experiments, arbitrary collection-saving ceilings and an automatic claim that eight shards suffice.
- Shared mutable repository reuse justified only by resetting remote references, removal of the real benchmark assertion while retaining its independent control, and use of a historical maximum to prove the cause or impossibility of another run's cost.

## Remaining disagreements

1. **Durable deletion detection:** A and B accept later deletions as ordinary-review risk. I do not accept that as closure of an ongoing completeness guarantee. Keep the independent versioned expected manifest and an exact missing-row acceptance check.
2. **File-list versus hook delivery:** I retain filtered explicit file lists as the first design, with the serial import refusal as a separate last defense. B's hook may replace that route only after equivalent exclusion, import-boundary and timing evidence, not because adding a hook is assumed smaller.
3. **Cross-lane placement:** I agree with B that a report-only comparison may run in Test Summary under Reading B. I reject A's requirement to place a comparison of independent finished lanes wholly inside J unless the added wait is explicitly accepted and counted. No test work or second collection may be offloaded under that exception.
4. **Timing versus correctness samples:** Placement-varied correctness runs cannot silently become matched final timing runs. I reject arbitrary ten-second and 0.9-headroom requirements as mandatory acceptance facts; record a justified budget and uncertainty rule before results instead.
5. **Duplicate equivalence:** I retain ordinary reviewer approval only for demonstrated preservation of behavior, trigger coverage and blocking status. Equal identifiers and green outcomes alone do not establish that different execution settings protect the same failure modes. Real loss and weaker guard sampling still need the designated approval.
6. **Owner choices remain open:** Whether splitting counts, which later coverage changes are allowed, who may approve them, the final baseline/repeatability rule and whether developer waiting is itself a target are not settled by this document. A conditional requirement closes a planning gap, not those decisions or the actual speed target.

No tests, hosted runs, git writes, secret inspection or application changes were performed. The Context7 documentation lookup failed with a monthly-quota response and was not retried; public GitHub pages were searched and extracted instead. The exact CI pytest build, live branch-protection settings, runner concurrency and current performance remain unverified. Those are implementation evidence still required, not accepted risks or passing results.
