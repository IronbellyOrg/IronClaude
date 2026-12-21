f592cc26a7d8b8ae6da67982eb2b330d82206d04
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T3.AC1, T3.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 3: Remove the assignment machinery from `file-tests.sh`, `common.sh` and the templates

In `<skill>/scripts/file-tests.sh` delete: `cmd_propose` and its dispatch entry, `resolve_team`, `validate_team`, `PROPOSE_JQ`, `REPO_ENTRY_JQ`, `collaborator_logins`, `print_collaborators`, `expand_home`, `read_assignee_block`, `render_assignee_block`, `check_assignees`, `parent_login`, the `BLOCK_*` and `TEAM_*` and `ASSIGN_*` variables, and the header text that describes them (propose, the assignee block, `ASSIGNEES confirmed`, `--assignees`, `--team`). `cmd_open` no longer reads or requires an assignee block: on the new-parent path it fills the template, creates the parent and runs the settings pass; `--commit` is required when no parent exists, as today. `settings_pass` always passes `--no-assign` (its `login` argument goes). `cmd_rows` no longer reads the block or refuses `no_assignees`. The parent is still found by `find_candidates` (title, marker, author). `open` and `rows` no longer accept `--assignees`, and no subcommand accepts `--team`.

In `<skill>/scripts/common.sh` delete `TEAM_ARG`, `ASSIGNEES_ARG`, `TABLE`, `MISSING_ROWS`, `lookup_login`, the `team` and `assignees` cases of `parse_flags` and the `login` field that `append_row` puts in each row (`record.sh` calls `expand_rows` and reads no login). In `<skill>/templates/parent-body.md` delete the `{{ASSIGNEES}}` line; delete the file `<skill>/templates/assignees.md`.

Acceptance criteria:
- `file-tests.sh` has the subcommands `open` and `rows` only; `propose`, `--team` and `--assignees` print the usage error.
- Every settings call of `open` and `rows` carries `--no-assign` and no `--assignee`; `rows` files a row without any assignee table in the parent.
- `common.sh` and `file-tests.sh` hold no word `assignee`, `TEAM_` or `lookup_login` except in the `--no-assign` flag name; `record.sh` still builds the rows (its tests pass in Task 4).
- `<skill>/templates/assignees.md` no longer exists and `parent-body.md` holds no slot `{{ASSIGNEES}}`.

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: f592cc26a7d8b8ae6da67982eb2b330d82206d04
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index be76eced9..8f65e811c 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -30,8 +30,6 @@ BASELINE_ARG=""
 COMMIT=""
 PARENT_ARG=""
 PR=""
-TEAM_ARG=""
-ASSIGNEES_ARG=""
 ROW_ARG=""
 FILE_ARG=""
 DECISION=""
@@ -59,12 +57,10 @@ UPSTREAM='superclaude-org/superclaude_framework'
 
 # The row expansion (expand_rows and what it calls).
 ROWS_JSON='[]'  # the expanded rows: one object per issue to file
-TABLE=""        # the lines '<row> <login|->' of the parent's assignee block
-MISSING_ROWS="" # row ids with no line in the assignee block
 STEP_TEXT=""    # the text of the step file last read by load_steps
 declare -A STEP_CACHE=()
 # the row being built (set by expand_rows, read by append_row)
-R_ID="" R_KEY="" R_CHECK="" R_STEPS="" R_COVERS="" R_PATHS="" R_SAFETY="" R_CX="" R_PRIO=""
+R_ID="" R_CHECK="" R_STEPS="" R_COVERS="" R_PATHS="" R_SAFETY="" R_CX="" R_PRIO=""
 R_RUNNER="" R_TIERS="" R_TESTS="" R_ENTRIES="" R_HUMAN=0
 
 # ---------------------------------------------------------------------------
@@ -93,7 +89,7 @@ parse_flags() {
     SEEN_FLAGS=" "
     while [ $# -gt 0 ]; do
         case "$1" in
-            --development | --staging | --release | --baseline | --commit | --parent | --pr | --team | --assignees | --row | --file | --decision | --repo | --head | --follow-up | --coder-repo | --coder-workflow | --coder-ref) ;;
+            --development | --staging | --release | --baseline | --commit | --parent | --pr | --row | --file | --decision | --repo | --head | --follow-up | --coder-repo | --coder-workflow | --coder-ref) ;;
             *) usage_error "unknown argument: $1" ;;
         esac
         name=${1#--}
@@ -125,10 +121,6 @@ parse_flags() {
                 [[ "$value" != -* ]] || usage_error "--file needs a file path"
                 [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--file holds a control character"
                 ;;
-            team | assignees)
-                [[ "$value" != -* ]] || usage_error "--$name needs a file path"
-                [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--$name holds a control character"
-                ;;
             parent)
                 [[ "$value" =~ ^[0-9]+$ ]] || usage_error "--parent needs an issue number"
                 ;;
@@ -162,8 +154,6 @@ parse_flags() {
             commit) COMMIT=$value ;;
             parent) PARENT_ARG=$value ;;
             pr) PR=$value ;;
-            team) TEAM_ARG=$value ;;
-            assignees) ASSIGNEES_ARG=$value ;;
             row) ROW_ARG=$value ;;
             file) FILE_ARG=$value ;;
             decision) DECISION=$value ;;
@@ -395,30 +385,9 @@ criteria_text() {
     printf '%s' "${out%$'\n'}"
 }
 
