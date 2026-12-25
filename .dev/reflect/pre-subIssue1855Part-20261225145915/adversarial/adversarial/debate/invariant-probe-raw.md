# Invariant probe: fault-finder findings on the emerging consensus (round 2.5)

Short names PLAN, SRC, SUB, REQ, DESIGN are the files named in `../diff-analysis.md`. B1 is the missing result-file layout; B2 is the missing claim moment in the reader case file.

## Category 6: sufficiency challenge

The claim "fixing B1 and B2 removes every blocking defect" is false if INV-001 is graded by the same test used for B2.

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: Once T and the claimer's name are added, the fixed reader case file is enough for the readers to label a claim.
STATUS: UNADDRESSED
SEVERITY: HIGH (correctness risk)
EVIDENCE: PLAN:132 gives the readers only "the six label questions of section 3". The rules needed to apply them sit outside the questions and are left out: what "Delivered" means (a merged pull request that did at least part of the issue, REQ:159), what counts as a sign of work and when to answer "no worker start seen" (REQ:168), the reasons allowed under "neither" (REQ:169), evidence dated at or before T for every "wasted" label, and that a small merge-conflict overlap is not waste (REQ:170). Readers have no tools and see one file (REQ:117, DESIGN:30). Without the "at least part" rule a partial delivery can be labelled wasted, which changes the labels the verdict rests on. The six practice histories test none of partial delivery, merge-conflict overlap or finishing an already open pull request (PLAN:153-158), so the trial cannot catch it. Fix: make Block 7 the whole of section 3 (REQ:159-172), not only the six questions.

ID: INV-002
CATEGORY: sufficiency_challenge
ASSUMPTION: The saved-record layouts, once part 4.6 is added, hold every value the pass lines need.
STATUS: UNADDRESSED
SEVERITY: MEDIUM (robustness risk)
EVIDENCE: The time per case includes one read of the list of open pull requests (REQ:243, DESIGN:183). No layout names a field for it: `read_seconds` lists issue, timeline, blockers and each cross-referenced pull request (DESIGN:82), and `live_read_seconds` is the file list read (DESIGN:105). The scorer may not read `raw/` (DESIGN:29). Pass line 4 (under 60 seconds) then has no defined source for part of its number. Inherited from the design; neither card saw it.

SUB checks 1, 3, 5, 6, 7 and the failing-first test: checked against PLAN tasks. The six histories match the question order (PLAN:153-158 against REQ:161-166); the fifteen case sets give the stated met or not met outcomes (PLAN:162-166 against PLAN:96, REQ:232-233); no further blocking gap found beyond B1, B2 and INV-001. SUB check 2 is INV-003. Hard limit (SRC:1): Tasks 1 to 7 need no owner answer (PLAN:24, PLAN:39, PLAN:80); holds.

ID: INV-003
CATEGORY: sufficiency_challenge
ASSUMPTION: All seven sub-issue acceptance checks can be met as written.
STATUS: UNADDRESSED
SEVERITY: LOW (style risk)
EVIDENCE: SUB:21 asks for "the owner's six answers". The plan records four as Decide's (the automated answering pipeline) and one as the coordinator's (PLAN:23). SRC:1 orders this, so it is not a plan defect, but a checker reading only SUB would fail the file, and the consensus does not tell the approver.

## Category 2: guard conditions

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: Adding T and the claimer's name to a block does not clash with the word-for-word copies.
STATUS: UNADDRESSED
SEVERITY: MEDIUM (robustness risk)
EVIDENCE: Task 3 copies part 2.6 word for word, which lists what the case file contains, with no T and no claimer (PLAN:74, PLAN:83, REQ:117). Task 6 copies design part 4.4, a second list without them (PLAN:132, DESIGN:115). A fix that only changes the block list leaves plan.md stating the contents three ways. The fix needs a named edit or a sentence saying the block list adds to both, and the acceptance check at PLAN:139 must name T and the claimer, or it passes without them.

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: The copy rules and the writing rules can all be obeyed together.
STATUS: UNADDRESSED
SEVERITY: LOW (style risk)
EVIDENCE: PLAN:26 says no text from a real pull request or claim and all examples use numbers from 9001, but part 2.4, copied word for word (PLAN:53), names pull request 1663, issue 1456 and a real branch (REQ:77, REQ:84, REQ:87). PLAN:21 says copy without HTML source comments, and the claim-moment definition contains the marker `<!-- sc:issue:claim -->` (REQ:24); a comment-stripping copy would delete the thing that defines T and still pass the check.

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: The failing-first hash check can only pass if the changed copy was really hashed.
STATUS: UNADDRESSED
SEVERITY: LOW (style risk)
EVIDENCE: PLAN:186 and PLAN:192 accept "FAILED" with a non-zero exit. If the copy is missing or at the wrong path, `sha256sum -c` prints "FAILED open or read" and exits non-zero, which satisfies the literal check without comparing anything. Requiring the line "<path>: FAILED" alone would close it.

