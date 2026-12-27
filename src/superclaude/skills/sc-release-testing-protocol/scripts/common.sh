# common.sh: the helpers that more than one script of this skill uses. It is sourced and never
# run. Each script sets SELF_DIR (its own folder) and sources
# this file from there, so the files sit side by side and no script needs another script.
#
# What a script does before it uses a helper of this file:
#   SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
#   . "$SELF_DIR/common.sh"
#   USAGE_LINES=( 'usage: <script> ...' ... )      the lines usage_error prints (an array)
# parse_flags takes the union of the flags of the scripts; the caller names the ones its
# subcommand allows. need_set knows the same names. A function of this file is defined here and
# in no script; the dispatch and cmd_* functions belong to their script.
#
# Tokens refused here: no_origin upstream_origin (origin_repo), gh_failed (the reads below),
#   bad_catalogue no_steps (the row expansion), mode_conflict bad_catalogue (select_rows).
# upstream_origin: origin is the public upstream project. The skill never reads or writes there,
#   so origin_repo refuses it as the release prep script does (lower-cased owner and repo).
# Reuse: record.sh uses clip, make_work, catalogue_rows, find_candidates, read_subs,
#   found_number and expand_rows (with the helpers and the state expand_rows needs) from here,
#   and file-tests.sh and record.sh both use tests_mode and select_rows (the fast selection).
# Site    : works only in a checkout of the IronbellyOrg/IronClaude repository and on its Coder site.

# ---------------------------------------------------------------------------
# State
# ---------------------------------------------------------------------------

# Set by parse_flags (read by need_set).
SUBCMD=""
DEV=""
STG=""
REL=""
BASELINE_ARG=""
COMMIT=""
PARENT_ARG=""
PR=""
ROW_ARG=""
FILE_ARG=""
DECISION=""
FOLLOW_ARG=""
REPO_ARG=""
HEAD_ARG=""
CODER_REPO_ARG=""
CODER_WORKFLOW_ARG=""
CODER_REF_ARG=""
TESTS_ARG=""    # --tests fast|full
NO_REPEAT=""    # a script sets 1 to make parse_flags refuse a flag given twice (default: last value wins)
SEEN_FLAGS=""   # the flag names parse_flags has seen in the current call
USAGE_LINES=()

# Set by origin_repo, find_candidates, make_work and read_subs.
R=""
X=""
ME=""
P=""
WORK=""     # private temporary folder (removed on exit)
CAND=""     # JSON array of the open candidate parents of the running login
SUBS='[]'   # the sub-issues of the parent written by the running login

# The test mode of the parent (set by tests_mode, read by select_rows). A parent whose body has
# the mode line is fast: only the catalogue rows whose safety is yes are filed and counted.
TESTS_MODE=full
MODE_LINE='<!-- sc:release-testing tests=fast -->'

# The owner and repo of the public upstream project, lower case.
UPSTREAM='superclaude-org/superclaude_framework'

# The row expansion (expand_rows and what it calls).
ROWS_JSON='[]'  # the expanded rows: one object per issue to file
STEP_TEXT=""    # the text of the step file last read by load_steps
declare -A STEP_CACHE=()
# the row being built (set by expand_rows, read by append_row)
R_ID="" R_CHECK="" R_STEPS="" R_COVERS="" R_PATHS="" R_SAFETY="" R_CX="" R_PRIO=""
R_RUNNER="" R_TIERS="" R_TESTS="" R_ENTRIES="" R_HUMAN=0

# ---------------------------------------------------------------------------
# Usage, refusals and the flags
# ---------------------------------------------------------------------------

# usage_error <text>: the text and the usage lines of the calling script on stderr, exit 2.
usage_error() {
    printf '%s: %s\n' "${0##*/}" "$1" >&2
    printf '%s\n' "${USAGE_LINES[@]}" >&2
    exit 2
}

# refuse <token> <text>: the one REFUSE line on stdout, exit 1.
refuse() {
    printf 'REFUSE %s: %s\n' "$1" "$2"
    exit 1
}

