#!/bin/bash
# Ask format check (issue 1298): checks that a question for a person is written as one ask block.
# Registered three times, the event is the first argument: `stop`, `subagent-stop`, `pre-tool`.
#   pre-tool       Bash (`orchestration ask` only), AskUserQuestion, Write and Edit.
#   stop           the last message of the main agent; a marker line is checked, a message without
#                  one only runs the unmarked-ask heuristic below (a log line, nothing else).
#   subagent-stop  the last message of a helper; a marker line is checked, log only, never blocks.
# The check itself is `superclaude asks check --stdin --source <source>` under `timeout 4`.
# Mode: off, log, warn (default) or enforce. In warn a PreToolUse finding prints one
# `additionalContext` note and nothing is ever denied or blocked; log only logs. enforce is the
# owner's switch (this script never writes the mode file and never selects enforce by itself).
# Every failure to check (no jq, no superclaude, a timeout, bad output) is `unavailable`: one log
# line when the log is writable, nothing printed, exit 0. Every exit status is 0.
# Log: ~/.claude/state/ask-check/log.jsonl, one JSON line per checked ask: ts, event, session_id,
# agent_type, mode, result, findings (ids only) and first_line (cut to 120 characters). No other
# ask text is written. The file is renamed to log.jsonl.1 when it is over 1,048,576 bytes.
# ask-format-check-version: 1
# Design: .dev/issues/1298/design-spec.md section 3.5.

# 1. Settings
export LC_ALL=C
export TZ=UTC
set -u -o pipefail
set -f
umask 077
exec 2>/dev/null

# The keywords of the unmarked-ask heuristic (FR-027), separated by |. A message qualifies when
# one of its last three non-blank lines holds a question mark and one of these (any letter case).
ASK_CHECK_HEURISTIC_KEYWORDS='should I|do you want|which|approve|confirm|your call|decision|OQ'

# This hook never fails a tool call or a stop: any exit status becomes 0.
ask_on_exit() {
    trap - EXIT
    exit 0
}
trap ask_on_exit EXIT

# 2. Input (read once) and the first checks
ASK_INPUT=$(cat)
[ -n "${HOME:-}" ] || exit 0
ASK_EVENT=${1:-}

# 3. Mode resolver (design section 3.5). First hit wins: the file holding off; the variable;
#    the file holding log, warn or enforce; warn. An invalid or unreadable value is log. A
#    variable that is set but empty counts as unset. A symlinked mode file is unreadable.
ASK_STATE_DIR="$HOME/.claude/state/ask-check"
ASK_MODE_FILE="$ASK_STATE_DIR/mode"
ASK_MODE=warn
ASK_FILE_STATE=absent
ASK_FILE_VALUE=

ask_read_mode_file() {
    local line=
    if [ -L "$ASK_MODE_FILE" ]; then
        ASK_FILE_STATE=unreadable
    elif [ -e "$ASK_MODE_FILE" ]; then
        if [ -f "$ASK_MODE_FILE" ] && [ -r "$ASK_MODE_FILE" ]; then
            IFS= read -r -n 65 line <"$ASK_MODE_FILE" || true
            # A first line longer than 64 characters is not a mode: never read a prefix of it.
            [ "${#line}" -le 64 ] || line='?'
            line=${line%"${line##*[![:space:]]}"}
            ASK_FILE_VALUE=$line
            ASK_FILE_STATE=ok
        else
            ASK_FILE_STATE=unreadable
        fi
    fi
}

ask_resolve_mode() {
    local envv=${SUPERCLAUDE_ASK_CHECK:-}
    ask_read_mode_file
    if [ "$ASK_FILE_STATE" = ok ] && [ "$ASK_FILE_VALUE" = off ]; then
        ASK_MODE=off
        return 0
    fi
    if [ -n "$envv" ]; then
        case $envv in
        off | log | warn | enforce) ASK_MODE=$envv ;;
        *) ASK_MODE=log ;;
        esac
        return 0
    fi
    case $ASK_FILE_STATE in
    ok)
        case $ASK_FILE_VALUE in
        log | warn | enforce) ASK_MODE=$ASK_FILE_VALUE ;;
        *) ASK_MODE=log ;;
        esac
        ;;
    unreadable) ASK_MODE=log ;;
    esac
}

ask_resolve_mode
[ "$ASK_MODE" != off ] || exit 0

ASK_HAVE_JQ=0
command -v jq >/dev/null 2>&1 && ASK_HAVE_JQ=1

