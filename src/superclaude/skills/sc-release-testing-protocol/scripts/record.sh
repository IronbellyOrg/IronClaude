#!/bin/bash
# record.sh: the evidence of a release candidate: post one result comment on a row's issue
# (result), and read all the evidence into the record and the verdict (build).
#
# Usage   : record.sh result --row <id> --file <f> --commit <sha> --development <role value>
#                            --staging <role value> --release <role value>
#           record.sh build [--parent <P>] [--commit <X>] --development <role value>
#                           --staging <role value> --release <role value>
#           record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>] [--follow-up <url>]
#                          --development <role value> --staging <role value> --release <role value>
#           record.sh check --staging <role value> --repo <R> --head <40-hex>
# Roles   : the three role arguments have no default and no file path; a missing one is a
#           usage error (check takes only --staging). The values come from the caller
#           (SKILL.md Wave 0 reads the identity file); this script never reads it and types
#           no branch name. The remote is the typed word origin; <R> (owner/repo) is read
#           from the URL of origin (check also takes it as --repo and requires the two to
#           agree).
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
#                   variable names (also indented with spaces, tabs or a Unicode space, quoted
#                   with '> ', bulleted with '- ', '* ', '+ ' or 'N. ' (also nested), in a
#                   table row '| NAME=value |', wrapped in backticks, or written 'export
#                   NAME=...', 'declare -x NAME=...', 'typeset -x NAME=...' or 'env NAME=...'),
#                   or any ANTHROPIC_API_KEY or GH_TOKEN followed by = or : (also a quoted
#                   JSON key). Only the kind is printed, never the text.
#     stale_head    the commit is not the live head of the staging branch (read with
#                   gh api repos/<R>/git/ref/heads/<staging>).
#     pass_cap      the commit is a fourth head: three other heads already hold a PASS or FAIL
#                   result of the candidate (D6.6: a pass is one staging head with at least
#                   one valid result, counted over the row issues of the parent, from the
#                   comments of the parent's author only; a SKIP is no result). The row
#                   issues are read one after the other and the reading stops as soon as
#                   three other heads are found.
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
# BUILD (D6.2 to D6.8, D9.1): reads the evidence of the one open candidate parent of the
#   running login and prints the record, the verdict and the lists the session shows to the
#   owner. It writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
#   --parent <P> (optional) must be that parent; --commit <X> (optional) must be the start of
#   the candidate commit X of its marker (the commit the step files are read at).
#   The rows are the expansion of 'file-tests.sh rows' (the same function), plus owner extras
#   (a sub-issue of the parent written by the same login whose body holds a row marker with an
#   id the catalogue does not expand to; its Safety: line says whether it is a safety row,
#   missing means yes; its paths count as '**'). A row is matched to its sub-issue by the row
#   marker; only comments of the parent's author count (sub-issues and comments of anyone else
#   are ignored). For each row, with H the live head of the staging branch:
#     - the evidence is the newest valid PASS or FAIL result of the row for H (a SKIP is no
#       result), else the newest valid PASS or FAIL result of any commit;
#     - evidence for H: status PASS or FAIL. Older evidence: a PASS is kept (CURRENT) when its
#       commit is an ancestor of H and no file changed since matches the row's paths (a row
#       with paths '**' always runs again; a row with no paths keeps its PASS or FAIL for
#       good); anything else is MISSING and RERUN. No issue, no result or only a SKIP: MISSING.
#     - WAIVED: a non-safety row named in a 'WAIVE <ids> <40-hex H> "<words>" <reason>' first
#       line of a comment of the parent's author on the parent, when the row is not PASS and
#       its evidence holds no finding graded Blocking with the basis Safety. A safety row
#       named in a waiver is never waived: 'never_waived <id>' is printed. A waiver for
#       another head, without quoted words or without a reason is ignored.
#   The verdict is PASS only when no row is FAIL and no row is MISSING. passes = the number of
#   heads with a valid PASS or FAIL result. ESCALATE (instead of FAIL) when the verdict is FAIL,
#   passes is 3 or more, and either H holds no result (a result on it would be a fourth head)
#   or no row is still waiting for a rerun and a row is FAIL.
# Output  : build prints, one stdout line each, in this order:
#   BUILD parent=#<P> head=<sha> version=<v> passes=<n> of 3 fix_cycles=<n> of 2
#   WARN fixes: ...                                  the promotion merge is not found, or a merge
#                                                    after it has no 'Merge pull request #n' subject
#   ROW <id> <PASS|FAIL|WAIVED|MISSING> <CURRENT|RERUN> evidence=<sha7|-> issue=<#n|->
#   never_waived <id>: ...                           zero or more
#   not_waived <id>: ...                             a Blocking Safety finding is never waived
#   WAIVER rows=<ids> head=<sha7> words="<text>" reason=<text>
#   SCORECARD v1, then one line per group:
#   COVERAGE <G01..G18|X> selected=<n> passed=<n> failed=<n> waived=<n> missing=<n>
#   FINDINGS blocking_open=<n> medium=<n> note=<n>
#   BLOCKING <id> <current|stale> <basis> <step ref>: <text>
#   MEDIUM <id> <step ref>: <text>
#   QUESTION follow_up: ...                          only when a Medium finding exists
#   ESCALATE <the sentence of the output style rule> only when escalating
#   VERDICT <PASS|FAIL>, then one REASON <text> per cause
#   RECORD, then the filled record of templates/record.md (the owner fields say pending)
#   Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE; REFUSE <token>: <reason> exit 1; usage 2.
#   (The computation is the function compute_build; post runs the same one.)
#   Text of comments and issues (findings, waiver words and reasons) is cleaned (the C0 and C1
#   control characters, U+2028, U+2029, the bidi controls, the zero-width characters and U+FEFF
#   removed, 200 characters, no backtick, no slot, no comment marker) before it is printed, so
#   it can neither start a line of its own (for a reader that splits on any of them, as Python's
#   splitlines does) nor change the record's keys. The login is checked against a name pattern
#   and no title is printed.
# Contract: build's gh calls are reads: 'gh api user', 'gh issue list', 'gh api
#   repos/<R>/git/ref/heads/<staging>', 'gh api repos/<R>/issues/<P>/sub_issues --paginate' and
#   'gh api repos/<R>/issues/<n>/comments --paginate'; its git calls are 'git fetch --no-tags
#   origin' and reads. It reads no stdin.
#
# POST (D9.1): the owner has read the printed record and said go or no-go in chat; only then
#   post --decision GO|NO-GO. It runs compute_build (the function of build, no copy), then:
#     not_pass   GO and the computed verdict is not PASS: refused, nothing is posted. NO-GO is
#                always allowed.
#     secret_found  the record text fails the secret scan of result (check_secrets).
#   It posts the record of templates/record.md as ONE comment on the candidate parent (first
#   line '<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->', the owner
#   fields GO|NO-GO, the running login and the UTC time 'YYYY-MM-DDTHH:MM:SSZ'). Once: only the
#   NEWEST record comment of the parent's author counts (newest_record, the one function check
#   reads too); when that comment is unedited and its first line is the same (the same head and
#   the same decision), nothing is posted and the existing record is printed. In every other
#   case a new record is posted: an older record never makes a post final, so the last decision
#   the owner gave is always the newest record, the one check reads.
#   --follow-up <url> (optional) is the URL of the follow-up issue of the Medium findings (D6.8):
#   exactly https://github.com/<R>/issues/<n> with <R> read from origin and <n> digits, nothing
#   else (a bad one is a usage error, exit 2); it is the follow_up value of the record, default
#   none. The already_final test compares nothing about follow_up.
# Output  : POSTED record #<P> <GO|NO-GO> <40-hex commit>               exit 0
#           already_final record parent=#<P> commit=<sha> decision=<d>   exit 0, then the
#                existing record text (control characters removed)
#           REFUSE <token>: <reason> (not_pass, secret_found, and the tokens of build)  exit 1
#           usage text on stderr only                                    exit 2
# Contract: post writes one comment through 'gh issue comment <P> --repo <R> --body-file
#   <file>' and nothing else; its other gh calls are the reads of build plus one more read of
#   the comments of the parent.
#
# CHECK (D9.2, the HANDOFF block): the one read-only call release makes. Reads the running
#   login, the single open candidate parent of that login, the newest record comment of the
#   parent's author and the live head of the staging branch. Prints exactly one line on stdout:
#     RECORD ok commit=<sha> version=X.Y.Z parent=<n>             exit 0
#     RECORD refuse why=<none|head_moved|not_go|unreadable>       exit 1
#   with the detail of a refusal on stderr. none: no open candidate parent, or the parent holds
#   no record comment of its author. unreadable: two open parents (the detail names both), a
#   record comment that was edited (updated_at differs from created_at), a record that is not
#   exactly the template (keys, order, nothing before or after the fence; at most ONE carriage
#   return is tolerated and only at the end of a line, and then every line of the record ends
#   with one: a CRLF record is read, a carriage return anywhere else is refused), a version that
#   is not digits and dots (major.minor.patch, with an optional suffix such as -rc1, 7.0.0rc1 or
#   +build), a marker that disagrees with the block, or any read that fails (gh, origin, the
#   staging branch).
#   head_moved: the live staging head differs from the commit of the record or from --head.
#   not_go: the verdict is not PASS or owner_decision is not GO. The line is built from the
#   validated fields, never copied from a comment. check does not recompute the verdict and
#   writes nothing on GitHub. Any other exit code or output means refuse to the caller.
#
# Reuse   : file-tests.sh is sourced (it runs its dispatcher only when executed): this script
#           takes from it usage_error's convention, refuse, origin_repo, need_set, clip,
#           make_work, catalogue_rows, find_candidates (the open candidate parent of the
#           running login, author-filtered), read_subs and found_number (the row marker
#           lookup) and expand_rows (the row expansion that 'rows' files). usage_error and
#           parse_flags are defined again below with this script's own flag list and usage
#           text (a small duplicated block, as file-tests.sh did).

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
PARENT_AUTHOR=""  # the author of the candidate parent: the only login whose comments count
COMMENTS='[]'     # the comments of the parent's author on one issue, as [{body}], oldest first
REC_VERSION=""    # the version read from pyproject.toml at the live head
FIXES='[]'        # the fix pull requests merged after the promotion merge: [{pr, merge_commit}]
WARNS=""          # WARN lines of build, printed after its first line
ROWSX='[]'        # the rows of build with their issue numbers
ROWSR='[]'        # the same rows with their valid results
WAIVERS='[]'      # the valid waivers for the live head
CARRY=0           # carry_decision: 1 when older evidence still holds
DECISION=""       # --decision of post: GO or NO-GO
FOLLOW_ARG=""     # --follow-up of post: the URL of the follow-up issue ('' = none)
REPO_ARG=""       # --repo of check
HEAD_ARG=""       # --head of check
F=""              # the result object of compute_build (statuses, coverage, verdict)
EXISTING=""       # post: the newest record comment, when unedited and for this head and decision
NEWEST=""         # post and check: the newest record comment of the parent's author (newest_record)
declare -A REC=() # check: the key: value pairs of the record block
declare -A DIFF_FILE=()
declare -A DIFF_OK=()

