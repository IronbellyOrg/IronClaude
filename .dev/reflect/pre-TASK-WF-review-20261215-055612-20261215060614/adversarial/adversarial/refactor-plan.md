# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`, the reviewer-1 card, sonnet:analyzer)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, the reviewer-2 card, haiku:qa; identity unverified)
- Merged artifact: `../merged-verdict.md` (that is, `.../adversarial/merged-verdict.md`), a MERGED VERDICT in the form the caller asked for, not a prose merge of the two cards
- Planned changes: 13 (1 output-form change, 11 finding rows M1 to M11, 1 rejected-findings list)
- Risk level: Low overall (every row is copied from this plan; no new value is created at merge time)

Target document skeleton, in this order (the executor builds it exactly):

1. Provenance header (three HTML comments: produced by /sc:adversarial; base Variant 1 (sonnet:analyzer); merge date).
2. `# Merged Verdict: pre-execution review of TASK-WF-review-20261215-055612`
3. `## Verdict` with these lines:
   - Verdict: **FAIL** (4 Blocking findings: M1, M2, M3, M4)
   - Convergence score: 1.00 (19 of 19 debate points agreed after Round 2; threshold 0.80; Round 1 was 15 of 19)
   - Base variant: Variant 1, the reviewer-1 card (sonnet:analyzer)
   - Counts of merged findings by grade: Blocking 4, Medium 3, Note 2, Rejected 2
   - Plan reviewed: `.dev/tasks/to-do/TASK-WF-review-20261215-055612/TASK-WF-review-20261215-055612.md` (cited `plan:N`); spec: `.dev/tasks/to-do/TASK-WF-review-20261215-055612/source.md` (cited `source.md:N`); brief: `/home/coder/workspaces/IronFlow/.dev/coordinator/release-plan-20261208/briefs/10-fix-all-findings-common.md` (cited `brief:N`). Every other path is relative to the repository root `/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names`.
   - Grading rule applied: Blocking only when correcting the plan text would change a named decision, a required behaviour, an acceptance check or a number the plan rests on, or a required deliverable of the spec is absent in substance, or following the plan would lose data, expose a secret or act outside the declared scope; a real weakness that nothing named rests on is Medium; a defect of form only is a Note; a finding the debate shows to be wrong is Rejected.
   - Evidence: every file line in the table was re-read by the orchestrator in this run.
4. `## Merged Findings`: one table, columns `Merged ID | Source ids (card severity, blocking, calibration) | Final grade | Grade basis and affected task | Claim | Evidence re-read (file:line) | Repair the plan needs`, rows M1 to M11 in that order, cell text exactly as given in Changes 2 to 12.
5. `## Rejected Findings`: the list in Change 13.
6. `## What the Merge Changed from the Cards`: the bullet list in Change 1.

## Planned Changes

### Change 1: Output form and merge notes (restructure)
- **Source**: caller's instruction (merged artifact must be a MERGED VERDICT) and the debate record
- **Target**: whole merged document (restructure), per the skeleton above
- **Rationale**: the caller asked for a verdict table, not a prose merge; S-004 (95%, V2 wins) supplies the explicit FAIL token
- **Integration point**: section 6 of the skeleton, these bullets verbatim:
  - Variant 1's F4 rose from MINOR to Medium (both advocates, Round 2).
  - Variant 1's F6 kept only its count half; its "no check could fail" half was withdrawn (Round 2, V1 advocate item 3).
  - Variant 1's F2 lost its "out of spec" basis; it is Blocking on the pin alone (source.md:203 cites the row as evidence).
  - Variant 2's F2 widened from Task 4 to Tasks 4, 11 and 12 and narrowed to exclude Tasks 6 and 7 (Round 2, both advocates).
  - Variant 2's F4 fell from Blocking to Medium (the edits are present at plan:237; only their pins are missing).
  - Variant 2's F3 and F5 were withdrawn by its own advocate and are Rejected.
  - Round 2.5 (`adversarial/invariant-probe.md`) found 12 items, all addressed; it shaped the repairs of M2 (prefer dropping the row), M3 (either ordering repair), M4 (Tasks 11 and 12) and M5 (the seam goes through `RunConfig`).
