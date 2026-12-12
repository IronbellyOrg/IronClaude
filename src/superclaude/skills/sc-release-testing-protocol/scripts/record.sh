#!/bin/bash
# record.sh: the evidence of a release candidate: post one result comment on a row's issue.
#
# Usage   : record.sh result --row <id> --file <f> --commit <sha> --development <role value>
#                            --staging <role value> --release <role value>
# Roles   : the three role arguments have no default and no file path; a missing one is a
#           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
#           file); this script never reads it and types no branch name. The remote is the
#           typed word origin; <R> (owner/repo) is read from the URL of origin.
#
# RESULT (D6.1, D6.3): the session writes the evidence into <f> and this script posts it as
#   ONE comment on the issue of the row, only after every check passed. The file is copied
#   first and every check and the post use the copy. The file is:
#       line 1   RESULT <id> <40-hex commit> PASS|FAIL|SKIP        (<id> = --row, the commit
#                starts with --commit)
#       then     free text (who ran it, where, each command with its exit code and a path)
#       and      zero or more finding lines
#                FINDING <Blocking|Medium|Note> <Decision|Missing|Safety|-> <step ref>: <text>
#                (the step ref holds no colon; a Blocking finding names its basis, which is
#                Decision, Missing or Safety, never -).
#   Refusals, in this order, each printing 'REFUSE <token>: <reason>' and exit 1, with nothing
#   posted:
#     bad_form      no valid first line; the id or the commit differs from --row or --commit;
#                   a PASS with a Blocking finding; a FAIL with no Blocking finding; a FINDING
#                   line with no valid grade, a Blocking one with no basis, or one of another
#                   shape. A refusal names a line number, never the text of the file.
#     safety_floor  a FAIL of a safety row (the safety column of templates/catalogue.md is
#                   'yes') that holds a finding graded below Blocking.
#     secret_found  comment_scan.py --file <copy> (the issue skill's scan, run through
#                   'uv run --no-project python') finds secret-like text, or this script's own
#                   test finds an environment dump: three or more NAME=value lines of usual
#                   variable names, or any ANTHROPIC_API_KEY= or GH_TOKEN= text. Only the
#                   kind is printed, never the text.
#     stale_head    the commit is not the live head of the staging branch (read with
#                   gh api repos/<R>/git/ref/heads/<staging>).
#     pass_cap      the commit is a fourth head: three other heads already hold a PASS or FAIL
#                   result of the candidate (D6.6: a pass is one staging head with at least
#                   one valid result, counted over every row issue of the parent, from the
#                   comments of the parent's author only; a SKIP is no result).
#   Other tokens (not in the design's five): no_parent (no open candidate parent of the
#     running login), candidate_open (two), no_row (the row has no issue under the parent),
#     scan_failed (the scan cannot run), no_staging, git_old gh_failed no_origin (generic).
# Output  : one stdout line on success, exit 0:
#   POSTED <id> #<n> <PASS|FAIL|SKIP> <40-hex commit>
#   REFUSE <token>: <reason>                         exit 1
#   usage text on stderr only                        exit 2
# Contract: result writes one comment through 'gh issue comment <n> --repo <R> --body-file
#   <copy>' and nothing else. Its other gh calls are reads: 'gh api user', 'gh issue list',
#   'gh api repos/<R>/git/ref/heads/<staging>', 'gh api repos/<R>/issues/<P>/sub_issues
#   --paginate', 'gh api repos/<R>/issues/<n>/comments --paginate'. It reads no stdin.
# Test-only: the environment variable RELEASE_TESTING_COMMENT_SCAN_SCRIPT replaces the search
#   for comment_scan.py (the installed copy under ~/.claude/skills/sc-issue-protocol/scripts/
#   first, then the project .claude/skills/sc-issue-protocol/scripts/ copy). It is read from
#   the environment only and exists for the tests.
#
# Reuse   : file-tests.sh is sourced (it runs its dispatcher only when executed): this script
#           takes from it usage_error's convention, refuse, origin_repo, need_set, clip,
#           make_work, catalogue_rows, find_candidates (the open candidate parent of the
#           running login, author-filtered) and read_subs and found_number (the row marker
#           lookup). usage_error and parse_flags are defined again below with this script's
#           own flag list and usage text (a small duplicated block, as file-tests.sh did).

set -u -o pipefail

SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
if [ ! -f "$SELF_DIR/file-tests.sh" ]; then
    printf 'record.sh: file-tests.sh is missing next to this script\n' >&2
    exit 2
fi
# shellcheck source=file-tests.sh
. "$SELF_DIR/file-tests.sh"

ROW_ARG=""
FILE_ARG=""
COMMENT=""      # the private copy of the file: what is checked and what is posted
RES_ID=""
RES_SHA=""
RES_VERDICT=""
HAS_BLOCKING=0
HAS_LOWER=0     # a finding graded below Blocking
SCAN=""
HEAD_SHA=""
ROW_N=""

