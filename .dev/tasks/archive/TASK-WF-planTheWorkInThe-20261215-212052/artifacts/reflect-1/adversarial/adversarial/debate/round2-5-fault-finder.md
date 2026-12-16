# Round 2.5 Invariant Probe: Fault-Finder

Scope: the emerging consensus of the Round 2 debate (16 merged findings, 21 debate points).

## CATEGORY 1: STATE VARIABLES

Probe notes: all live reads below were read-only (`gh issue view`, `gh issue list`, `jq`, `diff`, `cmp`, `date`). Nothing under the planning folder was written.

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: The consensus row "Task 3 live refresh writes swill-ib into closed #825 and #1163" assumes those two are the only places where the live GitHub state still holds swill-ib once Task 3 runs. The consensus also assumes Task 2's key list is what brings a closed story into Task 3's refresh.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: A third closed story holds swill-ib live: #672 (Later, not in Task 2's key list). Live reads in this probe: 672 CLOSED swill-ib; 825 CLOSED swill-ib; 1163 CLOSED swill-ib; 927 OPEN clayphi. `jq` over open-issues-raw.json lists the issues whose assignees include swill-ib: 973, 961, 956, 927, 672 (five), and shows 825 and 1163 with empty assignee lists. Task 3 (plan line 56) refreshes "every issue in the file whose assignees include swill-ib", so #672 is in scope by that clause alone and gets its live list (swill-ib) written back. The plan already knows #672 keeps the assignee: Task 6 acceptance (plan line 95) says "672 included, after the swill-ib assignee is ignored". Check 11 loops over every story (`check-workmap.py:223-232`, `for k, s in by.items()`), and #672 is a story (SPLIT-ALL row 202, Later, William). Task 8 (plan line 113) makes any swill-ib assignee in the file a failure, and the Constraints (plan line 20) forbid any GitHub write, so the live assignee of a closed issue cannot be cleared. Result: a fix scoped to #825 and #1163 still leaves swill-ib in the file (grep non-zero) and a check 11 failure for #672.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: "./artifacts/tN-*.log" and "./artifacts/t14-pr-body.md" name the package's own artifacts folder (`.dev/tasks/to-do/<id>/artifacts/`), which is the folder `git add .dev/tasks` stages.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 19 tells the executor to run every script from the planning folder, and Task 14 runs in the IronClaude worktree root. A relative `./artifacts/` therefore resolves to the planning folder's `artifacts/` (Tasks 3 to 12) or to the worktree's project-root `artifacts/` (Task 14). The user's rule 4 says the project-root `artifacts/` "is a different folder and is never staged". The plan does not anchor the path. Plan lines using it: 61, 71, 82, 94, 137, 152, 154, 169, 187, 193. Only line 137 adds "in this package". Effect: logs that Tasks 3, 10 and 11 call evidence (`t3-live-read.log`, `t11-check-workmap-run1.log`) may land where nobody stages them, and Task 14's acceptance bullet (plan line 193) cites `./artifacts/t14-commands.log`.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: `snapshots/before-william-removal-15dec/` has the same relative layout as the files the plan changes, so "copy every file the snapshot lacks ... with the same relative paths" (Task 1) and "the first lines match `snapshots/before-william-removal-15dec/` or the new snapshot" (Task 2) are well defined.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `ls snapshots/before-william-removal-15dec` shows a flat layout: PLAN.md, assignee-exceptions.tsv, person-overrides.tsv, reassign-rows.tsv, theme-owner.tsv, evidence-1210/, issues-live/. There is no `plan/` folder, no `open-issues-raw.json`, no scripts, xlink or templates. `cmp` shows the three tsv copies are byte-identical to `plan/assignee-exceptions.tsv`, `plan/person-overrides.tsv` and `plan/theme-owner.tsv` today. The older snapshot `snapshots/before-refresh-6dec/` is the layout the plan assumes (it holds `plan/`, `cards/`, `xlink/`, `open-issues-raw.json`, `key-map.tsv`, `iteration-4-files/`). A loop that tests `snapshots/before-william-removal-15dec/plan/person-overrides.tsv` finds nothing and copies a second time (harmless), but Task 3's "diff against the snapshot copy" (plan line 60) has no 15 Dec copy of open-issues-raw.json at all and relies on Task 1's new folder. This is the same root as the consensus row on Task 9's missing `iteration-4-files/stories.json`, but it is wider than that one path.

