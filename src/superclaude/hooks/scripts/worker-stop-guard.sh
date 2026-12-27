#!/bin/bash
# Worker Stop guard (issues 950 and 1305): logs each stop of an Orca worker; blocks only in enforce.
# Registered on Stop. Its only Orca call is the read-only `orca orchestration worker-list`
# (R-1), asked of the program found as orca first and, when that is absent or shows no open
# task, as orca-ide. The session counts as a worker only when the newest row for this
# terminal's handle shows an open dispatch; any other outcome (no row, an Orca error, a
# timeout) is unknown and the stop is allowed (R-2). In off and log mode stdout stays empty
# and the log row carries would_block; only enforce can print one block object, at most twice
# per dispatch (R-4). It sends no Orca message and reads no transcript (R-3). Exit status 0.
# worker-stop-guard-version: 4
# Default mode: log. Switching to enforce is the owner's step, see .dev/issues/1305/rollout.md.
# Design: .dev/issues/950/worker-design/design-report.md (K1 K2 K3 K10; identity narrowed to one source).

# 1. Settings
export LC_ALL=C
export TZ=UTC
set -u -o pipefail
set -f
umask 077
exec 2>/dev/null

# dispatchStatus values of an open dispatch in Orca's worker-list (R-1), space separated.
WSG_OPEN_STATUSES="dispatched"

# The reason printed with a block (enforce mode only): one fixed text, no variable part.
# It answers "yes, carry on" only for the two low-risk step kinds below, sends anything
# else to ask, and never speaks of a permission prompt or a merge. Keep it free of
# apostrophes and backticks so the single quotes hold.
WSG_BLOCK_TEXT='Your Orca task is still open and you have not reported. If you stopped to ask whether you may take a low-risk step, the answer is yes, carry on, for exactly these steps: writing or updating your own report, notes or result files inside your worktree, as your instructions already say; and read-only checks (reading files, git status, git log, running tests). For anything else, such as commits, pushes, deletes, installs, writes outside your worktree, or anything sent to an outside service, use ask and wait for the answer from the coordinator. Run the next Command: line, or send worker_done when you are finished. If worker_done was already sent, answer with one line and stop. If an ask timed out, resume it with the --resume option of the ask command and the message id you were given.'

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

# 4b. Worker identity from one source (R-1 to R-3): Orca's worker-list. The newest row
#     for this terminal's handle decides: open means identity yes, anything else
#     (no row, a closed row, a missing tool, an Orca error, a timeout, an answer that
#     is not accepted) means unknown. Read-only, no retry, no transcript. The deadline
#     is 4 s from the script start; each call gets min(2.5, remaining - 0.5) s plus a
#     0.5 s kill-after, and is skipped when under 1 s remains.
#     shortcut: an open dispatch is only the status in WSG_OPEN_STATUSES (top of the
#     script; observed on a live row, see tests/hooks/fixtures/worker_stop/README.md);
#     add a status there if Orca adds one.
#     The Orca program is installed as orca, as orca-ide, or as both. orca is asked first,
#     exactly as before; orca-ide is asked second, and only when orca is absent or did not
#     show an open dispatch, inside the same 4 s deadline. When neither shows one, the row
#     keeps the result of the first program that was asked.
#     shortcut: orca keeps its full time limit, so where orca hangs orca-ide gets about 1
#     second, or no call at all when orca ignores the stop signal or
#     answers its pages slowly, and a slow orca-ide then
#     ends as unknown and the stop is allowed; split the time between the two names if a
#     machine with a hanging orca and a working orca-ide ever needs the guard.
WSG_IDENT=unknown
WSG_IDENT_REASON=not_checked
WSG_TASK_ID=
WSG_DISPATCH_ID=
WSG_ORCA_EXIT=null
WSG_PAGE=
WSG_ORCA_BIN=orca

