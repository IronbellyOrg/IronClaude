9d4530ba2835ad1b045d207562a52ee0a35582c7
Review one task for spec compliance.

Task brief: ## Task 11: Re-run the build chain in the 6 Dec order

Depends on: Task 6, Task 7, Task 8, Task 9, Task 10

From the planning folder run, in this order, saving each command's output to `./artifacts/t11-<name>.log`: `scripts/split4.sh`, `scripts/mapinputs.sh`, `scripts/apply-xlink.sh`, `scripts/work-map.sh`, `scripts/overview.sh`, `uv run --no-project python scripts/epic-files4.py`, `uv run --no-project python scripts/by-owner-table.py`. Read each log before the next command; a failing command is fixed at its cause (in the edit that broke it), not skipped. `ITERATION-4.html` is read by check 13 and no script was found that writes it; record that in the result file.

Acceptance criteria:
T11.AC1: Every command exits 0 and its log is present; `plan/work-map/iteration-4/epics/` holds `E1-ironbelly.md` and `E2-clayphi.md` and no E4 file, and `plan/work-map/iteration-4/features/` holds no `E4*.md`.
T11.AC2: `plan/work-map/iteration-4/stories.json` lists only owners Ryan and Clay, and its story count equals the number of Iteration 4 rows of `plan/SPLIT-ALL.tsv` (the baseline of Task 1 minus the five moved stories); the five moved stories have no story file in `plan/work-map/iteration-4/stories/`.
T11.AC3: The rebuilt `plan/work-map/WORK-MAP.md` lists the five moved stories as Later with owner Clay and the note of Task 6.
T11.AC4: In the rebuilt `ITERATION-4-BY-OWNER.md`, #313 (William in the 6 Dec snapshot) and #825 (Clay in it) both read "moved to Clay 15 Dec".
T11.AC5: Clay's epic file `plan/work-map/iteration-4/epics/E2-clayphi.md` contains a link to each of the 13 Clay keys of Task 2 that stay in Iteration 4 (the 18 Clay keys minus the five moved; #825 is closed and among them), shown by a loop that prints each key found; Ryan's `E1-ironbelly.md` contains the five open Ryan stories of Task 2 plus Coder #569 and #505 (the closed #1163 is listed in the stories by its link as well).
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 9d4530ba2835ad1b045d207562a52ee0a35582c7
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T01:26:27Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== tool trace and check output ==
--- T11 trace (run from R); the logs are in the package artifacts folder ---
$ split4 (artifacts/t11-split4.log):
all issues by person: Ryan=83 Clay=125 
Iteration 4 set by person: Ryan=53 Clay=71 
$ mapinputs (artifacts/t11-mapinputs.log):
prerequisites outside the set still open: 1
story-overrides: 208 rows; in Iteration 4: 124
$ apply-xlink (artifacts/t11-apply-xlink.log):
dry_run=0; dependencies: 0; overlap pairs: 0; same-owner suggestions: 25
issue decision-context rows: 189; connected-decision rows: 1605
$ work-map (artifacts/t11-work-map.log):
work map: 208 stories; plan/work-map/WORK-MAP.md (2479 lines); plan/work-map/work-map.json (208 stories)
$ overview (artifacts/t11-overview.log):
overview: 352 lines
$ epic-files4 (artifacts/t11-epic-files4.log):
epic files: 2; story files: 124; files with a dash: 0
$ by-owner-table (artifacts/t11-by-owner-table.log):
rows: {'E1': 53, 'E2': 71}

$ exit codes: all seven commands exited 0 (the shell printed "<name> exit 0" for each as they ran)

$ artifacts/t11-verify.log
== epics folder
E1-ironbelly.md
E2-clayphi.md
== E4 files in features: 0
== stories.json owners
{"Clay":71,"Ryan":53}
story count: 124; Y rows of plan/SPLIT-ALL.tsv: 124; story files: 124
== the five moved stories have no story file and are not in stories.json
869: story file 'none', entries in stories.json 0
971: story file 'none', entries in stories.json 0
993: story file 'none', entries in stories.json 0
994: story file 'none', entries in stories.json 0
995: story file 'none', entries in stories.json 0
== the five are Later with owner Clay in WORK-MAP.md (plan/work-map/WORK-MAP.md) and in work-map.json
869: note=Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
   owner Clay epic E2
   WORK-MAP.md blocks for key 869: 1
971: note=Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
   owner Clay epic E2
   WORK-MAP.md blocks for key 971: 1