FIRST_RE='^RESULT ([A-Z][0-9A-Za-z]*) ([0-9a-f]{40}) (PASS|FAIL|SKIP)$'
FINDING_RE='^FINDING ([^ ]+) ([^ ]+) ([^:]+): (.+)$'
# A version of the record: major.minor.patch with an optional suffix (-rc1, 7.0.0rc1, +build, .post1).
VERSION_RE='^[0-9]+\.[0-9]+\.[0-9]+([-+.]?[0-9A-Za-z][0-9A-Za-z.+-]*)?$'
# version_ok and issue_number_ok match in the C locale: in a UTF-8 locale [0-9] and [A-Za-z] accept
# non-ASCII digits and letters.
version_ok() {
    local LC_ALL=C
    [[ "$1" =~ $VERSION_RE ]]
}
issue_number_ok() {
    local LC_ALL=C
    [[ "$1" =~ ^[1-9][0-9]*$ ]]
}
# One line of an environment dump: any run of indent (a space, a tab or a Unicode space),
# quote marks ('>'), table pipes, backticks and bullets ('- ', '* ', '+ ', 'N. ', 'N) ', also
# nested), then an optional 'export ', 'declare -x ', 'typeset -x ' or 'env ', then NAME=. The
# names are the usual names of an environment dump and names that end like a credential.
# The grep runs in the C locale, on bytes: ENV_UNI lists the UTF-8 bytes of the Unicode spaces
# the space class misses (U+00A0, U+1680, U+2000 to U+200A, U+202F, U+205F, U+3000).
ENV_UNI=$'\xc2\xa0|\xe1\x9a\x80|\xe2\x80[\x80-\x8a]|\xe2\x80\xaf|\xe2\x81\x9f|\xe3\x80\x80'
ENV_SP="([[:space:]]|${ENV_UNI})"
ENV_PREFIX="^(${ENV_SP}|>|[|\`]|[-*+]${ENV_SP}+|[0-9]+[.)]${ENV_SP}+)*((export|(declare|typeset)${ENV_SP}+-[A-Za-z]+|env)${ENV_SP}+)?"
ENV_NAMES='(PATH|HOME|USER|LOGNAME|SHELL|PWD|OLDPWD|LANG|LC_[A-Z_]+|TERM|HOSTNAME|EDITOR|VISUAL|TMPDIR|SHLVL|DISPLAY|XDG_[A-Z_]+|[A-Z][A-Z0-9_]*(_KEY|_TOKEN|_SECRET|_PASSWORD))='
ENV_RE="${ENV_PREFIX}${ENV_NAMES}"
# ANTHROPIC_API_KEY or GH_TOKEN followed by = or : (a YAML or JSON style line, a quoted key).
SECRET_RE='(ANTHROPIC_API_KEY|GH_TOKEN)["'"'"']?[[:space:]]*[:=]'
# The sentence of the review-loop cap of the output style rule, copied and not reworded.
CAP_SENTENCE='A review loop (review, fix, re-review) runs at most 2 fix cycles (3 reviews), then escalate to the user with the open blocking findings; never run a fourth review and never pass open blocking findings.'

