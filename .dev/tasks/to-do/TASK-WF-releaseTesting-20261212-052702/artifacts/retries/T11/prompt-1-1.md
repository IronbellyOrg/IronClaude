33ee88526c209adaa7ba06c3bd76ca3b8440f469
Review one task for spec compliance.

Task brief: ## Task 11: Add file-tests.sh open

Depends on: Task 5, Task 10

Covers D4.2, D4.5 (parent column), D4.6 (assignee block) and D13 item 3a. Add `open [--commit X] [--assignees F]` (with the three role arguments) to `scripts/file-tests.sh`: it reads the running login, lists open issues with `gh issue list --repo <R> --state open --limit 500 --json number,title,body,author` and keeps only a candidate parent whose author equals that login. One found with the same `X` runs the settings pass on the parent (through `issue_prepare.py`, found under `~/.claude/skills/sc-issue-protocol/scripts/` first then the project `.claude/skills/` copy, with the call line of D4.5) and prints `PARENT <P> X=<X> state=open`; another `X` prints `REFUSE candidate_open P=<P> X=<X>`; two found refuse naming both. None found runs `promote.sh check`, requires `--assignees` (else `REFUSE no_assignees`), checks every login against the push collaborators (`REFUSE assignee_refused`), checks `gh api repos/<R>/issue-types` and `gh label list` for the wanted type and label, creates the parent with `gh issue create --type Task --label enhancement` and the 11-heading body of `templates/parent-body.md` holding the candidate marker and the assignee block, runs the settings pass, reads back the type, the label, the absence of the watcher's trigger label and the body (both markers and the 11 headings) and prints `PARENT <P> X=<X> state=new`. A failed set or read-back is an `UNSET parent <item>: <reason>` line (`UNSET type`, `UNSET label`, `UNSET body`, or the helper's item) and exit 1; the script reads the helper's lines, not its exit code: every `not set:` line or a last line other than `prepare: complete` is an UNSET. Extend `tests/skills/test_release_testing_file_tests.py` with the item 3a cases for `open`.

Acceptance criteria:
- Tests cover `state=new`, `state=open` (including a rerun after a failed first settings pass, which runs the pass again and exits 1 on an UNSET), `candidate_open`, two parents, a foreign author, `no_assignees`, `assignee_refused`, and an installed helper without the new flags (exit 2 becomes an UNSET).
- A test for each of `UNSET type`, `UNSET label` and `UNSET body` (a fake `gh issue view` that returns no type, no label, a body without a marker) asserts exit 1, and a test asserts that a present trigger label is an UNSET.
- A test feeds a fake helper output with a `not set:` line and one ending `prepare: partial` and asserts exit 1.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: 33ee88526c209adaa7ba06c3bd76ca3b8440f469
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
index c03f21420..97b1b6351 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -3,7 +3,9 @@
 #
 # Usage   : file-tests.sh propose --commit <X> --development <role value> --staging <role value>
 #                                 --release <role value> [--team <file>]
-#           (later subcommands, one cmd_<name> function each: open, rows)
+#           file-tests.sh open [--commit <X>] [--assignees <file>] --development <role value>
+#                              --staging <role value> --release <role value>
+#           (a later subcommand, one cmd_<name> function each: rows)
 # Roles   : the three role arguments have no default and no file path; a missing one is a
 #           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
 #           file); this script never reads it and types no branch name. The remote is the
@@ -26,6 +28,51 @@
 #           are 'git remote get-url origin', 'git show <X>:<step file>' and what promote.sh
 #           check does (a fetch of the remote-tracking copies). It reads no stdin.
 #
+# OPEN (D4.2, D4.5, D4.6): the lock and the state of a run, one open candidate parent issue.
+#   It reads the running login, lists the open issues and keeps the candidate parents of that
+#   login (title '[RELEASE TEST] candidate ', the candidate marker, author = the login).
+#   - one parent, the same X (or no --commit): the settings pass runs on it again (a first pass
+#     that failed is finished here), the read-backs run, and PARENT <P> X=<X> state=open is
+#     printed. The assignee block of the parent body is the only source of the parent's
+#     assignee; --assignees is not read. No block: REFUSE no_assignees.
+#   - one parent, another X: REFUSE candidate_open P=<P> X=<X> (the open parent's X), exit 1.
+#   - two parents: REFUSE candidate_open: <both, with their X>, exit 1.
+#   - no parent: --commit is needed (usage error otherwise); promote.sh check runs first (its
+#     refusal is printed and stops here, nothing written); --assignees is needed (REFUSE
+#     no_assignees, also for a file that is not a well-formed table); every login of the file
+#     must be a collaborator with push permission (REFUSE assignee_refused naming the logins);
+#     the issue type Task and the label enhancement must exist in the repository (REFUSE
+#     gh_failed otherwise, before anything is written); then the one write of this script,
+#       gh issue create --repo <R> --type Task --label enhancement --title
+#           "[RELEASE TEST] candidate <sha7>" --body-file <templates/parent-body.md filled>
+#     the settings pass, the read-backs and PARENT <P> X=<X> state=new.
+# Output  : open prints, one stdout line each, in this order:
+#   UNSET parent <item>: <reason>             a setting or read-back that failed (zero or more)
+#   PARENT <P> X=<X> state=new|open           always the last line once the parent is known
+#   REFUSE <token>: <what to do>              exit 1 (candidate_open prints the form above)
+#   usage text on stderr only                 exit 2
+#   Exit 0 only with no UNSET line. UNSET items: type, label (also the watcher's trigger label
+#   being present), body (the candidate marker, the closing marker, a heading), the helper's
+#   own items (assignee, Complexity, Priority, Status, Project, Iteration current ...) and
+#   settings (the helper ended without 'prepare: complete': e.g. an installed helper without the
+#   new flags, which exits 2).
+# Settings: one call of issue_prepare.py per issue (D4.5), made with
+#       uv run --no-project python <issue_prepare.py> --repo <R> --issue <P> --no-label
+#           --assignee <login> --priority high --complexity complex --status backlog
+#           --iteration current --membership-reads 3 --out <file>
+#           (the parent is High and Complex, assigned to the 'parent' line of the block).
+#   The helper is found at ~/.claude/skills/sc-issue-protocol/scripts/ first, then at the
+#   project .claude/skills/sc-issue-protocol/scripts/ copy. The script reads the helper's
+#   lines and not its exit code: every 'not set:' line, and a last line other than
+#   'prepare: complete', is an UNSET.
+# Test-only: the environment variable RELEASE_TESTING_PREPARE_SCRIPT replaces the search for
+#   issue_prepare.py. It is read from the environment only and exists for the tests.
+# Contract: open writes nothing but the one issue (gh issue create) and what the helper writes
+#   (its own calls); its other gh calls are reads: 'gh api user', 'gh issue list', 'gh api
+#   repos/<R>/collaborators --paginate', 'gh api repos/<R>/issue-types', 'gh label list',
+#   'gh issue view'. Values reach the issue body through bash, never through a sed or awk
+#   program.
+#
 # THE ASSIGNEE BLOCK (D4.6): the one text form that open (Task 11) writes into the parent
 # body and that rows (Task 12) and propose read back. It is the only copy of that form;
 # render_assignee_block and read_assignee_block below are its writer and its reader.
@@ -69,6 +116,21 @@ TEAM_PATH=""
 TEAM_STATE=""
 TEAM_WHY=""
 CAND=""     # JSON array of the open candidate parents of the running login
+ASSIGNEES_ARG=""
+WORK=""     # private temporary folder of open (removed on exit)
+PREPARE=""  # the settings helper issue_prepare.py
+UNSETS=0    # the number of UNSET lines printed by open
+COLLAB_LOGINS=""  # newline-separated logins of the collaborators with push permission
+P=""        # the number of the candidate parent issue
+TEMPLATE=""     # the text of templates/parent-body.md
+ASSIGN_BLOCK="" # the assignee block rendered from --assignees
+ASSIGN_TABLE="" # the lines '<row> <login|->' of that block
+
+PARENT_TYPE='Task'
+PARENT_LABEL='enhancement'
+# The watcher's trigger label (the built-in name of issue_prepare.py): never on a candidate issue.
+TRIGGER_LABEL='issue-watch:trigger'
+CLOSING_MARKER='<!-- sc:issue:create template=issue-feature-simple -->'
 
 BLOCK_OPEN='<!-- sc:release-testing assignees confirmed'
 BLOCK_CLOSE='-->'
