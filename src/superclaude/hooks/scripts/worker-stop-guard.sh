#!/bin/bash
# Worker Stop guard, issue 950, work package W1: the log-only skeleton.
# Registered on Stop. It never blocks a stop, never calls Orca and never sends an
# Orca message: stdout stays empty and every exit status is 0. The only thing it
# may do is append one log row for a session that has an Orca terminal handle.
# worker-stop-guard-version: 1
# Design: .dev/issues/950/worker-design/design-report.md (row W1, K1 K2 K3 K10).

# 1. Settings
export LC_ALL=C
export TZ=UTC
set -u -o pipefail
set -f
umask 077
exec 2>/dev/null

WSG_T0=${EPOCHREALTIME:-}

# This hook never fails a stop: any exit status, including an unset variable or a
# failed command, becomes 0.
wsg_on_exit() {
    trap - EXIT
    exit 0
}
trap wsg_on_exit EXIT

# 2. Input (read once) and the cheapest filter: no Orca terminal handle, no work.
WSG_INPUT=$(cat)
[ -n "${ORCA_TERMINAL_HANDLE:-}" ] || exit 0
[ -n "${HOME:-}" ] || exit 0

# 3. Mode resolver (requirements lines 213 to 226). First hit wins:
#    file holding off; the variable; the file with log or enforce; log.
#    An invalid or unreadable value is log, never off and never enforce.
#    A variable that is set but empty counts as unset (owner decision, issue 950 PR 981).
WSG_STATE_DIR="$HOME/.claude/state/worker-stop"
WSG_MODE_FILE="$WSG_STATE_DIR/mode"
WSG_MODE=log
WSG_MODE_SOURCE=default
WSG_MODE_REASON=
WSG_FILE_STATE=absent
WSG_FILE_VALUE=

wsg_read_mode_file() {
    local line=
    if [ -L "$WSG_MODE_FILE" ]; then
        WSG_FILE_STATE=unreadable
    elif [ -e "$WSG_MODE_FILE" ]; then
        if [ -f "$WSG_MODE_FILE" ] && [ -r "$WSG_MODE_FILE" ]; then
            IFS= read -r -n 65 line <"$WSG_MODE_FILE" || true
            # A first line longer than 64 characters is not a mode: never read a prefix of it.
            [ "${#line}" -le 64 ] || line='?'
            line=${line%"${line##*[![:space:]]}"}
            WSG_FILE_VALUE=$line
            WSG_FILE_STATE=ok
        else
            WSG_FILE_STATE=unreadable
        fi
    fi
}

wsg_resolve_mode() {
    local envv=${SUPERCLAUDE_WORKER_STOP_GUARD:-}
    wsg_read_mode_file
    if [ "$WSG_FILE_STATE" = ok ] && [ "$WSG_FILE_VALUE" = off ]; then
        WSG_MODE=off
        WSG_MODE_SOURCE=file
        return 0
    fi
    if [ -n "$envv" ]; then
        WSG_MODE_SOURCE=env
        case $envv in
        off | log | enforce) WSG_MODE=$envv ;;
        *)
            WSG_MODE=log
            WSG_MODE_REASON=mode_invalid
            ;;
        esac
        return 0
    fi
    case $WSG_FILE_STATE in
    ok)
        WSG_MODE_SOURCE=file
        case $WSG_FILE_VALUE in
        log | enforce) WSG_MODE=$WSG_FILE_VALUE ;;
        *)
            WSG_MODE=log
            WSG_MODE_REASON=mode_invalid
            ;;
        esac
        ;;
    unreadable)
        WSG_MODE=log
        WSG_MODE_SOURCE=file
        WSG_MODE_REASON=mode_invalid
        ;;
    esac
}

wsg_resolve_mode
[ "$WSG_MODE" != off ] || exit 0

