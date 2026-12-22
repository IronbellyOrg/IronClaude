# Round 2, advocate for Variant A (architect; maintainability and extension scaffolding), first speaker

## Responses to criticisms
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

## Updated assessment of B and C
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

## Unresolved points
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

## New evidence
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
