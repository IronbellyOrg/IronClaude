#!/usr/bin/env bash
#
# settle.sh: the mechanical parts of /sc:closeout, for a pull request that merged.
# It works with the adopted branch-landed.sh (the truth check) and is new code.
#
# Purpose : Settle the two items of a merged pull request (the issue and the worker's
#           Orca task), read the evidence the done-check needs, and
#           check that no item was left without a final status. Each settle step reads
#           the current state first and writes only if the state is not already final.
#           A model is used for two things only, and never inside this script: it writes
#           a verdict file after reading the evidence, and it writes the note's one
#           sentence. Every status comes from a table here, from the verdict word and
#           the read-backs.
# Usage   : settle.sh issue    <PR> [--issue N] [--match M] [--verdict F --dir D] [--what TEXT]
#           settle.sh evidence <PR> --issue N [--match M]     (prints dir=<path> on its line)
#           settle.sh audit    <PR> [--issue N] [--match M] [--verdict F --dir D]   (reads only)
#           settle.sh precedent <PR> --issue N --match M [--verdict F --dir D] [--kind K] [--area A]
#                                [--what TEXT]   (posts one marked precedent comment on the solved issue)
#           settle.sh task     <PR> [--issue N] [--issue-done] [--dispatch ID | --title T] [--match M]
#           settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]   (reads the
#                                ISSUE, TASK and AUDIT lines on stdin; ends the worker's terminal)
#           settle.sh check                                    (reads two lines on stdin)
#           <PR> is a number or #<number>. --match carries the match= value of the
#           branch-landed.sh line; with "differs" every step prints
#           "escalated why=merge_differs" and writes nothing. After that, every step that
#           reads the pull request prints "escalated why=not_merged" and writes nothing to
#           GitHub or Orca when it has not merged (empty mergedAt). The order inside a
#           step has exceptions: evidence makes its evidence folder and reads the issue
#           before the pull request, and task without --dispatch and without --issue-done
#           prints "escalated why=not_reached" before it reads the pull request.
#           --dir D is required with --verdict and is the dir= value of the EVIDENCE
#           line. The repository is the origin remote of the current directory and
#           nothing else; every gh call names it with --repo.
# Output  : exactly one stdout line per step, "<ITEM> <status> <key>=<value> ... how=<token>"
#           or "... why=<token>"; details go to stderr. The status words, the tokens and
#           the fixed sentences are in refs/settle.md next to this folder's scripts.
#           audit prints "AUDIT <status> n=<N> links=<...> how=<token> note=none" (status
#           clear or flagged; "remaining=<k>" ends a flagged line) or "AUDIT escalated ...
#           why=<token>". It writes nothing; the link word decides no status of the issue
#           item, and a flagged line only reports.
#           precedent prints "PRECEDENT <status> n=<N> pr=<P> how=<token>" or "... why=<token>";
#           the status is recorded, already_present, conflict, not_written or failed, and the exit
#           code is 0 for every status: a registry failure never changes the ISSUE, TASK or
#           TERMINAL result. It writes one comment with a marker and a JSON block, and nothing
#           in the checkout.
#           terminal prints "TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none>
#           how=<token>" or "... why=<token>", with " state=<terminalState>" at the end once the
#           row was read; the status is released, already_gone, not_applicable, kept or failed.
# Exit    : 0 for settled, already_final and none_found; 1 for escalated and for a failed
#           terminal release; 2 for bad arguments ("SETTLE_FAIL <reason>") and for a failed
#           check ("CHECK_FAIL <item>"). terminal exits 0 for released, already_gone,
#           not_applicable and kept. precedent exits 0 for every status and 2 only for bad
#           arguments and for the environment failures that every step shares (SETTLE_FAIL
#           no_jq, no_origin, mktemp_failed and deny_names_unreadable).
# Contract: no stdin read except in check and terminal, no prompt, never prints an
#           environment value.
# Writes  : gh issue comment and gh issue close for the issue, the Orca task update and the
#           Orca terminal release. The comments are the closing note, the not-done note and
#           the precedent comment. Nothing else is written to GitHub, and nothing in the checkout.

set -u -o pipefail

SCRIPT_DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
DENY_FILE="$SCRIPT_DIR/deny-names.txt"
SETTLE_REF="$SCRIPT_DIR/../refs/settle.md"
TEMPLATES_DIR="$SCRIPT_DIR/../templates"

WORK=""
cleanup() {
    [ -n "$WORK" ] && [ -d "$WORK" ] && rm -rf -- "$WORK"
}
trap cleanup EXIT

TAB=$'\t'
EM_DASH=$(printf '\342\200\224')
EN_DASH=$(printf '\342\200\223')

# ---------------------------------------------------------------------------
# Failure and argument helpers
# ---------------------------------------------------------------------------

setfail() {
    # setfail <reason> <detail>
    printf 'settle: %s\n' "$2" >&2
    printf 'SETTLE_FAIL %s\n' "$1"
    exit 2
}

SEEN_FLAGS=" "
once() {
    case "$SEEN_FLAGS" in
        *" $1 "*) setfail usage "repeated flag $1" ;;
    esac
    SEEN_FLAGS="$SEEN_FLAGS$1 "
}

need_value() {
    # need_value <flag> <remaining argument count>
    [ "$2" -ge 2 ] || setfail usage "flag $1 needs a value"
}

is_number() {
    case "$1" in
        '' | *[!0-9]*) return 1 ;;
    esac
    return 0
}

