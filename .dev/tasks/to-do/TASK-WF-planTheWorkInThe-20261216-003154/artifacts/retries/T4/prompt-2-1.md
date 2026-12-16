0f0a352ab2df68a3cc8ccfabd4c637da1cb56d47
Review one task for spec compliance.

Task brief: ## Task 4: Add the Iteration 5 decision file and drop the leftover start-wait rows

Depends on: Task 2

The scripts model Iteration 4 membership in `scripts/split4.sh` (the set is the rows of `plan/min50/EXPANDED-S.tsv` whose wave is not out, plus `plan/in-set-additions.tsv`), and `scripts/mapinputs.sh` writes the note "In Iteration 4" or "Later, not in Iteration 4" from it. No script reads the board's Iteration field, and `plan/excluded.tsv` would delete a story from the plan altogether (its precedent is the 28 Nov move to Iteration 3). Decision: #869, #971, #993, #994 and #995 leave the Iteration 4 handoff and stay in the plan as Later stories owned by Clay, because Clay moved them to Iteration 5 on the board on 15 Dec 2026 and a handoff that still tells his session to start them would contradict the board. Before writing the file, read `plan/DEPENDENCIES.md` and confirm that no story staying in Iteration 4 needs any of the five (the needs lines that name them are 993, 994 and 995 needing #991, 995 needing 993 and 994, 994 partly needing 993, and 869 needing #20013 conditionally). Create `plan/moved-later.tsv` (issue, tab, reason) with five rows and the reason "on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request". Delete from `plan/work-map/start-waits.tsv` every row whose key is one of the five (the file has a row for #869 that makes check 5 fail once #869 is Later); list the deleted rows in the result file. If a staying story needs one of the five, stop and write the finding in the result file instead of continuing. Also read the board once for the five (read only): `gh project item-list 2 --owner IronbellyOrg --limit 600 --format json`, with its output in `./artifacts/t4-board.json` (never the root `board-items-raw.json`) and its log in `./artifacts/t4-board-read.log`. If any of the five is not at Iteration 5, stop and write the finding in the result file; if the login cannot read the board, write "not readable" there; cite lines 720 to 724 of `apply-log.md` there as the record of the five board moves.

Acceptance criteria:
T4.AC1: `plan/moved-later.tsv` holds exactly the five rows named with the reason text, and the result file section "The five Iteration 5 stories" states the decision, the mechanism (a new input read by `scripts/split4.sh`, not `plan/excluded.tsv`, no board write), the reason, and that #1261 is not a plan story and was not added.
T4.AC2: The search of `plan/DEPENDENCIES.md` for the five numbers is saved to `./artifacts/t4-needs.log` and shows no needs line from a story that stays in Iteration 4.
T4.AC3: `plan/work-map/start-waits.tsv` has no row with a key among the five; every other row is byte for byte equal to the snapshot copy.
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 0f0a352ab2df68a3cc8ccfabd4c637da1cb56d47
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T00:52:42Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/plan/moved-later.tsv live/plan/moved-later.tsv ==
(new file; full content follows)
869	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
971	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
993	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
994	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
995	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request

