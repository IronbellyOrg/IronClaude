1c4f9e33a11d6260511abaf21d1adb4c40114007
Review one task for spec compliance.

Task brief: ## Task 12: Add file-tests.sh rows

Depends on: Task 11

Covers D4.3, D4.4, D4.5, D4.6. Add `rows --parent <P> --commit <X>` (with the three role arguments) to `scripts/file-tests.sh`. It reads the per-row `<row> <login|->` lines from the parent's assignee block and refuses `no_assignees` before any create when the block is missing; each row gets its own login, or `--no-assign` for `-`. It expands `templates/catalogue.md` into rows (each group row into `Gnn` and, when its step file has Tier C steps, `GnnC`; the 13 cross-cutting rows as they are; up to 49), reads the parent's sub-issues (`gh api repos/<R>/issues/<P>/sub_issues --paginate`) for the row marker `<!-- sc:release-testing row=<id> parent=<P> -->`, prints `EXISTS <id> #<n>` or creates the issue with `gh issue create --repo <R> --type Test --label enhancement --parent <P> --title "[TEST <id>] <check> (candidate #<P>)" --body-file <file>` from `templates/test-body.md` (the 11 headings, the `Runner:` and `Safety:` lines, `Priority` of `Urgent` for a safety row and `High` otherwise, the row marker then the closing marker), prints `FILED <id> #<n>`, re-reads the list once and prints `orphan <id> #<n>` for a created row not listed (exit 1). After every row is created or found, a second pass calls the settings helper once per row (own assignee or `--no-assign`, `--no-label`, Priority, Complexity from the catalogue, Status backlog, iteration current), reads back type, label, trigger-label absence and body as in Task 11, and prints `SET <id> #<n> ok` or `UNSET <id> #<n> <item>: <reason>`. The last line is `ROWS filed=<a> exists=<b> orphan=<c> unset=<d>` and the exit code is 0 only when `orphan` and `unset` are both 0.

Acceptance criteria:
- Tests cover FILED, EXISTS on a rerun (no second create), an orphan, a failed set on one row with the pass still visiting every other row, `no_assignees` with no create call made, a `human` row left unassigned, a safety row getting `Urgent`, and the exact create argument vector.
- Expansion is tested on a fixture catalogue and fixture step files (a group with and without Tier C steps gives two rows or one); the row count of the real catalogue is asserted by the coverage test of Task 25.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: 1c4f9e33a11d6260511abaf21d1adb4c40114007
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
index 97b1b6351..2e04e4dd7 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -5,8 +5,9 @@
 #                                 --release <role value> [--team <file>]
 #           file-tests.sh open [--commit <X>] [--assignees <file>] --development <role value>
 #                              --staging <role value> --release <role value>
-#           (a later subcommand, one cmd_<name> function each: rows)
-# Roles   : the three role arguments have no default and no file path; a missing one is a
+#           file-tests.sh rows --parent <P> --commit <X> --development <role value>
+#                              --staging <role value> --release <role value>
+# Roles  : the three role arguments have no default and no file path; a missing one is a
 #           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
 #           file); this script never reads it and types no branch name. The remote is the
 #           typed word origin; <R> (owner/repo) is read from the URL of origin.
@@ -73,6 +74,52 @@
 #   'gh issue view'. Values reach the issue body through bash, never through a sed or awk
 #   program.
 #
+# ROWS (D4.3, D4.4, D4.5, D4.6): one sub-issue of the candidate parent for every row of the
+#   catalogue. The parent is found as in open (an open candidate parent of the running login),
+#   and its X must start with --commit (else REFUSE candidate_open P=<P> X=<X>). Before anything
+#   is created it is refused when the parent has no assignee block (no_assignees; also a row
+#   with no line in the block, a human row excepted), when a step file cannot be read at X
+#   (no_steps), when the catalogue is malformed (bad_catalogue) or expands to more than 49 rows
+#   (too_many_rows), when the parent is not an open candidate parent of the login (no_parent),
+#   and when the issue type Test, the label enhancement or the helper is missing.
+#   Expansion: a group row Gnn becomes Gnn (the Tier A and B entries of its step file, run by an
+#   agent) and, when the step file at X has a '#### ' entry under '### Tier C', GnnC (the Tier C
+#   entries, run in a live session, Complexity Complex). Every other row is taken as it is, with
+#   the entry '#### row: <id>' of its step file. A row is human by the rule of propose
+#   (human_rows): it is left unassigned unless the block names a person, its Runner line is
+#   human, its title carries '(human)' and its Complexity is Complex.
+#   Per row: the sub-issues of the parent (gh api repos/<R>/issues/<P>/sub_issues --paginate),
+#   only those written by the running login, are searched for the line
+#   '<!-- sc:release-testing row=<id> parent=<P> -->'; found: 'EXISTS <id> #<n>'; else
+#       gh issue create --repo <R> --type Test --label enhancement --parent <P>
+#           --title "[TEST <id>] <check> (candidate #<P>)" --body-file <templates/test-body.md filled>
+#   and 'FILED <id> #<n>'. After the last create the list is read once more: a created row that
+#   is not listed prints 'orphan <id> #<n>: ...' (a person attaches it BEFORE a rerun, or the
+#   rerun files a duplicate; there is no repair). Then a second pass over every row (found or
+#   created): the settings helper once (--no-label, --assignee <login> or --no-assign,
+#   --priority urgent for a safety row else high, --complexity, --status backlog, --iteration
+#   current), the read-backs of open (type Test, label, no trigger label, body), and
+#   'SET <id> #<n> ok' or one 'UNSET <id> #<n> <item>: <reason>' per failed item. A failed set
+#   never stops the pass.
+#   The slot {{PROMOTION_PR}} of the row body: the number of the newest pull request of the
+#   running login that was merged into the staging role with the head promote-<sha7> (one
+#   'gh pr list --repo <R> --state merged --head promote-<sha7> --base <staging> --json
+#   number,author'); none: the words 'none found' and one WARN line.
+# Output  : rows prints, one stdout line each, in this order:
+#   WARN promotion_pr: ...                    only when no promotion pull request was found
+#   EXISTS <id> #<n> | FILED <id> #<n>        one per row, in catalogue order (Gnn before GnnC)
+#   orphan <id> #<n>: ...                     zero or more
+#   SET <id> #<n> ok | UNSET <id> #<n> <item>: <reason>   one SET or one or more UNSET per row
+#   ROWS filed=<a> exists=<b> orphan=<c> unset=<d>        always the last line (unset counts
+#                                             UNSET lines); exit 0 only when c and d are 0
+#   REFUSE <token>: <what to do>              exit 1 (a create that fails stops the run, with
+#                                             no ROWS line: a rerun finds the rows by marker)
+#   usage text on stderr only                 exit 2
+# Contract: rows writes only through 'gh issue create' (one per new row) and the helper. Its
+#   other gh calls are reads: 'gh api user', 'gh issue list', 'gh api repos/<R>/issue-types',
+#   'gh label list', 'gh pr list', 'gh api repos/<R>/issues/<P>/sub_issues --paginate',
+#   'gh issue view'; its git calls are 'git remote get-url origin' and 'git show <X>:<file>'.
+#
 # THE ASSIGNEE BLOCK (D4.6): the one text form that open (Task 11) writes into the parent
 # body and that rows (Task 12) and propose read back. It is the only copy of that form;
 # render_assignee_block and read_assignee_block below are its writer and its reader.
@@ -125,6 +172,9 @@ P=""        # the number of the candidate parent issue
 TEMPLATE=""     # the text of templates/parent-body.md
 ASSIGN_BLOCK="" # the assignee block rendered from --assignees
 ASSIGN_TABLE="" # the lines '<row> <login|->' of that block
+PARENT_ARG=""   # the --parent value of rows
+UNSET_WHO="parent" # what an UNSET line names: parent, or '<id> #<n>' for a row
+ISSUE_N=""      # the number read from the URL printed by gh issue create
 
 PARENT_TYPE='Task'
 PARENT_LABEL='enhancement'
@@ -144,7 +194,8 @@ usage_error() {
     printf 'file-tests.sh: %s\n' "$1" >&2
     printf '%s\n' \
         'usage: file-tests.sh propose --commit <X> --development <role value> --staging <role value> --release <role value> [--team <file>]' \
-        '       file-tests.sh open [--commit <X>] [--assignees <file>] --development <role value> --staging <role value> --release <role value>' >&2
+        '       file-tests.sh open [--commit <X>] [--assignees <file>] --development <role value> --staging <role value> --release <role value>' \
+        '       file-tests.sh rows --parent <P> --commit <X> --development <role value> --staging <role value> --release <role value>' >&2
     exit 2
 }
 
@@ -159,7 +210,7 @@ parse_flags() {
     shift
     while [ $# -gt 0 ]; do
         case "$1" in
-            --development | --staging | --release | --commit | --team | --assignees) ;;
+            --development | --staging | --release | --commit | --team | --assignees | --parent) ;;
             *) usage_error "unknown argument: $1" ;;
         esac
         name=${1#--}
@@ -182,6 +233,9 @@ parse_flags() {
                 [[ "$value" != -* ]] || usage_error "--$name needs a file path"
                 [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--$name holds a control character"
                 ;;
+            parent)
+                [[ "$value" =~ ^[0-9]+$ ]] || usage_error "--parent needs an issue number"
+                ;;
         esac
         case "$name" in
             development) DEV=$value ;;
@@ -190,6 +244,7 @@ parse_flags() {
             commit) COMMIT=$value ;;
             team) TEAM_ARG=$value ;;
             assignees) ASSIGNEES_ARG=$value ;;
+            parent) PARENT_ARG=$value ;;
         esac
         shift 2
     done
@@ -359,14 +414,15 @@ validate_team() {
 }
 
 # catalogue_rows: the rows of templates/catalogue.md as a JSON array of
-# {id, name, covers, steps, paths}. The catalogue sits next to this script's folder.
+# {id, name, covers, steps, paths, safety, complexity}. The catalogue sits next to this
+# script's folder.
 catalogue_rows() {
     local cat="$SELF_DIR/../templates/catalogue.md"
     [ -f "$cat" ] || refuse gh_failed "cannot find the catalogue next to the scripts folder ($cat)"
     jq -R -n '
         [ inputs | select(test("^\\| [A-Z][0-9A-Za-z]* \\|"))
           | split("|")[1:-1] | map(sub("^ +"; "") | sub(" +$"; ""))
-          | {id: .[0], name: .[1], covers: .[2], steps: .[3], paths: .[4]} ]' <"$cat"
+          | {id: .[0], name: .[1], covers: .[2], steps: .[3], paths: .[4], safety: .[5], complexity: .[6]} ]' <"$cat"
 }
 
 # human_rows <rows json>: a JSON array of the ids of the human rows. Rule used at this stage
@@ -515,9 +571,10 @@ clip() {
     printf '%s' "$1" | tr -d '\000-\037\177' | cut -c1-200
 }
 
-# unset_line <item>: <reason>: one UNSET line of the parent (the text is one argument).
+# unset_line <item>: <reason>: one UNSET line of the issue named by UNSET_WHO (the parent, or
+# '<id> #<n>' of a row); the text is one argument.
 unset_line() {
-    printf 'UNSET parent %s\n' "$1"
+    printf 'UNSET %s %s\n' "$UNSET_WHO" "$1"
     UNSETS=$((UNSETS + 1))
 }
 
@@ -561,13 +618,16 @@ parent_login() {
     printf '%s\n' "$found"
 }
 
