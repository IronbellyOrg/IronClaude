8803e18db63e490f0bf6ba9c2db793918725fbc5
Review one task for spec compliance.

Task brief: ## Task 24: Write the hook script and its tests

Depends on: Task 7

Create `src/superclaude/hooks/scripts/ask-format-check.sh` with file mode 755, following `src/superclaude/hooks/scripts/worker-stop-guard.sh` (read it first; lines 14-38 for the `umask 077`, `set -u -o pipefail`, `exec 2>/dev/null` and exit-0 trap, lines 45-114 for the mode resolver) and design section 3.5. The event is the first argument (`stop`, `subagent-stop`, `pre-tool`). Mode: the file `~/.claude/state/ask-check/mode` holding `off` wins, then the variable `SUPERCLAUDE_ASK_CHECK` (`off`, `log`, `warn`, `enforce`), then the file holding `log`, `warn` or `enforce`, default `warn`; an invalid or unreadable value is `log`; a symlinked mode file is unreadable. Cheap filter before any `jq` or Python: shell `case` tests on the raw input for `DECISION NEEDED:`, `orchestration` together with `ask`, `AskUserQuestion` or `ask_format:` on `pre-tool`, and for `DECISION NEEDED:` on `stop` and `subagent-stop`; otherwise exit 0 (a `stop` with no marker runs only the unmarked-ask heuristic: the last three non-blank lines hold a question mark and one of `should I`, `do you want`, `which`, `approve`, `confirm`, `your call`, `decision`, `OQ`; a hit writes one `heuristic` log line and nothing else; the keyword list is a variable in the script header). After the filter one `jq` call extracts the fields and the script calls `superclaude asks check --stdin --source <stop|subagent-stop|bash|ask-user|write|edit>` under `timeout 4` when `timeout` exists. Output by mode as the table in design section 3.5: `warn` prints `{"hookSpecificOutput":{"hookEventName":"PreToolUse","additionalContext":"<refusal text>"}}` for `pre-tool` findings and only logs at `stop` and `subagent-stop`; `log` only logs; `enforce` (never selected by this work) prints `permissionDecision` `deny` with the reason for hard `pre-tool` findings and `{"decision":"block","reason":"..."}` at `stop` only when `stop_hook_active` is false and a hard finding exists, and `subagent-stop` never blocks. Any missing `jq`, unreadable payload, missing `superclaude`, timeout or non-zero exit is `unavailable`: log it when the log is writable, print nothing, exit 0. Log file `~/.claude/state/ask-check/log.jsonl`, one JSON line per checked ask with `ts`, `event`, `session_id`, `agent_type`, `mode`, `result`, `findings` (ids only) and `first_line` cut to 120 characters, and no other ask text; when the file exceeds 1,048,576 bytes rename it to `log.jsonl.1` first. Create `tests/hooks/test_ask_format_check.py` that runs the script in a temporary `HOME` with a stub `superclaude` executable on `PATH` that returns canned JSON: each mode with a good block, a bad block and `stop_hook_active` true with a bad block; `warn` prints the context and never denies; `enforce` denial reason starts `ask-format:`; `subagent-stop` never blocks; a `stop` with no marker never starts the stub; the unmarked heuristic writes a log line only; `Write` with the opt-in after a byte-order mark, with an unknown version and with the opt-in but no `## In plain words`; `Edit` with a unique and with an ambiguous `old_string`; Bash `orchestration ask` good, bad and with `$(`; `AskUserQuestion` with an option lacking a description and with two questions; fail-open with `superclaude` absent from `PATH` (exit 0, `unavailable` logged); the log line holds only ids and a first line of at most 120 characters; the heuristic keyword list equals the list above.

Acceptance criteria:
- `uv run pytest tests/hooks/test_ask_format_check.py -v` passes and the script is executable (the test checks the execute bit).
- In `warn` mode no tool call is ever denied and no `Stop` is ever blocked in any test; the default mode with no state file and no variable is `warn`.
- The script never writes the mode file and never selects `enforce`.

