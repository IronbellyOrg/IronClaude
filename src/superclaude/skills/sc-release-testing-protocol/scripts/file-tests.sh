#!/bin/bash
# file-tests.sh: the parent issue and one issue per test of a release candidate.
#
# Usage   : file-tests.sh open [--commit <X>] [--tests fast|full] --development <role value>
#                              --staging <role value> --release <role value>
#           file-tests.sh rows --parent <P> --commit <X> --development <role value>
#                              --staging <role value> --release <role value>
# Roles  : the three role arguments have no default and no file path; a missing one is a
#           usage error. The values come from the caller (preflight.sh reads the identity
#           file); this script never reads it and types no branch name. The remote is the
#           typed word origin; <R> (owner/repo) is read from the URL of origin.
# Issues : every issue, the parent included, is filed unassigned (the settings helper gets
#           --no-assign). The parent is found by title, candidate marker and author.
#
# OPEN (D4.2, D4.5, D4.6): the lock and the state of a run, one open candidate parent issue.
#   It reads the running login, lists the open issues and keeps the candidate parents of that
#   login (title '[RELEASE TEST] candidate ', the candidate marker, author = the login).
#   - one parent, the same X (or no --commit): the settings pass runs on it again (a first pass
#     that failed is finished here), the read-backs run, and PARENT <P> X=<X> state=open is
#     printed.
#   - one parent, another X: REFUSE candidate_open P=<P> X=<X> (the open parent's X), exit 1.
#   - two parents: REFUSE candidate_open: <both, with their X>, exit 1.
#   - no parent: --commit is needed (usage error otherwise); promote.sh check runs first (its
#     refusal is printed and stops here, nothing written); the issue type Task and the label
#     enhancement must exist in the repository (REFUSE gh_failed otherwise, before anything is
#     written); then the one write of this script,
#       gh issue create --repo <R> --type Task --label enhancement --title
#           "[RELEASE TEST] candidate <sha7>" --body-file <templates/parent-body.md filled>
#     the settings pass, the read-backs and PARENT <P> X=<X> state=new.
#   The test mode: --tests fast puts the mode line '<!-- sc:release-testing tests=fast -->'
#   directly above the candidate marker of a new parent; without it (or with --tests full) the
#   body is the filled template as it is, and a parent with no mode line is full. rows and
#   record.sh build read the mode back from the parent (tests_mode in common.sh). On an open
#   parent the mode is kept: a --tests that differs from it prints
#   REFUSE mode_conflict P=<P> tests=<the parent's mode>, exit 1, before anything is written.
# Output  : open prints, one stdout line each, in this order:
#   UNSET parent <item>: <reason>             a setting or read-back that failed (zero or more)
#   PARENT <P> X=<X> state=new|open           always the last line once the parent is known
#   REFUSE <token>: <what to do>              exit 1 (candidate_open and mode_conflict print the
#                                             forms above)
#   usage text on stderr only                 exit 2
#   Exit 0 only with no UNSET line. UNSET items: type, label (also the watcher's trigger label
#   being present), body (the candidate marker, the closing marker, a heading), the helper's
#   own items (Complexity, Priority, Status, Project, Iteration current ...) and
#   settings (the helper ended without 'prepare: complete': e.g. an installed helper without the
#   new flags, which exits 2).
# Settings: one call of issue_prepare.py per issue (D4.5), made with
#       uv run --no-project python <issue_prepare.py> --repo <R> --issue <P> --no-label
#           --no-assign --priority high --complexity complex --status backlog
#           --iteration current --membership-reads 3 --out <file>
#           (the parent is High and Complex).
#   The helper is found at ~/.claude/skills/sc-issue-protocol/scripts/ first, then at the
#   project .claude/skills/sc-issue-protocol/scripts/ copy. The script reads the helper's
#   lines and not its exit code: every 'not set:' line, and a last line other than
#   'prepare: complete', is an UNSET.
# Test-only: the environment variable RELEASE_TESTING_PREPARE_SCRIPT replaces the search for
#   issue_prepare.py. It is read from the environment only and exists for the tests.
# Contract: open writes nothing but the one issue (gh issue create) and what the helper writes
#   (its own calls); its other gh calls are reads: 'gh api user', 'gh issue list',
#   'gh api repos/<R>/issue-types', 'gh label list', 'gh issue view'. Values reach the issue
#   body through bash, never through a sed or awk program.
#
# ROWS (D4.3, D4.4, D4.5, D4.6): one sub-issue of the candidate parent for every row of the
#   catalogue. The parent is found as in open (an open candidate parent of the running login),
#   and its X must start with --commit (else REFUSE candidate_open P=<P> X=<X>). Before anything
#   is created it is refused when a step file cannot be read at X (no_steps), when the
#   catalogue is malformed (bad_catalogue) or expands to more than 100 rows (too_many_rows),
#   when the parent is not an open candidate parent of the login (no_parent), and when the
#   issue type Test, the label enhancement or the helper is missing.
#   Expansion: a group row Gnn becomes one row with the Tier A and B entries of its step file,
#   then its Tier C entries; its Runner is live when the step file at X has a '#### ' entry under
#   '### Tier C', else agent. Every other row is taken as it is, with
#   Fast parent (the mode line of open): only the catalogue rows whose safety is yes are filed,
#   set and counted (select_rows in common.sh), so a rerun or a resume files the same rows. A
#   sub-issue of the login that already holds the row marker of a row whose safety is not yes
#   refuses mode_conflict before anything is created; a full parent files every row.
#   Expansion: a group row Gnn becomes Gnn (the Tier A and B entries of its step file, run by an
#   agent) and, when the step file at X has a '#### ' entry under '### Tier C', GnnC (the Tier C
#   entries, run in a live session, Complexity Complex). Every other row is taken as it is, with
#   the entry '#### row: <id>' of its step file. A row is human by the rule of human_rows in
#   common.sh: its Runner line is human, its title carries '(human)' and its Complexity is Complex.
#   Per row: the sub-issues of the parent (gh api repos/<R>/issues/<P>/sub_issues --paginate),
#   only those written by the running login, are searched for the line
#   '<!-- sc:release-testing row=<id> parent=<P> -->'; found: 'EXISTS <id> #<n>'; else
#       gh issue create --repo <R> --type Test --label enhancement --parent <P>
#           --title "[TEST <id>] <check> (candidate #<P>)" --body-file <templates/test-body.md filled>
#   and 'FILED <id> #<n>'. After the last create the list is read once more: a created row that
#   is not listed prints 'orphan <id> #<n>: ...' (a person attaches it BEFORE a rerun, or the
#   rerun files a duplicate; there is no repair). Then a second pass over every row (found or
#   created): the settings helper once (--no-label, --no-assign,
#   --priority urgent for a safety row else high, --complexity, --status backlog, --iteration
#   current), the read-backs of open (type Test, label, no trigger label, body), and
#   'SET <id> #<n> ok' or one 'UNSET <id> #<n> <item>: <reason>' per failed item. A failed set
#   never stops the pass.
#   The slot {{PROMOTION_PR}} of the row body: the number of the newest pull request of the
#   running login that was merged into the staging role with the head promote-<sha7> (one
#   'gh pr list --repo <R> --state merged --head promote-<sha7> --base <staging> --json
#   number,author'); none: the words 'none found' and one WARN line.
# Output  : rows prints, one stdout line each, in this order:
#   WARN promotion_pr: ...                    only when no promotion pull request was found
#   EXISTS <id> #<n> | FILED <id> #<n>        one per row, in catalogue order
#   orphan <id> #<n>: ...                     zero or more
#   SET <id> #<n> ok | UNSET <id> #<n> <item>: <reason>   one SET or one or more UNSET per row
#   ROWS filed=<a> exists=<b> orphan=<c> unset=<d>        always the last line (unset counts
#                                             UNSET lines); exit 0 only when c and d are 0
#   REFUSE <token>: <what to do>              exit 1 (a create that fails stops the run, with
#                                             no ROWS line: a rerun finds the rows by marker)
#   usage text on stderr only                 exit 2
# Contract: rows writes only through 'gh issue create' (one per new row) and the helper. Its
#   other gh calls are reads: 'gh api user', 'gh issue list', 'gh api repos/<R>/issue-types',
#   'gh label list', 'gh pr list', 'gh api repos/<R>/issues/<P>/sub_issues --paginate',
#   'gh issue view'; its git calls are 'git remote get-url origin' and 'git show <X>:<file>'.
#
# Helpers shared with the other scripts (usage_error, refuse, origin_repo, need_set, parse_flags,
# clip, make_work, catalogue_rows, find_candidates, read_subs, found_number, expand_rows and what
# expand_rows calls, tests_mode, select_rows) are in common.sh next to this file and are sourced
# from there.

