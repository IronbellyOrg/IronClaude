# Adversarial Debate Transcript

## Metadata
- Depth: deep
- Mode: B (3 variants generated from the seed brief); blind (variants anonymized as A, B, C; model and persona stripped from the copies the debate used)
- Rounds completed: 3 (Round 1 parallel statements, Round 2 sequential rebuttals, Round 2.5 invariant probe, Round 3 final arguments)
- Convergence achieved: 100.0% of the 54 scored points agreed by at least 2 of 3 advocates (96.3% when a shared TIE is not counted as agreement: S-003 and X-006 are agreed as TIE)
- Convergence threshold: 75%
- Convergence history: Round 1 87.0% (strict, TIE not counted); Round 2 100.0%; Round 3 100.0%
- Focus areas: All
- Advocate count: 3
- Taxonomy coverage: L1 8 points, L2 16 points, L3 30 points; all three levels covered in every round (taxonomy gate passed)
- Invariant probe: 28 findings, 4 HIGH UNADDRESSED after Round 2.5 blocked convergence; Round 3 closed all four with requirement text (3 of 3 advocates FIX); see `invariant-probe.md`
- Tooling: per-point agreement computed by `debate/convergence.py` from the `roundN-{A,B,C}-positions.tsv` files (later rounds overlay earlier ones). Round 2 changed the script so that a TIE shared by two advocates counts as agreement; Round 1 was computed before that change and is reported strict.
- Agent failures and omissions: advocate C's first Round 1 pass left out X-001..X-008 and A-001..A-007. [OMISSION] Advocate C did not address X-001..X-008 and A-001..A-007 in its first pass; one retry completed them (the retry rule of the protocol). Final Round 1 coverage is complete (54 of 54 points, no omissions in later rounds).
- Note on the agent-spec: the caller passed single-quoted instructions (`model:persona:'text'`) while the adversarial skill text asks for double quotes; single quotes were accepted as the instruction delimiter and no instruction was lost.

## Round 1: Advocate Statements

### Variant A Advocate

#### Round 1, advocate for Variant A (persona: architect; focus: maintainability and extension scaffolding)

##### Position summary
Variant A is the only spec that treats the speed-up as something that must survive the next hundred test files: it names three small parts (a per-test timing record, a partition that decides where each test runs, and a completeness check that fails the workflow if a test goes missing) and gives each a clear input and output (section 3, boundary table). It also gets the swarm exclusion right where Variant B would silently drop tests (S-06), and it shows the arithmetic that proves Reading B (one job only) cannot be met from the ten slowest files alone. It loses to Variant C on batch disjointness, on the "100 s item is a hard floor" claim and on marker evidence, and to Variant B on the ledger vocabulary and execution order; those should be merged in.

##### Steelman of Variant B
Variant B's strongest argument is that the slowness is "mostly accumulated test debt, not missing infrastructure" (section 1, "This variant's reading of the problem"), so the right first move is to delete waste in small reversible steps before building a job matrix (G2). It backs this with an explicit execution order (section 5, "Ordering principle": S-06, S-03, S-10, S-05, S-04 first, sharding last) and steelmans the opposite order fairly before rejecting it, because a matrix balanced against durations that are about to change is wasted work. It gets right: the ledger has a fourth action, "reduce" (section 7), which A's ledger lacks; a "Still covered by" field that makes approval mechanical; a per-item ceiling derived from the target (FR-009); the point that timing flags themselves cost time, so the baseline must use the same flags (section 6); the note that `-v` also sits in `addopts` at `pyproject.toml` line 113; and R10, "measure first, report to the owner before any large drop". It also states plainly that a matrix "is more CI to maintain, not less" (section 2), which is the honest cost of A's preferred lever.

##### Steelman of Variant C
Variant C's strongest argument is epistemic discipline: an unmeasured reading is "NOT DEMONSTRATED, never PASS by substitution" (FR-001), "no design may turn an unanswered decision into an assumed acceptance rule" (section 9), and every strategy must have "an actual bounded trial and a rejection record, not a forecast presented as a result" (section 6). It gets right: primary batches "must be disjoint at saved test-identifier level" (section 5), which is the literal reading of REQ-1420004 "different batches"; the correction that "a roughly 100 s item is below the approximately 244 s limit" and that 544 s is accumulated work, not a single-worker floor (section 2); reconciliation by execution multiplicity and by seven outcome categories (section 6); separating elapsed saving from total runner work (section 7); a "Fair alternative" line per strategy; and two strategies grounded in code the others did not read (module-scope `CliRunner().invoke` in `tests/cli/reflect/test_shadow_exit_script.py`, incidental sleeps in `tests/unit/test_ccsession_tiers.py`). It also refuses to assume runner capacity (NFR-005), which matters because repo visibility is itself unverified (A-007).

##### Strengths claimed
1. **The speed-up is designed not to decay (S-002, U-001, G3).** A is the only variant with a component model: timing record, partition, completeness check, each with input, output and reader (section 3, boundary table), plus four "change in one place" extension points (mark a test with a tier marker; add a file and it gets the default duration; change shard count in one number; drop a test with one ledger row). It names and rejects the cheaper alternative fairly: an inline file list in `test.yml` "rots the first time someone adds a test file, and nothing notices". B and C give flat requirement lists; neither says where the partition decision lives, so a later contributor cannot find it. A's FR-004 AC ("a reviewer can name the one file or marker that decides where a given test runs; no file list is duplicated between workflow YAML and another file") is the only testable maintainability rule in the three specs.
2. **The completeness check is a runtime guard, not a one-time report (C-007).** A's FR-006 makes the workflow fail when the per-push union plus moved tiers differs from collected minus ledgered drops, or a test runs in two shards, with a falsifiable AC (delete one test from the partition output, the check must fail). B's FR-013 and C's FR-005/FR-006 check this once at evaluation time; after the PR merges, nothing stops the next contributor's file from falling out of every shard. A runtime check is what turns the ledger into an invariant.
3. **Swarm exclusion scoped correctly (X-001, C-013, U-002).** A's S-06: "limited to node ids the matrix actually collects; marked tests outside `tests/swarm/` would otherwise be lost, because the matrix only runs `tests/swarm/`". I re-checked: `.github/workflows/test.yml` line 80 runs `pytest tests/swarm/ -m ${{ matrix.marker }}`, and a grep for `pytest.mark.(inv|imm)` finds 36 marks in four `tests/pr_submit/` files (`test_auggie_fallback.py` 12, `test_detection_contract.py` 13, `test_loop_guard.py` 4, `test_review_retrigger.py` 7). B's FR-006 ("the after big job collects zero items marked `imm` or `inv`") would remove those tests from every CI job.
4. **Reading B gets an explicit boundary rule (C-005, U-003).** A section 2: moving tests to another per-push job "is a split in disguise and does not count"; merge-only or nightly moves count but are ledgered moves; the owner confirms (D2). B leaves the question fully open; C says moved work "cannot be credited". A's rule is concrete enough to plan against and still routed to the owner, so it does not violate C's own U-015 rule.
5. **The arithmetic reconciles and shows Reading B's shape (S-008, U-004, C-017).** "B1 to B5 together are 402 + 370 + 414 + 633 + 181 = 2,000 ... leaves about 1,130 (B9), about 282 s on 4 workers, matching the brief's about 280 s. So [B] cannot be met by working on the ten slowest files alone" (section 5). B says Reading B needs "all of" S-03 to S-10 without sums; C has no sums in the strategy section.
6. **Every one of the ten slow files has a strategy (C-003).** A maps all ten (B1 to B5). C leaves `test_release_protocol.py` (107 s) and `test_launch_level_pre_push.py` (228 s) with no strategy, about 335 worker-seconds unaddressed.
7. **Check-name continuity with a stated preference (C-012).** FR-010 and D5 keep "Test on Python 3.10" as a gate job over the shards, naming `tests/identity/conftest.py` line 18, `test_staging_parity.py` and `branch-protection.md` line 138. C names no file at all (NFR-010 is generic).
8. **Benchmark negative control is named (C-011).** A's S-03 requires `test_speed_large_limit_catches_10x_slower_guard` (guard file line 1327) to still pass; B does not mention it.
9. **New and stale data handled with testable checks (C-021).** FR-005 (throwaway file must appear in exactly one shard in a dry run) and NFR-006 (deliberately stale timing file must still pass the completeness check) are falsifiable; B's NFR-007 and C's NFR-009 state the goal without a dry-run AC.
10. **Local reproduction of one shard (C-025, U-005).** FR-014: one documented command, recorded in `docs/developer-guide/test-suite-and-ci.md`, collects the same node ids as the CI shard. This is what keeps a sharded CI debuggable.

##### Weaknesses identified in B and in C
Variant B:
1. **FR-006 would silently lose tests (X-001).** "The big job excludes them" plus the check "zero items marked `imm` or `inv`" removes the 36 `tests/pr_submit/` marked tests from CI entirely, since the matrix only runs `tests/swarm/`. B's own R9 calls the overlap UNVERIFIED but its FR still mandates the exclusion.
2. **No mechanism that keeps the gain (S-002).** B's NFR-007 asks for a refresh trigger but no requirement says where shard and tier membership is decided, and FR-013 is an evaluation artifact, not a workflow guard; a later file can drop out of every lane unnoticed.
3. **FR-014 allows "not tried, why" (X-007).** REQ-1420004 says "Record the results and risks of testing 10 strategies"; a "not tried" row records no test result. A and C both require an actual run.
4. **Markers that do not select anything (X-005).** S-07's batch lists `performance`, `nfr_benchmark`, `gate_performance`; per the diff analysis only `gate_performance` (and `slow`, once) has any use, so the batch as written is mostly empty. (A shares this error; see concessions.)
5. **No negative control for the speed test (C-011).** Option (a) lowers `LARGE_RUNS` without requiring the 10x-slower control to keep failing a bad guard.
6. **Reading B quantity left fully open (C-005, X-004).** "Whether a moved test still counts" is D2 with no proposed rule, so planning under B cannot start until the owner answers.

Variant C:
1. **One file per strategy produces weak experiments (C-001, C-003).** Work-stealing (S-01) trialed on one file (`test_closeout_protocol.py`) measures almost nothing: the scheduler's effect is on the run's idle tail across many files. Sharding (S-02) trialed on one 238 s file by identifier slices "may still pay full module import cost", which C itself admits; the trial cannot tell whether sharding works on the suite. Disjointness was bought at the price of meaningful trials.
2. **Two slow files and collection have no strategy (C-003, C-014).** `test_release_protocol.py` and `test_launch_level_pre_push.py` (about 335 worker-seconds) get nothing; collection is folded into S-04 instead of being its own lever, though it is the only fixed cost Reading B can cut.
3. **No maintainability structure (S-002).** NFR-009 says "selection must handle new tests safely" but nothing says where selection lives or how it is checked after merge; FR-006 is an acceptance check, not a workflow guard.
4. **Check names are generic (C-012).** NFR-010 names no file, though `tests/identity/conftest.py` line 18 and `branch-protection.md` line 138 are load-bearing and verified.
5. **No early-stop requirement (C-019).** `--maxfail=3` is not mentioned; a sharded run without a per-shard stop burns all shards on a broken commit.
6. **Move between required lanes needs approval (X-003).** Requiring owner or ledger approval to move a verified duplicate into its existing required lane adds a human gate where protection is unchanged; a mechanical completeness check is the better proof.

