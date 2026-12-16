31c80812e61a998d42b98797e32e23c75b6bcce6
Review one task for spec compliance.

Task brief: ## Task 5: Remove William from the split in scripts/split4.sh

Depends on: Task 3, Task 4

Edit `scripts/split4.sh`: delete the William light-work rule W (the `SHARE` variable from `WILLIAM_SHARE`, the `want`, `quota`, `e[]` selection and the two fill loops in the awk END block, the read of `plan/william-not.tsv` and its `wnot` array; the file itself stays on disk as history); delete the swill-ib entry of the `nm` table; add swill-ib to the jq filter that already ignores IB-Lea (`select(. != "IB-Lea")`) so a stale swill-ib assignee is ignored the way Leandro's is; read `plan/moved-later.tsv` and remove its issues from `/tmp/s4-inset.tsv` after the in-set additions are appended; reword the comments that name William (the header rule list and people, the line about verify-and-close chores, the line about issues that wait on another issue) so that exactly one header sentence records that William left on 15 Dec 2026 and his assignee is ignored. Keep every other rule (0, O, 1, T). Run the script once and read its two summary lines.

Acceptance criteria:
T5.AC1: `grep -n -i -E 'william|swill|WILLIAM_SHARE' scripts/split4.sh` prints exactly two kinds of line: the one header sentence about 15 Dec 2026 and the jq filter line that ignores IB-Lea and swill-ib; it prints no `WILLIAM_SHARE`, no `nm` entry and no rule W text. The output is saved to `./artifacts/t5-grep.log`.
T5.AC2: `plan/SPLIT-ALL.tsv` has no row with person William and no row with person "Other (swill-ib)"; exactly the five keys of `plan/moved-later.tsv` changed from in-iteration Y to N against the baseline of Task 1; the summary lines of the run are saved to `./artifacts/t5-split.log`.
T5.AC3: The 14 former Later William stories (322, 487, 489, 531, 560, 561, 562, 672, 678, 924, 1152, 1158, 1159, 1169) are Clay's by their theme (672 included, after the swill-ib assignee is ignored), shown by a loop over the file.
T5.AC4: Start state: none, launch path unchanged: scripts/split4.sh:19
Global constraints: ## Constraints