- **Risk**: Low, restructure of presentation only

### Change 2: Row M1 (base, preserved)
- **Source**: Variant 1, F1; debate C-002 (V1, 95%)
- **Target**: Merged Findings, row M1 (insert)
- **Rationale**: both advocates graded Blocking in Rounds 1 and 2; INV-002 shows the one pin edit is sufficient
- **Risk**: Low
- **Cells**:
  - Merged ID: M1
  - Source ids: reviewer-1:F1 (MAJOR, blocking, 0.88)
  - Final grade: Blocking
  - Grade basis and affected task: an acceptance check (plan:211) fails as written and a required behaviour pinned for legacy logs (NFR-12, `tests/pr_submit/test_run_log.py:442-443`) changes; Task 11
  - Claim: Task 11 adds a `frozen_head` key to `rebuild_state` but never says to update the exact key-set pin for legacy logs, so its check that all of `tests/pr_submit/test_run_log.py` passes fails as written.
  - Evidence re-read: plan:205, plan:207, plan:211; `tests/pr_submit/test_run_log.py:350-356`, `:438-439`, `:442-443`; `src/superclaude/pr_submit/run_log.py:214-217`, `:219-240`
  - Repair: add to Task 11's edit list (plan:205-207): in `tests/pr_submit/test_run_log.py` add `"frozen_head": False` to `_NEW_KEY_DEFAULTS` (lines 350-356) and reword the docstring of `test_fold_old_log_without_kind_rebuilds_identically` (lines 438-439) so it says a legacy log also rebuilds `frozen_head` as `False`; in the method docstring's legacy-log sentence (`run_log.py:214-217`) name `frozen_head` `False` among the defaults. Add to plan:211 that this is the only edit to an existing test of that file.

