f46ff461a8896000b59654dc19b1bfd0a68dc21c
Review one task for spec compliance.

Task brief: ## Task 9: Remove William from the epic, table and README generators

Depends on: Task 1

Edit `scripts/epic-files4.py` (the `LOGIN` table at line 21: drop the William entry; confirm from the file that no story can need it), `scripts/by-owner-table.py` (drop E4 from the `epics` dict; change the heading date to 15 Dec 2026; for the Origin column read first `snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json` and show "moved to <owner> 15 Dec" for a story whose owner differs from it, then run the existing 6 Dec comparison only for a story the 15 Dec test did not label, so the 15 Dec label wins, and add "moved to <owner> 15 Dec" to the legend and the docstring; no sentence in this script names William), `scripts/work-map.sh` (the comment at line 158 that names William: reword it without a name) and `templates/ITERATION-README-TEMPLATE-4.md` (line 3, last sentence: keep the Leandro move and add the 15 Dec move in the same single sentence; line 3 holds, once and word for word, the text "on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration and all his stories went to Clay and Ryan", and check 21 of Task 7 matches exactly that text). That one line is the only deliberate mention of William left in the handoff.

Acceptance criteria:
T9.AC1: `grep -n -i -E 'william|swill' scripts/epic-files4.py scripts/by-owner-table.py scripts/work-map.sh` prints nothing; the README template has the one sentence on line 3 and no other mention of William.
T9.AC2: `uv run --no-project python -c "import ast;ast.parse(open('scripts/epic-files4.py').read());ast.parse(open('scripts/by-owner-table.py').read())"` exits 0.
T9.AC3: Start state: none, launch path unchanged: scripts/epic-files4.py:11
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: f46ff461a8896000b59654dc19b1bfd0a68dc21c
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T01:06:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/scripts/epic-files4.py live/scripts/epic-files4.py ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/scripts/epic-files4.py	2026-12-07 18:13:47.430610284 +0000
+++ scripts/epic-files4.py	2026-12-16 01:06:01.288863959 +0000
@@ -18,7 +18,7 @@
 T = R / "templates"
 BUILT = datetime.datetime.now(ZoneInfo("America/Chicago")).strftime("%a %d %b %Y %H:%M")
 SHARED = "src/superclaude/core/WORKER-CONTRACT.md"
-LOGIN = {"Ryan": "ironbelly", "Clay": "clayphi", "William": "swill-ib"}
+LOGIN = {"Ryan": "ironbelly", "Clay": "clayphi"}
 
 # ---- inputs
 keymap = {}

