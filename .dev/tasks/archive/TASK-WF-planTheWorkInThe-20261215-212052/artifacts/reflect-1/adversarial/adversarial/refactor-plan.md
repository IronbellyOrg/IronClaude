# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (`variant-1-original.md`, copy of `reviewer-cards/reviewer-1-card.yaml`; reviewer 1, analyzer, sonnet class, calibrated confidence 0.71)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`, copy of `reviewer-cards/reviewer-2-card.yaml`; reviewer 2, qa, haiku class, calibrated confidence 0.66)
- Merged output: `<output>/merged-review-card.md`, that is `/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/adversarial/merged-review-card.md`
- Merge log: `adversarial/merge-log.md` in the same artifacts folder as this plan
- Planned changes: 18
- Risk level: Medium overall (Change 1 restructures the base; every other change is a scoped amendment, split or insert)
- Inputs to cite: `debate-transcript.md` (scoring matrix and gate response), `invariant-probe.md`, `base-selection.md`, `diff-analysis.md`, and the debate files under `debate/`
- Scope rule from the caller: the merged card's findings are the union of the two input cards' real findings, duplicates collapsed, each with its severity, blocking flag and a one-line reason, plus a statement of which card was right wherever the cards graded differently. Defects found only by the invariant probe are shown in a separate section and are NOT added to the findings block.
- Every fact in the specification below was checked against the real files by the advocates, the fault-finder or the orchestrator (see the evidence column of the scoring matrix and the orchestrator checks in `debate-transcript.md` and `invariant-probe.md`). The merge executor copies these facts; it does not re-derive them.

## Merged Finding Specification

This table is the authoritative content for the merged findings. Paths in citations follow the input cards' convention: `P` means `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/TASK-WF-planTheWorkInThe-20261215-212052.md` (role plan); `IF/` means `.dev/research/release-planning-20261127/` (the IronFlow planning folder, role spec); `source.md` means `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/source.md` (role spec). Write the full paths in the merged card.

| Id | Severity | Blocking | Category | Blocking clause | Sources (card ids) | Source calibration | Refs |
|----|----------|----------|----------|-----------------|--------------------|--------------------|------|
| F1 | CRITICAL | true | unpassable-check | Decision | V1-F1, V2-F1; probe INV-009, INV-019 | V1 0.85, V2 0.75 | INF-001, INF-004, INF-007 |
| F2 | MAJOR | true | unpassable-check | Missing | V1-F2, V2-F4 | V1 0.85, V2 0.75 | (none) |
| F3 | MAJOR | true | unpassable-check | Decision | V1-F3 (author-field part), V2-F6 (first half); probe INV-018 | V1 0.85, V2 0.60 | INF-004, INF-007 |
| F4 | MAJOR | true | unpassable-check | Decision | V2-F6 (second half); probe INV-001, INV-018 | V2 0.60 | INF-004, INF-007 |
| F5 | MINOR | false | other | (not blocking) | V1-F3 (count part) | V1 0.85 (whole V1-F3) | (none) |
| F6 | MAJOR | true | contradiction | Decision | V1-F4, V2-F2 | V1 0.65, V2 0.75 | INF-001 |
| F7 | MAJOR | true | contradiction | Decision | V1-F5, V2-F3; probe INV-022 | V1 0.75, V2 0.70 | INF-001, INF-006, INF-010 |
| F8 | MAJOR | true | unpassable-check | Decision | V1-F6 (Task 6 part); probe INV-023 | V1 0.70 (whole V1-F6) | INF-003 |
| F9 | MAJOR | true | contradiction | Decision | V1-F6 (Task 8 part), V2-F7; probe INV-023 | V1 0.70 (whole V1-F6), V2 0.50 | INF-004 |
| F10 | MAJOR | true | missing-requirement | Missing | V1-F7; probe INV-021, INV-003 | V1 0.70 | INF-009 |
| F11 | MAJOR | false | other | (not blocking) | V2-F5; probe INV-016, INV-003 | V2 0.60 | INF-005, INF-006 |
| F12 | MAJOR | false | other | (not blocking) | V1-F8; probe INV-017 | V1 0.65 | INF-002 |
| F13 | MAJOR | false | other | (not blocking) | V1-F9; probe INV-013 | V1 0.55 | INF-011 |
| F14 | MAJOR | false | other | (not blocking) | V1-F10 | V1 0.65 | INF-011 |
| F15 | MINOR | false | other | (not blocking) | V1-F11; probe INV-010 | V1 0.65 | (none) |
| F16 | MAJOR | false | other | (not blocking) | V2-F8 | V2 0.55 | (none) |

