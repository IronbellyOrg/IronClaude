1187c912d04a5775b9497013f3cd3ffde433e9d4
Review one task for spec compliance.

Task brief: ## Task 12: Delete the six exception rows, run the checks to ALL CHECKS PASS and compare with the published copy

Depends on: Task 11

First prove each row of `plan/assignee-exceptions.tsv` for keys 927, 939, 971, 993, 994 and 995 is obsolete: the refreshed `open-issues-raw.json` shows the planned owner or the story is Later with the planned owner for it. Then delete exactly those six rows (the Ironeye row for 40007 stays). Run `uv run --no-project python scripts/check-workmap.py` and repeat until it prints ALL CHECKS PASS; check 12 is known to fail on the first run and pass on the second; any other failure is fixed at its source and the chain of Task 11 is re-run from the step it affects. Run `uv run --no-project python scripts/check-handoff-regressions.py plan/work-map/iteration-4`. Compare the rebuilt folder with the published copy (`diff -rq plan/work-map/iteration-4 <IronClaude worktree>/.dev/iterations/iteration-4`) and classify every differing file in the result file as one of: owner change, E4 removal, moved to Iteration 5, README sentence, lane or count change, build stamp only, id renumbered with the same owner, feature file added, epic goal sentence reworded (D-M1); a differing file that fits none of these is investigated before moving on. Compare the keys of the snapshot and the rebuilt `stories.json` with `jq`, save the result to `./artifacts/t12-stories-keys.log`, expect 5 removed, 21 new owners and 124 in total, and stop on any other result (D-M1). Locate the lane that holds #991 in the old Clay epic file (the row E2-L13) and in the new one, and record both rows.