- Paths written as `plan/...`, `scripts/...`, `templates/...`, `xlink/...`, `snapshots/...`, `qa/...`, `william-removal/...`, `open-issues-raw.json`, `PROCESS.md` and `apply-log.md` are relative to the IronFlow planning folder (forensic path, prose only: /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/). Run every script from that folder. Paths starting `.dev/` or `src/` are relative to the IronClaude worktree where this package lives. `./artifacts/` always means the artifacts folder of this package in the IronClaude worktree, also for commands run from the planning folder (write there by the package's path in the worktree).
- Closed stories are kept in the plan (the brief: "closed ones included so counts stay whole"; a closed story keeps its closing assignee). The repair of the checks follows from that: check 2 accepts a CLOSED story, check 11 accepts the swill-ib closing assignee of a CLOSED issue, and a story the login cannot read at all is listed as not verifiable and never fails a check.
- Writes to GitHub and ClickUp are not done by this plan: no issue, assignee, label, comment, board field or ClickUp item is written. The only outward actions are the push of the topic branch, the opening of the pull request through `/sc:pr-submit --monitor 3`, and what that monitor itself does on that pull request (its replies, resolutions and fix pushes). Never merge; a person merges. Pull requests go to IronbellyOrg/IronClaude only.
- History files are never rewritten: `PROCESS.md` and `apply-log.md` get an appended dated entry only; `snapshots/`, `plan/william-not.tsv`, `plan/ongoing-work-*`, the Iteration 3 handoff files and the one-off scripts of earlier days (`apply-william-30nov.sh`, `william-addendum-files.py`, `reassign-6dec.sh`, `apply-iter4.sh`, `split.sh`, `addendum-files.py`, `expand-report.sh`) stay as they are.
- The counts in the result file are the real counts the rebuild produces. The counts the William plan expected (Clay 78, Ryan 51) are a reference to explain differences against, not a pass condition.
- The result file is created as a stub first and filled section by section. Plain English, no em dashes or en dashes in anything written, no size number given as a limit.
- The published handoff and the planning copy of it are identical today, and the repairs of commits 9b647e653, 44335ccd9 and c7b3d235b must still hold after the rebuild. A rebuilt page carries a build stamp, so a stamp-only difference is a class of its own when the rebuilt folder is compared with the published one.
Start sha: 31c80812e61a998d42b98797e32e23c75b6bcce6
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-16T00:55:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild projectPath=/home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild. Call codegraph only when index_state: fresh, never to widen scope. The files of this task are in the IronFlow planning folder R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127 (no codegraph index, graph:not_initialized); Q2b ran on the Grep/Read floor.

NOTE: the product files of this task live outside the git repository of the worktree, so 'git diff' of the worktree is empty for them. Below, 'diff -u' of each touched file against the pre-edit copy in R/snapshots/before-handoff-rebuild-15dec (taken by Task 1 before any edit), then the tool trace of checks run. Read the live files yourself. Package artifacts are in /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/ (the retries folder is off limits).

== diff -u snapshot/scripts/split4.sh live/scripts/split4.sh ==
--- /home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/snapshots/before-handoff-rebuild-15dec/scripts/split4.sh	2026-12-06 16:42:21.315892530 +0000
+++ scripts/split4.sh	2026-12-16 00:54:33.266293871 +0000
@@ -1,86 +1,59 @@
 #!/usr/bin/env bash
-# Splits ALL issues of the set among Ryan, Clay and William (and "Other" for issues held by someone else).
-# Leandro (IB-Lea) left the project on 4 Dec 2026 (owner): an IB-Lea assignee is ignored, and his themes and stories went to William, Ryan and Clay.
+# Splits ALL issues of the set between Ryan and Clay (and "Other" for issues held by someone else).
+# Leandro (IB-Lea) left the project on 4 Dec 2026 and William (swill-ib) on 15 Dec 2026 (owner): an assignee of either is ignored, and their themes and stories follow plan/theme-owner.tsv and plan/person-overrides.tsv.
 # Inputs: plan/TIERS.tsv (issue, fit, tier, size, priority, kind, architecture, unmet dependencies, title),
 #   plan/BUCKETS.md (bucket per issue), plan/theme-owner.tsv (bucket<TAB>person), plan/min50/EXPANDED-S.tsv (the Iteration 4 set: wave not "out"),
-#   open-issues-raw.json (assignees, author, repo), plan/person-overrides.tsv (issue<TAB>person<TAB>reason, optional).
+#   open-issues-raw.json (assignees, author, repo), plan/person-overrides.tsv (issue<TAB>person<TAB>reason, optional),
+#   plan/moved-later.tsv (issue<TAB>reason, optional: stories the owner moved to a later iteration; they leave the Iteration 4 set and stay in the plan).
 # Rules, in order (the rule is written in the output):
-#   0  ccsession work goes to Clay (owner, 25 Nov);  an issue held on GitHub by someone outside the four stays with them ("Other")
+#   0  ccsession work goes to Clay (owner, 25 Nov);  an issue held on GitHub by someone outside the two stays with them ("Other")
 #      Ironeye issues (keys 40000 to 49999) were worked only by Clay or Ryan (owner, 30 Nov); since 2 Dec they are Ryan's only (owner: the owner's account has read-only access to Ironeye)
 #      IronOps and InfraDocs issues (keys 30000 to 39999 and 60000 to 69999) are Ryan's only (owner, 1 Dec: only the ironbelly account can push there)
 #   O  an override from plan/person-overrides.tsv
-#   1  an issue already assigned to Ryan (ironbelly), Clay (clayphi) or William (swill-ib) stays with that person
+#   1  an issue already assigned to Ryan (ironbelly) or Clay (clayphi) stays with that person
 #   T  otherwise the owner of its theme (bucket) from plan/theme-owner.tsv
-#   W  William, the fourth developer, gets the lightest and least complicated work: from the Iteration 4 set, only issues that are
-#      tier 1 or 2, size XS or S, no architecture change, kind other than decision, no unmet dependency, not ccsession, not assigned to anyone,
-#      not touching security, secrets, permissions or rulesets (title words), taken smallest first, spread over the three owners in proportion
-#      to their counts, up to WILLIAM_SHARE (default 0.10) of the Iteration 4 set.
 # Output: plan/SPLIT-ALL.tsv: issue, in-iteration (Y/N), person, rule, bucket, size, tier, title. Proposal only; nothing is written to GitHub.
 set -euo pipefail
 R=/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127
 cd "$R"
-SHARE=${WILLIAM_SHARE:-0.10}
 awk 'BEGIN{FS="|"} /^## Bucket [0-9]+/{b=$0; sub(/^## Bucket /,"",b); sub(/:.*/,"",b)} /^\| *[0-9]+ *\| *#[0-9]+ *\|/{x=$3; gsub(/[ #]/,"",x); print x "\t" b}' plan/BUCKETS.md > /tmp/s4-bucket.tsv
-# an IB-Lea assignee is ignored: Leandro left the project on 4 Dec 2026 (owner), so his issues follow overrides and themes
-jq -r '.[]|[.assignees[].login|select(. != "IB-Lea")] as $a|[.number,(if ($a|length)==0 then "-" else ($a|join("+")) end),.author.login]|@tsv' open-issues-raw.json > /tmp/s4-people.tsv
+# an assignee who left the project is ignored (see the header): the issue follows overrides and themes
+jq -r '.[]|[.assignees[].login|select(. != "IB-Lea" and . != "swill-ib")] as $a|[.number,(if ($a|length)==0 then "-" else ($a|join("+")) end),.author.login]|@tsv' open-issues-raw.json > /tmp/s4-people.tsv
 awk -F'\t' '$2!="out"{print $1}' plan/min50/EXPANDED-S.tsv > /tmp/s4-inset.tsv
-# issues the owner added to the Iteration 4 set by hand (plan/in-set-additions.tsv: issue<TAB>reason), for example verify-and-close chores for William
+# issues the owner added to the Iteration 4 set by hand (plan/in-set-additions.tsv: issue<TAB>reason), for example verify-and-close chores
 [ -f plan/in-set-additions.tsv ] && cut -f1 plan/in-set-additions.tsv >> /tmp/s4-inset.tsv || true
+# stories the owner moved to a later iteration (plan/moved-later.tsv: issue<TAB>reason) leave the Iteration 4 set after the additions are appended; they stay in the plan as Later stories
+if [ -f plan/moved-later.tsv ]; then cut -f1 plan/moved-later.tsv | sort -u > /tmp/s4-moved.tsv; else : > /tmp/s4-moved.tsv; fi
+grep -v -x -F -f /tmp/s4-moved.tsv /tmp/s4-inset.tsv > /tmp/s4-inset.new || true
+mv /tmp/s4-inset.new /tmp/s4-inset.tsv
 [ -f plan/person-overrides.tsv ] || : > plan/person-overrides.tsv
 [ -f plan/excluded.tsv ] || : > plan/excluded.tsv   # issues taken out of the set (for example already in Iteration 3)
-# issues that wait on another issue (dependency lines "- #A needs #B": A) and issues in a shared-scope pair: not for William (review of 27 Nov, M7)
-awk '/^#+ .*Notes/{exit} /^- #[0-9]+ needs #[0-9]+/{x=$2; sub(/#/,"",x); print x}' plan/DEPENDENCIES.md | sort -u > /tmp/s4-needs.tsv
-awk '/^## Pair #/{a=$3; b=$5; gsub(/#/,"",a); gsub(/#/,"",b)} /^- \*\*Proposed action:\*\*/{x=$0; sub(/^- \*\*Proposed action:\*\* */,"",x); sub(/[ ,.:;].*$/,"",x); if (x=="merge-scope" || x=="close-as-duplicate") { print a; print b }}' overlap/OVERLAP-REPORT.md | sort -u > /tmp/s4-scope.tsv
 # issues whose card theme names ccsession (the title alone missed #926, which edits the ccsession model files; review of 28 Nov, B1)
 awk '/^## Issue [0-9]+:/{k=$3; sub(":","",k)} /^- \*\*Theme:\*\*/ && tolower($0) ~ /ccsession/{print k}' cards/batch-*-cards.md | sort -u > /tmp/s4-cctheme.tsv
-awk -F'\t' -v share="$SHARE" '
-  BEGIN { nm["ironbelly"]="Ryan"; nm["clayphi"]="Clay"; nm["swill-ib"]="William"; sz["XS"]=1; sz["S"]=2; sz["M"]=3; sz["L"]=4; sz["XL"]=5 }
+awk -F'\t' '
+  BEGIN { nm["ironbelly"]="Ryan"; nm["clayphi"]="Clay" }
   FILENAME=="/tmp/s4-bucket.tsv" { bucket[$1]=$2; next }
   FILENAME=="/tmp/s4-people.tsv" { asg[$1]=$2; next }
   FILENAME=="/tmp/s4-inset.tsv" { ins[$1]=1; next }
+  FILENAME=="/tmp/s4-cctheme.tsv" { cct[$1]=1; next }
   FILENAME=="plan/theme-owner.tsv" { th[$1]=$2; next }
   FILENAME=="plan/person-overrides.tsv" { po[$1]=$2; por[$1]=$3; next }
-  FILENAME=="/tmp/s4-needs.tsv" { hasneeds[$1]=1; next }
-  FILENAME=="/tmp/s4-scope.tsv" { inscope[$1]=1; next }
-  FILENAME=="/tmp/s4-cctheme.tsv" { cct[$1]=1; next }
   FILENAME=="plan/excluded.tsv" { exc[$1]=1; next }
-  FILENAME=="plan/william-not.tsv" { wnot[$1]=1; next }
   FILENAME=="plan/TIERS.tsv" {
     if ($1 in exc) next
-    n++; num[n]=$1; tier[n]=$3; size[n]=$4; arch[n]=$7; kind[n]=$6; unmet[n]=$8; title[n]=$9; b=bucket[$1]; bk[n]=b; inn[n]=($1 in ins)?"Y":"N"
+    n++; num[n]=$1; tier[n]=$3; size[n]=$4; title[n]=$9; b=bucket[$1]; bk[n]=b; inn[n]=($1 in ins)?"Y":"N"
     a=asg[$1]; cc=(tolower($9) ~ /ccsession/ || ($1 in cct)); m=split(a, parts, "+"); held=(a!="-"); who=""
     for (i=1;i<=m;i++) if (parts[i] in nm) { held=0; if (who=="") who=nm[parts[i]] }
     if (cc) { person[n]="Clay"; rule[n]="0 ccsession"; next }
     if (($1>=30000 && $1<50000) || ($1>=60000 && $1<70000)) { person[n]="Ryan"; rule[n]="0 IronOps, Ironeye and InfraDocs work is Ryan'"'"'s (owner, 1 and 2 Dec)"; next }
-    if (held) { person[n]="Other (" a ")"; rule[n]="0 held by someone outside the four"; next }
+    if (held) { person[n]="Other (" a ")"; rule[n]="0 held by someone outside the two"; next }
     if ($1 in po) { person[n]=po[$1]; rule[n]="O " por[$1]; next }
     if (who!="") { person[n]=who; rule[n]="1 assigned on GitHub"; next }
     person[n]=(b in th)?th[b]:"Ryan"; rule[n]="T theme " b
   }
   END {
-    N=0; for (i=1;i<=n;i++) if (inn[i]=="Y") { N++; c[person[i]]++ }
-    want=int(share*N+0.5); T=c["Ryan"]+c["Clay"]
-    # eligible for William, smallest first
-    for (i=1;i<=n;i++) {
-      if (inn[i]!="Y" || person[i] !~ /^(Ryan|Clay)$/ || rule[i] ~ /^(0|1|O)/) continue
-      if (num[i]>=40000 && num[i]<50000) continue   # Ironeye (key offset 40000) is worked only by Clay or Ryan (owner rule, 30 Nov)
-      # William pushes only to IronClaude (keys below 10000), IronOrca (20000 to 29999) and IronFlow (80000 to 89999) (owner, 4 Dec); the first run of 6 Dec gave him two Coder issues
-      # The light-work rule also skips IronOrca: on 6 Dec the owner did not approve moving IronOrca stories to William, so it takes only IronClaude and IronFlow issues
-      if (!(num[i]<10000 || (num[i]>=80000 && num[i]<90000))) continue
-      if (tier[i]!=1 || (num[i] in wnot) || (num[i] in hasneeds) || (num[i] in inscope) || arch[i]!="none" || kind[i]=="decision" || (size[i]!="XS" && size[i]!="S")) continue
-      if (unmet[i]!="-" && unmet[i]!="") continue
-      if (tolower(title[i]) ~ /security|secret|token|credential|permission|ruleset|protection|unattended|worker contract/) continue
-      e[++ne]=i; key[i]=sprintf("%d%06d", sz[size[i]], num[i])
-    }
-    for (x=1;x<=ne;x++) for (y=x+1;y<=ne;y++) if (key[e[y]] < key[e[x]]) { t=e[x]; e[x]=e[y]; e[y]=t }
-    split("Ryan Clay", P, " ")
-    for (k=1;k<=2;k++) quota[P[k]]=int(want*c[P[k]]/T+0.5)
-    got=0
-    for (x=1;x<=ne && got<want;x++) { i=e[x]; p=person[i]; if (taken[p]<quota[p]) { taken[p]++; got++; person[i]="William"; rule[i]="W lightest work (was " p ", theme " bk[i] ")" } }
-    # fill up any shortfall from the remaining eligible
-    for (x=1;x<=ne && got<want;x++) { i=e[x]; if (person[i]!="William") { p=person[i]; person[i]="William"; rule[i]="W lightest work (was " p ", theme " bk[i] ")"; got++ } }
     for (i=1;i<=n;i++) printf "%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n", num[i], inn[i], person[i], rule[i], bk[i], size[i], tier[i], title[i]
   }
-' /tmp/s4-bucket.tsv /tmp/s4-people.tsv /tmp/s4-inset.tsv /tmp/s4-needs.tsv /tmp/s4-scope.tsv /tmp/s4-cctheme.tsv plan/excluded.tsv plan/william-not.tsv plan/theme-owner.tsv plan/person-overrides.tsv plan/TIERS.tsv | sort -t$'\t' -k3,3 -k2,2r -k1,1n > plan/SPLIT-ALL.tsv
+' /tmp/s4-bucket.tsv /tmp/s4-people.tsv /tmp/s4-inset.tsv /tmp/s4-cctheme.tsv plan/excluded.tsv plan/theme-owner.tsv plan/person-overrides.tsv plan/TIERS.tsv | sort -t$'\t' -k3,3 -k2,2r -k1,1n > plan/SPLIT-ALL.tsv
 echo "all issues by person: $(awk -F'\t' '{c[$3]++} END{for(k in c) printf "%s=%d ",k,c[k]}' plan/SPLIT-ALL.tsv)"
 echo "Iteration 4 set by person: $(awk -F'\t' '$2=="Y"{c[$3]++} END{for(k in c) printf "%s=%d ",k,c[k]}' plan/SPLIT-ALL.tsv)"

== tool trace and check output ==
tool trace of Task 5:
$ bash -n scripts/split4.sh -> syntax-ok
$ bash scripts/split4.sh (run once; output saved as /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t5-split.log):
all issues by person: Ryan=83 Clay=125 
Iteration 4 set by person: Ryan=53 Clay=71 

$ grep -n -i -E 'william|swill|WILLIAM_SHARE' scripts/split4.sh (saved as /home/coder/workspaces/worktrees/IronClaude/william-handoff-rebuild/.dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t5-grep.log, exactly two lines):
3:# Leandro (IB-Lea) left the project on 4 Dec 2026 and William (swill-ib) on 15 Dec 2026 (owner): an assignee of either is ignored, and their themes and stories follow plan/theme-owner.tsv and plan/p
21:jq -r '.[]|[.assignees[].login|select(. != "IB-Lea" and . != "swill-ib")] as $a|[.number,(if ($a|length)==0 then "-" else ($a|join("+")) end),.author.login]|@tsv' open-issues-raw.json > /tmp/s4-peo

rows of plan/SPLIT-ALL.tsv with person William or Other (swill-ib): 0; total rows 208 (baseline 208)

all changes of (in-iteration, person) against the baseline copy of plan/SPLIT-ALL.tsv, 40 rows (in-iteration and person of every other row are unchanged):
313: Y William -> Y Clay
322: N William -> N Clay
465: Y William -> Y Clay
487: N William -> N Clay
489: N William -> N Clay
531: N William -> N Clay
560: N William -> N Clay
561: N William -> N Clay
562: N William -> N Clay
603: Y William -> Y Clay
618: Y William -> Y Clay
672: N William -> N Clay
678: N William -> N Clay
825: Y William -> Y Clay
869: Y William -> N Clay
920: Y William -> Y Clay
924: N William -> N Clay
939: Y William -> Y Clay
955: Y William -> Y Clay
956: Y William -> Y Ryan
958: Y William -> Y Ryan
961: Y William -> Y Ryan
971: Y William -> N Clay
973: Y William -> Y Clay
993: Y William -> N Clay
994: Y William -> N Clay
995: Y William -> N Clay
1082: Y William -> Y Clay
1141: Y William -> Y Clay
1152: N William -> N Clay
1153: Y William -> Y Ryan
1157: Y William -> Y Clay
1158: N William -> N Clay
1159: N William -> N Clay
1162: Y William -> Y Ryan
1163: Y William -> Y Ryan
1169: N William -> N Clay
1215: Y William -> Y Clay
10505: Y Clay -> Y Ryan
10569: Y Clay -> Y Ryan

in-iteration Y to N flips: 5, keys: 869 971 993 994 995  (the five keys of plan/moved-later.tsv)
the 14 former Later William stories (322 487 489 531 560 561 562 672 678 924 1152 1158 1159 1169), person now: 322:Clay 487:Clay 489:Clay 531:Clay 560:Clay 561:Clay 562:Clay 672:Clay 678:Clay 924:Clay 1152:Clay 1158:Clay 1159:Clay 1169:Clay 

Iteration 4 total: Y rows 124 (baseline 129 minus 5 moved = 124); Iteration 4 by person: Ryan=53 Clay=71 

Start state bullet: the cited scripts/split4.sh:19 is the line 'set -euo pipefail' of the unedited file (it is line 15 now). The launch path is unchanged: the script is run as 'bash scripts/split4.sh' from the planning folder, takes no argument and has no flag; the only environment variable it read, WILLIAM_SHARE, was removed with the rule that used it.
full-row differences against the baseline copy: 40 rows (the 40 above; their rule text changed too: the rule of an override row is now the 15 Dec reason)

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
