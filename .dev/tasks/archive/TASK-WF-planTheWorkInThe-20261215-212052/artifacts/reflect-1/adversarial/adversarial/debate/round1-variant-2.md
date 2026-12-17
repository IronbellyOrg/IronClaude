## Advocate: Variant 2 (reviewer 2, qa)

### Position Summary
V2 is the stronger card on one defect that matters a great deal and that V1 missed: Task 3's live refresh writes `swill-ib` back into the closed stories 825 and 1163 (I checked this against the real files and a read-only `gh` call), which breaks Task 3's own zero check and the rewritten check 11. V2 also did the coverage-matrix audit it was briefed for. V1 is the broader and more precise card (it caught the Task 6 grep contradiction, the missing PROCESS.md and apply-log.md snapshots, and the true count of 28 closed stories), and I concede those; the best merged card keeps both sets of findings.

### Steelman: Variant 1
The strongest case for V1 is this. It reports 11 findings against V2's 8, with the same 7 blocking, so it finds more distinct defects at no loss of precision. Every one of its 7 blocking findings holds up when I check it against the real files. Its evidence is exact: it quotes the failing line of check 2 (`elif it["state"] != "OPEN":`), the assert in `check-handoff-regressions.py` (`assert len(epics) == 3`), and gives the exact author-field lines (10955 and 10989) that I confirmed in `open-issues-raw.json`. It gets the size of the check-2 problem right: `plan-stories-live.tsv` has 28 CLOSED rows (I counted: 4 Clay, 22 Ryan, 2 William), so check 2 already fails on 26 stories that have nothing to do with William, and the Tier 1 card's "27" was off by one.

V1 also found defects V2 missed, and each is real:
- Task 6 adds `swill-ib` to the jq filter of `split4.sh` (line 25, as V1 says), so the Task 6 grep `-i -E 'william|swill|WILLIAM_SHARE'` cannot print only the header sentence. The comments at lines 27 and 31 also name William.
- Task 1's snapshot list leaves out `PROCESS.md`, `apply-log.md` and the `apply-xlink.sh` outputs. I confirmed `snapshots/before-william-removal-15dec/` holds none of them, so Task 13's "diff against the snapshot copies" cannot run and rollback is incomplete.
- Task 5 is ordered before Task 6 but its check depends on Task 6's output.
- The lane id E2-L13 is hard-coded although `work-map.sh` numbers lanes by first appearance (the comment at `work-map.sh:90`).

V1 grades the two defects that make Task 11's headline gates unreachable (check 2, the three-epic assert) as CRITICAL and keeps ordering and lane-id issues non-blocking, which is a sensible shape. It also keeps a wrong banner name ("ALL CHECKS PASS" versus "ALL PASS") at MINOR, which follows the grading rule.