# 3b. The event. Without an argument (UNVERIFIED whether Claude Code passes one) it comes from
#     the payload, which needs jq.
if [ -z "$ASK_EVENT" ] && [ "$ASK_HAVE_JQ" = 1 ]; then
    case $(printf '%s' "$ASK_INPUT" | jq -r '.hook_event_name // empty') in
    Stop) ASK_EVENT=stop ;;
    SubagentStop) ASK_EVENT=subagent-stop ;;
    PreToolUse) ASK_EVENT=pre-tool ;;
    esac
fi
case $ASK_EVENT in
stop | subagent-stop | pre-tool) ;;
*) exit 0 ;;
esac

# 4. The cheap filter: raw string tests, before any jq or Python. The strings hold no quote,
#    backslash or control character, so JSON escaping never splits them; the check decides.
ASK_MARKED=0
ASK_EDIT_PROBE=0
case $ASK_EVENT in
pre-tool)
    case $ASK_INPUT in
    *'DECISION NEEDED:'* | *AskUserQuestion* | *'ask_format:'*) ;;
    # An Edit that changes only a field of an existing ask file carries neither string: let it reach
    # the jq step, which checks the target file's head (no Python for any other file).
    *'"Edit"'*)
        [ "$ASK_HAVE_JQ" = 1 ] || exit 0
        ASK_EDIT_PROBE=1
        ;;
    *orchestration*)
        case $ASK_INPUT in
        *ask*) ;;
        *) exit 0 ;;
        esac
        ;;
    *) exit 0 ;;
    esac
    ;;
stop)
    case $ASK_INPUT in
    *'DECISION NEEDED:'*) ASK_MARKED=1 ;;
    esac
    ;;
subagent-stop)
    case $ASK_INPUT in
    *'DECISION NEEDED:'*) ASK_MARKED=1 ;;
    *) exit 0 ;;
    esac
    ;;
esac

# 5. The log: one JSON line per checked ask. Every write is guarded; a failure is ignored.
printf -v ASK_NOW '%(%Y-%m-%dT%H:%M:%SZ)T' -1
ASK_LOG="$ASK_STATE_DIR/log.jsonl"
ASK_LOG_MAX=1048576

ask_append_log() {
    local row=$1 size
    [ -n "$row" ] || return 0
    [ ! -L "$ASK_STATE_DIR" ] || return 0
    mkdir -p "$ASK_STATE_DIR" 2>/dev/null || return 0
    [ -d "$ASK_STATE_DIR" ] && [ ! -L "$ASK_STATE_DIR" ] || return 0
    [ ! -L "$ASK_LOG" ] || return 0
    if [ -f "$ASK_LOG" ]; then
        size=$(stat -c %s "$ASK_LOG" 2>/dev/null) || size=0
        [[ $size =~ ^[0-9]+$ ]] || size=0
        if [ "$size" -gt "$ASK_LOG_MAX" ]; then
            [ ! -L "$ASK_LOG.1" ] || rm -f "$ASK_LOG.1"
            mv -f "$ASK_LOG" "$ASK_LOG.1" 2>/dev/null || return 0
        fi
    fi
    printf '%s\n' "$row" >>"$ASK_LOG" 2>/dev/null || return 0
}

# One log line from the pieces: result, findings as a JSON array, first line (cut to 120).
ask_log_row() {
    local result=$1 ids=$2 first=$3
    [ "$ASK_HAVE_JQ" = 1 ] || return 0
    ask_append_log "$(jq -nc --arg ts "$ASK_NOW" --arg ev "$ASK_EVENT" --arg sid "$ASK_SID" \
        --arg ag "$ASK_AGENT" --arg mode "$ASK_MODE" --arg res "$result" --argjson ids "$ids" \
        --arg first "$first" \
        '{ts: $ts, event: $ev, session_id: $sid, agent_type: $ag, mode: $mode, result: $res,
          findings: $ids, first_line: ($first | .[0:120])}')"
}

ASK_SID=
ASK_AGENT=

# 6. Without jq nothing can be read from the payload: `unavailable`, logged by hand (every value
#    in the line is a fixed word), nothing printed.
if [ "$ASK_HAVE_JQ" != 1 ]; then
    if [ "$ASK_EVENT" = pre-tool ] || [ "$ASK_MARKED" = 1 ]; then
        ask_append_log "$(printf '{"ts":"%s","event":"%s","session_id":"","agent_type":"","mode":"%s","result":"unavailable","findings":[],"first_line":""}' "$ASK_NOW" "$ASK_EVENT" "$ASK_MODE")"
    fi
    exit 0
fi

