# Refactoring Plan: Merge into Base (Variant 1, reviewer-1-card)

## Overview

- Base: Variant 1, `variant-1-original.md` (reviewer-1-card; analyzer persona, sonnet class; blind calibration C = 0.80)
- Incorporating strengths from: Variant 2, `variant-2-original.md` (reviewer-2-card; qa persona, haiku class; C = 0.81)
- Evidence basis: `debate-transcript.md` (Rounds 1 and 2, Orchestrator evidence check E1 to E3, Scoring Matrix, convergence 100%), `invariant-probe.md` (11 probe items, 0 HIGH), `base-selection.md` (validated scoring, tiebreaker Level 1).
- Planned changes: 9
- Risk level: Medium overall (Change 3 restructures the findings section; every other change is additive or a citation correction)
- Merged output path: `/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/artifacts/reflect-1/adversarial/merged-review-card.md` (the `--output` folder, one level above this artifacts folder)
- Merge log path: `merge-log.md` in this artifacts folder
- Writing rules for the executor: plain English; no em dashes or en dashes anywhere; keep every file:line exactly as written in this plan; do not add findings, evidence or fixes that are not in this plan; do not edit either card, the plan, the source or any planning-folder file.

## Target layout of the merged output

The merged card keeps the base's card shape (verdict line, Deviations table, Findings, Checked and holds, findings block) and adds the sections the debate showed were missing. Section order:

1. Provenance comments (three lines, see the provenance format in `~/.claude/skills/sc-adversarial-protocol/refs/artifact-templates.md` Section 6), then the title `# Merged review card: pre-execution review of the William handoff rebuild plan`.
2. `## Summary`: the lines `verdict: FAIL`, `merge_method: adversarial`, `convergence_score: 1.0`, `base_variant: reviewer-1-card (Variant 1)`, `source_cards: reviewer-1-card.yaml, reviewer-2-card.yaml`, `calibration: reviewer-1-card C = 0.80, reviewer-2-card C = 0.81 (blind, Wave 3C)` (amendment A3), then three plain sentences: what was reviewed (the plan file and source.md of package TASK-WF-planTheWorkInThe-20261215-224255), the count (1 Blocking, 6 Medium, 9 Note, 2 probe additions, 1 part-finding dropped), and why the verdict is FAIL (M1).
3. `## Deviations`: one table, columns `| ID | Source | Grade | Class | Plan location | One-line claim |`, one row per merged finding M1 to M16, in that order.
4. `## Findings`: one block per merged finding, heading `### M<n>. <Grade>. <short title>`, then the bullets `Source:`, `Claim:`, `Evidence:` (sub-bullets), `Fix:` (sub-bullets where the text has several parts) and, where given, `Debate note:`.
5. `## Added by the invariant probe (not from either card)`: P1 and P2.
6. `## Dropped and corrected`: what was dropped and why; corrected citations; withdrawn statements; grade changes.
7. `## Checked and holds`: the merged list.
8. `## Review limits`.
9. `## Findings block`: one fenced `findings-v2` block, one JSON line per merged finding M1 to M16.
10. Last line: `merge_provenance: base reviewer-1-card; incorporated reviewer-2-card F1 (board part), F2, Review limits; debate-transcript.md; invariant-probe.md`.

## Planned Changes

### Change 1: Replace the header and verdict line (restructure)
- **Source**: base header (persona, model, reviewer_id lines; `verdict: FAIL`; the short-version line) and Variant 2's verdict.
- **Target**: merged output items 1 and 2 of the layout (restructure).
- **Rationale**: both advocates agree the plan fails on card 1 F1 alone (Round 2, both rebuttals; Scoring Matrix C-002 and X-001, 95%). The merged card speaks for both reviewers, so one reviewer's persona and model lines move into `source_cards` and are not kept as the card's own identity.
- **Integration point**: drop the base's lines 1 to 9 and write the layout's items 1 and 2.
- **Risk**: Low. Rollback: restore base lines 1 to 9.

### Change 2: Replace the Deviations table (restructure)
- **Source**: base Deviations table (rows F1 to F14) and Variant 2's Deviations table (rows F1, F2).
- **Target**: merged `## Deviations`, rows M1 to M16 with the grades, classes and plan locations given in "Merged finding texts" below.
- **Rationale**: Positions after Round 2 (debate-transcript.md): all grades agreed. Classes follow the reviewer brief (`artifacts/reflect-1/reviewer-briefs/reviewer-1.md:12`: Regression, Drift, Necessary, Authorized, "missing"), which both advocates accepted in Round 2.
- **Integration point**: replace the base table entirely.
- **Risk**: Medium (every row changes id). Rollback: base table.

### Change 3: Rewrite the base findings F1 to F14 as M1 and M3 to M15, with corrected evidence (restructure)
- **Source**: base Findings F1 to F14; both advocates' corrections; Orchestrator evidence check E1 and E3; probe items INV-001, INV-002, INV-004, INV-007, INV-008.
- **Target**: merged `## Findings`, blocks M1 and M3 to M15, text exactly as in "Merged finding texts" below.
- **Rationale**: the base's substance survived the debate (C-007, C-008, X-001, X-003, X-004 won by Variant 1), but four citations were wrong (calibration record; E3), F2's evidence did not reach the handoff (Round 2, both rebuttals), F1 overstated Ryan's renumbering and Task 12's failure (Round 1 concessions), and the probe found that F1's fix alone is not enough (INV-001, INV-004).
- **Integration point**: replace each base block with its merged block; keep the base's order.
- **Risk**: Medium (modifies existing text). Rollback: base Findings section.

