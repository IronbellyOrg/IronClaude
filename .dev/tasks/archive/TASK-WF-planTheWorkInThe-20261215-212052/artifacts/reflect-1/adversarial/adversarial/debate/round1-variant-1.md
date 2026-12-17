## Advocate: Variant 1 (reviewer 1, analyzer)

### Position Summary
V1 is the stronger card. Every blocking claim I rechecked against the real files holds, it alone flags the Task 6 half of the grep contradiction, the lane-id hardcode, the Task 5/6 ordering gap and the Task 12 baseline gap, and it grades the two defects that make the plan's final gate (Task 11) fail after a perfect run as CRITICAL. V2 beats V1 on one real point (the closed stories' swill-ib assignee, inside V2-F6) and I concede it below.

Verification note: I re-read check-workmap.py, check-handoff-regressions.py, split4.sh, by-owner-table.py, reassign-rows.tsv, plan-stories-live.tsv, open-issues-raw.json (with jq, read-only), epics.tsv, the 15 Dec snapshot folder listing, the plan and source.md. Anything I did not open is marked unverified.

### Steelman: Variant 2
The strongest case for V2 has four parts.

1. It reaches the same seven blocking defects with fewer words and the same verdict, so on the core of the review the two cards agree on facts (reassign-rows.tsv has 23 rows, 18 versus 17 Clay keys, the three-epic assert, check 2, the Task 8 grep). Nothing V2 says there is wrong.
2. V2-F6 contains a defect V1 missed. Task 3 refreshes the live assignee of every Task 2 key, including the closed #825 and #1163. I checked: `william-removal/evidence/issues/825.json` and `1163.json` (line 1) both show `"assignees":{"nodes":[{"login":"swill-ib"}]}` while `open-issues-raw.json` currently holds an empty assignee list for both (jq read). So a correct Task 3 writes swill-ib back into the file. That breaks the Task 3 grep and also the new check 11 of Task 8, which reports a swill-ib assignee as a failure. Narrowing the grep to assignee arrays, which is the obvious cure for V1-F3, does not fix it.
3. V2-F1 ties check 2 to a spec line (`source.md:17`, "closed ones included so counts stay whole"), which shows the closed stories cannot just be dropped. V1 says "the brief keeps" them but cites no spec line.
4. V2 tags each claim with the blocking criterion it relies on ("Blocking (Decision)", "Blocking (Missing)"), which the output style asks a reviewer to state, and it audits the Tier 1 coverage matrix, which its brief asked for (V2-F8 has no counterpart in V1, but the diff analysis notes V1's brief did not ask for that audit, so it is not a V1 miss).

### Key Strengths Claimed
1. **Check 2 is stated with the real size of the problem (V1-F1).** V1 quotes `check-workmap.py` lines 79-80 (`elif it["state"] != "OPEN":`) and says `plan-stories-live.tsv` has 28 CLOSED rows. I counted: 28 CLOSED, including line 109 (#825) and line 118 (#1163); the first rows show Ryan stories closed 8-14 Dec (for example #1078, #777). So check 2 would fail for 28 stories today, not only the two William ones V2 names. A fix that only exempts "retained" stories would still fail. Task 11 (plan line 152) needs `ALL PASS` and no task edits check 2.
2. **The final gate fails after a perfect run (V1-F1, V1-F2, graded CRITICAL).** Tasks 12, 13 and 14 all depend on Task 11, so these two defects stop four of the 14 tasks. V1-F2 quotes `assert len(epics) == 3` (check-handoff-regressions.py line 38) against plan line 140 (E1 and E2 files only, no E4 file) and plan line 153 (exit 0 required). No task edits that script.
3. **Task 6 grep contradiction (V1-F6, unique).** Task 6 requires adding swill-ib to the jq filter (split4.sh line 25) and also requires `grep -i 'william|swill'` to print only the header sentence. Line 25 and the comments at lines 27 and 31 (verified by grep) make that grep impossible as written. V2 only finds the Task 8 half.
4. **Exact author-field evidence (V1-F3).** V1 names both author hits (lines 10955 and 10989); I confirmed them (`"login": "swill-ib"` in two author blocks) and that only five issues (973, 961, 956, 927, 672) carry a swill-ib assignee, so Task 3's "seven issues" is wrong. V2 cites 10984-10990, which covers only the second author block.
5. **Coverage of non-blocking defects V2 lacks.** F8 (Task 5 acceptance needs Task 6 output; Task 2 owns only 24 keys), F9 (lane ids are assigned "in order of first appearance", `work-map.sh` lines 90 and 101, so `E2-L13` can shift; today `E2-L13` is the #991 lane, E2-clayphi.md line 59), F10 (the 15 Dec snapshot has no handoff `stories.json`; listing confirms only PLAN.md, three tsv files, evidence-1210, issues-live and reassign-rows.tsv), F7 (Task 1's list omits PROCESS.md and apply-log.md, which Task 13 diffs against snapshot copies).
6. **Grades follow the rule.** V1 keeps wrong labels on true statements (F11: script prints `ALL CHECKS PASS`, line 322; 16 William lines not 15, confirmed by count; E1 goal has zero William mentions, confirmed by awk) at MINOR, and keeps weaknesses nothing named rests on (F8, F9, F10) at MAJOR non-blocking.

### Weaknesses in Variant 2
1. **V2-F5 is graded blocking but the plan already covers it.** Task 9 (plan line 124) says: if the 15 Dec snapshot has no `iteration-4-files/stories.json`, read the one in `snapshots/before-handoff-rebuild-15dec/`, "created in Task 1 from `plan/work-map/iteration-4/stories.json`", and Task 1 copies with "the same relative paths". The missing file is real (the 15 Dec snapshot has no `iteration-4-files`), but the plan names the fallback and the path is derivable. Task 9's acceptance (plan lines 127-129) is a grep and an `ast.parse`; nothing named rests on the Origin column text. By the grading rule that is a real weakness nothing rests on: MAJOR, not blocking.
2. **V2-F7 stops at Task 8.** A fixer who follows V2's card repairs Task 8 and leaves Task 6's grep (plan line 93) unpassable: the jq filter must contain swill-ib (split4.sh line 25) and comments at lines 27 and 31 still say William.
3. **V2-F6 bundles two causes and cites one author block.** The range 10984-10990 does not include line 10955. The bundling hides that the live-assignee defect (a good find) is a separate cause with a separate fix.
4. **Inconsistent categories for the same shape of defect.** V2-F1 (an unedited validator check that rejects the planned state) is `missing-requirement`; V2-F4 (an unedited validator assert that rejects the planned state) is `unpassable-check`. Both are unpassable checks.
5. **Flat grading.** All seven blocking findings are MAJOR. V2 gives the high label to nothing, even though V2-F1 and V2-F4 stop Task 11 and everything after it, while V2-F3 is a wrong count an executor corrects in one line.
6. **Narrower coverage.** V2 has no finding for the Task 5/6 ordering (V1-F8), the lane-id hardcode (V1-F9), the Task 12 baseline gap (V1-F10), the Task 1 snapshot omissions (V1-F7), the wrong "seven issues" count, or any label error. V2-F8 is about the Tier 1 matrix, not the plan, by V2's own words ("the plan addresses these").
7. **Provenance doubt (unverified).** V2's header says haiku but its self-report says "OpenAI ChatGPT; exact model identifier unavailable". I cannot tell what ran; it is a mismatch in the one place that should show reviewer heterogeneity.

### Concessions
1. **V2 wins C-003.** V1-F3 misses that the closed #825 and #1163 still carry swill-ib live, so Task 3 as written puts swill-ib back into `open-issues-raw.json`. V1's implied cure (narrow the grep to assignee arrays) would still fail, and the new check 11 would fail at Task 11. This is the most valuable fact in V2 that V1 lacks, and the merged F3/F6 finding must include it. Under my own "final gate cannot be reached" test, this half arguably deserves the high label (see Grade Recommendations).
2. **V1-F7 is the weakest blocking grade.** Task 1's acceptance sentence says "Every file the later tasks change exists either in" one of the snapshots, so an executor who builds the loop from all tasks would catch PROCESS.md and apply-log.md. The enumerated list is still incomplete, and Task 13's own acceptance depends on snapshot copies of those two files that neither snapshot holds (the 15 Dec folder lists none). I keep it blocking at about 60 percent confidence; if the panel demotes one V1 finding, it should be this one.
3. **V1-F9 is a risk, not a proven fault.** I confirmed the numbering rule (`lid[r]=ep[n] "-L" (++nl[ep[n]])`, work-map.sh line 101), but I did not run the rebuild, so whether `E2-L13` moves is unverified. Non-blocking is the right grade.
4. **V1's findings block failed the reflect parser twice** (diff-analysis metadata). That is a format defect of the card, not of its content, but a merged card must parse.
5. **V1 never says which blocking criterion applies** (Decision, Missing, Safety). V2's labels do, which is a small traceability gain (S-003).
6. **CRITICAL has no written definition.** My argument for V1's CRITICAL grades rests on consequence (Task 11 and three later tasks cannot pass), not on a rule. V1's own boundary is soft: Task 3's grep also stops the chain at Task 3, yet V1 graded it MAJOR.
7. **V1-F11 bundles four label errors**; I checked three (ALL CHECKS PASS, 16 lines, E1 has zero William mentions). The `--body-file` claim is true (the command file lists `--body` only, line 8) but Task 14 already says "or `--body` with the text if the command takes no body file", so it is the weakest of the four.

### Shared Assumptions
- **A-001: ACCEPT.** `check-workmap.py` line 11 sets `LIVE = "--no-live" not in sys.argv`, and Task 11 (plan line 149) runs the script with no flag, so check 2 (lines 63-83) executes. The plan does mention the `--no-live` flag in Task 8 (plan line 118) as unchanged, but it never tells the executor to use it for Task 11, and doing so would drop the live check silently, which is itself a decision the plan would have to name.
- **A-002: QUALIFY.** For wrong quoted numbers and for searches that cannot print what the plan says (F2, F3, F4, F5, F6 of either card), a literal reading is correct and matches the grading rule ("a wrong number used in an acceptance check blocks"). It does not hold where the plan carries its own correction clause: Task 9's snapshot fallback (plan line 124) and Task 1's "every file the later tasks change" sentence (plan line 34). Those are weaker, and are the two findings I would not grade blocking with high confidence (V2-F5, V1-F7).
- **A-003: ACCEPT.** The grading rule defines blocking, MAJOR non-blocking and MINOR only; CRITICAL has no written definition, so each reviewer used its own boundary. Accepting this does not make X-001 and X-002 neutral: V1 used a consequence boundary (the final gate fails after a perfect run) on exactly two findings, and V2 used no boundary at all.

### Per-Point Positions
| Point | Superior | Confidence | Reason |
|---|---|---|---|
| S-001 | Equal | 60% | Both open with a verdict then one line per blocking defect; V1 names finding ids, V2 numbers its rows, and neither layout hides a finding. |
| S-002 | Equal | 55% | Each card bundles two things in one finding (V1-F6 joins Tasks 6 and 8; V2-F6 joins the author-field grep and the closed-story refresh), so neither bundling is cleaner. |
| S-003 | V2 | 55% | V2's "Blocking (Decision)" and "Blocking (Missing)" prefixes say which criterion applies, which V1's claims never do (though V2's F1 "Missing" tag is debatable). |
| S-004 | V1 | 55% | V1's self-report (a Claude gateway name) fits its header; V2's header says haiku while its self-report says "OpenAI ChatGPT", which is unverified provenance. |
| C-001 | V1 | 70% | V1 cites lines 79-80 and counts 28 CLOSED rows (I confirmed 28 in plan-stories-live.tsv), so it sizes the defect beyond the two William stories V2 names. |
| C-002 | V1 | 60% | Same facts and lines, but V1 quotes the assert (line 38), ties it to plan lines 140 and 153, and calls it by the right category, an unpassable check. |
| C-003 | V2 | 70% | V2-F6 finds that Task 3 writes swill-ib back for the closed #825 and #1163 (evidence files, line 1), which survives V1's grep-narrowing cure; V1's "five not seven" is real but smaller. |
| C-004 | Equal | 85% | Both state 23 rows, #376 and #1261 outside the 24, and #313, #825, #1163 absent, all confirmed in reassign-rows.tsv. |
| C-005 | Equal | 75% | Both say Task 2 lists 18 Clay keys and 13 stay after five moves; V2 adds that one of the 13 is closed, a small extra. |
| C-006 | V1 | 80% | V1 covers Task 6 (split4.sh line 25 jq filter, comments at 27 and 31, against plan line 93) and Task 8; V2 covers Task 8 only. |
| C-007 | V1 | 65% | V1 has two verified snapshot defects (F7 omitted files, F10 no handoff stories.json for the reviewer); V2-F5 is real but the plan's Task 9 fallback covers it, so V2 over-grades one defect. |
| C-008 | V1 | 85% | Only V1 reports the Task 5 acceptance that needs Task 6 output and the `E2-L13` hardcode (lane ids are per epic by first appearance, work-map.sh lines 90 and 101). |
| C-009 | V2 | 60% | Only V2 audits the Tier 1 coverage matrix, as its brief asked, though by V2's own words it is a review gap and not a plan defect. |
| X-001 | V1 | 60% | CRITICAL fits a defect that makes Task 11 and three dependent tasks fail after a perfect run; V2's MAJOR gives the high label to nothing. |
| X-002 | V1 | 60% | Same reasoning: the `len(epics) == 3` assert fails the Task 11 exit-0 requirement and no task edits it. |
| X-003 | V1 | 80% | V1 names both author blocks (lines 10955 and 10989, both confirmed); V2's range 10984-10990 covers only the second. |
| X-004 | V1 | 60% | "unpassable-check" describes check 2 correctly, and V2 itself uses that category for the same shape of defect in V2-F4. |
| X-005 | V1 | 65% | V1-F10 (reviewer baseline) is non-blocking and V2-F5 (Task 9 path) should not be blocking either; the two are different defects, but V1's grade matches the rule and V2's does not. |
| A-001 | Equal | 85% | Shared and correct: line 11 makes live mode the default and Task 11 passes no flag; neither card is favoured. |
| A-002 | Equal | 70% | Shared and mostly correct for numbers and impossible searches, with two exceptions where the plan has its own fallback text. |
| A-003 | Equal | 70% | Shared and correct that CRITICAL is undefined; it favours neither card by itself. |

### Grade Recommendations
All 19 findings (V1 F1-F11, V2 F1-F8) are covered in 13 rows. Blocking follows the grading rule; the severity label is information.

| Finding (V1 id / V2 id) | Severity | Blocking | One-line reason |
|---|---|---|---|
| V1-F1 / V2-F1 | CRITICAL | true | Check 2 rejects every non-OPEN story (28 CLOSED plan stories, including #825 and #1163), no task edits it, so Task 11 and Tasks 12-14 cannot pass. |
| V1-F2 / V2-F4 | CRITICAL | true | `assert len(epics) == 3` fails on the two-epic folder Task 10 requires, and Task 11 demands exit 0 with no task editing the script. |
| V1-F3 / V2-F6 | MAJOR | true | Task 3's `grep -c swill-ib` prints 2 or more (author fields at 10955 and 10989), and the refresh writes swill-ib back for closed #825 and #1163, which also fails the new check 11; keep both causes, and if the panel uses a "final gate unreachable" test for CRITICAL, raise the second cause to CRITICAL. |
| V1-F4 / V2-F2 | MAJOR | true | A wrong count and member list in an acceptance check: 23 rows, #376 and #1261 outside the 24, #313, #825 and #1163 absent. |
| V1-F5 / V2-F3 | MAJOR | true | Task 10's "17 Clay keys" contradicts Task 2's 18; 13 stay after the five moves. |
| V1-F6 / V2-F7 | MAJOR | true | Use V1's wider scope: Task 6 (jq filter line 25, comments 27 and 31) and Task 8 (check 10 must still name William) both have a grep that contradicts the edit. |
| V1-F7 | MAJOR | true | Task 1's list omits PROCESS.md, apply-log.md and the apply-xlink outputs that Task 13 diffs against snapshot copies; lowest confidence of the blocking set (about 60 percent). |
| V2-F5 | MAJOR | false | Task 9's named snapshot path does not exist, but the plan gives a fallback and nothing named rests on the Origin column. |
| V1-F8 | MAJOR | false | Task 5's acceptance needs Task 6's SPLIT-ALL output and owners for the 14 Later stories; an ordering gap an executor can sequence. |
| V1-F9 | MAJOR | false | `E2-L13` is hardcoded though lane ids follow first appearance; a fragility, shift not yet shown. |
| V1-F10 | MAJOR | false | Task 12's reviewer is given a snapshot folder with no handoff `stories.json`; the real baseline is the Task 1 snapshot. |
| V1-F11 | MINOR | false | Wrong labels on otherwise sound text (`ALL CHECKS PASS`, 16 William lines, E1 goal has none, `--body-file` absent but Task 14 has a fallback). |
| V2-F8 | MAJOR | false | The Tier 1 coverage matrix omits requirement-bearing spans; a review-instrument gap, the plan itself covers them. |
