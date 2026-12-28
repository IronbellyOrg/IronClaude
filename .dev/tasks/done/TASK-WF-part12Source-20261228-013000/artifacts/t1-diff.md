argv: git diff -- src/superclaude/hooks/scripts/launch-level-guard.sh
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=95 of=95 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261228-013000/t1-diff-20261228T022614Z-19b56c34.log sha256=19b56c34ac6b29058a3f61ca2ce2032e95edf9c46a5bde6115886bd409f64fb6 bytes=5513 lines=95 redactions=0
@@ raw 1-95 sha256=19b56c34ac6b29058a3f61ca2ce2032e95edf9c46a5bde6115886bd409f64fb6
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index 4c1e7618f4..e8dfd71d34 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -7,7 +7,7 @@
 # governed; every other session is ordinary and never blocked (FR-L-53).
 # Ten-part layout (DD-1); part 8 holds the section 5.2 classifiers (Skill, Bash,
 # Monitor, edits, Agent/Task, Cron/Schedule, escape and MCP tools); others NONE.
-# launch-level-guard-version: 10
+# launch-level-guard-version: 11
 
 # 1. Settings
 export LC_ALL=C
@@ -294,6 +294,48 @@ ll_long_base() {
     IFS=/ read -r -d '' -a parts <<<"$1/."
     LL_BASE=${parts[${#parts[@]} - 2]}
 }
+# The program word of the segment in ws when a listed wrapper option that takes a value is
+# skipped together with its value. Sets LL_VP, -1 when there is none. It only adds to the
+# position loop's answer: a word at either place counts as the program. A short option counts
+# only when the letters before its value letter take no value. An option whose value the
+# earlier splitting can remove (xargs -I, -E, -d, sudo -p) and env -S are not listed.
+ll_value_prog() {
+    local k w b wr=
+    LL_VP=-1
+    for ((k = 0; k < ${#ws[@]}; k++)); do
+        w=${ws[k]}
+        case $w in
+        -*)
+            case $wr in
+            sudo) [[ $w =~ ^(-[AbBEeHiKklNnPSsVv]*[ugCDhRrTtU]|--(user|group|host|close-from|chdir|chroot|role|type|command-timeout|other-user))$ ]] && k=$((k + 1)) ;;
+            doas) [[ $w =~ ^-[nLs]*[uCa]$ ]] && k=$((k + 1)) ;;
+            timeout) [[ $w =~ ^(-[fpv]*[sk]|--(signal|kill-after))$ ]] && k=$((k + 1)) ;;
+            nice) [[ $w =~ ^(-n|--adjustment)$ ]] && k=$((k + 1)) ;;
+            ionice) [[ $w =~ ^(-[cnpPu]|--(class|classdata|pid|pgid|uid))$ ]] && k=$((k + 1)) ;;
+            stdbuf) [[ $w =~ ^(-[ioe]|--(input|output|error))$ ]] && k=$((k + 1)) ;;
+            env) [[ $w =~ ^(-[i0v]*[uC]|--(unset|chdir))$ ]] && k=$((k + 1)) ;;
+            xargs) [[ $w =~ ^(-[0rtpxo]*[nPsaL]|--(max-args|max-procs|arg-file|max-chars))$ ]] && k=$((k + 1)) ;;
+            exec) [[ $w =~ ^-[cl]*a$ ]] && k=$((k + 1)) ;;
+            time) [[ $w =~ ^(-[fo]|--(format|output))$ ]] && k=$((k + 1)) ;;
+            esac
+            continue ;;
+        esac
+        if ((${#w} > 1024)); then ll_long_base "$w"; b=$LL_BASE; else b=${w##*/}; fi
+        case $b in
+        env | sudo | nohup | exec | command | builtin | timeout | xargs | setsid | time | nice | stdbuf | ionice | doas | unbuffer | eval | if | then | else | elif | do | while | until | coproc)
+            wr=$b
+            continue ;;
+        bash | sh | zsh | dash | ksh)
+            if [[ ${ws[k + 1]:-} =~ ^-[a-z]*c$ ]]; then
+                k=$((k + 1))
+                continue
+            fi ;;
+        esac
+        [[ $w =~ $LL_RE_NAME || $w =~ $LL_RE_NUM ]] && continue
+        LL_VP=$k
+        return
+    done
+}
 # True (0) when a separator (; & | ( ) or a newline) sits inside quotes or after a backslash, or
 # a quote is left open: T has lost its quotes and backslashes before it is cut, so such a
 # separator would move an option into a segment with no git word.
@@ -811,6 +853,7 @@ if [ "$LL_BRANCH" = tool ]; then
                     ws=($seg)
                     LL_CP=-1 # index of the command-position word, -1 while skipping
                     LL_SGH=0 LL_H5= # a gh word in this segment; its H5 classes
+                    LL_VP=-2        # ll_value_prog's answer; -2 until it is asked
                     for ((i = 0; i < ${#ws[@]}; i++)); do
                         w=${ws[i]}
                         if [ "$LL_CP" = -1 ]; then
@@ -869,7 +912,9 @@ if [ "$LL_BRANCH" = tool ]; then
                             'project item-list' | 'project field-list') ;;
                             'issue '* | 'label '* | 'project '*) LL_CLASSES+='ISSUE ' ;;
                             'pr create' | 'pr edit' | 'pr comment' | 'pr ready') LL_CLASSES+='SUBMIT ' ;;
-                            *) [ "$LL_CP" != "$i" ] || LL_CLASSES+='UNKNOWN ' ;;
+                            *)
+                                [ "$LL_VP" != -2 ] || ll_value_prog
+                                [ "$LL_CP" != "$i" ] && [ "$LL_VP" != "$i" ] || LL_CLASSES+='UNKNOWN ' ;;
                             esac
                             # H4: each pr create needs a nonempty repo operand in its own segment.
                             if [ "$LL_GG $LL_GA" = 'pr create' ]; then
@@ -914,8 +959,11 @@ if [ "$LL_BRANCH" = tool ]; then
                         # ignored files; every git word and dashed git word, in command position
                         # or not (find -exec git add -f), checked in its own segment.
                         case $LL_S in add | apply | stash) ll_forceadd_scan ;; esac
-                        [ "$LL_CP" = "$i" ] || continue
-                        # G3: the subcommand table, command position only.
+                        if [ "$LL_CP" != "$i" ]; then
+                            [ "$LL_VP" != -2 ] || ll_value_prog
+                            [ "$LL_VP" = "$i" ] || continue
+                        fi
+                        # G3: the subcommand table: command position, or behind a listed wrapper option.
                         LL_NX=${ws[LL_SI + 1]:-}
                         case $LL_S in
                         '') [ "$LL_HV" = 1 ] || [ "$LL_LV" = '$' ] || LL_CLASSES+='UNKNOWN ' ;;
