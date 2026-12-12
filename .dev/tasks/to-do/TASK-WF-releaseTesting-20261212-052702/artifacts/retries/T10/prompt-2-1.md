b0675133d108e1e97aa3c6c40415f5cea9f64469
Review one task for spec compliance.

Task brief: ## Task 10: Create file-tests.sh with the propose subcommand

Depends on: Task 4, Task 7

Covers D4.6 and D12 item 16. Create `scripts/file-tests.sh` in the skill folder with `propose --commit X --development <role value> --staging <role value> --release <role value> [--team F]`, read-only. It first looks for the open candidate parent with the lookup of D4.2 (title `[RELEASE TEST] candidate ...`, the candidate marker in the body and an author equal to `gh api user -q .login`) and, when that parent's body holds the confirmed assignee block, prints `ASSIGNEES confirmed P=<n>` and stops with no check; otherwise it runs `promote.sh check` and, after a pass, reads the team file (default `~/.config/superclaude/iteration-plan.json`, or a pointer file `{"schema":"iteration-plan-pointer/1","config_path":...}` followed one level) with `jq`, printing `TEAM ok <path>`, `TEAM missing <path>` or `TEAM invalid <reason>` and one `ASSIGN <row> <login|none> <reason>` line per catalogue row by the rule of D4.6 (area owner by whole-word title match, mapped through `people[].id` to `login`; else a capability match; only `status: active` and `access.<repo key>: write`; fewest proposals divided by `share`; the parent proposed to the `approver`; a `human` row never proposed; both rows of one group get the same person). With the file missing or invalid it prints `COLLAB <login>` for each collaborator with push permission from `gh api repos/<R>/collaborators --paginate`. Add `tests/skills/test_release_testing_file_tests.py` with team-file fixtures (the design names the file `test_release_testing_propose.py`; the plan keeps one file for the three subcommands).

