# Round 3, probe answers from advocate 1 (for Variant 1)

Short names PLAN, SRC, SUB, REQ, DESIGN are the files named in `../diff-analysis.md`. QA is `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md` (the rules of the tool that runs the plan). B1 is the missing result-file layout. B2 is the reader case file that does not hold what a reader needs.

## Answers

| Entry | Decision | Where it goes and grade | Inherited from the source | Evidence and reason |
|---|---|---|---|---|
| INV-001 | ACCEPT-FOLD | B2, part of its scope and fix (would block on its own) | yes | DESIGN:115 and PLAN:132 give readers only the questions. REQ:159 and 168-170 hold the rules; readers see one file (DESIGN:30). |
| INV-002 | ACCEPT-NEW | medium | yes | DESIGN:82 and 105 name no field for the open-list read that DESIGN:183 and REQ:243 add to the time. The collector is still told to time it (REQ:243), so nothing shows line 4 changing. |
| INV-003 | ACCEPT-FOLD | the "owner's answers" wording note | yes | SUB:21 says "owner's six answers"; SRC:1 orders four recorded as Decide's and one as the coordinator's. The plan is right; tell the approver that SUB check 2 reads differently. |
| INV-004 | ACCEPT-FOLD | B2, fix wording | yes | REQ:117 (copied by PLAN:74) and DESIGN:115 (copied by PLAN:132) list the contents without the new items. One sentence in part 8.4 saying the block list adds to both, plus PLAN:139 naming the additions, closes it. |
| INV-005 | ACCEPT-NEW | note (second half only) | no | First half is wrong: a number inside the requirements' own reason (REQ:84) is not text taken from a pull request, and PLAN:53 and 61 order the copy. Second half: PLAN:43 says "HTML comments", PLAN:21 says "source comments"; the claim marker at REQ:24 sits in backticks and must stay. |
| INV-006 | ACCEPT-NEW | medium | no | A missing copy would print "FAILED open or read" and pass PLAN:192. PLAN:186 already orders a copy with one character changed at that path, so a faithful run gives the same result either way. |
| INV-007 | ACCEPT-NEW | medium | no | PLAN:184 updates "rules"; the sets at PLAN:166 are not rules and it forbids other edits. Fires only if the owner overrules point 1. The history at PLAN:156 is not affected: work open at T stays "wasted" under either answer to point 2. |
| INV-008 | ACCEPT-NEW | blocking (Decision), call it B3 | no | The "no route" half is weak (PLAN:187 gives one). But QA:311 judges every check on the end state, and PLAN:44 and 172 require the open line that PLAN:184 removes and PLAN:190 forbids. See below. |
| INV-009 | ACCEPT-FOLD | B2, fix scope (Task 7) | no | PLAN:151 builds histories from blocks 2 to 6. Trial input needs the same claim moment, claimer name and reader instructions as real input. |
| INV-010 | ACCEPT-NEW | medium | yes | REQ:159-166 never says which pull requests are the claim's own, and PLAN:132 lists no pull request author. A definition would be a new rule; the named person checks every "wasted" label and split (REQ:117). |
| INV-011 | ACCEPT-FOLD | B1, fix details | yes | Add it as part 8.8 and name it in PLAN:138, so no check is renumbered. DESIGN:125 describes only a full run; one sentence should say the early stop leaves the unrun fields out (REQ:292). |
| INV-012 | ACCEPT-NEW | note | yes | DESIGN:109 stores no per-reader reason. Nothing reads one: the result reports the final reason (REQ:254), and the "wasted" kind follows from the question number. |
| INV-013 | ACCEPT-NEW | medium | yes | REQ:85 allows several pull requests; DESIGN:109 holds one number. It moves only the "finished an already open pull request" mark, never whether a start is refused (REQ:242). |

## INV-001 in detail

It is true, and my card and both earlier rounds missed it. Question 1 turns on "deliver", which only REQ:159 defines as at least part of the issue. Question 5 turns on "a sign of work", defined only at REQ:168.
The evidence-before-T rule and the merge-conflict exception (REQ:170) are also outside the questions. plan.md holds all of them (PLAN:75), but the readers never see plan.md (REQ:117, DESIGN:30).
"The whole of section 3" is not the smallest fix, and it does harm. REQ:171-172 tell a reader which labels help or hurt the script under test, and REQ:174 points at an open decision.
The smallest fix: Block 7 holds the opening paragraph (REQ:159), Question 1 to Question 6, and the three rule bullets (REQ:168-170), taken from section 3 of plan.md. PLAN:139 names all three.
This widens the B2 fix and does not change the verdict, which was already FAIL.

## The new blocking finding under INV-008

PLAN:44 (Task 1) says the only open field in the whole file is the open line under point 4, and that five points carry a quoted answer. PLAN:172 (Task 7) says the same about the open line.
Task 8 replaces that line (PLAN:184) and its own check requires the file to have none (PLAN:190). So at the end state the three checks cannot all hold.
QA:311 makes the last review return "issues" when "a later change contradicts" a check, and QA:49 counts contradicting the check text as blocking. The package would then not be archived.
This rests on the rule text; I have not seen a run do it. A lenient reviewer could read the two checks as true only at the time of their task, but the rule does not tell it to.
Fix: word PLAN:44 and PLAN:172 as "point 4 holds the open line or, after Task 8, the recorded answer; no other field is open", and "at least five" quoted answers.

## Does the verdict change

The verdict stays FAIL, but the claim that fixing two things removes every blocking defect is wrong. I now see three blocking findings. B1: the result-file layout (design part 4.6) is missing. B2, widened: the fixed reader case file lacks the claim moment and its rule, the claimer's name, and the labelling rules of section 3 that sit outside the six questions, and the practice histories must use the same frame. B3: the two checks at PLAN:44 and PLAN:172 contradict the end state that Task 8 requires. Medium: the stale "point 4 is open" sentence, the two missing rows in the review's coverage table, and INV-002, INV-006, INV-007, INV-010 and INV-013. INV-005 (second half), INV-012 and the attribution wording (with INV-003) are notes.
