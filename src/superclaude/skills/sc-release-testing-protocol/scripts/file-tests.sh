#!/bin/bash
# file-tests.sh: the parent issue and one issue per test of a release candidate.
#
# Usage   : file-tests.sh propose --commit <X> --development <role value> --staging <role value>
#                                 --release <role value> [--team <file>]
#           file-tests.sh open [--commit <X>] [--assignees <file>] --development <role value>
#                              --staging <role value> --release <role value>
#           file-tests.sh rows --parent <P> --commit <X> --development <role value>
#                              --staging <role value> --release <role value>
# Roles  : the three role arguments have no default and no file path; a missing one is a
#           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
#           file); this script never reads it and types no branch name. The remote is the
#           typed word origin; <R> (owner/repo) is read from the URL of origin.
# Output  : propose prints, one stdout line each:
#   ASSIGNEES confirmed P=<n>                 the open candidate parent already holds the
#                                             confirmed assignee block: nothing else is done
#   <the stdout of promote.sh check>          a refusal of check (exit 1) or CHECK_OK (then on)
#   TEAM ok <path> | TEAM missing <path> | TEAM invalid <reason>
#   ASSIGN parent <login|none> <reason>       then one ASSIGN line per catalogue row id
#   ASSIGN <row> <login|none> <reason>        (a GnnC row has no line: it takes its group's)
#   COLLAB <login>                            only when the team file is missing or invalid:
#                                             each collaborator with push permission
#   REFUSE <token>: <what to do>              exit 1
#   usage text on stderr only                 exit 2
# Tokens  : candidate_open (two open candidate parents), git_old gh_failed no_origin (generic),
#           and whatever promote.sh check refuses.
# Contract: propose is read-only. Its gh calls are 'gh api user', one 'gh issue list' and, for
#           a missing team file, 'gh api repos/<R>/collaborators --paginate'; its git calls
#           are 'git remote get-url origin', 'git show <X>:<step file>' and what promote.sh
#           check does (a fetch of the remote-tracking copies). It reads no stdin.
#
# OPEN (D4.2, D4.5, D4.6): the lock and the state of a run, one open candidate parent issue.
#   It reads the running login, lists the open issues and keeps the candidate parents of that
#   login (title '[RELEASE TEST] candidate ', the candidate marker, author = the login).
#   - one parent, the same X (or no --commit): the settings pass runs on it again (a first pass
#     that failed is finished here), the read-backs run, and PARENT <P> X=<X> state=open is
#     printed. The assignee block of the parent body is the only source of the parent's
#     assignee; --assignees is not read. No block: REFUSE no_assignees.
#   - one parent, another X: REFUSE candidate_open P=<P> X=<X> (the open parent's X), exit 1.
#   - two parents: REFUSE candidate_open: <both, with their X>, exit 1.
#   - no parent: --commit is needed (usage error otherwise); promote.sh check runs first (its
#     refusal is printed and stops here, nothing written); --assignees is needed (REFUSE
#     no_assignees, also for a file that is not a well-formed table); every login of the file
#     must be a collaborator with push permission (REFUSE assignee_refused naming the logins);
#     the issue type Task and the label enhancement must exist in the repository (REFUSE
#     gh_failed otherwise, before anything is written); then the one write of this script,
#       gh issue create --repo <R> --type Task --label enhancement --title
#           "[RELEASE TEST] candidate <sha7>" --body-file <templates/parent-body.md filled>
#     the settings pass, the read-backs and PARENT <P> X=<X> state=new.
# Output  : open prints, one stdout line each, in this order:
#   UNSET parent <item>: <reason>             a setting or read-back that failed (zero or more)
#   PARENT <P> X=<X> state=new|open           always the last line once the parent is known
#   REFUSE <token>: <what to do>              exit 1 (candidate_open prints the form above)
#   usage text on stderr only                 exit 2
#   Exit 0 only with no UNSET line. UNSET items: type, label (also the watcher's trigger label
#   being present), body (the candidate marker, the closing marker, a heading), the helper's
#   own items (assignee, Complexity, Priority, Status, Project, Iteration current ...) and
#   settings (the helper ended without 'prepare: complete': e.g. an installed helper without the
#   new flags, which exits 2).
# Settings: one call of issue_prepare.py per issue (D4.5), made with
#       uv run --no-project python <issue_prepare.py> --repo <R> --issue <P> --no-label
#           --assignee <login> --priority high --complexity complex --status backlog
#           --iteration current --membership-reads 3 --out <file>
#           (the parent is High and Complex, assigned to the 'parent' line of the block).
#   The helper is found at ~/.claude/skills/sc-issue-protocol/scripts/ first, then at the
#   project .claude/skills/sc-issue-protocol/scripts/ copy. The script reads the helper's
#   lines and not its exit code: every 'not set:' line, and a last line other than
#   'prepare: complete', is an UNSET.
# Test-only: the environment variable RELEASE_TESTING_PREPARE_SCRIPT replaces the search for
#   issue_prepare.py. It is read from the environment only and exists for the tests.
# Contract: open writes nothing but the one issue (gh issue create) and what the helper writes
#   (its own calls); its other gh calls are reads: 'gh api user', 'gh issue list', 'gh api
#   repos/<R>/collaborators --paginate', 'gh api repos/<R>/issue-types', 'gh label list',
#   'gh issue view'. Values reach the issue body through bash, never through a sed or awk
#   program.
#
# ROWS (D4.3, D4.4, D4.5, D4.6): one sub-issue of the candidate parent for every row of the
#   catalogue. The parent is found as in open (an open candidate parent of the running login),
#   and its X must start with --commit (else REFUSE candidate_open P=<P> X=<X>). Before anything
#   is created it is refused when the parent has no assignee block (no_assignees; also a row
#   with no line in the block, a human row excepted), when a step file cannot be read at X
#   (no_steps), when the catalogue is malformed (bad_catalogue) or expands to more than 49 rows
#   (too_many_rows), when the parent is not an open candidate parent of the login (no_parent),
#   and when the issue type Test, the label enhancement or the helper is missing.
#   Expansion: a group row Gnn becomes Gnn (the Tier A and B entries of its step file, run by an
#   agent) and, when the step file at X has a '#### ' entry under '### Tier C', GnnC (the Tier C
#   entries, run in a live session, Complexity Complex). Every other row is taken as it is, with
#   the entry '#### row: <id>' of its step file. A row is human by the rule of propose
#   (human_rows): it is left unassigned unless the block names a person, its Runner line is
#   human, its title carries '(human)' and its Complexity is Complex.
#   Per row: the sub-issues of the parent (gh api repos/<R>/issues/<P>/sub_issues --paginate),
#   only those written by the running login, are searched for the line
#   '<!-- sc:release-testing row=<id> parent=<P> -->'; found: 'EXISTS <id> #<n>'; else
#       gh issue create --repo <R> --type Test --label enhancement --parent <P>
#           --title "[TEST <id>] <check> (candidate #<P>)" --body-file <templates/test-body.md filled>
#   and 'FILED <id> #<n>'. After the last create the list is read once more: a created row that
#   is not listed prints 'orphan <id> #<n>: ...' (a person attaches it BEFORE a rerun, or the
#   rerun files a duplicate; there is no repair). Then a second pass over every row (found or
#   created): the settings helper once (--no-label, --assignee <login> or --no-assign,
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
#   EXISTS <id> #<n> | FILED <id> #<n>        one per row, in catalogue order (Gnn before GnnC)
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
# THE ASSIGNEE BLOCK (D4.6): the one text form that open (Task 11) writes into the parent
# body and that rows (Task 12) and propose read back. It is the only copy of that form;
# render_assignee_block and read_assignee_block below are its writer and its reader.
#
#   <!-- sc:release-testing assignees confirmed
#   parent <login>
#   G01 <login|->
#   G02 -
#   ...
#   -->
#
#   - the first line is exactly the text above; the last line is exactly -->; the 'confirmed'
#     word on the first line is the marker that makes propose print ASSIGNEES confirmed;
#   - one line 'parent <login>' (the person the parent is assigned to, required; a '-' is not
#     accepted there) and one line '<row> <login|->' per row id, '-' meaning unassigned (a
#     human row, or nobody chosen); no 'parent' line and no row line appears twice;
#   - <row> is a catalogue id (G01, C1, ...). A row id of the form GnnC (the Tier C row of
#     group Gnn) takes the line of Gnn unless the block has a line for GnnC itself;
#   - a block that is not closed, has no parent line, has a '-' or a second parent line, has
#     a row line twice or holds another line shape is not confirmed. The block sits alone on
#     its own lines in the parent body (the template slot {{ASSIGNEES}}); text around it is
#     ignored. render_assignee_block refuses (returns 1, prints nothing) a table that
#     read_assignee_block would not give back unchanged.
#
# Helpers shared with promote.sh (usage_error, refuse, origin_repo and a parse_flags with this
# script's own flag list) are copied here, not sourced: the two scripts stay one file each.

