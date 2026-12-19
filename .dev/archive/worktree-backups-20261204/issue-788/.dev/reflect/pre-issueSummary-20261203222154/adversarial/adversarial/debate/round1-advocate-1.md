# Round 1 statement: advocate for Variant 1 (analyzer, sonnet)

All paths are under /home/coder/workspaces/worktrees/IronClaude/issue-788 unless shown in full. Line numbers below are from files I Read in this session: `src/superclaude/cli/issue_pipeline/handoff.py` (HO), `src/superclaude/cli/issue_pipeline/approval_record.py` (AR), `tests/issue_pipeline/test_handoff_crash.py` (CRASH), `src/superclaude/core/WORKER-CONTRACT.md` lines 424-437 (WC), the plan (PLAN) and `source.md` (SRC). I did not re-read `src/superclaude/cli/swarm/atomic.py`, so I take V1's and V3's matching claim about it (no stray `adoption-*.json`) on their word. I ran no command.

## Position summary

V1 is the card that checked the most plan claims against the helper code with line cites, and it is correct on each of them. It is the only card that classifies the one-test-versus-two-tests gap (F3) and the only one that compares the plan's recovery path with the contract's H4 recovery rule. Its weakest spot is its own summary line, "no step passes vacuously", which sits beside its own F1 note that one assertion is only loosely pinned.

## Steelman

**V2 (qa, haiku, no findings, PASS 0.94).** The strongest version of V2's case is this. A reviewer's job is to say whether the plan can pass and covers the source. V2 checked each coverage row, found that the source's requirements (lost reply, second wake, recovery by adoption row plus pointer, no second store) each map to a concrete assertion (PLAN 30-40, 49-60), and judged the INF-003 row not a substantive omission because the Constraints (PLAN 17-22) already carry it. The F1 note that V1 and V3 raise changes no decision, so an empty findings list is a defensible reading. V2 is also the only card that explains the unmapped INF-003 row, and the only one that gives machine-readable counts (`spec_units_audited: 4`, `fully_covered: 4`, `deviations: 0`). I accept all of that. Its refusal-check line ("would fail if the guards allowed another reservation") is partly right: the combination of `create_start_intent` returning `False` and exactly one `*.start-intent` file would fail if intent creation stopped being exclusive (HO 534-545).

**V3 (refactorer, opus, PASS 0.85, two Notes).** The strongest version of V3's case: it explains exactly what the second-mark refusal proves. At revision 2 on a `start-reserved` record, `_check_move` takes the same-state branch and refuses with `execution-key-misplaced` (HO 479-481). The `intent-exists` path sits at HO 639-641, runs only when the state is about to change (`doc["state"] != target`), and returns `blocked` without raising. So `pytest.raises(HandoffError)` cannot be exercising the start-intent guard, and a reader could wrongly believe it does. V3 also found a real plan-ordering friction: Task 2 (PLAN 47-49) asks for a shared helper that Task 1's single-test body (PLAN 28-35) never asks for. Its same-directory note (C-006) is a real way for the no-second-store check to prove less. V3's mechanism explanation is more complete than V1's, and I say so in the verdicts.

## Strengths claimed

1. **Correct on the central finding, with the right fix.** V1 F1 says the second `ho.mark` is refused as `execution-key-misplaced` and that a bare `HandoffError` assert would also pass on an unrelated refusal such as `bad-set-key`. All three are true: HO 479-481 (same-state branch), HO 598 (`bad-set-key` check) and HO 150-152 (`_need` raises `HandoffError`). V1's suggestion "assert err.value.reason == 'execution-key-misplaced'; revision 2 is the right choice" is also true. At revision 1 the record is at revision 2, so `mark` returns a `conflict` result at HO 609-610 and raises nothing. This is a failure mode V3 does not mention.
2. **Every "held" item I spot-checked is true.**
   - Uncertain row with a null dispatch id is valid: AR 196, `(state == "started") == (dispatch is not None) or state == "uncertain"`.
   - `adopt_create` refuses `uncertain` with `uncertain-launch` and `started` with `already-started`: AR 249-253.
   - `adopt_mark` allows `uncertain` to `started` and refuses `started` to `started` with `bad-move`: AR 287-292.
   - The first `start-reserved` mark passes every precondition, creates the intent and bumps the revision to 2: HO 617-641.
   - `create_start_intent` returns `False` on a second call: HO 545 through `_publish`, which returns `False` on `FileExistsError` (HO 325-326).
   - `by-dispatch/` is created only inside `write_dispatch_pointer` (HO 563-566).
   - `read_all` takes only names ending `.json` in the handoff folder, so the lock, intent and `by-dispatch/` are skipped (HO 292-294).
   - The recovery mark at revision 2 passes `_check_move` and writes the pointer `"<hid>\n"` (HO 475-490, 568-570, 642-643).