-# lookup_login <id> <key>: the login of the row's own line of the block, else of the line of
-# <key> (the group of a GnnC row); returns 1 when neither line exists.
-lookup_login() {
-    local k v own="" grp=""
-    while read -r k v; do
-        [ "$k" != "$1" ] || own=$v
-        [ "$k" != "$2" ] || grp=$v
-    done <<<"$TABLE"
-    if [ -n "$own" ]; then
-        printf '%s\n' "$own"
-    elif [ -n "$grp" ]; then
-        printf '%s\n' "$grp"
-    else
-        return 1
-    fi
-}
-
 # append_row: adds the row held by the R_ variables to ROWS_JSON.
 append_row() {
-    local login crit
-    if ! login=$(lookup_login "$R_ID" "$R_KEY"); then
-        login="-"
-        [ "$R_HUMAN" = 1 ] || MISSING_ROWS="$MISSING_ROWS $R_ID"
-    fi
+    local crit
     crit=$(criteria_text <<<"$R_ENTRIES")
     [ -n "$crit" ] || crit="- [ ] The step file has no step of this tier for the row: say so in the RESULT note."
     # The criteria text grows with the steps of the row, more than one command-line argument
@@ -426,10 +395,10 @@ append_row() {
     ROWS_JSON=$(jq -c --arg id "$R_ID" --arg check "$R_CHECK" --arg steps "$R_STEPS" \
         --arg covers "$R_COVERS" --arg paths "$R_PATHS" --arg safety "$R_SAFETY" \
         --arg cx "$R_CX" --arg prio "$R_PRIO" --arg runner "$R_RUNNER" --arg tiers "$R_TIERS" \
-        --arg tests "$R_TESTS" --rawfile crit <(printf '%s' "$crit") --arg login "$login" --arg human "$R_HUMAN" \
+        --arg tests "$R_TESTS" --rawfile crit <(printf '%s' "$crit") --arg human "$R_HUMAN" \
         '. + [{id: $id, check: $check, steps: $steps, covers: $covers, paths: $paths,
                safety: $safety, complexity: $cx, priority: $prio, runner: $runner, tiers: $tiers,
-               tests: $tests, criteria: $crit, login: $login, human: $human}]' \
+               tests: $tests, criteria: $crit, human: $human}]' \
         <<<"$ROWS_JSON") || refuse gh_failed "jq failed while expanding the catalogue"
 }
 