# ---------------------------------------------------------------------------
# Helpers (usage_error and parse_flags replace the ones of file-tests.sh)
# ---------------------------------------------------------------------------

usage_error() {
    printf 'record.sh: %s\n' "$1" >&2
    printf '%s\n' \
        'usage: record.sh result --row <id> --file <f> --commit <sha> --development <role value> --staging <role value> --release <role value>' \
        '       record.sh build [--parent <P>] [--commit <X>] --development <role value> --staging <role value> --release <role value>' \
        '       record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>] [--follow-up <url>] --development <role value> --staging <role value> --release <role value>' \
        '       record.sh check --staging <role value> --repo <R> --head <40-hex>' >&2
    exit 2
}

# parse_flags <allowed names, space separated> <args...>: fills ROW_ARG FILE_ARG PARENT_ARG COMMIT
# DEV STG REL DECISION REPO_ARG HEAD_ARG.
parse_flags() {
    local allowed=" $1 " name value
    shift
    while [ $# -gt 0 ]; do
        case "$1" in
            --development | --staging | --release | --commit | --row | --file | --parent | --decision | --repo | --head | --follow-up) ;;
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
            parent)
                [[ "$value" =~ ^[0-9]+$ ]] || usage_error "--parent needs an issue number"
                ;;
            decision)
                [[ "$value" == GO || "$value" == NO-GO ]] || usage_error "--decision needs GO or NO-GO"
                ;;
            repo)
                [[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || usage_error "--repo needs owner/repo"
                ;;
            head)
                [[ "$value" =~ ^[0-9a-f]{40}$ ]] || usage_error "--head needs a 40-digit lowercase hex commit sha"
                ;;
        esac
        case "$name" in
            decision) DECISION=$value ;;
            follow-up) FOLLOW_ARG=$value ;;
            repo) REPO_ARG=$value ;;
            head) HEAD_ARG=$value ;;
            development) DEV=$value ;;
            staging) STG=$value ;;
            release) REL=$value ;;
            commit) COMMIT=$value ;;
            row) ROW_ARG=$value ;;
            file) FILE_ARG=$value ;;
            parent) PARENT_ARG=$value ;;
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
        refuse secret_found "the comment holds an ANTHROPIC_API_KEY or GH_TOKEN assignment (= or :): remove it and run again; nothing was posted."
    fi
    count=$(LC_ALL=C grep -cE "$ENV_RE" "$COMMENT") || count=0
    if [ "$count" -ge 3 ]; then
        refuse secret_found "the comment looks like an environment dump ($count NAME=value lines of usual variable names, also indented, quoted, bulleted or in a table): quote only the lines you need; nothing was posted."
    fi
    return 0
}

# read_live_head: HEAD_SHA = the live head of the staging branch (a refusal when it cannot be read).
read_live_head() {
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
}

# check_live_head: the commit is the live head of the staging branch.
check_live_head() {
    read_live_head
    [ "$HEAD_SHA" = "$RES_SHA" ] ||
        refuse stale_head "the result is for ${RES_SHA:0:7} but the staging branch ($STG) is now at ${HEAD_SHA:0:7}: run the row again on the live head; nothing was posted."
}

# find_parent: P = the one open candidate parent of the running login; PARENT_AUTHOR = its
# author (the login whose comments count, D6.3).
find_parent() {
    local count
    find_candidates
    count=$(jq 'length' <<<"$CAND")
    [ "$count" -ge 1 ] || refuse no_parent "there is no open candidate parent issue of $ME: file the tests first; nothing was posted."
    [ "$count" -eq 1 ] || refuse candidate_open "two open candidate parent issues of $ME (#$(jq -r '[.[].number] | join(", #")' <<<"$CAND")): close one; nothing was posted."
    P=$(jq -r '.[0].number' <<<"$CAND")
    PARENT_AUTHOR=$(jq -r '.[0].author.login' <<<"$CAND")
    [ "$PARENT_AUTHOR" = "$ME" ] || refuse gh_failed "the candidate parent #$P is not written by $ME"
}

# find_row_issue: P = the one open candidate parent of the running login, ROW_N = the issue of the row.
find_row_issue() {
    find_parent
    read_subs
    ROW_N=$(found_number "$ROW_ARG")
    [ -n "$ROW_N" ] ||
        refuse no_row "the candidate parent #$P has no issue for row $ROW_ARG (marker not found among the issues of $ME): nothing was posted."
}

