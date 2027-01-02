#!/bin/bash
# build-template.sh: start the Coder test template build for a promoted commit, find the run
# it made, wait for it and report the template version it built.
#
# Usage   : build-template.sh run --commit <40 lowercase hex> --coder-repo <owner/repo>
#                                 --coder-workflow <file> --coder-ref <name>
# Settings: the four values come from the caller (SKILL.md, "Shared skill parameters"). This
#           script holds no default for the repository, the workflow file or the branch, and
#           types none of them. It takes no role flag and reads no branch of origin. A missing,
#           malformed, repeated or option-shaped value is a usage error (exit 2, nothing on
#           stdout, no gh call). The public upstream project is refused as --coder-repo.
# Output  : one stdout line per state, free text clipped to one line. Every line starts with
#           the words TEMPLATE_BUILD and a state:
#   TEMPLATE_BUILD resumed     a finished successful run already built this commit   exit 0
#   TEMPLATE_BUILD dispatched  the run this call started was identified (progress line)
#   TEMPLATE_BUILD done        the run finished and its log proves the version        exit 0
#   TEMPLATE_BUILD failed      the run finished with any other conclusion             exit 1
#   TEMPLATE_BUILD timeout     the run had not finished when the wait bound passed    exit 1
#   TEMPLATE_BUILD not_started GitHub refused the dispatch (an HTTP 4xx answer)       exit 1
#   TEMPLATE_BUILD uncertain   the state cannot be proven; nothing is guessed         exit 1
#           The text version= is printed only by resumed and done. usage text goes on stderr
#           only (exit 2). This script prints no refusal line and adds no refusal token.
# Contract: it uses only the login of the running session (no token, no credential file, no
#           environment value is read or printed), writes no file and makes no git call. It
#           calls gh workflow run, gh run list and gh run view and nothing else, always with
#           --repo set to the configured Coder repository. It never passes the input that
#           allows an unreleased tree and never touches the schedule of the workflow.
#           It reads first and writes at most one dispatch, so a rerun is safe.
# Bounds  : constants below, in seconds: poll interval 30, wait bound 3600, find bound 120,
#           one gh call 120 (GH_TIMEOUT), the look-first scan as a whole 600 (SCAN_BOUND),
#           and a list size of 20 runs. The skill text states none of these numbers.
# Test-only settings (environment, a number of seconds, a non-number is a usage error):
#           RELEASE_TESTING_BUILD_INTERVAL, RELEASE_TESTING_BUILD_BOUND,
#           RELEASE_TESTING_BUILD_FIND_BOUND, RELEASE_TESTING_BUILD_GH_TIMEOUT and
#           RELEASE_TESTING_BUILD_SCAN_BOUND shorten the bounds above.
#
# Layout  : like promote.sh: one cmd_<name> function and small helpers, and a dispatch() that
#           takes the one subcommand run. The helpers that more than one script uses
#           (usage_error, parse_flags, need_set, clip) are in common.sh next to this file.

set -u -o pipefail

SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# shellcheck source=common.sh
. "$SELF_DIR/common.sh"
USAGE_LINES=(
    'usage: build-template.sh run --commit <40 lowercase hex> --coder-repo <owner/repo> --coder-workflow <file> --coder-ref <name>'
)

# ---------------------------------------------------------------------------
# Bounds (seconds) and the test-only settings that shorten them
# ---------------------------------------------------------------------------

POLL_INTERVAL=30
WAIT_BOUND=3600
FIND_BOUND=120
GH_TIMEOUT=120
SCAN_BOUND=600
LIST_SIZE=20

