87bb72031a5d1894c61062004fb693a0eeabbce2
Review one task for spec compliance.

Task brief: 
## Task 2: Add the decision log, the facts it records and its rotation

Depends on: Task 1

In `src/superclaude/hooks/scripts/worker-stop-guard.sh`, after the filters of Task 1, append one JSON object per handled Stop to `$HOME/.claude/state/worker-stop/decisions.jsonl`. Create the folder with mode 0700 and the file with mode 0600 only at this point. Refuse, and still exit 0 with no write, when the folder or the log file is a symbolic link. A failed write is ignored.

Row, built with `jq -n --arg ...` as one line: `version` (the number 1), `time` (UTC, ISO-8601), `session_id` and `payload_session_id` (the payload value when it matches `^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$`, else null), `task_id` and `dispatch_id` (null), `mode`, `mode_source`, `mode_file_mtime` (epoch seconds from `stat -c %Y`, null when the file or `stat` is missing), `signals` with `identity`, `settled`, `fenced`, `pending_ask` and `interrupt` all the string `unknown`, `decision` the string `allow`, `reason_code`, `blocks` (null), `elapsed_ms` (integer from `EPOCHREALTIME`, null when unset), `orca_exit` and `ask_message_id` (null), `env_session_id` (the variable `CLAUDE_CODE_SESSION_ID` under the same pattern, else null). The facts later work packages need (design report line 247): `hook_event_name` (the payload string when it is at most 32 characters of letters, else null), `payload_keys` (the sorted top-level field names of the payload, each matching `^[A-Za-z0-9_]{1,64}$`, at most 64), `orca_on_path` (`yes` or `no`, from `command -v orca`; the script never runs `orca`), `env_orca` and `env_claude_code` (the sorted names of exported variables starting `ORCA_` and `CLAUDE_CODE_`, same name pattern, at most 64 each; names only, never values; from the shell builtin `compgen -e`).

`reason_code` is `ok`; `payload_malformed` when `jq` cannot parse the payload or `stop_hook_active` is missing or not a boolean; `mode_invalid` when Task 1 reported it (it takes precedence over `ok`); `jq_missing` when `jq` is absent. With `jq` absent the row is built with `printf` from fixed strings only: `version`, `time`, `mode`, `mode_source`, `decision`, `reason_code` and `orca_on_path`.

Rotation: before the append, when the log is at least 1048576 bytes (`stat -c %s`), move it to `decisions.jsonl.1` with `mv -f`, which replaces an older prior file, so at most one prior file exists.

Acceptance criteria (ids added by the orchestrator):
T2.AC1: With a handle, mode `log` and a valid payload (`session_id`, `transcript_path`, `stop_hook_active` false, `hook_event_name` `Stop`), one run appends exactly one line that parses as JSON with every field named above; `decision` is `allow`, all five signals are `unknown`, `payload_keys` equals the payload's field names, and stdout is empty with exit 0.
T2.AC2: No payload value other than `session_id` and `hook_event_name`, and no environment variable value other than the validated `CLAUDE_CODE_SESSION_ID` value in `env_session_id` (B3), appears anywhere in the log: a test run with `transcript_path` set to a marker string and `ORCA_AGENT_HOOK_TOKEN` set to a marker string finds neither marker in the log.
T2.AC3: Mode `enforce` (variable) with a would-be worker stop still prints nothing and exits 0.
T2.AC4: A log of 1048576 bytes or more is moved to `decisions.jsonl.1` and the new `decisions.jsonl` holds one row; a symbolic-linked log file or folder causes no write and exit 0.
T2.AC5: The script text holds no call of `orca` other than `command -v orca`, and the text `launch-level` is still absent.

