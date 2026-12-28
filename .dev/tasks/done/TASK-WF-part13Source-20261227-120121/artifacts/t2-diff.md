argv: git diff c01e799b6ab6661ac8c6790985b6bfe53691f2db -- src plugins tests docs
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=578 of=578 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/t2-diff-20261227T123914Z-5caadb9f.log sha256=5caadb9fb6d9d4ea58af173b0ec32b5816ebe37aaa81fbaf40f3d031d64a9855 bytes=27374 lines=578 redactions=0
@@ raw 1-578 sha256=5caadb9fb6d9d4ea58af173b0ec32b5816ebe37aaa81fbaf40f3d031d64a9855
diff --git a/docs/designs/sc-issue-launch-level-hook.md b/docs/designs/sc-issue-launch-level-hook.md
index 74ef0495a0..5a692171f9 100644
--- a/docs/designs/sc-issue-launch-level-hook.md
+++ b/docs/designs/sc-issue-launch-level-hook.md
@@ -254,7 +254,7 @@ To stderr, then exit 2. Header: `Launch-level guard: this session was started by
 | LL-TURN | scheduling a turn (a cron job or a wake-up) before the plan is approved. | Its prompt text arrives later as a new turn and could look like a person typing a release prompt. | Wait until the person approves the plan, or use a background task or a monitor instead. |
 | LL-TAMPER | touching the launch-level state, the Claude Code settings or hooks, a git configuration file or the git pre-push hook, or reinstalling the hooks. | The session must not change its own limits. | Ask the person. To release this session they run, in their own terminal: rm "{store}/sessions/{sid}" "{store}/sessions/{sid}.ok" |
 | LL-SKILL | a skill call whose name the guard cannot read. | The guard cannot tell whether the skill is allowed at this level. | Report it (the hook input format may have changed); the person can release the session. |
-| LL-BIG | a command longer than 64 KB. | The guard cannot check a command that long in time. | Write the content to a file with the Write tool, then run a short command. |
+| LL-BIG | a command longer than 64 KB, or one it could not check in time. | The guard cannot check this command in time. | Write the content to a file with the Write tool, then run a short command. |
 | LL-BROKEN | this action, because the launch-level guard could not run (jq missing, unreadable input or an internal error). | In a launched session the guard fails closed. | Install jq, or ask the person to release the session by deleting its files in {store}/sessions/. |
 | LL-NOBIND | this launch prompt. | The session was started by /sc:issue --claim, but the guard could not register it, so its limits could not be enforced. | Check that jq is installed and {store} is writable, then claim the issue again. |
 
diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
index 57392f15e8..2e3b2542a5 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -14,6 +14,10 @@ export LC_ALL=C
 set -u -o pipefail
 set -f
 umask 077
+# The hook is killed at 5 s and a killed hook lets the command run. So a shell
+# command is classified by a second copy of this script under this shorter limit,
+# which leaves the first copy 2 s.
+LL_LIMIT_S=3
 
 # >>> printer (parts 2 and 3; the tests run this block on its own)
 # 2. Store path: three literal parts, so this text never names the joined path.
@@ -113,8 +117,8 @@ ll_say() {
         w='The guard cannot tell whether the skill is allowed at this level.'
         y='Report it (the hook input format may have changed); the person can release the session.' ;;
     LL-BIG)
-        b='a command longer than 64 KB.'
-        w='The guard cannot check a command that long in time.'
+        b='a command longer than 64 KB, or one it could not check in time.'
+        w='The guard cannot check this command in time.'
         y='Write the content to a file with the Write tool, then run a short command.' ;;
     LL-NOBIND)
         b='this launch prompt.'
@@ -157,10 +161,15 @@ ll_deny() {
 # session is never blocked by a failure.
 LL_GOVERNED=0
 LL_BRANCH=
+# The second copy (--child) says "allowed" only with status 10, from the final
+# allow point. Its 0 is also what an early failure or an empty script gives, so
+# the first copy does not read 0 as allowed.
+LL_CHILD=0
+[ "${1:-}" != --child ] || LL_CHILD=1
 ll_on_exit() {
     local rc=$?
     trap - EXIT
-    if [ "$rc" = 0 ] || { [ "$rc" = 2 ] && [ "$LL_DENIED" = 1 ]; }; then
+    if [ "$rc" = 0 ] || { [ "$rc" = 2 ] && [ "$LL_DENIED" = 1 ]; } || { [ "$rc" = 10 ] && [ "$LL_CHILD" = 1 ]; }; then
         exit "$rc"
     fi
     if [ "$LL_GOVERNED" != 1 ]; then
@@ -276,31 +285,46 @@ LL_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'
 # segment of T after the subcommand (tsegs, cut at the same separators as segs) is refused too. Reads ws,
 # LL_S, LL_SI, LL_SN and tsegs from the caller; at full-submit the class blocks, below it
 # the class is allowed as before.
+LL_PIECE=512 # how much of the command ll_quoted_sep reads at a time
+LL_QSEP=     # its answer for this command (0 or 1), found once and reused
+# A word longer than this is split for its last part: ${w##*/} is quadratic.
+# IFS=/ read gives the same value; "/." keeps the empty name of a word ending in "/".
+ll_long_base() {
+    local parts
+    IFS=/ read -r -d '' -a parts <<<"$1/."
+    LL_BASE=${parts[${#parts[@]} - 2]}
+}
 # True (0) when a separator (; & | ( ) or a newline) sits inside quotes or after a backslash, or
 # a quote is left open: T has lost its quotes and backslashes before it is cut, so such a
 # separator would move an option into a segment with no git word.
 ll_quoted_sep() {
-    local s=$1 c q= i=0 n=${#1}
-    while ((i < n)); do
-        c=${s:i:1}
-        if [ -n "$q" ]; then
-            if [ "$c" = "$q" ]; then
-                q=
-            elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
-                i=$((i + 1))
-                c=${s:i:1}
-                case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
-            else
+    # Read in pieces: ${s:i:1} on the whole of a long command is quadratic, past
+    # the hook limit. q (the open quote) and esc (the character before was an
+    # escaping backslash) carry from piece to piece.
+    local s=$1 c q= esc=0 i k=0 m part n=${#1}
+    while ((k < n)); do
+        part=${s:k:LL_PIECE}
+        m=${#part}
+        for ((i = 0; i < m; i++)); do
+            c=${part:i:1}
+            if [ "$esc" = 1 ]; then
+                esc=0
                 case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+            elif [ -n "$q" ]; then
+                if [ "$c" = "$q" ]; then
+                    q=
+                elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
+                    esc=1
+                else
+                    case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+                fi
+            elif [ "$c" = '\' ]; then
+                esc=1
+            elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
+                q=$c
             fi
-        elif [ "$c" = '\' ]; then
-            i=$((i + 1))
-            c=${s:i:1}
-            case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
-        elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
-            q=$c
-        fi
-        i=$((i + 1))
+        done
+        k=$((k + LL_PIECE))
     done
     [ -z "$q" ] || return 0
     return 1
@@ -325,7 +349,12 @@ ll_forceadd_scan() {
     # no text after add shows it (issue 1169). Refused whenever xargs or parallel is a word of
     # the command, so a later xargs on the same line is an over-block: run the two as separate calls.
     [[ $cmd =~ (^|[^[:alnum:]_.-])(xargs|parallel)($|[^[:alnum:]_.-]) ]] && hit=1
-    [ "$hit" = 1 ] || case $cmd in *[\'\"\\]*) ll_quoted_sep "$cmd" && hit=1 ;; esac
+    # Asked once per command: every add word would else scan the whole of it again.
+    if [ "$hit" = 0 ] && [ -z "$LL_QSEP" ]; then
+        LL_QSEP=0
+        case $cmd in *[\'\"\\]*) ll_quoted_sep "$cmd" && LL_QSEP=1 ;; esac
+    fi
+    [ "$LL_QSEP" != 1 ] || hit=1
     for ((j = LL_SI + 1; hit == 0 && j < ${#ws[@]}; j++)); do
         w=${ws[j]}
         [ "$w" = -- ] && break
@@ -537,6 +566,17 @@ if [ "$LL_BRANCH" = tool ]; then
         cmd=$LL_TEXT
         if [ "${#cmd}" -gt 65536 ]; then
             LL_CLASSES+='BIG ' # NM1: bytes under LC_ALL=C; nothing else is checked
+        elif [ "$LL_CHILD" = 0 ] && [ -n "$cmd" ] && command -v timeout >/dev/null 2>&1; then
+            # The deadline: only 10 allows, 2 refuses, anything else (killed,
+            # not started, 0) means the command was not checked.
+            timeout -s KILL "$LL_LIMIT_S" "$BASH" "${BASH_SOURCE[0]}" --child <<<"$LL_INPUT"
+            case $? in
+            10) exit 0 ;;
+            2)
+                LL_DENIED=1
+                exit 2 ;;
+            *) LL_CLASSES+='BIG ' ;;
+            esac
         elif [ -n "$cmd" ]; then
             # >>> normalise (NM1a to NM7; the tests run this block on its own)
             # NM1a: a backslash-newline continuation inside a word. The
@@ -590,7 +630,7 @@ if [ "$LL_BRANCH" = tool ]; then
                 LL_SC=0 # a superclaude word earlier in this segment
                 for ((i = 0; i < ${#ws[@]}; i++)); do
                     w=${ws[i]}
-                    b=${w##*/}
+                    if ((${#w} > 1024)); then ll_long_base "$w"; b=$LL_BASE; else b=${w##*/}; fi
                     case $w in *.claude | *.claude/) LL_CLASSES+='TAMPER ' ;; esac
                     # cd or pushd into a .git folder: the first later word of the segment that does not
                     # start with "-", in lower case, with .git as a whole path part. Text only: a folder in a
@@ -775,7 +815,8 @@ if [ "$LL_BRANCH" = tool ]; then
                         w=${ws[i]}
                         if [ "$LL_CP" = -1 ]; then
                             case $w in -*) continue ;; esac
-                            LL_B=${w##*/} # wrappers and shells match by basename (NM7)
+                            # wrappers and shells match by basename (NM7)
+                            if ((${#w} > 1024)); then ll_long_base "$w"; LL_B=$LL_BASE; else LL_B=${w##*/}; fi
                             case $LL_B in
                             env | sudo | nohup | exec | command | builtin | timeout | xargs | setsid | time | nice | stdbuf | ionice | doas | unbuffer | eval | if | then | else | elif | do | while | until | coproc) continue ;;
                             bash | sh | zsh | dash | ksh)
@@ -795,7 +836,7 @@ if [ "$LL_BRANCH" = tool ]; then
                             fi
                             case $LL_LW in *api.github.com* | *uploads.github.com*) LL_H5+='GHWRITE ' ;; esac
                         fi
-                        b=${w##*/}
+                        if ((${#w} > 1024)); then ll_long_base "$w"; b=$LL_BASE; else b=${w##*/}; fi
                         if [ "$b" = gh ]; then
                             # H1: group and action, skipping -R and --repo values.
                             [ "$LL_CP" != "$i" ] || LL_SGH=1 # only gh as the segment's program sets H5 aside: a trailing "gh" must not hide a merge address
@@ -1004,6 +1045,7 @@ if [ "$LL_BRANCH" = tool ]; then
         *) ll_deny LL-BROKEN ;;
         esac
     done
+    [ "$LL_CHILD" = 0 ] || exit 10
     exit 0
 fi
 
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index 57392f15e8..2e3b2542a5 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -14,6 +14,10 @@ export LC_ALL=C
 set -u -o pipefail
 set -f
 umask 077
+# The hook is killed at 5 s and a killed hook lets the command run. So a shell
+# command is classified by a second copy of this script under this shorter limit,
+# which leaves the first copy 2 s.
+LL_LIMIT_S=3
 
 # >>> printer (parts 2 and 3; the tests run this block on its own)
 # 2. Store path: three literal parts, so this text never names the joined path.
@@ -113,8 +117,8 @@ ll_say() {
         w='The guard cannot tell whether the skill is allowed at this level.'
         y='Report it (the hook input format may have changed); the person can release the session.' ;;
     LL-BIG)
-        b='a command longer than 64 KB.'
-        w='The guard cannot check a command that long in time.'
+        b='a command longer than 64 KB, or one it could not check in time.'
+        w='The guard cannot check this command in time.'
         y='Write the content to a file with the Write tool, then run a short command.' ;;
     LL-NOBIND)
         b='this launch prompt.'
@@ -157,10 +161,15 @@ ll_deny() {
 # session is never blocked by a failure.
 LL_GOVERNED=0
 LL_BRANCH=
+# The second copy (--child) says "allowed" only with status 10, from the final
+# allow point. Its 0 is also what an early failure or an empty script gives, so
+# the first copy does not read 0 as allowed.
+LL_CHILD=0
+[ "${1:-}" != --child ] || LL_CHILD=1
 ll_on_exit() {
     local rc=$?
     trap - EXIT
-    if [ "$rc" = 0 ] || { [ "$rc" = 2 ] && [ "$LL_DENIED" = 1 ]; }; then
+    if [ "$rc" = 0 ] || { [ "$rc" = 2 ] && [ "$LL_DENIED" = 1 ]; } || { [ "$rc" = 10 ] && [ "$LL_CHILD" = 1 ]; }; then
         exit "$rc"
     fi
     if [ "$LL_GOVERNED" != 1 ]; then
@@ -276,31 +285,46 @@ LL_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'
 # segment of T after the subcommand (tsegs, cut at the same separators as segs) is refused too. Reads ws,
 # LL_S, LL_SI, LL_SN and tsegs from the caller; at full-submit the class blocks, below it
 # the class is allowed as before.
+LL_PIECE=512 # how much of the command ll_quoted_sep reads at a time
+LL_QSEP=     # its answer for this command (0 or 1), found once and reused
+# A word longer than this is split for its last part: ${w##*/} is quadratic.
+# IFS=/ read gives the same value; "/." keeps the empty name of a word ending in "/".
+ll_long_base() {
+    local parts
+    IFS=/ read -r -d '' -a parts <<<"$1/."
+    LL_BASE=${parts[${#parts[@]} - 2]}
+}
 # True (0) when a separator (; & | ( ) or a newline) sits inside quotes or after a backslash, or
 # a quote is left open: T has lost its quotes and backslashes before it is cut, so such a
 # separator would move an option into a segment with no git word.
 ll_quoted_sep() {
-    local s=$1 c q= i=0 n=${#1}
-    while ((i < n)); do
-        c=${s:i:1}
-        if [ -n "$q" ]; then
-            if [ "$c" = "$q" ]; then
-                q=
-            elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
-                i=$((i + 1))
-                c=${s:i:1}
-                case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
-            else
+    # Read in pieces: ${s:i:1} on the whole of a long command is quadratic, past
+    # the hook limit. q (the open quote) and esc (the character before was an
+    # escaping backslash) carry from piece to piece.
+    local s=$1 c q= esc=0 i k=0 m part n=${#1}
+    while ((k < n)); do
+        part=${s:k:LL_PIECE}
+        m=${#part}
+        for ((i = 0; i < m; i++)); do
+            c=${part:i:1}
+            if [ "$esc" = 1 ]; then
+                esc=0
                 case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+            elif [ -n "$q" ]; then
+                if [ "$c" = "$q" ]; then
+                    q=
+                elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
+                    esc=1
+                else
+                    case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+                fi
+            elif [ "$c" = '\' ]; then
+                esc=1
+            elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
+                q=$c
             fi
-        elif [ "$c" = '\' ]; then
-            i=$((i + 1))
-            c=${s:i:1}
-            case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
-        elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
-            q=$c
-        fi
-        i=$((i + 1))
+        done
+        k=$((k + LL_PIECE))
     done
     [ -z "$q" ] || return 0
     return 1
@@ -325,7 +349,12 @@ ll_forceadd_scan() {
     # no text after add shows it (issue 1169). Refused whenever xargs or parallel is a word of
     # the command, so a later xargs on the same line is an over-block: run the two as separate calls.
     [[ $cmd =~ (^|[^[:alnum:]_.-])(xargs|parallel)($|[^[:alnum:]_.-]) ]] && hit=1
-    [ "$hit" = 1 ] || case $cmd in *[\'\"\\]*) ll_quoted_sep "$cmd" && hit=1 ;; esac
+    # Asked once per command: every add word would else scan the whole of it again.
+    if [ "$hit" = 0 ] && [ -z "$LL_QSEP" ]; then
+        LL_QSEP=0
+        case $cmd in *[\'\"\\]*) ll_quoted_sep "$cmd" && LL_QSEP=1 ;; esac
+    fi
+    [ "$LL_QSEP" != 1 ] || hit=1
     for ((j = LL_SI + 1; hit == 0 && j < ${#ws[@]}; j++)); do
         w=${ws[j]}
         [ "$w" = -- ] && break
@@ -537,6 +566,17 @@ if [ "$LL_BRANCH" = tool ]; then
         cmd=$LL_TEXT
         if [ "${#cmd}" -gt 65536 ]; then
             LL_CLASSES+='BIG ' # NM1: bytes under LC_ALL=C; nothing else is checked
+        elif [ "$LL_CHILD" = 0 ] && [ -n "$cmd" ] && command -v timeout >/dev/null 2>&1; then
+            # The deadline: only 10 allows, 2 refuses, anything else (killed,
+            # not started, 0) means the command was not checked.
+            timeout -s KILL "$LL_LIMIT_S" "$BASH" "${BASH_SOURCE[0]}" --child <<<"$LL_INPUT"
+            case $? in
+            10) exit 0 ;;
+            2)
+                LL_DENIED=1
+                exit 2 ;;
+            *) LL_CLASSES+='BIG ' ;;
+            esac
         elif [ -n "$cmd" ]; then
             # >>> normalise (NM1a to NM7; the tests run this block on its own)
             # NM1a: a backslash-newline continuation inside a word. The
@@ -590,7 +630,7 @@ if [ "$LL_BRANCH" = tool ]; then
                 LL_SC=0 # a superclaude word earlier in this segment
                 for ((i = 0; i < ${#ws[@]}; i++)); do
                     w=${ws[i]}
-                    b=${w##*/}
+                    if ((${#w} > 1024)); then ll_long_base "$w"; b=$LL_BASE; else b=${w##*/}; fi
                     case $w in *.claude | *.claude/) LL_CLASSES+='TAMPER ' ;; esac
                     # cd or pushd into a .git folder: the first later word of the segment that does not
                     # start with "-", in lower case, with .git as a whole path part. Text only: a folder in a
@@ -775,7 +815,8 @@ if [ "$LL_BRANCH" = tool ]; then
                         w=${ws[i]}
                         if [ "$LL_CP" = -1 ]; then
                             case $w in -*) continue ;; esac
-                            LL_B=${w##*/} # wrappers and shells match by basename (NM7)
+                            # wrappers and shells match by basename (NM7)
+                            if ((${#w} > 1024)); then ll_long_base "$w"; LL_B=$LL_BASE; else LL_B=${w##*/}; fi
                             case $LL_B in
                             env | sudo | nohup | exec | command | builtin | timeout | xargs | setsid | time | nice | stdbuf | ionice | doas | unbuffer | eval | if | then | else | elif | do | while | until | coproc) continue ;;
                             bash | sh | zsh | dash | ksh)
@@ -795,7 +836,7 @@ if [ "$LL_BRANCH" = tool ]; then
                             fi
                             case $LL_LW in *api.github.com* | *uploads.github.com*) LL_H5+='GHWRITE ' ;; esac
                         fi
-                        b=${w##*/}
+                        if ((${#w} > 1024)); then ll_long_base "$w"; b=$LL_BASE; else b=${w##*/}; fi
                         if [ "$b" = gh ]; then
                             # H1: group and action, skipping -R and --repo values.
                             [ "$LL_CP" != "$i" ] || LL_SGH=1 # only gh as the segment's program sets H5 aside: a trailing "gh" must not hide a merge address
@@ -1004,6 +1045,7 @@ if [ "$LL_BRANCH" = tool ]; then
         *) ll_deny LL-BROKEN ;;
         esac
     done
+    [ "$LL_CHILD" = 0 ] || exit 10
     exit 0
 fi
 
diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
index 9e697744ef..2777ebe99a 100644
--- a/tests/hooks/test_launch_level_guard.py
+++ b/tests/hooks/test_launch_level_guard.py
@@ -114,7 +114,7 @@ def _store(home: Path) -> Path:
 def _bin(tmp_path: Path, with_jq: bool = True) -> Path:
     bindir = tmp_path / "bin"
     bindir.mkdir(exist_ok=True)
-    tools = ["cat", "sed", "tr", "mkdir", "mv", "ln", "rm"] + (
+    tools = ["cat", "sed", "tr", "mkdir", "mv", "ln", "rm", "timeout"] + (
         ["jq"] if with_jq else []
     )
     for tool in tools:
@@ -3298,6 +3298,197 @@ def test_speed_gh_auth_long_commands(tmp_path, command, code):
     assert seconds < LARGE_LIMIT_S, f"{seconds:.2f} s, limit {LARGE_LIMIT_S:g} s"
 
 
+# The hook is killed at its limit and a killed hook lets the command run, so the
+# guard classifies in a second copy of itself under its own shorter limit and
+# refuses when that copy does not say "allowed" (issue 1775, part 13).
+_HOOK_LIMIT_S = 5
+_FORCE_PUSH = "; git push --force origin master"
+_LONG_WORD = "a" * 64_000
+_HARMLESS = "echo " + "a " * 4_500  # about 9,000 bytes
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        'git add "' + "a" * 60_000 + '"' + "; git add x" * 4 + _FORCE_PUSH,
+        "git -C " + _LONG_WORD + " add x" + _FORCE_PUSH,
+        _LONG_WORD + " git add x" + _FORCE_PUSH,
+        "git add " * 1_000 + _FORCE_PUSH,
+    ],
+    ids=["quoted-add-five", "long-folder", "long-first-word", "many-add-words"],
+)
+def test_deadline_refuses_inside_the_hook_limit(tmp_path, command):
+    env = _spd_env(tmp_path, tmp_path / "home")
+    _bind(tmp_path, "full")
+    stdin = json.dumps(_bash(command)).encode()
+    # the five-command case took 29 s before this change
+    wait = 120 if command.startswith('git add "') else 60
+    seconds, result = _spd_once(HOOK, stdin, env, timeout=wait)
+    assert result.returncode == 2
+    assert seconds < _HOOK_LIMIT_S, f"{seconds:.2f} s, hook limit {_HOOK_LIMIT_S} s"
+
+
+def _assert_could_not_check(result, tmp_path):
+    store = str(_store(tmp_path / "home"))
+    expected = _expected("LL-BIG", LEVELS["FS"], SID, store)
+    expected += _design_note("LL-TEXT") + "\n"
+    assert result.returncode == 2
+    # bash may print its own line about the killed second copy first
+    assert result.stderr.decode().endswith(expected)
+
+
+def test_deadline_hit_refuses_a_harmless_command(tmp_path):
+    text = HOOK.read_text()
+    assert text.count("LL_LIMIT_S=3\n") == 1
+    copy = tmp_path / "guard-short-limit.sh"
+    copy.write_text(text.replace("LL_LIMIT_S=3\n", "LL_LIMIT_S=0.01\n"))
+    _bind(tmp_path, "full-submit")
+    _assert_could_not_check(_run(_bash(_HARMLESS), tmp_path, script=copy), tmp_path)
+
+
+def test_second_copy_that_exits_0_unchecked_is_refused(tmp_path):
+    bindir = _bin(tmp_path)
+    (bindir / "timeout").unlink()  # never write through the link
+    (bindir / "timeout").write_text("#!/bin/sh\nexit 0\n")
+    (bindir / "timeout").chmod(0o755)
+    _bind(tmp_path, "full-submit")
+    _assert_could_not_check(_run(_bash("git status"), tmp_path), tmp_path)
+
+
+def test_long_harmless_command_keeps_its_verdicts(tmp_path):
+    _bind(tmp_path, "full-submit")
+    allowed = _run(_bash(_HARMLESS), tmp_path)
+    assert (allowed.returncode, allowed.stdout, allowed.stderr) == (0, b"", b"")
+    short = _run(_bash("echo x" + _FORCE_PUSH), tmp_path)
+    long = _run(_bash(_HARMLESS + _FORCE_PUSH), tmp_path)
+    assert (long.returncode, long.stderr) == (short.returncode, short.stderr)
+    assert short.returncode == 2
+    other = _bash(_HARMLESS + _FORCE_PUSH)
+    other["session_id"] = "someone-unbound"
+    assert _run(other, tmp_path).returncode == 0
+
+
+# Long ordinary commands are still classified, not refused by the deadline.
+@pytest.mark.parametrize(
+    "command, code",
+    [
+        ("echo " + _LONG_WORD, 0),
+        ("git log " + _LONG_WORD, 0),
+        ("gh pr view " + _LONG_WORD, 0),
+        ('git add "' + _LONG_WORD[:60_000] + '"', 0),
+        ('git add "' + _LONG_WORD[:60_000], 2),
+    ],
+    ids=["word", "git-word", "gh-word", "quoted-add", "open-quote-add"],
+)
+def test_speed_long_commands_are_classified(tmp_path, command, code):
+    env = _spd_env(tmp_path, tmp_path / "home")
+    _bind(tmp_path, "full-submit")
+    stdin = json.dumps(_bash(command)).encode()
+    seconds, result = _spd_once(HOOK, stdin, env, timeout=60)
+    assert result.returncode == code
+    assert b"64 KB" not in result.stderr
+    assert seconds < LARGE_LIMIT_S, f"{seconds:.2f} s, limit {LARGE_LIMIT_S:g} s"
+
+
+_LONG_PATH = "/" + "x" * 2_000
+
+
+@pytest.mark.parametrize(
+    "short",
+    ["tmux ls", "env git worktree add x", "gh pr merge 1"],
+    ids=["word-loop", "wrapper", "program"],
+)
+def test_long_path_keeps_the_program_name(tmp_path, short):
+    head, _, rest = short.partition(" ")
+    if head == "env":
+        long = _LONG_PATH + "/env " + rest
+    else:
+        long = _LONG_PATH + "/" + short
+    _bind(tmp_path, "full-submit")
+    want = _run(_bash(short), tmp_path)
+    got = _run(_bash(long), tmp_path)
+    assert want.returncode == 2
+    assert (got.returncode, got.stderr) == (want.returncode, want.stderr)
+
+
+# The quote scan as it was before it read the command in pieces (part 13).
+_OLD_QUOTED_SEP = r"""old_sep() {
+    local s=$1 c q= i=0 n=${#1}
+    while ((i < n)); do
+        c=${s:i:1}
+        if [ -n "$q" ]; then
+            if [ "$c" = "$q" ]; then
+                q=
+            elif [ "$c" = '\' ] && [ "$q" = '"' ]; then
+                i=$((i + 1))
+                c=${s:i:1}
+                case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+            else
+                case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+            fi
+        elif [ "$c" = '\' ]; then
+            i=$((i + 1))
+            c=${s:i:1}
+            case $c in ';' | '&' | '|' | '(' | ')' | $'\n') return 0 ;; esac
+        elif [ "$c" = "'" ] || [ "$c" = '"' ]; then
+            q=$c
+        fi
+        i=$((i + 1))
+    done
+    [ -z "$q" ] || return 0
+    return 1
+}
+"""
+
+_QUOTE_DRIVER = r"""
+export LC_ALL=C
+set -u
+seen=0
+check() {
+    local a b
+    old_sep "$1" && a=0 || a=1
+    for LL_PIECE in 1 2 512; do
+        ll_quoted_sep "$1" && b=0 || b=1
+        [ "$a" = "$b" ] || { printf 'differs at piece %s: %q\n' "$LL_PIECE" "$1"; exit 1; }
+    done
+    seen=$((seen + 1))
+}
+walk() { # prefix, depth left, then the characters
+    local p=$1 d=$2 c
+    shift 2
+    for c in "$@"; do
+        check "$p$c"
+        [ "$d" -le 1 ] || walk "$p$c" $((d - 1)) "$@"
+    done
+}
+walk '' 5 a ';' '"' "'" '\'
+walk '' 4 a ';' '"' "'" '\' '&' '|' '(' ')' $'\n'
+for s in "$@"; do check "$s"; done
+echo "$seen"
+"""
+
+
+def test_quote_scan_matches_the_character_loop():
+    text = HOOK.read_text()
+    new = text[text.index("ll_quoted_sep() {") : text.index("ll_forceadd_scan() {")]
+    boundary = []
+    for token in ('"', "'", "\\;", "\\\\;", '\\"', ";"):
+        for at in (511, 512, 513):
+            for opener in ("", '"', "'"):
+                head = opener + "a" * (at - len(opener))
+                for closer in ("", opener or '"'):
+                    boundary.append(head + token + "a" * 580 + closer)
+    result = subprocess.run(
+        [BASH, "-c", _OLD_QUOTED_SEP + new + _QUOTE_DRIVER, "_", *boundary],
+        capture_output=True,
+        text=True,
+        timeout=300,
+    )
+    assert result.returncode == 0, result.stdout + result.stderr
+    # 5 characters to length 5, 10 characters to length 4, and the long inputs
+    assert int(result.stdout) == 3_905 + 11_110 + len(boundary)
+
+
 @pytest.mark.parametrize(
     "command, level, msg_id",
     [