set -u -o pipefail

SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# shellcheck source=common.sh
. "$SELF_DIR/common.sh"
USAGE_LINES=(
    'usage: file-tests.sh open [--commit <X>] [--tests fast|full] --development <role value> --staging <role value> --release <role value>'
    '       file-tests.sh rows --parent <P> --commit <X> --development <role value> --staging <role value> --release <role value>'
)

PREPARE=""  # the settings helper issue_prepare.py
UNSETS=0    # the number of UNSET lines printed by open
TEMPLATE="" # the text of templates/parent-body.md
UNSET_WHO="parent" # what an UNSET line names: parent, or '<id> #<n>' for a row
ISSUE_N=""      # the number read from the URL printed by gh issue create

PARENT_TYPE='Task'
PARENT_LABEL='enhancement'
# The watcher's trigger label (the built-in name of issue_prepare.py): never on a candidate issue.
TRIGGER_LABEL='issue-watch:trigger'
CLOSING_MARKER='<!-- sc:issue:create template=issue-feature-simple -->'

# ---------------------------------------------------------------------------
# open
# ---------------------------------------------------------------------------

# unset_line <item>: <reason>: one UNSET line of the issue named by UNSET_WHO (the parent, or
# '<id> #<n>' of a row); the text is one argument.
unset_line() {
    printf 'UNSET %s %s\n' "$UNSET_WHO" "$1"
    UNSETS=$((UNSETS + 1))
}

