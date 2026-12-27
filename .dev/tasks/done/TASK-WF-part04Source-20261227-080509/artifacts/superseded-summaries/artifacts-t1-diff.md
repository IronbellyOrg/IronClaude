argv: git diff 08d760979cd8e07215941a5aa211fa0d3218c3e6 -- src tests plugins docs
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=233 of=233 truncated=no
raw: .dev/evidence/TASK-WF-part04Source-20261227-080509/t1-diff-20261227T084115Z-2f3a8d14.log sha256=2f3a8d14dc940a9f7e8f54a2cfd8c14f9434cab855f0631073f19c7b86bf6d86 bytes=12882 lines=233 redactions=0
@@ raw 1-233 sha256=2f3a8d14dc940a9f7e8f54a2cfd8c14f9434cab855f0631073f19c7b86bf6d86
diff --git a/plugins/superclaude/hooks/scripts/launch-level-guard.sh b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
index 23bcc1e77e..11dc8c59a4 100755
--- a/plugins/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/plugins/superclaude/hooks/scripts/launch-level-guard.sh
@@ -532,7 +532,8 @@ if [ "$LL_BRANCH" = tool ]; then
     elif [ "$LL_TOOL" = Bash ] || [ "$LL_TOOL" = Monitor ]; then
         # FR-L-22 to FR-L-27: cmd is the decoded tool_input.command, kept raw; a
         # Monitor call with only ws has no text and stays NONE. No ${s//...}
-        # substitution runs over the text (fact T5); one sed and four tr.
+        # substitution runs over the text (fact T5); one sed and four tr. The one
+        # exception is the login-command check below, which builds its own copy.
         cmd=$LL_TEXT
         if [ "${#cmd}" -gt 65536 ]; then
             LL_CLASSES+='BIG ' # NM1: bytes under LC_ALL=C; nothing else is checked
