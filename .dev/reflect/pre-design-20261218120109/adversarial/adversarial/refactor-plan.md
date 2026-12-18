# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`, reviewer-1 card, sonnet:analyzer)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, reviewer-2 card, haiku:qa), plus two debate-born findings (the Round 2 addition by the Variant 2 advocate and the Round 2.5 invariant probe)
- Output shape (set by the invoking task): ONE deduplicated merged review, `merged-review.md` in the output folder `.dev/reflect/pre-design-20261218120109/adversarial/`. Each finding has: id (`MR-n`), which card finding(s) it merges, final grade (Blocking (Decision|Missing|Safety), Medium or Note), one-line claim, evidence file:line, and the debate evidence for the grade. A second list holds the findings dropped as not real, each with a reason. Grading rule applied to all: Blocking only when (Decision) correcting the text would change a named decision, behavior, required output or acceptance check, or its stated reason is false; or (Missing) a required deliverable or behavior named by the spec is absent in substance; or (Safety) following the plan would lose or expose data or a secret, break a safety boundary or act outside the declared scope. Medium: a real weakness that blocks nothing above. Note: form only.
- Planned changes: 10
- Risk level: Low overall (a review document, no code; the risk is a wrong grade, listed per change)

## Planned Changes

### Change 1: Merge the regression-gate finding (from Variant 2, F1)
- **Source**: Variant 2, F1 (`variant-2-original.md:36`); base F4 (`variant-1-original.md:29`)
- **Target**: base F4 becomes MR-1; the two card findings are listed as merged (`V1.F4 + V2.F1`)
- **Rationale**: C-001, unanimous in Round 1 and Round 2, same defect, same grade (Blocking (Missing)); Variant 1 gives the better quote, Variant 2 the plan span 163-169
- **Integration point**: one entry, evidence `source.md:198`; `plan 165-169` (only `make verify-sync` at 168); `plan 155-157` (Task 9 acceptance runs only the release-testing test files); grep of the plan for lint, full pytest, clean checkout finds none
- **Risk**: Low, additive merge of identical claims