3. **Correct line cites for the contract.** V1 says the plan's cites of WORKER-CONTRACT lines 433 and 434 are right. WC 433 is H8 (Start, lost reply gives `adopt-mark --state uncertain`) and WC 434 is H9 (Read back). V1's H6/H7/H9 line numbers (431, 432, 434) are also correct.
4. **A cross-check against H4 that no other card made.** V1's closing note says the real coordinator skips H5 to H8 on recovery. WC 429: "Recovery exception: ... skip H5 to H8 for that handoff and go to the H9 reconciliation". The plan's second wake instead calls `adopt_create` and a second `mark`. V1 correctly concludes this is stricter and not a defect. WC 431 supports the "not a defect" part: an `uncertain-launch` result "starts nothing and goes to H9", and WC 432: "A second mark on a record already at start-reserved returns conflict or a refusal and creates no second intent".
5. **Deviation classification (F3).** SRC 11 says "one fault test"; the plan has two test functions (PLAN 30, 49). V1 classifies that as an authorized expansion, same scenario, not drift. It is the only card that raises and classifies it, and deviation classification is one of the three focus areas.
6. **The stale cite (F2) is accurate.** SRC 18 says "around lines 523-549". HO 523 opens the section, `create_start_intent` is 534-545, and `write_dispatch_pointer` is 548-578. V1's description is exact, and it correctly says the plan does not rely on the cite.
7. **Evidence density.** V1 gives file:line cites for every finding and for the `held` list. V2's `checked` list cites only plan lines and never a helper line, even though it says the helpers were read, so its PASS cannot be re-checked from the card.

## Weaknesses identified in others

1. **V2's refusal claim is misattributed.** V2 says the refusal checks "would fail if the helper guards allowed another reservation". The refusal at PLAN 35 comes from `_check_move`'s same-state branch (HO 479-481), which would stay in place if the intent guard were deleted. Only the `create_start_intent` `False` check and the one-file count test the intent. V2's statement (X-001) is therefore only true of a different assertion.
2. **V2's `deviations: 0` hides an expansion that the source text invites a classifier to look at.** SRC 11 says one test; PLAN has two. V2 gives no classification of that gap and no cite showing it considered it.
3. **V2 has the highest confidence and the least evidence.** 0.94 with no finding and no helper cites, from the smallest model class. Confidence is not backed by an audit trail.
4. **V3 misses what happens at the wrong revision.** V3's F1 never says that revision 1 returns `conflict` (HO 609-610) instead of raising, so the plan's "refused with a HandoffError" depends on the implementer picking revision 2. PLAN 35 does say 2, so this is minor.
5. **V3's C-006 is partly speculative.** PLAN 29 already says "one issue folder and one approvals directory", and PLAN 22 says `tmp_path` for every directory. The risk exists only if an implementer ignores that wording. It is a fair hardening note but not a plan defect.
6. **V3's F2 is cheap rework.** Task 2 depends on Task 1 and both land in one file, so moving the Task 1 body into a helper is a few lines. Real, but low value.

## Concessions

1. V3 explains the refusal more completely than V1: the `intent-exists` branch is unreachable from a `start-reserved` record via `mark` (HO 639-641 needs `doc["state"] != target`), and V1 does not spell that out.
2. V1's summary line "no step passes vacuously" is in tension with its own F1, which says one refusal assertion could pass on an unrelated refusal. It is not vacuous with respect to the plan's intent, but the wording is loose.
3. V1's H labels are slightly off. The `held` line says the plan's order matches "H6, H7 and H9"; the plan also simulates H8 (the lost reply, PLAN 34), and its own cite at PLAN 21 names H8 and H9. V3's "H6, H8, H9" has the same kind of gap. Line numbers are right on both cards.
4. V1 missed V3's helper-placement point (C-004) and V2's INF-003 point (C-005). I could not see whether V1 had the coverage matrix, so I do not hold the INF-003 omission against it strongly.
5. V1's F3 label is debatable. Splitting required content (lost reply, then recovery) into two functions is a decomposition, so "no deviation" would also be a defensible class. What matters is that V1 raised it and gave a class with a reason.
6. V1 did not state in so many words that `_fields()` validates. It covered the first mark's preconditions (HO 617-641) but not the field shape (see A-001).

## Shared-assumption responses

