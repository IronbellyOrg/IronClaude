# Recheck of the blocking finding

## In plain words

Background: My review (`refactor-plan-review.md`) found one blocking defect: Change 5 of `refactor-plan.md` said required designs beyond the proposal count are "listed as not debated", a rule round 2 withdrew. The chair corrected the plan. This file checks only that fix.
What each answer does: No answer needed. PASS lets the merge proceed; FAIL sends the plan back once more.
Risks: None new found. The ten medium findings and seven notes in the review are untouched and not rechecked.

## Result for finding 1

Fixed. Evidence, all in `.dev/brainstorms/20261222-brainstorm-holistic-reuse/run/adversarial/adversarial/refactor-plan.md`:

- (a) The "not debated" rule is gone everywhere. Searches for "not debated", "not-debated", "listed as", "beyond the", "extras" and "silently" find it nowhere as a rule. The only hits are the new sentence at line 71 (which names the old idea as withdrawn), "listed as a follow-up" at line 196 (about a dropped design at the merge, unrelated) and "silently resolved" at lines 211 and 281 (about disagreements, unrelated). Changes 6 (lines 74-78), 9, 19, 24 and the target layout contain no overflow wording that conflicts. Change 18 (line 168) still protects "the overflow pass", which agrees.
- (b) Line 71 now says: "with overflow sent to numbered extra passes. A required design beyond the proposal count gets a numbered extra debate pass (V3's extra pass, U-012; round 2 withdrew the earlier idea of only listing extra designs without an advocate, `round2-V1.md` response 6, `round2-V2.md` response 2), so every required design has an advocate." The late-alternative sentence (V3) follows. This is the required statement.
- (c) No new contradiction. R5 (`inputs/topic.md`: a named alternative "becomes a required design in the debate") is met. `round2-V1.md` line 16, response 6, takes "V3's extra debate pass (U-012)" and the new text cites it correctly. `round3-V1.md` INV-009 ("overflow sent to the extra pass") and the `round3-V3.md` INV-009 row ("overflow uses fresh numbered passes") match. The refuted "cap of 7" idea is not reintroduced. The Change 5 test (count of `required-design` instructions equals the smaller of designs and proposals, plus the overflow fixture) fits the rule: slots are capped by proposals, the rest go to extra passes. Risk Summary row 5 (line 262, "A required design is lost after a downgrade or a retry") does not mention the old rule and is consistent. The Review Status (line 284) records the correction and says the plan awaits this recheck; it still says editorial approval only.

## New blocking defects introduced by the fix

None. The edit is one replaced sentence in Change 5 plus a note in the Review Status; it changes no number, file, test or other change.

Verdict: PASS