# apply_settings: replace a bound by its test-only setting when the environment holds one.
apply_settings() {
    local pair var env val
    for pair in POLL_INTERVAL:RELEASE_TESTING_BUILD_INTERVAL WAIT_BOUND:RELEASE_TESTING_BUILD_BOUND \
        FIND_BOUND:RELEASE_TESTING_BUILD_FIND_BOUND GH_TIMEOUT:RELEASE_TESTING_BUILD_GH_TIMEOUT \
        SCAN_BOUND:RELEASE_TESTING_BUILD_SCAN_BOUND; do
        var=${pair%%:*}
        env=${pair#*:}
        [ -n "${!env+x}" ] || continue
        val=${!env}
        [[ "$val" =~ ^[0-9]+([.][0-9]+)?$ ]] || usage_error "$env needs a number of seconds"
        printf -v "$var" '%s' "$val"
    done
}

# ---------------------------------------------------------------------------
# The one way this script calls gh
# ---------------------------------------------------------------------------

# gh_call <gh arguments...>: run gh with the login of this session. Each call is bounded by
# GH_TIMEOUT: with timeout on PATH by timeout itself, without it by a watchdog that stops the
# call. A call that was stopped ends with exit 124, which the caller counts as a failed read.
# No input is read from stdin.
gh_call() {
    if command -v timeout >/dev/null 2>&1; then
        timeout "$GH_TIMEOUT" gh "$@" </dev/null
    else
        local pid dog rc
        gh "$@" </dev/null &
        pid=$!
        (exec >/dev/null 2>&1 </dev/null; sleep "$GH_TIMEOUT"; kill "$pid") &
        dog=$!
        wait "$pid"
        rc=$?
        kill "$dog" 2>/dev/null
        { wait "$dog"; } 2>/dev/null
        [ "$rc" -lt 128 ] || rc=124
        return "$rc"
    fi
}

# ---------------------------------------------------------------------------
# The line that ends a call without a build
# ---------------------------------------------------------------------------

# uncertain <why> <text> [run id] [url]: print the one uncertain line and end the call (exit 1).
# Nothing is guessed: no version is printed. The run id and the url, when given, are read back
# from gh, so both are cleaned before they are printed.
uncertain() {
    local why=$1 text=$2 run=${3:-} url=${4:-} extra=""
    [[ "$run" =~ ^[0-9]+$ ]] || run=""
    [[ "$url" =~ ^[^[:space:]]+$ ]] || url=""
    [ -z "$run" ] || extra=" run=$run"
    [ -z "$url" ] || extra="$extra url=$(clip "$url")"
    printf 'TEMPLATE_BUILD uncertain why=%s%s: %s\n' "$why" "$extra" "$(clip "$text")"
    exit 1
}

# ---------------------------------------------------------------------------
# Step 2, look first (read only): the two lists, the version proof, the scan
# ---------------------------------------------------------------------------

LIST_RESULT=""    # the JSON array that the last read_list call got
LIST_ALL="[]"     # list (a): all events, with the fields the scan needs
LIST_DISPATCH="[]" # list (b): the workflow_dispatch events; its ids are the baseline of step 4

# read_list <json fields> [more gh run list arguments]: one bounded read of the newest runs of
# the workflow. A failed or timed out read, or an answer that is not a JSON array, ends the call.
read_list() {
    local fields=$1 out
    shift
    out=$(gh_call run list --repo "$CODER_REPO_ARG" --workflow "$CODER_WORKFLOW_ARG" "$@" --limit "$LIST_SIZE" --json "$fields" 2>/dev/null) ||
        uncertain run_unreadable "a read of the list of runs failed or timed out"
    jq -e 'type == "array"' <<<"$out" >/dev/null 2>&1 ||
        uncertain run_unreadable "a read of the list of runs did not print a JSON array"
    LIST_RESULT=$out
}

# version_names <log text>: the version names the D-07 step printed, one per line. A line counts
# only when its second tab field is exactly the D-07 step name and its third field, after the
# timestamp and one space, is exactly STAGING_VERSION=<name> with a name of the shape the
# workflow builds. Terminal escape bytes and carriage returns are stripped first. The echoed
# script text of the step (its name part is not hex) never matches.
version_names() {
    local field
    printf '%s\n' "$1" | tr -d '\r' | sed $'s/\x1b\\[[0-9;?]*[A-Za-z]//g' |
        awk -F'\t' '$2 == "D-07 Check the result" { f = $3; sub(/^[^ ]+ /, "", f); print f }' |
        while IFS= read -r field; do
            if [[ "$field" =~ ^STAGING_VERSION=(stg-[0-9a-f]{12}-[0-9]+-[0-9]+)$ ]]; then
                printf '%s\n' "${BASH_REMATCH[1]}"
            fi
        done
}

# scan_runs: from list (a), newest first, read the log of each finished successful run and stop
# at the first run whose log proves the version of this commit: exactly one valid D-07 line
# whose name is stg-<first 12 hex of the commit>-<run id>-<attempt of that run>. Any other log
# (no line, another commit, more than one line) is not proof: the scan goes to the next run.
scan_runs() {
    local count i row id status conclusion event attempt url out rc names expected began=$SECONDS
    count=$(jq 'length' <<<"$LIST_ALL")
    for ((i = 0; i < count; i++)); do
        if awk -v a=$((SECONDS - began)) -v b="$SCAN_BOUND" 'BEGIN { exit !(a >= b) }'; then
            uncertain run_unreadable "the look-first scan passed its time bound"
        fi
        row=$(jq -r ".[$i] | [(.databaseId | tostring), (.status // \"\"), (.conclusion // \"\"), (.event // \"\"), ((.attempt // 1) | tostring), (.url // \"\")] | join(\"|\")" <<<"$LIST_ALL")
        IFS='|' read -r id status conclusion event attempt url <<<"$row"
        [[ "$id" =~ ^[0-9]+$ && "$attempt" =~ ^[0-9]+$ ]] ||
            uncertain run_unreadable "a run of the list has no usable id"
        [ "$status" = completed ] && [ "$conclusion" = success ] || continue
        out=$(gh_call run view "$id" --repo "$CODER_REPO_ARG" --log 2>&1) && rc=0 || rc=$?
        if [ "$rc" -ne 0 ]; then
            # Only the log of an old run that is not a dispatch run may be gone (GitHub keeps logs
            # for a limited time); a timeout, any other failure and any dispatch run is a failed read.
            if [ "$rc" -ne 124 ] && [ "$event" != workflow_dispatch ] && { [[ "$out" == *"log not found"* ]] || [[ "$out" == *"HTTP 410"* ]]; }; then
                printf 'note: %s\n' "$(clip "the log of run $id is gone; that run is skipped")" >&2
                continue
            fi
            uncertain run_unreadable "the log of a run could not be read" "$id" "$url"
        fi
        names=$(version_names "$out")
        expected="stg-${COMMIT:0:12}-${id}-${attempt}"
        if [ "$names" = "$expected" ]; then
            printf 'TEMPLATE_BUILD resumed run=%s version=%s commit=%s url=%s\n' "$id" "$names" "$COMMIT" "$(clip "$url")"
            exit 0
        fi
    done
}

# check_in_flight: a dispatch run that has not finished may be a build of this commit that cannot
# be read until it ends, so a new dispatch could repeat it: end the call with no dispatch.
check_in_flight() {
    local open
    open=$(jq -r '[.[] | select(.status != "completed")][0] | if . == null then "" else "\(.databaseId)|\(.url // "")" end' <<<"$LIST_DISPATCH")
    [ -z "$open" ] && return 0
    uncertain dispatch_in_flight "an earlier dispatch run has not finished" "${open%%|*}" "${open#*|}"
}

# ---------------------------------------------------------------------------
# Steps 3 to 6: the dispatch (the one write), the run, the wait, the judgment
# ---------------------------------------------------------------------------

BASELINE_IDS="[]" # the ids of list (b) before the dispatch
DISPATCH_OUT=""   # what the dispatch printed
DISPATCH_UNSURE=0 # 1 when the dispatch call failed without a refusal of GitHub
RUN_ID=""
RUN_URL=""
RUN_CONCLUSION=""
RUN_ATTEMPT=1

# reached <start seconds> <bound>: success when that many seconds have passed since the start.
reached() {
    awk -v a=$((SECONDS - $1)) -v b="$2" 'BEGIN { exit !(a >= b) }'
}

# dispatch_run: start the one run of the workflow for the commit. No input but sha is passed.
# Only an HTTP 4xx answer of GitHub proves that nothing was started. Any other failure (a
# timeout, a lost answer, a broken connection) may have come after GitHub took the dispatch, so
# it is not claimed as a refusal: identify_run reads the list of dispatch runs to find out.
dispatch_run() {
    local out rc
    BASELINE_IDS=$(jq -c '[.[].databaseId]' <<<"$LIST_DISPATCH")
    out=$(gh_call workflow run "$CODER_WORKFLOW_ARG" --repo "$CODER_REPO_ARG" --ref "$CODER_REF_ARG" -f "sha=$COMMIT" 2>&1)
    rc=$?
    if [ "$rc" -ne 0 ]; then
        if [ "$rc" -ne 124 ] && [[ "$out" =~ HTTP[[:space:]]4[0-9][0-9] ]]; then
            printf 'TEMPLATE_BUILD not_started why=dispatch_refused: %s\n' "$(clip "$out")"
            exit 1
        fi
        DISPATCH_UNSURE=1
        out=""
    fi
    DISPATCH_OUT=$out
}

# identify_run: the run this dispatch created. A line of the dispatch output that is exactly the
# url of a run of the configured repo (letter case aside) names it. Otherwise the list of dispatch
# runs is read again until exactly one id is not in the baseline; the url of another repo is never
# taken.
identify_run() {
    local line prefix id list new count began=$SECONDS
    prefix="https://github.com/${CODER_REPO_ARG,,}/actions/runs/"
    while IFS= read -r line; do
        line=${line%$'\r'}
        [[ "${line,,}" == "$prefix"* ]] || continue
        id=${line##*/}
        [[ "$id" =~ ^[0-9]+$ ]] || continue
        RUN_ID=$id
        RUN_URL=$line
        return 0
    done <<<"$DISPATCH_OUT"
    while :; do
        read_list "databaseId,status,url" --event workflow_dispatch
        list=$LIST_RESULT
        new=$(jq -c --argjson base "$BASELINE_IDS" '[.[] | select((.databaseId as $i | $base | index($i)) | not)]' <<<"$list")
        count=$(jq 'length' <<<"$new")
        if [ "$count" -gt 1 ]; then
            uncertain run_ambiguous "more than one new dispatch run showed up"
        fi
        if [ "$count" -eq 1 ]; then
            RUN_ID=$(jq -r '.[0].databaseId | tostring' <<<"$new")
            RUN_URL=$(jq -r '.[0].url // ""' <<<"$new")
            [[ "$RUN_ID" =~ ^[0-9]+$ ]] || uncertain run_unreadable "the new run has no usable id"
            return 0
        fi
        if reached "$began" "$FIND_BOUND"; then
            if [ "$DISPATCH_UNSURE" = 1 ]; then
                uncertain dispatch_unconfirmed "the dispatch call failed and no new run showed up in time; it is not known whether a build started"
            fi
            uncertain run_not_found "the dispatch was accepted but no new run showed up in time"
        fi
        sleep "$POLL_INTERVAL"
    done
}

# wait_run: poll the run until it has finished. The answer must name this run, the event
# workflow_dispatch and the url of this run in the configured repo (letter case aside).
wait_run() {
    local began=$SECONDS out row id status conclusion event attempt url
    while :; do
        out=$(gh_call run view "$RUN_ID" --repo "$CODER_REPO_ARG" --json status,conclusion,attempt,url,event,databaseId 2>/dev/null) ||
            uncertain run_unreadable "a read of the run failed or timed out" "$RUN_ID" "$RUN_URL"
        row=$(jq -r '[(.databaseId | tostring), (.status // ""), (.conclusion // ""), (.event // ""), ((.attempt // 1) | tostring), (.url // "")] | join("|")' <<<"$out" 2>/dev/null) ||
            uncertain run_unreadable "the read of the run did not print a JSON object" "$RUN_ID" "$RUN_URL"
        IFS='|' read -r id status conclusion event attempt url <<<"$row"
        if [ "$id" != "$RUN_ID" ] || [ "$event" != workflow_dispatch ] ||
            [ "${url,,}" != "https://github.com/${CODER_REPO_ARG,,}/actions/runs/$RUN_ID" ] ||
            ! [[ "$attempt" =~ ^[0-9]+$ ]]; then
            uncertain run_unreadable "the answer does not name this run, a dispatch event and its url" "$RUN_ID" "$RUN_URL"
        fi
        if [ "$status" = completed ]; then
            RUN_CONCLUSION=$conclusion
            RUN_ATTEMPT=$attempt
            return 0
        fi
        if reached "$began" "$WAIT_BOUND"; then
            printf 'TEMPLATE_BUILD timeout run=%s url=%s commit=%s waited=%s\n' "$RUN_ID" "$(clip "$RUN_URL")" "$COMMIT" "$((SECONDS - began))"
            exit 1
        fi
        sleep "$POLL_INTERVAL"
    done
}

# judge_run: any conclusion but success is failed. A success is proven by the log: exactly one
# valid version line whose name is stg-<first 12 hex of the commit>-<run id>-<attempt>.
judge_run() {
    local out names expected
    if [ "$RUN_CONCLUSION" != success ]; then
        printf 'TEMPLATE_BUILD failed run=%s conclusion=%s url=%s commit=%s\n' "$RUN_ID" "$(clip "$RUN_CONCLUSION")" "$(clip "$RUN_URL")" "$COMMIT"
        exit 1
    fi
    out=$(gh_call run view "$RUN_ID" --repo "$CODER_REPO_ARG" --log 2>&1) ||
        uncertain run_unreadable "the log of the run could not be read" "$RUN_ID" "$RUN_URL"
    names=$(version_names "$out")
    expected="stg-${COMMIT:0:12}-${RUN_ID}-${RUN_ATTEMPT}"
    [ -n "$names" ] || uncertain version_missing "the log has no version line of the version step" "$RUN_ID" "$RUN_URL"
    [ "$names" = "$expected" ] ||
        uncertain version_mismatch "the version line of the log is not the one of this commit and run" "$RUN_ID" "$RUN_URL"
    printf 'TEMPLATE_BUILD done run=%s version=%s commit=%s url=%s\n' "$RUN_ID" "$names" "$COMMIT" "$(clip "$RUN_URL")"
    exit 0
}

# ---------------------------------------------------------------------------
# run
# ---------------------------------------------------------------------------

cmd_run() {
    NO_REPEAT=1
    parse_flags "commit coder-repo coder-workflow coder-ref" "$@"
    need_set commit coder-repo coder-workflow coder-ref
    [[ "$COMMIT" =~ ^[0-9a-f]{40}$ ]] || usage_error "--commit needs a full 40-digit lowercase hex commit sha"
    apply_settings
    # Step 2: look first. Both lists are read before anything is decided.
    read_list "databaseId,status,conclusion,event,url,attempt,createdAt"
    LIST_ALL=$LIST_RESULT
    read_list "databaseId,status,url" --event workflow_dispatch
    LIST_DISPATCH=$LIST_RESULT
    scan_runs
    check_in_flight
    # The scan can take minutes: look again. Both checks stay, so a run unfinished at either
    # look stops the call, and the baseline ids come from the newer list.
    read_list "databaseId,status,url" --event workflow_dispatch
    LIST_DISPATCH=$LIST_RESULT
    check_in_flight
    # Steps 3 to 6: the one write, then the run it made, then the wait and the judgment.
    dispatch_run
    identify_run
    printf 'TEMPLATE_BUILD dispatched run=%s url=%s commit=%s\n' "$RUN_ID" "$(clip "$RUN_URL")" "$COMMIT"
    wait_run
    judge_run
}

# ---------------------------------------------------------------------------
# Dispatcher: the one subcommand run
# ---------------------------------------------------------------------------

dispatch() {
    if [ $# -eq 0 ]; then
        usage_error "a subcommand is needed (run)"
    fi
    SUBCMD=$1
    shift
    case "$SUBCMD" in
        run) cmd_run "$@" ;;
        *) usage_error "unknown subcommand: $SUBCMD" ;;
    esac
}

dispatch "$@"