### Change 3: Row M2 (base, modified per debate)
- **Source**: Variant 1, F2; debate C-001 (both, 95%); INV-001, INV-003
- **Target**: Merged Findings, row M2 (insert)
- **Rationale**: both advocates Blocking; the "out of spec" basis was dropped (Round 2, V1 advocate item 4)
- **Risk**: Low
- **Cells**:
  - Merged ID: M2
  - Source ids: reviewer-1:F2 (MAJOR, blocking, 0.87)
  - Final grade: Blocking
  - Grade basis and affected task: an acceptance check (plan:183) cannot pass, and Task 9's own file list (plan:172) forbids the pin update that would let it pass; Task 9
  - Claim: Task 9 also writes the level 0 rebase sentence into the Error Handling row that starts `| Behind base branch`, which pin E12 holds whole and which Task 9 may not update, so its check that the whole `tests/pr_submit` folder passes fails.
  - Evidence re-read: plan:172, plan:179, plan:183; source.md:203, source.md:231; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:376`, `:387`; `tests/pr_submit/test_conflict_sync_protocol.py:444-445`, `:509-513`
  - Repair: in plan:179 delete the words that add the sentence to the Error Handling row that starts `| Behind base branch`, so the sentence goes only into the Will Not line (`SKILL.md:376`), the line the spec names (source.md:231). Only if the row must change: add `tests/pr_submit/test_conflict_sync_protocol.py` to Task 9's file list (plan:172) and update fragment E12 (lines 444-445) to the new row text.

### Change 4: Row M3 (from Variant 2)
- **Source**: Variant 2, F1; debate C-001 (both, 95%), X-002 (V2, 95%); INV-010
- **Target**: Merged Findings, row M3 (insert)
- **Rationale**: both advocates Blocking; V1 conceded it missed this
- **Risk**: Low
- **Cells**:
  - Merged ID: M3
  - Source ids: reviewer-2:F1 (MAJOR, blocking, 0.90)
  - Final grade: Blocking
  - Grade basis and affected task: an acceptance check (plan:183) cannot hold at the end of Task 9 under the stated task order; Tasks 9 and 10
  - Claim: Task 9 requires the whole `tests/pr_submit` folder to pass, but Task 8's pins on the command's Will Not line stay failing until Task 10 writes that text, and Task 10 depends on Task 9.
  - Evidence re-read: plan:157, plan:172, plan:183, plan:189, plan:193, plan:196
  - Repair (either one): (a) in plan:183 require every test of `tests/pr_submit` that existed before Task 8, `tests/skills/test_worker_contract.py` and every Task 8 pin for the skill and `refs/auggie-fallback.md` to pass, say that Task 8's pins on the command's Will Not line stay failing until Task 10, and add "the whole `tests/pr_submit` folder passes" to Task 10's check (plan:196); or (b) run Task 10 before Task 9: Task 10 depends on Task 8 (replace plan:189) and Task 9 depends on Task 10.

### Change 5: Row M4 (from Variant 2, modified per debate)
- **Source**: Variant 2, F2; debate C-003 (V2, 95%); INV-004, INV-005, INV-009
- **Target**: Merged Findings, row M4 (insert)
- **Rationale**: both advocates Blocking for Tasks 4, 11 and 12 and not for Tasks 6 and 7 (Round 2)
- **Risk**: Medium (modifies the scope of the card's finding; values copied from the transcript)
- **Cells**:
  - Merged ID: M4
  - Source ids: reviewer-2:F2 (MAJOR, blocking, 0.85)
  - Final grade: Blocking
  - Grade basis and affected task: acceptance checks plan:95 (Task 4), plan:210 (Task 11) and plan:224 (Task 12) cannot be met for their preservation cases; Tasks 4, 11 and 12
  - Claim: The plan requires every new test to fail before its change (plan:26) and repeats that in the checks of Tasks 4, 11 and 12, but some of those tests cover behaviour that already works and pass today, so those checks are false as written.
  - Evidence re-read: plan:26, plan:90, plan:95, plan:205, plan:207, plan:210, plan:221, plan:224, plan:128, plan:137-141; `scripts/staging_parity.py:65-89`; `src/superclaude/pr_submit/run_log.py:128-135`, `:161-166`, `:219-240`; `src/superclaude/pr_submit/fsm.py:1023-1027`
  - Repair: rewrite plan:26 so it covers tasks that change behaviour and splits their new tests into defect cases (fail before the change, pass after) and preservation cases (pass before and after; the saved before-run shows them passing); name the preservation cases in each check: Task 4 (plan:95) the 404 with a JSON body, the 500 with an unparsable body, the empty output with exit code 1 and the healthy 200; Task 11 (plan:210) "every key that existed before is rebuilt exactly as before" and the `append` and `read_events` round trip; Task 12 (plan:224) the resumed run whose log records no freeze and the typed flag on a log that records nothing. Tasks 6 and 7 keep their own proof (plan:128, plan:140).

### Change 6: Row M5 (base, preserved)
- **Source**: Variant 1, F3; debate C-005 (both, 90%); INV-006
- **Target**: Merged Findings, row M5 (insert)
- **Rationale**: both advocates Medium
- **Risk**: Low
- **Cells**:
  - Merged ID: M5
  - Source ids: reviewer-1:F3 (MAJOR, non-blocking, 0.80)
  - Final grade: Medium
  - Grade basis and affected task: a real gap that the executor would have to fill by invention, but no named check or decision rests on which seam is chosen; Task 12
  - Claim: Task 12 does not say how the recorded freeze reaches the reference model, which reads no run log, and the example it points to drives `conflict_resume_plan`, not `run_skill`.
  - Evidence re-read: plan:219, plan:221; `src/superclaude/pr_submit/fsm.py:28-30`, `:175`, `:976`, `:983`, `:1023-1032`; `tests/pr_submit/test_crash_recovery.py:575-585`
  - Repair: in plan:219 say that the recorded value enters through one `RunConfig` input that the caller fills from `rebuild_state()["frozen_head"]`, and that the run is frozen when that input or `RunConfig.frozen_head` is true; `run_skill` reads no log (`fsm.py:976`, "keeps the core pure/testable"); replace "for example the `_resume` helper in `tests/pr_submit/test_crash_recovery.py`" with "build `RunConfig` directly in the new tests".

### Change 7: Row M6 (from Variant 2, modified per debate)
- **Source**: Variant 2, F4; debate C-005 (both, 90%); INV-007
- **Target**: Merged Findings, row M6 (insert)
- **Rationale**: both advocates Medium (the V2 advocate conceded in Round 1)
- **Risk**: Low
- **Cells**:
  - Merged ID: M6
  - Source ids: reviewer-2:F4 (MAJOR, blocking, 0.75)
  - Final grade: Medium
  - Grade basis and affected task: the deliverable is in the edit list (plan:237) and no existing check or decision changes; adding the pins strengthens Task 13's checks; Task 13
  - Claim: Task 13's pins check the Required Input row, the removed wording and the Output Contract row but not the two instructions it writes (append `run_started` with `frozen_head: true`; read the recorded freeze before Wave 0), so its checks can pass with those instructions missing.
  - Evidence re-read: plan:234, plan:237; source.md:49, source.md:194, source.md:228
  - Repair: add to Task 13's pin list (plan:234) two pins on the Wave 0 frozen head bullet of `SKILL.md`: it says that when the run log is opened the run appends `run_started` with `frozen_head: true` as its first event, and that on `--resume` it reads `rebuild_state()["frozen_head"]` before Wave 0 and treats the run as frozen when that value or the typed flag says so; both pins fail before the edit and pass after.

### Change 8: Row M7 (base, modified per debate)
- **Source**: Variant 1, F4; debate C-006 (V1, 90%)
- **Target**: Merged Findings, row M7 (insert)
- **Rationale**: both advocates Medium in Round 2 (the V1 advocate raised it from Note)
- **Risk**: Low
- **Cells**:
  - Merged ID: M7
  - Source ids: reviewer-1:F4 (MINOR, non-blocking, 0.70)
  - Final grade: Medium
  - Grade basis and affected task: a real gap in the fixture design the plan itself specifies, solvable with the existing override mechanism, and no named check or decision rests on it; Task 5
  - Claim: Task 5's fake world returns the same workflow runs for every head sha, so the jobs answer keyed by run id that the plan specifies cannot differ between the proof head and the reference head unless the plan also says the ids depend on the sha.
  - Evidence re-read: plan:107, plan:109; `tests/identity/conftest.py:54-59`, `:157-158`, `:161-164`
  - Repair: in plan:107 say that the healthy `actions/runs?head_sha=<sha>` answer gives run ids that depend on the sha (or that each case overrides the runs answer keyed on the head sha), so the `actions/runs/<id>/jobs` answer can differ between the two heads.

### Change 9: Row M8 (base, preserved)
- **Source**: Variant 1, F5; debate C-007 (V1, 90%)
- **Target**: Merged Findings, row M8 (insert)
- **Risk**: Low
- **Cells**:
  - Merged ID: M8
  - Source ids: reviewer-1:F5 (MINOR, non-blocking, 0.85)
  - Final grade: Note
  - Grade basis and affected task: form only; the branch cannot run and changes nothing; Task 9 (and Task 18's matching item)
  - Claim: Task 9's branch for the case that `--no-remediation-offer` is not declared can never run, because the flag is declared and plan:178 says so.
  - Evidence re-read: plan:175, plan:178, plan:314; `src/superclaude/commands/auggie-review.md:8`, `:53-54`
  - Repair: none required (optional: drop the conditional at plan:175 and the item "whether `--no-remediation-offer` was available" at plan:314)

### Change 10: Row M9 (base, modified per debate)
- **Source**: Variant 1, F6 (count half only); debate C-008 (both, 90%)
- **Target**: Merged Findings, row M9 (insert)
- **Risk**: Low
- **Cells**:
  - Merged ID: M9
  - Source ids: reviewer-1:F6 (MINOR, non-blocking, 0.75), count half only
  - Final grade: Note
  - Grade basis and affected task: form only; the edit list names the files; Task 13
  - Claim: Task 13's check says "the five edited files" while its edit list names six files.
  - Evidence re-read: plan:237-240, plan:246
  - Repair: none required (optional: "five" becomes "six" at plan:246)

### Change 11: Row M10 (from Variant 2, rejected)
- **Source**: Variant 2, F3; debate C-004 (V1, 95%), X-001 (V1, 95%); INV-011
- **Target**: Merged Findings, row M10 (insert)
- **Risk**: Low
- **Cells**:
  - Merged ID: M10
  - Source ids: reviewer-2:F3 (MAJOR, blocking, 0.80)
  - Final grade: Rejected
  - Grade basis and affected task: shown wrong by the brief and the plan text; no task affected
  - Claim: The plan takes the CR-02 recording decision that the spec reserves for the owner first.
  - Evidence re-read: brief:11; plan:25, plan:285, plan:314; source.md:131, source.md:194, source.md:228
  - Repair: none (rejected)

### Change 12: Row M11 (from Variant 2, rejected)
- **Source**: Variant 2, F5; debate C-009 (V1, 95%); INV-008
- **Target**: Merged Findings, row M11 (insert)
- **Risk**: Low
- **Cells**:
  - Merged ID: M11
  - Source ids: reviewer-2:F5 (MAJOR, non-blocking, 0.45)
  - Final grade: Rejected
  - Grade basis and affected task: aimed at a review-run artifact, not the plan; no task affected
  - Claim: The coverage matrix omits the spec's requirements to keep real repository guidance, operational limits and read bounds.
  - Evidence re-read: `.dev/reflect/pre-TASK-WF-review-20261215-055612-20261215060614/artifacts/coverage-matrix.yaml:1-19`; brief:10; plan:19, plan:109, plan:300; source.md:158, source.md:177-185; `scripts/staging_parity.py:615`, `:643`
  - Repair: none (rejected)

### Change 13: Rejected Findings list (insert)
- **Source**: debate transcript, Finding Grades After Debate; base-selection.md (Correctness 1 of Variant 1)
- **Target**: section `## Rejected Findings` (insert), these bullets verbatim:
  - **reviewer-2:F3 (M10), rejected.** Brief rule 4 (brief:11) tells the builder never to stop to ask, to take the review's recommendation or the safer option when an owner choice is needed, and to record it with what flipping it would change. The plan does exactly that (plan:25), hands the issue 1276 reversal note to the owner (plan:285) and records the choice (plan:314). The spec's CR-02 row offers two options (source.md:194, :228); recording is the safer one, because a lost flag fails open to level 3 (source.md:131). Variant 2's own advocate withdrew it (Round 1 and Round 2).
  - **reviewer-2:F5 (M11), rejected.** The coverage matrix is an artifact of the review run, not plan text. No task edits the developer guide (Task 17 only reads it, plan:300), and Task 5 keeps the closed-pull-request read and the runs read (plan:109; `scripts/staging_parity.py:615`, `:643`), so nothing the spec says stays (source.md:158, :185) is removed. Variant 2's own advocate withdrew it in Round 2.
  - **Rejected parts of findings that are otherwise kept:**
    - reviewer-1:F6, the claim that the plan:226 criterion has no check that could fail: a read of the plan's outputs can fail it; withdrawn by Variant 1's advocate (Round 2).
    - reviewer-1:F2, the claim that the row edit is out of spec: the spec cites the row as evidence (source.md:203); M2 rests on the pin alone.
    - reviewer-1:F1, the claim that the method docstring at `run_log.py:214-217` states "no other key": those words are in the test docstring (`tests/pr_submit/test_run_log.py:438-439`); found by the orchestrator's scoring pass (base-selection.md, Correctness 1).
    - reviewer-2:F2, the claim that Tasks 6 and 7 cannot pass: plan:26 speaks of the run "taken before the fix" and Tasks 6 and 7 have no fix and state their own proof (plan:128, plan:137-141); at most a wording point, folded into M4's repair.
    - reviewer-2:F4, the "Missing" category: the recording step and the resume rule are in Task 13's edit list (plan:237); only their pins are missing (M6).
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-004, X-001 | Variant 2 F3: the plan may not take the CR-02 decision; Blocking | Rejected (M10): brief:11 delegates it; withdrawn by Variant 2's advocate |
| C-009 | Variant 2 F5: the coverage matrix misses preservation passages; MAJOR | Rejected (M11): targets a review-run artifact; withdrawn by Variant 2's advocate |
| C-005 | Variant 2 F4 graded Blocking (Missing) | Kept as Medium (M6): the edits are present (plan:237); both advocates agree |
| C-003 | Variant 2 F2 covering Tasks 6 and 7 as Blocking | Narrowed (M4): plan:26 says "taken before the fix" and Tasks 6 and 7 have no fix (plan:128, :137-141); both advocates agree |
| S-001, S-003 | Variant 2's section layout and plan-line citation style | Not merged: the merged artifact uses the caller's verdict table, not either card's layout |
| S-005 | Variant 2's reviewer self-report | Not carried: its identity is unverified; findings are weighed by evidence only |