# parse_flags <allowed names, space separated> <args...>
# Fills the flag variables of the State block. Every value is checked here so no later git or gh
# call can see an option-shaped or odd-looking value.
parse_flags() {
    local allowed=" $1 " name value
    shift
    SEEN_FLAGS=" "
    while [ $# -gt 0 ]; do
        case "$1" in
            --development | --staging | --release | --baseline | --commit | --parent | --pr | --row | --file | --decision | --repo | --head | --follow-up | --coder-repo | --coder-workflow | --coder-ref | --tests) ;;
            *) usage_error "unknown argument: $1" ;;
        esac
        name=${1#--}
        case "$allowed" in
            *" $name "*) ;;
            *) usage_error "$1 is not an option of $SUBCMD" ;;
        esac
        if [ "$NO_REPEAT" = 1 ]; then
            case "$SEEN_FLAGS" in
                *" $name "*) usage_error "$1 is given twice" ;;
            esac
            SEEN_FLAGS="$SEEN_FLAGS$name "
        fi
        [ $# -ge 2 ] || usage_error "$1 needs a value"
        value=$2
        [ -n "$value" ] || usage_error "$1 needs a value"
        case "$name" in
            development | staging | release | baseline | coder-ref)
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
            pr)
                [[ "$value" =~ ^[0-9]+$ ]] || usage_error "--pr needs a pull request number"
                ;;
            decision)
                [[ "$value" == GO || "$value" == NO-GO ]] || usage_error "--decision needs GO or NO-GO"
                ;;
            repo)
                [[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || usage_error "--repo needs owner/repo"
                ;;
            coder-repo)
                [[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ && "$value" != -* ]] || usage_error "--coder-repo needs owner/repo"
                [ "${value,,}" != "$UPSTREAM" ] ||
                    usage_error "--coder-repo is the public upstream project ($UPSTREAM); this skill never reads or writes there"
                ;;
            coder-workflow)
                [[ "$value" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*\.ya?ml$ ]] ||
                    usage_error "--coder-workflow needs a workflow file name (ending .yml or .yaml)"
                ;;
            head)
                [[ "$value" =~ ^[0-9a-f]{40}$ ]] || usage_error "--head needs a 40-digit lowercase hex commit sha"
                ;;
            tests)
                [[ "$value" == fast || "$value" == full ]] || usage_error "--tests needs fast or full"
                ;;
        esac
        case "$name" in
            development) DEV=$value ;;
            staging) STG=$value ;;
            release) REL=$value ;;
            baseline) BASELINE_ARG=$value ;;
            commit) COMMIT=$value ;;
            parent) PARENT_ARG=$value ;;
            pr) PR=$value ;;
            row) ROW_ARG=$value ;;
            file) FILE_ARG=$value ;;
            decision) DECISION=$value ;;
            repo) REPO_ARG=$value ;;
            head) HEAD_ARG=$value ;;
            follow-up) FOLLOW_ARG=$value ;;
            coder-repo) CODER_REPO_ARG=$value ;;
            coder-workflow) CODER_WORKFLOW_ARG=$value ;;
            coder-ref) CODER_REF_ARG=$value ;;
            tests) TESTS_ARG=$value ;;
        esac
        shift 2
    done
}

# need_set <names...>: usage error when one of the named options was not given.
need_set() {
    local n v
    for n in "$@"; do
        case "$n" in
            development) v=$DEV ;;
            staging) v=$STG ;;
            release) v=$REL ;;
            commit) v=$COMMIT ;;
            parent) v=$PARENT_ARG ;;
            pr) v=$PR ;;
            coder-repo) v=$CODER_REPO_ARG ;;
            coder-workflow) v=$CODER_WORKFLOW_ARG ;;
            coder-ref) v=$CODER_REF_ARG ;;
            *) v="" ;;
        esac
        [ -n "$v" ] || usage_error "missing --$n"
    done
}