parse_pr() {
    # parse_pr <argument>: sets PR
    local arg=${1:-}
    arg=${arg#\#}
    is_number "$arg" || setfail usage "the pull request must be a number"
    PR=$((10#$arg))
    [ "$PR" -gt 0 ] || setfail usage "the pull request must be a number"
}

set_match() {
    case "$1" in
        same | differs | unchecked) OPT_MATCH="$1" ;;
        *) setfail usage "--match is same, differs or unchecked" ;;
    esac
}

make_work() {
    WORK=$(mktemp -d "${TMPDIR:-/tmp}/sc-settle.XXXXXX") || setfail mktemp_failed "cannot make a temporary directory"
}

resolve_repo() {
    # The repository is the origin remote and nothing else (decision D4).
    command -v jq >/dev/null 2>&1 || setfail no_jq "jq is required"
    local url re='^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$'
    url=$(git remote get-url origin 2>/dev/null </dev/null || true)
    url=${url%/}
    url=${url%.git}
    # An https URL may carry a user part (a token); it is dropped, never printed.
    [[ ! "$url" =~ ^https://[^/@]+@github\.com/(.*)$ ]] || url="https://github.com/${BASH_REMATCH[1]}"
    url=${url#git@github.com:}
    url=${url#https://github.com/}
    url=${url#ssh://git@github.com/}
    if [[ "$url" =~ $re ]]; then
        GH_REPO="$url"
    else
        setfail no_origin "cannot parse the origin remote as a GitHub owner/repo"
    fi
}

# ---------------------------------------------------------------------------
# check: every item has a status word, every escalation has a known why token
# ---------------------------------------------------------------------------

cmd_check() {
    [ $# -eq 0 ] || setfail usage "check takes no arguments"
    [ -r "$SETTLE_REF" ] || setfail ref_unreadable "cannot read refs/settle.md"
    local input line item second why known
    input=$(cat)
    known=$(grep -E '^\| (issue|task|both|any) \| `[a-z_]+` \|' "$SETTLE_REF" |
        sed -E 's/^\| [a-z ]+ \| `([a-z_]+)` \|.*/\1/')
    for item in ISSUE TASK; do
        line=$(grep -E "^$item " <<<"$input" | sed -n 1p)
        if [ -z "$line" ]; then
            printf 'CHECK_FAIL %s\n' "$item"
            exit 2
        fi
        second=$(printf '%s\n' "$line" | awk '{print $2}')
        case "$second" in
            settled | already_final | none_found) ;;
            escalated)
                why=$(tr ' ' '\n' <<<"$line" | sed -n 's/^why=//p' | sed -n 1p)
                if [ -z "$why" ] || ! grep -Fxq -- "$why" <<<"$known"; then
                    printf 'CHECK_FAIL %s\n' "$item"
                    exit 2
                fi
                ;;
            *)
                printf 'CHECK_FAIL %s\n' "$item"
                exit 2
                ;;
        esac
    done
    printf 'CHECK ok\n'
    exit 0
}

# ---------------------------------------------------------------------------
# Text checks: the names, the pull request title and the dashes
# ---------------------------------------------------------------------------

# text_refused <file> <title>: 0 (refused, reason on stderr) when the text holds a
# dash, a token-shaped string, the pull request title (any letter case) or a name from
# deny-names.txt. A token check that cannot run also refuses (fail closed).
text_refused() {
    local file=$1 title=$2 stripped patterns pat_name pat_flag pat_re pat_status
    if LC_ALL=C grep -qF -e "$EM_DASH" -e "$EN_DASH" -- "$file"; then
        printf 'settle: the text holds an em dash or an en dash\n' >&2
        return 0
    fi
    # Token-shaped strings: the patterns of credential_scanner.py as extended regular
    # expressions, one per line (name, flag i or -, expression). The scanner's
    # placeholder exclusion is deliberately not applied. The match is never printed:
    # grep runs quiet, so only the fixed reasons below can reach an output. A grep
    # status above 1 means the check did not run, which refuses.
    while IFS=' ' read -r pat_name pat_flag pat_re; do
        [ -n "$pat_name" ] || continue
        if [ "$pat_flag" = i ]; then
            LC_ALL=C grep -q -E -i -e "$pat_re" -- "$file"
        else
            LC_ALL=C grep -q -E -e "$pat_re" -- "$file"
        fi
        pat_status=$?
        if [ "$pat_status" -eq 0 ]; then
            printf 'settle: the text holds a token-shaped string\n' >&2
            return 0
        elif [ "$pat_status" -gt 1 ]; then
            printf 'settle: the text could not be checked for token-shaped strings\n' >&2
            return 0
        fi
    done <<'TOKEN_PATTERNS'
aws_access_key - AKIA[0-9A-Z]{16}
aws_secret_key - (aws_secret_access_key|AWS_SECRET)[[:space:]]*[=:][[:space:]]*[A-Za-z0-9/+=]{40}
github_token - (gh[pousr]_|github_pat_)[A-Za-z0-9_]{36,}
generic_api_key i (api[_-]?key|apikey|api[_-]?secret)[[:space:]]*[=:"'][[:space:]]*[A-Za-z0-9_-]{20,}
generic_token i (token|bearer|auth[_-]?token)[[:space:]]*[=:"'][[:space:]]*[A-Za-z0-9_.-]{20,}
generic_password i (password|passwd|pwd)[[:space:]]*[=:][[:space:]]*["']?[^[:space:]"']{8,}
private_key - -----BEGIN (RSA |EC |DSA )?PRIVATE KEY-----
slack_token - xox[baprs]-[0-9a-zA-Z-]{10,}
stripe_key - sk_(live|test)_[0-9a-zA-Z]{24,}
TOKEN_PATTERNS
    # The closeout markers are owned by this script: text that a person wrote (a
    # criterion) must never carry one into a posted note, where a later run would count it.
    if grep -qF -e 'sc:closeout pr=' -- "$file"; then
        printf 'settle: the text holds a closeout marker\n' >&2
        return 0
    fi
    if grep -qF -e 'sc:precedent' -- "$file"; then
        printf 'settle: the text holds a precedent marker\n' >&2
        return 0
    fi
    # A short title ("Fix") is an ordinary word, not a quotation: the rule needs 12
    # characters or 3 words.
    local words
    read -ra words <<<"$title"
    if { [ "${#title}" -ge 12 ] || [ "${#words[@]}" -ge 3 ]; } && grep -qiF -- "$title" "$file"; then
        printf 'settle: the text quotes the pull request title\n' >&2
        return 0
    fi
    [ -r "$DENY_FILE" ] || setfail deny_names_unreadable "cannot read deny-names.txt"
    patterns="$WORK/deny.patterns"
    grep -Ev '^[[:space:]]*(#|$)' "$DENY_FILE" >"$patterns" || true
    # A name inside a path or file-name token is not a match.
    stripped="$WORK/stripped.txt"
    sed -E 's#[A-Za-z0-9_./-]*(/|\.[A-Za-z0-9_])[A-Za-z0-9_./-]*# #g' "$file" >"$stripped"
    if [ -s "$patterns" ] && grep -qiwF -f "$patterns" -- "$stripped"; then
        printf 'settle: the text holds a name that no output may contain\n' >&2
        return 0
    fi
    return 1
}

# ---------------------------------------------------------------------------
# Templates
# ---------------------------------------------------------------------------

# render <template file> NAME=value ... : fills the {{NAME}} slots in one pass, so a
# value that holds a slot name is never filled in again.
render() {
    local file=$1 pair
    shift
    local -a args=()
    for pair in "$@"; do
        args+=(--arg "${pair%%=*}" "${pair#*=}")
    done
    sed '1{/^<!-- slots:/d;}' "$file" |
        jq -Rrs "${args[@]}" 'gsub("\\{\\{(?<k>[A-Z_]+)\\}\\}"; $ARGS.named[.k] // "")'
}

# ---------------------------------------------------------------------------
# issue: output
# ---------------------------------------------------------------------------

ISSUE_N=""
LINKS=""
OUT_KIND=ISSUE
issue_out() {
    # issue_out <status> <how=... or why=...> <note> [extra]
    # OUT_KIND is the first word of the line: ISSUE, or AUDIT inside the audit step.
    local line="$OUT_KIND $1"
    [ -n "$ISSUE_N" ] && line="$line n=$ISSUE_N"
    [ -n "$LINKS" ] && line="$line links=$LINKS"
    line="$line $2 note=$3"
    [ -n "${4:-}" ] && line="$line $4"
    printf '%s\n' "$line"
    [ "$1" = escalated ] && exit 1
    exit 0
}

# ---------------------------------------------------------------------------
# issue: which issue (section 5.2 step 1)
# ---------------------------------------------------------------------------

BODY_REFS_JQ='
  def kind: if (.[0] != null) then "closing" else "refs" end;
  [ (.body // "")
    | scan("(?i)((?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)[: ]+)?(https://github\\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/issues/[0-9]+|[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#[0-9]+|#[0-9]+)") ]
  | .[]
  | . as $m
  | ($m[1]) as $ref
  | (if ($ref | startswith("https://")) then ($ref | capture("^https://github\\.com/(?<r>[^/]+/[^/]+)/issues/(?<n>[0-9]+)$"))
     elif ($ref | startswith("#")) then {r: $r, n: ($ref | ltrimstr("#"))}
     else ($ref | capture("^(?<r>[^#]+)#(?<n>[0-9]+)$")) end) as $c
  | select(($c.r | ascii_downcase) == $r)
  | "\($m | kind) \($c.n)"
'

find_issue() {
    local lowrepo cl_nums body_lines cands n obj remaining="" count=0 explicit=0
    lowrepo=$(printf '%s' "$GH_REPO" | tr '[:upper:]' '[:lower:]')
    cl_nums=$(jq -r --arg r "$lowrepo" '.closingIssuesReferences[]?
        | select(((.repository.owner.login + "/" + .repository.name) | ascii_downcase) == $r)
        | .number' <<<"$PRJ" 2>/dev/null) || cl_nums=""
    body_lines=$(jq -r --arg r "$lowrepo" "$BODY_REFS_JQ" <<<"$PRJ" 2>/dev/null) || body_lines=""
    if [ -n "$OPT_ISSUE" ]; then
        explicit=1
        cands=$OPT_ISSUE
    elif [ -n "$cl_nums" ]; then
        cands=$cl_nums
    else
        cands=$(printf '%s\n' "$body_lines" | awk 'NF == 2 {print $2}')
    fi
    cands=$(printf '%s\n' "$cands" | sed '/^$/d' | sort -un)
    if [ "$explicit" -eq 1 ] && [ "$OPT_ISSUE" -eq "$PR" ]; then
        ISSUE_N=""
        issue_out escalated why=not_an_issue none
    fi
    while IFS= read -r n; do
        [ -n "$n" ] || continue
        [ "$n" -eq "$PR" ] && continue
        obj=$(gh api "repos/$GH_REPO/issues/$n" </dev/null 2>/dev/null) || issue_out escalated why=issue_lookup_failed none
        jq -e 'type == "object"' >/dev/null 2>&1 <<<"$obj" || issue_out escalated why=issue_lookup_failed none
        if jq -e 'has("pull_request")' >/dev/null 2>&1 <<<"$obj"; then
            if [ "$explicit" -eq 1 ]; then
                issue_out escalated why=not_an_issue none
            fi
            continue
        fi
        remaining="$remaining $n"
        count=$((count + 1))
    done <<<"$cands"
    if [ "$count" -eq 0 ]; then
        issue_out escalated why=no_issue_named none
    elif [ "$count" -gt 1 ]; then
        printf 'settle: the pull request names more than one issue:%s\n' "$remaining" >&2
        issue_out escalated why=several_issues none
    fi
    ISSUE_N=${remaining# }
    # The link is data and decides nothing (step 2).
    if grep -Fxq -- "$ISSUE_N" <<<"$cl_nums" ||
        grep -Fxq -- "closing $ISSUE_N" <<<"$body_lines"; then
        LINKS=closing
    elif grep -Fxq -- "refs $ISSUE_N" <<<"$body_lines"; then
        LINKS=refs
    else
        LINKS=none
    fi
}

# ---------------------------------------------------------------------------
# issue: the marker gate (section 5.2 step 3.2, decision D21)
# ---------------------------------------------------------------------------

PERM_CACHE=""
PERM_RES=""
perm_lookup() {
    # perm_lookup <login>: sets PERM_RES to yes, no or fail. One call per author per run.
    local login=$1 hit out rc re='^[A-Za-z0-9][]A-Za-z0-9._[-]*$'
    hit=$(awk -F'\t' -v l="$login" '$1 == l {print $2; exit}' <<<"$PERM_CACHE")
    if [ -n "$hit" ]; then
        PERM_RES=$hit
        return 0
    fi
    if ! [[ "$login" =~ $re ]]; then
        PERM_RES=no
    else
        out=$(gh api "repos/$GH_REPO/collaborators/$login/permission" --jq .role_name 2>"$WORK/perm.err" </dev/null)
        rc=$?
        if [ "$rc" -eq 0 ]; then
            case "$out" in
                admin | maintain | write | triage) PERM_RES=yes ;;
                null | *[!A-Za-z0-9_-]*) PERM_RES=fail ;;
                *) PERM_RES=no ;;
            esac
        elif grep -q 'HTTP 404' "$WORK/perm.err"; then
            PERM_RES=no
        else
            PERM_RES=fail
        fi
    fi
    PERM_CACHE="$PERM_CACHE$login$TAB$PERM_RES"$'\n'
}

MARK_FOUND=0
MARK_AT=""
MARK_STOP=0
scan_marker() {
    # scan_marker <marker> <issue json> <strict: 1 or 0>
    # A marker counts only on a comment by an author who can already close the issue.
    local mark=$1 json=$2 strict=$3 rows login assoc at
    MARK_FOUND=0
    MARK_AT=""
    MARK_STOP=0
    rows=$(jq -r --arg m "$mark" '.comments[]? | select((.body // "") | contains($m))
        | "\(.author.login // "")|\(.authorAssociation // "")|\(.createdAt // "")"' <<<"$json" 2>/dev/null)
    while IFS='|' read -r login assoc at; do
        [ -n "$login" ] || continue
        case "$assoc" in
            OWNER | MEMBER | COLLABORATOR) ;;
            *) continue ;;
        esac
        perm_lookup "$login"
        case "$PERM_RES" in
            yes)
                MARK_FOUND=1
                if [[ "$at" > "$MARK_AT" ]]; then MARK_AT=$at; fi
                ;;
            fail)
                if [ "$strict" -eq 1 ]; then MARK_STOP=1; fi
                ;;
        esac
    done <<<"$rows"
}

read_issue() {
    # read_issue: sets IV from the state read; a failed read is issue_lookup_failed.
    IV=$(gh issue view "$ISSUE_N" --repo "$GH_REPO" --json state,stateReason,comments </dev/null 2>/dev/null) ||
        issue_out escalated why=issue_lookup_failed none
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$IV" || issue_out escalated why=issue_lookup_failed none
}

REOPEN_RES=""
reopen_status() {
    # reopen_status <proof time>: sets REOPEN_RES to reopened, clear or failed. It prints
    # nothing and never exits, so both the issue step and the precedent step can use it.
    # Reads every page of the timeline, kept to the closed and reopened events.
    # A reopen at or after the proof time counts: the times are whole seconds, so a
    # reopen in the same second as the note cannot be told from one after it.
    local proof=$1 tl line ev at reopened=0 re
    re=$'^(closed|reopened)\t[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$'
    REOPEN_RES=failed
    tl=$(gh api --paginate "repos/$GH_REPO/issues/$ISSUE_N/timeline?per_page=100" --jq '.[] | select(.event=="closed" or .event=="reopened") | [.event, .created_at] | @tsv' </dev/null 2>/dev/null) ||
        return 0
    while IFS= read -r line; do
        [ -n "$line" ] || continue
        [[ "$line" =~ $re ]] || return 0
        ev=${line%%"$TAB"*}
        at=${line#*"$TAB"}
        if [ "$ev" = reopened ] && [[ "$at" > "$proof" || "$at" == "$proof" ]]; then reopened=1; fi
    done <<<"$tl"
    if [ "$reopened" -eq 1 ]; then REOPEN_RES=reopened; else REOPEN_RES=clear; fi
}

reopen_guard() {
    reopen_status "$MARK_AT"
    case "$REOPEN_RES" in
        failed) issue_out escalated why=issue_lookup_failed already_there ;;
        reopened) issue_out escalated why=reopened already_there ;;
    esac
}

# ---------------------------------------------------------------------------
# issue: the verdict (section 5.2 step 4): shape check, then the cross-check
# ---------------------------------------------------------------------------

VERDICT_AWK='
function trim(s) { sub(/^[ \t]+/, "", s); sub(/[ \t\r]+$/, "", s); return s }
function bad(msg) { print "ERR " msg; failed = 1; exit 1 }
function in_set(v, set,   n, a, i) {
  n = split(set, a, " ")
  for (i = 1; i <= n; i++) if (a[i] == v) return 1
  return 0
}
function splitlit(s, arr, sep,   n, i) {
  n = 0
  while ((i = index(s, sep)) > 0) {
    arr[++n] = substr(s, 1, i - 1)
    s = substr(s, i + length(sep))
  }
  arr[++n] = s
  return n
}
function placeholder(v) { return (v ~ /^<[^<>]*>$/) }
function parse_checked(item,   kind, rest, i, rd, fd) {
  if (!match(item, /^\[[a-z_]+\] /)) bad("a checked line has no [kind]: " item)
  kind = substr(item, 2, RLENGTH - 3)
  rest = trim(substr(item, RLENGTH + 1))
  if (!in_set(kind, KINDS)) bad("a checked line has a kind outside the closed set: " kind)
  i = index(rest, " | ")
  if (i == 0) bad("a checked line has no what was found: " item)
  rd = trim(substr(rest, 1, i - 1)); fd = trim(substr(rest, i + 3))
  if (rd == "" || fd == "") bad("a checked line has an empty part: " item)
  if (placeholder(rd) || placeholder(fd)) bad("a placeholder is left in a checked line: " item)
  if ((kind == "target_pr" || kind == "linked_pr") && rd !~ /^PR #[0-9]+$/)
    bad("a " kind " line must name the number as PR #<n>: " item)
  if (kind == "other_pr" && rd !~ /^PR #[0-9]+$/ && rd != "none found")
    bad("an other_pr line must say PR #<n> or none found: " item)
  seenkind[kind] = 1
  printf "CHECKED\t%s\t%s\t%s\n", kind, rd, fd
}
function parse_crit(item,   src, rest, n, p, prs, dl, crit, j, m, q, part, colon, num, files, k, f, t, fn, any, plist, seennum) {
  if (!match(item, /^\[[a-z_]+\] /)) bad("a criteria line has no [source]: " item)
  src = substr(item, 2, RLENGTH - 3)
  rest = trim(substr(item, RLENGTH + 1))
  if (!in_set(src, SOURCES)) bad("a criterion has a source outside the closed set: " src)
  n = splitlit(rest, p, " | ")
  if (n < 3) bad("a criteria line needs four parts: " item)
  prs = trim(p[n]); dl = trim(p[n - 1]); crit = p[1]
  for (j = 2; j <= n - 2; j++) crit = crit " | " p[j]
  crit = trim(crit)
  if (crit == "") bad("a criterion is empty: " item)
  if (placeholder(crit)) bad("a placeholder is left in a criterion: " item)
  if (!in_set(dl, DELIVERED)) bad("a criterion has a delivered word outside the closed set: " dl)
  ncrit++
  plist = ""
  delete seennum
  if (prs == "none") {
    if (dl == "delivered") bad("a criterion marked delivered cites no pull request: " crit)
  } else {
    m = split(prs, q, ";")
    for (j = 1; j <= m; j++) {
      part = trim(q[j])
      if (part !~ /^PR #[0-9]+: .+$/) bad("a cited part is not in the form PR #<n>: <files>: " part)
      colon = index(part, ":")
      num = substr(part, 5, colon - 5)
      files = trim(substr(part, colon + 1))
      k = split(files, f, ",")
      any = 0
      for (t = 1; t <= k; t++) {
        fn = trim(f[t])
        if (fn != "") { any = 1; printf "CITE\t%d\t%s\t%s\n", ncrit, num, fn }
      }
      if (!any) bad("a cited pull request has no file names: " part)
      printf "CRITPR\t%d\t%s\n", ncrit, num
      if (!(num in seennum)) { seennum[num] = 1; plist = plist (plist == "" ? "" : ", ") "PR #" num }
    }
  }
  if (dl == "delivered") ndelivered++
  if (dl == "partly" || dl == "not_delivered") nunmet++
  printf "CRIT\t%d\t%s\t%s\t%s\t%s\n", ncrit, src, crit, dl, plist
}
BEGIN {
  KINDS = "issue_body issue_comments target_pr linked_pr other_pr later_stage remaining_item timeline"
  SOURCES = "test_plan acceptance done_when other"
  DELIVERED = "delivered partly not_delivered unknown"
  VERDICTS = "done not_done unclear_escalate"
  nkeys = 0; section = ""
}
{
  line = $0
  sub(/\r$/, "", line)
  if (line ~ /^[ \t]*$/) next
  if (line ~ /^<!--.*-->[ \t]*$/) next
  if (line ~ /^- /) {
    if (section != "checked" && section != "criteria") bad("a list line outside checked and criteria: " line)
    if (section == "checked") parse_checked(substr(line, 3)); else parse_crit(substr(line, 3))
    next
  }
  if (!match(line, /^[a-z_]+:/)) bad("a line that is neither a key nor a list line: " line)
  key = substr(line, 1, RLENGTH - 1)
  val = trim(substr(line, RLENGTH + 1))
  nkeys++
  if (nkeys == 1 && key != "verdict") bad("the first key is not verdict")
  if (key in seen) bad("a repeated key: " key)
  seen[key] = 1
  if (key == "checked" || key == "criteria") {
    if (val != "") bad(key " must be followed by list lines only")
    section = key
  } else if (key == "verdict" || key == "issue" || key == "pr" || key == "reason" || key == "unsettled" || key == "question") {
    value[key] = val
    section = ""
  } else bad("an unknown key: " key)
}
END {
  if (failed) exit 1
  if (!("verdict" in seen)) bad("there is no verdict key")
  if (!in_set(value["verdict"], VERDICTS)) bad("the verdict is not done, not_done or unclear_escalate")
  if (value["issue"] != WANT_ISSUE) bad("the issue line does not equal the call (a stale file)")
  if (value["pr"] != WANT_PR) bad("the pr line does not equal the call (a stale file)")
  if (!("checked" in seen)) bad("there is no checked list")
  if (!("criteria" in seen)) bad("there is no criteria list")
  if (!seenkind["issue_body"] || !seenkind["issue_comments"] || !seenkind["target_pr"] || !seenkind["other_pr"])
    bad("checked must hold issue_body, issue_comments, target_pr and other_pr")
  if (ncrit < 1) bad("criteria holds no line")
  r = trim(value["reason"])
  if (r == "" || placeholder(r)) bad("the reason is empty or a placeholder")
  if (split(r, w, /[ \t]+/) > 40) bad("the reason is longer than 40 words")
  if (value["verdict"] == "done" && nunmet + 0 > 0) bad("a done verdict has a criterion that is partly or not_delivered")
  if (value["verdict"] == "done" && ndelivered != ncrit) bad("a done verdict needs every criterion delivered")
  if (value["verdict"] == "not_done" && nunmet + 0 < 1) bad("a not_done verdict needs a criterion that is partly or not_delivered")
  if (value["verdict"] == "unclear_escalate" && (trim(value["unsettled"]) == "" || trim(value["question"]) == ""))
    bad("unclear_escalate needs unsettled and question")
  printf "VERDICT\t%s\n", value["verdict"]
  printf "REASON\t%s\n", r
  printf "UNSETTLED\t%s\n", trim(value["unsettled"])
  printf "QUESTION\t%s\n", trim(value["question"])
  printf "NUNMET\t%d\n", nunmet
}
'

EVIDENCE_TABLE_AWK='
/^## / { cur = ""; next }
/^PR #[0-9]+ state=/ {
  n = $2; sub(/^#/, "", n)
  st = $3; sub(/^state=/, "", st)
  tr = $5; sub(/^files_truncated=/, "", tr)
  printf "H\t%s\t%s\t%s\n", n, st, tr
  cur = n
  next
}
/^file: / { if (cur != "") printf "F\t%s\t%s\n", cur, substr($0, 7) }
'

verdict_refuse() {
    printf 'settle: verdict refused: %s\n' "$1" >&2
    return 1
}

# verdict_load: checks the verdict file against its shape and against the evidence.
# Sets V_WORD, V_REASON, V_UNSETTLED, V_QUESTION, V_RECORDS (the CRIT lines) and V_UNMET.
verdict_load() {
    local file=$OPT_VERDICT dir=$OPT_DIR out rc err ev table kind rd num n f st
    [ -n "$dir" ] && [ -d "$dir" ] || verdict_refuse "--dir is missing or is not a directory" || return 1
    ev="$dir/evidence.md"
    [ -r "$ev" ] || verdict_refuse "the evidence file is missing or unreadable" || return 1
    [ -f "$file" ] && [ -r "$file" ] && [ -s "$file" ] || verdict_refuse "the verdict file is missing, unreadable or empty" || return 1
    [ "$(sed -n 1p "$ev")" = "issue: $GH_REPO#$ISSUE_N" ] && [ "$(sed -n 2p "$ev")" = "pr: $PR" ] ||
        verdict_refuse "the evidence file names another issue or pull request" || return 1
    tr '\t' ' ' <"$file" >"$WORK/verdict.txt"
    if text_refused "$WORK/verdict.txt" "$PR_TITLE"; then
        verdict_refuse "the text breaks the title, name, dash or token rule" || return 1
    fi
    out=$(awk -v WANT_ISSUE="$GH_REPO#$ISSUE_N" -v WANT_PR="$PR" "$VERDICT_AWK" "$WORK/verdict.txt")
    rc=$?
    if [ "$rc" -ne 0 ]; then
        err=$(grep '^ERR ' <<<"$out" | sed -n 1p)
        verdict_refuse "${err#ERR }" || return 1
    fi
    table=$(awk "$EVIDENCE_TABLE_AWK" "$ev")
    V_WORD=$(printf '%s\n' "$out" | awk -F'\t' '$1 == "VERDICT" {print $2}')
    V_REASON=$(printf '%s\n' "$out" | awk -F'\t' '$1 == "REASON" {print $2}')
    V_UNSETTLED=$(printf '%s\n' "$out" | awk -F'\t' '$1 == "UNSETTLED" {print $2}')
    V_QUESTION=$(printf '%s\n' "$out" | awk -F'\t' '$1 == "QUESTION" {print $2}')
    V_UNMET=$(printf '%s\n' "$out" | awk -F'\t' '$1 == "NUNMET" {print $2}')
    V_RECORDS=$(printf '%s\n' "$out" | awk -F'\t' '$1 == "CRIT"')
    # (a) every cited pull request is the target or was read; for a done verdict it merged.
    while IFS="$TAB" read -r kind rd num; do
        [ "$kind" = CRITPR ] || continue
        st=$(awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $3; exit}' <<<"$table")
        if [ -z "$st" ] && [ "$num" != "$PR" ]; then
            verdict_refuse "a criterion cites PR #$num, which the evidence does not hold" || return 1
        fi
        if [ "$V_WORD" = "done" ] && [ -n "$st" ] && [ "$st" != MERGED ]; then
            verdict_refuse "a done verdict cites PR #$num, which is not merged in the evidence" || return 1
        fi
    done < <(printf '%s\n' "$out" | awk -F'\t' '$1 == "CRITPR" {print $1 "\t" $2 "\t" $3}')
    # (b) every cited file is one the evidence lists, unless that list is truncated.
    while IFS="$TAB" read -r kind rd num f; do
        [ "$kind" = CITE ] || continue
        st=$(awk -F'\t' -v n="$num" '$1 == "H" && $2 == n {print $4; exit}' <<<"$table")
        [ -n "$st" ] || continue
        [ "$st" = yes ] && continue
        if ! grep -Fxq -- "F$TAB$num$TAB$f" <<<"$table"; then
            verdict_refuse "PR #$num is cited with a file the evidence does not list: $f" || return 1
        fi
    done < <(printf '%s\n' "$out" | awk -F'\t' '$1 == "CITE"')
    # (c) the number on a target_pr or linked_pr line was read.
    while IFS="$TAB" read -r kind rd num; do
        case "$rd" in
            target_pr | linked_pr)
                n=${num#PR #}
                st=$(awk -F'\t' -v n="$n" '$1 == "H" && $2 == n {print $3; exit}' <<<"$table")
                if [ -z "$st" ] && [ "$n" != "$PR" ]; then
                    verdict_refuse "a $rd line names PR #$n, which the evidence does not hold" || return 1
                fi
                ;;
        esac
    done < <(printf '%s\n' "$out" | awk -F'\t' '$1 == "CHECKED" {print $1 "\t" $2 "\t" $3}')
    return 0
}

# ---------------------------------------------------------------------------
# issue: the writes (section 5.2 steps 3.3, 3.4, 4 and 5)
# ---------------------------------------------------------------------------

merger_name() {
    local login name
    login=$(jq -r '.mergedBy.login // ""' <<<"$PRJ" 2>/dev/null)
    if [ -z "$login" ]; then
        printf 'someone GitHub does not name'
        return 0
    fi
    name=$(gh api "users/$login" --jq .name </dev/null 2>/dev/null)
    name=${name%%$'\n'*}
    name=${name//$'\r'/}
    case "$name" in
        '' | null) name=$login ;;
    esac
    printf '%s' "$name"
}

# criteria_lines <kind>: the note's list, at most 10 lines and then "and <k> more".
criteria_lines() {
    local kind=$1 total=0 shown=0 idx crit dl plist out=""
    while IFS="$TAB" read -r _ idx _ crit dl plist; do
        [ -n "$idx" ] || continue
        if [ "$kind" = closing ]; then
            :
        else
            case "$dl" in
                partly | not_delivered) ;;
                *) continue ;;
            esac
        fi
        total=$((total + 1))
        [ "$shown" -lt 10 ] || continue
        shown=$((shown + 1))
        if [ "$kind" = closing ]; then
            out="$out- $crit ($plist)"$'\n'
        elif [ -n "$plist" ]; then
            out="$out- $crit (delivered in part by $plist)"$'\n'
        else
            out="$out- $crit (no pull request yet)"$'\n'
        fi
    done <<<"$V_RECORDS"
    if [ "$total" -gt 10 ]; then
        out="${out}and $((total - 10)) more"$'\n'
    fi
    printf '%s' "${out%$'\n'}"
}

NOTE_VALUE=none

post_note() {
    # post_note <template> <marker> NAME=value ... : posts the note once and reads it back.
    local template=$1 marker=$2 body
    shift 2
    if ! body=$(render "$template" "$@"); then
        printf 'settle: the note could not be rendered\n' >&2
        issue_out escalated why=note_failed none
    fi
    if ! gh issue comment "$ISSUE_N" --repo "$GH_REPO" --body "$body" </dev/null >/dev/null 2>"$WORK/post.err"; then
        cat -- "$WORK/post.err" >&2
        printf 'settle: posting the note failed\n' >&2
        issue_out escalated why=note_failed none
    fi
    if ! IV=$(gh issue view "$ISSUE_N" --repo "$GH_REPO" --json state,stateReason,comments </dev/null 2>/dev/null); then
        printf 'settle: the comments could not be read back\n' >&2
        issue_out escalated why=note_failed none
    fi
    scan_marker "$marker" "$IV" 0
    if [ "$MARK_FOUND" -ne 1 ]; then
        printf 'settle: the note marker was not read back on a comment that counts\n' >&2
        issue_out escalated why=note_failed none
    fi
    NOTE_VALUE=posted
}

do_close() {
    # do_close <note value>: write 2, the close, guarded by the state.
    local note=$1 state
    state=$(gh issue view "$ISSUE_N" --repo "$GH_REPO" --json state </dev/null 2>/dev/null | jq -r '.state // ""' 2>/dev/null)
    [ -n "$state" ] || issue_out escalated why=issue_lookup_failed "$note"
    if [ "$state" = CLOSED ]; then
        issue_out already_final how=already_closed "$note"
    fi
    local rc=0
    gh issue close "$ISSUE_N" --repo "$GH_REPO" --reason completed </dev/null >/dev/null 2>&1 || rc=$?
    state=$(gh issue view "$ISSUE_N" --repo "$GH_REPO" --json state </dev/null 2>/dev/null | jq -r '.state // ""' 2>/dev/null)
    if [ "$state" = CLOSED ]; then
        if [ "$rc" -eq 0 ]; then
            issue_out settled how=closed_now "$note"
        fi
        issue_out already_final how=already_closed "$note"
    fi
    issue_out escalated why=close_failed "$note"
}

link_sentence() {
    case "$LINKS" in
        closing) printf 'closes this issue with a closing keyword' ;;
        refs) printf 'names this issue without closing it' ;;
        *) printf 'does not name this issue, so this note is the link' ;;
    esac
}

# set_merger_name: MERGER is the name the note credits; a profile name that the text checks
# refuse becomes the login. Call it directly, never inside $(): text_refused can end the run.
set_merger_name() {
    MERGER=$(merger_name)
    printf '%s\n' "$MERGER" >"$WORK/merger.txt"
    if text_refused "$WORK/merger.txt" ""; then
        MERGER=$(jq -r '.mergedBy.login // "someone GitHub does not name"' <<<"$PRJ" 2>/dev/null)
    fi
}

write_done() {
    # The two guarded writes of a done verdict.
    local what name date commit sentence_file
    what=${OPT_WHAT:-}
    # Flatten first, so the check reads the sentence exactly as it will be posted: a
    # label and a value on two lines would pass a line by line check and join later.
    what=$(printf '%s' "$what" | tr '\r\n' '  ')
    sentence_file="$WORK/what.txt"
    printf '%s\n' "$what" >"$sentence_file"
    if [ -z "$what" ] || text_refused "$sentence_file" "$PR_TITLE"; then
        what="$PR_FILES files changed."
    fi
    set_merger_name
    name=$MERGER
    date=$(jq -r '(.mergedAt // "") | split("T")[0]' <<<"$PRJ" 2>/dev/null)
    commit=$(jq -r '(.mergeCommit.oid // "unknown") | .[0:7]' <<<"$PRJ" 2>/dev/null)
    [ -n "$date" ] || date=unknown
    post_note "$TEMPLATES_DIR/closing-note.md" "$DONE_MARK" \
        "REPO=$GH_REPO" "PR=$PR" "DATE=$date" "NAME=$name" "COMMIT=$commit" \
        "WHAT=$what" "REASON=$V_REASON" "CRITERIA=$(criteria_lines closing)" \
        "LINK_SENTENCE=$(link_sentence)"
    do_close "$NOTE_VALUE"
}

write_not_done() {
    local name date commit note=posted
    scan_marker "$ND_MARK" "$IV" 0
    if [ "$MARK_FOUND" -eq 1 ]; then
        note=already_there
    else
        set_merger_name
        name=$MERGER
        date=$(jq -r '(.mergedAt // "") | split("T")[0]' <<<"$PRJ" 2>/dev/null)
        commit=$(jq -r '(.mergeCommit.oid // "unknown") | .[0:7]' <<<"$PRJ" 2>/dev/null)
        [ -n "$date" ] || date=unknown
        post_note "$TEMPLATES_DIR/not-done-note.md" "$ND_MARK" \
            "REPO=$GH_REPO" "PR=$PR" "DATE=$date" "NAME=$name" "COMMIT=$commit" \
            "REMAINING=$(criteria_lines remaining)" "REASON=$V_REASON"
    fi
    issue_out settled how=left_open "$note" "remaining=$V_UNMET"
}

# ---------------------------------------------------------------------------
# issue
# ---------------------------------------------------------------------------

load_pr() {
    # load_pr: sets PRJ, PR_TITLE and PR_FILES; a failed read is issue_lookup_failed.
    # Shared by the issue step and the audit step, so the one read of the pull request
    # stays a single line of this script.
    PRJ=$(gh pr view "$PR" --repo "$GH_REPO" --json number,title,body,closingIssuesReferences,mergedAt,mergedBy,mergeCommit,changedFiles </dev/null 2>/dev/null) ||
        issue_out escalated why=issue_lookup_failed none
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$PRJ" || issue_out escalated why=issue_lookup_failed none
    # A pull request that has not merged (empty mergedAt) is refused before anything else is read.
    if ! jq -e '(.mergedAt // "") != ""' >/dev/null 2>&1 <<<"$PRJ"; then
        ISSUE_N=$OPT_ISSUE
        issue_out escalated why=not_merged none
    fi
    PR_TITLE=$(jq -r '.title // ""' <<<"$PRJ" | head -n 1)
    PR_FILES=$(jq -r '.changedFiles // ((.files // []) | length) // 0' <<<"$PRJ" 2>/dev/null)
    [ -n "$PR_FILES" ] || PR_FILES=0
}

cmd_issue() {
    [ $# -ge 1 ] || setfail usage "issue needs <PR>"
    parse_pr "$1"
    shift
    OPT_ISSUE="" OPT_MATCH="" OPT_VERDICT="" OPT_DIR="" OPT_WHAT=""
    while [ $# -gt 0 ]; do
        once "$1"
        case "$1" in
            --issue)
                need_value "$1" $#
                is_number "$2" || setfail usage "--issue needs a number"
                OPT_ISSUE=$((10#$2))
                shift 2
                ;;
            --match) need_value "$1" $#; set_match "$2"; shift 2 ;;
            --verdict) need_value "$1" $#; OPT_VERDICT=$2; shift 2 ;;
            --dir) need_value "$1" $#; OPT_DIR=$2; shift 2 ;;
            --what) need_value "$1" $#; OPT_WHAT=$2; shift 2 ;;
            *) setfail usage "unknown argument $1" ;;
        esac
    done
    if [ "$OPT_MATCH" = differs ]; then
        ISSUE_N=$OPT_ISSUE
        issue_out escalated why=merge_differs none
    fi
    resolve_repo
    make_work
    DONE_MARK="<!-- sc:closeout pr=$PR -->"
    ND_MARK="<!-- sc:closeout pr=$PR verdict=not_done -->"

    load_pr

    find_issue
    read_issue
    local state sr extra=""
    state=$(jq -r '.state // ""' <<<"$IV")
    if [ "$state" = CLOSED ]; then
        sr=$(jq -r '.stateReason // ""' <<<"$IV")
        case "$sr" in
            '' | *[!A-Za-z_]*) ;;
            *) extra="reason=$sr" ;;
        esac
        issue_out already_final how=already_closed none "$extra"
    fi

    # The gate: a done marker that counts means an earlier run judged the issue done.
    scan_marker "$DONE_MARK" "$IV" 1
    if [ "$MARK_STOP" -eq 1 ]; then
        issue_out escalated why=issue_lookup_failed already_there
    fi
    if [ "$MARK_FOUND" -eq 1 ]; then
        reopen_guard
        do_close already_there
    fi

    # No counting marker: the issue needs a done verdict.
    [ -n "$OPT_VERDICT" ] || issue_out escalated why=no_verdict none
    if ! verdict_load; then
        issue_out escalated why=no_verdict none
    fi
    case "$V_WORD" in
        done) write_done ;;
        not_done) write_not_done ;;
        unclear_escalate)
            printf 'settle: unsettled: %s\n' "$V_UNSETTLED" >&2
            printf 'settle: question: %s\n' "$V_QUESTION" >&2
            issue_out escalated why=unclear none
            ;;
    esac
    issue_out escalated why=no_verdict none
}