@@ -448,7 +417,7 @@ expand_rows() {
         load_steps "$steps"
         R_HUMAN=0
         ! jq -e --arg id "$id" 'index($id) != null' <<<"$humans" >/dev/null 2>&1 || R_HUMAN=1
-        R_KEY=$id R_STEPS=$steps R_SAFETY=$safety
+        R_STEPS=$steps R_SAFETY=$safety
         R_COVERS=$(neutral "${covers:-$name}")
         R_PATHS=$(neutral "${paths:-none}")
         R_PRIO=high
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
index d56845310..3a001c69e 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -1,49 +1,29 @@
 #!/bin/bash
 # file-tests.sh: the parent issue and one issue per test of a release candidate.
 #
-# Usage   : file-tests.sh propose --commit <X> --development <role value> --staging <role value>
-#                                 --release <role value> [--team <file>]
-#           file-tests.sh open [--commit <X>] [--assignees <file>] --development <role value>
-#                              --staging <role value> --release <role value>
+# Usage   : file-tests.sh open [--commit <X>] --development <role value> --staging <role value>
+#                              --release <role value>
 #           file-tests.sh rows --parent <P> --commit <X> --development <role value>
 #                              --staging <role value> --release <role value>
 # Roles  : the three role arguments have no default and no file path; a missing one is a
-#           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
+#           usage error. The values come from the caller (preflight.sh reads the identity
 #           file); this script never reads it and types no branch name. The remote is the
 #           typed word origin; <R> (owner/repo) is read from the URL of origin.
-# Output  : propose prints, one stdout line each:
-#   ASSIGNEES confirmed P=<n>                 the open candidate parent already holds the
-#                                             confirmed assignee block: nothing else is done
-#   <the stdout of promote.sh check>          a refusal of check (exit 1) or CHECK_OK (then on)
-#   TEAM ok <path> | TEAM missing <path> | TEAM invalid <reason>
-#   ASSIGN parent <login|none> <reason>       then one ASSIGN line per catalogue row id
-#   ASSIGN <row> <login|none> <reason>        (a GnnC row has no line: it takes its group's)
-#   COLLAB <login>                            only when the team file is missing or invalid:
-#                                             each collaborator with push permission
-#   REFUSE <token>: <what to do>              exit 1
-#   usage text on stderr only                 exit 2
-# Tokens  : candidate_open (two open candidate parents), git_old gh_failed no_origin
-#           upstream_origin (generic), and whatever promote.sh check refuses.
-# Contract: propose is read-only. Its gh calls are 'gh api user', one 'gh issue list' and, for
-#           a missing team file, 'gh api repos/<R>/collaborators --paginate'; its git calls
-#           are 'git remote get-url origin', 'git show <X>:<step file>' and what promote.sh
-#           check does (a fetch of the remote-tracking copies). It reads no stdin.
+# Issues : every issue, the parent included, is filed unassigned (the settings helper gets
+#           --no-assign). The parent is found by title, candidate marker and author.
 #
 # OPEN (D4.2, D4.5, D4.6): the lock and the state of a run, one open candidate parent issue.
 #   It reads the running login, lists the open issues and keeps the candidate parents of that
 #   login (title '[RELEASE TEST] candidate ', the candidate marker, author = the login).
 #   - one parent, the same X (or no --commit): the settings pass runs on it again (a first pass
 #     that failed is finished here), the read-backs run, and PARENT <P> X=<X> state=open is
-#     printed. The assignee block of the parent body is the only source of the parent's
-#     assignee; --assignees is not read. No block: REFUSE no_assignees.
+#     printed.
 #   - one parent, another X: REFUSE candidate_open P=<P> X=<X> (the open parent's X), exit 1.
 #   - two parents: REFUSE candidate_open: <both, with their X>, exit 1.
 #   - no parent: --commit is needed (usage error otherwise); promote.sh check runs first (its
-#     refusal is printed and stops here, nothing written); --assignees is needed (REFUSE
-#     no_assignees, also for a file that is not a well-formed table); every login of the file
-#     must be a collaborator with push permission (REFUSE assignee_refused naming the logins);
-#     the issue type Task and the label enhancement must exist in the repository (REFUSE
-#     gh_failed otherwise, before anything is written); then the one write of this script,
+#     refusal is printed and stops here, nothing written); the issue type Task and the label
+#     enhancement must exist in the repository (REFUSE gh_failed otherwise, before anything is
+#     written); then the one write of this script,
 #       gh issue create --repo <R> --type Task --label enhancement --title
 #           "[RELEASE TEST] candidate <sha7>" --body-file <templates/parent-body.md filled>
 #     the settings pass, the read-backs and PARENT <P> X=<X> state=new.
@@ -54,14 +34,14 @@
 #   usage text on stderr only                 exit 2
 #   Exit 0 only with no UNSET line. UNSET items: type, label (also the watcher's trigger label
 #   being present), body (the candidate marker, the closing marker, a heading), the helper's
-#   own items (assignee, Complexity, Priority, Status, Project, Iteration current ...) and
+#   own items (Complexity, Priority, Status, Project, Iteration current ...) and
 #   settings (the helper ended without 'prepare: complete': e.g. an installed helper without the
 #   new flags, which exits 2).
 # Settings: one call of issue_prepare.py per issue (D4.5), made with
 #       uv run --no-project python <issue_prepare.py> --repo <R> --issue <P> --no-label
-#           --assignee <login> --priority high --complexity complex --status backlog
+#           --no-assign --priority high --complexity complex --status backlog
 #           --iteration current --membership-reads 3 --out <file>
-#           (the parent is High and Complex, assigned to the 'parent' line of the block).
+#           (the parent is High and Complex).
 #   The helper is found at ~/.claude/skills/sc-issue-protocol/scripts/ first, then at the
 #   project .claude/skills/sc-issue-protocol/scripts/ copy. The script reads the helper's
 #   lines and not its exit code: every 'not set:' line, and a last line other than
@@ -69,25 +49,22 @@
 # Test-only: the environment variable RELEASE_TESTING_PREPARE_SCRIPT replaces the search for
 #   issue_prepare.py. It is read from the environment only and exists for the tests.
 # Contract: open writes nothing but the one issue (gh issue create) and what the helper writes
-#   (its own calls); its other gh calls are reads: 'gh api user', 'gh issue list', 'gh api
-#   repos/<R>/collaborators --paginate', 'gh api repos/<R>/issue-types', 'gh label list',
-#   'gh issue view'. Values reach the issue body through bash, never through a sed or awk
-#   program.
+#   (its own calls); its other gh calls are reads: 'gh api user', 'gh issue list',
+#   'gh api repos/<R>/issue-types', 'gh label list', 'gh issue view'. Values reach the issue
+#   body through bash, never through a sed or awk program.
 #
 # ROWS (D4.3, D4.4, D4.5, D4.6): one sub-issue of the candidate parent for every row of the
 #   catalogue. The parent is found as in open (an open candidate parent of the running login),
 #   and its X must start with --commit (else REFUSE candidate_open P=<P> X=<X>). Before anything
-#   is created it is refused when the parent has no assignee block (no_assignees; also a row
-#   with no line in the block, a human row excepted), when a step file cannot be read at X
-#   (no_steps), when the catalogue is malformed (bad_catalogue) or expands to more than 100 rows
-#   (too_many_rows), when the parent is not an open candidate parent of the login (no_parent),
-#   and when the issue type Test, the label enhancement or the helper is missing.
+#   is created it is refused when a step file cannot be read at X (no_steps), when the
+#   catalogue is malformed (bad_catalogue) or expands to more than 100 rows (too_many_rows),
+#   when the parent is not an open candidate parent of the login (no_parent), and when the
+#   issue type Test, the label enhancement or the helper is missing.
 #   Expansion: a group row Gnn becomes Gnn (the Tier A and B entries of its step file, run by an
 #   agent) and, when the step file at X has a '#### ' entry under '### Tier C', GnnC (the Tier C
 #   entries, run in a live session, Complexity Complex). Every other row is taken as it is, with
-#   the entry '#### row: <id>' of its step file. A row is human by the rule of propose
-#   (human_rows): it is left unassigned unless the block names a person, its Runner line is
-#   human, its title carries '(human)' and its Complexity is Complex.
+#   the entry '#### row: <id>' of its step file. A row is human by the rule of human_rows in
+#   common.sh: its Runner line is human, its title carries '(human)' and its Complexity is Complex.
 #   Per row: the sub-issues of the parent (gh api repos/<R>/issues/<P>/sub_issues --paginate),
 #   only those written by the running login, are searched for the line
 #   '<!-- sc:release-testing row=<id> parent=<P> -->'; found: 'EXISTS <id> #<n>'; else
@@ -96,7 +73,7 @@
 #   and 'FILED <id> #<n>'. After the last create the list is read once more: a created row that
 #   is not listed prints 'orphan <id> #<n>: ...' (a person attaches it BEFORE a rerun, or the
 #   rerun files a duplicate; there is no repair). Then a second pass over every row (found or
-#   created): the settings helper once (--no-label, --assignee <login> or --no-assign,
+#   created): the settings helper once (--no-label, --no-assign,
 #   --priority urgent for a safety row else high, --complexity, --status backlog, --iteration
 #   current), the read-backs of open (type Test, label, no trigger label, body), and
 #   'SET <id> #<n> ok' or one 'UNSET <id> #<n> <item>: <reason>' per failed item. A failed set
@@ -120,30 +97,6 @@
 #   'gh label list', 'gh pr list', 'gh api repos/<R>/issues/<P>/sub_issues --paginate',
 #   'gh issue view'; its git calls are 'git remote get-url origin' and 'git show <X>:<file>'.
 #
-# THE ASSIGNEE BLOCK (D4.6): the one text form that open (Task 11) writes into the parent
-# body and that rows (Task 12) and propose read back. It is the only copy of that form;
-# render_assignee_block and read_assignee_block below are its writer and its reader.
-#
-#   <!-- sc:release-testing assignees confirmed
-#   parent <login>
-#   G01 <login|->
-#   G02 -
-#   ...
-#   -->
-#
-#   - the first line is exactly the text above; the last line is exactly -->; the 'confirmed'
-#     word on the first line is the marker that makes propose print ASSIGNEES confirmed;
-#   - one line 'parent <login>' (the person the parent is assigned to, required; a '-' is not
-#     accepted there) and one line '<row> <login|->' per row id, '-' meaning unassigned (a
-#     human row, or nobody chosen); no 'parent' line and no row line appears twice;
-#   - <row> is a catalogue id (G01, C1, ...). A row id of the form GnnC (the Tier C row of
-#     group Gnn) takes the line of Gnn unless the block has a line for GnnC itself;
-#   - a block that is not closed, has no parent line, has a '-' or a second parent line, has
-#     a row line twice or holds another line shape is not confirmed. The block sits alone on
-#     its own lines in the parent body (the template slot {{ASSIGNEES}}); text around it is
-#     ignored. render_assignee_block refuses (returns 1, prints nothing) a table that
-#     read_assignee_block would not give back unchanged.
-#
 # Helpers shared with the other scripts (usage_error, refuse, origin_repo, need_set, parse_flags,
 # clip, make_work, catalogue_rows, find_candidates, read_subs, found_number, expand_rows and what
 # expand_rows calls) are in common.sh next to this file and are sourced from there.
@@ -154,20 +107,13 @@ SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
 # shellcheck source=common.sh
 . "$SELF_DIR/common.sh"
 USAGE_LINES=(
-    'usage: file-tests.sh propose --commit <X> --development <role value> --staging <role value> --release <role value> [--team <file>]'
-    '       file-tests.sh open [--commit <X>] [--assignees <file>] --development <role value> --staging <role value> --release <role value>'
+    'usage: file-tests.sh open [--commit <X>] --development <role value> --staging <role value> --release <role value>'
     '       file-tests.sh rows --parent <P> --commit <X> --development <role value> --staging <role value> --release <role value>'
 )
 
-TEAM_PATH=""
-TEAM_STATE=""
-TEAM_WHY=""
 PREPARE=""  # the settings helper issue_prepare.py
 UNSETS=0    # the number of UNSET lines printed by open
-COLLAB_LOGINS=""  # newline-separated logins of the collaborators with push permission
-TEMPLATE=""     # the text of templates/parent-body.md
-ASSIGN_BLOCK="" # the assignee block rendered from --assignees
-ASSIGN_TABLE="" # the lines '<row> <login|->' of that block
+TEMPLATE="" # the text of templates/parent-body.md
 UNSET_WHO="parent" # what an UNSET line names: parent, or '<id> #<n>' for a row
 ISSUE_N=""      # the number read from the URL printed by gh issue create
 
@@ -177,237 +123,6 @@ PARENT_LABEL='enhancement'
 TRIGGER_LABEL='issue-watch:trigger'
 CLOSING_MARKER='<!-- sc:issue:create template=issue-feature-simple -->'
 
-BLOCK_OPEN='<!-- sc:release-testing assignees confirmed'
-BLOCK_CLOSE='-->'
-BLOCK_LINE_RE='^(parent|[A-Z][A-Za-z0-9]*) ([A-Za-z0-9][A-Za-z0-9-]*|-)$'
-
-# ---------------------------------------------------------------------------
-# The assignee block (see the comment block at the top of the file)
-# ---------------------------------------------------------------------------
-
-# read_assignee_block: stdin = an issue body. Prints the lines '<row> <login|->' of the first
-# confirmed block (the 'parent' line first, in file order) and returns 0; returns 1, printing
-# nothing, when there is no confirmed, closed and well-formed block with a parent line.
-read_assignee_block() {
-    local lines line has_parent=0 seen=" "
-    # The awk program reads to the end of its input (no exit at the closing line): an early exit
-    # would make the writer of the pipe (jq, printf) die of SIGPIPE, which pipefail reports.
-    lines=$(tr -d '\r' | awk -v first="$BLOCK_OPEN" -v last="$BLOCK_CLOSE" '
-        !done && !inb && $0 == first { inb = 1; next }
-        inb && $0 == last { done = 1; inb = 0; next }
-        inb { buf = buf $0 "\n" }
-        END { if (done) printf "%s", buf }') || return 1
-    [ -n "$lines" ] || return 1
-    while IFS= read -r line; do
-        [[ "$line" =~ $BLOCK_LINE_RE ]] || return 1
-        case "$line" in
-            "parent -") return 1 ;;
-            parent\ *) has_parent=1 ;;
-        esac
-        # no 'parent' line and no row appears twice
-        case "$seen" in *" ${line%% *} "*) return 1 ;; esac
-        seen="$seen${line%% *} "
-    done <<<"$lines"
-    [ "$has_parent" -eq 1 ] || return 1
-    printf '%s\n' "$lines"
-}
-
-# render_assignee_block <file of '<row> <login|->' lines, with the 'parent <login>' line>:
-# prints the block. Refuses (returns 1, prints nothing) a table that does not read back
-# identically through read_assignee_block (a '-->' line, 'parent -', a repeated line, a
-# malformed row, a login that fails the login rule).
-render_assignee_block() {
-    local body table back
-    table=$(tr -d '\r' <"$1") || return 1
-    body=$(printf '%s\n%s\n%s\n' "$BLOCK_OPEN" "$table" "$BLOCK_CLOSE") || return 1
-    back=$(printf '%s\n' "$body" | read_assignee_block) || return 1
-    [ "$back" = "$table" ] || return 1
-    printf '%s\n' "$body"
-}
-
-# ---------------------------------------------------------------------------
-# propose
-# ---------------------------------------------------------------------------
-
-# expand_home <path>: a leading ~/ becomes the home folder.
-expand_home() {
-    case "$1" in
-        "~/"*) printf '%s\n' "$HOME/${1#\~/}" ;;
-        *) printf '%s\n' "$1" ;;
-    esac
-}
-
-# resolve_team: TEAM_PATH, TEAM_STATE (ok, missing or invalid) and TEAM_WHY (the reason of
-# invalid).
-resolve_team() {
-    local path
-    path=$(expand_home "${TEAM_ARG:-$HOME/.config/superclaude/iteration-plan.json}")
-    TEAM_PATH=$path
-    if [ ! -e "$path" ]; then
-        TEAM_STATE=missing
-        return 0
-    fi
-    TEAM_STATE=invalid
-    [ -f "$path" ] || { TEAM_WHY="not a regular file"; return 0; }
-    [ "$(wc -c <"$path" 2>/dev/null)" -le 65536 ] 2>/dev/null || { TEAM_WHY="larger than 64 KB"; return 0; }
-    jq -e 'type == "object"' "$path" >/dev/null 2>&1 || { TEAM_WHY="not a JSON object"; return 0; }
-    TEAM_STATE=ok
-}
-
-# The repository entries of the team file for the repository $repo (a jq program piece).
-REPO_ENTRY_JQ='[.repositories[] | select(type == "object" and ((.repo | type) == "string") and (.repo | ascii_downcase) == ($repo | ascii_downcase))]'
-
-# validate_team: sets TEAM_STATE to invalid with TEAM_WHY, or leaves ok. Checks the shapes
-# and types propose reads later, and prints no text of the file (the reasons are fixed words).
-validate_team() {
-    local why
-    why=$(jq -r --arg repo "$R" '
-        def strs: type == "array" and all(.[]; type == "string");
-        if .schema != "iteration-plan/1" then "schema is not iteration-plan/1"
-        elif (.repositories | type) != "array" then "repositories is not a list"
-        elif (.people | type) != "array" then "people is not a list"
-        elif ((.areas // []) | type) != "array" then "areas is not a list"
-        elif ([.people[] | type == "object"] | all | not) then "a people entry is not an object"
-        elif ([.people[] | select(([.id, .login, .status | type == "string"] | all) | not)] | length) > 0
-            then "a people entry needs a text id, login and status"
-        elif ([.people[] | select((.capabilities // []) | strs | not)] | length) > 0
-            then "capabilities is not a list of text"
-        elif ([.people[] | select(.share != null and ((.share | type) != "number" or .share <= 0))] | length) > 0
-            then "share is not a positive number"
-        elif ([(.areas // [])[] | select(type != "object" or (.id | type) != "string" or (.title_words | strs | not))] | length) > 0
-            then "an area needs a text id and a list of title words"
-        elif ('"$REPO_ENTRY_JQ"' | length) == 0 then "no repository entry for " + $repo
-        elif ('"$REPO_ENTRY_JQ"'[0].key | type) != "string" then "the repository entry has no text key"
-        else "" end' "$TEAM_PATH" 2>/dev/null) || why="not readable as JSON"
-    if [ -n "$why" ]; then
-        TEAM_STATE=invalid
-        TEAM_WHY=$why
-    fi
-}
-
-# The proposal rule of D4.6, as one jq program. Inputs: the team file ($team), the rows,
-# the human row ids, the repository key. Prints one ASSIGN line per id, the parent first.
-PROPOSE_JQ='
-def esc: gsub("(?<c>[^a-zA-Z0-9 ])"; "\\" + .c);
-def hasword($text; $w): ($w | type) == "string" and ($w | length) > 0
-    and ($text | test("(^|[^a-zA-Z0-9])" + ($w | esc) + "([^a-zA-Z0-9]|$)"; "i"));
-def share: (.value.share | if type == "number" and . > 0 then . else 1 end);
-# No text of the team file is printed unless it passes one of these two (so none can hold a
-# newline: \A and \z match only the ends of the whole text, unlike ^ and $).
-def okname: type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z");
-def withtag($kind; $v): if ($v | type) == "string" and ($v | test("\\A[A-Za-z0-9._-]+\\z"))
-    then $kind + " " + $v else $kind end;
-$team[0] as $t | ($rows[0]) as $rows | ($humans[0]) as $humans
-| [ $t.people | to_entries[]
-    | select(.value.status == "active"
-             and (((.value.access? // {})[$key]?) == "write")
-             and (.value.login? | okname)) ] as $elig
-| ([ $elig[] | select(.value.role == "approver") ][0]) as $appr
-| (if $appr then "ASSIGN parent \($appr.value.login) approver"
-   else "ASSIGN parent none no active approver with write access" end),
-  ( reduce $rows[] as $r ({n: {}, out: []};
-      ($r.name + " " + $r.covers + " " + $r.paths) as $text
-      | if ($humans | index($r.id)) != null then
-          .out += ["ASSIGN \($r.id) none human row: a person step, name one"]
-        else
-          ([ $t.areas[]? | select(any(.title_words[]?; hasword($text; .))) ]) as $areas
-          | ([ $elig[] | select(.value.id as $i | any($areas[]; .owner == $i)) ]) as $a
-          | ([ $elig[] | select(any(.value.capabilities[]?; . as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .)))) ]) as $c
-          | (if ($a | length) > 0 then [$a, "area"] elif ($c | length) > 0 then [$c, "capability"] else [[], "none"] end) as [$cands, $how]
-          | if ($cands | length) == 0 then
-              .out += ["ASSIGN \($r.id) none no area owner or capability matches among active people with write access"]
-            else
-              (.n) as $n
-              | ($cands | sort_by([((($n[.key | tostring] // 0)) / share), .key]) | .[0]) as $pick
-              | (if $how == "area"
-                 then withtag("area"; [ $areas[] | select(.owner == $pick.value.id) ][0].id)
-                 else withtag("capability"; [ $pick.value.capabilities[]? | select(. as $tag | ([$tag] + ($tag | split("-"))) | any(.[]; hasword($text; .))) ][0])
-                 end) as $why
-              | .n[$pick.key | tostring] = (($n[$pick.key | tostring] // 0) + 1)
-              | .out += ["ASSIGN \($r.id) \($pick.value.login) \($why)"]
-            end
-        end
-    ) | .out[] )'
-
-# collaborator_logins: COLLAB_LOGINS = the logins (one per line) of the collaborators with push
-# permission. Call it directly, never in a $(...), so that its refusal ends the script.
-collaborator_logins() {
-    local out
-    out=$(gh api "repos/$R/collaborators" --paginate </dev/null 2>&1) ||
-        refuse gh_failed "gh api repos/$R/collaborators failed: ${out:-no message}"
-    # the login test is in jq (\A and \z): a login with a newline in it is skipped, never split
-    COLLAB_LOGINS=$(jq -r '.[]? | select((.permissions.push == true or .permissions.admin == true)
-                         and (.login | type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z")))
-                | .login' <<<"$out" 2>/dev/null)
-}
-
-# print_collaborators: COLLAB <login> for each collaborator with push permission.
-print_collaborators() {
-    local login
-    collaborator_logins
-    while IFS= read -r login; do
-        [ -z "$login" ] || printf 'COLLAB %s\n' "$login"
-    done <<<"$COLLAB_LOGINS"
-    return 0
-}
-
-cmd_propose() {
-    local n out rc line key rows humans proposal
-    parse_flags "commit development staging release team" "$@"
-    need_set commit development staging release
-    origin_repo
-
-    # (1) An open parent of this login that already holds the confirmed block: stop, no check.
-    find_candidates
-    n=$(jq 'length' <<<"$CAND")
-    if [ "$n" -gt 1 ]; then
-        refuse candidate_open "more than one open candidate parent of $ME: $(jq -r '[.[] | "#\(.number)"] | join(", ")' <<<"$CAND"); a person closes the extra one."
-    fi
-    if [ "$n" -eq 1 ] && jq -r '.[0].body // ""' <<<"$CAND" | read_assignee_block >/dev/null; then
-        printf 'ASSIGNEES confirmed P=%s\n' "$(jq -r '.[0].number' <<<"$CAND")"
-        return 0
-    fi
-
-    # Otherwise the check runs first, so a refusal stops before anyone is asked.
-    out=$(bash "$SELF_DIR/promote.sh" check --commit "$COMMIT" --development "$DEV" --staging "$STG" --release "$REL" </dev/null)
-    rc=$?
-    printf '%s\n' "$out"
-    [ "$rc" -eq 0 ] || exit "$rc"
-    line=${out##*$'\n'}
-    X=${line#CHECK_OK commit=}
-    X=${X%% *}
-    [[ "$X" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "promote.sh check printed no CHECK_OK line"
-
-    # (2) The team file.
-    resolve_team
-    [ "$TEAM_STATE" != ok ] || validate_team
-
-    # (3) One ASSIGN line per row, built before anything about the team is printed: a jq
-    # failure here makes the file invalid (fixed reason) and never follows a 'TEAM ok'.
-    if [ "$TEAM_STATE" = ok ]; then
-        rows=$(catalogue_rows) || { printf '%s\n' "$rows"; exit 1; }
-        humans=$(human_rows "$rows")
-        key=$(jq -r --arg repo "$R" "$REPO_ENTRY_JQ"' | .[0].key' "$TEAM_PATH")
-        # The rows grow with the catalogue, more than one command-line argument can carry
-        # (131072 bytes on Linux), so jq reads them (and the human-row list) from files.
-        proposal=$(jq -r -n --slurpfile team "$TEAM_PATH" --slurpfile rows <(printf '%s' "$rows") \
-            --slurpfile humans <(printf '%s' "$humans") --arg key "$key" "$PROPOSE_JQ" 2>/dev/null) || {
-            TEAM_STATE=invalid
-            TEAM_WHY="the team file could not be read for the proposal"
-        }
-    fi
-    case "$TEAM_STATE" in
-        ok) printf 'TEAM ok %s\n' "$TEAM_PATH" ;;
-        missing) printf 'TEAM missing %s\n' "$TEAM_PATH" ;;
-        *) printf 'TEAM invalid %s\n' "$TEAM_WHY" ;;
-    esac
-    if [ "$TEAM_STATE" != ok ]; then
-        print_collaborators
-        return 0
-    fi
-    printf '%s\n' "$proposal"
-}
-
 # ---------------------------------------------------------------------------
 # open
 # ---------------------------------------------------------------------------
@@ -440,29 +155,14 @@ find_prepare_script() {
         refuse gh_failed "cannot find issue_prepare.py under ~/.claude/skills/sc-issue-protocol/scripts/ or the project .claude/skills/sc-issue-protocol/scripts/; nothing was written"
 }
 
-# parent_login: stdin = the lines '<row> <login|->'; prints the login of the 'parent' line.
-parent_login() {
-    local key value found=""
-    # reads to the end of its input: an early return would make the writer die of SIGPIPE
-    while read -r key value; do
-        if [ "$key" = parent ] && [ -z "$found" ]; then
-            found=$value
-        fi
-    done
-    [ -n "$found" ] || return 1
-    printf '%s\n' "$found"
-}
-
-# settings_pass <issue> <login|-> <priority> <complexity>: the one helper call of D4.5 for one
-# issue ('-' as the login is --no-assign), then its lines are read (its exit code is not):
-# each 'not set:' line is an UNSET, and so is a last line other than 'prepare: complete' when
-# no 'not set:' line already says what failed.
+# settings_pass <issue> <priority> <complexity>: the one helper call of D4.5 for one issue
+# (always --no-assign), then its lines are read (its exit code is not): each 'not set:' line is
+# an UNSET, and so is a last line other than 'prepare: complete' when no 'not set:' line
+# already says what failed.
 settings_pass() {
-    local n=$1 login=$2 priority=$3 complexity=$4 out rc line last="" found=0 err why
-    local -a who=(--assignee "$login")
-    [ "$login" != "-" ] || who=(--no-assign)
+    local n=$1 priority=$2 complexity=$3 out rc line last="" found=0 err why
     out=$(uv run --no-project python "$PREPARE" --repo "$R" --issue "$n" --no-label \
-        "${who[@]}" --priority "$priority" --complexity "$complexity" --status backlog \
+        --no-assign --priority "$priority" --complexity "$complexity" --status backlog \
         --iteration current --membership-reads 3 --out "$WORK/prepare-$n.json" \
         </dev/null 2>"$WORK/prepare.err")
     rc=$?
@@ -562,32 +262,6 @@ read_template() {
     TEMPLATE=${TEMPLATE%x}
 }
 
-# check_assignees: ASSIGN_BLOCK = the block rendered from the --assignees file, after it was
-# validated through the one reader and every login (and the parent's) was found among the
-# collaborators with push permission.
-check_assignees() {
-    local table login bad=""
-    [ -n "$ASSIGNEES_ARG" ] ||
-        refuse no_assignees "no confirmed assignee table: pass --assignees <file> (one '<row> <login|->' line per row and a 'parent <login>' line); ask the owner (propose) first."
-    [ -f "$ASSIGNEES_ARG" ] && [ "$(wc -c <"$ASSIGNEES_ARG" 2>/dev/null)" -le 65536 ] 2>/dev/null ||
-        refuse no_assignees "the assignee table is not a readable file of at most 64 KB"
-    ASSIGN_BLOCK=$(render_assignee_block "$ASSIGNEES_ARG") ||
-        refuse no_assignees "the assignee table is not well formed: a 'parent <login>' line (not '-'), then '<row> <login|->' lines, each line once"
-    table=$(printf '%s\n' "$ASSIGN_BLOCK" | read_assignee_block) ||
-        refuse no_assignees "the assignee table does not read back"
-    collaborator_logins
-    while read -r _ login; do
-        [ "$login" != "-" ] || continue
-        grep -qixF -e "$login" <<<"$COLLAB_LOGINS" || bad="$bad $login"
-    done <<<"$table"
-    [ -z "$bad" ] || {
-        # shellcheck disable=SC2086 # the logins passed the login rule: no space, no glob character
-        bad=$(printf '%s\n' $bad | sort -u | tr '\n' ' ')
-        refuse assignee_refused "not a collaborator with push permission:${bad% }. Ask the owner for another person."
-    }
-    ASSIGN_TABLE=$table
-}
-
 # check_repo_has <type>: the issue type (default: that of the parent) and the label the
 # issues are created with must exist.
 check_repo_has() {
@@ -623,7 +297,6 @@ create_parent() {
     shopt -u patsub_replacement 2>/dev/null
     body=${TEMPLATE//'{{COMMIT}}'/"$X"}
     body=${body//'{{STAGING}}'/"$STG"}
-    body=${body//'{{ASSIGNEES}}'/"$ASSIGN_BLOCK"}
     case "$body" in
         *'{{'*) refuse gh_failed "the parent body template has a slot this script does not fill" ;;
     esac
@@ -639,8 +312,8 @@ create_parent() {
 }
 
 cmd_open() {
-    local n XP lc table login out rc line
-    parse_flags "commit development staging release assignees" "$@"
+    local n XP lc out rc line
+    parse_flags "commit development staging release" "$@"
     need_set development staging release
     origin_repo
     make_work
@@ -666,12 +339,8 @@ cmd_open() {
                     ;;
             esac
         fi
-        table=$(jq -r '.[0].body // ""' <<<"$CAND" | read_assignee_block) ||
-            refuse no_assignees "the open parent #$P has no confirmed assignee block: a person adds it, or drops the candidate."
-        login=$(printf '%s\n' "$table" | parent_login) ||
-            refuse no_assignees "the assignee block of #$P has no parent line"
         find_prepare_script
-        settings_pass "$P" "$login" high complex
+        settings_pass "$P" high complex
         readback_parent "$P" "$XP"
         printf 'PARENT %s X=%s state=open\n' "$P" "$XP"
         [ "$UNSETS" -eq 0 ] || exit 1
@@ -691,13 +360,10 @@ cmd_open() {
     X=${X%% *}
     [[ "$X" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "promote.sh check printed no CHECK_OK line"
 
-    check_assignees
-    login=$(printf '%s\n' "$ASSIGN_TABLE" | parent_login) ||
-        refuse no_assignees "the assignee table has no parent line"
     check_repo_has
     find_prepare_script
     create_parent
-    settings_pass "$P" "$login" high complex
+    settings_pass "$P" high complex
     readback_parent "$P" "$X"
     printf 'PARENT %s X=%s state=new\n' "$P" "$X"
     [ "$UNSETS" -eq 0 ] || exit 1
@@ -803,7 +469,7 @@ create_row() {
 }
 
 cmd_rows() {
-    local n i id num login CANDP XP lc total created=0 existing=0 orphans=0 before
+    local n i id num CANDP XP lc total created=0 existing=0 orphans=0 before
     local -a made=()
     parse_flags "parent commit development staging release" "$@"
     need_set commit development staging release
@@ -828,8 +494,6 @@ cmd_rows() {
             ;;
     esac
     X=$XP
-    TABLE=$(jq -r '.body // ""' <<<"$CANDP" | read_assignee_block) ||
-        refuse no_assignees "the candidate parent #$P has no confirmed assignee block: a person adds it, or drops the candidate; nothing was created."
 
     # Everything that can refuse is done before the first create.
     read_row_template
@@ -838,8 +502,6 @@ cmd_rows() {
     [ "$total" -gt 0 ] || refuse bad_catalogue "the catalogue has no rows; nothing was created"
     [ "$total" -le "$ROW_CAP" ] ||
         refuse too_many_rows "the catalogue expands to $total rows and a parent holds at most $ROW_CAP; nothing was created"
-    [ -z "$MISSING_ROWS" ] ||
-        refuse no_assignees "the assignee block of #$P has no line for:$MISSING_ROWS; a person adds the lines (a - for nobody), nothing was created."
     check_repo_has "$ROW_TYPE"
     find_prepare_script
     find_promotion_pr
@@ -888,8 +550,7 @@ cmd_rows() {
         num=${ROW_NUM[$i]}
         UNSET_WHO="$id #$num"
         before=$UNSETS
-        login=$(rv login)
-        settings_pass "$num" "$login" "$(rv priority)" "$(rv complexity)"
+        settings_pass "$num" "$(rv priority)" "$(rv complexity)"
         readback_issue "$num" "$ROW_TYPE" test-body.md \
             "<!-- sc:release-testing row=$id parent=$P -->" "the row marker for $id"
         [ "$UNSETS" -ne "$before" ] || printf 'SET %s #%s ok\n' "$id" "$num"
@@ -906,19 +567,18 @@ cmd_rows() {
 
 dispatch() {
     if [ $# -eq 0 ]; then
-        usage_error "a subcommand is needed (propose, open, rows)"
+        usage_error "a subcommand is needed (open, rows)"
     fi
     SUBCMD=$1
     shift
     case "$SUBCMD" in
-        propose) cmd_propose "$@" ;;
         open) cmd_open "$@" ;;
         rows) cmd_rows "$@" ;;
         *) usage_error "unknown subcommand: $SUBCMD" ;;
     esac
 }
 
-# Run only when executed; a test or a later script may source this file for the block helpers.
+# Run only when executed; a test or a later script may source this file.
 if [ "${BASH_SOURCE[0]}" = "$0" ]; then
     dispatch "$@"
 fi
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/assignees.md b/src/superclaude/skills/sc-release-testing-protocol/templates/assignees.md
deleted file mode 100644
index 99d16635c..000000000
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/assignees.md
+++ /dev/null
@@ -1,6 +0,0 @@
-<!-- stub: copy the block below into a new file in the private folder $WORK (never into the checkout) and replace every {{SLOT}} with its value. The first line is the parent line and names a person, never `-`. Then write one line for every row id of `templates/catalogue.md`, each with one login, or `-` for a row with no person; each line once and no other text. -->
-
-```
-parent {{LOGIN}}
-{{ROW_ID}} {{LOGIN_OR_DASH}}
-```
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md b/src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md
index 4d7df37bf..ff99635d0 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md
@@ -21,6 +21,5 @@ High: the release is blocked until this candidate is tested.
 A Blocking finding is fixed in its own pull request cut from {{STAGING}}; anything else waits for the next release.
 ## Test plan
 - [ ] The newest comment is the record; it names the staging head and the status of every row.
-{{ASSIGNEES}}
 <!-- sc:release-testing candidate X={{COMMIT}} -->
 <!-- sc:issue:create template=issue-feature-simple -->
```

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