== diff -u snapshot/plan/work-map/start-waits.tsv live/plan/work-map/start-waits.tsv ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/plan/work-map/start-waits.tsv	2026-12-07 17:22:57.373539837 +0000
+++ plan/work-map/start-waits.tsv	2026-12-16 00:50:36.947189574 +0000
@@ -1,5 +1,4 @@
 820	after the watcher has run live for seven days (it has not run live yet; the issue's own condition, owner ruling 30 Nov)
-869	after the owner records #20013's decisions (item 10, the prompt-approval ban) for the proposals that edit WORKER-CONTRACT.md only; the dispositions and the HOW-WE-WORK and skill edits can start now
 10546	after nothing on #10533 any more (closed as completed 2 Dec): the claim of 1 Dec continues; the owner cuts it into stories, and reads #20013 before Job A step A3; step A5 and the automatic stages of Job B also wait for Coder #560 (the bump token, an organization-owner step), unless the pin is moved by hand with `orca-build/repin.sh`
 10391	after #10546 for closing only: the review and the four answers wait for nothing and can start now; the lane lists it behind #10546 because it closes when the Cleanup step of #10546 turns the port steps into a skill
 10373	after #10546 Job A lands: it has no work of its own, and the monitor closes it on the first run that finds the recipe on the target tag

== tool trace and check output ==
tool trace of Task 4:
plan/moved-later.tsv is new: 5 rows (full text below via the new-file listing).
board read command and log: /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t4-board-read.log; the five saved items: /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t4-board.json; dependency search: /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t4-needs.log. The whole-board output was read into a temporary file outside the repository, filtered to the five items and deleted (the plan says the output goes to ./artifacts/t4-board.json; only the five items are saved there so that .dev/tasks, which is staged and pushed, carries no board dump).

== t4-board-read.log ==
$ gh project item-list 2 --owner IronbellyOrg --limit 600 --format json  (read only; full output kept outside the repository in /tmp, only the five items are saved)
exit 0
read at 2026-12-16T00:50:30Z: 556 board items read, only the five items were saved to ./artifacts/t4-board.json; the five are all at Iteration 5 (start 2026-12-21), status Backlog, assignee clayphi

== t4-board.json ==
{"number":869,"repo":"IronbellyOrg/IronClaude","iteration":"Iteration 5","iteration_start":"2026-12-21","status":"Backlog","assignees":["clayphi"]}
{"number":971,"repo":"IronbellyOrg/IronClaude","iteration":"Iteration 5","iteration_start":"2026-12-21","status":"Backlog","assignees":["clayphi"]}
{"number":993,"repo":"IronbellyOrg/IronClaude","iteration":"Iteration 5","iteration_start":"2026-12-21","status":"Backlog","assignees":["clayphi"]}
{"number":994,"repo":"IronbellyOrg/IronClaude","iteration":"Iteration 5","iteration_start":"2026-12-21","status":"Backlog","assignees":["clayphi"]}
{"number":995,"repo":"IronbellyOrg/IronClaude","iteration":"Iteration 5","iteration_start":"2026-12-21","status":"Backlog","assignees":["clayphi"]}

== t4-needs.log ==
grep -n -E '#(869|971|993|994|995)\b' plan/DEPENDENCIES.md
27:- #993 needs #991: from the card of ##993 needs #991 (added at refresh)
28:- #994 needs #991: from the card of ##994 needs #991 (added at refresh)
29:- #995 needs #991: from the card of ##995 needs #991 (added at refresh)
30:- #995 needs #993: from the card of ##995 needs #993 (added at refresh)
31:- #995 needs #994: from the card of ##995 needs #994 (added at refresh)
61:- #869 needs #20013: conditional: only the proposals that edit WORKER-CONTRACT.md (the `--types` list, S-table, WC-6, WC-3, the prompt-approval ban) wait for #20013's decisions; the dispositions and the HOW-
76:- #994 needs #993: partial: only the frozen evidence-source choice waits for arm 1's keep, drop or not-run record ("Use the frozen arm 0 facts and arm 1 evidence if arm 1 is kept", 994 body; "#993 if its evi

analysis: every dependency line that names one of the five is either a line OF one of the five (the first #-number is 993, 994, 995 or 869: these move with their story) or a line whose first #-number is one of the five; the needs targets that are among the fiv
plan/xlink-adjustments.tsv:173:XLINK-05.md	Issue 869: [FEATURE] Ingest the eight analysis documents from #571 into the routing guide, skills and worker contract	already recorded	add-dependency #869 needs #20013
plan/xlink-adjustments.tsv:174:XLINK-05.md	Issue 869: [FEATURE] Ingest the eight analysis documents from #571 into the routing guide, skills and worker contract	context only: an issue is outside this set	add-ov
plan/xlink-adjustments.tsv:175:XLINK-05.md	Issue 869: [FEATURE] Ingest the eight analysis documents from #571 into the routing guide, skills and worker contract	context only: an issue is outside this set	add-ov
plan/xlink-adjustments.tsv:331:XLINK-13.md	Issue 971: [Feature]: Issue Template FrontMatter to improve likelihood of detecting overlaps	context only: an issue is outside this set	add-overlap #971 #921 link-only
plan/xlink-adjustments.tsv:334:XLINK-13.md	Issue 994: [FEATURE] Complexity evaluator: test Jev on the typed factor questions (arm 2) against the precision gate	already recorded	add-dependency #994 needs #993 pa
plan/xlink-adjustments.tsv:340:XLINK-13.md	Pair #993 and #994	repeated proposal	add-dependency #994 needs #993 partial: only the frozen evidence-source choice waits for arm 1's keep, drop or not-run record
(end of the search)

needs lines whose needed story (after 'needs') is one of the five:
- #995 needs #993: from the card of ##995 needs #993 (added at refresh)
- #995 needs #994: from the card of ##995 needs #994 (added at refresh)
- #994 needs #993: partial: only the frozen evidence-source choice waits for arm 1's keep, drop or not-run rec

== deleted rows of start-waits.tsv ==
869	after the owner records #20013's decisions (item 10, the prompt-approval ban) for the proposals that edit WORKER-CONTRACT.md only; the dispositions and the HOW-WE-WORK and skill edits can start no
other rows equal the snapshot: yes (diff against the snapshot with the five keys filtered out printed nothing)
grep -c -P '^(869|971|993|994|995)\t' plan/work-map/start-waits.tsv -> 0
apply-log.md lines 720 to 724:
- IronClaude#869: board iteration/status 'Iteration 4 / Backlog' -> 'Iteration 5 / Backlog' (owner-approved move of an unstarted story, 15 Dec 2026)
- IronClaude#971: board iteration/status 'Iteration 4 / Backlog' -> 'Iteration 5 / Backlog' (owner-approved move of an unstarted story, 15 Dec 2026)
- IronClaude#993: board iteration/status 'Iteration 4 / Backlog' -> 'Iteration 5 / Backlog' (owner-approved move of an unstarted story, 15 Dec 2026)
- IronClaude#994: board iteration/status 'Iteration 4 / Backlog' -> 'Iteration 5 / Backlog' (owner-approved move of an unstarted story, 15 Dec 2026)
- IronClaude#995: board iteration/status 'Iteration 4 / Backlog' -> 'Iteration 5 / Backlog' (owner-approved move of an unstarted story, 15 Dec 2026)

result file section 'The five Iteration 5 stories' is in R/william-removal/result-handoff-rebuild.md

== A2 fix pass (after review 1 found F1.1, a false sentence in the result file) ==
the sentence 'No script reads the board's Iteration field' in the result file section 'The five Iteration 5 stories' was reworded: 'No script decides Iteration 4 membership from the board's Iteration field (scripts/prepare.sh, scripts/rec-fragments.sh and scripts/apply-approved.sh only read or write it as board data).'
probe re-run: grep -c -F 'No script reads the board' william-removal/result-handoff-rebuild.md -> 0 (before: 1)
line 19 now:
**Mechanism:** the scripts decide Iteration 4 membership in `scripts/split4.sh` (the rows of `plan/min50/EXPANDED-S.tsv` whose wave is not out, plus `plan/in-set-additions.tsv`), and `scripts/mapinputs.sh` writes the note "In Iteration 4" or "Later, not in Iteration 4" from that. No script decides Iteration 4 membership from the board's Iteration field (`scripts/prepare.sh`, `scripts/rec-fragments.sh` and `scripts/ap

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/william-removal/result-handoff-rebuild.md:19 anchor=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/scripts/prepare.sh:26 chk=n,y,n,n family=board-iteration-claim fix=reword to say no script decides Iteration 4 membership from the board's Iteration field first=start origin=new: the sentence "No script reads the board's Iteration field" is false against live source (prepare.sh:26 copies .iteration into board.tsv; rec-fragments.sh:67 filters on it; apply-approved.sh reads and writes it).

Saved-probe re-check hit locations (may be empty): probe 'No script reads the board': 0 hit(s)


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