Anchor-level check for the non-base variant: every Variant 2 finding id (F1 to F5), severity, blocking flag and calibration value appears in the Source ids cell of its row (M3, M4, M10, M6, M11). No Variant 2 anchor is dropped.

## Threshold and Anchor Preservation

| Anchor | Source variant | Value | Target disposition |
|---|---|---|---|
| Calibration, F1 to F6 | Variant 1 | 0.88, 0.87, 0.80, 0.70, 0.85, 0.75 | preserved-exact, in the Source ids cells of M1, M2, M5, M7, M8, M9 |
| Calibration, F1 to F5 | Variant 2 | 0.90, 0.85, 0.80, 0.75, 0.45 | preserved-exact, in the Source ids cells of M3, M4, M10, M6, M11 |
| Card severity and blocking flag | both | as in each findings-v2 record | preserved-exact, in the Source ids cells |
| Card calibrated_confidence | Variant 1 0.87; Variant 2 0.75 | as in the card files | not carried into the verdict (a card-level number, not a finding value); recorded here |
| Convergence | debate | 1.00 (19 of 19); Round 1 0.789 (15 of 19); threshold 0.80 | preserved-exact in the Verdict section |
| Counts by grade | debate ruling | Blocking 4, Medium 3, Note 2, Rejected 2 | preserved-exact in the Verdict section |
| Plan line numbers and file:line citations | both cards and the transcript | as written in Changes 2 to 13 | preserved-exact; every one re-read by the orchestrator |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Verdict section or notes missing | Rebuild from the skeleton in Overview |
| 2-4, 6-12 | Low | A row cell differs from this plan | Re-copy the cell from this plan |
| 5 | Medium | M4's task scope drifts from the debate result (Tasks 4, 11, 12; not 6, 7) | Re-copy from Change 5 and check against the transcript's Finding Grades table |
| 13 | Low | Rejected list incomplete | Re-copy from Change 13 |

## Review Status
- [x] Auto-approved (default; non-interactive run)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-15T06:46:51Z