# 4. Payload filters. With no jq the payload is not parsed and the run goes on.
WSG_HAVE_JQ=0
command -v jq >/dev/null 2>&1 && WSG_HAVE_JQ=1
WSG_PAYLOAD_OK=0
WSG_STOP_ACTIVE=missing
if [ "$WSG_HAVE_JQ" = 1 ]; then
    if printf '%s' "$WSG_INPUT" | jq -e 'type == "object"' >/dev/null 2>&1; then
        WSG_PAYLOAD_OK=1
        WSG_FIELDS=$(printf '%s' "$WSG_INPUT" | jq -r '[
            (.stop_hook_active | if type == "boolean" then tostring else "bad" end),
            (.agent_id | if type == "string" and . != "" then "yes" else "no" end)
        ] | join(" ")')
        WSG_STOP_ACTIVE=${WSG_FIELDS%% *}
        WSG_AGENT=${WSG_FIELDS##* }
        # Stop hook already active (E1) or a subagent payload (E2): allow, no write.
        [ "$WSG_STOP_ACTIVE" != true ] || exit 0
        [ "$WSG_AGENT" != yes ] || exit 0
    fi
fi

# 5. Facts for the row. Names only: payload field names and the names of ORCA_* and
#    CLAUDE_CODE_* variables, never their values. The one value taken from the
#    environment is CLAUDE_CODE_SESSION_ID, and only when it matches the id pattern.
WSG_ID_RE='^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$'
printf -v WSG_NOW '%(%Y-%m-%dT%H:%M:%SZ)T' -1

WSG_ELAPSED=null
if [[ $WSG_T0 =~ ^[0-9]+\.[0-9]+$ && ${EPOCHREALTIME:-} =~ ^[0-9]+\.[0-9]+$ ]]; then
    WSG_T1=${EPOCHREALTIME/./}
    WSG_T0I=${WSG_T0/./}
    WSG_ELAPSED=$(((WSG_T1 - WSG_T0I) / 1000))
    [ "$WSG_ELAPSED" -ge 0 ] || WSG_ELAPSED=null
fi

WSG_MTIME=null
if [ "$WSG_FILE_STATE" = ok ]; then
    WSG_MTIME_RAW=$(stat -c %Y "$WSG_MODE_FILE" 2>/dev/null) || WSG_MTIME_RAW=
    [[ $WSG_MTIME_RAW =~ ^[0-9]+$ ]] && WSG_MTIME=$WSG_MTIME_RAW
fi

WSG_ORCA_ON_PATH=no
command -v orca >/dev/null 2>&1 && WSG_ORCA_ON_PATH=yes

WSG_ESID=
if [[ ${CLAUDE_CODE_SESSION_ID:-} =~ $WSG_ID_RE ]]; then
    WSG_ESID=$CLAUDE_CODE_SESSION_ID
fi

# Names of exported variables with a prefix, sorted, at most 64, as a JSON array.
wsg_env_names() {
    local n names=()
    while IFS= read -r n; do
        case $n in
        "$1"*)
            [[ $n =~ ^[A-Za-z0-9_]{1,64}$ ]] && names+=("$n")
            ;;
        esac
    done < <(compgen -e)
    jq -nc '$ARGS.positional | sort | .[0:64]' --args ${names[@]+"${names[@]}"}
}