Claims (each at most 300 characters; copy exactly into both the finding section and the findings-v2 block):
- F1: Check 2 of check-workmap.py fails every story not OPEN on GitHub: it loops over all 208 stories and fails 34 today (28 closed in Iteration 4 incl. #825, #1163; 4 closed Later; 2 GFxAI not found). No task edits it, so Task 11's ALL PASS is unreachable.
- F2: check-handoff-regressions.py line 38 asserts exactly 3 epic files; Task 10 requires the rebuilt folder to hold only E1 and E2, Task 11 requires exit 0, and no task edits the script (fix: 3 becomes 2, plus the "three-epic" message at line 50).
- F3: Task 3's "grep -c swill-ib open-issues-raw.json prints 0" cannot pass: author fields of #1162 and #1163 (lines 10955, 10989) hold swill-ib and must stay byte for byte. Narrowing the grep to assignee arrays is not enough on its own (see F4); repair F3 and F4 together.
- F4: Task 3 writes the live assignees of every raw issue listing swill-ib and every Task 2 key; closed #672, #825 and #1163 are still swill-ib live, so "stored equals live" writes swill-ib back, failing Task 3's zero check and the rewritten check 11. Skipping them leaves #672's stale entry.
- F5: Task 3 says swill-ib is the assignee on seven issues; open-issues-raw.json lists it as assignee on five (973, 961, 956, 927, 672). Seven is the line count including two author fields. No check uses the number.
- F6: Task 2 says reassign-rows.tsv lists 22 open issues and differs from the plan only at #313. The file has 23 rows, lists #376 and #1261, which are not among the 24 William stories, and lacks #313, #825 and #1163, so the agreement check is mis-specified.
- F7: Task 10's loop over "the 17 Clay keys of Task 2 that stay in Iteration 4, minus the five moved ones" is wrong: Task 2 lists 18 Clay keys and the five are among them, so 13 stay (12 if closed stories are excluded under F1).
- F8: Task 6's acceptance requires grep -i 'william|swill|WILLIAM_SHARE' on split4.sh to print only the header sentence, but Task 6 itself adds swill-ib to the jq filter (line 25), and comments at lines 27 and 31 name William and are outside its edit list.
- F9: Task 8 tells check 10 to fail any story owned by Leandro or William, so the code must name William, but its acceptance grep allows William only in the new search check and one comment. The allow-list must also name check 10's line.
- F10: Task 1's snapshot list omits PROCESS.md and apply-log.md, which Task 13 diffs against "the snapshot copies" that neither snapshot holds, plus files the rebuild rewrites (apply-xlink.sh outputs, plan/min50/ generated files), so rollback is incomplete.
- F11: Task 9 points by-owner-table.py at snapshots/before-william-removal-15dec/iteration-4-files/stories.json, which does not exist (the snapshot is flat) and whose path would fail Task 9's own grep. Read only the Task 1 copy. Non-blocking: the fallback is named.
- F12: Task 5 depends only on Task 2, but its acceptance checks names against plan/SPLIT-ALL.tsv after Task 6, and the 14 Later William stories get their owner only in Task 6. Adding "Depends on: Task 6" fixes it with no cycle.
- F13: Tasks 11 and 12 hardcode lane id E2-L13 for the #991 lane, but work-map.sh numbers lanes per epic by first appearance and Clay's epic gains 13 stories and loses 2, so the id can change. Locate the lane that holds #991 instead.
- F14: Task 12 gives the reviewer snapshots/before-william-removal-15dec/ to check that no story lost its owner, but that folder holds no handoff stories.json. The real baseline is the Task 1 snapshot, which the reviewer is not given.
- F15: Wrong labels on sound text: the script prints "ALL CHECKS PASS", not "ALL PASS"; check-workmap.py has 16 lines matching grep -i william (15 with a capital W); the E1 goal names no William; /sc:pr-submit takes --body, not --body-file.
- F16: The Tier 1 coverage matrix says "Unmapped: none" but has no row for repair preservation, E4 file removal, make checks, never merge, the writing rules or the result-file contents (source.md lines 1, 19, 21, 24, 26). The plan covers them; the audit is incomplete.

One-line reasons (the "why this grade" line shown with each finding):
- F1: CRITICAL and blocking: the plan cannot finish without an owner decision on closed stories (exclude as `IF/plan/excluded.tsv` row 895 once did, keep them and relax check 2, or mark them done), which `source.md` line 17 ("closed ones included") constrains; deciding it is necessary but not sufficient (check 5 fails on #869, check 11 on #672, #825, #1163, check 12 on the first run).
- F2: Blocking: an acceptance gate (Task 11, exit 0) fails after a correct rebuild and the required script edit is missing; MAJOR, not CRITICAL, because the fix is one mechanical edit with no decision.
- F3: Blocking: an acceptance check written with an exact value cannot print that value.
- F4: Blocking: Task 3's two acceptance bullets contradict for three closed issues, and the rewritten check 11 fails at Task 11; the repair depends on the F1 decision.
- F5: MINOR: a wrong number on a true statement; no check rests on it.
- F6: Blocking: a quoted count and member list in an acceptance check are wrong.
- F7: Blocking: a quoted number in an acceptance loop is wrong.
- F8: Blocking: the acceptance grep cannot pass after the task's own required edit.
- F9: Blocking: the acceptance grep contradicts the behaviour the task requires; fixable with an allow-list that names check 10's line.
- F10: Blocking, lowest confidence of the blocking set (about 60 percent): Task 13's acceptance diff needs snapshot copies no step creates; Task 1's acceptance sentence ("every file the later tasks change") softens but does not cure the body list.
- F11: Not blocking: the first-choice path is wrong, but Task 9 names a fallback and nothing named rests on the Origin column.
- F12: Not blocking: an ordering gap an executor can sequence; nothing named rests on it.
- F13: Not blocking: a fragile identifier; a shift is likely but not shown.
- F14: Not blocking: the reviewer can be pointed at the right snapshot without changing any decision or check.
- F15: MINOR: wrong labels on true statements.
- F16: Not blocking: a gap in the review's coverage audit, not in the plan.

Citations (1 to 8 per finding; role, path, lines, optional quote):
- F1: plan P 152-152 quote "ends with ALL PASS"; spec IF/scripts/check-workmap.py 74-83 quote `elif it["state"] != "OPEN":`; spec IF/william-removal/evidence/plan-stories-live.tsv 109-118; spec IF/plan/SPLIT-ALL.tsv 1-208; spec source.md 17-17 quote "closed ones included so counts stay whole"
- F2: spec IF/scripts/check-handoff-regressions.py 37-38 quote `assert len(epics) == 3, "expected one epic per active owner"`; plan P 140-140 quote "holds `E1-ironbelly.md` and `E2-clayphi.md` and no E4 file"; plan P 153-153
- F3: plan P 59-59 quote "`grep -c swill-ib open-issues-raw.json` prints 0"; spec IF/open-issues-raw.json 10955-10955 quote `"login": "swill-ib",`; spec IF/open-issues-raw.json 10989-10989
- F4: plan P 56-56; plan P 59-60; spec IF/william-removal/evidence/issues/825.json 1-1; spec IF/william-removal/evidence/issues/1163.json 1-1; spec IF/scripts/check-workmap.py 230-232
- F5: plan P 56-56 quote "still shows swill-ib as assignee on seven issues"
- F6: plan P 50-50 quote "for the 22 open issues it lists"; spec IF/william-removal/reassign-rows.tsv 1-23
- F7: plan P 143-143 quote "the 17 Clay keys of Task 2"; plan P 44-44 quote "(18 rows)"
- F8: plan P 90-90; plan P 93-93; spec IF/scripts/split4.sh 25-31
- F9: plan P 113-113; plan P 116-116
- F10: plan P 30-34; plan P 180-180 quote "`diff` against the snapshot copies shows only appended lines"; spec IF/scripts/check-workmap.py 294-294
- F11: plan P 124-124; plan P 127-127; spec IF/scripts/by-owner-table.py 12-14
- F12: plan P 75-81
- F13: plan P 155-155; spec IF/scripts/work-map.sh 90-90 quote "Lane ids per epic, in order of first appearance."
- F14: plan P 164-164
- F15: spec IF/scripts/check-workmap.py 322-322; plan P 77-77
- F16: plan `.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-212052/artifacts/reflect-1/reviewer-briefs/reviewer-2.md` 14-34 quote "Unmapped: none"; spec source.md 1-1; spec source.md 19-26

## Planned Changes

### Change 1: Restructure the base card into the merged-card layout (from Variant 1 structure)
- **Source**: Variant 1, whole card (header lines, verdict prose, bullet list, findings block, self-report, calibration)
- **Target**: new file `merged-review-card.md` (restructure)
- **Rationale**: the caller asks for one merged review card in which each finding shows its severity, blocking flag and a one-line reason; Variant 1 is the selected base (`base-selection.md`), and S-001 and S-002 were ties, so the base's order of findings is kept and both bundles are split (scoring matrix S-002).
- **Integration point**: write the file in this order: (1) provenance header comments; (2) `# Merged review card: pre-execution review of TASK-WF-planTheWorkInThe-20261215-212052`; (3) a header block with `merge_method: adversarial`, `lens: reflect-pre`, `base_variant: reviewer-1-card (Variant 1, sonnet class, analyzer)`, `source_cards:` both card paths with model class, persona and calibrated confidence, `convergence_score: 1.0`; (4) `## Verdict`; (5) `## Shared precondition: the owner's decision on closed stories`; (6) `## Merged findings` with one `### F<n>` section per finding F1 to F16 in spec order; (7) `## Where the two cards graded differently`; (8) `## Defects found only by the invariant probe (not in either card)`; (9) `## What was not verified`; (10) `## Findings block` holding one fenced block labelled exactly `findings-v2`.
- **Risk**: High (restructures); every finding keeps its id mapping in the Sources line, so nothing is lost.

### Change 2: Amend F1 (check 2) with Variant 2's spec link and the probe's count (from Variant 2, F1; probe INV-009, INV-019)
- **Source**: Variant 2, F1 (`source.md:17-19` citation); `invariant-probe.md` INV-009, INV-019; gate response
- **Target**: merged F1 (modify base V1-F1)
- **Rationale**: scoring matrix C-001 (Variant 1 wins the evidence, 95%), X-001 (CRITICAL, 90%), X-004 (category `unpassable-check`, 95%); both advocates ACCEPTED INV-009 and INV-019.
- **Integration point**: use the F1 claim, reason and citations from the specification. In the section text, also state: 34 = 28 closed Iteration 4 stories (#706, #725, #733, #734, #753, #757, #769, #770, #774, #777, #825, #839, #881, #1047, #1053, #1062, #1078, #1081, #1088, #1091, #1102, #1105, #1142, #1163, #1172, #1209, Coder #373 as key 10373, Coder #583 as key 10583) + 4 closed Later (#672, #1118, #1143, #1210) + 2 not found (GFxAI #79 and #80, keys 95079 and 95080; `gh issue view` answers "Could not resolve"); the base's "28 CLOSED rows" stays true for `plan-stories-live.tsv`, which covers Iteration 4 only.
- **Risk**: Medium (modifies the base's count)

### Change 3: Regrade F2 (three-epic assert) to MAJOR (from Variant 2, F4)
- **Source**: Variant 2, F4 (severity MAJOR)
- **Target**: merged F2 (modify base V1-F2 severity; keep its citations)
- **Rationale**: scoring matrix X-002, Variant 2 wins at 95%; Variant 1's advocate withdrew CRITICAL in Round 2.
- **Integration point**: severity MAJOR, blocking true, claim and reason from the specification.
- **Risk**: Low

### Change 4: Split base V1-F3 into F3 (author fields) and F5 (count), and amend F3 (probe INV-018)
- **Source**: Variant 1, F3; `invariant-probe.md` INV-018; gate response
- **Target**: merged F3 and F5 (restructure)
- **Rationale**: both advocates' Round 2 tables split the count part into a MINOR row (no check uses the number); both ACCEPTED INV-018 (narrowing the grep alone does not pass Task 3).
- **Integration point**: F3 and F5 claims, reasons, citations from the specification. Keep Variant 1's exact lines 10955 and 10989 (X-003, Variant 1 wins at 95%).
- **Risk**: Medium

### Change 5: Insert F4, the live-refresh defect (from Variant 2, F6 second half; probe INV-001, INV-018)
- **Source**: Variant 2, F6 ("Refreshing the two closed stories preserves their live swill-ib assignee")
- **Target**: merged F4, inserted after F3 (insert)
- **Rationale**: scoring matrix C-003, Variant 2 wins at 95% (Variant 1's advocate conceded with no counter); both advocates ACCEPTED INV-001 (three closed stories, #672 included). Variant 2's citation of `check-workmap.py:120-122` (made only in its advocate's Round 1 statement, not in the card) is not carried; the right lines are 230-232.
- **Integration point**: F4 claim, reason, citations from the specification; the section text says F3 and F4 must be repaired together with one rule (either Task 3's zero check covers open issues only, or closed issues' assignee lists are cleared by hand and Task 3's second bullet says so).
- **Risk**: Low (additive)

### Change 6: Keep F6 (reassign-rows.tsv) from the base and record Variant 2 as a second source
- **Source**: Variant 1, F4; Variant 2, F2
- **Target**: merged F6 (preserve, add source)
- **Rationale**: scoring matrix C-004, tie at 95% (same verified facts).
- **Integration point**: F6 from the specification.
- **Risk**: Low

### Change 7: Amend F7 (17 versus 18 Clay keys) with the corrected loop text (probe INV-022)
- **Source**: Variant 1, F5; Variant 2, F3 (adds that a closed story is among the 13); `invariant-probe.md` INV-022
- **Target**: merged F7 (modify)
- **Rationale**: scoring matrix C-005, tie at 90%; both advocates' gate-response tables carry the corrected text "the 18 Clay keys minus the five moved ones" and the 12-under-exclusion note.
- **Integration point**: F7 from the specification.
- **Risk**: Low

### Change 8: Split base V1-F6 into F8 (Task 6) and F9 (Task 8), merging Variant 2's F7 into F9 (probe INV-023)
- **Source**: Variant 1, F6; Variant 2, F7; `invariant-probe.md` INV-023
- **Target**: merged F8 and F9 (restructure)
- **Rationale**: scoring matrix C-006, Variant 1 wins at 95% (it alone has the Task 6 half); both advocates' Round 2 tables split the two repair sites; INV-023 adds that the Task 8 allow-list must name check 10's line.
- **Integration point**: F8 and F9 from the specification.
- **Risk**: Medium

### Change 9: Amend F10 (snapshot omissions) with the probe's extra files and the right check-workmap line (probe INV-021, INV-003)
- **Source**: Variant 1, F7; `invariant-probe.md` INV-021, INV-003
- **Target**: merged F10 (modify)
- **Rationale**: scoring matrix C-007, Variant 1 wins at 90%; both advocates keep it blocking at about 60 percent. The base cited `check-workmap.py` line 292; the line that runs `apply-xlink.sh` is 294 (orchestrator check), so the citation becomes 294.
- **Integration point**: F10 from the specification. In the section text, list the omitted files: `PROCESS.md`, `apply-log.md`, `plan/DEPENDENCIES.md`, `overlap/OVERLAP-REPORT.md`, `overlap/pairs.tsv`, `plan/xlink-same-owner.tsv`, `plan/xlink-adjustments.tsv`, `plan/min50/SPLIT-S.tsv`, `plan/min50/late-additions.tsv`, `plan/min50/row-notes.tsv`; and note that `snapshots/before-william-removal-15dec/` is flat (PLAN.md, three tsv files, reassign-rows.tsv, evidence-1210/, issues-live/), with no `plan/` folder and no `open-issues-raw.json`.
- **Risk**: Low

### Change 10: Insert F11, the Task 9 snapshot path, as non-blocking (from Variant 2, F5; probe INV-016)
- **Source**: Variant 2, F5
- **Target**: merged F11, after F10 (insert)
- **Rationale**: scoring matrix X-005, Variant 1's non-blocking reading wins at 95% (Variant 2's advocate conceded the over-grade); INV-016 adds that the first-choice path contains "william" and would fail Task 9's own grep.
- **Integration point**: F11 from the specification.
- **Risk**: Low

### Change 11: Keep base V1-F8, V1-F9, V1-F10 as F12, F13, F14 (probe INV-013 adds F13's mechanism)
- **Source**: Variant 1, F8, F9, F10; `invariant-probe.md` INV-013, INV-017
- **Target**: merged F12, F13, F14 (preserve; F13 claim reworded to drop the hedge "may")
- **Rationale**: scoring matrix C-008, Variant 1 wins at 95%; grades MAJOR non-blocking confirmed by both advocates. The base claim "so the id may shift" is replaced by the mechanism (13 stories gained, 2 lost) and "the id can change", which keeps the meaning without the hedge flagged by rubric criterion CLR-1.
- **Integration point**: F12 to F14 from the specification.
- **Risk**: Low

### Change 12: Keep base V1-F11 as F15 with the case qualifier (probe INV-010)
- **Source**: Variant 1, F11; `invariant-probe.md` INV-010
- **Target**: merged F15 (modify wording)
- **Rationale**: both advocates' gate-response tables add "(15 with a capital W)".
- **Integration point**: F15 from the specification.
- **Risk**: Low

### Change 13: Insert F16, the coverage-matrix gap (from Variant 2, F8)
- **Source**: Variant 2, F8
- **Target**: merged F16, last finding (append)
- **Rationale**: scoring matrix C-009, Variant 2 wins at 90%.
- **Integration point**: F16 from the specification. Variant 2's claim prefix "Medium:" is not carried (the grade lives in the severity and blocking fields; MAJOR not blocking is what the reflect contract counts as medium).
- **Risk**: Low (additive)

### Change 14: Show the blocking clause for every blocking finding (from Variant 2's layout)
- **Source**: Variant 2, claim prefixes "Blocking (Missing)" and "Blocking (Decision)"
- **Target**: each `### F<n>` section of a blocking finding gets a "Blocking clause:" line from the specification column (Decision, Missing); the clause is not written into the findings-v2 claim text
- **Rationale**: scoring matrix S-003, Variant 2 wins at 95%.
- **Risk**: Low

### Change 15: Add the shared-precondition section (probe INV-015)
- **Source**: `invariant-probe.md` INV-015; gate response (both ACCEPT)
- **Target**: `## Shared precondition: the owner's decision on closed stories` (insert before the findings)
- **Integration point**: state that the owner's answer on closed stories decides the repair of F1, F3, F4, F7 and the rewritten check 11 of Task 8, with the two verified options: (a) exclude closed stories through `plan/excluded.tsv` (precedent row 895): checks 2 and 11 stop seeing them, but Task 3's whole-file grep still reads them, Task 10's Clay loop gives 12 keys and Ryan's epic loses #1163, Task 12's "no story dropped" item and the classes of Tasks 11 and 14 need a "closed story removed" class, and `source.md` line 17 is contradicted; (b) keep them and relax check 2 to accept CLOSED: the two not-found GFxAI keys still fail check 2, and check 11 still fails for #672, #825, #1163 unless Task 8 adds a closed-issue exception, since no GitHub write may clear their assignee. A third option, "mark done", has no mechanism anyone found (unverified). Also state that `split4.sh:25` (after Task 6) ignores a swill-ib assignee while `check-workmap.py:232` (after Task 8) fails on it. No grade changes.
- **Risk**: Low (additive)

### Change 16: Add the grading-disagreement section
- **Target**: `## Where the two cards graded differently` (insert after the findings)
- **Integration point**: a table with columns Finding, Variant 1 grade, Variant 2 grade, Merged grade, Which card was right and why. Rows:
  - F1 severity: V1 CRITICAL, V2 MAJOR, merged CRITICAL. Variant 1 right: the repair needs an owner decision on closed stories (boundary adopted by both advocates: CRITICAL only when the plan cannot finish without an owner-level decision).
  - F1 category: V1 unpassable-check, V2 missing-requirement, merged unpassable-check. Variant 1 right: an unedited validator rejects the planned state, the shape Variant 2 itself labels unpassable-check in its F4.
  - F1 size: V1 28 closed stories, V2 the two retained William stories, merged 34 of 208. Neither card complete: 28 is the Iteration 4 count of `plan-stories-live.tsv`; check 2 loops over all 208 stories.
  - F2 severity: V1 CRITICAL, V2 MAJOR, merged MAJOR. Variant 2 right: one mechanical fix (3 becomes 2), no decision; Variant 1's advocate withdrew CRITICAL.
  - F3 citation: V1 lines 10955 and 10989, V2 lines 10984-10990, merged 10955 and 10989. Variant 1 right: two author fields hold swill-ib; Variant 2's range holds only the second.
  - F3 and F4 bundling: V1 one cause, V2 two causes in one finding, merged two findings repaired together. Variant 2 right on substance (the live refresh is a real second cause Variant 1 missed); split because the causes have different mechanisms.
  - F8 and F9 scope: V1 Tasks 6 and 8, V2 Task 8 only, merged two findings. Variant 1 right on coverage (the Task 6 grep also fails); split because the repair sites differ.
  - F11 blocking: V2 blocking, Variant 1 had no such finding (its analogous V1-F10 is non-blocking), merged non-blocking. Variant 1's grading right: Task 9 names its fallback and nothing named rests on the Origin column; Variant 2's advocate conceded.
- **Risk**: Low (additive)

### Change 17: Add the probe-only defects section (not merged as findings)
- **Source**: `invariant-probe.md` and both gate responses
- **Target**: `## Defects found only by the invariant probe (not in either card)` (insert after the grading section). State that these are not findings of either reviewer card, are not in the findings-v2 block, and are listed so the caller can decide whether to act on them.
- **Integration point**: a table with columns Probe id, Severity, Blocking, Claim, Advocates. Rows:
  - INV-005: MAJOR, not blocking. `plan/work-map/start-waits.tsv` line 2 still holds #869, so check 5 (`check-workmap.py:130-132`) fails once #869 is Later; no task edits the file; a one-row delete under Task 11's repair clause. Both advocates: MAJOR not blocking.
  - INV-007: MAJOR, not blocking (split). `/sc:pr-submit --monitor 3` replies to and resolves review comments and may push fixes, while Task 14's acceptance (plan line 193) says the only `gh` writes are the push and the creation and the Constraints (plan line 20) ban comments. V1 advocate: not blocking (the spec orders monitor 3, so the action is inside the brief's declared scope). V2 advocate: blocking at about 50 percent (a literal acceptance bullet cannot hold). Recorded as not blocking because the brief (`source.md` line 21) itself orders `--monitor 3`; the fix is a wording change to plan lines 20 and 193.
  - INV-012: MAJOR, not blocking. Rebuilt pages carry a build stamp (`epic-files4.py:19`, the templates' line 3, `work-map.sh:140`), so stamp-only differences fit none of the five classes of Tasks 11 and 14; a sixth class is needed. Both advocates: MAJOR not blocking.
  - INV-002: MAJOR, not blocking. The relative `./artifacts/` paths are not anchored to the package folder (scripts run from the planning folder, Task 14 from the worktree root), so evidence logs may land where `git add .dev/tasks` does not stage them. V2 advocate: new row; V1 advocate: a note or a MAJOR non-blocking row.
  - INV-006, INV-008, INV-014: MINOR. Stale #869 sequencing lines in the `mapinputs.sh` heredoc (`cross-notes.tsv`); a word count that would fail the intended README sentence (it names William twice); xlink sentences where a mechanical rename gives no single correct owner (`XLINK-21.md:524`, `XLINK-22.md:52, 60`). V2 advocate: one MINOR row; V1 advocate: wording only.
- **Risk**: Low (additive, outside the findings block)

### Change 18: Write the verdict, the unverified list and the findings-v2 block
- **Target**: `## Verdict`, `## What was not verified`, `## Findings block`
- **Integration point**:
  - Verdict: "FAIL." Then: 9 blocking findings (1 CRITICAL: F1; 8 MAJOR: F2, F3, F4, F6, F7, F8, F9, F10), 5 MAJOR not blocking (F11 to F14, F16), 2 MINOR (F5, F15); 16 findings in all, the union of Variant 1's 11 and Variant 2's 8 with duplicates collapsed and two bundles split. Keep Variant 2's sentence "These are pre-execution findings, not observed implementation regressions." Both input cards' verdicts were FAIL.
  - What was not verified: the 34-failure replay of check 2 used the session's `gh` login (the executor's login may see a different set); checks 1, 3, 4, 6 to 10 and 13 to 20 were read, not run, because they need the rebuilt files; whether lane id E2-L13 actually changes needs the rebuild; a "mark done" mechanism for closed stories was not found and `epic-files4.py` was not read in full for one; neither card's model identity can be confirmed (Variant 1 header `claude-sonnet-5-5` against self-report `claude-gw-tier1b`; Variant 2 header `claude-haiku-5-5` against self-report "OpenAI ChatGPT"); Variant 1's findings block failed the reflect parser twice, so its content was taken from the card text; byte-for-byte equality of the two handoff copies was checked by the probe today (`diff -rq` printed nothing) but can change before the run.
  - Findings block: the heading line `## Findings block`, then one fenced block whose fence label is exactly `findings-v2`, holding 16 JSON lines F1 to F16 in order. Each line has exactly the fields id, severity, blocking, category, lens ("reflect-pre"), claim, refs, citations; citations are objects with role, path, line_start, line_end and an optional quote. Values come from the specification; claims are copied exactly; escape inner double quotes as `\"` so each line parses as JSON. No other field and no comment inside the block.
- **Risk**: Medium (a malformed JSON line would break the caller's parser; validate every line)

Provenance: every `### F<n>` section starts with a requirement-level tag of this form:
`<!-- Source: Variant 1 (reviewer-1-card), Finding V1-F1 -> Target F1, Change #2, Disposition: modified, Decision basis: debate C-001, X-001, X-004; gate INV-009, INV-019 -->`
using `preserved-exact`, `modified` or `merged-from-multiple` as the disposition, naming every source card id from the specification, and giving a decision basis for every modified or merged finding. Other sections carry section-level tags (`<!-- Source: Base (original) -->`, `<!-- Source: Base (original, modified) -- reason -->` or the change that created them).

## Threshold and Anchor Preservation

Numeric anchors and counts carried from either card, with their disposition in the merged card.

| Source variant | Anchor | Value in source | Target | Disposition |
|---|---|---|---|---|
| V1-F1 | closed rows in `plan-stories-live.tsv` | 28 | F1 section text | preserved-exact (as the Iteration 4 count) |
| V1-F1, V2-F1 | check-2 failures | 28 (V1), two William stories (V2) | F1 claim | modified-with-rationale: 34 of 208 (INV-009, both advocates ACCEPT; live checks) |
| V1-F1 | `check-workmap.py` lines | 79-80 | F1 citation 74-83 | merged-from-multiple (V2's 74-83 range contains V1's 79-80) |
| V1-F1 | `plan-stories-live.tsv` lines | 109, 118 | F1 citation | preserved-exact |
| V2-F1 | `source.md` lines | 17-19 | F1 citation 17 and reason | preserved (line 17 holds the quoted text) |
| V1-F2, V2-F4 | asserted epic count; script lines | 3; 37-38 | F2 | preserved-exact |
| V1-F3 | author-field lines | 10955, 10989 | F3 | preserved-exact |
| V2-F6 | author-field range | 10984-10990 | F3 | dropped-with-rationale: holds only one of the two author fields (X-003) |
| V1-F3 | swill-ib assignee issues | 5, not seven | F5 | preserved-exact |
| V2-F6 | closed stories written back | #825, #1163 | F4 | modified-with-rationale: #672, #825, #1163 (INV-001, both ACCEPT) |
| V1-F4, V2-F2 | rows in `reassign-rows.tsv`; plan's figure | 23; 22 | F6 | preserved-exact |
| V1-F5, V2-F3 | Clay keys; plan's figure; remaining | 18; 17; 13 | F7 | preserved-exact, plus "12 if closed stories are excluded" (INV-022) |
| V1-F6 | `split4.sh` lines | 25 (jq filter), 12, 27, 31 (comments) | F8 | modified: 25, 27, 31 kept; line 12 dropped because Task 6 rewrites the header rule list that holds it (INV-023) |
| V1-F7 | `check-workmap.py` line | 292 | F10 citation | modified-with-rationale: 294 is the line that runs `apply-xlink.sh` (orchestrator check) |
| V1-F9 | lane id | E2-L13 | F13 | preserved-exact |
| V1-F11 | William lines in `check-workmap.py`; brief's figure | 16; 15 | F15 | preserved, with the case qualifier (INV-010) |
| V1-F11 | script banner | "ALL CHECKS PASS" (line 322) | F15 | preserved-exact |
| V2-F8 | brief lines of the matrix | 14-34 | F16 citation | preserved-exact |
| V1, V2 | per-finding calibration | V1 0.55 to 0.85; V2 0.50 to 0.75 | specification "Source calibration" column and each F section | preserved-exact (copied, no new number) |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|----------------------------|
| S-001 | Variant 2's numbered "Deviations" summary layout | Tie at 90%; the merged layout of Change 1 replaces both layouts. |
| X-004 | Variant 2's category `missing-requirement` for the check-2 defect | Variant 1 wins at 95%; the same shape is `unpassable-check` in Variant 2's own F4. |
| X-003 | Variant 2's citation range 10984-10990 | Variant 1 wins at 95%; the range holds one of the two author fields. |
| X-005 | Variant 2's blocking grade on the Task 9 path (V2-F5) | Variant 1's grading wins at 95%; carried as non-blocking F11. |
| S-003 (partial) | Variant 2's grade labels written inside claim text ("Blocking (Decision):", "Medium:") | The clause is carried as a separate line (Change 14); claim text stays free of grade labels so the findings-v2 claim holds only the defect. |
| S-004 | Variant 2's metadata (header model and self-report) | Tie; neither card's model identity is used; both mismatches are listed under "What was not verified". |

Anchor-level rule for the non-base variant: every Variant 2 anchor is carried (F1 spec link, F2 grade, F3 and F4 live-refresh content, F6, F7, F9, F11, F16 citations), replaced by a documented equivalent (the 10984-10990 range by 10955 and 10989; the category `missing-requirement` by `unpassable-check`; the blocking flag of V2-F5 by false), or listed above. Variant 2's advocate-only citation `check-workmap.py:120-122` was never in the card and is not carried.

Probe-only defects (INV-005, INV-007, INV-012, INV-002, INV-006, INV-008, INV-014) are shown in their own section (Change 17) and deliberately left out of the findings block, because the caller defined the merged findings as the union of the two input cards' findings.

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | High | Merged card unreadable or a finding lost in the restructure | Rebuild the layout from the specification; the two input cards are unchanged on disk |
| 2 | Medium | Wrong count in the CRITICAL finding | Revert F1 to the base claim with the "28 Iteration 4 stories" wording |
| 3 | Low | Severity mislabelled | Set F2 severity from the specification |
| 4 | Medium | Count fact lost or Task 3 rows inconsistent | Re-split from base V1-F3 |
| 5 | Low | Live-refresh defect missing | Re-insert from Variant 2, F6 |
| 6, 7 | Low | Wording drift | Copy from the specification |
| 8 | Medium | Task 6 or Task 8 half lost | Re-split from base V1-F6 and Variant 2, F7 |
| 9 | Low | Wrong file list or line | Copy from the specification |
| 10 | Low | Task 9 finding missing or graded blocking | Re-insert from Variant 2, F5 with blocking false |
| 11, 12 | Low | Wording drift | Restore base V1-F8 to V1-F11 wording |
| 13 | Low | Coverage gap finding missing | Re-insert from Variant 2, F8 |
| 14 to 17 | Low | Additive sections missing | Remove or re-add the section |
| 18 | Medium | findings-v2 block fails to parse | Re-emit each line from the specification and parse it before writing |

## Review Status
- [x] Auto-approved (default; `--interactive` not set)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-15T22:40:00Z
