persona: analyzer
model_class: sonnet
model: claude-sonnet-5-5
model_observed: claude-gw-tier1b[1m] (launch alias sonnet in this workspace; matches the card's self-report)
reviewer_id: t5a-1

verdict: FAIL

Short version: the plan repairs the Revision 1 findings, but one acceptance check cannot pass on a correct rebuild (F1). Five Medium defects and several Notes remain.

## Deviations

| ID | Grade | Label | Class | Plan location | One-line claim |
|---|---|---|---|---|---|
| F1 | Blocking (Decision) | HIGH | Regression | Task 12 (plan lines 165, 171); Task 15 acceptance (line 206) | The six comparison classes and the publish acceptance cannot hold: the rebuild adds Clay feature files and renumbers feature, story and order ids. |
| F2 | Medium | MEDIUM | Regression | Task 10 (lines 140, 144) | The plain rename of William to the new owner makes "Different owners" sentences false for pairs that now share an owner, and the acceptance check cannot catch it. |
| F3 | Medium | MEDIUM | Drift | Task 7 (lines 102, 104) vs Task 9 (line 127) | Check 21 is built against "the history sentence of Task 9", but Task 9 gives only an example, and Task 7 does not depend on Task 9. |
| F4 | Medium | MEDIUM | Drift | Task 9, by-owner-table.py (line 127) | The order of the 15 Dec and 6 Dec Origin comparisons is not fixed, so a wrong "moved to Clay 6 Dec" label is likely. The legend is not updated either. |
| F5 | Medium | MEDIUM | missing | Task 15 (line 203) | The delete-copy has no guard for files the generator does not write, such as the `progress/` folder the epic template tells leads to use (consumer-unknown). |
| F6 | Medium | LOW | Regression | Task 2 (line 45) | The two Coder override rows reuse a reason ("William's work was reassigned") that is false for them. |
| F7 | Note | LOW | Drift | Task 5 (lines 81, 84) | `split4.sh` line 3 names William and is not in the reword list, so Task 5's grep acceptance fails until the executor fixes it. |
| F8 | Note | LOW | missing | Task 10 (line 140) | There is no rule for William sentences about stories that have no owner in SPLIT-ALL (#857, #878). |
| F9 | Note | LOW | Drift | Task 3 (lines 57, 60) | `number` is the plan key and `origNumber` the repository number. `gh` assignee objects may carry extra fields, and the pinned line numbers will shift. |
| F10 | Note | LOW | Regression | Task 1 (line 31) | The plan says `check-workmap.py` runs `apply-xlink.sh` twice, but the code runs it once. `cards/` is also left out of the snapshot. |
| F11 | Note | LOW | Drift | Task 8 (line 116) | The assertion counts distinct epics, where Revision 1 says distinct owners. They are equal here. |
| F12 | Note | LOW | Drift | Task 7 (lines 104, 109) | The `QA-CHECKS-WORKMAP.txt` edit is not in the brief, and the acceptance covers only two of its six William lines. |
| F13 | Note | LOW | Drift | Task 6 (line 93) | Cross-notes lines left as written still tell staying stories to run in sequence with #869, which is now Later. |
| F14 | Note | LOW | Drift | Task 14 (line 193) | The dated entry fixes "Tue 15 Dec 2026". |

## Findings

**F1. Blocking (Decision). The comparison classes and the publish acceptance cannot hold.**
- Claim: Task 12 requires every differing file to fall in six classes (owner change, E4 removal, moved to Iteration 5, README sentence, lane or count change, build stamp only). Task 15 requires the changed files to fit them. The rebuild will also produce renumbered ids and new feature files.
- Evidence:
  - `work-map.sh:56-70` sets each feature number to its position in the person's feature list, ordered by best story key. It writes `E?-F<f>-S<i>`, and `s['order']` counts in that order (`epic-files4.py:82-86`).
  - Clay's feature list in `work-map.json` has no subject-9 feature. E2-F14 (subject 12, lines 6674-6676) has no Iteration 4 story today.
  - The published features folder holds only E2-F1 to E2-F13.
  - The Clay stories that stay in Iteration 4 sit in subject 9 (#920 and #1157, `SPLIT-ALL.tsv` lines 177 and 191), subject 12 (#313 and #618, lines 171 and 174) and subjects 4, 6, 7, 8, 10 (`SPLIT-ALL.tsv` lines 173, 175, 178, 179 and others).
  - Iteration 4 stories sort first (`ii=0`, `work-map.sh:47`). Clay therefore gains at least two new feature files, the features after them renumber, and story ids and order numbers shift. Ryan gains eight stories and shifts the same way.
- Consequence:
  - Many Clay story files, feature files and both epic files differ from the published copy with an unchanged owner. They fit none of the six classes.
  - Task 12's "every differing file is classified" criterion (line 171) cannot pass.
  - Task 15's "changed handoff files fit the classes" criterion (line 206) lists only deleted E4 files, deleted story files, owner text, the README sentence and stamps. Added feature files and renumbered ids fail it.
  - Task 12 line 165 says only "investigate", with no outcome.
- Fix:
  - Add a seventh class to Task 12, "feature, story or order id renumbering, added feature file, lane id change". Say that Clay's and Ryan's story, feature and epic files are expected to change under it.
  - Add added feature files and renumbered pages to Task 15's allowed list.
  - Keep the real check: no story lost or changed its owner except the 24, plus the 2 Coder moves and the 5 moved to Iteration 5.

**F2. Medium. Mechanical rename makes owner statements false.**
- Claim: Task 10 says to change each William sentence to "the new owner of that story". Many sentences say "Different owners" or "Owners differ" about pairs where both stories now belong to Clay or both to Ryan.
- Evidence:
  - `XLINK-21.md:276` (#733 Clay, #1082 William to Clay).
  - `XLINK-21.md:644` (#984 Clay, #1215 to Clay).
  - `XLINK-21.md:532` (#1037 Clay, #1150 Clay).
  - `XLINK-22.md:124` (#1115 Clay, #1152 to Clay).
  - `XLINK-22.md:148` (#956 to Ryan, #1047 Ryan).
  - `XLINK-19.md:348` (#869 to Clay, #1101 Clay).
  - `XLINK-08.md:308` (#917 Clay, #924 to Clay).
  - Check 15 (`check-workmap.py:244-245`) flags only "different owners (X, Y)" when the two names differ from the real owners as a set. "Clay, Clay" against two Clay stories passes.
  - Task 10's acceptance (line 144) asks only that names be consistent with SPLIT-ALL.
- Consequence: Story files tell a Clay agent that the owners differ and to settle scope with another person, when the same person owns both. The acceptance check passes anyway.
- Fix:
  - Add a rule: where both stories now have one owner, rewrite to "Same owner (X)".
  - Add an acceptance grep that no "different owners" or "owners differ" sentence names two stories with the same owner in SPLIT-ALL.

**F3. Medium. Check 21 depends on an undefined sentence.**
- Claim: Task 7 (depends only on Task 5) makes check 21 fail unless line 3 "holds the history sentence of Task 9 exactly once". Task 9 gives the sentence only as "for example".
- Evidence: plan lines 102 and 104, and line 127 ("for example ...").
- Consequence: Check 21 gets coded against a text that does not exist yet. The mismatch shows up only at Task 12, which forces a rework of Task 7.
- Fix: Fix the exact sentence, or one fixed marker substring, in one place. Put it in Task 7, have Task 9 use it, and add "Depends on: Task 9".

**F4. Medium. The two Origin comparisons can contradict each other.**
- Claim: Task 9 says to apply the 15 Dec comparison and then "keep the existing 6 Dec comparison". The code assigns `origin` in sequence, so the later test wins.
- Evidence:
  - `by-owner-table.py:503-504` overwrites `origin` whenever the 6 Dec snapshot owner differs.
  - #313 was William in the 6 Dec-era snapshot (`person-overrides.tsv` line 37, owner ruling 4 Dec). It is Clay after the rebuild, so it would read "moved to Clay 6 Dec".
  - Every story William held before 6 Dec behaves the same way.
  - The legend (`by-owner-table.py:485`) lists only the 6 Dec label.
- Consequence: The shareable table (`ITERATION-4-BY-OWNER.md`) carries false move dates. The plan has no acceptance check on it.
- Fix:
  - Say the 15 Dec label wins, so the 15 Dec test runs last.
  - Add "moved to X 15 Dec" to the legend.
  - Add one check on #313 and #825.

**F5. Medium. The delete-copy has no guard (consumer-unknown).**
- Claim: Task 15 replaces the folder "with a copy that also deletes files that no longer exist".
- Evidence:
  - `templates/EPIC-FILE-TEMPLATE-4.md:10` tells each lead to keep progress in `.dev/iterations/iteration-4/progress/{{EPIC_ID}}.md`.
  - Iteration 4 started on 7 Dec (README line 3).
  - The worktree HEAD has no such file, but I could not read `origin/integration`, which Task 15 rebases onto first.
- Consequence: A merged progress file would be deleted by the copy. Task 15's acceptance would flag it only if run against the rebased tree.
- Fix:
  - Exclude `progress/` from the delete.
  - Or stop and report when the target holds a file the generator never writes (`README.md`, `WORK-MAP.md`, `work-map.json`, `stories.json`, `RYAN-BOARD-ACTIONS.md`, `epics/`, `features/`, `stories/`).

**F6. Medium. False reason for the Coder rows.**
- Claim: Task 2 gives keys 10569 and 10505 the "same reason", which is "William's work was reassigned".
- Evidence: Plan line 45. Source brief line 12: these were Clay's stories moved to Ryan. `SPLIT-ALL.tsv` lines 39 and 48 show both as Clay.
- Consequence: The rule column of `SPLIT-ALL.tsv` states a false reason. It does not reach the handoff.
- Fix: Give these two rows their own reason, for example "owner ruling 15 Dec 2026: Clay's workspace platform stories moved to Ryan".

**F7. Note.**
- `split4.sh:3` reads "his themes and stories went to William, Ryan and Clay", and line 1 names William too. Neither is in Task 5's reword list. Task 5's acceptance allows only the one 15 Dec sentence and the jq line, so it fails until the executor merges line 3 into that sentence.
- Name line 3, and say whether the jq comment may name swill-ib.

**F8. Note.** `XLINK-05.md:44` and `XLINK-05.md:303` name William for stories (#878, #857) that have no row in `SPLIT-ALL.tsv`. There is no "new owner" to write. Add a rule: neutral wording, or the story's current owner from the card.

**F9. Note.**
- In `open-issues-raw.json`, `number` is the plan key (line 5571 is 10505, line 9812 is 10569) and `origNumber` the repository number (lines 5576 and 9817). Say the Coder calls use `origNumber`.
- Existing assignee objects hold only `login`. Write `{login}` only, so "changes only inside assignees arrays" stays clean.
- The pinned lines 10955 and 10989 can shift after a rewrite. Check the author values, not the line numbers.

**F10. Note.**
- `check-workmap.py:294` runs `apply-xlink.sh` once (the docstring at line 6 says twice). Fix the wording in Task 1.
- `apply-xlink.sh:46-50` can rewrite `cards/` through `card-set.sh` for a new hard dependency, and `cards/` is not in the snapshot. No new dependency is expected, so this is a low risk.

**F11. Note.** Revision 1 F2 (`source.md:38`) says "distinct owners". Task 8 uses distinct `story["epic"]`. They are equal here, since each epic has one owner (`epic-files4.py:100`).

**F12. Note.**
- The brief does not ask for any edit to `templates/QA-CHECKS-WORKMAP.txt`.
- It holds six long William lines (6, 9, 10, 11, 13, 14), mostly old "William 4" and "Leandro 18" counts.
- Task 7 touches two rules, so stale William lines would remain. Leave the file alone or state the scope.

**F13. Note.**
- `mapinputs.sh:48`, `57`, `58` and `62` tell stories to run in sequence with #869. `epic-files4.py:182` copies them into the staying stories' "Between people" lines.
- Task 6 leaves them as written. This is harmless but slightly misleading, so say so in the result file.

**F14. Note.** Task 14 fixes the date as "Tue 15 Dec 2026". If the run is on another day, the entry is wrong. Use "the date and Central time of the run".

## Checked and holds

- The 24 William Iteration 4 stories and the 14 Later ones match `SPLIT-ALL.tsv` lines 171-194 and 195-208. Clay has 18 keys and Ryan 6. `reassign-rows.tsv` has 23 rows (18 clayphi, 5 ironbelly), and rows 376 and 1261 are not William plan stories. After the five Iteration 5 moves, 13 Clay keys stay.
- `theme-owner.tsv` rows 6 and 9 are the only William rows in that file (grep).
- `person-overrides.tsv` already has a Clay row for 10505 (line 4), so a later Ryan row wins. 10569 is Clay by theme 15 (`SPLIT-ALL.tsv` line 48).
- `split4.sh:52-58` order (nm, ccsession, held, override, assigned, theme) fits the plan. A later override beats an earlier one, because `po[$1]` is assigned in file order. Dropping swill-ib from `nm` and from the jq filter together keeps #672, #961 and #973 from becoming "Other (swill-ib)".
- The five moved stories have no rows in `route-overrides-4.tsv`, `scope-4.tsv` or `gates.tsv`, so `epic-files4.py:116` will not abort. The only `start-waits.tsv` row for them is #869 (line 2). `DEPENDENCIES.md` lines 27-31 and 76 match the plan's needs lines.
- The William mentions in the planning inputs are limited to the ten XLINK files, `epics.tsv`, the README template and the QA template. `cards/` has none, so the plan's file list is complete.
- `by-owner-table.py:21`, `epic-files4.py:21` and `work-map.sh:158` each have one William hit, as Task 9 says. `RYAN-BOARD-ACTIONS.md` is generated (`epic-files4.py:273`) and has no William text.
- The published folder and the planning copy have the same build stamp (README line 3, "Generated Mon 07 Dec 2026 12:34"). The required phrases of `check-handoff-regressions.py` sit in the epic template. Line 38 holds `len(epics) == 3` and line 50 the print, as Task 8 says.
- Check 2 is lines 60-83. `check-workmap.py:322` prints "ALL CHECKS PASS". `check-workmap.py` has 16 William lines (grep count 16).
- The old lane row (E2-L13: #991 then #993 then #994 then #995) is in `lanes.tsv` lines 126-129.
- Revision 1 coverage:
  - F1 to F10, the invariant-probe items and the Notes are all repaired or not repeated.
  - The plan uses 18 and 13 (not 17), five swill-ib issues, "ALL CHECKS PASS", `--body` for pr-submit, and the new snapshot as the owner baseline.
- The plan has no em dashes or en dashes (grep count 0).

## Findings block

```findings-v2
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12's six comparison classes and Task 15's allowed-change list cannot hold: the rebuild adds Clay feature files (new subject 9 and 12 features) and renumbers feature, story and order ids for Clay and Ryan, which fit no class.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":165,"line_end":165,"quote":"classify every differing file in the result file as one of: owner change, E4 removal, moved to Iteration 5, README sentence, lane or count change, build stamp only"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":171,"line_end":171},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":206,"line_end":206},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/work-map.sh","line_start":56,"line_end":70},{"role":"spec","path":".dev/research/release-planning-20261127/plan/work-map/work-map.json","line_start":6674,"line_end":6676}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 10's rename rule yields false 'Different owners' sentences for pairs that now share an owner, and its acceptance and check 15 cannot catch it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":140,"line_end":144},{"role":"spec","path":".dev/research/release-planning-20261127/xlink/XLINK-21.md","line_start":276,"line_end":276,"quote":"Different owners (Clay holds #733, William holds #1082)"},{"role":"spec","path":".dev/research/release-planning-20261127/xlink/XLINK-22.md","line_start":124,"line_end":124},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/check-workmap.py","line_start":244,"line_end":245}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Check 21 in Task 7 matches 'the history sentence of Task 9', but Task 9 gives only an example sentence and Task 7 does not depend on Task 9.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":102,"line_end":104},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":127,"line_end":127,"quote":"for example \"on 4 Dec Leandro left the project"}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 9 does not say which Origin comparison wins; the kept 6 Dec test runs last and relabels stories moved on 15 Dec (for example #313) as 'moved to Clay 6 Dec'; the legend is not updated.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":127,"line_end":127},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/by-owner-table.py","line_start":503,"line_end":504},{"role":"spec","path":".dev/research/release-planning-20261127/plan/person-overrides.tsv","line_start":37,"line_end":37}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"data-loss","lens":"reflect-pre","claim":"Task 15's delete-copy has no guard for files the generator does not write, such as the progress folder the epic template tells leads to use; a merged progress file would be deleted (consumer-unknown).","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":203,"line_end":203,"quote":"a copy that also deletes files that no longer exist"},{"role":"spec","path":".dev/research/release-planning-20261127/templates/EPIC-FILE-TEMPLATE-4.md","line_start":10,"line_end":10,"quote":"Keep your progress in .dev/iterations/iteration-4/progress/{{EPIC_ID}}.md"}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 2 gives the Coder stories 10569 and 10505 the reason 'William's work was reassigned', which is false for them (they were Clay's and moved to Ryan).","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":45,"line_end":45},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/source.md","line_start":12,"line_end":12}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"split4.sh line 3 (Leandro history sentence naming William) is not in Task 5's reword list, so the grep acceptance for exactly two hit kinds fails until the executor merges it into the one 15 Dec sentence.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":81,"line_end":84},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/split4.sh","line_start":3,"line_end":3}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 10 has no rule for William sentences about stories with no owner in SPLIT-ALL (#857, #878), where 'the new owner' does not exist.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":140,"line_end":140},{"role":"spec","path":".dev/research/release-planning-20261127/xlink/XLINK-05.md","line_start":303,"line_end":303}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 does not tie the gh issue number to origNumber for Coder entries, does not fix the assignee object shape, and pins author lines 10955 and 10989 that can shift after the rewrite.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":57,"line_end":60},{"role":"spec","path":".dev/research/release-planning-20261127/open-issues-raw.json","line_start":5571,"line_end":5576}]}
{"id":"F10","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 1 says check-workmap.py runs apply-xlink.sh twice, but the code runs it once (the docstring says twice); the snapshot also omits cards/, which apply-xlink.sh can rewrite for a new hard dependency.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":31,"line_end":31},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/check-workmap.py","line_start":294,"line_end":294},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/apply-xlink.sh","line_start":46,"line_end":50}]}
{"id":"F11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 8 counts distinct epics where Revision 1 F2 says distinct owners; they are equal today because each epic has one owner.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":116,"line_end":116},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/source.md","line_start":38,"line_end":38}]}
{"id":"F12","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Editing templates/QA-CHECKS-WORKMAP.txt is not in the brief; the file has six old William lines and the acceptance covers only two rules, leaving stale William counts.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":104,"line_end":109}]}
{"id":"F13","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Cross-notes lines left as written still tell staying stories to run in sequence with #869, which Task 4 moves to Later.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":93,"line_end":93},{"role":"spec","path":".dev/research/release-planning-20261127/scripts/mapinputs.sh","line_start":57,"line_end":58}]}
{"id":"F14","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 14 fixes the log date as Tue 15 Dec 2026, which is wrong if the run happens on another day.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261215-224255/TASK-WF-planTheWorkInThe-20261215-224255.md","line_start":193,"line_end":193}]}
```

reviewer_model_self_report: claude-gw-tier1b[1m] (Claude, running as the analyzer-persona Tier 2 reviewer, read-only)