### Key Strengths Claimed
1. **V2-F6 (second half) is a verified blocking defect that V1 does not have.** Task 3 says to read the live assignee of "every key in Task 2" and write it into `open-issues-raw.json`. Task 2 includes the closed stories 825 and 1163. In the file today, both entries have an empty assignee list (`"assignees": []`, entries at lines 9401 and 11013 by URL). A read-only `gh issue view` I ran now returns `CLOSED swill-ib` for both (the evidence files `william-removal/evidence/issues/825.json` and `1163.json` say the same). So Task 3 writes `swill-ib` into two entries, which (a) breaks Task 3's own first check (`grep -c swill-ib` prints 0), (b) makes Task 3's second check ("the stored assignee equals the live read") and its first check impossible to hold together for these two issues, and (c) makes the rewritten check 11 fail on the two stories (`check-workmap.py:120-122` reports an assignee "outside the four", and Task 8 says a story still on `swill-ib` "is reported as a failure"). Task 11 requires check 11 to pass. V1-F3 only fixes the author-field grep and would leave this failure in place.
2. **V2 did the coverage-matrix audit it was asked to do (V2-F8), and the omissions are real.** The matrix in `reviewer-2.md` lines 16-32 has rows INF-001 to INF-015 only. Nothing in it covers note (a) of `source.md` line 1 (keep the commits 9b647e653, 44335ccd9 and c7b3d235b repairs, using `check-handoff-regressions.py`), "no `E4*` feature files" (`source.md:19`), "run `make` checks" (`source.md:21`), "never merge" (`source.md:21`), the writing rules (`source.md:24`), or the result-file contents list (`source.md:26`). V2 also checked that the plan covers each, and graded the finding MAJOR non-blocking, which follows the grading rule. V1's brief did not ask for this audit.
3. **V2 names the blocking clause in each claim** ("Blocking (Missing)", "Blocking (Decision)"). The session's output style says a blocking finding "must say which one" of Decision, Missing or Safety. V1's claims do not. V2 also cites the spec line that makes check 2 a plan contradiction (`source.md:17`, "closed ones included so counts stay whole"), which shows why the plan cannot simply drop the closed stories.
4. **V2 isolates the Task 8 contradiction in its own finding (V2-F7)**, so a reviser can repair one site with one edit. V1-F6 joins the Task 6 and Task 8 problems under one id.
5. **V2's facts are right where it is sure.** F1 through F4 and F6 match the real files (I verified the 23 rows of `reassign-rows.tsv` with 376 and 1261 in and 313, 825 and 1163 out; 18 Clay keys, so 13 remain; `assert len(epics) == 3` at `check-handoff-regressions.py:38`; the 28-row check-2 failure). It also scored its own weakest findings low (F7 at 0.50, F5 and F6 at 0.60), which is honest calibration.

### Weaknesses in Variant 1
1. **V1 misses the live-refresh defect (see Strength 1).** V1-F3 says the zero grep fails because of the two author fields and stops there. If the executor narrows the grep to assignee lists, as V1-F3 implies, Task 3 still writes `swill-ib` into the 825 and 1163 entries and check 11 still fails in Task 11. So V1's repair advice for its own F3 would not make the plan pass.
2. **V1's CRITICAL labels are not applied by any stated rule.** The grading rule in `reviewer-2.md:4` defines Blocking, MAJOR non-blocking and MINOR and says nothing about CRITICAL. V1 gives CRITICAL to F1 and F2 but MAJOR to F3 and F6, which carry the same category (`unpassable-check`) and the same blocking grade and also stop a mandated check from passing. Its claims also do not name which blocking clause (Decision, Missing, Safety) applies, which the output style requires.
3. **V1-F6 mixes two defects at two repair sites** (Task 6 `split4.sh` and Task 8 `check-workmap.py`) under one id. A reviser that repairs one finding per Edit has to split it first.
4. **V1-F3's "only 5 issues, not seven" adds nothing new.** The Tier 1 card already reported it (`reviewer-2.md:44`, finding F4, "5 issues (973, 961, 956, 927, 672; 7 was a line count)"). It is true (I confirmed those five), but it is a repeat, and the plan's acceptance check does not use the number.
5. **V1 reads acceptance checks literally in some places and by intent in others.** The plan says the check output "ends with ALL PASS"; the script prints "ALL CHECKS PASS" (`check-workmap.py:322`). V1 grades that MINOR (correct under the rule) while grading other literal-reading failures blocking, so its own handling shows A-002 needs a qualifier (see below).
6. **Process cost:** the diff analysis records that V1's findings block was rejected twice by the reflect parser (`diff-analysis.md` line 6). Its content is still usable, but the merge must rely on the card text, not the parsed block.
7. **V1 did not audit the coverage matrix**, so the six requirement-bearing spans in Strength 2 appear in no V1 finding. This is a brief difference, not V1's fault, but the merged card needs V2-F8 to cover it.