## Category 1: state between tasks

ID: INV-007
CATEGORY: state_variables
ASSUMPTION: If the owner overrules one of Decide's answers, Task 8 keeps the whole plan consistent (both advocates used this to dismiss drift between copies of "one quarter").
STATUS: UNADDRESSED
SEVERITY: MEDIUM (robustness risk)
EVIDENCE: PLAN:184 changes the answer line and "every rule that rests on it". The made-up case sets and histories of section 10 are not rules, yet rest on the answers: 10 and 11 holds of 40 and 43 encode one quarter (PLAN:166), and the Question 4 history encodes point 2 (PLAN:156). Another number for point 1 (REQ:359) would be fingerprinted with wrong expected outcomes. No Task 8 check (PLAN:189-193) re-runs the Task 4 or Task 7 checks.

ID: INV-008
CATEGORY: state_variables
ASSUMPTION: Nothing needs to change in plan.md after the first fingerprint is written by the last task.
STATUS: UNADDRESSED
SEVERITY: LOW (style risk)
EVIDENCE: The managed final review runs after all tasks, to decide archiving, and judges every acceptance check on the current files (`~/.claude/skills/sc-implement-protocol/refs/qa.md:311`). A fault it finds in Tasks 1 to 7 can no longer be fixed in this package (PLAN:187), so the run ends blocked, or the fix becomes a formal plan change.

## Category 5: interaction effects

ID: INV-009
CATEGORY: interaction_effects
ASSUMPTION: The B2 fix touches only the real reader case file.
STATUS: UNADDRESSED
SEVERITY: MEDIUM (robustness risk)
EVIDENCE: The practice histories are "blocks 2 to 6 of part 8.4 ... with the claim moment T given" (PLAN:151, PLAN:169). Once the real file gets the claimer's name, the histories still lack it, so the trial input again differs from real input. Task 7 and its check need the same addition.

ID: INV-010
CATEGORY: interaction_effects
ASSUMPTION: With the claimer's name, a reader can tell which work is "this claim's own" (questions 1 and 5).
STATUS: UNADDRESSED
SEVERITY: MEDIUM (robustness risk)
EVIDENCE: No source defines "the claim's own work" for readers (REQ:159-166). The only definition in the files is the collector's presumed-good rule, a merged pull request from the `issue-<N>` branch created after T (REQ:123). The case file lists every related pull request (PLAN:132). Where one login claims from several sessions (not verified here), the name does not tell two claims apart. A one-line definition beside the questions would close it.

ID: INV-011
CATEGORY: interaction_effects
ASSUMPTION: The B1 fix (copy part 4.6 word for word) drops into section 8 without further change.
STATUS: UNADDRESSED
SEVERITY: LOW (style risk)
EVIDENCE: Parts 8.1 to 8.7 are taken and their numbers are pinned by the checks at PLAN:138-141, so the new part must be 8.8 or the checks must be renumbered. Part 4.6 also expects a manifest check before and after and both sides' answers (DESIGN:125), which do not exist when the early stop fires (REQ:292).

## Category 3: counts

ID: INV-012
CATEGORY: count_divergence
ASSUMPTION: The six answer-form fields match the saved label record.
STATUS: UNADDRESSED
SEVERITY: LOW (style risk)
EVIDENCE: The form has `kind` (PLAN:132); each reader object in `labels.jsonl` has no `kind` (DESIGN:109). For "wasted" it follows from the question number; for "neither" each reader's own reason is lost and only `final_reason` survives. The other counts (eight blocks, six histories, fifteen sets, eight constants, five pass lines, sections 0 to 10) agree; the Task 7 title "ten" is already in the consensus.

## Category 4: empty and single cases

ID: INV-013
CATEGORY: collection_boundaries
ASSUMPTION: A claim has at most one delivering pull request.
STATUS: UNADDRESSED
SEVERITY: LOW (style risk)
EVIDENCE: One issue can need several pull requests (REQ:85), but `delivering_pr` holds one number (REQ:117, DESIGN:109) and the scorer uses it to mark "finished an already open pull request" (REQ:242). Which one a reader records is not said. The other empty cases checked are covered: no assignment event falls back to the comment time (REQ:24, DESIGN:71), and a case with no related pull request answers `delivering_pr` `none` (PLAN:132).
