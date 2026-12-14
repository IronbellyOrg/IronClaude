#!/usr/bin/env bash
#
# set-draft-state.sh — read or set the draft state of a pull request for the
# sc:pr-submit merge guard (issue #375).
#
# Purpose : The merge guard holds the PR as a draft from create or attach until the
#           run's final decision, then marks it ready once. All GitHub I/O of that
#           guard is isolated here; the decisions live in the pure module
#           superclaude.pr_submit.merge_guard (NFR-6). Every call is idempotent, so
#           a retry or a resume re-issue is safe.
# Usage   : set-draft-state.sh --pr <N> [--repo <owner/repo>] --read
#           set-draft-state.sh --pr <N> [--repo <owner/repo>] --to draft|ready
#                              [--expect-head <sha>]
# Output  : exactly one JSON line on stdout.
#           --read : {"ok":true,"state":"OPEN","isDraft":false,"headRefOid":"<sha>",
#                     "autoMergeRequest":false,"transitions":3,"complete":true,
#                     "error":null,"error_class":null,"detail":null}. When only the
#                     timeline call fails the line has "transitions":null and
#                     "complete":false.
#           --to   : {"ok":true,"state":"OPEN","isDraft":true,"headRefOid":"<sha>",
#                     "changed":true,"error":null,"error_class":null,"detail":null,
#                     "head_matches":null}. The state is read first: a PR that
#                     is not OPEN gives "ok":false and "error":"not_open"; a PR already
#                     in the target state gives "changed":false and no mutation; after
#                     a mutation the state is read again and a mismatch gives
#                     "error":"verify_failed".
#           error_class : null when "ok" is true; otherwise rate_limited, permission,
#                     auth, not_found or unknown, chosen from the text the failed CLI
#                     call printed. detail : the first 300 characters of that text with
#                     control characters collapsed to spaces, or null when there is none.
#           head_matches : with --expect-head <sha>, whether the head the last read
#                     saw equals <sha> (true or false; a false keeps "ok" true because
#                     the state was reached, and the no-change answer prints it too);
#                     null without the flag and on every failure line.
# Exit    : 0 on success; 1 when a CLI call fails or a check fails (the JSON line is
#           still printed, with "ok":false); 2 on usage error (missing or non-numeric
#           --pr, missing mode, unknown argument, --expect-head without --to); 127 when
#           the CLI or jq is missing (an environment failure, not misuse).
# Spec    : the merge-guard protocol reference (refs/merge-guard.md). The repo is the
#           RESOLVED origin owner/repo, never the upstream parent: every call carries
#           --repo "$REPO" or a repos/${REPO}/... path.

set -euo pipefail

die() { printf 'set-draft-state: %s\n' "$1" >&2; exit "${2:-1}"; }

PR=""
REPO=""
MODE=""
TO=""
EXPECT=""
while [ $# -gt 0 ]; do
    case "$1" in
        --pr) [ $# -ge 2 ] || die "missing value for --pr <N>" 2; PR="$2"; shift 2 ;;
        --repo) [ $# -ge 2 ] || die "missing value for --repo <owner/repo>" 2; REPO="$2"; shift 2 ;;
        --read) MODE="read"; shift ;;
        --to)
            [ $# -ge 2 ] || die "missing value for --to draft|ready" 2
            case "$2" in draft|ready) ;; *) die "invalid --to value (must be draft or ready): $2" 2 ;; esac
            MODE="to"; TO="$2"; shift 2 ;;
        --expect-head)
            [ $# -ge 2 ] || die "missing value for --expect-head <sha>" 2
            [ -n "$2" ] || die "empty value for --expect-head <sha>" 2
            EXPECT="$2"; shift 2 ;;
        *) die "unknown argument: $1" 2 ;;
    esac
done

[ -n "$PR" ] || die "missing required --pr <N>" 2
case "$PR" in ''|*[!0-9]*) die "invalid --pr value (must be a positive integer): $PR" 2 ;; esac
[ -n "$MODE" ] || die "missing mode (--read or --to draft|ready)" 2
[ -z "$EXPECT" ] || [ "$MODE" = "to" ] || die "--expect-head is valid only with --to" 2
command -v gh >/dev/null 2>&1 || die "gh CLI not found on PATH" 127
command -v jq >/dev/null 2>&1 || die "jq not found on PATH" 127

# Resolve the target repo (owner/repo): the origin remote first, then the CLI default.
REPO="${REPO:-$(git remote get-url origin 2>/dev/null | sed -E 's#^ssh://[^/]+/##; s#^git@[^:]+:##; s#^https?://[^/]+/##; s#\.git$##' || true)}"
[ -n "$REPO" ] || REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || true)"
[ -n "$REPO" ] || die "could not resolve target repo (pass --repo <owner/repo>)" 2

# The text a failed CLI call printed on stderr goes to this file, then into ERR_TEXT.
ERRF="$(mktemp)" || die "could not create a temporary file" 1
trap 'rm -f "$ERRF"' EXIT
ERR_TEXT=""