Acceptance criteria:
T12.AC1: `plan/assignee-exceptions.tsv` holds only the 40007 row; the final run of `check-workmap.py` (saved to `./artifacts/t12-check-workmap.log`, with the first failing run kept as `t12-check-workmap-run1.log`) ends with ALL CHECKS PASS, including check 2 with its closed and not-verifiable info line, check 11 without the six exceptions, and the new check 21.
T12.AC2: `scripts/check-handoff-regressions.py` exits 0 on the rebuilt folder (two epic files), so the partial-gate, planned-route and lane-predecessor repairs of the three commits named in the Constraints still hold; the output is saved to `./artifacts/t12-regress-rebuilt.log`.
T12.AC3: A case-insensitive search for william and swill-ib over `plan/work-map/iteration-4/` finds exactly one line, line 3 of `README.md`; the output is saved to `./artifacts/t12-william-search.log`.
T12.AC4: A search of `plan/work-map/iteration-4/` for "Different owners" and "Owners differ" finds no sentence whose two stories share an owner in `plan/SPLIT-ALL.tsv`, and a search for "Same owner" finds no sentence whose two stories have different owners; the output is saved to `./artifacts/t12-owner-sentences.log`.
T12.AC5: Every differing file against the published copy is classified in the result file; the old row E2-L13 and the new row of the lane that holds #991 are both quoted there with the reason for the difference (the three moved stories leave the lane).
T12.AC6: Owner counts before and after (all rows, Iteration 4 rows, Later rows, per person) are in the result file with the reason for each difference from the William plan's Clay 78 and Ryan 51 (five stories moved to Iteration 5, two Coder stories moved to Ryan); the Iteration 4 total is the baseline minus five and has no owner other than Clay and Ryan.
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 1187c912d04a5775b9497013f3cd3ffde433e9d4
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T01:39:50Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/plan/assignee-exceptions.tsv live/plan/assignee-exceptions.tsv ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/plan/assignee-exceptions.tsv	2026-12-06 17:02:04.549770877 +0000
+++ plan/assignee-exceptions.tsv	2026-12-16 01:28:23.791179837 +0000
@@ -1,7 +1 @@
 40007	GitHub assigns clayphi, the plan says Ryan (owner, 2 Dec 2026: the owner's account has read-only access to Ironeye). clayphi cannot change assignees there; the ironbelly account must swap the assignee. Delete this row once GitHub shows ironbelly.
-927	GitHub assigns swill-ib, the plan says Clay (all reflect work went to Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
-939	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
-971	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
-993	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
-994	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner
-995	GitHub assigns clayphi, the plan says William (moved from Clay). owner ruling 6 Dec 2026: the story moved; the board write of 6 Dec replaces the GitHub assignee. Delete this row once GitHub shows the planned owner

== diff -u snapshot/scripts/epic-files4.py live/scripts/epic-files4.py ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/scripts/epic-files4.py	2026-12-07 18:13:47.430610284 +0000
+++ scripts/epic-files4.py	2026-12-16 01:34:52.646688861 +0000
@@ -18,7 +18,7 @@
 T = R / "templates"
 BUILT = datetime.datetime.now(ZoneInfo("America/Chicago")).strftime("%a %d %b %Y %H:%M")
 SHARED = "src/superclaude/core/WORKER-CONTRACT.md"
-LOGIN = {"Ryan": "ironbelly", "Clay": "clayphi", "William": "swill-ib"}
+LOGIN = {"Ryan": "ironbelly", "Clay": "clayphi"}
 
 # ---- inputs
 keymap = {}
@@ -153,7 +153,8 @@
         L.append("- **Partial-scope prerequisites (not whole-story launch checks):** " + "; ".join(partial) + ". Independent scope may start; do not perform the dependent portion before its prerequisite passes.")
     if s["key"] in shared:
         others = ", ".join(f"{label(k)} ({by[k]['owner']})" for k in shared if k != s["key"])
-        L.append(f"- **Shared files:** this story edits `{SHARED}`, as do {others}. Start only when `gh pr list --repo IronbellyOrg/IronClaude --state open --limit 200 --json number,files --jq '[.[] | select(any(.files[]; .path == \"{SHARED}\")) | .number]'` prints `[]`, and no other story of this list is claimed and open in this iteration. Before step 9, update your branch from `origin/integration` and keep every other story's change in that file.")
+        also = f"as do {others}" if others else "and no other story of this list does"   # the list can shrink to one story (a story that moved to a later iteration leaves it)
+        L.append(f"- **Shared files:** this story edits `{SHARED}`, {also}. Start only when `gh pr list --repo IronbellyOrg/IronClaude --state open --limit 200 --json number,files --jq '[.[] | select(any(.files[]; .path == \"{SHARED}\")) | .number]'` prints `[]`, and no other story of this list is claimed and open in this iteration. Before step 9, update your branch from `origin/integration` and keep every other story's change in that file.")
     if s["key"] in routes and "owner approves the plan before" in routes[s["key"]]:
         L.append("- **Plan approval:** yes: the route requires the owner's approval before `/sc:implement` runs.")
     else:

== tool trace and check output ==
--- T12 trace (run from R); every log named here is in the package artifacts folder ---
$ cat plan/assignee-exceptions.tsv | cut -c1-60
40007	GitHub assigns clayphi, the plan says Ryan (owner, 2 D
lines: 1
$ artifacts/t12-exceptions-proof.log (the proof that the six rows are obsolete)
== for each exception key: planned owner now (plan/SPLIT-ALL.tsv), in-Iteration-4 flag, and assignee logins in open-issues-raw.json (refreshed by Task 3)
927 (IronbellyOrg/IronClaude#927): split=Y Clay ; raw assignees=clayphi
939 (IronbellyOrg/IronClaude#939): split=Y Clay ; raw assignees=clayphi
971 (IronbellyOrg/IronClaude#971): split=N Clay ; raw assignees=clayphi
993 (IronbellyOrg/IronClaude#993): split=N Clay ; raw assignees=clayphi
994 (IronbellyOrg/IronClaude#994): split=N Clay ; raw assignees=clayphi
995 (IronbellyOrg/IronClaude#995): split=N Clay ; raw assignees=clayphi
40007 (IronbellyOrg/Ironeye#7): split=Y Ryan ; raw assignees=clayphi
$ artifacts/t12-check-workmap-run1.log (first run)
PASS 1 story set = key-map minus excluded = split file (208 stories, 124 in Iteration 4)
PASS 2 every story is open now and not in a milestone (32 stories are closed (they pass); not verifiable, the login cannot read them: IronbellyGroup/GFxAI#79, IronbellyGr
PASS 3 markdown equals json (id, link, starts, lane, gate)
PASS 4 lanes: every prerequisite runs first, in the same lane
PASS 5 start conditions follow lane position and prerequisites
PASS 6 no text makes someone other than the owner the actor
PASS 7 every referenced issue survives in its story (1414 mentions)
PASS 8 gates and status notes are all shown (32 gates)
PASS 9 no em or en dashes
PASS 10 no story is Leandro's or William's (208 stories, owners: Clay, Ryan)
PASS 11 GitHub assignees keep their issues (still assigned to IB-Lea on GitHub, to swap at the board update: ; closed stories whose closing assignee is swill-ib (informat
PASS 15 owner statements in the texts are true
PASS 16 ccsession work is Clay's
PASS 19 Ironeye work is Ryan's
PASS 20 IronOps and InfraDocs work is Ryan's
PASS 17 no recommendation contradicts its gate or its placement
PASS 18 no cut-off notes; every json story has repository, number and url
PASS 12 apply-xlink.sh changes nothing when run again
PASS 13 page script parses and reads fields and files that exist
PASS 14 overview counts equal the stories
PASS 21 the handoff folder names William only in its one history sentence (159 files read)

ALL CHECKS PASS
$ artifacts/t12-check-workmap.log (final run)
PASS 1 story set = key-map minus excluded = split file (208 stories, 124 in Iteration 4)
PASS 2 every story is open now and not in a milestone (32 stories are closed (they pass); not verifiable, the login cannot read them: IronbellyGroup/GFxAI#79, IronbellyGr
PASS 3 markdown equals json (id, link, starts, lane, gate)
PASS 4 lanes: every prerequisite runs first, in the same lane
PASS 5 start conditions follow lane position and prerequisites
PASS 6 no text makes someone other than the owner the actor
PASS 7 every referenced issue survives in its story (1414 mentions)
PASS 8 gates and status notes are all shown (32 gates)
PASS 9 no em or en dashes
PASS 10 no story is Leandro's or William's (208 stories, owners: Clay, Ryan)
PASS 11 GitHub assignees keep their issues (still assigned to IB-Lea on GitHub, to swap at the board update: ; closed stories whose closing assignee is swill-ib (informat
PASS 15 owner statements in the texts are true
PASS 16 ccsession work is Clay's
PASS 19 Ironeye work is Ryan's
PASS 20 IronOps and InfraDocs work is Ryan's
PASS 17 no recommendation contradicts its gate or its placement
PASS 18 no cut-off notes; every json story has repository, number and url
PASS 12 apply-xlink.sh changes nothing when run again
PASS 13 page script parses and reads fields and files that exist
PASS 14 overview counts equal the stories
PASS 21 the handoff folder names William only in its one history sentence (159 files read)

ALL CHECKS PASS
$ artifacts/t12-regress-rebuilt.log
PASS: 124 generated story contracts, partial-scope gates, mandatory route/plan, feature links and 2 owner epic blocker preflight/production delivery
$ artifacts/t12-william-search.log
$ grep -n -r -i -E "william|swill-ib" plan/work-map/iteration-4/
plan/work-map/iteration-4/README.md:3:Generated Tue 15 Dec 2026 19:34 Central from the iteration plan. The planning run lives in the IronFlow repository at `.dev/research/release-planning-20261127/`; 
lines: 1; files: 1
line 3 of README.md contains the history sentence once: 1
$ artifacts/t12-owner-sentences.log
$ uv run --no-project python ./artifacts/t12-owner-sentences.py   (markdown files of plan/work-map/iteration-4, rebuilt against the old copy)
sentences judged: old copy 65, rebuilt folder 68; judged wrong: old copy 2, rebuilt folder 1; new in the rebuilt folder: 0
exit 0
$ uv run --no-project python ./artifacts/t12-owner-sentences-diff.py   (stories.json of the old copy and of the rebuilt folder)
claim sentences found and judged: old copy (15, 13), rebuilt copy (16, 14)
judged wrong in the old copy: 1; in the rebuilt copy: 1; new in the rebuilt copy: 0
exit 0
$ own sanity test of the judge: a made-up wrong sentence is caught
same owner (Clay) about #1 and #2 (Clay, Ryan) is wrong: True
Owners differ about #1 and #3 (both Clay) is wrong: True
Same owner about #1 and #3 (both Clay) is fine, wrong = False
sentences judged wrong in the OLD copy (pre-existing):
  OLD ('WORK-MAP.md', [727, 781, 423], ['Clay', 'Ryan']) :: #781 has the same owner (Later: not in a lane, so this owner settles it at the start)): #423: A stored, shared record of what all coordinators and agents in a project are doing and have decided, so each can see the others' activity. | still
  OLD ('786.md', [786, 531], ['Clay', 'William']) :: - **One scope with Coder#531** (same owner, Clay): settle it at the start of whichever of the two starts first. | still in rebuilt folder: False
sentences judged wrong in the REBUILT folder:
  NOW ('WORK-MAP.md', [727, 781, 423], ['Clay', 'Ryan']) :: #781 has the same owner (Later: not in a lane, so this owner settles it at the start)): #423: A stored, shared record of what all coordinators and agents in a project are doing and have decided, so each can see the others' activity.
$ artifacts/t12-stories-keys.log
== keys of the snapshot stories.json (snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json) and the rebuilt stories.json (plan/work-map/iteration-4/stories.json)
snapshot total: 129   rebuilt total: 124
removed (in the snapshot, not in the rebuilt): 869 971 993 994 995  count 5
added (in the rebuilt, not in the snapshot):   count 0
new owners (same key, other owner): 21
  313: William -> Clay;  465: William -> Clay;  603: William -> Clay;  618: William -> Clay;  825: William -> Clay;  920: William -> Clay;  939: William -> Clay;  955: Wi
lliam -> Clay;  956: William -> Ryan;  958: William -> Ryan;  961: William -> Ryan;  973: William -> Clay;  1082: William -> Clay;  1141: William -> Clay;  1153: William 
-> Ryan;  1157: William -> Clay;  1162: William -> Ryan;  1163: William -> Ryan;  1215: William -> Clay;  10505: Clay -> Ryan;  10569: Clay -> Ryan
owners in the rebuilt file: {"Clay":71,"Ryan":53}
owners in the snapshot file: {"Clay":60,"Ryan":45,"William":24}
every snapshot story that is not one of the five moved ones is still in the rebuilt file with an owner: 0 lost (expect 0)
expect: 5 removed, 21 new owners, 124 in total
RESULT: as expected (5, 21, 124)
$ artifacts/t12-lane-991.log
lane of #991 in the published copy: E2-L13 ; in the rebuilt folder: E2-L22
== old row (published epics/E2-clayphi.md)
59:| E2-L13 | #991 (Clay) then #993 (William) then #994 (William) then #995 (William) | now | crosses owners: the second owner starts when the first story is closed |
== new row (rebuilt epics/E2-clayphi.md)
69:| E2-L22 | #991 (Clay) | now | every other lane at the same time |
== the stories of that lane, old then new (lane_seq of #991 in stories.json)
old: 991 then 993 then 994 then 995
new: 991
(lane_seq holds issue keys; 993, 994 and 995 are the three moved stories)
== check: every story of the old lane that is not one of the five is still in the new lane, in the same order
old without the three: 991
new: 991
$ artifacts/t12-counts.log
== before (snapshots/before-handoff-rebuild-15dec/plan/SPLIT-ALL.tsv)
all: William 38, Ryan 75, Clay 95, total 208 | Iteration 4: William 24, Ryan 45, Clay 60, total 129 | Later: William 14, Ryan 30, Clay 35, total 79
== after (plan/SPLIT-ALL.tsv)
all: Ryan 83, Clay 125, total 208 | Iteration 4: Ryan 53, Clay 71, total 124 | Later: Ryan 30, Clay 54, total 84
== check against the William plan (Iteration 4: Clay 60+18=78, Ryan 45+6=51): ours Clay 71 = 78 - 5 moved to Iteration 5 - 2 Coder stories to Ryan; Ryan 53 = 51 + 2 Coder stories
== stories.json owner counts: snapshot {"Clay":60,"Ryan":45,"William":24}; rebuilt {"Clay":71,"Ryan":53}
== work-map.json (208 stories, all rows): Ryan 83, Clay 125
$ artifacts/t12-classify.log (head and the non-story items; the script is artifacts/t12-classify.py)
differing or missing items: 159
items per class: {'README sentence': 1, 'lane or count change': 111, 'epic goal sentence reworded': 80, 'owner change': 50, 'id renumbered with the same owner': 118, 'moved to Iteration 5': 20, 'build stamp only': 28, 'E4 removal': 13, 'blank line': 1, 'feature file added': 2, 'see the key comparison (t12-stories-keys.log)': 2}
UNEXPLAINED lines: 0
README.md: README sentence, lane or count change
WORK-MAP.md: E4 removal, blank line, build stamp only, epic goal sentence reworded, id renumbered with the same owner, lane or count change, moved to Iteration 5, owner change
epics (E1, E2 and E4 files, by story block): E4 removal, build stamp only, id renumbered with the same owner, lane or count change, moved to Iteration 5, owner change
features/E1-F1.md -> features/E1-F1.md: build stamp only
features/E1-F10.md -> features/E1-F10.md: build stamp only
features/E1-F11.md -> features/E1-F11.md: build stamp only
features/E1-F2.md -> features/E1-F2.md: build stamp only
features/E1-F3.md -> features/E1-F3.md: build stamp only, id renumbered with the same owner
features/E1-F4.md -> features/E1-F4.md: build stamp only
features/E1-F5.md -> features/E1-F5.md: build stamp only
features/E1-F6.md -> features/E1-F6.md: build stamp only
features/E1-F7.md -> features/E1-F7.md: build stamp only, id renumbered with the same owner
features/E1-F8.md -> features/E1-F8.md: build stamp only
features/E1-F9.md -> features/E1-F9.md: build stamp only
features/E1.md: build stamp only, lane or count change
features/E2-F1.md -> features/E2-F1.md: build stamp only, id renumbered with the same owner
features/E2-F10.md -> features/E2-F11.md: build stamp only, id renumbered with the same owner
features/E2-F11.md -> features/E2-F12.md: build stamp only, id renumbered with the same owner
features/E2-F12.md -> features/E2-F13.md: build stamp only, id renumbered with the same owner
features/E2-F13.md -> features/E2-F15.md: build stamp only, id renumbered with the same owner
features/E2-F2.md -> features/E2-F2.md: build stamp only, id renumbered with the same owner
features/E2-F3.md -> features/E2-F3.md: build stamp only, id renumbered with the same owner
features/E2-F4.md -> features/E2-F4.md: build stamp only
features/E2-F5.md -> features/E2-F6.md: build stamp only, id renumbered with the same owner
features/E2-F6.md -> features/E2-F7.md: build stamp only, id renumbered with the same owner
features/E2-F7.md -> features/E2-F14.md: build stamp only, id renumbered with the same owner
features/E2-F8.md -> features/E2-F9.md: build stamp only, id renumbered with the same owner
features/E2-F9.md -> features/E2-F10.md: build stamp only, id renumbered with the same owner
features/E2.md: build stamp only, id renumbered with the same owner, lane or count change
only in the published copy (no counterpart): epics/E4-swill-ib.md: E4 removal
only in the published copy (no counterpart): features/E4-F1.md: E4 removal
only in the published copy (no counterpart): features/E4-F2.md: E4 removal
only in the published copy (no counterpart): features/E4-F3.md: E4 removal
only in the published copy (no counterpart): features/E4-F4.md: E4 removal
only in the published copy (no counterpart): features/E4-F5.md: E4 removal
only in the published copy (no counterpart): features/E4-F6.md: E4 removal
only in the published copy (no counterpart): features/E4-F7.md: E4 removal
only in the published copy (no counterpart): features/E4-F8.md: E4 removal
only in the published copy (no counterpart): features/E4-F9.md: E4 removal
only in the published copy (no counterpart): features/E4.md: E4 removal
only in the published copy (no counterpart): stories/869.md: moved to Iteration 5
only in the published copy (no counterpart): stories/971.md: moved to Iteration 5
only in the published copy (no counterpart): stories/993.md: moved to Iteration 5
only in the published copy (no counterpart): stories/994.md: moved to Iteration 5
only in the published copy (no counterpart): stories/995.md: moved to Iteration 5
only in the rebuilt folder (no counterpart): features/E2-F5.md (Release process and 6.0.0 leftovers): feature file added
only in the rebuilt folder (no counterpart): features/E2-F8.md (Eval framework and experiment queue): feature file added
stories.json: see the key comparison (t12-stories-keys.log)
work-map.json: see the key comparison (t12-stories-keys.log)
$ artifacts/t12-diff-published.log counts
differing 142, only in published 16, only in rebuilt 2
$ the repair found while comparing: scripts/epic-files4.py (diff against the snapshot is in the diff slot above) and its rerun log
epic files: 2; story files: 124; files with a dash: 0
16:- **Shared files:** this story edits `src/superclaude/core/WORKER-CONTRACT.md`, and no other story of this list does. Start only when `gh pr list --repo IronbellyOrg/IronClaude --state open --limit 200 --json number,files --jq '[.[] | se
$ result file sections written by this task: Counts before and after (After), Check output (After), and the comparison section
5:## What changed per file
24:## The five Iteration 5 stories (decision and reason)
38:## Counts before and after
40:### Before (baseline, read from the files before any edit, Task 1)
54:### After
76:### Every difference against the published copy (Task 12)
95:## Check output
97:### Baseline (Task 1, untouched files, `scripts/check-workmap.py`, saved as `artifacts/t1-check-baseline.log` of the task package)
105:### After
116:## Review rounds
120:## Pull request
124:## What I could not verify

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
