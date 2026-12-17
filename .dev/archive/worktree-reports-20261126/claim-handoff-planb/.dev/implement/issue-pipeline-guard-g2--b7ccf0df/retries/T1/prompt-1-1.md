efc7609f1e60ff4ff02ade0ddd1da339652350c3
Review one task for spec compliance.

Task brief: ## Task 1: guard change, both copies

Edit `src/superclaude/hooks/scripts/launch-level-guard.sh`, then copy it byte for byte to `plugins/superclaude/hooks/scripts/launch-level-guard.sh`.

AC:
- T1.AC1: Delete `LL_RE_RUN`, the `LL_WANT = to` branch, the `--to)` and `--to=*)` case arms and the `[ "$LL_WANT" = to ]` line, so `--to`, `--to=x`, `--To`, `--TO=x` and every `--to*` spelling reach the existing `--to* | --run* | ...) LL_SBAD=1` arm.
- T1.AC2: Update the comment above the block so it says a bound worker passes no `--to`.
- T1.AC3: `bash -n` passes and `cmp` shows the two copies identical.
- T1.AC4: A bound worker's heartbeat, ask, `--body`, `--json` and `worker_done` commands without `--to` stay allowed.
Global constraints: ## Out of scope

No change to the launch record, `orca_worktree.py`, the brief, `release-worker`, or any non-worker session. No live test, commit or push.
Start sha: efc7609f1e60ff4ff02ade0ddd1da339652350c3
Diff against the start snapshot (git diff efc7609f1e60ff4ff02ade0ddd1da339652350c3 e3f9b08f116e5f226c60146f43cd10e3fdac6407, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T14:36:30Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Shell and markdown files are not in the graph, so the dependents were checked with Grep.
diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
index b75ada80c..89a28fe8e 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -497,15 +497,14 @@ if [ "$LL_BRANCH" = tool ]; then
                 done
             done
             [ "$LL_CL$LL_CF" = 11 ] && LL_CLASSES+='ESCAPE '
-            # G2 (issue-pipeline-guard-g2.md section 5): a bound worker may message only its
-            # coordinator. ws is not the real argument list (quotes are gone, a quoted ; | ( starts
+            # G2 (issue-pipeline-guard-g2.md section 5): a bound worker passes no --to, so Orca
+            # sends to the worker's own coordinator Run (its default). ws is not the real argument list (quotes are gone, a quoted ; | ( starts
             # a segment), so the raw command must be one orca send|ask call of plain words and quoted
             # strings with no expansion, and every argument an option or an option's value.
             if [ "$LL_SA" = 1 ]; then
                 LL_RE_TOK='([A-Za-z0-9_.:=@/+-]+|"[^"$`\\]*"|'\''[^'\'']*'\'')'
                 LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\$"
                 LL_RE_ARG="^ +${LL_RE_TOK}( .*|)\$"
-                LL_RE_RUN='^run:[A-Za-z0-9_-]+$'
                 LL_SBAD=1
                 # shortcut: 8192 bytes and 64 arguments at most, so the check ends inside the hook's 5 s limit; raise only with a timing test.
                 if [ "${#cmd}" -le 8192 ] && [[ $cmd != *$'\n'* ]] && [[ $cmd =~ $LL_RE_CALL ]]; then
@@ -518,11 +517,6 @@ if [ "$LL_BRANCH" = tool ]; then
                         fi
                         LL_A=${BASH_REMATCH[1]} LL_SREST=${BASH_REMATCH[2]}
                         case $LL_A in \"* | \'*) LL_A=${LL_A:1:${#LL_A}-2} ;; esac
-                        if [ "$LL_WANT" = to ]; then
-                            LL_WANT=
-                            [[ $LL_A =~ $LL_RE_RUN ]] || LL_SBAD=1
-                            continue
-                        fi
                         if [ "$LL_WANT" = value ] && [[ $LL_A != -* ]]; then
                             LL_WANT=
                             continue
@@ -530,9 +524,7 @@ if [ "$LL_BRANCH" = tool ]; then
                         LL_L=${LL_A,,} # an option name in any case is read as its lower-case form
                         LL_WANT= LL_SN=${LL_L%%=*}
                         case $LL_L in