VIEW='{"state":null,"isDraft":null,"headRefOid":null,"autoMergeRequest":null}'

# jq helpers shared by both JSON lines: the error class of a failure text, and its
# detail (control characters collapsed to spaces, cut to 300 characters, null if blank).
JQ_DEFS='
def classify($t): ($t | ascii_downcase) as $l
    | if ($l | test("rate limit")) then "rate_limited"
      elif ($l | test("resource not accessible|must have (write|admin)")) then "permission"
      elif ($l | test("bad credentials|authentication")) then "auth"
      elif ($l | test("not found|404")) then "not_found"
      else "unknown" end;
def detail($t): ($t | gsub("[\u0001-\u001f\u007f]+"; " ")) as $c
    | if ($c | test("^ *$")) then null else $c[0:300] end;
'

# Keep the stderr of the call that just failed.
keep_err() { ERR_TEXT="$(cat "$ERRF" 2>/dev/null || true)"; }

# Read the PR into VIEW; return 1 when the call fails or the answer has no state.
fetch_view() {
    local answer
    ERR_TEXT=""
    answer="$(gh pr view "$PR" --repo "$REPO" --json state,isDraft,headRefOid,autoMergeRequest 2>"$ERRF")" || { keep_err; return 1; }
    printf '%s' "$answer" | jq -e 'has("state") and has("isDraft")' >/dev/null 2>&1 || return 1
    VIEW="$answer"
}

# "true", "false" or "null": whether the head in VIEW is the --expect-head sha.
head_matches() {
    if [ -z "$EXPECT" ]; then
        printf 'null'
    elif [ "$(jq -r '.headRefOid // ""' <<<"$VIEW")" = "$EXPECT" ]; then
        printf 'true'
    else
        printf 'false'
    fi
}

# One JSON line for --read. $1 = ok (true|false), $2 = transitions (number|null),
# $3 = complete (true|false), $4 = error text (empty for none).
emit_read() {
    jq -c --argjson ok "$1" --argjson transitions "$2" --argjson complete "$3" --arg error "$4" --arg text "$ERR_TEXT" \
        "$JQ_DEFS"'{ok:$ok,state:.state,isDraft:.isDraft,headRefOid:.headRefOid,autoMergeRequest:(.autoMergeRequest != null),transitions:$transitions,complete:$complete,error:(if $error == "" then null else $error end),error_class:(if $ok then null else classify($text) end),detail:detail($text)}' \
        <<<"$VIEW"
}

# One JSON line for --to. $1 = ok (true|false), $2 = changed (true|false), $3 = error text,
# $4 = head_matches (true|false|null; null when omitted).
emit_to() {
    jq -c --argjson ok "$1" --argjson changed "$2" --arg error "$3" --argjson hm "${4:-null}" --arg text "$ERR_TEXT" \
        "$JQ_DEFS"'{ok:$ok,state:.state,isDraft:.isDraft,headRefOid:.headRefOid,changed:$changed,error:(if $error == "" then null else $error end),error_class:(if $ok then null else classify($text) end),detail:detail($text),head_matches:$hm}' \
        <<<"$VIEW"
}

if [ "$MODE" = "read" ]; then
    fetch_view || { emit_read false null false read_failed; exit 1; }
    transitions="null"
    complete="false"
    # Count the draft/ready transitions on the PR timeline (all pages).
    if count="$(gh api --paginate "repos/${REPO}/issues/${PR}/timeline" --jq '.[] | select(.event=="convert_to_draft" or .event=="ready_for_review") | .event' 2>/dev/null | wc -l | tr -d ' ')"; then
        transitions="$count"
        complete="true"
    fi
    emit_read true "$transitions" "$complete" ""
    exit 0
fi

# --to draft|ready: read first, change only when needed, verify after.
if [ "$TO" = "draft" ]; then want="true"; else want="false"; fi
fetch_view || { emit_to false false read_failed; exit 1; }
if [ "$(jq -r '.state' <<<"$VIEW")" != "OPEN" ]; then
    emit_to false false not_open
    exit 1
fi
if [ "$(jq -r '.isDraft' <<<"$VIEW")" = "$want" ]; then
    emit_to true false "" "$(head_matches)"
    exit 0
fi
if [ "$TO" = "draft" ]; then
    gh pr ready "$PR" --repo "$REPO" --undo >/dev/null 2>"$ERRF" || { keep_err; emit_to false false mutation_failed; exit 1; }
else
    gh pr ready "$PR" --repo "$REPO" >/dev/null 2>"$ERRF" || { keep_err; emit_to false false mutation_failed; exit 1; }
fi
fetch_view || { emit_to false false verify_failed; exit 1; }
if [ "$(jq -r '.isDraft' <<<"$VIEW")" != "$want" ]; then
    emit_to false false verify_failed
    exit 1
fi
emit_to true true "" "$(head_matches)"
exit 0