set -u -o pipefail

SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
SUBCMD=""
DEV=""
STG=""
REL=""
COMMIT=""
TEAM_ARG=""
R=""
X=""
ME=""
TEAM_PATH=""
TEAM_STATE=""
TEAM_WHY=""
CAND=""     # JSON array of the open candidate parents of the running login
ASSIGNEES_ARG=""
WORK=""     # private temporary folder of open (removed on exit)
PREPARE=""  # the settings helper issue_prepare.py
UNSETS=0    # the number of UNSET lines printed by open
COLLAB_LOGINS=""  # newline-separated logins of the collaborators with push permission
P=""        # the number of the candidate parent issue
TEMPLATE=""     # the text of templates/parent-body.md
ASSIGN_BLOCK="" # the assignee block rendered from --assignees
ASSIGN_TABLE="" # the lines '<row> <login|->' of that block
PARENT_ARG=""   # the --parent value of rows
UNSET_WHO="parent" # what an UNSET line names: parent, or '<id> #<n>' for a row
ISSUE_N=""      # the number read from the URL printed by gh issue create

PARENT_TYPE='Task'
PARENT_LABEL='enhancement'
# The watcher's trigger label (the built-in name of issue_prepare.py): never on a candidate issue.
TRIGGER_LABEL='issue-watch:trigger'
CLOSING_MARKER='<!-- sc:issue:create template=issue-feature-simple -->'

BLOCK_OPEN='<!-- sc:release-testing assignees confirmed'
BLOCK_CLOSE='-->'
BLOCK_LINE_RE='^(parent|[A-Z][A-Za-z0-9]*) ([A-Za-z0-9][A-Za-z0-9-]*|-)$'

# ---------------------------------------------------------------------------
# Shared helpers (copied from promote.sh)
# ---------------------------------------------------------------------------

usage_error() {
    printf 'file-tests.sh: %s\n' "$1" >&2
    printf '%s\n' \
        'usage: file-tests.sh propose --commit <X> --development <role value> --staging <role value> --release <role value> [--team <file>]' \
        '       file-tests.sh open [--commit <X>] [--assignees <file>] --development <role value> --staging <role value> --release <role value>' \
        '       file-tests.sh rows --parent <P> --commit <X> --development <role value> --staging <role value> --release <role value>' >&2
    exit 2
}

refuse() {
    printf 'REFUSE %s: %s\n' "$1" "$2"
    exit 1
}

# parse_flags <allowed names, space separated> <args...>: fills DEV STG REL COMMIT TEAM_ARG.
parse_flags() {
    local allowed=" $1 " name value
    shift
    while [ $# -gt 0 ]; do
        case "$1" in
            --development | --staging | --release | --commit | --team | --assignees | --parent) ;;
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
            team | assignees)
                [[ "$value" != -* ]] || usage_error "--$name needs a file path"
                [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--$name holds a control character"
                ;;
            parent)
                [[ "$value" =~ ^[0-9]+$ ]] || usage_error "--parent needs an issue number"
                ;;
        esac
        case "$name" in
            development) DEV=$value ;;
            staging) STG=$value ;;
            release) REL=$value ;;
            commit) COMMIT=$value ;;
            team) TEAM_ARG=$value ;;
            assignees) ASSIGNEES_ARG=$value ;;
            parent) PARENT_ARG=$value ;;
        esac
        shift 2
    done
}