# find_prepare_script: PREPARE = the settings helper of the issue skill: the installed copy
# first, then the project copy. RELEASE_TESTING_PREPARE_SCRIPT replaces the search and exists
# for the tests only.
find_prepare_script() {
    local cand top
    PREPARE=${RELEASE_TESTING_PREPARE_SCRIPT:-}
    if [ -z "$PREPARE" ]; then
        top=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) || top=""
        for cand in \
            "$HOME/.claude/skills/sc-issue-protocol/scripts/issue_prepare.py" \
            "${top:+$top/.claude/skills/sc-issue-protocol/scripts/issue_prepare.py}"; do
            if [ -n "$cand" ] && [ -f "$cand" ]; then
                PREPARE=$cand
                break
            fi
        done
    fi
    [ -n "$PREPARE" ] && [ -f "$PREPARE" ] ||
        refuse gh_failed "cannot find issue_prepare.py under ~/.claude/skills/sc-issue-protocol/scripts/ or the project .claude/skills/sc-issue-protocol/scripts/; nothing was written"
}

# settings_pass <issue> <priority> <complexity>: the one helper call of D4.5 for one issue
# (always --no-assign), then its lines are read (its exit code is not): each 'not set:' line is
# an UNSET, and so is a last line other than 'prepare: complete' when no 'not set:' line
# already says what failed.
settings_pass() {
    local n=$1 priority=$2 complexity=$3 out rc line last="" found=0 err why
    out=$(uv run --no-project python "$PREPARE" --repo "$R" --issue "$n" --no-label \
        --no-assign --priority "$priority" --complexity "$complexity" --status backlog \
        --iteration current --membership-reads 3 --out "$WORK/prepare-$n.json" \
        </dev/null 2>"$WORK/prepare.err")
    rc=$?
    while IFS= read -r line; do
        line=$(clip "$line")
        [ -n "$line" ] || continue
        last=$line
        case "$line" in
            "not set: "*)
                unset_line "${line#not set: }"
                found=1
                ;;
        esac
    done <<<"$out"
    if [ "$last" != "prepare: complete" ] && [ "$found" -eq 0 ]; then
        err=$(clip "$(head -n 1 "$WORK/prepare.err" 2>/dev/null)")
        why="the helper (exit $rc) did not end with 'prepare: complete'"
        [ -z "$last" ] || why="$why, its last line was '$last'"
        [ "$rc" -ne 2 ] || why="$why (an installed helper without the new flags exits 2)"
        [ -z "$err" ] || why="$why: $err"
        unset_line "settings: $why"
    fi
}