# ---------------------------------------------------------------------------
# audit: a merged pull request that names its issue with a closing word, while the
# done-check verdict still lists criteria that are not delivered. It only reports.
# ---------------------------------------------------------------------------

cmd_audit() {
    [ $# -ge 1 ] || setfail usage "audit needs <PR>"
    parse_pr "$1"
    shift
    OPT_ISSUE="" OPT_MATCH="" OPT_VERDICT="" OPT_DIR="" OPT_WHAT=""
    while [ $# -gt 0 ]; do
        once "$1"
        case "$1" in
            --issue)
                need_value "$1" $#
                is_number "$2" || setfail usage "--issue needs a number"
                OPT_ISSUE=$((10#$2))
                shift 2
                ;;
            --match) need_value "$1" $#; set_match "$2"; shift 2 ;;
            --verdict) need_value "$1" $#; OPT_VERDICT=$2; shift 2 ;;
            --dir) need_value "$1" $#; OPT_DIR=$2; shift 2 ;;
            *) setfail usage "unknown argument $1" ;;
        esac
    done
    OUT_KIND=AUDIT
    if [ "$OPT_MATCH" = differs ]; then
        ISSUE_N=$OPT_ISSUE
        issue_out escalated why=merge_differs none
    fi
    resolve_repo
    make_work
    load_pr

    # Branch order: the lookup, then the link, then the verdict. The state of the issue
    # (open or closed) does not change the branch, so a reopened or still open issue is
    # audited like a closed one.
    find_issue
    read_issue
    if [ "$LINKS" != closing ]; then
        issue_out clear how=not_closing none
    fi
    [ -n "$OPT_VERDICT" ] || issue_out escalated why=no_verdict none
    if ! verdict_load; then
        issue_out escalated why=no_verdict none
    fi
    case "$V_WORD" in
        done) issue_out clear how=done none ;;
        not_done) issue_out flagged how=remaining none "remaining=$V_UNMET" ;;
        unclear_escalate)
            printf 'settle: unsettled: %s\n' "$V_UNSETTLED" >&2
            printf 'settle: question: %s\n' "$V_QUESTION" >&2
            issue_out escalated why=unclear none
            ;;
    esac
    issue_out escalated why=no_verdict none
}