wsg_elapsed_ms() {
    local t1 t0i
    if [[ $WSG_T0 =~ ^[0-9]+\.[0-9]+$ && ${EPOCHREALTIME:-} =~ ^[0-9]+\.[0-9]+$ ]]; then
        t1=${EPOCHREALTIME/./}
        t0i=${WSG_T0/./}
        echo $(((t1 - t0i) / 1000))
    else
        echo 0
    fi
}

# One worker-list call (page cursor in $1, may be empty). Sets WSG_PAGE and
# WSG_ORCA_EXIT; returns 0 only for an accepted answer, else sets WSG_IDENT_REASON.
wsg_worker_list() {
    local rem t out rc args
    rem=$((4000 - $(wsg_elapsed_ms)))
    if [ "$rem" -lt 1000 ]; then
        WSG_IDENT_REASON=deadline
        return 1
    fi
    t=$((rem - 500))
    [ "$t" -le 2500 ] || t=2500
    args=(orchestration worker-list --limit 20 --json)
    [ -z "$1" ] || args+=(--cursor "$1")
    out=$(
        timeout -k 0.5 "$(printf '%d.%03d' $((t / 1000)) $((t % 1000)))" "$WSG_ORCA_BIN" "${args[@]}" | head -c 262144
        exit "${PIPESTATUS[0]}"
    )
    rc=$?
    WSG_ORCA_EXIT=$rc
    case $rc in
    0) ;;
    124 | 137)
        WSG_IDENT_REASON=orca_timeout
        return 1
        ;;
    *)
        WSG_IDENT_REASON=orca_exit_nonzero
        return 1
        ;;
    esac
    if ! printf '%s' "$out" | jq -e '.ok == true and (.result.workers | type) == "array"' >/dev/null 2>&1; then
        WSG_IDENT_REASON=orca_json_bad
        return 1
    fi
    WSG_PAGE=$out
}

# Ask the program named in WSG_ORCA_BIN, at most three pages, for this terminal's row.
wsg_ask_program() {
    local cursor= page=0 line status task disp more
    while [ "$page" -lt 3 ]; do
        page=$((page + 1))
        wsg_worker_list "$cursor" || return 0
        line=$(printf '%s' "$WSG_PAGE" | jq -r --arg h "$ORCA_TERMINAL_HANDLE" '
            [.result.workers[] | select(.agentTerminalHandle == $h)] | first // empty
            | [(.dispatchStatus | tostring), (.taskId | tostring), (.dispatchId | tostring)] | join("\t")') || {
            WSG_IDENT_REASON=orca_json_bad
            return 0
        }
        if [ -n "$line" ]; then
            IFS=$'\t' read -r status task disp <<<"$line"
            if [[ " $WSG_OPEN_STATUSES " != *" $status "* ]]; then
                WSG_IDENT_REASON=row_not_open
            elif [[ $task =~ ^task_[0-9a-f]{12}$ && $disp =~ ^ctx_[0-9a-f]{12}$ ]]; then
                WSG_IDENT=yes
                WSG_TASK_ID=$task
                WSG_DISPATCH_ID=$disp
                WSG_IDENT_REASON=open_dispatch
            else
                WSG_IDENT_REASON=orca_json_bad
            fi
            return 0
        fi
        more=$(printf '%s' "$WSG_PAGE" | jq -r '.result.page.hasMore == true') || more=false
        cursor=$(printf '%s' "$WSG_PAGE" | jq -r '.result.page.nextCursor // empty') || cursor=
        if [ "$more" != true ] || [ -z "$cursor" ]; then
            WSG_IDENT_REASON=no_row
            return 0
        fi
    done
    WSG_IDENT_REASON=no_row
}