FIRST_RE='^RESULT ([A-Z][0-9A-Za-z]*) ([0-9a-f]{40}) (PASS|FAIL|SKIP)$'
FINDING_RE='^FINDING ([^ ]+) ([^ ]+) ([^:]+): (.+)$'
# Usual names of an environment dump, and names that end like a credential.
ENV_RE='^(export )?(PATH|HOME|USER|LOGNAME|SHELL|PWD|OLDPWD|LANG|LC_[A-Z_]+|TERM|HOSTNAME|EDITOR|VISUAL|TMPDIR|SHLVL|DISPLAY|XDG_[A-Z_]+|[A-Z][A-Z0-9_]*(_KEY|_TOKEN|_SECRET|_PASSWORD))='
SECRET_RE='(ANTHROPIC_API_KEY|GH_TOKEN)='

# ---------------------------------------------------------------------------
# Helpers (usage_error and parse_flags replace the ones of file-tests.sh)
# ---------------------------------------------------------------------------

usage_error() {
    printf 'record.sh: %s\n' "$1" >&2
    printf '%s\n' \
        'usage: record.sh result --row <id> --file <f> --commit <sha> --development <role value> --staging <role value> --release <role value>' >&2
    exit 2
}

# parse_flags <allowed names, space separated> <args...>: fills ROW_ARG FILE_ARG COMMIT DEV STG REL.
parse_flags() {
    local allowed=" $1 " name value
    shift
    while [ $# -gt 0 ]; do
        case "$1" in
            --development | --staging | --release | --commit | --row | --file) ;;
            *) usage_error "unknown argument: $1" ;;
        esac
        name=${1#--}
        case "$allowed" in
            *" $name "*) ;;
            *) usage_error "$1 is not an option of $SUBCMD" ;;
        esac
        [ $# -ge 2 ] || usage_error "$1 needs a value"
        value=$2
        [ -n "$value" ] || usage_error "$1 needs a value"
        case "$name" in
            development | staging | release)
                [[ "$value" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$value" != -* ]] && [[ "$value" != *..* ]] ||
                    usage_error "the value of $1 is not a branch name"
                ;;
            commit)
                [[ "$value" =~ ^[0-9a-fA-F]{7,40}$ ]] || usage_error "--commit needs a commit sha (7 to 40 hex digits)"
                ;;
            row)
                [[ "$value" =~ ^[A-Z][0-9A-Za-z]*$ ]] || usage_error "--row needs a catalogue row id (for example G03 or A4)"
                ;;
            file)
                [[ "$value" != -* ]] || usage_error "--file needs a file path"
                [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--file holds a control character"
                ;;
        esac
        case "$name" in
            development) DEV=$value ;;
            staging) STG=$value ;;
            release) REL=$value ;;
            commit) COMMIT=$value ;;
            row) ROW_ARG=$value ;;
            file) FILE_ARG=$value ;;
        esac
        shift 2
    done
}

# snapshot_file: COMMENT = a private copy of --file; every later step uses the copy.
snapshot_file() {
    [ -f "$FILE_ARG" ] && [ -r "$FILE_ARG" ] ||
        refuse bad_form "--file is not a readable file: nothing was posted."
    COMMENT="$WORK/comment.md"
    cp -- "$FILE_ARG" "$COMMENT" 2>/dev/null ||
        refuse bad_form "cannot read --file: nothing was posted."
}

# ---------------------------------------------------------------------------
# The checks, in the order of the header
# ---------------------------------------------------------------------------