@@ -81,7 +143,8 @@ BLOCK_LINE_RE='^(parent|[A-Z][A-Za-z0-9]*) ([A-Za-z0-9][A-Za-z0-9-]*|-)$'
 usage_error() {
     printf 'file-tests.sh: %s\n' "$1" >&2
     printf '%s\n' \
-        'usage: file-tests.sh propose --commit <X> --development <role value> --staging <role value> --release <role value> [--team <file>]' >&2
+        'usage: file-tests.sh propose --commit <X> --development <role value> --staging <role value> --release <role value> [--team <file>]' \
+        '       file-tests.sh open [--commit <X>] [--assignees <file>] --development <role value> --staging <role value> --release <role value>' >&2
     exit 2
 }
 
@@ -96,7 +159,7 @@ parse_flags() {
     shift
     while [ $# -gt 0 ]; do
         case "$1" in
-            --development | --staging | --release | --commit | --team) ;;
+            --development | --staging | --release | --commit | --team | --assignees) ;;
             *) usage_error "unknown argument: $1" ;;
         esac
         name=${1#--}
@@ -115,9 +178,9 @@ parse_flags() {
             commit)
                 [[ "$value" =~ ^[0-9a-fA-F]{7,40}$ ]] || usage_error "--commit needs a commit sha (7 to 40 hex digits)"
                 ;;
-            team)
-                [[ "$value" != -* ]] || usage_error "--team needs a file path"
-                [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--team holds a control character"
+            team | assignees)
+                [[ "$value" != -* ]] || usage_error "--$name needs a file path"
+                [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--$name holds a control character"
                 ;;
         esac
         case "$name" in
@@ -126,6 +189,7 @@ parse_flags() {
             release) REL=$value ;;
             commit) COMMIT=$value ;;
             team) TEAM_ARG=$value ;;
+            assignees) ASSIGNEES_ARG=$value ;;
         esac
         shift 2
     done
