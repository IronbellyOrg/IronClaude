<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer-1-card) -->
<!-- Merge date: 2026-12-15T22:28:48Z -->

# Merged review card: pre-execution review of TASK-WF-planTheWorkInThe-20261215-212052

<!-- Source: Base (original, modified) -- Change #1: header block rebuilt for the merged layout -->

- merge_method: adversarial
- lens: reflect-pre
- base_variant: reviewer-1-card (Variant 1, sonnet class, analyzer)
- source_cards:
  - `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/reviewer-cards/reviewer-1-card.yaml` (reviewer 1, sonnet class, persona analyzer, calibrated confidence 0.71)
  - `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/reviewer-cards/reviewer-2-card.yaml` (reviewer 2, haiku class, persona qa, calibrated confidence 0.66)
- convergence_score: 1.0

## Verdict

<!-- Source: Base (original, modified) -- Change #18: verdict recounted for the 16 merged findings; Variant 2 sentence kept -->

FAIL. 9 blocking findings (1 CRITICAL: F1; 8 MAJOR: F2, F3, F4, F6, F7, F8, F9, F10), 5 MAJOR not blocking (F11 to F14, F16), 2 MINOR (F5, F15); 16 findings in all, the union of Variant 1's 11 and Variant 2's 8 with duplicates collapsed and two bundles split. These are pre-execution findings, not observed implementation regressions. Both input cards' verdicts were FAIL.

## Shared precondition: the owner's decision on closed stories

<!-- Source: invariant-probe.md INV-015; gate response (both advocates ACCEPT) -- Change #15, additive -->

The owner's answer on closed stories decides the repair of F1, F3, F4, F7 and the rewritten check 11 of Task 8. Two options were verified:

- (a) Exclude closed stories through `plan/excluded.tsv` (precedent: row 895). Checks 2 and 11 stop seeing them, but Task 3's whole-file grep still reads them, Task 10's Clay loop gives 12 keys and Ryan's epic loses #1163, Task 12's "no story dropped" item and the classes of Tasks 11 and 14 need a "closed story removed" class, and `source.md` line 17 is contradicted.
- (b) Keep them and relax check 2 to accept CLOSED. The two not-found GFxAI keys still fail check 2, and check 11 still fails for #672, #825 and #1163 unless Task 8 adds a closed-issue exception, since no GitHub write may clear their assignee.

A third option, "mark done", has no mechanism anyone found (unverified).

Also: `split4.sh:25` (after Task 6) ignores a swill-ib assignee while `check-workmap.py:232` (after Task 8) fails on it. No grade changes because of this section.

## Merged findings

### F1

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F1; Variant 2 (reviewer-2-card), Finding V2-F1 -> Target F1, Change #2, Disposition: merged-from-multiple, Decision basis: debate C-001, X-001, X-004; gate INV-009, INV-019 -->

