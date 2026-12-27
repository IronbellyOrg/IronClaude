# Round 1: advocate for Variant 1 (analyzer)

Terms used below: "plan" is the plan under review, "source" is its `source.md`, "worker rules" is `src/superclaude/core/WORKER-CONTRACT.md`, "skill" is `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, "guide" is `docs/user-guide/commands.md`. A "Run" is Orca's record that groups the workers; `run-use` binds the session to it again.

## Position summary

Variant 1 found a real defect that Variant 2 missed: the plan makes the guide keep calling a built step a placeholder. Variant 2 found two real blockers that Variant 1 missed, one of which Variant 1 wrongly listed as checked and consistent. The merged verdict should fail the plan on all three, keep Variant 1's smaller findings (two at a lower grade), and drop Variant 1 F6 and Variant 2 F3.

## Steelman of Variant 2

Variant 2's strongest case is that it found the two places where following the plan exactly goes wrong.

- **Leftover template copy (its F2).** This is mechanical and certain. `make sync-dev` only copies (`Makefile`, the `sync-dev` target, `cp` with no removal). `.claude/skills/sc-coordinator-protocol/templates/entry.md` exists today. `make verify-sync` compares the two skill folders with `diff -rq`, which reports a file present on one side only. So plan line 101 ("`make verify-sync` passes") cannot be met by the steps the plan gives.
- **No rebind after a restart (its F1).** Worker rules line 106 says that after every restart or resume the coordinator runs `run-current` and "rebinds to the project's existing Run with `run-use`". Plan line 65 expects "a bound Run is reused" and uses `run-use` only for a lost binding. The source (line 74) asks for `run-use` on resume. The planned negative test (plan line 59) removes "the `run-use` words", which the not-bound branch already satisfies, so the checks pass without the restart behaviour. Worker rules line 111 also assumes `run-use` has just run ("After `run-current` and `run-use` ...").

Both findings come from checking the plan against files it depends on (the Makefile and the worker rules), which is what a plan review is for.

## Strengths claimed

1. **F1: the guide must keep calling the built "watch the worker" step a placeholder.** Verified. Skill line 15 says "Waves 0, 5 and 9 are built". `refs/watch.md` has a full body and names its commands and ending check. A search for "placeholder" in `refs/` hits exactly seven files, and `watch.md` is not one. Plan line 20 lists those seven. Yet plan line 111 says to keep the guide's list, and line 114 makes "the seven placeholder step files plus `watch`" a pass condition. A builder who passes this check leaves "`watch` ... each say 'this file is a placeholder'" in a paragraph the task exists to bring up to date.
2. **F2: the plan turns "the Run id field waits" into "no field is added".** The source (line 72) lists the Run id in the printed result. `refs/return-contract.md` line 34 says the field "waits for issue 786" (the open issue for the Run step). Plan line 54 replaces that with "no Run id field is added, because the Run id is always read from Orca". A value read from Orca can still be printed, so the reason does not support the decision. The existing test `test_the_block_has_no_round_and_no_run_id` pins today's absence; it is no ruling that the field never comes.
3. **F3: no source for the proxy port.** The only mentions of "proxy" in the worker rules are lines 235 and 239, and neither gives a port.
4. **F4: the test pins only the rule's opening words.** Plan line 74 says to put "the bullet's opening words" into the phrase list. The list matches literal fragments, so later clauses can be deleted unnoticed.
5. **F5: `run-list` is skipped when a Run is bound.** Worker rules line 105 says to run `run-current` and `run-list` before any worker start. Plan line 54 runs `run-list` only when none is bound. This and Variant 2 F1 are one edit: run `run-current` and `run-list`, then `run-use`.
6. **Its positive checks can be re-tested.** The new section passes the startup-order check, which looks only at the text before the first wave heading and the Wave 0 section (`tests/skills/test_coordinator_startup_contract.py::check_ordering`). The command table goes from 3 rows to 6, under the limit of 12.

## Weaknesses identified in Variant 2

1. **It misses the false "watch is a placeholder" pass condition.** Its notes list what it checked, and the guide task is not there. Its total of "27 of 30 fully adherent" therefore counts a plan that passes a wrong document.
2. **Its F3 is not a defect in the plan.** The location it cites is the reviewer's own brief (`reviewer-briefs/reviewer-2.md`, the coverage table), and it says itself that "The plan handles both through its open-questions record". The table does mark the hand-over option "unmapped", so the observation is true, but it belongs to the review's bookkeeping. Its findings-block line cites only plan and source files, so a later reader would take it for a plan finding. Exclude it.
3. **The deviation categories do not fit.** They classify finished work against its spec, and nothing has been built here. "Regression" is applied to an unexecuted plan and "Drift" to a review brief. "Drift: 2" shrinks to 1 once F3 is removed. The briefs' output format asks for block categories, not these four (a search of both briefs for "Regression" and "Deviation" found nothing; the reviewer's standing role may ask for them).
4. **It grades one finding two ways.** Its F2 is "MEDIUM" in the table and "MAJOR", blocking, in the block.
5. **It has no finding on Task 3 (the screen read after a typed send).** The missing source for the proxy port and the weak test pin are not raised.

## Concessions

- **Variant 2 F2 is right and Variant 1 was wrong.** "Removing the report-entry template matches the file count (14 to 13) and the test edits listed" holds as far as it goes, but listing the removal as consistent missed the leftover copy and the failing sync check. Accept as blocking.
- **Variant 2 F1 is right and Variant 1 missed it.** Variant 1 F5 is about `run-list` only. Its remark "The outcome is the same when a Run is bound" does not carry over to `run-use`, and Variant 1 never says that reuse without `run-use` is acceptable (the diff analysis, X-001, reads it that way). Accept as blocking.
- **F2's ruling citation is wrong.** `.dev/decisions/issue-716.jsonl` line 4 is not a recorded ruling. It is a `flagged` event (`unverified_source`) whose text is a session summary that happens to quote the ruling; lines 5 and 6 carry the same quotation. A search of `.dev/issues/716/` found no copy of the ruling text. F2's substance rests on source line 72, `return-contract.md` line 34 and plan line 54, not on that line.
- **F3 and F4 are graded too high.** Both should be MINOR. F3: the plan quotes the owner's words faithfully, and a connection error may show the address (not verified). F4: pinning one fragment per rule is the existing habit in that test file.
- **F6 should be dropped.** Task 4 removes leftover mentions of dropped items; it does not build them. A row can read "dropped" and "handled by Task 4" without contradiction.
- **F1's description and fix were incomplete.** The guide sentence is qualified "read at the anchor" (the commit the guide was checked against), which Variant 1 did not quote. The sentence still says "each say", and Task 5 rewrites that paragraph to match today's skill, so the finding holds. The suggestion to correct guide lines 48 and 555 is optional: line 555 quotes the command file, which still says "Wave 0 is built. The other wave bodies arrive with later items" (`src/superclaude/commands/coordinator.md` line 16), so both would have to change together. The required fix is only to drop `watch` from the list at plan lines 111 to 114.

## Shared assumption responses

- **A-001 (the accuracy check's statuses are correct): QUALIFY.** Accept it as the baseline for what this plan builds. The three gaps the plan acts on are confirmed in the files: the skill has no Run step; the screen read is only at worker rules line 198 with no proxy check; the skill's last step (wave 9) still writes a report entry. The other "done", "dropped" and "moved" statuses were not tested by either card or by me, and Task 1 only checks that cited paths exist.
- **A-002 (the Run rule applies in full to the new step): QUALIFY.** Worker rules lines 105 and 106 require it, plan line 54 says "apply the Run rule", and the quoted ruling names "run-current, run-list, run-use". Condition: that quotation is accurate. I found it only in the plan's own wording and the flagged session summary, and neither card read issue 786 on GitHub.
- **A-003 (every blocker can be fixed without an owner answer): ACCEPT.** All three are plan edits. The worker rules already settle `run-use`; dropping `watch` does not touch the seven files of the open placeholder question; removing a stale ignored copy is a build step (the plan's "not edited by hand" line needs one stated exception).
- **A-004 ("blocking" means the same in both cards): QUALIFY.** Both briefs give the format rule that a MINOR finding never blocks, and neither card defines "blocking". Merge the flags only under one stated test. Proposed: a builder who follows the plan either cannot pass a stated check, or passes all checks while shipping something the source, the code or the rules contradict. Under that test Variant 1 F1, Variant 2 F1 and Variant 2 F2 all block.

## Per-point positions

| Diff point | Superior | Reason in one line |
|---|---|---|
| S-001 headings | Variant 2 | Its headed sections are easier to cite. |
| S-002 organization of findings | Variant 1 | Grouping by consequence shows at once what blocks. |
| S-003 verdict presentation | Variant 2 | An explicit FAIL with counts is unambiguous. |
| S-004 passing evidence | Variant 1 | Named checks can be re-tested, which is how its one weak bullet shows. |
| C-001 which defects block | Variant 2 | It has two of the three real blockers; the merge needs all three. |
| C-002 deviation categories | Variant 1 | Categories for finished work do not fit an unbuilt plan. |
| C-003 severity and blocking | Variant 1 | One scale plus a separate flag; no finding is graded two ways. |
| C-004 coverage count | Variant 1 | It counts the 27 issue items; Variant 2's 30 includes a gap in the review brief. |
| C-005 tests that pass without the behaviour | Variant 2 | The Run test gap matters more than the wording pin, though both are real. |
| C-006 stated limits | Variant 1 | It names what it did not read. |
| C-007 remedies | Variant 1 | It gives a fix for its blocker (the extra guide lines are optional). |
| C-008 calibration scores | Neither | Each score came from the card alone, without checking files, so it should not decide any point. |
| X-001 `run-use` after resume | Variant 2 | Worker rules line 106 requires it. |
| X-002 template removal | Variant 2 | The stale copy makes `make verify-sync` fail. |
| X-003 other items | Variant 1 | Its F2 to F5 are real gaps (F6 conceded). |
| X-004 grade of Variant 2 F2 | Variant 1 | Only Variant 2 is inconsistent; record the finding as MAJOR, blocking. |