Global constraints: 
- Scope is work package W1 of `.dev/issues/950/worker-design/design-report.md` (row W1, line 247; components K1, K2, K3 and K10; installer and test changes of section 7.1). Seven files change: the new `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, and the new `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_registration.py`. No other file is edited, staged, committed or pushed. Nothing under `.claude/` is staged: `make sync-dev` writes there, and that folder is ignored by git.
- Out of scope, named by the owner: W0 (fixtures), W2 (identity, K4 and K5), W3 (delivery, K6 and exceptions E5 to E7), W4 (state store, cap, block causes, emitter, K8, K9, K11, and the `cap_reached` row writer), W8 (the sweep read), W10 (direct send), the StopFailure retry hook, and the allow row E9 of owner answer 5. Also out of scope: `plugins/superclaude/hooks/`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/hooks/scripts/launch-level-guard.sh`, which stay byte for byte unchanged.
- Log-only means: the script writes nothing to stdout, exits 0 on every path, makes no Orca call and sends no Orca message (it may only test whether `orca` is on `PATH` with `command -v`, never run it), and never blocks, even when the resolved mode is `enforce`. The mode is resolved and logged only. A mode file holding `off` beats an environment value `enforce` (owner answer 6; `merged-requirements.md:394`). Only the owner flips to `enforce` (answer 1).
- The only writes the script makes are under `~/.claude/state/worker-stop/`: `decisions.jsonl` and one rotated prior file. It never writes the mode file and never touches `~/.claude/state/launch-level/`. A Stop with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true, with an `agent_id`, or with mode `off` writes nothing, and the state folder is not created.
- The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, with one exception (B3): the validated value of `CLAUDE_CODE_SESSION_ID` in `env_session_id`; and no transcript text, token or report content (requirements line 243).
- Differences from the design report, stated so the owner can reject them. First, the coordinator's brief says the hook "logs would-block decisions"; W1 has no identity or delivery resolver (K4 to K8 belong to W2, W3 and W4), so it cannot decide a would-block: every W1 row has decision `allow` and the five signals `unknown`, and the `would-block` value of the `decision` field first appears with W4. Second, there is no dispatch ID in W1, so the per-event-key rule of design section 5 is not built: one row is written per handled Stop. Third, the closed reason codes of design section 4.2 have no code for a missing `jq`; W1 adds `jq_missing`. Fourth, the design names no file for the rotated prior log; W1 uses `decisions.jsonl.1`. Fifth, the handle test runs before the mode test and the mode test before the payload test (the design lists the payload tests first); the observable result is the same, and the common non-worker Stop spends no process start.
- Open points for the owner, not decided here: whether the new hook belongs in the checked-in subset mirror `plugins/superclaude/hooks/` (the design's file list does not name it; which check, if any, requires it is UNVERIFIED); and whether a per-eval HOME can inherit `ORCA_TERMINAL_HANDLE`: `deploy_hooks_to` installs the hook into every eval HOME and `src/superclaude/cli/eval` has no `ORCA_` reference, so an eval started from an Orca terminal would log into its own eval HOME (design report line 210 says eval HOMEs are unaffected; UNVERIFIED).
- Run Python through `uv run`. Do not run the verify-sync tests under xdist (`tests/cli/test_verify_sync_hooks.py:1-30`). The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: 87bb72031a5d1894c61062004fb693a0eeabbce2
Diff against the start snapshot: 
diff --git a/src/superclaude/hooks/scripts/worker-stop-guard.sh b/src/superclaude/hooks/scripts/worker-stop-guard.sh
old mode 100644
new mode 100755
index 19ef83e6d..0e9feb90f
--- a/src/superclaude/hooks/scripts/worker-stop-guard.sh
+++ b/src/superclaude/hooks/scripts/worker-stop-guard.sh
@@ -117,5 +117,115 @@ if [ "$WSG_HAVE_JQ" = 1 ]; then
     fi
 fi
 
-# Task 2 adds the decision log here. Until then the script writes nothing.
+# 5. Facts for the row. Names only: payload field names and the names of ORCA_* and
+#    CLAUDE_CODE_* variables, never their values. The one value taken from the
+#    environment is CLAUDE_CODE_SESSION_ID, and only when it matches the id pattern.
+WSG_ID_RE='^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$'
+printf -v WSG_NOW '%(%Y-%m-%dT%H:%M:%SZ)T' -1
+
+WSG_ELAPSED=null
+if [[ $WSG_T0 =~ ^[0-9]+\.[0-9]+$ && ${EPOCHREALTIME:-} =~ ^[0-9]+\.[0-9]+$ ]]; then
+    WSG_T1=${EPOCHREALTIME/./}
+    WSG_T0I=${WSG_T0/./}
+    WSG_ELAPSED=$(((WSG_T1 - WSG_T0I) / 1000))
+    [ "$WSG_ELAPSED" -ge 0 ] || WSG_ELAPSED=null
+fi
+
+WSG_MTIME=null
+if [ "$WSG_FILE_STATE" = ok ]; then
+    WSG_MTIME_RAW=$(stat -c %Y "$WSG_MODE_FILE" 2>/dev/null) || WSG_MTIME_RAW=
+    [[ $WSG_MTIME_RAW =~ ^[0-9]+$ ]] && WSG_MTIME=$WSG_MTIME_RAW
+fi
+
+WSG_ORCA_ON_PATH=no
+command -v orca >/dev/null 2>&1 && WSG_ORCA_ON_PATH=yes
+
+WSG_ESID=
+if [[ ${CLAUDE_CODE_SESSION_ID:-} =~ $WSG_ID_RE ]]; then
+    WSG_ESID=$CLAUDE_CODE_SESSION_ID
+fi
+
+# Names of exported variables with a prefix, sorted, at most 64, as a JSON array.
+wsg_env_names() {
+    local n names=()
+    while IFS= read -r n; do
+        case $n in
+        "$1"*)
+            [[ $n =~ ^[A-Za-z0-9_]{1,64}$ ]] && names+=("$n")
+            ;;
+        esac
+    done < <(compgen -e)
+    jq -nc '$ARGS.positional | sort | .[0:64]' --args ${names[@]+"${names[@]}"}
+}
+
+# 6. The decision log: one JSON line per handled Stop, appended under the state
+#    folder. Every write is guarded; a failure is ignored and the stop is allowed.
+wsg_append() {
+    local row=$1 dir=$WSG_STATE_DIR log size
+    [ -n "$row" ] || return 0
+    [ ! -L "$dir" ] || return 0
+    mkdir -p "$dir" || return 0
+    [ -d "$dir" ] && [ ! -L "$dir" ] || return 0
+    log="$dir/decisions.jsonl"
+    [ ! -L "$log" ] || return 0
+    if [ -e "$log" ]; then
+        [ -f "$log" ] || return 0
+        size=$(stat -c %s "$log" 2>/dev/null) || size=
+        if [[ $size =~ ^[0-9]+$ ]] && [ "$size" -ge 1048576 ]; then
+            mv -f -- "$log" "$log.1" || return 0
+        fi
+    fi
+    printf '%s\n' "$row" >>"$log" || true
+}
+
+if [ "$WSG_HAVE_JQ" = 0 ]; then
+    WSG_ROW=$(printf '{"version":1,"time":"%s","mode":"%s","mode_source":"%s","decision":"allow","reason_code":"jq_missing","orca_on_path":"%s"}' \
+        "$WSG_NOW" "$WSG_MODE" "$WSG_MODE_SOURCE" "$WSG_ORCA_ON_PATH")
+else
+    WSG_FACTS='{"sid":null,"hev":null,"keys":[]}'
+    WSG_REASON=ok
+    if [ "$WSG_PAYLOAD_OK" = 1 ]; then
+        # jq's $ also matches before a trailing newline, so the patterns end in \z.
+        WSG_FACTS=$(printf '%s' "$WSG_INPUT" | jq -c --arg re "${WSG_ID_RE%\$}\\z" '{
+            sid: (.session_id | if type == "string" and test($re) then . else null end),
+            hev: (.hook_event_name | if type == "string" and test("^[A-Za-z]{1,32}\\z") then . else null end),
+            keys: ([keys[] | select(test("^[A-Za-z0-9_]{1,64}\\z"))] | .[0:64])
+        }') || WSG_FACTS='{"sid":null,"hev":null,"keys":[]}'
+    fi
+    if [ "$WSG_PAYLOAD_OK" != 1 ] || [ "$WSG_STOP_ACTIVE" != false ]; then
+        WSG_REASON=payload_malformed
+    elif [ -n "$WSG_MODE_REASON" ]; then
+        WSG_REASON=$WSG_MODE_REASON
+    fi
+    WSG_ROW=$(jq -nc \
+        --arg time "$WSG_NOW" --arg mode "$WSG_MODE" --arg msrc "$WSG_MODE_SOURCE" \
+        --argjson mtime "$WSG_MTIME" --arg reason "$WSG_REASON" --argjson facts "$WSG_FACTS" \
+        --argjson elapsed "$WSG_ELAPSED" --arg esid "$WSG_ESID" --arg orca "$WSG_ORCA_ON_PATH" \
+        --argjson eo "$(wsg_env_names ORCA_)" --argjson ec "$(wsg_env_names CLAUDE_CODE_)" '{
+            version: 1,
+            time: $time,
+            session_id: $facts.sid,
+            payload_session_id: $facts.sid,
+            task_id: null,
+            dispatch_id: null,
+            mode: $mode,
+            mode_source: $msrc,
+            mode_file_mtime: $mtime,
+            signals: {identity: "unknown", settled: "unknown", fenced: "unknown",
+                      pending_ask: "unknown", interrupt: "unknown"},
+            decision: "allow",
+            reason_code: $reason,
+            blocks: null,
+            elapsed_ms: $elapsed,
+            orca_exit: null,
+            ask_message_id: null,
+            env_session_id: (if $esid == "" then null else $esid end),
+            hook_event_name: $facts.hev,
+            payload_keys: $facts.keys,
+            orca_on_path: $orca,
+            env_orca: $eo,
+            env_claude_code: $ec
+        }') || WSG_ROW=
+fi
+wsg_append "$WSG_ROW"
 exit 0

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:18:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: none (the script has no callers until Task 3; shell is not indexed). Run evidence of the acceptance runs, including the new section 10 for a trailing newline in an id, a key and an event name, is in .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-051229/artifacts/t2-run.log (the reviewer may read it). Saved-probe re-check hit locations (the family jq-regex-trailing-newline, re-run after the fix): worker-stop-guard.sh lines 190-192, the three jq test() calls, now ending in \z.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/hooks/scripts/worker-stop-guard.sh b/src/superclaude/hooks/scripts/worker-stop-guard.sh
old mode 100644
new mode 100755
index d94abbfaa..0e9feb90f
--- a/src/superclaude/hooks/scripts/worker-stop-guard.sh
+++ b/src/superclaude/hooks/scripts/worker-stop-guard.sh
@@ -185,10 +185,11 @@ else
     WSG_FACTS='{"sid":null,"hev":null,"keys":[]}'
     WSG_REASON=ok
     if [ "$WSG_PAYLOAD_OK" = 1 ]; then