### Change 4: Insert Variant 2's F1 as M2 (insert)
- **Source**: Variant 2, Findings, "F1: The required live verification is incomplete" (`variant-2-original.md` lines 28 to 44), narrowed by the debate (Round 2, Variant 2 rebuttal item 1; Variant 1 rebuttal item 5) and the probe (INV-005).
- **Target**: merged `## Findings`, block M2, placed after M1.
- **Rationale**: C-003 and X-002 won by Variant 2 (90% and 80%); both advocates grade it Medium; Orchestrator evidence check E2.
- **Integration point**: new block between M1 and M3, text exactly as below.
- **Risk**: Low (additive).

### Change 5: Insert Variant 2's F2 as M16 (append)
- **Source**: Variant 2, Findings, "F2: The coverage slice misses the supervision requirement" (`variant-2-original.md` lines 46 to 58).
- **Target**: merged `## Findings`, block M16, after M15.
- **Rationale**: both advocates grade it Note (Round 2, Variant 2 rebuttal item 3; Variant 1 rebuttal final table).
- **Risk**: Low (additive).

### Change 6: Add the probe additions P1 and P2 (insert new section)
- **Source**: `invariant-probe.md` INV-003 and INV-006 (UNADDRESSED, not covered by any card finding).
- **Target**: merged `## Added by the invariant probe (not from either card)`.
- **Rationale**: the protocol carries unaddressed probe items forward; they stay apart from the card findings so the merged list of card findings stays exact.
- **Risk**: Low (additive).

### Change 7: Add "Dropped and corrected" (insert new section)
- **Source**: Round 1 concessions of both advocates; Round 2 rebuttals; calibration records; Orchestrator evidence check.
- **Target**: merged `## Dropped and corrected`, text exactly as in "Merged finding texts" below.
- **Rationale**: transparency for every dropped part and every corrected citation (protocol anchor-level rule).
- **Risk**: Low (additive).

### Change 8: Merge "Checked and holds" (restructure)
- **Source**: base "Checked and holds" and Variant 2's "Checked and holds" (without its endorsement of plan lines 165-185 and 203-209 as a whole), plus the facts both advocates read live.
- **Target**: merged `## Checked and holds`, text exactly as below.
- **Rationale**: Variant 2 withdrew that endorsement (Round 2, item 2); everything else in both lists was confirmed or not contested.
- **Risk**: Low.

### Change 9: Add "Review limits" and the merged findings block (append)
- **Source**: Variant 2's "Review limits" (`variant-2-original.md` lines 76 to 80), adapted to the merge; the base's findings-block shape.
- **Target**: merged `## Review limits` and `## Findings block`.
- **Rationale**: S-002 won by Variant 2 (80%): a card must say what it did not read or run. The findings block keeps the card format the reflect caller reads.
- **Risk**: Low (additive).

## Merged finding texts (authoritative content for Changes 3 to 6)

Path conventions for the merged card (state them once under the Summary): planning-folder paths (`scripts/`, `plan/`, `xlink/`, `templates/`, `snapshots/`, `william-removal/`, `apply-log.md`, `open-issues-raw.json`) are under `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/`; "published" files are under `/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/iterations/iteration-4/`; "plan line N" is a line of the plan file `TASK-WF-planTheWorkInThe-20261215-224255.md`; `source.md` is the plan's source in the same package.

### Deviations rows (Change 2)

