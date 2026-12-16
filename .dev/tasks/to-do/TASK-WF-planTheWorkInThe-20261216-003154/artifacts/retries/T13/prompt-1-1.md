384a927ae98fb67ab92a0f6078bf0cc5badb0f5f
Review one task for spec compliance.

Task brief: ## Task 13: Review the rebuilt files with a fresh reviewer and repair the findings

Depends on: Task 12

Start a fresh `general-purpose` reviewer with the Agent tool that has not seen this plan's notes, the result file or any earlier report. Give it only the paths to read: the rebuilt folder `plan/work-map/iteration-4/`, `plan/SPLIT-ALL.tsv`, `plan/work-map/work-map.json`, the new snapshot `snapshots/before-handoff-rebuild-15dec/` (its `plan/work-map/iteration-4/stories.json` is the owner baseline), `william-removal/reassign-rows.tsv` and the published copy in the IronClaude worktree, and this checklist: recompute the owner counts per person from `stories.json`; find the lane that holds #991 in the old and the new Clay epic file and check it for a missing or misordered story (the old row is E2-L13); check that no story of the snapshot lost its owner or was dropped without being one of the five moved ones; search the folder for william and swill-ib (case-insensitive) and confirm only the one README history sentence remains; check that the repairs named in the Constraints are intact. The reviewer writes `qa/QA-HANDOFF-REBUILD-15dec.md` as a stub first (the shape of `qa/QA-REFRESH-6dec.md`), grades each finding blocking or minor by consequence, and returns PASS or FAIL. For each blocking finding, fix its cause in the inputs or scripts, re-run the chain of Task 11 and the checks of Task 12, and start a second fresh reviewer for round two (`qa/QA-HANDOFF-REBUILD-15dec-round2.md`). Minor findings are recorded in the result file and not repaired. If a third round would be needed, stop and report the open blocking findings to the coordinator.

Acceptance criteria:
T13.AC1: `qa/QA-HANDOFF-REBUILD-15dec.md` exists with a binary verdict and, when round one failed, `qa/QA-HANDOFF-REBUILD-15dec-round2.md` exists, and the last round reports PASS with no open blocking finding.
T13.AC2: The reviewer's recomputed counts equal the counts in the result file (a difference is a finding that was fixed), and the report states what it checked for the lane row, for owners and for the William search.
T13.AC3: The result file section "Review rounds" lists each round, its verdict, each blocking finding and how it was fixed; `check-workmap.py` prints ALL CHECKS PASS again after the last fix (output saved as `./artifacts/t13-check-final.log`).
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 384a927ae98fb67ab92a0f6078bf0cc5badb0f5f
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T02:17:54Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/plan/work-map/gates.tsv live/plan/work-map/gates.tsv ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/plan/work-map/gates.tsv	2026-12-07 17:15:25.434293218 +0000
+++ plan/work-map/gates.tsv	2026-12-16 01:58:29.101397255 +0000
@@ -8,7 +8,7 @@
 487	Needs the owner's decision before any build, including schemas and policy data.
 722	Recommended interim option: keep the chat-only rule and manual merges, subject to the owner's recorded choice. Running automation is evidence of what runs today, not approval to enable more.
 80004	A draft approval request, not an approval. The separate-agent-account route is an option only if 722 selects it. Costs are estimates from the draft. Settings, billing and approvals stay with the named human owners. Resolve the 11 panel findings before any implementation.
-10505	Owner is Clay. Finding the host-side cause needs a person with host access. Restart is a recovery proposal for a safe window. Close only when the cause, the recovery or restart note and the agent message are done, not on the uuid package alone.
+10505	Owner is Ryan (moved from Clay on 15 Dec 2026). Finding the host-side cause needs a person with host access. Restart is a recovery proposal for a safe window. Close only when the cause, the recovery or restart note and the agent message are done, not on the uuid package alone.
 553	Keep the owner's pinned-plugin choice. If the tag cannot be verified, record the gap and do not install unpinned. Final acceptance stays pending until the central monitor check succeeds or the owner changes it.
 90002	An installation-route decision, not a finished replacement. Prepare the comparison. Propose closure only after the packaging route is decided and the replacement is named.
 30006	The merged design is a proposal. It changes what 30006 and 60025 each require (driver fields, zero caller input, flags). The owner accepts the reconciled contract and tests before that scope change is built. Privileged deployment and device policy stay operator-approved.

== tool trace and check output ==
--- T13 trace (run from R); logs are in the package artifacts folder ---
$ ls -la qa/ | grep REBUILD
-rw-r--r--  1 coder coder 33058 Dec 16 02:16 QA-HANDOFF-REBUILD-15dec-round2.md
-rw-r--r--  1 coder coder 26886 Dec 16 01:57 QA-HANDOFF-REBUILD-15dec.md
$ verdict lines
qa/QA-HANDOFF-REBUILD-15dec.md: FAIL
qa/QA-HANDOFF-REBUILD-15dec-round2.md: PASS
$ the briefs given to the two reviewers (artifacts/t13-brief-round1.md and -round2.md): first lines
You are an independent reviewer. You did not build anything here and you have no notes from the builder. Read the files named below yourself and check the work. Plain English, no em dashes.