# ---------------------------------------------------------------------------
# precedent: one marked comment on a solved issue, which /sc:issue reads later
# (issue 1456). It checks, posts at most one comment and always exits 0, so a
# registry failure never changes the ISSUE, TASK or TERMINAL result.
# ---------------------------------------------------------------------------

precedent_out() {
    # precedent_out <status> <how=... or why=...>: the one PRECEDENT line; always exit 0.
    printf 'PRECEDENT %s n=%s pr=%s %s\n' "$1" "${OPT_ISSUE:-none}" "$PR" "$2"
    exit 0
}

prec_issue_out() {
    # The stand-in for issue_out while this step runs: load_pr and read_issue end
    # through issue_out, which exits 1 on escalated.
    case "$2" in
        why=not_merged) precedent_out not_written why=not_merged ;;
        *) precedent_out failed why=read_failed ;;
    esac
}

prec_entry() {
    # prec_entry <files json> <merge commit> <base> <kind> <mode> <area> <summary> <closed_at>:
    # prints the entry as sorted JSON (section 3.2 of the design). The files come from one
    # read of the pull request; a deleted path is listed in deleted and nowhere else.
    jq -S --arg repo "$GH_REPO" --argjson issue "$OPT_ISSUE" --argjson pr "$PR" \
        --arg mc "$2" --arg base "$3" --arg kind "$4" --arg mode "$5" --arg area "$6" \
        --arg summary "$7" --arg closed "$8" --argjson total "$PR_FILES" '
        def safe: type == "string"
            and test("^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$")
            and ((split("/") | index("..")) == null)
            and (test("//") | not)
            and (startswith(".git/") | not);
        def istest: test("(^|/)(tests?|__tests__)/") or test("(^|/)test_[^/]*$")
            or test("_test\\.[a-z]+$") or test("\\.(test|spec)\\.[a-z]+$");
        (.files // [])[0:100] as $listed
        | [$listed[] | select((.changeType // "") != "DELETED") | .path | select(safe)] as $files
        | [$listed[] | select((.changeType // "") == "DELETED") | .path | select(safe)] as $deleted
        | {v: 1, repo: $repo, issue: $issue, pr: $pr, merge_commit: $mc, base: $base,
           kind: $kind, mode: $mode, area: $area, files: $files,
           tests: [$files[] | select(istest)],
           files_truncated: ($total > ($listed | length)),
           deleted: $deleted, summary: $summary, closed_at: $closed,
           other_merged_prs: []}' <<<"$1"
}

PREC_SAME=0
PREC_DIFF=0
PREC_STOP=0
prec_scan() {
    # prec_scan <issue json> <entry> <full>: counts the comments that carry the marker of this
    # key and come from an author who can close the issue (the rule of scan_marker). PREC_SAME
    # counts those whose payload equals the entry, PREC_DIFF the others (an unreadable payload
    # included), and PREC_STOP is 1 when a permission lookup failed. With full 0 the summary
    # and the closing date are left out of the comparison, because a later run words them
    # again; with full 1 the whole payload must match.
    local json=$1 want=$2 full=$3 rows row login assoc payload got filter='.'
    PREC_SAME=0 PREC_DIFF=0 PREC_STOP=0
    [ "$full" -eq 1 ] || filter='del(.summary, .closed_at)'
    want=$(jq -S -c "$filter" <<<"$want" 2>/dev/null) || want=""
    rows=$(jq -c --arg m "$PREC_MARK" '.comments[]? | select((.body // "") | contains($m))
        | {login: (.author.login // ""), assoc: (.authorAssociation // ""),
           payload: ((.body // "") | split($m) | (.[1] // "") | split("```json\n") | (.[1] // "")
                     | split("\n```") | .[0])}' <<<"$json" 2>/dev/null) || {
        PREC_STOP=1
        return 0
    }
    while IFS= read -r row; do
        [ -n "$row" ] || continue
        login=$(jq -r '.login' <<<"$row")
        assoc=$(jq -r '.assoc' <<<"$row")
        case "$assoc" in
            OWNER | MEMBER | COLLABORATOR) ;;
            *) continue ;;
        esac
        perm_lookup "$login"
        case "$PERM_RES" in
            yes) ;;
            fail)
                PREC_STOP=1
                continue
                ;;
            *) continue ;;
        esac
        payload=$(jq -r '.payload' <<<"$row")
        got=$(jq -S -c "$filter" <<<"$payload" 2>/dev/null) || got=""
        if [ -n "$got" ] && [ "$got" = "$want" ]; then
            PREC_SAME=$((PREC_SAME + 1))
        else
            PREC_DIFF=$((PREC_DIFF + 1))
        fi
    done <<<"$rows"
}

cmd_precedent() {
    [ $# -ge 1 ] || setfail usage "precedent needs <PR>"
    parse_pr "$1"
    shift
    OPT_ISSUE="" OPT_MATCH="" OPT_VERDICT="" OPT_DIR="" OPT_WHAT="" OPT_KIND="" OPT_AREA=""
    while [ $# -gt 0 ]; do
        once "$1"
        case "$1" in
            --issue)
                need_value "$1" $#
                is_number "$2" || setfail usage "--issue needs a number"
                OPT_ISSUE=$((10#$2))
                shift 2
                ;;
            --match) need_value "$1" $#; set_match "$2"; shift 2 ;;
            --verdict) need_value "$1" $#; OPT_VERDICT=$2; shift 2 ;;
            --dir) need_value "$1" $#; OPT_DIR=$2; shift 2 ;;
            --what) need_value "$1" $#; OPT_WHAT=$2; shift 2 ;;
            --kind) need_value "$1" $#; OPT_KIND=$2; shift 2 ;;
            --area) need_value "$1" $#; OPT_AREA=$2; shift 2 ;;
            *) setfail usage "unknown argument $1" ;;
        esac
    done
    [ -n "$OPT_MATCH" ] || setfail usage "precedent needs --match"
    ISSUE_N=$OPT_ISSUE
    # Step 1: the merge. A match that differs, or a pull request that has not merged, ends here.
    if [ "$OPT_MATCH" = differs ]; then
        precedent_out not_written why=merge_differs
    fi
    [ -n "$OPT_ISSUE" ] && [ "$OPT_ISSUE" -ne "$PR" ] || precedent_out not_written why=no_issue
    resolve_repo
    make_work
    issue_out() { prec_issue_out "$@"; }
    DONE_MARK="<!-- sc:closeout pr=$PR -->"
    PREC_MARK="<!-- sc:precedent v1 pr=$PR issue=$OPT_ISSUE -->"
    load_pr
    local mc fj
    mc=$(jq -r '.mergeCommit.oid // ""' <<<"$PRJ")
    [[ "$mc" =~ ^[0-9a-f]{40}$ ]] || precedent_out failed why=bad_merge_commit
    fj=$(gh pr view "$PR" --repo "$GH_REPO" --json files,baseRefName </dev/null 2>/dev/null) ||
        precedent_out failed why=read_failed
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$fj" || precedent_out failed why=read_failed

    # Step 2: the issue is closed as completed, and it is the issue of this run.
    read_issue
    local state sr
    state=$(jq -r '.state // ""' <<<"$IV")
    sr=$(jq -r '.stateReason // ""' <<<"$IV")
    [ "$state" = CLOSED ] || precedent_out not_written why=not_closed
    [ "$sr" = COMPLETED ] || precedent_out not_written why=not_completed

    # Step 3: proof that the issue is done, then the reopen check at the proof time.
    local proof="" proof_at="" ev mt mat
    if [ -n "$OPT_VERDICT" ] && verdict_load; then
        case "$V_WORD" in
            done) proof=V ;;
            *) precedent_out not_written why=not_done ;;
        esac
    fi
    if [ "$proof" = V ]; then
        ev="$OPT_DIR/evidence.md"
        mt=$(stat -c %Y "$ev" 2>/dev/null || stat -f %m "$ev" 2>/dev/null) || mt=""
        mat=$(jq -rn --arg t "$(jq -r '.mergedAt // ""' <<<"$PRJ")" '$t | fromdateiso8601' 2>/dev/null) || mat=""
        if ! is_number "$mt" || ! is_number "$mat"; then
            precedent_out failed why=read_failed
        fi
        [ "$mt" -gt "$mat" ] || precedent_out not_written why=stale_evidence
        proof_at=$(jq -rn --argjson e "$mt" '$e | todate')
    else
        scan_marker "$DONE_MARK" "$IV" 1
        [ "$MARK_STOP" -eq 0 ] || precedent_out failed why=read_failed
        [ "$MARK_FOUND" -eq 1 ] || precedent_out not_written why=no_proof
        proof_at=$MARK_AT
    fi
    reopen_status "$proof_at"
    case "$REOPEN_RES" in
        reopened) precedent_out not_written why=reopened ;;
        failed) precedent_out failed why=timeline_unavailable ;;
    esac

    # Step 4: the entry. Missing metadata never skips it.
    local tj tname mode kind area what summary closed base entry body
    tj=$(gh issue view "$OPT_ISSUE" --repo "$GH_REPO" --json issueType </dev/null 2>/dev/null) || tj=""
    tname=$(jq -r '.issueType.name // ""' <<<"$tj" 2>/dev/null) || tname=""
    case "$tname" in
        '') mode=unknown ;;
        [Bb]ug) mode=bug ;;
        *) mode=feature ;;
    esac
    kind=$OPT_KIND
    [[ "$kind" =~ ^[a-z][a-z0-9-]{1,39}$ ]] || kind=uncategorized
    case "$OPT_AREA" in
        cicd | command | skill | agent | hook | cli | core | docs | tests | install | other) area=$OPT_AREA ;;
        *) area=other ;;
    esac
    what=$(printf '%s' "$OPT_WHAT" | tr '\r\n' '  ')
    printf '%s\n' "$what" >"$WORK/what.txt"
    if [ -z "$what" ] || text_refused "$WORK/what.txt" "$PR_TITLE"; then
        what="$PR_FILES files changed."
    fi
    summary=$(printf '%s' "$what" | awk '{n = (NF > 25) ? 25 : NF; out = $1; for (i = 2; i <= n; i++) out = out " " $i; print out}')
    # The reader refuses a summary over 500 characters, so the writer keeps to the same limit.
    [ "${#summary}" -le 500 ] || summary="$PR_FILES files changed."
    closed=${proof_at%%T*}
    [[ "$closed" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || closed=$(jq -r '(.mergedAt // "") | split("T")[0]' <<<"$PRJ")
    base=$(jq -r '.baseRefName // ""' <<<"$fj")
    [[ "$base" =~ ^[A-Za-z0-9._/-]{1,100}$ ]] || base=unknown
    entry=$(prec_entry "$fj" "$mc" "$base" "$kind" "$mode" "$area" "$summary" "$closed") ||
        precedent_out failed why=read_failed

    # Step 5: repeat safety. Read the comments again; a comment of a trusted author with the
    # marker of this key decides whether to post at all.
    read_issue
    prec_scan "$IV" "$entry" 0
    [ "$PREC_STOP" -eq 0 ] || precedent_out failed why=read_failed
    [ "$PREC_DIFF" -eq 0 ] || precedent_out conflict why=differing_payload
    [ "$PREC_SAME" -eq 0 ] || precedent_out already_present how=already_there
    body=$(render "$TEMPLATES_DIR/precedent-note.md" "PR=$PR" "ISSUE=$OPT_ISSUE" "PAYLOAD=$entry") ||
        precedent_out failed why=note_failed
    [ "$(printf '%s' "$body" | wc -c)" -le 49152 ] || precedent_out not_written why=too_large
    printf '%s\n' "$body" | grep -vF -e 'sc:precedent' >"$WORK/note.txt" || true
    if text_refused "$WORK/note.txt" ""; then
        precedent_out not_written why=refused_text
    fi

    # Post once, then read the comments back whatever the post said: a post whose answer was
    # lost may have landed, and nothing is posted again in this run. The whole payload is
    # compared, not only the marker.
    gh issue comment "$OPT_ISSUE" --repo "$GH_REPO" --body "$body" </dev/null >/dev/null 2>"$WORK/post.err" || true
    IV=$(gh issue view "$OPT_ISSUE" --repo "$GH_REPO" --json state,stateReason,comments </dev/null 2>/dev/null) ||
        precedent_out failed why=note_failed
    prec_scan "$IV" "$entry" 1
    [ "$PREC_STOP" -eq 0 ] || precedent_out failed why=note_failed
    [ "$PREC_DIFF" -eq 0 ] || precedent_out failed why=read_back_mismatch
    [ "$PREC_SAME" -ge 1 ] || precedent_out failed why=note_failed
    precedent_out recorded how=posted
}

# ---------------------------------------------------------------------------
# evidence (section 5.2 step 4, "The evidence, read by a script")
# ---------------------------------------------------------------------------

EV_DIR=""
ev_fail() {
    printf 'settle: %s\n' "$1" >&2
    if [ -n "$EV_DIR" ] && [ -d "$EV_DIR" ]; then
        rm -rf -- "$EV_DIR"
    fi
    printf 'EVIDENCE fail why=gh_failed\n'
    exit 1
}

# quote: every line of text written by a person starts with a fixed quote marker, so
# quoted text can never form a header line or a file line of the evidence file.
quote() {
    tr -d '\r' | sed 's/^/> /'
}

cmd_evidence() {
    [ $# -ge 1 ] || setfail usage "evidence needs <PR>"
    parse_pr "$1"
    shift
    OPT_ISSUE="" OPT_MATCH=""
    while [ $# -gt 0 ]; do
        once "$1"
        case "$1" in
            --issue)
                need_value "$1" $#
                is_number "$2" || setfail usage "--issue needs a number"
                OPT_ISSUE=$((10#$2))
                shift 2
                ;;
            --match) need_value "$1" $#; set_match "$2"; shift 2 ;;
            *) setfail usage "unknown argument $1" ;;
        esac
    done
    [ -n "$OPT_ISSUE" ] || setfail usage "evidence needs --issue N"
    if [ "$OPT_MATCH" = differs ]; then
        printf 'EVIDENCE escalated why=merge_differs\n'
        exit 1
    fi
    resolve_repo
    local n=$OPT_ISSUE slug
    slug=$(printf '%s' "$GH_REPO" | sed 's#/#__#; s#[^A-Za-z0-9_.-]#_#g')
    EV_DIR=$(mktemp -d "${TMPDIR:-/tmp}/sc-closeout-${slug}__${PR}.XXXXXX") ||
        setfail mktemp_failed "cannot make the evidence directory"
    chmod 700 "$EV_DIR"
    local ev="$EV_DIR/evidence.md" truncated=no lowrepo

    local iss tpr tl all open evt
    iss=$(gh issue view "$n" --repo "$GH_REPO" --json title,body,state,comments </dev/null 2>/dev/null) ||
        ev_fail "the issue could not be read"
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$iss" || ev_fail "the issue answer is not JSON"
    tpr=$(gh pr view "$PR" --repo "$GH_REPO" --json body,files,changedFiles,baseRefName,mergedAt,closingIssuesReferences,statusCheckRollup </dev/null 2>/dev/null) ||
        ev_fail "the pull request could not be read"
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$tpr" || ev_fail "the pull request answer is not JSON"
    # A pull request that has not merged (empty mergedAt) is refused: no evidence is kept.
    if ! jq -e '(.mergedAt // "") != ""' >/dev/null 2>&1 <<<"$tpr"; then
        rm -rf -- "$EV_DIR"
        printf 'EVIDENCE escalated why=not_merged\n'
        exit 1
    fi
    tl=$(gh api "repos/$GH_REPO/issues/$n/timeline?per_page=100" </dev/null 2>/dev/null) ||
        ev_fail "the timeline could not be read"
    jq -e 'type == "array"' >/dev/null 2>&1 <<<"$tl" || ev_fail "the timeline answer is not a list"
    all=$(gh pr list --repo "$GH_REPO" --state all --search "$n" --limit 10 --json number,state,mergedAt,baseRefName </dev/null 2>/dev/null) ||
        ev_fail "the pull request search failed"
    jq -e 'type == "array"' >/dev/null 2>&1 <<<"$all" || ev_fail "the search answer is not a list"
    open=$(gh pr list --repo "$GH_REPO" --state open --search "$n" --limit 10 --json number,baseRefName,headRefName </dev/null 2>/dev/null) ||
        ev_fail "the open pull request search failed"
    jq -e 'type == "array"' >/dev/null 2>&1 <<<"$open" || ev_fail "the open search answer is not a list"

    lowrepo=$(printf '%s' "$GH_REPO" | tr '[:upper:]' '[:lower:]')
    # Candidates: merged first, then open, then the rest; the target comes first of all.
    local cand_json ncands
    # The timeline can hold large bodies, so it goes in on standard input (a single
    # argument is limited to about 128 KiB); the two search lists are small.
    cand_json=$(jq --argjson all "$all" --argjson open "$open" \
        --arg r "$lowrepo" --argjson pr "$PR" --argjson n "$n" '
        . as $tl
        | def rank: if . == "MERGED" then 0 elif . == "OPEN" then 1 else 2 end;
        ( [ $tl[] | select(.event == "cross-referenced")
            | select(.source.issue.pull_request != null)
            | select(((.source.issue.repository.full_name // ((.source.issue.repository_url // "") | sub("^.*/repos/"; ""))) | ascii_downcase) == $r)
            | {number: .source.issue.number,
               state: (if .source.issue.pull_request.merged_at != null then "MERGED"
                       elif .source.issue.state == "open" then "OPEN" else "CLOSED" end)} ]
          + [ $all[] | {number: .number, state: .state} ]
          + [ $open[] | {number: .number, state: "OPEN"} ] )
        | map(select(.number != $pr and .number != $n))
        | group_by(.number) | map(.[0])
        | sort_by([(.state | rank), .number])' <<<"$tl" 2>/dev/null) || ev_fail "cannot join the pull request lists"
    ncands=$(jq 'length' <<<"$cand_json")
    local numbers
    numbers="$PR $(jq -r '.[0:9][].number' <<<"$cand_json" | tr '\n' ' ')"
    [ "$ncands" -le 9 ] || truncated=yes

    {
        printf 'issue: %s#%s\n' "$GH_REPO" "$n"
        printf 'pr: %s\n' "$PR"
        printf '## Issue\n'
        printf 'state: %s\n' "$(jq -r '.state // ""' <<<"$iss")"
        printf 'title:\n'
        jq -r '.title // ""' <<<"$iss" | quote
        printf 'body:\n'
        jq -r '(.body // "") | .[0:20000]' <<<"$iss" | quote
    } >"$ev"
    [ "$(jq -r '(.body // "") | length' <<<"$iss")" -le 20000 ] || truncated=yes
    local ncomments shown
    ncomments=$(jq '(.comments // []) | length' <<<"$iss")
    shown=$ncomments
    if [ "$ncomments" -gt 30 ]; then
        shown=30
        truncated=yes
    fi
    printf '## Comments (%s of %s)\n' "$shown" "$ncomments" >>"$ev"
    local i=0 head
    while [ "$i" -lt "$shown" ]; do
        head=$(jq -r --argjson i "$i" '.comments[$i] | "comment author=\(.author.login // "unknown") association=\(.authorAssociation // "NONE") at=\(.createdAt // "")" | gsub("[\r\n]"; "?")' <<<"$iss")
        printf '%s\n' "$head" >>"$ev"
        jq -r --argjson i "$i" '.comments[$i].body // ""' <<<"$iss" | quote >>"$ev"
        i=$((i + 1))
    done

    # Pull requests read: at most 10 (the target first), one header each.
    local k=0 num pj files_total listed ptrunc state body_limit nchecks nshown
    for num in $numbers; do
        pj=$(gh pr view "$num" --repo "$GH_REPO" --json state,mergedAt,baseRefName,body,files,changedFiles </dev/null 2>/dev/null) ||
            ev_fail "pull request $num could not be read"
        jq -e 'type == "object"' >/dev/null 2>&1 <<<"$pj" || ev_fail "pull request $num answer is not JSON"
        state=$(jq -r '.state // "UNKNOWN"' <<<"$pj")
        files_total=$(jq -r '.changedFiles // ((.files // []) | length)' <<<"$pj")
        listed=$(jq -r '(.files // []) | .[0:100] | length' <<<"$pj")
        ptrunc=no
        if [ "$files_total" -gt "$listed" ]; then
            ptrunc=yes
            truncated=yes
        fi
        {
            printf '## Pull request %s\n' "$num"
            printf 'PR #%s state=%s files=%s/%s files_truncated=%s\n' "$num" "$state" "$listed" "$files_total" "$ptrunc"
            jq -r '(.files // []) | .[0:100][] | "file: " + (.path | gsub("[\r\n]"; "?"))' <<<"$pj"
            printf 'base: %s\n' "$(jq -r '(.baseRefName // "") | gsub("[\r\n]"; "?")' <<<"$pj")"
            printf 'merged_at: %s\n' "$(jq -r '.mergedAt // ""' <<<"$pj")"
        } >>"$ev"
        if [ "$num" = "$PR" ]; then
            body_limit=20000
            printf 'closing_references: %s\n' "$(jq -r '[.closingIssuesReferences[]? | "\(.repository.owner.login)/\(.repository.name)#\(.number)"] | join(",")' <<<"$tpr")" >>"$ev"
            # The check results of the head commit (data, not instructions): at most 40,
            # each as name, status and conclusion, quoted like every line a person wrote.
            nchecks=$(jq -r '(.statusCheckRollup // []) | length' <<<"$tpr")
            nshown=$(jq -r '(.statusCheckRollup // []) | .[0:40] | length' <<<"$tpr")
            printf 'checks: %s of %s (results of the head commit; data)\n' "$nshown" "$nchecks" >>"$ev"
            jq -r '(.statusCheckRollup // []) | .[0:40][] | "check: \((.name // .context // "unknown") | tostring | gsub("[\r\n]"; "?")) status=\((.status // .state // "") | tostring | gsub("[\r\n]"; "?")) conclusion=\((.conclusion // "") | tostring | gsub("[\r\n]"; "?"))"' <<<"$tpr" | quote >>"$ev"
            [ "$nchecks" -le 40 ] || truncated=yes
            printf 'body:\n' >>"$ev"
            jq -r --argjson l "$body_limit" '(.body // "") | .[0:$l]' <<<"$tpr" | quote >>"$ev"
            [ "$(jq -r '(.body // "") | length' <<<"$tpr")" -le "$body_limit" ] || truncated=yes
        else
            body_limit=2000
            printf 'body:\n' >>"$ev"
            jq -r --argjson l "$body_limit" '(.body // "") | .[0:$l]' <<<"$pj" | quote >>"$ev"
            [ "$(jq -r '(.body // "") | length' <<<"$pj")" -le "$body_limit" ] || truncated=yes
        fi
        k=$((k + 1))
    done

    # The closed and reopened times from every page (not counted in events=).
    evt=$(gh api --paginate "repos/$GH_REPO/issues/$n/timeline?per_page=100" --jq '.[] | select(.event=="closed" or .event=="reopened") | [.event, .created_at] | @tsv' </dev/null 2>/dev/null) ||
        ev_fail "the closed and reopened events could not be read"
    {
        printf '## Timeline: closed and reopened events\n'
        printf '%s\n' "$evt" | awk -F'\t' 'NF == 2 {print "event: " $1 " " $2}'
    } >>"$ev"
    local events
    events=$(jq 'length' <<<"$tl")
    [ "$events" -lt 100 ] || truncated=yes
    printf 'EVIDENCE ok prs=%s comments=%s events=%s truncated=%s dir=%s\n' "$k" "$shown" "$events" "$truncated" "$EV_DIR"
    exit 0
}

# ---------------------------------------------------------------------------
# task (section 5.4). The title uses the issue number <N>; the result text uses the
# pull request number <PR>. orca is called in task and terminal, and nowhere else.
# ---------------------------------------------------------------------------

task_out() {
    # task_out <status> <fields...>
    local status=$1
    shift
    local line="TASK $status"
    [ -n "$*" ] && line="$line $*"
    [ -n "$DISPATCH_STATE" ] && line="$line dispatch=$DISPATCH_STATE"
    printf '%s\n' "$line"
    [ "$status" = escalated ] && exit 1
    exit 0
}

DISPATCH_STATE=""

cmd_task() {
    [ $# -ge 1 ] || setfail usage "task needs <PR>"
    parse_pr "$1"
    shift
    OPT_ISSUE="" OPT_MATCH=""
    local dispatch="" title="" issue_done=0
    while [ $# -gt 0 ]; do
        once "$1"
        case "$1" in
            --issue)
                need_value "$1" $#
                is_number "$2" || setfail usage "--issue needs a number"
                OPT_ISSUE=$((10#$2))
                shift 2
                ;;
            --dispatch) need_value "$1" $#; dispatch=$2; shift 2 ;;
            --title) need_value "$1" $#; title=$2; shift 2 ;;
            --issue-done) issue_done=1; shift ;;
            --match) need_value "$1" $#; set_match "$2"; shift 2 ;;
            *) setfail usage "unknown argument $1" ;;
        esac
    done
    if [ -n "$dispatch" ] && [ -n "$title" ]; then
        setfail usage "pass --dispatch or --title, not both"
    fi
    if [ "$OPT_MATCH" = differs ]; then
        task_out escalated why=merge_differs
    fi
    resolve_repo
    if [ -z "$dispatch" ] && [ -z "$title" ]; then
        [ -n "$OPT_ISSUE" ] || setfail usage "task needs --issue, --dispatch or --title"
        title="$GH_REPO#$OPT_ISSUE"
    fi
    # A task found by its title (no --dispatch) is completed only when the issue item
    # ended closed by a done verdict (--issue-done). A pull request body can name any
    # issue number, so a not_done, unclear or missing verdict never completes it.
    if [ -z "$dispatch" ] && [ "$issue_done" -ne 1 ]; then
        printf 'task: no --dispatch and the issue did not end closed by a done verdict, so no task is chosen by its title\n' >&2
        task_out escalated why=not_reached
    fi
    # A pull request that has not merged (empty mergedAt) is refused before any Orca call.
    local tpj
    tpj=$(gh pr view "$PR" --repo "$GH_REPO" --json mergedAt </dev/null 2>/dev/null) || task_out escalated why=task_lookup_failed
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$tpj" || task_out escalated why=task_lookup_failed
    jq -e '(.mergedAt // "") != ""' >/dev/null 2>&1 <<<"$tpj" || task_out escalated why=not_merged
    make_work

    command -v orca >/dev/null 2>&1 || task_out escalated why=no_orca
    local rc_out
    rc_out=$(orca orchestration run-current --json </dev/null 2>/dev/null) || task_out escalated why=no_orca
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$rc_out" || task_out escalated why=no_orca
    jq -e '.result.run != null' >/dev/null 2>&1 <<<"$rc_out" || task_out escalated why=no_orca_run

    local tasks row id status task_id=""
    if [ -n "$dispatch" ]; then
        local workers wrow
        workers=$(orca orchestration worker-list --json </dev/null 2>/dev/null) || task_out escalated why=task_lookup_failed
        jq -e . >/dev/null 2>&1 <<<"$workers" || task_out escalated why=task_lookup_failed
        wrow=$(jq -c --arg d "$dispatch" '[.. | objects | select(.dispatchId? == $d)] | first // empty' <<<"$workers" 2>/dev/null)
        [ -n "$wrow" ] || task_out none_found
        DISPATCH_STATE=$(jq -r '.dispatchStatus // ""' <<<"$wrow" | tr -d '\n' | tr -c 'A-Za-z0-9_.-' '_')
        task_id=$(jq -r '.taskId // ""' <<<"$wrow")
        [ -n "$task_id" ] || task_out escalated why=task_lookup_failed
    fi
    tasks=$(orca orchestration task-list --json </dev/null 2>/dev/null) || task_out escalated why=task_lookup_failed
    jq -e . >/dev/null 2>&1 <<<"$tasks" || task_out escalated why=task_lookup_failed
    if [ -n "$task_id" ]; then
        row=$(jq -c --arg i "$task_id" '[.. | objects | select((.id? // .taskId?) == $i)] | first // empty' <<<"$tasks" 2>/dev/null)
        [ -n "$row" ] || task_out escalated why=task_lookup_failed
    else
        # Exactly one task not yet completed or failed may match the title. None is
        # none_found (or already_final when only finished ones match); several are
        # escalated, never guessed by their order in the answer.
        local matches nopen
        matches=$(jq -c --arg t "$title" '[.. | objects | select(.title? == $t)]' <<<"$tasks" 2>/dev/null)
        jq -e 'type == "array"' >/dev/null 2>&1 <<<"$matches" || task_out escalated why=task_lookup_failed
        [ "$(jq 'length' <<<"$matches")" -gt 0 ] || task_out none_found
        nopen=$(jq '[.[] | select((.status? // "") != "completed" and (.status? // "") != "failed")] | length' <<<"$matches")
        if [ "$nopen" -gt 1 ]; then
            printf 'task: %s tasks match the title and are not final; none is chosen\n' "$nopen" >&2
            task_out escalated why=task_lookup_failed
        fi
        if [ "$nopen" -eq 1 ]; then
            row=$(jq -c '[.[] | select((.status? // "") != "completed" and (.status? // "") != "failed")] | first' <<<"$matches")
        else
            row=$(jq -c 'first' <<<"$matches")
        fi
    fi
    id=$(jq -r '.id // .taskId // ""' <<<"$row")
    status=$(jq -r '.status // ""' <<<"$row")
    [ -n "$id" ] || task_out escalated why=task_lookup_failed
    case "$status" in
        completed | failed) task_out already_final "id=$id" "how=already_$status" ;;
    esac
    orca orchestration task-update --id "$id" --status completed --result "merged $GH_REPO#$PR" </dev/null >/dev/null 2>&1 ||
        task_out escalated "id=$id" why=write_failed
    tasks=$(orca orchestration task-list --json </dev/null 2>/dev/null) || task_out escalated "id=$id" why=write_failed
    status=$(jq -r --arg i "$id" '[.. | objects | select((.id? // .taskId?) == $i)] | first | .status // ""' <<<"$tasks" 2>/dev/null)
    [ "$status" = completed ] || task_out escalated "id=$id" why=write_failed
    task_out settled "id=$id" how=completed
}

# ---------------------------------------------------------------------------
# terminal: the helpers of the terminal step. cmd_terminal (below) wires them.
# ---------------------------------------------------------------------------

T_ID=none
T_HANDLE=none
T_STATE=""
DECISION=""

term_out() {
    # term_out <status> <how=token | why=token>: prints the one TERMINAL line and exits;
    # the exit code is 1 only for failed.
    local line="TERMINAL $1 dispatch_id=$T_ID terminal=$T_HANDLE $2"
    [ -n "$T_STATE" ] && line="$line state=$T_STATE"
    printf '%s\n' "$line"
    [ "$1" = failed ] && exit 1
    exit 0
}

safe() {
    # The filter of DISPATCH_STATE in cmd_task: strip newlines, replace every other character.
    tr -d '\n' | tr -c 'A-Za-z0-9_.-' '_'
}

kv() {
    # kv <line> <key>: the value of the first key=value word of a receipt line
    tr ' ' '\n' <<<"$1" | sed -n "s/^$2=//p" | sed -n 1p
}

terminal_done_proof() {
    # terminal_done_proof <final ISSUE line> <AUDIT line or empty>: 0 only when done is proven.
    # A bare closed issue is not proof, and a NOT_PLANNED close never is.
    local st how note n
    [ "$(kv "$1" reason)" != NOT_PLANNED ] || return 1
    st=$(awk '{print $2}' <<<"$1")
    how=$(kv "$1" how)
    note=$(kv "$1" note)
    n=$(kv "$1" n)
    case "$st:$how" in
        settled:closed_now) return 0 ;;
        already_final:already_closed)
            case "$note" in
                posted | already_there) return 0 ;;
            esac
            [ -n "$2" ] && [ "$(awk '{print $2}' <<<"$2")" = clear ] &&
                [ "$(kv "$2" how)" = "done" ] && [ "$(kv "$2" n)" = "$n" ] && return 0
            ;;
    esac
    return 1
}