ID: INV-004
CATEGORY: state_variables
ASSUMPTION: The run happens on Tue 15 Dec 2026 Central, so "Tue 15 Dec 2026, Central time of the run" (Task 13) is true when written.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: `date` in this probe: Tue Dec 15 22:07 UTC 2026, which is Tue 15 Dec 2026 16:07 CST. The session context carries two conflicting date stamps (2026-12-16 in one reminder, 2026-12-15 in the system prompt). A plan of 14 tasks with a reviewer loop and a pull request monitor can cross midnight Central. The fact dates in the text ("on 15 Dec William left") stay true; only the log-entry heading and the file names ending `-15dec` would no longer match the run date. Plan lines 177, 164, 124.

No finding for these state checks: (1) `jq . open-issues-raw.json | cmp - open-issues-raw.json` reports identical, so Task 3's "changes only inside assignees arrays" is achievable by a jq rewrite. (2) The last byte of `plan/person-overrides.tsv`, `PROCESS.md`, `apply-log.md`, `plan/assignee-exceptions.tsv`, `plan/theme-owner.tsv` and `plan/work-map/epics.tsv` is a newline (0a), so an appended row cannot fuse with the last existing row. (3) `diff -rq plan/work-map/iteration-4 <worktree>/.dev/iterations/iteration-4` printed nothing, so Task 1's baseline acceptance holds today. (4) `scripts/check-handoff-regressions.py plan/work-map/iteration-4` prints PASS today (129 story contracts), so no repair named in the Constraints is already broken.

## CATEGORY 2: GUARD CONDITIONS

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: Once #869 leaves Iteration 4 (Tasks 4 and 6), nothing else in the check suite still depends on #869 being an Iteration 4 story. Task 4's guard (read `plan/DEPENDENCIES.md` for needs-lines) is taken to be the full list of places a moved story is referenced.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: `plan/work-map/start-waits.tsv` line 2 holds a row for #869 ("after the owner records #20013's decisions ..."). Check 5 (`check-workmap.py:130-132`) builds `waits` from that file and appends "#k is in start-waits.tsv but not in Iteration 4" for every key outside `i4`. After Task 6 and Task 10, #869 is Later, so check 5 fails. No task edits `start-waits.tsv`: Task 4 only creates `plan/moved-later.tsv`, Task 5 names `epics.tsv` and ten xlink files. The generated files hide the problem because `mapinputs.sh:26` applies a start-wait only when the story is "Y", so the page output looks right and only check 5 shows it. The row is a mechanical delete and Task 11's repair clause (plan line 149, "any other failure is fixed at its source") covers it, so by the consensus's own rule it is a Medium row, not blocking. It is a defect that sits in the same check suite as the consensus rows and neither card names it. The other keys of the file (820, 10546, 10391, 10373, 20006, 1142, 20004, 553) are not moved stories. `gates.tsv` has no row for 869, 971, 993, 994 or 995 (grep), so check 8 is not affected.

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: Task 4's guard ("confirm from `plan/DEPENDENCIES.md` that no story staying in Iteration 4 needs any of the five", plan line 67) is enough to decide that the five can leave the handoff without leaving stale instructions behind.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The DEPENDENCIES.md part of the guard is correct: grep of `plan/DEPENDENCIES.md` for the five keys gives only lines 27 to 31, 61 and 76, all about #993, #994, #995 needing #991 or each other, as Task 4 says; `overlap/OVERLAP-REPORT.md` has no pair block naming any of the five. But `scripts/mapinputs.sh` writes `plan/work-map/cross-notes.tsv` from a heredoc (`mapinputs.sh:39-71`), and lines 48, 57, 58 and 62 name #869 as a story to run in sequence with staying Iteration 4 stories (#901, #734, #788, #20013). `work-map.sh:172` prints those lines under "Between people" and `epic-files4.py:29` reads the file for the epic pages. The rebuilt handoff would still tell the owners of #734 and #788 to sequence with #869, which is no longer their iteration's work. It is not a pass or fail item, and a hand edit of `cross-notes.tsv` would be overwritten at the next `mapinputs.sh` run, so the repair belongs in the heredoc that Task 7 already edits.

