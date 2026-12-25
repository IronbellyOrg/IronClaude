# Invariant Probe (round 2.5) and its follow-up round

Raw probe: `debate/invariant-probe-raw.md`. Answers of the two advocates: `debate/round3-probe-advocate-1.md` and `debate/round3-probe-advocate-2.md`.
Short names: PLAN, SUB, REQ, DESIGN are the files named in `diff-analysis.md`. QA is `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md`.
B1 is the missing result-file layout. B2 is the incomplete reader case file. B3 is new, see INV-008.

Status words: ADDRESSED means both advocates answered the entry and a ruling exists. "Agreed" means both advocates gave the same answer. "Ruled" means they differed and the orchestrator decided, with the reason in the last column.

| ID | Category | Assumption probed | Status | Probe severity | Outcome and evidence |
|---|---|---|---|---|---|
| INV-001 | guard conditions | Readers can label from the six questions alone | ADDRESSED (agreed) | HIGH | Folded into B2, blocking. Readers see one file (DESIGN:30, REQ:117); the rules for "delivered", sign of work, neither reasons and evidence sit outside the questions (REQ:159, REQ:168-170); PLAN:132 gives Block 7 only the questions. |
| INV-002 | state variables | The saved time of a case covers the open pull request list read | ADDRESSED (ruled) | MEDIUM | Note, inherited from the design. Advocate 1: medium (DESIGN:82, 105 name no field). Advocate 2: reject (DESIGN:82 covers each read a live check would make). Ruling: no outcome is shown to change, so it is a note for the approver. |
| INV-003 | count divergence | "Owner's six answers" in SUB:21 against four Decide answers | ADDRESSED (ruled) | LOW | Not a defect of the plan; both say the plan follows the controlling request (SRC:1). Note: tell the approver that SUB:21 reads differently. |
| INV-004 | interaction effects | Adding items to the reader case file does not clash with the word-for-word copies | ADDRESSED (agreed) | MEDIUM | Folded into B2 as fix wording: part 8.4 must say the block list adds to REQ part 2.6 (PLAN:74) and DESIGN 4.4 (PLAN:132), and PLAN:139 must name the additions. |
| INV-005 | guard conditions | Copied text holds no real issue number; comment stripping keeps the claim marker | ADDRESSED (agreed) | LOW | Note. PLAN:26 (numbers from 9001) against copied REQ:77, 84, 87; PLAN:21 "source comments" against PLAN:43 "HTML comments" with the marker at REQ:24. |
| INV-006 | guard conditions | The failing-first check cannot pass on a missing copy | ADDRESSED (ruled) | LOW | Note. Advocate 1: medium. Advocate 2: reject. PLAN:186 already orders the changed copy at the exact path, so a faithful run cannot pass falsely; requiring the line "<path>: FAILED" would only strengthen the evidence. |
| INV-007 | state variables | An owner overrule in the last task leaves the made-up examples right | ADDRESSED (ruled) | MEDIUM | Folded into B3, blocking. Advocate 1: medium. Advocate 2: blocking. PLAN:184 changes "every rule that rests on it" and forbids other edits; the sets at PLAN:166 are not rules; with another hold limit (REQ:359) the set "11 holds among 40, not met" would be wrong against PLAN:170. Same root as INV-008: the last task's edits contradict earlier checks. |
| INV-008 | state variables | The checks of earlier tasks still hold after the last task | ADDRESSED (ruled) | LOW | New blocking finding B3 (Decision: acceptance check). Advocate 1: blocking. Advocate 2: reject, but its reason answers only the "no route for later changes" half. PLAN:44 and PLAN:172 require the open line as the only open field and "five" quoted answers; PLAN:184 removes that line and PLAN:190 requires it gone. QA:311 returns "issues" when "a later change contradicts" a check, which blocks the archive of the package. Read by the orchestrator in PLAN and QA; no run has shown it. |
| INV-009 | interaction effects | Practice histories carry the same frame as real case files | ADDRESSED (agreed) | MEDIUM | Folded into B2 as fix scope: Task 7 histories (PLAN:151, PLAN:169) get the claimer's name and the same blocks as real input. |
| INV-010 | guard conditions | "The claim's own work" is defined for readers | ADDRESSED (ruled) | MEDIUM | Medium, inherited from the requirements. Advocate 1: medium (REQ:159-166 never says which pull requests are the claim's own). Advocate 2: reject (REQ:117, 169 give a named person and "cannot tell"). Ruling: no consumer could be ruled out, so the probe's own grade stays (consumer-unknown). A definition would be a new rule, so the fix is to name the gap for the approver. |
| INV-011 | count divergence | A new part for the result layout does not break part numbers | ADDRESSED (agreed) | LOW | Folded into B1 as fix detail: add it as part 8.8, name it in PLAN:138, and say that on an early stop the unrun fields are left out (REQ:292, PLAN:120). |
| INV-012 | state variables | Each reader's `kind` is saved | ADDRESSED (ruled) | LOW | Note, inherited. Advocate 1: note. Advocate 2: medium. DESIGN:109 stores no per-reader reason; the result reports only the final reason (REQ:254). |
| INV-013 | collection boundaries | One `delivering_pr` number is enough | ADDRESSED (ruled) | LOW | Medium, inherited. Advocate 1: medium. Advocate 2: blocking. REQ:85 allows several pull requests; it moves only the mark "finished an already open pull request" (REQ:242, 250), never whether a start is refused, so no pass line changes. |

## Summary

- Entries: 13. Agreed by both advocates: 5 (INV-001, 004, 005, 009, 011). Ruled by the orchestrator after a split: 8.
- HIGH entries left UNADDRESSED: 0. INV-001 is folded into B2 by both advocates.
- Blocking findings after the probe: B1 (result layout, with INV-011), B2 (reader case file, with INV-001, 004, 009), B3 (the last task contradicts earlier checks and may leave examples wrong, INV-008 with INV-007).
- Medium: INV-010, INV-013. Notes: INV-002, 003, 005, 006, 012.
- Both advocates state that the verdict stays FAIL and that "two repairs remove every blocking defect" was wrong.