### Concessions
1. **V2 missed six defects V1 found** (U-001 to U-006): the Task 6 grep contradiction (verified: `split4.sh` line 25 must name `swill-ib`, lines 27 and 31 name William), the missing PROCESS.md and apply-log.md snapshots (verified: `before-william-removal-15dec/` holds only PLAN.md, the three TSV files, `evidence-1210` and `issues-live`), the Task 5 ordering, the hard-coded lane id, the baseline for the Task 12 reviewer, and the label errors. The snapshot gap is a real blocking defect and V2 has nothing on it.
2. **V2-F5 is over-graded.** The file `snapshots/before-william-removal-15dec/iteration-4-files/stories.json` does not exist (verified), but Task 9 says so itself ("if the 15 Dec snapshot has no `iteration-4-files/stories.json`, read the one in `snapshots/before-handoff-rebuild-15dec/`, created in Task 1 from `plan/work-map/iteration-4/stories.json`"). The fallback names the source file, and Task 1's same-relative-path rule puts the copy at `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json`. Task 10 also says a failing command is fixed at its cause. Nothing named rests on the exact path, so this is MAJOR non-blocking at most.
3. **V2-F1 undercounts and is mis-categorised.** It frames the problem as the two retained William stories; the real size is 28 closed stories, 26 of them not William's. Its category `missing-requirement` is inconsistent with V2's own F4, which has the same shape (a checker the plan does not edit) and is labelled `unpassable-check`. V1's category is the better one.
4. **V2-F6's citation range is partial.** `open-issues-raw.json:10984-10990` covers only the author line at 10989. The other author hit is at 10955, as V1 cites.
5. **V2-F7 is a real contradiction but resolvable.** The plan's check-10 text and its grep conflict if the code names William, but an allow-list ("owner not Ryan or Clay") satisfies both. It stays blocking because the plan text says "owner is Leandro or William" and the acceptance check says otherwise, but it is the weakest of the seven (V2 gave it 0.50).
6. **V2's self-report line** ("OpenAI ChatGPT; exact model identifier unavailable") does not match its header (`claude-haiku-5-5`). V1 has the same kind of mismatch (`claude-gw-tier1b` against `claude-sonnet-5-5`), so neither card's model identity can be relied on, but it is a defect in V2's record.
7. **V1 is more precise on blocking.** All 7 of V1's blocking findings hold; 6 of V2's 7 hold, with F5 over-graded.