need_set() {
    local n v
    for n in "$@"; do
        case "$n" in
            development) v=$DEV ;;
            staging) v=$STG ;;
            release) v=$REL ;;
            commit) v=$COMMIT ;;
            *) v="" ;;
        esac
        [ -n "$v" ] || usage_error "missing --$n"
    done
}

origin_repo() {
    local url
    url=$(git remote get-url origin 2>/dev/null </dev/null) || refuse no_origin "this checkout has no remote named origin"
    url=${url%.git}
    url=${url#git@github.com:}
    url=${url#https://github.com/}
    url=${url#ssh://git@github.com/}
    [[ "$url" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] ||
        refuse no_origin "cannot read a GitHub owner/repo from the URL of origin"
    R=$url
}

# ---------------------------------------------------------------------------
# The assignee block (see the comment block at the top of the file)
# ---------------------------------------------------------------------------

# read_assignee_block: stdin = an issue body. Prints the lines '<row> <login|->' of the first
# confirmed block (the 'parent' line first, in file order) and returns 0; returns 1, printing
# nothing, when there is no confirmed, closed and well-formed block with a parent line.
read_assignee_block() {
    local lines line has_parent=0 seen=" "
    # The awk program reads to the end of its input (no exit at the closing line): an early exit
    # would make the writer of the pipe (jq, printf) die of SIGPIPE, which pipefail reports.
    lines=$(tr -d '\r' | awk -v first="$BLOCK_OPEN" -v last="$BLOCK_CLOSE" '
        !done && !inb && $0 == first { inb = 1; next }
        inb && $0 == last { done = 1; inb = 0; next }
        inb { buf = buf $0 "\n" }
        END { if (done) printf "%s", buf }') || return 1
    [ -n "$lines" ] || return 1
    while IFS= read -r line; do
        [[ "$line" =~ $BLOCK_LINE_RE ]] || return 1
        case "$line" in
            "parent -") return 1 ;;
            parent\ *) has_parent=1 ;;
        esac
        # no 'parent' line and no row appears twice
        case "$seen" in *" ${line%% *} "*) return 1 ;; esac
        seen="$seen${line%% *} "
    done <<<"$lines"
    [ "$has_parent" -eq 1 ] || return 1
    printf '%s\n' "$lines"
}

# render_assignee_block <file of '<row> <login|->' lines, with the 'parent <login>' line>:
# prints the block. Refuses (returns 1, prints nothing) a table that does not read back
# identically through read_assignee_block (a '-->' line, 'parent -', a repeated line, a
# malformed row, a login that fails the login rule).
render_assignee_block() {
    local body table back
    table=$(tr -d '\r' <"$1") || return 1
    body=$(printf '%s\n%s\n%s\n' "$BLOCK_OPEN" "$table" "$BLOCK_CLOSE") || return 1
    back=$(printf '%s\n' "$body" | read_assignee_block) || return 1
    [ "$back" = "$table" ] || return 1
    printf '%s\n' "$body"
}

# ---------------------------------------------------------------------------
# propose
# ---------------------------------------------------------------------------

# find_candidates: CAND = the open candidate parents of the running login (D4.2): the title
# starts with '[RELEASE TEST] candidate ', the body holds the candidate marker and the author
# is the login that gh api user prints. A stranger's lookalike issue is never in CAND.
find_candidates() {
    local list
    ME=$(gh api user -q .login </dev/null 2>/dev/null) || refuse gh_failed "gh api user failed"
    [[ "$ME" =~ ^[A-Za-z0-9][A-Za-z0-9-]*$ ]] || refuse gh_failed "gh api user printed no login"
    list=$(gh issue list --repo "$R" --state open --limit 500 --json number,title,body,author </dev/null 2>&1) ||
        refuse gh_failed "gh issue list failed: ${list:-no message}"
    # The author and title filter below runs after the 500 cap: a full list may have cut off a
    # candidate parent, so stop loudly instead of reporting "no candidate" (open would file a second).
    if jq -e 'type == "array" and length >= 500' <<<"$list" >/dev/null 2>&1; then
        refuse gh_failed "gh issue list returned 500 open issues (the limit): a candidate parent may be missing"
    fi
    CAND=$(jq -c --arg me "$ME" '
        [ .[] | select((.author.login // "") == $me
                       and ((.number | type) == "number")
                       and (.title | startswith("[RELEASE TEST] candidate "))
                       and ((.body // "") | test("<!-- sc:release-testing candidate X=[0-9a-f]{40} -->"))) ]' \
        <<<"$list" 2>/dev/null) || refuse gh_failed "gh issue list printed no JSON array"
}

# expand_home <path>: a leading ~/ becomes the home folder.
expand_home() {
    case "$1" in
        "~/"*) printf '%s\n' "$HOME/${1#\~/}" ;;
        *) printf '%s\n' "$1" ;;
    esac
}

# resolve_team: TEAM_PATH, TEAM_STATE (ok, missing or invalid) and TEAM_WHY (the reason of
# invalid). The default file may be a pointer, followed one level.
resolve_team() {
    local path hop schema target
    path=$(expand_home "${TEAM_ARG:-$HOME/.config/superclaude/iteration-plan.json}")
    for hop in 0 1; do
        TEAM_PATH=$path
        if [ ! -e "$path" ]; then
            TEAM_STATE=missing
            return 0
        fi
        TEAM_STATE=invalid
        [ -f "$path" ] || { TEAM_WHY="not a regular file"; return 0; }
        [ "$(wc -c <"$path" 2>/dev/null)" -le 65536 ] 2>/dev/null || { TEAM_WHY="larger than 64 KB"; return 0; }
        jq -e 'type == "object"' "$path" >/dev/null 2>&1 || { TEAM_WHY="not a JSON object"; return 0; }
        schema=$(jq -r '.schema | strings' "$path" 2>/dev/null)
        if [ "$schema" = "iteration-plan-pointer/1" ]; then
            [ "$hop" -eq 0 ] || { TEAM_WHY="a pointer file points at a pointer file"; return 0; }
            jq -e 'keys == ["config_path","schema"] and (.config_path | type) == "string"' "$path" >/dev/null 2>&1 ||
                { TEAM_WHY="a pointer file needs exactly the keys schema and config_path"; return 0; }
            # any absolute or ~/ path (a space is fine) without a control character, which
            # includes a newline: tested in jq, because $(...) would drop a trailing one
            jq -e '.config_path | test("\\A(/|~/)") and (test("[[:cntrl:]]") | not)' "$path" >/dev/null 2>&1 ||
                { TEAM_WHY="config_path is not an absolute path or a ~/ path"; return 0; }
            target=$(jq -r '.config_path' "$path")
            path=$(expand_home "$target")
            continue
        fi
        TEAM_STATE=ok
        return 0
    done
}

# The repository entries of the team file for the repository $repo (a jq program piece).
REPO_ENTRY_JQ='[.repositories[] | select(type == "object" and ((.repo | type) == "string") and (.repo | ascii_downcase) == ($repo | ascii_downcase))]'

# validate_team: sets TEAM_STATE to invalid with TEAM_WHY, or leaves ok. Checks the shapes
# and types propose reads later, and prints no text of the file (the reasons are fixed words).
validate_team() {
    local why
    why=$(jq -r --arg repo "$R" '
        def strs: type == "array" and all(.[]; type == "string");
        if .schema != "iteration-plan/1" then "schema is not iteration-plan/1"
        elif (.repositories | type) != "array" then "repositories is not a list"
        elif (.people | type) != "array" then "people is not a list"
        elif ((.areas // []) | type) != "array" then "areas is not a list"
        elif ([.people[] | type == "object"] | all | not) then "a people entry is not an object"
        elif ([.people[] | select(([.id, .login, .status | type == "string"] | all) | not)] | length) > 0
            then "a people entry needs a text id, login and status"
        elif ([.people[] | select((.capabilities // []) | strs | not)] | length) > 0
            then "capabilities is not a list of text"
        elif ([.people[] | select(.share != null and ((.share | type) != "number" or .share <= 0))] | length) > 0
            then "share is not a positive number"
        elif ([(.areas // [])[] | select(type != "object" or (.id | type) != "string" or (.title_words | strs | not))] | length) > 0
            then "an area needs a text id and a list of title words"
        elif ('"$REPO_ENTRY_JQ"' | length) == 0 then "no repository entry for " + $repo
        elif ('"$REPO_ENTRY_JQ"'[0].key | type) != "string" then "the repository entry has no text key"
        else "" end' "$TEAM_PATH" 2>/dev/null) || why="not readable as JSON"
    if [ -n "$why" ]; then
        TEAM_STATE=invalid
        TEAM_WHY=$why
    fi
}

# catalogue_rows: the rows of templates/catalogue.md as a JSON array of
# {id, name, covers, steps, paths, safety, complexity}. The catalogue sits next to this
# script's folder.
catalogue_rows() {
    local cat="$SELF_DIR/../templates/catalogue.md"
    [ -f "$cat" ] || refuse gh_failed "cannot find the catalogue next to the scripts folder ($cat)"
    jq -R -n '
        [ inputs | select(test("^\\| [A-Z][0-9A-Za-z]* \\|"))
          | split("|")[1:-1] | map(sub("^ +"; "") | sub(" +$"; ""))
          | {id: .[0], name: .[1], covers: .[2], steps: .[3], paths: .[4], safety: .[5], complexity: .[6]} ]' <"$cat"
}

# human_rows <rows json>: a JSON array of the ids of the human rows. Rule used at this stage
# (D5.7: "human is the Runner of a row whose steps are all [PERSON]"): a group row whose step
# file exists at X and whose every '#### ' step heading carries [PERSON], with at least one
# step heading. The shared cross-cutting file never makes a row human (it holds many rows).
human_rows() {
    local rows=$1 id steps heads out=""
    while IFS=$'\t' read -r id steps; do
        [[ "$steps" =~ ^docs/testing/release/G[0-9][0-9]-[A-Za-z0-9._-]+\.md$ ]] || continue
        heads=$(git show "$X:$steps" 2>/dev/null </dev/null | grep '^#### ') || continue
        if [ -n "$heads" ] && ! grep -qv '\[PERSON\]' <<<"$heads"; then
            out="$out\"$id\","
        fi
    done < <(jq -r '.[] | [.id, .steps] | @tsv' <<<"$rows")
    printf '[%s]\n' "${out%,}"
}

# The proposal rule of D4.6, as one jq program. Inputs: the team file ($team), the rows,
# the human row ids, the repository key. Prints one ASSIGN line per id, the parent first.
PROPOSE_JQ='
def esc: gsub("(?<c>[^a-zA-Z0-9 ])"; "\\" + .c);
def hasword($text; $w): ($w | type) == "string" and ($w | length) > 0
    and ($text | test("(^|[^a-zA-Z0-9])" + ($w | esc) + "([^a-zA-Z0-9]|$)"; "i"));
def share: (.value.share | if type == "number" and . > 0 then . else 1 end);
# No text of the team file is printed unless it passes one of these two (so none can hold a
# newline: \A and \z match only the ends of the whole text, unlike ^ and $).
def okname: type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z");
def withtag($kind; $v): if ($v | type) == "string" and ($v | test("\\A[A-Za-z0-9._-]+\\z"))
    then $kind + " " + $v else $kind end;
$team[0] as $t
| [ $t.people | to_entries[]
    | select(.value.status == "active"
             and (((.value.access? // {})[$key]?) == "write")
             and (.value.login? | okname)) ] as $elig
| ([ $elig[] | select(.value.role == "approver") ][0]) as $appr
| (if $appr then "ASSIGN parent \($appr.value.login) approver"
   else "ASSIGN parent none no active approver with write access" end),
  ( reduce $rows[] as $r ({n: {}, out: []};
      ($r.name + " " + $r.covers + " " + $r.paths) as $text
      | if ($humans | index($r.id)) != null then
          .out += ["ASSIGN \($r.id) none human row: a person step, name one"]
        else
          ([ $t.areas[]? | select(any(.title_words[]?; hasword($text; .))) ]) as $areas
          | ([ $elig[] | select(.value.id as $i | any($areas[]; .owner == $i)) ]) as $a
          | ([ $elig[] | select(any(.value.capabilities[]?; . as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .)))) ]) as $c
          | (if ($a | length) > 0 then [$a, "area"] elif ($c | length) > 0 then [$c, "capability"] else [[], "none"] end) as [$cands, $how]
          | if ($cands | length) == 0 then
              .out += ["ASSIGN \($r.id) none no area owner or capability matches among active people with write access"]
            else
              (.n) as $n
              | ($cands | sort_by([((($n[.key | tostring] // 0)) / share), .key]) | .[0]) as $pick
              | (if $how == "area"
                 then withtag("area"; [ $areas[] | select(.owner == $pick.value.id) ][0].id)
                 else withtag("capability"; [ $pick.value.capabilities[]? | select(. as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .))) ][0])
                 end) as $why
              | .n[$pick.key | tostring] = (($n[$pick.key | tostring] // 0) + 1)
              | .out += ["ASSIGN \($r.id) \($pick.value.login) \($why)"]
            end
        end
    ) | .out[] )'

# collaborator_logins: COLLAB_LOGINS = the logins (one per line) of the collaborators with push
# permission. Call it directly, never in a $(...), so that its refusal ends the script.
collaborator_logins() {
    local out
    out=$(gh api "repos/$R/collaborators" --paginate </dev/null 2>&1) ||
        refuse gh_failed "gh api repos/$R/collaborators failed: ${out:-no message}"
    # the login test is in jq (\A and \z): a login with a newline in it is skipped, never split
    COLLAB_LOGINS=$(jq -r '.[]? | select((.permissions.push == true or .permissions.admin == true)
                         and (.login | type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z")))
                | .login' <<<"$out" 2>/dev/null)
}

# print_collaborators: COLLAB <login> for each collaborator with push permission.
print_collaborators() {
    local login
    collaborator_logins
    while IFS= read -r login; do
        [ -z "$login" ] || printf 'COLLAB %s\n' "$login"
    done <<<"$COLLAB_LOGINS"
    return 0
}

cmd_propose() {
    local n out rc line key rows humans proposal
    parse_flags "commit development staging release team" "$@"
    need_set commit development staging release
    origin_repo

    # (1) An open parent of this login that already holds the confirmed block: stop, no check.
    find_candidates
    n=$(jq 'length' <<<"$CAND")
    if [ "$n" -gt 1 ]; then
        refuse candidate_open "more than one open candidate parent of $ME: $(jq -r '[.[] | "#\(.number)"] | join(", ")' <<<"$CAND"); a person closes the extra one."
    fi
    if [ "$n" -eq 1 ] && jq -r '.[0].body // ""' <<<"$CAND" | read_assignee_block >/dev/null; then
        printf 'ASSIGNEES confirmed P=%s\n' "$(jq -r '.[0].number' <<<"$CAND")"
        return 0
    fi

    # Otherwise the check runs first, so a refusal stops before anyone is asked.
    out=$(bash "$SELF_DIR/promote.sh" check --commit "$COMMIT" --development "$DEV" --staging "$STG" --release "$REL" </dev/null)
    rc=$?
    printf '%s\n' "$out"
    [ "$rc" -eq 0 ] || exit "$rc"
    line=${out##*$'\n'}
    X=${line#CHECK_OK commit=}
    X=${X%% *}
    [[ "$X" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "promote.sh check printed no CHECK_OK line"

    # (2) The team file.
    resolve_team
    [ "$TEAM_STATE" != ok ] || validate_team

    # (3) One ASSIGN line per row, built before anything about the team is printed: a jq
    # failure here makes the file invalid (fixed reason) and never follows a 'TEAM ok'.
    if [ "$TEAM_STATE" = ok ]; then
        rows=$(catalogue_rows) || { printf '%s\n' "$rows"; exit 1; }
        humans=$(human_rows "$rows")
        key=$(jq -r --arg repo "$R" "$REPO_ENTRY_JQ"' | .[0].key' "$TEAM_PATH")
        proposal=$(jq -r -n --slurpfile team "$TEAM_PATH" --argjson rows "$rows" --argjson humans "$humans" --arg key "$key" "$PROPOSE_JQ" 2>/dev/null) || {
            TEAM_STATE=invalid
            TEAM_WHY="the team file could not be read for the proposal"
        }
    fi
    case "$TEAM_STATE" in
        ok) printf 'TEAM ok %s\n' "$TEAM_PATH" ;;
        missing) printf 'TEAM missing %s\n' "$TEAM_PATH" ;;
        *) printf 'TEAM invalid %s\n' "$TEAM_WHY" ;;
    esac
    if [ "$TEAM_STATE" != ok ]; then
        print_collaborators
        return 0
    fi
    printf '%s\n' "$proposal"
}

# ---------------------------------------------------------------------------
# open
# ---------------------------------------------------------------------------

# clip <text>: the text without control characters, at most 200 characters (for text of gh and
# of the helper that is printed in a line of ours: it can never forge a line).
clip() {
    printf '%s' "$1" | tr -d '\000-\037\177' | cut -c1-200
}

# unset_line <item>: <reason>: one UNSET line of the issue named by UNSET_WHO (the parent, or
# '<id> #<n>' of a row); the text is one argument.
unset_line() {
    printf 'UNSET %s %s\n' "$UNSET_WHO" "$1"
    UNSETS=$((UNSETS + 1))
}

make_work() {
    WORK=$(mktemp -d "${TMPDIR:-/tmp}/release-testing-open.XXXXXXXX" 2>/dev/null) ||
        refuse gh_failed "cannot make a temporary folder"
    trap 'rm -rf -- "$WORK"' EXIT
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

# parent_login: stdin = the lines '<row> <login|->'; prints the login of the 'parent' line.
parent_login() {
    local key value found=""
    # reads to the end of its input: an early return would make the writer die of SIGPIPE
    while read -r key value; do
        if [ "$key" = parent ] && [ -z "$found" ]; then
            found=$value
        fi
    done
    [ -n "$found" ] || return 1
    printf '%s\n' "$found"
}

# settings_pass <issue> <login|-> <priority> <complexity>: the one helper call of D4.5 for one
# issue ('-' as the login is --no-assign), then its lines are read (its exit code is not):
# each 'not set:' line is an UNSET, and so is a last line other than 'prepare: complete' when
# no 'not set:' line already says what failed.
settings_pass() {
    local n=$1 login=$2 priority=$3 complexity=$4 out rc line last="" found=0 err why
    local -a who=(--assignee "$login")
    [ "$login" != "-" ] || who=(--no-assign)
    out=$(uv run --no-project python "$PREPARE" --repo "$R" --issue "$n" --no-label \
        "${who[@]}" --priority "$priority" --complexity "$complexity" --status backlog \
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
# and the closing marker, each as a whole line.
BODY_WHY=""
body_problem() {
    local line i=0 has_cand=0 has_close=0 head marker=$3 what=$4
    local -a heads=()
    local tpl="$SELF_DIR/../templates/$2"
    BODY_WHY=""
    while IFS= read -r head; do
        heads+=("$head")
    done < <(grep '^## ' "$tpl")
    if [ "${#heads[@]}" -eq 0 ]; then
        BODY_WHY="the template has no headings to compare with"
        return 0
    fi
    while IFS= read -r line; do
        line=${line%$'\r'}
        if [ "$i" -lt "${#heads[@]}" ] && [ "$line" = "${heads[$i]}" ]; then
            i=$((i + 1))
        fi
        [ "$line" != "$marker" ] || has_cand=1
        [ "$line" != "$CLOSING_MARKER" ] || has_close=1
    done <<<"$1"
    if [ "$i" -lt "${#heads[@]}" ]; then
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

# check_assignees: ASSIGN_BLOCK = the block rendered from the --assignees file, after it was
# validated through the one reader and every login (and the parent's) was found among the
# collaborators with push permission.
check_assignees() {
    local table login bad=""
    [ -n "$ASSIGNEES_ARG" ] ||
        refuse no_assignees "no confirmed assignee table: pass --assignees <file> (one '<row> <login|->' line per row and a 'parent <login>' line); ask the owner (propose) first."
    [ -f "$ASSIGNEES_ARG" ] && [ "$(wc -c <"$ASSIGNEES_ARG" 2>/dev/null)" -le 65536 ] 2>/dev/null ||
        refuse no_assignees "the assignee table is not a readable file of at most 64 KB"
    ASSIGN_BLOCK=$(render_assignee_block "$ASSIGNEES_ARG") ||
        refuse no_assignees "the assignee table is not well formed: a 'parent <login>' line (not '-'), then '<row> <login|->' lines, each line once"
    table=$(printf '%s\n' "$ASSIGN_BLOCK" | read_assignee_block) ||
        refuse no_assignees "the assignee table does not read back"
    collaborator_logins
    while read -r _ login; do
        [ "$login" != "-" ] || continue
        grep -qixF -e "$login" <<<"$COLLAB_LOGINS" || bad="$bad $login"
    done <<<"$table"
    [ -z "$bad" ] || {
        # shellcheck disable=SC2086 # the logins passed the login rule: no space, no glob character
        bad=$(printf '%s\n' $bad | sort -u | tr '\n' ' ')
        refuse assignee_refused "not a collaborator with push permission:${bad% }. Ask the owner for another person."
    }
    ASSIGN_TABLE=$table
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
    local body url
    read_template
    shopt -u patsub_replacement 2>/dev/null
    body=${TEMPLATE//'{{COMMIT}}'/"$X"}
    body=${body//'{{STAGING}}'/"$STG"}
    body=${body//'{{ASSIGNEES}}'/"$ASSIGN_BLOCK"}
    case "$body" in
        *'{{'*) refuse gh_failed "the parent body template has a slot this script does not fill" ;;
    esac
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
    local n XP lc table login out rc line
    parse_flags "commit development staging release assignees" "$@"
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
        table=$(jq -r '.[0].body // ""' <<<"$CAND" | read_assignee_block) ||
            refuse no_assignees "the open parent #$P has no confirmed assignee block: a person adds it, or drops the candidate."
        login=$(printf '%s\n' "$table" | parent_login) ||
            refuse no_assignees "the assignee block of #$P has no parent line"
        find_prepare_script
        settings_pass "$P" "$login" high complex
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

    check_assignees
    login=$(printf '%s\n' "$ASSIGN_TABLE" | parent_login) ||
        refuse no_assignees "the assignee table has no parent line"
    check_repo_has
    find_prepare_script
    create_parent
    settings_pass "$P" "$login" high complex
    readback_parent "$P" "$X"
    printf 'PARENT %s X=%s state=new\n' "$P" "$X"
    [ "$UNSETS" -eq 0 ] || exit 1
    return 0
}

# ---------------------------------------------------------------------------
# rows
# ---------------------------------------------------------------------------

ROW_TYPE='Test'
ROW_CAP=49
ROWS_JSON='[]'  # the expanded rows: one object per issue to file
ROW_TEMPLATE="" # the text of templates/test-body.md
TABLE=""        # the lines '<row> <login|->' of the parent's assignee block
PROMO_PR=""     # the number of the promotion pull request, or 'none found'
SUBS='[]'       # the sub-issues of the parent written by the running login
ROW=""          # the JSON object of the row being handled
BODY=""         # the filled body of the row being handled (build_body)
MISSING_ROWS="" # row ids with no line in the assignee block
STEP_TEXT=""    # the text of the step file last read by load_steps
declare -A STEP_CACHE=()
declare -a ROW_NUM=()
# the row being built (set by expand_rows, read by append_row)
R_ID="" R_KEY="" R_CHECK="" R_STEPS="" R_COVERS="" R_PATHS="" R_SAFETY="" R_CX="" R_PRIO=""
R_RUNNER="" R_TIERS="" R_TESTS="" R_ENTRIES="" R_HUMAN=0

# neutral <text>: the text on one line, without control characters, and without anything that
# could be read as a body slot or as a marker line when it is put into a body.
neutral() {
    local t
    t=$(printf '%s' "$1" | tr -d '\000-\037\177')
    # one pass leaves a slot behind in '{{{X}}' ('{ {{X}}'), so each is repeated until it is gone
    while [[ "$t" == *'{{'* ]]; do t=${t//'{{'/'{ {'}; done
    while [[ "$t" == *'<!--'* ]]; do t=${t//'<!--'/'<! --'}; done
    while [[ "$t" == *'-->'* ]]; do t=${t//'-->'/'-- >'}; done
    printf '%s' "$t"
}

# rv <field>: a field of the current row.
rv() {
    jq -r --arg f "$1" '.[$f]' <<<"$ROW"
}

# load_steps <file>: STEP_TEXT = the step file as committed at X (one read per file).
load_steps() {
    local file=$1
    [[ "$file" =~ ^docs/testing/release/[A-Za-z0-9._-]+\.md$ ]] ||
        refuse bad_catalogue "a catalogue row names the step file '$(clip "$file")', which is not a file of docs/testing/release/; nothing was created"
    if [ -z "${STEP_CACHE[$file]+x}" ]; then
        STEP_CACHE[$file]=$(git show "$X:$file" 2>/dev/null </dev/null) ||
            refuse no_steps "cannot read $file at $X (git show failed: fetch the commit, or the step file is missing); nothing was created"
    fi
    STEP_TEXT=${STEP_CACHE[$file]}
}

# step_entries <ab|c|row> <id>: stdin = a step file. Prints '<heading>TAB<first expected line>'
# for each '#### ' entry of the tiers A and B (ab), of the tier C (c), or for the one entry
# '#### row: <id>' (row). Headings inside a fenced block are not headings. The mode and the id
# are constants of the script and a catalogue id (letters and digits): no step text reaches
# the program.
step_entries() {
    awk -v mode="$1" -v id="$2" '
        function flush() { if (have) { print title "\t" ex; have = 0 } }
        { line = $0; sub(/\r$/, "", line) }
        line ~ /^```/ { fence = !fence; next }
        !fence && line ~ /^# / { flush(); sec = ""; next }
        !fence && line ~ /^## / { flush(); sec = ""; next }
        !fence && line ~ /^### / {
            flush(); sec = ""
            if (line ~ /^### Tier [AB]([^A-Za-z0-9]|$)/) sec = "ab"
            else if (line ~ /^### Tier C([^A-Za-z0-9]|$)/) sec = "c"
            next
        }
        !fence && line ~ /^#### / {
            flush(); t = substr(line, 6); sub(/[ \t]+$/, "", t)
            if ((mode == "row" && t == "row: " id) || (mode != "row" && sec == mode)) {
                have = 1; title = t; ex = ""; inex = 0
            }
            next
        }
        have && line ~ /^\*\*Expected result:\*\*/ {
            rest = line; sub(/^\*\*Expected result:\*\*[ ]*/, "", rest)
            if (rest != "") { if (ex == "") ex = rest } else inex = 1
            next
        }
        have && inex && ex == "" && line !~ /^[ \t]*$/ { ex = line; inex = 0 }
        END { flush() }'
}

# criteria_text: stdin = the lines of step_entries; prints one checkbox per step with its
# expected result, in the form the Acceptance Criteria heading of the issue skill reads.
criteria_text() {
    local title ex out="" t e
    while IFS=$'\t' read -r title ex; do
        [ -n "$title" ] || continue
        t=$(neutral "$title")
        t=${t:0:200}
        if [ -n "$ex" ]; then
            e=$(neutral "$ex")
            out+="- [ ] $t. Expected result: ${e:0:300}"$'\n'
        else
            out+="- [ ] $t"$'\n'
        fi
    done
    printf '%s' "${out%$'\n'}"
}

# lookup_login <id> <key>: the login of the row's own line of the block, else of the line of
# <key> (the group of a GnnC row); returns 1 when neither line exists.
lookup_login() {
    local k v own="" grp=""
    while read -r k v; do
        [ "$k" != "$1" ] || own=$v
        [ "$k" != "$2" ] || grp=$v
    done <<<"$TABLE"
    if [ -n "$own" ]; then
        printf '%s\n' "$own"
    elif [ -n "$grp" ]; then
        printf '%s\n' "$grp"
    else
        return 1
    fi
}

# append_row: adds the row held by the R_ variables to ROWS_JSON.
append_row() {
    local login crit
    if ! login=$(lookup_login "$R_ID" "$R_KEY"); then
        login="-"
        [ "$R_HUMAN" = 1 ] || MISSING_ROWS="$MISSING_ROWS $R_ID"
    fi
    crit=$(criteria_text <<<"$R_ENTRIES")
    [ -n "$crit" ] || crit="- [ ] The step file has no step of this tier for the row: say so in the RESULT note."
    ROWS_JSON=$(jq -c --arg id "$R_ID" --arg check "$R_CHECK" --arg steps "$R_STEPS" \
        --arg covers "$R_COVERS" --arg paths "$R_PATHS" --arg safety "$R_SAFETY" \
        --arg cx "$R_CX" --arg prio "$R_PRIO" --arg runner "$R_RUNNER" --arg tiers "$R_TIERS" \
        --arg tests "$R_TESTS" --arg crit "$crit" --arg login "$login" --arg human "$R_HUMAN" \
        '. + [{id: $id, check: $check, steps: $steps, covers: $covers, paths: $paths,
               safety: $safety, complexity: $cx, priority: $prio, runner: $runner, tiers: $tiers,
               tests: $tests, criteria: $crit, login: $login, human: $human}]' \
        <<<"$ROWS_JSON") || refuse gh_failed "jq failed while expanding the catalogue"
}

# expand_rows: ROWS_JSON = the rows to file (D5.3): Gnn, GnnC when the step file at X holds a
# Tier C entry, and the cross-cutting rows as they are. Reads only git and the catalogue.
expand_rows() {
    local cat humans id name covers steps paths safety cx ab c e us=$'\037'
    cat=$(catalogue_rows) || {
        printf '%s\n' "$cat"
        exit 1
    }
    humans=$(human_rows "$cat")
    while IFS=$us read -r id name covers steps paths safety cx; do
        [[ "$safety" =~ ^(yes|no)$ ]] && [[ "$cx" =~ ^(Simple|Medium|Complex)$ ]] ||
            refuse bad_catalogue "the catalogue row $id has no valid safety (yes or no) or complexity (Simple, Medium or Complex); nothing was created"
        load_steps "$steps"
        R_HUMAN=0
        ! jq -e --arg id "$id" 'index($id) != null' <<<"$humans" >/dev/null 2>&1 || R_HUMAN=1
        R_KEY=$id R_STEPS=$steps R_SAFETY=$safety
        R_COVERS=$(neutral "${covers:-$name}")
        R_PATHS=$(neutral "${paths:-none}")
        R_PRIO=high
        [ "$safety" != yes ] || R_PRIO=urgent
        R_CX=${cx,,}
        [ "$R_HUMAN" = 0 ] || R_CX=complex
        if [[ "$id" =~ ^G[0-9][0-9]$ ]]; then
            ab=$(step_entries ab "" <<<"$STEP_TEXT")
            c=$(step_entries c "" <<<"$STEP_TEXT")
            R_ID=$id R_CHECK=$(neutral "$name") R_RUNNER=agent R_ENTRIES=$ab
            R_TIERS="Tier A and Tier B steps, run by an agent"
            R_TESTS="the Tier A and Tier B steps of \`$steps\`, in order, one shell per tier; a pytest folder a step names as covered by C1 is not rerun"
            [ "$R_HUMAN" = 0 ] || R_RUNNER=human
            append_row
            if [ -n "$c" ]; then
                R_ID="${id}C" R_CHECK=$(neutral "$name (Tier C, live session)") R_RUNNER=live R_ENTRIES=$c
                R_TIERS="Tier C steps, run in a live Claude Code session"
                R_TESTS="the Tier C steps of \`$steps\`, typed into a live session of the installed candidate"
                R_CX=complex
                [ "$R_HUMAN" = 0 ] || R_RUNNER=human
                append_row
            fi
        else
            e=$(step_entries row "$id" <<<"$STEP_TEXT")
            [ -n "$e" ] || refuse no_steps "$steps has no entry '#### row: $id' at $X; nothing was created"
            R_ID=$id R_CHECK=$(neutral "$name") R_RUNNER=agent R_ENTRIES=$e
            R_TIERS="the entry \`row: $id\`, run by an agent"
            R_TESTS="the entry \`row: $id\` of \`$steps\`"
            append_row
        fi
    done < <(jq -r '.[] | [.id, .name, .covers, .steps, .paths, .safety, .complexity] | join("\u001f")' <<<"$cat")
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

# read_subs: SUBS = the sub-issues of the parent that the running login wrote, as
# [{number, body}]. A failed read refuses before anything more is written.
read_subs() {
    local out
    out=$(gh api "repos/$R/issues/$P/sub_issues" --paginate </dev/null 2>"$WORK/gh.err") ||
        refuse gh_failed "gh api repos/$R/issues/$P/sub_issues failed: $(clip "$(head -n 1 "$WORK/gh.err")"); run rows again after checking which rows exist under #$P"
    SUBS=$(jq -s -c --arg me "$ME" '
        [ .[] | if type == "array" then .[] else empty end
          | select(type == "object" and ((.number | type) == "number") and ((.user.login // "") == $me))
          | {number: .number, body: ((.body // "") | if type == "string" then . else "" end)} ]' \
        <<<"$out" 2>/dev/null) ||
        refuse gh_failed "the sub-issue list of #$P is not JSON; run rows again after checking which rows exist"
}

# found_number <id>: the lowest number of a sub-issue whose body holds the row marker line.
found_number() {
    jq -r --arg m "<!-- sc:release-testing row=$1 parent=$P -->" \
        '[.[] | select(.body | split("\n") | any(rtrimstr("\r") == $m)) | .number] | min // empty' <<<"$SUBS"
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
    local n i id num login CANDP XP lc total created=0 existing=0 orphans=0 before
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
    TABLE=$(jq -r '.body // ""' <<<"$CANDP" | read_assignee_block) ||
        refuse no_assignees "the candidate parent #$P has no confirmed assignee block: a person adds it, or drops the candidate; nothing was created."

    # Everything that can refuse is done before the first create.
    read_row_template
    expand_rows
    total=$(jq 'length' <<<"$ROWS_JSON")
    [ "$total" -gt 0 ] || refuse bad_catalogue "the catalogue has no rows; nothing was created"
    [ "$total" -le "$ROW_CAP" ] ||
        refuse too_many_rows "the catalogue expands to $total rows and a parent holds at most $ROW_CAP; nothing was created"
    [ -z "$MISSING_ROWS" ] ||
        refuse no_assignees "the assignee block of #$P has no line for:$MISSING_ROWS; a person adds the lines (a - for nobody), nothing was created."
    check_repo_has "$ROW_TYPE"
    find_prepare_script
    find_promotion_pr
    read_subs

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
        login=$(rv login)
        settings_pass "$num" "$login" "$(rv priority)" "$(rv complexity)"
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
        usage_error "a subcommand is needed (propose, open, rows)"
    fi
    SUBCMD=$1
    shift
    case "$SUBCMD" in
        propose) cmd_propose "$@" ;;
        open) cmd_open "$@" ;;
        rows) cmd_rows "$@" ;;
        *) usage_error "unknown subcommand: $SUBCMD" ;;
    esac
}

# Run only when executed; a test or a later script may source this file for the block helpers.
if [ "${BASH_SOURCE[0]}" = "$0" ]; then
    dispatch "$@"
fi