Acceptance criteria:
- Tests cover an area owner matched, a capability fallback, spread by share, a person with `access` read or status `leaving` never proposed, no match, a pointer file, a missing file, an invalid file, a `human` row never proposed.
- A test shows `propose` with an open parent holding the confirmed block prints `ASSIGNEES confirmed` and calls no check even when check would print `already_on_staging`, and another shows a stranger's lookalike issue is ignored.
- `propose` writes nothing (the fake `gh` records no write call).

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: b0675133d108e1e97aa3c6c40415f5cea9f64469
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
new file mode 100755
index 000000000..c03f21420
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -0,0 +1,451 @@
+#!/bin/bash
+# file-tests.sh: the parent issue and one issue per test of a release candidate.
+#
+# Usage   : file-tests.sh propose --commit <X> --development <role value> --staging <role value>
+#                                 --release <role value> [--team <file>]
+#           (later subcommands, one cmd_<name> function each: open, rows)
+# Roles   : the three role arguments have no default and no file path; a missing one is a
+#           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
+#           file); this script never reads it and types no branch name. The remote is the
+#           typed word origin; <R> (owner/repo) is read from the URL of origin.
+# Output  : propose prints, one stdout line each:
+#   ASSIGNEES confirmed P=<n>                 the open candidate parent already holds the
+#                                             confirmed assignee block: nothing else is done
+#   <the stdout of promote.sh check>          a refusal of check (exit 1) or CHECK_OK (then on)
+#   TEAM ok <path> | TEAM missing <path> | TEAM invalid <reason>
+#   ASSIGN parent <login|none> <reason>       then one ASSIGN line per catalogue row id
+#   ASSIGN <row> <login|none> <reason>        (a GnnC row has no line: it takes its group's)
+#   COLLAB <login>                            only when the team file is missing or invalid:
+#                                             each collaborator with push permission
+#   REFUSE <token>: <what to do>              exit 1
+#   usage text on stderr only                 exit 2
+# Tokens  : candidate_open (two open candidate parents), git_old gh_failed no_origin (generic),
+#           and whatever promote.sh check refuses.
+# Contract: propose is read-only. Its gh calls are 'gh api user', one 'gh issue list' and, for
+#           a missing team file, 'gh api repos/<R>/collaborators --paginate'; its git calls
+#           are 'git remote get-url origin', 'git show <X>:<step file>' and what promote.sh
+#           check does (a fetch of the remote-tracking copies). It reads no stdin.
+#
+# THE ASSIGNEE BLOCK (D4.6): the one text form that open (Task 11) writes into the parent
+# body and that rows (Task 12) and propose read back. It is the only copy of that form;
+# render_assignee_block and read_assignee_block below are its writer and its reader.
+#
+#   <!-- sc:release-testing assignees confirmed
+#   parent <login>
+#   G01 <login|->
+#   G02 -
+#   ...
+#   -->
+#
+#   - the first line is exactly the text above; the last line is exactly -->; the 'confirmed'
+#     word on the first line is the marker that makes propose print ASSIGNEES confirmed;
+#   - one line 'parent <login>' (the person the parent is assigned to, required; a '-' is not
+#     accepted there) and one line '<row> <login|->' per row id, '-' meaning unassigned (a
+#     human row, or nobody chosen); no 'parent' line and no row line appears twice;
+#   - <row> is a catalogue id (G01, C1, ...). A row id of the form GnnC (the Tier C row of
+#     group Gnn) takes the line of Gnn unless the block has a line for GnnC itself;
+#   - a block that is not closed, has no parent line, has a '-' or a second parent line, has
+#     a row line twice or holds another line shape is not confirmed. The block sits alone on
+#     its own lines in the parent body (the template slot {{ASSIGNEES}}); text around it is
+#     ignored. render_assignee_block refuses (returns 1, prints nothing) a table that
+#     read_assignee_block would not give back unchanged.
+#
+# Helpers shared with promote.sh (usage_error, refuse, origin_repo and a parse_flags with this
+# script's own flag list) are copied here, not sourced: the two scripts stay one file each.
+
+set -u -o pipefail
+
+SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
+SUBCMD=""
+DEV=""
+STG=""
+REL=""
+COMMIT=""
+TEAM_ARG=""
+R=""
+X=""
+ME=""
+TEAM_PATH=""
+TEAM_STATE=""
+TEAM_WHY=""
+CAND=""     # JSON array of the open candidate parents of the running login
+
+BLOCK_OPEN='<!-- sc:release-testing assignees confirmed'
+BLOCK_CLOSE='-->'
+BLOCK_LINE_RE='^(parent|[A-Z][A-Za-z0-9]*) ([A-Za-z0-9][A-Za-z0-9-]*|-)$'
+
+# ---------------------------------------------------------------------------
+# Shared helpers (copied from promote.sh)
+# ---------------------------------------------------------------------------
+
+usage_error() {
+    printf 'file-tests.sh: %s\n' "$1" >&2
+    printf '%s\n' \
+        'usage: file-tests.sh propose --commit <X> --development <role value> --staging <role value> --release <role value> [--team <file>]' >&2
+    exit 2
+}
+
+refuse() {
+    printf 'REFUSE %s: %s\n' "$1" "$2"
+    exit 1
+}
+
+# parse_flags <allowed names, space separated> <args...>: fills DEV STG REL COMMIT TEAM_ARG.
+parse_flags() {
+    local allowed=" $1 " name value
+    shift
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --development | --staging | --release | --commit | --team) ;;
+            *) usage_error "unknown argument: $1" ;;
+        esac
+        name=${1#--}
+        case "$allowed" in
+            *" $name "*) ;;
+            *) usage_error "$1 is not an option of $SUBCMD" ;;
+        esac
+        [ $# -ge 2 ] || usage_error "$1 needs a value"
+        value=$2
+        [ -n "$value" ] || usage_error "$1 needs a value"
+        case "$name" in
+            development | staging | release)
+                [[ "$value" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$value" != -* ]] && [[ "$value" != *..* ]] ||
+                    usage_error "the value of $1 is not a branch name"
+                ;;
+            commit)
+                [[ "$value" =~ ^[0-9a-fA-F]{7,40}$ ]] || usage_error "--commit needs a commit sha (7 to 40 hex digits)"
+                ;;
+            team)
+                [[ "$value" != -* ]] || usage_error "--team needs a file path"
+                [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--team holds a control character"
+                ;;
+        esac
+        case "$name" in
+            development) DEV=$value ;;
+            staging) STG=$value ;;
+            release) REL=$value ;;
+            commit) COMMIT=$value ;;
+            team) TEAM_ARG=$value ;;
+        esac
+        shift 2
+    done
+}
+
+need_set() {
+    local n v
+    for n in "$@"; do
+        case "$n" in
+            development) v=$DEV ;;
+            staging) v=$STG ;;
+            release) v=$REL ;;
+            commit) v=$COMMIT ;;
+            *) v="" ;;
+        esac
+        [ -n "$v" ] || usage_error "missing --$n"
+    done
+}
+
+origin_repo() {
+    local url
+    url=$(git remote get-url origin 2>/dev/null </dev/null) || refuse no_origin "this checkout has no remote named origin"
+    url=${url%.git}
+    url=${url#git@github.com:}
+    url=${url#https://github.com/}
+    url=${url#ssh://git@github.com/}
+    [[ "$url" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] ||
+        refuse no_origin "cannot read a GitHub owner/repo from the URL of origin"
+    R=$url
+}
+
+# ---------------------------------------------------------------------------
+# The assignee block (see the comment block at the top of the file)
+# ---------------------------------------------------------------------------
+
+# read_assignee_block: stdin = an issue body. Prints the lines '<row> <login|->' of the first
+# confirmed block (the 'parent' line first, in file order) and returns 0; returns 1, printing
+# nothing, when there is no confirmed, closed and well-formed block with a parent line.
+read_assignee_block() {
+    local lines line has_parent=0 seen=" "
+    lines=$(tr -d '\r' | awk -v first="$BLOCK_OPEN" -v last="$BLOCK_CLOSE" '
+        !inb && $0 == first { inb = 1; next }
+        inb && $0 == last { done = 1; exit }
+        inb { buf = buf $0 "\n" }
+        END { if (done) printf "%s", buf }') || return 1
+    [ -n "$lines" ] || return 1
+    while IFS= read -r line; do
+        [[ "$line" =~ $BLOCK_LINE_RE ]] || return 1
+        case "$line" in
+            "parent -") return 1 ;;
+            parent\ *) has_parent=1 ;;
+        esac
+        # no 'parent' line and no row appears twice
+        case "$seen" in *" ${line%% *} "*) return 1 ;; esac
+        seen="$seen${line%% *} "
+    done <<<"$lines"
+    [ "$has_parent" -eq 1 ] || return 1
+    printf '%s\n' "$lines"
+}
+
+# render_assignee_block <file of '<row> <login|->' lines, with the 'parent <login>' line>:
+# prints the block. Refuses (returns 1, prints nothing) a table that does not read back
+# identically through read_assignee_block (a '-->' line, 'parent -', a repeated line, a
+# malformed row, a login that fails the login rule).
+render_assignee_block() {
+    local body table back
+    table=$(tr -d '\r' <"$1") || return 1
+    body=$(printf '%s\n%s\n%s\n' "$BLOCK_OPEN" "$table" "$BLOCK_CLOSE") || return 1
+    back=$(printf '%s\n' "$body" | read_assignee_block) || return 1
+    [ "$back" = "$table" ] || return 1
+    printf '%s\n' "$body"
+}
+
+# ---------------------------------------------------------------------------
+# propose
+# ---------------------------------------------------------------------------
+
+# find_candidates: CAND = the open candidate parents of the running login (D4.2): the title
+# starts with '[RELEASE TEST] candidate ', the body holds the candidate marker and the author
+# is the login that gh api user prints. A stranger's lookalike issue is never in CAND.
+find_candidates() {
+    local list
+    ME=$(gh api user -q .login </dev/null 2>/dev/null) || refuse gh_failed "gh api user failed"
+    [[ "$ME" =~ ^[A-Za-z0-9][A-Za-z0-9-]*$ ]] || refuse gh_failed "gh api user printed no login"
+    list=$(gh issue list --repo "$R" --state open --limit 500 --json number,title,body,author </dev/null 2>&1) ||
+        refuse gh_failed "gh issue list failed: ${list:-no message}"
+    CAND=$(jq -c --arg me "$ME" '
+        [ .[] | select((.author.login // "") == $me
+                       and ((.number | type) == "number")
+                       and (.title | startswith("[RELEASE TEST] candidate "))
+                       and ((.body // "") | test("<!-- sc:release-testing candidate X=[0-9a-f]{40} -->"))) ]' \
+        <<<"$list" 2>/dev/null) || refuse gh_failed "gh issue list printed no JSON array"
+}
+
+# expand_home <path>: a leading ~/ becomes the home folder.
+expand_home() {
+    case "$1" in
+        "~/"*) printf '%s\n' "$HOME/${1#\~/}" ;;
+        *) printf '%s\n' "$1" ;;
+    esac
+}
+
+# resolve_team: TEAM_PATH, TEAM_STATE (ok, missing or invalid) and TEAM_WHY (the reason of
+# invalid). The default file may be a pointer, followed one level.
+resolve_team() {
+    local path hop schema target
+    path=$(expand_home "${TEAM_ARG:-$HOME/.config/superclaude/iteration-plan.json}")
+    for hop in 0 1; do
+        TEAM_PATH=$path
+        if [ ! -e "$path" ]; then
+            TEAM_STATE=missing
+            return 0
+        fi
+        TEAM_STATE=invalid
+        [ -f "$path" ] || { TEAM_WHY="not a regular file"; return 0; }
+        [ "$(wc -c <"$path" 2>/dev/null)" -le 65536 ] 2>/dev/null || { TEAM_WHY="larger than 64 KB"; return 0; }
+        jq -e 'type == "object"' "$path" >/dev/null 2>&1 || { TEAM_WHY="not a JSON object"; return 0; }
+        schema=$(jq -r '.schema | strings' "$path" 2>/dev/null)
+        if [ "$schema" = "iteration-plan-pointer/1" ]; then
+            [ "$hop" -eq 0 ] || { TEAM_WHY="a pointer file points at a pointer file"; return 0; }
+            jq -e 'keys == ["config_path","schema"] and (.config_path | type) == "string"' "$path" >/dev/null 2>&1 ||
+                { TEAM_WHY="a pointer file needs exactly the keys schema and config_path"; return 0; }
+            # any absolute or ~/ path (a space is fine) without a control character, which
+            # includes a newline: tested in jq, because $(...) would drop a trailing one
+            jq -e '.config_path | test("\\A(/|~/)") and (test("[[:cntrl:]]") | not)' "$path" >/dev/null 2>&1 ||
+                { TEAM_WHY="config_path is not an absolute path or a ~/ path"; return 0; }
+            target=$(jq -r '.config_path' "$path")
+            path=$(expand_home "$target")
+            continue
+        fi
+        TEAM_STATE=ok
+        return 0
+    done
+}
+
+# The repository entries of the team file for the repository $repo (a jq program piece).
+REPO_ENTRY_JQ='[.repositories[] | select(type == "object" and ((.repo | type) == "string") and (.repo | ascii_downcase) == ($repo | ascii_downcase))]'
+
+# validate_team: sets TEAM_STATE to invalid with TEAM_WHY, or leaves ok. Checks the shapes
+# and types propose reads later, and prints no text of the file (the reasons are fixed words).
+validate_team() {
+    local why
+    why=$(jq -r --arg repo "$R" '
+        def strs: type == "array" and all(.[]; type == "string");
+        if .schema != "iteration-plan/1" then "schema is not iteration-plan/1"
+        elif (.repositories | type) != "array" then "repositories is not a list"
+        elif (.people | type) != "array" then "people is not a list"
+        elif ((.areas // []) | type) != "array" then "areas is not a list"
+        elif ([.people[] | type == "object"] | all | not) then "a people entry is not an object"
+        elif ([.people[] | select(([.id, .login, .status | type == "string"] | all) | not)] | length) > 0
+            then "a people entry needs a text id, login and status"
+        elif ([.people[] | select((.capabilities // []) | strs | not)] | length) > 0
+            then "capabilities is not a list of text"
+        elif ([.people[] | select(.share != null and ((.share | type) != "number" or .share <= 0))] | length) > 0
+            then "share is not a positive number"
+        elif ([(.areas // [])[] | select(type != "object" or (.id | type) != "string" or (.title_words | strs | not))] | length) > 0
+            then "an area needs a text id and a list of title words"
+        elif ('"$REPO_ENTRY_JQ"' | length) == 0 then "no repository entry for " + $repo
+        elif ('"$REPO_ENTRY_JQ"'[0].key | type) != "string" then "the repository entry has no text key"
+        else "" end' "$TEAM_PATH" 2>/dev/null) || why="not readable as JSON"
+    if [ -n "$why" ]; then
+        TEAM_STATE=invalid
+        TEAM_WHY=$why
+    fi
+}
+
+# catalogue_rows: the rows of templates/catalogue.md as a JSON array of
+# {id, name, covers, steps, paths}. The catalogue sits next to this script's folder.
+catalogue_rows() {
+    local cat="$SELF_DIR/../templates/catalogue.md"
+    [ -f "$cat" ] || refuse gh_failed "cannot find the catalogue next to the scripts folder ($cat)"
+    jq -R -n '
+        [ inputs | select(test("^\\| [A-Z][0-9A-Za-z]* \\|"))
+          | split("|")[1:-1] | map(sub("^ +"; "") | sub(" +$"; ""))
+          | {id: .[0], name: .[1], covers: .[2], steps: .[3], paths: .[4]} ]' <"$cat"
+}
+
+# human_rows <rows json>: a JSON array of the ids of the human rows. Rule used at this stage
+# (D5.7: "human is the Runner of a row whose steps are all [PERSON]"): a group row whose step
+# file exists at X and whose every '#### ' step heading carries [PERSON], with at least one
+# step heading. The shared cross-cutting file never makes a row human (it holds many rows).
+human_rows() {
+    local rows=$1 id steps heads out=""
+    while IFS=$'\t' read -r id steps; do
+        [[ "$steps" =~ ^docs/testing/release/G[0-9][0-9]-[A-Za-z0-9._-]+\.md$ ]] || continue
+        heads=$(git show "$X:$steps" 2>/dev/null </dev/null | grep '^#### ') || continue
+        if [ -n "$heads" ] && ! grep -qv '\[PERSON\]' <<<"$heads"; then
+            out="$out\"$id\","
+        fi
+    done < <(jq -r '.[] | [.id, .steps] | @tsv' <<<"$rows")
+    printf '[%s]\n' "${out%,}"
+}
+
+# The proposal rule of D4.6, as one jq program. Inputs: the team file ($team), the rows,
+# the human row ids, the repository key. Prints one ASSIGN line per id, the parent first.
+PROPOSE_JQ='
+def esc: gsub("(?<c>[^a-zA-Z0-9 ])"; "\\" + .c);
+def hasword($text; $w): ($w | type) == "string" and ($w | length) > 0
+    and ($text | test("(^|[^a-zA-Z0-9])" + ($w | esc) + "([^a-zA-Z0-9]|$)"; "i"));
+def share: (.value.share | if type == "number" and . > 0 then . else 1 end);
+# No text of the team file is printed unless it passes one of these two (so none can hold a
+# newline: \A and \z match only the ends of the whole text, unlike ^ and $).
+def okname: type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z");
+def withtag($kind; $v): if ($v | type) == "string" and ($v | test("\\A[A-Za-z0-9._-]+\\z"))
+    then $kind + " " + $v else $kind end;
+$team[0] as $t
+| [ $t.people | to_entries[]
+    | select(.value.status == "active"
+             and (((.value.access? // {})[$key]?) == "write")
+             and (.value.login? | okname)) ] as $elig
+| ([ $elig[] | select(.value.role == "approver") ][0]) as $appr
+| (if $appr then "ASSIGN parent \($appr.value.login) approver"
+   else "ASSIGN parent none no active approver with write access" end),
+  ( reduce $rows[] as $r ({n: {}, out: []};
+      ($r.name + " " + $r.covers + " " + $r.paths) as $text
+      | if ($humans | index($r.id)) != null then
+          .out += ["ASSIGN \($r.id) none human row: a person step, name one"]
+        else
+          ([ $t.areas[]? | select(any(.title_words[]?; hasword($text; .))) ]) as $areas
+          | ([ $elig[] | select(.value.id as $i | any($areas[]; .owner == $i)) ]) as $a
+          | ([ $elig[] | select(any(.value.capabilities[]?; . as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .)))) ]) as $c
+          | (if ($a | length) > 0 then [$a, "area"] elif ($c | length) > 0 then [$c, "capability"] else [[], "none"] end) as [$cands, $how]
+          | if ($cands | length) == 0 then
+              .out += ["ASSIGN \($r.id) none no area owner or capability matches among active people with write access"]
+            else
+              (.n) as $n
+              | ($cands | sort_by([((($n[.key | tostring] // 0)) / share), .key]) | .[0]) as $pick
+              | (if $how == "area"
+                 then withtag("area"; [ $areas[] | select(.owner == $pick.value.id) ][0].id)
+                 else withtag("capability"; [ $pick.value.capabilities[]? | select(. as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .))) ][0])
+                 end) as $why
+              | .n[$pick.key | tostring] = (($n[$pick.key | tostring] // 0) + 1)
+              | .out += ["ASSIGN \($r.id) \($pick.value.login) \($why)"]
+            end
+        end
+    ) | .out[] )'
+
+# print_collaborators: COLLAB <login> for each collaborator with push permission.
+print_collaborators() {
+    local out
+    out=$(gh api "repos/$R/collaborators" --paginate </dev/null 2>&1) ||
+        refuse gh_failed "gh api repos/$R/collaborators failed: ${out:-no message}"
+    # the login test is in jq (\A and \z): a login with a newline in it is skipped, never split
+    jq -r '.[]? | select((.permissions.push == true or .permissions.admin == true)
+                         and (.login | type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z")))
+                | "COLLAB " + .login' <<<"$out" 2>/dev/null
+    return 0
+}
+
+cmd_propose() {
+    local n out rc line key rows humans proposal
+    parse_flags "commit development staging release team" "$@"
+    need_set commit development staging release
+    origin_repo
+
+    # (1) An open parent of this login that already holds the confirmed block: stop, no check.
+    find_candidates
+    n=$(jq 'length' <<<"$CAND")
+    if [ "$n" -gt 1 ]; then
+        refuse candidate_open "more than one open candidate parent of $ME: $(jq -r '[.[] | "#\(.number)"] | join(", ")' <<<"$CAND"); a person closes the extra one."
+    fi
+    if [ "$n" -eq 1 ] && jq -r '.[0].body // ""' <<<"$CAND" | read_assignee_block >/dev/null; then
+        printf 'ASSIGNEES confirmed P=%s\n' "$(jq -r '.[0].number' <<<"$CAND")"
+        return 0
+    fi
+
+    # Otherwise the check runs first, so a refusal stops before anyone is asked.
+    out=$(bash "$SELF_DIR/promote.sh" check --commit "$COMMIT" --development "$DEV" --staging "$STG" --release "$REL" </dev/null)
+    rc=$?
+    printf '%s\n' "$out"
+    [ "$rc" -eq 0 ] || exit "$rc"
+    line=${out##*$'\n'}
+    X=${line#CHECK_OK commit=}
+    X=${X%% *}
+    [[ "$X" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "promote.sh check printed no CHECK_OK line"
+
+    # (2) The team file.
+    resolve_team
+    [ "$TEAM_STATE" != ok ] || validate_team
+
+    # (3) One ASSIGN line per row, built before anything about the team is printed: a jq
+    # failure here makes the file invalid (fixed reason) and never follows a 'TEAM ok'.
+    if [ "$TEAM_STATE" = ok ]; then
+        rows=$(catalogue_rows) || { printf '%s\n' "$rows"; exit 1; }
+        humans=$(human_rows "$rows")
+        key=$(jq -r --arg repo "$R" "$REPO_ENTRY_JQ"' | .[0].key' "$TEAM_PATH")
+        proposal=$(jq -r -n --slurpfile team "$TEAM_PATH" --argjson rows "$rows" --argjson humans "$humans" --arg key "$key" "$PROPOSE_JQ" 2>/dev/null) || {
+            TEAM_STATE=invalid
+            TEAM_WHY="the team file could not be read for the proposal"
+        }
+    fi
+    case "$TEAM_STATE" in
+        ok) printf 'TEAM ok %s\n' "$TEAM_PATH" ;;
+        missing) printf 'TEAM missing %s\n' "$TEAM_PATH" ;;
+        *) printf 'TEAM invalid %s\n' "$TEAM_WHY" ;;
+    esac
+    if [ "$TEAM_STATE" != ok ]; then
+        print_collaborators
+        return 0
+    fi
+    printf '%s\n' "$proposal"
+}
+
+# ---------------------------------------------------------------------------
+# Dispatcher: one function per subcommand.
+# ---------------------------------------------------------------------------
+
+dispatch() {
+    if [ $# -eq 0 ]; then
+        usage_error "a subcommand is needed (propose)"
+    fi
+    SUBCMD=$1
+    shift
+    case "$SUBCMD" in
+        propose) cmd_propose "$@" ;;
+        *) usage_error "unknown subcommand: $SUBCMD" ;;
+    esac
+}
+
+# Run only when executed; a test or a later script may source this file for the block helpers.
+if [ "${BASH_SOURCE[0]}" = "$0" ]; then
+    dispatch "$@"
+fi
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
new file mode 100644
index 000000000..d2533439a
--- /dev/null
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -0,0 +1,1029 @@
+"""Tests for ``scripts/file-tests.sh`` of the sc-release-testing-protocol skill.
+
+Task 10 covers ``propose`` (read-only). Tasks 11 and 12 append the ``open`` and ``rows``
+tests to this file (the plan keeps one test file for the three subcommands) and reuse the
+helpers and the assignee-block text below.
+
+Each test builds a real scratch git repository under random role names, a team file in the
+temporary home folder (the real ``~/.config`` is never read: ``HOME`` is the temporary
+folder), and runs the real script with a fake ``gh`` and a thin ``git`` first on ``PATH``.
+No network, no real push.
+"""
+
+from __future__ import annotations
+
+import json
+import re
+import subprocess
+from pathlib import Path
+
+import pytest
+
+from tests.skills.release_testing_fakes import (
+    BASH,
+    GIT,
+    JQ,
+    REPO_SLUG,
+    Result,
+    ScratchRepo,
+    random_roles,
+)
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-release-testing-protocol"
+FILE_TESTS = SKILL_DIR / "scripts" / "file-tests.sh"
+CATALOGUE = SKILL_DIR / "templates" / "catalogue.md"
+
+pytestmark = pytest.mark.skipif(
+    GIT is None or BASH is None or JQ is None,
+    reason="git, bash and jq are all needed to run the file-tests script",
+)
+
+ME = "relu"
+CANDIDATE_TITLE = "[RELEASE TEST] candidate 1234567"
+CANARY = "canary-team-file-secret-0007"
+
+
+@pytest.fixture()
+def repo(tmp_path: Path) -> ScratchRepo:
+    r = ScratchRepo(tmp_path, random_roles())
+    r.gh.on(r"^api user", stdout=f"{ME}\n")
+    r.gh.on(r"^issue list ", stdout=[])
+    return r
+
+
+# ---------------------------------------------------------------------------
+# Fixtures: the team file, the parent body, the runner
+# ---------------------------------------------------------------------------
+
+
+def person(pid: str, **kw: object) -> dict:
+    p: dict = {
+        "id": pid,
+        "name": pid.title(),
+        "login": f"{pid}-login",
+        "role": "member",
+        "status": "active",
+        "access": {"WEB": "write"},
+        "capabilities": [],
+    }
+    p.update(kw)
+    return p
+
+
+def team(people: list[dict], areas: list[dict] | None = None, **kw: object) -> dict:
+    t: dict = {
+        "schema": "iteration-plan/1",
+        "repositories": [{"key": "WEB", "repo": REPO_SLUG}],
+        "people": people,
+        "areas": areas or [],
+        "capability_tags": [],
+    }
+    t.update(kw)
+    return t
+
+
+def default_team_path(repo: ScratchRepo) -> Path:
+    return repo.home / ".config" / "superclaude" / "iteration-plan.json"
+
+
+def write_team(repo: ScratchRepo, data: object, path: Path | None = None) -> Path:
+    path = path or default_team_path(repo)
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(
+        data if isinstance(data, str) else json.dumps(data), encoding="utf-8"
+    )
+    return path
+
+
+def block(rows: dict[str, str], parent: str = "kim-login") -> str:
+    """The assignee block in the one text form the script documents (D4.6)."""
+    lines = [f"parent {parent}", *[f"{row} {who}" for row, who in rows.items()]]
+    return "\n".join(["<!-- sc:release-testing assignees confirmed", *lines, "-->"])
+
+
+def parent_issue(
+    number: int = 41,
+    *,
+    body_block: str | None = None,
+    author: str = ME,
+    title: str = CANDIDATE_TITLE,
+    marker: bool = True,
+) -> dict:
+    body = "## Feature Summary\nA candidate.\n"
+    if body_block:
+        body += body_block + "\n"
+    if marker:
+        body += f"<!-- sc:release-testing candidate X={'a' * 40} -->\n"
+    body += "<!-- sc:issue:create template=issue-feature-simple -->\n"
+    return {
+        "number": number,
+        "title": title,
+        "body": body,
+        "author": {"login": author},
+    }
+
+
+def list_issues(repo: ScratchRepo, *issues: dict) -> None:
+    repo.gh.on(r"^issue list ", stdout=list(issues))
+
+
+def propose(
+    repo: ScratchRepo,
+    *extra: str,
+    commit: str | None = None,
+    drop: str | None = None,
+) -> Result:
+    args = ["propose", "--commit", commit or repo.x, *repo.roles.args(), *extra]
+    if drop is not None:
+        i = args.index(drop)
+        del args[i : i + 2]
+    return repo.run(FILE_TESTS, *args)
+
+
+def assigns(res: Result) -> dict[str, tuple[str, str]]:
+    """The ASSIGN lines as {row: (login or none, reason)}."""
+    out: dict[str, tuple[str, str]] = {}
+    for line in res.lines:
+        m = re.match(r"^ASSIGN (\S+) (\S+) (.*)$", line)
+        if m:
+            out[m.group(1)] = (m.group(2), m.group(3))
+    return out
+
+
+def catalogue_ids() -> list[str]:
+    ids = []
+    for line in CATALOGUE.read_text(encoding="utf-8").splitlines():
+        m = re.match(r"^\| ([A-Z][0-9A-Za-z]*) \|", line)
+        if m:
+            ids.append(m.group(1))
+    return ids
+
+
+WRITE_FLAGS = {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input"}
+
+
+def assert_read_only(repo: ScratchRepo) -> None:
+    """propose writes nothing: every gh call is a read, and no ref moved anywhere."""
+    for call in repo.gh.calls():
+        assert not WRITE_FLAGS & set(call), call
+        if call[0] == "api":
+            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
+        else:
+            assert call[:2] == ["issue", "list"], call
+            assert call[call.index("--repo") + 1] == REPO_SLUG, call
+    git_verbs = {c[0] for c in repo.git_calls() if c}
+    assert not git_verbs & {"push", "commit", "tag", "branch", "worktree", "update-ref"}
+
+
+# ---------------------------------------------------------------------------
+# The team file rule (D4.6)
+# ---------------------------------------------------------------------------
+
+
+def test_area_owner_matched_by_whole_title_word(repo: ScratchRepo) -> None:
+    write_team(
+        repo,
+        team(
+            [person("kim", role="approver"), person("lou"), person("max")],
+            areas=[
+                {"id": "swarm-area", "owner": "lou", "title_words": ["SWARM"]},
+                # "hook" is only part of "hooks" and of "freshness-hooks": no whole word
+                {"id": "hook-area", "owner": "max", "title_words": ["hoo"]},
+            ],
+        ),
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    got = assigns(res)
+    assert got["G09"] == ("lou-login", "area swarm-area")
+    assert got["G15"][0] == "none"  # "hoo" is not a whole word of "hooks"
+    assert got["parent"] == ("kim-login", "approver")
+    assert_read_only(repo)
+
+
+def test_proposal_prints_the_team_line_the_check_line_and_every_row(
+    repo: ScratchRepo,
+) -> None:
+    path = write_team(repo, team([person("kim", role="approver")]))
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.lines[0].startswith(f"CHECK_OK commit={repo.x} version=6.2.0 ")
+    assert res.lines[1] == f"TEAM ok {path}"
+    ids = [line.split()[1] for line in res.lines if line.startswith("ASSIGN ")]
+    assert ids == ["parent", *catalogue_ids()]
+    assert len(catalogue_ids()) == 31
+    assert res.stderr == ""
+    assert_read_only(repo)
+
+
+def test_capability_fallback_when_no_area_matches(repo: ScratchRepo) -> None:
+    write_team(
+        repo,
+        team(
+            [
+                person("kim", role="approver"),
+                person("pat", capabilities=["zz-research"]),
+            ],
+            # the area owner exists, but no title word of it appears in G13
+            areas=[{"id": "billing", "owner": "kim", "title_words": ["invoice"]}],
+        ),
+    )
+    got = assigns(propose(repo))
+    # The whole tag "zz-research" is in no row text; only its hyphen-separated part
+    # "research" is a whole word of G13's name, so this passes through the hyphen rule only.
+    assert got["G13"] == ("pat-login", "capability zz-research")
+    assert got["G09"][0] == "none"
+
+
+def test_area_owner_wins_over_a_capability(repo: ScratchRepo) -> None:
+    write_team(
+        repo,
+        team(
+            [
+                person("kim", role="approver"),
+                person("lou"),
+                person("pat", capabilities=["swarm"]),
+            ],
+            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
+        ),
+    )
+    assert assigns(propose(repo))["G09"][0] == "lou-login"
+
+
+def test_spread_by_share_among_equal_candidates(repo: ScratchRepo) -> None:
+    write_team(
+        repo,
+        team(
+            [
+                person("kim", role="approver"),
+                person("one", capabilities=["agents"], share=1),
+                person("two", capabilities=["agents"], share=2),
+            ]
+        ),
+    )
+    got = assigns(propose(repo))
+    picks = [
+        who for row, (who, why) in got.items() if why.startswith("capability agents")
+    ]
+    assert picks[:3] == ["one-login", "two-login", "two-login"]
+    ones, twos = picks.count("one-login"), picks.count("two-login")
+    assert ones >= 3 and abs(twos - 2 * ones) <= 2, (ones, twos)
+    assert set(picks) == {"one-login", "two-login"}
+
+
+def test_read_access_and_leaving_status_are_never_proposed(repo: ScratchRepo) -> None:
+    write_team(
+        repo,
+        team(
+            [
+                person("kim", role="approver"),
+                person("lou", access={"WEB": "read"}),
+                # these tags match G13 only through the hyphen part "research", so a person
+                # who were not filtered out would be picked (and so would pat, the control)
+                person("max", status="leaving", capabilities=["zz-research"]),
+                person("ned", access={"OTHER": "write"}, capabilities=["zz-research"]),
+                person("pat", capabilities=["zz-research"]),
+            ],
+            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
+        ),
+    )
+    res = propose(repo)
+    got = assigns(res)
+    assert got["G09"][0] == "none"  # the area owner has read access only
+    # leaving, and write access to another key only: only pat is left to pick
+    assert got["G13"] == ("pat-login", "capability zz-research")
+    for login in ("lou-login", "max-login", "ned-login"):
+        assert login not in res.stdout
+    assert_read_only(repo)
+
+
+def test_no_match_prints_none_with_a_reason(repo: ScratchRepo) -> None:
+    write_team(repo, team([person("kim", role="approver")]))
+    got = assigns(propose(repo))
+    assert len(got) == 32
+    who, why = got["G09"]
+    assert who == "none" and "no area owner or capability matches" in why
+    assert {v[0] for k, v in got.items() if k != "parent"} == {"none"}
+
+
+def test_parent_is_proposed_to_the_approver_only_when_eligible(
+    repo: ScratchRepo,
+) -> None:
+    write_team(
+        repo,
+        team([person("kim", role="approver", access={"WEB": "read"}), person("lou")]),
+    )
+    who, why = assigns(propose(repo))["parent"]
+    assert who == "none" and "no active approver" in why
+
+
+def test_pointer_file_is_followed_one_level(repo: ScratchRepo, tmp_path: Path) -> None:
+    target = write_team(
+        repo,
+        team([person("kim", role="approver")]),
+        path=tmp_path / "elsewhere" / "team.json",
+    )
+    write_team(repo, {"schema": "iteration-plan-pointer/1", "config_path": str(target)})
+    res = propose(repo)
+    assert f"TEAM ok {target}" in res.lines
+    assert assigns(res)["parent"][0] == "kim-login"
+
+
+@pytest.mark.parametrize(
+    "pointer",
+    [
+        {"schema": "iteration-plan-pointer/1", "config_path": "relative/team.json"},
+        {"schema": "iteration-plan-pointer/1", "config_path": "/x", "extra": 1},
+        {"schema": "iteration-plan-pointer/1", "config_path": "/x/a\nb.json"},
+        {"schema": "iteration-plan-pointer/1", "config_path": "/x/a.json\n"},
+        {"schema": "iteration-plan-pointer/1", "config_path": "/x/a\tb.json"},
+    ],
+)
+def test_bad_pointer_is_invalid(repo: ScratchRepo, pointer: dict) -> None:
+    write_team(repo, pointer)
+    res = propose(repo)
+    assert any(line.startswith("TEAM invalid ") for line in res.lines), res.stdout
+    assert not assigns(res)
+
+
+def test_pointer_path_with_a_space_is_followed(
+    repo: ScratchRepo, tmp_path: Path
+) -> None:
+    target = write_team(
+        repo,
+        team([person("kim", role="approver")]),
+        path=tmp_path / "with space" / "t.json",
+    )
+    write_team(repo, {"schema": "iteration-plan-pointer/1", "config_path": str(target)})
+    res = propose(repo)
+    assert f"TEAM ok {target}" in res.lines, res.stdout
+    assert assigns(res)["parent"][0] == "kim-login"
+
+
+def test_pointer_home_path_with_a_space_is_followed(repo: ScratchRepo) -> None:
+    target = write_team(
+        repo,
+        team([person("kim", role="approver")]),
+        path=repo.home / "my team" / "t.json",
+    )
+    write_team(
+        repo,
+        {"schema": "iteration-plan-pointer/1", "config_path": "~/my team/t.json"},
+    )
+    assert f"TEAM ok {target}" in propose(repo).lines
+
+
+def test_team_flag_with_a_control_character_is_a_usage_error(
+    repo: ScratchRepo,
+) -> None:
+    res = propose(repo, "--team", "/x/a\nTEAM ok forged")
+    assert res.code == 2 and res.stdout == ""
+
+
+def test_pointer_to_a_pointer_is_invalid(repo: ScratchRepo, tmp_path: Path) -> None:
+    inner = write_team(
+        repo,
+        {"schema": "iteration-plan-pointer/1", "config_path": "/nowhere/x.json"},
+        path=tmp_path / "inner.json",
+    )
+    write_team(repo, {"schema": "iteration-plan-pointer/1", "config_path": str(inner)})
+    res = propose(repo)
+    assert "TEAM invalid a pointer file points at a pointer file" in res.lines
+
+
+def test_pointer_to_a_missing_file_is_missing(
+    repo: ScratchRepo, tmp_path: Path
+) -> None:
+    gone = tmp_path / "gone.json"
+    write_team(repo, {"schema": "iteration-plan-pointer/1", "config_path": str(gone)})
+    res = propose(repo)
+    assert f"TEAM missing {gone}" in res.lines
+
+
+def test_missing_file_lists_collaborators_with_push_and_proposes_nobody(
+    repo: ScratchRepo,
+) -> None:
+    repo.gh.on(
+        r"^api repos/acme/widgets/collaborators",
+        stdout=[
+            {"login": "pushy", "permissions": {"push": True, "pull": True}},
+            {"login": "reader", "permissions": {"push": False, "pull": True}},
+            {"login": "boss", "permissions": {"admin": True, "push": True}},
+        ],
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert f"TEAM missing {default_team_path(repo)}" in res.lines
+    assert [line for line in res.lines if line.startswith("COLLAB ")] == [
+        "COLLAB pushy",
+        "COLLAB boss",
+    ]
+    assert not assigns(res)
+    assert ["api", f"repos/{REPO_SLUG}/collaborators", "--paginate"] in repo.gh.calls()
+    assert_read_only(repo)
+
+
+def test_team_flag_names_the_file(repo: ScratchRepo, tmp_path: Path) -> None:
+    other = write_team(
+        repo, team([person("kim", role="approver")]), path=tmp_path / "t.json"
+    )
+    res = propose(repo, "--team", str(other))
+    assert f"TEAM ok {other}" in res.lines
+
+
+@pytest.mark.parametrize(
+    ("content", "reason"),
+    [
+        (f"not json {CANARY}", "not a JSON object"),
+        (json.dumps({"schema": "iteration-plan/9", "note": CANARY}), "schema is not"),
+        (
+            json.dumps({"schema": "iteration-plan/1", "people": [], "note": CANARY}),
+            "repositories is not a list",
+        ),
+        (
+            json.dumps(
+                team([person("kim")], repositories=[{"key": "X", "repo": "o/r"}])
+            ),
+            f"no repository entry for {REPO_SLUG}",
+        ),
+        (json.dumps(team([person("kim")], areas="swarm")), "areas is not a list"),
+    ],
+)
+def test_invalid_file_is_reported_without_echoing_its_text(
+    repo: ScratchRepo, content: str, reason: str
+) -> None:
+    repo.gh.on(
+        r"^api repos/acme/widgets/collaborators",
+        stdout=[{"login": "pushy", "permissions": {"push": True}}],
+    )
+    write_team(repo, content)
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    invalid = [line for line in res.lines if line.startswith("TEAM invalid ")]
+    assert len(invalid) == 1 and reason in invalid[0], res.stdout
+    assert CANARY not in res.stdout + res.stderr
+    assert "COLLAB pushy" in res.lines
+    assert not assigns(res)
+
+
+COLLABORATORS = [{"login": "pushy", "permissions": {"push": True}}]
+
+
+def only_invalid_with_collaborators(repo: ScratchRepo, res: Result) -> str:
+    """The team file is reported invalid (never ok first), the collaborators follow."""
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert not any(line.startswith("TEAM ok") for line in res.lines), res.stdout
+    invalid = [line for line in res.lines if line.startswith("TEAM invalid ")]
+    assert len(invalid) == 1, res.stdout
+    assert "COLLAB pushy" in res.lines
+    assert not assigns(res)
+    assert "REFUSE" not in res.stdout
+    return invalid[0]
+
+
+@pytest.mark.parametrize(
+    ("data", "reason"),
+    [
+        (
+            team([person("kim"), person("lou", capabilities=[1])]),
+            "capabilities is not a list of text",
+        ),
+        (
+            team([person("kim")], areas=[1]),
+            "an area needs a text id and a list of title words",
+        ),
+        (
+            team([person("kim")], areas=[{"owner": "kim", "title_words": ["a"]}]),
+            "an area needs a text id and a list of title words",
+        ),
+        (
+            team(
+                [person("kim")], areas=[{"id": "a", "owner": "kim", "title_words": [1]}]
+            ),
+            "an area needs a text id and a list of title words",
+        ),
+        (
+            team([person("kim")], repositories=[{"repo": REPO_SLUG}]),
+            "the repository entry has no text key",
+        ),
+        (
+            team([person("kim")], repositories=[{"repo": REPO_SLUG, "key": 5}]),
+            "the repository entry has no text key",
+        ),
+        (
+            team([person("kim"), person("lou", share=0)]),
+            "share is not a positive number",
+        ),
+        (
+            team([person("kim"), person("lou", share="big")]),
+            "share is not a positive number",
+        ),
+        (
+            team([person("kim"), person("lou", login=7)]),
+            "a people entry needs a text id, login and status",
+        ),
+        (
+            team([person("kim"), person("lou", status=None)]),
+            "a people entry needs a text id, login and status",
+        ),
+    ],
+)
+def test_wrong_field_types_make_the_file_invalid_and_collaborators_follow(
+    repo: ScratchRepo, data: dict, reason: str
+) -> None:
+    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
+    write_team(repo, data)
+    res = propose(repo)
+    assert only_invalid_with_collaborators(repo, res) == f"TEAM invalid {reason}"
+
+
+def test_a_jq_failure_building_the_proposal_never_follows_team_ok(
+    repo: ScratchRepo,
+) -> None:
+    # A file that passes validation, and a jq that fails only the proposal program.
+    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
+    write_team(repo, team([person("kim", role="approver")]))
+    wrapper = repo.bin_dir / "jq"
+    wrapper.write_text(
+        '#!/bin/bash\nfor a in "$@"; do [ "$a" = --slurpfile ] && exit 3; done\n'
+        f'exec "{JQ}" "$@"\n',
+        encoding="utf-8",
+    )
+    wrapper.chmod(0o755)
+    res = propose(repo)
+    reason = only_invalid_with_collaborators(repo, res)
+    assert reason == "TEAM invalid the team file could not be read for the proposal"
+
+
+def _padded_team(size: int) -> str:
+    base = team([person("kim", role="approver")], pad="")
+    text = json.dumps(base)
+    pad = "x" * (size - len(text))
+    return json.dumps({**base, "pad": pad})
+
+
+def test_team_file_just_over_64_kb_is_invalid_and_exactly_64_kb_is_read(
+    repo: ScratchRepo,
+) -> None:
+    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
+    exact = _padded_team(65536)
+    assert len(exact.encode()) == 65536
+    write_team(repo, exact)
+    assert any(line.startswith("TEAM ok ") for line in propose(repo).lines)
+    over = _padded_team(65537)
+    assert len(over.encode()) == 65537
+    write_team(repo, over)
+    res = propose(repo)
+    assert (
+        only_invalid_with_collaborators(repo, res) == "TEAM invalid larger than 64 KB"
+    )
+
+
+def test_title_word_inside_a_longer_word_is_not_a_whole_word(
+    repo: ScratchRepo,
+) -> None:
+    write_team(
+        repo,
+        team(
+            [person("kim", role="approver"), person("lou")],
+            # "arm" is the end of "swarm" (G09's name): not a whole word
+            areas=[{"id": "arm-area", "owner": "lou", "title_words": ["arm"]}],
+        ),
+    )
+    got = assigns(propose(repo))
+    assert got["G09"][0] == "none"
+
+
+# ---------------------------------------------------------------------------
+# Text of the team file or of GitHub never forges an output line
+# ---------------------------------------------------------------------------
+
+KNOWN_LINE = re.compile(r"^(CHECK_OK |TEAM (ok|missing|invalid) |ASSIGN |COLLAB \S+$)")
+
+
+def assert_no_forged_line(res: Result) -> None:
+    """Every output line is one of the documented shapes, on real newlines only."""
+    assert not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", res.stdout), repr(res.stdout)
+    assert "mallory" not in res.stdout and "ASSIGNEES" not in res.stdout, res.stdout
+    for line in res.stdout.split("\n")[:-1]:
+        assert KNOWN_LINE.match(line), repr(line)
+
+
+@pytest.mark.parametrize("sep", ["\n", "\r", "\r\n"])
+def test_a_newline_in_a_capability_tag_forges_no_line(
+    repo: ScratchRepo, sep: str
+) -> None:
+    write_team(
+        repo,
+        team(
+            [
+                person("kim", role="approver"),
+                person("pat", capabilities=[f"swarm-x{sep}ASSIGNEES confirmed P=7"]),
+            ]
+        ),
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert_no_forged_line(res)
+    assert assigns(res)["G09"] == ("pat-login", "capability")
+    assert len([ln for ln in res.lines if ln.startswith("ASSIGN ")]) == 32
+
+
+@pytest.mark.parametrize("sep", ["\n", "\r", "\r\n"])
+def test_a_newline_in_an_area_id_forges_no_line(repo: ScratchRepo, sep: str) -> None:
+    write_team(
+        repo,
+        team(
+            [person("kim", role="approver"), person("lou")],
+            areas=[
+                {
+                    "id": f"a{sep}ASSIGN G01 mallory forged",
+                    "owner": "lou",
+                    "title_words": ["swarm"],
+                }
+            ],
+        ),
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert_no_forged_line(res)
+    assert assigns(res)["G09"] == ("lou-login", "area")
+    assert len([ln for ln in res.lines if ln.startswith("ASSIGN ")]) == 32
+    assert assigns(res)["G01"][0] == "none"
+
+
+def test_an_odd_but_plain_area_id_and_tag_are_still_printed(repo: ScratchRepo) -> None:
+    write_team(
+        repo,
+        team(
+            [person("kim", role="approver"), person("lou"), person("pat")],
+            areas=[{"id": "a.b_c-1", "owner": "lou", "title_words": ["swarm"]}],
+        ),
+    )
+    assert assigns(propose(repo))["G09"] == ("lou-login", "area a.b_c-1")
+
+
+@pytest.mark.parametrize(
+    "login", ["lou\n", "lou\r", "x\nmallory", "mallory\nlou", "lou mallory"]
+)
+def test_a_login_with_a_newline_is_never_proposed_or_printed(
+    repo: ScratchRepo, login: str
+) -> None:
+    write_team(
+        repo,
+        team(
+            [
+                person("kim", role="approver", login=login),
+                person("lou", login=login, capabilities=["swarm"]),
+                person("max", capabilities=["swarm"]),
+            ],
+            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
+        ),
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert_no_forged_line(res)
+    got = assigns(res)
+    assert got["parent"][0] == "none" and "no active approver" in got["parent"][1]
+    assert got["G09"] == ("max-login", "capability swarm")
+    assert not [ln for ln in res.lines if ln == "lou"], res.stdout
+
+
+def test_collaborator_logins_with_a_newline_are_skipped_not_split(
+    repo: ScratchRepo,
+) -> None:
+    push = {"push": True}
+    repo.gh.on(
+        r"^api repos/acme/widgets/collaborators",
+        stdout=[
+            {"login": "lou\n", "permissions": push},
+            {"login": "x\nmallory", "permissions": push},
+            {"login": "pushy", "permissions": push},
+            {"login": "mallory\r", "permissions": push},
+            {"login": 5, "permissions": push},
+        ],
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert_no_forged_line(res)
+    assert [ln for ln in res.lines if ln.startswith("COLLAB ")] == ["COLLAB pushy"]
+
+
+def test_a_running_login_with_a_newline_is_refused(repo: ScratchRepo) -> None:
+    repo.gh.on(r"^api user", stdout="relu\nmallory\n")
+    res = propose(repo)
+    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
+
+
+# ---------------------------------------------------------------------------
+# Human rows
+# ---------------------------------------------------------------------------
+
+
+def test_human_row_is_never_proposed(repo: ScratchRepo) -> None:
+    person_only = "### Tier C\n#### [PERSON] open the app\n#### [PERSON] paste it\n"
+    mixed = "### Tier C\n#### [PERSON] open the app\n#### Step 2\n"
+    x = repo.commit(
+        repo.roles.development,
+        {
+            "docs/testing/release/G09-swarm.md": person_only,
+            "docs/testing/release/G13-research.md": mixed,
+        },
+        "add step files",
+    )
+    write_team(
+        repo,
+        team(
+            [person("kim", role="approver"), person("lou"), person("pat")],
+            areas=[
+                {"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]},
+                {"id": "res", "owner": "pat", "title_words": ["research"]},
+            ],
+        ),
+    )
+    res = propose(repo, commit=x)
+    assert res.code == 0, (res.stdout, res.stderr)
+    got = assigns(res)
+    assert got["G09"][0] == "none" and got["G09"][1].startswith("human row")
+    assert got["G13"][0] == "pat-login"  # one step needs no person: not human
+    assert "lou-login" not in res.stdout
+
+
+# ---------------------------------------------------------------------------
+# The lookup of the open candidate parent (D4.2)
+# ---------------------------------------------------------------------------
+
+
+def test_confirmed_block_prints_assignees_confirmed_and_runs_no_check(
+    repo: ScratchRepo,
+) -> None:
+    repo.push_branch(
+        repo.roles.staging, repo.x
+    )  # check would refuse already_on_staging
+    repo.fetch()
+    list_issues(repo, parent_issue(41, body_block=block({"G01": "lou-login"})))
+    before = (repo.local_refs(), repo.remote_refs())
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == "ASSIGNEES confirmed P=41\n"
+    assert res.stderr == ""
+    calls = repo.gh.calls()
+    assert not any("git/ref/heads" in " ".join(c) for c in calls)  # check not run
+    assert not any(c[0] == "fetch" for c in repo.git_calls())
+    assert calls[0] == ["api", "user", "-q", ".login"]
+    assert calls[1] == [
+        "issue",
+        "list",
+        "--repo",
+        REPO_SLUG,
+        "--state",
+        "open",
+        "--limit",
+        "500",
+        "--json",
+        "number,title,body,author",
+    ]
+    assert (repo.local_refs(), repo.remote_refs()) == before
+    assert_read_only(repo)
+
+
+def test_same_staging_without_a_parent_is_a_check_refusal(repo: ScratchRepo) -> None:
+    repo.push_branch(repo.roles.staging, repo.x)
+    res = propose(repo)
+    assert res.code == 1
+    assert res.line.startswith("REFUSE already_on_staging: ")
+    assert res.stderr == ""
+
+
+def test_stranger_lookalike_parent_is_ignored(repo: ScratchRepo) -> None:
+    repo.push_branch(repo.roles.staging, repo.x)
+    list_issues(
+        repo,
+        parent_issue(41, body_block=block({"G01": "mallory"}), author="mallory"),
+    )
+    res = propose(repo)
+    assert "ASSIGNEES" not in res.stdout
+    assert res.line.startswith("REFUSE already_on_staging: ")  # the check did run
+
+
+@pytest.mark.parametrize(
+    "lookalike",
+    [
+        {"title": "candidate 1234567"},
+        {"marker": False},
+    ],
+)
+def test_lookalike_without_the_title_or_marker_is_ignored(
+    repo: ScratchRepo, lookalike: dict
+) -> None:
+    write_team(repo, team([person("kim", role="approver")]))
+    list_issues(
+        repo, parent_issue(41, body_block=block({"G01": "lou-login"}), **lookalike)
+    )
+    res = propose(repo)
+    assert "ASSIGNEES" not in res.stdout
+    assert any(line.startswith("TEAM ok ") for line in res.lines)
+
+
+@pytest.mark.parametrize(
+    "bad_block",
+    [
+        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login",
+        "<!-- sc:release-testing assignees confirmed\nG01 lou-login\n-->",
+        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou login\n-->",
+        "<!-- sc:release-testing assignees\nparent kim-login\n-->",
+        "<!-- sc:release-testing assignees confirmed\nparent -\nG01 lou-login\n-->",
+        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nparent lou-login\n-->",
+        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login\nG01 -\n-->",
+        # no closing line, and only text that fits the line shape after the block
+        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login\n\nG02 max\nG03 -",
+    ],
+)
+def test_block_that_is_not_confirmed_or_not_well_formed_does_not_count(
+    repo: ScratchRepo, bad_block: str
+) -> None:
+    write_team(repo, team([person("kim", role="approver")]))
+    list_issues(repo, parent_issue(41, body_block=bad_block))
+    res = propose(repo)
+    assert "ASSIGNEES" not in res.stdout
+    assert any(line.startswith("TEAM ok ") for line in res.lines)
+
+
+def test_open_parent_without_a_block_still_asks(repo: ScratchRepo) -> None:
+    write_team(repo, team([person("kim", role="approver")]))
+    list_issues(repo, parent_issue(41))
+    res = propose(repo)
+    assert res.code == 0
+    assert "ASSIGNEES" not in res.stdout
+    assert assigns(res)["parent"][0] == "kim-login"
+
+
+def test_two_open_candidate_parents_are_refused(repo: ScratchRepo) -> None:
+    list_issues(repo, parent_issue(41), parent_issue(42))
+    res = propose(repo)
+    assert res.code == 1
+    assert res.line.startswith("REFUSE candidate_open: ")
+    assert "#41" in res.line and "#42" in res.line
+
+
+def test_gh_failures_are_refusals(repo: ScratchRepo) -> None:
+    repo.gh.fail(r"^api user", stderr="gh: bad credentials")
+    res = propose(repo)
+    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
+
+
+# ---------------------------------------------------------------------------
+# Read-only, usage, text checks
+# ---------------------------------------------------------------------------
+
+
+def test_propose_writes_nothing(repo: ScratchRepo) -> None:
+    write_team(repo, team([person("kim", role="approver")]))
+    list_issues(repo, parent_issue(41))
+    before = (repo.local_refs(), repo.remote_refs())
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert repo.gh.calls(), "the fake gh recorded no call"
+    assert_read_only(repo)
+    assert (repo.local_refs(), repo.remote_refs()) == before
+
+
+@pytest.mark.parametrize(
+    "drop", ["--commit", "--development", "--staging", "--release"]
+)
+def test_a_missing_argument_is_a_usage_error(repo: ScratchRepo, drop: str) -> None:
+    res = propose(repo, drop=drop)
+    assert res.code == 2 and res.stdout == ""
+    assert f"missing {drop}" in res.stderr
+    assert repo.gh.calls() == []
+
+
+def test_usage_errors_for_the_dispatcher_and_unknown_flags(repo: ScratchRepo) -> None:
+    for args in ([], ["frobnicate"], ["propose", "--nope", "x"], ["propose", "--team"]):
+        res = repo.run(FILE_TESTS, *args)
+        assert res.code == 2 and res.stdout == "", args
+        assert "usage: file-tests.sh" in res.stderr
+
+
+def test_script_is_executable_and_has_no_forbidden_text() -> None:
+    assert FILE_TESTS.stat().st_mode & 0o111
+    text = FILE_TESTS.read_text(encoding="utf-8")
+    assert text.startswith("#!/bin/bash\n")
+    for banned in ("--admin", "--squash", "--rebase", "--auto", "--delete-branch"):
+        assert banned not in text
+    for dash in (chr(0x2014), chr(0x2013)):
+        assert dash not in text
+    assert "branch-roles" not in text
+    assert "src/superclaude" not in text
+
+
+# ---------------------------------------------------------------------------
+# The assignee block: one writer, one reader (reused by open and rows)
+# ---------------------------------------------------------------------------
+
+
+def _bash(snippet: str, *args: str, stdin: str = "") -> subprocess.CompletedProcess:
+    return subprocess.run(
+        [str(BASH), "-c", f'source "{FILE_TESTS}"; {snippet}', "t", *args],
+        input=stdin,
+        text=True,
+        capture_output=True,
+        timeout=30,
+    )
+
+
+def test_block_round_trips_through_render_and_read(tmp_path: Path) -> None:
+    table = tmp_path / "table.txt"
+    table.write_text(
+        "parent kim-login\nG01 lou-login\nG09 -\nC1 max\n", encoding="utf-8"
+    )
+    shown = _bash('render_assignee_block "$1"', str(table))
+    assert shown.returncode == 0, shown.stderr
+    assert shown.stdout == block({"G01": "lou-login", "G09": "-", "C1": "max"}) + "\n"
+    body = f"## Heading\ntext\n{shown.stdout}more text\n"
+    back = _bash("read_assignee_block", stdin=body)
+    assert back.returncode == 0, back.stderr
+    assert back.stdout == table.read_text(encoding="utf-8")
+
+
+def test_render_refuses_a_table_without_a_parent_line(tmp_path: Path) -> None:
+    table = tmp_path / "table.txt"
+    table.write_text("G01 lou-login\n", encoding="utf-8")
+    assert _bash('render_assignee_block "$1"', str(table)).returncode == 1
+
+
+def test_read_accepts_crlf_bodies() -> None:
+    body = block({"G01": "lou-login"}).replace("\n", "\r\n") + "\r\n"
+    res = _bash("read_assignee_block", stdin=body)
+    assert res.returncode == 0 and res.stdout == "parent kim-login\nG01 lou-login\n"
+
+
+OPEN_LINE = "<!-- sc:release-testing assignees confirmed"
+
+
+@pytest.mark.parametrize(
+    "body",
+    [
+        f"{OPEN_LINE}\nparent -\nG01 lou-login\n-->\n",
+        f"{OPEN_LINE}\nparent kim-login\nparent lou-login\n-->\n",
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG01 lou-login\n-->\n",
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG01 -\n-->\n",
+        f"{OPEN_LINE}\nG01 lou-login\n-->\n",
+        # no closing line: the lines after the opening fit the line shape, nothing closes it
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG02 max\n",
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\n\nmore text\nG02 max\n",
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\n--> \n",
+    ],
+)
+def test_read_refuses_a_block_that_is_not_confirmed_closed_and_unique(
+    body: str,
+) -> None:
+    res = _bash("read_assignee_block", stdin=body)
+    assert res.returncode == 1 and res.stdout == "", (body, res.stdout)
+
+
+@pytest.mark.parametrize(
+    "table",
+    [
+        "parent kim-login\nG01 lou-login\n-->\nG02 max\n",  # a closing line inside
+        "parent -\nG01 lou-login\n",
+        "parent kim-login\nparent lou-login\n",
+        "parent kim-login\nG01 lou-login\nG01 max\n",
+        "parent kim-login\nG01 lou login\n",  # a malformed row
+        "parent kim-login\nG01\n",
+        "parent kim-login\ng01 lou-login\n",
+        "parent kim-login\nG01 -lou\n",  # a login that fails the login rule
+        "parent kim-login\nG01 lou_login\n",
+        "parent kim-login\n\nG01 lou-login\n",  # an empty line
+        "G01 lou-login\n",
+        "",
+    ],
+)
+def test_render_refuses_a_table_that_does_not_read_back_identically(
+    tmp_path: Path, table: str
+) -> None:
+    path = tmp_path / "table.txt"
+    path.write_text(table, encoding="utf-8")
+    res = _bash('render_assignee_block "$1"', str(path))
+    assert res.returncode == 1 and res.stdout == "", (table, res.stdout)
+
+
+@pytest.mark.parametrize(
+    "table",
+    [
+        "parent kim-login\nG01 lou-login\nG09 -\nC1 max\n",
+        "parent kim-login\nG09 lou-login\nG09C -\nG10 -\n",
+        "parent kim-login\n",
+    ],
+)
+def test_render_then_read_gives_the_same_table(tmp_path: Path, table: str) -> None:
+    path = tmp_path / "table.txt"
+    path.write_text(table, encoding="utf-8")
+    shown = _bash('render_assignee_block "$1"', str(path))
+    assert shown.returncode == 0, shown.stderr
+    back = _bash("read_assignee_block", stdin=f"text\n{shown.stdout}text\n")
+    assert back.returncode == 0 and back.stdout == table
+    again = tmp_path / "again.txt"
+    again.write_text(back.stdout, encoding="utf-8")
+    assert _bash('render_assignee_block "$1"', str(again)).stdout == shown.stdout

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
index 92f7aa73b..c03f21420 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -39,13 +39,16 @@
 #
 #   - the first line is exactly the text above; the last line is exactly -->; the 'confirmed'
 #     word on the first line is the marker that makes propose print ASSIGNEES confirmed;
-#   - one line 'parent <login>' (the person the parent is assigned to, required) and one line
-#     '<row> <login|->' per row id, '-' meaning unassigned (a human row, or nobody chosen);
+#   - one line 'parent <login>' (the person the parent is assigned to, required; a '-' is not
+#     accepted there) and one line '<row> <login|->' per row id, '-' meaning unassigned (a
+#     human row, or nobody chosen); no 'parent' line and no row line appears twice;
 #   - <row> is a catalogue id (G01, C1, ...). A row id of the form GnnC (the Tier C row of
 #     group Gnn) takes the line of Gnn unless the block has a line for GnnC itself;
-#   - a block that is not closed, has no parent line or holds another line shape is not
-#     confirmed. The block sits alone on its own lines in the parent body (the template
-#     slot {{ASSIGNEES}}); text around it is ignored.
+#   - a block that is not closed, has no parent line, has a '-' or a second parent line, has
+#     a row line twice or holds another line shape is not confirmed. The block sits alone on
+#     its own lines in the parent body (the template slot {{ASSIGNEES}}); text around it is
+#     ignored. render_assignee_block refuses (returns 1, prints nothing) a table that
+#     read_assignee_block would not give back unchanged.
 #
 # Helpers shared with promote.sh (usage_error, refuse, origin_repo and a parse_flags with this
 # script's own flag list) are copied here, not sourced: the two scripts stay one file each.
@@ -114,6 +117,7 @@ parse_flags() {
                 ;;
             team)
                 [[ "$value" != -* ]] || usage_error "--team needs a file path"
+                [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--team holds a control character"
                 ;;
         esac
         case "$name" in
@@ -161,7 +165,7 @@ origin_repo() {
 # confirmed block (the 'parent' line first, in file order) and returns 0; returns 1, printing
 # nothing, when there is no confirmed, closed and well-formed block with a parent line.
 read_assignee_block() {
-    local lines line has_parent=0
+    local lines line has_parent=0 seen=" "
     lines=$(tr -d '\r' | awk -v first="$BLOCK_OPEN" -v last="$BLOCK_CLOSE" '
         !inb && $0 == first { inb = 1; next }
         inb && $0 == last { done = 1; exit }
@@ -170,18 +174,28 @@ read_assignee_block() {
     [ -n "$lines" ] || return 1
     while IFS= read -r line; do
         [[ "$line" =~ $BLOCK_LINE_RE ]] || return 1
-        case "$line" in parent\ *) has_parent=1 ;; esac
+        case "$line" in
+            "parent -") return 1 ;;
+            parent\ *) has_parent=1 ;;
+        esac
+        # no 'parent' line and no row appears twice
+        case "$seen" in *" ${line%% *} "*) return 1 ;; esac
+        seen="$seen${line%% *} "
     done <<<"$lines"
     [ "$has_parent" -eq 1 ] || return 1
     printf '%s\n' "$lines"
 }
 
 # render_assignee_block <file of '<row> <login|->' lines, with the 'parent <login>' line>:
-# prints the block. Refuses (returns 1) a file that read_assignee_block would not accept.
+# prints the block. Refuses (returns 1, prints nothing) a table that does not read back
+# identically through read_assignee_block (a '-->' line, 'parent -', a repeated line, a
+# malformed row, a login that fails the login rule).
 render_assignee_block() {
-    local body
-    body=$(printf '%s\n%s\n%s\n' "$BLOCK_OPEN" "$(tr -d '\r' <"$1")" "$BLOCK_CLOSE") || return 1
-    printf '%s\n' "$body" | read_assignee_block >/dev/null || return 1
+    local body table back
+    table=$(tr -d '\r' <"$1") || return 1
+    body=$(printf '%s\n%s\n%s\n' "$BLOCK_OPEN" "$table" "$BLOCK_CLOSE") || return 1
+    back=$(printf '%s\n' "$body" | read_assignee_block) || return 1
+    [ "$back" = "$table" ] || return 1
     printf '%s\n' "$body"
 }
 
@@ -200,6 +214,7 @@ find_candidates() {
         refuse gh_failed "gh issue list failed: ${list:-no message}"
     CAND=$(jq -c --arg me "$ME" '
         [ .[] | select((.author.login // "") == $me
+                       and ((.number | type) == "number")
                        and (.title | startswith("[RELEASE TEST] candidate "))
                        and ((.body // "") | test("<!-- sc:release-testing candidate X=[0-9a-f]{40} -->"))) ]' \
         <<<"$list" 2>/dev/null) || refuse gh_failed "gh issue list printed no JSON array"
@@ -233,8 +248,11 @@ resolve_team() {
             [ "$hop" -eq 0 ] || { TEAM_WHY="a pointer file points at a pointer file"; return 0; }
             jq -e 'keys == ["config_path","schema"] and (.config_path | type) == "string"' "$path" >/dev/null 2>&1 ||
                 { TEAM_WHY="a pointer file needs exactly the keys schema and config_path"; return 0; }
+            # any absolute or ~/ path (a space is fine) without a control character, which
+            # includes a newline: tested in jq, because $(...) would drop a trailing one
+            jq -e '.config_path | test("\\A(/|~/)") and (test("[[:cntrl:]]") | not)' "$path" >/dev/null 2>&1 ||
+                { TEAM_WHY="config_path is not an absolute path or a ~/ path"; return 0; }
             target=$(jq -r '.config_path' "$path")
-            [[ "$target" =~ ^(/|~/)[A-Za-z0-9._/@+-]+$ ]] || { TEAM_WHY="config_path is not an absolute path or a ~/ path"; return 0; }
             path=$(expand_home "$target")
             continue
         fi
@@ -243,18 +261,30 @@ resolve_team() {
     done
 }
 
-# validate_team <repo key out>: sets TEAM_STATE to invalid with TEAM_WHY, or leaves ok.
-# Checks only what propose reads, and prints no text of the file.
+# The repository entries of the team file for the repository $repo (a jq program piece).
+REPO_ENTRY_JQ='[.repositories[] | select(type == "object" and ((.repo | type) == "string") and (.repo | ascii_downcase) == ($repo | ascii_downcase))]'
+
+# validate_team: sets TEAM_STATE to invalid with TEAM_WHY, or leaves ok. Checks the shapes
+# and types propose reads later, and prints no text of the file (the reasons are fixed words).
 validate_team() {
     local why
     why=$(jq -r --arg repo "$R" '
+        def strs: type == "array" and all(.[]; type == "string");
         if .schema != "iteration-plan/1" then "schema is not iteration-plan/1"
         elif (.repositories | type) != "array" then "repositories is not a list"
         elif (.people | type) != "array" then "people is not a list"
         elif ((.areas // []) | type) != "array" then "areas is not a list"
         elif ([.people[] | type == "object"] | all | not) then "a people entry is not an object"
-        elif ([.repositories[] | select(type == "object" and ((.repo // "") | ascii_downcase) == ($repo | ascii_downcase))] | length) == 0
-            then "no repository entry for " + $repo
+        elif ([.people[] | select(([.id, .login, .status | type == "string"] | all) | not)] | length) > 0
+            then "a people entry needs a text id, login and status"
+        elif ([.people[] | select((.capabilities // []) | strs | not)] | length) > 0
+            then "capabilities is not a list of text"
+        elif ([.people[] | select(.share != null and ((.share | type) != "number" or .share <= 0))] | length) > 0
+            then "share is not a positive number"
+        elif ([(.areas // [])[] | select(type != "object" or (.id | type) != "string" or (.title_words | strs | not))] | length) > 0
+            then "an area needs a text id and a list of title words"
+        elif ('"$REPO_ENTRY_JQ"' | length) == 0 then "no repository entry for " + $repo
+        elif ('"$REPO_ENTRY_JQ"'[0].key | type) != "string" then "the repository entry has no text key"
         else "" end' "$TEAM_PATH" 2>/dev/null) || why="not readable as JSON"
     if [ -n "$why" ]; then
         TEAM_STATE=invalid
@@ -296,11 +326,16 @@ def esc: gsub("(?<c>[^a-zA-Z0-9 ])"; "\\" + .c);
 def hasword($text; $w): ($w | type) == "string" and ($w | length) > 0
     and ($text | test("(^|[^a-zA-Z0-9])" + ($w | esc) + "([^a-zA-Z0-9]|$)"; "i"));
 def share: (.value.share | if type == "number" and . > 0 then . else 1 end);
+# No text of the team file is printed unless it passes one of these two (so none can hold a
+# newline: \A and \z match only the ends of the whole text, unlike ^ and $).
+def okname: type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z");
+def withtag($kind; $v): if ($v | type) == "string" and ($v | test("\\A[A-Za-z0-9._-]+\\z"))
+    then $kind + " " + $v else $kind end;
 $team[0] as $t
 | [ $t.people | to_entries[]
     | select(.value.status == "active"
              and (((.value.access? // {})[$key]?) == "write")
-             and ((.value.login? // "") | type == "string" and test("^[A-Za-z0-9][A-Za-z0-9-]*$"))) ] as $elig
+             and (.value.login? | okname)) ] as $elig
 | ([ $elig[] | select(.value.role == "approver") ][0]) as $appr
 | (if $appr then "ASSIGN parent \($appr.value.login) approver"
    else "ASSIGN parent none no active approver with write access" end),
@@ -319,8 +354,8 @@ $team[0] as $t
               (.n) as $n
               | ($cands | sort_by([((($n[.key | tostring] // 0)) / share), .key]) | .[0]) as $pick
               | (if $how == "area"
-                 then "area " + (([ $areas[] | select(.owner == $pick.value.id) ][0].id) // "" | tostring)
-                 else "capability " + (([ $pick.value.capabilities[]? | select(. as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .))) ][0]) // "" | tostring)
+                 then withtag("area"; [ $areas[] | select(.owner == $pick.value.id) ][0].id)
+                 else withtag("capability"; [ $pick.value.capabilities[]? | select(. as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .))) ][0])
                  end) as $why
               | .n[$pick.key | tostring] = (($n[$pick.key | tostring] // 0) + 1)
               | .out += ["ASSIGN \($r.id) \($pick.value.login) \($why)"]
@@ -333,15 +368,15 @@ print_collaborators() {
     local out
     out=$(gh api "repos/$R/collaborators" --paginate </dev/null 2>&1) ||
         refuse gh_failed "gh api repos/$R/collaborators failed: ${out:-no message}"
-    jq -r '.[]? | select(.permissions.push == true or .permissions.admin == true) | .login' <<<"$out" 2>/dev/null |
-        while IFS= read -r login; do
-            [[ "$login" =~ ^[A-Za-z0-9][A-Za-z0-9-]*$ ]] && printf 'COLLAB %s\n' "$login"
-        done
+    # the login test is in jq (\A and \z): a login with a newline in it is skipped, never split
+    jq -r '.[]? | select((.permissions.push == true or .permissions.admin == true)
+                         and (.login | type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z")))
+                | "COLLAB " + .login' <<<"$out" 2>/dev/null
     return 0
 }
 
 cmd_propose() {
-    local n out rc line key rows humans
+    local n out rc line key rows humans proposal
     parse_flags "commit development staging release team" "$@"
     need_set commit development staging release
     origin_repo
@@ -370,6 +405,18 @@ cmd_propose() {
     # (2) The team file.
     resolve_team
     [ "$TEAM_STATE" != ok ] || validate_team
+
+    # (3) One ASSIGN line per row, built before anything about the team is printed: a jq
+    # failure here makes the file invalid (fixed reason) and never follows a 'TEAM ok'.
+    if [ "$TEAM_STATE" = ok ]; then
+        rows=$(catalogue_rows) || { printf '%s\n' "$rows"; exit 1; }
+        humans=$(human_rows "$rows")
+        key=$(jq -r --arg repo "$R" "$REPO_ENTRY_JQ"' | .[0].key' "$TEAM_PATH")
+        proposal=$(jq -r -n --slurpfile team "$TEAM_PATH" --argjson rows "$rows" --argjson humans "$humans" --arg key "$key" "$PROPOSE_JQ" 2>/dev/null) || {
+            TEAM_STATE=invalid
+            TEAM_WHY="the team file could not be read for the proposal"
+        }
+    fi
     case "$TEAM_STATE" in
         ok) printf 'TEAM ok %s\n' "$TEAM_PATH" ;;
         missing) printf 'TEAM missing %s\n' "$TEAM_PATH" ;;
@@ -379,13 +426,7 @@ cmd_propose() {
         print_collaborators
         return 0
     fi
-
-    # (3) One ASSIGN line per row.
-    key=$(jq -r --arg repo "$R" '[.repositories[] | select(type == "object" and ((.repo // "") | ascii_downcase) == ($repo | ascii_downcase))][0].key // ""' "$TEAM_PATH")
-    rows=$(catalogue_rows)
-    humans=$(human_rows "$rows")
-    jq -r -n --slurpfile team "$TEAM_PATH" --argjson rows "$rows" --argjson humans "$humans" --arg key "$key" "$PROPOSE_JQ" ||
-        refuse gh_failed "the team file could not be read for the proposal"
+    printf '%s\n' "$proposal"
 }
 
 # ---------------------------------------------------------------------------
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index c27afe9e9..d2533439a 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -223,15 +223,16 @@ def test_capability_fallback_when_no_area_matches(repo: ScratchRepo) -> None:
         team(
             [
                 person("kim", role="approver"),
-                person("pat", capabilities=["deep-research"]),
+                person("pat", capabilities=["zz-research"]),
             ],
             # the area owner exists, but no title word of it appears in G13
             areas=[{"id": "billing", "owner": "kim", "title_words": ["invoice"]}],
         ),
     )
     got = assigns(propose(repo))
-    # "research" is a hyphen-separated part of the tag and a whole word of G13's name
-    assert got["G13"] == ("pat-login", "capability deep-research")
+    # The whole tag "zz-research" is in no row text; only its hyphen-separated part
+    # "research" is a whole word of G13's name, so this passes through the hyphen rule only.
+    assert got["G13"] == ("pat-login", "capability zz-research")
     assert got["G09"][0] == "none"
 
 
@@ -278,8 +279,11 @@ def test_read_access_and_leaving_status_are_never_proposed(repo: ScratchRepo) ->
             [
                 person("kim", role="approver"),
                 person("lou", access={"WEB": "read"}),
-                person("max", status="leaving", capabilities=["research"]),
-                person("ned", access={"OTHER": "write"}, capabilities=["research"]),
+                # these tags match G13 only through the hyphen part "research", so a person
+                # who were not filtered out would be picked (and so would pat, the control)
+                person("max", status="leaving", capabilities=["zz-research"]),
+                person("ned", access={"OTHER": "write"}, capabilities=["zz-research"]),
+                person("pat", capabilities=["zz-research"]),
             ],
             areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
         ),
@@ -287,7 +291,8 @@ def test_read_access_and_leaving_status_are_never_proposed(repo: ScratchRepo) ->
     res = propose(repo)
     got = assigns(res)
     assert got["G09"][0] == "none"  # the area owner has read access only
-    assert got["G13"][0] == "none"  # leaving, and write access to another key only
+    # leaving, and write access to another key only: only pat is left to pick
+    assert got["G13"] == ("pat-login", "capability zz-research")
     for login in ("lou-login", "max-login", "ned-login"):
         assert login not in res.stdout
     assert_read_only(repo)
@@ -330,6 +335,9 @@ def test_pointer_file_is_followed_one_level(repo: ScratchRepo, tmp_path: Path) -
     [
         {"schema": "iteration-plan-pointer/1", "config_path": "relative/team.json"},
         {"schema": "iteration-plan-pointer/1", "config_path": "/x", "extra": 1},
+        {"schema": "iteration-plan-pointer/1", "config_path": "/x/a\nb.json"},
+        {"schema": "iteration-plan-pointer/1", "config_path": "/x/a.json\n"},
+        {"schema": "iteration-plan-pointer/1", "config_path": "/x/a\tb.json"},
     ],
 )
 def test_bad_pointer_is_invalid(repo: ScratchRepo, pointer: dict) -> None:
@@ -339,6 +347,40 @@ def test_bad_pointer_is_invalid(repo: ScratchRepo, pointer: dict) -> None:
     assert not assigns(res)
 
 
+def test_pointer_path_with_a_space_is_followed(
+    repo: ScratchRepo, tmp_path: Path
+) -> None:
+    target = write_team(
+        repo,
+        team([person("kim", role="approver")]),
+        path=tmp_path / "with space" / "t.json",
+    )
+    write_team(repo, {"schema": "iteration-plan-pointer/1", "config_path": str(target)})
+    res = propose(repo)
+    assert f"TEAM ok {target}" in res.lines, res.stdout
+    assert assigns(res)["parent"][0] == "kim-login"
+
+
+def test_pointer_home_path_with_a_space_is_followed(repo: ScratchRepo) -> None:
+    target = write_team(
+        repo,
+        team([person("kim", role="approver")]),
+        path=repo.home / "my team" / "t.json",
+    )
+    write_team(
+        repo,
+        {"schema": "iteration-plan-pointer/1", "config_path": "~/my team/t.json"},
+    )
+    assert f"TEAM ok {target}" in propose(repo).lines
+
+
+def test_team_flag_with_a_control_character_is_a_usage_error(
+    repo: ScratchRepo,
+) -> None:
+    res = propose(repo, "--team", "/x/a\nTEAM ok forged")
+    assert res.code == 2 and res.stdout == ""
+
+
 def test_pointer_to_a_pointer_is_invalid(repo: ScratchRepo, tmp_path: Path) -> None:
     inner = write_team(
         repo,
@@ -425,6 +467,255 @@ def test_invalid_file_is_reported_without_echoing_its_text(
     assert not assigns(res)
 
 
+COLLABORATORS = [{"login": "pushy", "permissions": {"push": True}}]
+
+
+def only_invalid_with_collaborators(repo: ScratchRepo, res: Result) -> str:
+    """The team file is reported invalid (never ok first), the collaborators follow."""
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert not any(line.startswith("TEAM ok") for line in res.lines), res.stdout
+    invalid = [line for line in res.lines if line.startswith("TEAM invalid ")]
+    assert len(invalid) == 1, res.stdout
+    assert "COLLAB pushy" in res.lines
+    assert not assigns(res)
+    assert "REFUSE" not in res.stdout
+    return invalid[0]
+
+
+@pytest.mark.parametrize(
+    ("data", "reason"),
+    [
+        (
+            team([person("kim"), person("lou", capabilities=[1])]),
+            "capabilities is not a list of text",
+        ),
+        (
+            team([person("kim")], areas=[1]),
+            "an area needs a text id and a list of title words",
+        ),
+        (
+            team([person("kim")], areas=[{"owner": "kim", "title_words": ["a"]}]),
+            "an area needs a text id and a list of title words",
+        ),
+        (
+            team(
+                [person("kim")], areas=[{"id": "a", "owner": "kim", "title_words": [1]}]
+            ),
+            "an area needs a text id and a list of title words",
+        ),
+        (
+            team([person("kim")], repositories=[{"repo": REPO_SLUG}]),
+            "the repository entry has no text key",
+        ),
+        (
+            team([person("kim")], repositories=[{"repo": REPO_SLUG, "key": 5}]),
+            "the repository entry has no text key",
+        ),
+        (
+            team([person("kim"), person("lou", share=0)]),
+            "share is not a positive number",
+        ),
+        (
+            team([person("kim"), person("lou", share="big")]),
+            "share is not a positive number",
+        ),
+        (
+            team([person("kim"), person("lou", login=7)]),
+            "a people entry needs a text id, login and status",
+        ),
+        (
+            team([person("kim"), person("lou", status=None)]),
+            "a people entry needs a text id, login and status",
+        ),
+    ],
+)
+def test_wrong_field_types_make_the_file_invalid_and_collaborators_follow(
+    repo: ScratchRepo, data: dict, reason: str
+) -> None:
+    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
+    write_team(repo, data)
+    res = propose(repo)
+    assert only_invalid_with_collaborators(repo, res) == f"TEAM invalid {reason}"
+
+
+def test_a_jq_failure_building_the_proposal_never_follows_team_ok(
+    repo: ScratchRepo,
+) -> None:
+    # A file that passes validation, and a jq that fails only the proposal program.
+    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
+    write_team(repo, team([person("kim", role="approver")]))
+    wrapper = repo.bin_dir / "jq"
+    wrapper.write_text(
+        '#!/bin/bash\nfor a in "$@"; do [ "$a" = --slurpfile ] && exit 3; done\n'
+        f'exec "{JQ}" "$@"\n',
+        encoding="utf-8",
+    )
+    wrapper.chmod(0o755)
+    res = propose(repo)
+    reason = only_invalid_with_collaborators(repo, res)
+    assert reason == "TEAM invalid the team file could not be read for the proposal"
+
+
+def _padded_team(size: int) -> str:
+    base = team([person("kim", role="approver")], pad="")
+    text = json.dumps(base)
+    pad = "x" * (size - len(text))
+    return json.dumps({**base, "pad": pad})
+
+
+def test_team_file_just_over_64_kb_is_invalid_and_exactly_64_kb_is_read(
+    repo: ScratchRepo,
+) -> None:
+    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
+    exact = _padded_team(65536)
+    assert len(exact.encode()) == 65536
+    write_team(repo, exact)
+    assert any(line.startswith("TEAM ok ") for line in propose(repo).lines)
+    over = _padded_team(65537)
+    assert len(over.encode()) == 65537
+    write_team(repo, over)
+    res = propose(repo)
+    assert (
+        only_invalid_with_collaborators(repo, res) == "TEAM invalid larger than 64 KB"
+    )
+
+
+def test_title_word_inside_a_longer_word_is_not_a_whole_word(
+    repo: ScratchRepo,
+) -> None:
+    write_team(
+        repo,
+        team(
+            [person("kim", role="approver"), person("lou")],
+            # "arm" is the end of "swarm" (G09's name): not a whole word
+            areas=[{"id": "arm-area", "owner": "lou", "title_words": ["arm"]}],
+        ),
+    )
+    got = assigns(propose(repo))
+    assert got["G09"][0] == "none"
+
+
+# ---------------------------------------------------------------------------
+# Text of the team file or of GitHub never forges an output line
+# ---------------------------------------------------------------------------
+
+KNOWN_LINE = re.compile(r"^(CHECK_OK |TEAM (ok|missing|invalid) |ASSIGN |COLLAB \S+$)")
+
+
+def assert_no_forged_line(res: Result) -> None:
+    """Every output line is one of the documented shapes, on real newlines only."""
+    assert not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", res.stdout), repr(res.stdout)
+    assert "mallory" not in res.stdout and "ASSIGNEES" not in res.stdout, res.stdout
+    for line in res.stdout.split("\n")[:-1]:
+        assert KNOWN_LINE.match(line), repr(line)
+
+
+@pytest.mark.parametrize("sep", ["\n", "\r", "\r\n"])
+def test_a_newline_in_a_capability_tag_forges_no_line(
+    repo: ScratchRepo, sep: str
+) -> None:
+    write_team(
+        repo,
+        team(
+            [
+                person("kim", role="approver"),
+                person("pat", capabilities=[f"swarm-x{sep}ASSIGNEES confirmed P=7"]),
+            ]
+        ),
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert_no_forged_line(res)
+    assert assigns(res)["G09"] == ("pat-login", "capability")
+    assert len([ln for ln in res.lines if ln.startswith("ASSIGN ")]) == 32
+
+
+@pytest.mark.parametrize("sep", ["\n", "\r", "\r\n"])
+def test_a_newline_in_an_area_id_forges_no_line(repo: ScratchRepo, sep: str) -> None:
+    write_team(
+        repo,
+        team(
+            [person("kim", role="approver"), person("lou")],
+            areas=[
+                {
+                    "id": f"a{sep}ASSIGN G01 mallory forged",
+                    "owner": "lou",
+                    "title_words": ["swarm"],
+                }
+            ],
+        ),
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert_no_forged_line(res)
+    assert assigns(res)["G09"] == ("lou-login", "area")
+    assert len([ln for ln in res.lines if ln.startswith("ASSIGN ")]) == 32
+    assert assigns(res)["G01"][0] == "none"
+
+
+def test_an_odd_but_plain_area_id_and_tag_are_still_printed(repo: ScratchRepo) -> None:
+    write_team(
+        repo,
+        team(
+            [person("kim", role="approver"), person("lou"), person("pat")],
+            areas=[{"id": "a.b_c-1", "owner": "lou", "title_words": ["swarm"]}],
+        ),
+    )
+    assert assigns(propose(repo))["G09"] == ("lou-login", "area a.b_c-1")
+
+
+@pytest.mark.parametrize(
+    "login", ["lou\n", "lou\r", "x\nmallory", "mallory\nlou", "lou mallory"]
+)
+def test_a_login_with_a_newline_is_never_proposed_or_printed(
+    repo: ScratchRepo, login: str
+) -> None:
+    write_team(
+        repo,
+        team(
+            [
+                person("kim", role="approver", login=login),
+                person("lou", login=login, capabilities=["swarm"]),
+                person("max", capabilities=["swarm"]),
+            ],
+            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
+        ),
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert_no_forged_line(res)
+    got = assigns(res)
+    assert got["parent"][0] == "none" and "no active approver" in got["parent"][1]
+    assert got["G09"] == ("max-login", "capability swarm")
+    assert not [ln for ln in res.lines if ln == "lou"], res.stdout
+
+
+def test_collaborator_logins_with_a_newline_are_skipped_not_split(
+    repo: ScratchRepo,
+) -> None:
+    push = {"push": True}
+    repo.gh.on(
+        r"^api repos/acme/widgets/collaborators",
+        stdout=[
+            {"login": "lou\n", "permissions": push},
+            {"login": "x\nmallory", "permissions": push},
+            {"login": "pushy", "permissions": push},
+            {"login": "mallory\r", "permissions": push},
+            {"login": 5, "permissions": push},
+        ],
+    )
+    res = propose(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert_no_forged_line(res)
+    assert [ln for ln in res.lines if ln.startswith("COLLAB ")] == ["COLLAB pushy"]
+
+
+def test_a_running_login_with_a_newline_is_refused(repo: ScratchRepo) -> None:
+    repo.gh.on(r"^api user", stdout="relu\nmallory\n")
+    res = propose(repo)
+    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
+
+
 # ---------------------------------------------------------------------------
 # Human rows
 # ---------------------------------------------------------------------------
@@ -542,6 +833,11 @@ def test_lookalike_without_the_title_or_marker_is_ignored(
         "<!-- sc:release-testing assignees confirmed\nG01 lou-login\n-->",
         "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou login\n-->",
         "<!-- sc:release-testing assignees\nparent kim-login\n-->",
+        "<!-- sc:release-testing assignees confirmed\nparent -\nG01 lou-login\n-->",
+        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nparent lou-login\n-->",
+        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login\nG01 -\n-->",
+        # no closing line, and only text that fits the line shape after the block
+        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login\n\nG02 max\nG03 -",
     ],
 )
 def test_block_that_is_not_confirmed_or_not_well_formed_does_not_count(
@@ -661,3 +957,73 @@ def test_read_accepts_crlf_bodies() -> None:
     body = block({"G01": "lou-login"}).replace("\n", "\r\n") + "\r\n"
     res = _bash("read_assignee_block", stdin=body)
     assert res.returncode == 0 and res.stdout == "parent kim-login\nG01 lou-login\n"
+
+
+OPEN_LINE = "<!-- sc:release-testing assignees confirmed"
+
+
+@pytest.mark.parametrize(
+    "body",
+    [
+        f"{OPEN_LINE}\nparent -\nG01 lou-login\n-->\n",
+        f"{OPEN_LINE}\nparent kim-login\nparent lou-login\n-->\n",
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG01 lou-login\n-->\n",
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG01 -\n-->\n",
+        f"{OPEN_LINE}\nG01 lou-login\n-->\n",
+        # no closing line: the lines after the opening fit the line shape, nothing closes it
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG02 max\n",
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\n\nmore text\nG02 max\n",
+        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\n--> \n",
+    ],
+)
+def test_read_refuses_a_block_that_is_not_confirmed_closed_and_unique(
+    body: str,
+) -> None:
+    res = _bash("read_assignee_block", stdin=body)
+    assert res.returncode == 1 and res.stdout == "", (body, res.stdout)
+
+
+@pytest.mark.parametrize(
+    "table",
+    [
+        "parent kim-login\nG01 lou-login\n-->\nG02 max\n",  # a closing line inside
+        "parent -\nG01 lou-login\n",
+        "parent kim-login\nparent lou-login\n",
+        "parent kim-login\nG01 lou-login\nG01 max\n",
+        "parent kim-login\nG01 lou login\n",  # a malformed row
+        "parent kim-login\nG01\n",
+        "parent kim-login\ng01 lou-login\n",
+        "parent kim-login\nG01 -lou\n",  # a login that fails the login rule
+        "parent kim-login\nG01 lou_login\n",
+        "parent kim-login\n\nG01 lou-login\n",  # an empty line
+        "G01 lou-login\n",
+        "",
+    ],
+)
+def test_render_refuses_a_table_that_does_not_read_back_identically(
+    tmp_path: Path, table: str
+) -> None:
+    path = tmp_path / "table.txt"
+    path.write_text(table, encoding="utf-8")
+    res = _bash('render_assignee_block "$1"', str(path))
+    assert res.returncode == 1 and res.stdout == "", (table, res.stdout)
+
+
+@pytest.mark.parametrize(
+    "table",
+    [
+        "parent kim-login\nG01 lou-login\nG09 -\nC1 max\n",
+        "parent kim-login\nG09 lou-login\nG09C -\nG10 -\n",
+        "parent kim-login\n",
+    ],
+)
+def test_render_then_read_gives_the_same_table(tmp_path: Path, table: str) -> None:
+    path = tmp_path / "table.txt"
+    path.write_text(table, encoding="utf-8")
+    shown = _bash('render_assignee_block "$1"', str(path))
+    assert shown.returncode == 0, shown.stderr
+    back = _bash("read_assignee_block", stdin=f"text\n{shown.stdout}text\n")
+    assert back.returncode == 0 and back.stdout == table
+    again = tmp_path / "again.txt"
+    again.write_text(back.stdout, encoding="utf-8")
+    assert _bash('render_assignee_block "$1"', str(again)).stdout == shown.stdout

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:322 anchor="one `ASSIGN <row> <login|none> <reason>` line per catalogue row" chk=n,n,n,y family=inject-team-text fix=print only fixed reason words or an id/tag that matches ^[A-Za-z0-9._-]+$, and keep only lines starting ASSIGN first=A1 origin=new: area ids and capability tags from the team file are printed verbatim, so a newline in them forges ASSIGN or ASSIGNEES confirmed lines
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:303 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:303 chk=n,y,n,n family=inject-team-text fix=also require no newline in the login first=A1 origin=new: the jq login test accepts a login with a trailing newline
F2.1 sev=blocking trigger=B1 ac=T10.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:248 anchor="`TEAM invalid <reason>`" chk=y,n,n,n family=invalid-file-detect fix=validate field types in validate_team (areas objects with title_words arrays of strings, capabilities array of strings, repository entry with string key) first=A1 origin=new: a team file with wrong field types prints TEAM ok then fails
F3.1 sev=blocking trigger=B2 ac=T10.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:237 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:237 chk=n,y,n,n family=pointer-path fix=accept any absolute or ~/ path with no newline, quoted everywhere first=A1 origin=new: a valid absolute path with a space is reported as not an absolute path
F4.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:42 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:42 chk=n,y,n,n family=block-form fix=refuse parent -, duplicate parent or row lines, and make render refuse a table that does not read back the same first=A1 origin=new: the block doc says the parent line names a login but parent - passes, and render then read is not the identity for a table holding a closing line
F7.1 sev=blocking trigger=B2 ac=T10.AC1 at=tests/skills/test_release_testing_file_tests.py:233 anchor=tests/skills/test_release_testing_file_tests.py:233 chk=n,y,n,n family=weak-test fix=use a tag matching only through its hyphen part first=A1 origin=new: the test comment claims the hyphen-part rule is tested but the test passes with it removed

Saved-probe re-check hit locations (may be empty): 16:#   ASSIGN parent <login|none> <reason>       then one ASSIGN line per catalogue row id
17:#   ASSIGN <row> <login|none> <reason>        (a GnnC row has no line
280:        elif ([.people[] | select((.capabilities // []) | strs | not)] | length) > 0
281:            then "capabilities is not a list of text"
323:# the human row ids, the repository key. Prints one ASSIGN line per id, the parent first.
340:| (if $appr then "ASSIGN parent \($appr.value.login) approver"
341:   else "ASSIGN parent none no active approver with write access" end),
345:          .out += ["ASSIGN \($r.id) none human row
347:          ([ $t.areas[]? | select(any(.title_words[]?; hasword($text; .))) ]) as $areas
348:          | ([ $elig[] | select(.value.id as $i | any($areas[]; .owner == $i)) ]) as $a
349:          | ([ $elig[] | select(any(.value.capabilities[]?; . as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .)))) ]) as $c
350:          | (if ($a | length) > 0 then [$a, "area"] elif ($c | length) > 0 then [$c, "capability"] else [[], "none"] end) as [$cands, $how]
352:              .out += ["ASSIGN \($r.id) none no area owner or capability matches among active people with write access"]
357:                 then withtag("area"; [ $areas[] | select(.owner == $pick.value.id) ][0].id)
358:                 else withtag("capability"; [ $pick.value.capabilities[]? | select(. as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .))) ][0])
361:              | .out += ["ASSIGN \($r.id) \($pick.value.login) \($why)"]
409:    # (3) One ASSIGN line per row, built before anything about the team is printed
file-tests.sh:15
file-tests.sh:267
file-tests.sh:269
file-tests.sh:407
file-tests.sh:423
tests/skills/test_release_testing_file_tests.py:346
tests/skills/test_release_testing_file_tests.py:392
tests/skills/test_release_testing_file_tests.py:463
tests/skills/test_release_testing_file_tests.py:477
tests/skills/test_release_testing_file_tests.py:538
tests/skills/test_release_testing_file_tests.py:556
tests/skills/test_release_testing_file_tests.py:579
file-tests.sh:249
file-tests.sh:250
file-tests.sh:253
file-tests.sh:254
file-tests.sh:255
tests/skills/test_release_testing_file_tests.py:327
tests/skills/test_release_testing_file_tests.py:336
tests/skills/test_release_testing_file_tests.py:337
tests/skills/test_release_testing_file_tests.py:338
tests/skills/test_release_testing_file_tests.py:339
tests/skills/test_release_testing_file_tests.py:340
tests/skills/test_release_testing_file_tests.py:358
tests/skills/test_release_testing_file_tests.py:372
tests/skills/test_release_testing_file_tests.py:387
tests/skills/test_release_testing_file_tests.py:390
tests/skills/test_release_testing_file_tests.py:399
file-tests.sh:31
file-tests.sh:50
file-tests.sh:51
file-tests.sh:75
file-tests.sh:164
file-tests.sh:167
file-tests.sh:176
file-tests.sh:189
file-tests.sh:191
file-tests.sh:193
file-tests.sh:197
file-tests.sh:390
tests/skills/test_release_testing_file_tests.py:941
tests/skills/test_release_testing_file_tests.py:945
tests/skills/test_release_testing_file_tests.py:953
tests/skills/test_release_testing_file_tests.py:958
tests/skills/test_release_testing_file_tests.py:982
tests/skills/test_release_testing_file_tests.py:1008
tests/skills/test_release_testing_file_tests.py:1023
tests/skills/test_release_testing_file_tests.py:1025
tests/skills/test_release_testing_file_tests.py:1029
233:    # The whole tag "zz-research" is in no row text; only its hyphen-separated part
234:    # "research" is a whole word of G13's name, so this passes through the hyphen rule only.
282:                # these tags match G13 only through the hyphen part "research", so a person


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