wsg_resolve_identity() {
    local have_orca=0 have_ide=0 reason1 exit1
    [ "$WSG_HAVE_JQ" = 1 ] && [ "$WSG_PAYLOAD_OK" = 1 ] && [ "$WSG_STOP_ACTIVE" = false ] || return 0
    command -v orca >/dev/null 2>&1 && have_orca=1
    command -v orca-ide >/dev/null 2>&1 && have_ide=1
    if [ "$have_orca$have_ide" = 00 ] || ! { command -v timeout && command -v head; } >/dev/null 2>&1; then
        WSG_IDENT_REASON=tool_missing
        return 0
    fi
    if [ "$have_orca" = 1 ]; then
        wsg_ask_program
        if [ "$WSG_IDENT" = yes ] || [ "$have_ide" = 0 ]; then
            return 0
        fi
        reason1=$WSG_IDENT_REASON
        exit1=$WSG_ORCA_EXIT
    fi
    WSG_ORCA_BIN=orca-ide
    wsg_ask_program
    # Neither shows an open dispatch: the row keeps what the first program answered.
    if [ "$have_orca" = 1 ] && [ "$WSG_IDENT" != yes ]; then
        WSG_IDENT_REASON=$reason1
        WSG_ORCA_EXIT=$exit1
    fi
}
wsg_resolve_identity

# A stop that enforce mode would block: an open dispatch row. The reservation below
# turns it false when the cap is reached or no slot could be made.
WSG_WOULD_BLOCK=null
[ "$WSG_IDENT" = yes ] && WSG_WOULD_BLOCK=true

# 4c. Block reservation (enforce only). A block is at most twice per dispatch: slot n is
#     the folder $WSG_STATE_DIR/blocks/<dispatch_id>.<n>, and a successful plain mkdir of
#     it is the reservation, so parallel stops cannot take the same slot. mkdir fails the
#     same way for a file, a folder and a symlink in the slot and stderr is discarded, so
#     an existing path (-e or -L) is the only "taken" test. Log mode and off never get here.
WSG_DECISION=allow
WSG_BLOCKS=null
WSG_RESERVE_REASON=

