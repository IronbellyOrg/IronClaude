#!/bin/bash
# live-session.sh: drive the Coder test workspace and the Claude Code sessions that release
# testing opens on it through the workspace's paired Orca server.
# Usage   : USAGE_LINES below; every value comes from the caller (no workspace, environment or
#           repository name is held here, no secret is read). <block> is a local file of shell
#           lines; <env file> and <folder> are workspace paths; --path-first is relative to the folder.
# Output  : ready, setup and check print the update's or the block's text; open and send write the
#           screen to --out. Then one last line, exit 0 only for LIVE ready, setup, check, idle and
#           closed; the others are LIVE not_ready why=<update_failed|commit_differs|no_environment|
#           server_silent>, LIVE blocked, exited or timeout, and LIVE refuse <sessions_open|
#           not_scratch|ssh_failed|not_opened|orca_failed>: <text>. A usage error exits 2.
# Contract: sessions start only with orca agent launch --agent claude --surface terminal; --shell
#           (orca terminal create) only for G01 Step 8 and G17 Step 14, which set the environment
#           Claude starts with. send and close act only on a handle open recorded in the run file
#           below; ready refuses while it holds one and never changes the template's active version.
# Bounds  : seconds below; test-only settings RELEASE_TESTING_LIVE_IDLE_BOUND, _READY_BOUND,
#           _FORWARD_BOUND and _POLL shorten them.
# Site    : the installed commit is the git_sha= line of /etc/aidev02/ironclaude-provenance on
#           the workspace, and the paired Orca server listens there on port 6768.
# Site    : works only in a checkout of the IronbellyOrg/IronClaude repository and on its Coder site.

set -f -u -o pipefail # -f: the ? names in TAKES must never match files

SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# shellcheck source=common.sh
. "$SELF_DIR/common.sh"
USAGE_LINES=(
    'usage: live-session.sh ready --workspace <ws> --environment <name> --head <40 hex> --version <template version>'
    '       live-session.sh setup --workspace <ws> --environment <name> --file <block> [--source <env file>] [--path-first <dir>]'
    '       live-session.sh check --workspace <ws> --file <block> [--source <env file>]'
    '       live-session.sh open --environment <name> --folder <folder> --line <text> --out <screen file> [--shell]'
    '       live-session.sh send --environment <name> --terminal <handle> --line <text> --out <screen file>'
    '       live-session.sh close --environment <name> --terminal <handle>'
)

# the bounds, in seconds (the idle wait is per line, asked in steps of 600)
IDLE_BOUND=${RELEASE_TESTING_LIVE_IDLE_BOUND:-10800} READY_BOUND=${RELEASE_TESTING_LIVE_READY_BOUND:-900}
FORWARD_BOUND=${RELEASE_TESTING_LIVE_FORWARD_BOUND:-120} POLL=${RELEASE_TESTING_LIVE_POLL:-10}
for b in "$IDLE_BOUND" "$READY_BOUND" "$FORWARD_BOUND" "$POLL"; do
    [[ "$b" =~ ^[0-9]+$ ]] || usage_error "a RELEASE_TESTING_LIVE_ setting needs a number of seconds"
done

# The flags of each verb; a name ending in ? may be left out, --shell takes no value.
declare -A TAKES=([ready]="workspace environment head version" [setup]="workspace environment file source? path-first?"
    [check]="workspace file source?" [open]="environment folder line out shell?" [send]="environment terminal line out"
    [close]="environment terminal")