@@ -699,6 +700,21 @@ if [ "$LL_BRANCH" = tool ]; then
             # H5 can only fire when G (lower case) holds one of these texts.
             LL_URL=0
             case $G in *repos/* | *api.github.com* | *uploads.github.com*) LL_URL=1 ;; esac
+            # A redirection, a brace or a line continuation right after gh hides
+            # the group word from H3 (gh <<<search auth token reads as search).
+            # Judged on a copy of cmd with continuations marked and quotes,
+            # backslashes and dollar signs removed. Two steps, the second on a
+            # captured group: one pattern, or a ${s#...} cut, is too slow on 64 KB.
+            if [ "$LL_GH" = 1 ]; then
+                LL_CC=${cmd//$'\\\n'/ < }
+                LL_CC=${LL_CC//[\"\'\\\$]/}
+                LL_RE='(^|[^[:alnum:]_.-])gh[[:space:]]*([0-9]*[<>]|&>|[{])(.*)'
+                if [[ $LL_CC == *gh* && $LL_CC == *auth* && $LL_CC =~ $LL_RE ]]; then
+                    LL_REST=${BASH_REMATCH[3]}
+                    LL_RE='[[:space:]<>{},]auth($|[^[:alnum:]_-])'
+                    [[ $LL_REST =~ $LL_RE ]] && LL_CLASSES+='UNKNOWN '
+                fi
+            fi
             if [ "$LL_GH" = 1 ] && [[ $G == *' api '* ]]; then
                 # H2: a gh word and the word api anywhere is GHWRITE unless the
                 # raw cmd is one plain GET: the anchored form, no method, field
@@ -743,6 +759,12 @@ if [ "$LL_BRANCH" = tool ]; then
                 LL_RE_NAME='^[A-Za-z_][A-Za-z0-9_]*='
                 LL_RE_NUM='^[0-9]+(\.[0-9]+)?[smhd]?$'
                 LL_RE_DASH='^git-[a-z][a-z-]*$'
+                # Of the login commands only the plain status check is allowed,
+                # judged on the whole raw cmd. Matched once here: a match per gh
+                # word in the loop is too slow on a long command.
+                LL_AUTH_OK=0
+                LL_RE='^[[:space:]]*gh auth status( +(-a|--active|--help|(-h +|--hostname( +|=))[A-Za-z0-9][A-Za-z0-9.-]*))*( +(2>&1|>&2|2>/dev/null|>/dev/null))*( *\| *head( +-n +[0-9]+| +-[0-9]+)?)?[[:space:]]*$'
+                [[ $G == *auth* ]] && [[ $cmd =~ $LL_RE ]] && LL_AUTH_OK=1
                 LL_SN=-1 # index of the segment, the same index in tsegs
                 for seg in "${segs[@]}"; do
                     LL_SN=$((LL_SN + 1))
@@ -800,7 +822,8 @@ if [ "$LL_BRANCH" = tool ]; then
                             ' ') [ "$LL_HV" = 1 ] || [ "$LL_CP" != "$i" ] || LL_CLASSES+='UNKNOWN ' ;;
                             *' merge' | *' update-branch' | *' sync') LL_CLASSES+='MERGE ' ;;
                             'alias '* | 'extension '* | *'$'*) LL_CLASSES+='UNKNOWN ' ;;
-                            'search '* | 'status '* | 'auth '* | 'browse '* | 'help '* | 'completion '*) ;;
+                            'auth '*) [ "$LL_AUTH_OK" = 1 ] || LL_CLASSES+='UNKNOWN ' ;;
+                            'search '* | 'status '* | 'browse '* | 'help '* | 'completion '*) ;;
                             *' view' | *' list' | *' status' | *' diff' | *' checks' | *' watch' | *' checkout') ;;
                             'project item-list' | 'project field-list') ;;
                             'issue '* | 'label '* | 'project '*) LL_CLASSES+='ISSUE ' ;;
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index 23bcc1e77e..11dc8c59a4 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -532,7 +532,8 @@ if [ "$LL_BRANCH" = tool ]; then
     elif [ "$LL_TOOL" = Bash ] || [ "$LL_TOOL" = Monitor ]; then
         # FR-L-22 to FR-L-27: cmd is the decoded tool_input.command, kept raw; a
         # Monitor call with only ws has no text and stays NONE. No ${s//...}
-        # substitution runs over the text (fact T5); one sed and four tr.
+        # substitution runs over the text (fact T5); one sed and four tr. The one
+        # exception is the login-command check below, which builds its own copy.
         cmd=$LL_TEXT
         if [ "${#cmd}" -gt 65536 ]; then
             LL_CLASSES+='BIG ' # NM1: bytes under LC_ALL=C; nothing else is checked
@@ -699,6 +700,21 @@ if [ "$LL_BRANCH" = tool ]; then
             # H5 can only fire when G (lower case) holds one of these texts.
             LL_URL=0
             case $G in *repos/* | *api.github.com* | *uploads.github.com*) LL_URL=1 ;; esac
+            # A redirection, a brace or a line continuation right after gh hides
+            # the group word from H3 (gh <<<search auth token reads as search).
+            # Judged on a copy of cmd with continuations marked and quotes,
+            # backslashes and dollar signs removed. Two steps, the second on a
+            # captured group: one pattern, or a ${s#...} cut, is too slow on 64 KB.
+            if [ "$LL_GH" = 1 ]; then
+                LL_CC=${cmd//$'\\\n'/ < }
+                LL_CC=${LL_CC//[\"\'\\\$]/}
+                LL_RE='(^|[^[:alnum:]_.-])gh[[:space:]]*([0-9]*[<>]|&>|[{])(.*)'
+                if [[ $LL_CC == *gh* && $LL_CC == *auth* && $LL_CC =~ $LL_RE ]]; then
+                    LL_REST=${BASH_REMATCH[3]}
+                    LL_RE='[[:space:]<>{},]auth($|[^[:alnum:]_-])'
+                    [[ $LL_REST =~ $LL_RE ]] && LL_CLASSES+='UNKNOWN '
+                fi
+            fi
             if [ "$LL_GH" = 1 ] && [[ $G == *' api '* ]]; then
                 # H2: a gh word and the word api anywhere is GHWRITE unless the
                 # raw cmd is one plain GET: the anchored form, no method, field
@@ -743,6 +759,12 @@ if [ "$LL_BRANCH" = tool ]; then
                 LL_RE_NAME='^[A-Za-z_][A-Za-z0-9_]*='
                 LL_RE_NUM='^[0-9]+(\.[0-9]+)?[smhd]?$'
                 LL_RE_DASH='^git-[a-z][a-z-]*$'
+                # Of the login commands only the plain status check is allowed,
+                # judged on the whole raw cmd. Matched once here: a match per gh
+                # word in the loop is too slow on a long command.
+                LL_AUTH_OK=0
+                LL_RE='^[[:space:]]*gh auth status( +(-a|--active|--help|(-h +|--hostname( +|=))[A-Za-z0-9][A-Za-z0-9.-]*))*( +(2>&1|>&2|2>/dev/null|>/dev/null))*( *\| *head( +-n +[0-9]+| +-[0-9]+)?)?[[:space:]]*$'
+                [[ $G == *auth* ]] && [[ $cmd =~ $LL_RE ]] && LL_AUTH_OK=1
                 LL_SN=-1 # index of the segment, the same index in tsegs
                 for seg in "${segs[@]}"; do
                     LL_SN=$((LL_SN + 1))
@@ -800,7 +822,8 @@ if [ "$LL_BRANCH" = tool ]; then
                             ' ') [ "$LL_HV" = 1 ] || [ "$LL_CP" != "$i" ] || LL_CLASSES+='UNKNOWN ' ;;
                             *' merge' | *' update-branch' | *' sync') LL_CLASSES+='MERGE ' ;;
                             'alias '* | 'extension '* | *'$'*) LL_CLASSES+='UNKNOWN ' ;;
-                            'search '* | 'status '* | 'auth '* | 'browse '* | 'help '* | 'completion '*) ;;
+                            'auth '*) [ "$LL_AUTH_OK" = 1 ] || LL_CLASSES+='UNKNOWN ' ;;
+                            'search '* | 'status '* | 'browse '* | 'help '* | 'completion '*) ;;
                             *' view' | *' list' | *' status' | *' diff' | *' checks' | *' watch' | *' checkout') ;;
                             'project item-list' | 'project field-list') ;;
                             'issue '* | 'label '* | 'project '*) LL_CLASSES+='ISSUE ' ;;
diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
index 888c8c1058..902188bf69 100644
--- a/tests/hooks/test_launch_level_guard.py
+++ b/tests/hooks/test_launch_level_guard.py
@@ -3194,9 +3194,110 @@ GH_NAMED = {
         ("flock /tmp/l gh mm 5", NONE4),
         ("gh pr view 1; echo gh pr merge 5", MERGE),
     ],
+    # Issue 1775, part 04 (finding C-0754): of the login commands only the
+    # plain status check is allowed.
+    "test_gh_auth_status_only": [
+        *[
+            (command, NONE4)
+            for command in (
+                "gh auth status",
+                "gh auth status --hostname github.com",
+                "gh auth status --hostname=github.com",
+                "gh auth status -h github.com",
+                "gh auth status -a",
+                "gh auth status --active",
+                "gh auth status --help",
+                "gh help auth",
+                "gh auth status 2>&1 | head -5",
+                "gh auth status >/dev/null 2>&1",
+            )
+        ],
+        *[
+            (command, UNK)
+            for command in (
+                "gh auth token",
+                "gh auth login",
+                "gh auth logout",
+                "gh auth refresh -s project",
+                "gh auth setup-git",
+                "gh auth",
+                "gh auth --help",
+                "gh -R o/r auth token",
+                "gh -R o/r auth status",
+                "gh auth -t status",
+                "flock /tmp/l gh auth token",
+                "echo gh auth token",
+                "echo run gh auth status first",
+                "echo -t | xargs gh auth status",
+                "echo -t | parallel gh auth status",
+                "gh auth status --show-token",
+                "gh auth status -t",
+                "gh auth status -at",
+                "gh auth status --json hosts",
+                'gh auth status "-t"',
+                "gh auth status {-t,}",
+                "gh auth status $X",
+                "gh auth status *",
+                "gh auth status ?t",
+                "gh auth status -h $X",
+                "gh auth status --hostname=$X",
+                "gh auth status -h -t",
+                "gh auth status $(echo -t)",
+                r"gh auth status $'\x2dt'",
+                "gh auth status 2>&1 -t",
+                "gh auth status >&2 -t",
+                "gh auth status &>/tmp/x -t",
+                "gh auth status >|/tmp/x -t",
+                "gh auth status \\\n-t",
+                "gh auth status; gh auth token",
+                "gh <<<search auth token",
+                "gh <<<help auth token",
+                "gh >status auth login",
+                "flock /tmp/l gh >x auth token",
+                "gh \\\nauth token",
+                'gh <<<search "auth" token',
+                "gh <<<search 'auth' token",
+                r"gh <<<search a\uth token",
+                '"gh" <<<search auth token',
+                "gh'' >status auth login",
+                r"g\h <<<search auth token",
+                "gh {search}>/dev/null auth token",
+                "gh {,}<<<search auth token",
+                "gh <<<search $'auth' token",
+                'flock /tmp/l "gh" \\\nauth token',
+                "gh <<<search {auth,token}",
+                "gh {search}>/dev/null {auth,token}",
+            )
+        ],
+    ],
 }
 
 
+# The second check must stay fast on long text: a hook killed at its time limit
+# lets the command run.
+_AUTH_PUSH = "; git push --force origin master"
+
+
+@pytest.mark.parametrize(
+    "command, code",
+    [
+        ("echo " + "=gh >" * 12_800 + _AUTH_PUSH, 2),
+        ("echo " + "=gh >" * 12_800 + " auth" + _AUTH_PUSH, 2),
+        ("echo " + "aa " * 21_333 + " gh >x auth", 2),
+        ("gh pr view " + "'\"" * 32_000, 0),
+        ("gh auth status;" * 4_000 + _AUTH_PUSH[2:], 2),
+        ("gh auth;" * 8_000 + _AUTH_PUSH[2:], 2),
+    ],
+    ids=["redirects", "redirects-auth", "late-match", "quotes", "status", "bare"],
+)
+def test_speed_gh_auth_long_commands(tmp_path, command, code):
+    env = _spd_env(tmp_path, tmp_path / "home")
+    _bind(tmp_path, "full")
+    seconds, result = _spd_once(HOOK, json.dumps(_bash(command)).encode(), env)
+    assert result.returncode == code
+    assert seconds < LARGE_LIMIT_S, f"{seconds:.2f} s, limit {LARGE_LIMIT_S:g} s"
+
+
 @pytest.mark.parametrize(
     "command, level, msg_id",
     [