# 7. Fields of the payload, one jq call, NUL separated: ok marker, session id, agent type, tool
#    name, stop_hook_active, last message, and the text a pre-tool call is checked on.
ASK_OK=
ASK_TOOL=
ASK_STOP_ACTIVE=false
ASK_MESSAGE=
ASK_TEXT=
{
    IFS= read -r -d '' ASK_OK
    IFS= read -r -d '' ASK_SID
    IFS= read -r -d '' ASK_AGENT
    IFS= read -r -d '' ASK_TOOL
    IFS= read -r -d '' ASK_STOP_ACTIVE
    IFS= read -r -d '' ASK_MESSAGE
    IFS= read -r -d '' ASK_TEXT
} < <(printf '%s' "$ASK_INPUT" | jq -j '
    def s: if type == "string" then . else "" end;
    if type != "object" then empty else
    ["ok",
     (.session_id | s),
     (.agent_type | s),
     (.tool_name | s),
     (if .stop_hook_active == true then "true" else "false" end),
     (.last_assistant_message | s),
     ((.tool_input // {}) as $in
      | (.tool_name // "") as $t
      | if $t == "Bash" then ($in.command | s)
        elif $t == "AskUserQuestion" then ($in | tojson)
        elif $t == "Write" then ({file_path: $in.file_path, content: $in.content} | tojson)
        elif $t == "Edit" then ({file_path: $in.file_path, old_string: $in.old_string, new_string: $in.new_string, root: (.cwd | s)} | tojson)
        else "" end)
    ] | map(. + "\u0000") | add end' 2>/dev/null)
ASK_SID=${ASK_SID:0:128}
ASK_AGENT=${ASK_AGENT:0:128}

if [ "$ASK_OK" != ok ]; then
    ask_log_row unavailable '[]' ''
    exit 0
fi

# True when the Edit's target lies inside the session's working directory, is a regular file (never a
# symlink) and its first 4 KiB holds `ask_format:`. This runs before the permission prompt, so a file
# outside the working directory is never opened, and nothing here is shown to the caller.
ask_edit_in_ask_file() {
    local path root real real_root head
    path=$(printf '%s' "$ASK_TEXT" | jq -r '.file_path // empty' 2>/dev/null) || return 1
    root=$(printf '%s' "$ASK_TEXT" | jq -r '.root // empty' 2>/dev/null) || return 1
    [ -n "$path" ] && [ -n "$root" ] || return 1
    real=$(realpath -- "$path" 2>/dev/null) || return 1
    real_root=$(realpath -- "$root" 2>/dev/null) || return 1
    real_root=${real_root%/} # a root of "/" becomes "", so the pattern below is "/*"
    case $real in
    "$real_root"/*) ;;
    *) return 1 ;;
    esac
    [ -f "$real" ] && [ ! -L "$path" ] || return 1
    head=$(head -c 4096 -- "$real" 2>/dev/null) || return 1
    case $head in
    *'ask_format:'*) return 0 ;;
    esac
    return 1
}

# 8. What is checked, and with which source.
ASK_SOURCE=
ASK_CHECK_TEXT=
case $ASK_EVENT in
pre-tool)
    case $ASK_TOOL in
    Bash)
        # Only an Orca ask is checked (FR-021). A command with "orchestration" ends here, before
        # any Python, only when it cannot hold a question: no quote, no backslash, no --question
        # and no "ask" except right after the letter t (task-list, task-create). Every other
        # Bash call without "orchestration" ends here too.
        case $ASK_TEXT in
        *orchestration*)
            case $ASK_TEXT in
            *\'* | *\"* | *\\* | *--question* | ask* | *[!t]ask*) ;;
            *) exit 0 ;;
            esac
            ;;
        *) exit 0 ;;
        esac
        ASK_SOURCE=bash
        ;;
    AskUserQuestion) ASK_SOURCE=ask-user ;;
    Write) ASK_SOURCE=write ;;
    Edit)
        if [ "$ASK_EDIT_PROBE" = 1 ]; then ask_edit_in_ask_file || exit 0; fi
        ASK_SOURCE=edit
        ;;
    *) exit 0 ;;
    esac
    ASK_CHECK_TEXT=$ASK_TEXT
    ;;
stop | subagent-stop)
    ASK_SOURCE=$ASK_EVENT
    ASK_CHECK_TEXT=$ASK_MESSAGE
    ;;
esac

# 9. A Stop message with no marker: the unmarked-ask heuristic (FR-027), shell only. It writes one
#    `heuristic` log line and nothing else.
ask_heuristic() {
    local line last=() kept=() joined= first= from
    while IFS= read -r line; do
        [[ $line =~ [^[:space:]] ]] && last+=("$line")
    done <<<"$ASK_MESSAGE"
    [ "${#last[@]}" -gt 0 ] || return 0
    from=$((${#last[@]} - 3))
    [ "$from" -ge 0 ] || from=0
    kept=("${last[@]:from:3}")
    printf -v joined '%s\n' "${kept[@]}"
    [[ $joined == *'?'* ]] || return 0
    shopt -s nocasematch
    if [[ $joined =~ ($ASK_CHECK_HEURISTIC_KEYWORDS) ]]; then
        shopt -u nocasematch
        first=${kept[${#kept[@]} - 1]}
        ask_log_row heuristic '[]' "$first"
    fi
    shopt -u nocasematch
}

if [ "$ASK_EVENT" = stop ] && [ "$ASK_MARKED" = 0 ]; then
    ask_heuristic
    exit 0
fi

# 10. The check. Any missing tool, timeout, non-zero exit or unusable answer is `unavailable`.
ASK_RESULT=unavailable
ASK_IDS='[]'
ASK_HARD=false
ASK_FIRST=
ASK_BLOCKS=0
ASK_REFUSAL=

ask_run_check() {
    local out rc
    command -v superclaude >/dev/null 2>&1 || return 1
    if command -v timeout >/dev/null 2>&1; then
        out=$(printf '%s' "$ASK_CHECK_TEXT" | timeout 4 superclaude asks check --stdin --source "$ASK_SOURCE")
    else
        out=$(printf '%s' "$ASK_CHECK_TEXT" | superclaude asks check --stdin --source "$ASK_SOURCE")
    fi
    rc=$?
    [ "$rc" -eq 0 ] || return 1
    printf '%s' "$out" | jq -e '.result | IN("valid", "invalid", "unavailable")' >/dev/null 2>&1 || return 1
    {
        IFS= read -r -d '' ASK_RESULT
        IFS= read -r -d '' ASK_IDS
        IFS= read -r -d '' ASK_HARD
        IFS= read -r -d '' ASK_FIRST
        IFS= read -r -d '' ASK_BLOCKS
        IFS= read -r -d '' ASK_REFUSAL
    } < <(printf '%s' "$out" | jq -j '
        def s: if type == "string" then . else "" end;
        ((.findings // []) | map(select(type == "object"))) as $f
        | [.result,
           ($f | map(.id | s) | tojson),
           (if .result == "invalid" or ($f | any(.hard == true)) then "true" else "false" end),
           (.first_line | s),
           ((.blocks // 0) | tostring),
           (if (.refusal | s) != "" then .refusal
            elif ($f | length) > 0 then "ask-format: " + ($f | map("\(.id | s): \(.text | s)") | join("; "))
            else "" end)
          ] | map(. + "\u0000") | add')
    [[ $ASK_BLOCKS =~ ^[0-9]+$ ]] || ASK_BLOCKS=0
    return 0
}

if ! ask_run_check; then
    ASK_RESULT=unavailable
    ASK_IDS='[]'
    ASK_FIRST=
    ask_log_row unavailable '[]' ''
    exit 0
fi
[ "$ASK_RESULT" != unavailable ] || {
    ask_log_row unavailable '[]' ''
    exit 0
}

# Nothing was found to check (no block and no finding): no log line, no output.
if [ "$ASK_BLOCKS" = 0 ] && [ "$ASK_IDS" = '[]' ] && [ "$ASK_RESULT" = valid ]; then
    exit 0
fi
ask_log_row "$ASK_RESULT" "$ASK_IDS" "$ASK_FIRST"

# 11. What each mode prints. Findings = an invalid result or any finding id.
ASK_HAS_FINDINGS=false
{ [ "$ASK_RESULT" = invalid ] || [ "$ASK_IDS" != '[]' ]; } && ASK_HAS_FINDINGS=true
[ "$ASK_HAS_FINDINGS" = true ] || exit 0
[ -n "$ASK_REFUSAL" ] || ASK_REFUSAL='ask-format: this question does not match the ask block.'

case $ASK_EVENT in
pre-tool)
    case $ASK_MODE in
    warn)
        jq -nc --arg t "$ASK_REFUSAL" '{hookSpecificOutput: {hookEventName: "PreToolUse", additionalContext: $t}}'
        ;;
    enforce)
        if [ "$ASK_HARD" = true ]; then
            jq -nc --arg t "$ASK_REFUSAL" '{hookSpecificOutput: {hookEventName: "PreToolUse", permissionDecision: "deny", permissionDecisionReason: $t}}'
        else
            jq -nc --arg t "$ASK_REFUSAL" '{hookSpecificOutput: {hookEventName: "PreToolUse", additionalContext: $t}}'
        fi
        ;;
    esac
    ;;
stop)
    # Only enforce can block, only once per stop chain, and only for a hard finding.
    if [ "$ASK_MODE" = enforce ] && [ "$ASK_STOP_ACTIVE" != true ] && [ "$ASK_HARD" = true ]; then
        jq -nc --arg t "$ASK_REFUSAL" '{decision: "block", reason: $t}'
    fi
    ;;
esac
exit 0
