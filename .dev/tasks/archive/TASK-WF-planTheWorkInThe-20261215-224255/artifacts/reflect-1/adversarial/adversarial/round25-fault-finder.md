# Round 2.5 fault-finder findings

Reviewer: independent fault-finder, Round 2.5. Everything run was read-only (jq, awk, grep, git ls-tree, git ls-remote, one `gh project item-list` read, `gh issue view` reads). No planning script was run.

Short names used below. PF = /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/ . H = /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/iterations/iteration-4/ (published handoff). "plan" = the plan file, cited by line number.

Short answer to the sufficiency question: adding one class for renumbered ids and added feature files fixes the main reason line 206 cannot pass. It is not alone enough unless a second kind of difference is also named (INV-001, the epic goal sentence in every Clay story file), and the safety net that replaces a closed list (a key-level owner comparison) should be pinned in Task 12 (INV-004).

---

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: adding one class (renumbered feature, story and order ids, plus added feature files) to Task 12 and Task 15 is enough to make plan line 206 passable on a correct rebuild.
STATUS: UNADDRESSED
SEVERITY: MEDIUM (it turns into the same Blocking defect if line 206 is read narrowly)
EVIDENCE: Plan line 140 tells Task 10 to reword every William mention in the E1 and E2 rows of PF/plan/work-map/epics.tsv. Counting William per row of that file gives E1 0, E2 1, E4 1, so the E2 goal ("... stay with William") must change. scripts/epic-files4.py:100 stores the epic goal in every story record and :212-213 writes it into every story file. Published H/stories/1041.md:5, H/stories/1043.md:5, H/stories/552.md:5 and H/stories/925.md:5 each carry the whole E2 goal sentence that names William. So after a correct rebuild all 71 Clay story files differ on line 5, also the early Clay stories whose id and order number do not change, and the goal field of stories.json and work-map.json differs. That is not an id change, not a deleted file, not the owner change of that story, not the README sentence and not a stamp. Plan line 206 lists "changed owner text", which can be stretched to cover it, but neither the plan nor the consensus text says so. E1 is not affected (its goal has no William).
SUGGESTED FIX: Name one more class in Task 12 and in line 206: "epic goal sentence reworded (line 5 of every Clay story file, the Clay epic file, and the goal field of stories.json and work-map.json)".

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: the published folder that Task 12 compares against is the same content that Task 15 overwrites after it rebases onto origin/integration.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 165 compares with the worktree folder at Task 12 time. Plan line 203 then fetches, rebases only "when it moved", and replaces the folder with a copy that deletes files; no step compares the folder again after the rebase. diff-analysis.md A-001 lists this as UNSTATED. It holds today: `git rev-parse origin/integration` and HEAD are both f718c22af19f64e29e1f54d0045cdcde874ec060, `git ls-remote origin refs/heads/integration` prints the same sha, `diff -rq PF/plan/work-map/iteration-4 H` prints nothing, and the last commits on the folder are 9b647e653, 44335ccd9, c7b3d235b. The folder on origin/integration holds only generated names (README.md, RYAN-BOARD-ACTIONS.md, WORK-MAP.md, stories.json, work-map.json, epics, features, stories). If anyone lands a change in the folder between Task 12 and Task 15, the delete-copy silently reverses it and the class test at line 206 sees that reversal as one more "changed file".
SUGGESTED FIX: In Task 15, after the rebase and before the copy, run `diff -rq` between `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4` and the worktree folder, and stop and report if it prints anything.

ID: INV-003
CATEGORY: guard_conditions
ASSUMPTION: the Task 13 reviewer can tell the five moved stories and the two Coder moves from lost stories using only the paths the plan hands it.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 180 gives the reviewer the rebuilt folder, SPLIT-ALL.tsv, work-map.json, the new snapshot, william-removal/reassign-rows.tsv and the published copy, and a checklist that says no story may be "dropped without being one of the five moved ones" without saying which five. reassign-rows.tsv has 23 rows (18 clayphi, 5 ironbelly), none for the Coder stories, and no Later information. The published lane row H/epics/E2-clayphi.md:59 reads "E2-L13 | #991 (Clay) then #993 (William) then #994 (William) then #995 (William)", so the reviewer's own lane step will see three stories gone and two Coder stories under a new owner with no record in its inputs. The likely result is a false blocking finding and a spent round; plan line 183 allows only two rounds and line 180 stops at a third.
SUGGESTED FIX: Add `plan/moved-later.tsv` and the last 26 rows of `plan/person-overrides.tsv` to the reviewer's path list (they are plan inputs, not the builder's notes) and name the five in the checklist.

