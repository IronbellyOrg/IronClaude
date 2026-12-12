#!/bin/bash
# file-tests.sh: the parent issue and one issue per test of a release candidate.
#
# Usage   : file-tests.sh propose --commit <X> --development <role value> --staging <role value>
#                                 --release <role value> [--team <file>]
#           (later subcommands, one cmd_<name> function each: open, rows)
# Roles   : the three role arguments have no default and no file path; a missing one is a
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

BLOCK_OPEN='<!-- sc:release-testing assignees confirmed'
BLOCK_CLOSE='-->'
BLOCK_LINE_RE='^(parent|[A-Z][A-Za-z0-9]*) ([A-Za-z0-9][A-Za-z0-9-]*|-)$'

# ---------------------------------------------------------------------------
# Shared helpers (copied from promote.sh)
# ---------------------------------------------------------------------------

usage_error() {
    printf 'file-tests.sh: %s\n' "$1" >&2
    printf '%s\n' \
        'usage: file-tests.sh propose --commit <X> --development <role value> --staging <role value> --release <role value> [--team <file>]' >&2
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
            --development | --staging | --release | --commit | --team) ;;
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
            team)
                [[ "$value" != -* ]] || usage_error "--team needs a file path"
                [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--team holds a control character"
                ;;
        esac
        case "$name" in
            development) DEV=$value ;;
            staging) STG=$value ;;
            release) REL=$value ;;
            commit) COMMIT=$value ;;
            team) TEAM_ARG=$value ;;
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
    lines=$(tr -d '\r' | awk -v first="$BLOCK_OPEN" -v last="$BLOCK_CLOSE" '
        !inb && $0 == first { inb = 1; next }
        inb && $0 == last { done = 1; exit }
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
# {id, name, covers, steps, paths}. The catalogue sits next to this script's folder.
catalogue_rows() {
    local cat="$SELF_DIR/../templates/catalogue.md"
    [ -f "$cat" ] || refuse gh_failed "cannot find the catalogue next to the scripts folder ($cat)"
    jq -R -n '
        [ inputs | select(test("^\\| [A-Z][0-9A-Za-z]* \\|"))
          | split("|")[1:-1] | map(sub("^ +"; "") | sub(" +$"; ""))
          | {id: .[0], name: .[1], covers: .[2], steps: .[3], paths: .[4]} ]' <"$cat"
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

# print_collaborators: COLLAB <login> for each collaborator with push permission.
print_collaborators() {
    local out
    out=$(gh api "repos/$R/collaborators" --paginate </dev/null 2>&1) ||
        refuse gh_failed "gh api repos/$R/collaborators failed: ${out:-no message}"
    # the login test is in jq (\A and \z): a login with a newline in it is skipped, never split
    jq -r '.[]? | select((.permissions.push == true or .permissions.admin == true)
                         and (.login | type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z")))
                | "COLLAB " + .login' <<<"$out" 2>/dev/null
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
# Dispatcher: one function per subcommand.
# ---------------------------------------------------------------------------

dispatch() {
    if [ $# -eq 0 ]; then
        usage_error "a subcommand is needed (propose)"
    fi
    SUBCMD=$1
    shift
    case "$SUBCMD" in
        propose) cmd_propose "$@" ;;
        *) usage_error "unknown subcommand: $SUBCMD" ;;
    esac
}

# Run only when executed; a test or a later script may source this file for the block helpers.
if [ "${BASH_SOURCE[0]}" = "$0" ]; then
    dispatch "$@"
fi