terminal_snapshot() {
    # Reads every page of the worker list of the bound Run into $WORK/rows.json (one JSON array).
    # Returns 0 only when the read is complete: every page ok and bound, the same total on every
    # page, a cursor of a known shape seen once, at most 10 pages, rows collected equal to the total.
    local rows="$WORK/rows.json" cursor="" seen=" " pages=0 total="" page
    printf '[]' >"$rows"
    while :; do
        pages=$((pages + 1))
        [ "$pages" -le 10 ] || return 1
        if [ -z "$cursor" ]; then
            page=$(orca orchestration worker-list --json </dev/null 2>/dev/null) || return 1
        else
            page=$(orca orchestration worker-list --json --cursor "$cursor" </dev/null 2>/dev/null) || return 1
        fi
        jq -e '.ok == true and (.result.workers | type == "array") and .result.scope.source == "bound"
               and (.result.page.total | type == "number")' >/dev/null 2>&1 <<<"$page" || return 1
        [ -n "$total" ] || total=$(jq -r '.result.page.total' <<<"$page")
        [ "$(jq -r '.result.page.total' <<<"$page")" = "$total" ] || return 1
        jq -c --slurpfile cur "$rows" '$cur[0] + .result.workers' <<<"$page" >"$rows.new" &&
            mv "$rows.new" "$rows" || return 1
        [ "$(jq -r '.result.page.hasMore' <<<"$page")" = true ] || break
        cursor=$(jq -r '.result.page.nextCursor // ""' <<<"$page")
        [[ "$cursor" =~ ^[A-Za-z0-9_=][A-Za-z0-9_=-]*$ ]] || return 1
        case "$seen" in
            *" $cursor "*) return 1 ;;
        esac
        seen="$seen$cursor "
    done
    [ "$(jq 'length' "$rows")" = "$total" ]
}

