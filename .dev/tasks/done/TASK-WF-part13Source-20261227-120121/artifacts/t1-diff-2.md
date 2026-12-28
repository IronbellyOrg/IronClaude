argv: git diff c01e799b6ab6661ac8c6790985b6bfe53691f2db -- src plugins tests docs
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=241 of=241 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/t1-diff-2-20261227T122118Z-c862e80a.log sha256=c862e80a472a9999dc7c621769b91bb5c38497069b0ee7fe2f193a95b9b814b3 bytes=12029 lines=241 redactions=0
@@ raw 1-241 sha256=c862e80a472a9999dc7c621769b91bb5c38497069b0ee7fe2f193a95b9b814b3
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
index 57392f15e8..fb8ac3307b 100755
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
@@ -537,6 +546,17 @@ if [ "$LL_BRANCH" = tool ]; then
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
@@ -1004,6 +1024,7 @@ if [ "$LL_BRANCH" = tool ]; then
         *) ll_deny LL-BROKEN ;;
         esac
     done
+    [ "$LL_CHILD" = 0 ] || exit 10
     exit 0
 fi
 
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index 57392f15e8..fb8ac3307b 100755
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
@@ -537,6 +546,17 @@ if [ "$LL_BRANCH" = tool ]; then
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
@@ -1004,6 +1024,7 @@ if [ "$LL_BRANCH" = tool ]; then
         *) ll_deny LL-BROKEN ;;
         esac
     done
+    [ "$LL_CHILD" = 0 ] || exit 10
     exit 0
 fi
 
diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
index 9e697744ef..a6918571ad 100644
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
@@ -3298,6 +3298,76 @@ def test_speed_gh_auth_long_commands(tmp_path, command, code):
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
 @pytest.mark.parametrize(
     "command, level, msg_id",
     [