-        WSG_FACTS=$(printf '%s' "$WSG_INPUT" | jq -c --arg re "$WSG_ID_RE" '{
+        # jq's $ also matches before a trailing newline, so the patterns end in \z.
+        WSG_FACTS=$(printf '%s' "$WSG_INPUT" | jq -c --arg re "${WSG_ID_RE%\$}\\z" '{
             sid: (.session_id | if type == "string" and test($re) then . else null end),
-            hev: (.hook_event_name | if type == "string" and test("^[A-Za-z]{1,32}$") then . else null end),
-            keys: ([keys[] | select(test("^[A-Za-z0-9_]{1,64}$"))] | .[0:64])
+            hev: (.hook_event_name | if type == "string" and test("^[A-Za-z]{1,32}\\z") then . else null end),
+            keys: ([keys[] | select(test("^[A-Za-z0-9_]{1,64}\\z"))] | .[0:64])
         }') || WSG_FACTS='{"sid":null,"hev":null,"keys":[]}'
     fi
     if [ "$WSG_PAYLOAD_OK" != 1 ] || [ "$WSG_STOP_ACTIVE" != false ]; then


Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=T2.AC1 at=src/superclaude/hooks/scripts/worker-stop-guard.sh:191 anchor="each matching `^[A-Za-z0-9_]{1,64}$`" chk=amiss:n,false:n,harm:n,constraint:y family=jq-regex-trailing-newline fix=use \\z instead of $ in the jq test() calls at lines 189-191 covers="payload_keys (the sorted top-level field names of the payload, each matching `^[A-Za-z0-9_]{1,64}$`, at most 64)" first=A1 origin=late: jq's $ also matches before a trailing newline, so a payload key such as "t\n" (or a session_id "abc\n") passes the stated pattern and is logged. Orchestrator confirmed with jq 1.7: "abc\n"|test("^[a-z]+$") is true.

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
