# Round 2, advocate for Variant B (refactorer; technical debt, simplification, minimal-risk paths), second speaker

## Responses to criticisms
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

## Updated assessment of A and C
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

## Unresolved points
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

## New evidence
All reads were read-only and made this round.
1. **`make verify-deps` is blind to workflow-only installs by design.** `.github/workflows/test.yml` lines 26-27: pytest-xdist "is installed here, not in the `dev` extra, so uv.lock and scripts/dependency_baseline.txt (the `make verify-deps` allow-list) stay unchanged". Line 30 already runs `uv pip list`, so the resolved version of any workflow-only tool is printed in every job log. C's version record therefore costs nothing.
2. **The negative control is a fixed cost that S-03 does not reduce.** Each of its four cases runs the real guard once, then spins to 2 x 3.5 s = 7 s (guard file lines 1346-1352). That is at least about 4 x 7.5 = 30 worker-seconds per run. If S-03 cuts the real cases to 10 timed runs, they cost about 4 x 11 x (0.5 to 0.9 s) = 22 to 40 worker-seconds. The control is then about half of what remains in the speed section. It must stay (it guards the comparison), but every S-03 saving estimate must leave it in. No variant says this.
3. **The two slow files with no strategy in C share C's S-08 mechanism (a git repository built per test).**
   - `tests/hooks/test_launch_level_pre_push.py`: the function-scoped `repo` fixture (lines 387-404) builds a `Repo` per test. That means a bare remote, a clone, two commits, a push of four refs, a `commit-tree`, two branches and a hook install (lines 126-155). The class already has `reset()` (lines 200-205), which restores the remote refs, so a module-scoped repo plus reset is a plausible lower-cost route. This is an inference, UNVERIFIED until setup timers exist.
   - `tests/skills/test_release_protocol.py`: the function-scoped `scratch` fixture (lines 587-592) builds a `Scratch`. Its constructor calls `_make_repositories()` (line 242), which runs a bare init, a clone and a checkout (lines 314-317) and writes seed files.
4. **Swarm lane setup, confirming A's point.** The lanes have no xdist install (line 72) and no `-n` (line 80); the big job runs `-n auto` (line 47). A marked test that passes in a lane is therefore not proof of the same behaviour under xdist. This supports node-id and outcome proof before any move or exclusion (X-003).

Not checked: how many of the pre-push tests use the `repo` fixture rather than building `Repo` directly (line 735 does); the setup versus test-body time split for any file; live CI timings; the pytest-split documentation.