ID: INV-007
CATEGORY: guard_conditions
ASSUMPTION: Task 14's acceptance bullet "the `gh` write calls of the task are only the push and the pull request creation, listed in `./artifacts/t14-commands.log`" holds when the task runs `/sc:pr-submit --monitor 3`.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Plan line 187 runs `/sc:pr-submit --monitor 3` and plan line 193 says the writes are only the push and the creation. The project instructions (CLAUDE.md, section on the mandatory way to open a PR) describe monitor 3 as waiting for the Augment and Codex reviews, fixing findings, "pushes the fixes without asking, and replies to and resolves the review comments it fixed". Replies and thread resolution are GitHub writes beyond creation, and extra pushes are more pushes. Plan line 20 allows "the push of the topic branch and the pull request opened through /sc:pr-submit" and bans writing any "comment" to GitHub. The two readings disagree, and the plan gives no end condition for the monitor except the phrase "the state of the monitor when this task ended" (plan line 187), so the executor cannot tell when Task 14 may stop. Any monitor fix commit would also change the published folder without changing the planning copy, so the next rebuild would drop it.

ID: INV-008
CATEGORY: guard_conditions
ASSUMPTION: "finds exactly one sentence, in `README.md`" (Task 11), "holds the sentence zero times or more than once" (Task 8's new check) and "only the one README history sentence remains" (Task 12) all count the same thing.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The sentence Task 9 proposes (plan line 124) names William twice: "his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration". A grep counts one line; a count of the word counts two. `ITERATION-README-TEMPLATE-4.md` line 3 is one long paragraph line, so a line-based search prints the whole paragraph, and a check that tests `count("william") == 1` would fail on the intended sentence. The current published README has a second hit that disappears with E4 (README.md line 13, the owners-table row "| William | E4 |"), because the table is generated (`{{OWNERS_TABLE}}`, template line 9). The new check must therefore be written against the exact sentence text, not a word count; neither the plan nor the consensus row on Task 8 says so.

## CATEGORY 3: COUNT DIVERGENCE

ID: INV-009
CATEGORY: count_divergence
ASSUMPTION: Check 2 fails on "28 closed stories (28 of 129)", so the owner decision on the top finding is a decision about 28 stories (22 Ryan, 4 Clay, 2 William).
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: The 28 and the 129 come from `william-removal/evidence/plan-stories-live.tsv`, which has 129 rows because it covers only Iteration 4 stories (`SPLIT-ALL.tsv`: 129 rows with in-iteration Y, 79 with N). Check 2 loops over every story of the work map (`check-workmap.py:74`, `for k in by`), which is all 208. I replayed check 2's exact logic read-only against live GitHub (same `gh issue list --state all --limit 1000` per repository, same state and milestone tests). Result: stories 208; Iteration 4 closed 28 (706, 725, 733, 734, 753, 757, 769, 770, 774, 777, 825, 839, 881, 1047, 1053, 1062, 1078, 1081, 1088, 1091, 1102, 1105, 1142, 1163, 1172, 1209, 10373, 10583); Later closed 4 (672, 1118, 1143, 1210); not found 2 (95079 and 95080, which are GFxAI #79 and #80, "E2E Tests Failed - 2026-02-06", both Later and Clay's; `gh issue view 79 --repo IronbellyGroup/GFxAI` answers "Could not resolve", and the repository's issue list returns only 154 to 157); milestone failures 0. So check 2 reports 34 failures, not 28. Owner split of the extra six: 672 William (SPLIT-ALL row 202), 1118, 1143, 1210 Ryan, 95079 and 95080 Clay. The limit of 1000 is not binding (IronClaude returns 519 issues, the largest repository). Caveat: the replay used this session's `gh` login; the executor's login could see a different set, UNVERIFIED. Check 2 prints 25 lines and "... and N more", so the first-run log will not list them all.

ID: INV-010
CATEGORY: count_divergence
ASSUMPTION: The consensus label row says `check-workmap.py` has "16 William lines, not 15", presented as an error in the brief's "15 mentions".
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: The count depends on case. Lines containing "William" with a capital W: 5, 145, 202, 203, 204, 208, 210, 211, 212, 215, 240, 241, 244, 249, 253 = 15. Adding line 205 (`plan/william-not.tsv`, lower case) gives 16 under `grep -i`, which is the form Task 8's acceptance uses (plan line 116). So the brief's 15 is right for the capital-W reading and V1's 16 is right for `grep -i`; the label row should say which, not call either wrong. The plan text itself quotes no count here (source.md line 18 does).

ID: INV-011
CATEGORY: count_divergence
ASSUMPTION: Every other count the consensus relies on (five assignee hits, 23 rows in `reassign-rows.tsv`, 24 and 14 William rows, the expected owner counts after the rebuild) agrees across findings and with the files.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Verified against the files. (1) `jq` lists five open-issues-raw.json entries with a swill-ib assignee: 973, 961, 956, 927, 672; the consensus "five, not seven" is right. (2) `reassign-rows.tsv` has 23 rows (read in full): 16 Clay rows inside the 24 (1215, 955, 1082, 618, 869, 1157, 920, 973, 603, 939, 1141, 465, 993, 994, 995, 971), 5 Ryan rows inside the 24 (956, 1162, 1153, 958, 961), plus 376 and 1261 outside; absent from the file: 313, 825, 1163. 16 + 5 + 2 = 23 and 21 + 3 = 24. (3) SPLIT-ALL has 38 William rows: 24 in Iteration 4 and 14 Later, matching Task 2's 18 Clay plus 6 Ryan and Task 6's 14 names. (4) Today's Iteration 4 owner counts are Clay 60, Ryan 45, William 24 (129). Adding William's 18 and 6 gives the plan's 78 and 51. After the rebuild: Clay 78 minus 5 moved minus 2 Coder = 71, Ryan 51 plus 2 = 53, total 124. Task 11's two stated reasons (plan line 156) account for the whole difference, provided the closed stories stay (see INV-015).

## CATEGORY 4: COLLECTION BOUNDARIES

ID: INV-012
CATEGORY: collection_boundaries
ASSUMPTION: The five classes in Task 11 (owner change, E4 removal, moved to Iteration 5, README sentence, lane or count change) partition every file that differs between the rebuilt folder and the published copy, and the "changed files match the classes of Task 11" acceptance in Task 14 can be met.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Several generated files carry a run-time stamp and are rewritten whole by `epic-files4.py` (`shutil.rmtree(OUT)` at line 207, `BUILT` computed at line 19): `templates/EPIC-FILE-TEMPLATE-4.md` line 3 and `templates/FEATURE-INDEX-TEMPLATE-4.md` line 3 ("Generated {{BUILT}} Central"), `templates/ITERATION-README-TEMPLATE-4.md` line 3, `work-map.sh:140` ("Built ... Central" in WORK-MAP.md) and the `built` field of `work-map.json` (published value 2026-12-07T17:24:49Z; `features/E1-F1.md` line 3 reads "Generated Mon 07 Dec 2026 12:34 Central"). Story files carry no stamp (`stories/1047.md` header read). So every feature page (E1 has 11 plus an index, E2 has 13 plus an index), both epic pages, README, WORK-MAP.md and work-map.json differ by the stamp alone, including feature pages with no owner or lane change. They fit none of the five classes. Task 11 says such a file "is investigated before moving on" and Task 14 says the changed files "match the classes", so the literal reading fails or forces a sixth class that the plan does not name. Not blocking (the executor can add a "rebuild stamp" class), but it is a boundary defect in the acceptance wording.

ID: INV-013
CATEGORY: collection_boundaries
ASSUMPTION: Lane ids are stable enough that "E2-L13" names the same lane before and after the rebuild, so Task 11 can pre-state why the row differs and Task 12's reviewer can "check the lane row E2-L13".
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Lane ids are handed out per epic in order of first appearance of a lane in the story order (`work-map.sh:90` comment and `work-map.sh:101`, `lid[r]=ep[n] "-L" (++nl[ep[n]])`), and features are ordered by their best story key (`work-map.sh:60-66`, with `feature-order.tsv` empty because `mapinputs.sh:12` truncates it). In today's data E2-L13 is the lane "#991 then #993 then #994 then #995" (`lanes.tsv` lines 70 and 126-129) and E2 has lanes L1 to L19 (`lanes.tsv` lines 47-76). After Task 2 and Task 4 Clay's epic gains 13 Iteration 4 stories (the 18 Clay keys minus the five moved: 313, 465, 603, 618, 825, 920, 939, 955, 973, 1082, 1141, 1157, 1215) and loses two (Coder #569 and #505 to Ryan), and #993 to #995 leave the lane. A renumbering of E2 lanes is likely; I could not compute it without running the build, so this is a likelihood, not a proof. Task 11 (plan line 155) states the reason for the difference in advance ("the three moved stories leave the lane, so the row no longer names #993, #994 or #995"); if the id moved, that reason is wrong while its second half stays true. The reviewer should follow the lane of #991, not the id. This supports the consensus grade (non-blocking) and adds the mechanism it said was "not yet shown".

ID: INV-014
CATEGORY: collection_boundaries
ASSUMPTION: Task 5's rule "change each sentence that names William as an owner or actor to the story's new owner from Task 2" gives exactly one correct replacement name for every William sentence in the ten xlink files.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: Counter-cases in the files. `xlink/XLINK-21.md:524` (pair #958 and #1150): "Same owner (William), so one person can read both"; #958 goes to Ryan (Task 2) and #1150 is Clay's (`plan/person-overrides.tsv` line 63), so no single owner is true. `xlink/XLINK-22.md:60`: "If #1053 stays with William, William starts it after #1088 merges"; #1053 is Ryan's story today (`plan-stories-live.tsv` row E1-F7-S7) and is not a Task 2 key, so Task 2 gives no new owner. `xlink/XLINK-22.md:52` (the plan's own example, plan line 77): "Ryan takes it, or William merges it first if it stays with William" is about #1153, which becomes Ryan's; the mechanical rename gives "Ryan takes it, or Ryan merges it first if it stays with Ryan", which names the same person twice and loses its meaning. The acceptance (plan line 81) tests only consistency with SPLIT-ALL, so a mechanical rename passes it. Low because these lines are not carried into `connected.tsv` (check 15 reads only carried text) and the reviewer round would see them.

No finding for these boundary checks: (1) Task 2 says a later row of `person-overrides.tsv` wins; `split4.sh:42` stores `po[$1]` for every row in file order, so the last row wins and a duplicate key (for example 10505, which already has a Clay row at line 4) is safe. (2) `plan/theme-owner.tsv` rows 6 and 9 are the buckets "6 William" and "9 William" and no other row names William, so Task 2's edit is exact. (3) `plan/work-map/epics.tsv` has three rows in the order Ryan E1, Clay E2, William E4, so deleting row 3 leaves E1 and E2 unrenumbered; the E1 goal has no William (the consensus label row is right) and the E2 goal names William once. (4) The `gh issue list --limit 1000` boundary in check 2 does not truncate any repository (519 is the largest result). (5) `epic-files4.py:207` removes the whole output folder before writing, so Task 10's "no E4 file" cannot be defeated by a stale file.

## CATEGORY 5: INTERACTION EFFECTS

ID: INV-015
CATEGORY: interaction_effects
ASSUMPTION: The merged card can grade and repair its rows one by one: the check 2 row (owner decision), the live-refresh row, the 17-versus-18 key row, the Task 3 grep row and Task 8's check 11 rule are treated as independent.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: The owner's answer on closed stories changes four other rows, and the rows differ by option. (a) Exclude closed stories through `plan/excluded.tsv` (the 27 Nov precedent, row 895): they leave `by`, so checks 2 and 11 stop seeing #825, #1163 and #672. But Task 3's `grep -c swill-ib` still reads the whole raw file (214 entries, the excluded ones included), so that row stays open; Task 10's Clay loop (plan line 143) prints 12 keys, not 13, and Ryan's closed #1163 is missing from the Ryan epic; Task 12's checklist item "no story of the snapshot lost its owner or was dropped without being one of the five moved ones" (plan line 164) would flag every excluded story; Task 11's classes (plan line 149) and Task 14's (plan line 190) have no "closed story removed" class; and Task 2's "closed ones included" (plan line 44, source.md line 17) is contradicted. (b) Keep the stories and relax check 2 to accept CLOSED: check 11 still fails for #825, #1163 and #672 while their raw entries hold swill-ib, which the plan cannot clear (no GitHub write, plan line 20), so Task 8's rule "swill-ib in the raw file is a failure" (plan line 113) also needs a closed-issue exception. The handoff keeps telling agents to start closed work: `plan/work-map/route-overrides-4.tsv` line 4 tells the #825 agent to run a closeout of PR 952, and #825 was closed 2026-12-09 (`plan-stories-live.tsv` row 109). (c) Mark done: I found no done-status mechanism in `work-map.sh` or `mapinputs.sh` (both read in full); `epic-files4.py` was not read in full, UNVERIFIED. One live fact, a closed story assigned to swill-ib, is also accepted by one script (`split4.sh:25`, Task 6 ignores it) and rejected by another (`check-workmap.py:232`, Task 8 fails on it). The merged card should record the closed-story answer as a shared precondition of these rows and state each row's repair per option.

ID: INV-016
CATEGORY: interaction_effects
ASSUMPTION: The consensus row on Task 9's snapshot path (V2-F5: the `iteration-4-files/stories.json` path does not exist, but a fallback is named) is a stand-alone, non-blocking path defect.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Task 9's edit text (plan line 124) writes the first-choice path `snapshots/before-william-removal-15dec/iteration-4-files/stories.json` into `scripts/by-owner-table.py`, and its acceptance (plan line 127) requires `grep -n -i -E 'william|swill'` over that script to print nothing. The folder name contains "william", so code that holds the first-choice path, or an exists-test over both paths, fails the grep. Today the script's only hit is `by-owner-table.py:21` (`"E4": "William"`), so the grep can pass only if the first-choice path is left out and the Task 1 copy is read alone. This is a third grep that contradicts its own edit, beside Tasks 6 and 8. I still agree with the non-blocking grade, for a reason the consensus does not give: the first-choice file does not exist, so an executor drops that branch and reads the Task 1 copy; Tasks 6 and 8 give the executor no such way out. The repair text should say "read only `snapshots/before-handoff-rebuild-15dec/`".

ID: INV-017
CATEGORY: interaction_effects
ASSUMPTION: The consensus fix for the Task 5 ordering row (Task 5's acceptance needs `SPLIT-ALL.tsv` from Task 6) can be made by adding "Depends on: Task 6" to Task 5.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Task 5 depends on Task 2 (plan line 75); Task 6 depends on Tasks 3 and 4 (plan line 88), which depend on Task 2; Task 10 depends on Tasks 5, 7, 8 and 9 (plan line 135). No task that Task 6 needs depends on Task 5, so the new edge makes no cycle and does not delay Tasks 7 to 9. Task 3's refresh also cannot flip any owner by rule 1 ("assigned on GitHub", `split4.sh:57`): every key it refreshes either has an override row (the 24, the two Coder keys, #927) or is #672, which has none and falls to theme 6, Clay, whatever its live assignee is (`split4.sh:56-58`; the filter at line 25 drops swill-ib first).

## CATEGORY 6: SUFFICIENCY CHALLENGE

There is no branch-trace.md artifact, so each entry below gives an inline enumeration of the source lines between the fix site and the check.

ID: INV-018
CATEGORY: sufficiency_challenge
ASSUMPTION: Claim "fixing the Task 3 zero-grep (narrow `grep -c swill-ib open-issues-raw.json` to the assignee arrays, because the author fields at lines 10955 and 10989 must stay) makes Task 3's acceptance pass".
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Task 3 has three bullets (plan lines 59-61). After the narrowing, bullet 1 ("no swill-ib in any assignee list") and bullet 2 ("for every issue touched, the stored assignee equals the live read") still contradict each other for three issues. Enumeration of what Task 3 writes: the refresh set is the issues whose raw assignees include swill-ib (973, 961, 956, 927, 672), every Task 2 key (24) and the two Coder keys. Live values read in this probe: 973, 961, 956 now Clay or Ryan per `apply-log.md` ("swill-ib removed, ironbelly added"); 927 clayphi; 672, 825 and 1163 CLOSED with swill-ib. For those three, "stored equals live" forces swill-ib into the arrays, so bullet 1 fails. If the executor skips closed issues (the natural repair of the live-refresh row), then #672's stale swill-ib entry (raw file, assignee line 3290 region) stays, so bullet 1 still fails for #672. Only one of two further rules makes both bullets true: narrow bullet 1 to open issues, or let the executor clear the assignee list of closed issues by hand and say so in bullet 2. The consensus rows on the grep and on the live refresh, repaired separately, do not reach a passing Task 3.

ID: INV-019
CATEGORY: sufficiency_challenge
ASSUMPTION: Claim "once the owner decides how closed stories are handled, check 2 passes and Task 11 can reach ALL PASS".
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: Enumeration of every failure the first Task 11 run of `check-workmap.py` will print, from the source lines and the live replay: check 2 (`check-workmap.py:63-83`): 34 entries (28 closed Iteration 4, 4 closed Later: 672, 1118, 1143, 1210, and 2 not found: 95079, 95080), so a decision framed around 28 leaves 6; "keep and relax to accept CLOSED" would still leave the two not-found keys (`:77-78`, `bad.append(... not found)`), which are not closed and not open; check 5 (`:130-132`): #869 in `start-waits.tsv` but Later (INV-005); check 11 (`:223-232`): #672, and #825 and #1163 if refreshed (INV-001), because swill-ib is no longer in `nm` after Task 8; check 12 (`:291-296`): known first-run failure. For checks 1, 3, 4, 6 to 10 and 13 to 20 I read the source and found no further failing input, but I could not replay them (they need the rebuilt files), so that part is a reading, UNVERIFIED by execution; check 15's owner statements depend on Task 5's rewrite (INV-014). So "decide check 2" is necessary but leaves at least three more distinct failures (5, 11, 12 first run) and two unclassified keys. Task 11's repair clause (plan line 149) covers 5 and 12 mechanically; it cannot cover 11 without the same decision.

ID: INV-020
CATEGORY: sufficiency_challenge
ASSUMPTION: Claim "changing `assert len(epics) == 3` to 2 makes `check-handoff-regressions.py` pass on the rebuilt folder".
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Enumeration of `check-handoff-regressions.py` lines 7 to 50. Lines 7-10 read the folder and the key map. Lines 11-31, per story: hard and partial prerequisite gates, lane predecessor gate, the four fixed phrases of each story page; all are produced by the generator from the same templates and code path that make the current folder pass (the script printed PASS on the published folder in this probe: 129 contracts). Line 32 compares `stories.json` with the number of story files, both written by the same `epic-files4.py` run. Lines 33-36 check feature links; the E4 feature pages disappear with the folder rebuild (`epic-files4.py:207`), so no dangling link. Line 37-38 is the only count of epics and is the consensus fix. Lines 39-49 require six phrases in each epic page; they come from `EPIC-FILE-TEMPLATE-4.md`, which no task edits (Task 9 edits only the README template). Line 50 prints "three-epic" in its message, cosmetic. No other failing condition exists, so the claim holds, with the reminder that Task 8 must name this script because no task edits it today.

ID: INV-021
CATEGORY: sufficiency_challenge
ASSUMPTION: Claim "adding PROCESS.md, apply-log.md and the apply-xlink outputs to Task 1's list fixes the snapshot gap, so Task 13's diff against snapshot copies and any rollback can run".
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Files that later tasks rewrite and that are neither in Task 1's body list (plan line 30) nor covered by `plan/work-map/`: `plan/min50/SPLIT-S.tsv` (overwritten by `mapinputs.sh:11`), `plan/min50/late-additions.tsv` and `plan/min50/row-notes.tsv` (truncated by `mapinputs.sh:12`); `ls plan/min50` shows EXPANDED-S.tsv, SPLIT-S.tsv, issue-decision.tsv, late-additions.tsv, not-now.tsv, prev-inset-6dec.txt, row-notes.tsv. Also `plan/xlink-adjustments.tsv` and `plan/xlink-same-owner.tsv` (`apply-xlink.sh:15-16, 97`), and `plan/DEPENDENCIES.md`, `overlap/OVERLAP-REPORT.md`, `overlap/pairs.tsv` (touched only if a new proposal appears, `apply-xlink.sh:38, 61`). Each is a generated file that a rollback would need. Task 1's acceptance sentence ("every file the later tasks change") cannot be met by a loop that walks the body list, so the sentence is vacuous for them. The row stays at the consensus confidence; this adds the `plan/min50/` files to its list and slightly raises the case for keeping it blocking.

ID: INV-022
CATEGORY: sufficiency_challenge
ASSUMPTION: Claim "correcting Task 10's '17 Clay keys' to 13 makes the E2 epic loop pass".
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The 18 Clay keys of Task 2 are 313, 465, 603, 618, 825, 869, 920, 939, 955, 971, 973, 993, 994, 995, 1082, 1141, 1157, 1215; the five moved ones (869, 971, 993, 994, 995) are all inside it, so 18 - 5 = 13. The plan's wording ("the 17 Clay keys of Task 2 that stay in Iteration 4, minus the five moved ones", plan line 143) subtracts twice: if 17 already stays, the five are already out. Correct text: "the 18 Clay keys minus the five moved ones". The number 13 holds only while the closed #825 stays in the handoff; under the exclusion option of INV-015 it becomes 12, and Ryan's epic loses #1163. So the repair of this row cannot be written until the closed-story decision is known.

ID: INV-023
CATEGORY: sufficiency_challenge
ASSUMPTION: Claims "an allow-list fixes the Task 6 grep" and "an allow-list fixes the Task 8 grep".
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `split4.sh`, lines matching `william|swill|WILLIAM_SHARE` after Task 6's own edits: the new header sentence; line 25 (the jq filter must name swill-ib); line 27 (comment "for example verify-and-close chores for William"); line 31 (comment "not for William (review of 27 Nov, M7)"). Lines 12 and 14-17 (rules list), 22 (`SHARE`), 37 (`nm`), 47 and 84 (`william-not.tsv`), 70 (`wnot`) are removed by Task 6 or rewritten in the header. Task 6 does not mention lines 27 and 31, so the allow-list or a rewording must name them or the grep still prints them. `check-workmap.py`, lines matching `grep -i william` after Task 8's own edits: check 10's new rule (it must name William to reject him), the new search check (name, pattern, message), one comment. Lines 5, 145, 202-204, 205, 208, 210-212, 215 and 240-253 are removed or rewritten by Task 8. So the allow-list must name check 10's line as well as the new check and the comment; the plan's text names only the last two.

ID: INV-024
CATEGORY: sufficiency_challenge
ASSUMPTION: Claim "correcting the count and member list of `reassign-rows.tsv` in Task 2's acceptance makes Task 2 pass".
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Enumeration of Task 2's four acceptance bullets (plan lines 47-50). Bullet 1 (26 appended rows, none edited): holds; last bytes are newlines and `split4.sh:42` takes the last row per key. Bullet 2 (every one of the 24 keys is a William story in SPLIT-ALL): holds, all 24 appear as "Y, William" rows (SPLIT-ALL lines 171-194). Bullet 3 (theme rows 6 and 9): holds. Bullet 4 (agreement with `reassign-rows.tsv`): after correcting "22" to the real picture (23 rows, 21 inside the 24, #376 and #1261 outside, #313, #825 and #1163 absent), the same bullet's "the one difference ... #313" must become three absences and two extra rows, which the consensus row already names as "count and member list". Nothing else fails.
