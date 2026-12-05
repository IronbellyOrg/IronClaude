<!-- Provenance: This document was produced by /sc:adversarial (Mode A), Step 5 merge, for /sc:reflect UC-1 run pre-design-20261204171036 -->
<!-- Base: Variant 1 (reviewer 1 card, analyzer) -->
<!-- Non-base: Variant 2 (reviewer 2 card, qa); also merged: Round 2.5 invariant probe (invariant-probe.md) and the two calibrator notes (artifacts/reviewer-calibrations.md) -->
<!-- Merge date: 2026-12-04 -->
<!-- Plan executed: refactor-plan.md, Changes 1 to 11 -->

# Merged review verdict: plan TASK-WF-design-20261204-170620 (issue 771, terminal settlement)

<!-- Source: refactor-plan.md, Overview (path abbreviations) — merged per Change 1 -->
**Path key.** All paths sit under the repository root `/home/coder/workspaces/worktrees/IronClaude/issue-771-2/`.

| Short name | Path |
|---|---|
| PLAN | `.dev/tasks/to-do/TASK-WF-design-20261204-170620/TASK-WF-design-20261204-170620.md` |
| SPEC | `.dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md` |
| CONTRACT | `src/superclaude/core/WORKER-CONTRACT.md` |
| TESTS | `tests/skills/test_worker_contract.py` |
| DESIGN | `docs/designs/issue-closeout-coordinator-route.md` |

**ID key.** F1 to F21 are the merged IDs of this document. B, M and N IDs come from reviewer 1's card. QA-n IDs come from reviewer 2's card. INV-n IDs come from the invariant probe. "The F12 test" and "the F12 row" always mean the existing DESIGN row F12 and its test at TESTS:4666-4679, never merged finding F12. "The Tier 1 card's F2" and "the Tier 1 card's F4" mean findings of the earlier Tier 1 reflect card, not merged findings F2 and F4.

## Verdict

<!-- Source: Base (original, modified) — Verdict rewritten per Change 1 to name four blockers (adds QA-3 per Change 2) -->
**FAIL.** The plan has four Blocking findings:

1. **F1 (B1), Decision.** Task 3's own pytest run cannot pass. Task 3 adds an O9 standing order, but no task adds an O9 row to the test's fixed list of eight orders.
2. **F2 (B2 = QA-4), Decision.** Task 6's closed-vocabulary test fails on the `waiting-on-person` token that Task 1 requires.
3. **F3 (B3 = QA-2), Missing.** A standalone test the spec names, `test_closeout_design_records_terminal_settlement`, is dropped without a word.
4. **F4 (QA-3), Missing.** The spec's 15-file regression run before committing is not in any task.

## Grading rule

