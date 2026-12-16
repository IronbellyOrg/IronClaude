235932d521bc9c74dbc53903852d838d18a6c0c7
Review one task for spec compliance.

Task brief: ## Task 10: Remove the E4 row and the William sentences from the hand-written inputs

Depends on: Task 5

Edit only hand-written inputs; generated files are rebuilt in Phase 5. In `plan/work-map/epics.tsv` delete the William E4 row (line 3) and reword any William mention in the E1 and E2 rows (the search decides). In `xlink/XLINK-04.md`, `XLINK-05.md`, `XLINK-08.md`, `XLINK-15.md`, `XLINK-16.md`, `XLINK-19.md`, `XLINK-20.md`, `XLINK-21.md`, `XLINK-22.md` and `XLINK-23.md` change each sentence that names William as an owner or actor to the new owner of that story in `plan/SPLIT-ALL.tsv` (for example the "William builds it now as written" sentences of XLINK-15 and "or William merges it first if it stays with William" of XLINK-22). Where a mechanical rename gives no single correct owner (the sentences at `xlink/XLINK-21.md` about line 524 and `xlink/XLINK-22.md` about lines 52 and 60), write neutral wording that names both new owners. Where both stories of an owner-difference sentence now have one owner, write "Same owner (X)" instead (for example `xlink/XLINK-21.md` about line 629, "Different owners (Clay holds #975, William holds #1082)"). Keep each file's structure and every issue reference so check 7 of `scripts/check-workmap.py` still holds. A mention that is only history may stay when it does not reach the handoff; the result file lists each kept mention with file and reason.

