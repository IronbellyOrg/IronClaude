110fbf3e8fa2d069113278fbd3198ee7874508f6
Review one task for spec compliance.

Task brief: ## Task 6: Make the Later note say why the five stories are later

Depends on: Task 5

Edit `scripts/mapinputs.sh` so that, for an issue listed in `plan/moved-later.tsv`, the note starts "Later, not in Iteration 4" and continues with the reason of that file instead of the card's fit and fit reason (which describe the earlier plan and would be false for these five). The prefix stays unchanged because `scripts/check-workmap.py` and `scripts/epic-files4.py` decide Iteration 4 membership by the prefix "In Iteration 4". Leave the rest of the script as it is, including the `cross-notes.tsv` heredoc (its lines that mention #869 are left as written; the story is Later, not removed).

Acceptance criteria:
T6.AC1: After the script runs, `plan/work-map/story-overrides.tsv` has, for each of the five keys, a note that begins "Later, not in Iteration 4" followed by the reason of `plan/moved-later.tsv`, and the notes of all other stories equal the notes produced by the unedited script on the same inputs (the comparison and its result are in `./artifacts/t6-notes.diff`, showing only the five rows).
T6.AC2: `grep -c 'In Iteration 4' plan/work-map/story-overrides.tsv` equals the number of Iteration 4 rows of `plan/SPLIT-ALL.tsv`.
T6.AC3: Start state: none, launch path unchanged: scripts/mapinputs.sh:7
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 110fbf3e8fa2d069113278fbd3198ee7874508f6
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T00:58:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/scripts/mapinputs.sh live/scripts/mapinputs.sh ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/scripts/mapinputs.sh	2026-12-07 17:24:03.698014417 +0000
+++ scripts/mapinputs.sh	2026-12-16 00:56:54.385803335 +0000
@@ -18,12 +18,15 @@
     gsub(/\t/," ",note); print k "\t-\t-\t" note }' plan/SPLIT-ALL.tsv plan/min50/EXPANDED-S.tsv /tmp/mi-fit.tsv > /tmp/mi-over.tsv
 # plan/work-map/start-waits.tsv (issue<TAB>text, written by hand): a start condition that is a state of the world, not an issue (for example "the watcher has run live for seven days"); the text replaces "start now" in the story's Starts line
 [ -f $W/start-waits.tsv ] || : > $W/start-waits.tsv
+# plan/moved-later.tsv (issue<TAB>reason, written by hand): stories the owner moved to a later iteration; their note says so and gives that reason instead of the card's fit (which describes the earlier plan)
+[ -f plan/moved-later.tsv ] || : > plan/moved-later.tsv
 # the awk above reads fit rows as the third file, so notes need a join: build them explicitly
 awk -F'\t' 'function cut(r,  p) { if (length(r)<=170) return r; p=index(substr(r,120), ". "); if (p>0 && p<=480) return substr(r,1,119+p); return (length(r)<=600) ? r : substr(r,1,600) "..." }   # end at a sentence, so a limit in the card is not cut off (review of 28 Nov, M5)
-  FILENAME==ARGV[1]{inn[$1]=$2; next} FILENAME==ARGV[2]{why[$1]=$8; wave[$1]=$2; next} FILENAME==ARGV[3]{fit[$1]=$2; fr[$1]=$3; next} FILENAME==ARGV[4]{wt[$1]=$2; next}
+  FILENAME==ARGV[1]{inn[$1]=$2; next} FILENAME==ARGV[2]{why[$1]=$8; wave[$1]=$2; next} FILENAME==ARGV[3]{fit[$1]=$2; fr[$1]=$3; next} FILENAME==ARGV[4]{wt[$1]=$2; next} FILENAME==ARGV[5]{ml[$1]=$2; next}
   END { for (k in inn) { if (inn[k]=="Y") { note="In Iteration 4"; if (wave[k]=="Q") note=note " (an open question is answered inside the work)"; else if (wave[k]=="F") note=note " (after the issue it needs)" }
+          else if (k in ml) { note="Later, not in Iteration 4: " ml[k] }
           else { r=cut(fr[k]); w=(k in why && why[k]!="")?why[k] ". ":""; note="Later, not in Iteration 4 (fit " fit[k] "): " w r }
-          gsub(/\t/," ",note); print k "\t" ((k in wt && inn[k]=="Y") ? wt[k] : "-") "\t-\t" note } }' plan/SPLIT-ALL.tsv plan/min50/EXPANDED-S.tsv /tmp/mi-fit.tsv plan/work-map/start-waits.tsv | sort -n > $W/story-overrides.tsv
+          gsub(/\t/," ",note); print k "\t" ((k in wt && inn[k]=="Y") ? wt[k] : "-") "\t-\t" note } }' plan/SPLIT-ALL.tsv plan/min50/EXPANDED-S.tsv /tmp/mi-fit.tsv plan/work-map/start-waits.tsv plan/moved-later.tsv | sort -n > $W/story-overrides.tsv
 # no time or capacity estimate anywhere (rule 12): cut the history clauses that name a duration
 sed -i -E 's/ \(a multi-week port \(the previous catch-up, Coder issue 356, took about nine days\)/ (a long port/; s/, about nine days last time//; s/ about nine days//g' $W/story-overrides.tsv
 # prerequisites outside the set that are still open (live read): they gate the start of the story that needs them