# check_form: sets RES_ID RES_SHA RES_VERDICT HAS_BLOCKING HAS_LOWER.
check_form() {
    local line n=0 grade basis rest
    while IFS= read -r line || [ -n "$line" ]; do
        line=${line%$'\r'}
        n=$((n + 1))
        if [ "$n" -eq 1 ]; then
            [[ "$line" =~ $FIRST_RE ]] ||
                refuse bad_form "line 1 must be 'RESULT <id> <40-hex commit> PASS|FAIL|SKIP'; nothing was posted."
            RES_ID=${BASH_REMATCH[1]}
            RES_SHA=${BASH_REMATCH[2]}
            RES_VERDICT=${BASH_REMATCH[3]}
            continue
        fi
        case "$line" in
            FINDING | "FINDING "*) ;;
            *) continue ;;
        esac
        if [[ ! "$line" =~ $FINDING_RE ]]; then
            refuse bad_form "line $n is a FINDING line of another shape than 'FINDING <Blocking|Medium|Note> <Decision|Missing|Safety|-> <step ref>: <text>'; nothing was posted."
        fi
        grade=${BASH_REMATCH[1]}
        basis=${BASH_REMATCH[2]}
        rest=${BASH_REMATCH[3]}
        case "$grade" in
            Blocking | Medium | Note) ;;
            *) refuse bad_form "line $n: a finding needs a grade (Blocking, Medium or Note); nothing was posted." ;;
        esac
        case "$basis" in
            Decision | Missing | Safety | -) ;;
            *) refuse bad_form "line $n: the basis of a finding is Decision, Missing, Safety or -; nothing was posted." ;;
        esac
        [ -n "$rest" ] || refuse bad_form "line $n: a finding needs a step ref; nothing was posted."
        if [ "$grade" = Blocking ]; then
            [ "$basis" != "-" ] ||
                refuse bad_form "line $n: a Blocking finding names its basis (Decision, Missing or Safety); nothing was posted."
            HAS_BLOCKING=1
        else
            HAS_LOWER=1
        fi
    done <"$COMMENT"
    [ "$n" -ge 1 ] || refuse bad_form "the file is empty: nothing was posted."
    [ "$RES_ID" = "$ROW_ARG" ] ||
        refuse bad_form "line 1 names row $RES_ID but --row is $ROW_ARG; nothing was posted."
    [[ "$RES_SHA" == "${COMMIT,,}"* ]] ||
        refuse bad_form "line 1 names a commit that does not start with --commit; nothing was posted."
    if [ "$RES_VERDICT" = PASS ] && [ "$HAS_BLOCKING" -eq 1 ]; then
        refuse bad_form "a PASS cannot carry a Blocking finding: post it as a FAIL; nothing was posted."
    fi
    if [ "$RES_VERDICT" = FAIL ] && [ "$HAS_BLOCKING" -eq 0 ]; then
        refuse bad_form "a FAIL needs at least one Blocking finding; nothing was posted."
    fi
    return 0
}

# check_safety_floor: a FAIL of a safety row (catalogue column safety = yes) holds only Blocking findings.
check_safety_floor() {
    local safety
    [ "$RES_VERDICT" = FAIL ] && [ "$HAS_LOWER" -eq 1 ] || return 0
    safety=$(catalogue_rows | jq -r --arg id "$ROW_ARG" '[.[] | select(.id == $id) | .safety] | first // "no"') ||
        refuse gh_failed "cannot read the catalogue"
    if [ "$safety" = yes ]; then
        refuse safety_floor "$ROW_ARG is a safety row: a failure of it is always Blocking, so every finding of the FAIL is graded Blocking; nothing was posted."
    fi
    return 0
}

# find_scan_script: SCAN = comment_scan.py (installed copy first, then the project copy).
find_scan_script() {
    local cand top
    SCAN=${RELEASE_TESTING_COMMENT_SCAN_SCRIPT:-}
    if [ -z "$SCAN" ]; then
        top=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) || top=""
        for cand in \
            "$HOME/.claude/skills/sc-issue-protocol/scripts/comment_scan.py" \
            "${top:+$top/.claude/skills/sc-issue-protocol/scripts/comment_scan.py}"; do
            if [ -n "$cand" ] && [ -f "$cand" ]; then
                SCAN=$cand
                break
            fi
        done
    fi
    [ -n "$SCAN" ] && [ -f "$SCAN" ] ||
        refuse scan_failed "cannot find comment_scan.py under ~/.claude/skills/sc-issue-protocol/scripts/ or the project .claude/skills/sc-issue-protocol/scripts/; nothing was posted."
}

# check_secrets: the scan of the issue skill, then the environment-dump test. Only a kind is printed.
check_secrets() {
    local out rc kinds count
    find_scan_script
    out=$(uv run --no-project python "$SCAN" --file "$COMMENT" </dev/null 2>/dev/null)
    rc=$?
    case "$rc" in
        0)
            [ "$out" = "comment scan: ok" ] ||
                refuse scan_failed "comment_scan.py printed an unexpected line; nothing was posted."
            ;;
        1)
            kinds=""
            if [[ "$out" =~ ^'comment scan: secret-like text ('([a-z ,]+)')'$ ]]; then
                kinds=" (${BASH_REMATCH[1]})"
            fi
            refuse secret_found "the comment holds secret-like text$kinds: remove it and run again; nothing was posted."
            ;;
        *) refuse scan_failed "comment_scan.py could not run (exit $rc); nothing was posted." ;;
    esac
    if grep -qE "$SECRET_RE" "$COMMENT"; then
        refuse secret_found "the comment holds an ANTHROPIC_API_KEY= or GH_TOKEN= line: remove it and run again; nothing was posted."
    fi
    count=$(grep -cE "$ENV_RE" "$COMMENT") || count=0
    if [ "$count" -ge 3 ]; then
        refuse secret_found "the comment looks like an environment dump ($count NAME=value lines of usual variable names): quote only the lines you need; nothing was posted."
    fi
    return 0
}