##### Concessions about Variant A
1. **Batches overlap, which strains REQ-1420004 "different batches" (S-007).** B10 is the whole suite, B9 is the remainder, B7 is collection, and B8 may contain B1. "The ledger counts a test once" fixes double counting of savings but not the requirement that the ten trials run on different batches. C's disjoint node-id manifest is better; A's batch table should be kept but made disjoint (S-02 measured on a disjoint slice, its whole-suite run treated as combined validation, as C's section 5 says).
2. **"100 s items are a floor" is overstated (X-002, C-016).** C is right: a 100 s item is below the 244 s limit; with worksteal or item-level scheduling it does not by itself block Reading A. The real reason to fix S-03 first is wasted worker time and flake risk, not a hard floor.
3. **Tier markers mostly do not exist in use (X-005).** A's B8 and FR-004 name `performance`, `slow`, `nfr_benchmark`, `gate_performance` "first"; per the diff analysis only `gate_performance` and one `slow` are used, and the four speed cases carry none. FR-004's rule (registered marker first, new one only if needed) still stands, but B8 must be defined by node ids, not by those markers.
4. **Ledger vocabulary misses "reduce" (X-008).** S-03 option (a) is a reduction that none of drop, merge, move covers. Adopt B's fourth action.
5. **"No extra approval" for moves between per-push jobs is too loose as written (X-003).** It is safe only when the runtime completeness check proves the destination collects the node ids; without that check C's demand for selection proof is right. B's reviewer-approval middle path is acceptable.
6. **Risk of overbuilding.** Three named components can become more code than a one-time speed fix needs. A itself says the design step "may drop any of them if it shows a simpler way to keep G3" (section 10); I hold to that: under Reading B the partition degenerates to a per-push list plus tier lanes, and the components can be one short script plus one workflow step.
7. **Speed-case cost not reconciled (X-006).** A cites 0.5 to 0.9 s per run (at most 360 s for 400 runs) beside the brief's 402 s without noticing the gap; the file's own comment (idle 893.9 ms vs 998.6 ms under `-n auto`) suggests contention inflation. S-03 savings must come from a fresh measurement.
8. **No-reading verdict rule is weaker than C's.** A tags [A]/[B] but does not say an unmeasured reading is "NOT DEMONSTRATED"; C's FR-001 should be adopted.

##### Shared-assumption responses
- **A-001 (implementer can start every needed GitHub run): QUALIFY.** Holds only if the plan names who triggers runs and how many (`workflow_dispatch` exists, `test.yml` line 8; the brief says only the coordinator pushes outward). The plan must list the run budget (3 baseline, per-strategy pairs, K sweep, 5 green repeats) and route triggering through the coordinator.
- **A-002 (the old check name would no longer carry the measured time): ACCEPT.** Under Reading A a gate job named "Test on Python 3.10" lasts seconds; the spec must say openly that the measured quantity is the longest shard (A FR-013) and that the gate name is a reporting surface, and the owner confirms this together with D1.
- **A-003 (sibling jobs finish inside the target): ACCEPT.** "Test Summary" needs all four jobs; the developer waits for the slowest. A's "whole-workflow wall time ... for information" (section 6) is too weak; lint (with the serial hook step), doctor-check and swarm lanes must be timed in the baseline and reported beside the target.
- **A-004 (3,130 matched worker-seconds is the total work): QUALIFY.** About 1,200 worker-seconds of the 4-worker capacity are unexplained (idle tail, start-up or unmatched); shard arithmetic is only a lower bound until FR-002 measures per-test totals, and K must be chosen from those totals.
- **A-005 (times under 4-worker contention transfer to other lanes), CONTRADICTED: ACCEPT the contradiction.** The guard file's own idle vs `-n auto` figures show contention inflation; every per-lane saving is re-measured in its destination lane, and A's S-03 arithmetic (362 s at N=10) is a ceiling, not a forecast.
- **A-006 (restructuring CI files is safe for the repo's own tests): ACCEPT as a new requirement.** Verified: `tests/identity/test_github_files_and_floors.py` lines 58-66 require every role value in `test.yml`'s `push` and `pull_request` branch lists; a new nightly or merge-only workflow is not in `_WORKFLOWS` (lines 30-34), so it is unchecked unless added. Add an FR: `tests/identity/` passes on the restructured workflow, and any new workflow is either added to `_WORKFLOWS` or its exemption stated.
- **A-007 (free 4-vCPU standard runners, public repo): QUALIFY.** The workflow comment (`test.yml` line 41) says public-repo runners, but project CLAUDE.md calls `origin` a private fork; visibility, minutes cost and per-job CPU must be checked before Reading A relies on a free matrix, and actual CPU and memory recorded per run (C's NFR-005).

### Variant B Advocate

#### Round 1, advocate for Variant B (persona: refactorer)

##### Position summary
Variant B is the best base for the final spec because it treats the slow job as accumulated test debt and orders the work so the cheapest, most reversible fixes land first and new CI machinery (a job matrix) comes last and only if measurement says it is needed (B section 1 G2, section 5 "Ordering principle", NFR-006). It is wrong on one point that must be fixed before merge (the swarm marker exclusion, X-001) and too loose on another (allowing "not tried" strategy rows, X-007); both should be taken from A and C respectively.

##### Steelman of Variant A
Variant A's strongest argument is durability: a 5x gain that decays the first time someone adds a slow test file is not a real gain. Its three named parts (a timing record, a partition that decides where each test runs, and a completeness check that fails the workflow if a test silently stops running; A section 3 table) give every later contributor one place to change, and its goal G3 ("a new slow test or a new test file must land in the right place ... without a person editing a list by hand") is the one goal no other variant states. A is also the most careful variant on two concrete facts: it limits the swarm exclusion to "node ids the matrix actually collects" because marked tests exist outside `tests/swarm/` (A S-06; confirmed: `tests/pr_submit/` has 36 `imm`/`inv` marks across four files, and `test.yml` line 80 runs only `tests/swarm/`), and it keeps the deterministic negative control `test_speed_large_limit_catches_10x_slower_guard` as a condition for cutting benchmark runs (A S-03). Its combination arithmetic (A section 5, 2,000 + 1,130 worker-seconds, about 282 s left on 4 workers) is the only one that shows, with sums that reconcile, why Reading B cannot be met by the ten slowest files alone. Finally, it gives a concrete proposed rule for Reading B (moving tests into another per-push job is "a split in disguise"), so the owner has something to confirm rather than an open question.

##### Steelman of Variant C
Variant C's strongest argument is evidential honesty: it never lets a forecast, a substitution or an unanswered owner decision pass as a result. It reports both verdicts separately and marks the unavailable one "NOT DEMONSTRATED, never PASS by substitution" (C FR-001), requires an actual bounded trial for every one of the ten strategies (C FR-003, section 6 "not a forecast presented as a result"), which is the literal reading of REQ-1420004 "testing 10 strategies", and keeps the ten batches disjoint at node-id level so "different batches" is checkable (C section 5). C is also the variant most grounded in code it read: the module-scope `CliRunner().invoke` in `test_shadow_exit_script.py`, the per-fixture bare plus working repo with commit and fetch in `test_issue_orca_worktree.py`, and the stream-start sleeps versus real cooldown waits in `test_ccsession_tiers.py` (C S-08 to S-10; verified in the diff analysis, C-027). Its correction of the "100 s item is a floor" claim (C section 2) is right: an item shorter than the per-shard limit is not a floor by itself. And its separation of target-job time from total runner work (C section 7 "A moved check saves target-job time but not necessarily total runner work") prevents a tier move from being reported as a real speed-up.

##### Strengths claimed
1. **The only explicit, argued execution order (C-002, U-007).** B section 5 "Ordering principle": "Remove waste first, restructure last: S-06, S-03, S-10, S-05 and S-04 are local and reversible and help under both readings; S-01 is one flag; S-02 adds machinery and is only for Reading A after the others are measured." It steelmans the opposite order (sharding first "touches no test logic and cannot lose coverage") and rejects it for a concrete reason: "a matrix built before the debt is removed would be balanced against durations that are about to change." A only hints at order (A D1 "Neutral order ... S-03, S-04, S-05 first"); C has none (each strategy trialled alone, C FR-012). An implementation plan needs an order; B is the only variant that supplies one with its reason.
2. **Goal G2 makes "least new machinery" a requirement, not a preference (S-004).** B G2: "Get there mainly by removing waste and duplicated work in the tests themselves, in small reversible steps, before adding new CI machinery. New machinery (a job matrix) is allowed but must be justified by measured need." B G3: "Leave the suite simpler than it is now." Under Reading B the matrix counts for nothing; under Reading A it still needs S-03 and S-04 first (A S-02 risk says the same). B is the only variant whose goals stop the work from growing CI surface before it is needed.
3. **Small, reversible, unmixed steps are checkable (NFR-006).** B NFR-006: "No change mixes a test reduction with a CI restructure", with the check "each strategy row in the results table links its own change and its own runs." A NFR-008 asks for separable commits; only B forbids mixing a coverage change with a workflow change, which is what makes a revert safe.
4. **The ledger vocabulary covers what the strategies actually do (X-008, S-009).** B section 7 has four actions, "drop, merge, move, reduce", where reduce means "still runs but checks less, such as fewer timed runs in S-03". A's ledger allows only drop, merge or move, yet A's own S-03 option (a) is a reduction. B's ledger table also has "Protection lost", "Still covered by" and "Revert path" columns, and the rule "No entry is approved on estimated time saved alone."
5. **The baseline rule controls for the measurement tool itself (C-008, U-009).** B section 6: "Turning on timing output (FR-001) may itself cost time; the baseline uses the same reporting flags as the after run, or is measured both with and without, so a flag change is not counted as a gain", and the runner image is read from each "Set up job" log. Neither A nor C names this trap, and it matters because FR-001 changes the command line.
6. **A per-item ceiling derived from the target (U-006, FR-009).** B FR-009: "No single test item in the measured job (or in any shard under [A]) runs longer than a ceiling the design derives from the target", checked on the after `--durations` artifact. This is one cheap mechanical check that stops a new 100-run benchmark from quietly reappearing, which delivers much of A's G3 durability without a partition component.
7. **The benchmark argument is grounded in the file's own measurements (C-010).** B S-03 quotes the code comment: worst observed CI max 1,166 ms against a 3.5 s limit (`tests/hooks/test_launch_level_guard.py` lines 1033-1046, re-read this round: "idle serial 893.9 ms, full suite under -n auto 998.6 ms, CI's own pre-skip failing worst 1166.0 ms"). That gives a 3x margin, which is why a few runs per push catch a gross regression and the 100-run tail check can live in a lane built for it. B NFR-002 also bans `continue-on-error` along with reruns, which A does not.
8. **Concrete approval split that keeps the owner out of routine work but in on real losses (C-006, X-003).** B section 7: reviewers approve moves and reductions that still have a "Still covered by" value; the owner approves drops with "none" and "any reduction of tests for a guard or security hook", quoted from chat or dashboard; the owner's 2026-12-16 words are read as "permission for the category, not as approval of each specific drop." This sits between A (no approval for per-push moves) and C (owner approves every coverage-touching change until a delegate is named), and puts owner attention where protection is actually lost.
9. **Cheapest strategy included on purpose (C-020, U-008).** B S-10 replaces `-v` with `-q -rfE` and notes `-v` is also in `addopts` at `pyproject.toml` line 113, so the CI command must override it. Its saving is honestly marked "may be near zero"; its value is that it is a one-line, zero-risk experiment and makes a 45,032-line log readable, with NFR-008 keeping failure output.

##### Weaknesses identified in A and in C

**Variant A**
1. **Partition component is machinery before need (S-002, U-001).** A requires a partition source of truth (FR-004), automatic placement of new tests (FR-005) and an automatic timing refresh (NFR-006) under both readings, yet A itself says "Under [B] the partition degenerates to 'per-push list plus tier lanes'" (A section 3). Building and owning a partition step before the owner says splitting counts is speculative work. Keep A's completeness check; defer the partition to Reading A.
2. **Ledger cannot record its own S-03 option (X-008).** A section 7 allows "drop, merge ..., or move" only; A S-03 (a) "fewer runs per push (N)" is none of these.
3. **Marker-based timing tier relies on markers nobody uses (X-005).** A B8 and FR-004 name `performance`, `slow`, `nfr_benchmark`, `gate_performance` "first", but per the diff analysis only `gate_performance` has real uses, `slow` has one, and the 402 s speed cases carry none. (B shares this error; see concessions.)
4. **No execution order (C-002).** "Neutral order ... S-03, S-04, S-05 first" sits only inside D1; the remaining seven strategies have no stated sequence.
5. **Approval gap for per-push moves (X-003).** "Move between per-push jobs ... recorded but no extra approval, since protection is unchanged" assumes what the completeness check is supposed to prove; at least a reviewer should sign off.

**Variant C**
1. **One-file batches distort two strategies (C-001, S-007).** C trials `--dist worksteal` on one file (`test_closeout_protocol.py`) and matrix sharding on one file (`test_ccsession_tag.py`). Both are whole-run scheduling changes; a one-file trial cannot show tail balancing across 1,006 files, and C itself admits "identifier slices of this single file may still pay full module import cost" (C S-02). Disjointness is satisfied on paper at the cost of a meaningless measurement.
2. **Two of the ten slowest files get no strategy (C-003).** `test_release_protocol.py` (107 s) and `test_launch_level_pre_push.py` (228 s) have no batch, about 335 worker-seconds unaddressed, which matters most under Reading B where A's arithmetic shows every second counts.
3. **No execution order and no combination arithmetic (C-002, S-008).** C trials each strategy alone, then combines (FR-012), but never says which lands first; the Reading B warning sits only in section 8.
4. **Approval friction for zero-risk changes (X-003, C-006).** "Moving a verified duplicate to its existing required lane still needs ledger approval and selection proof; it is not silently exempt." Proof yes; owner approval for removing a proven duplicate is process cost with no protection gained.
5. **No numeric baseline rule (C-008).** C fixes only that the rule is "fixed before seeing candidate results"; it gives no sample count, so the plan step must invent one.
6. **Silent on early stop and output flags (C-019, C-020).** `--maxfail=3` and `-v` are not mentioned, though both are on the current command line (`test.yml` line 47).


##### Concessions about Variant B
1. **FR-006 is wrong and would delete coverage (X-001, U-002).** B FR-006 says "The big job excludes them" and checks that "the after big job collects zero items marked `imm` or `inv`". Re-checked this round: `@pytest.mark.imm`/`inv` appear 36 times in `tests/pr_submit/` (`test_auggie_fallback.py` 12, `test_detection_contract.py` 13, `test_loop_guard.py` 4, `test_review_retrigger.py` 7), and the swarm matrix runs only `pytest tests/swarm/ -m <marker>` (`test.yml` line 80). B's rule would remove those tests from every CI job. A's S-06 rule (exclude only node ids the matrix actually collects) must replace B's FR-006. B's own R9 flagged the overlap as UNVERIFIED but FR-006 did not wait for it.
2. **"Not tried, why" does not satisfy REQ-1420004 (X-007, C-022).** The criterion says "testing 10 strategies". B FR-014 allows a row with "not tried, why". C's rule (an actual bounded trial and a rejection record for every strategy) should replace it.
3. **Batches overlap (S-007).** B's S-07 batch includes "whatever S-03 and S-04 move" and S-10's batch is the whole run's reporting path; that is not "different batches". C's disjoint node-id manifests are the better rule, applied with a whole-run batch allowed for the two scheduling strategies (S-01, S-02) and recorded as such.
4. **Negative control omitted (C-011).** B S-03 argues fewer runs are enough but never requires `test_speed_large_limit_catches_10x_slower_guard` to keep passing; the file comment itself relies on "the deterministic negative control below". A's S-03 condition must be added.
5. **Unused markers named (X-005).** B S-07 lists `performance` and `nfr_benchmark` as tier selectors, while B's own front matter found `pytest.mark.slow` used once and the diff analysis found no use of the other two. The tier must select by file or node id (C's approach) or add markers to the actual tests.
6. **The 100 s "floor" was overstated (X-002, C-016).** B section 2 says the four ~100 s items "must be split, reduced or moved first". C is right that a 100 s item is below the ~244 s limit; it becomes a floor only together with ~39 s setup and per-shard collection. The requirement should be B's FR-009 ceiling measured on real timers, not a blanket "must split".
7. **Two figures for the speed cases left unreconciled (X-006).** B quotes both "about 4 minutes" (file line 1031) and "about 402 worker-seconds" without noting that the 402 s likely includes contention. Same flaw in A and C.
8. **D2 left fully open (C-005, X-004).** B gives the owner no proposed rule on whether moved tests count under Reading B. A's "split in disguise" rule plus C's "report moved work separately as a coverage change" together make a better proposal for the owner to confirm.
9. **Setup-reuse mechanism lumped across five files (C-003).** B S-09 assumes one mechanism (shared setup) for five files; C's direct reads show at least three different mechanisms (fixture rebuild, import-time call, sleeps). C's grounded mechanisms should be incorporated as sub-hypotheses.
10. **NFR-004 fixture inventory is busywork (U-010).** Listing every session-scoped fixture adds a document nobody checks; per-shard cost already shows in the FR-001 timers. I would drop it.

##### Shared-assumption responses
- **A-001 (implementer can start any GitHub run at will): QUALIFY.** `workflow_dispatch` exists (`test.yml` line 8), but the brief says "Only the coordinator pushes outward"; the spec must say who triggers each run set (baseline, per strategy, K sweep, repeat runs) and route requests through the coordinator.
- **A-002 (after a split "Test on Python 3.10" is a seconds-long gate job, so the measured quantity is silently redefined): QUALIFY.** Keeping the name as a gate job (B FR-011, A FR-010) is right for branch protection, but the spec must state openly that under Reading A the measured number is the slowest shard (plus workflow span reported beside it) and have the owner confirm that substitution as part of D1.
- **A-003 (sibling jobs `lint`, `doctor-check`, swarm matrix finish inside the target): REJECT.** "Test Summary" needs all four jobs (`test.yml` line 194, per diff analysis); their durations are unmeasured. Add a requirement to record them per run and report the developer wait as the slowest of all four.
- **A-004 (3,130 matched worker-seconds is the total test work): REJECT.** The brief's own numbers leave about 1,200 worker-seconds unmatched; shard arithmetic must use FR-001 per-test timers, not the log-timestamp total.
- **A-005 (per-item times measured under 4-worker contention hold in other lanes), CONTRADICTED: REJECT.** The guard file records 893.9 ms idle serial versus 998.6 ms under `-n auto` (lines 1036-1037, re-read this round); every moved or sharded item must be re-timed in its destination lane before a saving is claimed.
- **A-006 (restructuring CI files is safe for the repo's own tests): QUALIFY.** Safe only if every new or split workflow keeps the trigger branch lists that `tests/identity/test_github_files_and_floors.py` lines 30-66 parse (per diff analysis); add it to B FR-011's check alongside `tests/identity/`.
- **A-007 (free 4-vCPU standard runners, public repo): QUALIFY.** Use C NFR-005: record the actual CPU count, memory and queue delay per run; do not assume free capacity until repo visibility and the concurrent-job limit are checked.

### Variant C Advocate

#### Round 1: Variant C advocate, test quality review

##### Position summary
Variant C is the strongest starting point for protecting useful tests while measuring the speed target honestly: it checks behavior, missing work, changed outcomes and incomplete runs rather than treating fewer tests as success. It needs Variant A's concrete workflow checks and local rerun instructions, and Variant B's clearer repeat-run proposal and failure-output checks before it is ready for implementation.

Evidence names used below identify the three proposals, not their authors: Variant A, the component-led proposal at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/blind/variant-A.md`; Variant B, the waste-first proposal at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/blind/variant-B.md`; and Variant C, the behavior-and-evidence proposal at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/blind/variant-C.md`. Requirement and comparison identifiers below are traceability references, each attached to its plain-English meaning.

##### Steelman of Variant A
Variant A's strongest argument is that a one-time speed gain is not enough. Its Functional Requirements section separates timing records, assignment of tests to jobs, and a completeness check, with explicit inputs and outputs. Its automatic-placement requirement tests a newly added file, and its completeness requirement deliberately removes or duplicates an assignment to prove the check catches mistakes. These are stronger executable checks than C's mostly acceptance-time statements. Its stable-check-name requirement identifies the existing names and affected references, and its local-reproduction requirement makes individual jobs reproducible outside CI, the automated build system. I favor A on the component boundaries, ongoing completeness enforcement, stale-timing refresh and local reruns, while keeping implementation size proportional to the chosen design.

##### Steelman of Variant B
Variant B's strongest argument is that removing repeated work can be easier to maintain than adding more parallel jobs. Its Measurement and Evidence Plan proposes at least three comparable baseline runs, their median and spread, the same number of final runs, and matching measurement output so the measurement itself does not fake a gain. Its Small, reversible steps requirement separates test reduction from workflow restructuring. Its Failure signal kept requirement includes an intentionally failing test whose name and traceback remain visible. Its ledger explicitly calls fewer benchmark repetitions a reduction, not unchanged coverage. I favor B on that ledger vocabulary, the concrete repeat-run starting proposal, and failure-output verification. None of those strengths requires accepting B's claim that test reduction must precede every sharding trial.

##### Strengths claimed
1. **Two honest target verdicts.** The target-evaluation requirement says the unavailable interpretation is "NOT DEMONSTRATED, never PASS by substitution" (C, Functional Requirements, FR-001). The split-counts interpretation measures the longest required parallel job; the single-job interpretation measures one comparable job. Neither a quick combining job nor an unresolved owner decision becomes proof of fivefold improvement. This is stronger than merely mentioning both interpretations (comparison C-004).
2. **Protect failure detection, not counts alone.** C requires positive, negative, boundary and failure cases, an old-to-new assertion map, and checked failure sensitivity (Retained-test protection, FR-004). Its grid strategy keeps negative and boundary decision classes; its repeated-assertion strategy asks whether retained tests catch the same failure. Equal counts or visits to the same branch do not prove those properties (comparison C-018).
3. **Test incomplete and misleading success states.** Shard completeness requires every retained parallel-safe item and rejects missing or failed parallel jobs (FR-006). Reliable workflow result covers success, failure, skip, cancellation and incomplete jobs (NFR-010). Collection and outcome reconciliation counts repeated executions as well as unique test identifiers, separates unexpected passes and deselection, and states: "An interrupted run or early failure is incomplete evidence, not a faster successful suite." These checks address different false-success paths (comparisons C-007 and C-009).
4. **Preserve both halves of the benchmark check.** Benchmark integrity retains the actual large-input cases, timing assertion and deliberately slow control (FR-008). The benchmark strategy also requires merging worker-local evidence and recording reduced sensitivity if sampling shrinks. A control that rejects slow work cannot replace proof that the actual fast implementation still runs and is checked (comparison C-011).
5. **Avoid unnecessary coverage changes caused by bad floor arithmetic.** The Two Readings section says a roughly 100-second item is below the historical 243.8-second limit and distinguishes accumulated file work from an indivisible item. It explicitly leaves setup and other work to measurement. This disproves a universal requirement to rewrite first, without promising that parallel jobs alone reach the target (comparison C-016 and conflict X-002).
6. **Make duplicate removal conditional on real coverage.** Duplicate execution requires actual identifier and outcome coverage, including uncovered, multiply marked and unmarked cases (FR-009). The swarm strategy permits retaining duplicate executions when environments test different behavior. It does not assume every marked test belongs to the existing swarm jobs (comparison C-013).
7. **Make the ten trials auditable.** Distinct experiments requires a saved identifier manifest, before/after result, risk and retain/reject decision for every trial (FR-003). The Strategy Portfolio distinguishes disjoint primary batches from final whole-suite validation. Rejected experiments still supply evidence rather than padding the table with untried ideas (comparisons S-007 and C-022).
8. **Separate cheaper tests from less frequent tests.** Tiered execution requires an execution trigger, responsible person, response to failure and retained early checks (FR-010). The ledger separates measured test work, estimated effect on the slowest path, and final observed job effect. C explicitly says moved work is not intrinsically faster execution. This supports approved test-value choices without disguising lost early feedback (comparisons C-005 and C-006).
9. **Check the failure cleanup and startup edges.** Isolation checks state after failed tests, not only green outcomes (NFR-004). Serial mutation protects against concurrent readers of the same checkout (FR-007). Safe execution and mirror correctness preserve opt-in paid tests, offline fixtures and fresh copied components (NFR-007 and NFR-008). Import-time preparation and readiness waits are bounded experiments that must improve whole-job time, not just move cost into another stage (C, Strategy Portfolio, final two strategies).

##### Weaknesses identified in A and in B
1. **A overlaps trials that should have distinct primary batches.** Its Strategy Portfolio assigns collection to the whole suite, scheduling to the remainder, and partitioning to the whole kept suite; collection also explicitly overlaps grid changes. Counting a test once in the loss ledger does not make these independent strategy batches. B also puts earlier moved cases into its later-tier trial and uses whole-run output as a batch. C's saved primary manifests and separate combined validation give cleaner evidence (structural comparison S-007).
2. **A and B turn a conditional scheduling limit into a required rewrite.** Both Two Readings sections say the roughly 100-second items and 544-second file must be broken up first. The valid argument is narrower: an indivisible item plus its required overhead must fit the target, and file-level placement can create a long tail. C leaves those costs to measurement. Neither the accumulated file estimate nor a 100-second item proves failure against a roughly 244-second job limit (conflict X-002).
3. **A exempts a move before proving equivalence.** Its ledger says moves between per-push jobs need "no extra approval, since protection is unchanged." Different execution settings, trigger coverage or blocking status can make that premise false. B's proposal to let a reviewer approve covered reductions has the same risk if "covered" means only that a destination exists. C requires selection proof and actual approval evidence; its owner-only coverage-loss default remains a proposal, not authority granted by this debate (conflict X-003).
4. **A's ledger vocabulary does not name reduced sampling.** A offers fewer benchmark repetitions but lists only drop, merge and move actions. B explicitly names reduce; C explicitly requires recording reduced detection sensitivity. B is best on the compact ledger format, and its vocabulary should be merged (conflict X-008).
5. **B's global marker exclusion is unsafe as written.** Its Swarm marker lane requirement says the big job must collect zero tests bearing either swarm marker. Its own overlap-risk warning does not narrow that normative acceptance check. A instead limits exclusions to actual identifiers collected by the existing destination, and C requires handling uncovered and multiply marked cases. A is the clearest repair (conflict X-001; direct source evidence follows below).
6. **B permits untried strategies to count.** Its Ten strategy results requirement allows "not tried, why," but its check also demands ten rows with run links. The source requirement asks for testing ten strategies, not listing ten ideas. C correctly demands real bounded trials and records rejection. A strategy that cannot be tried safely remains blocked, not successfully tested (conflict X-007).
7. **B's grid check does not prove equivalent failure detection.** Mapping test identifiers and revisiting the same branches can still lose a malformed-input boundary or a distinct assertion. C's Retained-test protection and grid strategy require behavior-level mapping, negative and boundary cases, and checked sensitivity to faults. B's measured branch inventory can supplement that evidence, not replace it (content comparison C-018).
8. **B assumes a ceiling on collection savings without isolating collection.** Its collection strategy calls about half of the first-result delay a plausible ceiling based on another suite's per-item rate. Its own collection requirement acknowledges shared setup and worker startup are separate contributors. C is more careful: first-result delay is not collection time, and deferred work must improve the whole job rather than merely change the reported stage (content comparison C-014).

Direct evidence for the marker-loss case: the workflow, `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml`, selects only the swarm directory at line 80. The review-fallback regression tests, `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/pr_submit/test_auggie_fallback.py`, carry the `inv` marker at lines 55 and 72 outside that directory. A blanket exclusion from the large job would remove these cases without placing them in either existing swarm job. This source counterexample supports A's narrower rule; it does not establish the complete overlap without collection evidence.

These criticisms follow the steelmen above. They do not reject A's completeness mechanism or B's simpler-change preference; they reject acceptance rules that can lose protection or claim evidence not yet obtained.

##### Concessions about Variant C
1. **A is better at ongoing enforcement.** C's shard completeness and exhaustive accounting are strong acceptance outcomes, but do not explicitly require the missing/duplicate assignment check on every future workflow run. Incorporate A's completeness mechanism, deliberate missing/duplicate cases, automatic timing refresh and new-test default. Keep these as small boundaries and checks, not a mandate for a scheduling service.
2. **A is better at concrete workflow and local-rerun scope.** C's Reliable workflow result requirement is too generic about named checks. Incorporate A's stable-name requirement and affected-reference list, and its one-command local rerun with matching collected identifiers. Keeping the old name alone does not prove the entire set of job names still passes the repository's comparison.
3. **B is better at a usable repeat-run proposal.** C leaves sample count and summary statistic entirely open. B's at-least-three matched runs, median and spread give the owner a concrete starting rule. Adopt a fixed rule before trials and keep C's cache, resources, resolved dependencies and failed-run disclosures. A few green runs are a screening check, not proof that intermittent failures cannot occur.
4. **B is better at readable failure verification.** C does not explicitly preserve early-stop behavior or demand a deliberately failing example with a visible name and traceback. Merge that requirement rather than assuming "failure reporting" is sufficient. Also preserve A's named additional timing-test examples when checking final-load stability.
5. **C's narrow scheduling trial cannot prove whole-suite feasibility.** Splitting one file by test identifier can repeat its import work, while A's explicit file lists directly address collection of unrelated files. C omits two slow files from its primary trials and cannot infer a full-suite gain from the chosen ten files. Its combined-candidate requirement must include the full retained suite and all required sibling jobs. A's residual-work accounting is useful if clearly labeled partial timestamp evidence, not the complete measured workload.
6. **C's strict batch independence needs practical limits.** A configuration change can affect tests outside its primary manifest. Preserve disjoint primary trial inputs, but record cross-batch effects and the final combination rather than pretending the full effects are disjoint. An unsafe or unauthorized strategy must not be run merely to fill the ten-row table. If no safe bounded trial is available, record the blocker and leave the ten-trial acceptance criterion unmet.
7. **C's approval policy is a conservative proposal, not an existing grant.** Explicit approval of real coverage loss is sound. Requiring separate ledger approval even for a proven duplicate may add review work; an owner-named delegate can resolve that. Nothing in C authorizes this debate participant to choose that delegate or approve any loss.
8. **The later-tier measurement wording needs a boundary.** C can sound as though later or nightly results belong in one per-push elapsed interval. Report completion for jobs actually required by that event; report later-trigger execution evidence separately. An approved move can reduce the measured job's elapsed time, but the report must also state which early checks were removed. C's wording must not silently forbid a move the owner later accepts.
9. **Do not overclaim the benchmark timing discrepancy.** None of the variants measures the historical four-case cost anew. An approximate comment and an approximate timestamp total do not establish contradictory measurements. Re-measure setup, repeated calls and teardown under each final load; do not assume contention alone explains the difference. The original real benchmark and deliberately slow control must both remain effective.

For the unique-contribution merge choices, incorporate B's target-derived item-budget diagnostic only when it subtracts measured overhead and is not an arbitrary forced fraction of a worker budget (unique contribution U-006). Skip B's mandatory waste-first order because its scheduling-floor justification is unproved (U-007). Skip adding the whole-suite output experiment to this exact-ten portfolio, despite B being strongest on that topic; it would replace a chosen trial or become an eleventh (U-008). Skip a blanket inventory of every session-scoped fixture; measure relevant repeated setup and state risks rather than creating an unrelated audit deliverable (U-010). These skips do not excuse final whole-suite measurement or failure-output checks.

##### Shared-assumption responses
- QUALIFY: Hosted trials are feasible only after an authorized person is named to publish candidate revisions and start runs, consistent with the brief's restriction that "Only the coordinator pushes outward" (A-001).
- QUALIFY: Measuring the longest parallel job is valid only if the owner confirms that splitting counts and the report identifies the actual measured jobs, never substituting the few seconds spent combining their results (A-002).
- REJECT: The other required jobs need not meet the narrower test-job target, but their unmeasured durations prevent any claim of fivefold faster overall feedback until the full required waiting time is measured (A-003).
- REJECT: The approximately 3,130 matched worker-seconds are partial timestamp estimates rather than complete measured work, so complete timers and observed utilization must explain the remaining capacity before shard arithmetic becomes feasibility evidence (A-004).
- REJECT: The guard's recorded serial and loaded maxima differ, so timings must be measured under each final execution load rather than transferred between configurations or used to presume the cause of the historical discrepancy (A-005).
- QUALIFY: Workflow restructuring is acceptable only with preserved branch-role triggers, passing existing branch-list and job-name checks, and separate verification of new lanes that the existing fixed workflow list does not cover (A-006).
- QUALIFY: Runner assumptions are usable only after verifying the chosen runner class, authorization, actual resources and queueing, since workflow labels do not establish public visibility, free billing or unrestricted capacity (A-007).

Review boundary: all three variants, the comparison and the source brief were read completely. Repository grounding used Read, not Codegraph, because no fresh-index brief was supplied. No repository tests, hosted trials, external lookups, secret inspection or git writes were performed. The initial output lookup found no debate directory; the two requested outputs were then created. Runtime savings, exact collected overlaps, runner/account properties and live required-check settings remain unverified, not passed.

## Round 2: Rebuttals

### Variant A Rebuttal

#### Round 2, advocate for Variant A (architect; maintainability and extension scaffolding), first speaker

##### Responses to criticisms
Marked **CHANGE A** where the answer means Variant A's text must change in the merge.

From B:
1. **The partition (the part that decides where each test runs) is machinery built before it is needed (S-002, U-001).** Partly conceded. **CHANGE A:** only the completeness check (the step that fails the workflow when a test runs nowhere or twice) applies under both readings. FR-004 (one place decides placement) and FR-005 (new files placed automatically) become Reading A only, like NFR-006 already is. Under Reading B, durability comes from the completeness check plus B's per-item ceiling (FR-009). I keep the rule that no file list is written twice, once in the workflow YAML and once elsewhere. That rule costs nothing.
2. **The ledger has no "reduce" action (X-008).** Conceded in Round 1. **CHANGE A:** adopt B's four actions.
3. **The tier markers are not used (X-005).** Conceded in Round 1. **CHANGE A:** B8 is defined by test ids (node ids). A marker is added to a test only if the design adds one.
4. **No execution order (C-002).** Conceded. **CHANGE A:** adopt B's order (remove waste first, restructure last), with one exception. The work-stealing scheduler setting (S-01) is a single flag, so its trial needs no ordering.
5. **Moves between per-push jobs skip approval (X-003).** Conceded. **CHANGE A:** a reviewer approves the move, and the completeness check must prove that the destination collects the test ids. New evidence (below) shows the swarm lanes run with a different install, so "protection is unchanged" cannot be assumed.

From C:
1. **The batches overlap (S-007).** Conceded. **CHANGE A:** C's disjoint saved id lists (manifests) become the primary batches. A's batch table stays as orientation, and its sums are labelled as estimates from log timestamps (A-004).
2. **"100 s items are a floor" (X-002).** Conceded. **CHANGE A:** remove the "must be broken up first" wording in section 2 and in the S-02 risk. Use B's FR-009 ceiling minus measured overhead instead.
3. **A move is exempt before equivalence is proven (X-003).** Conceded (see B5). C's point about different execution settings holds against A's S-06: `test.yml` line 72 installs `.[dev]` without xdist for the swarm lanes, while the big job adds xdist (line 29) and runs `-n auto`.
4. **The ledger cannot name reduced sampling (X-008).** Same as B2.
5. **A's residual arithmetic is only partial evidence.** Accepted. The 2,000 + 1,130 split shows the shape of the work. It is not a measured floor.

New self-criticism, not raised in Round 1. **CHANGE A:** A's S-10 ("replace subprocess or git setup with a template") is the wrong mechanism for `tests/cli/reflect/test_shadow_exit_script.py`. Its visible costs are a command-line call made at import time (line 29) and a `shutil.copytree` per run (line 36), not git. A's S-08 ("drop or merge grid cases") ignores the 15 `sleep(` calls in `tests/unit/test_ccsession_tiers.py`. C's mechanisms (deferring import-time work, waiting for readiness instead of sleeping) replace A's for those two files.

##### Updated assessment of B and C
**B, accepted now:**
- the waste-first order;
- the four-action ledger with its "Still covered by" and "Revert path" columns;
- the control for timing flags in the baseline (U-009);
- the reviewer/owner approval split;
- the per-item ceiling, with C's condition that measured overhead is subtracted first;
- the rule that no change mixes a test cut with a CI restructure.

B conceded FR-006 (excluding every `imm`/`inv` marked test from the big job) and FR-014 (allowing "not tried" strategy rows). With those two replaced, I see no remaining safety objection to B. My one standing objection is narrow. B's "no machinery before need" must not remove the runtime completeness check. That check costs one workflow step and is the only guard that still works after the issue closes.

**C, accepted now:**
- the "NOT DEMONSTRATED" verdict rule;
- disjoint primary manifests;
- counting repeated executions and seven outcome categories;
- benchmark integrity, which requires both the real cases and the slow control (see C-011);
- code-grounded mechanisms for the shadow-exit, orca-worktree and ccsession-tiers files;
- separating elapsed saving from total runner work.

C conceded three things:
- a one-file trial cannot prove a whole-suite scheduler;
- two slow files are missing from its batches;
- owner approval of a proven duplicate needs a delegate.

I accept C's middle ground for the two scheduling strategies: the primary manifest stays disjoint, and whole-suite effects are recorded as validation. My one standing objection is that C's FR-006 and NFR-009 are checked only at acceptance time. They must also run as a workflow step on every run. C's own concession 1 agrees.

##### Unresolved points
- **C-001 (which ten strategies): moved from A to C, confidence 60.** C's mechanisms match the code for three files. A's mechanisms for two of its batches do not (see the self-criticism above). For the merge:
  - use C's ten mechanisms;
  - widen their batches so that `test_release_protocol.py` and `test_launch_level_pre_push.py` each belong to some batch (C-003, already won by C);
  - keep collection measurement (A FR-003, B FR-002) as baseline work, not as an eleventh strategy.

  What would change my mind: profiling (FR-002) showing that collection is a large, separable cost. In that case it deserves its own strategy slot, as in A and B.
- **C-011 (what to do with the four speed cases): moved from TIE to C, confidence 70.** The negative control's own comment (guard file lines 1332-1334) says it "does not prove test_speed_large_commands itself runs". It spins to a fixed 2x the limit after one guard run (lines 1335-1339, 1350-1352), so it does not depend on `LARGE_RUNS`. A's condition, "the control must still pass", is therefore always true and constrains nothing. C's FR-008 asks for three things: the real cases run, an over-limit version fails, and any sampling cut has an approved sensitivity entry. That is the only complete rule. Keep A's citation of the control as the named example. What would change my mind: nothing in the code. Only an owner ruling that the sampling cut needs no approval.
- **C-015 (sharding mechanism and per-shard collection): moved from TIE to A, confidence 70.** Explicit file lists per shard keep import-time work out of the shards that do not own those files. Two examples are the module-scope `CliRunner().invoke` (`test_shadow_exit_script.py` line 29) and the guard file's import-time grids. That work otherwise repeats in every collecting worker of every shard. A and B prefer file lists. C's slices of a single file are the weakest of the three, as C admits. The collection hook in `tests/conftest.py` (lines 42-49) only marks `paid_real` tests to skip, so file-list selection keeps that behaviour in every shard. What would change my mind: a measured per-shard collection time showing that deselection costs under about 10 s.
- **C-024 (dependency handling): moved from TIE to C, confidence 65.** New evidence: `make verify-deps` runs in a separate environment resolved from `uv.lock` (`test.yml` lines 116-123), so it never sees a tool installed only in the workflow. A's and B's check that "`make verify-deps` passes" is therefore empty for exactly the install route both of them allow. C's "declared with reproducibility impact; record resolved versions" is the only control that applies. Merge:
  - B's order of preference;
  - A's preference for a repo script;
  - C's version record;
  - a pinned range, as the xdist precedent already does (`"pytest-xdist>=3.5,<4"`, line 29).

  What would change my mind: evidence that a workflow-only install is also checked somewhere else.
- **S-003 (requirement counts and check wording): TIE, confidence 80.** This is wording only. Under the scoring script, a unanimous TIE stays UNRESOLVED by construction (`convergence.py` line 53), so it should be dropped from scoring. The merge picks one label for checks.
- **S-004 (goals block): A, confidence lowered to 60.** A's G3 (keep the speed-up from decaying) is the only goal that protects the result after the issue closes. B's G2 should be added as a constraint, and it does not conflict with G3 once the partition is limited to Reading A (B1 above). C's single goal sentence is closer to B. What would change my mind: an owner ruling for Reading B. G3 then shrinks to the completeness check plus the ceiling, and B's G2 framing becomes the better base.
- **X-006 (cost of the four speed cases): moved from A to TIE, confidence 70.** No variant reconciles the figures, and A's own text carries both numbers. The merged requirement:
  - S-03's saving comes from a fresh per-case `--durations` measurement, not from 402 s;
  - the untimed warm-up run is counted;
  - the `1MB-big` case is measured on its own (see new evidence).

  What would change my mind: a variant that had stated this requirement.

##### New evidence
All read-only reads made this round.
1. **The negative control is independent of the run count.** `tests/hooks/test_launch_level_guard.py` lines 1327-1359: one guard run, then a pure-bash spin to 2x `LARGE_LIMIT_S` (7 s) per case. It costs about 4 x 7 = 28 worker-seconds, and that cost is not reduced by any S-03 option. Its comment says it does not prove that the real loop runs. This settles C-011.
2. **The 402 s figure does not fit the code.** `_spd_time` makes 1 untimed warm-up run plus `runs` timed runs (lines 1089-1096), so the four cases make 4 x 101 = 404 subprocess runs. 402 s / 404 runs is about 0.995 s per run. That average equals the worst single run recorded under `-n auto` (998.6 ms, line 1036), and an average cannot equal the worst run. At the file's stated 0.5 to 0.9 s per run, the four cases cost 202 to 364 s. One case, `1MB-big`, asserts `codes == {2}` ("LL-BIG at once", lines 1307-1308), so its runs probably exit early and cost less. That is an inference, UNVERIFIED. This makes the S-03 saving estimates in all three variants upper bounds at best.
3. **`make verify-deps` cannot see workflow-only installs.** `test.yml` lines 116-123 point it at a separate environment resolved from `uv.lock`. `pytest-split` is absent from `uv.lock`, the workflows and `scripts/verify_deps.py` (grep, no match).
4. **The swarm lanes use different settings from the big job.** Line 72 installs `.[dev]` with no xdist, and line 80 runs without `-n`. The big job adds xdist (line 29) and runs `-n auto` (line 47). Equivalence for S-06 must therefore be shown by test ids and outcomes, not assumed (supports C on X-003).
5. **The mechanisms of A's batches are partly wrong.**
   - `test_shadow_exit_script.py`: import-time CLI call at line 29, `copytree` at line 36, no git;
   - `test_ccsession_tiers.py`: 15 `sleep(` calls;
   - `test_ccsession_tag.py`: 210 lines match `parametrize|subprocess|sleep(`.

   A's "grid drop" label for B3 may still fit the tag file. It does not fit the tiers file.
6. **Only one session-scoped autouse fixture in the conftest files** (`tests/conftest.py` line 52, `_pollution_snapshot`; the grep matched the two common argument orders only). Per-shard fixture cost will show in the setup timers of FR-001. I now vote SKIP on B's fixture inventory (U-010).

Not checked: live per-case timings, the `pytest-split` documentation (its collection behaviour is taken from the research brief, UNVERIFIED), and the live ruleset.

### Variant B Rebuttal

#### Round 2, advocate for Variant B (refactorer; technical debt, simplification, minimal-risk paths), second speaker

##### Responses to criticisms
Marked **CHANGE B** where the answer means Variant B's text must change in the merge. Line numbers below were re-read this round.

From A (Round 1):
1. **FR-006 would drop the 36 marked `tests/pr_submit/` tests from CI (X-001).** Conceded in Round 1. **CHANGE B:** FR-006 is replaced by A's S-06 scope (exclude only node ids the swarm lanes actually collect) plus C's FR-009 check (outcomes compared, uncovered and doubly marked cases handled). The lanes install `.[dev]` without xdist (`test.yml` line 72) and run without `-n` (line 80), so equal outcomes must be shown, not assumed.
2. **B has no mechanism that keeps the gain after merge (S-002, C-007).** Conceded. **CHANGE B:** A's completeness check runs as a workflow step under both readings, not only at evaluation time (B FR-013). One limit A's wording misses: a per-push run can check that the union of every lane's selection (by `--collect-only`) equals the collected suite minus ledgered drops, but it cannot prove that a nightly or merge-only lane actually ran. That second proof is C's FR-010 ("destination run evidence"). Both are needed; neither needs a partition component.
3. **FR-014 allows "not tried, why" rows (X-007).** Conceded. **CHANGE B:** C's FR-003 rule (an actual bounded trial and a rejection record for each of the ten).
4. **The tier selects by markers that nobody uses (X-005).** Conceded. **CHANGE B:** S-07 selects by node id or file.
5. **No negative control for the speed cases (C-011).** Conceded in Round 1, but A's Round 2 evidence changes what the fix is. The control spins to a fixed 2x the limit whatever `LARGE_RUNS` is (guard file lines 1336-1339, 1350-1352), and its own comment says it "does not prove test_speed_large_commands itself runs" (lines 1332-1334). So "the control must still pass" constrains nothing. **CHANGE B:** adopt C's FR-008. B's "reduce" ledger row is the place where the loss of sensitivity is recorded, so no new artifact is needed.
6. **D2 left fully open (C-005, X-004).** Conceded. **CHANGE B:** D2 carries A's "split in disguise" rule as a proposal for the owner to confirm, with C's rule that moved work is reported as a coverage change, not as faster execution.

From C (Round 1):
1. **B's batches overlap (S-007).** Conceded. **CHANGE B:** C's disjoint saved node-id lists, with the exception C itself accepted: the two scheduling strategies may be validated on the whole run, recorded as such.
2. **B turns a conditional scheduling limit into a required rewrite (X-002).** Conceded. **CHANGE B:** delete "a floor no shard count removes" from section 2 and from the ordering paragraph; FR-009 (per-item ceiling) stays, with C's condition that measured overhead is subtracted first.
3. **Reviewer approval is unsafe if "Still covered by" only names a destination (X-003).** Partly conceded. **CHANGE B:** "Still covered by" must cite proof: the destination lane collects the same node ids and they pass there. The xdist difference in point A1 is a real case where a named destination is not proof. I still hold that a reviewer, not the owner, approves a move that carries that proof; owner time goes to real losses.
4. **B's grid check does not prove the same failures are caught (C-018).** Conceded (I gave C-018 to C in Round 1). **CHANGE B:** C's decision-class map and faulty-fixture checks are the rule; B's branch listing is a supplement only, and its method is UNVERIFIED because the guard is a bash script that Python coverage cannot see.
5. **B assumes a ceiling on collection savings (C-014).** Partly conceded. **CHANGE B:** remove the "about half of the 90 s" figure; it was borrowed from another suite's rate. FR-002 (measure each cost source first) is unchanged.
6. **The waste-first order rests on the unproven floor (U-007).** Partly rebutted. The floor reason is withdrawn (point C2). The order still stands on its other reason: a matrix balanced against durations that S-03, S-04 and S-09 are about to change is balanced twice. And the order governs when changes land, not when trials run. C's isolated trials (FR-003) can all run against the same baseline first; the order then decides which retained changes merge first. That keeps C's measurement rule and B's landing rule without conflict. A's exception (the one-flag worksteal trial needs no ordering) is accepted.
7. **Fixture inventory (U-010).** Already SKIP in my Round 1; A now agrees.

From A (Round 2):
1. **"No machinery before need" must not remove the runtime completeness check.** Accepted (point A2 above). It is one workflow step reading lists pytest already produces. Under my own rule it is justified, because it is the only guard left after the issue closes.

Net: none of these concessions touches B's core: the four-action ledger, the landing order, the baseline flag control, the per-item ceiling and the "no change mixes a test cut with a CI restructure" rule. A accepts all five; C accepts all but the order.

##### Updated assessment of A and C
**A, accepted now:**
- the runtime completeness check under both readings (C-007 raised to 75);
- A's own narrowing: one place that decides placement (FR-004) and automatic placement of new files (FR-005) apply only under Reading A. With that, my Round 1 objection (machinery before need) is fully met;
- the swarm exclusion scoped to collected node ids (S-06);
- the "split in disguise" rule, as a proposal for the owner;
- the arithmetic, labelled as log-timestamp estimates;
- explicit file lists per shard over `pytest-split` (C-015, now A);
- A's self-correction that its S-08 and S-10 mechanisms do not match the code of `test_ccsession_tiers.py` and `test_shadow_exit_script.py`.

**C, accepted now:**
- the "NOT DEMONSTRATED, never PASS by substitution" verdict rule;
- disjoint saved node-id lists, with the whole-run exception for the two scheduling strategies;
- benchmark integrity (FR-008, C-011 now C);
- duplicate removal only after outcomes are compared (FR-009);
- dependency handling (C-024 now C): the new evidence shows B's own check is empty for the route B prefers;
- the ten code-grounded mechanisms (C-001 now C), widened so that every slow file has a batch (see Unresolved points);
- keeping the elapsed saving apart from total runner work.

**Still disagreeing with C, narrowly:**
- C's owner approval for a proven duplicate moved to its existing lane (X-003). A reviewer with node-id and outcome proof is enough.
- C's U-007 SKIP. Answered in response C6 above: the order rules landing, not trials.

##### Unresolved points
- **C-001 (which ten strategies): moved from B to C, confidence 65.** C's mechanisms match the code; B's S-09 ("setup reuse" for five files) was a guess its own text marks UNVERIFIED. The one gap in C (C-003: two slow files have no batch) closes without an eleventh strategy. Both files build a git repository per test, which is exactly C's S-08 mechanism (new evidence 3). Merge:
  - C's ten mechanisms;
  - C's S-08 batch widened to `test_issue_orca_worktree.py`, `test_launch_level_pre_push.py` and `test_release_protocol.py` (about 90 + 228 + 107 = 425 worker-seconds, log estimates), still disjoint from the other nine;
  - B's `-v` trim (S-10) is not a strategy. It becomes part of the baseline flag control (U-009): before and after runs use the same output flags. That answers C's "it would be an eleventh" objection to U-008.

  What would change my mind: FR-001 timers showing those two files spend their time in the test body, not in fixture setup.
- **C-011 (the four speed cases): moved from A to C, confidence 75.** A's condition cannot fail (response A5). C's FR-008 is the complete rule and costs no new test: the over-limit control already exists (guard file lines 1327-1360). The only new item is a "reduce" ledger row with its sensitivity note and owner approval, because this is a guard test (B section 7 already requires the owner for that). B's sizing argument stays as the input for choosing N: worst CI maximum 1,166 ms against the 3.5 s limit (lines 1036-1040). What would change my mind: nothing in the code; only an owner ruling that a sampling cut needs no approval.
- **C-015 (sharding mechanism): moved from TIE to A, confidence 75.** My Round 1 TIE meant "A and B say the same". C now also votes A, so A is the right label. File lists keep import-time work out of shards that do not own the file (`test_shadow_exit_script.py` line 29, the guard file's grids). What would change my mind: measured per-shard deselection cost under about 10 s.
- **C-024 (dependency handling): moved from B to C, confidence 70.** B's NFR-005 check ("`make verify-deps` passes") is empty for the workflow-only route B itself prefers; the workflow comment says that route exists so the allow-list does not change (new evidence 1). **CHANGE B:** keep B's order of preference; add C's rule (declare the workflow-only tool and its effect on reproducibility, record the resolved version); pin a range as the xdist line does. Recording the version needs no new code: the install step already runs `uv pip list` (line 30). What would change my mind: a second check that does see workflow-only installs.
- **S-003 (requirement counts and check wording): TIE, confidence 80.** All three advocates say TIE, which now counts as agreement under `convergence.py` (round 2 rule in its docstring). Wording only; the merge picks one label ("Check:").
- **S-004 (goals block): moved from B to A, confidence 60.** A has limited its partition to Reading A and takes B's G2 (remove waste before adding CI machinery) as a constraint. The merged goals are then A's G1 to G4 plus B's G2, which makes A the base. B's G3 ("leave the suite simpler") folds into that constraint. C's single goal sentence does not carry durability or ordering. What would change my mind: an owner ruling for Reading B. Then A's G3 shrinks to the completeness check plus the per-item ceiling, and B's goals become the better base, as A itself says.
- **X-006 (cost of the four speed cases): TIE, confidence raised to 80.** All three say TIE, so this now counts as agreement. The code settles the arithmetic but not the cause. `_spd_time` makes one untimed warm-up plus `runs` timed runs (lines 1089-1096), so 404 runs. At the file's own 0.5 to 0.9 s per run (lines 1030-1031) that is 202 to 364 s, and the file's "about 4 minutes" (240 s) sits inside that range. 402 s needs about 1.0 s per run on average, the level of the worst single run under `-n auto` (998.6 ms, line 1036). Merged requirement: fresh per-case `--durations`, warm-up counted, `1MB-big` measured on its own, and the negative control counted as a fixed cost that S-03 does not remove (new evidence 2). What would change my mind: a CI durations artifact showing about 100 s per case, which would make 402 s right.

##### New evidence
All reads were read-only and made this round.
1. **`make verify-deps` is blind to workflow-only installs by design.** `.github/workflows/test.yml` lines 26-27: pytest-xdist "is installed here, not in the `dev` extra, so uv.lock and scripts/dependency_baseline.txt (the `make verify-deps` allow-list) stay unchanged". Line 30 already runs `uv pip list`, so the resolved version of any workflow-only tool is printed in every job log. C's version record therefore costs nothing.
2. **The negative control is a fixed cost that S-03 does not reduce.** Each of its four cases runs the real guard once, then spins to 2 x 3.5 s = 7 s (guard file lines 1346-1352). That is at least about 4 x 7.5 = 30 worker-seconds per run. If S-03 cuts the real cases to 10 timed runs, they cost about 4 x 11 x (0.5 to 0.9 s) = 22 to 40 worker-seconds. The control is then about half of what remains in the speed section. It must stay (it guards the comparison), but every S-03 saving estimate must leave it in. No variant says this.
3. **The two slow files with no strategy in C share C's S-08 mechanism (a git repository built per test).**
   - `tests/hooks/test_launch_level_pre_push.py`: the function-scoped `repo` fixture (lines 387-404) builds a `Repo` per test. That means a bare remote, a clone, two commits, a push of four refs, a `commit-tree`, two branches and a hook install (lines 126-155). The class already has `reset()` (lines 200-205), which restores the remote refs, so a module-scoped repo plus reset is a plausible lower-cost route. This is an inference, UNVERIFIED until setup timers exist.
   - `tests/skills/test_release_protocol.py`: the function-scoped `scratch` fixture (lines 587-592) builds a `Scratch`. Its constructor calls `_make_repositories()` (line 242), which runs a bare init, a clone and a checkout (lines 314-317) and writes seed files.
4. **Swarm lane setup, confirming A's point.** The lanes have no xdist install (line 72) and no `-n` (line 80); the big job runs `-n auto` (line 47). A marked test that passes in a lane is therefore not proof of the same behaviour under xdist. This supports node-id and outcome proof before any move or exclusion (X-003).

Not checked: how many of the pre-push tests use the `repo` fixture rather than building `Repo` directly (line 735 does); the setup versus test-body time split for any file; live CI timings; the pytest-split documentation.


### Variant C Rebuttal

#### Round 2: Variant C advocate, test quality

##### Responses to criticisms

These are proposed changes to the merged specification, not approval to implement or remove tests. Repeated criticisms from both speakers are answered together.

1. **One-file scheduling trials are too narrow** (A and B, Round 1; A and B, Round 2; portfolio and batch independence, C-001/S-007). Conceded as a limit on conclusions, not proof that a bounded trial is worthless. **CHANGE C:** reserve the other eight batches, then give the two scheduling trials separate, representative multi-file primary manifests. Preserve disjoint test identifiers, but report shared collection costs and whole-suite interactions separately. Neither isolated trial establishes full-suite feasibility.
2. **Two slow files lack trials, and collection has no separate strategy** (A and B, Round 1; A and B, Round 2; file coverage, C-003/C-014). **CHANGE C:** widen the immutable-preparation trial to the three repository-building files identified by B. Do not adopt B's suggested shared mutable repository plus reset: new evidence 1 shows that reset is incomplete. Collection remains mandatory baseline profiling, with grid and import experiments addressing identified costs. A separate collection strategy would replace a portfolio entry if profiling finds a distinct mechanism, not silently become an eleventh.
3. **No lasting assignment mechanism or workflow guard** (A and B, both rounds; maintainability and completeness, S-002/C-007). Conceded. **CHANGE C:** adopt A's single assignment source, missing/duplicate-assignment failure checks, new-file default and stale-data check. Require ongoing workflow enforcement under both readings; computed shard placement and timing refresh are conditional on sharding. B correctly distinguishes proving destination selection from proving that a later-trigger lane actually executed. Keep both checks.
4. **Check names and references are generic** (A, Round 1; named workflow checks, C-012). Conceded. **CHANGE C:** import A's affected-reference list and stable reporting-name requirement. Exercise the complete required-job result table, not just the presence of an old name. New evidence 4 supplies a concrete skipped-job case.
5. **No landing order or combination arithmetic** (B, Round 1; B, Round 2; ordering and residual budget, C-002/S-008/U-007). B's distinction changes my position: independent experiments can precede the order in which retained changes land. **CHANGE C:** land retained low-risk simplifications before final matrix balancing, without requiring a coverage reduction or delaying a coverage-preserving scheduling trial. Add A's residual-work table as partial historical estimates, not a measured lower bound or additive saving forecast.
6. **Owner approval adds friction for proven duplicate removal** (A and B, both rounds; approval, C-006/X-003). Conceded narrowly. **CHANGE C:** propose ordinary reviewer approval for a duplicate removal that demonstrably preserves behavior, triggers and blocking status. Matching identifiers and green outcomes are necessary, not sufficient proof of equivalent protection in different settings. Owner approval remains proposed for actual loss, weaker guard sampling or later feedback. The debate does not grant that approval or appoint a delegate.
7. **No numeric repeat rule, early-stop requirement or output experiment** (B, Round 1; measurement and failures, C-008/C-019/C-020). Conceded. **CHANGE C:** propose B's at-least-three matched baseline/final samples with median and spread, fixed before trials; explicitly preserve early stop and demonstrate readable failure names and tracebacks. I accept output simplification as an optional setting frozen before the instrumented baseline, not an eleventh credited strategy. A later flag change needs separate attribution and cannot be buried in another trial.
8. **Moved-work wording and benchmark estimates overreach** (all advocates' concessions; moved-work credit and historical costs, C-005/X-004/X-006). **CHANGE C:** propose A's boundary against disguised per-push splitting for owner confirmation. Approved later-tier moves may lower the measured job time, while reduced early coverage and total work remain separately disclosed. Replace the approximate benchmark cost with fresh timings. A's Round 2 claim that 402 seconds “does not fit the code” is not established: an older recorded maximum does not bound another run, and whole-item time is not just subprocess time.

##### Updated assessment of A and B

**A's strongest defence now succeeds:** it narrows computed placement to the parallel-job reading while retaining ongoing completeness checks under either reading. I accept that smaller structure, explicit file selection, named-check continuity and local rerun proof. These address concrete regression risks without requiring three new systems. Its corrected floor arithmetic and adoption of C's benchmark requirements resolve my earlier objections there.

**B's strongest defence now succeeds:** its revised order governs landing retained changes, not the timing of independent trials. I now accept that order and its rebalancing rationale. I also accept its four-action ledger, unmixed reversible changes, matched reporting settings and reviewer approval proposal with real equivalence evidence. Its corrections to global marker exclusion, untried-strategy rows and branch-count-only protection address my earlier safety objections.

Two limits remain. A's file selection still needs measured collection results, not an assumed gain. B's statement that the existing slow control means “no new test needed” does not establish the required failure sensitivity: the real benchmark's rejection path must also be exercised, as new evidence 2 explains.

##### Unresolved points

- **Ten-strategy portfolio (C-001): C, 86%.** Keep C's mechanisms, widen the scheduling manifests and repository-preparation batch as above. Both other advocates now accept those mechanisms. **Would change my mind:** profiling shows a proposed mechanism is negligible while an omitted, distinct collection mechanism dominates; replace one entry and keep ten real trials.
- **Benchmark protection (C-011): C, 94%.** Retain real large-input execution, the actual timing assertion, the slow control and an approved sampling-sensitivity record. The existing control alone does not test the real benchmark's failure path (new evidence 2). **Would change my mind:** a cheaper alternative demonstrates rejection through that path, preserves input behavior and documents any approved sensitivity loss. Merely keeping the wrapper green is insufficient.
- **Shard selection (C-015): A, 88%.** Explicit file selection is the preferred first design; C already favored A here in Round 1. Widening beyond single-file slices makes the experiment useful. **Would change my mind:** paired hosted trials show full-collection selection is simpler and meets both the elapsed target and completeness requirements. An arbitrary ten-second collection cutoff is not the acceptance rule.
- **Dependency handling (C-024): C, 90%.** Accept A and B's verified finding that the separate dependency-audit environment does not inspect workflow-only installs. Keep C's explicit reproducibility record, B's preference for avoiding new packages and the existing resolved-version log. A permitted version range alone does not make paired runs identical. **Would change my mind:** a check demonstrably audits those installed tools and preserves matching versions across comparisons.
- **Requirement labels and counts (S-003): TIE, 94%.** No label or count proves protection; use one consistent check label. Shared TIE now counts as agreement under this round's rule. **Would change my mind:** a real consumer requires a particular format.
- **Goals (S-004): A, 78%.** A's revised durability goal plus B's small-change constraint is a better scaffold than C's single sentence. Keep C's explicit uncertainty and do not promise arbitrary suite growth will always fit a fixed budget. **Would change my mind:** the chosen design adds machinery without a demonstrated maintenance need, especially under the single-job reading.
- **Historical benchmark cost (X-006): TIE, 91%.** No variant measured it. Count warm-ups and retained control overhead, measure each input separately, and distinguish item cost from timed-call cost. Neither contention nor an impossible historical total has been proved. **Would change my mind:** same-commit hosted setup/call/teardown and per-call measurements reconcile the source estimates. Agreement to remeasure is not agreement on their cause.

##### New evidence

All evidence below came from direct Read/Grep inspection, not Codegraph; no fresh-index brief was supplied.

1. **A remote-ref reset is not test isolation.** The pre-push test fixture at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_pre_push.py:200-205` resets remote refs only. Cases delete the fixture's state directory and alter or remove selector/data files at lines 797-828. Its factory also performs process cleanup in a per-test `finally` block at lines 387-399. B's widened batch is appropriate, but a shared instance plus that reset is not. Preserve private writable state and cleanup even after failure; measure whether preparation reuse actually helps.
2. **The benchmark and control do not share an assertion path.** In `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_guard.py:1321-1322`, the real benchmark asserts that its worst call is below the limit. The control separately asserts that its wrapper exceeds the limit at lines 1354-1359. Removing the former assertion would not remove the latter. Also, the common sample count feeds other speed cases and the ratio loop at lines 1197-1275, while the large cases use their own count at line 1306. A targeted reduction must not silently reduce unrelated sampling. These are source-path findings, not executed fault-injection results.
3. **Repository preparation has two behavior modes.** The release test fixture at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/skills/test_release_protocol.py:587-592` selects stub versus real record behavior from the test name. Reusing one seed indiscriminately, or renaming tests without preserving that choice, changes what is tested. Widen the preparation experiment only with both modes preserved and independently checked.
4. **The existing summary condition omits skipped results.** The workflow at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml:191-200` runs the summary unconditionally but its explicit rejection condition names only failure and cancellation. This does not prove the intended skipped-required-job behavior. Include that case in the redesigned result checks rather than copying the condition as sufficient.

No tests, hosted trials, external lookups, secret inspection or git writes were performed. Runtime savings, complete collected overlaps and live required-check settings remain unverified; all proposed changes still need implementation evidence.

## Round 2.5: Invariant Probe

Full table: `invariant-probe.md` (28 findings; 13 ADDRESSED, 15 UNADDRESSED: 4 HIGH, 9 MEDIUM, 2 LOW). HIGH items: INV-006 (gate job skipped on shard failure reports success), INV-015 (explicit file lists bypass pytest ignore rules and could run the serial hook-rewrite test), INV-019 (runtime completeness check has no time budget placement), INV-027 (the ten-file portfolio cannot reach 5x for one job). Convergence blocked until Round 3.

## Round 3: Final Arguments

### Variant A Final Position

#### Round 3, advocate for Variant A (architect; maintainability and extension scaffolding), first speaker

Scope of this round: close the four HIGH and nine MEDIUM unaddressed findings of the fault-finder report (`invariant-probe.md`, the Round 2.5 list of assumptions the Round 2 consensus did not cover) with requirement text the merged spec can paste in. "Reading A" means splitting the job counts (the longest shard is measured, written L). "Reading B" means one job must reach the target (its time is written J). B is the comparable baseline time. I do not choose between the readings; that is the owner's open decision (D1).

Repo facts re-checked this round (read-only):
- `.github/workflows/test.yml` lines 11-200: the four jobs `test`, `swarm-marker-matrix`, `lint`, `doctor-check` have no job-level `if`; `test-summary` has `if: always()` (line 195) and fails only when a needed result is `failure` or `cancelled` (line 199). Only `doctor-check` sets `permissions` (lines 151-152).
- pytest 9.1.1 (local uv cache), `_pytest/main.py` lines 581-583: `if not self.session.isinitpath(path): if ihook.pytest_ignore_collect(...)`. A file named on the command line skips the ignore hook, and the ignore hook (lines 437-450) is where both `collect_ignore` and `--ignore` are applied. The CI pytest version is not pinned (`pyproject.toml` lines 35 and 58: `pytest>=7.0.0`), so CI may run another version; the guard is long-standing behaviour but UNVERIFIED for the exact CI version.
- `tests/cli/test_verify_sync_hooks.py` lines 7-15 and 38-44: rewrites files under `src/superclaude/hooks/` and `.claude/hooks/` in place; "DO NOT RUN WITH pytest-xdist".
- `tests/conftest.py` lines 16-18: `collect_ignore = ["sprint/test_property_based.py"]` (needs `hypothesis`, not a declared dependency).
- `tests/hooks/test_launch_level_guard.py`: ids built from a loop index at lines 2573, 3025 and 3357 (the probe named only the last two); content-based ids at 3585 (`GRID-{cls}-{case_id}-{level}`) and 4749.
- GitHub docs ("Troubleshooting required status checks", docs.github.com): "A job is skipped by a conditional: the job reports Success"; "A job depends on a failed job: the dependent job is skipped and may not block merging. Use `always()` with `needs`."
- GitHub docs ("Events that trigger workflows", `schedule`): "Scheduled workflows run on the latest commit on the default or base branch." The default branch is `master` per the session's git context and CLAUDE.md's branch structure; I could not read `origin/HEAD` locally (a session guard blocked the command), so that one fact is from context, not a fresh read.
- Seed arithmetic re-done: 3,130 / 24 = 130 s (K=6), +39 +90 = 259 s; 3,130 / 32 = 98 s (K=8), total 227 s; 4,340 / 32 = 136 s, total 265 s; 4,340 / 40 = 109 s (K=10), total 238 s. Reading B: 1,130 / 4 = 282 s, +130 = 412 s, 1,219 / 412 = 2.96x. Budget 4 x 115 = 460 worker-seconds, so 1,130 - 460 = 670 (59 percent of the remainder) must still go after all ten slow files are gone. The probe's numbers hold.

##### HIGH findings and closing requirements

###### INV-006: a failed, skipped or never-started shard can leave both required checks green. REAL.

Why it is real: under Reading A, A's FR-010 adds a gate job named "Test on Python 3.10" that `needs` the shards. With the default job condition, a failed shard makes the gate job skipped, and GitHub reports a job skipped by a condition as Success. "Test Summary" then sees `skipped`, which line 199 does not test for, so it is green too. A prepare job that fails before the matrix exists gives the same result. Today the hole is latent only because none of the four needed jobs has an `if`, so none can report `skipped`. A's FR-010 text ("depends on all of them") does not close it; C's NFR-010 states the goal without a mechanism. This is A's own defect and I take it.

Requirement text (both readings):

> **NFR-010a, fail-closed result propagation.** Every job that turns other jobs' results into one required result ("Test on Python 3.10" when it is a gate job under Reading A; "Test Summary" under both readings) runs with `if: always()` and fails unless every job it needs reports exactly `success`; `failure`, `cancelled` and `skipped` all fail it. "Test Summary" needs every per-push test-running job (every shard or the one job, any job that builds shard lists, both swarm lanes, `lint`, `doctor-check`), directly or through a gate that follows the same rule. A job designed to be absent on some events (for example a merge-only lane) is never listed in the `needs` of a per-push aggregator.
> Check: on a throwaway branch, each induced case turns both "Test on Python 3.10" and "Test Summary" red, with run links in the evidence file. Reading A cases: one shard fails; one shard is cancelled; the list-building job fails so the matrix never starts; one needed job is skipped by an `if`. Reading B cases: one needed job is cancelled; one needed job is skipped by an `if`.

Reading B note: there is no gate job, but any new lane or check job added with an `if` reopens the same hole in "Test Summary", so the rule applies under both readings. Tightening line 199 changes nothing for today's jobs, because none can be skipped.

###### INV-015: explicit file lists bypass the protection that keeps the hook-rewriting file out of parallel runs. REAL.

Why it is real: the only guards are `--ignore=tests/cli/test_verify_sync_hooks.py` (`test.yml` line 47) and `collect_ignore` (`tests/conftest.py` line 16). Both are applied inside `pytest_ignore_collect`, which pytest does not call for paths named on the command line (pytest 9.1.1 `main.py` lines 581-583). Under Reading A, C-015 was won by A's explicit per-shard file lists, so a list built by listing `tests/` would hand the serial file to an xdist shard, where it rewrites hook files while other workers read them. B's R11 ("stays `--ignore`d in every parallel command") does nothing for explicit paths, and A's FR-007 check only compares counts, so it would notice nothing until a flaky or corrupted run. The `collect_ignore` file would also be named explicitly and fail collection on the missing `hypothesis` (a loud failure, but a false red). Under Reading B the one job keeps recursing into `tests/`, where `--ignore` works; the risk returns for any tier or lane given explicit files or node ids.

Requirement text (both readings):

> **FR-007a, one exclusion source that also binds explicit paths.** Paths that must never run in a parallel or shared run (today `tests/cli/test_verify_sync_hooks.py`, plus the `collect_ignore` entries of `tests/conftest.py`) are listed in one place. Every command that passes explicit files or node ids to pytest (shard lists under Reading A; tier or lane lists under either reading) builds its list with those paths removed, because pytest does not apply `--ignore` or `collect_ignore` to paths named on the command line. As a second, mechanical guard, `tests/cli/test_verify_sync_hooks.py` fails at import with a named message when it is loaded inside an xdist worker (the `PYTEST_XDIST_WORKER` environment variable is set), so a mistake fails at collection, before any hook file is touched.
> Check: a dry run of the list-building step with the serial file forced into one shard's or lane's list fails at collection with the named message, and the working tree shows no change under `src/superclaude/hooks/` or `.claude/hooks/` afterwards; the completeness check (FR-006a) reports any node id of the serial file found in an xdist lane as a duplicate of the `lint` serial step.

Smaller option, named so the merge can pick it: the import-time guard alone (one short block in one test file) already prevents the corruption; the shared exclusion source only prevents false reds from `collect_ignore` files. I keep both because the second costs one list.

###### INV-019: the completeness check has no placement that fits either reading's time budget. REAL, as worded in Rounds 1 and 2.

Why it is real: A's FR-006 compares against "the full collected suite". If that means a second whole-suite collection (about 90 s for 45,032 items per the seed), then under Reading B it eats most of the roughly 115 s test budget inside the job; as a separate per-push job it runs in parallel but adds to the developer's wait and blurs A's own boundary rule; under Reading A as a gate step after the shards it adds a full collection to the time to all results. The fix is to stop collecting twice: every test job already collects its own share, and the only ways a test can go missing are exclusion, deselection or omission from a list, all of which can be recorded without a second collection.

Requirement text (both readings, with placement per reading):

> **FR-006a, completeness check without a second full collection.** The check reads only: (1) a file assignment table, built by listing files under `testpaths` that match `python_files` (`pyproject.toml` lines 108-109) without importing them, minus the exclusion source of FR-007a; (2) each test job's own collected node ids (from the JUnit XML or equivalent it already writes) and the node ids it deselected (recorded by a short pytest hook); (3) the machine-readable ledger (FR-006b). It fails when a file is assigned to no lane or to two, or when a collected-or-deselected node id is neither run in exactly one per-push lane, nor found in a destination lane's selection, nor covered by a ledger row. It never runs a whole-suite collection of its own. Shards under Reading A receive whole files; a file is split across shards only by a selection whose excluded ids are recorded in (2), never by passing node-id slices.
> Placement, Reading A: the file-level part runs in the step that builds the shard lists, before any shard starts; the node-level part runs as a step of the existing "Test on Python 3.10" gate job. Its time is outside L and inside the time to all required results (INV-026 text).
> Placement, Reading B: both parts run as the last step of the one job, after pytest, and their time counts in J.
> Check: in every final run the check step's elapsed time is recorded and is at most 10 s (this spec's number; the owner may change it); no per-push job runs `--collect-only` over the whole suite; the FR-006 dry runs (one file or id removed from every lane, one duplicated) each fail the check.

This also answers the probe's point that a separate per-push check job is "a split in disguise": under Reading B the check stays inside J, so nothing is moved out of the measured job.

###### INV-027: under Reading B the ten-strategy portfolio aims at the wrong files. REAL.

Why it is real: the merged portfolio (C's ten mechanisms, C-001) puts eight non-scheduling strategies on the ten slow files (about 2,000 worker-seconds). Even deleting all ten leaves about 1,130 worker-seconds, about 282 s on 4 workers, plus about 130 s fixed: 412 s, about 3.0x, not 5x. Reading B needs about 670 more worker-seconds removed from roughly 996 other files, or a large collection cut. Sharding (S-02) counts for nothing under Reading B; work-stealing (S-01) only shortens the idle tail. "Report an unmet target" (C-017) is honest but lets the plan run all ten trials before anyone sees that Reading B cannot close. A's own section 5 arithmetic showed this; the consensus did not turn it into a gate.

Requirement text (cannot be closed without the owner's reading; each reading's need is stated):

> **FR-016, budget-closing gate.** After the baseline profile (FR-002) and again after the isolated trials, the evidence file holds a budget table built only from measured numbers: required per-push work removal R = measured total worker-seconds minus workers x (B/5 minus measured setup minus measured collection and worker start); the ceiling of each retained strategy (its measured saving on its batch, and on any further files it legitimately applies to); and the gap R minus the sum of ceilings. The ten strategy trials (REQ-1420004) are a record of experiments and are never by themselves the delivery plan for either reading.
> Reading B: if the gap is positive, work on the remainder starts only after the owner picks one route, quoted in the evidence file: (a) apply an already-tested mechanism beyond its trial batch to named remainder files (an application of a tested strategy, recorded per file, not an eleventh strategy); (b) ledgered moves or drops in the remainder, approved under section 7; (c) stop and report Reading B NOT DEMONSTRATED with the numbers (B's R10).
> Reading A: the same table is computed for L at the chosen shard count; a positive gap is closed by the shard count (INV-024 text) and by the large-item strategies, not by drops.
> Check: the budget table exists with measured inputs and run links; under Reading B with a positive gap, the owner's route choice is quoted before any change to remainder files lands.

Using the seed's estimates only for orientation: R is about 3,130 - 460 = 2,670 worker-seconds against 2,000 in the ten files, so the gap is at least about 670 under Reading B even at 100 percent removal. Under Reading A the gap closes by shard count alone if the measured totals resemble the estimates.

##### MEDIUM findings

- **INV-004, tests that depend on their neighbours (REAL).** "**NFR-004a.** Every red result of a kept test in any run of the experiment window (baseline, trials, shard-count sweep, final runs) is logged with its run link and is either explained (a real regression fixed, or a named infrastructure failure) or blocks acceptance as a flake. Two final runs use a different placement (Reading A: another shard count or reversed file order; Reading B: a different worker count) and must give equal outcomes per node id. The report states the detection power: 5 green runs miss a test that fails 10 percent of the time 59 percent of the time." Check: flake log with zero unexplained red results; two placement-varied runs with equal outcomes. Rarer flakes stay a documented risk held by the owner under D8.
- **INV-007, a nightly lane would test the wrong branch (REAL).** "**FR-010a.** A merge-only lane triggers on push to `integration` (and `master`, `staging`, as `test.yml` lines 4-5 do). A cron schedule alone is not allowed, because GitHub runs scheduled workflows on the latest commit of the default branch (`master`), not on `integration`; a scheduled run, if added, checks out `integration` explicitly and records the commit it tested." Check: after a merge to `integration`, the lane has a run on that commit, linked in the evidence file.
- **INV-010, the runtime check cannot see a test that vanished from both sides (REAL for ignores and deselects; deletion is a reviewed risk).** "**FR-006b.** The ledger has a machine-readable form (one row per node id or file, with action and destination) that FR-006a reads; any ignored file, deselected id or file missing from every lane without a matching row fails the check. The acceptance-time comparison against the frozen baseline node-id list (C-007) stays." Check: a dry run adding one `--deselect` with no ledger row fails; with a row it passes. A test file deleted in a later ordinary pull request is outside this check and is reviewed in that pull request's diff (risk owned by that change's reviewer).
- **INV-012, "54 of 54 agreed" hides unsettled points (REAL as a reporting defect).** "The merged spec has an Assumptions section listing A-008 to A-013, each with the requirement that checks it or the owner decision that holds it: A-008 to D4 and D6; A-009 to FR-010 and NFR-010a; A-010 to NFR-003 and the INV-026 text; A-011 to the INV-016 text; A-012 to NFR-004a; A-013 to the INV-022 freeze. Shared ties carry text: X-006 uses the Round 2 merged requirement (fresh per-case timers, warm-up counted, `1MB-big` alone, control as fixed cost); S-003 uses one label, 'Check:'. The convergence score is reported with these caveats." Check: the section exists and every row names its check or decision.
- **INV-016, node ids that change when a grid row is removed (REAL; lines 2573, 3025, 3357).** "**FR-004a.** Before any grid prune, the baseline node-id list is frozen and stored, and ids built from a loop index are replaced by ids built from the case content, in a separate rename-only change whose machine-made old-to-new map (matched on parameter values, not ids) is one-to-one with equal outcomes. The prune change then follows; its set difference must equal its ledger rows. Under Reading A the partition aggregates timings by file, so renumbering inside a file does not stale it." Check: rename-only map has no unmatched ids; prune difference equals ledger rows.
- **INV-022, a timing record that refreshes itself during measurement (REAL; this is A's NFR-006 and I change it).** "**NFR-006 (revised).** The timing record is a file committed to the repo, regenerated by one documented command from a run's timing artifact and landed by an ordinary pull request; it is never fetched across runs at run time. From the first baseline run to the last final run it is frozen: every measured run records the hash of the timing record and of the partition it used, and all runs within one comparison share one hash." Check: hashes listed per run; equal across the three final runs. The same change closes INV-001 (no cross-run token or fork access needed).
- **INV-024, the shard-count sweep may stop below the count that passes (REAL).** "S-02 chooses the shard count from measured data: K_pred is the smallest count whose predicted L, from FR-002 totals plus measured per-shard setup and collection, is at most 0.9 x B/5; the sweep tries K_pred - 2, K_pred and K_pred + 2, capped by the concurrency limit recorded under NFR-003. Reading A is reported NOT DEMONSTRATED only if the largest count tried gains less than the run-to-run spread over the next smaller one." Check: K_pred arithmetic and at least one count above it appear in the evidence file.
- **INV-025, the longest of K noisy shards compared with one baseline job (REAL, small).** "L stays the maximum over shards; its upward bias is conservative and is not corrected. The verdict states the margin (B/5 minus median L) and the spread of the three final and three baseline values; if the margin is smaller than the larger spread, the verdict is BORDERLINE and a run extension fixed with NFR-002 before any result (for example 3 more final runs) decides it." Check: margin, spreads and classification are in the evidence file.
- **INV-026, a passing shard time while developers still wait as long (REAL).** "Under both readings the report also gives W, the time from the first job's start to the end of 'Test Summary', each sibling job's time and the queue delay, with its own verdict line (W against one fifth of the same measure on the baseline runs: PASS, FAIL or NOT DEMONSTRATED). It does not replace the L or J verdict; whether W is the real target is added to the owner's D1 question. If W fails while L or J passes, the report names the job that bounds W." Check: three verdict lines (L or J, W, and the bounding job) per final run.

Two LOW findings closed by the same texts: INV-001 (timing record unreachable on fork or first-branch runs) by the revised NFR-006 above; INV-017 (empty shard exits with code 5) by "the partition never emits an empty shard or lane: the shard count is capped at the number of files, and a lane left empty by a drop is removed in the same change", checked by a dry run with a shard count larger than the file count.

##### Final position

**Take from A:**
- The runtime completeness check under both readings, now specified as FR-006a (no second collection) plus FR-006b (ledger as machine input).
- The partition with one source of truth, automatic placement of new files and the one-command local shard rerun, for Reading A only (FR-004, FR-005, FR-014); timing record as a committed, frozen file (revised NFR-006).
- Swarm exclusion limited to node ids the swarm lanes actually collect (S-06), with outcomes compared because the lanes run without xdist.
- Stable check names through a gate job (FR-010), now with fail-closed propagation (NFR-010a).
- Explicit file lists per shard (C-015), bound by the exclusion source (FR-007a).
- The "split in disguise" rule as a proposal for the owner, and `--maxfail` kept per shard or job.
- The batch arithmetic as orientation, labelled as log-timestamp estimates, turned into the measured budget gate (FR-016).

**Take from B:**
- The four-action ledger (drop, merge, move, reduce) with "Still covered by" backed by proof and a revert path.
- The landing order (waste first, restructure last) as a rule for when retained changes merge, not for when trials run.
- The baseline control for reporting flags, the per-item ceiling with measured overhead subtracted, "no change mixes a test cut with a CI restructure", no reruns or `continue-on-error`, and R10 (measure first, report to the owner before any large drop).
- The reviewer/owner approval split.

**Take from C:**
- "NOT DEMONSTRATED, never PASS by substitution", and the closing rule that no design turns an open decision into an acceptance rule.
- Disjoint saved primary manifests, with multi-file manifests for the two scheduling trials; the ten code-grounded mechanisms, with the repository-preparation batch widened to the two uncovered slow files.
- Benchmark integrity (FR-008), duplicate removal only after outcome comparison (FR-009), tier trigger/owner/failure response/run evidence (FR-010, plus FR-010a).
- Counting by execution multiplicity and seven outcome categories; elapsed saving kept apart from total runner work; dependency declaration with recorded versions; mirror, paid-test and offline safeguards.

**Drop:**
- From A: selection of the timing tier by unused markers; "100 s items must be broken up first"; "no approval" for moves between per-push jobs; the template and grid-drop mechanisms for the shadow-exit and ccsession-tiers files; the three-action ledger; the automatic cross-run timing refresh; FR-007's count-only check as the sole serial guard.
- From B: FR-006's global `imm`/`inv` exclusion; "not tried, why" rows; the "about half of 90 s" ceiling; the fixture inventory; `-v` trimming as a credited strategy; R11's `--ignore` as the guard for explicit paths.
- From C: one-file batches for the scheduling trials; node-id slices for sharding; owner approval for a duplicate removal that carries id and outcome proof.

##### Remaining disagreements

1. **Speed-case cost (X-006).** I still read 402 s as contention-inflated (404 runs at an average equal to the worst recorded single run); C holds that this is not established. Both sides accept fresh per-case timers, so this changes no requirement.
2. **Serial-file self-guard.** I propose the import-time xdist refusal in `tests/cli/test_verify_sync_hooks.py` (FR-007a). Others may call it a test change outside scope; I keep it, because it is the only guard that does not depend on every future list builder being written correctly.
3. **Check placement under Reading B.** I hold that the completeness check runs inside the one job and its seconds count in J. A sibling job that runs no tests would also be defensible, but it lengthens the developer's wait and invites the "split in disguise" argument; the owner can overrule.
4. **The 10 s bound on the check step and the 0.9 margin in K_pred** are this spec's numbers, not sourced; the owner may change them.
5. **Approval for proven duplicates (X-003).** I side with B: a reviewer approves when the destination lane collects the same ids and they pass there. C still regards that proof as necessary but not sufficient when execution settings differ.

Not checked this round: the CI pytest version, the live ruleset, the repo's default branch from `origin/HEAD` (blocked by a session guard; taken from session context), and any live timing. No tests, runs or git writes were made.

### Variant B Final Position

#### Round 3, advocate for Variant B (refactorer: technical debt, simplification, minimal-risk paths), second speaker

Scope: close the four HIGH and nine MEDIUM unaddressed findings of the fault-finder report (`invariant-probe.md`, the Round 2.5 list of assumptions the Round 2 consensus left uncovered) with text the merged spec can paste in. "Reading A" means splitting the job counts (the longest shard is measured, written L). "Reading B" means one job must reach the target (its time is written J). W is the time from the first job's start to the end of "Test Summary". B is the comparable baseline time. I do not choose between the readings; that is the owner's open decision (D1).

My method for every finding: take Variant A's Round 3 text (`round3-A.md`) as the draft, keep what works, and replace any part that adds a guard where a smaller change removes the cause.

Repo facts I re-read this round (read-only):
- `.github/workflows/test.yml` lines 191-200: "Test Summary" has `if: always()` (line 195) and fails only when a needed result contains `failure` or `cancelled` (line 199); `skipped` is not tested. The jobs `test`, `swarm-marker-matrix`, `lint` have no job-level `if` and no `permissions`; only `doctor-check` sets `permissions: contents: read` (lines 151-152). `swarm-marker-matrix` (lines 49-80) is a separate job with no `needs` link to `test`, so nothing inside the `test` job can read the swarm lanes' results.
- pytest in the local uv cache (three cached copies of `_pytest/main.py`, same line numbers): in the directory collector, a file is passed to the ignore hook only `if not self.session.isinitpath(path)` (lines 584-586); directories use the same test with parents (line 575). The ignore hook (lines 440-464) is where `collect_ignore` (444-446) and `--ignore` (448-450) are applied. So a file named on the command line skips both guards; a file reached by recursing from `tests/` does not. Empty selection returns `NO_TESTS_COLLECTED` (line 392). The CI pytest version is not pinned (A's finding; I did not re-read `pyproject.toml`), so the exact CI behaviour is UNVERIFIED.
- `tests/cli/test_verify_sync_hooks.py` lines 7-15 ("DO NOT RUN WITH pytest-xdist") and 38-44 (paths under `src/superclaude/hooks/` and `.claude/hooks/`).
- `tests/conftest.py` lines 16-18 (`collect_ignore = ["sprint/test_property_based.py"]`) and 42-49 (`paid_real` skip in `pytest_collection_modifyitems`).
- `tests/hooks/test_launch_level_guard.py`: ids built from a loop index at lines 2573, 3025 and 3357; content-based ids at 1879, 3585, 3648, 3868, 4352, 4627, 4656 and 4749. Module global `_SPD_ROWS` at line 1060; `tests/worktree_cleanup/conftest.py` line 29 sets `sys.modules["worktree_cleanup"]`.
- `tests/identity/test_github_files_and_floors.py` line 62 already parses `test.yml` with `yaml.safe_load`, so a static workflow assertion has an existing home.

Not re-checked by me: the GitHub documentation on skipped jobs reporting Success (taken from A's quote, consistent with the probe), the repo's default branch, the live ruleset, any CI timing.

##### HIGH findings and closing requirements

###### INV-006: a failed, skipped or never-started shard can leave both required checks green. REAL.

Evidence: line 199 tests only `failure` and `cancelled`. Under Reading A, a gate job named "Test on Python 3.10" with the default condition is skipped when a shard fails; a job skipped by a condition reports Success, and "Test Summary" sees `skipped`, which line 199 ignores. Today the hole is latent because no needed job has an `if`.

Reaction to A's NFR-010a: ACCEPT, with two amendments. (1) The induced throwaway-branch runs prove the rule once; nothing keeps it after the issue closes. A static assertion in the test file that already parses `test.yml` (line 62 of `test_github_files_and_floors.py`) costs one short test and turns the rule into a permanent check. (2) Under Reading A, an empty shard list is a fifth induced case (it ties to INV-017).

Requirement text (both readings):

> **NFR-010a, fail-closed result propagation.** Every job that turns other jobs' results into one required result ("Test Summary" under both readings; "Test on Python 3.10" when it is a gate job under Reading A) runs with `if: always()` and fails unless every job it needs reports exactly `success`; `failure`, `cancelled` and `skipped` all fail it. "Test Summary" needs every per-push job (every shard or the one job, any job that builds shard lists, both swarm lanes, `lint`, `doctor-check`), directly or through a gate that follows the same rule. A job designed to be absent on some events (for example a merge-only lane) is never in the `needs` of a per-push aggregator. A test in the existing workflow-parsing test file asserts both properties for every aggregator job in `test.yml`.
> Check: the static assertion passes on the changed workflow and fails on a copy with `skipped` removed from the condition; on a throwaway branch started through the coordinator, each induced case turns both required checks red, run links in the evidence file. Reading A cases: one shard fails; one shard is cancelled; the list-building job fails; the list-building job emits an empty list; one needed job is skipped by an `if`. Reading B cases: one needed job is cancelled; one needed job is skipped by an `if`.

###### INV-015: explicit file lists bypass the protection that keeps the hook-rewriting file out of parallel runs. REAL.

Evidence: pytest calls the ignore hook only for paths it reaches by recursion (`main.py` lines 584-586), and both `--ignore` (`test.yml` line 47) and `collect_ignore` (`tests/conftest.py` line 16) live inside that hook. C-015 chose explicit per-shard file lists, so a list built by globbing `tests/` hands `tests/cli/test_verify_sync_hooks.py` to an xdist shard, where it rewrites hook files beside other readers. My own R11 ("stays `--ignore`d in every parallel command") does nothing for explicit paths; I withdraw it as the guard.

Reaction to A's FR-007a: AMEND. A keeps command-line lists and adds a filter plus an import-time guard: two guards around a bypass. The smaller change removes the bypass. Deliver each shard's file set through a `pytest_ignore_collect` hook in `tests/conftest.py` that reads the committed partition and the shard index from environment variables, and keep the command as `pytest tests/ ... --ignore=tests/cli/test_verify_sync_hooks.py`. Files are then reached by recursion, so pytest's own hook still applies `--ignore` and `collect_ignore` with no new list; the shard hook returns True only for a test file owned by another shard and None otherwise. This keeps the property C-015 was won on (a shard never imports a file it does not own), and the local one-command rerun (A FR-014) becomes `SHARD_INDEX=<i> SHARD_COUNT=<k> uv run pytest tests/ -n auto`. I keep A's import-time refusal in the serial file as the second line: it is three lines, it changes nothing outside xdist (`make test` and the `lint` step run without xdist), and it does not depend on any future list builder being right. The hook route is checked only against the pytest code path, not run; if the dry run shows unowned files still imported, A's filtered explicit lists are the fallback.

Requirement text (both readings):

> **FR-007a, exclusions keep working for every selection.** No per-push command passes test files or node ids that pytest would otherwise reach by recursion; a shard (Reading A) or tier selects its files through an ignore-collection hook over the committed partition, so `--ignore` and `collect_ignore` keep applying. Any command that still names files or ids on the command line removes the serial file and every `collect_ignore` entry from them. `tests/cli/test_verify_sync_hooks.py` fails at import with a named message when `PYTEST_XDIST_WORKER` is set.
> Check: a dry run that assigns the serial file to one shard fails at collection with the named message and leaves `git status` clean under `src/superclaude/hooks/` and `.claude/hooks/`; a dry run of every shard reports that no shard imported a file outside its assignment (for example by `--collect-only` per shard listing only owned files); `sprint/test_property_based.py` is collected by no shard.

Under Reading B nothing changes for the one job (it already recurses from `tests/`); the rule binds any tier or lane that is given files or ids.

###### INV-019: the completeness check has no placement that fits either reading's time budget. REAL, as worded in Rounds 1 and 2.

Evidence: a second whole-suite collection is about 90 s (seed) against a test budget of about 115 s under Reading B, and adds to W under Reading A.

Reaction to A's FR-006a: ACCEPT the core (no second collection), AMEND three parts.
1. **No cross-shard JUnit merge.** With whole-file shards, loss or duplication across shards can only happen at file level, which is a static check of the partition against a file listing (glob over `testpaths` and `python_files`, no import) and takes well under a second. A file that fails to import fails its own shard with a collection error, and NFR-010a turns that red. Node-level comparison is needed for only two things: ids deselected inside a job, and ids the ledger says are covered by another lane.
2. **Placement under Reading B is wrong in A's text for the cross-lane part.** A puts the whole check as the last step of the one job. The swarm lanes are separate jobs with no link to `test` (`test.yml` lines 49-80); the one job cannot see their collected ids without waiting for them. The cross-lane comparison therefore runs in "Test Summary" (or the Reading A gate), which already waits on every job. It runs no tests, so A's own "split in disguise" rule (which is about moving tests) does not touch it. Merge-only lanes are proved by C FR-010 destination run evidence, not per push (my Round 2 point).
3. **The recording hook changes the command line.** A `pytest_deselected` recorder or any report flag must be in the baseline runs too, or measured with and without (B's baseline flag control, U-009); otherwise its cost is hidden in the after time.

Requirement text (both readings, placement per reading):

> **FR-006a, completeness check without a second collection.** The check reads only: (1) the committed partition or lane table and a file listing of `testpaths` matching `python_files`, made without importing; (2) the deselected node ids each test job records in-process through a `pytest_deselected` hook; (3) the collected node ids of the lanes the ledger names as destinations (swarm lanes, moved tiers), from reports those lanes already write; (4) the machine-readable ledger (FR-006b). It fails when a test file is in no lane or in two, when a deselected id has no ledger row, or when a ledger row's destination lane did not collect the id. It never runs a whole-suite `--collect-only`.
> Placement: parts (1) and (2) run inside each test job as its last step; their time counts in J (Reading B) or in that shard's time (Reading A) and is at most 10 s (this spec's number; the owner may change it). Part (3) runs in "Test Summary" (or the Reading A gate job); its time is outside J and L and inside W.
> Check: in every final run each in-job check step is at most 10 s; no per-push job runs a whole-suite collection; the baseline runs carry the same recording hook and flags; dry runs (one file removed from every lane, one file in two lanes, one unledgered `--deselect`, one ledger destination that does not collect its id) each fail the check.

###### INV-027: under Reading B the ten-strategy portfolio aims at the wrong files. REAL.

Evidence (seed numbers, re-done): with all ten slow files removed, about 1,130 worker-seconds remain, 1,130 / 4 = 282 s, plus about 130 s fixed = 412 s, 1,219 / 412 = 2.96x. The Reading B test budget is 4 x (244 - 39 - 90) = 460 worker-seconds, so at least 670 worker-seconds (59 percent of the remainder) must go from about 996 other files or from fixed cost. C FR-003 aims exactly ten mechanisms at the slow files; "report an unmet target" (C-017) arrives only after all ten trials.

Reaction to A's FR-016: ACCEPT, with three amendments. (1) The table also ranks the remainder by measured per-file cost, because the owner's route depends on its shape: if the next 20 files hold most of the gap, route (a) is cheap; if the gap is spread at about 1 s per file over hundreds of files, file-by-file work cannot close it and only fixed-cost cuts or moves can. (2) The first computation happens after the baseline profile and before any retained change lands, and under Reading B a positive gap goes to the owner then (my R10, "report to the owner before any large drop"), not after ten trials. (3) State that the ten trials stay required under both readings (REQ-1420004); FR-016 governs delivery, not the trial list. Under Reading B, sharding credits nothing and work-stealing credits only its measured idle-tail cut.

Requirement text (cannot be closed without the owner's reading; each reading's need is stated):

> **FR-016, budget-closing gate.** After the baseline profile (FR-002), before any retained change lands, and again after the isolated trials, the evidence file holds a budget table from measured numbers only: required per-push work removal R = measured total worker-seconds minus workers x (B/5 minus measured setup minus measured collection and worker start); the measured ceiling of each strategy on its batch and on any further files it applies to; the gap R minus the sum of ceilings; and the remainder files ranked by measured cost with the cumulative share of R they hold. The ten strategy trials are required under both readings and are never by themselves the delivery plan.
> Reading B: if the gap is positive, the owner is shown the table and work on remainder files starts only after the owner picks one route, quoted in the evidence file: (a) apply an already-tested mechanism to named remainder files (recorded per file, not an eleventh strategy); (b) ledgered moves or drops under section 7 and the owner's D2 boundary; (c) stop and report Reading B NOT DEMONSTRATED with the numbers.
> Reading A: the same table is computed for L at the chosen shard count; a positive gap is closed by the shard count (INV-024 text) and the large-item strategies, not by drops.
> Check: the table exists with measured inputs and run links at both points; under Reading B with a positive gap, the owner's quoted route predates any change to remainder files.

##### MEDIUM findings

- **INV-004, tests that depend on their neighbours. REAL** (`_SPD_ROWS`, guard file line 1060; `sys.modules` set at `tests/worktree_cleanup/conftest.py` line 29). ACCEPT A's NFR-004a, amended so the placement-varied runs reuse runs already planned: "Every red result of a kept test in the experiment window is logged with its run link and is explained or blocks acceptance. Under Reading A the shard-count sweep already gives two placements; under Reading B one final run uses a different worker count. Outcomes per node id must match. The report states that 5 green runs miss a 10 percent flake 59 percent of the time." Check: flake log with zero unexplained reds; placement-varied runs equal per node id. Rarer flakes stay a documented risk held by the owner (D8).
- **INV-007, a nightly lane would test the wrong branch. REAL** (scheduled runs use the default branch; pull requests target `integration`). ACCEPT A's FR-010a, amended to the smallest form: "A merge-only lane is a job in `test.yml` with `if: github.event_name == 'push'`, so it runs on push to `integration`, `master` and `staging` (lines 4-5); it is not in Test Summary's `needs` (NFR-010a). A cron trigger alone is not allowed; a scheduled run, if added, checks out `integration` explicitly and records the commit." Keeping it in `test.yml` avoids a new workflow file that the identity tests' fixed workflow list would not check. Check: after a merge to `integration`, the lane has a run on that commit, linked in the evidence file.
- **INV-010, a test that vanished from both sides passes the check. REAL** for ignores and deselects. ACCEPT A's FR-006b, amended to one source: "The ledger is one machine-readable file that is also the human table (no second copy); FR-006a reads it, and any ignored file, deselected id or unassigned file without a matching row fails." Check: an unledgered `--deselect` fails, the same with a row passes. A test file deleted in a later pull request is outside the check; that risk is held by that pull request's reviewer.
- **INV-012, "54 of 54 agreed" hides unsettled points. REAL** as a reporting defect. ACCEPT A's text unchanged: an Assumptions section maps A-008 to A-013 to a check or owner decision, shared ties carry their merged text (X-006: fresh per-case timers, warm-up counted, `1MB-big` alone, slow control as fixed cost; S-003: one label, "Check:"), and the score is reported with these caveats. Check: every row names its check or decision.
- **INV-016, node ids that shift when a grid row is removed. REAL** (loop-index ids at guard file lines 2573, 3025, 3357). ACCEPT A's FR-004a; it is the standard refactoring rule of separating a rename from a behaviour change. Amendment: "the rename-only change fails if two parameter sets map to one new id." Check: the machine-made old-to-new map (matched on parameter values) is one-to-one with equal outcomes; the later prune's set difference equals its ledger rows.
- **INV-022, a timing record that refreshes itself during measurement. REAL.** ACCEPT A's revised NFR-006 in full: committed file, regenerated by one documented command and landed by an ordinary pull request, frozen from the first baseline run to the last final run, hash recorded per run. This is the simplification I asked for in Round 1 (no automatic refresh machinery), and it replaces my NFR-007 "named refresh trigger" with that one command. Check: hashes equal across every run of one comparison.
- **INV-024, the shard-count sweep may stop below the count that passes. REAL** (seed capacity 4,340 worker-seconds needs K=10). ACCEPT A's K_pred rule, amended: "per-shard collection time is measured at each K tried, not assumed to be 90 s, because file-level selection changes it; K is also capped by the concurrency limit recorded under NFR-003." Check: K_pred arithmetic, measured per-shard collection and at least one count above K_pred in the evidence file.
- **INV-025, the longest of K noisy shards against one baseline job. REAL, small.** ACCEPT A's text: L stays the maximum (a conservative bias); margin below the larger spread gives BORDERLINE, decided by an extension run count fixed with NFR-002 before any result. Check: margin, spreads and classification recorded.
- **INV-026, a passing shard time while developers still wait as long. REAL** (Test Summary needs all four jobs, `test.yml` line 194; `doctor-check` installs the Claude CLI through npm, line 176, duration unknown). ACCEPT A's W verdict line, amended: "W on the baseline is taken from the same baseline runs (no extra runs), and the report names the job that bounds W." Whether W is the real target joins the owner's D1 question. Check: three lines per final run (L or J verdict, W verdict, bounding job).

LOW findings A also closed, which I accept: INV-001 (timing record unreachable on fork or first-branch runs) is closed by the committed, frozen timing file. INV-017 (empty shard exits with code 5, `main.py` line 392) is closed by A's cap of the shard count at the number of files and removal of an emptied lane in the same change; with hook delivery an empty shard still exits 5, so the cap is needed, and NFR-010a's empty-list case catches a matrix that never starts.

##### Final position

Take from A:
- The runtime completeness check under both readings (FR-006a as amended above) plus the ledger as machine input (FR-006b).
- The partition with one source of truth, automatic placement of new files and the one-command local shard rerun, Reading A only; the timing record as a committed, frozen file (revised NFR-006).
- Fail-closed result propagation (NFR-010a) and the stable check name through a gate job (FR-010).
- The budget-closing gate (FR-016), the K_pred rule, the W verdict line, the BORDERLINE rule, the rename-before-prune rule (FR-004a), the flake log (NFR-004a), the push-triggered lane (FR-010a).
- Swarm exclusion limited to ids the swarm lanes actually collect; the "split in disguise" rule as a proposal for the owner; `--maxfail` kept per shard or job; the import-time xdist refusal in the serial file.

Take from B:
- The four-action ledger (drop, merge, move, reduce) with "Still covered by" backed by id and outcome proof and a revert path.
- The landing order (waste first, restructure last) for retained changes, not for trials.
- The baseline flag control, now also covering the completeness recorder; the per-item ceiling with measured overhead subtracted; no change that mixes a test cut with a CI restructure; no reruns or `continue-on-error`; R10 (measure, then report to the owner before any large drop), now made concrete by FR-016.
- The reviewer/owner approval split.

Take from C:
- "NOT DEMONSTRATED, never PASS by substitution", and no design turns an open decision into an acceptance rule.
- Disjoint saved primary manifests, multi-file manifests for the two scheduling trials, the ten code-grounded mechanisms with the repository-preparation batch widened to the uncovered slow files.
- Benchmark integrity (FR-008), duplicate removal only after outcome comparison (FR-009), tier trigger, owner, failure response and destination run evidence (FR-010).
- Execution multiplicity and seven outcome categories; elapsed saving kept apart from total runner work; dependency declaration with recorded versions; mirror, paid-test and offline safeguards.

Drop:
- From A: command-line file lists as the shard delivery (replaced by hook selection under FR-007a, with filtered lists as fallback only); a JUnit merge across shards; the Reading B placement of the cross-lane check inside the one job; the automatic cross-run timing refresh; FR-007's count-only check as the sole serial guard; "100 s items must be broken up first"; marker-based tier selection.
- From B: R11's `--ignore` as the guard for explicit paths; FR-006's global `imm`/`inv` exclusion; "not tried, why" rows; the "about half of 90 s" ceiling; the fixture inventory; `-v` trimming as a credited strategy; NFR-007's refresh trigger (replaced by the frozen committed file).
- From C: one-file batches for the scheduling trials; node-id slices for sharding; owner approval for a duplicate removal that carries id and outcome proof.

##### Remaining disagreements

1. **Shard delivery (with A).** I hold that shards select files through an ignore-collection hook so pytest's own exclusions keep applying; A keeps command-line lists with a filter. Both close INV-015 once the import guard is in; mine removes the bypass rather than guarding it. A dry run decides; filtered lists are the fallback.
2. **Cross-lane check placement under Reading B (with A).** A puts the whole check inside J; I put the in-job part in J and the cross-lane part in "Test Summary", because the one job cannot see the swarm lanes' ids without waiting for them. A check step that runs no tests is not a split in disguise. The owner can overrule.
3. **Static workflow assertion (my addition to NFR-010a).** One test in an existing file keeps the fail-closed rule after the issue closes. Others may call it scope growth; I keep it for the same reason all three sides kept the runtime completeness check.
4. **Approval for proven duplicates (X-003).** A reviewer approves when the destination lane collects the same ids and they pass there; C still holds that proof is necessary but not sufficient when execution settings differ.
5. **Cause of the 402 s speed-case figure (X-006).** No position on the cause; fresh per-case timers settle it, and no requirement depends on it.
6. **The 10 s check bound and the 0.9 K_pred margin** are this spec's numbers, not sourced; the owner may change them.

Not checked this round: the CI pytest version, whether the conftest ignore-hook route skips import of unowned files in a real run (code path read only), the GitHub skipped-job documentation (taken from A), the default branch, the live ruleset and any live timing. No tests, runs or git writes were made.

### Variant C Final Position

#### Round 3: Variant C advocate, test quality

##### HIGH findings and closing requirements

This is proposed requirement text for the final merged specification. It does not approve implementation, test removal or a change to the meaning of the speed target. Reading A means parallel jobs count and the longest test shard is measured. Reading B means one test job must meet the target. The owner still chooses between them.

Let B be the comparable baseline job time, L the longest candidate shard time, J the candidate single-job time, and W the time from the first required job starting until all required results are available. All job times include setup and teardown. A short result-combining job is not L or J. Queue delay and submission-to-required-results time are reported separately from W.

I read all requested debate statements, position files, variants, the comparison, the consensus table and the seed brief completely. I checked the repository with Read, Grep and Glob, not Codegraph, because no fresh-index brief was supplied. The requirement changes below close specification gaps; none is a claim that the proposed checks or speed target already pass.

The two proposals answered here are the architecture advocate's final statement at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/debate/round3-A.md` and the simplification advocate's final statement at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/debate/round3-B.md`.

###### Required checks can conceal missing test work (INV-006)

**REAL.** The workflow at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.github/workflows/test.yml`, lines 191-200, runs Test Summary with `if: always()` but rejects only `failure` and `cancelled`, not `skipped`. Its dependencies are the main test job, swarm matrix, lint and doctor check. The proposed split adds another dependency boundary, where an ordinarily conditioned gate can be skipped after a prerequisite fails. Neither a dependency declaration nor preserving a display name proves correct failure propagation.

I also checked GitHub's public documentation, [Troubleshooting required status checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks). It explicitly says a conditionally skipped job reports Success and recommends `always()` with `needs` for a required dependent check. This confirms the mechanism independently of A's and B's statements. It does not verify this repository's live branch rules.

**Reaction:** Accept A's unconditional, success-only aggregation and B's permanent workflow regression test. Amend both: a matrix's combined job result is not proof that every expected shard existed. Require the expected shard list and complete reports as well. Also, do not promise that both named checks turn red for an unrelated sibling failure under Reading B: the single test job need not depend on lint, but Test Summary must reject lint's failure. Whole-workflow cancellation cannot guarantee that a gate runner starts; it must not be presented as successful evidence.

**Pasteable requirement text:**

> **NFR, required-result propagation:** Every required result-combining job shall run with `if: always()` and accept only an exact `success` result from every job required for that event, together with one complete, current-run report for each expected test execution; missing, skipped, failed, cancelled, duplicate or incomplete required work shall prevent success, and an empty expected shard list shall be rejected before launching a matrix. The required-for-event set shall cover the list builder, all shards or the single test job, both swarm executions, the serial hook step through lint, and the doctor check, directly or through equally strict combining jobs; intentionally absent later-tier jobs shall have an explicit event policy rather than a blanket skipped-result exemption.
> **Check:** A permanent regression test covers success, failure, cancellation, conditional skip, failed preparation, empty matrix, missing shard report and incomplete report; coordinator-triggered workflow examples show the Reading A test gate rejects failed or missing shard work and Test Summary rejects every required dependency failure under both readings, with cancellation never counted as a passing measurement.

Under Reading A the old Python 3.10 check name belongs to the strict test gate. Under Reading B it belongs to the actual single test job; Test Summary remains the strict cross-job gate. Report verification must identify the candidate commit, run attempt and shard or lane, so an old successful artifact cannot fill a missing current result. The later implementation must verify the live required-check rules before claiming merge protection is preserved.

###### Explicit file arguments bypass the serial-file exclusion (INV-015)

**REAL.** The current parallel command excludes the hook-rewriting test file through `--ignore`, whereas the serial lint step names it directly. The file at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/cli/test_verify_sync_hooks.py`, lines 7-15 and 38-44, explicitly warns against parallel workers and points at real source and mirror paths. Its mutation helpers restore files in `finally`, which does not make simultaneous readers safe.

I read the Python 3.10 cached pytest source at `/home/coder/.cache/uv/archive-v0/37b245Iassg63Jaej_n4Z/lib/python3.10/site-packages/_pytest/main.py`. Lines 584-586 call the ignore hook only when the file is not an initial command-line path. Lines 440-464 apply both command-line ignore settings and configuration ignore lists inside that hook. Thus explicit file arguments bypass those protections in this inspected copy. The shared configuration at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/conftest.py`, lines 15-18, separately excludes the optional property-based test; it does not list the serial hook file. These are two different exclusions, not two existing guards for the serial file.

**Reaction:** Accept A's filtered explicit lists and its refusal to import the serial file inside a parallel worker. Do not make B's new collection hook mandatory without a measured need. B's hook is a viable alternative if it preserves all existing exclusions and avoids importing unowned files, but the bypass can be closed without adding another shared hook. Reject the proposed acceptance test that both excludes the serial file and expects its import to fail: successful exclusion means it is never imported. Test prevention and the last-resort refusal separately.

**Pasteable requirement text:**

> **FR, safe test selection:** Every parallel selector shall apply one authoritative set of normalized exclusions before passing explicit files or test identifiers to pytest, preserving both the serial-only hook file and existing optional-dependency exclusions; the serial-only file shall also refuse collection inside an xdist worker, the parallel test process, before any repository mutation, and shall execute only in its isolated serial step with no concurrent reader of that checkout.
> **Check:** For both readings, poisoned file and identifier inputs containing the serial file are rejected before parallel launch, optional excluded files remain uncollected, a separate deliberately bypassed worker import fails before mutation, and the legitimate serial step retains its identifiers and outcomes with source and mirrors unchanged after failure cleanup.

Reading A applies this to every shard list. Reading B applies it to any explicit tier or lane selection, while an unchanged recursive selection keeps its existing exclusions. A hook-based design may satisfy the same requirement, but must prove the equivalent behavior with the actual CI-resolved pytest version. The cached copy is not proof of that exact version.

###### Completeness checking has an unspecified cost and placement (INV-019)

**REAL as a missing requirement, not proof that every implementation is too slow.** The consensus requires an ongoing comparison against the full collected suite but does not bound a second collection or place it in either measurement. The seed at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/seed-brief.md` reports about 90 seconds before the first result, not an isolated measurement of collection. A second full collection could consume a large part of Reading B's budget. Its exact cost still needs measurement.

The workflow source confirms that swarm jobs and the main test job are independent. The main job cannot inspect their finished reports without a new dependency or a wait. No existing step produces the proposed completeness record, so this is a requirement for later implementation, not a capability already present.

**Reaction:** Accept A's rule against collecting the whole suite a second time on every push. Accept B's placement of the cross-lane comparison in an existing combining job and its requirement to instrument the baseline too. Reject B's claim that file assignment alone proves completeness: deletion of one parameter row inside an assigned file still passes that check. Amend A's expectation that JUnit necessarily contains all collected or deselected items; the recorder must expressly capture collection, selection and completion, not infer them from an executed-test report. Replace the arbitrary ten-second bound with an explicit measured budget chosen before candidate timings.

**Pasteable requirement text:**

> **FR, bounded completeness checking:** On every push and pull request, completeness checking shall read a versioned expected-identifier manifest, the approved machine-readable change ledger, a non-importing file inventory and records emitted during each job's ordinary test collection and execution, rather than run another whole-suite collection; it shall reject unexplained missing identifiers, forbidden duplicates, unassigned eligible files, unauthorized deselection and incomplete required execution records, including loss of a parameter row inside an otherwise assigned file.
> **FR, check placement and timing:** Under Reading A, list validation shall precede shard launch and the combined identifier comparison shall run in the existing test gate or Test Summary; under Reading B, in-job validation and recording shall remain inside J, while only cross-lane report comparison may run in Test Summary, with no tests or full-suite collection moved there; all recording, transfer and checking costs shall be measured, charged to their actual jobs and W, and compared with a check-cost budget fixed before candidate timing results.
> **Check:** Each reading's evidence records check and recording overhead with matched baseline instrumentation; removing one file, removing one parameter row, duplicating one identifier, adding an unauthorized deselection or withholding one current-run report fails the required result, without a second per-push whole-suite collection.

The expected manifest is independent of the current selection, as specified below for disappearance detection. Existing optional exclusions are explicitly recorded as baseline policy. Later-trigger destinations use approved assignments in a per-push comparison and actual destination execution evidence at acceptance and on their defined trigger, not an invented destination run for every pull request. Putting only a report comparison in Test Summary is not moving test work out of J. It must nevertheless appear in W and cannot be concealed by a fast J verdict.

###### Ten trials are not a demonstrated single-job delivery plan (INV-027)

**REAL as an unclosed feasibility gap, not a proved impossibility.** Rechecking the seed and A's arithmetic gives 3,130 minus 2,000 = 1,130 estimated worker-seconds outside the ten slowest files. At four workers that is about 282.5 seconds; adding the rounded 130-second fixed cost gives about 412.5 seconds, or only about 2.96 times faster than 1,219 seconds. With those fixed costs, a roughly 244-second job leaves about 456-460 worker-seconds, so roughly 670 more worker-seconds would still need removal from the remainder.

These are conditional estimates, not a measured lower bound: the 3,130 total is partial timestamp evidence, the 90 seconds includes startup, and collection can change. The probe's statement that no C mechanism targets the remainder is too broad. C's swarm-duplication trial explicitly targets tests outside the ten slowest files, and the corrected scheduling manifests also extend beyond one slow file. Nothing currently quantifies enough eligible Reading B saving there.

I checked the real guard benchmark at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_guard.py`, lines 1029-1046, 1089-1096 and 1299-1359. It has a shared sample-count alias, a real timing assertion and an independent slow control. Savings cannot assume free deletion of all benchmark work. I also rechecked repository-preparation behavior at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/hooks/test_launch_level_pre_push.py`, lines 200-205 and 387-404, and `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/skills/test_release_protocol.py`, lines 587-592. A remote-reference reset is not private mutable state, and a test-name-dependent stub choice must survive preparation reuse. Those facts constrain safe savings; they do not supply runtime measurements.

**Reaction:** Accept A's early budget gate and B's ranked remainder and pre-landing owner escalation. Amend their arithmetic so repeated setup, overlapping strategy effects and different execution loads cannot be counted twice. Reject a promise that either sharding alone or all ten trial successes must close the target. Keep exactly ten distinct trial mechanisms, but do not confuse ten experiments with a fixed limit on the files to which a proven mechanism may later apply.

**Pasteable requirement text:**

> **FR, measured delivery feasibility:** After comparable baseline profiling and before retaining changes, and again after the ten trials, the evidence shall show each reading's measured fixed costs, retained setup/call/teardown work, available workers, indivisible-item limits, ranked remainder costs, non-overlapping demonstrated savings and optimistic ceilings separately, with any remaining time-budget gap; the ten trials shall remain required experiments rather than a claim that the ten slowest files alone form a sufficient delivery plan.
> **FR, conditional delivery routes:** If Reading A is selected, delivery shall choose and validate a feasible shard count and any needed large-item changes without assuming coverage loss is necessary; if Reading B is selected and a gap remains, the owner shall choose between applying an already-trialed mechanism to named remainder files, an explicitly approved collection-strategy replacement or ledgered coverage/cadence change, and stopping with Reading B NOT DEMONSTRATED, before work expands to those files or any new loss is retained; neither route shall credit test work moved to another per-push runner as a single-job execution saving.
> **Check:** The pre-landing and post-trial tables identify the residual gap with measured inputs and run links, any expanded scope or coverage change has the required recorded decision, and only final full-candidate hosted runs satisfying the selected reading can produce PASS.

For a single job, a useful necessary check is retained worker-seconds <= workers multiplied by (B/5 minus measured non-overlapping fixed overhead), provided the remaining time is positive. Passing that inequality is not sufficient: a long item, uneven scheduling or report overhead can still miss the target. For Reading A the same reasoning applies to each actual shard, with its own measured overhead and assignment. The owner need not answer the reading now to adopt these conditional requirements. Actual delivery acceptance remains blocked until that choice and the applicable coverage decisions are made. A safe stop closes the specification's escalation gap, not the unmet fivefold target.

##### MEDIUM findings

All nine are real requirement or reporting gaps. The following checks are requirements for later execution, not tests run in this round.

###### Changing worker placement can expose shared state (INV-004)

The guard benchmark's module-local result list and the module registration at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/worktree_cleanup/conftest.py`, lines 26-37, demonstrate process-local state, not an observed failure. Accept A's full failure log. Amend B's reuse of differently configured final runs: a different worker count cannot silently enter a final timing sample that promises fixed resources and placement.

> **NFR, placement regression screening:** Log every failed kept test throughout the experiment window and block acceptance on unexplained failures; compare outcomes and cleanup for the same candidate under at least two declared worker/shard placements, including failure cleanup, using separate correctness runs unless an already-planned run has exactly the required candidate and inputs.
> **Check:** Placement-varied runs reconcile per identifier, the final timing arm keeps fixed resources and placement, and no unexplained failure is hidden; five green runs are described as screening only, since a 10-percent independent failure can be missed with probability 0.9^5, about 59 percent, with residual flake risk held by the owner under the agreed repeatability rule.

###### A later lane must test the target branch (INV-007)

The branch policy at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/CLAUDE.md`, lines 126-135, makes integration the pull-request target. The existing workflow triggers pushes to integration, master and staging. GitHub's [event documentation](https://docs.github.com/actions/using-workflows/events-that-trigger-workflows), independently searched and extracted, says schedules run on the default branch. I did not verify the live default branch. That is unnecessary to establish that an unspecified scheduled checkout does not promise integration coverage.

Accept A's explicit tested branch and B's push-based simple option; do not require one particular workflow-file layout merely to avoid an identity-test update.

> **FR, later-lane branch coverage:** Every approved later lane shall name its tested branch, trigger, responsible person and failure response; a merge-only replacement shall test the pushed integration commit, and any scheduled alternative shall explicitly check out the approved target branch and record the actual tested commit rather than rely on the default checkout.
> **Check:** Destination run evidence contains the intended integration commit and moved identifiers; a separate later-lane result remains visible and owned even when that lane is intentionally absent from a pull-request summary.

###### Comparing two current selections cannot detect deleted tests (INV-010)

Accept the machine-readable ledger and B's single human-and-machine source. **Replace both advocates' exception for later deletions.** Their text acknowledges the reported hole but leaves it open: removing a test function or row from an existing file removes it from both current selections. Ordinary review is not the promised ongoing mechanical check.

> **FR, durable disappearance detection:** Keep the accepted expected-identifier manifest independently versioned and compare each run against it after only approved ledger and rename-map transformations; any missing known identifier, whether deleted, ignored, deselected or unassigned, shall fail unless its removal is explicitly recorded, and manifest updates shall be reviewed rather than automatically regenerated from the candidate selection.
> **Check:** Removing one test function or parameter row without changing the file assignment fails; an authorized ledger entry or one-to-one rename map explains that exact difference, while new collected identifiers are retained and incorporated through a reviewed manifest update.

This protects the previously accepted suite after the issue closes. It does not claim to detect every newly written function that never matches test discovery. Changes to discovery configuration, generators and manifest updates must remain visible in review; the non-importing file inventory separately catches eligible new files omitted by the selector.

###### A perfect vote score is not complete requirement coverage (INV-012)

Accept A's and B's explicit assumption mapping, but extend the check to the actual denominator and adopted tie text. The comparison at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/diff-analysis.md` lists 60 structural/content/conflict/assumption rows, including six assumptions not promoted to votes. The score at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/debate/convergence-round2.md` covers 54. The calculator at `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/debate/convergence.py` counts shared ties and excludes unique-contribution votes from that score.

> **NFR, complete decision accounting:** Report 54 voted rows separately from the six unscored assumptions, map all six assumptions to a checking requirement or an open owner decision, and give shared ties explicit adopted text rather than treat equal vote labels as implementation instructions.
> **Check:** The merged specification records approval/cadence, check-name continuity, runner availability, identifier stability, placement independence and suite stability, plus actual text for the check-label tie and fresh benchmark measurement tie; it makes no claim that the vote score proves these assumptions or runtime correctness.

###### Pruning rows can rename all following identifiers (INV-016)

Accept A's rename-before-prune rule and B's collision check. Direct reads of the guard benchmark source found loop-index identifiers in all three generators for git commands, GitHub commands and escape payloads, not just the two named in the probe. Include repeated equal parameter values in the mapping policy rather than silently merging them.

> **FR, stable identities before pruning:** Freeze the baseline manifest and replace positional grid identifiers with stable case keys in a separate behavior-preserving change; generate a complete one-to-one old-to-new map from parameter values plus stable occurrence keys where equal rows repeat, reject unmatched or colliding mappings, and remap or invalidate timing data before pruning.
> **Check:** The identity-only change preserves parameter values, assertions, outcomes and multiplicity; the later prune's missing identifiers equal exactly its approved ledger entries under either reading.

###### Automatic timing refresh can change the experiment (INV-022)

Accept A's committed timing input and B's documented manual regeneration command. Amend the freeze wording so a planned shard-count trial is allowed to change count, but not silently change its timing input or membership between repeat samples. Timing-input stability alone also does not prove the test tree stayed stable.

> **NFR, frozen comparisons:** Freeze and record the test-tree, timing-input, assignment-algorithm, resulting-assignment and resolved-tool fingerprints for every comparison arm; no automatic refresh or unrelated suite change may occur within an arm, and differences between arms shall be only declared experimental changes, with a new matched baseline required after unrelated changes.
> **Check:** Repeated final samples have identical fingerprints, shard-count trials share the frozen timing input with their declared count changes, and any regenerated timing input starts a new declared comparison rather than silently joining the old sample set.

###### A fixed shard-count sweep can stop before a feasible count (INV-024)

Accept A's data-driven count and B's measured per-count collection. Replace A's fixed 0.9 prediction margin and its rule allowing NOT DEMONSTRATED only after marginal gains shrink. A hard concurrency bound or an indivisible item can stop the search while more hypothetical runners would still help. The seed arithmetic does not prove that eight shards suffice: using 3,130 estimated worker-seconds gives about 227 seconds with rounded 129-second overhead, whereas treating 4,340 worker-seconds of capacity as actual work gives about 265 seconds at eight and 238 seconds at ten. Neither is a measured total.

> **FR, evidence-led shard search:** Under Reading A, derive trial shard counts from measured work, per-shard setup/collection, indivisible-file/item limits and verified capacity; extend beyond four, six and eight when the data predict a feasible permitted count, or report the measured cost/capacity boundary and NOT DEMONSTRATED without claiming infeasibility from a truncated sweep.
> **Check:** The evidence shows the prediction, measured collection for each tried count, valid nonempty assignments and why the next useful count was tried or unavailable; Reading B receives no target credit from this search.

###### Noise can flip a narrow target result (INV-025)

Accept A's and B's decision not to subtract a supposed maximum-of-shards bias: the longest shard is the actual Reading A quantity, and its extra variability is not a correction to deduct. Amend their borderline rule to express baseline uncertainty on the target scale, one fifth of baseline variation, rather than compare candidate margin with an unscaled baseline spread.

> **NFR, precommitted uncertainty rule:** Before candidate results, fix matched baseline/final sample counts, summary statistic, exclusions and a finite extension rule; report baseline variation divided by five alongside candidate-longest-shard variation, mark a result BORDERLINE when the observed ranges straddle the target boundary, and leave it NOT DEMONSTRATED if the predeclared extension cannot resolve it.
> **Check:** Raw samples, median, target margin, scaled baseline spread, candidate spread and all extension runs are published without selecting a favorable historical baseline, subtracting maximum-of-shards noise or changing shard membership within a final arm; apply the same rule to J under Reading B.

###### A short shard does not prove shorter developer waiting (INV-026)

Accept A's and B's separate W verdict and bounding-job report. Amend the measurement boundary to include all required jobs, not just shards and their gate, and distinguish W from waiting that begins at submission. Do not silently make W a new acceptance target.

> **NFR, separate feedback-time claims:** Under both readings, publish L or J, W through the last required result, submission-to-required-results time, queue delay, each sibling job's duration and total runner work from the same baseline and final runs; report the fivefold verdict for each comparable measure separately and identify the job or queue that bounds overall feedback.
> **Check:** A passing L or J with failing W is labeled a test-job speedup, not fivefold faster developer feedback; whether W is also an acceptance target remains an explicit owner decision, and later-trigger lanes are reported separately from per-event waiting.

##### Final position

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

##### Remaining disagreements

1. **Durable deletion detection:** A and B accept later deletions as ordinary-review risk. I do not accept that as closure of an ongoing completeness guarantee. Keep the independent versioned expected manifest and an exact missing-row acceptance check.
2. **File-list versus hook delivery:** I retain filtered explicit file lists as the first design, with the serial import refusal as a separate last defense. B's hook may replace that route only after equivalent exclusion, import-boundary and timing evidence, not because adding a hook is assumed smaller.
3. **Cross-lane placement:** I agree with B that a report-only comparison may run in Test Summary under Reading B. I reject A's requirement to place a comparison of independent finished lanes wholly inside J unless the added wait is explicitly accepted and counted. No test work or second collection may be offloaded under that exception.
4. **Timing versus correctness samples:** Placement-varied correctness runs cannot silently become matched final timing runs. I reject arbitrary ten-second and 0.9-headroom requirements as mandatory acceptance facts; record a justified budget and uncertainty rule before results instead.
5. **Duplicate equivalence:** I retain ordinary reviewer approval only for demonstrated preservation of behavior, trigger coverage and blocking status. Equal identifiers and green outcomes alone do not establish that different execution settings protect the same failure modes. Real loss and weaker guard sampling still need the designated approval.
6. **Owner choices remain open:** Whether splitting counts, which later coverage changes are allowed, who may approve them, the final baseline/repeatability rule and whether developer waiting is itself a target are not settled by this document. A conditional requirement closes a planning gap, not those decisions or the actual speed target.

No tests, hosted runs, git writes, secret inspection or application changes were performed. The Context7 documentation lookup failed with a monthly-quota response and was not retried; public GitHub pages were searched and extracted instead. The exact CI pytest build, live branch-protection settings, runner concurrency and current performance remain unverified. Those are implementation evidence still required, not accepted risks or passing results.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|---|---|---|---|
| A-001 | QUALIFY | 84% | Hosted trials require an authorized launcher and publication route; the brief reserves outward pushes for the coordinator. |
| A-002 | QUALIFY | 86% | The brief conditionally defines longest-shard timing; owner confirmation and actual job identities are required, never the combining job alone. |
| A-003 | REJECT | 84% | Unmeasured sibling jobs cannot prove faster overall feedback; their durations do not invalidate a narrower test-job improvement. |
| A-004 | REJECT | 86% | Matched timestamp estimates are not total measured work; unused capacity cannot be assigned without complete timers and utilization evidence. |
| A-005 | REJECT | 88% | The guard records load-sensitive maxima; remeasure final configurations rather than transferring contention-dependent durations or assuming the discrepancy's cause. |
| A-006 | QUALIFY | 84% | Preserve existing branch-role triggers and job-name checks; the fixed workflow list does not automatically verify newly created lanes. |
| A-007 | QUALIFY | 82% | Verify runner class, authorization, resources and queueing; workflow labels do not establish public visibility, free billing or unrestricted capacity. |
| C-001 | C | 70% | Keep C mechanisms; widen scheduling manifests and repository-preparation batch; both other advocates now accept this portfolio. |
| C-002 | B | 78% | B distinguishes landing order from independent trials; balance final shards after retained low-risk simplifications without mandatory coverage cuts. |
| C-003 | C | 70% | Widen immutable-preparation batch to omitted repository-building files; private state, mode selection and failure cleanup remain required. |
| C-004 | C | 75% | C target evaluation forbids passing one interpretation using the other's result. |
| C-005 | A | 70% | Propose A boundary against disguised per-push splitting; approved later moves lower job time but disclose changed early coverage. |
| C-006 | B | 70% | Reviewer approval suits proven unchanged protection; actual losses, later cadence and weaker guard sampling retain proposed owner approval. |
| C-007 | A | 79% | A completeness check fails the workflow and tests missing and duplicate assignments; C adds richer outcome checks. |
| C-008 | B | 70% | B Measurement Plan proposes matched repeated runs, median, spread and controlled instrumentation; C leaves sample count unresolved. |
| C-009 | C | 72% | C final verdicts include teardown, queue delay, total runner time and completion of required sibling checks. |
| C-010 | B | 60% | B cites 1,166 ms worst CI max vs 3.5 s limit; bans continue-on-error too |
| C-011 | C | 80% | Real benchmark assertion and slow-control assertion are separate; verify actual rejection path and approve any sampling-sensitivity loss. |
| C-012 | A | 76% | A stable check names identifies affected references and preserves the old name through a combining job. |
| C-013 | A | 90% | A swarm strategy explicitly limits exclusion to identifiers actually collected by existing marker jobs. |
| C-014 | B | 64% | B collection requirement enumerates import, parameter generation, shared setup and worker startup; methods still need validation. |
| C-015 | A | 78% | Prefer explicit file selection; representative multi-file trials must measure collection, completeness and complete hosted job elapsed time. |
| C-016 | C | 76% | C Two Readings distinguishes 100-second items from a 243.8-second limit and accumulated file work. |
| C-017 | B | 55% | B's R10 measure then report to owner before large drops; A's arithmetic complements |
| C-018 | C | 72% | C retained-test protection requires negative and boundary cases, assertion mapping and checked failure sensitivity. |
| C-019 | B | 72% | B failure-signal requirement deliberately verifies readable failure names and tracebacks while retaining early stop. |
| C-020 | B | 72% | B reporting strategy isolates output cost and notices existing verbosity configuration; C omits this experiment. |
| C-021 | A | 72% | A tests new-file assignment and stale timings, and names an automatic timing refresh route. |
| C-022 | C | 75% | C distinct experiments requires real before/after trials, saved manifests, risks and retain/reject decisions. |
| C-023 | C | 72% | C runner capacity records actual resources and queueing rather than treating unverified runner specifications as guarantees. |
| C-024 | C | 75% | Separate audit environment misses workflow-only installs; retain declared reproducibility impact and matching resolved versions across paired runs. |
| C-025 | A | 67% | A local reproduction requires a documented single-job or tier command and matching collected identifiers. |
| C-026 | C | 67% | C serial mutation requirement adds concurrent-reader exclusion, independent outcomes and restoration after failure. |
| C-027 | C | 74% | C Strategy Portfolio states concrete import-time, repository-setup and readiness evidence; savings remain unverified. |
| S-001 | B | 60% | YAML sources plus checked_by list plus closing not-checked list is machine-readable and complete |
| S-002 | A | 77% | A Functional Requirements defines timing, assignment and completeness interfaces, including deliberate missing and duplicate assignment checks. |
| S-003 | TIE | 85% | Requirement counts and check labels prove no protection; shared TIE counts as agreement this round. |
| S-004 | A | 66% | A revised durability goals plus B minimal-change constraint improve C single sentence without mandating unnecessary partition machinery. |
| S-005 | C | 74% | C target evaluation requires separate ratios and NOT DEMONSTRATED for an unavailable interpretation. |
| S-006 | C | 71% | C Strategy Portfolio adds evidence basis and a fair alternative for every trial. |
| S-007 | C | 80% | C distinct experiments saves disjoint primary identifier manifests; A and B include whole-suite or moved-case overlaps. |
| S-008 | A | 76% | A's sums reconcile: 2,000 plus 1,130, about 282 s on 4 workers |
| S-009 | B | 75% | B ledger table explicitly includes reduced sampling, destinations, replacement protection and approval evidence. |
| S-010 | B | 62% | R-IDs and Reading column make risks traceable |
| S-011 | B | 60% | Numbered decisions tagged owner or design; C closing rule worth adding |
| S-012 | A | 58% | A table maps criterion to requirements and evidence, lists maintainability-only requirements |
| X-001 | A | 92% | A swarm exclusion targets actual destination identifiers; a global marker exclusion loses marked tests outside the swarm directory. |
| X-002 | C | 76% | C distinguishes an indivisible item's duration from accumulated file work and the actual job budget. |
| X-003 | B | 69% | Proven duplicate removal needs reviewer approval, behavior equivalence, destination selection, outcomes, preserved triggers and blocking status. |
| X-004 | C | 72% | C separates transferred work from faster execution; approved moves can reduce job time but must disclose changed early coverage. |
| X-005 | C | 70% | C later-tier trial names explicit file inputs and requires destination execution evidence; marker registration alone proves no selection. |
| X-006 | TIE | 80% | Historical maxima do not bound another run; fresh per-case timers must include warm-ups, setup and retained control overhead. |
| X-007 | C | 76% | C requires actual bounded trials and recorded rejection; unsafe trials stay blocked, not counted as tested. |
| X-008 | B | 84% | B ledger explicitly names reduce; A offers reduced repetitions without a corresponding action type. |

Unique contributions are not scored points; their votes are in `debate/convergence-round3.md`.

## Convergence Assessment
- Points resolved: 54 of 54 (52 with a winning variant or answer, 2 agreed as TIE)
- Alignment: 100.0% (96.3% strict)
- Threshold: 75%
- Status: CONVERGED (taxonomy levels L1, L2, L3 all covered; the four HIGH invariant findings are closed by agreed requirement text in Round 3, to be verified in the merged output)
- Unresolved points: none by the majority rule; remaining disagreements the advocates kept are listed at the end of each `round3-*.md`