# read_comments <issue>: COMMENTS = the comments of the parent's author on the issue as
# [{body, created_at, updated_at}], oldest first (the two times are '' when the API gave none).
# Call it directly, never in a $(...), so that its refusal ends the script.
read_comments() {
    local out
    out=$(gh api "repos/$R/issues/$1/comments" --paginate </dev/null 2>"$WORK/gh.err") ||
        refuse gh_failed "gh api repos/$R/issues/$1/comments failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
    COMMENTS=$(jq -s -c --arg me "$PARENT_AUTHOR" '
        def s: if type == "string" then . else "" end;
        [ .[] | if type == "array" then .[] else empty end
          | select(type == "object" and ((.user.login // "") == $me))
          | {body: ((.body // "") | s), created_at: ((.created_at // "") | s),
             updated_at: ((.updated_at // "") | s)} ]' <<<"$out" 2>/dev/null) ||
        refuse gh_failed "the comments of #$1 are not JSON"
}

# newest_record: NEWEST = the newest record comment of COMMENTS (the parent's author): a comment
# whose first line starts with the record marker, the newest by created_at (a tie keeps the
# order of the API). '' when there is none. The one definition of "the newest record": post
# (already_final) and check both read it here, so they cannot disagree. Returns 1 when jq fails.
newest_record() {
    NEWEST=$(jq -c '
        [ .[] | select((.body | split("\n") | .[0] // "" | rtrimstr("\r")) | startswith("<!-- sc:release-testing record")) ]
        | sort_by(.created_at) | last // empty' <<<"$COMMENTS" 2>/dev/null)
}

# check_pass_cap: three other heads with a valid PASS or FAIL result already: this one would be a
# fourth. A result counts as build counts it: the comment is a valid result (parse_result, with
# the findings rules of check_form) of the row that the marker of its own issue names, and a SKIP
# is no result. The row issues are read one after the other and the reading stops once three
# other heads are found.
check_pass_cap() {
    local num id found heads="" other=0
    while IFS=$'\t' read -r num id; do
        read_comments "$num"
        found=$(jq -r --arg id "$id" "$JQ_DEFS"'
            [ .[] | parse_result($id) | select(.verdict != "SKIP") | .sha ] | unique | .[]' \
            <<<"$COMMENTS" 2>/dev/null) ||
            refuse gh_failed "the comments of #$num are not JSON"
        heads+=$found$'\n'
        other=$(printf '%s' "$heads" | grep -E '^[0-9a-f]{40}$' | grep -vx "$RES_SHA" | sort -u | wc -l | tr -d ' ')
        [ "$other" -lt 3 ] || break
    done < <(jq -r --arg p "$P" '
        .[] | . as $s
        | ([ ($s.body | split("\n") | map(rtrimstr("\r")))[]
             | capture("^<!-- sc:release-testing row=(?<id>[A-Z][0-9A-Za-z]*) parent=(?<pp>[0-9]+) -->$")?
             | select(.pp == $p) ] | .[0]) as $m
        | select($m != null) | [$s.number, $m.id] | @tsv' <<<"$SUBS")
    if [ "$other" -ge 3 ]; then
        refuse pass_cap "$other other staging heads already hold results: the cap is 3 passes (2 fix cycles), so a result on a fourth head is refused; the owner decides (drop the candidate or waive); nothing was posted."
    fi
    return 0
}

# gh_comment <issue> <file>: the one write of this script (a comment with the text of the file).
gh_comment() {
    gh issue comment "$1" --repo "$R" --body-file "$2" </dev/null >/dev/null 2>"$WORK/gh.err" ||
        refuse gh_failed "gh issue comment on #$1 failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
}

post_comment() {
    gh_comment "$ROW_N" "$COMMENT"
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
# build (D6.2 to D6.8, D9.1). Reads only; the rules are in the header of this file.
# ---------------------------------------------------------------------------

# Shared jq definitions. clean: the text without the characters that can start or hide a line:
# the C0 controls (U+0000-U+001F, U+007F), the C1 controls (U+0080-U+009F, with U+0085 and
# U+009B), the line and paragraph separators U+2028 and U+2029, the bidi controls (U+061C,
# U+200E, U+200F, U+202A-U+202E, U+2066-U+2069), the zero-width characters (U+200B-U+200D)
# and U+FEFF. safe: clean, no backtick
# (it could close the fence of the record), nothing a template slot or a comment marker could be
# made of (each is repeated until none is left, as neutral does), then at most 200 characters.
# parse_result: one comment (an object with a body) as {sha, verdict, findings} when it is a
# valid RESULT comment of the row $id (the rules of check_form), else nothing.
read -r -d '' JQ_DEFS <<'JQEOF' || true
def clean: explode
    | map(select((. < 32 or . == 127 or (. >= 128 and . <= 159) or . == 1564
                  or (. >= 8203 and . <= 8207) or (. >= 8232 and . <= 8238)
                  or (. >= 8294 and . <= 8297) or . == 65279) | not))
    | implode;
def safe: clean | gsub("`"; "'")
    | until((contains("{{") or contains("<!--") or contains("-->")) | not;
            gsub("\\{\\{"; "{ {") | gsub("<!--"; "<! --") | gsub("-->"; "-- >"))
    | .[0:200];
def parse_result($id):
    (.body | split("\n") | map(rtrimstr("\r"))) as $l
    | ($l[0] | capture("^RESULT (?<rid>[A-Z][0-9A-Za-z]*) (?<sha>[0-9a-f]{40}) (?<verdict>PASS|FAIL|SKIP)$")?) as $h
    | select($h != null and $h.rid == $id)
    | ([ $l[1:][] | select(. == "FINDING" or startswith("FINDING "))
         | (capture("^FINDING (?<grade>[^ ]+) (?<basis>[^ ]+) (?<ref>[^:]+): (?<text>.+)$")? // null) ]) as $f
    | select(all($f[]; . != null and (.grade | IN("Blocking", "Medium", "Note"))
                       and (.basis | IN("Decision", "Missing", "Safety", "-"))
                       and (.grade != "Blocking" or .basis != "-")))
    | select(($h.verdict != "PASS" or all($f[]; .grade != "Blocking"))
             and ($h.verdict != "FAIL" or any($f[]; .grade == "Blocking")))
    | {sha: $h.sha, verdict: $h.verdict,
       findings: [ $f[] | {grade, basis, ref: (.ref | safe), text: (.text | safe)} ]};
JQEOF

# The statuses, the coverage, the findings and the verdict (D6.4 to D6.7). Inputs: $H (the live
# head), $rows (id, group, safety, paths, issue, results), $carry ({id: true when older evidence
# still holds}) and $w (the valid waivers for $H). Prints one JSON object.
read -r -d '' FINAL_JQ <<'JQEOF' || true
def lastw($id): [ $w | to_entries[] | select(.value.ids | any(. == $id)) | .key ] | .[-1];
([ $w[].ids[] ] | unique) as $named
| ($rows | map(
      . as $r
      | (.results | map(select(.verdict != "SKIP"))) as $ns
      | (([ $ns[] | select(.sha == $H) ] | .[-1]) // ($ns | .[-1])) as $b
      | (if .issue == null or $b == null then {s: "MISSING", rerun: false}
         elif $b.sha == $H or ($carry[$r.id] // false) then {s: $b.verdict, rerun: false}
         else {s: "MISSING", rerun: true} end) as $z
      | (($b != null) and any($b.findings[]; .grade == "Blocking" and .basis == "Safety")) as $sf
      | any($named[]; . == $r.id) as $nm
      | ($nm and $r.safety == "no" and ($sf | not) and $z.s != "PASS") as $wv
      | {id: $r.id, group: $r.group, safety: $r.safety, issue: $r.issue,
         status: (if $z.s == "PASS" then "PASS" elif $wv then "WAIVED" else $z.s end),
         rerun: $z.rerun, base: $b,
         evidence_commit: (if $b != null and ($z.rerun | not) then $b.sha else null end),
         cur: (if $b != null and ($z.rerun | not) then $b.findings else [] end),
         never_waived: ($nm and $r.safety == "yes"),
         not_waived: ($nm and $r.safety == "no" and $sf and $z.s != "PASS")}
  )) as $R
| ([ $rows[].results[] | select(.verdict != "SKIP") | .sha ] | unique) as $heads
| ($heads | length) as $passes
| ($R | map(select(.status == "FAIL")) | length) as $nf
| ($R | map(select(.status == "MISSING"))) as $miss
| (if $nf == 0 and ($miss | length) == 0 then "PASS" else "FAIL" end) as $verdict
| ($R | any(.[]; .status == "MISSING" and .rerun)) as $pending
| (($heads | any(.[]; . == $H)) | not) as $newhead
| ($verdict == "FAIL" and $passes >= 3 and ($newhead or (($pending | not) and $nf > 0))) as $esc
| ([ $R[] | select(.status == "FAIL") | .cur[] | select(.grade == "Blocking") ] | length) as $bo
| ([ $R[] | .cur[] | select(.grade == "Medium") ] | length) as $med
| ([ $R[] | .cur[] | select(.grade == "Note") ] | length) as $note
| ([ $R[] | select(.base != null and .base.verdict == "FAIL" and .status != "WAIVED")
     | . as $r | $r.base.findings[] | select(.grade == "Blocking")
     | {id: $r.id, stale: $r.rerun, basis: .basis, ref: .ref, text: .text} ]) as $blocking
| ([ $R[] | . as $r | $r.cur[] | select(.grade == "Medium") | {id: $r.id, ref: .ref, text: .text} ]) as $mediums
| ([ $R[] | select(.status == "FAIL")
     | "\(.id) FAIL (Blocking: \([ .base.findings[] | select(.grade == "Blocking") | .basis ] | unique | join(", ")))" ]) as $fr
| ($miss | map(.id)) as $mi
| (if ($mi | length) == 0 then []
   elif ($mi | length) == 1 then ["\($mi[0]) MISSING"]
   else ["\($mi | length) rows MISSING: \($mi | join(", "))"] end) as $mr
| ($fr + $mr + (if $esc then ["ESCALATE: 3 passes are used, a fourth is never run"] else [] end)) as $reasons
| ($w | to_entries | map(
      .key as $i | .value as $v
      | [ $R[] | select(.status == "WAIVED" and lastw(.id) == $i) ] as $wr
      | {rows: ($wr | map(.id)), head: $H, reason: $v.reason, words: $v.words,
         findings: [ $wr[] | (.base.findings // [])[] | "\(.grade) \(.basis) \(.ref): \(.text)" ]}
  ) | map(select(.rows | length > 0))) as $waivers
| ([ $R[].group ] | unique | sort_by(if . == "X" then "~" else . end)) as $groups
| ($groups | map(
      . as $g | [ $R[] | select(.group == $g) ] as $gr
      | {group: $g, selected: ($gr | length),
         passed: ($gr | map(select(.status == "PASS")) | length),
         failed: ($gr | map(select(.status == "FAIL")) | length),
         waived: ($gr | map(select(.status == "WAIVED")) | length),
         missing: ($gr | map(select(.status == "MISSING")) | length)}
  )) as $coverage
| {rows: $R, coverage: $coverage, passes: $passes,
   findings: {blocking_open: $bo, medium: $med, note: $note},
   blocking: $blocking, mediums: $mediums, waivers: $waivers,
   never_waived: [ $R[] | select(.never_waived) | .id ],
   not_waived: [ $R[] | select(.not_waived) | .id ],
   verdict: $verdict, reasons: $reasons, escalate: $esc}
JQEOF

# The lines of the report of build (the first jq argument is the result object of FINAL_JQ).
read -r -d '' PRINT_JQ <<'JQEOF' || true
"BUILD parent=#\($P) head=\($H) version=\($V) passes=\(.passes) of 3 fix_cycles=\([.passes - 1, 0] | max) of 2",
($warns | split("\n") | map(select(length > 0))[]),
(.rows[] | "ROW \(.id) \(.status) \(if .rerun then "RERUN" else "CURRENT" end) evidence=\(if .evidence_commit then .evidence_commit[0:7] else "-" end) issue=\(if .issue then "#\(.issue)" else "-" end)"),
(.never_waived[] | "never_waived \(.): a safety row is never waived, so the waiver of it is ignored"),
(.not_waived[] | "not_waived \(.): a finding graded Blocking with the basis Safety is never waived, so the waiver of it is ignored"),
(.waivers[] | "WAIVER rows=\(.rows | join(",")) head=\($H[0:7]) words=\"\(.words)\" reason=\(.reason)"),
"SCORECARD v1",
(.coverage[] | "COVERAGE \(.group) selected=\(.selected) passed=\(.passed) failed=\(.failed) waived=\(.waived) missing=\(.missing)"),
"FINDINGS blocking_open=\(.findings.blocking_open) medium=\(.findings.medium) note=\(.findings.note)",
(.blocking[] | "BLOCKING \(.id) \(if .stale then "stale" else "current" end) \(.basis) \(.ref): \(.text)"),
(.mediums[] | "MEDIUM \(.id) \(.ref): \(.text)"),
(if (.mediums | length) > 0 then "QUESTION follow_up: ask the owner once whether to open one issue for the \(.mediums | length) Medium findings above (/sc:issue --create, standard depth, written by the session); yes: its URL goes in the record as follow_up (post --follow-up <url>), no: they stay in the record only" else empty end),
(if .escalate then "ESCALATE \($cap)" else empty end),
"VERDICT \(.verdict)",
(.reasons[] | "REASON \(.)")
JQEOF

# fetch_origin: the remote-tracking copies and objects of origin (no tags); the live head must be here.
fetch_origin() {
    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
    git rev-parse --verify --quiet "${HEAD_SHA}^{commit}" </dev/null >/dev/null 2>&1 ||
        refuse gh_failed "the staging head ${HEAD_SHA:0:7} is not in this checkout after a fetch; run again"
}

# read_version: REC_VERSION = the version of pyproject.toml at the live head (the line of promote.sh).
read_version() {
    REC_VERSION=$(git show "$HEAD_SHA:pyproject.toml" </dev/null 2>/dev/null |
        awk '/^version[ \t]*=[ \t]*"/ { split($0, a, "\""); print a[2]; exit }')
    version_ok "$REC_VERSION" ||
        refuse gh_failed "cannot read a version from pyproject.toml at ${HEAD_SHA:0:7}"
}

# read_fixes: FIXES = the fix pull requests merged into the staging branch after the promotion
# merge (the first-parent merge whose second parent is X), oldest first; the number is read from
# the subject 'Merge pull request #<n> ...'. Not found: [] and a WARN line. A merge after the
# promotion merge with another subject is not a fix of the list: one WARN line names it.
read_fixes() {
    local shas subj sha second n found=0 list="" odd=""
    local -a parts
    while IFS=$'\037' read -r shas subj; do
        read -r -a parts <<<"$shas"
        sha=${parts[0]:-}
        second=${parts[2]:-}
        if [ "$second" = "$X" ]; then
            found=1
            break
        fi
        [ -n "$second" ] || continue
        if [[ "$subj" =~ ^Merge\ pull\ request\ \#([0-9]{1,9})([^0-9]|$) ]]; then
            n=${BASH_REMATCH[1]}
            list+="$n $sha"$'\n'
        else
            odd+="${sha:0:7} "
        fi
    done < <(git log --first-parent -n 500 --format='%H %P%x1f%s' "$HEAD_SHA" </dev/null 2>/dev/null)
    FIXES='[]'
    if [ "$found" -eq 1 ]; then
        FIXES=$(printf '%s' "$list" | jq -R -s -c \
            'split("\n") | map(select(length > 0) | split(" ") | {pr: (.[0] | tonumber), merge_commit: .[1]}) | reverse') ||
            refuse gh_failed "jq failed while reading the fixes"
        if [ -n "$odd" ]; then
            WARNS+="WARN fixes: ${odd% } merged after the promotion merge of ${X:0:7} without a 'Merge pull request #n' subject, so not in fixes"$'\n'
        fi
    else
        WARNS+="WARN fixes: the promotion merge of ${X:0:7} was not found on the first-parent history of the head, so fixes is empty"$'\n'
    fi
}

# read_waivers: WAIVERS = the valid waivers for the live head, oldest first, from the parent's
# comments of its author: a first line 'WAIVE <ids> <40-hex head> "<words>" <reason>' with a
# non-empty quoted text and a non-empty reason. Other heads and other forms are ignored.
read_waivers() {
    read_comments "$P"
    WAIVERS=$(jq -c --arg h "$HEAD_SHA" "$JQ_DEFS"'
        [ .[] | (.body | split("\n") | .[0] // "" | rtrimstr("\r"))
          | capture("^WAIVE (?<ids>[A-Z][0-9A-Za-z]*(,[A-Z][0-9A-Za-z]*)*) (?<head>[0-9a-f]{40}) \"(?<words>[^\"]*[^\" \t][^\"]*)\" (?<reason>[^ ].*)$")?
          | select(.head == $h)
          | {ids: (.ids | split(",") | unique), words: (.words | safe), reason: (.reason | safe)}
          | select((.words | test("[^ ]")) and (.reason | test("[^ ]"))) ]' <<<"$COMMENTS") ||
        refuse gh_failed "the comments of #$P are not JSON"
}

# build_rows: ROWSX = the rows of build: the expansion of rows (id, group, safety, paths) with
# the number of the issue found by the row marker (null: never filed), then the owner extras.
build_rows() {
    expand_rows
    ROWSX=$(jq -c --argjson subs "$SUBS" --arg p "$P" '
        ($subs | map(. as $s | ($s.body | split("\n") | map(rtrimstr("\r"))) as $ls
            | $ls[] | capture("^<!-- sc:release-testing row=(?<id>[A-Z][0-9A-Za-z]*) parent=(?<pp>[0-9]+) -->$")?
            | select(.pp == $p)
            | {id, number: $s.number,
               safety: (([ $ls[] | capture("^Safety: (?<s>yes|no)$")? | .s ] | .[0]) // "yes")})
          | sort_by(.number)) as $found
        | (map({key: .id, value: true}) | from_entries) as $known
        | ( map(. as $r
                | {id, safety, paths,
                   issue: ([ $found[] | select(.id == $r.id) | .number ] | .[0]),
                   group: ((.id | capture("^(?<g>G[0-9][0-9])C?$")? | .g) // "X")}) )
          + ( [ $found[] | select($known[.id] | not) ] | group_by(.id) | map(.[0]) | sort_by(.id)
              | map({id, safety, paths: "**", issue: .number, group: "X"}) )' <<<"$ROWS_JSON") ||
        refuse gh_failed "jq failed while matching the rows to their issues"
}

# read_results: ROWSR = ROWSX with the valid results of each row (the comments of its issue).
read_results() {
    local id num
    : >"$WORK/results.jsonl"
    while IFS=$'\t' read -r id num; do
        read_comments "$num"
        jq -c --arg id "$id" "$JQ_DEFS"'{id: $id, results: [ .[] | parse_result($id) ]}' <<<"$COMMENTS" \
            >>"$WORK/results.jsonl" || refuse gh_failed "the comments of #$num could not be read as results"
    done < <(jq -r '.[] | select(.issue != null) | [.id, .issue] | @tsv' <<<"$ROWSX")
    ROWSR=$(jq -c --slurpfile res "$WORK/results.jsonl" '
        map(. as $r | . + {results: (([ $res[] | select(.id == $r.id) | .results ] | .[0]) // [])})' <<<"$ROWSX") ||
        refuse gh_failed "jq failed while reading the results"
}

# carry_decision <evidence sha> <PASS|FAIL> <paths>: CARRY = 1 when older evidence still holds
# (D6.5), else 0 (the row runs again). A row with no paths ('none') keeps its result for good;
# only a PASS is ever kept otherwise: its commit must be an ancestor of the live head and no file
# changed since may match a glob of paths (a path of '**' always runs again; a glob that is not
# a plain path glob, or a diff that cannot be read, also runs the row again). A moved file counts
# at both its old and its new path.
carry_decision() {
    local sha=$1 verdict=$2 paths=$3 g f
    local -a globs
    CARRY=0
    if [ "$paths" = none ]; then
        CARRY=1
        return 0
    fi
    [ "$verdict" = PASS ] || return 0
    git merge-base --is-ancestor "$sha" "$HEAD_SHA" </dev/null >/dev/null 2>&1 || return 0
    if [ -z "${DIFF_OK[$sha]+x}" ]; then
        DIFF_FILE[$sha]="$WORK/diff-$sha"
        # --no-renames: a moved file lists its old and its new path, whatever diff.renames says;
        # -z: names come unquoted (a space, a non-ASCII byte), split at NUL.
        if git diff --no-renames --name-only -z "$sha" "$HEAD_SHA" </dev/null >"${DIFF_FILE[$sha]}" 2>/dev/null; then
            DIFF_OK[$sha]=1
        else
            DIFF_OK[$sha]=0
        fi
    fi
    [ "${DIFF_OK[$sha]}" = 1 ] || return 0
    IFS=',' read -r -a globs <<<"$paths"
    for g in "${globs[@]}"; do
        g=${g#"${g%%[![:space:]]*}"}
        g=${g%"${g##*[![:space:]]}"}
        [[ "$g" =~ ^[A-Za-z0-9_./*?-]+$ ]] || return 0
        [ "$g" != '**' ] || return 0
        while IFS= read -r -d '' f; do
            # shellcheck disable=SC2053 # the glob is a pattern on purpose
            if [[ "$f" == $g || "$f" == $g/* ]]; then
                return 0
            fi
        done <"${DIFF_FILE[$sha]}"
    done
    CARRY=1
}

# compute_carry: CARRY_JSON = {row id: true} for each row whose evidence is for an older commit
# and still holds (carry_decision), false otherwise.
compute_carry() {
    local id sha verdict paths lines=""
    while IFS=$'\t' read -r id sha verdict paths; do
        carry_decision "$sha" "$verdict" "$paths"
        lines+="$id"$'\t'"$CARRY"$'\n'
    done < <(jq -r --arg h "$HEAD_SHA" '
        .[] | (.results | map(select(.verdict != "SKIP"))) as $ns
        | (([ $ns[] | select(.sha == $h) ] | .[-1]) // ($ns | .[-1])) as $b
        | select($b != null and $b.sha != $h)
        | [.id, $b.sha, $b.verdict, .paths] | @tsv' <<<"$ROWSR")
    CARRY_JSON=$(printf '%s' "$lines" | jq -R -s -c \
        'split("\n") | map(select(length > 0) | split("\t")) | map({key: .[0], value: (.[1] == "1")}) | from_entries') ||
        refuse gh_failed "jq failed while deciding the reruns"
}

# render_record <result object> <owner_decision> <decided_by> <decided_at>: prints templates/record.md
# with every slot filled from the object (the only way a record is made; the keys are the
# template's, none is added). Every text in the values went through safe in jq.
render_record() {
    local f=$1 file="$SELF_DIR/../templates/record.md" tpl body
    local v_rows v_cov v_find v_wv v_fix v_reasons v_pass v_verdict
    [ -f "$file" ] || refuse gh_failed "cannot find the record template next to the scripts folder ($file)"
    tpl=$(cat "$file"; printf x)
    tpl=${tpl%x}
    v_rows=$(jq -c '[.rows[] | {id, group, safety, status, evidence_commit, issue}]' <<<"$f") &&
        v_cov=$(jq -c '.coverage' <<<"$f") &&
        v_find=$(jq -c '.findings' <<<"$f") &&
        v_wv=$(jq -c '[.waivers[] | {rows, head, reason, findings}]' <<<"$f") &&
        v_fix=$(jq -c '.' <<<"$FIXES") &&
        v_reasons=$(jq -c '.reasons' <<<"$f") &&
        v_pass=$(jq -r '.passes' <<<"$f") &&
        v_verdict=$(jq -r '.verdict' <<<"$f") || refuse gh_failed "jq failed while filling the record"
    shopt -u patsub_replacement 2>/dev/null
    body=${tpl//'commit=<40-hex> decision=GO|NO-GO'/"commit=$HEAD_SHA decision=$2"}
    body=${body//'{{COMMIT}}'/"$HEAD_SHA"}
    body=${body//'{{VERSION}}'/"$REC_VERSION"}
    body=${body//'{{ROWS}}'/"$v_rows"}
    body=${body//'{{COVERAGE}}'/"$v_cov"}
    body=${body//'{{PASSES}}'/"$v_pass"}
    body=${body//'{{FINDINGS}}'/"$v_find"}
    body=${body//'{{FOLLOW_UP}}'/"${FOLLOW_ARG:-none}"}
    body=${body//'{{WAIVERS}}'/"$v_wv"}
    body=${body//'{{FIXES}}'/"$v_fix"}
    body=${body//'{{VERDICT}}'/"$v_verdict"}
    body=${body//'{{REASONS}}'/"$v_reasons"}
    body=${body//'{{OWNER_DECISION}}'/"$2"}
    body=${body//'{{DECIDED_BY}}'/"$3"}
    body=${body//'{{DECIDED_AT}}'/"$4"}
    case "$body" in
        *'{{'*) refuse gh_failed "the record has a slot this script does not fill" ;;
    esac
    printf '%s' "$body"
}

# compute_build: everything build and post read and compute, in one place. Sets F (the result
# object of FINAL_JQ) and the globals the report and the record are made from (P ME X HEAD_SHA
# REC_VERSION FIXES WARNS). Reads only; the refusals end the script.
compute_build() {
    origin_repo
    make_work
    find_parent
    [ -z "$PARENT_ARG" ] || [ "$PARENT_ARG" = "$P" ] ||
        refuse no_parent "--parent #$PARENT_ARG is not the open candidate parent of $ME (#$P); nothing was posted."
    X=$(jq -r '.[0].body | capture("<!-- sc:release-testing candidate X=(?<x>[0-9a-f]{40}) -->").x' <<<"$CAND" 2>/dev/null)
    [[ "$X" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "the candidate parent #$P could not be read"
    if [ -n "$COMMIT" ]; then
        case "$X" in
            "${COMMIT,,}"*) ;;
            *) refuse candidate_open "the open candidate parent #$P is for ${X:0:7}, not ${COMMIT:0:7}; nothing was posted." ;;
        esac
    fi
    read_live_head
    fetch_origin
    read_version
    read_fixes
    read_subs
    build_rows
    read_results
    read_waivers
    compute_carry
    F=$(jq -n -c --arg H "$HEAD_SHA" --argjson rows "$ROWSR" --argjson carry "$CARRY_JSON" --argjson w "$WAIVERS" \
        "$FINAL_JQ") || refuse gh_failed "jq failed while computing the statuses"
}

cmd_build() {
    local rc
    parse_flags "parent commit development staging release" "$@"
    need_set development staging release
    compute_build
    jq -r --arg P "$P" --arg H "$HEAD_SHA" --arg V "$REC_VERSION" --arg cap "$CAP_SENTENCE" --arg warns "$WARNS" \
        "$PRINT_JQ" <<<"$F" || refuse gh_failed "jq failed while printing the report"
    printf 'RECORD\n'
    render_record "$F" pending pending pending
    rc=10
    if [ "$(jq -r '.verdict' <<<"$F")" = PASS ]; then
        rc=0
    elif [ "$(jq -r '.escalate' <<<"$F")" = true ]; then
        rc=11
    fi
    exit "$rc"
}

# ---------------------------------------------------------------------------
# post (D9.1): the owner's decision, written once as one comment on the parent.
# ---------------------------------------------------------------------------

# find_existing_record: EXISTING = the newest record comment of the parent's author (newest_record,
# the record check reads) when it is unedited (both times given and equal) and its first line is
# the record marker of this head and this decision; '' otherwise (an older record never counts).
find_existing_record() {
    newest_record || refuse gh_failed "the comments of #$P are not JSON"
    EXISTING=""
    [ -n "$NEWEST" ] || return 0
    EXISTING=$(jq -c --arg m "<!-- sc:release-testing record commit=$HEAD_SHA decision=$DECISION -->" '
        select((.body | split("\n") | .[0] // "" | rtrimstr("\r")) == $m
               and .created_at != "" and .updated_at == .created_at)' \
        <<<"$NEWEST" 2>/dev/null) || refuse gh_failed "the comments of #$P are not JSON"
}

# check_follow_up: FOLLOW_ARG is '' or exactly https://github.com/<R>/issues/<n> (R from origin,
# n digits, no control character, query, fragment or path part); else a usage error.
check_follow_up() {
    local prefix rest
    [ -n "$FOLLOW_ARG" ] || return 0
    origin_repo
    prefix="https://github.com/$R/issues/"
    [[ "$FOLLOW_ARG" != *[[:cntrl:]]* ]] || usage_error "--follow-up holds a control character"
    [[ "$FOLLOW_ARG" == "$prefix"* ]] || usage_error "--follow-up must be an issue of this repository: $prefix<number>"
    rest=${FOLLOW_ARG#"$prefix"}
    issue_number_ok "$rest" || usage_error "--follow-up must end in the issue number only: $prefix<number>"
}

cmd_post() {
    local verdict rec when
    parse_flags "decision parent commit follow-up development staging release" "$@"
    need_set development staging release
    [ -n "$DECISION" ] || usage_error "missing --decision"
    check_follow_up
    compute_build
    verdict=$(jq -r '.verdict' <<<"$F") || refuse gh_failed "jq failed while reading the verdict"
    if [ "$DECISION" = GO ] && [ "$verdict" != PASS ]; then
        refuse not_pass "the verdict is $verdict, so GO is refused (NO-GO is always allowed); nothing was posted."
    fi
    read_comments "$P"
    find_existing_record
    if [ -n "$EXISTING" ]; then
        printf 'already_final record parent=#%s commit=%s decision=%s\n' "$P" "$HEAD_SHA" "$DECISION"
        jq -r "$JQ_DEFS"'.body | sub("\n+$"; "") | split("\n") | map(rtrimstr("\r") | clean)[]' <<<"$EXISTING" ||
            refuse gh_failed "jq failed while printing the existing record"
        exit 0
    fi
    when=$(date -u +%Y-%m-%dT%H:%M:%SZ)
    # a refusal inside render_record prints its REFUSE line into rec and exits the subshell
    rec=$(render_record "$F" "$DECISION" "$ME" "$when") || {
        printf '%s\n' "$rec"
        exit 1
    }
    COMMENT="$WORK/record.md"
    printf '%s\n' "$rec" >"$COMMENT"
    check_secrets
    gh_comment "$P" "$COMMENT"
    printf 'POSTED record #%s %s %s\n' "$P" "$DECISION" "$HEAD_SHA"
}

# ---------------------------------------------------------------------------
# check (D9.2): the one read-only call of release. One stdout line, exit 0 or 1.
# ---------------------------------------------------------------------------

# check_refuse <why> <detail>: the refusal line of the contract; the detail goes to stderr.
check_refuse() {
    printf 'RECORD refuse why=%s\n' "$1"
    printf 'record.sh check: %s\n' "$(clip "$2")" >&2
    exit 1
}

# record_keys: the keys of the fenced block of templates/record.md, in order.
record_keys() {
    awk '/^```/ { n++; next } n == 1 && /^[a-z_]+:/ { sub(/:.*/, ""); print }' "$SELF_DIR/../templates/record.md"
}

# parse_record <file>: REC = key: value of the record comment, which must be exactly the
# template: the marker line, an empty line, the fence, every key once in the order of the
# template, the fence, and nothing but empty lines after it. Anything else is unreadable.
# A carriage return is tolerated only as the LAST character of a line and then on every line
# of the record up to its closing fence (a CRLF record); one anywhere else is unreadable.
parse_record() {
    local i line key crlf=0
    local -a keys lines raw cr
    mapfile -t keys < <(record_keys)
    [ "${#keys[@]}" -gt 0 ] || check_refuse unreadable "cannot read the keys of templates/record.md"
    mapfile -t raw <"$1"
    [[ "${raw[0]:-}" != *$'\r' ]] || crlf=1
    for i in "${!raw[@]}"; do
        line=${raw[$i]}
        cr[i]=0
        if [[ "$line" == *$'\r' ]]; then
            cr[i]=1
            line=${line%$'\r'}
        fi
        [[ "$line" != *$'\r'* ]] || check_refuse unreadable "the record holds a carriage return that does not end a line (line $((i + 1)))"
        lines[i]=$line
    done
    [ "${lines[1]-x}" = "" ] && [ "${lines[2]:-}" = '```' ] ||
        check_refuse unreadable "the record does not open with an empty line and a fence"
    for i in "${!keys[@]}"; do
        key=${keys[$i]}
        line=${lines[$((3 + i))]:-}
        [[ "$line" == "$key: "* ]] || check_refuse unreadable "the record has no line '$key:' at line $((4 + i))"
        REC[$key]=${line#"$key: "}
    done
    [ "${lines[$((3 + ${#keys[@]}))]:-}" = '```' ] ||
        check_refuse unreadable "the record does not close with a fence after its last key"
    for ((i = 0; i <= 3 + ${#keys[@]}; i++)); do
        [ "${cr[$i]}" = "$crlf" ] || check_refuse unreadable "the line ends of the record differ (line $((i + 1)))"
    done
    for ((i = 4 + ${#keys[@]}; i < ${#lines[@]}; i++)); do
        [ -z "${lines[$i]}" ] || check_refuse unreadable "the record holds text after its fence"
    done
}

cmd_check() {
    local created updated first mc md body_file nul_free
    parse_flags "staging repo head" "$@"
    need_set staging
    [ -n "$REPO_ARG" ] || usage_error "missing --repo"
    [ -n "$HEAD_ARG" ] || usage_error "missing --head"
    # Every refusal of the shared helpers (gh, origin, the staging branch) is an unreadable here.
    refuse() { check_refuse unreadable "$1: $2"; }
    make_work
    origin_repo
    [ "${R,,}" = "${REPO_ARG,,}" ] || check_refuse unreadable "--repo $REPO_ARG is not the repository of origin"
    find_candidates
    case "$(jq 'length' <<<"$CAND")" in
        0) check_refuse none "there is no open candidate parent issue of $ME" ;;
        1) ;;
        *) check_refuse unreadable "two open candidate parent issues of $ME (#$(jq -r '[.[].number] | join(", #")' <<<"$CAND"))" ;;
    esac
    P=$(jq -r '.[0].number' <<<"$CAND")
    PARENT_AUTHOR=$(jq -r '.[0].author.login' <<<"$CAND")
    read_comments "$P"
    newest_record || check_refuse unreadable "the comments of #$P are not JSON"
    [ -n "$NEWEST" ] || check_refuse none "the candidate parent #$P holds no record comment of $PARENT_AUTHOR"
    created=$(jq -r '.created_at' <<<"$NEWEST")
    updated=$(jq -r '.updated_at' <<<"$NEWEST")
    [ -n "$created" ] && [ -n "$updated" ] || check_refuse unreadable "the record comment has no created_at or updated_at"
    [ "$created" = "$updated" ] || check_refuse unreadable "edited: the record comment was changed after it was posted"
    first=$(jq -r '.body | split("\n") | .[0] | rtrimstr("\r")' <<<"$NEWEST")
    [[ "$first" =~ ^'<!-- sc:release-testing record commit='([0-9a-f]{40})' decision='(GO|NO-GO)' -->'$ ]] ||
        check_refuse unreadable "the first line of the record comment is not a record marker"
    mc=${BASH_REMATCH[1]}
    md=${BASH_REMATCH[2]}
    body_file="$WORK/record.txt"
    jq -r '.body' <<<"$NEWEST" >"$body_file"
    # mapfile drops a NUL byte without a word, so a body that holds one is refused here.
    nul_free="$WORK/record.nonul"
    tr -d '\000' <"$body_file" >"$nul_free"
    cmp -s "$body_file" "$nul_free" || check_refuse unreadable "the record holds a NUL byte"
    rm -f "$nul_free"
    parse_record "$body_file"
    [ "${REC[commit]}" = "$mc" ] && [ "${REC[owner_decision]}" = "$md" ] ||
        check_refuse unreadable "the marker of the record disagrees with its block"
    [[ "${REC[commit]}" =~ ^[0-9a-f]{40}$ ]] || check_refuse unreadable "the commit of the record is not a 40-digit sha"
    version_ok "${REC[version]}" || check_refuse unreadable "the version of the record is not readable"
    read_live_head
    if [ "$HEAD_SHA" != "${REC[commit]}" ] || [ "$HEAD_SHA" != "$HEAD_ARG" ]; then
        check_refuse head_moved "the staging head is ${HEAD_SHA:0:7}, the record is for ${REC[commit]:0:7}, --head is ${HEAD_ARG:0:7}"
    fi
    if [ "${REC[verdict]}" != PASS ] || [ "${REC[owner_decision]}" != GO ]; then
        check_refuse not_go "the record says verdict ${REC[verdict]:0:20} and owner_decision ${REC[owner_decision]:0:20}"
    fi
    printf 'RECORD ok commit=%s version=%s parent=%s\n' "${REC[commit]}" "${REC[version]}" "$P"
}

# ---------------------------------------------------------------------------
# Dispatcher: one function per subcommand.
# ---------------------------------------------------------------------------

dispatch() {
    if [ $# -eq 0 ]; then
        usage_error "a subcommand is needed (result, build, post, check)"
    fi
    SUBCMD=$1
    shift
    case "$SUBCMD" in
        result) cmd_result "$@" ;;
        build) cmd_build "$@" ;;
        post) cmd_post "$@" ;;
        check) cmd_check "$@" ;;
        *) usage_error "unknown subcommand: $SUBCMD" ;;
    esac
}

dispatch "$@"