993: note=Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
   owner Clay epic E2
   WORK-MAP.md blocks for key 993: 1
994: note=Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
   owner Clay epic E2
   WORK-MAP.md blocks for key 994: 1
995: note=Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
   owner Clay epic E2
   WORK-MAP.md blocks for key 995: 1
== Clay keys of Task 2 that stay (13) in E2-clayphi.md
found 313 (313.md)
found 465 (465.md)
found 603 (603.md)
found 618 (618.md)
found 825 (825.md)
found 920 (920.md)
found 939 (939.md)
found 955 (955.md)
found 973 (973.md)
found 1082 (1082.md)
found 1141 (1141.md)
found 1157 (1157.md)
found 1215 (1215.md)
== Ryan keys (5 open + Coder 569 and 505 + closed 1163) in E1-ironbelly.md
found 956 (956.md)
found 958 (958.md)
found 961 (961.md)
found 1153 (1153.md)
found 1162 (1162.md)
found 1163 (1163.md)
found 10569 (coder-569.md)
found 10505 (coder-505.md)
== ITERATION-4-BY-OWNER.md Origin for 313 and 825
| E2 Clay | F2 Worker safety: launch guard, worktree boundary and unattended running | E2-F2-S7 | [#825](https://github.com/IronbellyOrg/IronClaude/issues/825) | [BUG] L1 launch-level guard does not protect integration (
| E2 Clay | F5 Release process and 6.0.0 leftovers | E2-F5-S2 | [#313](https://github.com/IronbellyOrg/IronClaude/issues/313) | Tests must not depend on old logs and planning documents under .dev/ | M | moved to Clay 15 
== count of 15 Dec labels: 22; of 6 Dec labels: 8
== stories whose owner differs, snapshot (published copy) vs rebuilt stories.json
313	William	Clay
465	William	Clay
603	William	Clay
618	William	Clay
825	William	Clay
920	William	Clay
939	William	Clay
955	William	Clay
956	William	Ryan
958	William	Ryan
961	William	Ryan
973	William	Clay
1082	William	Clay
1141	William	Clay
1153	William	Ryan
1157	William	Clay
1162	William	Ryan
1163	William	Ryan
1215	William	Clay
10505	Clay	Ryan
10569	Clay	Ryan
count: 21
by old to new:
      2 Clay	Ryan
     13 William	Clay
      6 William	Ryan
== keys in old stories.json and not in new (should be the five)
869 971 993 994 995
== keys in new and not in old


$ artifacts/t11-html.log
$ grep -n "ITERATION-4.html" scripts/*.sh scripts/*.py
scripts/check-workmap.py:198:for p in ["plan/work-map/WORK-MAP.md", "plan/work-map/work-map.json", "OVERVIEW-BY-PERSON.md", "ITERATION-4.html"]:
scripts/check-workmap.py:301:html = rd("ITERATION-4.html")
(grep exit 0)
$ writers: grep -n -E ">[ ]*ITERATION-4\.html|ITERATION-4\.html.*write|open\(.ITERATION-4" scripts/*
(exit 0)
$ ls -la ITERATION-4.html
-rw-r--r-- 1 coder coder 8434 Dec  1 21:43 ITERATION-4.html
$ grep -c -i -E "william|swill" ITERATION-4.html
0
$ grep -c "fetch(" ITERATION-4.html; fetch targets:
fetch('key-map.tsv')
fetch('plan/work-map/work-map.json')
$ ls plan/work-map/iteration-4/epics plan/work-map/iteration-4/features | head -50
E1-ironbelly.md
E2-clayphi.md
E1-F1.md E1-F10.md E1-F11.md E1-F2.md E1-F3.md E1-F4.md E1-F5.md E1-F6.md E1-F7.md E1-F8.md E1-F9.md E1.md E2-F1.md E2-F10.md E2-F11.md E2-F12.md E2-F13.md E2-F14.md E2-F15.md E2-F2.md E2-F3.md E2-F4.md E2-F5.md E2-F6.md E2-F7.md E2-F8.md E2-F9.md E2.md
$ story files of the five in stories/:
none
$ date of the generated files (build stamp):
coder   32947 2026-12-16 01:25:41.105276331 +0000 ITERATION-4-BY-OWNER.md
coder 1113970 2026-12-16 01:25:31.609112967 +0000 plan/work-map/WORK-MAP.md
coder  888626 2026-12-16 01:25:40.896272727 +0000 plan/work-map/iteration-4/stories.json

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