AC ids (source order):
T24.AC1: `uv run pytest tests/hooks/test_ask_format_check.py -v` passes and the script is executable (the test checks the execute bit).
T24.AC2: In `warn` mode no tool call is ever denied and no `Stop` is ever blocked in any test; the default mode with no state file and no variable is `warn`.
T24.AC3: The script never writes the mode file and never selects `enforce`.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 8803e18db63e490f0bf6ba9c2db793918725fbc5
Diff against the start snapshot: diff --git a/src/superclaude/hooks/scripts/ask-format-check.sh b/src/superclaude/hooks/scripts/ask-format-check.sh
new file mode 100755
index 000000000..d00f1b187
--- /dev/null
+++ b/src/superclaude/hooks/scripts/ask-format-check.sh
@@ -0,0 +1,378 @@
+#!/bin/bash
+# Ask format check (issue 1298): checks that a question for a person is written as one ask block.
+# Registered three times, the event is the first argument: `stop`, `subagent-stop`, `pre-tool`.
+#   pre-tool       Bash (`orchestration ask` only), AskUserQuestion, Write and Edit.
+#   stop           the last message of the main agent; a marker line is checked, a message without
+#                  one only runs the unmarked-ask heuristic below (a log line, nothing else).
+#   subagent-stop  the last message of a helper; a marker line is checked, log only, never blocks.
+# The check itself is `superclaude asks check --stdin --source <source>` under `timeout 4`.
+# Mode: off, log, warn (default) or enforce. In warn a PreToolUse finding prints one
+# `additionalContext` note and nothing is ever denied or blocked; log only logs. enforce is the
+# owner's switch (this script never writes the mode file and never selects enforce by itself).
+# Every failure to check (no jq, no superclaude, a timeout, bad output) is `unavailable`: one log
+# line when the log is writable, nothing printed, exit 0. Every exit status is 0.
+# Log: ~/.claude/state/ask-check/log.jsonl, one JSON line per checked ask: ts, event, session_id,
+# agent_type, mode, result, findings (ids only) and first_line (cut to 120 characters). No other
+# ask text is written. The file is renamed to log.jsonl.1 when it is over 1,048,576 bytes.
+# ask-format-check-version: 1
+# Design: .dev/issues/1298/design-spec.md section 3.5.
+
+# 1. Settings
+export LC_ALL=C
+export TZ=UTC
+set -u -o pipefail
+set -f
+umask 077
+exec 2>/dev/null
+
+# The keywords of the unmarked-ask heuristic (FR-027), separated by |. A message qualifies when
+# one of its last three non-blank lines holds a question mark and one of these (any letter case).
+ASK_CHECK_HEURISTIC_KEYWORDS='should I|do you want|which|approve|confirm|your call|decision|OQ'
+
+# This hook never fails a tool call or a stop: any exit status becomes 0.
+ask_on_exit() {
+    trap - EXIT
+    exit 0
+}
+trap ask_on_exit EXIT
+
+# 2. Input (read once) and the first checks
+ASK_INPUT=$(cat)
+[ -n "${HOME:-}" ] || exit 0
+ASK_EVENT=${1:-}
+
+# 3. Mode resolver (design section 3.5). First hit wins: the file holding off; the variable;
+#    the file holding log, warn or enforce; warn. An invalid or unreadable value is log. A
+#    variable that is set but empty counts as unset. A symlinked mode file is unreadable.
+ASK_STATE_DIR="$HOME/.claude/state/ask-check"
+ASK_MODE_FILE="$ASK_STATE_DIR/mode"
+ASK_MODE=warn
+ASK_FILE_STATE=absent
+ASK_FILE_VALUE=
+
+ask_read_mode_file() {
+    local line=
+    if [ -L "$ASK_MODE_FILE" ]; then
+        ASK_FILE_STATE=unreadable
+    elif [ -e "$ASK_MODE_FILE" ]; then
+        if [ -f "$ASK_MODE_FILE" ] && [ -r "$ASK_MODE_FILE" ]; then
+            IFS= read -r -n 65 line <"$ASK_MODE_FILE" || true
+            # A first line longer than 64 characters is not a mode: never read a prefix of it.
+            [ "${#line}" -le 64 ] || line='?'
+            line=${line%"${line##*[![:space:]]}"}
+            ASK_FILE_VALUE=$line
+            ASK_FILE_STATE=ok
+        else
+            ASK_FILE_STATE=unreadable
+        fi
+    fi
+}
+
+ask_resolve_mode() {
+    local envv=${SUPERCLAUDE_ASK_CHECK:-}
+    ask_read_mode_file
+    if [ "$ASK_FILE_STATE" = ok ] && [ "$ASK_FILE_VALUE" = off ]; then
+        ASK_MODE=off
+        return 0
+    fi
+    if [ -n "$envv" ]; then
+        case $envv in
+        off | log | warn | enforce) ASK_MODE=$envv ;;
+        *) ASK_MODE=log ;;
+        esac
+        return 0
+    fi
+    case $ASK_FILE_STATE in
+    ok)
+        case $ASK_FILE_VALUE in
+        log | warn | enforce) ASK_MODE=$ASK_FILE_VALUE ;;
+        *) ASK_MODE=log ;;
+        esac
+        ;;
+    unreadable) ASK_MODE=log ;;
+    esac
+}
+
+ask_resolve_mode
+[ "$ASK_MODE" != off ] || exit 0
+
+ASK_HAVE_JQ=0
+command -v jq >/dev/null 2>&1 && ASK_HAVE_JQ=1
+
+# 3b. The event. Without an argument (UNVERIFIED whether Claude Code passes one) it comes from
+#     the payload, which needs jq.
+if [ -z "$ASK_EVENT" ] && [ "$ASK_HAVE_JQ" = 1 ]; then
+    case $(printf '%s' "$ASK_INPUT" | jq -r '.hook_event_name // empty') in
+    Stop) ASK_EVENT=stop ;;
+    SubagentStop) ASK_EVENT=subagent-stop ;;
+    PreToolUse) ASK_EVENT=pre-tool ;;
+    esac
+fi
+case $ASK_EVENT in
+stop | subagent-stop | pre-tool) ;;
+*) exit 0 ;;
+esac
+
+# 4. The cheap filter: raw string tests, before any jq or Python. The strings hold no quote,
+#    backslash or control character, so JSON escaping never splits them; the check decides.
+ASK_MARKED=0
+case $ASK_EVENT in
+pre-tool)
+    case $ASK_INPUT in
+    *'DECISION NEEDED:'* | *AskUserQuestion* | *'ask_format:'*) ;;
+    *orchestration*)
+        case $ASK_INPUT in
+        *ask*) ;;
+        *) exit 0 ;;
+        esac
+        ;;
+    *) exit 0 ;;
+    esac
+    ;;
+stop)
+    case $ASK_INPUT in
+    *'DECISION NEEDED:'*) ASK_MARKED=1 ;;
+    esac
+    ;;
+subagent-stop)
+    case $ASK_INPUT in
+    *'DECISION NEEDED:'*) ASK_MARKED=1 ;;
+    *) exit 0 ;;
+    esac
+    ;;
+esac
+
+# 5. The log: one JSON line per checked ask. Every write is guarded; a failure is ignored.
+printf -v ASK_NOW '%(%Y-%m-%dT%H:%M:%SZ)T' -1
+ASK_LOG="$ASK_STATE_DIR/log.jsonl"
+ASK_LOG_MAX=1048576
+
+ask_append_log() {
+    local row=$1 size
+    [ -n "$row" ] || return 0
+    [ ! -L "$ASK_STATE_DIR" ] || return 0
+    mkdir -p "$ASK_STATE_DIR" 2>/dev/null || return 0
+    [ -d "$ASK_STATE_DIR" ] && [ ! -L "$ASK_STATE_DIR" ] || return 0
+    [ ! -L "$ASK_LOG" ] || return 0
+    if [ -f "$ASK_LOG" ]; then
+        size=$(stat -c %s "$ASK_LOG" 2>/dev/null) || size=0
+        [[ $size =~ ^[0-9]+$ ]] || size=0
+        if [ "$size" -gt "$ASK_LOG_MAX" ]; then
+            [ ! -L "$ASK_LOG.1" ] || rm -f "$ASK_LOG.1"
+            mv -f "$ASK_LOG" "$ASK_LOG.1" 2>/dev/null || return 0
+        fi
+    fi
+    printf '%s\n' "$row" >>"$ASK_LOG" 2>/dev/null || return 0
+}
+
+# One log line from the pieces: result, findings as a JSON array, first line (cut to 120).
+ask_log_row() {
+    local result=$1 ids=$2 first=$3
+    [ "$ASK_HAVE_JQ" = 1 ] || return 0
+    ask_append_log "$(jq -nc --arg ts "$ASK_NOW" --arg ev "$ASK_EVENT" --arg sid "$ASK_SID" \
+        --arg ag "$ASK_AGENT" --arg mode "$ASK_MODE" --arg res "$result" --argjson ids "$ids" \
+        --arg first "$first" \
+        '{ts: $ts, event: $ev, session_id: $sid, agent_type: $ag, mode: $mode, result: $res,
+          findings: $ids, first_line: ($first | .[0:120])}')"
+}
+
+ASK_SID=
+ASK_AGENT=
+
+# 6. Without jq nothing can be read from the payload: `unavailable`, logged by hand (every value
+#    in the line is a fixed word), nothing printed.
+if [ "$ASK_HAVE_JQ" != 1 ]; then
+    if [ "$ASK_EVENT" = pre-tool ] || [ "$ASK_MARKED" = 1 ]; then
+        ask_append_log "$(printf '{"ts":"%s","event":"%s","session_id":"","agent_type":"","mode":"%s","result":"unavailable","findings":[],"first_line":""}' "$ASK_NOW" "$ASK_EVENT" "$ASK_MODE")"
+    fi
+    exit 0
+fi
+
+# 7. Fields of the payload, one jq call, NUL separated: ok marker, session id, agent type, tool
+#    name, stop_hook_active, last message, and the text a pre-tool call is checked on.
+ASK_OK=
+ASK_TOOL=
+ASK_STOP_ACTIVE=false
+ASK_MESSAGE=
+ASK_TEXT=
+{
+    IFS= read -r -d '' ASK_OK
+    IFS= read -r -d '' ASK_SID
+    IFS= read -r -d '' ASK_AGENT
+    IFS= read -r -d '' ASK_TOOL
+    IFS= read -r -d '' ASK_STOP_ACTIVE
+    IFS= read -r -d '' ASK_MESSAGE
+    IFS= read -r -d '' ASK_TEXT
+} < <(printf '%s' "$ASK_INPUT" | jq -j '
+    def s: if type == "string" then . else "" end;
+    if type != "object" then empty else
+    ["ok",
+     (.session_id | s),
+     (.agent_type | s),
+     (.tool_name | s),
+     (if .stop_hook_active == true then "true" else "false" end),
+     (.last_assistant_message | s),
+     ((.tool_input // {}) as $in
+      | (.tool_name // "") as $t
+      | if $t == "Bash" then ($in.command | s)
+        elif $t == "AskUserQuestion" then ($in | tojson)
+        elif $t == "Write" then ({file_path: $in.file_path, content: $in.content} | tojson)
+        elif $t == "Edit" then ({file_path: $in.file_path, old_string: $in.old_string, new_string: $in.new_string} | tojson)
+        else "" end)
+    ] | map(. + "\u0000") | add end' 2>/dev/null)
+ASK_SID=${ASK_SID:0:128}
+ASK_AGENT=${ASK_AGENT:0:128}
+
+if [ "$ASK_OK" != ok ]; then
+    ask_log_row unavailable '[]' ''
+    exit 0
+fi
+
+# 8. What is checked, and with which source.
+ASK_SOURCE=
+ASK_CHECK_TEXT=
+case $ASK_EVENT in
+pre-tool)
+    case $ASK_TOOL in
+    Bash)
+        # Only an Orca ask is checked (FR-021): any other Bash call ends here.
+        case $ASK_TEXT in
+        *orchestration*)
+            case $ASK_TEXT in
+            *ask*) ;;
+            *) exit 0 ;;
+            esac
+            ;;
+        *) exit 0 ;;
+        esac
+        ASK_SOURCE=bash
+        ;;
+    AskUserQuestion) ASK_SOURCE=ask-user ;;
+    Write) ASK_SOURCE=write ;;
+    Edit) ASK_SOURCE=edit ;;
+    *) exit 0 ;;
+    esac
+    ASK_CHECK_TEXT=$ASK_TEXT
+    ;;
+stop | subagent-stop)
+    ASK_SOURCE=$ASK_EVENT
+    ASK_CHECK_TEXT=$ASK_MESSAGE
+    ;;
+esac
+
+# 9. A Stop message with no marker: the unmarked-ask heuristic (FR-027), shell only. It writes one
+#    `heuristic` log line and nothing else.
+ask_heuristic() {
+    local line last=() kept=() joined= first= from
+    while IFS= read -r line; do
+        [[ $line =~ [^[:space:]] ]] && last+=("$line")
+    done <<<"$ASK_MESSAGE"
+    [ "${#last[@]}" -gt 0 ] || return 0
+    from=$((${#last[@]} - 3))
+    [ "$from" -ge 0 ] || from=0
+    kept=("${last[@]:from:3}")
+    printf -v joined '%s\n' "${kept[@]}"
+    [[ $joined == *'?'* ]] || return 0
+    shopt -s nocasematch
+    if [[ $joined =~ ($ASK_CHECK_HEURISTIC_KEYWORDS) ]]; then
+        shopt -u nocasematch
+        first=${kept[${#kept[@]} - 1]}
+        ask_log_row heuristic '[]' "$first"
+    fi
+    shopt -u nocasematch
+}
+
+if [ "$ASK_EVENT" = stop ] && [ "$ASK_MARKED" = 0 ]; then
+    ask_heuristic
+    exit 0
+fi
+
+# 10. The check. Any missing tool, timeout, non-zero exit or unusable answer is `unavailable`.
+ASK_RESULT=unavailable
+ASK_IDS='[]'
+ASK_HARD=false
+ASK_FIRST=
+ASK_BLOCKS=0
+ASK_REFUSAL=
+
+ask_run_check() {
+    local out rc
+    command -v superclaude >/dev/null 2>&1 || return 1
+    if command -v timeout >/dev/null 2>&1; then
+        out=$(printf '%s' "$ASK_CHECK_TEXT" | timeout 4 superclaude asks check --stdin --source "$ASK_SOURCE")
+    else
+        out=$(printf '%s' "$ASK_CHECK_TEXT" | superclaude asks check --stdin --source "$ASK_SOURCE")
+    fi
+    rc=$?
+    [ "$rc" -eq 0 ] || return 1
+    printf '%s' "$out" | jq -e '.result | IN("valid", "invalid", "unavailable")' >/dev/null 2>&1 || return 1
+    {
+        IFS= read -r -d '' ASK_RESULT
+        IFS= read -r -d '' ASK_IDS
+        IFS= read -r -d '' ASK_HARD
+        IFS= read -r -d '' ASK_FIRST
+        IFS= read -r -d '' ASK_BLOCKS
+        IFS= read -r -d '' ASK_REFUSAL
+    } < <(printf '%s' "$out" | jq -j '
+        def s: if type == "string" then . else "" end;
+        ((.findings // []) | map(select(type == "object"))) as $f
+        | [.result,
+           ($f | map(.id | s) | tojson),
+           (if .result == "invalid" or ($f | any(.hard == true)) then "true" else "false" end),
+           (.first_line | s),
+           ((.blocks // 0) | tostring),
+           (if (.refusal | s) != "" then .refusal
+            elif ($f | length) > 0 then "ask-format: " + ($f | map("\(.id | s): \(.text | s)") | join("; "))
+            else "" end)
+          ] | map(. + "\u0000") | add')
+    [[ $ASK_BLOCKS =~ ^[0-9]+$ ]] || ASK_BLOCKS=0
+    return 0
+}
+
+if ! ask_run_check; then
+    ASK_RESULT=unavailable
+    ASK_IDS='[]'
+    ASK_FIRST=
+    ask_log_row unavailable '[]' ''
+    exit 0
+fi
+[ "$ASK_RESULT" != unavailable ] || {
+    ask_log_row unavailable '[]' ''
+    exit 0
+}
+
+# Nothing was found to check (no block and no finding): no log line, no output.
+if [ "$ASK_BLOCKS" = 0 ] && [ "$ASK_IDS" = '[]' ] && [ "$ASK_RESULT" = valid ]; then
+    exit 0
+fi
+ask_log_row "$ASK_RESULT" "$ASK_IDS" "$ASK_FIRST"
+
+# 11. What each mode prints. Findings = an invalid result or any finding id.
+ASK_HAS_FINDINGS=false
+{ [ "$ASK_RESULT" = invalid ] || [ "$ASK_IDS" != '[]' ]; } && ASK_HAS_FINDINGS=true
+[ "$ASK_HAS_FINDINGS" = true ] || exit 0
+[ -n "$ASK_REFUSAL" ] || ASK_REFUSAL='ask-format: this question does not match the ask block.'
+
+case $ASK_EVENT in
+pre-tool)
+    case $ASK_MODE in
+    warn)
+        jq -nc --arg t "$ASK_REFUSAL" '{hookSpecificOutput: {hookEventName: "PreToolUse", additionalContext: $t}}'
+        ;;
+    enforce)
+        if [ "$ASK_HARD" = true ]; then
+            jq -nc --arg t "$ASK_REFUSAL" '{hookSpecificOutput: {hookEventName: "PreToolUse", permissionDecision: "deny", permissionDecisionReason: $t}}'
+        else
+            jq -nc --arg t "$ASK_REFUSAL" '{hookSpecificOutput: {hookEventName: "PreToolUse", additionalContext: $t}}'
+        fi
+        ;;
+    esac
+    ;;
+stop)
+    # Only enforce can block, only once per stop chain, and only for a hard finding.
+    if [ "$ASK_MODE" = enforce ] && [ "$ASK_STOP_ACTIVE" != true ] && [ "$ASK_HARD" = true ]; then
+        jq -nc --arg t "$ASK_REFUSAL" '{decision: "block", reason: $t}'
+    fi
+    ;;
+esac
+exit 0
diff --git a/tests/hooks/test_ask_format_check.py b/tests/hooks/test_ask_format_check.py
new file mode 100644
index 000000000..b91c1d6a1
--- /dev/null
+++ b/tests/hooks/test_ask_format_check.py
@@ -0,0 +1,658 @@
+"""Tests for the ask format check hook (issue 1298, design section 3.5).
+
+The script is run for real with ``bash``, one JSON payload on stdin, ``HOME`` in ``tmp_path`` and a
+``PATH`` that holds only links to the tools it uses plus a stub ``superclaude`` that records its
+arguments and stdin and answers with canned JSON.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import re
+import shutil
+import stat
+import subprocess
+from pathlib import Path
+
+import pytest
+
+HOOK = (
+    Path(__file__).resolve().parents[2]
+    / "src/superclaude/hooks/scripts/ask-format-check.sh"
+)
+BASH = shutil.which("bash") or "bash"
+TOOLS = ["cat", "stat", "mkdir", "mv", "rm", "jq", "timeout"]
+
+GOOD = {
+    "result": "valid",
+    "findings": [],
+    "first_line": "DECISION NEEDED: Which order should the release use?",
+    "blocks": 1,
+    "refusal": "",
+}
+BAD = {
+    "result": "invalid",
+    "findings": [{"id": "T1", "hard": True, "text": "the Category line is missing"}],
+    "first_line": "DECISION NEEDED: Which order should the release use?",
+    "blocks": 1,
+    "refusal": "ask-format: this question does not match the ask block. Failed checks: T1: the Category line is missing.",
+}
+SOFT = {
+    "result": "valid",
+    "findings": [{"id": "W1", "hard": False, "text": "the block is not last"}],
+    "first_line": "DECISION NEEDED: Which order should the release use?",
+    "blocks": 1,
+    "refusal": "",
+}
+UNAVAILABLE = {
+    "result": "unavailable",
+    "findings": [],
+    "first_line": "",
+    "blocks": 0,
+    "refusal": "",
+}
+MARKED = "Notes first.\n\nDECISION NEEDED: Which order should the release use?\nCategory: open-decision"
+ORCA_ASK = "orca orchestration ask --question 'DECISION NEEDED: Which order?' --timeout-ms 1500000"
+
+
+class Run:
+    """The result of one hook run plus the stub's records."""
+
+    def __init__(self, done, home: Path, stub: Path):
+        self.done = done
+        self.out = done.stdout.decode()
+        self.home = home
+        self.stub = stub
+
+    @property
+    def called(self) -> bool:
+        return (self.stub / "calls").exists()
+
+    @property
+    def calls(self) -> list[str]:
+        return (self.stub / "calls").read_text().splitlines()
+
+    @property
+    def stub_stdin(self) -> str:
+        return (self.stub / "stdin").read_text()
+
+    @property
+    def log(self) -> list[dict]:
+        path = self.home / ".claude/state/ask-check/log.jsonl"
+        if not path.exists():
+            return []
+        return [json.loads(line) for line in path.read_text().splitlines()]
+
+    @property
+    def json(self) -> dict:
+        return json.loads(self.out)
+
+
+def _bin(tmp_path: Path, *, jq: bool = True, stub: bool = True) -> Path:
+    bindir = tmp_path / "bin"
+    bindir.mkdir(exist_ok=True)
+    for tool in TOOLS:
+        if tool == "jq" and not jq:
+            continue
+        found = shutil.which(tool)
+        assert found, tool
+        link = bindir / tool
+        if not link.exists():
+            link.symlink_to(found)
+    if stub:
+        script = bindir / "superclaude"
+        script.write_text(
+            "#!/bin/bash\n"
+            'printf \'%s\\n\' "$*" >> "$STUB_DIR/calls"\n'
+            'cat > "$STUB_DIR/stdin"\n'
+            'cat "$STUB_DIR/reply"\n'
+            'exit "${STUB_RC:-0}"\n'
+        )
+        script.chmod(0o755)
+    return bindir
+
+
+def run(
+    tmp_path: Path,
+    event: str | None,
+    payload,
+    *,
+    reply: dict | None = None,
+    mode: str | None = None,
+    mode_file: str | None = None,
+    jq: bool = True,
+    stub: bool = True,
+    stub_rc: int = 0,
+    home_files: dict[str, str] | None = None,
+) -> Run:
+    home = tmp_path / "home"
+    home.mkdir(parents=True, exist_ok=True)
+    stubdir = tmp_path / "stub"
+    stubdir.mkdir(exist_ok=True)
+    (stubdir / "reply").write_text(json.dumps(reply if reply is not None else GOOD))
+    if mode_file is not None:
+        state = home / ".claude/state/ask-check"
+        state.mkdir(parents=True, exist_ok=True)
+        (state / "mode").write_text(mode_file + "\n")
+    for rel, text in (home_files or {}).items():
+        target = home / rel
+        target.parent.mkdir(parents=True, exist_ok=True)
+        target.write_text(text)
+    env = {
+        "HOME": str(home),
+        "PATH": str(_bin(tmp_path, jq=jq, stub=stub)),
+        "STUB_DIR": str(stubdir),
+        "STUB_RC": str(stub_rc),
+    }
+    if mode is not None:
+        env["SUPERCLAUDE_ASK_CHECK"] = mode
+    stdin = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
+    args = [BASH, str(HOOK)] + ([event] if event else [])
+    done = subprocess.run(args, input=stdin, capture_output=True, env=env, timeout=15)
+    assert done.returncode == 0
+    return Run(done, home, stubdir)
+
+
+def stop_payload(text: str, *, active: bool = False) -> dict:
+    return {
+        "hook_event_name": "Stop",
+        "session_id": "sess-1",
+        "stop_hook_active": active,
+        "last_assistant_message": text,
+    }
+
+
+def tool_payload(name: str, tool_input: dict) -> dict:
+    return {
+        "hook_event_name": "PreToolUse",
+        "session_id": "sess-1",
+        "tool_name": name,
+        "tool_input": tool_input,
+    }
+
+
+BASH_ASK = tool_payload("Bash", {"command": ORCA_ASK})
+FILE_BLOCK = (
+    "DECISION NEEDED: Which order should the release use?\nCategory: open-decision\n"
+)
+
+
+# --- the script itself ----------------------------------------------------------------------------
+
+
+def test_the_script_is_executable_and_stored_as_755():
+    mode = stat.S_IMODE(HOOK.stat().st_mode)
+    assert mode == 0o755
+    assert os.access(HOOK, os.X_OK)
+
+
+def test_the_script_never_writes_the_mode_file_and_never_names_enforce_as_a_default():
+    text = HOOK.read_text()
+    assert not re.search(r'>>?\s*"?\$\{?ASK_MODE_FILE', text)
+    assert "ASK_MODE=enforce" not in text
+    assert "ASK_MODE=warn" in text
+
+
+def test_the_heuristic_keyword_list_equals_the_list_of_the_requirement():
+    match = re.search(
+        r"^ASK_CHECK_HEURISTIC_KEYWORDS='([^']*)'$", HOOK.read_text(), re.M
+    )
+    assert match
+    assert match.group(1).split("|") == [
+        "should I",
+        "do you want",
+        "which",
+        "approve",
+        "confirm",
+        "your call",
+        "decision",
+        "OQ",
+    ]
+
+
+# --- mode -----------------------------------------------------------------------------------------
+
+
+def test_the_default_mode_with_no_state_file_and_no_variable_is_warn(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD)
+    assert done.log[0]["mode"] == "warn"
+    assert done.json["hookSpecificOutput"]["additionalContext"].startswith(
+        "ask-format:"
+    )
+
+
+@pytest.mark.parametrize(
+    ("variable", "mode_file", "expected"),
+    [
+        ("log", None, "log"),
+        ("warn", None, "warn"),
+        ("enforce", None, "enforce"),
+        ("nonsense", None, "log"),
+        (None, "log", "log"),
+        (None, "enforce", "enforce"),
+        (None, "nonsense", "log"),
+        ("warn", "enforce", "warn"),
+    ],
+)
+def test_the_mode_resolver_order(tmp_path, variable, mode_file, expected):
+    done = run(
+        tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode=variable, mode_file=mode_file
+    )
+    assert done.log[0]["mode"] == expected
+
+
+@pytest.mark.parametrize("variable", [None, "warn", "enforce", "log"])
+def test_the_mode_file_holding_off_wins_over_everything(tmp_path, variable):
+    done = run(
+        tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode=variable, mode_file="off"
+    )
+    assert done.out == "" and not done.called and done.log == []
+
+
+def test_the_variable_off_ends_the_run_before_anything(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode="off")
+    assert done.out == "" and not done.called and done.log == []
+
+
+def test_a_symlinked_mode_file_is_unreadable_and_means_log(tmp_path):
+    home = tmp_path / "home"
+    state = home / ".claude/state/ask-check"
+    state.mkdir(parents=True)
+    (tmp_path / "elsewhere").write_text("enforce\n")
+    (state / "mode").symlink_to(tmp_path / "elsewhere")
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD)
+    assert done.log[0]["mode"] == "log"
+    assert done.out == ""
+
+
+def test_the_script_does_not_write_the_mode_file(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD)
+    assert not (done.home / ".claude/state/ask-check/mode").exists()
+
+
+# --- what each mode prints ------------------------------------------------------------------------
+
+
+def test_warn_prints_the_context_for_a_bad_pretool_block_and_never_denies(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode="warn")
+    out = done.json["hookSpecificOutput"]
+    assert out["hookEventName"] == "PreToolUse"
+    assert out["additionalContext"].startswith("ask-format:")
+    assert "permissionDecision" not in out and "decision" not in done.json
+    assert done.calls == ["asks check --stdin --source bash"]
+
+
+def test_a_good_block_prints_nothing_in_every_mode(tmp_path):
+    for mode in ("log", "warn", "enforce"):
+        done = run(tmp_path / mode, "pre-tool", BASH_ASK, reply=GOOD, mode=mode)
+        assert done.out == "", mode
+        assert done.log[0]["result"] == "valid"
+
+
+def test_log_mode_only_logs(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode="log")
+    assert done.out == ""
+    assert done.log[0]["result"] == "invalid" and done.log[0]["findings"] == ["T1"]
+
+
+def test_enforce_denies_a_hard_pretool_finding_and_the_reason_starts_ask_format(
+    tmp_path,
+):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, mode="enforce")
+    out = done.json["hookSpecificOutput"]
+    assert out["permissionDecision"] == "deny"
+    assert out["permissionDecisionReason"].startswith("ask-format:")
+
+
+def test_enforce_only_warns_for_a_soft_finding(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=SOFT, mode="enforce")
+    out = done.json["hookSpecificOutput"]
+    assert "permissionDecision" not in out
+    assert out["additionalContext"].startswith("ask-format:")
+
+
+def test_warn_prints_a_context_for_a_soft_finding(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=SOFT, mode="warn")
+    assert "W1" in done.json["hookSpecificOutput"]["additionalContext"]
+
+
+@pytest.mark.parametrize("mode", ["log", "warn"])
+def test_stop_with_a_bad_block_only_logs_in_log_and_warn(tmp_path, mode):
+    done = run(tmp_path, "stop", stop_payload(MARKED), reply=BAD, mode=mode)
+    assert done.out == ""
+    assert done.calls == ["asks check --stdin --source stop"]
+    assert done.log[0]["event"] == "stop" and done.log[0]["result"] == "invalid"
+
+
+def test_stop_with_a_bad_block_in_off_mode_does_nothing(tmp_path):
+    done = run(tmp_path, "stop", stop_payload(MARKED), reply=BAD, mode="off")
+    assert done.out == "" and not done.called and done.log == []
+
+
+def test_enforce_blocks_a_stop_with_a_hard_finding_once(tmp_path):
+    done = run(tmp_path, "stop", stop_payload(MARKED), reply=BAD, mode="enforce")
+    assert done.json["decision"] == "block"
+    assert done.json["reason"].startswith("ask-format:")
+
+
+@pytest.mark.parametrize("mode", ["off", "log", "warn", "enforce"])
+def test_a_stop_with_stop_hook_active_true_and_a_bad_block_never_blocks_in_any_mode(
+    tmp_path, mode
+):
+    done = run(
+        tmp_path, "stop", stop_payload(MARKED, active=True), reply=BAD, mode=mode
+    )
+    assert done.out == ""
+    if mode == "off":
+        assert not done.called and done.log == []
+    else:  # the flag never skips the check in off-free modes: the ask is still checked and logged
+        assert done.calls == ["asks check --stdin --source stop"]
+        assert done.log[0]["result"] == "invalid"
+
+
+@pytest.mark.parametrize("mode", ["off", "log", "warn", "enforce"])
+def test_stop_with_a_good_block_prints_nothing(tmp_path, mode):
+    done = run(tmp_path, "stop", stop_payload(MARKED), reply=GOOD, mode=mode)
+    assert done.out == ""
+    assert done.called is (mode != "off")
+
+
+@pytest.mark.parametrize("mode", ["log", "warn", "enforce"])
+@pytest.mark.parametrize("active", [False, True])
+def test_subagent_stop_never_blocks(tmp_path, mode, active):
+    payload = {
+        "hook_event_name": "SubagentStop",
+        "session_id": "sess-1",
+        "agent_type": "general-purpose",
+        "stop_hook_active": active,
+        "last_assistant_message": MARKED,
+    }
+    done = run(tmp_path, "subagent-stop", payload, reply=BAD, mode=mode)
+    assert done.out == ""
+    assert done.calls == ["asks check --stdin --source subagent-stop"]
+    assert done.log[0]["agent_type"] == "general-purpose"
+
+
+def test_a_helper_stop_without_a_marker_is_not_checked(tmp_path):
+    payload = {
+        "hook_event_name": "SubagentStop",
+        "session_id": "sess-1",
+        "agent_type": "general-purpose",
+        "last_assistant_message": "Done. Should I carry on? Which one do you want?",
+    }
+    done = run(tmp_path, "subagent-stop", payload, reply=BAD, mode="warn")
+    assert not done.called and done.out == "" and done.log == []
+
+
+# --- the cheap filter and the unmarked heuristic ---------------------------------------------------
+
+
+def test_a_stop_with_no_marker_never_starts_the_stub(tmp_path):
+    done = run(tmp_path, "stop", stop_payload("All done, nothing to ask."), reply=BAD)
+    assert not done.called and done.out == "" and done.log == []
+
+
+def test_the_unmarked_heuristic_writes_a_log_line_only(tmp_path):
+    text = (
+        "I changed two files.\n\nShould I merge it now, or do you want a review first?"
+    )
+    done = run(tmp_path, "stop", stop_payload(text), reply=BAD, mode="enforce")
+    assert done.out == "" and not done.called
+    assert len(done.log) == 1
+    row = done.log[0]
+    assert row["result"] == "heuristic" and row["findings"] == []
+    assert row["first_line"] == "Should I merge it now, or do you want a review first?"
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "Is this fine?",
+        "Done.\nWhich file did I change?\nNothing else.\nAll good.\nBye.",
+        "should I carry on",
+    ],
+)
+def test_the_heuristic_needs_a_question_mark_and_a_keyword_in_the_last_three_lines(
+    tmp_path, text
+):
+    done = run(tmp_path, "stop", stop_payload(text))
+    assert done.log == []
+
+
+def test_a_normal_tool_call_is_filtered_before_jq_and_the_stub(tmp_path):
+    payload = tool_payload("Bash", {"command": "ls -la"})
+    done = run(tmp_path, "pre-tool", payload, reply=BAD, jq=False)
+    assert done.out == "" and not done.called and done.log == []
+
+
+def test_a_bash_call_without_orchestration_ask_is_never_checked_even_with_a_marker_text(
+    tmp_path,
+):
+    payload = tool_payload("Bash", {"command": "echo 'DECISION NEEDED: x'"})
+    done = run(tmp_path, "pre-tool", payload, reply=BAD)
+    assert not done.called and done.out == "" and done.log == []
+
+
+def test_an_orchestration_command_that_is_not_an_ask_is_not_checked(tmp_path):
+    payload = tool_payload("Bash", {"command": "orca orchestration worker-list --json"})
+    done = run(tmp_path, "pre-tool", payload, reply=BAD)
+    assert not done.called
+
+
+# --- the tools --------------------------------------------------------------------------------------
+
+
+def test_bash_orchestration_ask_good_and_bad(tmp_path):
+    good = run(tmp_path / "g", "pre-tool", BASH_ASK, reply=GOOD)
+    assert good.out == "" and good.stub_stdin == ORCA_ASK
+    bad = run(tmp_path / "b", "pre-tool", BASH_ASK, reply=BAD)
+    assert "ask-format:" in bad.json["hookSpecificOutput"]["additionalContext"]
+
+
+def test_a_command_with_command_substitution_is_passed_as_text_and_never_run(tmp_path):
+    canary = tmp_path / "canary"
+    command = f'orca orchestration ask --question "$(touch {canary})"'
+    done = run(
+        tmp_path, "pre-tool", tool_payload("Bash", {"command": command}), reply=BAD
+    )
+    assert not canary.exists()
+    assert done.stub_stdin == command
+
+
+def test_ask_user_question_with_an_option_lacking_a_description(tmp_path):
+    questions = {
+        "questions": [
+            {
+                "question": "Push the merge now?",
+                "header": "Push",
+                "multiSelect": False,
+                "options": [{"label": "Yes"}, {"label": "No", "description": "stay"}],
+            }
+        ]
+    }
+    done = run(
+        tmp_path, "pre-tool", tool_payload("AskUserQuestion", questions), reply=BAD
+    )
+    assert done.calls == ["asks check --stdin --source ask-user"]
+    assert json.loads(done.stub_stdin) == questions
+    assert "ask-format:" in done.json["hookSpecificOutput"]["additionalContext"]
+
+
+def test_ask_user_question_with_two_questions_passes_both_to_the_check(tmp_path):
+    two = {
+        "questions": [
+            {
+                "question": f"Question {n}?",
+                "header": "H",
+                "multiSelect": False,
+                "options": [],
+            }
+            for n in (1, 2)
+        ]
+    }
+    done = run(tmp_path, "pre-tool", tool_payload("AskUserQuestion", two), reply=BAD)
+    assert len(json.loads(done.stub_stdin)["questions"]) == 2
+
+
+@pytest.mark.parametrize(
+    "content",
+    [
+        "\ufeff---\nask_format: 1\n---\n\n## In plain words\n\n" + FILE_BLOCK,
+        "---\nask_format: 2\n---\n\n## In plain words\n\n" + FILE_BLOCK,
+        "---\nask_format: 1\n---\n\n" + FILE_BLOCK,
+    ],
+    ids=["after-a-byte-order-mark", "unknown-version", "no-plain-words-section"],
+)
+def test_write_with_the_opt_in_is_checked_as_a_write(tmp_path, content):
+    payload = tool_payload(
+        "Write", {"file_path": "/work/holds/hold.md", "content": content}
+    )
+    done = run(tmp_path, "pre-tool", payload, reply=BAD)
+    assert done.calls == ["asks check --stdin --source write"]
+    sent = json.loads(done.stub_stdin)
+    assert sent == {"file_path": "/work/holds/hold.md", "content": content}
+    assert "ask-format:" in done.json["hookSpecificOutput"]["additionalContext"]
+
+
+def test_a_write_without_the_opt_in_or_a_marker_is_not_checked(tmp_path):
+    payload = tool_payload(
+        "Write", {"file_path": "/work/notes.md", "content": "# notes\n"}
+    )
+    done = run(tmp_path, "pre-tool", payload, reply=BAD)
+    assert not done.called and done.out == ""
+
+
+def test_edit_with_a_unique_old_string_is_checked_as_an_edit(tmp_path):
+    edit = {
+        "file_path": "/work/holds/hold.md",
+        "old_string": "PLACEHOLDER",
+        "new_string": "---\nask_format: 1\n---\n" + FILE_BLOCK,
+    }
+    done = run(tmp_path, "pre-tool", tool_payload("Edit", edit), reply=BAD)
+    assert done.calls == ["asks check --stdin --source edit"]
+    assert json.loads(done.stub_stdin) == edit
+    assert "ask-format:" in done.json["hookSpecificOutput"]["additionalContext"]
+
+
+def test_edit_with_an_ambiguous_old_string_is_unavailable_and_prints_nothing(tmp_path):
+    edit = {
+        "file_path": "/work/holds/hold.md",
+        "old_string": "x",
+        "new_string": "ask_format: 1\n" + FILE_BLOCK,
+    }
+    done = run(tmp_path, "pre-tool", tool_payload("Edit", edit), reply=UNAVAILABLE)
+    assert done.out == ""
+    assert done.log[0]["result"] == "unavailable"
+
+
+# --- fail open and the log ---------------------------------------------------------------------------
+
+
+def test_with_superclaude_absent_from_the_path_it_exits_0_and_logs_unavailable(
+    tmp_path,
+):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, stub=False, mode="enforce")
+    assert done.out == ""
+    assert [row["result"] for row in done.log] == ["unavailable"]
+
+
+def test_a_non_zero_exit_of_the_check_is_unavailable(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, stub_rc=3, mode="enforce")
+    assert done.out == "" and done.log[0]["result"] == "unavailable"
+
+
+def test_an_unusable_answer_of_the_check_is_unavailable(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply={"nothing": 1}, mode="enforce")
+    assert done.out == "" and done.log[0]["result"] == "unavailable"
+
+
+def test_without_jq_it_logs_unavailable_by_hand_and_prints_nothing(tmp_path):
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD, jq=False, mode="enforce")
+    assert done.out == "" and not done.called
+    (row,) = done.log
+    assert row["result"] == "unavailable" and row["event"] == "pre-tool"
+    assert row["mode"] == "enforce"
+
+
+def test_an_unreadable_payload_is_unavailable(tmp_path):
+    done = run(tmp_path, "pre-tool", b"DECISION NEEDED: not json", reply=BAD)
+    assert done.out == "" and not done.called
+    assert done.log[0]["result"] == "unavailable"
+
+
+def test_a_payload_that_is_not_an_object_is_unavailable(tmp_path):
+    done = run(tmp_path, "pre-tool", b'["DECISION NEEDED:"]', reply=BAD)
+    assert done.log[0]["result"] == "unavailable"
+
+
+def test_the_event_comes_from_the_payload_when_no_argument_is_given(tmp_path):
+    done = run(tmp_path, None, stop_payload(MARKED), reply=BAD)
+    assert done.calls == ["asks check --stdin --source stop"]
+    done = run(
+        tmp_path / "x", None, tool_payload("Bash", {"command": ORCA_ASK}), reply=BAD
+    )
+    assert done.calls == ["asks check --stdin --source bash"]
+
+
+def test_an_unknown_event_exits_quietly(tmp_path):
+    done = run(tmp_path, "nonsense", BASH_ASK, reply=BAD)
+    assert done.out == "" and not done.called and done.log == []
+
+
+def test_the_log_line_holds_only_ids_and_a_first_line_of_at_most_120_characters(
+    tmp_path,
+):
+    long_first = "DECISION NEEDED: " + "word " * 80
+    reply = {**BAD, "first_line": long_first}
+    payload = {**tool_payload("Bash", {"command": ORCA_ASK}), "agent_type": "helper"}
+    done = run(tmp_path, "pre-tool", payload, reply=reply)
+    (row,) = done.log
+    assert set(row) == {
+        "ts",
+        "event",
+        "session_id",
+        "agent_type",
+        "mode",
+        "result",
+        "findings",
+        "first_line",
+    }
+    assert row["findings"] == ["T1"]
+    assert len(row["first_line"]) <= 120
+    assert row["session_id"] == "sess-1" and row["agent_type"] == "helper"
+    assert row["event"] == "pre-tool" and row["result"] == "invalid"
+    raw = (done.home / ".claude/state/ask-check/log.jsonl").read_text()
+    assert "Failed checks" not in raw and "Category line" not in raw
+    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", row["ts"])
+
+
+def test_a_log_over_one_mebibyte_is_renamed_before_the_next_line(tmp_path):
+    state = ".claude/state/ask-check/log.jsonl"
+    done = run(
+        tmp_path, "pre-tool", BASH_ASK, reply=BAD, home_files={state: "x" * 1_048_577}
+    )
+    old = done.home / ".claude/state/ask-check/log.jsonl.1"
+    assert old.exists() and old.stat().st_size == 1_048_577
+    assert len(done.log) == 1
+
+
+def test_a_log_at_the_limit_is_not_renamed(tmp_path):
+    line = json.dumps({"keep": "yes"})
+    path = ".claude/state/ask-check/log.jsonl"
+    done = run(
+        tmp_path, "pre-tool", BASH_ASK, reply=BAD, home_files={path: line + "\n"}
+    )
+    assert not (done.home / ".claude/state/ask-check/log.jsonl.1").exists()
+    assert len(done.log) == 2
+
+
+def test_a_symlinked_log_is_never_written(tmp_path):
+    home = tmp_path / "home"
+    state = home / ".claude/state/ask-check"
+    state.mkdir(parents=True)
+    target = tmp_path / "target.jsonl"
+    target.write_text("")
+    (state / "log.jsonl").symlink_to(target)
+    done = run(tmp_path, "pre-tool", BASH_ASK, reply=BAD)
+    assert target.read_text() == "" and done.out != ""


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This is the re-review after the one fix pass: the fix touched only tests/hooks/test_ask_format_check.py. The test `test_a_stop_with_stop_hook_active_true_and_a_bad_block_never_blocks_in_any_mode` now runs in off, log, warn and enforce (off: no stub call and no log line; the other three: the stub is called once with `--source stop`, a log line with result `invalid` is written, and nothing is printed); `test_stop_with_a_good_block_prints_nothing` now also runs in off; and a new test `test_stop_with_a_bad_block_in_off_mode_does_nothing` covers the bad block in off. The script src/superclaude/hooks/scripts/ask-format-check.sh is unchanged by the fix (its diff against the first reviewed tree is empty). The earlier minor finding F1.2 (an answer with a malformed `findings` value) is recorded for the notes file and not edited. `uv run ruff check tests/hooks/test_ask_format_check.py` passes and `uv run pytest tests/hooks/test_ask_format_check.py -q` gives 74 passed.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/hooks/test_ask_format_check.py b/tests/hooks/test_ask_format_check.py
index 4f9b2980d..b91c1d6a1 100644
--- a/tests/hooks/test_ask_format_check.py
+++ b/tests/hooks/test_ask_format_check.py
@@ -325,24 +325,37 @@ def test_stop_with_a_bad_block_only_logs_in_log_and_warn(tmp_path, mode):
     assert done.log[0]["event"] == "stop" and done.log[0]["result"] == "invalid"
 
 
+def test_stop_with_a_bad_block_in_off_mode_does_nothing(tmp_path):
+    done = run(tmp_path, "stop", stop_payload(MARKED), reply=BAD, mode="off")
+    assert done.out == "" and not done.called and done.log == []
+
+
 def test_enforce_blocks_a_stop_with_a_hard_finding_once(tmp_path):
     done = run(tmp_path, "stop", stop_payload(MARKED), reply=BAD, mode="enforce")
     assert done.json["decision"] == "block"
     assert done.json["reason"].startswith("ask-format:")
 
 
-def test_enforce_never_blocks_a_stop_when_stop_hook_active_is_true(tmp_path):
+@pytest.mark.parametrize("mode", ["off", "log", "warn", "enforce"])
+def test_a_stop_with_stop_hook_active_true_and_a_bad_block_never_blocks_in_any_mode(
+    tmp_path, mode
+):
     done = run(
-        tmp_path, "stop", stop_payload(MARKED, active=True), reply=BAD, mode="enforce"
+        tmp_path, "stop", stop_payload(MARKED, active=True), reply=BAD, mode=mode
     )
     assert done.out == ""
-    assert done.log[0]["result"] == "invalid"
+    if mode == "off":
+        assert not done.called and done.log == []
+    else:  # the flag never skips the check in off-free modes: the ask is still checked and logged
+        assert done.calls == ["asks check --stdin --source stop"]
+        assert done.log[0]["result"] == "invalid"
 
 
-@pytest.mark.parametrize("mode", ["log", "warn", "enforce"])
+@pytest.mark.parametrize("mode", ["off", "log", "warn", "enforce"])
 def test_stop_with_a_good_block_prints_nothing(tmp_path, mode):
     done = run(tmp_path, "stop", stop_payload(MARKED), reply=GOOD, mode=mode)
     assert done.out == ""
+    assert done.called is (mode != "off")
 
 
 @pytest.mark.parametrize("mode", ["log", "warn", "enforce"])
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/hooks/test_ask_format_check.py:321 anchor="each mode with a good block, a bad block and `stop_hook_active` true with a bad block" chk=n,n,n,y family=test-matrix-gap fix=add a `stop` test with `stop_hook_active` true and a bad block for `off`, `log` and `warn` (and `enforce`), asserting empty output, by parametrizing `test_enforce_never_blocks_a_stop_when_stop_hook_active_is_true` over the modes covers="each mode with a good block, a bad block and `stop_hook_active` true with a bad block" first=start origin=new: the `stop_hook_active` true plus bad-block case is tested only in `enforce` (tests/hooks/test_ask_format_check.py:334-340); `log` and `warn` are covered only with it false (tests/hooks/test_ask_format_check.py:321), so the claim that `warn` never blocks has no test for that case. The script is correct here (src/superclaude/hooks/scripts/ask-format-check.sh:373).
Saved-probe re-check hit locations (may be empty): family test-matrix-gap (grep -n -F -e "active=True" -e "stop_hook_active" tests/hooks/test_ask_format_check.py), hit locations: 161 340 344 368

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