# check_live_head: the commit is the live head of the staging branch.
check_live_head() {
    local out
    out=$(gh api "repos/$R/git/ref/heads/$STG" -q .object.sha </dev/null 2>"$WORK/gh.err")
    if [ $? -ne 0 ]; then
        case "$(cat "$WORK/gh.err")" in
            *"HTTP 404"* | *"Not Found"*)
                refuse no_staging "origin has no staging branch ($STG): nothing was posted."
                ;;
            *) refuse gh_failed "gh api repos/$R/git/ref/heads/$STG failed: $(clip "$(head -n 1 "$WORK/gh.err")")" ;;
        esac
    fi
    [[ "$out" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "gh api repos/$R/git/ref/heads/$STG printed no commit sha"
    HEAD_SHA=$out
    [ "$HEAD_SHA" = "$RES_SHA" ] ||
        refuse stale_head "the result is for ${RES_SHA:0:7} but the staging branch ($STG) is now at ${HEAD_SHA:0:7}: run the row again on the live head; nothing was posted."
}

# find_row_issue: P = the one open candidate parent of the running login, ROW_N = the issue of the row.
find_row_issue() {
    local count
    find_candidates
    count=$(jq 'length' <<<"$CAND")
    [ "$count" -ge 1 ] || refuse no_parent "there is no open candidate parent issue of $ME: file the tests first; nothing was posted."
    [ "$count" -eq 1 ] || refuse candidate_open "two open candidate parent issues of $ME (#$(jq -r '[.[].number] | join(", #")' <<<"$CAND")): close one; nothing was posted."
    P=$(jq -r '.[0].number' <<<"$CAND")
    read_subs
    ROW_N=$(found_number "$ROW_ARG")
    [ -n "$ROW_N" ] ||
        refuse no_row "the candidate parent #$P has no issue for row $ROW_ARG (marker not found among the issues of $ME): nothing was posted."
}

# check_pass_cap: three other heads with a PASS or FAIL result already: this one would be a fourth.
check_pass_cap() {
    local num out heads="" other
    for num in $(jq -r '.[].number' <<<"$SUBS"); do
        out=$(gh api "repos/$R/issues/$num/comments" --paginate </dev/null 2>"$WORK/gh.err") ||
            refuse gh_failed "gh api repos/$R/issues/$num/comments failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
        heads+=$(jq -s -r --arg me "$ME" '
            [ .[] | if type == "array" then .[] else empty end
              | select(type == "object" and ((.user.login // "") == $me))
              | ((.body // "") | if type == "string" then split("\n")[0] | rtrimstr("\r") else "" end)
              | select(test("^RESULT [A-Z][0-9A-Za-z]* [0-9a-f]{40} (PASS|FAIL)$"))
              | split(" ")[2] ] | unique | .[]' <<<"$out" 2>/dev/null)$'\n' ||
            refuse gh_failed "the comments of #$num are not JSON"
    done
    other=$(printf '%s' "$heads" | grep -E '^[0-9a-f]{40}$' | grep -vx "$RES_SHA" | sort -u | wc -l | tr -d ' ')
    if [ "$other" -ge 3 ]; then
        refuse pass_cap "$other other staging heads already hold results: the cap is 3 passes (2 fix cycles), so a result on a fourth head is refused; the owner decides (drop the candidate or waive); nothing was posted."
    fi
    return 0
}

post_comment() {
    gh issue comment "$ROW_N" --repo "$R" --body-file "$COMMENT" </dev/null >/dev/null 2>"$WORK/gh.err" ||
        refuse gh_failed "gh issue comment on #$ROW_N failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
    printf 'POSTED %s #%s %s %s\n' "$ROW_ARG" "$ROW_N" "$RES_VERDICT" "$RES_SHA"
}

cmd_result() {
    parse_flags "row file commit development staging release" "$@"
    need_set commit development staging release
    [ -n "$ROW_ARG" ] || usage_error "missing --row"
    [ -n "$FILE_ARG" ] || usage_error "missing --file"
    make_work
    snapshot_file
    check_form
    check_safety_floor
    check_secrets
    origin_repo
    check_live_head
    find_row_issue
    check_pass_cap
    post_comment
}

# ---------------------------------------------------------------------------
# Dispatcher: one function per subcommand.
# ---------------------------------------------------------------------------

dispatch() {
    if [ $# -eq 0 ]; then
        usage_error "a subcommand is needed (result)"
    fi
    SUBCMD=$1
    shift
    case "$SUBCMD" in
        result) cmd_result "$@" ;;
        *) usage_error "unknown subcommand: $SUBCMD" ;;
    esac
}

dispatch "$@"