- Severity: CRITICAL
- Blocking: true
- Blocking clause: Decision
- Category: unpassable-check
- Reason: CRITICAL and blocking: the plan cannot finish without an owner decision on closed stories (exclude as `.dev/research/release-planning-20261127/plan/excluded.tsv` row 895 once did, keep them and relax check 2, or mark them done), which `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/source.md` line 17 ("closed ones included") constrains; deciding it is necessary but not sufficient (check 5 fails on #869, check 11 on #672, #825, #1163, check 12 on the first run).
- Claim: Check 2 of check-workmap.py fails every story not OPEN on GitHub: it loops over all 208 stories and fails 34 today (28 closed in Iteration 4 incl. #825, #1163; 4 closed Later; 2 GFxAI not found). No task edits it, so Task 11's ALL PASS is unreachable.
- Sources: V1-F1, V2-F1; probe INV-009, INV-019
- Source calibration: V1 0.85, V2 0.75
- Refs: INF-001, INF-004, INF-007
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 152-152, quote "ends with ALL PASS"
  - spec, `.dev/research/release-planning-20261127/scripts/check-workmap.py` lines 74-83, quote `elif it["state"] != "OPEN":`
  - spec, `.dev/research/release-planning-20261127/william-removal/evidence/plan-stories-live.tsv` lines 109-118
  - spec, `.dev/research/release-planning-20261127/plan/SPLIT-ALL.tsv` lines 1-208
  - spec, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/source.md` lines 17-17, quote "closed ones included so counts stay whole"
  - Detail: the 34 failures are 28 closed Iteration 4 stories (#706, #725, #733, #734, #753, #757, #769, #770, #774, #777, #825, #839, #881, #1047, #1053, #1062, #1078, #1081, #1088, #1091, #1102, #1105, #1142, #1163, #1172, #1209, Coder #373 as key 10373, Coder #583 as key 10583) + 4 closed Later (#672, #1118, #1143, #1210) + 2 not found (GFxAI #79 and #80, keys 95079 and 95080; `gh issue view` answers "Could not resolve"). The base card's "28 CLOSED rows" stays true for `plan-stories-live.tsv`, which covers Iteration 4 only.

### F2

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F2; Variant 2 (reviewer-2-card), Finding V2-F4 -> Target F2, Change #3, Disposition: modified, Decision basis: debate X-002 (Variant 2 wins at 95%; Variant 1 advocate withdrew CRITICAL in Round 2) -->

- Severity: MAJOR
- Blocking: true
- Blocking clause: Missing
- Category: unpassable-check
- Reason: Blocking: an acceptance gate (Task 11, exit 0) fails after a correct rebuild and the required script edit is missing; MAJOR, not CRITICAL, because the fix is one mechanical edit with no decision.
- Claim: check-handoff-regressions.py line 38 asserts exactly 3 epic files; Task 10 requires the rebuilt folder to hold only E1 and E2, Task 11 requires exit 0, and no task edits the script (fix: 3 becomes 2, plus the "three-epic" message at line 50).
- Sources: V1-F2, V2-F4
- Source calibration: V1 0.85, V2 0.75
- Refs: (none)
- Evidence:
  - spec, `.dev/research/release-planning-20261127/scripts/check-handoff-regressions.py` lines 37-38, quote `assert len(epics) == 3, "expected one epic per active owner"`
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 140-140, quote "holds `E1-ironbelly.md` and `E2-clayphi.md` and no E4 file"
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 153-153

### F3

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F3 (author-field part); Variant 2 (reviewer-2-card), Finding V2-F6 (first half) -> Target F3, Change #4, Disposition: merged-from-multiple, Decision basis: debate X-003 (lines 10955 and 10989 kept, Variant 1 wins at 95%); gate INV-018 -->

- Severity: MAJOR
- Blocking: true
- Blocking clause: Decision
- Category: unpassable-check
- Reason: Blocking: an acceptance check written with an exact value cannot print that value.
- Claim: Task 3's "grep -c swill-ib open-issues-raw.json prints 0" cannot pass: author fields of #1162 and #1163 (lines 10955, 10989) hold swill-ib and must stay byte for byte. Narrowing the grep to assignee arrays is not enough on its own (see F4); repair F3 and F4 together.
- Sources: V1-F3 (author-field part), V2-F6 (first half); probe INV-018
- Source calibration: V1 0.85, V2 0.60
- Refs: INF-004, INF-007
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 59-59, quote "`grep -c swill-ib open-issues-raw.json` prints 0"
  - spec, `.dev/research/release-planning-20261127/open-issues-raw.json` lines 10955-10955, quote `"login": "swill-ib",`
  - spec, `.dev/research/release-planning-20261127/open-issues-raw.json` lines 10989-10989
  - Detail: F3 and F4 must be repaired together with one rule: either Task 3's zero check covers open issues only, or closed issues' assignee lists are cleared by hand and Task 3's second bullet says so (see F4).

### F4

<!-- Source: Variant 2 (reviewer-2-card), Finding V2-F6 (second half) -> Target F4, Change #5, Disposition: modified, Decision basis: debate C-003 (Variant 2 wins at 95%; Variant 1 advocate conceded); gate INV-001, INV-018 (closed set widened to #672, #825, #1163) -->

- Severity: MAJOR
- Blocking: true
- Blocking clause: Decision
- Category: unpassable-check
- Reason: Blocking: Task 3's two acceptance bullets contradict for three closed issues, and the rewritten check 11 fails at Task 11; the repair depends on the F1 decision.
- Claim: Task 3 writes the live assignees of every raw issue listing swill-ib and every Task 2 key; closed #672, #825 and #1163 are still swill-ib live, so "stored equals live" writes swill-ib back, failing Task 3's zero check and the rewritten check 11. Skipping them leaves #672's stale entry.
- Sources: V2-F6 (second half); probe INV-001, INV-018
- Source calibration: V2 0.60
- Refs: INF-004, INF-007
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 56-56
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 59-60
  - spec, `.dev/research/release-planning-20261127/william-removal/evidence/issues/825.json` lines 1-1
  - spec, `.dev/research/release-planning-20261127/william-removal/evidence/issues/1163.json` lines 1-1
  - spec, `.dev/research/release-planning-20261127/scripts/check-workmap.py` lines 230-232
  - Detail: F3 and F4 must be repaired together with one rule: either Task 3's zero check covers open issues only, or closed issues' assignee lists are cleared by hand and Task 3's second bullet says so. Variant 2's citation of `check-workmap.py:120-122` (made only in its advocate's Round 1 statement, not in the card) is not carried; the right lines are 230-232.

### F5

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F3 (count part) -> Target F5, Change #4, Disposition: modified, Decision basis: both advocates' Round 2 tables split the count part into a MINOR row -->

- Severity: MINOR
- Blocking: false
- Category: other
- Reason: MINOR: a wrong number on a true statement; no check rests on it.
- Claim: Task 3 says swill-ib is the assignee on seven issues; open-issues-raw.json lists it as assignee on five (973, 961, 956, 927, 672). Seven is the line count including two author fields. No check uses the number.
- Sources: V1-F3 (count part)
- Source calibration: V1 0.85 (whole V1-F3)
- Refs: (none)
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 56-56, quote "still shows swill-ib as assignee on seven issues"

### F6

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F4; Variant 2 (reviewer-2-card), Finding V2-F2 -> Target F6, Change #6, Disposition: merged-from-multiple, Decision basis: debate C-004 (tie at 95%, same verified facts) -->

- Severity: MAJOR
- Blocking: true
- Blocking clause: Decision
- Category: contradiction
- Reason: Blocking: a quoted count and member list in an acceptance check are wrong.
- Claim: Task 2 says reassign-rows.tsv lists 22 open issues and differs from the plan only at #313. The file has 23 rows, lists #376 and #1261, which are not among the 24 William stories, and lacks #313, #825 and #1163, so the agreement check is mis-specified.
- Sources: V1-F4, V2-F2
- Source calibration: V1 0.65, V2 0.75
- Refs: INF-001
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 50-50, quote "for the 22 open issues it lists"
  - spec, `.dev/research/release-planning-20261127/william-removal/reassign-rows.tsv` lines 1-23

### F7

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F5; Variant 2 (reviewer-2-card), Finding V2-F3 -> Target F7, Change #7, Disposition: merged-from-multiple, Decision basis: debate C-005 (tie at 90%); gate INV-022 -->

- Severity: MAJOR
- Blocking: true
- Blocking clause: Decision
- Category: contradiction
- Reason: Blocking: a quoted number in an acceptance loop is wrong.
- Claim: Task 10's loop over "the 17 Clay keys of Task 2 that stay in Iteration 4, minus the five moved ones" is wrong: Task 2 lists 18 Clay keys and the five are among them, so 13 stay (12 if closed stories are excluded under F1).
- Sources: V1-F5, V2-F3; probe INV-022
- Source calibration: V1 0.75, V2 0.70
- Refs: INF-001, INF-006, INF-010
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 143-143, quote "the 17 Clay keys of Task 2"
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 44-44, quote "(18 rows)"
  - Detail: corrected loop text, carried by both advocates' gate responses: "the 18 Clay keys minus the five moved ones". A closed story is among the 13 that stay (Variant 2's addition).

### F8

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F6 (Task 6 part) -> Target F8, Change #8, Disposition: modified, Decision basis: debate C-006 (Variant 1 wins at 95%; both advocates split the two repair sites); gate INV-023 (line 12 dropped, lines 25, 27, 31 kept) -->

- Severity: MAJOR
- Blocking: true
- Blocking clause: Decision
- Category: unpassable-check
- Reason: Blocking: the acceptance grep cannot pass after the task's own required edit.
- Claim: Task 6's acceptance requires grep -i 'william|swill|WILLIAM_SHARE' on split4.sh to print only the header sentence, but Task 6 itself adds swill-ib to the jq filter (line 25), and comments at lines 27 and 31 name William and are outside its edit list.
- Sources: V1-F6 (Task 6 part); probe INV-023
- Source calibration: V1 0.70 (whole V1-F6)
- Refs: INF-003
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 90-90
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 93-93
  - spec, `.dev/research/release-planning-20261127/scripts/split4.sh` lines 25-31

### F9

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F6 (Task 8 part); Variant 2 (reviewer-2-card), Finding V2-F7 -> Target F9, Change #8, Disposition: merged-from-multiple, Decision basis: debate C-006; gate INV-023 (the allow-list must name check 10's line) -->

- Severity: MAJOR
- Blocking: true
- Blocking clause: Decision
- Category: contradiction
- Reason: Blocking: the acceptance grep contradicts the behaviour the task requires; fixable with an allow-list that names check 10's line.
- Claim: Task 8 tells check 10 to fail any story owned by Leandro or William, so the code must name William, but its acceptance grep allows William only in the new search check and one comment. The allow-list must also name check 10's line.
- Sources: V1-F6 (Task 8 part), V2-F7; probe INV-023
- Source calibration: V1 0.70 (whole V1-F6), V2 0.50
- Refs: INF-004
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 113-113
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 116-116

### F10

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F7 -> Target F10, Change #9, Disposition: modified, Decision basis: debate C-007 (Variant 1 wins at 90%; citation line 292 corrected to 294 by orchestrator check); gate INV-021, INV-003 -->

- Severity: MAJOR
- Blocking: true
- Blocking clause: Missing
- Category: missing-requirement
- Reason: Blocking, lowest confidence of the blocking set (about 60 percent): Task 13's acceptance diff needs snapshot copies no step creates; Task 1's acceptance sentence ("every file the later tasks change") softens but does not cure the body list.
- Claim: Task 1's snapshot list omits PROCESS.md and apply-log.md, which Task 13 diffs against "the snapshot copies" that neither snapshot holds, plus files the rebuild rewrites (apply-xlink.sh outputs, plan/min50/ generated files), so rollback is incomplete.
- Sources: V1-F7; probe INV-021, INV-003
- Source calibration: V1 0.70
- Refs: INF-009
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 30-34
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 180-180, quote "`diff` against the snapshot copies shows only appended lines"
  - spec, `.dev/research/release-planning-20261127/scripts/check-workmap.py` lines 294-294
  - Detail: the omitted files are `PROCESS.md`, `apply-log.md`, `plan/DEPENDENCIES.md`, `overlap/OVERLAP-REPORT.md`, `overlap/pairs.tsv`, `plan/xlink-same-owner.tsv`, `plan/xlink-adjustments.tsv`, `plan/min50/SPLIT-S.tsv`, `plan/min50/late-additions.tsv`, `plan/min50/row-notes.tsv`. The folder `snapshots/before-william-removal-15dec/` is flat (PLAN.md, three tsv files, reassign-rows.tsv, evidence-1210/, issues-live/), with no `plan/` folder and no `open-issues-raw.json`. The base card cited `check-workmap.py` line 292; the line that runs `apply-xlink.sh` is 294 (orchestrator check).

### F11

<!-- Source: Variant 2 (reviewer-2-card), Finding V2-F5 -> Target F11, Change #10, Disposition: modified, Decision basis: debate X-005 (Variant 1's non-blocking reading wins at 95%; Variant 2 advocate conceded the over-grade); gate INV-016, INV-003 -->

- Severity: MAJOR
- Blocking: false
- Category: other
- Reason: Not blocking: the first-choice path is wrong, but Task 9 names a fallback and nothing named rests on the Origin column.
- Claim: Task 9 points by-owner-table.py at snapshots/before-william-removal-15dec/iteration-4-files/stories.json, which does not exist (the snapshot is flat) and whose path would fail Task 9's own grep. Read only the Task 1 copy. Non-blocking: the fallback is named.
- Sources: V2-F5; probe INV-016, INV-003
- Source calibration: V2 0.60
- Refs: INF-005, INF-006
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 124-124
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 127-127
  - spec, `.dev/research/release-planning-20261127/scripts/by-owner-table.py` lines 12-14

### F12

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F8 -> Target F12, Change #11, Disposition: modified, Decision basis: debate C-008 (Variant 1 wins at 95%; MAJOR non-blocking confirmed by both advocates); gate INV-017 -->

- Severity: MAJOR
- Blocking: false
- Category: other
- Reason: Not blocking: an ordering gap an executor can sequence; nothing named rests on it.
- Claim: Task 5 depends only on Task 2, but its acceptance checks names against plan/SPLIT-ALL.tsv after Task 6, and the 14 Later William stories get their owner only in Task 6. Adding "Depends on: Task 6" fixes it with no cycle.
- Sources: V1-F8; probe INV-017
- Source calibration: V1 0.65
- Refs: INF-002
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 75-81

### F13

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F9 -> Target F13, Change #11, Disposition: modified, Decision basis: debate C-008; gate INV-013 (claim reworded: the hedge "may shift" replaced by the mechanism and "the id can change", rubric criterion CLR-1) -->

- Severity: MAJOR
- Blocking: false
- Category: other
- Reason: Not blocking: a fragile identifier; a shift is likely but not shown.
- Claim: Tasks 11 and 12 hardcode lane id E2-L13 for the #991 lane, but work-map.sh numbers lanes per epic by first appearance and Clay's epic gains 13 stories and loses 2, so the id can change. Locate the lane that holds #991 instead.
- Sources: V1-F9; probe INV-013
- Source calibration: V1 0.55
- Refs: INF-011
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 155-155
  - spec, `.dev/research/release-planning-20261127/scripts/work-map.sh` lines 90-90, quote "Lane ids per epic, in order of first appearance."

### F14

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F10 -> Target F14, Change #11, Disposition: modified, Decision basis: debate C-008 (Variant 1 wins at 95%; MAJOR non-blocking confirmed by both advocates) -->

- Severity: MAJOR
- Blocking: false
- Category: other
- Reason: Not blocking: the reviewer can be pointed at the right snapshot without changing any decision or check.
- Claim: Task 12 gives the reviewer snapshots/before-william-removal-15dec/ to check that no story lost its owner, but that folder holds no handoff stories.json. The real baseline is the Task 1 snapshot, which the reviewer is not given.
- Sources: V1-F10
- Source calibration: V1 0.65
- Refs: INF-011
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 164-164

### F15

<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F11 -> Target F15, Change #12, Disposition: modified, Decision basis: both advocates' gate-response tables add "(15 with a capital W)"; gate INV-010 -->

- Severity: MINOR
- Blocking: false
- Category: other
- Reason: MINOR: wrong labels on true statements.
- Claim: Wrong labels on sound text: the script prints "ALL CHECKS PASS", not "ALL PASS"; check-workmap.py has 16 lines matching grep -i william (15 with a capital W); the E1 goal names no William; /sc:pr-submit takes --body, not --body-file.
- Sources: V1-F11; probe INV-010
- Source calibration: V1 0.65
- Refs: (none)
- Evidence:
  - spec, `.dev/research/release-planning-20261127/scripts/check-workmap.py` lines 322-322
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` lines 77-77

### F16

<!-- Source: Variant 2 (reviewer-2-card), Finding V2-F8 -> Target F16, Change #13, Disposition: modified, Decision basis: debate C-009 (Variant 2 wins at 90%; the claim prefix "Medium:" is not carried, the grade lives in the severity and blocking fields) -->

- Severity: MAJOR
- Blocking: false
- Category: other
- Reason: Not blocking: a gap in the review's coverage audit, not in the plan.
- Claim: The Tier 1 coverage matrix says "Unmapped: none" but has no row for repair preservation, E4 file removal, make checks, never merge, the writing rules or the result-file contents (source.md lines 1, 19, 21, 24, 26). The plan covers them; the audit is incomplete.
- Sources: V2-F8
- Source calibration: V2 0.55
- Refs: (none)
- Evidence:
  - plan, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/reviewer-briefs/reviewer-2.md` lines 14-34, quote "Unmapped: none"
  - spec, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/source.md` lines 1-1
  - spec, `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/source.md` lines 19-26

## Where the two cards graded differently

<!-- Source: Change #16 (additive), from debate-transcript.md scoring matrix -->

| Finding | Variant 1 grade | Variant 2 grade | Merged grade | Which card was right and why |
|---|---|---|---|---|
| F1 severity | CRITICAL | MAJOR | CRITICAL | Variant 1 right: the repair needs an owner decision on closed stories (boundary adopted by both advocates: CRITICAL only when the plan cannot finish without an owner-level decision). |
| F1 category | unpassable-check | missing-requirement | unpassable-check | Variant 1 right: an unedited validator rejects the planned state, the shape Variant 2 itself labels unpassable-check in its F4. |
| F1 size | 28 closed stories | the two retained William stories | 34 of 208 | Neither card complete: 28 is the Iteration 4 count of `plan-stories-live.tsv`; check 2 loops over all 208 stories. |
| F2 severity | CRITICAL | MAJOR | MAJOR | Variant 2 right: one mechanical fix (3 becomes 2), no decision; Variant 1's advocate withdrew CRITICAL. |
| F3 citation | lines 10955 and 10989 | lines 10984-10990 | lines 10955 and 10989 | Variant 1 right: two author fields hold swill-ib; Variant 2's range holds only the second. |
| F3 and F4 bundling | one cause | two causes in one finding | two findings repaired together | Variant 2 right on substance (the live refresh is a real second cause Variant 1 missed); split because the causes have different mechanisms. |
| F8 and F9 scope | Tasks 6 and 8 | Task 8 only | two findings | Variant 1 right on coverage (the Task 6 grep also fails); split because the repair sites differ. |
| F11 blocking | no such finding (its analogous V1-F10 is non-blocking) | blocking | non-blocking | Variant 1's grading right: Task 9 names its fallback and nothing named rests on the Origin column; Variant 2's advocate conceded. |

## Defects found only by the invariant probe (not in either card)

<!-- Source: Change #17 (additive), from invariant-probe.md and both gate responses -->

These defects are not findings of either reviewer card and are not in the findings-v2 block. They are listed so the caller can decide whether to act on them.

| Probe id | Severity | Blocking | Claim | Advocates |
|---|---|---|---|---|
| INV-005 | MAJOR | not blocking | `plan/work-map/start-waits.tsv` line 2 still holds #869, so check 5 (`check-workmap.py:130-132`) fails once #869 is Later; no task edits the file; a one-row delete under Task 11's repair clause. | Both advocates: MAJOR not blocking. |
| INV-007 | MAJOR | not blocking (split) | `/sc:pr-submit --monitor 3` replies to and resolves review comments and may push fixes, while Task 14's acceptance (plan line 193) says the only `gh` writes are the push and the creation and the Constraints (plan line 20) ban comments. Recorded as not blocking because the brief (`.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/source.md` line 21) itself orders `--monitor 3`; the fix is a wording change to plan lines 20 and 193. | V1 advocate: not blocking (the spec orders monitor 3, so the action is inside the brief's declared scope). V2 advocate: blocking at about 50 percent (a literal acceptance bullet cannot hold). |
| INV-012 | MAJOR | not blocking | Rebuilt pages carry a build stamp (`epic-files4.py:19`, the templates' line 3, `work-map.sh:140`), so stamp-only differences fit none of the five classes of Tasks 11 and 14; a sixth class is needed. | Both advocates: MAJOR not blocking. |
| INV-002 | MAJOR | not blocking | The relative `./artifacts/` paths are not anchored to the package folder (scripts run from the planning folder, Task 14 from the worktree root), so evidence logs may land where `git add .dev/tasks` does not stage them. | V2 advocate: new row. V1 advocate: a note or a MAJOR non-blocking row. |
| INV-006, INV-008, INV-014 | MINOR | not blocking | Stale #869 sequencing lines in the `mapinputs.sh` heredoc (`cross-notes.tsv`); a word count that would fail the intended README sentence (it names William twice); xlink sentences where a mechanical rename gives no single correct owner (`XLINK-21.md:524`, `XLINK-22.md:52, 60`). | V2 advocate: one MINOR row. V1 advocate: wording only. |

## What was not verified

<!-- Source: Change #18 (new section) -->

- The 34-failure replay of check 2 used the session's `gh` login (the executor's login may see a different set).
- Checks 1, 3, 4, 6 to 10 and 13 to 20 were read, not run, because they need the rebuilt files.
- Whether lane id E2-L13 actually changes needs the rebuild.
- A "mark done" mechanism for closed stories was not found, and `epic-files4.py` was not read in full for one.
- Neither card's model identity can be confirmed: Variant 1 header `claude-sonnet-5-5` against self-report `claude-gw-tier1b`; Variant 2 header `claude-haiku-5-5` against self-report "OpenAI ChatGPT".
- Variant 1's findings block failed the reflect parser twice, so its content was taken from the card text.
- Byte-for-byte equality of the two handoff copies was checked by the probe today (`diff -rq` printed nothing) but can change before the run.

## Findings block

<!-- Source: Change #18 (new section); values from the refactor-plan Merged Finding Specification -->

```findings-v2
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Check 2 of check-workmap.py fails every story not OPEN on GitHub: it loops over all 208 stories and fails 34 today (28 closed in Iteration 4 incl. #825, #1163; 4 closed Later; 2 GFxAI not found). No task edits it, so Task 11's ALL PASS is unreachable.","refs":["INF-001","INF-004","INF-007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":152,"line_end":152,"quote":"ends with ALL PASS"},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/check-workmap.py","line_start":74,"line_end":83,"quote":"elif it[\"state\"] != \"OPEN\":"},{"role":"spec","path":".dev/research/release-planning-20261127/william-removal/evidence/plan-stories-live.tsv","line_start":109,"line_end":118},{"role":"spec","path":".dev/research/release-planning-20261127/plan/SPLIT-ALL.tsv","line_start":1,"line_end":208},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/source.md","line_start":17,"line_end":17,"quote":"closed ones included so counts stay whole"}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"check-handoff-regressions.py line 38 asserts exactly 3 epic files; Task 10 requires the rebuilt folder to hold only E1 and E2, Task 11 requires exit 0, and no task edits the script (fix: 3 becomes 2, plus the \"three-epic\" message at line 50).","refs":[],"citations":[{"role":"spec","path":".dev/research/release-planning-20261127/scripts/check-handoff-regressions.py","line_start":37,"line_end":38,"quote":"assert len(epics) == 3, \"expected one epic per active owner\""},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":140,"line_end":140,"quote":"holds `E1-ironbelly.md` and `E2-clayphi.md` and no E4 file"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":153,"line_end":153}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3's \"grep -c swill-ib open-issues-raw.json prints 0\" cannot pass: author fields of #1162 and #1163 (lines 10955, 10989) hold swill-ib and must stay byte for byte. Narrowing the grep to assignee arrays is not enough on its own (see F4); repair F3 and F4 together.","refs":["INF-004","INF-007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":59,"line_end":59,"quote":"`grep -c swill-ib open-issues-raw.json` prints 0"},{"role":"spec","path":".dev/research/release-planning-20261127/open-issues-raw.json","line_start":10955,"line_end":10955,"quote":"\"login\": \"swill-ib\","},{"role":"spec","path":".dev/research/release-planning-20261127/open-issues-raw.json","line_start":10989,"line_end":10989}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3 writes the live assignees of every raw issue listing swill-ib and every Task 2 key; closed #672, #825 and #1163 are still swill-ib live, so \"stored equals live\" writes swill-ib back, failing Task 3's zero check and the rewritten check 11. Skipping them leaves #672's stale entry.","refs":["INF-004","INF-007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":56,"line_end":56},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":59,"line_end":60},{"role":"spec","path":".dev/research/release-planning-20261127/william-removal/evidence/issues/825.json","line_start":1,"line_end":1},{"role":"spec","path":".dev/research/release-planning-20261127/william-removal/evidence/issues/1163.json","line_start":1,"line_end":1},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/check-workmap.py","line_start":230,"line_end":232}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 says swill-ib is the assignee on seven issues; open-issues-raw.json lists it as assignee on five (973, 961, 956, 927, 672). Seven is the line count including two author fields. No check uses the number.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":56,"line_end":56,"quote":"still shows swill-ib as assignee on seven issues"}]}
{"id":"F6","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 2 says reassign-rows.tsv lists 22 open issues and differs from the plan only at #313. The file has 23 rows, lists #376 and #1261, which are not among the 24 William stories, and lacks #313, #825 and #1163, so the agreement check is mis-specified.","refs":["INF-001"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":50,"line_end":50,"quote":"for the 22 open issues it lists"},{"role":"spec","path":".dev/research/release-planning-20261127/william-removal/reassign-rows.tsv","line_start":1,"line_end":23}]}
{"id":"F7","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 10's loop over \"the 17 Clay keys of Task 2 that stay in Iteration 4, minus the five moved ones\" is wrong: Task 2 lists 18 Clay keys and the five are among them, so 13 stay (12 if closed stories are excluded under F1).","refs":["INF-001","INF-006","INF-010"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":143,"line_end":143,"quote":"the 17 Clay keys of Task 2"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":44,"line_end":44,"quote":"(18 rows)"}]}
{"id":"F8","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 6's acceptance requires grep -i 'william|swill|WILLIAM_SHARE' on split4.sh to print only the header sentence, but Task 6 itself adds swill-ib to the jq filter (line 25), and comments at lines 27 and 31 name William and are outside its edit list.","refs":["INF-003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":90,"line_end":90},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":93,"line_end":93},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/split4.sh","line_start":25,"line_end":31}]}
{"id":"F9","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 8 tells check 10 to fail any story owned by Leandro or William, so the code must name William, but its acceptance grep allows William only in the new search check and one comment. The allow-list must also name check 10's line.","refs":["INF-004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":113,"line_end":113},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":116,"line_end":116}]}
{"id":"F10","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 1's snapshot list omits PROCESS.md and apply-log.md, which Task 13 diffs against \"the snapshot copies\" that neither snapshot holds, plus files the rebuild rewrites (apply-xlink.sh outputs, plan/min50/ generated files), so rollback is incomplete.","refs":["INF-009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":30,"line_end":34},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":180,"line_end":180,"quote":"`diff` against the snapshot copies shows only appended lines"},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/check-workmap.py","line_start":294,"line_end":294}]}
{"id":"F11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 9 points by-owner-table.py at snapshots/before-william-removal-15dec/iteration-4-files/stories.json, which does not exist (the snapshot is flat) and whose path would fail Task 9's own grep. Read only the Task 1 copy. Non-blocking: the fallback is named.","refs":["INF-005","INF-006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":124,"line_end":124},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":127,"line_end":127},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/by-owner-table.py","line_start":12,"line_end":14}]}
{"id":"F12","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 5 depends only on Task 2, but its acceptance checks names against plan/SPLIT-ALL.tsv after Task 6, and the 14 Later William stories get their owner only in Task 6. Adding \"Depends on: Task 6\" fixes it with no cycle.","refs":["INF-002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":75,"line_end":81}]}
{"id":"F13","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Tasks 11 and 12 hardcode lane id E2-L13 for the #991 lane, but work-map.sh numbers lanes per epic by first appearance and Clay's epic gains 13 stories and loses 2, so the id can change. Locate the lane that holds #991 instead.","refs":["INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":155,"line_end":155},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/work-map.sh","line_start":90,"line_end":90,"quote":"Lane ids per epic, in order of first appearance."}]}
{"id":"F14","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 12 gives the reviewer snapshots/before-william-removal-15dec/ to check that no story lost its owner, but that folder holds no handoff stories.json. The real baseline is the Task 1 snapshot, which the reviewer is not given.","refs":["INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":164,"line_end":164}]}
{"id":"F15","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Wrong labels on sound text: the script prints \"ALL CHECKS PASS\", not \"ALL PASS\"; check-workmap.py has 16 lines matching grep -i william (15 with a capital W); the E1 goal names no William; /sc:pr-submit takes --body, not --body-file.","refs":[],"citations":[{"role":"spec","path":".dev/research/release-planning-20261127/scripts/check-workmap.py","line_start":322,"line_end":322},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md","line_start":77,"line_end":77}]}
{"id":"F16","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The Tier 1 coverage matrix says \"Unmapped: none\" but has no row for repair preservation, E4 file removal, make checks, never merge, the writing rules or the result-file contents (source.md lines 1, 19, 21, 24, 26). The plan covers them; the audit is incomplete.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/reviewer-briefs/reviewer-2.md","line_start":14,"line_end":34,"quote":"Unmapped: none"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/source.md","line_start":1,"line_end":1},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/source.md","line_start":19,"line_end":26}]}
```
