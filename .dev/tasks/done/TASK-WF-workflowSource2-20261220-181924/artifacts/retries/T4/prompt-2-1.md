002254171132d049e830512890b8abdcdd5f6a71
Review one task for spec compliance.

Task brief: ## Task 4: Add `scripts/live-session.sh`, its tests and its two script-list entries

Add `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh` with the six verbs of design section 4.1 (`ready`, `setup`, `check`, `open`, `send`, `close`), loading `common.sh` for `usage_error` (exit 2, not a verb result) the way `run-test.sh` does, but reading its own flags in a short loop (D-005: `parse_flags` stops on any flag outside its fixed list and wants a value for every flag, so `--shell` takes none here) and printing its own `LIVE refuse <token>: <text>` line with exit 1 (`refuse` prints `REFUSE`), with a header in the shape of `build-template.sh` (usage, output lines, contract, bounds, test-only settings). Behaviour, from the design:
- `ready --workspace --environment --head --version`: refuse `sessions_open` when the run file (below) holds a handle; read the installed commit with `coder ssh --wait yes <ws> -- sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance` (stderr discarded); only when it differs or cannot be read, `coder update <ws> --template-version <version> -y`; read again until equal or the bound; then `orca worktree list --environment <name>`, and when that fails kill only the process whose command line is exactly `coder port-forward <ws> --tcp <port>:6768` (the port from the `ws://127.0.0.1:<port>` of `orca environment list` for that name), start it again with `setsid nohup` (log under `~/.local/state/rt-forward/`), and ask again until it answers or the bound. Last line `LIVE ready ...` or `LIVE not_ready why=<update_failed|commit_differs|no_environment|server_silent>`.
- `setup --workspace --environment --file [--source] [--path-first]`: one `bash -s` on the workspace (snapshot of variables and functions; `. <source>`; the block; the save step); refuse `not_scratch` when the block ends in a folder that is not under `/tmp/`; write `<folder>.rt-env` (`declare` lines of every variable and function that changed, never `PATH`); only when the block exported a variable or `--path-first` is given, write `<folder>/.claude/settings.local.json` (`env` = the changed exported variables as literal strings, plus `PATH` with `<folder>/<path-first>` first when given); then `orca repo add --path <folder> --kind folder --environment <name>`. Last line `LIVE setup folder=<folder> env=<folder>.rt-env`.
- `check --workspace --file [--source]`: one `bash -s` with `. <source>` then the block; prints its output, last line `LIVE check exit=<n>`.
- `open --environment --folder --line --out [--shell]`: `orca agent launch --agent claude --worktree path:<folder> --surface terminal --prompt <line> --environment <name> --json` (handle at `.result.outcome.handle`), or with `--shell` `orca terminal create --worktree path:<folder> --command <line> ...` (handle at `.result.terminal.handle`); the handle is added to the run file `${XDG_STATE_HOME:-$HOME/.local/state}/rt-live/<environment>.handles`; then the wait; then `orca terminal read --screen` written to a temporary file and moved to `--out`.
- `send --environment --terminal --line --out`: refuse `not_opened` when the handle is not in the run file; `orca terminal send --terminal <h> --text <line> --enter --wait-submit 20`, the wait, the screen read.
- `close --environment --terminal`: refuse `not_opened` when the handle is not in the run file; `orca terminal close`; the handle leaves the run file; last line `LIVE closed terminal=<h>`.
- The wait: repeat `orca terminal wait --for tui-idle --timeout-ms 600000` until satisfied (`LIVE idle`), a `blockedReason` (`LIVE blocked ... reason=<r>`), the terminal no longer running (`LIVE exited`), or the bound of 3 hours (`LIVE timeout`).
Add `tests/skills/test_release_testing_live_session.py` with a fake `coder` (its `ssh` runs `bash -s` locally, its `update` and `port-forward` record their call) and a fake `orca` (records each call, answers from canned JSON) on `PATH`, one small test per behaviour: `ready` updates only when the commit differs and then prints `LIVE ready`; `ready` prints `LIVE not_ready why=commit_differs` when the commit never matches (bound shortened by its test-only setting); `ready` restarts a silent forward (a fake workspace name, so no real forward can match); `ready` refuses while a handle is open; `setup` writes the env file, and the settings file with the exported values and `PATH` starting with the `--path-first` folder; `setup` writes no settings file when the block exports nothing; `setup` refuses a folder outside `/tmp`; `open` calls `agent launch --agent claude ... --surface terminal` and saves the screen; `send` to a blocked session prints `LIVE blocked`; `send` refuses a handle `open` did not record. Add `live-session.sh` to the exact script list of `test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts` in `tests/skills/test_release_testing_e2e_install.py` (lines 849-857), and to the presence loop of `docs/testing/release/G01-routing-help.md` line 68 before `scripts/record.sh` (D-001), so the loop still ends `scripts/record.sh scripts/build-template.sh`, which `test_the_g01_presence_loop_lists_the_script_after_record_sh_and_keeps_its_expected_result` (`tests/skills/test_release_testing_build_template.py:1770`) asserts.

Acceptance criteria:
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
Diff against the start snapshot: diff --git a/docs/testing/release/G01-routing-help.md b/docs/testing/release/G01-routing-help.md
index 74acf58ea..92c225a3e 100644
--- a/docs/testing/release/G01-routing-help.md
+++ b/docs/testing/release/G01-routing-help.md
@@ -65,7 +65,7 @@ B=~/.claude/skills/sc-release-testing-protocol
 test -f "$B/SKILL.md"; echo "exit=$?"
 sed -n '1,4p' "$B/SKILL.md" | grep -c '^name: sc:release-testing-protocol'
 grep -c 'Skill sc:release-testing-protocol' ~/.claude/commands/sc/release-testing.md