@@ -166,9 +230,11 @@ origin_repo() {
 # nothing, when there is no confirmed, closed and well-formed block with a parent line.
 read_assignee_block() {
     local lines line has_parent=0 seen=" "
+    # The awk program reads to the end of its input (no exit at the closing line): an early exit
+    # would make the writer of the pipe (jq, printf) die of SIGPIPE, which pipefail reports.
     lines=$(tr -d '\r' | awk -v first="$BLOCK_OPEN" -v last="$BLOCK_CLOSE" '
-        !inb && $0 == first { inb = 1; next }
-        inb && $0 == last { done = 1; exit }
+        !done && !inb && $0 == first { inb = 1; next }
+        inb && $0 == last { done = 1; inb = 0; next }
         inb { buf = buf $0 "\n" }
         END { if (done) printf "%s", buf }') || return 1
     [ -n "$lines" ] || return 1
@@ -363,15 +429,25 @@ $team[0] as $t
         end
     ) | .out[] )'
 
-# print_collaborators: COLLAB <login> for each collaborator with push permission.
-print_collaborators() {
+# collaborator_logins: COLLAB_LOGINS = the logins (one per line) of the collaborators with push
+# permission. Call it directly, never in a $(...), so that its refusal ends the script.
+collaborator_logins() {
     local out
     out=$(gh api "repos/$R/collaborators" --paginate </dev/null 2>&1) ||
         refuse gh_failed "gh api repos/$R/collaborators failed: ${out:-no message}"
     # the login test is in jq (\A and \z): a login with a newline in it is skipped, never split
-    jq -r '.[]? | select((.permissions.push == true or .permissions.admin == true)
+    COLLAB_LOGINS=$(jq -r '.[]? | select((.permissions.push == true or .permissions.admin == true)
                          and (.login | type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z")))
-                | "COLLAB " + .login' <<<"$out" 2>/dev/null
+                | .login' <<<"$out" 2>/dev/null)
+}
+
+# print_collaborators: COLLAB <login> for each collaborator with push permission.
+print_collaborators() {
+    local login
+    collaborator_logins
+    while IFS= read -r login; do
+        [ -z "$login" ] || printf 'COLLAB %s\n' "$login"
+    done <<<"$COLLAB_LOGINS"
     return 0
 }
 
@@ -429,18 +505,305 @@ cmd_propose() {
     printf '%s\n' "$proposal"
 }
 
+# ---------------------------------------------------------------------------
+# open
+# ---------------------------------------------------------------------------
+
+# clip <text>: the text without control characters, at most 200 characters (for text of gh and
+# of the helper that is printed in a line of ours: it can never forge a line).
+clip() {
+    printf '%s' "$1" | tr -d '\000-\037\177' | cut -c1-200
+}
+
+# unset_line <item>: <reason>: one UNSET line of the parent (the text is one argument).
+unset_line() {
+    printf 'UNSET parent %s\n' "$1"
+    UNSETS=$((UNSETS + 1))
+}
+
+make_work() {
+    WORK=$(mktemp -d "${TMPDIR:-/tmp}/release-testing-open.XXXXXXXX" 2>/dev/null) ||
+        refuse gh_failed "cannot make a temporary folder"
+    trap 'rm -rf -- "$WORK"' EXIT
+}
+
+# find_prepare_script: PREPARE = the settings helper of the issue skill: the installed copy
+# first, then the project copy. RELEASE_TESTING_PREPARE_SCRIPT replaces the search and exists
+# for the tests only.
+find_prepare_script() {
+    local cand top
+    PREPARE=${RELEASE_TESTING_PREPARE_SCRIPT:-}
+    if [ -z "$PREPARE" ]; then
+        top=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) || top=""
+        for cand in \
+            "$HOME/.claude/skills/sc-issue-protocol/scripts/issue_prepare.py" \
+            "${top:+$top/.claude/skills/sc-issue-protocol/scripts/issue_prepare.py}"; do
+            if [ -n "$cand" ] && [ -f "$cand" ]; then
+                PREPARE=$cand
+                break
+            fi
+        done
+    fi
+    [ -n "$PREPARE" ] && [ -f "$PREPARE" ] ||
+        refuse gh_failed "cannot find issue_prepare.py under ~/.claude/skills/sc-issue-protocol/scripts/ or the project .claude/skills/sc-issue-protocol/scripts/; nothing was written"
+}
+
+# parent_login: stdin = the lines '<row> <login|->'; prints the login of the 'parent' line.
+parent_login() {
+    local key value found=""
+    # reads to the end of its input: an early return would make the writer die of SIGPIPE
+    while read -r key value; do
+        if [ "$key" = parent ] && [ -z "$found" ]; then
+            found=$value
+        fi
+    done
+    [ -n "$found" ] || return 1
+    printf '%s\n' "$found"
+}
+
+# settings_pass <issue> <login>: the one helper call of D4.5 for the parent, then its lines
+# are read (its exit code is not): each 'not set:' line is an UNSET, and so is a last line
+# other than 'prepare: complete' when no 'not set:' line already says what failed.
+settings_pass() {
+    local n=$1 login=$2 out rc line last="" found=0 err why
+    out=$(uv run --no-project python "$PREPARE" --repo "$R" --issue "$n" --no-label \
+        --assignee "$login" --priority high --complexity complex --status backlog \
+        --iteration current --membership-reads 3 --out "$WORK/prepare-$n.json" \
+        </dev/null 2>"$WORK/prepare.err")
+    rc=$?
+    while IFS= read -r line; do
+        line=$(clip "$line")
+        [ -n "$line" ] || continue
+        last=$line
+        case "$line" in
+            "not set: "*)
+                unset_line "${line#not set: }"
+                found=1
+                ;;
+        esac
+    done <<<"$out"
+    if [ "$last" != "prepare: complete" ] && [ "$found" -eq 0 ]; then
+        err=$(clip "$(head -n 1 "$WORK/prepare.err" 2>/dev/null)")
+        why="the helper (exit $rc) did not end with 'prepare: complete'"
+        [ -z "$last" ] || why="$why, its last line was '$last'"
+        [ "$rc" -ne 2 ] || why="$why (an installed helper without the new flags exits 2)"
+        [ -z "$err" ] || why="$why: $err"
+        unset_line "settings: $why"
+    fi
+}
+
+# readback_parent <issue> <X>: the type, the label, the absence of the trigger label and the
+# body of the issue, read with one gh issue view. Each failure is an UNSET line.
+readback_parent() {
+    local n=$1 x=$2 view type labels body item
+    if ! view=$(gh issue view "$n" --repo "$R" --json issueType,labels,body </dev/null 2>"$WORK/view.err") ||
+        ! jq -e 'type == "object"' <<<"$view" >/dev/null 2>&1; then
+        for item in type label body; do
+            unset_line "$item: gh issue view $n failed, so the $item was not read back"
+        done
+        return 0
+    fi
+    type=$(jq -r '(.issueType.name // "") | if type == "string" then . else "" end' <<<"$view" 2>/dev/null)
+    [ "$type" = "$PARENT_TYPE" ] ||
+        unset_line "type: the issue does not have the type $PARENT_TYPE (not applied at create)"
+    labels=$(jq -r '[.labels[]? | .name? | select(type == "string")] | .[]' <<<"$view" 2>/dev/null)
+    if ! grep -qxF -e "$PARENT_LABEL" <<<"$labels"; then
+        unset_line "label: the label $PARENT_LABEL is not on the issue"
+    fi
+    if grep -qxF -e "$TRIGGER_LABEL" <<<"$labels"; then
+        unset_line "label: the watcher's trigger label $TRIGGER_LABEL is on the issue; a person removes it"
+    fi
+    body=$(jq -r '.body // "" | if type == "string" then . else "" end' <<<"$view" 2>/dev/null)
+    body_problem "$body" "$x"
+    [ -z "$BODY_WHY" ] || unset_line "body: $BODY_WHY"
+}
+
+# body_problem <body> <X>: BODY_WHY = what the body lacks (empty when it is whole): the
+# headings of templates/parent-body.md in order, the candidate marker of X and the closing
+# marker, each as a whole line.
+BODY_WHY=""
+body_problem() {
+    local line i=0 has_cand=0 has_close=0 head
+    local -a heads=()
+    local tpl="$SELF_DIR/../templates/parent-body.md"
+    BODY_WHY=""
+    while IFS= read -r head; do
+        heads+=("$head")
+    done < <(grep '^## ' "$tpl")
+    if [ "${#heads[@]}" -eq 0 ]; then
+        BODY_WHY="the template has no headings to compare with"
+        return 0
+    fi
+    while IFS= read -r line; do
+        line=${line%$'\r'}
+        if [ "$i" -lt "${#heads[@]}" ] && [ "$line" = "${heads[$i]}" ]; then
+            i=$((i + 1))
+        fi
+        [ "$line" != "<!-- sc:release-testing candidate X=$x -->" ] || has_cand=1
+        [ "$line" != "$CLOSING_MARKER" ] || has_close=1
+    done <<<"$1"
+    if [ "$i" -lt "${#heads[@]}" ]; then
+        BODY_WHY="the heading '${heads[$i]}' is missing or out of order"
+    elif [ "$has_cand" -eq 0 ]; then
+        BODY_WHY="the candidate marker for X=$x is missing"
+    elif [ "$has_close" -eq 0 ]; then
+        BODY_WHY="the closing marker is missing"
+    fi
+}
+
+# read_template: TEMPLATE = the text of templates/parent-body.md, trailing newline kept.
+read_template() {
+    local file="$SELF_DIR/../templates/parent-body.md"
+    [ -f "$file" ] || refuse gh_failed "cannot find the parent body template next to the scripts folder ($file)"
+    TEMPLATE=$(cat "$file"; printf x)
+    TEMPLATE=${TEMPLATE%x}
+}
+
+# check_assignees: ASSIGN_BLOCK = the block rendered from the --assignees file, after it was
+# validated through the one reader and every login (and the parent's) was found among the
+# collaborators with push permission.
+check_assignees() {
+    local table login bad=""
+    [ -n "$ASSIGNEES_ARG" ] ||
+        refuse no_assignees "no confirmed assignee table: pass --assignees <file> (one '<row> <login|->' line per row and a 'parent <login>' line); ask the owner (propose) first."
+    [ -f "$ASSIGNEES_ARG" ] && [ "$(wc -c <"$ASSIGNEES_ARG" 2>/dev/null)" -le 65536 ] 2>/dev/null ||
+        refuse no_assignees "the assignee table is not a readable file of at most 64 KB"
+    ASSIGN_BLOCK=$(render_assignee_block "$ASSIGNEES_ARG") ||
+        refuse no_assignees "the assignee table is not well formed: a 'parent <login>' line (not '-'), then '<row> <login|->' lines, each line once"
+    table=$(printf '%s\n' "$ASSIGN_BLOCK" | read_assignee_block) ||
+        refuse no_assignees "the assignee table does not read back"
+    collaborator_logins
+    while read -r _ login; do
+        [ "$login" != "-" ] || continue
+        grep -qixF -e "$login" <<<"$COLLAB_LOGINS" || bad="$bad $login"
+    done <<<"$table"
+    [ -z "$bad" ] || {
+        # shellcheck disable=SC2086 # the logins passed the login rule: no space, no glob character
+        bad=$(printf '%s\n' $bad | sort -u | tr '\n' ' ')
+        refuse assignee_refused "not a collaborator with push permission:${bad% }. Ask the owner for another person."
+    }
+    ASSIGN_TABLE=$table
+}
+
+# check_repo_has: the issue type and the label the parent is created with must exist.
+check_repo_has() {
+    local out
+    out=$(gh api "repos/$R/issue-types" </dev/null 2>"$WORK/gh.err") ||
+        refuse gh_failed "gh api repos/$R/issue-types failed: $(clip "$(head -n 1 "$WORK/gh.err")"); nothing was created"
+    jq -e --arg t "$PARENT_TYPE" 'type == "array" and any(.[]; type == "object" and .name == $t)' \
+        <<<"$out" >/dev/null 2>&1 ||
+        refuse gh_failed "the repository does not list the issue type $PARENT_TYPE; nothing was created"
+    out=$(gh label list --repo "$R" --limit 1000 --json name </dev/null 2>"$WORK/gh.err") ||
+        refuse gh_failed "gh label list failed: $(clip "$(head -n 1 "$WORK/gh.err")"); nothing was created"
+    jq -e --arg l "$PARENT_LABEL" 'type == "array" and any(.[]; type == "object" and .name == $l)' \
+        <<<"$out" >/dev/null 2>&1 ||
+        refuse gh_failed "the repository does not have the label $PARENT_LABEL; nothing was created"
+}
+
+# create_parent: fills the template and creates the issue; P = its number.
+create_parent() {
+    local body url rest
+    read_template
+    shopt -u patsub_replacement 2>/dev/null
+    body=${TEMPLATE//'{{COMMIT}}'/"$X"}
+    body=${body//'{{STAGING}}'/"$STG"}
+    body=${body//'{{ASSIGNEES}}'/"$ASSIGN_BLOCK"}
+    case "$body" in
+        *'{{'*) refuse gh_failed "the parent body template has a slot this script does not fill" ;;
+    esac
+    printf '%s' "$body" >"$WORK/parent-body.md"
+    url=$(gh issue create --repo "$R" --type "$PARENT_TYPE" --label "$PARENT_LABEL" \
+        --title "[RELEASE TEST] candidate ${X:0:7}" --body-file "$WORK/parent-body.md" \
+        </dev/null 2>"$WORK/gh.err") ||
+        refuse gh_failed "gh issue create failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
+    url=${url##*$'\n'}
+    rest=${url#https://github.com/}
+    P=${rest##*/}
+    if [ "$rest" = "$url" ] || [[ ! "$P" =~ ^[0-9]+$ ]] ||
+        [ "$(printf '%s' "${rest%/issues/*}" | tr 'A-Z' 'a-z')" != "$(printf '%s' "$R" | tr 'A-Z' 'a-z')" ]; then
+        refuse gh_failed "gh issue create printed no issue URL of $R, so the number is unknown; run open again, it finds the parent by its marker"
+    fi
+}
+
+cmd_open() {
+    local n XP lc table login out rc line
+    parse_flags "commit development staging release assignees" "$@"
+    need_set development staging release
+    origin_repo
+    make_work
+
+    find_candidates
+    n=$(jq 'length' <<<"$CAND")
+    if [ "$n" -gt 1 ]; then
+        refuse candidate_open "two open candidate parents of $ME: $(jq -r '[.[] | "P=\(.number) X=\(.body | capture("<!-- sc:release-testing candidate X=(?<x>[0-9a-f]{40}) -->").x)"] | join(" and ")' <<<"$CAND"); a person closes the extra one."
+    fi
+
+    if [ "$n" -eq 1 ]; then
+        P=$(jq -r '.[0].number' <<<"$CAND")
+        XP=$(jq -r '.[0].body | capture("<!-- sc:release-testing candidate X=(?<x>[0-9a-f]{40}) -->").x' <<<"$CAND")
+        [[ "$P" =~ ^[0-9]+$ ]] && [[ "$XP" =~ ^[0-9a-f]{40}$ ]] ||
+            refuse gh_failed "the open candidate parent could not be read"
+        if [ -n "$COMMIT" ]; then
+            lc=$(printf '%s' "$COMMIT" | tr 'A-F' 'a-f')
+            case "$XP" in
+                "$lc"*) ;;
+                *)
+                    printf 'REFUSE candidate_open P=%s X=%s\n' "$P" "$XP"
+                    exit 1
+                    ;;
+            esac
+        fi
+        table=$(jq -r '.[0].body // ""' <<<"$CAND" | read_assignee_block) ||
+            refuse no_assignees "the open parent #$P has no confirmed assignee block: a person adds it, or drops the candidate."
+        login=$(printf '%s\n' "$table" | parent_login) ||
+            refuse no_assignees "the assignee block of #$P has no parent line"
+        find_prepare_script
+        settings_pass "$P" "$login"
+        readback_parent "$P" "$XP"
+        printf 'PARENT %s X=%s state=open\n' "$P" "$XP"
+        [ "$UNSETS" -eq 0 ] || exit 1
+        return 0
+    fi
+
+    # No parent: the check first (a refusal stops here, nothing is written).
+    need_set commit
+    out=$(bash "$SELF_DIR/promote.sh" check --commit "$COMMIT" --development "$DEV" --staging "$STG" --release "$REL" </dev/null)
+    rc=$?
+    if [ "$rc" -ne 0 ]; then
+        printf '%s\n' "$out"
+        exit "$rc"
+    fi
+    line=${out##*$'\n'}
+    X=${line#CHECK_OK commit=}
+    X=${X%% *}
+    [[ "$X" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "promote.sh check printed no CHECK_OK line"
+
+    check_assignees
+    login=$(printf '%s\n' "$ASSIGN_TABLE" | parent_login) ||
+        refuse no_assignees "the assignee table has no parent line"
+    check_repo_has
+    find_prepare_script
+    create_parent
+    settings_pass "$P" "$login"
+    readback_parent "$P" "$X"
+    printf 'PARENT %s X=%s state=new\n' "$P" "$X"
+    [ "$UNSETS" -eq 0 ] || exit 1
+    return 0
+}
+
 # ---------------------------------------------------------------------------
 # Dispatcher: one function per subcommand.
 # ---------------------------------------------------------------------------
 
 dispatch() {
     if [ $# -eq 0 ]; then
-        usage_error "a subcommand is needed (propose)"
+        usage_error "a subcommand is needed (propose, open)"
     fi
     SUBCMD=$1
     shift
     case "$SUBCMD" in
         propose) cmd_propose "$@" ;;
+        open) cmd_open "$@" ;;
         *) usage_error "unknown subcommand: $SUBCMD" ;;
     esac
 }
diff --git a/tests/skills/release_testing_fakes.py b/tests/skills/release_testing_fakes.py
index f8b72d56a..2041dbfce 100644
--- a/tests/skills/release_testing_fakes.py
+++ b/tests/skills/release_testing_fakes.py
@@ -98,6 +98,18 @@ with open(CALLS, encoding="utf-8") as fh:
 with open(CALLS, "a", encoding="utf-8") as fh:
     fh.write(json.dumps(argv) + "\n")
 
+BODIES = os.environ.get("FAKE_GH_BODIES")
+if BODIES and "--body-file" in argv:
+    # the body file is a temporary file of the script: keep its text for the test
+    path = argv[argv.index("--body-file") + 1]
+    try:
+        with open(path, encoding="utf-8") as fh:
+            text = fh.read()
+    except OSError:
+        text = None
+    with open(BODIES, "a", encoding="utf-8") as fh:
+        fh.write(json.dumps({"argv": argv, "body": text}) + "\n")
+
 with open(STATE, encoding="utf-8") as fh:
     state = json.load(fh)
 
@@ -180,6 +192,7 @@ class FakeGh:
         self.bin_dir = bin_dir
         self.state_path = root / "gh-state.json"
         self.calls_path = root / "gh-calls.jsonl"
+        self.bodies_path = root / "gh-bodies.jsonl"
         self.state: dict = {"rules": [], "fail_all": None}
         bin_dir.mkdir(parents=True, exist_ok=True)
         exe = bin_dir / "gh"
@@ -195,6 +208,7 @@ class FakeGh:
         return {
             "FAKE_GH_STATE": str(self.state_path),
             "FAKE_GH_CALLS": str(self.calls_path),
+            "FAKE_GH_BODIES": str(self.bodies_path),
         }
 
     def on(
@@ -233,6 +247,110 @@ class FakeGh:
         text = self.calls_path.read_text(encoding="utf-8")
         return [json.loads(line) for line in text.splitlines() if line.strip()]
 
+    def bodies(self) -> list[dict]:
+        """Every call that passed ``--body-file``: ``{"argv": [...], "body": <file text>}``."""
+        if not self.bodies_path.exists():
+            return []
+        text = self.bodies_path.read_text(encoding="utf-8")
+        return [json.loads(line) for line in text.splitlines() if line.strip()]
+
+
+# ---------------------------------------------------------------------------
+# The fake settings helper (issue_prepare.py) and the uv that runs it
+# ---------------------------------------------------------------------------
+
+FAKE_PREPARE = r"""
+import json
+import os
+import sys
+
+with open(os.environ["FAKE_PREPARE_CALLS"], "a", encoding="utf-8") as fh:
+    fh.write(json.dumps([__file__, *sys.argv[1:]]) + "\n")
+with open(os.environ["FAKE_PREPARE_STATE"], encoding="utf-8") as fh:
+    reply = json.load(fh)
+sys.stdout.write(reply["stdout"])
+sys.stderr.write(reply["stderr"])
+sys.exit(reply["code"])
+"""
+
+FAKE_UV = """#!/bin/bash
+# Records the arguments and runs the python of the test run: only 'run --no-project python'
+# is accepted, as the skills' scripts call their helpers.
+{ printf '%s\\037' "$@"; printf '\\n'; } >> "$FAKE_UV_LOG"
+if [ "${1:-}" != run ] || [ "${2:-}" != --no-project ] || [ "${3:-}" != python ]; then
+    echo "fake uv: unexpected arguments" >&2
+    exit 97
+fi
+shift 3
+exec "$REAL_PYTHON" "$@"
+"""
+
+PREPARE_COMPLETE = (
+    "prepared: assignee @kim-login\n"
+    "prepared: field Complexity Complex\n"
+    "prepared: field Priority High\n"
+    "prepared: Status Backlog\n"
+    "prepared: Iteration current (Iteration 4)\n"
+    "prepare: complete\n"
+)
+
+
+class FakePrepare:
+    """A fake settings helper and a fake ``uv`` first on ``PATH``.
+
+    The script finds the helper through ``RELEASE_TESTING_PREPARE_SCRIPT`` (``env()``);
+    ``install_at`` also copies it where the script looks without that variable. The helper
+    prints the reply set with ``reply`` and records ``[its own path, *arguments]`` in
+    ``calls()``; the fake ``uv`` records its arguments in ``uv_calls()``.
+    """
+
+    def __init__(self, bin_dir: Path, root: Path) -> None:
+        self.script = root / "fake_issue_prepare.py"
+        self.script.write_text(FAKE_PREPARE, encoding="utf-8")
+        self.state_path = root / "prepare-state.json"
+        self.calls_path = root / "prepare-calls.jsonl"
+        self.uv_log = root / "uv-calls.log"
+        for path in (self.calls_path, self.uv_log):
+            path.write_text("", encoding="utf-8")
+        uv = bin_dir / "uv"
+        uv.write_text(FAKE_UV, encoding="utf-8")
+        uv.chmod(0o755)
+        self.reply()
+
+    def reply(
+        self, stdout: str = PREPARE_COMPLETE, stderr: str = "", code: int = 0
+    ) -> None:
+        self.state_path.write_text(
+            json.dumps({"stdout": stdout, "stderr": stderr, "code": code}),
+            encoding="utf-8",
+        )
+
+    def env(self) -> dict[str, str]:
+        return {
+            "RELEASE_TESTING_PREPARE_SCRIPT": str(self.script),
+            "FAKE_PREPARE_STATE": str(self.state_path),
+            "FAKE_PREPARE_CALLS": str(self.calls_path),
+            "FAKE_UV_LOG": str(self.uv_log),
+            "REAL_PYTHON": sys.executable,
+        }
+
+    def install_at(self, path: Path) -> Path:
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_text(FAKE_PREPARE, encoding="utf-8")
+        return path
+
+    def calls(self) -> list[list[str]]:
+        text = self.calls_path.read_text(encoding="utf-8")
+        return [json.loads(line) for line in text.splitlines() if line.strip()]
+
+    def uv_calls(self) -> list[list[str]]:
+        text = self.uv_log.read_text(encoding="utf-8")
+        return [
+            [a for a in line.split("\x1f") if a != ""]
+            for line in text.splitlines()
+            if line
+        ]
+
 
 # ---------------------------------------------------------------------------
 # The scratch repository
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index d2533439a..b887e0572 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -1,8 +1,8 @@
 """Tests for ``scripts/file-tests.sh`` of the sc-release-testing-protocol skill.
 
-Task 10 covers ``propose`` (read-only). Tasks 11 and 12 append the ``open`` and ``rows``
-tests to this file (the plan keeps one test file for the three subcommands) and reuse the
-helpers and the assignee-block text below.
+Task 10 covers ``propose`` (read-only), Task 11 ``open`` (the section at the end of this
+file); Task 12 appends the ``rows`` tests (the plan keeps one test file for the three
+subcommands) and reuses the helpers and the assignee-block text below.
 
 Each test builds a real scratch git repository under random role names, a team file in the
 temporary home folder (the real ``~/.config`` is never read: ``HOME`` is the temporary
@@ -23,7 +23,9 @@ from tests.skills.release_testing_fakes import (
     BASH,
     GIT,
     JQ,
+    PREPARE_COMPLETE,
     REPO_SLUG,
+    FakePrepare,
     Result,
     ScratchRepo,
     random_roles,
@@ -1027,3 +1029,791 @@ def test_render_then_read_gives_the_same_table(tmp_path: Path, table: str) -> No
     again = tmp_path / "again.txt"
     again.write_text(back.stdout, encoding="utf-8")
     assert _bash('render_assignee_block "$1"', str(again)).stdout == shown.stdout
+
+
+# ---------------------------------------------------------------------------
+# open (Task 11: D4.2, D4.5 parent column, D4.6 assignee block, D13 item 3a)
+# ---------------------------------------------------------------------------
+
+PARENT_TEMPLATE = SKILL_DIR / "templates" / "parent-body.md"
+NEW_P = 57
+TABLE = "parent kim-login\nG01 lou-login\nG09 -\n"
+COLLABORATORS_OF_REPO = [
+    {"login": "kim-login", "permissions": {"push": True}},
+    {"login": "lou-login", "permissions": {"push": True, "admin": False}},
+    {"login": "reader", "permissions": {"push": False, "pull": True}},
+]
+TRIGGER = "issue-watch:trigger"
+CLOSING = "<!-- sc:issue:create template=issue-feature-simple -->"
+
+
+@pytest.fixture()
+def prep(repo: ScratchRepo) -> FakePrepare:
+    p = FakePrepare(repo.bin_dir, repo.root)
+    repo.extra_env.update(p.env())
+    return p
+
+
+def created_body(repo: ScratchRepo, x: str) -> str:
+    """The body the script must create: the template with its three slots filled."""
+    text = PARENT_TEMPLATE.read_text(encoding="utf-8")
+    filled = block({"G01": "lou-login", "G09": "-"})
+    return (
+        text.replace("{{COMMIT}}", x)
+        .replace("{{STAGING}}", repo.roles.staging)
+        .replace("{{ASSIGNEES}}", filled)
+    )
+
+
+def view_json(
+    body: str,
+    type_name: str | None = "Task",
+    labels: tuple[str, ...] = ("enhancement",),
+) -> dict:
+    return {
+        "issueType": {"name": type_name} if type_name else None,
+        "labels": [{"name": name} for name in labels],
+        "body": body,
+    }
+
+
+def existing(
+    repo: ScratchRepo,
+    number: int,
+    x: str,
+    *,
+    author: str = ME,
+    body: str | None = None,
+) -> dict:
+    return {
+        "number": number,
+        "title": CANDIDATE_TITLE,
+        "body": created_body(repo, x) if body is None else body,
+        "author": {"login": author},
+    }
+
+
+def arm(repo: ScratchRepo, *, view: dict | None = None) -> None:
+    """The answers of a repository where the parent can be created and read back."""
+    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS_OF_REPO)
+    repo.gh.on(
+        r"^api repos/acme/widgets/issue-types",
+        stdout=[{"name": "Task"}, {"name": "Test"}],
+    )
+    repo.gh.on(r"^label list ", stdout=[{"name": "enhancement"}, {"name": "bug"}])
+    repo.gh.on(
+        r"^issue create ", stdout=f"https://github.com/{REPO_SLUG}/issues/{NEW_P}\n"
+    )
+    repo.gh.on(
+        rf"^issue view {NEW_P} ",
+        stdout=view if view is not None else view_json(created_body(repo, repo.x)),
+    )
+
+
+def assignees_file(repo: ScratchRepo, text: str = TABLE) -> Path:
+    path = repo.root / "assignees.txt"
+    path.write_text(text, encoding="utf-8")
+    return path
+
+
+def run_open(
+    repo: ScratchRepo,
+    *extra: str,
+    commit: str | bool | None = True,
+    table: str | None = TABLE,
+) -> Result:
+    args = ["open", *repo.roles.args()]
+    if commit is True:
+        commit = repo.x
+    if commit:
+        args += ["--commit", str(commit)]
+    if table is not None:
+        args += ["--assignees", str(assignees_file(repo, table))]
+    return repo.run(FILE_TESTS, *args, *extra)
+
+
+def creates(repo: ScratchRepo) -> list[list[str]]:
+    return [c for c in repo.gh.calls() if c[:2] == ["issue", "create"]]
+
+
+OPEN_GH_READS = (
+    ["issue", "list"],
+    ["issue", "view"],
+    ["label", "list"],
+)
+
+
+def assert_open_writes_at_most_the_parent(repo: ScratchRepo, n_create: int) -> None:
+    """Every gh call is a read, except the counted 'issue create'; no git ref moved."""
+    for call in repo.gh.calls():
+        assert not WRITE_FLAGS & set(call), call
+        if call[0] == "api":
+            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
+        else:
+            assert call[:2] in [*OPEN_GH_READS, ["issue", "create"]], call
+            assert call[call.index("--repo") + 1] == REPO_SLUG, call
+    assert len(creates(repo)) == n_create
+    git_verbs = {c[0] for c in repo.git_calls() if c}
+    assert not git_verbs & {"push", "commit", "tag", "branch", "worktree", "update-ref"}
+
+
+def unset_lines(res: Result) -> list[str]:
+    return [line for line in res.lines if line.startswith("UNSET parent ")]
+
+
+# -- state=new -----------------------------------------------------------------
+
+
+def test_open_creates_the_parent_and_prints_state_new(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    res = run_open(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == f"PARENT {NEW_P} X={repo.x} state=new\n"
+    assert res.stderr == ""
+    # the exact argument vector of the one write
+    (create,) = creates(repo)
+    assert create[:-1] == [
+        "issue",
+        "create",
+        "--repo",
+        REPO_SLUG,
+        "--type",
+        "Task",
+        "--label",
+        "enhancement",
+        "--title",
+        f"[RELEASE TEST] candidate {repo.x[:7]}",
+        "--body-file",
+    ]
+    # the body: the template with the three slots filled, the candidate marker and the block
+    (sent,) = repo.gh.bodies()
+    assert sent["argv"] == create
+    assert sent["body"] == created_body(repo, repo.x)
+    assert "{{" not in sent["body"]
+    assert f"<!-- sc:release-testing candidate X={repo.x} -->\n" in sent["body"]
+    assert block({"G01": "lou-login", "G09": "-"}) in sent["body"]
+    assert f"promoted to {repo.roles.staging} for testing" in sent["body"]
+    assert_open_writes_at_most_the_parent(repo, 1)
+
+
+def test_open_runs_the_settings_pass_with_the_call_line_of_d45(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    assert run_open(repo).code == 0
+    (call,) = prep.calls()
+    assert call[:-1] == [
+        str(prep.script),
+        "--repo",
+        REPO_SLUG,
+        "--issue",
+        str(NEW_P),
+        "--no-label",
+        "--assignee",
+        "kim-login",
+        "--priority",
+        "high",
+        "--complexity",
+        "complex",
+        "--status",
+        "backlog",
+        "--iteration",
+        "current",
+        "--membership-reads",
+        "3",
+        "--out",
+    ]
+    assert call[-1].endswith(f"prepare-{NEW_P}.json")
+    (uv,) = prep.uv_calls()
+    assert uv[:3] == ["run", "--no-project", "python"]
+    # the helper ran after the parent was created, and the read-back came last
+    names = [c[:2] for c in repo.gh.calls()]
+    assert names.index(["issue", "create"]) < names.index(["issue", "view"])
+
+
+def test_open_filling_the_body_never_interprets_a_value(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    # the role value of --staging is plain text in the body, whatever characters it holds
+    roles = repo.roles
+    assert roles.staging in created_body(repo, repo.x)
+    arm(repo)
+    assert run_open(repo).code == 0
+    (sent,) = repo.gh.bodies()
+    assert roles.staging in sent["body"]
+
+
+# -- state=open, the rerun, the lock ---------------------------------------------
+
+
+@pytest.mark.parametrize("commit", [True, None])
+def test_open_with_an_open_parent_of_the_same_x_runs_the_pass_again(
+    repo: ScratchRepo, prep: FakePrepare, commit: bool | None
+) -> None:
+    arm(repo)
+    list_issues(repo, existing(repo, 41, repo.x))
+    repo.gh.on(r"^issue view 41 ", stdout=view_json(created_body(repo, repo.x)))
+    res = run_open(repo, commit=commit, table=None)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == f"PARENT 41 X={repo.x} state=open\n"
+    (call,) = prep.calls()
+    assert call[call.index("--issue") + 1] == "41"
+    assert call[call.index("--assignee") + 1] == "kim-login"  # from the parent's block
+    assert_open_writes_at_most_the_parent(repo, 0)
+    flat = [" ".join(c) for c in repo.gh.calls()]
+    assert not any("git/ref/heads" in c for c in flat)  # check not run
+    assert not any("collaborators" in c for c in flat)
+
+
+def test_open_finishes_a_parent_whose_first_settings_pass_failed(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    prep.reply(
+        "prepared: assignee @kim-login\n"
+        "not set: Iteration current: no iteration covers today\n"
+        "prepare: partial\n"
+    )
+    first = run_open(repo)
+    assert first.code == 1
+    assert first.lines == [
+        "UNSET parent Iteration current: no iteration covers today",
+        f"PARENT {NEW_P} X={repo.x} state=new",
+    ]
+    # the parent exists now: a rerun finds it, runs the pass again, and still fails
+    list_issues(repo, existing(repo, NEW_P, repo.x))
+    second = run_open(repo, table=None)
+    assert second.code == 1
+    assert second.lines == [
+        "UNSET parent Iteration current: no iteration covers today",
+        f"PARENT {NEW_P} X={repo.x} state=open",
+    ]
+    assert len(prep.calls()) == 2
+    # and once the setting can be made, the third run is clean
+    prep.reply(PREPARE_COMPLETE)
+    third = run_open(repo, table=None)
+    assert third.code == 0 and third.stdout == f"PARENT {NEW_P} X={repo.x} state=open\n"
+    assert len(prep.calls()) == 3
+    assert_open_writes_at_most_the_parent(repo, 1)  # one create over the three runs
+
+
+def test_open_refuses_another_x_naming_the_open_parent(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    other = "b" * 40
+    list_issues(repo, existing(repo, 41, other))
+    res = run_open(repo)
+    assert res.code == 1
+    assert res.stdout == f"REFUSE candidate_open P=41 X={other}\n"
+    assert prep.calls() == []
+    assert_open_writes_at_most_the_parent(repo, 0)
+    assert not [c for c in repo.gh.calls() if c[:2] == ["issue", "view"]]
+
+
+def test_open_accepts_a_short_commit_that_starts_the_parents_x(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    list_issues(repo, existing(repo, 41, repo.x))
+    repo.gh.on(r"^issue view 41 ", stdout=view_json(created_body(repo, repo.x)))
+    res = run_open(repo, commit=repo.x[:9].upper(), table=None)
+    assert res.stdout == f"PARENT 41 X={repo.x} state=open\n"
+
+
+def test_open_with_two_parents_refuses_naming_both(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    list_issues(repo, existing(repo, 41, repo.x), existing(repo, 42, "c" * 40))
+    res = run_open(repo)
+    assert res.code == 1
+    assert res.line.startswith("REFUSE candidate_open: ")
+    assert f"P=41 X={repo.x}" in res.line and f"P=42 X={'c' * 40}" in res.line
+    assert prep.calls() == []
+    assert_open_writes_at_most_the_parent(repo, 0)
+
+
+def test_open_ignores_a_parent_of_another_author(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    # a stranger's lookalike (same title, same marker) neither locks nor becomes the state
+    list_issues(repo, existing(repo, 41, "b" * 40, author="mallory"))
+    res = run_open(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == f"PARENT {NEW_P} X={repo.x} state=new\n"
+    assert_open_writes_at_most_the_parent(repo, 1)
+
+
+def test_open_refuses_an_open_parent_without_the_assignee_block(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    bare = created_body(repo, repo.x).replace(
+        block({"G01": "lou-login", "G09": "-"}), ""
+    )
+    list_issues(repo, existing(repo, 41, repo.x, body=bare))
+    res = run_open(repo, table=None)
+    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
+    assert prep.calls() == []
+
+
+# -- the check, the assignee table ------------------------------------------------
+
+
+def test_open_stops_at_a_refusal_of_check_and_writes_nothing(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    repo.push_branch(repo.roles.staging, repo.x)
+    res = run_open(repo)
+    assert res.code == 1
+    assert res.line.startswith("REFUSE already_on_staging: ")
+    assert prep.calls() == []
+    assert_open_writes_at_most_the_parent(repo, 0)
+    assert not any("collaborators" in " ".join(c) for c in repo.gh.calls())
+
+
+def test_open_without_assignees_is_no_assignees(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    res = run_open(repo, table=None)
+    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
+    assert prep.calls() == []
+    assert_open_writes_at_most_the_parent(repo, 0)
+
+
+@pytest.mark.parametrize(
+    "table",
+    [
+        "G01 lou-login\n",  # no parent line
+        "parent -\nG01 lou-login\n",
+        "parent kim-login\nG01 lou login\n",  # not a well-formed line
+        "parent kim-login\nG01 lou-login\nG01 -\n",  # a row twice
+        "parent kim-login\n-->\nG02 lou-login\n",  # a closing line inside
+        "",
+    ],
+)
+def test_open_with_a_table_that_is_not_well_formed_is_no_assignees(
+    repo: ScratchRepo, prep: FakePrepare, table: str
+) -> None:
+    arm(repo)
+    res = run_open(repo, table=table)
+    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: "), res.stdout
+    assert_open_writes_at_most_the_parent(repo, 0)
+
+
+def test_open_with_a_missing_assignees_file_is_no_assignees(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    res = run_open(repo, "--assignees", str(repo.root / "nope.txt"), table=None)
+    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
+    assert_open_writes_at_most_the_parent(repo, 0)
+
+
+@pytest.mark.parametrize(
+    ("table", "named"),
+    [
+        ("parent kim-login\nG01 mallory\n", ["mallory"]),
+        ("parent kim-login\nG01 reader\n", ["reader"]),  # listed, but no push
+        ("parent mallory\nG01 lou-login\n", ["mallory"]),
+        ("parent kim-login\nG01 mallory\nG02 reader\nG03 -\n", ["mallory", "reader"]),
+    ],
+)
+def test_open_refuses_a_login_that_is_not_a_collaborator_with_push(
+    repo: ScratchRepo, prep: FakePrepare, table: str, named: list[str]
+) -> None:
+    arm(repo)
+    res = run_open(repo, table=table)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.line.startswith("REFUSE assignee_refused: ")
+    for login in named:
+        assert login in res.line
+    assert "lou-login" not in res.line and "kim-login" not in res.line
+    assert prep.calls() == []
+    assert_open_writes_at_most_the_parent(repo, 0)
+
+
+def test_open_compares_logins_without_regard_to_case(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    res = run_open(repo, table="parent KIM-Login\nG01 Lou-login\n")
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+@pytest.mark.parametrize("missing", ["type", "label"])
+def test_open_refuses_before_creating_when_the_repository_lacks_the_type_or_label(
+    repo: ScratchRepo, prep: FakePrepare, missing: str
+) -> None:
+    arm(repo)
+    if missing == "type":
+        repo.gh.on(r"^api repos/acme/widgets/issue-types", stdout=[{"name": "Test"}])
+    else:
+        repo.gh.on(r"^label list ", stdout=[{"name": "bug"}])
+    res = run_open(repo)
+    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
+    assert ("Task" if missing == "type" else "enhancement") in res.line
+    assert prep.calls() == []
+    assert_open_writes_at_most_the_parent(repo, 0)
+
+
+def test_open_refuses_when_gh_issue_create_prints_no_issue_url(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    repo.gh.on(r"^issue create ", stdout="created\n")
+    res = run_open(repo)
+    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
+    assert "run open again" in res.line
+    assert prep.calls() == []
+
+
+def test_open_refuses_when_gh_issue_create_fails(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    repo.gh.on(r"^issue create ", stderr="boom\x1b[31m\nUNSET parent forged", code=1)
+    res = run_open(repo)
+    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
+    assert "\x1b" not in res.stdout and "UNSET" not in res.stdout.split("gh issue")[0]
+
+
+# -- the settings helper: its lines, not its exit code -----------------------------
+
+
+def test_an_installed_helper_without_the_new_flags_is_an_unset(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    prep.reply(
+        "",
+        "usage: issue_prepare.py [-h] --repo REPO\n"
+        "issue_prepare.py: error: unrecognized arguments: --assignee kim-login\n",
+        2,
+    )
+    res = run_open(repo)
+    assert res.code == 1
+    (line,) = unset_lines(res)
+    assert line.startswith("UNSET parent settings: ")
+    assert "exit 2" in line and "without the new flags" in line
+    assert "usage: issue_prepare.py" in line
+    assert res.lines[-1] == f"PARENT {NEW_P} X={repo.x} state=new"
+
+
+@pytest.mark.parametrize(
+    ("stdout", "code", "expected"),
+    [
+        # a not set line is an UNSET even when the helper ends complete and exits 0
+        (
+            "prepared: assignee @kim-login\nnot set: field Priority: write denied\n"
+            "prepare: complete\n",
+            0,
+            ["UNSET parent field Priority: write denied"],
+        ),
+        # partial with the lines that say what failed: one UNSET each, no extra line
+        (
+            "not set: Project: project not resolved\nnot set: assignee: assignee_refused\n"
+            "prepare: partial\n",
+            0,
+            [
+                "UNSET parent Project: project not resolved",
+                "UNSET parent assignee: assignee_refused",
+            ],
+        ),
+        # partial with no not set line: still an UNSET
+        ("prepared: assignee @kim-login\nprepare: partial\n", 0, ["settings"]),
+        ("prepare: failed\n", 1, ["settings"]),
+        ("", 0, ["settings"]),
+        ("prepare: complete\nnote: something\n", 0, ["settings"]),  # not the last line
+    ],
+)
+def test_the_helpers_lines_decide_not_its_exit_code(
+    repo: ScratchRepo,
+    prep: FakePrepare,
+    stdout: str,
+    code: int,
+    expected: list[str],
+) -> None:
+    arm(repo)
+    prep.reply(stdout, "", code)
+    res = run_open(repo)
+    assert res.code == 1, (res.stdout, res.stderr)
+    got = unset_lines(res)
+    assert len(got) == len(expected), res.stdout
+    for line, want in zip(got, expected, strict=True):
+        assert line.startswith(
+            want if want.startswith("UNSET") else f"UNSET parent {want}:"
+        )
+        if want.startswith("UNSET"):
+            assert line == want
+    assert res.lines[-1] == f"PARENT {NEW_P} X={repo.x} state=new"
+
+
+def test_a_clean_helper_run_with_a_nonzero_exit_code_is_still_complete(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    # the lines decide: 'prepare: complete' as the last line, whatever the exit code says
+    arm(repo)
+    prep.reply(PREPARE_COMPLETE, "", 1)
+    assert run_open(repo).code == 0
+
+
+def test_helper_text_never_forges_a_line_or_carries_a_control_character(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    prep.reply(
+        "not set: assignee: a\x1b[31mb\rPARENT 1 X=zz state=open\n"
+        "prepare: partial\n"
+        "x" * 500,
+        "",
+        0,
+    )
+    res = run_open(repo)
+    assert res.code == 1
+    assert not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", res.stdout)
+    assert [line for line in res.lines if line.startswith("PARENT ")] == [
+        f"PARENT {NEW_P} X={repo.x} state=new"
+    ]
+    assert all(len(line) < 300 for line in res.lines)
+
+
+# -- the read-backs ------------------------------------------------------------------
+
+
+def broken_body(repo: ScratchRepo, how: str) -> str:
+    body = created_body(repo, repo.x)
+    if how == "no_candidate_marker":
+        return body.replace(f"<!-- sc:release-testing candidate X={repo.x} -->\n", "")
+    if how == "other_candidate_marker":
+        return body.replace(f"X={repo.x}", f"X={'d' * 40}")
+    if how == "no_closing_marker":
+        return body.replace(CLOSING + "\n", "")
+    if how == "no_marker_at_all":
+        return "## Feature Summary\nplain text\n"
+    if how == "missing_heading":
+        return body.replace("## Out of Scope\n", "")
+    if how == "out_of_order":
+        return (
+            body.replace("## Priority\n", "## TMP\n")
+            .replace("## Fix approach\n", "## Priority\n")
+            .replace("## TMP\n", "## Fix approach\n")
+        )
+    raise AssertionError(how)
+
+
+@pytest.mark.parametrize(
+    "how",
+    [
+        "no_candidate_marker",
+        "other_candidate_marker",
+        "no_closing_marker",
+        "no_marker_at_all",
+        "missing_heading",
+        "out_of_order",
+    ],
+)
+def test_a_body_that_did_not_take_is_unset_body(
+    repo: ScratchRepo, prep: FakePrepare, how: str
+) -> None:
+    arm(repo, view=view_json(broken_body(repo, how)))
+    res = run_open(repo)
+    assert res.code == 1, (res.stdout, res.stderr)
+    (line,) = unset_lines(res)
+    assert line.startswith("UNSET parent body: ")
+    assert res.lines[-1] == f"PARENT {NEW_P} X={repo.x} state=new"
+
+
+def test_a_body_with_windows_line_endings_is_accepted(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    body = created_body(repo, repo.x).replace("\n", "\r\n")
+    arm(repo, view=view_json(body))
+    assert run_open(repo).code == 0
+
+
+def test_a_parent_without_a_type_is_unset_type(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo, view=view_json(created_body(repo, repo.x), type_name=None))
+    res = run_open(repo)
+    assert res.code == 1
+    (line,) = unset_lines(res)
+    assert line.startswith("UNSET parent type: ")
+
+
+def test_a_parent_of_another_type_is_unset_type(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo, view=view_json(created_body(repo, repo.x), type_name="Bug"))
+    res = run_open(repo)
+    assert res.code == 1
+    (line,) = unset_lines(res)
+    assert line.startswith("UNSET parent type: ")
+
+
+def test_a_parent_without_the_label_is_unset_label(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo, view=view_json(created_body(repo, repo.x), labels=()))
+    res = run_open(repo)
+    assert res.code == 1
+    (line,) = unset_lines(res)
+    assert line.startswith("UNSET parent label: ") and "enhancement" in line
+
+
+def test_a_present_trigger_label_is_an_unset(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(
+        repo,
+        view=view_json(created_body(repo, repo.x), labels=("enhancement", TRIGGER)),
+    )
+    res = run_open(repo)
+    assert res.code == 1
+    (line,) = unset_lines(res)
+    assert line.startswith("UNSET parent label: ") and TRIGGER in line
+
+
+def test_a_failed_read_back_is_an_unset_for_type_label_and_body(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    repo.gh.fail(rf"^issue view {NEW_P} ", stderr="HTTP 502")
+    res = run_open(repo)
+    assert res.code == 1
+    assert [line.split(":")[0] for line in unset_lines(res)] == [
+        "UNSET parent type",
+        "UNSET parent label",
+        "UNSET parent body",
+    ]
+
+
+def test_a_rerun_repeats_an_unset_that_the_pass_cannot_repair(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    list_issues(repo, existing(repo, 41, repo.x))
+    repo.gh.on(
+        r"^issue view 41 ",
+        stdout=view_json(created_body(repo, repo.x), type_name=None),
+    )
+    for _ in range(2):
+        res = run_open(repo, table=None)
+        assert res.code == 1
+        assert res.lines[0].startswith("UNSET parent type: ")
+        assert res.lines[-1] == f"PARENT 41 X={repo.x} state=open"
+
+
+# -- finding the helper ------------------------------------------------------------------
+
+
+def test_helper_is_not_found_refuses_before_anything_is_written(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    del repo.extra_env["RELEASE_TESTING_PREPARE_SCRIPT"]
+    res = run_open(repo)
+    assert res.code == 1 and res.line.startswith(
+        "REFUSE gh_failed: cannot find issue_prepare.py"
+    )
+    assert_open_writes_at_most_the_parent(repo, 0)
+
+
+def test_helper_is_found_in_the_home_copy_first_then_the_project_copy(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    del repo.extra_env["RELEASE_TESTING_PREPARE_SCRIPT"]
+    rel = Path(".claude/skills/sc-issue-protocol/scripts/issue_prepare.py")
+    project = prep.install_at(repo.work.resolve() / rel)
+    res = run_open(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert prep.calls()[-1][0] == str(project)  # only the project copy exists
+    home = prep.install_at(repo.home / rel)
+    res = run_open(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert prep.calls()[-1][0] == str(home)  # both exist: the installed copy wins
+
+
+# -- usage and text --------------------------------------------------------------------
+
+
+@pytest.mark.parametrize("drop", ["--development", "--staging", "--release"])
+def test_open_with_a_missing_role_is_a_usage_error(
+    repo: ScratchRepo, prep: FakePrepare, drop: str
+) -> None:
+    args = ["open", "--commit", repo.x, *repo.roles.args()]
+    i = args.index(drop)
+    del args[i : i + 2]
+    res = repo.run(FILE_TESTS, *args)
+    assert res.code == 2 and res.stdout == ""
+    assert f"missing {drop}" in res.stderr
+    assert repo.gh.calls() == []
+
+
+def test_open_without_a_commit_and_without_a_parent_is_a_usage_error(
+    repo: ScratchRepo, prep: FakePrepare
+) -> None:
+    arm(repo)
+    res = run_open(repo, commit=None)
+    assert res.code == 2 and res.stdout == ""
+    assert "missing --commit" in res.stderr
+    assert_open_writes_at_most_the_parent(repo, 0)
+
+
+def test_flags_of_one_subcommand_are_refused_by_the_other(repo: ScratchRepo) -> None:
+    res = repo.run(FILE_TESTS, "open", *repo.roles.args(), "--team", "x")
+    assert res.code == 2 and "--team is not an option of open" in res.stderr
+    res = repo.run(
+        FILE_TESTS,
+        "propose",
+        "--commit",
+        repo.x,
+        *repo.roles.args(),
+        "--assignees",
+        "x",
+    )
+    assert res.code == 2 and "--assignees is not an option of propose" in res.stderr
+    for bad in ("-x", "a\nb"):
+        res = repo.run(FILE_TESTS, "open", *repo.roles.args(), "--assignees", bad)
+        assert res.code == 2 and res.stdout == ""
+
+
+def test_the_script_names_the_trigger_label_once_and_runs_the_helper_through_uv() -> (
+    None
+):
+    text = FILE_TESTS.read_text(encoding="utf-8")
+    assert text.count(TRIGGER) == 1
+    assert "uv run --no-project python" in text
+    assert text.count("RELEASE_TESTING_PREPARE_SCRIPT") >= 2  # documented, then read
+    # nothing untrusted reaches a sed or awk program: the one awk program of the block
+    # reader takes constants, and no sed program is used at all
+    assert not re.search(r"\bsed\b", text.split("set -u -o pipefail")[1])
+    assert "~/.claude/skills/sc-issue-protocol/scripts/" in text
+
+
+def test_read_consumes_all_of_its_input_so_a_long_body_never_breaks_the_pipe() -> None:
+    # An awk that exited at the closing line would let the writer of a long body die of
+    # SIGPIPE, which pipefail turns into "no block" (seen as a rare failure of open).
+    body = block({"G01": "lou-login"}) + "\n" + "filler line\n" * 40000
+    res = _bash("read_assignee_block", stdin=body)
+    assert res.returncode == 0, res.stderr
+    assert res.stdout == "parent kim-login\nG01 lou-login\n"
+    # the same for a second block after the first: only the first one counts
+    twice = block({"G01": "lou-login"}) + "\n" + block({"G01": "max"}) + "\n"
+    assert _bash("read_assignee_block", stdin=twice).stdout == res.stdout
+
+
+def test_parent_login_reads_the_whole_table() -> None:
+    res = _bash(
+        "parent_login", stdin="G01 lou-login\nparent kim-login\n" + "G02 -\n" * 30000
+    )
+    assert res.returncode == 0 and res.stdout == "kim-login\n"
+    assert _bash("parent_login", stdin="G01 lou-login\n").returncode == 1

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
