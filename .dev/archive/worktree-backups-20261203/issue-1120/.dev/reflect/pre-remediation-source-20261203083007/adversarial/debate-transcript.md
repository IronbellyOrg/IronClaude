# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential) + Round 2.5 invariant probe + one targeted invariant-response round on INV-001; Round 3 skipped: depth=standard
- Convergence achieved: 100% (16/16 diff points); invariant gate cleared after the invariant-response round
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3 (Mode A, one advocate per input card, current model, spawned as Task agents)

## Orchestrator-verified facts supplied to Round 2 (evidence only, no position)

- F1. `git help -m diff-tree` (git 2.47.3), `--root`: "When --root is specified the initial commit will be shown as a big creation event." `--always`: "Show the commit itself and the commit log message even if the diff itself is empty." Read together: without `--root` a root commit is not shown, and without `--always` a commit with an empty diff prints nothing. The planned identity call (plan:86) passes neither flag.
- F2. Captured run in .dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-observation-variant.md:9: a two-parent merge gives identity `''` for `diff-tree -s` on a single commit-ish (consistent with F1's "nothing printed when there is no diff").
- F3. docs/designs/sc-closeout.md:73 (D17) and :286: "`same` and `unchecked` change nothing. `differs` stops the writes." settle.sh:20-22 and :799-802 gate only on `differs`.
- F4. The chosen root-cause card (.dev/troubleshoot/bug-closeout-file-set-retry-20261203075915/tier2-root-cause-analyst-hypothesis.md:39): "Unequal pair ends the retry (differs); a failed call gives unchecked."
- F5. The scratch base is one root commit "base" (tests/skills/test_closeout_protocol.py:580-590); the recording git wrapper only fakes `remote get-url` (test:383-394). Scratch.extra_env (test:454) is merged into every Scratch.git call (test:535, :550).
- Orchestrator note: an attempt to run a scratch git repository was blocked by this session's launch-level guard (it refuses commit/merge commands); F1 is from the installed git manual, not from a run.

## Round 1: Advocate Statements

### Variant 1 Advocate (analyzer card)

**Position**: V1 gets the blocking finding right and explains it best: why test 5 passes today and why it cannot pass after Task 5, and it names a setup that would reach the failing read. V1 missed the type-error check (V2) and most stale design-doc lines (V3).

**Steelman of V2**: The only card that checked every spec acceptance line; source.md:34 has no check while mypy is configured (pyproject.toml:210) and `make lint` is architecture lint plus Ruff (Makefile:48-50). Critique: its repair for finding 1 gives no mechanism and no reason why the test passes today.

**Steelman of V3**: Most complete card: same blocker, two one-sentence fixes, stale design-doc wording at 77, 332 (second phrase), 429, 617, 632, R3-R5 settled. Critique: its first fix (read every pair first, failure wins) changes the spec's own loop (source.md:12), a decision change.

**Strengths claimed**:
1. Trace checked against code: today `same_sets 100` -> files_held `merge~100...head` fails (branch-landed.sh:151, :191) -> `unchecked`; after Task 5, i=0 compares `squash (#N)` (test:636) with `pr N commit 1` (test:621) -> 1.
2. Proposed repair: a rebase merge with an unmoved base and a count past the root; "at i=K both sides are the root commit, so the pair is equal; at i=K+1 both reads fail -> 2 -> unchecked".
3. Helper gap: `squash` lacks message and author date (test:626-637), no per-call env (test:546-557); Medium is right.
4. Task 8 grep has no concrete pattern (plan:126).
5. Cross-checks confirmed: call count 8, R3 refuted (old.txt in base, test:584-588), settle.sh 360/387 scope.

**Weaknesses identified**: V2's finding 1 not actionable; V2's Blocking on type check arguable (test file only, pyproject.toml:214 allows untyped defs, no make target runs mypy); V3's Task 5 option contradicts source.md:12.

**Concessions**: Missed source.md:34 (Medium at least; Blocking (Missing) defensible under the literal rule); did not see lines 282/284/332; missed matrix gaps source.md:20, :49.

**Shared assumptions**: A-001 QUALIFY (order unstated; natural loop exits early; blocker stands either way). A-002 ACCEPT (traced setup exists). A-003 ACCEPT ("returning unchecked writes nothing, so it is safe", citing sc-closeout.md:73).

**Per-point**: S-001 V3; S-002 V1; C-001 all equal (V1 best explanation); C-002 V1=V3; C-003 V2; C-004 V3; C-005 all equal; C-006 V3; C-007 V2; C-008 V2; C-009 V1=V3; X-001 V2 on substance, grade Medium; X-002 V1; A-001 V3; A-002 V1; A-003 all equal.

### Variant 2 Advocate (qa card)

**Position**: All three agree on the test 5 blocker; only V2 caught the unverified "No new lint or type errors" (source.md:34) and matrix extraction gaps. Concedes V2's Blocking on the type gap should drop to Medium and its test 5 repair advice is too thin.

**Steelman of V1**: Clearest mechanism (today's `unchecked` from `same_sets 100`; after the fix i=0 unequal). Critique: proposes "first K pairs identical" without checking such a fixture can reach a failing read; silent on source.md:34.

**Steelman of V3**: Widest evidence: wrapper cannot inject failures (test:383-394), stale lines 77/429/617/632, paste-ready fixes. Critique: failure-wins makes the script less safe: D17 (sc-closeout.md:73) says `unchecked` changes nothing so writes go ahead; a squash that lost a file whose walk passes the root would report `unchecked` and close the issue instead of escalating. Silent on source.md:34.

**Strengths claimed**:
1. Same blocker grade (plan:50, :54, :86; source.md:30); INF-016 named as the one real gap despite auto-match (coverage-matrix.txt:17).
2. No matrix row for source.md:34 (coverage-matrix.txt:19-20 stop at :32/:33); only lint step is Task 8 `make lint` (plan:127 -> Makefile:48-50); mypy dev dependency (pyproject.toml:55) and config (:210).
3. source.md:20 and :49 have no matrix rows.
4. plan:97 widens Task 6 to the reopen_guard comment while source.md:18 says line 387 only (Note).
5. Only card judging every acceptance check; Task 5 `-k` filter selects neither Task 3 nor Task 4 tests (plan:53 vs :64, :70).

**Weaknesses identified**: V1/V3 drop source.md:34; both fixture repairs probably cannot work: the walk reaches the root commit "base" (test:584-588) whose `diff-tree -s` without `--root` prints nothing -> empty pair -> 1 before any read fails [inferred]; V3's failure-wins trades safety under D17; V1 misses that the filter also omits Task 4's test.

**Concessions**: Type-check gap should be Medium (no CI or Makefile mypy; edited scripts are bash; nothing in the plan rests on it; fix is one command); S-002 advice names no mechanism; missed V3's design lines, V1's grep point, and C-002.

**Shared assumptions**: A-001 QUALIFY (order unstated; blocker is that the plan leaves it undecided). A-002 REJECT (empty root pair returns 1 first; wrapper cannot inject failure). A-003 QUALIFY (`unchecked` is the spec's value but not a safe stop: D17 lets writes go ahead; any repair must keep unequal -> `differs`).

**Per-point**: S-001 V3 (+V2 table); S-002 V3 with caveat; C-001 all equal (V1 clearest); C-002 V1=V3; C-003 V2 at Medium; C-004 V3; C-005 V2; C-006 V3; C-007 V2; C-008 V2; C-009 all equal; X-001 V2 on raising it, Medium; X-002 none fully right; safe answer keeps early return and changes test 5's setup; A-001 all equal; A-002 V2; A-003 all equal.

### Variant 3 Advocate (refactorer card)

**Position**: V3 is the most thoroughly checked card; its blocker is correct and correctly graded, but neither of its two test-5 fixes survives scrutiny; concedes on S-002 and X-002.

**Steelman of V1**: Clearest reason test 5 passes today; notes test 5 is the only guard for source.md:30. Critique: repair rests on A-002; misses lines 77, 429, 617.

**Steelman of V2**: Only card finding the type-error gap; its "reach an identity read and make it fail" names no mechanism, which turns out the safest. Critique: misses C-002; Blocking on C-003 too high.

**Strengths claimed**:
1. Wrapper forwards every call except `remote get-url` (test:383-394): no existing fixture can inject a failed read.
2. C-002 verified (test:626-637, :546-557).
3. Stale-wording sweep holds: sc-closeout.md:77, :429, :332 (two phrases), :617 (grep ambiguity), :632 (U2).
4. R4, R5 closed (test:744-746, :3721; test_closeout_command.py:135-152).

**Weaknesses identified**: V1's repair cannot work (root commit pair empty without `--root` -> 1) [inferred]; V1 no stale-wording coverage; V2 silent on C-002.

**Concessions**: V3's first fix is unsafe under D17 (turns a proven `differs` into `unchecked` whenever K runs past history, removing the write hold for a squash that lost a file); V3's second fix shares A-002's flaw; a workable repair is an environment-triggered failure in GIT_WRAPPER (test:383-394) for one `diff-tree -s` call; V3 missed C-003, C-007, C-008.

**Shared assumptions**: A-001 ACCEPT (ordered walk stopping at the first bad pair). A-002 REJECT (empty root pair; with a moved base pairs differ even earlier). A-003 QUALIFY (right value for a genuine read failure, but must never override a proven `differs`).

**Per-point**: S-001 V3; S-002 V2; C-001 V3 (+V1 addition); C-002 V1=V3; C-003 V2 at Medium; C-004 V3; C-005 V1; C-006 V3; C-007 V2; C-008 V2; C-009 V1=V3; X-001 V2 at Medium; X-002 V2; A-001 all equal; A-002 none (rejected); A-003 all equal, qualified.

## Round 2: Rebuttals

### Variant 1 Rebuttal

**(a) Test-5 repair rests on A-002: conceded.** The scratch history starts at root "base" (test:584-588); plan:86's identity call passes neither `--root` nor `--always`, so a root commit prints nothing (F1); at i=K the pair is empty, not equal, and `rebase_pairs` returns 1. Any linear history reaches the root before it runs out, so no count-past-root setup can reach a failing read (a shallow boundary commit would behave the same, inferred). A-002 is false.

**(b) A-003 "unchecked writes nothing": conceded on wording.** D17 (sc-closeout.md:73) and settle.sh:799, :876 stop writes only on `differs`. No grade changes: "2 gives unchecked" is the spec's own choice (source.md:12, :30, F4), and today's script already turns a first-try differs into unchecked when the retry fails (branch-landed.sh:188-197). Any repair must keep an unequal pair at `differs`.

**(c) Missed points: conceded.** source.md:34 unchecked (Makefile:48-50): Medium. sc-closeout.md:77 and :429 still say "after the note": Note. Matrix gaps source.md:20, :49: Note.

**(d) Filter: conceded.** The Task 2 `-k` filter (plan:53) selects neither the Task 3 nor the Task 4 test; Note, because plan:90 runs `-k "truth"`, which picks up the Task 4 test.

**Updated assessment**: V2 put the repair in the right place (the fixture must reach and fail an identity read) and correctly named no history-based setup; its Blocking on the type check was too high. V3's first fix contradicts source.md:12 and would turn a proven differs into unchecked, which stops nothing under D17; its second fix has the root problem; its design-doc sweep stands.

**New evidence**: `Scratch.git` calls the real git directly ([str(GIT), ...], test:546-550), not the wrapper, so a failure injected through the wrapper reaches only the script via `scratch.run(..., env=...)` (test:559-571), never the setup steps.

**Repair supported**: leave plan:86 as is; add a guard to GIT_WRAPPER (test:383-394): when `FAKE_GIT_FAIL_IDENTITY` is set and the call is `diff-tree` with `-s`, exit 1 before forwarding. Test 5 keeps the lost-file setup with commits=100 and runs `scratch.run(BRANCH_LANDED, n, env=scratch.env(FAKE_GIT_FAIL_IDENTITY="1"))`. Today: no `-s` call, still `unchecked` from the failed three-dot read (plan:53's "fifth passes" stays true). After Task 5: first try differs, identity read at i=0 fails -> 2 -> unchecked. Without the variable the result would be differs, so the test guards the 2 path; the call is still a `diff-tree`, allowed by `_check_git_calls`.

**Final per-point**: S-001 V3; S-002 V2 (only unrefuted guidance; mechanism = wrapper injection); C-001 all equal, Blocking (Decision); C-002 V1=V3 Medium; C-003 V2 Medium; C-004 V3 Note; C-005 V2 Note; C-006 V3; C-007 V2; C-008 V2; C-009 all equal; X-001 V2 on substance, Medium; X-002 V2 (repair in the fixture, not Task 5 logic); A-001 all equal (qualified); A-002 V2=V3 (rejected); A-003 V2=V3 (qualified).

### Variant 2 Rebuttal

**(a) No mechanism, no reason it passes today: conceded.** Today `same_sets 100` reads `merge~100`, which fails (branch-landed.sh:151, :167, :191) -> `unchecked`. The direction stands: all advocates now put the repair in the fixture via wrapper injection (test:383-394).

**(b) Blocking (Missing) on source.md:34 too high: conceded, now Medium.** mypy configured but untyped defs allowed (pyproject.toml:210, :214); no make target (Makefile:48-50) and no CI job (test.yml) runs mypy; nothing in the plan depends on it.

**(c) Missed C-002, V3's stale lines, V1's grep point: conceded.**

**Assessment of V1's Round 2 repair** (`FAKE_GIT_FAIL_IDENTITY`, any `diff-tree -s` exits 1): works against plan:53 (today makes no `-s` call, so the fifth still passes), plan:86 (i=0 read fails -> 2 -> unchecked; without the variable differs) and `_check_git_calls` (test:775-776; the guard must sit after the logging line test:385). Weaknesses: (1) the first failing read is the merge commit `${merge}~0`, not "a pull request commit that cannot be read" (source.md:30); (2) it fails at i=0, so an implementation that checks only pair 0, or treats a failure after an equal pair as differs, still passes; (3) it keeps plan:50's "runs past the root" reason, which F1 shows false.

**Repair supported**: a targeted `FAKE_GIT_FAIL_REV` switch: the wrapper exits 1 for a `diff-tree` call whose arguments include that exact value, after logging it. Test 5 uses the existing rebase setup (test:862-869) with 3 commits and `FAKE_GIT_FAIL_REV=f"{head}~1"`: pair 0 equal (cherry-pick keeps author time and subject; Task 4 already relies on it, plan:70-74), then the PR commit `head~1` fails -> 2 -> unchecked; exercises the loop past an equal pair; faithful to source.md:30; a differently spelled revision fails loudly with `same`, never a false pass. Cost: plan:53 must say the fifth fails today with `match=same` (a true failing-first test). Fallback if plan:53 must keep "the fifth passes": V1's switch narrowed to `{head}~0` on the lost-file squash setup; plan:50's root rationale must still go.

V3's first fix remains unsafe under D17 (sc-closeout.md:73).

**New evidence**: CI's lint job runs `ruff format --check src/ tests/` (.github/workflows/test.yml:104-106; orchestrator re-read: confirmed), while `make lint` runs only `ruff check .` (Makefile:50). Task 8 never checks formatting, so a badly formatted new test passes the plan and fails CI: a concrete lint gap under source.md:34. `Scratch.env(**extra)` (test:503, :536) already passes per-call variables to `scratch.run(env=...)` (test:570).

**Final per-point (V2)**: S-001 V3 (V2 table second); S-002 V2 direction + V1 mechanism narrowed to one PR commit; C-001 all equal, Blocking (Decision), repair `FAKE_GIT_FAIL_REV={head}~1` on the 3-commit rebase setup with plan:50 and :53 rewritten; C-002 V1=V3 Medium; C-003 V2 Medium (add ruff format check; mypy optional); C-004 V3 (+V1 grep) Note; C-005 V2 Note; C-006 V3; C-007 V2 Note; C-008 V2 Note; C-009 all equal; X-001 V2 Medium; X-002 V2 (fixture, not Task 5 logic); A-001 all equal qualified; A-002 V2=V3 rejected; A-003 V2=V3 qualified.

### Variant 3 Rebuttal

**(a) First fix (read every pair first, failure wins): conceded in full.** source.md:12 says an unequal pair returns 1, as does the chosen card (F4); under D17 (sc-closeout.md:73) and the settle gate (F3) `unchecked` lets the writes go ahead, so failure-wins would turn a proven differs into a close for a squash that lost a file. Must be struck from the merged card.

**(b) Second fix (early pairs match, later read fails): conceded.** Relies on A-002; F1 breaks it: the root commit "base" (test:580-590) prints nothing without `--root`, so the walk returns 1 there before any read can fail.

**(c) Misses: conceded.** source.md:34 Medium; matrix rows source.md:20, :49 Note; Task 6 comment edit (plan:97 vs source.md:18 "line 387 only") Note (source.md:33 limits change by file, not line).

**Updated assessment**: V3's blocker and grade stand; its design-doc sweep (77, 429, 617, 632, 332 second phrase) and R3-R5 closures remain its unique value; neither of its repairs survives.

**New evidence**:
1. Today's `files_merged` reads only `"${merge}~${i}^1"` and `"${merge}~${i}"` (branch-landed.sh:159), never a `${head}~` revision, so V2's switch is inert on today's script; the 3-commit rebase setup returns `same` today (test:862-873), confirming "fails today with match=same".
2. In V2's setup every pair except the failed read is equal, so the result is `unchecked` whatever order the pairs are read in: it does not depend on A-001.
3. V2's setup catches an implementation that checks only pair 0 (equal -> same_sets 3 -> same -> test fails); V1's switch fails at i=0 and lets that implementation pass.
4. Changing plan:53 touches no decision: source.md:26 names four failing-first tests; test 5 comes from source.md:30 ("add a retry case"), so it may fail first.

**Repair supported**: V2's `FAKE_GIT_FAIL_REV={head}~1` on the 3-commit rebase setup; edits: plan:53 says the fifth fails today with `match=same`; plan:50's "runs past the root" reason goes. V1's `FAKE_GIT_FAIL_IDENTITY` is an acceptable fallback. Neither switch breaks Tasks 2-4 or the Task 4 count of 8: set only in test 5 via `scratch.env` (test:503, :570); `Scratch.git` bypasses the wrapper (test:546-550); the failing call is still a `diff-tree` with `--no-renames` (test:775-776); the guard must sit after the logging line (test:385) and match only `diff-tree` calls.

**V2's CI evidence: confirmed** (test.yml:104-106 vs Makefile:50); fix: add `uv run ruff format --check src/ tests/` to Task 8; stays Medium.

**Final per-point (V3)**: S-001 V3; S-002 V2 direction + wrapper mechanism; C-001 all equal, Blocking (Decision), repair V2's `FAKE_GIT_FAIL_REV` with plan:50 and :53 rewritten; C-002 V1=V3 Medium; C-003 V2 Medium; C-004 V3 (+V1 grep pattern) Note; C-005 V2 Note; C-006 V3; C-007 V2 Note; C-008 V2 Note; C-009 all equal; X-001 V2 Medium; X-002 V2, Blocking (Decision) carried with C-001, merged card must reject read-every-pair-first explicitly; A-001 all equal qualified (plan:86 should state the order; V2's repair works either way); A-002 V2=V3 rejected; A-003 V2=V3 qualified.

## Round 2.5: Invariant Probe

See invariant-probe.md. 12 findings; 1 HIGH UNADDRESSED (INV-001), 2 MEDIUM UNADDRESSED (INV-008, INV-011), 1 LOW UNADDRESSED (INV-005). Gate: CONVERGENCE BLOCKED by INV-001.

## Invariant Response Round (gate resolution for INV-001)

Run because the invariant gate blocked convergence at depth=standard (no Round 3). SendMessage to the Round 2 agents was refused by this session's launch-level guard, so three fresh advocate Task agents (one per variant, given their own card, the transcript and the probe) answered in parallel. Read-only.

- **V1 advocate: ACCEPT, Blocking (Missing).** Test 4 is the only planned check behind source.md:29; as written a subject-only script fails at pair 1 (base subject vs `pr N commit 0`, test:621) and passes all five tests. Trace of the repair (base commit subject `pr N commit 0`): first try differs (held {old.txt, keep.txt} vs merged {keep.txt}); subject-only script finds pairs 0 and 1 equal -> `same_sets 2`: held `merge~2...head` = {old.txt, keep.txt}, merged net `diff-tree merge~2 merge` (plan:84) = {old.txt, keep.txt} (drop keeps the base's old.txt) -> prints `same`, caught. Real script: pair 0 time differs -> `differs`. Today's script still `same` (plan:53 red holds). Condition (INV-008): dates must be set per commit, not once through `extra_env` (test:535, :550). INV-011: Medium.
- **V2 advocate: ACCEPT, Blocking (Missing).** Same trace and result (`same` for subject-only, `differs` for subject+time); condition: the pinned date must reach only the intended commits, which needs INV-008's per-call date. INV-011: Medium (the plan:126 grep pattern "later than" never matches the operative phrase).
- **V3 advocate: ACCEPT, Blocking (Missing).** Same trace; adds a condition: the squash's author time must be pinned to differ from PR commit 1 (two clock-taken times can fall in the same second). INV-011: Medium.
- **Orchestrator re-trace** (test:612-637, branch-landed.sh:150-172, plan:84-86): confirmed. Note: the pinned date on the base commit is not needed for the test's power (the real script stops at pair 0; a subject-only script ignores time); what matters is the base subject `pr N commit 0` and a squash time pinned to differ from the PR's newest commit.

Result: INV-001 ADDRESSED by unanimous acceptance with a concrete repair carried into the merged card; INV-011 regraded Medium by unanimous agreement; INV-008 folded into the helper finding. Invariant gate: no HIGH UNADDRESSED items remain.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|-----------------|
| S-001 | L1 | Variant 3 | 90% | All three advocates named V3's layout the most complete (Round 2 finals). |
| S-002 | L2 | Variant 2 | 85% | V1 and V3 repairs refuted (A-002 false per F1; failure-wins unsafe per F3); V2's direction survived; V1 and V3 conceded. |
| C-001 | L3 | All equal (finding), V2 repair | 95% | Unanimous Blocking (Decision); repair = `FAKE_GIT_FAIL_REV={head}~1` on the 3-commit rebase setup (V2 R2, endorsed by V3 R2; V1's switch kept as fallback). |
| C-002 | L2 | Variant 1 = Variant 3 | 90% | Unanimous Medium; test:626-637, :546-557; V2 conceded the miss. |
| C-003 | L2 | Variant 2 | 90% | Unanimous Medium after V2 conceded its Blocking grade; ruff format gap added (test.yml:104-106 vs Makefile:50). |
| C-004 | L1/L2 | Variant 3 | 85% | V3's sweep verified by all; line 332 second phrase regraded Medium in the invariant round (INV-011); others Note. |
| C-005 | L1 | Variant 2 | 80% | Filter misses both Task 3 and Task 4 tests (plan:53 vs :60, :70); V1 conceded. |
| C-006 | L2 | Variant 3 | 85% | R3-R5 settled with citations; uncontested. |
| C-007 | L2 | Variant 2 | 85% | Matrix gaps source.md:20, :49 uncontested; Note. |
| C-008 | L1 | Variant 2 | 80% | Task 6 comment edit vs source.md:18; Note; uncontested. |
| C-009 | L2 | All equal | 95% | 1 + 6 + 1 = 8 confirmed by V1 and V3, accepted by V2; INV-004 confirms. |
| X-001 | L2 | Variant 2 (raise), grade Medium | 90% | V2 conceded Blocking -> Medium; V1 and V3 agree Medium. |
| X-002 | L3 | Variant 2 | 90% | Repair belongs in the fixture; read-every-pair-first rejected (source.md:12, F3, F4). |
| A-001 | L3 | All equal (QUALIFY) | 85% | Walk order unstated at plan:86; V2's repair is order-independent (V3 R2 point 2, INV-006). |
| A-002 | L3 | Variant 2 = Variant 3 (REJECT) | 95% | Root commit prints nothing without `--root` (F1); V1 conceded. |
| A-003 | L3 | Variant 2 = Variant 3 (QUALIFY) | 90% | `unchecked` does not stop writes (D17, F3); an unequal pair must stay `differs`; V1 conceded wording. |

## Convergence Assessment
- Points resolved: 16 of 16
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 (S-001, C-005, C-008), L2 (S-002, C-002, C-003, C-006, C-007, C-009, X-001), L3 (C-001, X-002, A-001, A-002, A-003): all levels covered
- Invariant gate: blocked after Round 2.5 by INV-001; cleared by the invariant-response round (unanimous ACCEPT, repair carried into the merge)
- Status: CONVERGED
- Unresolved points: none
- Omissions: none (every advocate answered A-001, A-002, A-003 in Round 1)