| ID | Source | Grade | Class | Plan location | One-line claim |
|---|---|---|---|---|---|
| M1 | reviewer-1 F1 | Blocking | Regression | Task 12 (lines 165, 171); Task 15 (line 206) | Task 15's allowed-change list and Task 12's "every differing file is classified" cannot hold: the owner moves renumber features, story ids and order numbers, add two Clay feature files and change the goal line of every Clay story file. |
| M2 | reviewer-2 F1 (board part) | Medium | missing | Task 3 (line 57); Task 4 (line 68); Task 15 (line 203) | No step reads the board Iteration value of the five moved stories, though the source asks for live reads, and line 203's "the live board read only through the checks" is false. |
| M3 | reviewer-1 F2 | Medium | Regression | Task 10 (lines 140, 144) | The rename rule turns the handoff sentence "Different owners (Clay holds #975, William holds #1082)" into a false statement that no check catches. |
| M4 | reviewer-1 F3 | Medium | Drift | Task 7 (lines 102, 104); Task 9 (line 127) | Check 21 is coded against "the history sentence of Task 9", which Task 9 gives only as an example, and Task 7 does not depend on Task 9. |
| M5 | reviewer-1 F4 | Medium | Drift | Task 9 (line 127) | The kept 6 Dec Origin test runs last and labels stories moved on 15 Dec as moved on 6 Dec; the legend is not updated. |
| M6 | reviewer-1 F5 | Medium (consumer-unknown) | missing | Task 15 (lines 203, 206) | The delete-copy has no guard for files the generator never writes, and the comparison base is not re-checked after the rebase. |
| M7 | reviewer-1 F6 | Medium | Regression | Task 2 (line 45) | The two Coder override rows get the reason "William's work was reassigned", which is false for them. |
| M8 | reviewer-1 F7 | Note | Drift | Task 5 (lines 81, 84) | `scripts/split4.sh` line 3 names William and is not in Task 5's reword list, so its grep acceptance fails until the executor fixes it. |
| M9 | reviewer-1 F8 | Note | missing | Task 10 (line 140) | No rule for William sentences about stories with no owner in SPLIT-ALL (#857, #878). |
| M10 | reviewer-1 F9 | Note | Drift | Task 3 (lines 57-60) | Coder entries need `origNumber`, the assignee shape is not fixed, and pinned author lines can shift. |
| M11 | reviewer-1 F10 | Note | Regression | Task 1 (line 31) | The plan says `check-workmap.py` runs `apply-xlink.sh` twice; it runs it once, and `cards/` is not in the snapshot. |
| M12 | reviewer-1 F11 | Note | Drift | Task 8 (line 116) | Task 8 counts distinct epics where Revision 1 says distinct owners; equal today. |
| M13 | reviewer-1 F12 | Note | Drift | Task 7 (lines 104, 109) | The QA template edit is not in the brief and leaves four of its six William lines. |
| M14 | reviewer-1 F13 | Note | Drift | Task 6 (line 93) | Cross-notes lines still sequence staying stories with #869, which becomes Later. |
| M15 | reviewer-1 F14 | Note | Drift | Task 14 (line 193) | The log date is fixed as "Tue 15 Dec 2026". |
| M16 | reviewer-2 F2 | Note | missing | Coverage record (not the plan); plan line 180 | The review's coverage matrix has no row for the supervision sentence of the source. |

### M1. Blocking. The publish comparison cannot pass on a correct rebuild
- Source: reviewer-1 F1 (calibration 0.75), confirmed by both advocates, the orchestrator's replay and the fault-finder; fix extended by probe items INV-001, INV-004 and INV-008.
- Claim: Task 15's acceptance (plan line 206) and Task 12's criterion that every differing file is classified (line 171) cannot hold on a correct rebuild. The owner moves give Clay two new Iteration 4 features, renumber Clay's features after E2-F4, change the story id or order number of many stories whose owner does not change (Clay's and Ryan's), and the reworded E2 goal changes line 5 of every Clay story file. None of these is one of the six classes (line 165) or in line 206's allowed list.
- Evidence:
  - Plan line 165 (six classes; "a differing file that fits none of these is investigated before moving on"), line 171, line 206 (allowed list: a deleted `epics/E4-swill-ib.md`, deleted `features/E4*.md`, five deleted story files, changed owner text, the README sentence, build stamps).
  - `scripts/work-map.sh:60` (sort key with Iteration 4 stories first), `:62-66` (features ordered by `plan/work-map/feature-order.tsv`, else by their best story key), `:76-83` (feature number is the feature's position in the person's list; id `E?-F<f>-S<i>`). `plan/work-map/feature-order.tsv` is empty (0 bytes). The card's `work-map.sh:47` is wrong; the rule is at line 60.
  - `scripts/epic-files4.py:86` (order counts Iteration 4 stories), `:99` (story files named by issue number), `:212-214` (goal, feature, story id and order written into each story file), `:258` (one feature file per feature id that holds an Iteration 4 story); `templates/STORY-FILE-TEMPLATE-4.md:5-6` (the goal line and "Story {{STORY_ID}}, number {{ORDER}}").
  - `plan/work-map/work-map.json`: Clay's E2-F14 is subject 12 with no Iteration 4 story and Clay has no subject 9 feature; William's E4-F2 (subject 12: #618, #313, #869) and E4-F3 (subject 9: #1157, #920) move to Clay. The published `features/` folder holds E2-F1 to E2-F13.
  - `plan/work-map/epics.tsv` row 2 (Clay's E2 goal) contains "stay with William"; Task 10 rewords it (plan line 140); published `stories/1041.md:5` prints that goal, and 84 published story files carry William on line 5.
  - Read-only replays of the ordering rule (orchestrator and both advocates; they reproduce 125 of the 129 published story ids): after the rebuild Clay has 15 Iteration 4 features instead of 13 (subject 12 becomes E2-F5, subject 9 becomes E2-F8), and 51 of the 103 Iteration 4 stories whose owner does not change get a new story id (for example #991 E2-F5-S1 to E2-F6-S1, #1209 E1-F7-S2 to E1-F7-S5). Ryan's feature numbers do not change. The exact counts come from the real run.
- Fix:
  - In Task 12 (line 165) and Task 15 (line 206), name three more classes: "feature, story or order id renumbered (same owner)"; "feature file added or its subject changed (for example E2-F14.md and E2-F15.md)"; "epic goal sentence reworded (line 5 of every Clay story file, the Clay epic file, the goal fields of stories.json and work-map.json)". Replace line 206's closed list with the same named classes. Add no open "other" class, so an unexpected deletion (for example a progress file, M6) stays visible.
  - Pin the real check in Task 12: a `jq` comparison keyed on issue key between `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json` and the rebuilt `stories.json`, expecting 5 keys removed (#869, #971, #993, #994, #995), 21 keys with a new owner (13 William to Clay, 6 William to Ryan, Coder #569 and #505 Clay to Ryan), 103 unchanged and 124 in total (Clay 71, Ryan 53); save it to `./artifacts/t12-key-compare.log` and stop on any other result.
- Debate note: Task 12 itself can proceed through its "investigated" clause; Task 15's line 206 has no such clause, which is why the grade is Blocking (an acceptance check that cannot pass).

### M2. Medium. The board Iteration value of the five moved stories is never read
- Source: reviewer-2 F1 (calibration 0.75), board part only; graded Medium by both advocates (reviewer-2 graded it Blocking); fix extended by probe item INV-005.
- Claim: The source says to read the already-true facts from the live state, but no step of the plan reads the board Iteration value of #869, #971, #993, #994 and #995, and plan line 203 tells the executor to write "the live board read only through the checks", which is false because no check reads the board.
- Evidence:
  - `source.md:11` ("Facts already true (read them from the live state, do not redo the writes)"), `source.md:13` (the five moves to Iteration 5 on the board).
  - Plan line 57 (Task 3 reads only `state,assignees` with `gh issue view`), line 68 (Task 4 states "Clay moved them to Iteration 5 on the board on 15 Dec 2026" without a read), line 203.
  - `scripts/check-workmap.py:63-83` (check 2 reads issue state and milestone with `gh issue list`, not the board) and `scripts/mapinputs.sh:31-36` (reads only the state of prerequisites outside the set); no script of the rebuild chain or either check reads the board Iteration field.
  - `apply-log.md:720-724` logs the five board moves ("board iteration/status 'Iteration 4 / Backlog' -> 'Iteration 5 / Backlog' ... 15 Dec 2026"); the plan does not cite it. A read-only board command already exists: `scripts/pull.sh:47` (`gh project item-list 2 --owner IronbellyOrg --limit 600 --format json`), which writes to the root input `board-items-raw.json`, so it must not be reused as is.
- Fix: In Task 4, before writing `plan/moved-later.tsv`, run the read-only board read with its output in `./artifacts/t4-board.json` (never `board-items-raw.json`) and its own log `./artifacts/t4-board-read.log` (Task 3's log keeps listing only `gh issue view` calls, plan line 63); stop and write the finding if any of the five is not "Iteration 5"; record "not readable" in the result file if the login lacks the `project` scope. Cite `apply-log.md:720-724` in the result file as the record of the writes. Reword plan line 203 to say what was read (the board once in Task 4; issue states and assignees in Task 3).
- Debate note: Medium, not Blocking. The five leave through the new input `plan/moved-later.tsv` (plan lines 68, 81), not through the board value; read-only board reads by both advocates on 15 Dec show all five at Iteration 5; no acceptance check fails and no output changes when the facts are true. The part about reassign rows 376 and 1261 is dropped (see "Dropped and corrected").

### M3. Medium. The rename rule makes a handoff owner sentence false
- Source: reviewer-1 F2 (calibration 0.80), evidence corrected in the debate; fix extended by probe item INV-007.
- Claim: Task 10's rule to rename William to "the new owner of that story" turns the handoff sentence "Different owners (Clay holds #975, William holds #1082)" into a false statement (both stories are Clay's after the rebuild), and neither check 15 nor Task 10's acceptance can catch it. The plan's named neutral-wording spots hold no such sentence.
- Evidence:
  - `xlink/XLINK-21.md:629` holds the sentence; it reaches the published `stories/975.md:36`, `stories/1082.md:36`, `epics/E2-clayphi.md:1168`, `WORK-MAP.md:1547` and `WORK-MAP.md:2092` (and `stories.json` and `work-map.json`). In `plan/SPLIT-ALL.tsv` #975 is Clay's, and #1082 moves to Clay (plan line 45).
  - `scripts/check-workmap.py:244-245`: check 15 matches only a name right after the bracket followed by a comma or "and", so "(Clay holds #975, ...)" never matches, and "(#1115 Clay, #1152 Clay)" passes as a set.
  - Plan line 140 (rename rule; neutral wording only for `xlink/XLINK-21.md` about line 524 and `xlink/XLINK-22.md` lines 52 and 60, which hold no "different owners" phrase), line 144 (acceptance checks only consistency with SPLIT-ALL).
- Fix: Add a rule to Task 10: where both stories of an owner-difference sentence now have one owner, rewrite it as "Same owner (X)"; name `xlink/XLINK-21.md:629` among the spots that need it. Add an acceptance grep over the rebuilt `plan/work-map/iteration-4/` that fails on any "Different owners" or "Owners differ" sentence whose two stories share an owner in `plan/SPLIT-ALL.tsv`, and on any "Same owner (X)" sentence whose two stories have different owners.
- Debate note: the card's cited lines (`xlink/XLINK-21.md:276`, `:532`, `:644`; `xlink/XLINK-22.md:124`, `:148`; `xlink/XLINK-19.md:348`; `xlink/XLINK-08.md:308`) and `xlink/XLINK-21.md:428` hold the same kind of sentence but do not reach the handoff (0 hits in the published folder and in `plan/work-map/connected.tsv`); Task 10 still edits them as planning-folder text.

### M4. Medium. Check 21 is coded against a sentence that is not fixed yet
- Source: reviewer-1 F3 (calibration 0.85).
- Claim: Task 7's new check 21 fails when README line 3 does not hold "the history sentence of Task 9 exactly once", but Task 9 gives that sentence only "for example", and Task 7 does not depend on Task 9, so the check is written against a text that may differ from what Task 9 writes.
- Evidence: plan line 102 (Task 7: "Depends on: Task 5"), line 104 (check 21), line 127 (Task 9: "for example \"on 4 Dec Leandro left the project ...\"").
- Fix: State the exact sentence (or one fixed marker substring of it) once in the plan, for example in the Constraints; have Task 9 write it verbatim into line 3 of `templates/ITERATION-README-TEMPLATE-4.md` and have check 21 in Task 7 match it verbatim.

### M5. Medium. The 6 Dec Origin label overwrites the 15 Dec one
- Source: reviewer-1 F4 (calibration 0.75), citations corrected.
- Claim: Task 9 adds the 15 Dec Origin comparison "first" and then keeps the 6 Dec comparison. `scripts/by-owner-table.py` assigns `origin` in order, so the 6 Dec test runs last and labels stories moved on 15 Dec as "moved to <owner> 6 Dec"; the legend and docstring name only the 6 Dec label.
- Evidence: plan line 127; `scripts/by-owner-table.py:14` (reads `snapshots/before-refresh-6dec/iteration-4-files/stories.json`), `:46-47` (overwrites `origin` when that snapshot's owner differs), `:28` (legend), `:6` (docstring). The card's lines 503-504 and 485 do not exist (the file has 52 lines). In that 6 Dec snapshot #313, #465, #603, #618, #920, #955, #956, #958, #961 and #973 are William's, so after the rebuild they would read "moved to Clay 6 Dec" or "moved to Ryan 6 Dec". The output `ITERATION-4-BY-OWNER.md` is a planning-folder table, not part of the pull request.
- Fix: Say the 15 Dec label wins (run the 15 Dec test after the 6 Dec test, or skip the 6 Dec test when the 15 Dec test fires); add "moved to X 15 Dec" to the legend (line 28) and the docstring (line 6); add an acceptance check that #313 (William in both snapshots before the move) and #825 (Clay in the 6 Dec snapshot, William on 15 Dec) both read "moved to Clay 15 Dec".

### M6. Medium (consumer-unknown). The delete-copy has no guard
- Source: reviewer-1 F5 (calibration 0.60); fix extended by probe items INV-002 and INV-008.
- Claim: Task 15 replaces the published folder with a copy that also deletes files the rebuild does not write, with no guard for files the generator never writes (the epic template tells each lead to keep progress in that folder), and the Task 12 comparison base is not re-checked after the rebase.
- Evidence: plan line 203 (delete-copy after `git fetch` and a rebase "when it moved"), line 206 (the `git diff --stat` part would pass a deleted progress file; only the "fit the classes" part could flag it); `templates/EPIC-FILE-TEMPLATE-4.md:10` ("Keep your progress in .dev/iterations/iteration-4/progress/{{EPIC_ID}}.md"); `scripts/epic-files4.py:207` (the generator recreates only `epics/`, `stories/` and `features/`, plus README.md, stories.json, WORK-MAP.md, work-map.json and RYAN-BOARD-ACTIONS.md). Today the folder on `origin/integration` (local ref f718c22af) and in the worktree holds only generated paths, so the risk is conditional.
- Fix: In Task 15, after the rebase and before the copy: list any path in the target folder outside README.md, WORK-MAP.md, work-map.json, stories.json, RYAN-BOARD-ACTIONS.md, `epics/`, `features/` and `stories/`, and stop and report if there is one (or exclude `progress/` from the delete); and run `diff -rq` between `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4` and the worktree folder, and stop and report if it prints anything.

### M7. Medium. A false reason on the two Coder rows
- Source: reviewer-1 F6 (calibration 0.85); graded Medium (weak) by both advocates after Round 2.
- Claim: Task 2 gives the two Coder override rows (keys 10569 and 10505) the reason "William's work was reassigned", which is false for them: they were Clay's stories and moved to Ryan.
- Evidence: plan line 45 ("same reason"); `source.md:12` ("Clay's 2 open Coder stories #569 and #505 also moved to Ryan"); `plan/SPLIT-ALL.tsv:39` (10505, Clay) and `:48` (10569, Clay). The reason lands in the rule column of `plan/SPLIT-ALL.tsv` and, through `scripts/mapinputs.sh:11`, in `plan/min50/SPLIT-S.tsv`; it reaches no published file.
- Fix: Give the two rows their own reason, for example "owner ruling 15 Dec 2026: Clay's two open Coder stories moved to Ryan (Clay approved the William plan on 15 Dec 2026)".

### M8. Note. split4.sh line 3 is not in the reword list
- Source: reviewer-1 F7 (calibration 0.70), citation corrected.
- Claim: `scripts/split4.sh` line 3 (the Leandro history sentence, "his themes and stories went to William, Ryan and Clay") names William and is not named in Task 5's reword list, so Task 5's grep acceptance fails until the executor folds it into the one 15 Dec sentence.
- Evidence: `scripts/split4.sh:2` ("among Ryan, Clay and William") and `:3`; the card's line 1 is the shebang. Plan line 81 (reword list), line 84 (grep acceptance).
- Fix: Name line 3 in Task 5's reword list and say it merges into the single 15 Dec header sentence.

### M9. Note. No rule for stories with no owner in SPLIT-ALL
- Source: reviewer-1 F8 (calibration 0.60); kept as a Note after the debate (reviewer-1's advocate first proposed Drop).
- Claim: Task 10's rename rule has no answer for `xlink/XLINK-05.md:44` and `:303`, which name William for #878 and #857, stories with no row in `plan/SPLIT-ALL.tsv`; the kept-history clause covers only history, and line 44 is a recommended action.
- Evidence: `xlink/XLINK-05.md:44` ("William writes the check so it scans the live folder ..."), `xlink/XLINK-05.md:303`; `plan/SPLIT-ALL.tsv` has no row for #857 or #878; the sentence is in 0 published files. Plan line 140.
- Fix: Allow neutral wording, or a kept mention listed in the result file, for a sentence about a story outside the plan.

### M10. Note. Task 3 details for Coder entries
- Source: reviewer-1 F9 (calibration 0.70).
- Claim: Task 3 does not say that Coder entries are read by their repository number, does not fix the shape of the written assignee objects, and pins author lines that can shift.
- Evidence: `open-issues-raw.json:5571` (`number` 10505) and `:5576` (`origNumber` 505); `:9812` and `:9817` (10569 and 569); existing assignee objects hold only `login`; plan lines 57-60 (pinned lines 10955 and 10989).
- Fix: Say the Coder calls use `origNumber`; write `{login}` objects only; check the two author values, not their line numbers.

### M11. Note. apply-xlink.sh runs once, not twice
- Source: reviewer-1 F10 (calibration 0.85).
- Claim: Plan line 31 says `scripts/check-workmap.py` runs `scripts/apply-xlink.sh` twice; it runs it once. `apply-xlink.sh` can also rewrite `cards/`, which the snapshot does not hold.
- Evidence: `scripts/check-workmap.py:294` (the only run; the docstring at `:6` says twice); `scripts/apply-xlink.sh:46-50` (calls `scripts/card-set.sh` for a new hard dependency); plan line 31 (no `cards/` in the snapshot list).
- Fix: Say "once"; add `cards/` to the snapshot list (low risk: no new dependency is expected).

### M12. Note. Distinct epics against distinct owners
- Source: reviewer-1 F11 (calibration 0.75).
- Claim: Task 8 counts distinct epics in `stories.json` where Revision 1 says distinct owners; they are equal because each owner has one epic.
- Evidence: plan line 116; `source.md:38`; `scripts/epic-files4.py:100` (each story's epic and owner come from one epic record).
- Fix: None required; optionally write "distinct owners (one epic each)".

### M13. Note. QA template scope
- Source: reviewer-1 F12 (calibration 0.75).
- Claim: The brief does not ask for an edit to `templates/QA-CHECKS-WORKMAP.txt`; the file has six lines naming William and Task 7 rewrites only the access and light-work rules, so other William lines stay.
- Evidence: `templates/QA-CHECKS-WORKMAP.txt` lines 6, 9, 10, 11, 13 and 14; plan lines 104 and 109; `source.md:18` (asks for the check-workmap.py checks and the three single mentions only).
- Fix: State the scope: either leave the file unchanged, or reword all six lines and list the edit in the result file.

### M14. Note. Cross-notes still sequence staying stories with #869
- Source: reviewer-1 F13 (calibration 0.80).
- Claim: The cross-notes lines that Task 6 leaves as written still tell staying stories (#901, #734, #788, #20013) to run in sequence with #869, which becomes Later, and they are copied into those stories' "Between people" lines.
- Evidence: `scripts/mapinputs.sh:48`, `:57`, `:58`, `:62`; `scripts/epic-files4.py:181-182`; plan line 93.
- Fix: Say so in the result file, or add "(#869 is Later)" to those lines.

### M15. Note. Fixed log date
- Source: reviewer-1 F14 (calibration 0.70).
- Claim: Task 14 fixes the log date as "Tue 15 Dec 2026", which is wrong if the run happens on another day.
- Evidence: plan line 193.
- Fix: Use the date and Central time of the run.

### M16. Note. Supervision row missing from the coverage record
- Source: reviewer-2 F2 (calibration 0.65).
- Claim: The review's coverage matrix has no row for the supervision sentence of the source; the plan itself keeps the escalation to the coordinator, so this is a gap in the review record, not in the plan.
- Evidence: `source.md:9` ("You are a supervised builder for the general IronFlow coordinator session."); `artifacts/reflect-1/reviewer-briefs/reviewer-2.md:500` (row INF-020 for source line 9 covers rebuilding and publishing only); plan line 180 (escalation to the coordinator).
- Fix: No plan change; add the supervision row to the review's coverage record.

### Probe additions (Change 6)

- P1 (from INV-003; probe severity MEDIUM). Task 13's fresh reviewer is given no `plan/moved-later.tsv`, no override rows and no names of the five moved stories, yet its checklist asks it to confirm that no story was "dropped without being one of the five moved ones". It will see #993, #994 and #995 gone from lane E2-L13 (published `epics/E2-clayphi.md:59`) and two Coder stories under a new owner, which risks a false blocking finding and a spent review round (plan lines 180 and 183 allow two rounds). Fix: add `plan/moved-later.tsv` and the 26 new rows of `plan/person-overrides.tsv` to the reviewer's paths and name the five in its checklist.
- P2 (from INV-006; probe severity LOW). After a repair round, Task 13 re-runs "the chain of Task 11 and the checks of Task 12" (plan line 180), but not Task 12's comparison, classification, counts and lane rows (lines 165, 171, 172), which Task 15 then relies on (line 206). Fix: after any repair, redo the Task 12 comparison, classification, counts and the two lane rows, and update the result file before Task 14.

### Dropped and corrected (Change 7)

- Dropped: the part of reviewer-2 F1 about reassign rows 376 and 1261 (`william-removal/reassign-rows.tsv:17-18`). The files show no plan output depends on them: #376 is Clay's in `plan/SPLIT-ALL.tsv:1` and has an empty assignee list in `open-issues-raw.json`, which check 11 accepts (`scripts/check-workmap.py:214-233`); #1261 is not in the plan or in `key-map.tsv`; and `apply-log.md:718-719` records both as moved to clayphi and read back. Both advocates dropped it in Round 2.
- No whole finding was dropped.
- Grade changes: reviewer-2 F1 from Blocking to Medium (M2); reviewer-1 F8 kept as a Note (M9); reviewer-1 F6 stays Medium (M7).
- Corrected citations: `scripts/work-map.sh:47` is line 60 (M1); `scripts/by-owner-table.py:503-504` is lines 46-47 and `:485` is line 28 (M5); `scripts/split4.sh:1` is line 2, and line 3 also names William (M8); reviewer-1 F2's seven lines do not reach the handoff, the reaching line is `xlink/XLINK-21.md:629` (M3).
- Withdrawn statements: reviewer-1 F1's "Ryan ... shifts the same way" (Ryan's feature numbers do not change; only some of his story ids and order numbers do) and its claim that Task 12 as a whole cannot pass (amendment A2: Task 12's step can continue through its "investigated" clause; its line 171 criterion still fails when the six classes are read as closed, which is part of M1); reviewer-2's reading that plan line 68 removes the stories "based on" the board field (they leave through `plan/moved-later.tsv`); reviewer-2's endorsement of plan lines 165-185 and 203-209 as holding.
- Class labels kept as written: under the reviewer brief (`artifacts/reflect-1/reviewer-briefs/reviewer-1.md:12`) "missing" is an allowed class and Regression means "plan contradicts the source or a real file", so reviewer-1's F5, F8 (missing) and F10 (Regression) labels stand.

### Checked and holds (Change 8)

- The 24 William Iteration 4 stories and the 14 Later ones match `plan/SPLIT-ALL.tsv` lines 171-194 and 195-208; Clay has 18 of the 24 keys and Ryan 6; 13 Clay keys stay after the five Iteration 5 moves; `william-removal/reassign-rows.tsv` has 23 rows (18 clayphi, 5 ironbelly), 21 of them among the 24, and #313, #825 and #1163 are not in it.
- `plan/theme-owner.tsv` rows 6 and 9 are its only William rows; every one of the 14 Later William stories is in bucket 6 or 9, so they move to Clay by theme.
- `scripts/split4.sh:52-58` order (nm, ccsession, held, override, assigned, theme) fits the plan; a later override row wins because `po[$1]` is assigned in file order; `plan/person-overrides.tsv` line 4 already has a Clay row for 10505.
- The five moved stories have no rows in `route-overrides-4.tsv`, `scope-4.tsv` or `gates.tsv`; the only `start-waits.tsv` row for them is #869; `plan/DEPENDENCIES.md` has no needs line from a staying story to any of the five.
- The planning inputs that name William are the ten XLINK files, `plan/work-map/epics.tsv`, the README template and the QA template; `cards/` has none. `scripts/by-owner-table.py:21`, `scripts/epic-files4.py:21` and `scripts/work-map.sh:158` each have one William hit; `RYAN-BOARD-ACTIONS.md` is generated and has no William text.
- The published folder and the planning copy are identical (`diff -rq` prints nothing), and HEAD equals `origin/integration` (f718c22af) with no later commit to the folder.
- Check 2 is `scripts/check-workmap.py` lines 60-83; the script prints "ALL CHECKS PASS" (line 322) and has 16 William lines; `scripts/check-handoff-regressions.py` holds `assert len(epics) == 3` at line 38.
- The plan keeps closed stories and changes checks 2 and 11 to accept closed issues and report unreadable ones (plan lines 20, 104-108; `source.md:33`, `:37`).
- The plan keeps the five as Later stories through a new input file rather than `plan/excluded.tsv`, and deletes their obsolete start-wait rows (plan lines 68-73).
- The plan keeps the required-phrase and story checks of `scripts/check-handoff-regressions.py` while replacing the fixed three-epic assertion (plan lines 116-120).
- The plan finds the lane that holds #991 by the story it contains, not by its old id, in Task 12 and in the Task 13 checklist (plan lines 165, 171, 180); the old row E2-L13 is in the published `epics/E2-clayphi.md:59` (amendment A1).
- The plan names the fork, forbids merging, and limits outward actions to the branch push, the pull request creation and the monitor's actions on that pull request (plan lines 21, 203, 207-209).
- Live facts read read-only during the debate (15 Dec): #869, #971, #993, #994 and #995 are OPEN, assigned to clayphi and at "Iteration 5" on Project 2; #376 and #1261 are OPEN and assigned to clayphi; #963 (the one prerequisite outside the set) is still OPEN, so no Starts line changes for outside reasons.
- Revision 1 is repaired: F1 to F10, the invariant-probe items and the Notes are covered; the plan uses 18 and 13, five swill-ib issues, "ALL CHECKS PASS", `--body` for pr-submit and the new snapshot as the owner baseline. The plan has no em dashes or en dashes.

### Review limits (Change 9)

- The merge read the plan, its source, both reviewer cards, both calibration records, the reviewer briefs' grading rules and the planning-folder and published files cited above. It did not read anything under `.dev/tasks/archive/`.
- Commands were read-only: `jq`, `awk`, `grep`, `diff -rq`, `git ls-tree`, `gh issue view` and `gh project item-list`. No planning script was run and nothing was written outside the adversarial output folder.
- The renumbering figures in M1 come from replays of the ordering rule of `scripts/work-map.sh`, not from a run of the scripts; they reproduce 125 of 129 published story ids, and the exact counts come from the real rebuild.
- The live reads are a point-in-time view (15 Dec 2026) by this session's login; the executor's login may differ.
- The 119-row coverage matrix of this review was not re-certified row by row.

### Findings block (Change 9)

Write one fenced block labeled `findings-v2` with one JSON object per line, ids M1 to M16, using the base card's field set (`id`, `severity`, `blocking`, `category`, `lens`, `claim`, `refs`, `citations`). Severity and blocking: M1 `CRITICAL` with `blocking: true`; M2 to M7 `MAJOR` with `blocking: false`; M8 to M16 `MINOR` with `blocking: false`. `lens` is `reflect-pre` for every line. `claim` is the one-line claim of the Deviations row. `refs` is `["INF-021"]` for M2 and `[]` for the others. Categories: M1 `unpassable-check`, M2 `missing-requirement`, M3 `contradiction`, M4 `contradiction`, M5 `other`, M6 `data-loss`, M7 `contradiction`, M8 `contradiction`, M9 `missing-requirement`, M10 `other`, M11 `contradiction`, M12 `other`, M13 `other`, M14 `other`, M15 `other`, M16 `other`. `citations` use the base card's path style (`.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/...` for the plan and `source.md`; `.dev/research/release-planning-20261127/...` for planning-folder files; `.dev/iterations/iteration-4/...` for published files) and list, with `role` (`plan` or `spec`), `path`, `line_start` and `line_end`, the first two or three evidence items of each finding exactly as cited above, with the corrected line numbers.

## Threshold and anchor preservation

Every count and threshold below must appear in the merged card with the exact value (disposition preserved-exact) unless a row says otherwise.

| Value | Source variant | Where in the merged card | Disposition |
|---|---|---|---|
| 24 William Iteration 4 stories; 14 Later | both | Checked and holds | preserved-exact |
| 18 Clay keys, 6 Ryan keys, 13 staying Clay keys | both | Checked and holds | preserved-exact |
| 23 reassign rows (18 clayphi, 5 ironbelly), 21 of them among the 24 | both | Checked and holds | preserved-exact |
| 26 new override rows | Variant 1 (plan), probe P1 | P1 | preserved-exact |
| six comparison classes (plan line 165) | Variant 1 | M1 | preserved-exact |
| 13 to 15 Clay Iteration 4 features; 51 of 103 same-owner story ids change; 125 of 129 ids reproduced | orchestrator replay (Variant 1's F1 said "at least two new feature files") | M1 | modified: the card's figures were qualitative; the replay figures replace them with the caveat that the real run sets the exact counts |
| 5 removed, 21 owner changes (13, 6, 2), 103 unchanged, 124 total, Clay 71, Ryan 53 | probe INV-004 | M1 fix | preserved-exact |
| 84 published story files with William on line 5 | probe INV-001, orchestrator check | M1 | preserved-exact |
| five moved stories (#869, #971, #993, #994, #995) | both | M1, M2 | preserved-exact |
| `apply-log.md:720-724` and `:718-719` | debate | M2, Dropped and corrected | preserved-exact |
| six William lines in the QA template (6, 9, 10, 11, 13, 14) | Variant 1 | M13 | preserved-exact |
| 16 William lines in `check-workmap.py` | Variant 1 | Checked and holds | preserved-exact |
| 52 lines in `by-owner-table.py` | debate (Variant 1 advocate, `wc -l`) | M5 | modified: the calibration record said 53; `wc -l` prints 52 |
| calibration values (C 0.80 and 0.81; per finding) | calibration records | each finding's Source line | preserved-exact |

Anchors from Variant 2 that are not carried over are listed in the next section.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base (or for omitting) |
|---|---|---|
| C-002 / X-002 | Variant 2 graded its F1 Blocking (Missing) | Both advocates moved it to Medium (Round 1 concessions; Round 2); no decision or output changes when the facts are true (Orchestrator evidence check E2). Kept as Medium M2. |
| C-004 | Variant 2's F1 also asked for live reads of reassign rows 376 and 1261 | Anchor type: requirement part (`william-removal/reassign-rows.tsv:17-18`). Omitted: no plan output depends on them, and `apply-log.md:718-719` records them read back (Round 2, both rebuttals). Listed under "Dropped and corrected". |
| C-005 / X-001 | Variant 2's Checked and holds endorsed plan lines 165-169, 165-185 and 203-209 | Withdrawn by Variant 2 (Round 2, item 2); those lines hold M1's defect. Only the parts that hold (repairs kept, lane found by the story it holds, fork and no merge) are carried into Checked and holds. |
| S-003 | Variant 2 called Regression a post-execution class and "missing" not allowed (its advocate's Round 1) | Withdrawn in Round 2; the reviewer brief allows both. |
| C-006 | Variant 2's Adherence summary (taxonomy counts: Authorized expansion 0, Necessary deviation 0, Drift 2, Regression 0) | Not carried over: it counts a different taxonomy from the brief's classes and only Variant 2's two findings; the merged Deviations table replaces it. |
| C-001 | Variant 2's narrow scope (two findings) | Base breadth kept (Variant 1 won C-001 at 95%). |
| Variant 2 header | Variant 2's model lines (header names a haiku-class model, self-report names an OpenAI model) | Not carried over; the merged card lists both source cards and leaves model identity to the calibration records and the caller's panel notes. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|---|---|---|---|
| 1 | Low | Header lacks verdict or provenance | Restore base lines 1 to 9 |
| 2 | Medium | Rows and blocks disagree on grade or class | Rebuild the table from the "Deviations rows" section of this plan |
| 3 | Medium | A corrected citation or a probe extension is lost | Re-apply the M1 and M3 to M15 texts of this plan |
| 4 | Low | M2 missing | Insert the M2 text of this plan |
| 5 | Low | M16 missing | Insert the M16 text |
| 6 | Low | Probe items lost | Insert the P1 and P2 texts |
| 7 | Low | Dropped part not explained | Insert the "Dropped and corrected" text |
| 8 | Low | Endorsement of the defective lines carried over | Use the "Checked and holds" text of this plan |
| 9 | Low | Limits or findings block missing or malformed | Rebuild from the "Review limits" and "Findings block" instructions |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-16T00:06:00Z
- Amendments after the first merge pass (orchestrator validation, 2026-12-16T00:14:00Z): A1 adds the lane bullet that the C-005 row promises to "Checked and holds"; A2 makes the Task 12 withdrawal in "Dropped and corrected" consistent with M1's claim; A3 adds the card calibration line to the Summary. The first timestamp was corrected from 00:12 to 00:06, the time the plan was approved, before the merge started at 00:07.