== tool trace and check output ==
--- T6 trace (run from R) ---
$ sed -n 7p scripts/mapinputs.sh
set -euo pipefail
$ sed -n 7p snapshots/before-handoff-rebuild-15dec/scripts/mapinputs.sh
set -euo pipefail
$ diff snapshots/before-handoff-rebuild-15dec/scripts/mapinputs.sh scripts/mapinputs.sh | grep -c '^[<>]'
7
$ bash scripts/mapinputs.sh (edited) -> exit 0; tail:
prerequisites outside the set still open: 1
story-overrides: 208 rows; in Iteration 4: 124
$ diff <unedited-script output on the same inputs> plan/work-map/story-overrides.tsv  (saved as t6-notes.diff, 10 changed lines)
57c57
< 869	-	-	Later, not in Iteration 4 (fit ready): -. The sources, the target files and the way to check each proposal all exist now; it is a documentation pass with no dependency.
---
> 869	-	-	Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
76c76
< 971	-	-	Later, not in Iteration 4 (fit needs-decision): -. No acceptance criteria and no chosen fields; the issue author (ironbelly) or Clay must decide what metadata goes in the templates and how its effect on the PR 967 check is measured.
---
> 971	-	-	Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
84,86c84,86
< 993	-	-	Later, not in Iteration 4 (fit needs-decision): -. Even after #991, no paid run may start without the owner's margin, model, budget and arm-specific go (evaluation design gate 6), none of which is recorded.
< 994	-	-	Later, not in Iteration 4 (fit needs-decision): -. No live Jev call may happen before the owner's permission, margin, pass level, budget and arm go (evaluation design gates 5 and 6), and none is recorded.
< 995	-	-	Later, not in Iteration 4 (fit needs-dependency): -. It cannot start before #991, #993 and #994 have produced results and at least one model arm is kept, and owner goes per arm are also missing.
---
> 993	-	-	Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
> 994	-	-	Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
> 995	-	-	Later, not in Iteration 4: on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
$ cat plan/moved-later.tsv
869	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
971	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
993	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
994	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
995	on 15 Dec 2026, moved from Iteration 4 to Iteration 5 on the board at Clay's request
$ grep -c 'In Iteration 4' plan/work-map/story-overrides.tsv
124
$ awk -F'\t' '$2=="Y"' plan/SPLIT-ALL.tsv | wc -l
124
$ diff of the unedited script vs edited script
20a21,22
> # plan/moved-later.tsv (issue<TAB>reason, written by hand): stories the owner moved to a later iteration; their note says so and gives that reason instead of the card's fit (which describes the earlier plan)
> [ -f plan/moved-later.tsv ] || : > plan/moved-later.tsv
23c25
<   FILENAME==ARGV[1]{inn[$1]=$2; next} FILENAME==ARGV[2]{why[$1]=$8; wave[$1]=$2; next} FILENAME==ARGV[3]{fit[$1]=$2; fr[$1]=$3; next} FILENAME==ARGV[4]{wt[$1]=$2; next}
---
>   FILENAME==ARGV[1]{inn[$1]=$2; next} FILENAME==ARGV[2]{why[$1]=$8; wave[$1]=$2; next} FILENAME==ARGV[3]{fit[$1]=$2; fr[$1]=$3; next} FILENAME==ARGV[4]{wt[$1]=$2; next} FILENAME==ARGV[5]{ml[$1]=$2; next}
24a27
>           else if (k in ml) { note="Later, not in Iteration 4: " ml[k] }
26c29
<           gsub(/\t/," ",note); print k "\t" ((k in wt && inn[k]=="Y") ? wt[k] : "-") "\t-\t" note } }' plan/SPLIT-ALL.tsv plan/min50/EXPANDED-S.tsv /tmp/mi-fit.tsv plan/work-map/start-waits.tsv | sort -n > $W/story-overrides.tsv
---
>           gsub(/\t/," ",note); print k "\t" ((k in wt && inn[k]=="Y") ? wt[k] : "-") "\t-\t" note } }' plan/SPLIT-ALL.tsv plan/min50/EXPANDED-S.tsv /tmp/mi-fit.tsv plan/work-map/start-waits.tsv plan/moved-later.tsv | sort -n > $W/story-overrides.tsv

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