Acceptance criteria:
T10.AC1: `plan/work-map/epics.tsv` has rows for Ryan E1 and Clay E2 only and no William in its goals.
T10.AC2: A case-insensitive search for william and swill-ib in the ten xlink files lists only mentions recorded as kept history in the result file; each former hit now names Clay or Ryan consistently with `plan/SPLIT-ALL.tsv`.
T10.AC3: Each edit is a sentence-level change (no whole-file rewrite): the diffs against the snapshot copies are saved to `./artifacts/t10-xlink.diff` and show only changed sentences.
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 235932d521bc9c74dbc53903852d838d18a6c0c7
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T01:23:33Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/plan/work-map/epics.tsv live/plan/work-map/epics.tsv ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/plan/work-map/epics.tsv	2026-12-07 17:15:32.180446670 +0000
+++ plan/work-map/epics.tsv	2026-12-16 01:08:29.875325977 +0000
@@ -1,3 +1,2 @@
 Ryan	E1	the coordinator skill is built and its person-facing views (dashboard, work report, contact agents) and closeout and worktree tooling work, so an approved issue reaches a merged pull request without a person passing it along (plus the claim-pipeline, watcher and workspace-platform issues assigned to Ryan on GitHub, the watcher setup runbook rewrite and the seven-day live review of the watcher, which waits until the watcher has run live, and a few unassigned ones that share files with his coordinator stories or were moved to him to balance the load; owner ruling 1 Dec: every IronOps and InfraDocs issue is his, because only the ironbelly account can push to those repositories, so the pve and claude-pve infrastructure issues of Iteration 4 and IronOps#3, IronOps#5 and InfraDocs#26 of Iteration 3 are his); since 4 Dec also the repository governance decision from Leandro that only an organization owner can apply (rulesets on the private repositories, #839), and his own open Iteration 3 issues carried into Iteration 4
-Clay	E2	the claim and approval pipeline, the review panel and troubleshoot are dependable, all reflect work and the review rules around it are dependable (reflect, workflow surgical remediation, adversarial scoring, when a finding blocks; owner ruling 6 Dec: it all went to Clay; the spec-panel step of sc:design and the bounded recovery for a review agent that does not deliver stay with William), the coordinator runs reliably in workspaces (sweep, wake, restart), and the Orca build and Coder workspace platform stay current and keep our changes working (owner ruling 30 Nov: the whole Orca catch-up, the upstream sync assessment and the central upstream monitor, read together as one cluster in ORCA-UPSTREAM-CLUSTER.md), and ccsession and the model aliases and ids are consistent and documented (plus the release, Ironbrain, closeout, watcher and GFxAI issues already assigned to Clay, and no Ironeye issue: since the owner rule of 2 Dec every Ironeye issue is Ryan's); since 4 Dec also, from Leandro, the unattended mode of /sc:implement (read with #930), the IronFlow CI spec review and the llm-workflows new-project route, and his own open Iteration 3 issues carried into Iteration 4
-William	E4	tests and tooling stay clean (no test reads committed .dev files, ruff follows the Coder image pin), the eval framework compares model combinations and its experiment arms (the three model-testing arms of the complexity evaluator wait for its baseline), agents keep to the outcome the user asked for and pull requests follow the mandatory workflow and template (#955, #956, #958, #961, all from one pull request incident), the routing docs carry the analysis of #571, the spec-panel step ends sc:design (#603), issue templates help detect overlaps, a review agent that does not deliver its report gets a bounded recovery (#465), and small closeouts and bug fixes in IronClaude, including the first phase of the skill pipeline (owner ruling 4 Dec: Leandro left the project and William took most of his work, in bundles of similar work; owner ruling 6 Dec: all reflect work and the review rules around it, that is reflect, workflow surgical remediation, adversarial scoring and when a finding blocks, went to Clay, and six small stories moved from Clay to William; William pushes only to IronClaude, IronOrca and IronFlow, so nothing in Coder, Ironeye, IronOps, InfraDocs, llm-workflows or GFxAI is his)
+Clay	E2	the claim and approval pipeline, the review panel and troubleshoot are dependable, all reflect work and the review rules around it are dependable (reflect, workflow surgical remediation, adversarial scoring, when a finding blocks; owner ruling 6 Dec: it all went to Clay; the spec-panel step of sc:design (#603) and the bounded recovery for a review agent that does not deliver its report (#465) came to Clay on 15 Dec), the coordinator runs reliably in workspaces (sweep, wake, restart), and the Orca build and Coder workspace platform stay current and keep our changes working (owner ruling 30 Nov: the whole Orca catch-up, the upstream sync assessment and the central upstream monitor, read together as one cluster in ORCA-UPSTREAM-CLUSTER.md), and ccsession and the model aliases and ids are consistent and documented (plus the release, Ironbrain, closeout, watcher and GFxAI issues already assigned to Clay, and no Ironeye issue: since the owner rule of 2 Dec every Ironeye issue is Ryan's); since 4 Dec also, from Leandro, the unattended mode of /sc:implement (read with #930), the IronFlow CI spec review and the llm-workflows new-project route, and his own open Iteration 3 issues carried into Iteration 4

== tool trace and check output ==
--- T10 trace (run from R) ---
$ cat plan/work-map/epics.tsv | cut -f1,2
Ryan	E1
Clay	E2
$ grep -c -i -E "william|swill" plan/work-map/epics.tsv
0
$ case-insensitive search for william and swill-ib in the ten xlink files (after)
XLINK-05:391:- **Evidence:** #354 comment (swill-ib, 2026-11-09): "`pm-agent` exists as an **agent definition**, not an i
$ the same search in the snapshot copies, count per file
XLINK-04 1
XLINK-05 4
XLINK-08 1
XLINK-15 1
XLINK-16 3
XLINK-19 2
XLINK-20 1
XLINK-21 11
XLINK-22 19
XLINK-23 9
$ the other xlink files are byte-equal to the snapshot (cmp), none printed means equal
$ owners today (plan/SPLIT-ALL.tsv: key in-iteration person) for every key an edited sentence names
553: Y Clay 612: Y Clay 917: N Clay 924: N Clay 973: Y Clay 956: Y Ryan 961: Y Ryan 1150: Y Clay 322: N Clay 1091: Y Ryan 869: N Clay 1101: Y Clay 1082: Y Clay 733: Y Clay 1086: Y 
Clay 1037: Y Clay 975: Y Clay 984: Y Clay 1215: Y Clay 900: Y Ryan 958: Y Ryan 465: Y Clay 1157: Y Clay 1158: N Clay 1152: N Clay 1115: N Clay 1047: Y Ryan 1153: Y Ryan 1053: Y Rya
n 1088: Y Ryan 618: Y Clay 1093: Y Clay 1162: Y Ryan 1163: Y Ryan 672: N Clay 939: Y Clay 531: N Clay 487: N Clay
$ 674 and 857 and 867 and 878 in plan/excluded.tsv
867	Moved to Iteration 3 on 30 Nov 2026 at the owner's request (board Iteration field set, assigned to swill-i
878	Moved to Iteration 3 on 30 Nov 2026 at the owner's request (see 867)
857	Closed on GitHub by 1 Dec 2026 (refresh of 1 Dec found it closed); out of the plan
674	Closed on GitHub by 4 Dec 2026 (live read during the Iteration 3 carry-over refresh); out of the plan
$ issue-reference comparison (artifacts/t10-refs.log)
issue-reference multiset ('#N' tokens) snapshot vs live; '<' = fewer now, '>' = more now:
== XLINK-04
== XLINK-05
<      17 #867
>      18 #867
<      17 #878
>      18 #878
== XLINK-08
== XLINK-15
== XLINK-16
== XLINK-19
== XLINK-20
== XLINK-21
<     167 #1150
>     168 #1150
<      10 #958
>      11 #958
== XLINK-22
== XLINK-23
== epics.tsv (the deleted epic row of the person who left carried these five)
<       1 #571
<       1 #955
<       1 #956
<       1 #958
<       1 #961
$ the diff of the ten files and epics.tsv is in ./artifacts/t10-xlink.diff (read it)

$ family probe of review round 1 (artifacts/t10-ownscan.log): before 4 hits, after the fix:
XLINK-22.md:325 pair [973, 1093] owners Clay/Clay says DIFFERENT: ...e plan built from it does not turn a deterministic-first diagnosis back into a prose fix. The two owners agree the field names before either builds.
NEW mismatches: 0
$ uv run --no-project python artifacts/t10-ownscan.py (run again now)
NEW mismatches: 0
$ the remaining william and swill-ib hits in the ten files
XLINK-05:391:- **Evidence:** #354 comment (swill-ib, 2026-11-09): "`pm-agent` exists as an 
$ sed -n 43p xlink/XLINK-15.md | grep -o "same owner (Clay) in Iteration 4"
same owner (Clay) in Iteration 4
$ sed -n 212p xlink/XLINK-15.md | grep -o "Owners differ (#955 Clay, #956 Ryan) in Iteration 4."
Owners differ (#955 Clay, #956 Ryan) in Iteration 4.
$ sed -n 646p xlink/XLINK-21.md | grep -o "same owner (Clay), and the shared part is one record file, so no move is needed"
same owner (Clay), and the shared part is one record file, so no move is needed
$ sed -n 325p xlink/XLINK-22.md | grep -o "The owner (Clay) agrees the field names once before either builds."
The owner (Clay) agrees the field names once before either builds.
$ owners: 955 957 984 1215 973 1093 956
955 Clay; 957 Clay; 984 Clay; 1215 Clay; 973 Clay; 1093 Clay; 956 Ryan; 

$ the date-claim probe (every "15 Dec" in the ten files and epics.tsv), after the repair
xlink/XLINK-16.md:124:agree on them before #956 is built. One owner should hold both (since 15 Dec both are Ryan's).
xlink/XLINK-16.md:127:A rather than inventing passes"; owners from `plan/SPLIT-ALL.tsv` (on 15 Dec both Ryan's).
plan/work-map/epics.tsv:2: review agent that does not deliver its report (#465) came to Clay on 15 Dec), the coordinator runs reliably in work
$ owners of the stories those sentences name: old (snapshot SPLIT-ALL) and new
553: old=Clay new=Clay
612: old=Clay new=Clay
1053: old=Ryan new=Ryan
1088: old=Ryan new=Ryan
956: old=William new=Ryan
961: old=William new=Ryan
603: old=William new=Clay
465: old=William new=Clay
$ own owner scan again
NEW mismatches: 0

Delta diff from the previous reviewed tree (empty on the first review): Delta from the reviewed tree (the three sentences of F2.1 to F2.3, before then after; nothing else changed in the files of this task):
xlink/XLINK-04.md:476  - "Same owner (Clay holds #553 and #612) in Iteration 4 since 15 Dec, and #612 is conditional on Iteration 3 #611 ..."
xlink/XLINK-04.md:476  + "Same owner (Clay holds #553 and #612) in Iteration 4, and #612 is conditional on Iteration 3 #611 ..."
xlink/XLINK-22.md:61   - "... and #1053 is Ryan's again since 15 Dec ;; add-overlap #1053 #1088 merge-scope: ..."
xlink/XLINK-22.md:61   + "... and #1053 is Ryan's ;; add-overlap #1053 #1088 merge-scope: ..."
xlink/XLINK-22.md:78   - "same-owner #1053 #1088: Ryan should hold both (#1053 is Ryan's again since 15 Dec)"
xlink/XLINK-22.md:78   + "same-owner #1053 #1088: Ryan should hold both (#1053 is Ryan's)"
Also regenerated: artifacts/t10-xlink.diff. The date-claim probe (artifacts/retries/T10/probe-2-1.md) lists every sentence with "15 Dec" in the ten files and epics.tsv and checks each against the owners in the snapshot and now.

Earlier blocking findings of this start (empty on the first review): F2.1 sev=blocking trigger=B2 ac=scope at=xlink/XLINK-04.md:476 anchor=plan/SPLIT-ALL.tsv:5 chk=n,y,n,n family=invented-date-claim fix=write "Same owner (Clay holds #553 and #612) in Iteration 4, and #612 is conditional ..." (drop "since 15 Dec") first=late origin=late: the new text says #553 and #612 have had one owner since 15 Dec, but both were already Clay's in the snapshot
F2.2 sev=blocking trigger=B2 ac=scope at=xlink/XLINK-22.md:61 anchor=plan/SPLIT-ALL.tsv:142 chk=n,y,n,n family=invented-date-claim fix=write "and #1053 is Ryan's" (drop "again since 15 Dec") first=late origin=late: #1053 was Ryan's in the snapshot and nothing moved it on 15 Dec
F2.3 sev=blocking trigger=B2 ac=scope at=xlink/XLINK-22.md:78 anchor=plan/SPLIT-ALL.tsv:142 chk=n,y,n,n family=invented-date-claim fix=write "(#1053 is Ryan's)" (drop "again since 15 Dec") first=late origin=late: same false claim as F2.2, in the Adjustment proposed line

Saved-probe re-check hit locations (may be empty): xlink/XLINK-04.md:476
xlink/XLINK-22.md:61
xlink/XLINK-22.md:78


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