# readback_issue <issue> <type> <template> <marker line> <marker name>: the type, the label,
# the absence of the trigger label and the body of the issue, read with one gh issue view.
# The body must hold the headings of the template (a file name under templates/), the marker
# line and the closing marker. Each failure is an UNSET line.
readback_issue() {
    local n=$1 want_type=$2 tpl=$3 marker=$4 what=$5 view type labels body item
    if ! view=$(gh issue view "$n" --repo "$R" --json issueType,labels,body </dev/null 2>"$WORK/view.err") ||
        ! jq -e 'type == "object"' <<<"$view" >/dev/null 2>&1; then
        for item in type label body; do
            unset_line "$item: gh issue view $n failed, so the $item was not read back"
        done
        return 0
    fi
    type=$(jq -r '(.issueType.name // "") | if type == "string" then . else "" end' <<<"$view" 2>/dev/null)
    [ "$type" = "$want_type" ] ||
        unset_line "type: the issue does not have the type $want_type (not applied at create)"
    labels=$(jq -r '[.labels[]? | .name? | select(type == "string")] | .[]' <<<"$view" 2>/dev/null)
    if ! grep -qxF -e "$PARENT_LABEL" <<<"$labels"; then
        unset_line "label: the label $PARENT_LABEL is not on the issue"
    fi
    if grep -qxF -e "$TRIGGER_LABEL" <<<"$labels"; then
        unset_line "label: the watcher's trigger label $TRIGGER_LABEL is on the issue; a person removes it"
    fi
    body=$(jq -r '.body // "" | if type == "string" then . else "" end' <<<"$view" 2>/dev/null)
    body_problem "$body" "$tpl" "$marker" "$what"
    [ -z "$BODY_WHY" ] || unset_line "body: $BODY_WHY"
}

# readback_parent <issue> <X>: readback_issue for the candidate parent.
readback_parent() {
    readback_issue "$1" "$PARENT_TYPE" parent-body.md \
        "<!-- sc:release-testing candidate X=$2 -->" "the candidate marker for X=$2"
}

# body_problem <body> <template> <marker line> <marker name>: BODY_WHY = what the body lacks
# (empty when it is whole): the headings of templates/<template> in order, the marker line
# and the closing marker, each as a whole line. A body filed before Priority moved to the top
# of the template (issue 1301) keeps ## Priority just before ## Fix approach; an open release
# test may hold such a body, so that older order is accepted as well.
BODY_WHY=""
body_problem() {
    local line i=0 j=0 has_cand=0 has_close=0 head marker=$3 what=$4
    local -a heads=() legacy=()
    local tpl="$SELF_DIR/../templates/$2"
    BODY_WHY=""
    while IFS= read -r head; do
        heads+=("$head")
    done < <(grep '^## ' "$tpl")
    if [ "${#heads[@]}" -eq 0 ]; then
        BODY_WHY="the template has no headings to compare with"
        return 0
    fi
    for head in "${heads[@]}"; do
        [ "$head" != "## Priority" ] || continue
        [ "$head" != "## Fix approach" ] || legacy+=("## Priority")
        legacy+=("$head")
    done
    while IFS= read -r line; do
        line=${line%$'\r'}
        if [ "$i" -lt "${#heads[@]}" ] && [ "$line" = "${heads[$i]}" ]; then
            i=$((i + 1))
        fi
        if [ "$j" -lt "${#legacy[@]}" ] && [ "$line" = "${legacy[$j]}" ]; then
            j=$((j + 1))
        fi
        [ "$line" != "$marker" ] || has_cand=1
        [ "$line" != "$CLOSING_MARKER" ] || has_close=1
    done <<<"$1"
    if [ "$i" -lt "${#heads[@]}" ] && [ "$j" -lt "${#legacy[@]}" ]; then
        BODY_WHY="the heading '${heads[$i]}' is missing or out of order"
    elif [ "$has_cand" -eq 0 ]; then
        BODY_WHY="$what is missing"
    elif [ "$has_close" -eq 0 ]; then
        BODY_WHY="the closing marker is missing"
    fi
}