# origin_repo: R = owner/repo, read from the URL of origin.
origin_repo() {
    local url
    url=$(git remote get-url origin 2>/dev/null </dev/null) || refuse no_origin "this checkout has no remote named origin"
    url=${url%.git}
    url=${url#git@github.com:}
    url=${url#https://github.com/}
    url=${url#ssh://git@github.com/}
    [[ "$url" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] ||
        refuse no_origin "cannot read a GitHub owner/repo from the URL of origin"
    [ "${url,,}" != "$UPSTREAM" ] ||
        refuse upstream_origin "origin is the public upstream project ($UPSTREAM); this skill never reads or writes there. Point origin at your own fork, then run again."
    R=$url
}

# clip <text>: the text without control characters, at most 200 characters (for text of gh and
# of the helper that is printed in a line of ours: it can never forge a line).
clip() {
    printf '%s' "$1" | tr -d '\000-\037\177' | cut -c1-200
}

# prep_at <commit> <release_prep.py arguments...>: the last line that scripts/release_prep.py
# prints as <commit> holds it, run in a private detached checkout of that commit that is removed
# again, never the working tree's copy (a later commit of the checkout must not run with this
# operator's environment). GH_TOKEN and GITHUB_TOKEN are withheld unless PREP_WITH_GH=1 (check --at
# reads git only; propose and check --pr call gh). Prints nothing when the checkout cannot be made.
prep_at() {
    local commit=$1 tmp line=""
    local -a envp=(env -u GH_TOKEN -u GITHUB_TOKEN)
    shift
    [ "${PREP_WITH_GH:-}" != 1 ] || envp=(env)
    tmp=$(mktemp -d "${TMPDIR:-/tmp}/release-prep.XXXXXXXX" </dev/null 2>/dev/null) || return 0
    if git worktree add --detach "$tmp/checkout" "$commit" </dev/null >/dev/null 2>&1; then
        line=$(cd "$tmp/checkout" && "${envp[@]}" uv run --no-project python scripts/release_prep.py "$@" </dev/null 2>/dev/null | tail -n 1)
        # never forced: the check writes nothing, and a checkout that stays is named (stderr only)
        git worktree remove "$tmp/checkout" </dev/null >/dev/null 2>&1 || printf 'warning: the prep checkout %s stays; remove it with git worktree remove\n' "$tmp/checkout" >&2
    fi
    rmdir "$tmp" 2>/dev/null
    printf '%s\n' "$line"
}

make_work() {
    WORK=$(mktemp -d "${TMPDIR:-/tmp}/release-testing-open.XXXXXXXX" 2>/dev/null) ||
        refuse gh_failed "cannot make a temporary folder"
    trap 'rm -rf -- "$WORK"' EXIT
}

# ---------------------------------------------------------------------------
# The catalogue, the candidate parent and its rows
# ---------------------------------------------------------------------------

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

# find_candidates: CAND = the open candidate parents of the running login (D4.2): the title
# starts with '[RELEASE TEST] candidate ', the body holds the candidate marker and the author
# is the login that gh api user prints. A stranger's lookalike issue is never in CAND.
find_candidates() {
    local list
    ME=$(gh api user -q .login </dev/null 2>/dev/null) || refuse gh_failed "gh api user failed"
    [[ "$ME" =~ ^[A-Za-z0-9][A-Za-z0-9-]*$ ]] || refuse gh_failed "gh api user printed no login"
    # GitHub filters by author. Not --search: its index lags, and a missed parent is filed twice.
    list=$(gh issue list --repo "$R" --state open --author "$ME" --limit 10000 --json number,title,body,author </dev/null 2>"$WORK/gh.err") ||
        refuse gh_failed "gh issue list failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
    # A full list may have cut off a candidate parent, so stop loudly instead of reporting
    # "no candidate" (open would file a second).
    if jq -e 'type == "array" and length >= 10000' <<<"$list" >/dev/null 2>&1; then
        refuse gh_failed "gh issue list returned 10000 open issues (the limit): a candidate parent may be missing"
    fi
    CAND=$(jq -c --arg me "$ME" '
        [ .[] | select((.author.login // "") == $me
                       and ((.number | type) == "number")
                       and (.title | startswith("[RELEASE TEST] candidate "))
                       and ((.body // "") | test("<!-- sc:release-testing candidate X=[0-9a-f]{40} -->"))) ]' \
        <<<"$list" 2>/dev/null) || refuse gh_failed "gh issue list printed no JSON array"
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

# append_row: adds the row held by the R_ variables to ROWS_JSON.
append_row() {
    local crit
    crit=$(criteria_text <<<"$R_ENTRIES")
    [ -n "$crit" ] || crit="- [ ] The step file has no step of this tier for the row: say so in the RESULT note."
    # The criteria text grows with the steps of the row, more than one command-line argument
    # can carry (131072 bytes on Linux), so jq reads it from a file (no newline added).
    ROWS_JSON=$(jq -c --arg id "$R_ID" --arg check "$R_CHECK" --arg steps "$R_STEPS" \
        --arg covers "$R_COVERS" --arg paths "$R_PATHS" --arg safety "$R_SAFETY" \
        --arg cx "$R_CX" --arg prio "$R_PRIO" --arg runner "$R_RUNNER" --arg tiers "$R_TIERS" \
        --arg tests "$R_TESTS" --rawfile crit <(printf '%s' "$crit") --arg human "$R_HUMAN" \
        '. + [{id: $id, check: $check, steps: $steps, covers: $covers, paths: $paths,
               safety: $safety, complexity: $cx, priority: $prio, runner: $runner, tiers: $tiers,
               tests: $tests, criteria: $crit, human: $human}]' \
        <<<"$ROWS_JSON") || refuse gh_failed "jq failed while expanding the catalogue"
}

# expand_rows: ROWS_JSON = the rows to file (D5.3): one row per group, all its tiers, and the
# cross-cutting rows as they are. Reads only git and the catalogue.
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
        R_STEPS=$steps R_SAFETY=$safety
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
            if [ -n "$c" ]; then
                R_RUNNER=live R_ENTRIES=${ab:+$ab$'\n'}$c
                R_TIERS="Tier A and Tier B steps by the runner, Tier C steps in live sessions on the Coder test workspace"
                R_TESTS+="; then the Tier C steps, typed into live sessions on the Coder test workspace"
            fi
            [ "$R_HUMAN" = 0 ] || R_RUNNER=human
            append_row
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

# tests_mode <parent issue JSON>: TESTS_MODE = fast when a line of the parent body is exactly the
# mode line (a trailing carriage return ignored), else full. A parent with no mode line is full.
tests_mode() {
    TESTS_MODE=full
    if jq -e --arg m "$MODE_LINE" '(.body // "") | split("\n") | any(rtrimstr("\r") == $m)' \
        <<<"$1" >/dev/null 2>&1; then
        TESTS_MODE=fast
    fi
}

# select_rows: run after expand_rows and read_subs. Full mode changes nothing. Fast mode keeps in
# ROWS_JSON only the rows whose safety is yes. Before that it
# refuses mode_conflict when a sub-issue of the running login under the parent carries the row
# marker of an expanded row whose safety is not yes: a fast parent never files one, so its mode
# line was edited after filing or an older copy filed it. It refuses bad_catalogue when no row is
# left, so no verdict is ever computed over zero rows. Reads only; nothing is written.
select_rows() {
    local stray
    [ "$TESTS_MODE" = fast ] || return 0
    # SUBS can be larger than one command-line argument can carry, so jq reads it from a file.
    printf '%s' "$SUBS" >"$WORK/select-subs.json"
    stray=$(jq -r --slurpfile subs "$WORK/select-subs.json" --arg p "$P" '
        [ .[] | select(.safety != "yes") | .id ] as $out
        | [ $subs[0][] | .body | split("\n")[] | rtrimstr("\r")
            | capture("^<!-- sc:release-testing row=(?<id>[A-Z][0-9A-Za-z]*) parent=(?<pp>[0-9]+) -->$")?
            | select(.pp == $p) | .id | select(. as $i | $out | index($i) != null) ]
        | unique | join(" ")' <<<"$ROWS_JSON") ||
        refuse gh_failed "jq failed while checking the filed rows of #$P"
    [ -z "$stray" ] ||
        refuse mode_conflict "the fast parent #$P holds issues for rows outside the safety rows ($stray): its mode line was changed after filing or an older copy filed them; drop the candidate or detach those issues; nothing was written"
    ROWS_JSON=$(jq -c '[ .[] | select(.safety == "yes") ]' <<<"$ROWS_JSON") ||
        refuse gh_failed "jq failed while selecting the safety rows"
    [ "$(jq 'length' <<<"$ROWS_JSON")" -gt 0 ] ||
        refuse bad_catalogue "the catalogue has no safety rows, so a fast run has nothing to file or count; nothing was created"
}