== diff -u snapshot/scripts/by-owner-table.py live/scripts/by-owner-table.py ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/scripts/by-owner-table.py	2026-12-06 17:48:44.491653502 +0000
+++ scripts/by-owner-table.py	2026-12-16 01:06:00.263839990 +0000
@@ -3,7 +3,8 @@
 Columns: Epic | Feature (category) | Story | Issue | What it is | Size | Origin. Run from the run folder:
 uv run --no-project python scripts/by-owner-table.py
 Origin: "Iteration 3" = carried over from Iteration 3 (the story's note says so); "new 6 Dec" = an issue the plan first saw in the 6 Dec refresh
-(cards of batches 23 to 30); "moved to <owner> 6 Dec" = the owner ruling of 6 Dec; "planned" otherwise.
+(cards of batches 23 to 30); "moved to <owner> 6 Dec" = the owner ruling of 6 Dec; "moved to <owner> 15 Dec" = the owner ruling of 15 Dec 2026
+(a story whose owner differs from the one in snapshots/before-handoff-rebuild-15dec; it wins over the 6 Dec label); "planned" otherwise.
 """
 import json
 import re
@@ -12,20 +13,21 @@
 RUN = Path(__file__).resolve().parent.parent
 stories = json.loads((RUN / "plan/work-map/iteration-4/stories.json").read_text())
 before = {s["key"]: s["owner"] for s in json.loads((RUN / "snapshots/before-refresh-6dec/iteration-4-files/stories.json").read_text())}
+before15 = {s["key"]: s["owner"] for s in json.loads((RUN / "snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json").read_text())}
 new_cards = set()
 for n in range(23, 31):
     f = RUN / f"cards/batch-{n}-cards.md"
     if f.exists():
         new_cards |= {int(m) for m in re.findall(r"^## Issue (\d+):", f.read_text(), re.M)}
 
-epics = {"E1": "Ryan", "E2": "Clay", "E4": "William"}
+epics = {"E1": "Ryan", "E2": "Clay"}
 out = [
-    "# Iteration 4 plan by owner (updated 6 Dec 2026)",
+    "# Iteration 4 plan by owner (updated 15 Dec 2026)",
     "",
-    "Iteration 4 runs 7 to 20 Dec. It includes every issue still open at the end of Iteration 3 and the new issues found on 6 Dec; Leandro's work is reassigned (he left the project) and all reflect work is Clay's. "
+    "Iteration 4 runs 7 to 20 Dec. It includes every issue still open at the end of Iteration 3 and the new issues found on 6 Dec; Leandro's work is reassigned (he left the project), all reflect work is Clay's, and on 15 Dec every story of the third owner moved to Clay or Ryan. "
     "Each owner has one **epic**: a goal, split into **features** (categories) and **stories** (one issue each).",
     "",
-    "Origin: **Iteration 3** = carried over, still open; **new 6 Dec** = an issue first planned on 6 Dec; **moved to X 6 Dec** = moved by the owner on 6 Dec; **planned** = in the earlier Iteration 4 plan.",
+    "Origin: **Iteration 3** = carried over, still open; **new 6 Dec** = an issue first planned on 6 Dec; **moved to X 6 Dec** = moved by the owner on 6 Dec; **moved to X 15 Dec** = moved by the owner on 15 Dec; **planned** = in the earlier Iteration 4 plan.",
     "",
 ]
 for epic, person in epics.items():
@@ -43,7 +45,9 @@
             origin = "Iteration 3"
         elif s["key"] in new_cards:
             origin = "new 6 Dec"
-        if s["key"] in before and before[s["key"]] != s["owner"]:
+        if s["key"] in before15 and before15[s["key"]] != s["owner"]:
+            origin = f"moved to {s['owner']} 15 Dec"   # the 15 Dec label wins; the 6 Dec test runs only for a story it did not label
+        elif s["key"] in before and before[s["key"]] != s["owner"]:
             origin = f"moved to {s['owner']} 6 Dec"
         what = (s.get("short_title") or s["title"]).replace("|", "/").strip()
         out.append(f"| {epic} {person} | {s['feature_id'].split('-')[1]} {s['feature']} | {s['story_id']} | [{label}]({s['url']}) | {what} | {s['size']} | {origin} |")

== diff -u snapshot/scripts/work-map.sh live/scripts/work-map.sh ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/scripts/work-map.sh	2026-11-30 23:05:30.510431975 +0000
+++ scripts/work-map.sh	2026-12-16 01:06:02.269886898 +0000
@@ -155,7 +155,7 @@
 echo "## Overview"
 echo "| Epic | Owner | Goal | Features | Stories (all) | In Iteration 4 | Lanes in Iteration 4 (run in parallel) | Iteration 4 stories that can start now |"
 echo "|---|---|---|---|---|---|---|---|"
-awk -F'\t' '{print $2}' $W/epics.tsv | while read -r e; do   # every epic of epics.tsv has a row, also one with no story left (William after 30 Nov)
+awk -F'\t' '{print $2}' $W/epics.tsv | while read -r e; do   # every epic of epics.tsv has a row, also one with no story left (an owner whose stories all moved elsewhere)
   own=$(awk -F'\t' -v e="$e" '$2==e{print $1}' $W/epics.tsv); g=$(awk -F'\t' -v e="$e" '$2==e{print $3}' $W/epics.tsv)
   own=${own#Other (}; own=${own%)}
   ln=$(awk -F'\t' -v e="$e" 'index($2, e "-L")==1{print $2}' $W/lanes.tsv | sort -u | wc -l)

== diff -u snapshot/templates/ITERATION-README-TEMPLATE-4.md live/templates/ITERATION-README-TEMPLATE-4.md ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/templates/ITERATION-README-TEMPLATE-4.md	2026-12-07 18:26:29.300624225 +0000
+++ templates/ITERATION-README-TEMPLATE-4.md	2026-12-16 01:06:03.213908970 +0000
@@ -1,6 +1,6 @@
 # Iteration 4: the work files
 
-Generated {{BUILT}} Central from the iteration plan. The planning run lives in the IronFlow repository at `.dev/research/release-planning-20261127/`; paths such as `plan/...` and `scripts/...` named in these files' header lines are in that folder, not in IronClaude. Iteration 4 runs Monday 7 to Sunday 20 December. Its stories are in several repositories; the files all live here in IronClaude, and each story file names its repository and base branch. Open issues of Iteration 3 were carried into Iteration 4 on 4 Dec; on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay.
+Generated {{BUILT}} Central from the iteration plan. The planning run lives in the IronFlow repository at `.dev/research/release-planning-20261127/`; paths such as `plan/...` and `scripts/...` named in these files' header lines are in that folder, not in IronClaude. Iteration 4 runs Monday 7 to Sunday 20 December. Its stories are in several repositories; the files all live here in IronClaude, and each story file names its repository and base branch. Open issues of Iteration 3 were carried into Iteration 4 on 4 Dec; on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration and all his stories went to Clay and Ryan.
 
 ## How each owner starts
 

== tool trace and check output ==
$ grep -n -i -E 'william|swill' scripts/epic-files4.py scripts/by-owner-table.py scripts/work-map.sh
(grep exit 1; no lines above means nothing found)
$ grep -n -i william templates/ITERATION-README-TEMPLATE-4.md | cut -c1-40
3:Generated {{BUILT}} Central from the i
$ grep -c -i william templates/ITERATION-README-TEMPLATE-4.md (lines holding the word)
1
$ grep -c -F 'on 4 Dec Leandro left the project and his stories went to William, Ryan and Clay, and on 15 Dec William left the iteration and all his stories went to Clay and Ryan' templates/ITERATION-README-TEMPLATE-4.md
1
$ awk 'NR==3' template contains the sentence:
1
$ ast.parse both scripts
exit 0
$ bash -n scripts/work-map.sh
exit 0
$ the stories.json the table reads exists:
-rw-r--r-- 1 coder coder 916898 Dec  7 18:34 snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json
-rw-r--r-- 1 coder coder 609599 Dec  6 16:22 snapshots/before-refresh-6dec/iteration-4-files/stories.json
$ line 11 of epic-files4.py (launch path) snapshot vs live
import json, re, shutil, subprocess, datetime
import json, re, shutil, subprocess, datetime
$ diffs against the snapshot
== scripts/epic-files4.py
21c21
< LOGIN = {"Ryan": "ironbelly", "Clay": "clayphi", "William": "swill-ib"}
---
> LOGIN = {"Ryan": "ironbelly", "Clay": "clayphi"}
== scripts/by-owner-table.py
6c6,7
< (cards of batches 23 to 30); "moved to <owner> 6 Dec" = the owner ruling of 6 Dec; "planned" otherwise.
---
> (cards of batches 23 to 30); "moved to <owner> 6 Dec" = the owner ruling of 6 Dec; "moved to <owner> 15 Dec" = the owner ruling of 15 Dec 2026
> (a story whose owner differs from the one in snapshots/before-handoff-rebuild-15dec; it wins over the 6 Dec label); "planned" otherwise.
14a16
> before15 = {s["key"]: s["owner"] for s in json.loads((RUN / "snapshots/before-handoff-rebuild-15dec/plan/work-map/iteration-4/stories.json").read_text())}
21c23
< epics = {"E1": "Ryan", "E2": "Clay", "E4": "William"}
---
> epics = {"E1": "Ryan", "E2": "Clay"}
23c25
<     "# Iteration 4 plan by owner (updated 6 Dec 2026)",
---
>     "# Iteration 4 plan by owner (updated 15 Dec 2026)",
25c27
<     "Iteration 4 runs 7 to 20 Dec. It includes every issue still open at the end of Iteration 3 and the new issues found on 6 Dec; Leandro's work is reassigned (he left the project) and all reflect work is Clay's. "
---
>     "Iteration 4 runs 7 to 20 Dec. It includes every issue still open at the end of Iteration 3 and the new issues found on 6 Dec; Leandro's work is reassigned (he left the project), all reflect work is Clay's, and on 15 Dec every story of the third owner moved to Clay or Ryan. "
28c30
<     "Origin: **Iteration 3** = carried over, still open; **new 6 Dec** = an issue first planned on 6 Dec; **moved to X 6 Dec** = moved by the owner on 6 Dec; **planned** = in the earlier Iteration 4 plan.",
---
>     "Origin: **Iteration 3** = carried over, still open; **new 6 Dec** = an issue first planned on 6 Dec; **moved to X 6 Dec** = moved by the owner on 6 Dec; **moved to X 15 Dec** = moved by the owner on 15 Dec; **planned** = in the earlier Iteration 4 plan.",
46c48,50
<         if s["key"] in before and before[s["key"]] != s["owner"]:
---
>         if s["key"] in before15 and before15[s["key"]] != s["owner"]:
>             origin = f"moved to {s['owner']} 15 Dec"   # the 15 Dec label wins; the 6 Dec test runs only for a story it did not label
>         elif s["key"] in before and before[s["key"]] != s["owner"]:
== scripts/work-map.sh
158c158
< awk -F'\t' '{print $2}' $W/epics.tsv | while read -r e; do   # every epic of epics.tsv has a row, also one with no story left (William after 30 Nov)
---
> awk -F'\t' '{print $2}' $W/epics.tsv | while read -r e; do   # every epic of epics.tsv has a row, also one with no story left (an owner whose stories all moved elsewhere)
== templates/ITERATION-README-TEMPLATE-4.md
3c3
< Generated {{BUILT}} Central from the iteration plan. The planning run lives in the IronFlow repository at `.dev/research/release-planning-20261127/`; paths such as `plan/...` and `scripts/...` named in these files' header lines are in that folder, not in IronClaude. Iteration 4 runs Monday 7 to Sunday 20 December. Its stories 
---
> Generated {{BUILT}} Central from the iteration plan. The planning run lives in the IronFlow repository at `.dev/research/release-planning-20261127/`; paths such as `plan/...` and `scripts/...` named in these files' header lines are in that folder, not in IronClaude. Iteration 4 runs Monday 7 to Sunday 20 December. Its stories 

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
