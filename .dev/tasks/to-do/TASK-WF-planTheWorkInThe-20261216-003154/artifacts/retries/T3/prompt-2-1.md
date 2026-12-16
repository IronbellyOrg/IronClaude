87cb20ce025b5fd3a7be303f1ede7a037174afd4
Review one task for spec compliance.

Task brief: ## Task 3: Refresh the assignee data of open issues from live GitHub

Depends on: Task 2

`open-issues-raw.json` is the 6 Dec snapshot. It names swill-ib as assignee on five issues (927, 672, 956, 961, 973; a whole-file count of seven also counts two author fields, lines 10955 and 10989, which must stay as they are). For every entry whose issue is in Task 2's keys, in the five above, or is Coder #569 or #505, read the live state and assignees with `gh issue view <number> --repo <repo> --json state,assignees` (read only). When the issue is OPEN, write the live assignee list into that entry's `assignees` array (jq on a temporary copy, then replace). When the issue is CLOSED (a closed story keeps its closing assignee, for example #672, #825, #1163), leave the entry untouched and list it in the result file. Entries that are not in the file (closed stories that were never in it) are skipped.

Acceptance criteria:
T3.AC1: A `jq` test over the entries whose live state is OPEN finds no swill-ib in `.assignees[].login` (the test and its output are saved in `./artifacts/t3-assignee-test.log`); the author fields at lines 10955 and 10989 are unchanged.
T3.AC2: A diff of the file against the snapshot copy shows changes only inside `assignees` arrays of the refreshed open entries; the result file lists each refreshed entry with the old and the live value and each closed entry left untouched.
T3.AC3: The command log in `./artifacts/t3-live-read.log` lists only `gh issue view` calls (no write method).
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 87cb20ce025b5fd3a7be303f1ede7a037174afd4
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T00:48:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/open-issues-raw.json live/open-issues-raw.json ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/open-issues-raw.json	2026-12-06 17:27:57.945955861 +0000
+++ open-issues-raw.json	2026-12-16 00:46:23.142535938 +0000
@@ -496,7 +496,7 @@
   {
     "assignees": [
       {
-        "login": "swill-ib"
+        "login": "clayphi"
       }
     ],
     "author": {
@@ -647,7 +647,7 @@
   {
     "assignees": [
       {
-        "login": "swill-ib"
+        "login": "ironbelly"
       }
     ],
     "author": {
@@ -671,7 +671,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "ironbelly"
+      }
+    ],
     "author": {
       "id": "U_kgDODHeonA",
       "is_bot": false,
@@ -745,7 +749,7 @@
   {
     "assignees": [
       {
-        "login": "swill-ib"
+        "login": "ironbelly"
       }
     ],
     "author": {
@@ -781,7 +785,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "U_kgDODHeonA",
       "is_bot": false,
@@ -1105,7 +1113,7 @@
   {
     "assignees": [
       {
-        "login": "swill-ib"
+        "login": "clayphi"
       }
     ],
     "author": {
@@ -1201,7 +1209,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "MDQ6VXNlcjczNjEyMjI=",
       "is_bot": false,
@@ -1495,7 +1507,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "U_kgDOC4-zJA",
       "is_bot": false,
@@ -5546,7 +5562,7 @@
   {
     "assignees": [
       {
-        "login": "clayphi"
+        "login": "ironbelly"
       }
     ],
     "author": {
@@ -7623,7 +7639,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "U_kgDOC4-zJA",
       "is_bot": false,
@@ -7904,7 +7924,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "MDQ6VXNlcjczNjEyMjI=",
       "is_bot": false,
@@ -8099,7 +8123,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "MDQ6VXNlcjczNjEyMjI=",
       "is_bot": false,
@@ -8401,7 +8429,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "MDQ6VXNlcjczNjEyMjI=",
       "is_bot": false,
@@ -9796,7 +9828,11 @@
     "short": "Coder"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "ironbelly"
+      }
+    ],
     "author": {
       "id": "U_kgDOC4-zJA",
       "is_bot": false,
@@ -10082,7 +10118,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "MDQ6VXNlcjczNjEyMjI=",
       "is_bot": false,
@@ -10624,7 +10664,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "MDQ6VXNlcjczNjEyMjI=",
       "is_bot": false,
@@ -10802,7 +10846,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "ironbelly"
+      }
+    ],
     "author": {
       "id": "MDQ6VXNlcjczNjEyMjI=",
       "is_bot": false,
@@ -10846,7 +10894,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "MDQ6VXNlcjczNjEyMjI=",
       "is_bot": false,
@@ -10948,7 +11000,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "ironbelly"
+      }
+    ],
     "author": {
       "id": "U_kgDOEWTcfQ",
       "is_bot": false,
@@ -11288,7 +11344,11 @@
     "short": "IronClaude"
   },
   {
-    "assignees": [],
+    "assignees": [
+      {
+        "login": "clayphi"
+      }
+    ],
     "author": {
       "id": "MDQ6VXNlcjczNjEyMjI=",
       "is_bot": false,

== tool trace and check output ==
tool trace of Task 3:
live reads (state and assignees per issue, tab separated key, repo, state, assignees; full command log in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t3-live-read.log, 28 'gh issue view' commands and no other command):
313	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
465	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
603	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
618	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
672	IronbellyOrg/IronClaude	CLOSED	[{"login":"swill-ib"}]
825	IronbellyOrg/IronClaude	CLOSED	[{"login":"swill-ib"}]
869	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
920	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
927	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
939	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
955	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
956	IronbellyOrg/IronClaude	OPEN	[{"login":"ironbelly"}]
958	IronbellyOrg/IronClaude	OPEN	[{"login":"ironbelly"}]
961	IronbellyOrg/IronClaude	OPEN	[{"login":"ironbelly"}]
971	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
973	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
993	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
994	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
995	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
1082	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
1141	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
1153	IronbellyOrg/IronClaude	OPEN	[{"login":"ironbelly"}]
1157	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
1162	IronbellyOrg/IronClaude	OPEN	[{"login":"ironbelly"}]
1163	IronbellyOrg/IronClaude	CLOSED	[{"login":"swill-ib"}]
1215	IronbellyOrg/IronClaude	OPEN	[{"login":"clayphi"}]
10569	IronbellyOrg/Coder	OPEN	[{"login":"ironbelly"}]
10505	IronbellyOrg/Coder	OPEN	[{"login":"ironbelly"}]

jq test over entries whose live state is OPEN, written to /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t3-assignee-test.log:
[]

check that the log holds only gh issue view commands: non-view commands = 0

author fields: in the snapshot the two author fields with swill-ib were at lines 10955 and 10989 (login lines with a trailing comma); lines shifted by the refreshed entries, they are now at lines 11011 and 11045 and are the same two author objects (compare the snapshot line numbers 10955 and 10989 with the new ones: both are '"login": "swill-ib",'). All lines of the whole-file grep now: 3306:        "login": "swill-ib" 11011:      "login": "swill-ib", 11045:      "login": "swill-ib", 

jq validity: ok; the file is still formatted exactly as jq prints it (the snapshot copy also was).

result file: the refreshed and the untouched closed entries are listed in R/william-removal/result-handoff-rebuild.md, section 'What changed per file', last two bullets.

== A2 fix pass (after review 1 found F1.1: the log held only the output) ==
t3-assignee-test.log now holds the jq command, its output and the author-line check; copy of the live data saved as artifacts/t3-live.json; probe re-run: grep -c -F jq t3-assignee-test.log -> 1 (before: 0)

== t3-assignee-test.log now ==
# Task 3 test: no swill-ib assignee on any entry whose live state is OPEN (live states from artifacts/t3-live-read.log and artifacts/t3-live.json, keys listed below)
OPEN keys: 313 465 603 618 869 920 927 939 955 956 958 961 971 973 993 994 995 1082 1141 1153 1157 1162 1215 10569 10505

$ jq --slurpfile L ./artifacts/t3-live.json '($L[0]|map(select(.state=="OPEN").key)) as $open | [.[]|select((.number|tostring) as $k|$open|index($k))|select(any(.assignees[]?;.login=="swill-ib"))|.number]' open-issues-raw.json
output:
[]

# author fields (must stay): lines of the whole-file grep
$ grep -n swill-ib open-issues-raw.json
3306:        "login": "swill-ib"
11011:      "login": "swill-ib",
11045:      "login": "swill-ib",
# the two lines ending with a comma are the author objects (snapshot lines 10955 and 10989, now shifted by the 20 refreshed entries); the line without a comma at 3306 is the assignee entry of CLOSED #672, which is left untouched.

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t3-assignee-test.log:1 anchor=the test and its output are saved in ./artifacts/t3-assignee-test.log chk=y,n,n,n family=t3-test-log fix=write the jq test command plus its output into t3-assignee-test.log first=start origin=new: the log holds only the output [] so the jq test it came from is absent.

Saved-probe re-check hit locations (may be empty): probe t3-test-log: grep -c -F jq /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t3-assignee-test.log -> 1 hit(s)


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