# read_template: TEMPLATE = the text of templates/parent-body.md, trailing newline kept.
read_template() {
    local file="$SELF_DIR/../templates/parent-body.md"
    [ -f "$file" ] || refuse gh_failed "cannot find the parent body template next to the scripts folder ($file)"
    TEMPLATE=$(cat "$file"; printf x)
    TEMPLATE=${TEMPLATE%x}
}

# check_repo_has <type>: the issue type (default: that of the parent) and the label the
# issues are created with must exist.
check_repo_has() {
    local out want=${1:-$PARENT_TYPE}
    out=$(gh api "repos/$R/issue-types" </dev/null 2>"$WORK/gh.err") ||
        refuse gh_failed "gh api repos/$R/issue-types failed: $(clip "$(head -n 1 "$WORK/gh.err")"); nothing was created"
    jq -e --arg t "$want" 'type == "array" and any(.[]; type == "object" and .name == $t)' \
        <<<"$out" >/dev/null 2>&1 ||
        refuse gh_failed "the repository does not list the issue type $want; nothing was created"
    out=$(gh label list --repo "$R" --limit 1000 --json name </dev/null 2>"$WORK/gh.err") ||
        refuse gh_failed "gh label list failed: $(clip "$(head -n 1 "$WORK/gh.err")"); nothing was created"
    jq -e --arg l "$PARENT_LABEL" 'type == "array" and any(.[]; type == "object" and .name == $l)' \
        <<<"$out" >/dev/null 2>&1 ||
        refuse gh_failed "the repository does not have the label $PARENT_LABEL; nothing was created"
}