-# settings_pass <issue> <login>: the one helper call of D4.5 for the parent, then its lines
-# are read (its exit code is not): each 'not set:' line is an UNSET, and so is a last line
-# other than 'prepare: complete' when no 'not set:' line already says what failed.
+# settings_pass <issue> <login|-> <priority> <complexity>: the one helper call of D4.5 for one
+# issue ('-' as the login is --no-assign), then its lines are read (its exit code is not):
+# each 'not set:' line is an UNSET, and so is a last line other than 'prepare: complete' when
+# no 'not set:' line already says what failed.
 settings_pass() {
-    local n=$1 login=$2 out rc line last="" found=0 err why
+    local n=$1 login=$2 priority=$3 complexity=$4 out rc line last="" found=0 err why
+    local -a who=(--assignee "$login")
+    [ "$login" != "-" ] || who=(--no-assign)
     out=$(uv run --no-project python "$PREPARE" --repo "$R" --issue "$n" --no-label \
-        --assignee "$login" --priority high --complexity complex --status backlog \
+        "${who[@]}" --priority "$priority" --complexity "$complexity" --status backlog \
         --iteration current --membership-reads 3 --out "$WORK/prepare-$n.json" \
         </dev/null 2>"$WORK/prepare.err")
     rc=$?
@@ -592,10 +652,12 @@ settings_pass() {
     fi
 }
 
-# readback_parent <issue> <X>: the type, the label, the absence of the trigger label and the
-# body of the issue, read with one gh issue view. Each failure is an UNSET line.
-readback_parent() {
-    local n=$1 x=$2 view type labels body item
+# readback_issue <issue> <type> <template> <marker line> <marker name>: the type, the label,
+# the absence of the trigger label and the body of the issue, read with one gh issue view.
+# The body must hold the headings of the template (a file name under templates/), the marker
+# line and the closing marker. Each failure is an UNSET line.
+readback_issue() {
+    local n=$1 want_type=$2 tpl=$3 marker=$4 what=$5 view type labels body item
     if ! view=$(gh issue view "$n" --repo "$R" --json issueType,labels,body </dev/null 2>"$WORK/view.err") ||
         ! jq -e 'type == "object"' <<<"$view" >/dev/null 2>&1; then
         for item in type label body; do
@@ -604,8 +666,8 @@ readback_parent() {
         return 0
     fi
     type=$(jq -r '(.issueType.name // "") | if type == "string" then . else "" end' <<<"$view" 2>/dev/null)
-    [ "$type" = "$PARENT_TYPE" ] ||
-        unset_line "type: the issue does not have the type $PARENT_TYPE (not applied at create)"
+    [ "$type" = "$want_type" ] ||
+        unset_line "type: the issue does not have the type $want_type (not applied at create)"
     labels=$(jq -r '[.labels[]? | .name? | select(type == "string")] | .[]' <<<"$view" 2>/dev/null)
     if ! grep -qxF -e "$PARENT_LABEL" <<<"$labels"; then
         unset_line "label: the label $PARENT_LABEL is not on the issue"
@@ -614,18 +676,24 @@ readback_parent() {
         unset_line "label: the watcher's trigger label $TRIGGER_LABEL is on the issue; a person removes it"
     fi
     body=$(jq -r '.body // "" | if type == "string" then . else "" end' <<<"$view" 2>/dev/null)
-    body_problem "$body" "$x"
+    body_problem "$body" "$tpl" "$marker" "$what"
     [ -z "$BODY_WHY" ] || unset_line "body: $BODY_WHY"
 }
 
-# body_problem <body> <X>: BODY_WHY = what the body lacks (empty when it is whole): the
-# headings of templates/parent-body.md in order, the candidate marker of X and the closing
-# marker, each as a whole line.
+# readback_parent <issue> <X>: readback_issue for the candidate parent.
+readback_parent() {
+    readback_issue "$1" "$PARENT_TYPE" parent-body.md \
+        "<!-- sc:release-testing candidate X=$2 -->" "the candidate marker for X=$2"
+}
+
+# body_problem <body> <template> <marker line> <marker name>: BODY_WHY = what the body lacks
+# (empty when it is whole): the headings of templates/<template> in order, the marker line
+# and the closing marker, each as a whole line.
 BODY_WHY=""
 body_problem() {
-    local line i=0 has_cand=0 has_close=0 head
+    local line i=0 has_cand=0 has_close=0 head marker=$3 what=$4
     local -a heads=()
-    local tpl="$SELF_DIR/../templates/parent-body.md"
+    local tpl="$SELF_DIR/../templates/$2"
     BODY_WHY=""
     while IFS= read -r head; do
         heads+=("$head")
@@ -639,13 +707,13 @@ body_problem() {
         if [ "$i" -lt "${#heads[@]}" ] && [ "$line" = "${heads[$i]}" ]; then
             i=$((i + 1))
         fi
-        [ "$line" != "<!-- sc:release-testing candidate X=$x -->" ] || has_cand=1
+        [ "$line" != "$marker" ] || has_cand=1
         [ "$line" != "$CLOSING_MARKER" ] || has_close=1
     done <<<"$1"
     if [ "$i" -lt "${#heads[@]}" ]; then
         BODY_WHY="the heading '${heads[$i]}' is missing or out of order"
     elif [ "$has_cand" -eq 0 ]; then
-        BODY_WHY="the candidate marker for X=$x is missing"
+        BODY_WHY="$what is missing"
     elif [ "$has_close" -eq 0 ]; then
         BODY_WHY="the closing marker is missing"
     fi
@@ -685,14 +753,15 @@ check_assignees() {
     ASSIGN_TABLE=$table
 }
 
-# check_repo_has: the issue type and the label the parent is created with must exist.
+# check_repo_has <type>: the issue type (default: that of the parent) and the label the
+# issues are created with must exist.
 check_repo_has() {
-    local out
+    local out want=${1:-$PARENT_TYPE}
     out=$(gh api "repos/$R/issue-types" </dev/null 2>"$WORK/gh.err") ||
         refuse gh_failed "gh api repos/$R/issue-types failed: $(clip "$(head -n 1 "$WORK/gh.err")"); nothing was created"
-    jq -e --arg t "$PARENT_TYPE" 'type == "array" and any(.[]; type == "object" and .name == $t)' \
+    jq -e --arg t "$want" 'type == "array" and any(.[]; type == "object" and .name == $t)' \
         <<<"$out" >/dev/null 2>&1 ||
-        refuse gh_failed "the repository does not list the issue type $PARENT_TYPE; nothing was created"
+        refuse gh_failed "the repository does not list the issue type $want; nothing was created"
     out=$(gh label list --repo "$R" --limit 1000 --json name </dev/null 2>"$WORK/gh.err") ||
         refuse gh_failed "gh label list failed: $(clip "$(head -n 1 "$WORK/gh.err")"); nothing was created"
     jq -e --arg l "$PARENT_LABEL" 'type == "array" and any(.[]; type == "object" and .name == $l)' \
@@ -700,9 +769,21 @@ check_repo_has() {
         refuse gh_failed "the repository does not have the label $PARENT_LABEL; nothing was created"
 }
 
+# issue_from_url <text printed by gh issue create>: ISSUE_N = the number of the issue whose URL
+# is its last line; empty when that line is not the URL of an issue of R.
+issue_from_url() {
+    local url=${1##*$'\n'} rest
+    rest=${url#https://github.com/}
+    ISSUE_N=${rest##*/}
+    if [ "$rest" = "$url" ] || [[ ! "$ISSUE_N" =~ ^[0-9]+$ ]] ||
+        [ "$(printf '%s' "${rest%/issues/*}" | tr 'A-Z' 'a-z')" != "$(printf '%s' "$R" | tr 'A-Z' 'a-z')" ]; then
+        ISSUE_N=""
+    fi
+}
+
 # create_parent: fills the template and creates the issue; P = its number.
 create_parent() {
-    local body url rest
+    local body url
     read_template
     shopt -u patsub_replacement 2>/dev/null
     body=${TEMPLATE//'{{COMMIT}}'/"$X"}
@@ -716,13 +797,10 @@ create_parent() {
         --title "[RELEASE TEST] candidate ${X:0:7}" --body-file "$WORK/parent-body.md" \
         </dev/null 2>"$WORK/gh.err") ||
         refuse gh_failed "gh issue create failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
-    url=${url##*$'\n'}
-    rest=${url#https://github.com/}
-    P=${rest##*/}
-    if [ "$rest" = "$url" ] || [[ ! "$P" =~ ^[0-9]+$ ]] ||
-        [ "$(printf '%s' "${rest%/issues/*}" | tr 'A-Z' 'a-z')" != "$(printf '%s' "$R" | tr 'A-Z' 'a-z')" ]; then
+    issue_from_url "$url"
+    [ -n "$ISSUE_N" ] ||
         refuse gh_failed "gh issue create printed no issue URL of $R, so the number is unknown; run open again, it finds the parent by its marker"
-    fi
+    P=$ISSUE_N
 }
 
 cmd_open() {
@@ -758,7 +836,7 @@ cmd_open() {
         login=$(printf '%s\n' "$table" | parent_login) ||
             refuse no_assignees "the assignee block of #$P has no parent line"
         find_prepare_script
-        settings_pass "$P" "$login"
+        settings_pass "$P" "$login" high complex
         readback_parent "$P" "$XP"
         printf 'PARENT %s X=%s state=open\n' "$P" "$XP"
         [ "$UNSETS" -eq 0 ] || exit 1
@@ -784,26 +862,412 @@ cmd_open() {
     check_repo_has
     find_prepare_script
     create_parent
-    settings_pass "$P" "$login"
+    settings_pass "$P" "$login" high complex
     readback_parent "$P" "$X"
     printf 'PARENT %s X=%s state=new\n' "$P" "$X"
     [ "$UNSETS" -eq 0 ] || exit 1
     return 0
 }
 
+# ---------------------------------------------------------------------------
+# rows
+# ---------------------------------------------------------------------------
+
+ROW_TYPE='Test'
+ROW_CAP=49
+ROWS_JSON='[]'  # the expanded rows: one object per issue to file
+ROW_TEMPLATE="" # the text of templates/test-body.md
+TABLE=""        # the lines '<row> <login|->' of the parent's assignee block
+PROMO_PR=""     # the number of the promotion pull request, or 'none found'
+SUBS='[]'       # the sub-issues of the parent written by the running login
+ROW=""          # the JSON object of the row being handled
+BODY=""         # the filled body of the row being handled (build_body)
+MISSING_ROWS="" # row ids with no line in the assignee block
+STEP_TEXT=""    # the text of the step file last read by load_steps
+declare -A STEP_CACHE=()
+declare -a ROW_NUM=()
+# the row being built (set by expand_rows, read by append_row)
+R_ID="" R_KEY="" R_CHECK="" R_STEPS="" R_COVERS="" R_PATHS="" R_SAFETY="" R_CX="" R_PRIO=""
+R_RUNNER="" R_TIERS="" R_TESTS="" R_ENTRIES="" R_HUMAN=0
+
+# neutral <text>: the text on one line, without control characters, and without anything that
+# could be read as a body slot or as a marker line when it is put into a body.
+neutral() {
+    local t
+    t=$(printf '%s' "$1" | tr -d '\000-\037\177')
+    # one pass leaves a slot behind in '{{{X}}' ('{ {{X}}'), so each is repeated until it is gone
+    while [[ "$t" == *'{{'* ]]; do t=${t//'{{'/'{ {'}; done
+    while [[ "$t" == *'<!--'* ]]; do t=${t//'<!--'/'<! --'}; done
+    while [[ "$t" == *'-->'* ]]; do t=${t//'-->'/'-- >'}; done
+    printf '%s' "$t"
+}
+
+# rv <field>: a field of the current row.
+rv() {
+    jq -r --arg f "$1" '.[$f]' <<<"$ROW"
+}
+
+# load_steps <file>: STEP_TEXT = the step file as committed at X (one read per file).
+load_steps() {
+    local file=$1
+    [[ "$file" =~ ^docs/testing/release/[A-Za-z0-9._-]+\.md$ ]] ||
+        refuse bad_catalogue "a catalogue row names the step file '$(clip "$file")', which is not a file of docs/testing/release/; nothing was created"
+    if [ -z "${STEP_CACHE[$file]+x}" ]; then
+        STEP_CACHE[$file]=$(git show "$X:$file" 2>/dev/null </dev/null) ||
+            refuse no_steps "cannot read $file at $X (git show failed: fetch the commit, or the step file is missing); nothing was created"
+    fi
+    STEP_TEXT=${STEP_CACHE[$file]}
+}
+
+# step_entries <ab|c|row> <id>: stdin = a step file. Prints '<heading>TAB<first expected line>'
+# for each '#### ' entry of the tiers A and B (ab), of the tier C (c), or for the one entry
+# '#### row: <id>' (row). Headings inside a fenced block are not headings. The mode and the id
+# are constants of the script and a catalogue id (letters and digits): no step text reaches
+# the program.
+step_entries() {
+    awk -v mode="$1" -v id="$2" '
+        function flush() { if (have) { print title "\t" ex; have = 0 } }
+        { line = $0; sub(/\r$/, "", line) }
+        line ~ /^```/ { fence = !fence; next }
+        !fence && line ~ /^# / { flush(); sec = ""; next }
+        !fence && line ~ /^## / { flush(); sec = ""; next }
+        !fence && line ~ /^### / {
+            flush(); sec = ""
+            if (line ~ /^### Tier [AB]([^A-Za-z0-9]|$)/) sec = "ab"
+            else if (line ~ /^### Tier C([^A-Za-z0-9]|$)/) sec = "c"
+            next
+        }
+        !fence && line ~ /^#### / {
+            flush(); t = substr(line, 6); sub(/[ \t]+$/, "", t)
+            if ((mode == "row" && t == "row: " id) || (mode != "row" && sec == mode)) {
+                have = 1; title = t; ex = ""; inex = 0
+            }
+            next
+        }
+        have && line ~ /^\*\*Expected result:\*\*/ {
+            rest = line; sub(/^\*\*Expected result:\*\*[ ]*/, "", rest)
+            if (rest != "") { if (ex == "") ex = rest } else inex = 1
+            next
+        }
+        have && inex && ex == "" && line !~ /^[ \t]*$/ { ex = line; inex = 0 }
+        END { flush() }'
+}
+
+# criteria_text: stdin = the lines of step_entries; prints one checkbox per step with its
+# expected result, in the form the Acceptance Criteria heading of the issue skill reads.
+criteria_text() {
+    local title ex out="" t e
+    while IFS=$'\t' read -r title ex; do
+        [ -n "$title" ] || continue
+        t=$(neutral "$title")
+        t=${t:0:200}
+        if [ -n "$ex" ]; then
+            e=$(neutral "$ex")
+            out+="- [ ] $t. Expected result: ${e:0:300}"$'\n'
+        else
+            out+="- [ ] $t"$'\n'
+        fi
+    done
+    printf '%s' "${out%$'\n'}"
+}
+
+# lookup_login <id> <key>: the login of the row's own line of the block, else of the line of
+# <key> (the group of a GnnC row); returns 1 when neither line exists.
+lookup_login() {
+    local k v own="" grp=""
+    while read -r k v; do
+        [ "$k" != "$1" ] || own=$v
+        [ "$k" != "$2" ] || grp=$v
+    done <<<"$TABLE"
+    if [ -n "$own" ]; then
+        printf '%s\n' "$own"
+    elif [ -n "$grp" ]; then
+        printf '%s\n' "$grp"
+    else
+        return 1
+    fi
+}
+
+# append_row: adds the row held by the R_ variables to ROWS_JSON.
+append_row() {
+    local login crit
+    if ! login=$(lookup_login "$R_ID" "$R_KEY"); then
+        login="-"
+        [ "$R_HUMAN" = 1 ] || MISSING_ROWS="$MISSING_ROWS $R_ID"
+    fi
+    crit=$(criteria_text <<<"$R_ENTRIES")
+    [ -n "$crit" ] || crit="- [ ] The step file has no step of this tier for the row: say so in the RESULT note."
+    ROWS_JSON=$(jq -c --arg id "$R_ID" --arg check "$R_CHECK" --arg steps "$R_STEPS" \
+        --arg covers "$R_COVERS" --arg paths "$R_PATHS" --arg safety "$R_SAFETY" \
+        --arg cx "$R_CX" --arg prio "$R_PRIO" --arg runner "$R_RUNNER" --arg tiers "$R_TIERS" \
+        --arg tests "$R_TESTS" --arg crit "$crit" --arg login "$login" --arg human "$R_HUMAN" \
+        '. + [{id: $id, check: $check, steps: $steps, covers: $covers, paths: $paths,
+               safety: $safety, complexity: $cx, priority: $prio, runner: $runner, tiers: $tiers,
+               tests: $tests, criteria: $crit, login: $login, human: $human}]' \
+        <<<"$ROWS_JSON") || refuse gh_failed "jq failed while expanding the catalogue"
+}
+
+# expand_rows: ROWS_JSON = the rows to file (D5.3): Gnn, GnnC when the step file at X holds a
+# Tier C entry, and the cross-cutting rows as they are. Reads only git and the catalogue.
+expand_rows() {
+    local cat humans id name covers steps paths safety cx ab c e us=$'\037'
+    cat=$(catalogue_rows) || {
+        printf '%s\n' "$cat"
+        exit 1
+    }
+    humans=$(human_rows "$cat")
+    while IFS=$us read -r id name covers steps paths safety cx; do
+        [[ "$safety" =~ ^(yes|no)$ ]] && [[ "$cx" =~ ^(Simple|Medium|Complex)$ ]] ||
+            refuse bad_catalogue "the catalogue row $id has no valid safety (yes or no) or complexity (Simple, Medium or Complex); nothing was created"
+        load_steps "$steps"
+        R_HUMAN=0
+        ! jq -e --arg id "$id" 'index($id) != null' <<<"$humans" >/dev/null 2>&1 || R_HUMAN=1
+        R_KEY=$id R_STEPS=$steps R_SAFETY=$safety
+        R_COVERS=$(neutral "${covers:-$name}")
+        R_PATHS=$(neutral "${paths:-none}")
+        R_PRIO=high
+        [ "$safety" != yes ] || R_PRIO=urgent
+        R_CX=${cx,,}
+        [ "$R_HUMAN" = 0 ] || R_CX=complex
+        if [[ "$id" =~ ^G[0-9][0-9]$ ]]; then
+            ab=$(step_entries ab "" <<<"$STEP_TEXT")
+            c=$(step_entries c "" <<<"$STEP_TEXT")
+            R_ID=$id R_CHECK=$(neutral "$name") R_RUNNER=agent R_ENTRIES=$ab
+            R_TIERS="Tier A and Tier B steps, run by an agent"
+            R_TESTS="the Tier A and Tier B steps of \`$steps\`, in order, one shell per tier; a pytest folder a step names as covered by C1 is not rerun"
+            [ "$R_HUMAN" = 0 ] || R_RUNNER=human
+            append_row
+            if [ -n "$c" ]; then
+                R_ID="${id}C" R_CHECK=$(neutral "$name (Tier C, live session)") R_RUNNER=live R_ENTRIES=$c
+                R_TIERS="Tier C steps, run in a live Claude Code session"
+                R_TESTS="the Tier C steps of \`$steps\`, typed into a live session of the installed candidate"
+                R_CX=complex
+                [ "$R_HUMAN" = 0 ] || R_RUNNER=human
+                append_row
+            fi
+        else
+            e=$(step_entries row "$id" <<<"$STEP_TEXT")
+            [ -n "$e" ] || refuse no_steps "$steps has no entry '#### row: $id' at $X; nothing was created"
+            R_ID=$id R_CHECK=$(neutral "$name") R_RUNNER=agent R_ENTRIES=$e
+            R_TIERS="the entry \`row: $id\`, run by an agent"
+            R_TESTS="the entry \`row: $id\` of \`$steps\`"
+            append_row
+        fi
+    done < <(jq -r '.[] | [.id, .name, .covers, .steps, .paths, .safety, .complexity] | join("\u001f")' <<<"$cat")
+}
+
+# read_row_template: ROW_TEMPLATE = the text of templates/test-body.md, trailing newline kept.
+read_row_template() {
+    local file="$SELF_DIR/../templates/test-body.md"
+    [ -f "$file" ] || refuse gh_failed "cannot find the row body template next to the scripts folder ($file)"
+    ROW_TEMPLATE=$(cat "$file"; printf x)
+    ROW_TEMPLATE=${ROW_TEMPLATE%x}
+}
+
+# find_promotion_pr: PROMO_PR = the number of the newest pull request of the running login
+# merged into the staging role from the head promote-<sha7>; 'none found' (and one WARN line)
+# when there is none or the read fails. Read only.
+find_promotion_pr() {
+    local out n=""
+    PROMO_PR="none found"
+    if out=$(gh pr list --repo "$R" --state merged --head "promote-${X:0:7}" --base "$STG" \
+        --json number,author </dev/null 2>"$WORK/gh.err"); then
+        n=$(jq -r --arg me "$ME" '[.[]? | select((.author.login // "") == $me and ((.number | type) == "number")) | .number] | max // empty' \
+            <<<"$out" 2>/dev/null)
+    fi
+    if [[ "$n" =~ ^[0-9]+$ ]]; then
+        PROMO_PR=$n
+    else
+        printf 'WARN promotion_pr: no merged pull request of %s with the head promote-%s was found (or the lookup failed); the row bodies say "none found"\n' "$ME" "${X:0:7}"
+    fi
+}
+
+# read_subs: SUBS = the sub-issues of the parent that the running login wrote, as
+# [{number, body}]. A failed read refuses before anything more is written.
+read_subs() {
+    local out
+    out=$(gh api "repos/$R/issues/$P/sub_issues" --paginate </dev/null 2>"$WORK/gh.err") ||
+        refuse gh_failed "gh api repos/$R/issues/$P/sub_issues failed: $(clip "$(head -n 1 "$WORK/gh.err")"); run rows again after checking which rows exist under #$P"
+    SUBS=$(jq -s -c --arg me "$ME" '
+        [ .[] | if type == "array" then .[] else empty end
+          | select(type == "object" and ((.number | type) == "number") and ((.user.login // "") == $me))
+          | {number: .number, body: ((.body // "") | if type == "string" then . else "" end)} ]' \
+        <<<"$out" 2>/dev/null) ||
+        refuse gh_failed "the sub-issue list of #$P is not JSON; run rows again after checking which rows exist"
+}
+
+# found_number <id>: the lowest number of a sub-issue whose body holds the row marker line.
+found_number() {
+    jq -r --arg m "<!-- sc:release-testing row=$1 parent=$P -->" \
+        '[.[] | select(.body | split("\n") | any(rtrimstr("\r") == $m)) | .number] | min // empty' <<<"$SUBS"
+}
+
+# build_body: BODY = the row body template of the current row (ROW) with every slot filled.
+# Refuses when a slot is left (a slot this script does not fill, or one that text made).
+build_body() {
+    local id check body
+    id=$(rv id)
+    check=$(rv check)
+    shopt -u patsub_replacement 2>/dev/null
+    body=$ROW_TEMPLATE
+    body=${body//'{{RUNNER}}'/"$(rv runner)"}
+    body=${body//'{{SAFETY}}'/"$(rv safety)"}
+    body=${body//'{{CHECK}}'/"$check"}
+    body=${body//'{{COVERS}}'/"$(rv covers)"}
+    body=${body//'{{STEPS}}'/"$(rv steps)"}
+    body=${body//'{{TIERS}}'/"$(rv tiers)"}
+    body=${body//'{{CRITERIA}}'/"$(rv criteria)"}
+    body=${body//'{{PATHS}}'/"$(rv paths)"}
+    body=${body//'{{PARENT}}'/"$P"}
+    if [ "$(rv priority)" = urgent ]; then
+        body=${body//'{{PRIORITY}}'/Urgent}
+        body=${body//'{{PRIORITY_REASON}}'/"a safety row: a failure can lose or expose user data, and the row can never be waived"}
+    else
+        body=${body//'{{PRIORITY}}'/High}
+        body=${body//'{{PRIORITY_REASON}}'/"a regression check of a shipped surface: a failure blocks the go until it is fixed or the owner waives it"}
+    fi
+    body=${body//'{{REPO}}'/"$R"}
+    body=${body//'{{STAGING}}'/"$STG"}
+    body=${body//'{{TESTS}}'/"$(rv tests)"}
+    body=${body//'{{ROW}}'/"$id"}
+    body=${body//'{{PROMOTION_PR}}'/"$PROMO_PR"}
+    case "$body" in
+        *'{{'*) refuse gh_failed "the body of row $id has a slot this script does not fill; nothing was created" ;;
+    esac
+    BODY=$body
+}
+
+# create_row: files the current row (ROW); ISSUE_N = its number. A failure refuses: the rows
+# filed so far are found again by their marker when rows is run again.
+create_row() {
+    local id check title url file
+    id=$(rv id)
+    check=$(rv check)
+    build_body
+    file="$WORK/row-$id.md"
+    printf '%s' "$BODY" >"$file"
+    title="[TEST $id] $check (candidate #$P)"
+    [ "$(rv human)" != 1 ] || title="[TEST $id] $check (human) (candidate #$P)"
+    url=$(gh issue create --repo "$R" --type "$ROW_TYPE" --label "$PARENT_LABEL" --parent "$P" \
+        --title "$title" --body-file "$file" </dev/null 2>"$WORK/gh.err") ||
+        refuse gh_failed "gh issue create failed for row $id: $(clip "$(head -n 1 "$WORK/gh.err")"); run rows again, it finds the rows already filed by their marker"
+    issue_from_url "$url"
+    [ -n "$ISSUE_N" ] ||
+        refuse gh_failed "gh issue create printed no issue URL of $R for row $id, so its number is unknown; check #$P for it before running rows again"
+}
+
+cmd_rows() {
+    local n i id num login CANDP XP lc total created=0 existing=0 orphans=0 before
+    local -a made=()
+    parse_flags "parent commit development staging release" "$@"
+    need_set commit development staging release
+    [ -n "$PARENT_ARG" ] || usage_error "missing --parent"
+    origin_repo
+    make_work
+    P=$PARENT_ARG
+
+    # The parent: an open candidate parent of the running login, for this commit.
+    find_candidates
+    CANDP=$(jq -c --argjson p "$P" '[.[] | select(.number == $p)][0] // empty' <<<"$CAND")
+    [ -n "$CANDP" ] ||
+        refuse no_parent "#$P is not an open candidate parent of $ME (title, candidate marker and author are all checked); run open first"
+    XP=$(jq -r '.body | capture("<!-- sc:release-testing candidate X=(?<x>[0-9a-f]{40}) -->").x' <<<"$CANDP")
+    [[ "$XP" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "the candidate parent #$P could not be read"
+    lc=$(printf '%s' "$COMMIT" | tr 'A-F' 'a-f')
+    case "$XP" in
+        "$lc"*) ;;
+        *)
+            printf 'REFUSE candidate_open P=%s X=%s\n' "$P" "$XP"
+            exit 1
+            ;;
+    esac
+    X=$XP
+    TABLE=$(jq -r '.body // ""' <<<"$CANDP" | read_assignee_block) ||
+        refuse no_assignees "the candidate parent #$P has no confirmed assignee block: a person adds it, or drops the candidate; nothing was created."
+
+    # Everything that can refuse is done before the first create.
+    read_row_template
+    expand_rows
+    total=$(jq 'length' <<<"$ROWS_JSON")
+    [ "$total" -gt 0 ] || refuse bad_catalogue "the catalogue has no rows; nothing was created"
+    [ "$total" -le "$ROW_CAP" ] ||
+        refuse too_many_rows "the catalogue expands to $total rows and a parent holds at most $ROW_CAP; nothing was created"
+    [ -z "$MISSING_ROWS" ] ||
+        refuse no_assignees "the assignee block of #$P has no line for:$MISSING_ROWS; a person adds the lines (a - for nobody), nothing was created."
+    check_repo_has "$ROW_TYPE"
+    find_prepare_script
+    find_promotion_pr
+    read_subs
+
+    # Dry run: every row body is filled and checked for a left slot before the first create.
+    for ((i = 0; i < total; i++)); do
+        ROW=$(jq -c --argjson i "$i" '.[$i]' <<<"$ROWS_JSON")
+        build_body
+    done
+
+    # First pass: find or file every row.
+    for ((i = 0; i < total; i++)); do
+        ROW=$(jq -c --argjson i "$i" '.[$i]' <<<"$ROWS_JSON")
+        id=$(rv id)
+        num=$(found_number "$id")
+        if [[ "$num" =~ ^[0-9]+$ ]]; then
+            ROW_NUM[i]=$num
+            existing=$((existing + 1))
+            printf 'EXISTS %s #%s\n' "$id" "$num"
+        else
+            create_row
+            ROW_NUM[i]=$ISSUE_N
+            made+=("$i")
+            created=$((created + 1))
+            printf 'FILED %s #%s\n' "$id" "$ISSUE_N"
+        fi
+    done
+
+    # One more read of the list: a created row that is not in it was not attached to the parent.
+    if [ "$created" -gt 0 ]; then
+        read_subs
+        for i in "${made[@]}"; do
+            num=${ROW_NUM[$i]}
+            jq -e --argjson n "$num" 'any(.[]; .number == $n)' <<<"$SUBS" >/dev/null 2>&1 && continue
+            id=$(jq -r --argjson i "$i" '.[$i].id' <<<"$ROWS_JSON")
+            printf 'orphan %s #%s: not listed under #%s; a person attaches it to #%s BEFORE any rerun, or the rerun files a duplicate (nothing repairs it)\n' "$id" "$num" "$P" "$P"
+            orphans=$((orphans + 1))
+        done
+    fi
+
+    # Second pass: the settings of every row, after all rows exist. A failed row never stops it.
+    for ((i = 0; i < total; i++)); do
+        ROW=$(jq -c --argjson i "$i" '.[$i]' <<<"$ROWS_JSON")
+        id=$(rv id)
+        num=${ROW_NUM[$i]}
+        UNSET_WHO="$id #$num"
+        before=$UNSETS
+        login=$(rv login)
+        settings_pass "$num" "$login" "$(rv priority)" "$(rv complexity)"
+        readback_issue "$num" "$ROW_TYPE" test-body.md \
+            "<!-- sc:release-testing row=$id parent=$P -->" "the row marker for $id"
+        [ "$UNSETS" -ne "$before" ] || printf 'SET %s #%s ok\n' "$id" "$num"
+    done
+
+    printf 'ROWS filed=%s exists=%s orphan=%s unset=%s\n' "$created" "$existing" "$orphans" "$UNSETS"
+    [ "$orphans" -eq 0 ] && [ "$UNSETS" -eq 0 ] || exit 1
+    return 0
+}
+
 # ---------------------------------------------------------------------------
 # Dispatcher: one function per subcommand.
 # ---------------------------------------------------------------------------
 
 dispatch() {
     if [ $# -eq 0 ]; then
-        usage_error "a subcommand is needed (propose, open)"
+        usage_error "a subcommand is needed (propose, open, rows)"
     fi
     SUBCMD=$1
     shift
     case "$SUBCMD" in
         propose) cmd_propose "$@" ;;
         open) cmd_open "$@" ;;
+        rows) cmd_rows "$@" ;;
         *) usage_error "unknown subcommand: $SUBCMD" ;;
     esac
 }
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index b887e0572..a1ccc450b 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -1,8 +1,10 @@
 """Tests for ``scripts/file-tests.sh`` of the sc-release-testing-protocol skill.
 
-Task 10 covers ``propose`` (read-only), Task 11 ``open`` (the section at the end of this
-file); Task 12 appends the ``rows`` tests (the plan keeps one test file for the three
-subcommands) and reuses the helpers and the assignee-block text below.
+Task 10 covers ``propose`` (read-only), Task 11 ``open``; Task 12 appends the ``rows``
+tests at the end (the plan keeps one test file for the three subcommands) and reuses the
+helpers and the assignee-block text of the sections before it. The ``rows`` tests run a
+copy of the skill folder whose catalogue is a small fixture, over fixture step files that
+are committed in the scratch repository.
 
 Each test builds a real scratch git repository under random role names, a team file in the
 temporary home folder (the real ``~/.config`` is never read: ``HOME`` is the temporary
@@ -14,6 +16,7 @@ from __future__ import annotations
 
 import json
 import re
+import shutil
 import subprocess
 from pathlib import Path
 
@@ -1817,3 +1820,1293 @@ def test_parent_login_reads_the_whole_table() -> None:
     )
     assert res.returncode == 0 and res.stdout == "kim-login\n"
     assert _bash("parent_login", stdin="G01 lou-login\n").returncode == 1
+
+
+# ---------------------------------------------------------------------------
+# rows (Task 12: D4.3, D4.4, D4.5, D4.6, D13 items 3 and 3a)
+# ---------------------------------------------------------------------------
+
+ROW_TEMPLATE_FILE = SKILL_DIR / "templates" / "test-body.md"
+PARENT_N = 41
+SUBS_PATH = rf"^api repos/{REPO_SLUG}/issues/{PARENT_N}/sub_issues"
+
+# (id, name, covers, steps file, paths, safety, complexity)
+DEFAULT_CATALOGUE = [
+    ("G01", "Routing and help", "cmd:help", "G01-a.md", "src/a/**", "no", "Medium"),
+    ("G02", "Review", "cmd:review", "G02-b.md", "src/b/**", "no", "Simple"),
+    ("C1", "CI green", "", "XC-cross-cutting.md", "**", "yes", "Simple"),
+    ("U1", "Fresh install", "", "XC-cross-cutting.md", "**", "no", "Medium"),
+]
+G01_STEPS = """covers: cmd:help
+
+### Tier A
+#### cmd: help
+**Do:**
+```bash
+echo "exit=$?"
+```
+**Expected result:** prints the usage block
+**Result:**
+
+### Tier B
+#### Step 2
+**Do:** run it
+**Expected result:**
+exit=0
+
+### Tier C
+#### cmd: recommend
+**Expected result:** loads its skill
+"""
+G02_STEPS = """covers: cmd:review
+
+### Tier A
+#### cmd: review
+**Expected result:** exits 0
+
+### Tier C
+"""
+XC_STEPS = """# Cross-cutting rows
+
+#### row: C1
+**Do:** gate G2
+**Expected result:** the newest attempt is success
+
+#### row: U1
+**Do:** install
+**Expected result:** counts equal
+"""
+DEFAULT_STEPS = {
+    "G01-a.md": G01_STEPS,
+    "G02-b.md": G02_STEPS,
+    "XC-cross-cutting.md": XC_STEPS,
+}
+DEFAULT_IDS = ["G01", "G01C", "G02", "C1", "U1"]
+ROW_TABLE = {"G01": "lou-login", "G02": "-", "C1": "kim-login", "U1": "max-login"}
+STEP_DIR = "docs/testing/release"
+
+
+@pytest.fixture()
+def skill(tmp_path: Path) -> Path:
+    """A copy of the skill folder, so a test can give it its own catalogue."""
+    dest = tmp_path / "skill-copy"
+    shutil.copytree(SKILL_DIR, dest, ignore=shutil.ignore_patterns("__pycache__"))
+    return dest
+
+
+def make_world(
+    repo: ScratchRepo,
+    skill: Path,
+    rows: list[tuple] | None = None,
+    steps: dict[str, str] | None = None,
+) -> str:
+    """Write the fixture catalogue, commit the fixture step files, return X."""
+    head = "| id | name | covers | steps | paths | safety | complexity |\n"
+    lines = [head, "|---|---|---|---|---|---|---|\n"]
+    for rid, name, covers, step, paths, safety, cx in rows or DEFAULT_CATALOGUE:
+        lines.append(
+            f"| {rid} | {name} | {covers} | {STEP_DIR}/{step} | {paths} "
+            f"| {safety} | {cx} |\n"
+        )
+    (skill / "templates" / "catalogue.md").write_text(
+        "<!-- fixture catalogue -->\n\n" + "".join(lines), encoding="utf-8"
+    )
+    files: dict[str, str | None] = {
+        f"{STEP_DIR}/{name}": text
+        for name, text in (DEFAULT_STEPS if steps is None else steps).items()
+    }
+    x = repo.commit(repo.roles.development, files, "fixture step files")
+    repo.fetch()
+    return x
+
+
+def rows_parent(
+    x: str,
+    table: dict[str, str] | None = None,
+    *,
+    author: str = ME,
+    number: int = PARENT_N,
+    no_block: bool = False,
+) -> dict:
+    body = "## Feature Summary\nA candidate.\n"
+    if not no_block:
+        body += block(ROW_TABLE if table is None else table) + "\n"
+    body += f"<!-- sc:release-testing candidate X={x} -->\n{CLOSING}\n"
+    return {
+        "number": number,
+        "title": CANDIDATE_TITLE,
+        "body": body,
+        "author": {"login": author},
+    }
+
+
+def row_body(row_id: str, parent: int = PARENT_N) -> str:
+    """A row body that the read-back accepts: the template with every slot filled."""
+    text = ROW_TEMPLATE_FILE.read_text(encoding="utf-8")
+    text = text.replace("{{ROW}}", row_id).replace("{{PARENT}}", str(parent))
+    return re.sub(r"\{\{[A-Z_]+\}\}", "v", text)
+
+
+def sub_issue(
+    number: int, row_id: str, *, author: str = ME, parent: int = PARENT_N
+) -> dict:
+    return {
+        "number": number,
+        "title": f"[TEST {row_id}] something",
+        "user": {"login": author},
+        "body": row_body(row_id, parent),
+    }
+
+
+def arm_rows(
+    repo: ScratchRepo,
+    ids: list[str] | None = None,
+    *,
+    existing: dict[str, int] | None = None,
+    first: int = 101,
+    unlisted: tuple[str, ...] = (),
+    views: dict[str, dict] | None = None,
+    promotion: object = None,
+) -> dict[str, int]:
+    """The answers of a repository where the rows can be listed, created and read back.
+
+    ``existing`` rows are in the first read of the sub-issue list; the others are created
+    with the numbers ``first``, ``first + 1`` ...; the second read lists the created rows
+    except those in ``unlisted``. ``views`` replaces the read-back JSON of a row.
+    """
+    ids = ids or DEFAULT_IDS
+    existing = existing or {}
+    numbers = dict(existing)
+    new = [rid for rid in ids if rid not in existing]
+    for k, rid in enumerate(new):
+        numbers[rid] = first + k
+    repo.gh.on(r"^api repos/acme/widgets/issue-types", stdout=[{"name": "Test"}])
+    repo.gh.on(r"^label list ", stdout=[{"name": "enhancement"}])
+    repo.gh.on(
+        r"^pr list ",
+        stdout=(
+            [
+                {"number": 33, "author": {"login": ME}},
+                {"number": 99, "author": {"login": "stranger"}},
+            ]
+            if promotion is None
+            else promotion
+        ),
+    )
+    first_read = [sub_issue(n, rid) for rid, n in existing.items()]
+    second_read = first_read + [
+        sub_issue(numbers[rid], rid) for rid in new if rid not in unlisted
+    ]
+    repo.gh.on_seq(
+        SUBS_PATH,
+        [{"stdout": json.dumps(first_read)}, {"stdout": json.dumps(second_read)}],
+    )
+    if new:
+        repo.gh.on_seq(
+            r"^issue create ",
+            [
+                {"stdout": f"https://github.com/{REPO_SLUG}/issues/{numbers[rid]}\n"}
+                for rid in new
+            ],
+        )
+    for rid, n in numbers.items():
+        view = (views or {}).get(rid) or view_json(
+            row_body(rid), type_name="Test", labels=("enhancement",)
+        )
+        repo.gh.on(rf"^issue view {n} ", stdout=view)
+    return numbers
+
+
+def setup_rows(
+    repo: ScratchRepo,
+    skill: Path,
+    *,
+    rows: list[tuple] | None = None,
+    steps: dict[str, str] | None = None,
+    table: dict[str, str] | None = None,
+    ids: list[str] | None = None,
+    parent: dict | None = None,
+    **arm_kw: object,
+) -> tuple[str, dict[str, int]]:
+    x = make_world(repo, skill, rows, steps)
+    list_issues(repo, parent or rows_parent(x, table))
+    return x, arm_rows(repo, ids, **arm_kw)  # type: ignore[arg-type]
+
+
+def run_rows(
+    repo: ScratchRepo,
+    skill: Path,
+    x: str,
+    *extra: str,
+    parent: str = str(PARENT_N),
+    drop: str | None = None,
+) -> Result:
+    args = ["rows", "--parent", parent, "--commit", x, *repo.roles.args(), *extra]
+    if drop is not None:
+        i = args.index(drop)
+        del args[i : i + 2]
+    return repo.run(skill / "scripts" / "file-tests.sh", *args)
+
+
+def row_lines(res: Result, word: str) -> list[str]:
+    return [line for line in res.lines if line.startswith(f"{word} ")]
+
+
+def helper_args(prep: FakePrepare) -> dict[str, list[str]]:
+    """The settings helper calls as {issue number: arguments after --repo R}."""
+    out = {}
+    for call in prep.calls():
+        out[call[call.index("--issue") + 1]] = call[1:]
+    return out
+
+
+def create_bodies(repo: ScratchRepo) -> dict[str, str]:
+    """The text sent with each 'gh issue create', keyed by row id (from its title)."""
+    out = {}
+    for sent in repo.gh.bodies():
+        title = sent["argv"][sent["argv"].index("--title") + 1]
+        out[re.match(r"\[TEST (\S+)\]", title).group(1)] = sent["body"]  # type: ignore[union-attr]
+    return out
+
+
+ROWS_GH_READS = (
+    ["issue", "list"],
+    ["issue", "view"],
+    ["label", "list"],
+    ["pr", "list"],
+)
+
+
+def assert_rows_writes_only_the_creates(repo: ScratchRepo, n_create: int) -> None:
+    for call in repo.gh.calls():
+        assert not WRITE_FLAGS & set(call), call
+        if call[0] == "api":
+            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
+        else:
+            assert call[:2] in [*ROWS_GH_READS, ["issue", "create"]], call
+            assert call[call.index("--repo") + 1] == REPO_SLUG, call
+    assert len(creates(repo)) == n_create
+    git_verbs = {c[0] for c in repo.git_calls() if c}
+    assert not git_verbs & {"push", "commit", "tag", "branch", "worktree", "update-ref"}
+
+
+# -- FILED, the summary and the exact calls -----------------------------------------
+
+
+def test_rows_files_every_row_and_prints_the_summary(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(repo, skill)
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stderr == ""
+    assert res.lines == [
+        "FILED G01 #101",
+        "FILED G01C #102",
+        "FILED G02 #103",
+        "FILED C1 #104",
+        "FILED U1 #105",
+        *[f"SET {rid} #{nums[rid]} ok" for rid in DEFAULT_IDS],
+        "ROWS filed=5 exists=0 orphan=0 unset=0",
+    ]
+    assert_rows_writes_only_the_creates(repo, 5)
+
+
+def test_rows_create_argument_vector_is_exact(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, _ = setup_rows(repo, skill)
+    assert run_rows(repo, skill, x).code == 0
+    made = creates(repo)
+    titles = [
+        "[TEST G01] Routing and help (candidate #41)",
+        "[TEST G01C] Routing and help (Tier C, live session) (candidate #41)",
+        "[TEST G02] Review (candidate #41)",
+        "[TEST C1] CI green (candidate #41)",
+        "[TEST U1] Fresh install (candidate #41)",
+    ]
+    assert len(made) == 5
+    for call, title, rid in zip(made, titles, DEFAULT_IDS, strict=True):
+        assert call[:-1] == [
+            "issue",
+            "create",
+            "--repo",
+            REPO_SLUG,
+            "--type",
+            "Test",
+            "--label",
+            "enhancement",
+            "--parent",
+            "41",
+            "--title",
+            title,
+            "--body-file",
+        ]
+        assert call[-1].endswith(f"row-{rid}.md")
+
+
+def test_rows_body_is_the_template_filled(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, _ = setup_rows(repo, skill)
+    assert run_rows(repo, skill, x).code == 0
+    bodies = create_bodies(repo)
+    g01 = bodies["G01"]
+    assert g01.startswith("Runner: agent\nSafety: no\n## Feature Summary\n")
+    assert "{{" not in g01
+    assert "- [ ] cmd: help. Expected result: prints the usage block" in g01
+    assert "- [ ] Step 2. Expected result: exit=0" in g01
+    assert "cmd: recommend" not in g01  # a Tier C step is not a criterion of G01
+    assert "Parent: #41. Promotion pull request: #33; no search is run." in g01
+    assert f"Repo: {REPO_SLUG}. Base branch: {repo.roles.staging}." in g01
+    assert "Covers: cmd:help. Paths: src/a/**." in g01
+    assert "## Priority\nHigh: " in g01
+    assert g01.endswith(f"<!-- sc:release-testing row=G01 parent=41 -->\n{CLOSING}\n")
+    g01c = bodies["G01C"]
+    assert g01c.startswith("Runner: live\nSafety: no\n")
+    assert "- [ ] cmd: recommend. Expected result: loads its skill" in g01c
+    assert "cmd: help" not in g01c.split("## Acceptance Criteria")[1].split("##")[0]
+    assert g01c.endswith(f"<!-- sc:release-testing row=G01C parent=41 -->\n{CLOSING}\n")
+    c1 = bodies["C1"]
+    assert c1.startswith("Runner: agent\nSafety: yes\n")
+    assert "## Priority\nUrgent: " in c1
+    assert "- [ ] row: C1. Expected result: the newest attempt is success" in c1
+    assert "Covers: CI green. Paths: **." in c1  # a cell with no names falls back
+    for rid, text in bodies.items():
+        assert f"<!-- sc:release-testing row={rid} parent=41 -->" in text.splitlines()
+
+
+def test_rows_runs_the_helper_after_all_rows_are_created(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(repo, skill)
+    assert run_rows(repo, skill, x).code == 0
+    names = [c[:2] for c in repo.gh.calls()]
+    last_create = max(i for i, n in enumerate(names) if n == ["issue", "create"])
+    assert names.index(["issue", "view"]) > last_create
+    calls = helper_args(prep)
+    assert list(calls) == [str(nums[r]) for r in DEFAULT_IDS]  # catalogue order
+    assert len(prep.uv_calls()) == 5
+
+    def vec(n: int, who: list[str], prio: str, cx: str) -> list[str]:
+        return [
+            "--repo",
+            REPO_SLUG,
+            "--issue",
+            str(n),
+            "--no-label",
+            *who,
+            "--priority",
+            prio,
+            "--complexity",
+            cx,
+            "--status",
+            "backlog",
+            "--iteration",
+            "current",
+            "--membership-reads",
+            "3",
+        ]
+
+    want = {
+        "G01": vec(101, ["--assignee", "lou-login"], "high", "medium"),
+        "G01C": vec(102, ["--assignee", "lou-login"], "high", "complex"),
+        "G02": vec(103, ["--no-assign"], "high", "simple"),
+        "C1": vec(104, ["--assignee", "kim-login"], "urgent", "simple"),
+        "U1": vec(105, ["--assignee", "max-login"], "high", "medium"),
+    }
+    for rid, args in want.items():
+        got = calls[str(nums[rid])]
+        assert got[:-2] == args, rid
+        assert got[-2] == "--out" and got[-1].endswith(f"prepare-{nums[rid]}.json")
+
+
+def test_rows_group_tier_c_row_takes_its_own_line_else_the_groups(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    table = {**ROW_TABLE, "G01C": "kim-login"}
+    x, nums = setup_rows(repo, skill, table=table)
+    assert run_rows(repo, skill, x).code == 0
+    calls = helper_args(prep)
+    assert calls[str(nums["G01C"])][
+        calls[str(nums["G01C"])].index("--assignee") + 1
+    ] == ("kim-login")
+    assert calls[str(nums["G01"])][calls[str(nums["G01"])].index("--assignee") + 1] == (
+        "lou-login"
+    )
+
+
+# -- the expansion on fixtures ---------------------------------------------------------
+
+
+def test_rows_expansion_group_with_and_without_tier_c(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    # G01 has a Tier C entry (two rows); G02 has an empty Tier C heading (one row)
+    x, _ = setup_rows(repo, skill)
+    res = run_rows(repo, skill, x)
+    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
+    # a group with entries in Tier C only: its Gnn row still exists, with the fixed note
+    steps = {**DEFAULT_STEPS, "G02-b.md": "### Tier C\n#### cmd: review\n"}
+    repo2 = repo
+    x2, _ = setup_rows(
+        repo2, skill, steps=steps, ids=["G01", "G01C", "G02", "G02C", "C1", "U1"]
+    )
+    res2 = run_rows(repo2, skill, x2)
+    assert [line.split()[1] for line in row_lines(res2, "FILED")] == [
+        "G01",
+        "G01C",
+        "G02",
+        "G02C",
+        "C1",
+        "U1",
+    ]
+    assert "The step file has no step of this tier" in create_bodies(repo2)["G02"]
+
+
+def test_rows_a_heading_inside_a_fenced_block_is_not_a_step(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    steps = {
+        **DEFAULT_STEPS,
+        "G02-b.md": "### Tier A\n#### cmd: review\n**Expected result:** ok\n"
+        "```\n### Tier C\n#### cmd: fake\n```\n",
+    }
+    x, _ = setup_rows(repo, skill, steps=steps)
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, res.stdout
+    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
+
+
+def test_rows_cross_cutting_rows_are_taken_as_they_are(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    rows = [r for r in DEFAULT_CATALOGUE if r[0] in ("C1", "U1")]
+    x, _ = setup_rows(repo, skill, rows=rows, ids=["C1", "U1"])
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, res.stdout
+    assert [line.split()[1] for line in row_lines(res, "FILED")] == ["C1", "U1"]
+
+
+# -- EXISTS, a rerun, a lookalike -----------------------------------------------------
+
+
+def test_rows_rerun_finds_every_row_by_its_marker_and_creates_nothing(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    existing = {rid: 201 + k for k, rid in enumerate(DEFAULT_IDS)}
+    x, _ = setup_rows(repo, skill, existing=existing)
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.lines == [
+        *[f"EXISTS {rid} #{n}" for rid, n in existing.items()],
+        *[f"SET {rid} #{n} ok" for rid, n in existing.items()],
+        "ROWS filed=0 exists=5 orphan=0 unset=0",
+    ]
+    assert creates(repo) == []
+    assert_rows_writes_only_the_creates(repo, 0)
+    # the settings pass still ran for every row (a half-set row is finished)
+    assert sorted(helper_args(prep)) == sorted(str(n) for n in existing.values())
+
+
+def test_rows_a_partial_rerun_files_only_the_missing_rows(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(repo, skill, existing={"G01": 201, "C1": 202})
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, res.stdout
+    assert row_lines(res, "EXISTS") == ["EXISTS G01 #201", "EXISTS C1 #202"]
+    assert [line.split()[1] for line in row_lines(res, "FILED")] == [
+        "G01C",
+        "G02",
+        "U1",
+    ]
+    assert res.lines[-1] == "ROWS filed=3 exists=2 orphan=0 unset=0"
+    assert len(creates(repo)) == 3
+
+
+def test_rows_ignores_a_lookalike_of_another_author_or_another_parent(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(repo, skill)
+    foreign = [
+        sub_issue(301, "G01", author="stranger"),  # same marker, other author
+        sub_issue(302, "G02", parent=99),  # marker of another parent
+        {**sub_issue(303, "C1"), "user": None},  # no author at all
+    ]
+    repo.gh.on_seq(
+        SUBS_PATH,
+        [
+            {"stdout": json.dumps(foreign)},
+            {
+                "stdout": json.dumps(
+                    foreign + [sub_issue(n, r) for r, n in nums.items()]
+                )
+            },
+        ],
+    )
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, res.stdout
+    assert row_lines(res, "EXISTS") == []
+    assert len(row_lines(res, "FILED")) == 5
+
+
+def test_rows_reads_a_paginated_sub_issue_list(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    existing = {rid: 201 + k for k, rid in enumerate(DEFAULT_IDS)}
+    x, _ = setup_rows(repo, skill, existing=existing)
+    items = [sub_issue(n, r) for r, n in existing.items()]
+    # gh api --paginate prints one JSON array per page, one after the other
+    repo.gh.on(SUBS_PATH, stdout=json.dumps(items[:2]) + json.dumps(items[2:]))
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, res.stdout
+    assert res.lines[-1] == "ROWS filed=0 exists=5 orphan=0 unset=0"
+    call = next(c for c in repo.gh.calls() if c[0] == "api" and "sub_issues" in c[1])
+    assert call == ["api", f"repos/{REPO_SLUG}/issues/41/sub_issues", "--paginate"]
+
+
+# -- orphan ------------------------------------------------------------------------------
+
+
+def test_rows_a_created_row_that_is_not_listed_is_an_orphan(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(repo, skill, unlisted=("C1",))
+    res = run_rows(repo, skill, x)
+    assert res.code == 1, (res.stdout, res.stderr)
+    (orphan,) = row_lines(res, "orphan")
+    assert orphan.startswith("orphan C1 #104: ")
+    assert "BEFORE any rerun" in orphan and "duplicate" in orphan
+    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=1 unset=0"
+    # the orphan is still given its settings
+    assert "SET C1 #104 ok" in res.lines
+    assert res.lines.index(orphan) < res.lines.index("SET G01 #101 ok")
+    # the list is read twice and no more
+    reads = [c for c in repo.gh.calls() if c[0] == "api" and "sub_issues" in c[1]]
+    assert len(reads) == 2
+
+
+def test_rows_with_nothing_created_reads_the_list_once(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    existing = {rid: 201 + k for k, rid in enumerate(DEFAULT_IDS)}
+    x, _ = setup_rows(repo, skill, existing=existing)
+    assert run_rows(repo, skill, x).code == 0
+    reads = [c for c in repo.gh.calls() if c[0] == "api" and "sub_issues" in c[1]]
+    assert len(reads) == 1
+
+
+# -- the settings pass: a failure never stops it ------------------------------------------
+
+SELECTIVE_PREPARE = r"""
+import json
+import os
+import sys
+
+args = sys.argv[1:]
+issue = args[args.index("--issue") + 1]
+with open(os.environ["SEL_CALLS"], "a", encoding="utf-8") as fh:
+    fh.write(issue + "\n")
+out, code, err = json.loads(os.environ["SEL_BAD"]).get(
+    issue, ["prepared: assignee @x\nprepare: complete\n", 0, ""]
+)
+sys.stdout.write(out)
+sys.stderr.write(err)
+sys.exit(code)
+"""
+
+
+def selective_prepare(repo: ScratchRepo, bad: dict[int, tuple[str, int, str]]) -> Path:
+    """A settings helper that fails for the named issues only; returns its call log."""
+    script = repo.root / "selective_prepare.py"
+    script.write_text(SELECTIVE_PREPARE, encoding="utf-8")
+    calls = repo.root / "selective-calls.log"
+    calls.write_text("", encoding="utf-8")
+    repo.extra_env.update(
+        {
+            "RELEASE_TESTING_PREPARE_SCRIPT": str(script),
+            "SEL_CALLS": str(calls),
+            "SEL_BAD": json.dumps({str(k): list(v) for k, v in bad.items()}),
+        }
+    )
+    return calls
+
+
+@pytest.mark.parametrize(
+    ("reply", "line"),
+    [
+        (
+            (
+                "prepared: assignee @x\n"
+                "not set: Iteration current: no iteration covers today\n"
+                "prepare: partial\n",
+                0,
+                "",
+            ),
+            "UNSET G02 #103 Iteration current: no iteration covers today",
+        ),
+        (("prepare: partial\n", 0, ""), "UNSET G02 #103 settings: "),
+        (
+            ("", 2, "unrecognized arguments: --assignee x\n"),
+            "UNSET G02 #103 settings: ",
+        ),
+    ],
+)
+def test_rows_a_failed_set_on_one_row_never_stops_the_pass(
+    repo: ScratchRepo,
+    prep: FakePrepare,
+    skill: Path,
+    reply: tuple[str, int, str],
+    line: str,
+) -> None:
+    x, nums = setup_rows(repo, skill)
+    calls = selective_prepare(repo, {nums["G02"]: reply})
+    res = run_rows(repo, skill, x)
+    assert res.code == 1, (res.stdout, res.stderr)
+    (got,) = row_lines(res, "UNSET")
+    assert got.startswith(line)
+    # every other row was visited and is SET; the failed row has no SET line
+    assert [x.split()[1] for x in row_lines(res, "SET")] == [
+        "G01",
+        "G01C",
+        "C1",
+        "U1",
+    ]
+    assert calls.read_text(encoding="utf-8").split() == [
+        str(nums[r]) for r in DEFAULT_IDS
+    ]
+    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=0 unset=1"
+    # the failed row stays filed: a rerun repeats the call
+    assert len(creates(repo)) == 5
+
+
+def test_rows_unset_counts_every_unset_line_and_exit_code_follows(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(repo, skill)
+    selective_prepare(
+        repo,
+        {
+            nums["G01"]: ("not set: a: x\nnot set: b: y\nprepare: partial\n", 0, ""),
+            nums["U1"]: ("not set: c: z\nprepare: partial\n", 0, ""),
+        },
+    )
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert row_lines(res, "UNSET") == [
+        "UNSET G01 #101 a: x",
+        "UNSET G01 #101 b: y",
+        "UNSET U1 #105 c: z",
+    ]
+    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=0 unset=3"
+
+
+def test_rows_read_back_failures_are_unset_lines_of_the_row(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    views = {
+        "G01": view_json(row_body("G01"), type_name=None),
+        "G01C": view_json(
+            row_body("G01C"), type_name="Test", labels=("enhancement", TRIGGER)
+        ),
+        "G02": view_json("## Feature Summary\nplain text\n", type_name="Test"),
+        "C1": view_json(
+            row_body("C1").replace("<!-- sc:release-testing row=C1", "<!-- x"),
+            type_name="Test",
+        ),
+        "U1": view_json(row_body("U1"), type_name="Task"),
+    }
+    x, _ = setup_rows(repo, skill, views=views)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    got = row_lines(res, "UNSET")
+    assert [line.split(": ")[0] for line in got] == [
+        "UNSET G01 #101 type",
+        "UNSET G01C #102 label",
+        "UNSET G02 #103 body",
+        "UNSET C1 #104 body",
+        "UNSET U1 #105 type",
+    ]
+    assert "the row marker for C1 is missing" in got[3]
+    assert TRIGGER in got[1]
+    assert row_lines(res, "SET") == []
+    assert res.lines[-1] == "ROWS filed=5 exists=0 orphan=0 unset=5"
+
+
+def test_rows_a_failed_view_is_an_unset_for_type_label_and_body(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(repo, skill)
+    repo.gh.fail(rf"^issue view {nums['U1']} ", stderr="HTTP 502")
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert [line.split(":")[0] for line in row_lines(res, "UNSET")] == [
+        "UNSET U1 #105 type",
+        "UNSET U1 #105 label",
+        "UNSET U1 #105 body",
+    ]
+    assert len(row_lines(res, "SET")) == 4
+
+
+# -- no_assignees, human rows, safety ---------------------------------------------------------
+
+
+def test_rows_without_an_assignee_block_refuses_before_any_create(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x = make_world(repo, skill)
+    list_issues(repo, rows_parent(x, no_block=True))
+    arm_rows(repo)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert res.line.startswith("REFUSE no_assignees: ")
+    assert creates(repo) == [] and prep.calls() == []
+    assert_rows_writes_only_the_creates(repo, 0)
+
+
+def test_rows_with_a_block_that_is_not_confirmed_is_no_assignees(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x = make_world(repo, skill)
+    parent = rows_parent(x)
+    parent["body"] = parent["body"].replace(" confirmed", "")
+    list_issues(repo, parent)
+    arm_rows(repo)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
+    assert creates(repo) == []
+
+
+def test_rows_a_row_with_no_line_in_the_block_refuses_naming_it(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    table = {k: v for k, v in ROW_TABLE.items() if k not in ("C1", "G02")}
+    x, _ = setup_rows(repo, skill, table=table)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert res.line.startswith("REFUSE no_assignees: ")
+    assert " G02 C1;" in res.line or " G02 C1" in res.line
+    assert creates(repo) == [] and prep.calls() == []
+
+
+HUMAN_STEPS = """covers: cmd:person
+
+### Tier A
+#### Step 1 [PERSON]
+**Expected result:** the person says yes
+
+### Tier C
+#### Step 2 [PERSON]
+**Expected result:** the person says yes
+"""
+HUMAN_ROWS = [
+    ("G03", "Person check", "cmd:person", "G03-p.md", "src/p/**", "no", "Simple")
+]
+
+
+@pytest.mark.parametrize("table", [{"G03": "-"}, {}])
+def test_rows_a_human_row_is_left_unassigned(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path, table: dict[str, str]
+) -> None:
+    x, nums = setup_rows(
+        repo,
+        skill,
+        rows=HUMAN_ROWS,
+        steps={"G03-p.md": HUMAN_STEPS},
+        table=table,
+        ids=["G03", "G03C"],
+    )
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert [line.split()[1] for line in row_lines(res, "FILED")] == ["G03", "G03C"]
+    for n in nums.values():
+        args = helper_args(prep)[str(n)]
+        assert "--no-assign" in args and "--assignee" not in args
+        assert args[args.index("--complexity") + 1] == "complex"
+    titles = [c[c.index("--title") + 1] for c in creates(repo)]
+    assert titles == [
+        "[TEST G03] Person check (human) (candidate #41)",
+        "[TEST G03C] Person check (Tier C, live session) (human) (candidate #41)",
+    ]
+    for text in create_bodies(repo).values():
+        assert text.startswith("Runner: human\n")
+
+
+def test_rows_a_person_named_for_a_human_row_is_used(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(
+        repo,
+        skill,
+        rows=HUMAN_ROWS,
+        steps={"G03-p.md": HUMAN_STEPS},
+        table={"G03": "lou-login"},
+        ids=["G03", "G03C"],
+    )
+    assert run_rows(repo, skill, x).code == 0
+    args = helper_args(prep)[str(nums["G03"])]
+    assert args[args.index("--assignee") + 1] == "lou-login"
+
+
+def test_rows_a_group_with_one_agent_step_is_not_human(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    steps = {"G03-p.md": HUMAN_STEPS.replace("Step 2 [PERSON]", "Step 2")}
+    x, _ = setup_rows(
+        repo,
+        skill,
+        rows=HUMAN_ROWS,
+        steps=steps,
+        table={"G03": "lou-login"},
+        ids=["G03", "G03C"],
+    )
+    assert run_rows(repo, skill, x).code == 0
+    assert create_bodies(repo)["G03"].startswith("Runner: agent\n")
+    assert create_bodies(repo)["G03C"].startswith("Runner: live\n")
+
+
+def test_rows_a_safety_row_gets_urgent_and_the_others_high(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(repo, skill)
+    assert run_rows(repo, skill, x).code == 0
+    calls = helper_args(prep)
+    prios = {
+        rid: calls[str(n)][calls[str(n)].index("--priority") + 1]
+        for rid, n in nums.items()
+    }
+    assert prios == {
+        "G01": "high",
+        "G01C": "high",
+        "G02": "high",
+        "C1": "urgent",
+        "U1": "high",
+    }
+    bodies = create_bodies(repo)
+    assert "## Priority\nUrgent: " in bodies["C1"]
+    assert all("## Priority\nHigh: " in bodies[r] for r in ("G01", "G01C", "G02", "U1"))
+    assert "Safety: yes\n" in bodies["C1"] and "Safety: no\n" in bodies["U1"]
+
+
+# -- the promotion pull request -----------------------------------------------------------------
+
+
+def test_rows_promotion_pr_is_the_newest_one_of_the_running_login(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    promotion = [
+        {"number": 31, "author": {"login": ME}},
+        {"number": 36, "author": {"login": ME}},
+        {"number": 90, "author": {"login": "stranger"}},
+    ]
+    x, _ = setup_rows(repo, skill, promotion=promotion)
+    res = run_rows(repo, skill, x)
+    assert res.code == 0
+    assert row_lines(res, "WARN") == []
+    assert "Promotion pull request: #36;" in create_bodies(repo)["G01"]
+    (call,) = [c for c in repo.gh.calls() if c[:2] == ["pr", "list"]]
+    assert call == [
+        "pr",
+        "list",
+        "--repo",
+        REPO_SLUG,
+        "--state",
+        "merged",
+        "--head",
+        f"promote-{x[:7]}",
+        "--base",
+        repo.roles.staging,
+        "--json",
+        "number,author",
+    ]
+
+
+@pytest.mark.parametrize("how", ["empty", "stranger", "fails", "not_json"])
+def test_rows_no_promotion_pr_fills_none_found_and_warns_once(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path, how: str
+) -> None:
+    promotion = {
+        "empty": [],
+        "stranger": [{"number": 90, "author": {"login": "stranger"}}],
+        "fails": [],
+        "not_json": "<html>",
+    }[how]
+    x, _ = setup_rows(repo, skill, promotion=promotion)
+    if how == "fails":
+        repo.gh.fail(r"^pr list ", stderr="HTTP 502")
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, (res.stdout, res.stderr)
+    (warn,) = row_lines(res, "WARN")
+    assert res.lines[0] == warn and warn.startswith("WARN promotion_pr: ")
+    assert f"promote-{x[:7]}" in warn
+    for text in create_bodies(repo).values():
+        assert "Promotion pull request: #none found;" in text
+
+
+# -- the parent and the commit -----------------------------------------------------------------------
+
+
+def test_rows_refuses_a_parent_that_is_not_an_open_candidate_of_the_login(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x = make_world(repo, skill)
+    arm_rows(repo)
+    for issues in (
+        [],
+        [rows_parent(x, author="stranger")],
+        [rows_parent(x, number=40)],
+    ):
+        list_issues(repo, *issues)
+        res = run_rows(repo, skill, x)
+        assert res.code == 1 and res.line.startswith("REFUSE no_parent: #41 ")
+    assert creates(repo) == []
+
+
+def test_rows_refuses_a_commit_that_is_not_the_parents(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, _ = setup_rows(repo, skill)
+    other = "d" * 40
+    res = run_rows(repo, skill, other)
+    assert res.code == 1
+    assert res.line == f"REFUSE candidate_open P=41 X={x}"
+    assert creates(repo) == []
+    # a short commit that starts the parent's X is accepted
+    assert run_rows(repo, skill, x[:9].upper()).code == 0
+
+
+def test_rows_unreadable_step_file_refuses_before_any_create(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    steps = {k: v for k, v in DEFAULT_STEPS.items() if k != "G02-b.md"}
+    x, _ = setup_rows(repo, skill, steps=steps)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert res.line.startswith(
+        "REFUSE no_steps: cannot read docs/testing/release/G02-b.md"
+    )
+    assert creates(repo) == []
+
+
+def test_rows_a_cross_cutting_row_without_its_entry_refuses(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    steps = {
+        **DEFAULT_STEPS,
+        "XC-cross-cutting.md": XC_STEPS.replace("row: U1", "row: B9"),
+    }
+    x, _ = setup_rows(repo, skill, steps=steps)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert "has no entry '#### row: U1'" in res.line
+    assert creates(repo) == []
+
+
+def test_rows_a_malformed_catalogue_row_refuses(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    rows = [("G01", "Routing", "cmd:help", "G01-a.md", "src/a/**", "maybe", "Medium")]
+    x, _ = setup_rows(repo, skill, rows=rows)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1 and res.line.startswith("REFUSE bad_catalogue: ")
+    rows = [("G01", "Routing", "cmd:help", "../x.md", "src/a/**", "no", "Medium")]
+    steps = {"G01-a.md": G01_STEPS + "\n"}  # another commit for the second catalogue
+    x, _ = setup_rows(repo, skill, rows=rows, steps=steps)
+    assert run_rows(repo, skill, x).line.startswith("REFUSE bad_catalogue: ")
+    assert creates(repo) == []
+
+
+def test_rows_more_than_49_rows_refuses_before_any_create(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    ids = [f"C{k}" for k in range(1, 51)]
+    rows = [
+        (i, f"Check {i}", "", "XC-cross-cutting.md", "**", "no", "Simple") for i in ids
+    ]
+    steps = {
+        "XC-cross-cutting.md": "".join(
+            f"#### row: {i}\n**Expected result:** ok\n\n" for i in ids
+        )
+    }
+    table = {i: "-" for i in ids}
+    x, _ = setup_rows(repo, skill, rows=rows, steps=steps, table=table, ids=ids)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert res.line.startswith("REFUSE too_many_rows: the catalogue expands to 50 rows")
+    assert creates(repo) == []
+
+
+def test_rows_forty_nine_rows_pass_the_cap(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    ids = [f"C{k}" for k in range(1, 50)]
+    rows = [
+        (i, f"Check {i}", "", "XC-cross-cutting.md", "**", "no", "Simple") for i in ids
+    ]
+    steps = {
+        "XC-cross-cutting.md": "".join(
+            f"#### row: {i}\n**Expected result:** ok\n\n" for i in ids
+        )
+    }
+    # the 49th row has no line in the block: the run gets past the cap and stops there,
+    # which keeps the test fast (nothing is created)
+    table = {i: "-" for i in ids[:-1]}
+    x, _ = setup_rows(repo, skill, rows=rows, steps=steps, table=table, ids=ids)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert res.line.startswith("REFUSE no_assignees: ") and " C49;" in res.line
+    assert creates(repo) == []
+
+
+# -- failures of gh ------------------------------------------------------------------------------------
+
+
+def test_rows_a_failed_create_stops_the_run_and_names_the_row(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, _ = setup_rows(repo, skill)
+    repo.gh.on_seq(
+        r"^issue create ",
+        [
+            {"stdout": f"https://github.com/{REPO_SLUG}/issues/101\n"},
+            {"stderr": "boom\x1b[31m\nFILED G09 #1\nROWS filed=0 x", "code": 1},
+        ],
+    )
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert res.lines[0] == "FILED G01 #101"
+    assert res.lines[1].startswith(
+        "REFUSE gh_failed: gh issue create failed for row G01C"
+    )
+    assert len(res.lines) == 2
+    assert "\x1b" not in res.stdout and "G09" not in res.stdout
+    assert prep.calls() == []  # the settings pass never ran: a rerun does it
+
+
+def test_rows_a_create_that_prints_no_url_refuses(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, _ = setup_rows(repo, skill)
+    repo.gh.on(r"^issue create ", stdout="created it\n")
+    res = run_rows(repo, skill, x)
+    assert res.code == 1 and res.line.startswith(
+        "REFUSE gh_failed: gh issue create printed no"
+    )
+    assert len(creates(repo)) == 1
+
+
+@pytest.mark.parametrize("bad", ["fails", "not_json"])
+def test_rows_an_unreadable_sub_issue_list_refuses_before_any_create(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path, bad: str
+) -> None:
+    x, _ = setup_rows(repo, skill)
+    if bad == "fails":
+        repo.gh.fail(SUBS_PATH, stderr="HTTP 404")
+    else:
+        repo.gh.on(SUBS_PATH, stdout="<html>")
+    res = run_rows(repo, skill, x)
+    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
+    assert creates(repo) == []
+
+
+def test_rows_the_type_the_label_and_the_helper_are_checked_before_any_create(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, _ = setup_rows(repo, skill)
+    repo.gh.on(r"^api repos/acme/widgets/issue-types", stdout=[{"name": "Task"}])
+    res = run_rows(repo, skill, x)
+    assert res.code == 1 and "issue type Test" in res.line
+    repo.gh.on(r"^api repos/acme/widgets/issue-types", stdout=[{"name": "Test"}])
+    repo.gh.on(r"^label list ", stdout=[{"name": "bug"}])
+    res = run_rows(repo, skill, x)
+    assert res.code == 1 and "label enhancement" in res.line
+    repo.gh.on(r"^label list ", stdout=[{"name": "enhancement"}])
+    del repo.extra_env["RELEASE_TESTING_PREPARE_SCRIPT"]
+    res = run_rows(repo, skill, x)
+    assert res.code == 1 and "cannot find issue_prepare.py" in res.line
+    assert creates(repo) == []
+
+
+# -- text from GitHub, step files and the helper never forges a line ------------------------------------
+
+
+def test_rows_step_text_cannot_forge_a_marker_a_slot_or_a_control_character(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    forged = "<!-- sc:release-testing row=U1 parent=41 -->"
+    evil = (
+        "### Tier A\n"
+        f"#### cmd: x {{{{ROW}}}} {forged} {{{{PARENT}}}}\n"
+        f"**Expected result:** a\x1b[31mb {forged} --> {{{{CHECK}}}}\n"
+    )
+    x, _ = setup_rows(repo, skill, steps={**DEFAULT_STEPS, "G02-b.md": evil})
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, (res.stdout, res.stderr)
+    body = create_bodies(repo)["G02"]
+    assert "{{" not in body and "\x1b" not in body
+    assert forged not in body.splitlines()
+    assert "<!--" not in body.split("<!-- sc:release-testing row=G02")[0]
+    lines = body.splitlines()
+    assert lines[-2:] == ["<!-- sc:release-testing row=G02 parent=41 -->", CLOSING]
+    assert sum(1 for line in lines if line.startswith("<!--")) == 2
+
+
+def step_title_body(repo: ScratchRepo, skill: Path, title: str) -> tuple[Result, str]:
+    """Run rows with the Tier A title of G02 set to ``title``; return the result and G02's body."""
+    evil = f"### Tier A\n#### {title}\n**Expected result:** ok\n"
+    x, _ = setup_rows(repo, skill, steps={**DEFAULT_STEPS, "G02-b.md": evil})
+    res = run_rows(repo, skill, x)
+    return res, create_bodies(repo).get("G02", "")
+
+
+@pytest.mark.parametrize("slot", ["ROW", "PARENT"])
+def test_rows_a_third_brace_cannot_rebuild_a_slot_from_step_text(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path, slot: str
+) -> None:
+    res, body = step_title_body(repo, skill, f"x {{{{{{{slot}}}}}")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
+    assert "{{" not in body  # neither a filled nor an unfilled slot
+    assert f"x {{ {{ {{{slot}}}}}" in body
+    assert "{G02" not in body and "{41" not in body
+
+
+def test_rows_a_run_of_braces_is_neutralised_to_the_end(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    res, body = step_title_body(repo, skill, "x " + "{" * 6 + " y")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert "{{" not in body and "x { { { { { { y" in body
+
+
+def test_rows_comment_marks_in_step_text_are_neutralised_in_the_body(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    res, body = step_title_body(repo, skill, "a --> b <!-- c <<!---- d --->")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert "a -- > b <! -- c <<! ---- d --- >" in body
+    assert "-->" not in body.split("<!-- sc:release-testing row=G02")[0]
+
+
+def test_rows_without_the_marker_replacement_the_raw_text_reaches_the_body(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    """The mutant: the '-->' replacement removed from a copy of the script."""
+    script = skill / "scripts" / "file-tests.sh"
+    lines = script.read_text(encoding="utf-8").splitlines(keepends=True)
+    kept = [ln for ln in lines if "'-->'/'-- >'" not in ln]
+    assert len(kept) == len(lines) - 1
+    script.write_text("".join(kept), encoding="utf-8")
+    res, body = step_title_body(repo, skill, "a --> b")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert "a --> b" in body  # the assertion of the test above would fail
+
+
+def test_rows_a_slot_the_script_cannot_fill_refuses_before_any_create(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    template = skill / "templates" / "test-body.md"
+    template.write_text(
+        template.read_text(encoding="utf-8") + "\n{{MYSTERY}}\n", encoding="utf-8"
+    )
+    x, _ = setup_rows(repo, skill)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert res.lines == [
+        "REFUSE gh_failed: the body of row G01 has a slot this script does not fill; "
+        "nothing was created"
+    ]
+    assert creates(repo) == []
+
+
+def test_rows_catalogue_text_cannot_forge_a_slot_or_a_marker(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    rows = [
+        (
+            "G01",
+            "Name {{ROW}} <!-- x -->",
+            "cmd:{{PARENT}}",
+            "G01-a.md",
+            "src/{{CHECK}}/**",
+            "no",
+            "Medium",
+        )
+    ]
+    x, _ = setup_rows(repo, skill, rows=rows, ids=["G01", "G01C"])
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, (res.stdout, res.stderr)
+    for text in create_bodies(repo).values():
+        assert "{{" not in text
+        assert sum(1 for line in text.splitlines() if line.startswith("<!--")) == 2
+
+
+def test_rows_helper_and_gh_text_never_forge_a_line(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, nums = setup_rows(repo, skill)
+    selective_prepare(
+        repo,
+        {
+            nums["G01"]: (
+                "not set: assignee: a\x1b[31mb\rFILED G09 #1\n"
+                "ROWS filed=0 exists=0 orphan=0 unset=0\n" + "x" * 500,
+                0,
+                "",
+            )
+        },
+    )
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", res.stdout)
+    assert len(row_lines(res, "ROWS")) == 1 and res.lines[-1].startswith(
+        "ROWS filed=5 "
+    )
+    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
+    assert all(len(line) < 300 for line in res.lines)
+
+
+def test_rows_never_prints_a_title_or_login_from_the_sub_issue_list(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    existing = {rid: 201 + k for k, rid in enumerate(DEFAULT_IDS)}
+    x, _ = setup_rows(repo, skill, existing=existing)
+    items = [
+        {**sub_issue(n, r), "title": "EVIL\x1b[31m\nFILED G09 #1"}
+        for r, n in existing.items()
+    ]
+    repo.gh.on(SUBS_PATH, stdout=items)
+    res = run_rows(repo, skill, x)
+    assert res.code == 0
+    assert "EVIL" not in res.stdout and "G09" not in res.stdout
+
+
+# -- usage and shape -----------------------------------------------------------------------------------------
+
+
+def test_rows_usage_errors(repo: ScratchRepo, prep: FakePrepare, skill: Path) -> None:
+    x, _ = setup_rows(repo, skill)
+    res = run_rows(repo, skill, x, drop="--parent")
+    assert res.code == 2 and "missing --parent" in res.stderr and res.stdout == ""
+    res = run_rows(repo, skill, x, parent="abc")
+    assert res.code == 2 and "--parent needs an issue number" in res.stderr
+    for drop in ("--commit", "--development", "--staging", "--release"):
+        res = run_rows(repo, skill, x, drop=drop)
+        assert res.code == 2 and f"missing {drop}" in res.stderr, drop
+    res = run_rows(repo, skill, x, "--team", "f")
+    assert res.code == 2 and "--team is not an option of rows" in res.stderr
+    res = run_rows(repo, skill, x, "--assignees", "f")
+    assert res.code == 2 and "--assignees is not an option of rows" in res.stderr
+    for sub in ("open", "propose"):
+        res = repo.run(FILE_TESTS, sub, "--parent", "41", *repo.roles.args())
+        assert res.code == 2 and f"--parent is not an option of {sub}" in res.stderr
+    assert repo.gh.calls() == []
+
+
+def test_rows_reuses_the_read_back_and_the_settings_call_of_open() -> None:
+    text = FILE_TESTS.read_text(encoding="utf-8")
+    # one copy of the read-back, one helper call, two parent/row creates
+    assert text.count("--json issueType,labels,body") == 1
+    assert text.count('uv run --no-project python "$PREPARE"') == 1
+    assert text.count("$(gh issue create --repo") == 2

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
index c1b91ec50..2e04e4dd7 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -881,6 +881,7 @@ TABLE=""        # the lines '<row> <login|->' of the parent's assignee block
 PROMO_PR=""     # the number of the promotion pull request, or 'none found'
 SUBS='[]'       # the sub-issues of the parent written by the running login
 ROW=""          # the JSON object of the row being handled
+BODY=""         # the filled body of the row being handled (build_body)
 MISSING_ROWS="" # row ids with no line in the assignee block
 STEP_TEXT=""    # the text of the step file last read by load_steps
 declare -A STEP_CACHE=()
@@ -894,9 +895,10 @@ R_RUNNER="" R_TIERS="" R_TESTS="" R_ENTRIES="" R_HUMAN=0
 neutral() {
     local t
     t=$(printf '%s' "$1" | tr -d '\000-\037\177')
-    t=${t//'{{'/'{ {'}
-    t=${t//'<!--'/'<! --'}
-    t=${t//'-->'/'-- >'}
+    # one pass leaves a slot behind in '{{{X}}' ('{ {{X}}'), so each is repeated until it is gone
+    while [[ "$t" == *'{{'* ]]; do t=${t//'{{'/'{ {'}; done
+    while [[ "$t" == *'<!--'* ]]; do t=${t//'<!--'/'<! --'}; done
+    while [[ "$t" == *'-->'* ]]; do t=${t//'-->'/'-- >'}; done
     printf '%s' "$t"
 }
 
@@ -1100,10 +1102,10 @@ found_number() {
         '[.[] | select(.body | split("\n") | any(rtrimstr("\r") == $m)) | .number] | min // empty' <<<"$SUBS"
 }
 
-# create_row: files the current row (ROW); ISSUE_N = its number. A failure refuses: the rows
-# filed so far are found again by their marker when rows is run again.
-create_row() {
-    local id check body title url file
+# build_body: BODY = the row body template of the current row (ROW) with every slot filled.
+# Refuses when a slot is left (a slot this script does not fill, or one that text made).
+build_body() {
+    local id check body
     id=$(rv id)
     check=$(rv check)
     shopt -u patsub_replacement 2>/dev/null
@@ -1130,10 +1132,20 @@ create_row() {
     body=${body//'{{ROW}}'/"$id"}
     body=${body//'{{PROMOTION_PR}}'/"$PROMO_PR"}
     case "$body" in
-        *'{{'*) refuse gh_failed "the row body template has a slot this script does not fill; nothing more was created" ;;
+        *'{{'*) refuse gh_failed "the body of row $id has a slot this script does not fill; nothing was created" ;;
     esac
+    BODY=$body
+}
+
+# create_row: files the current row (ROW); ISSUE_N = its number. A failure refuses: the rows
+# filed so far are found again by their marker when rows is run again.
+create_row() {
+    local id check title url file
+    id=$(rv id)
+    check=$(rv check)
+    build_body
     file="$WORK/row-$id.md"
-    printf '%s' "$body" >"$file"
+    printf '%s' "$BODY" >"$file"
     title="[TEST $id] $check (candidate #$P)"
     [ "$(rv human)" != 1 ] || title="[TEST $id] $check (human) (candidate #$P)"
     url=$(gh issue create --repo "$R" --type "$ROW_TYPE" --label "$PARENT_LABEL" --parent "$P" \
@@ -1187,6 +1199,12 @@ cmd_rows() {
     find_promotion_pr
     read_subs
 
+    # Dry run: every row body is filled and checked for a left slot before the first create.
+    for ((i = 0; i < total; i++)); do
+        ROW=$(jq -c --argjson i "$i" '.[$i]' <<<"$ROWS_JSON")
+        build_body
+    done
+
     # First pass: find or file every row.
     for ((i = 0; i < total; i++)); do
         ROW=$(jq -c --argjson i "$i" '.[$i]' <<<"$ROWS_JSON")
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index 6102bc6e7..a1ccc450b 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -2952,6 +2952,74 @@ def test_rows_step_text_cannot_forge_a_marker_a_slot_or_a_control_character(
     assert sum(1 for line in lines if line.startswith("<!--")) == 2
 
 
+def step_title_body(repo: ScratchRepo, skill: Path, title: str) -> tuple[Result, str]:
+    """Run rows with the Tier A title of G02 set to ``title``; return the result and G02's body."""
+    evil = f"### Tier A\n#### {title}\n**Expected result:** ok\n"
+    x, _ = setup_rows(repo, skill, steps={**DEFAULT_STEPS, "G02-b.md": evil})
+    res = run_rows(repo, skill, x)
+    return res, create_bodies(repo).get("G02", "")
+
+
+@pytest.mark.parametrize("slot", ["ROW", "PARENT"])
+def test_rows_a_third_brace_cannot_rebuild_a_slot_from_step_text(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path, slot: str
+) -> None:
+    res, body = step_title_body(repo, skill, f"x {{{{{{{slot}}}}}")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
+    assert "{{" not in body  # neither a filled nor an unfilled slot
+    assert f"x {{ {{ {{{slot}}}}}" in body
+    assert "{G02" not in body and "{41" not in body
+
+
+def test_rows_a_run_of_braces_is_neutralised_to_the_end(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    res, body = step_title_body(repo, skill, "x " + "{" * 6 + " y")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert "{{" not in body and "x { { { { { { y" in body
+
+
+def test_rows_comment_marks_in_step_text_are_neutralised_in_the_body(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    res, body = step_title_body(repo, skill, "a --> b <!-- c <<!---- d --->")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert "a -- > b <! -- c <<! ---- d --- >" in body
+    assert "-->" not in body.split("<!-- sc:release-testing row=G02")[0]
+
+
+def test_rows_without_the_marker_replacement_the_raw_text_reaches_the_body(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    """The mutant: the '-->' replacement removed from a copy of the script."""
+    script = skill / "scripts" / "file-tests.sh"
+    lines = script.read_text(encoding="utf-8").splitlines(keepends=True)
+    kept = [ln for ln in lines if "'-->'/'-- >'" not in ln]
+    assert len(kept) == len(lines) - 1
+    script.write_text("".join(kept), encoding="utf-8")
+    res, body = step_title_body(repo, skill, "a --> b")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert "a --> b" in body  # the assertion of the test above would fail
+
+
+def test_rows_a_slot_the_script_cannot_fill_refuses_before_any_create(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    template = skill / "templates" / "test-body.md"
+    template.write_text(
+        template.read_text(encoding="utf-8") + "\n{{MYSTERY}}\n", encoding="utf-8"
+    )
+    x, _ = setup_rows(repo, skill)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert res.lines == [
+        "REFUSE gh_failed: the body of row G01 has a slot this script does not fill; "
+        "nothing was created"
+    ]
+    assert creates(repo) == []
+
+
 def test_rows_catalogue_text_cannot_forge_a_slot_or_a_marker(
     repo: ScratchRepo, prep: FakePrepare, skill: Path
 ) -> None:

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:892 anchor="without anything that could be read as a body slot or as a marker line" chk=n,y,n,n family=injection-neutral fix=make neutral repeat the {{ replacement until no {{ is left and add a test with {{{ in a step title first=A1 origin=new: neutral turns {{{ROW}} into { {{ROW}} which still holds a slot; a step title like that makes rows create two issues and then refuse gh_failed at the unfilled-slot guard, and every rerun stops at the same row; the comment that everything that can refuse is done before the first create is untrue for this input

Saved-probe re-check hit locations (may be empty): file-tests.sh:893
file-tests.sh:894
file-tests.sh:895
file-tests.sh:962
file-tests.sh:965
file-tests.sh:1026
file-tests.sh:1027
file-tests.sh:1035
file-tests.sh:1041
file-tests.sh:1051
file-tests.sh:1188
file-tests.sh:1202
tests/skills/test_release_testing_file_tests.py:2975
tests/skills/test_release_testing_file_tests.py:2983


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