-for f in refs/promote.md refs/run.md templates/catalogue.md templates/parent-body.md templates/test-body.md templates/record.md templates/result.md scripts/preflight.sh scripts/promote.sh scripts/file-tests.sh scripts/run-test.sh scripts/record.sh scripts/build-template.sh; do test -f "$B/$f" || echo "missing $f"; done; echo "files done"
+for f in refs/promote.md refs/run.md templates/catalogue.md templates/parent-body.md templates/test-body.md templates/record.md templates/result.md scripts/preflight.sh scripts/promote.sh scripts/file-tests.sh scripts/run-test.sh scripts/live-session.sh scripts/record.sh scripts/build-template.sh; do test -f "$B/$f" || echo "missing $f"; done; echo "files done"
 ```
 
 **Expected result:** `exit=0`, then `1`, then `1`, then `files done` with no `missing` line before it.
diff --git a/tests/skills/test_release_testing_e2e_install.py b/tests/skills/test_release_testing_e2e_install.py
index faf520991..5dc5fcf53 100644
--- a/tests/skills/test_release_testing_e2e_install.py
+++ b/tests/skills/test_release_testing_e2e_install.py
@@ -850,6 +850,7 @@ def test_the_installed_skill_folder_holds_common_sh_next_to_the_scripts(
         "build-template.sh",
         "common.sh",
         "file-tests.sh",
+        "live-session.sh",
         "preflight.sh",
         "promote.sh",
         "record.sh",
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
new file mode 100755
index 000000000..750a517a0
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
@@ -0,0 +1,233 @@
+#!/bin/bash
+# live-session.sh: drive the Coder test workspace and the Claude Code sessions that release
+# testing opens on it through the workspace's paired Orca server.
+# Usage   : USAGE_LINES below; every value comes from the caller (no workspace, environment or
+#           repository name is held here, no secret is read). <block> is a local file of shell
+#           lines; <env file> and <folder> are workspace paths; --path-first is relative to the folder.
+# Output  : ready, setup and check print the update's or the block's text; open and send write the
+#           screen to --out. Then one last line, exit 0 only for LIVE ready, setup, check, idle and
+#           closed; the others are LIVE not_ready why=<update_failed|commit_differs|no_environment|
+#           server_silent>, LIVE blocked, exited or timeout, and LIVE refuse <sessions_open|
+#           not_scratch|ssh_failed|not_opened|orca_failed>: <text>. A usage error exits 2.
+# Contract: sessions start only with orca agent launch --agent claude --surface terminal; --shell
+#           (orca terminal create) only for G01 Step 8 and G17 Step 14, which set the environment
+#           Claude starts with. send and close act only on a handle open recorded in the run file
+#           below; ready refuses while it holds one and never changes the template's active version.
+# Bounds  : seconds below; test-only settings RELEASE_TESTING_LIVE_IDLE_BOUND, _READY_BOUND,
+#           _FORWARD_BOUND and _POLL shorten them.
+
+set -u -o pipefail
+
+SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
+# shellcheck source=common.sh
+. "$SELF_DIR/common.sh"
+USAGE_LINES=(
+    'usage: live-session.sh ready --workspace <ws> --environment <name> --head <40 hex> --version <template version>'
+    '       live-session.sh setup --workspace <ws> --environment <name> --file <block> [--source <env file>] [--path-first <dir>]'
+    '       live-session.sh check --workspace <ws> --file <block> [--source <env file>]'
+    '       live-session.sh open --environment <name> --folder <folder> --line <text> --out <screen file> [--shell]'
+    '       live-session.sh send --environment <name> --terminal <handle> --line <text> --out <screen file>'
+    '       live-session.sh close --environment <name> --terminal <handle>'
+)
+
+# the bounds, in seconds (the idle wait is per line, asked in steps of 600)
+IDLE_BOUND=${RELEASE_TESTING_LIVE_IDLE_BOUND:-10800} READY_BOUND=${RELEASE_TESTING_LIVE_READY_BOUND:-900}
+FORWARD_BOUND=${RELEASE_TESTING_LIVE_FORWARD_BOUND:-120} POLL=${RELEASE_TESTING_LIVE_POLL:-10}
+for b in "$IDLE_BOUND" "$READY_BOUND" "$FORWARD_BOUND" "$POLL"; do
+    [[ "$b" =~ ^[0-9]+$ ]] || usage_error "a RELEASE_TESTING_LIVE_ setting needs a number of seconds"
+done
+
+# The flags of each verb; a name ending in ? may be left out, --shell takes no value.
+declare -A TAKES=([ready]="workspace environment head version" [setup]="workspace environment file source? path-first?"
+    [check]="workspace file source?" [open]="environment folder line out shell?" [send]="environment terminal line out"
+    [close]="environment terminal")
+VERB=${1:-}
+[[ "$VERB" =~ ^(ready|setup|check|open|send|close)$ ]] || usage_error "unknown verb '${VERB}'"
+shift
+declare -A F=([shell]=0)
+while [ $# -gt 0 ]; do
+    name=${1#--}
+    [[ "$1" == --* && " ${TAKES[$VERB]//\?/} " == *" $name "* ]] || usage_error "$1 is not an option of $VERB"
+    [ "$name" != shell ] || { F[shell]=1 && shift && continue; }
+    [ $# -ge 2 ] || usage_error "$1 needs a value"
+    F[$name]=$2
+    shift 2
+done
+for name in ${TAKES[$VERB]}; do # every flag without a ? is needed; only send's --line may be empty
+    [[ "$name" == *\? || -n "${F[$name]:-}" || ("$VERB.$name" == send.line && -n "${F[line]+x}") ]] ||
+        usage_error "missing --$name"
+done
+[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~ ^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"
+[ -z "${F[environment]:-}" ] || [[ "${F[environment]}" =~ ^[A-Za-z0-9._-]+$ ]] || usage_error "--environment needs a plain name"
+[ -z "${F[file]:-}" ] || [ -f "${F[file]}" ] || usage_error "--file names no file"
+[ -z "${F[path-first]:-}" ] || [[ "${F[path-first]}" =~ ^[A-Za-z0-9._][A-Za-z0-9._/-]*$ ]] || usage_error "--path-first needs a relative folder"
+E=${F[environment]:-} WS=${F[workspace]:-}
+STATE=${XDG_STATE_HOME:-$HOME/.local/state}
+RUN_FILE=$STATE/rt-live/$E.handles # the run file: the handles open made and close has not closed
+
+refuse_live() { printf 'LIVE refuse %s: %s\n' "$1" "$2" && exit 1; }
+not_ready() { printf 'LIVE not_ready why=%s workspace=%s %s\n' "$1" "$WS" "$2" && exit 1; }
+has_handle() { [ -f "$RUN_FILE" ] && grep -qxF -- "$1" "$RUN_FILE"; }
+field() { jq -r "$1 // empty" <<<"$2" 2>/dev/null; } # field <jq path> <json>: one value, or nothing
+# run_block <first line> <last lines>: run on the workspace, as one bash script, the first line,
+# the env file, the block and the last lines (which print a marker line); print the output and
+# keep the marker in LAST. The block is wrapped so that it reads no stdin of its own.
+run_block() {
+    local out
+    out=$({
+        printf '%s\n' "$1"
+        [ -z "${F[source]:-}" ] || printf '. %q\n' "${F[source]}"
+        cat "${F[file]}"
+        printf '\n%s\n' "$2"
+    } | coder ssh --wait yes "$WS" -- bash -s 2>&1)
+    LAST=${out##*$'\n'}
+    out=${out%"$LAST"} && out=${out%$'\n'} && out=${out%$'\n'} # the marker is printed after a newline
+    [ -z "$out" ] || printf '%s\n' "$out"
+}
+installed() { coder ssh --wait yes "$WS" -- "sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance" </dev/null 2>/dev/null | tr -d '[:space:]'; }
+
+cmd_ready() {
+    local got began port re
+    [ ! -s "$RUN_FILE" ] || refuse_live sessions_open "close every session in $RUN_FILE first: moving the workspace ends them"
+    got=$(installed)
+    if [ "$got" != "${F[head]}" ]; then
+        coder update "$WS" --template-version "${F[version]}" -y </dev/null 2>&1 || not_ready update_failed "version=${F[version]}"
+        began=$SECONDS
+        until got=$(installed) && [ "$got" = "${F[head]}" ]; do
+            ((SECONDS - began < READY_BOUND)) || not_ready commit_differs "installed=${got:-unreadable} head=${F[head]}"
+            sleep "$POLL"
+        done
+    fi
+    port=$(orca environment list --json 2>/dev/null | jq -r --arg n "$E" '.result.environments[]? | select(.name == $n)
+        | .endpoints[]?.endpoint | capture("^ws://127[.]0[.]0[.]1:(?<p>[0-9]+)$").p' 2>/dev/null | head -n 1)
+    [ -n "$port" ] || not_ready no_environment "environment=$E"
+    if ! orca worktree list --environment "$E" --json >/dev/null 2>&1; then
+        re=$(printf '%s' "coder port-forward $WS --tcp $port:6768" | sed 's/[][\.*^$+?(){}|]/\\&/g')
+        pkill -fx -- "$re"
+        mkdir -p "$STATE/rt-forward"
+        setsid nohup coder port-forward "$WS" --tcp "$port:6768" >>"$STATE/rt-forward/$E.log" 2>&1 </dev/null &
+        began=$SECONDS
+        until orca worktree list --environment "$E" --json >/dev/null 2>&1; do
+            ((SECONDS - began < FORWARD_BOUND)) || not_ready server_silent "port=$port"
+            sleep "$POLL"
+        done
+    fi
+    printf 'LIVE ready workspace=%s head=%s version=%s\n' "$WS" "$got" "${F[version]}"
+}
+
+# The save step of setup, run on the workspace after the block: the folder is where the block
+# ended; <folder>.rt-env gets every variable and function that differs from the snapshot taken
+# before the block (never PATH), and <folder>/.claude/settings.local.json is written only when
+# the block exported a variable or --path-first is given (env: the exported values, PATH).
+read -r -d '' SAVE <<'EOF'
+set +eu; IFS=$' \t\n'; __rt_dir=$(pwd -P)
+case "$__rt_dir" in /tmp/?*) ;; *) printf '\n__RT_NOT_SCRATCH %s\n' "$__rt_dir"; exit 0 ;; esac
+__rt_env=$__rt_dir.rt-env __rt_json='{}' __rt_x=0 && : >"$__rt_env.tmp"
+for __rt_n in $(compgen -v); do
+    case $__rt_n in __rt_* | BASH* | FUNCNAME | PIPESTATUS | _ | SECONDS | RANDOM | SRANDOM | LINENO | OLDPWD | PWD | PATH | SHLVL | EPOCH* | HISTCMD | COLUMNS | LINES | DIRSTACK | GROUPS | PPID) continue ;; esac
+    __rt_d=$(declare -p "$__rt_n" 2>/dev/null) && [ "${__rt_v0[$__rt_n]-}" != "$__rt_d" ] || continue
+    printf '%s\n' "$__rt_d" >>"$__rt_env.tmp"
+    __rt_fl=${__rt_d#declare -}
+    case ${__rt_fl%% *} in *x*) __rt_json=$(jq -c --arg k "$__rt_n" --arg v "${!__rt_n}" '.[$k] = $v' <<<"$__rt_json") && __rt_x=1 ;; esac
+done
+for __rt_n in $(compgen -A function); do
+    __rt_d=$(declare -f "$__rt_n")
+    [[ $__rt_n == __rt_* || "${__rt_f0[$__rt_n]-}" == "$__rt_d" ]] || printf '%s\n' "$__rt_d" >>"$__rt_env.tmp"
+done
+mv "$__rt_env.tmp" "$__rt_env"
+if [ "$__rt_x" = 1 ] || [ -n "$__rt_pf" ]; then
+    [ -z "$__rt_pf" ] || __rt_json=$(jq -c --arg v "$__rt_dir/$__rt_pf:$PATH" '.PATH = $v' <<<"$__rt_json")
+    __rt_s=$__rt_dir/.claude/settings.local.json
+    mkdir -p "${__rt_s%/*}" && jq '{env: .}' <<<"$__rt_json" >"$__rt_s.tmp" && mv "$__rt_s.tmp" "$__rt_s"
+fi
+printf '\n__RT_SAVED %s\n' "$__rt_dir"
+EOF
+
+cmd_setup() {
+    local snap='declare -A __rt_v0=() __rt_f0=()
+for __rt_n in $(compgen -v); do __rt_v0[$__rt_n]=$(declare -p "$__rt_n" 2>/dev/null); done
+for __rt_n in $(compgen -A function); do __rt_f0[$__rt_n]=$(declare -f "$__rt_n"); done
+{' dir
+    run_block "$snap" "__rt_pf=$(printf '%q' "${F[path-first]:-}")"$'\n'"$SAVE"$'\n} </dev/null'
+    dir=${LAST#* }
+    case "$LAST" in
+    "__RT_NOT_SCRATCH "*) refuse_live not_scratch "the block ends in $dir, which is not a folder under /tmp/" ;;
+    "__RT_SAVED "/tmp/?*) ;;
+    *) refuse_live ssh_failed "the setup block did not reach its save step on $WS: $(clip "$LAST")" ;;
+    esac
+    orca repo add --path "$dir" --kind folder --environment "$E" --json >/dev/null 2>&1 ||
+        refuse_live orca_failed "orca repo add failed for $dir"
+    printf 'LIVE setup folder=%s env=%s.rt-env\n' "$dir" "$dir"
+}
+
+cmd_check() { # the block runs in a subshell, so an exit in it still reaches the marker
+    run_block "(" ') </dev/null
+printf "\n__RT_RAN %s\n" "$?"'
+    [[ "$LAST" =~ ^__RT_RAN\ ([0-9]+)$ ]] || refuse_live ssh_failed "the check block did not run on $WS: $(clip "$LAST")"
+    printf 'LIVE check exit=%s\n' "${BASH_REMATCH[1]}"
+}
+
+# wait_and_read <handle>: wait until the session is idle, blocked, gone or past the bound, save
+# its screen to --out, print the last line; exit 0 only for idle.
+wait_and_read() {
+    local h=$1 w code began=$SECONDS st tmp="${F[out]}.tmp.$$" how=blocked reason=""
+    while :; do
+        w=$(orca terminal wait --terminal "$h" --for tui-idle --timeout-ms 600000 --environment "$E" --json 2>&1)
+        code=$(field .error.code "$w")
+        [ "$code" = timeout ] && ((SECONDS - began < IDLE_BOUND)) || break
+    done
+    mkdir -p "$(dirname -- "${F[out]}")"
+    orca terminal read --terminal "$h" --screen --environment "$E" >"$tmp" 2>&1 && st=$(sed -n 's/^status: //p' "$tmp" | head -n 1)
+    mv "$tmp" "${F[out]}"
+    st=${st:-$(field .result.wait.status "$w")}
+    if [ "$code" = timeout ]; then how=timeout
+    elif [ -n "$(field .result.wait.blockedReason "$w")" ]; then reason=$(field .result.wait.blockedReason "$w")
+    elif [ -n "$st" ] && [ "$st" != running ]; then how=exited
+    elif [ "$(field .result.wait.satisfied "$w")" = true ]; then how=idle
+    else reason=${code:-no_answer}; fi # the server did not answer: never read as exited
+    printf 'LIVE %s terminal=%s%s screen=%s\n' "$how" "$h" "${reason:+ reason=$reason}" "${F[out]}"
+    [ "$how" = idle ]
+}
+
+cmd_open() {
+    local out h=""
+    if [ "${F[shell]}" = 1 ]; then # G01 Step 8 and G17 Step 14 only
+        out=$(orca terminal create --worktree "path:${F[folder]}" --command "${F[line]}" --environment "$E" --json 2>&1) &&
+            h=$(field .result.terminal.handle "$out")
+    else
+        out=$(orca agent launch --agent claude --worktree "path:${F[folder]}" --surface terminal \
+            --prompt "${F[line]}" --environment "$E" --json 2>&1)
+        h=$(field .result.outcome.handle "$out")
+    fi
+    [ -n "$h" ] || refuse_live orca_failed "no terminal handle: $(clip "$out")"
+    mkdir -p "${RUN_FILE%/*}" && printf '%s\n' "$h" >>"$RUN_FILE"
+    wait_and_read "$h"
+}
+
+cmd_send() {
+    local h=${F[terminal]} out="" t=(--terminal "${F[terminal]}" --environment "$E" --json)
+    has_handle "$h" || refuse_live not_opened "$h is not a session this run opened"
+    if [ -z "${F[line]}" ]; then # an empty line is a bare Enter (a first-run screen)
+        out=$(orca terminal send "${t[@]}" --enter 2>&1)
+    else # a first-run or trust menu refuses text and Enter together: then send them one at a time
+        out=$(orca terminal send "${t[@]}" --text "${F[line]}" --enter --wait-submit 20 2>&1) ||
+            { [ "$(field .error.code "$out")" = agent_prompt_blocked ] &&
+                orca terminal send "${t[@]}" --text "${F[line]}" >/dev/null 2>&1 &&
+                orca terminal send "${t[@]}" --enter >/dev/null 2>&1; }
+    fi || refuse_live orca_failed "orca terminal send failed for $h: $(clip "$out")"
+    wait_and_read "$h"
+}
+
+cmd_close() {
+    local h=${F[terminal]}
+    has_handle "$h" || refuse_live not_opened "$h is not a session this run opened"
+    if ! orca terminal close --terminal "$h" --environment "$E" --json >/dev/null 2>&1 &&
+        orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | grep -qx 'status: running'; then
+        refuse_live orca_failed "orca terminal close failed and $h still runs"
+    fi
+    grep -vxF -- "$h" "$RUN_FILE" >"$RUN_FILE.tmp.$$"
+    mv "$RUN_FILE.tmp.$$" "$RUN_FILE"
+    printf 'LIVE closed terminal=%s\n' "$h"
+}
+
+"cmd_$VERB"
diff --git a/tests/skills/test_release_testing_live_session.py b/tests/skills/test_release_testing_live_session.py
new file mode 100644
index 000000000..7c200170f
--- /dev/null
+++ b/tests/skills/test_release_testing_live_session.py
@@ -0,0 +1,284 @@
+"""Tests for ``scripts/live-session.sh`` of the sc-release-testing-protocol skill.
+
+A fake ``coder`` (its ``ssh`` runs the command locally, its ``update`` and ``port-forward``
+record their call) and a fake ``orca`` (records each call, answers from canned JSON) are put
+first on ``PATH``. No network, no workspace, no Orca server.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import shutil
+import subprocess
+import time
+from pathlib import Path
+
+import pytest
+
+from tests.skills.release_testing_fakes import BASH, JQ
+
+SCRIPT = (
+    Path(__file__).resolve().parents[2]
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-release-testing-protocol"
+    / "scripts"
+    / "live-session.sh"
+)
+HEAD = "a" * 40
+OLD = "b" * 40
+WS = "nobody/rt-fake-ws-0"  # no real port forward can have this name
+
+pytestmark = pytest.mark.skipif(
+    BASH is None or JQ is None or shutil.which("setsid") is None,
+    reason="bash, jq and setsid are needed",
+)
+
+FAKE_CODER = r"""#!/bin/bash
+printf 'coder %s\n' "$*" >>"$FAKE_LOG"
+case "$1" in
+ssh)
+    [ -z "${FAKE_SSH_DOWN:-}" ] || { echo "error: workspace not reachable" >&2; exit 255; }
+    while [ "$1" != -- ]; do shift; done
+    shift
+    cmd="$*"
+    exec bash -c "${cmd//\/etc\/aidev02\/ironclaude-provenance/$FAKE_PROV}" ;;
+update) [ -z "${FAKE_UPDATE_SHA:-}" ] || printf 'git_sha=%s\n' "$FAKE_UPDATE_SHA" >"$FAKE_PROV" ;;
+esac
+exit 0
+"""
+
+FAKE_ORCA = r"""#!/bin/bash
+printf 'orca %s\n' "$*" >>"$FAKE_LOG"
+case "$1 $2" in
+"environment list")
+    echo '{"ok":true,"result":{"environments":[{"name":"rt-env","endpoints":[{"endpoint":"ws://127.0.0.1:16768"}]}]}}' ;;
+"worktree list")
+    n=$(cat "$FAKE_SILENT" 2>/dev/null || echo 0)
+    if [ "$n" -gt 0 ]; then echo $((n - 1)) >"$FAKE_SILENT"; exit 1; fi
+    echo '{"ok":true}' ;;
+"agent launch") echo '{"ok":true,"result":{"outcome":{"handle":"term_agent1"}}}' ;;
+"terminal create") echo '{"ok":true,"result":{"terminal":{"handle":"term_shell1"}}}' ;;
+"terminal wait") echo "${FAKE_WAIT:-{\"ok\":true,\"result\":{\"wait\":{\"satisfied\":true,\"status\":\"running\"}}}}" ;;
+"terminal read") printf 'handle: x\nstatus: running\n\nthe screen text\n' ;;
+*) echo '{"ok":true}' ;;
+esac
+"""
+
+
+class Live:
+    """The fakes, the private state folder, and one way to run the script."""
+
+    def __init__(self, tmp: Path) -> None:
+        self.tmp = tmp
+        bin_dir = tmp / "bin"
+        bin_dir.mkdir()
+        for name, text in (("coder", FAKE_CODER), ("orca", FAKE_ORCA)):
+            (bin_dir / name).write_text(text, encoding="utf-8")
+            (bin_dir / name).chmod(0o755)
+        self.log = tmp / "calls.log"
+        self.log.write_text("", encoding="utf-8")
+        self.prov = tmp / "provenance"
+        self.state = tmp / "state"
+        self.env = {
+            **os.environ,
+            "PATH": f"{bin_dir}:{os.environ['PATH']}",
+            "XDG_STATE_HOME": str(self.state),
+            "FAKE_LOG": str(self.log),
+            "FAKE_PROV": str(self.prov),
+            "FAKE_SILENT": str(tmp / "silent"),
+            "RELEASE_TESTING_LIVE_POLL": "0",
+        }
+
+    def run(self, *args: str, **env: str) -> subprocess.CompletedProcess[str]:
+        return subprocess.run(
+            [BASH, str(SCRIPT), *args],
+            capture_output=True,
+            text=True,
+            env={**self.env, **env},
+            timeout=60,
+        )
+
+    def calls(self, tool: str) -> list[str]:
+        return [
+            ln for ln in self.log.read_text().splitlines() if ln.startswith(tool + " ")
+        ]
+
+    def run_file(self) -> Path:
+        return self.state / "rt-live" / "rt-env.handles"
+
+    def ready(self, **env: str) -> subprocess.CompletedProcess[str]:
+        return self.run(
+            "ready",
+            "--workspace",
+            WS,
+            "--environment",
+            "rt-env",
+            "--head",
+            HEAD,
+            "--version",
+            "stg-v2",
+            **env,
+        )
+
+    def setup(self, text: str, *extra: str) -> subprocess.CompletedProcess[str]:
+        block = self.tmp / "block.sh"
+        block.write_text(text, encoding="utf-8")
+        args = ["--workspace", WS, "--environment", "rt-env", "--file", str(block)]
+        return self.run("setup", *args, *extra)
+
+
+@pytest.fixture()
+def live(tmp_path: Path):
+    made = Live(tmp_path)
+    yield made
+    for made_path in Path("/tmp").glob(
+        "rt-live-test.*"
+    ):  # folders and their .rt-env files
+        if made_path.is_dir():
+            shutil.rmtree(made_path, ignore_errors=True)
+        else:
+            made_path.unlink(missing_ok=True)
+
+
+def last(res: subprocess.CompletedProcess[str]) -> str:
+    return res.stdout.rstrip("\n").splitlines()[-1]
+
+
+def test_ready_updates_only_when_the_commit_differs(live: Live) -> None:
+    live.prov.write_text(f"git_sha={HEAD}\n")
+    res = live.ready()
+    assert res.returncode == 0, res.stdout
+    assert last(res) == f"LIVE ready workspace={WS} head={HEAD} version=stg-v2"
+    assert not [c for c in live.calls("coder") if c.startswith("coder update")]
+    live.prov.write_text(f"git_sha={OLD}\n")
+    res = live.ready(FAKE_UPDATE_SHA=HEAD)
+    assert res.returncode == 0, res.stdout
+    assert last(res) == f"LIVE ready workspace={WS} head={HEAD} version=stg-v2"
+    assert [c for c in live.calls("coder") if c.startswith("coder update")] == [
+        f"coder update {WS} --template-version stg-v2 -y"
+    ]
+
+
+def test_ready_reports_commit_differs_at_the_bound(live: Live) -> None:
+    live.prov.write_text(f"git_sha={OLD}\n")
+    res = live.ready(RELEASE_TESTING_LIVE_READY_BOUND="0")
+    assert res.returncode == 1
+    assert last(res).startswith(f"LIVE not_ready why=commit_differs workspace={WS} ")
+
+
+def test_ready_restarts_a_silent_forward(live: Live) -> None:
+    live.prov.write_text(f"git_sha={HEAD}\n")
+    (live.tmp / "silent").write_text("1")
+    res = live.ready()
+    assert res.returncode == 0, res.stdout
+    assert last(res).startswith("LIVE ready ")
+    want = f"coder port-forward {WS} --tcp 16768:6768"
+    for _ in range(50):  # the forward starts in the background
+        if want in live.calls("coder"):
+            break
+        time.sleep(0.1)
+    assert want in live.calls("coder")
+    assert len([c for c in live.calls("orca") if "worktree list" in c]) == 2
+
+
+def test_ready_refuses_while_a_session_is_open(live: Live) -> None:
+    live.run_file().parent.mkdir(parents=True)
+    live.run_file().write_text("term_agent1\n")
+    res = live.ready()
+    assert res.returncode == 1
+    assert last(res).startswith("LIVE refuse sessions_open: ")
+    assert live.calls("coder") == []
+
+
+def test_setup_saves_the_env_file_and_the_settings_with_path_first(live: Live) -> None:
+    res = live.setup(
+        'S=$(mktemp -d /tmp/rt-live-test.XXXXXX)\nmkdir -p "$S/bin" "$S/w"\n'
+        'export G_AUDIT="$S/audit log"\nstand_in() { echo hi; }\ncd "$S/w"\n',
+        "--path-first",
+        "../bin",
+    )
+    assert res.returncode == 0, res.stdout
+    folder = last(res).split()[2].removeprefix("folder=")
+    assert last(res) == f"LIVE setup folder={folder} env={folder}.rt-env"
+    s = folder.removesuffix("/w")
+    env = Path(f"{folder}.rt-env").read_text()
+    assert f'declare -- S="{s}"' in env and "stand_in ()" in env
+    assert "PATH=" not in env
+    settings = json.loads(Path(folder, ".claude", "settings.local.json").read_text())
+    assert settings["env"]["G_AUDIT"] == f"{s}/audit log"
+    assert settings["env"]["PATH"].startswith(f"{folder}/../bin:")
+    add = f"orca repo add --path {folder} --kind folder --environment rt-env --json"
+    assert add in live.calls("orca")
+
+
+def test_setup_writes_no_settings_file_when_nothing_is_exported(live: Live) -> None:
+    res = live.setup('S=$(mktemp -d /tmp/rt-live-test.XXXXXX)\ncd "$S"\n')
+    assert res.returncode == 0, res.stdout
+    folder = last(res).split()[2].removeprefix("folder=")
+    assert os.listdir(folder) == []  # a check such as ls -A "$S" still holds
+    assert Path(f"{folder}.rt-env").is_file()
+
+
+def test_setup_refuses_a_folder_outside_tmp(live: Live) -> None:
+    res = live.setup("cd /\n")
+    assert res.returncode == 1
+    assert last(res).startswith("LIVE refuse not_scratch: ")
+    assert live.calls("orca") == []
+
+
+def test_check_reports_the_block_exit_and_refuses_when_the_block_never_ran(
+    live: Live,
+) -> None:
+    block = live.tmp / "check.sh"
+    block.write_text("echo checked\nexit 3\n", encoding="utf-8")
+    args = ["check", "--workspace", WS, "--file", str(block)]
+    res = live.run(*args)
+    assert res.returncode == 0, res.stdout
+    assert res.stdout.splitlines()[-2:] == ["checked", "LIVE check exit=3"]
+    res = live.run(*args, FAKE_SSH_DOWN="1")  # coder ssh fails before any bash runs
+    assert res.returncode == 1
+    assert last(res).startswith("LIVE refuse ssh_failed: ")
+
+
+def test_open_launches_a_terminal_session_and_saves_the_screen(live: Live) -> None:
+    out = live.tmp / "screens" / "g01.txt"
+    args = ["--environment", "rt-env", "--folder", "/tmp/rt-x", "--line", "/sc:help"]
+    res = live.run("open", *args, "--out", str(out))
+    assert res.returncode == 0, res.stdout
+    assert last(res) == f"LIVE idle terminal=term_agent1 screen={out}"
+    (launch,) = [c for c in live.calls("orca") if "agent launch" in c]
+    assert launch.startswith(
+        "orca agent launch --agent claude --worktree path:/tmp/rt-x --surface terminal "
+        "--prompt /sc:help --environment rt-env"
+    )
+    assert "the screen text" in out.read_text()
+    assert live.run_file().read_text() == "term_agent1\n"
+
+
+def test_send_to_a_blocked_session_prints_blocked(live: Live) -> None:
+    live.run_file().parent.mkdir(parents=True)
+    live.run_file().write_text("term_agent1\n")
+    blocked = {
+        "ok": True,
+        "result": {
+            "wait": {"satisfied": False, "status": "running", "blockedReason": "menu"}
+        },
+    }
+    out = live.tmp / "s.txt"
+    args = ["--environment", "rt-env", "--terminal", "term_agent1", "--line", "next"]
+    res = live.run("send", *args, "--out", str(out), FAKE_WAIT=json.dumps(blocked))
+    assert res.returncode == 1
+    assert last(res) == f"LIVE blocked terminal=term_agent1 reason=menu screen={out}"
+    assert [c for c in live.calls("orca") if "terminal send" in c]
+
+
+def test_send_refuses_a_handle_this_run_did_not_open(live: Live) -> None:
+    out = live.tmp / "s.txt"
+    args = ["--environment", "rt-env", "--terminal", "term_someone_else"]
+    res = live.run("send", *args, "--line", "hello", "--out", str(out))
+    assert res.returncode == 1
+    assert last(res).startswith("LIVE refuse not_opened: ")
+    assert live.calls("orca") == []

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): live-session.sh is new, so it has no caller yet (the skill text that calls it is Tasks 5 and 6); it sources common.sh and uses only usage_error and clip from it (both unchanged); the G01 presence loop is read by tests/skills/test_release_testing_build_template.py:1770 (test_the_g01_presence_loop_lists_the_script_after_record_sh_and_keeps_its_expected_result), in the AC test run.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/dev/fd/63 b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
old mode 100644
new mode 100755
index 000000000..750a517a0
--- a/dev/fd/63
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh
@@ -1,31 +1,20 @@
 #!/bin/bash
 # live-session.sh: drive the Coder test workspace and the Claude Code sessions that release
 # testing opens on it through the workspace's paired Orca server.
-# Usage   : USAGE_LINES below. Every value comes from the caller (SKILL.md, "Shared skill
-#           parameters"): no workspace, environment or repository name is held here, and no secret
-#           is read. <block> is a local file of shell lines; <env file> and <folder> are paths on
-#           the workspace; --path-first is relative to the session folder (for example ../bin).
-# Output  : the block's, the update's or the screen's text, then one last line, always:
-#   ready  LIVE ready workspace=<ws> head=<sha> version=<v> (exit 0) or
-#          LIVE not_ready why=<update_failed|commit_differs|no_environment|server_silent> (exit 1)
-#   setup  LIVE setup folder=<folder> env=<folder>.rt-env; check LIVE check exit=<n> (exit 0)
-#   open, send  LIVE idle terminal=<h> screen=<file> (exit 0), or LIVE blocked ... reason=<r>,
-#          LIVE exited or LIVE timeout with the same fields (exit 1); close LIVE closed terminal=<h>
-#   any    LIVE refuse <sessions_open|not_scratch|setup_failed|not_opened|orca_failed>: <text>
-#          (exit 1); a usage error prints usage text on stderr (exit 2).
-# Contract: sessions start only with orca agent launch --agent claude --surface terminal; open
-#           --shell (orca terminal create) only for the steps that set the environment Claude
-#           starts with (G01 Step 8, G17 Step 14). open records each handle in the run file
-#           ${XDG_STATE_HOME:-$HOME/.local/state}/rt-live/<environment>.handles; send and close act
-#           only on a recorded handle; ready refuses while one is recorded (a move restarts the
-#           workspace), updates only when the installed commit differs from --head, and never
-#           changes the template's active version. setup writes <folder>.rt-env (the variables and
-#           functions the block set or changed, never PATH) and, only when the block exported a
-#           variable or --path-first is given, <folder>/.claude/settings.local.json. Files are
-#           written under a temporary name and moved into place.
-# Bounds  : seconds: idle wait 10800 per line (asked in steps of 600), ready 900, forward 120,
-#           poll 10. Test-only settings shorten them: RELEASE_TESTING_LIVE_IDLE_BOUND,
-#           RELEASE_TESTING_LIVE_READY_BOUND, RELEASE_TESTING_LIVE_FORWARD_BOUND, RELEASE_TESTING_LIVE_POLL.
+# Usage   : USAGE_LINES below; every value comes from the caller (no workspace, environment or
+#           repository name is held here, no secret is read). <block> is a local file of shell
+#           lines; <env file> and <folder> are workspace paths; --path-first is relative to the folder.
+# Output  : ready, setup and check print the update's or the block's text; open and send write the
+#           screen to --out. Then one last line, exit 0 only for LIVE ready, setup, check, idle and
+#           closed; the others are LIVE not_ready why=<update_failed|commit_differs|no_environment|
+#           server_silent>, LIVE blocked, exited or timeout, and LIVE refuse <sessions_open|
+#           not_scratch|ssh_failed|not_opened|orca_failed>: <text>. A usage error exits 2.
+# Contract: sessions start only with orca agent launch --agent claude --surface terminal; --shell
+#           (orca terminal create) only for G01 Step 8 and G17 Step 14, which set the environment
+#           Claude starts with. send and close act only on a handle open recorded in the run file
+#           below; ready refuses while it holds one and never changes the template's active version.
+# Bounds  : seconds below; test-only settings RELEASE_TESTING_LIVE_IDLE_BOUND, _READY_BOUND,
+#           _FORWARD_BOUND and _POLL shorten them.
 
 set -u -o pipefail
 
@@ -41,234 +30,200 @@ USAGE_LINES=(
     '       live-session.sh close --environment <name> --terminal <handle>'
 )
 
-IDLE_BOUND=10800 READY_BOUND=900 FORWARD_BOUND=120 POLL=10
-for pair in IDLE_BOUND:RELEASE_TESTING_LIVE_IDLE_BOUND READY_BOUND:RELEASE_TESTING_LIVE_READY_BOUND \
-    FORWARD_BOUND:RELEASE_TESTING_LIVE_FORWARD_BOUND POLL:RELEASE_TESTING_LIVE_POLL; do
-    env=${pair#*:}
-    [ -n "${!env+x}" ] || continue
-    [[ "${!env}" =~ ^[0-9]+$ ]] || usage_error "$env needs a number of seconds"
-    printf -v "${pair%%:*}" '%s' "${!env}"
+# the bounds, in seconds (the idle wait is per line, asked in steps of 600)
+IDLE_BOUND=${RELEASE_TESTING_LIVE_IDLE_BOUND:-10800} READY_BOUND=${RELEASE_TESTING_LIVE_READY_BOUND:-900}
+FORWARD_BOUND=${RELEASE_TESTING_LIVE_FORWARD_BOUND:-120} POLL=${RELEASE_TESTING_LIVE_POLL:-10}
+for b in "$IDLE_BOUND" "$READY_BOUND" "$FORWARD_BOUND" "$POLL"; do
+    [[ "$b" =~ ^[0-9]+$ ]] || usage_error "a RELEASE_TESTING_LIVE_ setting needs a number of seconds"
 done
 
-live_refuse() {
-    printf 'LIVE refuse %s: %s\n' "$1" "$2"
-    exit 1
-}
-
-# The flags: each verb names the ones it takes; --shell takes no value.
-VERB=${1:-}
-shift || true
-declare -A TAKES=([ready]="workspace environment head version" [setup]="workspace environment file source path-first"
-    [check]="workspace file source" [open]="environment folder line out shell" [send]="environment terminal line out"
-    [close]="environment terminal")
-declare -A NEEDS=([ready]="workspace environment head version" [setup]="workspace environment file"
-    [check]="workspace file" [open]="environment folder line out" [send]="environment terminal out"
+# The flags of each verb; a name ending in ? may be left out, --shell takes no value.
+declare -A TAKES=([ready]="workspace environment head version" [setup]="workspace environment file source? path-first?"
+    [check]="workspace file source?" [open]="environment folder line out shell?" [send]="environment terminal line out"
     [close]="environment terminal")
+VERB=${1:-}
 [[ "$VERB" =~ ^(ready|setup|check|open|send|close)$ ]] || usage_error "unknown verb '${VERB}'"
+shift
 declare -A F=([shell]=0)
 while [ $# -gt 0 ]; do
     name=${1#--}
-    [[ "$1" == --* && " ${TAKES[$VERB]} " == *" $name "* ]] || usage_error "$1 is not an option of $VERB"
-    if [ "$name" = shell ]; then
-        F[shell]=1
-        shift
-        continue
-    fi
+    [[ "$1" == --* && " ${TAKES[$VERB]//\?/} " == *" $name "* ]] || usage_error "$1 is not an option of $VERB"
+    [ "$name" != shell ] || { F[shell]=1 && shift && continue; }
     [ $# -ge 2 ] || usage_error "$1 needs a value"
     F[$name]=$2
     shift 2
 done
-for name in ${NEEDS[$VERB]}; do
-    [ -n "${F[$name]:-}" ] || usage_error "missing --$name"
+for name in ${TAKES[$VERB]}; do # every flag without a ? is needed; only send's --line may be empty
+    [[ "$name" == *\? || -n "${F[$name]:-}" || ("$VERB.$name" == send.line && -n "${F[line]+x}") ]] ||
+        usage_error "missing --$name"
 done
-[ "$VERB" != send ] || [ -n "${F[line]+x}" ] || usage_error "missing --line"
 [ -z "${F[head]:-}" ] || [[ "${F[head]}" =~ ^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"
 [ -z "${F[environment]:-}" ] || [[ "${F[environment]}" =~ ^[A-Za-z0-9._-]+$ ]] || usage_error "--environment needs a plain name"
 [ -z "${F[file]:-}" ] || [ -f "${F[file]}" ] || usage_error "--file names no file"
 [ -z "${F[path-first]:-}" ] || [[ "${F[path-first]}" =~ ^[A-Za-z0-9._][A-Za-z0-9._/-]*$ ]] || usage_error "--path-first needs a relative folder"
-E=${F[environment]:-}
+E=${F[environment]:-} WS=${F[workspace]:-}
 STATE=${XDG_STATE_HOME:-$HOME/.local/state}
-RUN_FILE=$STATE/rt-live/$E.handles
+RUN_FILE=$STATE/rt-live/$E.handles # the run file: the handles open made and close has not closed
 
+refuse_live() { printf 'LIVE refuse %s: %s\n' "$1" "$2" && exit 1; }
+not_ready() { printf 'LIVE not_ready why=%s workspace=%s %s\n' "$1" "$WS" "$2" && exit 1; }
 has_handle() { [ -f "$RUN_FILE" ] && grep -qxF -- "$1" "$RUN_FILE"; }
-
-# on_ws: stdin, as one bash script, run on the workspace; the block reads no stdin of its own.
-on_ws() { coder ssh --wait yes "${F[workspace]}" -- bash -s; }
-
-installed() {
-    coder ssh --wait yes "${F[workspace]}" -- "sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance" \
-        </dev/null 2>/dev/null | tr -d '[:space:]'
-}
-
-not_ready() {
-    printf 'LIVE not_ready why=%s workspace=%s %s\n' "$1" "${F[workspace]}" "$2"
-    exit 1
+field() { jq -r "$1 // empty" <<<"$2" 2>/dev/null; } # field <jq path> <json>: one value, or nothing
+# run_block <first line> <last lines>: run on the workspace, as one bash script, the first line,
+# the env file, the block and the last lines (which print a marker line); print the output and
+# keep the marker in LAST. The block is wrapped so that it reads no stdin of its own.
+run_block() {
+    local out
+    out=$({
+        printf '%s\n' "$1"
+        [ -z "${F[source]:-}" ] || printf '. %q\n' "${F[source]}"
+        cat "${F[file]}"
+        printf '\n%s\n' "$2"
+    } | coder ssh --wait yes "$WS" -- bash -s 2>&1)
+    LAST=${out##*$'\n'}
+    out=${out%"$LAST"} && out=${out%$'\n'} && out=${out%$'\n'} # the marker is printed after a newline
+    [ -z "$out" ] || printf '%s\n' "$out"
 }
+installed() { coder ssh --wait yes "$WS" -- "sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance" </dev/null 2>/dev/null | tr -d '[:space:]'; }
 
 cmd_ready() {
-    local got began port re log
-    [ ! -s "$RUN_FILE" ] || live_refuse sessions_open "close every session in $RUN_FILE first: moving the workspace ends them"
+    local got began port re
+    [ ! -s "$RUN_FILE" ] || refuse_live sessions_open "close every session in $RUN_FILE first: moving the workspace ends them"
     got=$(installed)
     if [ "$got" != "${F[head]}" ]; then
-        coder update "${F[workspace]}" --template-version "${F[version]}" -y </dev/null 2>&1 ||
-            not_ready update_failed "version=${F[version]}"
+        coder update "$WS" --template-version "${F[version]}" -y </dev/null 2>&1 || not_ready update_failed "version=${F[version]}"
         began=$SECONDS
         until got=$(installed) && [ "$got" = "${F[head]}" ]; do
             ((SECONDS - began < READY_BOUND)) || not_ready commit_differs "installed=${got:-unreadable} head=${F[head]}"
             sleep "$POLL"
         done
     fi
-    port=$(orca environment list --json 2>/dev/null | jq -r --arg n "$E" \
-        '.result.environments[]? | select(.name == $n) | .endpoints[]?.endpoint' 2>/dev/null |
-        sed -n 's|^ws://127\.0\.0\.1:\([0-9][0-9]*\)$|\1|p' | head -n 1)
+    port=$(orca environment list --json 2>/dev/null | jq -r --arg n "$E" '.result.environments[]? | select(.name == $n)
+        | .endpoints[]?.endpoint | capture("^ws://127[.]0[.]0[.]1:(?<p>[0-9]+)$").p' 2>/dev/null | head -n 1)
     [ -n "$port" ] || not_ready no_environment "environment=$E"
     if ! orca worktree list --environment "$E" --json >/dev/null 2>&1; then
-        re=$(printf '%s' "coder port-forward ${F[workspace]} --tcp $port:6768" | sed 's/[][\.*^$+?(){}|]/\\&/g')
-        pkill -fx -- "$re" || true
-        log=$STATE/rt-forward/$E.log
-        mkdir -p "${log%/*}"
-        setsid nohup coder port-forward "${F[workspace]}" --tcp "$port:6768" >>"$log" 2>&1 </dev/null &
+        re=$(printf '%s' "coder port-forward $WS --tcp $port:6768" | sed 's/[][\.*^$+?(){}|]/\\&/g')
+        pkill -fx -- "$re"
+        mkdir -p "$STATE/rt-forward"
+        setsid nohup coder port-forward "$WS" --tcp "$port:6768" >>"$STATE/rt-forward/$E.log" 2>&1 </dev/null &
         began=$SECONDS
         until orca worktree list --environment "$E" --json >/dev/null 2>&1; do
             ((SECONDS - began < FORWARD_BOUND)) || not_ready server_silent "port=$port"
             sleep "$POLL"
         done
     fi
-    printf 'LIVE ready workspace=%s head=%s version=%s\n' "${F[workspace]}" "$got" "${F[version]}"
+    printf 'LIVE ready workspace=%s head=%s version=%s\n' "$WS" "$got" "${F[version]}"
 }
 
-cmd_setup() {
-    local out last
-    out=$({
-        printf '{\nset +e\ndeclare -A __rt_v0=() __rt_f0=()\n'
-        printf 'for __rt_n in $(compgen -v); do __rt_v0[$__rt_n]=$(declare -p "$__rt_n" 2>/dev/null); done\n'
-        printf 'for __rt_n in $(compgen -A function); do __rt_f0[$__rt_n]=$(declare -f "$__rt_n"); done\n'
-        [ -z "${F[source]:-}" ] || printf '. %q\n' "${F[source]}"
-        cat "${F[file]}"
-        printf '\n__rt_pf=%q\n' "${F[path-first]:-}"
-        cat <<'SAVE'
-set +eu
-IFS=$' \t\n'
-__rt_dir=$(pwd -P)
+# The save step of setup, run on the workspace after the block: the folder is where the block
+# ended; <folder>.rt-env gets every variable and function that differs from the snapshot taken
+# before the block (never PATH), and <folder>/.claude/settings.local.json is written only when
+# the block exported a variable or --path-first is given (env: the exported values, PATH).
+read -r -d '' SAVE <<'EOF'
+set +eu; IFS=$' \t\n'; __rt_dir=$(pwd -P)
 case "$__rt_dir" in /tmp/?*) ;; *) printf '\n__RT_NOT_SCRATCH %s\n' "$__rt_dir"; exit 0 ;; esac
-__rt_env=$__rt_dir.rt-env __rt_json='{}' __rt_x=0
-: >"$__rt_env.tmp"
+__rt_env=$__rt_dir.rt-env __rt_json='{}' __rt_x=0 && : >"$__rt_env.tmp"
 for __rt_n in $(compgen -v); do
     case $__rt_n in __rt_* | BASH* | FUNCNAME | PIPESTATUS | _ | SECONDS | RANDOM | SRANDOM | LINENO | OLDPWD | PWD | PATH | SHLVL | EPOCH* | HISTCMD | COLUMNS | LINES | DIRSTACK | GROUPS | PPID) continue ;; esac
-    __rt_d=$(declare -p "$__rt_n" 2>/dev/null) || continue
-    [ "${__rt_v0[$__rt_n]-}" != "$__rt_d" ] || continue
+    __rt_d=$(declare -p "$__rt_n" 2>/dev/null) && [ "${__rt_v0[$__rt_n]-}" != "$__rt_d" ] || continue
     printf '%s\n' "$__rt_d" >>"$__rt_env.tmp"
     __rt_fl=${__rt_d#declare -}
     case ${__rt_fl%% *} in *x*) __rt_json=$(jq -c --arg k "$__rt_n" --arg v "${!__rt_n}" '.[$k] = $v' <<<"$__rt_json") && __rt_x=1 ;; esac
 done
 for __rt_n in $(compgen -A function); do
-    case $__rt_n in __rt_*) continue ;; esac
     __rt_d=$(declare -f "$__rt_n")
-    [ "${__rt_f0[$__rt_n]-}" = "$__rt_d" ] || printf '%s\n' "$__rt_d" >>"$__rt_env.tmp"
+    [[ $__rt_n == __rt_* || "${__rt_f0[$__rt_n]-}" == "$__rt_d" ]] || printf '%s\n' "$__rt_d" >>"$__rt_env.tmp"
 done
 mv "$__rt_env.tmp" "$__rt_env"
 if [ "$__rt_x" = 1 ] || [ -n "$__rt_pf" ]; then
     [ -z "$__rt_pf" ] || __rt_json=$(jq -c --arg v "$__rt_dir/$__rt_pf:$PATH" '.PATH = $v' <<<"$__rt_json")
-    mkdir -p "$__rt_dir/.claude" && jq '{env: .}' <<<"$__rt_json" >"$__rt_dir/.claude/settings.local.json.tmp" &&
-        mv "$__rt_dir/.claude/settings.local.json.tmp" "$__rt_dir/.claude/settings.local.json"
+    __rt_s=$__rt_dir/.claude/settings.local.json
+    mkdir -p "${__rt_s%/*}" && jq '{env: .}' <<<"$__rt_json" >"$__rt_s.tmp" && mv "$__rt_s.tmp" "$__rt_s"
 fi
 printf '\n__RT_SAVED %s\n' "$__rt_dir"
-SAVE
-        printf '} </dev/null\n'
-    } | on_ws 2>&1)
-    last=${out##*$'\n'}
-    printf '%s\n' "${out%$'\n'*}"
-    case "$last" in
-    "__RT_NOT_SCRATCH "*) live_refuse not_scratch "the block ends in ${last#* }, which is not a folder under /tmp/" ;;
+EOF
+
+cmd_setup() {
+    local snap='declare -A __rt_v0=() __rt_f0=()
+for __rt_n in $(compgen -v); do __rt_v0[$__rt_n]=$(declare -p "$__rt_n" 2>/dev/null); done
+for __rt_n in $(compgen -A function); do __rt_f0[$__rt_n]=$(declare -f "$__rt_n"); done
+{' dir
+    run_block "$snap" "__rt_pf=$(printf '%q' "${F[path-first]:-}")"$'\n'"$SAVE"$'\n} </dev/null'
+    dir=${LAST#* }
+    case "$LAST" in
+    "__RT_NOT_SCRATCH "*) refuse_live not_scratch "the block ends in $dir, which is not a folder under /tmp/" ;;
     "__RT_SAVED "/tmp/?*) ;;
-    *) live_refuse setup_failed "the block ended before its save step" ;;
+    *) refuse_live ssh_failed "the setup block did not reach its save step on $WS: $(clip "$LAST")" ;;
     esac
-    orca repo add --path "${last#* }" --kind folder --environment "$E" --json >/dev/null 2>&1 ||
-        live_refuse orca_failed "orca repo add failed for ${last#* }"
-    printf 'LIVE setup folder=%s env=%s.rt-env\n' "${last#* }" "${last#* }"
+    orca repo add --path "$dir" --kind folder --environment "$E" --json >/dev/null 2>&1 ||
+        refuse_live orca_failed "orca repo add failed for $dir"
+    printf 'LIVE setup folder=%s env=%s.rt-env\n' "$dir" "$dir"
 }
 
-cmd_check() {
-    local rc
-    {
-        printf '{\n'
-        [ -z "${F[source]:-}" ] || printf '. %q\n' "${F[source]}"
-        cat "${F[file]}"
-        printf '\n} </dev/null\n'
-    } | on_ws 2>&1
-    rc=$?
-    printf 'LIVE check exit=%s\n' "$rc"
+cmd_check() { # the block runs in a subshell, so an exit in it still reaches the marker
+    run_block "(" ') </dev/null
+printf "\n__RT_RAN %s\n" "$?"'
+    [[ "$LAST" =~ ^__RT_RAN\ ([0-9]+)$ ]] || refuse_live ssh_failed "the check block did not run on $WS: $(clip "$LAST")"
+    printf 'LIVE check exit=%s\n' "${BASH_REMATCH[1]}"
 }
 
-# wait_and_read <handle>: wait until the session is idle, blocked, gone or the bound passes,
-# then save its screen to --out; prints the last line, exit 0 only for idle.
+# wait_and_read <handle>: wait until the session is idle, blocked, gone or past the bound, save
+# its screen to --out, print the last line; exit 0 only for idle.
 wait_and_read() {
-    local h=$1 w began st blocked tmp
-    began=$SECONDS
+    local h=$1 w code began=$SECONDS st tmp="${F[out]}.tmp.$$" how=blocked reason=""
     while :; do
-        w=$(orca terminal wait --terminal "$h" --for tui-idle --timeout-ms 600000 --environment "$E" --json 2>/dev/null)
-        [ "$(jq -r '.error.code // empty' <<<"$w" 2>/dev/null)" = timeout ] || break
-        ((SECONDS - began < IDLE_BOUND)) || break
+        w=$(orca terminal wait --terminal "$h" --for tui-idle --timeout-ms 600000 --environment "$E" --json 2>&1)
+        code=$(field .error.code "$w")
+        [ "$code" = timeout ] && ((SECONDS - began < IDLE_BOUND)) || break
     done
     mkdir -p "$(dirname -- "${F[out]}")"
-    tmp="${F[out]}.tmp.$$"
-    orca terminal read --terminal "$h" --screen --environment "$E" >"$tmp" 2>&1
+    orca terminal read --terminal "$h" --screen --environment "$E" >"$tmp" 2>&1 && st=$(sed -n 's/^status: //p' "$tmp" | head -n 1)
     mv "$tmp" "${F[out]}"
-    st=$(sed -n 's/^status: //p' "${F[out]}" | head -n 1)
-    blocked=$(jq -r '.result.wait.blockedReason // empty' <<<"$w" 2>/dev/null)
-    if [ "$(jq -r '.error.code // empty' <<<"$w" 2>/dev/null)" = timeout ]; then
-        printf 'LIVE timeout terminal=%s screen=%s\n' "$h" "${F[out]}"
-    elif [ -n "$blocked" ]; then
-        printf 'LIVE blocked terminal=%s reason=%s screen=%s\n' "$h" "$blocked" "${F[out]}"
-    elif [ "$st" != running ]; then
-        printf 'LIVE exited terminal=%s screen=%s\n' "$h" "${F[out]}"
-    elif [ "$(jq -r '.result.wait.satisfied // false' <<<"$w" 2>/dev/null)" = true ]; then
-        printf 'LIVE idle terminal=%s screen=%s\n' "$h" "${F[out]}"
-        return 0
-    else
-        printf 'LIVE blocked terminal=%s reason=%s screen=%s\n' "$h" "$(jq -r '.error.code // "unknown"' <<<"$w" 2>/dev/null)" "${F[out]}"
-    fi
-    return 1
+    st=${st:-$(field .result.wait.status "$w")}
+    if [ "$code" = timeout ]; then how=timeout
+    elif [ -n "$(field .result.wait.blockedReason "$w")" ]; then reason=$(field .result.wait.blockedReason "$w")
+    elif [ -n "$st" ] && [ "$st" != running ]; then how=exited
+    elif [ "$(field .result.wait.satisfied "$w")" = true ]; then how=idle
+    else reason=${code:-no_answer}; fi # the server did not answer: never read as exited
+    printf 'LIVE %s terminal=%s%s screen=%s\n' "$how" "$h" "${reason:+ reason=$reason}" "${F[out]}"
+    [ "$how" = idle ]
 }
 
 cmd_open() {
-    local out h
-    if [ "${F[shell]}" = 1 ]; then
-        out=$(orca terminal create --worktree "path:${F[folder]}" --command "${F[line]}" --environment "$E" --json 2>&1)
-        h=$(jq -r '.result.terminal.handle // empty' <<<"$out" 2>/dev/null)
+    local out h=""
+    if [ "${F[shell]}" = 1 ]; then # G01 Step 8 and G17 Step 14 only
+        out=$(orca terminal create --worktree "path:${F[folder]}" --command "${F[line]}" --environment "$E" --json 2>&1) &&
+            h=$(field .result.terminal.handle "$out")
     else
         out=$(orca agent launch --agent claude --worktree "path:${F[folder]}" --surface terminal \
             --prompt "${F[line]}" --environment "$E" --json 2>&1)
-        h=$(jq -r '.result.outcome.handle // empty' <<<"$out" 2>/dev/null)
+        h=$(field .result.outcome.handle "$out")
     fi
-    [ -n "$h" ] || live_refuse orca_failed "no terminal handle: $(clip "$out")"
-    mkdir -p "${RUN_FILE%/*}"
-    printf '%s\n' "$h" >>"$RUN_FILE"
+    [ -n "$h" ] || refuse_live orca_failed "no terminal handle: $(clip "$out")"
+    mkdir -p "${RUN_FILE%/*}" && printf '%s\n' "$h" >>"$RUN_FILE"
     wait_and_read "$h"
 }
 
 cmd_send() {
     local h=${F[terminal]} out="" t=(--terminal "${F[terminal]}" --environment "$E" --json)
-    has_handle "$h" || live_refuse not_opened "$h is not a session this run opened"
+    has_handle "$h" || refuse_live not_opened "$h is not a session this run opened"
     if [ -z "${F[line]}" ]; then # an empty line is a bare Enter (a first-run screen)
         out=$(orca terminal send "${t[@]}" --enter 2>&1)
-    else
-        out=$(orca terminal send "${t[@]}" --text "${F[line]}" --enter --wait-submit 20 2>&1) || {
-            # a first-run or trust menu refuses text and Enter together: send them one after the other
-            [ "$(jq -r '.error.code // empty' <<<"$out" 2>/dev/null)" = agent_prompt_blocked ] &&
+    else # a first-run or trust menu refuses text and Enter together: then send them one at a time
+        out=$(orca terminal send "${t[@]}" --text "${F[line]}" --enter --wait-submit 20 2>&1) ||
+            { [ "$(field .error.code "$out")" = agent_prompt_blocked ] &&
                 orca terminal send "${t[@]}" --text "${F[line]}" >/dev/null 2>&1 &&
-                orca terminal send "${t[@]}" --enter >/dev/null 2>&1
-        }
-    fi || live_refuse orca_failed "orca terminal send failed for $h: $(clip "$out")"
+                orca terminal send "${t[@]}" --enter >/dev/null 2>&1; }
+    fi || refuse_live orca_failed "orca terminal send failed for $h: $(clip "$out")"
     wait_and_read "$h"
 }
 
 cmd_close() {
     local h=${F[terminal]}
-    has_handle "$h" || live_refuse not_opened "$h is not a session this run opened"
+    has_handle "$h" || refuse_live not_opened "$h is not a session this run opened"
     if ! orca terminal close --terminal "$h" --environment "$E" --json >/dev/null 2>&1 &&
         orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | grep -qx 'status: running'; then
-        live_refuse orca_failed "orca terminal close failed and $h still runs"
+        refuse_live orca_failed "orca terminal close failed and $h still runs"
     fi
     grep -vxF -- "$h" "$RUN_FILE" >"$RUN_FILE.tmp.$$"
     mv "$RUN_FILE.tmp.$$" "$RUN_FILE"
diff --git a/dev/fd/63 b/tests/skills/test_release_testing_live_session.py
index 000000000..7c200170f 100644
--- a/dev/fd/63
+++ b/tests/skills/test_release_testing_live_session.py
@@ -40,6 +40,7 @@ FAKE_CODER = r"""#!/bin/bash
 printf 'coder %s\n' "$*" >>"$FAKE_LOG"
 case "$1" in
 ssh)
+    [ -z "${FAKE_SSH_DOWN:-}" ] || { echo "error: workspace not reachable" >&2; exit 255; }
     while [ "$1" != -- ]; do shift; done
     shift
     cmd="$*"
@@ -228,6 +229,20 @@ def test_setup_refuses_a_folder_outside_tmp(live: Live) -> None:
     assert live.calls("orca") == []
 
 
+def test_check_reports_the_block_exit_and_refuses_when_the_block_never_ran(
+    live: Live,
+) -> None:
+    block = live.tmp / "check.sh"
+    block.write_text("echo checked\nexit 3\n", encoding="utf-8")
+    args = ["check", "--workspace", WS, "--file", str(block)]
+    res = live.run(*args)
+    assert res.returncode == 0, res.stdout
+    assert res.stdout.splitlines()[-2:] == ["checked", "LIVE check exit=3"]
+    res = live.run(*args, FAKE_SSH_DOWN="1")  # coder ssh fails before any bash runs
+    assert res.returncode == 1
+    assert last(res).startswith("LIVE refuse ssh_failed: ")
+
+
 def test_open_launches_a_terminal_session_and_saves_the_screen(live: Live) -> None:
     out = live.tmp / "screens" / "g01.txt"
     args = ["--environment", "rt-env", "--folder", "/tmp/rt-x", "--line", "/sc:help"]

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:200 anchor="a failed or refused verb exits non-zero" chk=y,n,n,n family=exit-status fix=end the remote script with a marker printed after the block, for example run the block in a subshell and then print __RT_RAN with its exit code, take exit=<n> from that marker, and when the marker is missing (the bash never ran) print a LIVE line and exit non-zero first=A1 origin=new: `check` always exits 0, even when `coder ssh` never reached the workspace. With a fake `coder` whose ssh exits 1 without running anything, the script printed `LIVE check exit=1` and returned rc=0, which is the same line a block that exits 1 produces. A caller therefore cannot tell a failed check from a block result. The design gives exit 0 only "when the bash ran" (.dev/issues/1479/design.md:49).
F1.2 sev=blocking trigger=B1 ac=T4.AC4 at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:278 anchor="The script is about 200 lines" chk=y,n,n,n family=size fix=bring the script to about 200 lines, for example by folding the repeated jq error-code reads into one helper and shortening the header, or have the AC target revised by the plan owner first=A1 origin=new: `wc -l` gives 278 lines, about 40 percent over the "about 200 lines" of the AC and of design section 4.1 (.dev/issues/1479/design.md:58). t4-size.md records the count and the reason, but the count does not meet the target.
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:8 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:8 chk=n,y,n,n family=header-accuracy fix=say that open and send print only their LIVE line and write the screen to the --out file first=A1 origin=new: Header line 8 says the output is "the block's, the update's or the screen's text, then one last line". In fact open and send write the screen only to the --out file (lines 213-216) and print just the LIVE line on stdout, which the fake-orca runs confirmed.

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:166 (exit-status probe hit)
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:233 lines (size probe)
src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:7-8 (header probe hit)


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
