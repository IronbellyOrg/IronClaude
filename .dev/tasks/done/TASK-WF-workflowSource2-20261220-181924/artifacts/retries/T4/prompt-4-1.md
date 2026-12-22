<!-- trimmed 2026-12-22 from 749 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/prompt-4-1.md -->
002254171132d049e830512890b8abdcdd5f6a71
Review one task for spec compliance.

Task brief: ## Task 4: Add `scripts/live-session.sh`, its tests and its two script-list entries
[trimmed: 12 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md (lines 63-74)]
- T4.AC1: `uv run pytest tests/skills/test_release_testing_live_session.py tests/skills/test_release_testing_e2e_install.py tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_promote.py -q` passes (evidence `./artifacts/t4-tests.log`); every verb ends with one `LIVE` line, and a failed or refused verb exits non-zero.
- T4.AC2: `grep -n 'claude -p\|--print\|surface chat' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` prints nothing; the only `orca terminal create` call is behind `--shell`; `grep -nw 'integration\|master\|main' src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` prints nothing.
- T4.AC3: The script holds no default workspace, environment or repository name (the caller passes them) and reads no secret.
- T4.AC4: The script is about 200 lines; its line count is written in `./artifacts/t4-size.md`.
- T4.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:1


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Global note: the checkout's files were made with umask 077, so build-template.sh had mode 700 in the working tree although git records 100755; the implementer ran chmod 755 on it (no content or git change) so test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n can pass.
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: 002254171132d049e830512890b8abdcdd5f6a71
Diff against the start snapshot: [trimmed: 13 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-4.diff (lines 1-13)]
[trimmed: 12 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-4.diff (lines 255-266)]
[trimmed: 241 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-4.diff (lines 14-254)]
[trimmed: 319 lines copied from .dev/tasks/done/TASK-WF-workflowSource2-20261220-181924/artifacts/retries/T4/attempt-4.diff (lines 267-585)]

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): live-session.sh is new, so it has no caller yet (the skill text that calls it is Tasks 5 and 6); it sources common.sh and uses only usage_error and clip from it (both unchanged); the G01 presence loop is read by tests/skills/test_release_testing_build_template.py:1770, in the AC test run. This review grades attempt 4 of the retry ladder, built from the start snapshot by a brief; reviewing it against the original AC is unchanged.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/dev/fd/63 b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
old mode 100644
new mode 100755
index 000000000..8a34c50cf
--- a/dev/fd/63
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
@@ -218,12 +218,14 @@ cmd_send() {
     wait_and_read "$h"
 }
 