VERB=${1:-}
[[ "$VERB" =~ ^(ready|setup|check|open|send|close)$ ]] || usage_error "unknown verb '${VERB}'"
shift
declare -A F=([shell]=0)
while [ $# -gt 0 ]; do
    name=${1#--}
    [[ "$1" == --* && " ${TAKES[$VERB]//\?/} " == *" $name "* ]] || usage_error "$1 is not an option of $VERB"
    [ "$name" != shell ] || { F[shell]=1 && shift && continue; }
    [ $# -ge 2 ] || usage_error "$1 needs a value"
    F[$name]=$2
    shift 2
done
for name in ${TAKES[$VERB]}; do # every flag without a ? is needed; only send's --line may be empty
    [[ "$name" == *\? || -n "${F[$name]:-}" || ("$VERB.$name" == send.line && -n "${F[line]+x}") ]] ||
        usage_error "missing --$name"
done
for name in workspace version folder terminal; do # these reach coder and orca as words of their own
    [[ "${F[$name]:-}" != -* && "${F[$name]:-}" != *[[:cntrl:]]* ]] ||
        usage_error "--$name may not start with a dash or hold a control character"
done
PLAIN='[A-Za-z0-9._][A-Za-z0-9._-]*'
[ -z "${F[workspace]:-}" ] || [[ "${F[workspace]}" =~ ^$PLAIN(/$PLAIN)?$ ]] || usage_error "--workspace needs a plain name, or owner/name"
[ -z "${F[version]:-}" ] || [[ "${F[version]}" =~ ^$PLAIN$ ]] || usage_error "--version needs a plain name"
[ -z "${F[head]:-}" ] || [[ "${F[head]}" =~ ^[0-9a-f]{40}$ ]] || usage_error "--head needs 40 lowercase hex"
[ -z "${F[environment]:-}" ] || [[ "${F[environment]}" =~ ^[A-Za-z0-9._-]+$ ]] || usage_error "--environment needs a plain name"
[ -z "${F[file]:-}" ] || [ -f "${F[file]}" ] || usage_error "--file names no file"
[ -z "${F[path-first]:-}" ] || [[ "${F[path-first]}" =~ ^[A-Za-z0-9._][A-Za-z0-9._/-]*$ ]] || usage_error "--path-first needs a relative folder"
E=${F[environment]:-} WS=${F[workspace]:-}
STATE=${XDG_STATE_HOME:-$HOME/.local/state}
RUN_FILE=$STATE/rt-live/$E.handles # the run file: the handles open made and close has not closed

refuse_live() { printf 'LIVE refuse %s: %s\n' "$1" "$2" && exit 1; }
not_ready() { printf 'LIVE not_ready why=%s workspace=%s %s\n' "$1" "$WS" "$2" && exit 1; }
has_handle() { [ -f "$RUN_FILE" ] && grep -qxF -- "$1" "$RUN_FILE"; }
field() { jq -r "$1 // empty" <<<"$2" 2>/dev/null; } # field <jq path> <json>: one value, or nothing
# run_block <first line> <last lines>: run on the workspace, as one bash script, the first line,
# the env file, the block and the last lines (which print a marker line); print the output and
# keep the marker in LAST. The block is wrapped so that it reads no stdin of its own.
run_block() {
    local out
    out=$({
        printf '%s\n' "$1"
        [ -z "${F[source]:-}" ] || printf '. %q\n' "${F[source]}"
        cat "${F[file]}"
        printf '\n%s\n' "$2"
    } | coder ssh --wait yes "$WS" -- bash -s 2>&1)
    LAST=${out##*$'\n'}
    out=${out%"$LAST"} && out=${out%$'\n'} && out=${out%$'\n'} # the marker is printed after a newline
    [ -z "$out" ] || printf '%s\n' "$out"
}
installed() { coder ssh --wait yes "$WS" -- "sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance" </dev/null 2>/dev/null | tr -d '[:space:]'; }

cmd_ready() {
    local got began port re
    [ ! -s "$RUN_FILE" ] || refuse_live sessions_open "close every session in $RUN_FILE first: moving the workspace ends them"
    got=$(installed)
    if [ "$got" != "${F[head]}" ]; then
        coder update "$WS" --template-version "${F[version]}" -y </dev/null 2>&1 || not_ready update_failed "version=${F[version]}"
        began=$SECONDS
        until got=$(installed) && [ "$got" = "${F[head]}" ]; do
            ((SECONDS - began < READY_BOUND)) || not_ready commit_differs "installed=${got:-unreadable (could not read /etc/aidev02/ironclaude-provenance)} head=${F[head]}"
            sleep "$POLL"
        done
    fi
    port=$(orca environment list --json 2>/dev/null | jq -r --arg n "$E" '.result.environments[]? | select(.name == $n)
        | .endpoints[]?.endpoint | capture("^ws://127[.]0[.]0[.]1:(?<p>[0-9]+)$").p' 2>/dev/null | head -n 1)
    [ -n "$port" ] || not_ready no_environment "environment=$E"
    if ! orca worktree list --environment "$E" --json >/dev/null 2>&1; then
        re=$(printf '%s' "coder port-forward $WS --tcp $port:6768" | sed 's/[][\.*^$+?(){}|]/\\&/g')
        pkill -fx -- "$re"
        mkdir -p "$STATE/rt-forward"
        setsid nohup coder port-forward "$WS" --tcp "$port:6768" >>"$STATE/rt-forward/$E.log" 2>&1 </dev/null &
        began=$SECONDS
        until orca worktree list --environment "$E" --json >/dev/null 2>&1; do
            ((SECONDS - began < FORWARD_BOUND)) || not_ready server_silent "port=$port"
            sleep "$POLL"
        done
    fi
    printf 'LIVE ready workspace=%s head=%s version=%s\n' "$WS" "$got" "${F[version]}"
}

# The save step of setup, run on the workspace after the block: the folder is where the block
# ended; <folder>.rt-env gets every variable and function that differs from the snapshot taken
# before the block (never PATH), and <folder>/.claude/settings.local.json is written only when
# the block exported a variable or --path-first is given (env: the exported values, PATH).
# Values the --source file or the block set are saved on purpose, secrets included, so both
# files are readable by their owner only.
read -r -d '' SAVE <<'EOF'
set +euC +o pipefail; IFS=$' \t\n'; umask 077; __rt_dir=$(pwd -P)
case "$__rt_dir" in /tmp/?*) ;; *) printf '\n__RT_NOT_SCRATCH %s\n' "$__rt_dir"; exit 0 ;; esac
__rt_t='' # the temporary file in use: a new name each time, so nothing already there is written
__rt_bad() { [ -z "$__rt_t" ] || rm -f -- "$__rt_t"; printf '\n__RT_SAVE_FAILED %s\n' "$1"; exit 0; } # a failed write is never __RT_SAVED
__rt_env=$__rt_dir.rt-env __rt_json='{}' __rt_x=0; __rt_t=$(mktemp "$__rt_env.XXXXXX") || __rt_bad env
for __rt_n in $(compgen -v); do
    case $__rt_n in __rt_* | BASH* | FUNCNAME | PIPESTATUS | _ | SECONDS | RANDOM | SRANDOM | LINENO | OLDPWD | PWD | PATH | SHLVL | EPOCH* | HISTCMD | COLUMNS | LINES | DIRSTACK | GROUPS | PPID) continue ;; esac
    __rt_d=$(declare -p "$__rt_n" 2>/dev/null) && [ "${__rt_v0[$__rt_n]-}" != "$__rt_d" ] || continue
    printf '%s\n' "$__rt_d" >>"$__rt_t" || __rt_bad env
    __rt_fl=${__rt_d#declare -}
    case ${__rt_fl%% *} in *x*) __rt_json=$(jq -c --arg k "$__rt_n" --arg v "${!__rt_n}" '.[$k] = $v' <<<"$__rt_json") || __rt_bad json; __rt_x=1 ;; esac
done
for __rt_n in $(compgen -A function); do
    __rt_d=$(declare -f "$__rt_n")
    [[ $__rt_n == __rt_* || "${__rt_f0[$__rt_n]-}" == "$__rt_d" ]] || printf '%s\n' "$__rt_d" >>"$__rt_t" || __rt_bad env
done
mv -T -- "$__rt_t" "$__rt_env" || __rt_bad env
__rt_t=''
if [ "$__rt_x" = 1 ] || [ -n "$__rt_pf" ]; then
    [ -z "$__rt_pf" ] || __rt_json=$(jq -c --arg v "$__rt_dir/$__rt_pf:$PATH" '.PATH = $v' <<<"$__rt_json") || __rt_bad json
    __rt_s=$__rt_dir/.claude/settings.local.json
    { mkdir -p "${__rt_s%/*}" && __rt_t=$(mktemp "$__rt_s.XXXXXX") && jq '{env: .}' <<<"$__rt_json" >"$__rt_t" && mv -T -- "$__rt_t" "$__rt_s"; } || __rt_bad settings
fi
printf '\n__RT_SAVED %s\n' "$__rt_dir"
EOF

cmd_setup() {
    local snap='declare -A __rt_v0=() __rt_f0=()
for __rt_n in $(compgen -v); do __rt_v0[$__rt_n]=$(declare -p "$__rt_n" 2>/dev/null); done
for __rt_n in $(compgen -A function); do __rt_f0[$__rt_n]=$(declare -f "$__rt_n"); done
{ set -e -o pipefail # a failing command or pipeline ends the block before the save step' dir
    run_block "$snap" "__rt_pf=$(printf '%q' "${F[path-first]:-}")"$'\n'"$SAVE"$'\n} </dev/null'
    dir=${LAST#* }
    case "$LAST" in
    "__RT_NOT_SCRATCH "*) refuse_live not_scratch "the block ends in $dir, which is not a folder under /tmp/" ;;
    "__RT_SAVED "/tmp/?*) ;;
    *) refuse_live ssh_failed "the setup block did not reach its save step on $WS: $(clip "$LAST")" ;;
    esac
    orca repo add --path "$dir" --kind folder --environment "$E" --json >/dev/null 2>&1 ||
        refuse_live orca_failed "orca repo add failed for $dir"
    printf 'LIVE setup folder=%s env=%s.rt-env\n' "$dir" "$dir"
}

cmd_check() { # the block runs in a subshell, so an exit in it still reaches the marker
    run_block "(" ') </dev/null
printf "\n__RT_RAN %s\n" "$?"'
    [[ "$LAST" =~ ^__RT_RAN\ ([0-9]+)$ ]] || refuse_live ssh_failed "the check block did not run on $WS: $(clip "$LAST")"
    printf 'LIVE check exit=%s\n' "${BASH_REMATCH[1]}"
}

# wait_and_read <handle>: wait until the session is idle, blocked, gone or past the bound, save
# its screen to --out, print the last line; exit 0 only for idle.
wait_and_read() {
    local h=$1 w code began=$SECONDS st="" read_ok=1 tmp="${F[out]}.tmp.$$" how=blocked reason=""
    while :; do
        w=$(orca terminal wait --terminal "$h" --for tui-idle --timeout-ms 600000 --environment "$E" --json 2>&1)
        code=$(field .error.code "$w")
        [ "$code" = timeout ] && ((SECONDS - began < IDLE_BOUND)) || break
    done
    mkdir -p "$(dirname -- "${F[out]}")"
    orca terminal read --terminal "$h" --screen --environment "$E" >"$tmp" 2>&1 && st=$(sed -n 's/^status: //p' "$tmp" | head -n 1) || read_ok=0
    mv "$tmp" "${F[out]}"
    st=${st:-$(field .result.wait.status "$w")}
    if [ "$code" = timeout ]; then how=timeout
    elif [ -n "$(field .result.wait.blockedReason "$w")" ]; then reason=$(field .result.wait.blockedReason "$w")
    elif [ -n "$st" ] && [ "$st" != running ]; then how=exited
    elif [ "$read_ok" = 0 ]; then reason=read_failed # no screen: never idle
    elif [ "$(field .result.wait.satisfied "$w")" = true ]; then how=idle
    else reason=${code:-no_answer}; fi # the server did not answer: never read as exited
    printf 'LIVE %s terminal=%s%s screen=%s\n' "$how" "$h" "${reason:+ reason=$reason}" "${F[out]}"
    [ "$how" = idle ]
}

cmd_open() {
    local out h=""
    # a folder a reuse entry made has no setup: register it here (a repeat is harmless)
    orca repo add --path "${F[folder]}" --kind folder --environment "$E" --json >/dev/null 2>&1 ||
        refuse_live orca_failed "orca repo add failed for ${F[folder]}"
    if [ "${F[shell]}" = 1 ]; then # G01 Step 8 and G17 Step 14 only
        out=$(orca terminal create --worktree "path:${F[folder]}" --command "${F[line]}" --environment "$E" --json 2>&1) &&
            h=$(field .result.terminal.handle "$out")
    else
        out=$(orca agent launch --agent claude --worktree "path:${F[folder]}" --surface terminal \
            --prompt "${F[line]}" --environment "$E" --json 2>&1)
        h=$(field .result.outcome.handle "$out")
    fi
    [ -n "$h" ] || refuse_live orca_failed "no terminal handle: $(clip "$out")"
    mkdir -p "${RUN_FILE%/*}" && printf '%s\n' "$h" >>"$RUN_FILE"
    wait_and_read "$h"
}

cmd_send() {
    local h=${F[terminal]} out="" t=(--terminal "${F[terminal]}" --environment "$E" --json)
    has_handle "$h" || refuse_live not_opened "$h is not a session this run opened"
    if [ -z "${F[line]}" ]; then # an empty line is a bare Enter (a first-run screen)
        out=$(orca terminal send "${t[@]}" --enter 2>&1)
    else # a first-run or trust menu refuses text and Enter together: then send them one at a time
        out=$(orca terminal send "${t[@]}" --text "${F[line]}" --enter --wait-submit 20 2>&1) ||
            { [ "$(field .error.code "$out")" = agent_prompt_blocked ] &&
                orca terminal send "${t[@]}" --text "${F[line]}" >/dev/null 2>&1 &&
                orca terminal send "${t[@]}" --enter >/dev/null 2>&1; }
    fi || refuse_live orca_failed "orca terminal send failed for $h: $(clip "$out")"
    wait_and_read "$h"
}

cmd_close() { # the handle leaves the run file only when the close is confirmed
    local h=${F[terminal]} out st=""
    has_handle "$h" || refuse_live not_opened "$h is not a session this run opened"
    if ! out=$(orca terminal close --terminal "$h" --environment "$E" --json 2>&1); then
        # gone only on a read that answers a status other than running; no answer is never gone
        st=$(orca terminal read --terminal "$h" --screen --environment "$E" 2>/dev/null | sed -n 's/^status: //p' | head -n 1)
        [ -n "$st" ] && [ "$st" != running ] ||
            refuse_live orca_failed "the close of $h is not confirmed (status ${st:-unknown}: $(clip "$out")); it stays in $RUN_FILE, so ready refuses until a close is confirmed"
    fi
    grep -vxF -- "$h" "$RUN_FILE" >"$RUN_FILE.tmp.$$" # shortcut: no lock, a handle open appends during this rewrite is lost; add flock if groups share one environment
    mv "$RUN_FILE.tmp.$$" "$RUN_FILE"
    printf 'LIVE closed terminal=%s\n' "$h"
}

"cmd_$VERB"