<!-- Source: diff-analysis.md, Metadata (caller's binding rule, quoted) — merged per Change 1 -->
The caller's rule, binding on every grade below, quoted:

> Blocking only for Decision (correcting it changes a named decision, recommendation, required behaviour or acceptance check the plan rests on), Missing (required deliverable or step absent in substance) or Safety (data loss, safety boundary, out of scope). A real defect nothing named rests on is Medium. Wording, formatting, wrong label or citation on a true statement is a Note. The label a reviewer used is information, not the grade.

## Merged findings

<!-- Source: Base findings B1-B3, M1-M3, N1-N4 plus Variant 2 QA-1 to QA-5, deduplicated — merged per Changes 1, 2, 3, 4, 5, 7 -->
Citations were re-read by the orchestrator, the calibrators or the invariant probe. The merge executor re-read TESTS:4578-4619, CONTRACT:305-318, SPEC:348-367 and PLAN:60-101.

### Blocking

<!-- Source: Base B1 (original, modified) — required change extended per Change 8 with INV-001 and INV-002 -->
<!-- Source: Base B2 + Variant 2 QA-4 — folded per Change 4 -->
<!-- Source: Base B3 + Variant 2 QA-2 — folded per Change 5 -->
<!-- Source: Variant 2 QA-3 — added per Change 2 -->

| ID | Source IDs | Grade | Claim | Citations | Resolution |
|---|---|---|---|---|---|
| F1 | B1; INV-001, INV-002 folded in | Blocking (Decision) | Task 3 adds a ninth bullet `2026-12-04 (O9): ...`, but `_check_standing_orders` asserts the bullet count equals `len(STANDING_ORDERS)` (8, message "eight order bullets") and zips the bullets against it with `strict=True`, so Task 3's own pytest run fails and no task adds an O9 row. | TESTS:4485-4568; TESTS:4583-4588; TESTS:4601-4618; PLAN:63; PLAN:68 | B1 only in reviewer 1; reviewer 2 did not read TESTS:4485-4618 (it read TESTS:4655-4689 and 5225-5394). Reviewer 2's advocate conceded (C-005, 100%). The probe showed an O9 row alone is not enough (INV-001, INV-002); those conditions are part of F1's required change, not separate rows. |
| F2 | B2, QA-4 | Blocking (Decision) | `test_settlement_vocabulary_is_closed` requires the backticked hyphenated tokens of the two sub-bullets to be exactly the three marks, the codes and `by-dispatch`; Task 1 requires the backticked state `waiting-on-person`, so the test fails on text the plan requires. | PLAN:35; PLAN:96; SPEC:195; SPEC:325; SPEC:353 | B2 and QA-4 are the same defect; both Blocking. The defect is inherited from SPEC:325. SPEC:195 also carries `waiting-on-person`, yet SPEC:353 reports the check passing, so the designer used an unwritten narrower token rule. `waiting-on-person` is the only extra hyphenated backticked token (INV-010). Calibrator called the severity arguable; A-001 resolved QUALIFY, Blocking stands. |
| F3 | B3, QA-2 | Blocking (Missing), low end | The spec's six standalone tests include `test_closeout_design_records_terminal_settlement` (DESIGN has a "Terminal settlement" section 9); the plan adds five and states a reason only for dropping the closeout.md pin. | SPEC:13; SPEC:26; SPEC:328; PLAN:96; PLAN:99; PLAN:111; TESTS:4666-4679 | B3 and QA-2 are the same defect; both Blocking. Task 7's hand check (PLAN:111) is not a lasting pin. The F12 test (TESTS:4666-4679) checks only line 3 and the F12 row. SPEC:13 supersedes only the consent tests. Calibrator called the severity arguable; A-002 resolved QUALIFY, Blocking stands. Reviewer 1 noted the Tier 1 card's F2 misdescribes which test is missing. |
| F4 | QA-3 | Blocking (Missing), low end | SPEC:366 says "Run the 15-file group of the table above as the regression set before committing"; no task does this, and the plan's widest run is 4 files. | SPEC:350; SPEC:352; SPEC:366; SPEC:323; PLAN:68; PLAN:96; PLAN:100; PLAN:112; PLAN:124 | QA-3 only in reviewer 2; reviewer 1 read the spec but did not report it (conceded; also flagged as missed by its calibrator). C-004 won by Variant 2 at 90%. The recorded 15-file result (SPEC:352) was taken on a draft with no O9 (SPEC:350), and the Never wording at SPEC:323 differs from PLAN:96, so the recorded result does not cover the final wording. |

### Medium

<!-- Source: Base M1, M2, M3 (original) -->
<!-- Source: Variant 2 QA-1 — added per Change 3, regraded Medium -->

| ID | Source IDs | Grade | Claim | Citations | Resolution |
|---|---|---|---|---|---|
| F5 | M1; INV-009 | Medium | Task 1 says "`terminal-retained` carries exactly one of the eight codes" then lists six, "with `other-run` and `shared-handle` as the two waiting reasons"; read literally, a retained mark could carry those two, which belong only on `terminal-pending` with state `waiting-on-person`. | PLAN:35; SPEC:83-94; SPEC:91-92 | M1 only in reviewer 1; conceded by reviewer 2's advocate (C-007). Reviewer 2's calibrator also named the "eight codes" wording as missed by card 2. The probe lists it as INV-009, addressed as M1. Fix: "one of the six codes" for retained marks. |
| F6 | M2 | Medium | CONTRACT:446 has two consent clauses ("never removes anything without the person's own yes in chat" and, after the colon, "every step below that writes to GitHub or removes something waits for that yes"); Task 3 adds the exception to the first only. | CONTRACT:446; PLAN:63; PLAN:66 | M2 only in reviewer 1. Medium, not borderline Decision; see the M2 resolution below. Fix: the exception covers both clauses. |
| F7 | M3; INV-011 | Medium | `test_closure_clause_text_is_unchanged` asserts the Post-merge block "does not contain the close command"; Task 1 requires the block to say "never ends a terminal by stop, abandon or terminal close", so a search for `terminal close` would fail, while the full command `orca terminal close` (CONTRACT:439) passes; the plan does not name the string. | PLAN:33; PLAN:96; CONTRACT:439; SPEC:353 | M3 only in reviewer 1; conceded by reviewer 2's advocate. Calibrator: partly confirmed, small. INV-011 confirms it is a wording risk, not a check that cannot be met. |
| F8 | QA-1 | Medium | The paper accounting run that SPEC:17 keeps has no task or acceptance step; Task 5's walkthrough cases cover rows A, C, D, E and F and the `none` worker, but not row B (`person-kept`) or the revised totals, and row D (SPEC:337) still ends in the dropped `asked` state. | SPEC:17; SPEC:330-342; SPEC:335; SPEC:337; SPEC:342; PLAN:86; PLAN:88-90 | QA-1 only in reviewer 2; card graded Blocking, regraded Medium by debate (C-003, conceded in Round 2). SPEC:342 says the run "proves nothing" about Orca, so nothing named rests on it. |

#### Found by the Round 2.5 invariant probe (not in either card)

<!-- Source: invariant-probe.md INV-005 to INV-008 — added per Change 9 -->
The orchestrator re-read CONTRACT:139, :328, :431, :434 and :449 behind these rows. None changes a named decision or acceptance check under the grading rule, so each is Medium.

| ID | Source IDs | Grade | Claim | Citations | Resolution |
|---|---|---|---|---|---|
| F9 | INV-005 | Medium | "No hand-back pending" may never become true again after a hand-back round: the run note keeps "remaining sent" and the `HANDBACK STOPPED` lines and nothing clears them, so a later done closeout swaps the mark for `terminal-pending` but may never release; waiting rows are not unexplained, so nobody is told, and no walkthrough case covers it. | PLAN:19; PLAN:32; PLAN:36; PLAN:50; PLAN:86; SPEC:15; CONTRACT:449 | Probe only. Medium. |
| F10 | INV-006 | Medium | The Never entry and the release paths do not line up: a person's order reopens a `not-releasable` mark (PLAN:38), but a reopened mark does not meet the order's three conditions (PLAN:36), and the state it returns to is never named; SPEC:110 still says `asked`, which SPEC:17 drops. | PLAN:36; PLAN:38; PLAN:63; SPEC:17; SPEC:110 | Probe only. Medium. |
| F11 | INV-007 | Medium | The adoption row is keyed by issue and stage only; a new attempt gets `already-started` and `adopt-mark` refuses a second `started`, so PLAN:34's "every retry is a new Task, so one issue can have several" and the PLAN:86 retries case rest on CONTRACT:328, which is about supervised Tasks. | CONTRACT:328; CONTRACT:431; CONTRACT:434; PLAN:34; PLAN:86 | Probe only. Medium. It fails safe: the terminal is kept. |
| F12 | INV-008 | Medium | The releasable-row test never checks for an open terminal ask, yet S14 applies to every open worker terminal and no order changes S14. | CONTRACT:139; CONTRACT:318; PLAN:37 | Probe only. Medium. It becomes Blocking (Safety) only if Orca can show `reclaimable` while an S14 ask is open, which is unverified. |

### Note

<!-- Source: Base N1-N4 (original) -->
<!-- Source: Variant 2 QA-5 — added per Change 7, regraded Note -->
<!-- Source: artifacts/reviewer-calibrations.md and invariant-probe.md INV-003, INV-012 — added per Change 10 -->

| ID | Source IDs | Grade | Claim | Citations | Resolution |
|---|---|---|---|---|---|
| F13 | N1; INV-004 | Note | The Tier 1 card's F4 question is answered: no test pins the end of line 446 or the Never bullet; the only count-sensitive pin is F1. | TESTS:5148-5150; TESTS:5396-5400 | Reviewer 1 only. INV-004 agrees (addressed). |
| F14 | N2; INV-013 | Note | Task 4's `settlement_standing_order` key includes "the dated order", but the O9 bullet sits in "Owner standing orders", outside `_post_merge_block()`; the phrase must be the in-block wording ("standing order of 2026-12-04"). | PLAN:76; PLAN:79; CONTRACT:305-318 | Reviewer 1 only. Conceded in part by reviewer 1's advocate: PLAN:79 already catches it; N2 only names which key would fail. INV-013 is the same point. |
| F15 | N3 | Note | The plan and spec refer to a "closeout-side sentence of the contract" saying closeout never releases a worker; no such sentence exists (only CONTRACT:116 "releases or reuses the worker"). Harmless. | PLAN:21; CONTRACT:116 | Reviewer 1 only. Calibrator: not fully confirmed; debate C-008 confirmed it. |
| F16 | N4 | Note | Task 7's update paragraph "D1 to D4 are implemented" sits under pinned line 3, which says "Nothing here is implemented": the fix is right, the reading is inconsistent. | DESIGN:3 | Reviewer 1 only. Confirmed (C-008). |
| F17 | QA-5 | Note (out of plan scope) | The reflect pipeline's coverage matrix cites only source lines 15 to 40, so it has no distinct rows for later requirement-bearing steps (design-document edit, its test, the regression run). | artifacts/coverage-matrix.json:123-124; SPEC:210; SPEC:328; SPEC:366 | QA-5 card Medium, regraded Note: pipeline artifact, not the plan (C-009, Tie). |
| F18 | Calibrator (card 2) | Note | PLAN:96 calls the closeout.md pin "the design's sixth test", but SPEC:327 lists it fifth: a wrong label on a true statement. | PLAN:96; SPEC:327 | Found by the reviewer 2 calibrator only. |
| F19 | Calibrator (card 2) | Note | Task 5 gives no `old` text for two mutations ("makes `unclear` or `partial` release" and "makes the release ask a question"); PLAN:89's acceptance still forces a valid choice. | PLAN:86; PLAN:89 | Found by the reviewer 2 calibrator only. |
| F20 | INV-003 | Note | Task 2 lacks Task 1's "no `_PM_ORDER` phrase before the end" criterion; if the accounting sub-bullet quoted "Archive and then delete worktree", the order test would fail visibly. | PLAN:44; PLAN:52-55; TESTS:5328-5330 | Probe only. |
| F21 | INV-012 | Note | The Cleanup question text is quoted exactly and is not edited, while the new notice line sits in the accounting sub-bullet. | CONTRACT:451; PLAN:50 | Probe only. |

## Disagreement resolutions

<!-- Source: debate-transcript.md, Scoring Matrix and Round 2 — merged per Changes 3, 6, 7 and "Changes NOT Being Made" -->

- **X-001 (coverage).** Reviewer 1 said "every section 0 rule is covered". That overstates. Variant 2 won at 90%, and reviewer 1's advocate conceded in part. Section 0 is covered except the paper run (F8, QA-1) and the regression step (F4, QA-3). The Coverage section below is corrected.
- **X-002 (card 2 labels).** Reviewer 2's table labelled QA-1 to QA-5 MEDIUM while its text graded QA-1 to QA-4 Blocking. Under the rule, a reviewer's label is information, not the grade. The debate regraded every finding, and the grades above are the debate's. Variant 1 won at 90%; conceded by reviewer 2's advocate.
- **C-003 (QA-1 grade).** Card 2 graded QA-1 Blocking. Regraded Medium (F8). Reviewer 2's advocate conceded in Round 2: Task 5's walkthrough cases carry rows A, C, D, E and F and the `none` worker; only row B and the revised totals are missing; and SPEC:342 says the run proves nothing about Orca, so nothing named rests on it.
- **C-009 (QA-5 grade).** Card 2 graded QA-5 Medium. Regraded Note (F17). Both advocates agreed in Round 2: it concerns the reflect pipeline's coverage matrix, not the plan.
- **M2: Medium versus borderline Decision.** Reviewer 2's advocate called M2 borderline Decision in Round 1. Both advocates settled on Medium in Round 2 (C-006, 90%). PLAN:63's "so the contract does not contradict itself" is a reason, not an acceptance check, and PLAN:66 passes whether or not the clause after the colon is covered.
- **A-001 (vocabulary rule), QUALIFY.** Read literally, PLAN:96's rule fails on `waiting-on-person`. SPEC:353 shows the designer used an unwritten narrower rule. Either way the named check must change, so F2 stays Blocking (Decision).
- **A-002 (dropped design test), QUALIFY.** The spec lists the test (SPEC:328; DS-7 at SPEC:38) and supersedes only the consent tests (SPEC:13). Task 7's hand check pins nothing lasting. F3 stays Blocking (Missing), at the low end.

## Blocking findings and the exact change to the plan each needs

<!-- Source: refactor-plan.md Change 11 (debate consensus plus Change 8) — added per Change 11 -->

### F1 (B1): add O9 to the standing-orders test list

- In Task 3 (PLAN:63), add a step to edit TESTS. Append to `STANDING_ORDERS` (TESTS:4485-4568) a ninth row `("O9", "2026-12-04", "<key phrase copied from the O9 bullet>", ("<limit clauses, including the words that name the line 446 clause>",))`.
- Choose the key phrase and the limits so that none of them occurs in any O1-O8 bullet. Do not use "without asking": O1 has it (CONTRACT:309, TESTS:4489). Otherwise the deletion tests at TESTS:4601-4618 trip an earlier order first (INV-001).
- Change the assert message "eight order bullets" at TESTS:4584 to "nine order bullets".
- Require the O9 bullet to start `- 2026-12-04 (O9):` (TESTS:4588), and to sit after the O8 line (CONTRACT:316) and before the closing sentence "No order changes WC-3 ..." (CONTRACT:318). The test takes the last non-empty line of the section as the closing sentence (TESTS:4592-4594, INV-002).
- Add `tests/skills/test_worker_contract.py` to Task 3's edit list.
- Add to Task 3's acceptance criteria (PLAN:66-68) that `test_the_standing_orders_list_pins_each_order_with_its_date_and_key_phrase` and the parametrized `test_deleting_one_key_phrase_fails_only_its_order[O9...]` and `test_deleting_one_limit_fails_only_its_order[O9...]` pass.

### F2 (B2 = QA-4): make the vocabulary test admit the state token

- In Task 6 (PLAN:96), redefine `test_settlement_vocabulary_is_closed`: the backticked hyphenated tokens of the two sub-bullets must be exactly the three marks, the eight codes, `by-dispatch` and the state `waiting-on-person`.
- Or state the exact token pattern the test uses, for example whole two-part tokens matching `` `[a-z]+-[a-z]+` ``, with the state token excluded by that pattern.
- Keep `no-closeout` and `terminal-asked` forbidden.

### F3 (B3 = QA-2): restore the design-document test

- In Task 6 (PLAN:96), add a sixth test `test_closeout_design_records_terminal_settlement`: DESIGN has a "Terminal settlement" section numbered 9, and the F12 test still passes.
- Change "Add five standalone tests" and the acceptance "The five tests exist" (PLAN:99) to six.
- Make Task 6 depend on Task 7.
- Or, if the plan drops the test on purpose, state the reason in Task 6, as it does for the closeout.md pin.

### F4 (QA-3): run the 15-file regression group before committing

- Add a final acceptance step, either to Task 7 or as a new last task before the commit: run the 15 contract-consumer test files named at SPEC:352 (worktrees command, coordinator protocol and startup, issue pipeline brief and start fault, issue protocol, handoff agreement, launch prompt handoff, run-use procedure, API error detection, implement commit rules, how-we-work routing, sweep asks and report, paid harness), listed by path, with `uv run pytest <paths> -q`.
- Require them to pass, against the baseline of SPEC:352 (1190 passed, 2 xfailed).
- Record the result in the pull request description.

## Coverage

<!-- Source: Base Coverage assessment (original, modified) — corrected per Change 6 to resolve X-001, with Variant 2 Coverage assessment merged -->

- **Section 0 of the spec.** Covered except two items. Covered: the three release conditions and "without asking"; telling the owner afterwards; keeping the terminal on any other result; dropping `asked`; a failed release reported once; reopening on the person's own order; the notice line; release before the cleanup question; O9 naming the line 446 clause; the Never entry; the boundary with issue 1209 (Task 8). Not covered: the paper acceptance run that SPEC:17 keeps (F8) and the 15-file regression step of SPEC:366 (F4).
- **Slice INF-001 to INF-007 (reviewer 1).** All covered. INF-001's change to the contract breaks an existing test pin (F1). INF-007 is carried by Tasks 4 to 6 except for F2 and F3.
- **Slice INF-008 to INF-013 (reviewer 2).** INF-008, INF-009, INF-010 and INF-013 covered. INF-011 incomplete: the paper run (F8) and the design-document test (F3) are missing. INF-012 covered in substance; its unmatched word score is not a defect.
- **Task acceptance.** All eight tasks have observable acceptance criteria. Task 3's run cannot pass as written (F1), Task 6's vocabulary check conflicts with Task 1 (F2), and two checks the spec requires are absent (F3, F4).
- **Best-practice grade.** 3 of 5 from both reviewers.

## What was checked and not checked

<!-- Source: Base "What I checked" (original, modified) merged with Variant 2 "What I checked", calibrations and probe — per Change 1 -->

**Checked by reading.**
- Reviewer 1 read the brief, the plan and the spec in full; CONTRACT 300-329 and 436-460; TESTS 4470-4684, 5140-5164 and 5220-5530; `tests/skills/test_coordinator_protocol.py` 525-614; DESIGN 1-6 plus its headings and the F12 row. It confirmed: the plan never edits closeout.md or the closeout skill (Task 8 only reads line 76); the plan's line numbers are right (`_PM_ORDER` 5239, `_PM_PHRASES` 5248, `_PM_MUTATIONS` 5413, `_PM_WALKTHROUGH` 5475, the F12 test 4666-4679, contract lines 446, 451 and 457); the task order is sound.
- Reviewer 2 read the full plan and spec (to SPEC:434, past the brief's 423-line boundary), the brief, grounding notes and coverage matrix, CONTRACT 422-457, TESTS 4655-4689 and 5225-5394, and DESIGN 1-35.
- Two calibrators re-read each card's findings. The invariant probe re-read the tests and contract behind INV-001 to INV-013, and the orchestrator re-read CONTRACT:139, :328, :431, :434 and :449 behind F9 to F12.
- The merge executor re-read TESTS:4578-4619, CONTRACT:305-318, SPEC:348-367 and PLAN:60-101 for the four Blocking changes.

**Not checked.**
- Nothing was run. No test, lint or sync check ran. F1 and F2 come from reading the test code, not from a failing run.
- Live Orca behaviour is unverified, including whether Orca can show `reclaimable` while an S14 ask is open (F12).
- Whether issue 1209 has landed is unverified.
- Reviewer 2 self-reported its runtime model as "OpenAI ChatGPT", so its declared haiku class is unconfirmed. Calibrator diversity was degraded: the calibrator class (sonnet) equals the executor class.