## The situation (all you are told)
$ grep -c "William" in the brief of round 1 (the situation names him once; nothing of the builder notes is given)
mentions of the result file in the brief (only in the do-not-read line): 1
$ git diff of gates.tsv row (snapshot vs live)
11c11
< 10505	Owner is Clay. Finding the host-side cause needs a person with host access. Restart is a recovery proposal for a safe window. Close only when the cause, the recovery or restart note and the ag
---
> 10505	Owner is Ryan (moved from Clay on 15 Dec 2026). Finding the host-side cause needs a person with host access. Restart is a recovery proposal for a safe window. Close only when the cause, the re
$ grep -rn "Owner is" plan/work-map/iteration-4 | cut -c1-160
plan/work-map/iteration-4/stories.json:959:  "gate": "Owner is Ryan (moved from Clay on 15 Dec 2026). Finding the host-side cause needs a person with host acces
plan/work-map/iteration-4/work-map.json:1145:              "owner_gate": "Owner is Ryan (moved from Clay on 15 Dec 2026). Finding the host-side cause needs a pe
plan/work-map/iteration-4/work-map.json:2307:              "open_question": "Six open decisions: D1 (approve counting a Write as a read, a relaxation of the fre
plan/work-map/iteration-4/WORK-MAP.md:398:- **Gate or status note (overrides any recommendation above):** Owner is Ryan (moved from Clay on 15 Dec 2026). Findin
plan/work-map/iteration-4/WORK-MAP.md:766:- Decision context (ordinary choices settled inside the work; explicit holds still apply): Six open decisions: D1 (app
plan/work-map/iteration-4/epics/E1-ironbelly.md:544:  - **Gate or status note (overrides anything below):** Owner is Ryan (moved from Clay on 15 Dec 2026). Find
plan/work-map/iteration-4/stories/coder-505.md:23:- **Gate or status note (overrides anything below):** Owner is Ryan (moved from Clay on 15 Dec 2026). Finding 
$ artifacts/t13-check-final.log
PASS 1 story set = key-map minus excluded = split file (208 stories, 124 in Iteration 4)
PASS 2 every story is open now and not in a milestone (32 stories are closed (they pass); not verifiable, the login cannot read them: IronbellyGroup/G
PASS 3 markdown equals json (id, link, starts, lane, gate)
PASS 4 lanes: every prerequisite runs first, in the same lane
PASS 5 start conditions follow lane position and prerequisites
PASS 6 no text makes someone other than the owner the actor
PASS 7 every referenced issue survives in its story (1414 mentions)
PASS 8 gates and status notes are all shown (32 gates)
PASS 9 no em or en dashes
PASS 10 no story is Leandro's or William's (208 stories, owners: Clay, Ryan)
PASS 11 GitHub assignees keep their issues (still assigned to IB-Lea on GitHub, to swap at the board update: ; closed stories whose closing assignee i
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
$ artifacts/t13-regress-fix1.log
PASS: 124 generated story contracts, partial-scope gates, mandatory route/plan, feature links and 2 owner epic blocker preflight/production delivery
$ the re-run logs of the fix
work-map: work map: 208 stories; plan/work-map/WORK-MAP.md (2479 lines); plan/work-map/work-map.json (208 stories)
overview: overview: 352 lines
epic-files4: epic files: 2; story files: 124; files with a dash: 0
by-owner-table: rows: {'E1': 53, 'E2': 71}
$ counts now (qa reviewers recounted the same):
stories.json: {"Clay":71,"Ryan":53}; SPLIT-ALL Y: Ryan 53 Clay 71 
$ william search over the folder
plan/work-map/iteration-4/README.md:1
$ the Review rounds section of the result file
## Review rounds

Two independent rounds, each by a fresh reviewer (a general-purpose agent that had not seen the plan, the builder's notes or this result file). Each was told only the situation, the paths to read, the

**Round 1: FAIL** (`qa/QA-HANDOFF-REBUILD-15dec.md`). One blocking finding, four minor findings and six follow-up candidates. The reviewer's recounts equal the counts above (Iteration 4: Clay 71, Ryan

- **B1 (blocking), fixed:** the gate note of Coder#505 (a story that moved from Clay to Ryan) still read "Owner is Clay." in five places and says it overrides everything below it, so Ryan's lead sessi

**Round 2: PASS** (`qa/QA-HANDOFF-REBUILD-15dec-round2.md`). No blocking finding. The second reviewer did the whole checklist again with its own scripts (5956 owner labels, 40 same-owner claims and 18

**Minor findings, recorded and not repaired** (the brief says minor findings are not repaired):

1. `stories/734.md` line 16: "this story edits `WORKER-CONTRACT.md`, and no other story of this list does" is wordier than true: IronOrca#13, also a Clay story of the iteration, edits it too (section 
2. `stories/991.md` line 23: "so the owners of #993 to #995 can close or start at once" still says "owners" and "start at once" for three stories that are now Clay's and in Iteration 5.
3. The epic goal lines (`plan/work-map/epics.tsv`) do not describe the stories that arrived (Ryan's six pull-request and swarm stories; Clay's tests, eval and plan-gate stories). Orientation text only
4. Clay's "Between people" lines 107 and 111 still pair two of Clay's stories with #869 without the "(Iteration 5)" label.
5. (round 2 only, older than this change) `stories/770.md` lines 35 and 51 say #770 and its partners "have the same owner (Clay)" or "belong to Clay"; #770 is Ryan's and was closed on 11 Dec.
6. (round 2 only, older than this change) two lane-table cells (E1-L5, E1-L41) are cut in the middle of a sentence at a fixed width, as in the published copy.

**Follow-up candidates** (real, not blocking, none caused by the removal): (a) 28 of the 124 stories are already closed on GitHub but still say "start now" (the claim stops safely on a closed issue); 

**Rounds used:** 2 of 2 allowed. The Task 12 checks were redone after the fix of round 1 (above).

## Pull request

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