### Change 2: Replace the Task 5/Task 6 ordering finding by two findings (from Variant 2, F2)
- **Source**: Variant 2, F2 (`variant-2-original.md:37`, deviation n:2 at :21)
- **Target**: new MR-4 (Task 5 half) and MR-5 (Task 6 half), both Blocking (Decision)
- **Rationale**: C-005 and X-002; both advocates agreed in Round 2 to keep two findings because the tasks and the fixes differ
- **Integration point**: MR-4: plan 99 (Task 5 needs "1 to 10, 8b, 8c") vs plan 82 and 111 (test 3 is written in Task 6); `source.md:180`. MR-5: plan 111 replaces the `gh workflow run` exemption by a test that no text file holds that span or `coder update`, plan 114 requires the protocol tests to pass, but `refs/run.md:31` keeps both spans until Task 7 (plan 122-124); `tests/skills/test_release_testing_protocol.py:143-145` (`text_files()` includes `RUN_MD`) and `:1218-1229` (the exemption at `:1225`). Fix shapes (INV-004): MR-4 change Task 5 wording and say which file holds test 3; MR-5 move the `run.md:31` edit into Task 6 or scope the Task 6 test to `SKILL.md` and widen it in Task 7; Task 6 and Task 7 cannot be swapped (plan 126)
- **Risk**: Medium (modifies the card's single finding into two)

### Change 3: Regrade base F5 to Blocking (Decision)
- **Source**: debate, C-007 and X-003 (both advocates)
- **Target**: base F5 becomes MR-6, grade Blocking (Decision) (card said Medium)
- **Rationale**: the card's own category is unpassable-check, the same class as F1 and F2 (graded Blocking); Task 6 acceptance (plan 115) requires the line-word test to pass; `line_words` (`test_release_testing_protocol.py:991-1009`) takes the backticked `CODER_REPO`, `CODER_WORKFLOW`, `CODER_REF`, none is in `NOT_OUTPUT` (`:81-93`), and plan 111 omits the change
- **Integration point**: grade cell and debate evidence of MR-6
- **Risk**: Medium (modifies an existing grade)

### Change 4: Add the refusal-token loop finding from the invariant probe
- **Source**: Round 2.5, INV-001 (verified by the orchestrator)
- **Target**: new MR-7, Blocking (Decision); merges no card finding
- **Rationale**: sufficiency challenge: fixing MR-1 to MR-6 alone does not make Task 6 acceptance (plan 114) passable; plan 111 adds `build-template` to `SCRIPTS` (`test_release_testing_protocol.py:56-60`), and `:936-937` asserts every code file has a refusal token (`refusal_tokens()` at `:197-209`), while the spec says the script prints no REFUSE line (`source.md:80`)
- **Integration point**: finding list, after MR-6; mark "no advocate debated this finding; found in Round 2.5, verified by the orchestrator"
- **Risk**: Medium (a finding no advocate argued; verified by re-reading the cited lines)

### Change 5: Narrow and keep base F1, F2 (MR-2, MR-3)
- **Source**: debate, C-002 and C-003
- **Target**: MR-2 = base F1 unchanged, Blocking (Decision): plan 51, 53, 55-60. MR-3 = base F2 with the claim narrowed to "contradictory test list and undefined fall-through after step 2", Blocking (Decision): plan 66, 68; `source.md:85, 183, 185`
- **Rationale**: both advocates re-verified F1; both agreed the "script never dispatches" clause of F2 is not literal (plan 66-68 never says the call ends) so the claim is narrowed, the grade stays
- **Integration point**: claim text and debate evidence of MR-2 and MR-3
- **Risk**: Low (MR-2) and Medium (MR-3, modifies a claim)

### Change 6: Regrade base F3 to Medium (MR-8)
- **Source**: debate, C-004 (both advocates)
- **Target**: base F3 becomes MR-8, Medium (card said Blocking (Decision))
- **Rationale**: the row `SKILL.md:100` still reads "Go to Wave 2" and the spec's own fact F8 (`source.md:18`) names it, but Wave 1 step (e) and the planned Ends-when cell require the launch (plan 109) and `SKILL.md:59` says a wave is over only when its Ends-when cell is true; rewording the row changes no decision, behavior or acceptance check; no test pins "Go to Wave 2" (the `PROMOTED` key is pinned at `:1032`)
- **Integration point**: grade cell and debate evidence of MR-8
- **Risk**: Medium (modifies an existing grade)

### Change 7: Add the installer finding as Medium (from Variant 2, F3)
- **Source**: Variant 2, F3 (`variant-2-original.md:38`, deviation n:3 at :26)
- **Target**: new MR-9, Medium (card said Blocking (Safety))
- **Rationale**: C-006; real (plan 152 gives a standing permission to edit `src/superclaude/cli/install_skill.py`, outside `source.md:200-202`) but the condition is dead (`install_skill.py:52` copies the whole folder; the install test calls it, `test_release_testing_e2e_install.py:821-824`), so the Safety limb ("following the plan would act outside the declared scope") is not met; one advocate argued Blocking (Decision), recorded as the dissent; the fix is one clause ("stop and report")
- **Integration point**: finding list; debate evidence names the dissent
- **Risk**: Medium (grade settled by the orchestrator against one advocate)

### Change 8: Keep base F6, F7 and add the role-argument finding (MR-10, MR-11, MR-12)
- **Source**: debate, C-008, C-009, and the Round 2 addition M11 with INV-003
- **Target**: MR-10 = base F6 narrowed to (script text holds none of the defaults is only a Task 2 acceptance bullet, plan 58; test 10, skill text states none of the numbers, only via the Task 5 catch-all, plan 99), Medium; the test-3 limb removed because plan 82 and 111 carry it. MR-11 = base F7, Medium, spec-level follow-up (`docs/developer-guide/release-pipeline.md:107`; `source.md:44, 202`). MR-12 new, Medium: `SKILL.md:17, 71, 158` and `src/superclaude/commands/release-testing.md:60` say every script call takes the three role values, but the new helper takes none (`source.md:44`; plan 51); the Will/Will Not parity test (`test_release_testing_command.py:173-182`) means a fix to the skill bullet must reach the command file in Task 8
- **Rationale**: both advocates agree on F6 (narrowed) and F7; MR-12 was raised by the Variant 2 advocate in Round 2, confirmed real by the fault-finder (INV-003), no test pins the sentences
- **Integration point**: end of the Medium group
- **Risk**: Low

### Change 9: Remove base F8 and Variant 2's F4
- **Source**: debate, C-010 and C-011
- **Target**: both go to the dropped list with reasons: F8 (no acceptance check before Task 8 runs the command test, plan 114, 129, 142); V2.F4 (the coverage matrix is a reflect-run artifact, not the plan or the spec)
- **Rationale**: both advocates agreed to Drop in Round 2 (the Variant 1 advocate moved off Note, the Variant 2 advocate moved off Medium)
- **Integration point**: new "Dropped as not real" list
- **Risk**: Low

### Change 10: Add the closing sections
- **Source**: orchestrator
- **Target**: after the findings, a "Dropped as not real" list, a short "Warnings not promoted to findings" list (INV-005, INV-007, INV-009, INV-011, with their one-line reason), and a "Counts" line
- **Rationale**: the invoking task asks for the dropped list; the warnings keep the Round 2.5 result visible without raising it to a finding
- **Integration point**: end of the document
- **Risk**: Low

## Base weaknesses and the variant that answers them
| Base issue | Better source | Fix |
|---|---|---|
| F5 graded Medium although it is an unpassable check | Debate (both advocates) | Change 3 |
| F3 graded Blocking although step (e) already requires the launch | Debate (V2 advocate, then V1 advocate) | Change 6 |
| F6 claims spec test 3 is in no task | Plan 82, 111 | Change 8 |
| F8 reports a defect no acceptance check names | Debate | Change 9 |
| Missed the Task 5/6 ordering and the installer clause | Variant 2, F2 and F3 | Changes 2 and 7 |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001 | Variant 2's deviation list layout | Layout only; the merged output has one form for all findings |
| C-006 | Variant 2's Blocking (Safety) / Blocking (Decision) for the installer clause | Safety limb not met (condition dead); fault-finder INV-002 and the Variant 1 advocate say Medium |
| C-011 | Variant 2's coverage-matrix finding | Not a plan or spec defect (A-006 rejected by both advocates) |
| S-002 | Variant 2's use of `Drift` for every item | The merged review uses the grading rule's grades, not deviation categories; the "Drift" label is not carried |
| X-001 | Treating Variant 1's F7 and Variant 2's F3 as opposed | No contradiction: F7 asks for no out-of-set edit; it is kept as a spec-level follow-up |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 2 | Medium | Two findings blur the fix shapes | Restore the single V2.F2 entry |
| 3 | Medium | A real blocker is under-graded | Revert MR-6 to Medium |
| 4 | Medium | A finding no advocate argued turns out wrong | Remove MR-7; evidence lines are listed so it can be re-checked |
| 6 | Medium | A blocker is under-graded | Revert MR-8 to Blocking (Decision) |
| 7 | Medium | Installer clause under-graded | Raise MR-9 to Blocking (Decision) |
| 1, 5, 8, 9, 10 | Low | Wording only | Revert the entry |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-18