ID: INV-004
CATEGORY: count_divergence
ASSUMPTION: once ids may legitimately change, the plan still has a mechanical way to prove that no story was lost or changed owner except the intended ones.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The consensus says to "keep the real check", but the plan has it only as a reviewer checklist item (plan line 180) and as prose reasons for counts (plan line 172). Plan line 157 pins only the total ("baseline minus five") and line 171 asks for classification by file name. Files give these exact numbers. Baseline Iteration 4 rows of PF/plan/SPLIT-ALL.tsv: William 24, Ryan 45, Clay 60 (129); H/stories.json: E4 24, E1 45, E2 60; H/stories holds 129 files. Key level after a correct rebuild: removed 5 (869, 971, 993, 994, 995); owner changed among the surviving stories 21 (13 William to Clay, 6 William to Ryan, 2 Coder Clay to Ryan); unchanged 103; 103 + 21 = 124 = 129 - 5. Per person: Clay 60 + 13 - 2 = 71, Ryan 45 + 6 + 2 = 53, which equals the William plan's 78 and 51 after "minus five minus two" and "plus two". All pinned counts in the plan (24, 18, 13, 6, 26 rows, 21 of 23 reassign rows, 14 Later) agree with the files; the gap is only that 21 and 103 are not pinned anywhere. With a renumber class in place, a lost story would look like "renumbered" in a file-by-file classification, because story files are named by issue number and `diff -rq` pairs by name.
SUGGESTED FIX: In Task 12 add a jq comparison keyed on issue key between the snapshot stories.json and the rebuilt one, with pinned results: 5 keys removed (the five), 21 keys with a new owner (13 Clay, 8 Ryan), 103 unchanged, 124 total; save it to `./artifacts/t12-key-compare.log`.

ID: INV-005
CATEGORY: sufficiency_challenge
ASSUMPTION: card 2 F1's fix (one read-only board read in Task 4, or a citation of apply-log.md:720-724, plus rewording plan line 203) is complete by itself.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: I read apply-log.md:720-724 myself: each of #869, #971, #993, #994, #995 is logged "board iteration/status 'Iteration 4 / Backlog' -> 'Iteration 5 / Backlog' (owner-approved move of an unstarted story, 15 Dec 2026)". I also ran the read `gh project item-list 2 --owner IronbellyOrg --limit 600 --format json` and filtered the five: all print Iteration 5 and status Backlog today; `gh auth status` lists the `project` scope, so the read works. Three details the fix leaves open. (1) PF/scripts/pull.sh:47 runs that same command but redirects it into `board-items-raw.json`, a root input file, so reusing the script would overwrite an input; the read must go to `./artifacts/`. (2) Plan line 63 says `./artifacts/t3-live-read.log` lists only `gh issue view` calls, so the board read needs its own log or that criterion reads as broken. (3) Task 4 (plan line 68) has a stop clause only for the dependency check; nothing says what to do if the board value is not Iteration 5. The facts are true today, so no output changes now.
SUGGESTED FIX: Put the board read in Task 4 with output to `./artifacts/t4-board.json`, name its own log, record "not readable" if the `project` scope is missing, and add "if any of the five is not Iteration 5, stop and write the finding" next to the existing stop clause.

ID: INV-006
CATEGORY: state_variables
ASSUMPTION: the classification of differing files made in Task 12 is still valid when Task 15 tests the copied files against "the classes of Task 12".
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 180 says that after a blocking fix the executor re-runs "the chain of Task 11 and the checks of Task 12", which does not include the comparison and classification step of Task 12 (plan line 165), the owner counts (line 172) or the quoted lane rows (line 171). The epic files, the feature files and the README carry a build stamp ({{BUILT}} appears once in each of EPIC-FILE-TEMPLATE-4.md, FEATURE-INDEX-TEMPLATE-4.md and ITERATION-README-TEMPLATE-4.md; scripts/epic-files4.py:19), and so do WORK-MAP.md (scripts/work-map.sh:140) and work-map.json ("built" field, scripts/work-map.sh:217); the story files, stories.json and RYAN-BOARD-ACTIONS.md carry none. So a repair round changes all stamped files again, and a repair can change lane ids and counts. Plan line 206 then relies on classes recorded before the repair.
SUGGESTED FIX: Add to Task 13: after any repair, redo the Task 12 comparison, the classification, the counts and the two lane rows, and update the result file before Task 14.