terminal_decide() {
    # After a snapshot: sets T_HANDLE, T_STATE and DECISION (identity_uncertain, already_gone,
    # shared_handle, go or not_releasable) from the one row of $DISPATCH.
    local rows="$WORK/rows.json" n row raw
    T_HANDLE=none
    T_STATE=""
    n=$(jq --arg d "$DISPATCH" '[.[] | select(.dispatchId == $d)] | length' "$rows")
    [ "$n" -eq 1 ] || {
        DECISION=identity_uncertain
        return
    }
    row=$(jq -c --arg d "$DISPATCH" '.[] | select(.dispatchId == $d)' "$rows")
    raw=$(jq -r '.agentTerminalHandle // ""' <<<"$row")
    T_STATE=$(jq -r '.terminalState // ""' <<<"$row" | safe)
    [ -n "$raw" ] || {
        DECISION=identity_uncertain
        return
    }
    T_HANDLE=$(safe <<<"$raw")
    if [ "$T_STATE" = released ]; then
        DECISION=already_gone
        return
    fi
    if [ "$(jq --arg d "$DISPATCH" --arg h "$raw" '[.[] | select(.dispatchId != $d and .agentTerminalHandle == $h
            and .terminalState != "released")] | length' "$rows")" -gt 0 ]; then
        DECISION=shared_handle
        return
    fi
    if [ "$T_STATE" = reclaimable ] && [ "$(jq -r '.projection.nextAction.kind // ""' <<<"$row")" = release ]; then
        DECISION=go
    else
        DECISION=not_releasable
    fi
}

