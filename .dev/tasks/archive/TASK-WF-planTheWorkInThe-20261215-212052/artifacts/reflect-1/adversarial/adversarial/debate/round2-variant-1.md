## Rebuttal: Variant 1

### Response to Criticisms
1. **V1 misses the live-refresh defect: conceded, no counter.** I verified it in Round 1 (evidence files `825.json` and `1163.json` show `swill-ib` assigned; `open-issues-raw.json` holds empty assignee lists for both). Narrowing the grep to assignee arrays, which is what V1-F3 implies, would not make the plan pass. The merged card needs this as its own blocking row (see the grade table). One small point against V2's write-up: it cites `check-workmap.py:120-122` for the "outside the four" failure; those lines are check 4's lane loop. The failure it means is at line 232, in check 11. The defect is real, the citation is wrong.
2. **V1's CRITICAL labels follow no stated rule: conceded in part, and I adopt V2's boundary.** My Round 1 boundary ("the final gate fails after a perfect run") does not separate F1 and F2 from F3 and F6, and I said so. V2's boundary ("CRITICAL only when the plan cannot finish without an owner-level decision, not just a text or script edit") is checkable, so I take it and apply it to both findings:
   - **V1-F1 stays CRITICAL.** The fix is a decision, not an edit. `source.md:17` says closed stories stay ("closed ones included so counts stay whole"), but `plan/excluded.tsv` already holds a closed-story precedent (row 895, "closed as completed on 27 Nov 11:10 Central (PR 907)") that took a closed story out of the plan. Check 2's own comment (lines 61-62) records an earlier owner ruling that shaped it. With 28 closed stories (I counted 22 Ryan, 4 Clay, 2 William of 129 rows), the choice is: exclude them, keep them and let check 2 accept CLOSED, or mark them done. Each choice changes the counts the result file must report and what the handoff tells an agent to start. That is an owner-level call.
   - **V1-F2 becomes MAJOR (I concede X-002).** `assert len(epics) == 3` has one correct fix, 3 becomes 2 (the assert's own message says "one epic per active owner", and two owners remain), plus the "three-epic" wording in the final print at line 50. That is a script edit with no decision in it, the same class as F3 and F6.
3. **V1-F6 joins two repair sites: conceded, split it.** The two sites (Task 6 `split4.sh`, Task 8 `check-workmap.py`) have different files and different fixes, so the merged card should carry them as two rows. I do not concede that V1 was wrong to find both: V2 has only the Task 8 half (V2-F7), so the Task 6 half is a real, verified addition (split4.sh line 25 must carry the swill-ib filter, lines 27 and 31 name William).
4. **"Only 5 issues, not seven" repeats the Tier 1 card: true, and it is MINOR.** I confirmed five assignee hits (973, 961, 956, 927, 672) and seven grep lines in all (5 assignees plus 2 author fields). Against the other card it is still a V1-only fact (V2 never states it), but no acceptance check uses the number, so it should not support a blocking grade. I move it to its own MINOR row and keep V1-F3 blocking only for the author-field grep.
5. **Literal reading versus intent: a consistent rule exists.** I read literally anything a task makes an executor test mechanically against a stated value: a `grep -c` result, a count compared with a file, a quoted key total. Those are the "quoted number" and "acceptance check" cases in the grading rule, and the output style says a wrong number in an acceptance check blocks. I do not read literally a name for a state the output shows unmistakably: the script's last line is `ALL CHECKS PASS` (line 322) and the brief's own text also says "prints ALL PASS", so the executor cannot be misled about what to look for. That is a label on a true statement, which the rule makes MINOR. I concede the line is a judgment, and the answer to A-002 stays QUALIFY.
6. **Parser failure, matrix audit, self-report mismatch.**
   - *Parser failure:* conceded, a card-format defect; the merge must use the card text, as the diff analysis already does.
   - *Matrix audit:* V1's brief (lines 1-12 and 164-177 read) tells it to audit the plan against the spec and the real files and to find "a required step that no task does"; it gives a coverage slice but I found no instruction to audit the matrix, and the remaining lines are unverified. V2 itself concludes the plan covers every omitted span, so V1 did not miss a plan defect by not auditing the matrix. V2-F8 is still a valid review-gap finding, and I keep C-009 with V2.
   - *Self-report mismatch (S-004):* conceded as Equal. Both cards have a header that disagrees with the self-report, and I have no evidence either way about what ran; the difference is a vendor name, with no effect on any finding.

**The three points left split in Round 1:**
- **S-004: moved to Equal** (point 6).
- **C-002: moved to Equal.** Same facts, same lines (`check-handoff-regressions.py:37-38`, plan lines 140 and 153). My Round 1 reason ("right category") was wrong: V2-F4 is also `unpassable-check`.
- **X-002: moved to V2** (point 2): MAJOR is the consistent grade under a decision-based boundary.

### Updated Assessment of Variant 2
V2 is better than I credited in Round 1 in two ways. Its live-refresh defect (V2-F6, second half) is a verified blocking finding, and its advocate's CRITICAL boundary is more principled than mine, so I follow it. V2's weaknesses stand: V2-F5 is over-graded (Task 9 names its own fallback, and V2's advocate concedes this), V2-F1 sizes the check-2 problem at two stories when 28 fail, its category for F1 (`missing-requirement`) differs from its category for F4, F5 and F6 (`unpassable-check`) for the same kind of defect, V2-F6 cites a range that holds only one of the two author fields, and V2 has no finding for the Task 6 grep, the snapshot omissions, the Task 5 ordering, the lane-id hardcode or the Task 12 baseline. Net: both cards are accurate on every blocking claim except V2-F5, and each has facts the other lacks. The merged card needs both.

### New Evidence
1. **Closed stories were handled by owner decision before.** `plan/excluded.tsv` row 895 reads "closed as completed on 27 Nov 11:10 Central (PR 907); found by the review of 27 Nov, B1". So the plan data already has a precedent for taking a closed story out, which is the opposite of `source.md:17` ("closed ones included"). That tension is why the check-2 defect needs an owner-level choice. Also, Task 4 of the plan cites only the 28 Nov Iteration 3 moves as the precedent for `plan/excluded.tsv`, not this closed-story row.
2. **Check 2's text shows its rules came from owner rulings.** `check-workmap.py` lines 61-62: "issues carried over from Iteration 3 on 4 Dec keep their release milestone (rel-7.0.0): the owner moved every open Iteration 3 issue into Iteration 4".
3. **Closed-story count by owner, recounted:** 28 CLOSED rows of 129 in `plan-stories-live.tsv`: Ryan 22, Clay 4, William 2 (matches V2's advocate).
4. **V2's category labels:** V2-F1 `missing-requirement`; V2-F4, F5 and F6 `unpassable-check` (from the card). Same defect shape in F1 and F4, two categories.
5. **Citation error in V2's Round 1:** the "outside the four" check 11 line is `check-workmap.py:232`, not 120-122 (those are check 4).
6. **The regression assert is a mechanical edit:** `check-handoff-regressions.py` line 38 `assert len(epics) == 3, "expected one epic per active owner"`, and line 50 prints "three-epic". Nothing else in the script depends on William.

### Shared Assumptions
- **A-001: ACCEPT.** `check-workmap.py` line 11 (`LIVE = "--no-live" not in sys.argv`) makes live mode the default, and Task 11 passes no flag. Using `--no-live` to get past check 2 would silently drop the gate, which is the owner-level choice described above.
- **A-002: QUALIFY.** Literal reading is right for quoted numbers and for searches that must print a stated value (the grading rule and the output style both say so). It is wrong where the plan names a state in words (`ALL PASS` against `ALL CHECKS PASS`) or carries its own fallback (Task 9, plan line 124; Task 1, plan line 34).
- **A-003: ACCEPT.** CRITICAL has no written definition. I now apply V2's advocate's boundary (owner-level decision, not a text or script edit), which gives CRITICAL to check 2 only.

### Updated Per-Point Positions
| Point | Superior | Confidence | Reason |
|---|---|---|---|
| S-001 | Equal | 60% | Both layouts carry the same verdict and one line per blocking defect; neither hides a finding. |
| S-002 | Equal | 55% | Each card bundles once (V1-F6 joins two repair sites, V2-F6 joins two causes); both should be split in the merge. |
| S-003 | V2 | 60% | V2's "Blocking (Decision)" and "Blocking (Missing)" prefixes name the clause the output style asks for; V1's claims do not. |
| S-004 | Equal | 60% | Both headers disagree with their self-reports, I have no evidence of what ran, and no finding depends on it. |
| C-001 | V1 | 70% | V1 cites the failing lines 79-80 and 28 CLOSED rows (recounted: Ryan 22, Clay 4, William 2) with the better category; V2 adds the `source.md:17` link but frames only two stories. |
| C-002 | Equal | 70% | Same facts, same lines, same category (`unpassable-check` in both); V1's only edge is quoting the assert. |
| C-003 | V2 | 75% | V2-F6 finds that Task 3 writes the live `swill-ib` assignee into the 825 and 1163 entries, which breaks Task 3's grep and the new check 11; V1 has the author-field half and a MINOR count. |
| C-004 | Equal | 85% | Same facts, all confirmed in reassign-rows.tsv: 23 rows, #376 and #1261 outside the 24, #313, #825 and #1163 absent. |
| C-005 | Equal | 75% | Same fact (18 Clay keys, 13 stay); V2 adds that a closed story is among the 13, which does not change the grade. |
| C-006 | V1 | 75% | V1 also finds the Task 6 contradiction (split4.sh line 25, comments at 27 and 31); V2 has only the Task 8 half, though V2 isolates that half cleanly as its own finding. |
| C-007 | V1 | 70% | V1-F7 is a verified gap (no PROCESS.md or apply-log.md in the 15 Dec snapshot) and V1-F10 a second; V2-F5 is covered by Task 9's own fallback, and V2's advocate concedes the over-grade. |
| C-008 | V1 | 85% | Only V1 reports the Task 5 ordering gap and the `E2-L13` hardcode (work-map.sh lines 90 and 101); both are non-blocking, as V1 graded them. |
| C-009 | V2 | 75% | V2-F8 audits the matrix as briefed and its omitted spans are real; V1's brief gave it a coverage slice and no audit instruction, and the plan covers every span anyway. |
| X-001 | V1 | 65% | Check 2 needs an owner-level choice (exclude, keep and relax, or mark done; `plan/excluded.tsv` row 895 versus `source.md:17`), so CRITICAL meets V2's own boundary. |
| X-002 | V2 | 60% | The three-epic assert has one correct fix (3 becomes 2) and needs no decision, so MAJOR is the consistent grade; I withdraw my Round 1 CRITICAL. |
| X-003 | V1 | 80% | V1 names both author blocks (10955 and 10989, both confirmed); V2's range 10984-10990 holds only the second. |
| X-004 | V1 | 65% | `unpassable-check` fits a check that cannot pass, and V2 uses that label for F4, F5 and F6 but not for F1. |
| X-005 | V1 | 60% | V2-F5 should be non-blocking (Task 9 names its fallback); V1-F10 is a different defect and non-blocking is fair, so V1's grade follows the rule and V2's does not. |
| A-001 | Equal | 85% | Shared and correct: live mode is the default and Task 11 passes no flag. |
| A-002 | Equal | 70% | Shared and mostly correct for numbers and exact searches; wrong for state names and for tasks that carry their own fallback. |
| A-003 | Equal | 70% | Shared and correct that CRITICAL is undefined; it favours neither card by itself. |

### Updated Grade Recommendations
Boundary used (V2's advocate's, adopted): CRITICAL only when the plan cannot finish without an owner-level decision. Blocking follows the grading rule; the label does not decide it. Rows are split where one finding joined two repair sites or two causes, so every finding of both cards appears.

| Finding (V1 id / V2 id) | Severity | Blocking | One-line reason |
|---|---|---|---|
| V1-F1 / V2-F1 | CRITICAL | true | Check 2 fails every closed story (28 of 129; 26 not William's), no task edits it, and the way out (exclude per `plan/excluded.tsv` row 895, keep and relax, or mark done) is an owner-level choice against `source.md:17`. |
| V1-F2 / V2-F4 | MAJOR | true | `assert len(epics) == 3` fails on the two-epic folder Task 10 requires; the fix is a script edit (3 becomes 2) that the plan never schedules. |
| V1-F3 / V2-F6 (author fields) | MAJOR | true | Task 3's `grep -c swill-ib` cannot print 0 because author fields at lines 10955 and 10989 must stay untouched. |
| V2-F6 (live refresh) | MAJOR | true | Task 3 writes the live swill-ib assignee into the closed #825 and #1163 entries, which fails Task 3's own zero check and the rewritten check 11. |
| V1-F3 (count part) | MINOR | false | Task 3 says swill-ib is on "seven issues"; assignee lists show five (973, 961, 956, 927, 672), and no check uses the number. |
| V1-F4 / V2-F2 | MAJOR | true | A wrong count and member list in an acceptance check: 23 rows, #376 and #1261 outside the 24, #313, #825 and #1163 absent. |
| V1-F5 / V2-F3 | MAJOR | true | Task 10's "17 Clay keys" contradicts Task 2's 18; 13 stay after the five moves. |
| V1-F6 (Task 6 part) | MAJOR | true | Task 6 must add swill-ib to the jq filter (`split4.sh` line 25) and lines 27 and 31 name William, so its grep cannot print only the header sentence. |
| V1-F6 (Task 8 part) / V2-F7 | MAJOR | true | Task 8 requires check 10 to reject William by name, but its grep allows William only in the new check and one comment; the weakest blocking finding, fixable with an allow-list. |
| V1-F7 | MAJOR | true | Task 1's list omits PROCESS.md, apply-log.md and the apply-xlink outputs that Task 13 diffs against snapshot copies; arguable, because Task 1's acceptance sentence says "every file the later tasks change". |
| V2-F5 | MAJOR | false | The `iteration-4-files/stories.json` path does not exist, but Task 9 names its fallback and nothing named rests on the Origin column. |
| V1-F8 | MAJOR | false | Task 5's acceptance needs Task 6's SPLIT-ALL output and the owners of the 14 Later stories; an ordering gap an executor can sequence. |
| V1-F9 | MAJOR | false | `E2-L13` is hardcoded though lane ids follow first appearance; the brief names it, and a shift is not yet shown. |
| V1-F10 | MAJOR | false | Task 12's reviewer is given a snapshot folder with no handoff `stories.json`; the real baseline is the Task 1 snapshot. |
| V1-F11 | MINOR | false | Wrong labels on true text: `ALL CHECKS PASS`, 16 William lines not 15, E1 goal has none; `--body-file` is absent but Task 14 has a fallback. |
| V2-F8 | MAJOR | false | The Tier 1 coverage matrix omits requirement-bearing spans; a review gap, the plan itself covers them. |