ID: INV-007
CATEGORY: interaction_effects
ASSUMPTION: card 1 F2's fix (a same-owner rename rule plus a grep acceptance) works together with check 15 without a gap.
STATUS: ADDRESSED (the consensus already says check 15 cannot see the sentence; the points below only tighten the grep)
SEVERITY: LOW
EVIDENCE: PF/scripts/check-workmap.py:241-243 catches "same owner (X)" when X is not the owner of both stories; :244-245 catches "different owners (A, B)" or "(A and B)" only when a name directly follows the bracket and a comma or "and" follows the name. The one sentence that reaches the handoff, PF/xlink/XLINK-21.md:629 "Different owners (Clay holds #975, William holds #1082)", uses the "holds" form, so it never matches (I read the line; H/stories/975.md:36 and H/stories/1082.md:36 carry it). The sentences that Task 10 singles out do not reach the handoff: PF/xlink/XLINK-21.md:524 ("Same owner (William), so one person can read both", pair #958 and #1150) sits in a "Direction and reason" line, and PF/scripts/apply-xlink.sh:75-79 and :85-87 carry only the Decisions, Must-take-into-account, Recommended-handling and "Decision context to carry" lines into connected.tsv and questions.tsv. After the move #958 is Ryan's (plan line 45) and #1150 has a Clay row in person-overrides.tsv, so a rewrite to "Same owner (Ryan)" there would be a false statement, but it stays in the planning folder. Interaction check: a rewrite of :629 to "Same owner (Clay)" passes check 15 (both partner prefixes become Clay after regeneration); a rewrite that keeps the "holds" form is invisible to check 15.
SUGGESTED FIX: Make the grep acceptance flag both forms in the rebuilt H: any "Different owners" or "Owners differ" sentence whose two names are equal, and any "Same owner (X)" whose two stories have different owners.

ID: INV-008
CATEGORY: interaction_effects
ASSUMPTION: the F1 class fix and the F5 delete guard do not interact badly.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The delete-copy removes only files absent from the rebuilt folder. The rebuild deletes 16 files by name: epics/E4-swill-ib.md, features/E4.md, features/E4-F1.md to E4-F9.md (10 files) and the five story files 869, 971, 993, 994, 995. Everything else on origin/integration is a generated name (git ls-tree of origin/integration .dev/iterations/iteration-4 shows only README.md, RYAN-BOARD-ACTIONS.md, WORK-MAP.md, stories.json, work-map.json and the three folders). The only non-generated path that could exist later is `progress/` (PF/templates/EPIC-FILE-TEMPLATE-4.md line 10), and it would still fail the line 206 class test as long as the class list stays closed.
SUGGESTED FIX: Keep the new class as a named kind (renumbered ids, added feature files, epic goal sentence) and add no "other" class, so a deleted `progress/` file stays visible.

ID: INV-009
CATEGORY: count_divergence
ASSUMPTION: the counts the plan pins agree with the files and with each other.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Checked against PF/plan/SPLIT-ALL.tsv, PF/william-removal/reassign-rows.tsv, PF/plan/theme-owner.tsv, PF/plan/work-map/start-waits.tsv and H. 24 William Iteration 4 rows (313, 465, 603, 618, 825, 869, 920, 939, 955, 956, 958, 961, 971, 973, 993, 994, 995, 1082, 1141, 1153, 1157, 1162, 1163, 1215); Clay keys 18 and Ryan keys 6 as in plan line 45; 13 Clay keys stay after removing 869, 971, 993, 994, 995 (plan line 159); 26 new override rows = 24 + 10569 + 10505, Clay 18 and Ryan 8; reassign-rows.tsv has 23 rows (18 clayphi including 376 and 1261, 5 ironbelly), 21 of them among the 24, and 313, 825, 1163 absent (plan line 50); 14 Later William rows (322, 487, 489, 531, 560, 561, 562, 672, 678, 924, 1152, 1158, 1159, 1169), every one with bucket 6 or 9, so theme rows 6 and 9 (William in theme-owner.tsv) move all 14 to Clay; start-waits.tsv has a row for 869 (and 8 others); published file counts 129 stories, 3 epic files, E2-L13 holds #991, #993, #994, #995. Live reads: #313 OPEN clayphi, #825 CLOSED swill-ib, #1163 CLOSED swill-ib, #672 CLOSED swill-ib, #927 OPEN clayphi, Coder #569 and #505 OPEN ironbelly. The raw file counts also hold: five swill-ib assignee lines (499, 650, 748, 1108, 3290) and two author lines (10955, 10989); Coder entries are keyed by `number` 10505 and 10569 with `origNumber` 505 and 569 (the consensus Note F9). `jq . open-issues-raw.json` reproduces the file byte for byte, so plan line 61's "changes only inside assignees arrays" is achievable. No divergence found.
SUGGESTED FIX: None. (Pin 21 and 103 as in INV-004.)

ID: INV-010
CATEGORY: state_variables
ASSUMPTION: a check or reviewer step in Tasks 11 to 13 relies on a story, feature, lane or order id that the renumbering changes.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Plan line 159 (links by issue key), line 165 and line 171 (the old row E2-L13 is read from the old file; the new row is found by the story it holds), line 180 (lane found by #991, owner counts from stories.json, baseline by issue key), PF/scripts/check-handoff-regressions.py:12-27 (keyed by `story["key"]` and the key map) and PF/scripts/check-workmap.py:116-125 (lanes from the data) all key on issue numbers or read ids from the same build. Story files are named by issue number (scripts/epic-files4.py:99), so no file is renamed; renumbering shows up only as changed content, which is the F1 problem and nothing more. The one place that prints ids for display, PF/scripts/by-owner-table.py:49, takes them from the rebuilt stories.json.
SUGGESTED FIX: None.

ID: INV-011
CATEGORY: collection_boundaries
ASSUMPTION: no epic, feature or lane is left empty or at one element in a way that breaks a generator or check.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The lane E2-L13 shrinks from four stories to one (#991); #991 has no Iteration 4 prerequisite (PF/plan/DEPENDENCIES.md lines 27-31 and 76 name the five only as the dependent side or on each other), so check 5 still sees "start now", and a one-story lane is a normal case in PF/scripts/work-map.sh:194. Clay's E2-F7 keeps 2 of its 4 Iteration 4 stories after the two Coder stories leave (10583 and 10432; `jq` over work-map.json); the subject 12 feature gains #618 and #313 and the subject 9 feature gains #920 and #1157, so no feature that had an Iteration 4 story loses all of them. Ryan already has the features for subject 15 (E1-F3) and subject 11 (E1-F7), so no Ryan feature file is created from nothing. Both epics keep stories (Clay 71, Ryan 53), so the new assertion of Task 8 (epic files equal distinct epics in stories.json) holds; it would break only for an owner with zero Iteration 4 stories, because PF/scripts/epic-files4.py:241-242 still writes an epic file with "No story in Iteration 4". The cross-notes lines that still tell #901, #734, #788 and #20013 to run in sequence with #869 (PF/plan/work-map/cross-notes.tsv lines 9, 18, 19, 23) reach their story files through scripts/epic-files4.py:181-182; that is the consensus Note F13. No story needs any of the five (DEPENDENCIES.md has no needs line whose left side is a staying story).
SUGGESTED FIX: None.

---

Unchecked by me: the exact number of renumbered files (both advocates' replays differ and none ran the real scripts); whether Ryan's feature ids stay unchanged after Ryan gains 8 stories (the advocates say yes; I did not replay it); why check 12 fails on its first run (the files do not show the mechanism); the pull request side (Task 15) was not run.

Summary: 11 findings. UNADDRESSED 6 (MEDIUM 4: INV-001, INV-002, INV-003, INV-004; LOW 2: INV-005, INV-006). ADDRESSED 5 (all LOW: INV-007 to INV-011). HIGH 0. No finding contradicts the consensus; INV-001 and INV-004 qualify the F1 fix, and INV-003 is a new guard for Task 13.