wsg_reserve() {
    local dir=$WSG_STATE_DIR/blocks n slot
    if [ -L "$WSG_STATE_DIR" ] || [ -L "$dir" ] || ! mkdir -p "$dir" || [ ! -d "$dir" ] || [ -L "$dir" ]; then
        WSG_WOULD_BLOCK=false
        WSG_RESERVE_REASON=reserve_failed
        return 0
    fi
    for n in 1 2; do
        slot=$dir/$WSG_DISPATCH_ID.$n
        if mkdir "$slot"; then
            WSG_DECISION=block
            WSG_BLOCKS=$n
            return 0
        fi
        if [ ! -e "$slot" ] && [ ! -L "$slot" ]; then
            WSG_WOULD_BLOCK=false
            WSG_RESERVE_REASON=reserve_failed
            return 0
        fi
    done
    WSG_WOULD_BLOCK=false
    WSG_BLOCKS=2
    WSG_RESERVE_REASON=cap_reached
}
if [ "$WSG_MODE" = enforce ] && [ "$WSG_IDENT" = yes ]; then
    wsg_reserve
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
{ command -v orca || command -v orca-ide; } >/dev/null 2>&1 && WSG_ORCA_ON_PATH=yes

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
#    folder. Every write is guarded; wsg_append returns non-zero when the row was not
#    written, and a stop whose row could not be written is allowed, never blocked.
# The log is a numbered series and no file is ever renamed, copied or truncated: the
# newest file is decisions.jsonl (number 0), then decisions.jsonl.1, .2 and so on. A stop
# appends to the highest-numbered file; when that file is at the limit it starts the next
# number instead. Sessions that start the same number together append to the same new
# file, and a session that opened an older file and writes late still appends to a file
# that exists, so no row is lost. Only the newest three numbers are kept; deleting an old
# file is safe to repeat.
# shortcut: a writer paused across two whole 1 MiB generations would write into a deleted
# file; upgrade if rows must survive that.
wsg_append() {
    local row=$1 dir=$WSG_STATE_DIR log size f g cur=0 i
    [ -n "$row" ] || return 1
    [ ! -L "$dir" ] || return 1
    mkdir -p "$dir" || return 1
    [ -d "$dir" ] && [ ! -L "$dir" ] || return 1
    set +f
    for f in "$dir"/decisions.jsonl.*; do
        [[ $f =~ \.jsonl\.([0-9]{1,6})$ ]] || continue
        g=$((10#${BASH_REMATCH[1]}))
        [ "$g" -le "$cur" ] || cur=$g
    done
    set -f
    if [ "$cur" -eq 0 ]; then log="$dir/decisions.jsonl"; else log="$dir/decisions.jsonl.$cur"; fi
    [ ! -L "$log" ] || return 1
    if [ -e "$log" ]; then
        [ -f "$log" ] || return 1
        size=$(stat -c %s "$log" 2>/dev/null) || size=
        if [[ $size =~ ^[0-9]+$ ]] && [ "$size" -ge 1048576 ]; then
            cur=$((cur + 1))
            log="$dir/decisions.jsonl.$cur"
            [ ! -L "$log" ] || return 1
            for ((i = cur > 8 ? cur - 8 : 0; i <= cur - 3; i++)); do
                if [ "$i" -eq 0 ]; then rm -f -- "$dir/decisions.jsonl"; else rm -f -- "$dir/decisions.jsonl.$i"; fi
            done
        fi
    fi
    printf '%s\n' "$row" >>"$log"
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
    [ -z "$WSG_RESERVE_REASON" ] || WSG_REASON=$WSG_RESERVE_REASON
    WSG_ROW=$(jq -nc \
        --arg time "$WSG_NOW" --arg mode "$WSG_MODE" --arg msrc "$WSG_MODE_SOURCE" \
        --argjson mtime "$WSG_MTIME" --arg reason "$WSG_REASON" --argjson facts "$WSG_FACTS" \
        --argjson elapsed "$WSG_ELAPSED" --arg esid "$WSG_ESID" --arg orca "$WSG_ORCA_ON_PATH" \
        --arg ident "$WSG_IDENT" --arg task "$WSG_TASK_ID" --arg disp "$WSG_DISPATCH_ID" \
        --arg ireason "$WSG_IDENT_REASON" --argjson oexit "$WSG_ORCA_EXIT" \
        --argjson wb "$WSG_WOULD_BLOCK" --arg decision "$WSG_DECISION" --argjson nblocks "$WSG_BLOCKS" \
        --argjson eo "$(wsg_env_names ORCA_)" --argjson ec "$(wsg_env_names CLAUDE_CODE_)" '{
            version: 1,
            time: $time,
            session_id: $facts.sid,
            payload_session_id: $facts.sid,
            task_id: (if $task == "" then null else $task end),
            dispatch_id: (if $disp == "" then null else $disp end),
            mode: $mode,
            mode_source: $msrc,
            mode_file_mtime: $mtime,
            signals: {identity: $ident, settled: "unknown", fenced: "unknown",
                      pending_ask: "unknown", interrupt: "unknown"},
            identity_reason: $ireason,
            decision: $decision,
            reason_code: $reason,
            blocks: $nblocks,
            would_block: $wb,
            elapsed_ms: $elapsed,
            orca_exit: $oexit,
            ask_message_id: null,
            env_session_id: (if $esid == "" then null else $esid end),
            hook_event_name: $facts.hev,
            payload_keys: $facts.keys,
            orca_on_path: $orca,
            env_orca: $eo,
            env_claude_code: $ec
        }') || WSG_ROW=
fi
WSG_LOGGED=1
wsg_append "$WSG_ROW" || WSG_LOGGED=0
# A block with no row would leave an enforced stop with no record, so a failed write
# allows the stop and gives the block slot back (rm -d removes an empty folder only).
if [ "$WSG_DECISION" = block ] && [ "$WSG_LOGGED" = 0 ]; then
    rm -d -- "$WSG_STATE_DIR/blocks/$WSG_DISPATCH_ID.$WSG_BLOCKS"
    WSG_DECISION=allow
fi
# The row is written first. A block is the only thing this script ever prints: one JSON
# line with the keys decision and reason, never continue.
if [ "$WSG_DECISION" = block ]; then
    jq -nc --arg reason "$WSG_BLOCK_TEXT" '{decision: "block", reason: $reason}'
fi
exit 0