terminal_gate_out() {
    # terminal_gate_out <decision>: prints the TERMINAL line and exits for every decision except go.
    case "$1" in
        go) return 0 ;;
        already_gone) term_out already_gone how=already_released ;;
        *) term_out kept "why=$1" ;;
    esac
}

cmd_terminal() {
    # Release the finished worker's terminal after a done closeout, or keep it and say why.
    # The gates run in order and the first match prints the one TERMINAL line.
    [ $# -ge 1 ] || setfail usage "terminal needs <PR>"
    parse_pr "$1"
    shift
    OPT_MATCH="" DISPATCH=""
    local dispatch_given=0 handback_clear=0
    while [ $# -gt 0 ]; do
        once "$1"
        case "$1" in
            --dispatch)
                need_value "$1" $#
                DISPATCH=$2
                dispatch_given=1
                shift 2
                ;;
            --handback-clear) handback_clear=1; shift ;;
            --match) need_value "$1" $#; set_match "$2"; shift 2 ;;
            *) setfail usage "unknown argument $1" ;;
        esac
    done
    # A Dispatch id never starts with a dash, so a value like --run can never reach an Orca call.
    if [ "$dispatch_given" -eq 1 ]; then
        [[ "$DISPATCH" =~ ^[A-Za-z0-9_][A-Za-z0-9_.-]*$ ]] || setfail usage "--dispatch needs a Dispatch id"
        T_ID=$DISPATCH
    fi

    # Gate 1 and gate 2: no read, no write.
    [ "$OPT_MATCH" != differs ] || term_out kept why=merge_differs
    [ "$dispatch_given" -eq 1 ] || term_out not_applicable why=no_dispatch

    # Gate 3: the receipts on standard input, read only now.
    local -a issues=() tasks=() audits=()
    local input line final first n_final task_line="" audit_line="" st how
    input=$(cat)
    while IFS= read -r line; do
        [ -n "$line" ] || continue
        case "${line%% *}" in
            ISSUE) issues+=("$line") ;;
            TASK) tasks+=("$line") ;;
            AUDIT) audits+=("$line") ;;
            *) term_out kept why=receipt_invalid ;;
        esac
    done <<<"$input"
    [ "${#issues[@]}" -ge 1 ] && [ "${#issues[@]}" -le 2 ] && [ "${#tasks[@]}" -le 1 ] && [ "${#audits[@]}" -le 1 ] ||
        term_out kept why=receipt_invalid
    final=${issues[${#issues[@]} - 1]}
    n_final=$(kv "$final" n)
    if [ "${#issues[@]}" -eq 2 ]; then
        first=${issues[0]}
        [ "$(awk '{print $2}' <<<"$first")" = escalated ] && [ "$(kv "$first" why)" = no_verdict ] &&
            [ -n "$n_final" ] && [ "$(kv "$first" n)" = "$n_final" ] || term_out kept why=receipt_invalid
    fi
    [ "${#tasks[@]}" -eq 0 ] || task_line=${tasks[0]}
    if [ "${#audits[@]}" -eq 1 ]; then
        audit_line=${audits[0]}
        [ "$(kv "$audit_line" n)" = "$n_final" ] || term_out kept why=receipt_invalid
    fi

    # Gate 4: the final ISSUE line must prove the issue is done.
    st=$(awk '{print $2}' <<<"$final")
    how=$(kv "$final" how)
    if [ "$st" = settled ] && [ "$how" = left_open ]; then
        term_out kept why=not_done
    fi
    [ "$st" != escalated ] || term_out kept why=unclear
    terminal_done_proof "$final" "$audit_line" || term_out kept why=done_unproven
    is_number "$n_final" || term_out kept why=receipt_invalid

    # Gate 5: the audit lines.
    if [ -n "$audit_line" ]; then
        case "$(awk '{print $2}' <<<"$audit_line")" in
            clear) ;;
            flagged) term_out kept why=handback_pending ;;
            escalated) term_out kept why=audit_escalated ;;
            *) term_out kept why=receipt_invalid ;;
        esac
    elif [ "$(kv "$final" links)" = closing ]; then
        term_out kept why=audit_missing
    fi

    # Gate 6: the task. Only a Dispatch that reads completed passes.
    st=$(awk '{print $2}' <<<"$task_line")
    how=$(kv "$task_line" how)
    case "$st" in
        settled) ;;
        already_final) [ "$how" != already_failed ] || term_out kept why=task_open ;;
        *) term_out kept why=task_open ;;
    esac
    [ "$(kv "$task_line" dispatch)" = completed ] || term_out kept why=dispatch_not_completed

    # Gate 7: the caller's attestation that no hand-back is open.
    [ "$handback_clear" -eq 1 ] || term_out kept why=handback_unknown

    # Gate 8: fresh reads of the pull request and the issue. These mirror the merged check
    # of cmd_task (task_out cannot be shared because it exits the whole process).
    resolve_repo
    local pj iv
    pj=$(gh pr view "$PR" --repo "$GH_REPO" --json mergedAt </dev/null 2>/dev/null) || term_out kept why=lookup_failed
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$pj" || term_out kept why=lookup_failed
    jq -e '(.mergedAt // "") != ""' >/dev/null 2>&1 <<<"$pj" || term_out kept why=not_merged
    iv=$(gh issue view "$n_final" --repo "$GH_REPO" --json state,stateReason </dev/null 2>/dev/null) || term_out kept why=lookup_failed
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$iv" || term_out kept why=lookup_failed
    jq -e '.state == "CLOSED" and ((.stateReason // "") != "NOT_PLANNED")' >/dev/null 2>&1 <<<"$iv" || term_out kept why=issue_changed
    make_work

    # Gate 9: Orca and the Run, as in cmd_task.
    command -v orca >/dev/null 2>&1 || term_out kept why=no_orca
    local rc_out rc
    rc_out=$(orca orchestration run-current --json </dev/null 2>/dev/null) || term_out kept why=no_orca
    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$rc_out" || term_out kept why=no_orca
    jq -e '.result.run != null' >/dev/null 2>&1 <<<"$rc_out" || term_out kept why=no_orca_run

    # Gates 10 and 11: the snapshot and the row. Gate 12: read again right before the release.
    terminal_snapshot || term_out kept why=lookup_failed
    terminal_decide
    terminal_gate_out "$DECISION"
    terminal_snapshot || term_out kept why=lookup_failed
    terminal_decide
    terminal_gate_out "$DECISION"

    # Gate 13: release once, then read back. No retry, and the answer of the release is not parsed.
    # Exit 1 means Orca does not know whether the release happened, so the read-back still decides:
    # a terminal that shows released is released, and anything else stays release_unknown.
    local unknown=0
    orca orchestration worker-release --dispatch "$DISPATCH" --json </dev/null >/dev/null 2>&1
    rc=$?
    case "$rc" in
        0) ;;
        1) unknown=1 ;;
        *) term_out failed why=release_failed ;;
    esac
    terminal_snapshot || {
        [ "$unknown" -eq 0 ] || term_out failed why=release_unknown
        term_out failed why=readback_failed
    }
    terminal_decide
    [ "$DECISION" != already_gone ] || term_out released how=released
    [ "$unknown" -eq 0 ] || term_out failed why=release_unknown
    [ "$DECISION" != identity_uncertain ] || term_out failed why=readback_failed
    term_out failed why=release_failed
}

# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

[ $# -ge 1 ] || setfail usage "usage: settle.sh issue|audit|evidence|precedent|task|terminal|check (see the header of this file)"
sub=$1
shift
case "$sub" in
    issue) cmd_issue "$@" ;;
    audit) cmd_audit "$@" ;;
    precedent) cmd_precedent "$@" ;;
    evidence) cmd_evidence "$@" ;;
    task) cmd_task "$@" ;;
    terminal) cmd_terminal "$@" ;;
    check) cmd_check "$@" ;;
    *) setfail usage "unknown step $sub" ;;
esac