# issue_from_url <text printed by gh issue create>: ISSUE_N = the number of the issue whose URL
# is its last line; empty when that line is not the URL of an issue of R.
issue_from_url() {
    local url=${1##*$'\n'} rest
    rest=${url#https://github.com/}
    ISSUE_N=${rest##*/}
    if [ "$rest" = "$url" ] || [[ ! "$ISSUE_N" =~ ^[0-9]+$ ]] ||
        [ "$(printf '%s' "${rest%/issues/*}" | tr 'A-Z' 'a-z')" != "$(printf '%s' "$R" | tr 'A-Z' 'a-z')" ]; then
        ISSUE_N=""
    fi
}

# create_parent: fills the template and creates the issue; P = its number.
create_parent() {
    local body url marker
    read_template
    shopt -u patsub_replacement 2>/dev/null
    body=${TEMPLATE//'{{COMMIT}}'/"$X"}
    body=${body//'{{STAGING}}'/"$STG"}
    case "$body" in
        *'{{'*) refuse gh_failed "the parent body template has a slot this script does not fill" ;;
    esac
    # A fast parent carries the mode line directly above its candidate marker.
    if [ "$TESTS_ARG" = fast ]; then
        marker="<!-- sc:release-testing candidate X=$X -->"
        body=${body//"$marker"/"$MODE_LINE"$'\n'"$marker"}
    fi
    printf '%s' "$body" >"$WORK/parent-body.md"
    url=$(gh issue create --repo "$R" --type "$PARENT_TYPE" --label "$PARENT_LABEL" \
        --title "[RELEASE TEST] candidate ${X:0:7}" --body-file "$WORK/parent-body.md" \
        </dev/null 2>"$WORK/gh.err") ||
        refuse gh_failed "gh issue create failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
    issue_from_url "$url"
    [ -n "$ISSUE_N" ] ||
        refuse gh_failed "gh issue create printed no issue URL of $R, so the number is unknown; run open again, it finds the parent by its marker"
    P=$ISSUE_N
}

cmd_open() {
    local n XP lc out rc line
    parse_flags "commit development staging release tests" "$@"
    need_set development staging release
    origin_repo
    make_work

    find_candidates
    n=$(jq 'length' <<<"$CAND")
    if [ "$n" -gt 1 ]; then
        refuse candidate_open "two open candidate parents of $ME: $(jq -r '[.[] | "P=\(.number) X=\(.body | capture("<!-- sc:release-testing candidate X=(?<x>[0-9a-f]{40}) -->").x)"] | join(" and ")' <<<"$CAND"); a person closes the extra one."
    fi

    if [ "$n" -eq 1 ]; then
        P=$(jq -r '.[0].number' <<<"$CAND")
        XP=$(jq -r '.[0].body | capture("<!-- sc:release-testing candidate X=(?<x>[0-9a-f]{40}) -->").x' <<<"$CAND")
        [[ "$P" =~ ^[0-9]+$ ]] && [[ "$XP" =~ ^[0-9a-f]{40}$ ]] ||
            refuse gh_failed "the open candidate parent could not be read"
        if [ -n "$COMMIT" ]; then
            lc=$(printf '%s' "$COMMIT" | tr 'A-F' 'a-f')
            case "$XP" in
                "$lc"*) ;;
                *)
                    printf 'REFUSE candidate_open P=%s X=%s\n' "$P" "$XP"
                    exit 1
                    ;;
            esac
        fi
        # The mode of an open parent is kept; a --tests that differs from it is refused.
        tests_mode "$(jq -c '.[0]' <<<"$CAND")"
        if [ -n "$TESTS_ARG" ] && [ "$TESTS_ARG" != "$TESTS_MODE" ]; then
            printf 'REFUSE mode_conflict P=%s tests=%s\n' "$P" "$TESTS_MODE"
            exit 1
        fi
        find_prepare_script
        settings_pass "$P" high complex
        readback_parent "$P" "$XP"
        printf 'PARENT %s X=%s state=open\n' "$P" "$XP"
        [ "$UNSETS" -eq 0 ] || exit 1
        return 0
    fi

    # No parent: the check first (a refusal stops here, nothing is written).
    need_set commit
    out=$(bash "$SELF_DIR/promote.sh" check --commit "$COMMIT" --development "$DEV" --staging "$STG" --release "$REL" </dev/null)
    rc=$?
    if [ "$rc" -ne 0 ]; then
        printf '%s\n' "$out"
        exit "$rc"
    fi
    line=${out##*$'\n'}
    X=${line#CHECK_OK commit=}
    X=${X%% *}
    [[ "$X" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "promote.sh check printed no CHECK_OK line"

    check_repo_has
    find_prepare_script
    create_parent
    settings_pass "$P" high complex
    readback_parent "$P" "$X"
    printf 'PARENT %s X=%s state=new\n' "$P" "$X"
    [ "$UNSETS" -eq 0 ] || exit 1
    return 0
}

# ---------------------------------------------------------------------------
# rows
# ---------------------------------------------------------------------------

ROW_TYPE='Test'
# GitHub documents at most 100 sub-issues per parent: a limit of the platform, not a size cap on this skill.
ROW_CAP=100
ROW_TEMPLATE="" # the text of templates/test-body.md
PROMO_PR=""     # the number of the promotion pull request, or 'none found'
ROW=""          # the JSON object of the row being handled
BODY=""         # the filled body of the row being handled (build_body)
declare -a ROW_NUM=()

# rv <field>: a field of the current row.
rv() {
    jq -r --arg f "$1" '.[$f]' <<<"$ROW"
}

# read_row_template: ROW_TEMPLATE = the text of templates/test-body.md, trailing newline kept.
read_row_template() {
    local file="$SELF_DIR/../templates/test-body.md"
    [ -f "$file" ] || refuse gh_failed "cannot find the row body template next to the scripts folder ($file)"
    ROW_TEMPLATE=$(cat "$file"; printf x)
    ROW_TEMPLATE=${ROW_TEMPLATE%x}
}

# find_promotion_pr: PROMO_PR = the number of the newest pull request of the running login
# merged into the staging role from the head promote-<sha7>; 'none found' (and one WARN line)
# when there is none or the read fails. Read only.
find_promotion_pr() {
    local out n=""
    PROMO_PR="none found"
    if out=$(gh pr list --repo "$R" --state merged --head "promote-${X:0:7}" --base "$STG" \
        --json number,author </dev/null 2>"$WORK/gh.err"); then
        n=$(jq -r --arg me "$ME" '[.[]? | select((.author.login // "") == $me and ((.number | type) == "number")) | .number] | max // empty' \
            <<<"$out" 2>/dev/null)
    fi
    if [[ "$n" =~ ^[0-9]+$ ]]; then
        PROMO_PR=$n
    else
        printf 'WARN promotion_pr: no merged pull request of %s with the head promote-%s was found (or the lookup failed); the row bodies say "none found"\n' "$ME" "${X:0:7}"
    fi
}

# build_body: BODY = the row body template of the current row (ROW) with every slot filled.
# Refuses when a slot is left (a slot this script does not fill, or one that text made).
build_body() {
    local id check body
    id=$(rv id)
    check=$(rv check)
    shopt -u patsub_replacement 2>/dev/null
    body=$ROW_TEMPLATE
    body=${body//'{{RUNNER}}'/"$(rv runner)"}
    body=${body//'{{SAFETY}}'/"$(rv safety)"}
    body=${body//'{{CHECK}}'/"$check"}
    body=${body//'{{COVERS}}'/"$(rv covers)"}
    body=${body//'{{STEPS}}'/"$(rv steps)"}
    body=${body//'{{TIERS}}'/"$(rv tiers)"}
    body=${body//'{{CRITERIA}}'/"$(rv criteria)"}
    body=${body//'{{PATHS}}'/"$(rv paths)"}
    body=${body//'{{PARENT}}'/"$P"}
    if [ "$(rv priority)" = urgent ]; then
        body=${body//'{{PRIORITY}}'/Urgent}
        body=${body//'{{PRIORITY_REASON}}'/"a safety row: a failure can lose or expose user data, and the row can never be waived"}
    else
        body=${body//'{{PRIORITY}}'/High}
        body=${body//'{{PRIORITY_REASON}}'/"a regression check of a shipped surface: a failure blocks the go until it is fixed or the owner waives it"}
    fi
    body=${body//'{{REPO}}'/"$R"}
    body=${body//'{{STAGING}}'/"$STG"}
    body=${body//'{{TESTS}}'/"$(rv tests)"}
    body=${body//'{{ROW}}'/"$id"}
    body=${body//'{{PROMOTION_PR}}'/"$PROMO_PR"}
    case "$body" in
        *'{{'*) refuse gh_failed "the body of row $id has a slot this script does not fill; nothing was created" ;;
    esac
    BODY=$body
}

# create_row: files the current row (ROW); ISSUE_N = its number. A failure refuses: the rows
# filed so far are found again by their marker when rows is run again.
create_row() {
    local id check title url file
    id=$(rv id)
    check=$(rv check)
    build_body
    file="$WORK/row-$id.md"
    printf '%s' "$BODY" >"$file"
    title="[TEST $id] $check (candidate #$P)"
    [ "$(rv human)" != 1 ] || title="[TEST $id] $check (human) (candidate #$P)"
    url=$(gh issue create --repo "$R" --type "$ROW_TYPE" --label "$PARENT_LABEL" --parent "$P" \
        --title "$title" --body-file "$file" </dev/null 2>"$WORK/gh.err") ||
        refuse gh_failed "gh issue create failed for row $id: $(clip "$(head -n 1 "$WORK/gh.err")"); run rows again, it finds the rows already filed by their marker"
    issue_from_url "$url"
    [ -n "$ISSUE_N" ] ||
        refuse gh_failed "gh issue create printed no issue URL of $R for row $id, so its number is unknown; check #$P for it before running rows again"
}

cmd_rows() {
    local n i id num CANDP XP lc total created=0 existing=0 orphans=0 before
    local -a made=()
    parse_flags "parent commit development staging release" "$@"
    need_set commit development staging release
    [ -n "$PARENT_ARG" ] || usage_error "missing --parent"
    origin_repo
    make_work
    P=$PARENT_ARG

    # The parent: an open candidate parent of the running login, for this commit.
    find_candidates
    CANDP=$(jq -c --argjson p "$P" '[.[] | select(.number == $p)][0] // empty' <<<"$CAND")
    [ -n "$CANDP" ] ||
        refuse no_parent "#$P is not an open candidate parent of $ME (title, candidate marker and author are all checked); run open first"
    XP=$(jq -r '.body | capture("<!-- sc:release-testing candidate X=(?<x>[0-9a-f]{40}) -->").x' <<<"$CANDP")
    [[ "$XP" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "the candidate parent #$P could not be read"
    lc=$(printf '%s' "$COMMIT" | tr 'A-F' 'a-f')
    case "$XP" in
        "$lc"*) ;;
        *)
            printf 'REFUSE candidate_open P=%s X=%s\n' "$P" "$XP"
            exit 1
            ;;
    esac
    X=$XP
    tests_mode "$CANDP"

    # Everything that can refuse is done before the first create.
    read_row_template
    expand_rows
    total=$(jq 'length' <<<"$ROWS_JSON")
    [ "$total" -gt 0 ] || refuse bad_catalogue "the catalogue has no rows; nothing was created"
    check_repo_has "$ROW_TYPE"
    find_prepare_script
    find_promotion_pr
    read_subs
    # A fast parent files and sets only the safety rows; the loops below count the selection.
    select_rows
    total=$(jq 'length' <<<"$ROWS_JSON")
    [ "$total" -le "$ROW_CAP" ] ||
        refuse too_many_rows "the catalogue expands to $total rows and a parent holds at most $ROW_CAP; nothing was created"

    # Dry run: every row body is filled and checked for a left slot before the first create.
    for ((i = 0; i < total; i++)); do
        ROW=$(jq -c --argjson i "$i" '.[$i]' <<<"$ROWS_JSON")
        build_body
    done

    # First pass: find or file every row.
    for ((i = 0; i < total; i++)); do
        ROW=$(jq -c --argjson i "$i" '.[$i]' <<<"$ROWS_JSON")
        id=$(rv id)
        num=$(found_number "$id")
        if [[ "$num" =~ ^[0-9]+$ ]]; then
            ROW_NUM[i]=$num
            existing=$((existing + 1))
            printf 'EXISTS %s #%s\n' "$id" "$num"
        else
            create_row
            ROW_NUM[i]=$ISSUE_N
            made+=("$i")
            created=$((created + 1))
            printf 'FILED %s #%s\n' "$id" "$ISSUE_N"
        fi
    done

    # One more read of the list: a created row that is not in it was not attached to the parent.
    if [ "$created" -gt 0 ]; then
        read_subs
        for i in "${made[@]}"; do
            num=${ROW_NUM[$i]}
            jq -e --argjson n "$num" 'any(.[]; .number == $n)' <<<"$SUBS" >/dev/null 2>&1 && continue
            id=$(jq -r --argjson i "$i" '.[$i].id' <<<"$ROWS_JSON")
            printf 'orphan %s #%s: not listed under #%s; a person attaches it to #%s BEFORE any rerun, or the rerun files a duplicate (nothing repairs it)\n' "$id" "$num" "$P" "$P"
            orphans=$((orphans + 1))
        done
    fi

    # Second pass: the settings of every row, after all rows exist. A failed row never stops it.
    for ((i = 0; i < total; i++)); do
        ROW=$(jq -c --argjson i "$i" '.[$i]' <<<"$ROWS_JSON")
        id=$(rv id)
        num=${ROW_NUM[$i]}
        UNSET_WHO="$id #$num"
        before=$UNSETS
        settings_pass "$num" "$(rv priority)" "$(rv complexity)"
        readback_issue "$num" "$ROW_TYPE" test-body.md \
            "<!-- sc:release-testing row=$id parent=$P -->" "the row marker for $id"
        [ "$UNSETS" -ne "$before" ] || printf 'SET %s #%s ok\n' "$id" "$num"
    done

    printf 'ROWS filed=%s exists=%s orphan=%s unset=%s\n' "$created" "$existing" "$orphans" "$UNSETS"
    [ "$orphans" -eq 0 ] && [ "$UNSETS" -eq 0 ] || exit 1
    return 0
}

# ---------------------------------------------------------------------------
# Dispatcher: one function per subcommand.
# ---------------------------------------------------------------------------

dispatch() {
    if [ $# -eq 0 ]; then
        usage_error "a subcommand is needed (open, rows)"
    fi
    SUBCMD=$1
    shift
    case "$SUBCMD" in
        open) cmd_open "$@" ;;
        rows) cmd_rows "$@" ;;
        *) usage_error "unknown subcommand: $SUBCMD" ;;
    esac
}

# Run only when executed; a test or a later script may source this file.
if [ "${BASH_SOURCE[0]}" = "$0" ]; then
    dispatch "$@"
fi