# 6. The decision log: one JSON line per handled Stop, appended under the state
#    folder. Every write is guarded; a failure is ignored and the stop is allowed.
# Rotation has no lock. The log is first moved to a private name (mv -n never replaces a
# file) and only then measured: a file that is still over the limit becomes an archive
# named decisions.jsonl.<epoch seconds>-<process id>; a small one (another session rotated
# first and this one caught its new log) is appended back to the log, so no row is lost
# and no small archive is ever made. Only the two newest archives are kept; deleting an
# old one is safe to repeat, and an archive is never replaced.
# shortcut: archives are ordered by the epoch in their name, so a clock set backwards can
# delete a newer archive first; a session killed between the two moves leaves its private
# file (decisions.jsonl.tmp-<id>) behind. Upgrade when exact retention matters.
wsg_rotate() {
    local log=$1 size now tmp="$1.tmp-$$" f i
    local -a archives=()
    mv -n -- "$log" "$tmp" || return 0
    size=$(stat -c %s "$tmp" 2>/dev/null) || size=0
    if ! [[ $size =~ ^[0-9]+$ ]] || [ "$size" -lt 1048576 ]; then
        cat -- "$tmp" >>"$log" && rm -f -- "$tmp"
        return 0
    fi
    printf -v now '%(%s)T' -1
    mv -n -- "$tmp" "$log.$now-$$" || return 0
    set +f
    for f in "$log".*; do
        [[ $f =~ \.[0-9]+(-[0-9]+)?$ ]] && archives+=("$f")
    done
    set -f
    for ((i = 0; i < ${#archives[@]} - 2; i++)); do
        rm -f -- "${archives[i]}"
    done
    return 0
}

wsg_append() {
    local row=$1 dir=$WSG_STATE_DIR log size
    [ -n "$row" ] || return 0
    [ ! -L "$dir" ] || return 0
    mkdir -p "$dir" || return 0
    [ -d "$dir" ] && [ ! -L "$dir" ] || return 0
    log="$dir/decisions.jsonl"
    [ ! -L "$log" ] || return 0
    if [ -e "$log" ]; then
        [ -f "$log" ] || return 0
        size=$(stat -c %s "$log" 2>/dev/null) || size=
        if [[ $size =~ ^[0-9]+$ ]] && [ "$size" -ge 1048576 ]; then
            wsg_rotate "$log"
        fi
    fi
    printf '%s\n' "$row" >>"$log" || true
}

if [ "$WSG_HAVE_JQ" = 0 ]; then
    WSG_ROW=$(printf '{"version":1,"time":"%s","mode":"%s","mode_source":"%s","decision":"allow","reason_code":"jq_missing","orca_on_path":"%s"}' \
        "$WSG_NOW" "$WSG_MODE" "$WSG_MODE_SOURCE" "$WSG_ORCA_ON_PATH")
else
    WSG_FACTS='{"sid":null,"hev":null,"keys":[]}'
    WSG_REASON=ok
    if [ "$WSG_PAYLOAD_OK" = 1 ]; then
        # jq's $ also matches before a trailing newline, so the patterns end in \z.
        WSG_FACTS=$(printf '%s' "$WSG_INPUT" | jq -c --arg re "${WSG_ID_RE%\$}\\z" '{
            sid: (.session_id | if type == "string" and test($re) then . else null end),
            hev: (.hook_event_name | if type == "string" and test("^[A-Za-z]{1,32}\\z") then . else null end),
            keys: ([keys[] | select(test("^[A-Za-z0-9_]{1,64}\\z"))] | .[0:64])
        }') || WSG_FACTS='{"sid":null,"hev":null,"keys":[]}'
    fi
    if [ "$WSG_PAYLOAD_OK" != 1 ] || [ "$WSG_STOP_ACTIVE" != false ]; then
        WSG_REASON=payload_malformed
    elif [ -n "$WSG_MODE_REASON" ]; then
        WSG_REASON=$WSG_MODE_REASON
    fi
    WSG_ROW=$(jq -nc \
        --arg time "$WSG_NOW" --arg mode "$WSG_MODE" --arg msrc "$WSG_MODE_SOURCE" \
        --argjson mtime "$WSG_MTIME" --arg reason "$WSG_REASON" --argjson facts "$WSG_FACTS" \
        --argjson elapsed "$WSG_ELAPSED" --arg esid "$WSG_ESID" --arg orca "$WSG_ORCA_ON_PATH" \
        --argjson eo "$(wsg_env_names ORCA_)" --argjson ec "$(wsg_env_names CLAUDE_CODE_)" '{
            version: 1,
            time: $time,
            session_id: $facts.sid,
            payload_session_id: $facts.sid,
            task_id: null,
            dispatch_id: null,
            mode: $mode,
            mode_source: $msrc,
            mode_file_mtime: $mtime,
            signals: {identity: "unknown", settled: "unknown", fenced: "unknown",
                      pending_ask: "unknown", interrupt: "unknown"},
            decision: "allow",
            reason_code: $reason,
            blocks: null,
            elapsed_ms: $elapsed,
            orca_exit: null,
            ask_message_id: null,
            env_session_id: (if $esid == "" then null else $esid end),
            hook_event_name: $facts.hev,
            payload_keys: $facts.keys,
            orca_on_path: $orca,
            env_orca: $eo,
            env_claude_code: $ec
        }') || WSG_ROW=
fi
wsg_append "$WSG_ROW"
exit 0