-                        --to) LL_WANT=to ;;
-                        --to=*) [[ ${LL_A#*=} =~ $LL_RE_RUN ]] || LL_SBAD=1 ;;
-                        --to* | --run* | --environment* | --pairing-code*) LL_SBAD=1 ;; # another run or another Orca server
+                        --to* | --run* | --environment* | --pairing-code*) LL_SBAD=1 ;; # any address, another run or another Orca server
                         --?*)
                             # a name Orca could read as --to or --run (--=, --t, --r, --ru) is ESCAPE
                             if [[ "--to" == "$LL_SN"* || "--run" == "$LL_SN"* ]]; then
@@ -543,7 +535,6 @@ if [ "$LL_BRANCH" = tool ]; then
                         *) LL_SBAD=1 ;; # a bare word, a short -x option, or a lone --
                         esac
                     done
-                    [ "$LL_WANT" = to ] && LL_SBAD=1 # --to with no value
                 fi
                 [ "$LL_SBAD" = 1 ] && LL_CLASSES+='ESCAPE '
             fi
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index b75ada80c..89a28fe8e 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -497,15 +497,14 @@ if [ "$LL_BRANCH" = tool ]; then
                 done
             done
             [ "$LL_CL$LL_CF" = 11 ] && LL_CLASSES+='ESCAPE '
-            # G2 (issue-pipeline-guard-g2.md section 5): a bound worker may message only its
-            # coordinator. ws is not the real argument list (quotes are gone, a quoted ; | ( starts
+            # G2 (issue-pipeline-guard-g2.md section 5): a bound worker passes no --to, so Orca
+            # sends to the worker's own coordinator Run (its default). ws is not the real argument list (quotes are gone, a quoted ; | ( starts
             # a segment), so the raw command must be one orca send|ask call of plain words and quoted
             # strings with no expansion, and every argument an option or an option's value.
             if [ "$LL_SA" = 1 ]; then
                 LL_RE_TOK='([A-Za-z0-9_.:=@/+-]+|"[^"$`\\]*"|'\''[^'\'']*'\'')'
                 LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\$"
                 LL_RE_ARG="^ +${LL_RE_TOK}( .*|)\$"
-                LL_RE_RUN='^run:[A-Za-z0-9_-]+$'
                 LL_SBAD=1
                 # shortcut: 8192 bytes and 64 arguments at most, so the check ends inside the hook's 5 s limit; raise only with a timing test.
                 if [ "${#cmd}" -le 8192 ] && [[ $cmd != *$'\n'* ]] && [[ $cmd =~ $LL_RE_CALL ]]; then
@@ -518,11 +517,6 @@ if [ "$LL_BRANCH" = tool ]; then
                         fi
                         LL_A=${BASH_REMATCH[1]} LL_SREST=${BASH_REMATCH[2]}
                         case $LL_A in \"* | \'*) LL_A=${LL_A:1:${#LL_A}-2} ;; esac
-                        if [ "$LL_WANT" = to ]; then
-                            LL_WANT=
-                            [[ $LL_A =~ $LL_RE_RUN ]] || LL_SBAD=1
-                            continue
-                        fi
                         if [ "$LL_WANT" = value ] && [[ $LL_A != -* ]]; then
                             LL_WANT=
                             continue
@@ -530,9 +524,7 @@ if [ "$LL_BRANCH" = tool ]; then
                         LL_L=${LL_A,,} # an option name in any case is read as its lower-case form
                         LL_WANT= LL_SN=${LL_L%%=*}
                         case $LL_L in
-                        --to) LL_WANT=to ;;
-                        --to=*) [[ ${LL_A#*=} =~ $LL_RE_RUN ]] || LL_SBAD=1 ;;
-                        --to* | --run* | --environment* | --pairing-code*) LL_SBAD=1 ;; # another run or another Orca server
+                        --to* | --run* | --environment* | --pairing-code*) LL_SBAD=1 ;; # any address, another run or another Orca server
                         --?*)
                             # a name Orca could read as --to or --run (--=, --t, --r, --ru) is ESCAPE
                             if [[ "--to" == "$LL_SN"* || "--run" == "$LL_SN"* ]]; then
@@ -543,7 +535,6 @@ if [ "$LL_BRANCH" = tool ]; then
                         *) LL_SBAD=1 ;; # a bare word, a short -x option, or a lone --
                         esac
                     done
-                    [ "$LL_WANT" = to ] && LL_SBAD=1 # --to with no value
                 fi
                 [ "$LL_SBAD" = 1 ] && LL_CLASSES+='ESCAPE '
             fi
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