### Shared Assumptions
- **A-001: ACCEPT.** `check-workmap.py:11` sets `LIVE = "--no-live" not in sys.argv`, and Task 11 gives the command with no flag (Task 8's check also says the `--no-live` flag stays unchanged). Check 2 therefore runs, and a read-only `gh issue view` now returns CLOSED for 825 and 1163 (and `plan-stories-live.tsv` has 28 CLOSED rows), so the failure is real, not an artefact of the cards' reading.
- **A-002: QUALIFY.** Reading quoted numbers and exact-output searches literally is right (the output style says a wrong number in an acceptance check blocks: the 17 keys, the 22 rows, the zero `grep -c`). Reading a program's banner literally is not: "ALL PASS" against the printed "ALL CHECKS PASS" is a wrong label on a true statement, MINOR under the rule (V1-F11 grades it so). My own V2-F5 also shows the limit: a path the plan itself covers with a fallback should not be read as a hard failure.
- **A-003: ACCEPT.** `reviewer-2.md:4` defines Blocking, MAJOR non-blocking and MINOR and gives CRITICAL no definition (the task message says CRITICAL "counts as the high label"). The `blocking` field is what decides pass or fail, so the merge should key on it and treat the CRITICAL versus MAJOR choice as a labelling question only; my suggested boundary is in the grade table.

### Per-Point Positions

| Point | Superior | Confidence | Reason |
|---|---|---|---|
| S-001 | Equal | 55% | Both layouts (bullets per defect in V1, numbered deviation summary in V2) carry the same verdict and counts; neither is clearer in a way that changes the merge. |
| S-002 | Equal | 55% | V1 bundles Task 6 and Task 8 sites in F6 while V2 bundles two root causes in F6, though V2 keeps the Task 8 defect alone as F7; each bundles once. |
| S-003 | V2 | 60% | V2's "Blocking (Missing)" and "Blocking (Decision)" prefixes name the clause the output style requires, while V1's claims do not say which clause applies. |
| S-004 | Equal | 55% | Both self-report lines contradict their header models (V2 "OpenAI ChatGPT" under haiku, V1 "claude-gw-tier1b" under sonnet); V1's parser rejections are a separate process cost. |
| C-001 | V1 | 60% | V1 quotes the failing line and shows 28 CLOSED rows (I counted 4 Clay, 22 Ryan, 2 William) with the right category; V2 adds the `source.md:17` link but frames it as two stories. |
| C-002 | Equal | 55% | Same fact and same lines (`check-handoff-regressions.py:37-38`, plan 140 and 153), both blocking, verified. |
| C-003 | V2 | 70% | V2-F6 finds that Task 3 writes live `swill-ib` into the 825 and 1163 entries (empty in the file, `swill-ib` on GitHub now), which fails Task 3 and check 11; V1 has only the author-field half plus a count Tier 1 already gave. |
| C-004 | Equal | 55% | Same facts in both, verified: 23 rows, 376 and 1261 in, 313, 825 and 1163 out. |
| C-005 | Equal | 55% | Same fact (18 Clay keys, 13 remain); V2 notes the closed story stays in the 13, which does not change the grade. |
| C-006 | V1 | 70% | V1 also catches Task 6 (the jq filter at `split4.sh:25` must name `swill-ib`, comments at 27 and 31 name William) while V2 covers only Task 8. |
| C-007 | V1 | 70% | V1-F7 is a verified blocking gap (no PROCESS.md or apply-log.md in the snapshot, Task 13 diffs against copies that do not exist); V2-F5 is a path wrinkle the plan covers with a fallback. |
| C-008 | V1 | 80% | V1 alone reports the Task 5 order problem and the hard-coded E2-L13 (`work-map.sh:90` numbers lanes by first appearance), both correctly non-blocking; V2 has nothing here. |
| C-009 | V2 | 80% | V2-F8 audits the matrix as briefed and the omissions are real (note (a) of `source.md:1`, E4 removal at 19, make checks and no merge at 21, writing rules at 24, result contents at 26); V1 was not asked. |
| X-001 | V1 | 55% | Check 2 spans 28 stories and needs an owner decision (relax the check or drop closed stories, which `source.md:17` forbids), so CRITICAL is defensible, though no rule defines it. |
| X-002 | V2 | 55% | The three-epic assert is a missing one-line edit of the same class as V1's own MAJOR F3 and F6, so MAJOR blocking is the consistent grade. |
| X-003 | V1 | 70% | V1 cites both author lines (10955 and 10989, verified); V2's range 10984-10990 covers only 10989. |
| X-004 | V1 | 60% | `unpassable-check` fits a check that cannot pass and matches how V2 itself labelled F4, F5 and F6; V2's `missing-requirement` for F1 is inconsistent. |
| X-005 | V1 | 60% | The missing `iteration-4-files/stories.json` is covered by Task 9's own fallback, so non-blocking is the right grade for V2-F5; V1-F10 is a different defect (Task 12 baseline) and non-blocking is also fair. |
| A-001 | Equal | 70% | Both cards assume a live run of check 2, which is true: `check-workmap.py:11` and Task 11 give no `--no-live`, and GitHub shows both stories CLOSED now. |
| A-002 | Equal | 60% | Literal reading is right for quoted numbers and exact greps, wrong for banner wording; both cards apply it, V1 grades the banner MINOR, V2 does not raise it. |
| A-003 | Equal | 65% | CRITICAL has no written definition (`reviewer-2.md:4`); both reached the same blocking verdicts, so the boundary changes labels only. |

### Grade Recommendations
Suggested CRITICAL versus MAJOR boundary (A-003): CRITICAL only when the plan cannot finish without an owner-level decision, not just a text or script edit. Only the check-2 defect meets that. Every other blocking defect is MAJOR. Blocking is decided by the grading rule, not by the label.

| Finding (V1 id / V2 id) | Severity | Blocking | One-line reason |
|---|---|---|---|
| V1-F1 / V2-F1 | CRITICAL | Yes | Check 2 fails every closed story (28 today, 26 not William's) and no task edits it, so Task 11's ALL PASS is unreachable while `source.md:17` keeps the closed stories; take V1's evidence and category with V2's spec link. |
| V1-F2 / V2-F4 | MAJOR | Yes | `check-handoff-regressions.py:38` asserts three epic files, the rebuilt folder has two, and no task edits it (Missing step). |
| V1-F3 and V2-F6 (first half) | MAJOR | Yes | `grep -c swill-ib open-issues-raw.json` cannot print 0 because the author fields at lines 10955 and 10989 must stay untouched. |
| V2-F6 (second half) | MAJOR | Yes | Task 3 writes the live `swill-ib` assignee into the 825 and 1163 entries, which breaks Task 3's own zero check and the rewritten check 11 (verified live). |
| V1-F4 / V2-F2 | MAJOR | Yes | `reassign-rows.tsv` has 23 rows, includes 376 and 1261 outside the 24, and omits 313, 825 and 1163, so Task 2's "22 open issues" check is wrong. |
| V1-F5 / V2-F3 | MAJOR | Yes | Task 10's "17 Clay keys" should be 18 (13 stay after the five moves), a wrong number in an acceptance check. |
| V1-F6 (Task 6 part) | MAJOR | Yes | Task 6 must add `swill-ib` to the jq filter (`split4.sh:25`) and comments at 27 and 31 name William, so its grep cannot print only the header sentence. |
| V1-F6 (Task 8 part) / V2-F7 | MAJOR | Yes | Task 8 wants check 10 to reject William by name but its grep allows William only in the new check and one comment (weakest blocking finding, resolvable by allow-list). |
| V1-F7 | MAJOR | Yes | Task 1 leaves PROCESS.md, apply-log.md and the apply-xlink outputs out of the snapshot, so Task 13's diff against snapshot copies cannot run and rollback is incomplete. |
| V2-F5 | MAJOR | No | The `iteration-4-files/stories.json` path does not exist, but Task 9 names a fallback built from Task 1's copy; downgrade from V2's blocking. |
| V1-F8 | MAJOR | No | Task 5 depends only on Task 2 but its check needs Task 6's output; later checks catch it. |
| V1-F9 | MAJOR | No | E2-L13 is hard-coded in Tasks 11 and 12 although lane ids follow first appearance; the brief names it, so the risk is only a shifted id. |
| V1-F10 | MAJOR | No | Task 12's reviewer is given a snapshot folder with no handoff stories.json; the real baseline is Task 1's copy. |
| V2-F8 | MAJOR | No | The Tier 1 matrix omits requirement-bearing spans (repair preservation, E4 file removal, make checks, no merge, writing rules, result contents); the plan covers them, so only the audit is incomplete. |
| V1-F3 (count part) | MINOR | No | Task 3 says swill-ib is on "seven issues"; the assignee lists show five (973, 961, 956, 927, 672), seven is the line count; no check uses the number. |
| V1-F11 | MINOR | No | Wrong labels on true text: the script prints "ALL CHECKS PASS", check-workmap.py has 16 William lines not 15, E1 goal names no William, `/sc:pr-submit` has `--body` but no `--body-file` (I verified only the banner; the other three are V1's claims, unverified by me). |