-cmd_close() {
-    local h=${F[terminal]}
+cmd_close() { # the handle leaves the run file only when the close is confirmed
+    local h=${F[terminal]} out st=""
     has_handle "$h" || refuse_live not_opened "$h is not a session this run opened"
-    if ! orca terminal close --terminal "$h" --environment "$E" --json >/dev/null 2>&1 &&
-        orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | grep -qx 'status: running'; then
-        refuse_live orca_failed "orca terminal close failed and $h still runs"
+    if ! out=$(orca terminal close --terminal "$h" --environment "$E" --json 2>&1) &&
+        ! [[ "$(field .error.code "$out")" =~ ^terminal_(not_found|exited|gone)$ ]]; then
+        st=$(orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | sed -n 's/^status: //p' | head -n 1)
+        [ -n "$st" ] && [ "$st" != running ] ||
+            refuse_live orca_failed "the close of $h is not confirmed (status ${st:-unknown}: $(clip "$out")); it stays in $RUN_FILE, so ready refuses until a close is confirmed"
     fi
     grep -vxF -- "$h" "$RUN_FILE" >"$RUN_FILE.tmp.$$"
     mv "$RUN_FILE.tmp.$$" "$RUN_FILE"
diff --git a/dev/fd/63 b/tests/skills/test_release_testing_live_session.py
index 000000000..12fc0d4d1 100644
--- a/dev/fd/63
+++ b/tests/skills/test_release_testing_live_session.py
@@ -52,6 +52,10 @@ exit 0
 
 FAKE_ORCA = r"""#!/bin/bash
 printf 'orca %s\n' "$*" >>"$FAKE_LOG"
+if [ -n "${FAKE_DOWN:-}" ]; then
+    echo '{"ok":false,"error":{"code":"runtime_unavailable","message":"Could not connect"}}'
+    exit 1
+fi
 case "$1 $2" in
 "environment list")
     echo '{"ok":true,"result":{"environments":[{"name":"rt-env","endpoints":[{"endpoint":"ws://127.0.0.1:16768"}]}]}}' ;;
@@ -62,7 +66,9 @@ case "$1 $2" in
 "agent launch") echo '{"ok":true,"result":{"outcome":{"handle":"term_agent1"}}}' ;;
 "terminal create") echo '{"ok":true,"result":{"terminal":{"handle":"term_shell1"}}}' ;;
 "terminal wait") echo "${FAKE_WAIT:-{\"ok\":true,\"result\":{\"wait\":{\"satisfied\":true,\"status\":\"running\"}}}}" ;;
-"terminal read") printf 'handle: x\nstatus: running\n\nthe screen text\n' ;;
+"terminal read") printf 'handle: x\nstatus: %s\n\nthe screen text\n' "${FAKE_STATUS:-running}" ;;
+"terminal close") [ -z "${FAKE_CLOSE_FAIL:-}" ] || { echo "$FAKE_CLOSE_FAIL"; exit 1; }
+    echo '{"ok":true}' ;;
 *) echo '{"ok":true}' ;;
 esac
 """
@@ -289,3 +295,19 @@ def test_send_refuses_a_handle_this_run_did_not_open(live: Live) -> None:
     assert res.returncode == 1
     assert last(res).startswith("LIVE refuse not_opened: ")
     assert live.calls("orca") == []
+
+
+def test_close_drops_the_handle_only_when_the_terminal_is_proved_gone(
+    live: Live,
+) -> None:
+    live.run_file().parent.mkdir(parents=True)
+    live.run_file().write_text("term_a\n")
+    args = ["close", "--environment", "rt-env", "--terminal", "term_a"]
+    res = live.run(*args, FAKE_DOWN="1")  # Orca answers nothing
+    assert res.returncode == 1
+    assert last(res).startswith("LIVE refuse orca_failed: ")
+    assert live.run_file().read_text() == "term_a\n"
+    res = live.run(*args, FAKE_CLOSE_FAIL='{"ok":false}', FAKE_STATUS="exited")
+    assert res.returncode == 0, res.stdout
+    assert last(res) == "LIVE closed terminal=term_a"
+    assert live.run_file().read_text() == ""

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:200 anchor="a failed or refused verb exits non-zero" chk=y,n,n,n family=exit-status fix=end the remote script with a marker printed after the block, for example run the block in a subshell and then print __RT_RAN with its exit code, take exit=<n> from that marker, and when the marker is missing (the bash never ran) print a LIVE line and exit non-zero first=A1 origin=new: `check` always exits 0, even when `coder ssh` never reached the workspace. With a fake `coder` whose ssh exits 1 without running anything, the script printed `LIVE check exit=1` and returned rc=0, which is the same line a block that exits 1 produces. A caller therefore cannot tell a failed check from a block result. The design gives exit 0 only "when the bash ran" (.dev/issues/1479/design.md:49).
F1.2 sev=blocking trigger=B1 ac=T4.AC4 at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:278 anchor="The script is about 200 lines" chk=y,n,n,n family=size fix=bring the script to about 200 lines, for example by folding the repeated jq error-code reads into one helper and shortening the header, or have the AC target revised by the plan owner first=A1 origin=new: `wc -l` gives 278 lines, about 40 percent over the "about 200 lines" of the AC and of design section 4.1 (.dev/issues/1479/design.md:58). t4-size.md records the count and the reason, but the count does not meet the target.
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:8 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:8 chk=n,y,n,n family=header-accuracy fix=say that open and send print only their LIVE line and write the screen to the --out file first=A1 origin=new: Header line 8 says the output is "the block's, the update's or the screen's text, then one last line". In fact open and send write the screen only to the --out file (lines 213-216) and print just the LIVE line on stdout, which the fake-orca runs confirmed.
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:56 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:56 chk=n,y,n,n family=flag-parsing fix=stop bash from treating the optional flag names as file patterns, for example read them into an array with read -ra and loop over "${names[@]}" quoted, or run the loop under set -f first=A2 origin=fix-induced: The loop that checks required flags expands `${TAKES[$VERB]}` without quotes, so bash treats `shell?`, `source?` and `path-first?` as file-name patterns and matches them against files in the caller's current folder. Against fake coder and orca, from a folder holding a file named `shells`, a valid `open` without `--shell` stopped with "missing --shells" and exit 2. From a folder holding a file named `sources`, a valid `check` without `--source` stopped with "missing --sources" and exit 2. Both runs break the usage lines (26-28) and the comment at line 40 that says a name ending in ? may be left out. The repository root has no such file today, so a run started there is not affected.
F3.1 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:224 anchor="a failed or refused verb exits non-zero" chk=y,n,n,n family=exit-status fix=when neither `orca terminal close` nor `orca terminal read` answers, print a `LIVE refuse orca_failed` line that says the close is not confirmed and exit 1. Treat the terminal as gone only on an answer that proves it: a read whose status line is not running, or an Orca error code that says the terminal does not exist. Whether to keep or drop the handle in that case is the plan owner's call, because a kept handle blocks `ready`, and `ready` is the only verb that restarts the port forward first=A3 origin=new: `close` reports success when Orca cannot be reached at all. I used a fake orca whose every call fails with `runtime_unavailable` "Could not connect". `close --environment rt-env --terminal term_a` printed `LIVE closed terminal=term_a`, exited 0 and removed term_a from the run file. It does this because line 225 treats "terminal read gave no answer" as "the terminal is not running". The session may still be running on the workspace, and `ready` no longer refuses because of it. The wait in the same script makes the opposite choice when there is no answer (line 187, "the server did not answer: never read as exited").

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh: 235 lines
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:123
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:167
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:171
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:180
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:187
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:188
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:19
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:210
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:224
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:226
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:232
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:28
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:29
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:50
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:56
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:7
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:8


[trimmed: 20 lines copied from src/superclaude/skills/sc-implement-protocol/refs/qa.md (lines 332-351)]