**A-001: ACCEPT.** I read `validate_record` and its helpers.
- `validate_record` (HO 244-254) needs exactly `RECORD_KEYS`. `ho.create` builds the record itself through `_new_record` (HO 357-389), so the test supplies only `_FIELD_KEYS` (HO 342). The crash test's `_fields()` (CRASH 31-53) uses exactly those keys: repo, issue, stage, level, worktree_path, worktree_key, branch, claim, inputs, worktree, outcome, reason. It does not pass `schema` or `handoff_id`, which would raise `bad-fields` (HO 358-359).
- `_validate_setup` (HO 155-210) checks, and the shape passes each: `repo` matches `_REPO` ("Owner/repo"); `issue` is an int at least 1 (788); `stage` matches `_STAGE` ("implement", AR 39); `level` "full" is in `LEVELS` (HO 40); `outcome` "ready" with `reason` `None`; `worktree_path` is absolute text at most 1024 and `branch` is text at most 255; `claim` has exactly the four keys with `started_at` matching `_TIME` (AR 42); `inputs` has exactly the three `INPUT_NAMES` with a path and a 64-hex sha256 ("ab"*32); `worktree` has the three keys with allowed enum values; `handoff_id` is computed by `_new_record` (HO 369-375), so it cannot mismatch.
- The reservation sets (CRASH 22-28) also pass: `NONCE` is 32 hex characters (`_NONCE`, HO 99), the `cleanup.*` values pass `_ID`/`_TIME`, and `_check_move` accepts them for `handed-off` to `start-reserved` (HO 487-490).
- Residual caveat: the plan does not print the `_fields()` body (PLAN 28 says only "own `_fields()` for a ready `full`-level handoff of issue 788 at stage `implement`"). The assumption holds for anyone who copies the crash-test shape and changes the issue number and paths.

**A-002: QUALIFY.** By reading I can establish only this.
- The plan adds one new file and no source change unless a new test exposes a gap (PLAN 19), so the new tests cannot turn an existing test red by themselves.
- `tests/issue_pipeline/` has 22 test files plus `__init__.py` (Glob), and the git status shows only untracked `.dev/` paths, so the working tree matches HEAD.

What I cannot establish: that every one of those 22 files is green today. `test_handoff_crash.py` spawns subprocesses with `sys.executable` and `SIGKILL` (CRASH 56-68), and `test_release_docs.py` and `test_membership_parity.py` read docs and primitive files I did not open. A pre-existing red test would make PLAN 60 unpassable without any fault in the plan. None of the three cards ran the suite (V2 says so; V3 says "not run"). The accurate position is "likely green, unverified; the first implementer run is the check".

## Per-point verdicts

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 (card layout) | tie V1/V3, V1 marginal | 50% | V1 and V3 both end with a visible note field. V1's note carries a real caveat (H4 vs plan recovery, WC 429); V2's `checked` list cites plan lines only. Style, not substance. |
| S-002 (verdict fields) | V1 (with concession to V2's counts) | 55% | V2's counts are machine-readable, but `deviations: 0` sits beside an unclassified one-test-versus-two gap (SRC 11, PLAN 30, 49) that V1 F3 classifies. Counts without a definition of "unit" add little. |
| C-001 (reason pinned? what does it prove?) | V3 | 58% | Both V1 and V3 give `execution-key-misplaced` and the same fix (HO 479-481). V3 also says the `intent-exists` path returns `blocked` and does not raise (HO 639-641). V1 adds the revision-1 `conflict` (HO 609-610). V3 is a bit more complete on the mechanism. V2 is behind both. |
| C-002 (stale 523-549 cite) | V1 | 85% | HO 523, 534-545, 548-578 confirm V1's numbers. Low value, but only V1 checked and it is right. |
| C-003 (one test vs two) | V1 | 68% | V1 raises and classifies it (SRC 11 vs PLAN 30, 49). V3 says "within the spec" without examining the count; V2 is silent. A "no deviation" class would also be defensible. |
| C-004 (where the helper is requested) | V3 | 70% | PLAN 28-35 asks for no helper; PLAN 47-49 asks for one shared with Task 1. A real but cheap rework point; V1 missed it. |
| C-005 (INF-003 unmapped row) | V2 | 60% | Only V2 addresses it, and PLAN 19-22 do carry the constraints. I could not see the matrix row itself, so this rests on the diff analysis. |
| C-006 (same directory weakens no-second-store) | V3 | 60% | Valid hardening note. PLAN 22 and 29 already say separate `tmp_path` directories, so it bites only a careless implementation. |
| C-007 (plan stricter than H4 recovery) | V1 | 68% | WC 429 skips H5-H8 on recovery. WC 431 and 432 still make the plan's `adopt_create` and second mark legitimate. Only V1 made the comparison; V3's "order matches" is true but shallower. |
| X-001 (is the refusal assertion discriminating?) | V1 and V3 over V2 (V3 marginally more precise) | 88% | HO 479-481: the refusal comes from the same-state branch, so it would persist without the intent guard. V2's "would fail if guards allowed another reservation" fits the `create_start_intent` and file-count checks, not the refusal. |
