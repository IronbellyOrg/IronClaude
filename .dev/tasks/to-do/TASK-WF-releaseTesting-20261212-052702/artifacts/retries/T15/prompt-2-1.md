ce14b16dcc376ab04dd18054c140f8033dd497e9
Review one task for spec compliance.

Task brief: ## Task 15: Add record.sh post and check

Depends on: Task 14

Covers D9.1, D9.2 and the HANDOFF block. Add `post --decision GO|NO-GO` (refuses `not_pass` for GO unless the printed verdict is PASS; posts the record comment with its first-line marker once; NO-GO is always allowed) and `check --staging <role value> --repo <R> --head <40-hex>` (read-only: finds the single open parent by marker and author, takes the newest record comment by the parent's author and refuses `unreadable` when it was edited, requires the live staging head to equal the record's `commit` and `--head`, `verdict: PASS` and `owner_decision: GO`), printing exactly `RECORD ok commit=<sha> version=X.Y.Z parent=<n>` with exit 0, or `RECORD refuse why=<none|head_moved|not_go|unreadable>` with exit 1.

Acceptance criteria:
- Tests cover GO refused on a FAIL verdict, NO-GO posted, a second post printing the existing record (no duplicate), every `check` refusal reason, an edited record, and the success line byte for byte.
- A test asserts that the HANDOFF block kept in `refs/run.md` (Task 17) names the command line, the one output line and the exit codes of D9.2; until Task 17 exists this assertion is written against the design text and moved to `refs/run.md` there.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: ce14b16dcc376ab04dd18054c140f8033dd497e9
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
index b5271db39..bfa118071 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
@@ -6,10 +6,15 @@
 #                            --staging <role value> --release <role value>
 #           record.sh build [--parent <P>] [--commit <X>] --development <role value>
 #                           --staging <role value> --release <role value>
+#           record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>] [--follow-up <url>]
+#                          --development <role value> --staging <role value> --release <role value>
+#           record.sh check --staging <role value> --repo <R> --head <40-hex>
 # Roles   : the three role arguments have no default and no file path; a missing one is a
-#           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
-#           file); this script never reads it and types no branch name. The remote is the
-#           typed word origin; <R> (owner/repo) is read from the URL of origin.
+#           usage error (check takes only --staging). The values come from the caller
+#           (SKILL.md Wave 0 reads the identity file); this script never reads it and types
+#           no branch name. The remote is the typed word origin; <R> (owner/repo) is read
+#           from the URL of origin (check also takes it as --repo and requires the two to
+#           agree).
 #
 # RESULT (D6.1, D6.3): the session writes the evidence into <f> and this script posts it as
 #   ONE comment on the issue of the row, only after every check passed. The file is copied
@@ -32,8 +37,10 @@
 #     secret_found  comment_scan.py --file <copy> (the issue skill's scan, run through
 #                   'uv run --no-project python') finds secret-like text, or this script's own
 #                   test finds an environment dump: three or more NAME=value lines of usual
-#                   variable names (also indented, tab-indented, quoted with '> ', bulleted
-#                   with '- ' or '* ', or written 'export NAME=...' or 'declare -x NAME=...'),
+#                   variable names (also indented with spaces, tabs or a Unicode space, quoted
+#                   with '> ', bulleted with '- ', '* ', '+ ' or 'N. ' (also nested), in a
+#                   table row '| NAME=value |', wrapped in backticks, or written 'export
+#                   NAME=...', 'declare -x NAME=...', 'typeset -x NAME=...' or 'env NAME=...'),
 #                   or any ANTHROPIC_API_KEY or GH_TOKEN followed by = or : (also a quoted
 #                   JSON key). Only the kind is printed, never the text.
 #     stale_head    the commit is not the live head of the staging branch (read with
@@ -88,7 +95,8 @@
 #   or no row is still waiting for a rerun and a row is FAIL.
 # Output  : build prints, one stdout line each, in this order:
 #   BUILD parent=#<P> head=<sha> version=<v> passes=<n> of 3 fix_cycles=<n> of 2
-#   WARN fixes: ...                                  only when the promotion merge is not found
+#   WARN fixes: ...                                  the promotion merge is not found, or a merge
+#                                                    after it has no 'Merge pull request #n' subject
 #   ROW <id> <PASS|FAIL|WAIVED|MISSING> <CURRENT|RERUN> evidence=<sha7|-> issue=<#n|->
 #   never_waived <id>: ...                           zero or more
 #   not_waived <id>: ...                             a Blocking Safety finding is never waived
@@ -103,6 +111,7 @@
 #   VERDICT <PASS|FAIL>, then one REASON <text> per cause
 #   RECORD, then the filled record of templates/record.md (the owner fields say pending)
 #   Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE; REFUSE <token>: <reason> exit 1; usage 2.
+#   (The computation is the function compute_build; post runs the same one.)
 #   Text of comments and issues (findings, waiver words and reasons) is cleaned (the C0 and C1
 #   control characters, U+2028, U+2029, the bidi controls, the zero-width characters and U+FEFF
 #   removed, 200 characters, no backtick, no slot, no comment marker) before it is printed, so
@@ -114,6 +123,51 @@
 #   'gh api repos/<R>/issues/<n>/comments --paginate'; its git calls are 'git fetch --no-tags
 #   origin' and reads. It reads no stdin.
 #
+# POST (D9.1): the owner has read the printed record and said go or no-go in chat; only then
+#   post --decision GO|NO-GO. It runs compute_build (the function of build, no copy), then:
+#     not_pass   GO and the computed verdict is not PASS: refused, nothing is posted. NO-GO is
+#                always allowed.
+#     secret_found  the record text fails the secret scan of result (check_secrets).
+#   It posts the record of templates/record.md as ONE comment on the candidate parent (first
+#   line '<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->', the owner
+#   fields GO|NO-GO, the running login and the UTC time 'YYYY-MM-DDTHH:MM:SSZ'). Once: only the
+#   NEWEST record comment of the parent's author counts (newest_record, the one function check
+#   reads too); when that comment is unedited and its first line is the same (the same head and
+#   the same decision), nothing is posted and the existing record is printed. In every other
+#   case a new record is posted: an older record never makes a post final, so the last decision
+#   the owner gave is always the newest record, the one check reads.
+#   --follow-up <url> (optional) is the URL of the follow-up issue of the Medium findings (D6.8):
+#   exactly https://github.com/<R>/issues/<n> with <R> read from origin and <n> digits, nothing
+#   else (a bad one is a usage error, exit 2); it is the follow_up value of the record, default
+#   none. The already_final test compares nothing about follow_up.
+# Output  : POSTED record #<P> <GO|NO-GO> <40-hex commit>               exit 0
+#           already_final record parent=#<P> commit=<sha> decision=<d>   exit 0, then the
+#                existing record text (control characters removed)
+#           REFUSE <token>: <reason> (not_pass, secret_found, and the tokens of build)  exit 1
+#           usage text on stderr only                                    exit 2
+# Contract: post writes one comment through 'gh issue comment <P> --repo <R> --body-file
+#   <file>' and nothing else; its other gh calls are the reads of build plus one more read of
+#   the comments of the parent.
+#
+# CHECK (D9.2, the HANDOFF block): the one read-only call release makes. Reads the running
+#   login, the single open candidate parent of that login, the newest record comment of the
+#   parent's author and the live head of the staging branch. Prints exactly one line on stdout:
+#     RECORD ok commit=<sha> version=X.Y.Z parent=<n>             exit 0
+#     RECORD refuse why=<none|head_moved|not_go|unreadable>       exit 1
+#   with the detail of a refusal on stderr. none: no open candidate parent, or the parent holds
+#   no record comment of its author. unreadable: two open parents (the detail names both), a
+#   record comment that was edited (updated_at differs from created_at), a record that is not
+#   exactly the template (keys, order, nothing before or after the fence; at most ONE carriage
+#   return is tolerated and only at the end of a line, and then every line of the record ends
+#   with one: a CRLF record is read, a carriage return anywhere else is refused), a version that
+#   is not digits and dots (major.minor.patch, with an optional suffix such as -rc1, 7.0.0rc1 or
+#   +build), a marker that disagrees with the block, or any read that fails (gh, origin, the
+#   staging branch).
+#   head_moved: the live staging head differs from the commit of the record or from --head.
+#   not_go: the verdict is not PASS or owner_decision is not GO. The line is built from the
+#   validated fields, never copied from a comment. check does not recompute the verdict and
+#   writes nothing on GitHub. Any other exit code or output means refuse to the caller.
+#
 # Reuse   : file-tests.sh is sourced (it runs its dispatcher only when executed): this script
 #           takes from it usage_error's convention, refuse, origin_repo, need_set, clip,
 #           make_work, catalogue_rows, find_candidates (the open candidate parent of the
@@ -152,15 +206,30 @@ ROWSX='[]'        # the rows of build with their issue numbers
 ROWSR='[]'        # the same rows with their valid results
 WAIVERS='[]'      # the valid waivers for the live head
 CARRY=0           # carry_decision: 1 when older evidence still holds
+DECISION=""       # --decision of post: GO or NO-GO
+FOLLOW_ARG=""     # --follow-up of post: the URL of the follow-up issue ('' = none)
+REPO_ARG=""       # --repo of check
+HEAD_ARG=""       # --head of check
+F=""              # the result object of compute_build (statuses, coverage, verdict)
+EXISTING=""       # post: the newest record comment, when unedited and for this head and decision
+NEWEST=""         # post and check: the newest record comment of the parent's author (newest_record)
+declare -A REC=() # check: the key: value pairs of the record block
 declare -A DIFF_FILE=()
 declare -A DIFF_OK=()
 
 FIRST_RE='^RESULT ([A-Z][0-9A-Za-z]*) ([0-9a-f]{40}) (PASS|FAIL|SKIP)$'
 FINDING_RE='^FINDING ([^ ]+) ([^ ]+) ([^:]+): (.+)$'
-# One line of an environment dump: an optional indent, quote marks ('> '), bullet ('- ' or
-# '* ') and 'export ' or 'declare -x ' (the form of 'export -p'), then NAME=. The names are
-# the usual names of an environment dump and names that end like a credential.
-ENV_PREFIX='^[[:space:]]*(>[[:space:]]*)*([-*][[:space:]]+)?((export|declare[[:space:]]+-[A-Za-z]+)[[:space:]]+)?'
+# A version of the record: major.minor.patch with an optional suffix (-rc1, 7.0.0rc1, +build, .post1).
+VERSION_RE='^[0-9]+\.[0-9]+\.[0-9]+([-+.]?[0-9A-Za-z][0-9A-Za-z.+-]*)?$'
+# One line of an environment dump: any run of indent (a space, a tab or a Unicode space),
+# quote marks ('>'), table pipes, backticks and bullets ('- ', '* ', '+ ', 'N. ', 'N) ', also
+# nested), then an optional 'export ', 'declare -x ', 'typeset -x ' or 'env ', then NAME=. The
+# names are the usual names of an environment dump and names that end like a credential.
+# The grep runs in the C locale, on bytes: ENV_UNI lists the UTF-8 bytes of the Unicode spaces
+# the space class misses (U+00A0, U+1680, U+2000 to U+200A, U+202F, U+205F, U+3000).
+ENV_UNI=$'\xc2\xa0|\xe1\x9a\x80|\xe2\x80[\x80-\x8a]|\xe2\x80\xaf|\xe2\x81\x9f|\xe3\x80\x80'
+ENV_SP="([[:space:]]|${ENV_UNI})"
+ENV_PREFIX="^(${ENV_SP}|>|[|\`]|[-*+]${ENV_SP}+|[0-9]+[.)]${ENV_SP}+)*((export|(declare|typeset)${ENV_SP}+-[A-Za-z]+|env)${ENV_SP}+)?"
 ENV_NAMES='(PATH|HOME|USER|LOGNAME|SHELL|PWD|OLDPWD|LANG|LC_[A-Z_]+|TERM|HOSTNAME|EDITOR|VISUAL|TMPDIR|SHLVL|DISPLAY|XDG_[A-Z_]+|[A-Z][A-Z0-9_]*(_KEY|_TOKEN|_SECRET|_PASSWORD))='
 ENV_RE="${ENV_PREFIX}${ENV_NAMES}"
 # ANTHROPIC_API_KEY or GH_TOKEN followed by = or : (a YAML or JSON style line, a quoted key).
@@ -176,17 +245,20 @@ usage_error() {
     printf 'record.sh: %s\n' "$1" >&2
     printf '%s\n' \
         'usage: record.sh result --row <id> --file <f> --commit <sha> --development <role value> --staging <role value> --release <role value>' \
-        '       record.sh build [--parent <P>] [--commit <X>] --development <role value> --staging <role value> --release <role value>' >&2
+        '       record.sh build [--parent <P>] [--commit <X>] --development <role value> --staging <role value> --release <role value>' \
+        '       record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>] [--follow-up <url>] --development <role value> --staging <role value> --release <role value>' \
+        '       record.sh check --staging <role value> --repo <R> --head <40-hex>' >&2
     exit 2
 }
 
-# parse_flags <allowed names, space separated> <args...>: fills ROW_ARG FILE_ARG PARENT_ARG COMMIT DEV STG REL.
+# parse_flags <allowed names, space separated> <args...>: fills ROW_ARG FILE_ARG PARENT_ARG COMMIT
+# DEV STG REL DECISION REPO_ARG HEAD_ARG.
 parse_flags() {
     local allowed=" $1 " name value
     shift
     while [ $# -gt 0 ]; do
         case "$1" in
-            --development | --staging | --release | --commit | --row | --file | --parent) ;;
+            --development | --staging | --release | --commit | --row | --file | --parent | --decision | --repo | --head | --follow-up) ;;
             *) usage_error "unknown argument: $1" ;;
         esac
         name=${1#--}
@@ -215,8 +287,21 @@ parse_flags() {
             parent)
                 [[ "$value" =~ ^[0-9]+$ ]] || usage_error "--parent needs an issue number"
                 ;;
+            decision)
+                [[ "$value" == GO || "$value" == NO-GO ]] || usage_error "--decision needs GO or NO-GO"
+                ;;
+            repo)
+                [[ "$value" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || usage_error "--repo needs owner/repo"
+                ;;
+            head)
+                [[ "$value" =~ ^[0-9a-f]{40}$ ]] || usage_error "--head needs a 40-digit lowercase hex commit sha"
+                ;;
         esac
         case "$name" in
+            decision) DECISION=$value ;;
+            follow-up) FOLLOW_ARG=$value ;;
+            repo) REPO_ARG=$value ;;
+            head) HEAD_ARG=$value ;;
             development) DEV=$value ;;
             staging) STG=$value ;;
             release) REL=$value ;;
@@ -351,9 +436,9 @@ check_secrets() {
     if grep -qE "$SECRET_RE" "$COMMENT"; then
         refuse secret_found "the comment holds an ANTHROPIC_API_KEY or GH_TOKEN assignment (= or :): remove it and run again; nothing was posted."
     fi
-    count=$(grep -cE "$ENV_RE" "$COMMENT") || count=0
+    count=$(LC_ALL=C grep -cE "$ENV_RE" "$COMMENT") || count=0
     if [ "$count" -ge 3 ]; then
-        refuse secret_found "the comment looks like an environment dump ($count NAME=value lines of usual variable names, also indented, quoted or bulleted): quote only the lines you need; nothing was posted."
+        refuse secret_found "the comment looks like an environment dump ($count NAME=value lines of usual variable names, also indented, quoted, bulleted or in a table): quote only the lines you need; nothing was posted."
     fi
     return 0
 }
@@ -404,18 +489,31 @@ find_row_issue() {
 }
 
 # read_comments <issue>: COMMENTS = the comments of the parent's author on the issue as
-# [{body}], oldest first. Call it directly, never in a $(...), so that its refusal ends the script.
+# [{body, created_at, updated_at}], oldest first (the two times are '' when the API gave none).
+# Call it directly, never in a $(...), so that its refusal ends the script.
 read_comments() {
     local out
     out=$(gh api "repos/$R/issues/$1/comments" --paginate </dev/null 2>"$WORK/gh.err") ||
         refuse gh_failed "gh api repos/$R/issues/$1/comments failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
     COMMENTS=$(jq -s -c --arg me "$PARENT_AUTHOR" '
+        def s: if type == "string" then . else "" end;
         [ .[] | if type == "array" then .[] else empty end
           | select(type == "object" and ((.user.login // "") == $me))
-          | {body: ((.body // "") | if type == "string" then . else "" end)} ]' <<<"$out" 2>/dev/null) ||
+          | {body: ((.body // "") | s), created_at: ((.created_at // "") | s),
+             updated_at: ((.updated_at // "") | s)} ]' <<<"$out" 2>/dev/null) ||
         refuse gh_failed "the comments of #$1 are not JSON"
 }
 
+# newest_record: NEWEST = the newest record comment of COMMENTS (the parent's author): a comment
+# whose first line starts with the record marker, the newest by created_at (a tie keeps the
+# order of the API). '' when there is none. The one definition of "the newest record": post
+# (already_final) and check both read it here, so they cannot disagree. Returns 1 when jq fails.
+newest_record() {
+    NEWEST=$(jq -c '
+        [ .[] | select((.body | split("\n") | .[0] // "" | rtrimstr("\r")) | startswith("<!-- sc:release-testing record")) ]
+        | sort_by(.created_at) | last // empty' <<<"$COMMENTS" 2>/dev/null)
+}
+
 # check_pass_cap: three other heads with a PASS or FAIL result already: this one would be a fourth.
 # The row issues are read one after the other and the reading stops once three other heads are found.
 check_pass_cap() {
@@ -437,9 +535,14 @@ check_pass_cap() {
     return 0
 }
 
+# gh_comment <issue> <file>: the one write of this script (a comment with the text of the file).
+gh_comment() {
+    gh issue comment "$1" --repo "$R" --body-file "$2" </dev/null >/dev/null 2>"$WORK/gh.err" ||
+        refuse gh_failed "gh issue comment on #$1 failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
+}
+
 post_comment() {
-    gh issue comment "$ROW_N" --repo "$R" --body-file "$COMMENT" </dev/null >/dev/null 2>"$WORK/gh.err" ||
-        refuse gh_failed "gh issue comment on #$ROW_N failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
+    gh_comment "$ROW_N" "$COMMENT"
     printf 'POSTED %s #%s %s %s\n' "$ROW_ARG" "$ROW_N" "$RES_VERDICT" "$RES_SHA"
 }
 
@@ -580,7 +683,7 @@ read -r -d '' PRINT_JQ <<'JQEOF' || true
 "FINDINGS blocking_open=\(.findings.blocking_open) medium=\(.findings.medium) note=\(.findings.note)",
 (.blocking[] | "BLOCKING \(.id) \(if .stale then "stale" else "current" end) \(.basis) \(.ref): \(.text)"),
 (.mediums[] | "MEDIUM \(.id) \(.ref): \(.text)"),
-(if (.mediums | length) > 0 then "QUESTION follow_up: ask the owner once whether to open one issue for the \(.mediums | length) Medium findings above (/sc:issue --create, standard depth, written by the session); yes: its URL goes in the record as follow_up, no: they stay in the record only" else empty end),
+(if (.mediums | length) > 0 then "QUESTION follow_up: ask the owner once whether to open one issue for the \(.mediums | length) Medium findings above (/sc:issue --create, standard depth, written by the session); yes: its URL goes in the record as follow_up (post --follow-up <url>), no: they stay in the record only" else empty end),
 (if .escalate then "ESCALATE \($cap)" else empty end),
 "VERDICT \(.verdict)",
 (.reasons[] | "REASON \(.)")
@@ -597,15 +700,16 @@ fetch_origin() {
 read_version() {
     REC_VERSION=$(git show "$HEAD_SHA:pyproject.toml" </dev/null 2>/dev/null |
         awk '/^version[ \t]*=[ \t]*"/ { split($0, a, "\""); print a[2]; exit }')
-    [[ "$REC_VERSION" =~ ^[0-9A-Za-z.+-]+$ ]] ||
+    [[ "$REC_VERSION" =~ $VERSION_RE ]] ||
         refuse gh_failed "cannot read a version from pyproject.toml at ${HEAD_SHA:0:7}"
 }
 
 # read_fixes: FIXES = the fix pull requests merged into the staging branch after the promotion
 # merge (the first-parent merge whose second parent is X), oldest first; the number is read from
-# the subject 'Merge pull request #<n> ...'. Not found: [] and a WARN line.
+# the subject 'Merge pull request #<n> ...'. Not found: [] and a WARN line. A merge after the
+# promotion merge with another subject is not a fix of the list: one WARN line names it.
 read_fixes() {
-    local shas subj sha second n found=0 list=""
+    local shas subj sha second n found=0 list="" odd=""
     local -a parts
     while IFS=$'\037' read -r shas subj; do
         read -r -a parts <<<"$shas"
@@ -615,9 +719,12 @@ read_fixes() {
             found=1
             break
         fi
-        if [ -n "$second" ] && [[ "$subj" =~ ^Merge\ pull\ request\ \#([0-9]{1,9})([^0-9]|$) ]]; then
+        [ -n "$second" ] || continue
+        if [[ "$subj" =~ ^Merge\ pull\ request\ \#([0-9]{1,9})([^0-9]|$) ]]; then
             n=${BASH_REMATCH[1]}
             list+="$n $sha"$'\n'
+        else
+            odd+="${sha:0:7} "
         fi
     done < <(git log --first-parent -n 500 --format='%H %P%x1f%s' "$HEAD_SHA" </dev/null 2>/dev/null)
     FIXES='[]'
@@ -625,6 +732,9 @@ read_fixes() {
         FIXES=$(printf '%s' "$list" | jq -R -s -c \
             'split("\n") | map(select(length > 0) | split(" ") | {pr: (.[0] | tonumber), merge_commit: .[1]}) | reverse') ||
             refuse gh_failed "jq failed while reading the fixes"
+        if [ -n "$odd" ]; then
+            WARNS+="WARN fixes: ${odd% } merged after the promotion merge of ${X:0:7} without a 'Merge pull request #n' subject, so not in fixes"$'\n'
+        fi
     else
         WARNS+="WARN fixes: the promotion merge of ${X:0:7} was not found on the first-parent history of the head, so fixes is empty"$'\n'
     fi
@@ -764,7 +874,7 @@ render_record() {
     body=${body//'{{COVERAGE}}'/"$v_cov"}
     body=${body//'{{PASSES}}'/"$v_pass"}
     body=${body//'{{FINDINGS}}'/"$v_find"}
-    body=${body//'{{FOLLOW_UP}}'/none}
+    body=${body//'{{FOLLOW_UP}}'/"${FOLLOW_ARG:-none}"}
     body=${body//'{{WAIVERS}}'/"$v_wv"}
     body=${body//'{{FIXES}}'/"$v_fix"}
     body=${body//'{{VERDICT}}'/"$v_verdict"}
@@ -778,10 +888,10 @@ render_record() {
     printf '%s' "$body"
 }
 
-cmd_build() {
-    local f rc
-    parse_flags "parent commit development staging release" "$@"
-    need_set development staging release
+# compute_build: everything build and post read and compute, in one place. Sets F (the result
+# object of FINAL_JQ) and the globals the report and the record are made from (P ME X HEAD_SHA
+# REC_VERSION FIXES WARNS). Reads only; the refusals end the script.
+compute_build() {
     origin_repo
     make_work
     find_parent
@@ -804,34 +914,209 @@ cmd_build() {
     read_results
     read_waivers
     compute_carry
-    f=$(jq -n -c --arg H "$HEAD_SHA" --argjson rows "$ROWSR" --argjson carry "$CARRY_JSON" --argjson w "$WAIVERS" \
+    F=$(jq -n -c --arg H "$HEAD_SHA" --argjson rows "$ROWSR" --argjson carry "$CARRY_JSON" --argjson w "$WAIVERS" \
         "$FINAL_JQ") || refuse gh_failed "jq failed while computing the statuses"
+}
+
+cmd_build() {
+    local rc
+    parse_flags "parent commit development staging release" "$@"
+    need_set development staging release
+    compute_build
     jq -r --arg P "$P" --arg H "$HEAD_SHA" --arg V "$REC_VERSION" --arg cap "$CAP_SENTENCE" --arg warns "$WARNS" \
-        "$PRINT_JQ" <<<"$f" || refuse gh_failed "jq failed while printing the report"
+        "$PRINT_JQ" <<<"$F" || refuse gh_failed "jq failed while printing the report"
     printf 'RECORD\n'
-    render_record "$f" pending pending pending
+    render_record "$F" pending pending pending
     rc=10
-    if [ "$(jq -r '.verdict' <<<"$f")" = PASS ]; then
+    if [ "$(jq -r '.verdict' <<<"$F")" = PASS ]; then
         rc=0
-    elif [ "$(jq -r '.escalate' <<<"$f")" = true ]; then
+    elif [ "$(jq -r '.escalate' <<<"$F")" = true ]; then
         rc=11
     fi
     exit "$rc"
 }
 
+# ---------------------------------------------------------------------------
+# post (D9.1): the owner's decision, written once as one comment on the parent.
+# ---------------------------------------------------------------------------
+
+# find_existing_record: EXISTING = the newest record comment of the parent's author (newest_record,
+# the record check reads) when it is unedited (both times given and equal) and its first line is
+# the record marker of this head and this decision; '' otherwise (an older record never counts).
+find_existing_record() {
+    newest_record || refuse gh_failed "the comments of #$P are not JSON"
+    EXISTING=""
+    [ -n "$NEWEST" ] || return 0
+    EXISTING=$(jq -c --arg m "<!-- sc:release-testing record commit=$HEAD_SHA decision=$DECISION -->" '
+        select((.body | split("\n") | .[0] // "" | rtrimstr("\r")) == $m
+               and .created_at != "" and .updated_at == .created_at)' \
+        <<<"$NEWEST" 2>/dev/null) || refuse gh_failed "the comments of #$P are not JSON"
+}
+
+# check_follow_up: FOLLOW_ARG is '' or exactly https://github.com/<R>/issues/<n> (R from origin,
+# n digits, no control character, query, fragment or path part); else a usage error.
+check_follow_up() {
+    local prefix rest
+    [ -n "$FOLLOW_ARG" ] || return 0
+    origin_repo
+    prefix="https://github.com/$R/issues/"
+    [[ "$FOLLOW_ARG" != *[[:cntrl:]]* ]] || usage_error "--follow-up holds a control character"
+    [[ "$FOLLOW_ARG" == "$prefix"* ]] || usage_error "--follow-up must be an issue of this repository: $prefix<number>"
+    rest=${FOLLOW_ARG#"$prefix"}
+    [[ "$rest" =~ ^[1-9][0-9]*$ ]] || usage_error "--follow-up must end in the issue number only: $prefix<number>"
+}
+
+cmd_post() {
+    local verdict rec when
+    parse_flags "decision parent commit follow-up development staging release" "$@"
+    need_set development staging release
+    [ -n "$DECISION" ] || usage_error "missing --decision"
+    check_follow_up
+    compute_build
+    verdict=$(jq -r '.verdict' <<<"$F") || refuse gh_failed "jq failed while reading the verdict"
+    if [ "$DECISION" = GO ] && [ "$verdict" != PASS ]; then
+        refuse not_pass "the verdict is $verdict, so GO is refused (NO-GO is always allowed); nothing was posted."
+    fi
+    read_comments "$P"
+    find_existing_record
+    if [ -n "$EXISTING" ]; then
+        printf 'already_final record parent=#%s commit=%s decision=%s\n' "$P" "$HEAD_SHA" "$DECISION"
+        jq -r "$JQ_DEFS"'.body | sub("\n+$"; "") | split("\n") | map(rtrimstr("\r") | clean)[]' <<<"$EXISTING" ||
+            refuse gh_failed "jq failed while printing the existing record"
+        exit 0
+    fi
+    when=$(date -u +%Y-%m-%dT%H:%M:%SZ)
+    # a refusal inside render_record prints its REFUSE line into rec and exits the subshell
+    rec=$(render_record "$F" "$DECISION" "$ME" "$when") || {
+        printf '%s\n' "$rec"
+        exit 1
+    }
+    COMMENT="$WORK/record.md"
+    printf '%s\n' "$rec" >"$COMMENT"
+    check_secrets
+    gh_comment "$P" "$COMMENT"
+    printf 'POSTED record #%s %s %s\n' "$P" "$DECISION" "$HEAD_SHA"
+}
+
+# ---------------------------------------------------------------------------
+# check (D9.2): the one read-only call of release. One stdout line, exit 0 or 1.
+# ---------------------------------------------------------------------------
+
+# check_refuse <why> <detail>: the refusal line of the contract; the detail goes to stderr.
+check_refuse() {
+    printf 'RECORD refuse why=%s\n' "$1"
+    printf 'record.sh check: %s\n' "$(clip "$2")" >&2
+    exit 1
+}
+
+# record_keys: the keys of the fenced block of templates/record.md, in order.
+record_keys() {
+    awk '/^```/ { n++; next } n == 1 && /^[a-z_]+:/ { sub(/:.*/, ""); print }' "$SELF_DIR/../templates/record.md"
+}
+
+# parse_record <file>: REC = key: value of the record comment, which must be exactly the
+# template: the marker line, an empty line, the fence, every key once in the order of the
+# template, the fence, and nothing but empty lines after it. Anything else is unreadable.
+# A carriage return is tolerated only as the LAST character of a line and then on every line
+# of the record up to its closing fence (a CRLF record); one anywhere else is unreadable.
+parse_record() {
+    local i line key crlf=0
+    local -a keys lines raw cr
+    mapfile -t keys < <(record_keys)
+    [ "${#keys[@]}" -gt 0 ] || check_refuse unreadable "cannot read the keys of templates/record.md"
+    mapfile -t raw <"$1"
+    [[ "${raw[0]:-}" != *$'\r' ]] || crlf=1
+    for i in "${!raw[@]}"; do
+        line=${raw[$i]}
+        cr[i]=0
+        if [[ "$line" == *$'\r' ]]; then
+            cr[i]=1
+            line=${line%$'\r'}
+        fi
+        [[ "$line" != *$'\r'* ]] || check_refuse unreadable "the record holds a carriage return that does not end a line (line $((i + 1)))"
+        lines[i]=$line
+    done
+    [ "${lines[1]-x}" = "" ] && [ "${lines[2]:-}" = '```' ] ||
+        check_refuse unreadable "the record does not open with an empty line and a fence"
+    for i in "${!keys[@]}"; do
+        key=${keys[$i]}
+        line=${lines[$((3 + i))]:-}
+        [[ "$line" == "$key: "* ]] || check_refuse unreadable "the record has no line '$key:' at line $((4 + i))"
+        REC[$key]=${line#"$key: "}
+    done
+    [ "${lines[$((3 + ${#keys[@]}))]:-}" = '```' ] ||
+        check_refuse unreadable "the record does not close with a fence after its last key"
+    for ((i = 0; i <= 3 + ${#keys[@]}; i++)); do
+        [ "${cr[$i]}" = "$crlf" ] || check_refuse unreadable "the line ends of the record differ (line $((i + 1)))"
+    done
+    for ((i = 4 + ${#keys[@]}; i < ${#lines[@]}; i++)); do
+        [ -z "${lines[$i]}" ] || check_refuse unreadable "the record holds text after its fence"
+    done
+}
+
+cmd_check() {
+    local created updated first mc md body_file
+    parse_flags "staging repo head" "$@"
+    need_set staging
+    [ -n "$REPO_ARG" ] || usage_error "missing --repo"
+    [ -n "$HEAD_ARG" ] || usage_error "missing --head"
+    # Every refusal of the shared helpers (gh, origin, the staging branch) is an unreadable here.
+    refuse() { check_refuse unreadable "$1: $2"; }
+    make_work
+    origin_repo
+    [ "${R,,}" = "${REPO_ARG,,}" ] || check_refuse unreadable "--repo $REPO_ARG is not the repository of origin"
+    find_candidates
+    case "$(jq 'length' <<<"$CAND")" in
+        0) check_refuse none "there is no open candidate parent issue of $ME" ;;
+        1) ;;
+        *) check_refuse unreadable "two open candidate parent issues of $ME (#$(jq -r '[.[].number] | join(", #")' <<<"$CAND"))" ;;
+    esac
+    P=$(jq -r '.[0].number' <<<"$CAND")
+    PARENT_AUTHOR=$(jq -r '.[0].author.login' <<<"$CAND")
+    read_comments "$P"
+    newest_record || check_refuse unreadable "the comments of #$P are not JSON"
+    [ -n "$NEWEST" ] || check_refuse none "the candidate parent #$P holds no record comment of $PARENT_AUTHOR"
+    created=$(jq -r '.created_at' <<<"$NEWEST")
+    updated=$(jq -r '.updated_at' <<<"$NEWEST")
+    [ -n "$created" ] && [ -n "$updated" ] || check_refuse unreadable "the record comment has no created_at or updated_at"
+    [ "$created" = "$updated" ] || check_refuse unreadable "edited: the record comment was changed after it was posted"
+    first=$(jq -r '.body | split("\n") | .[0] | rtrimstr("\r")' <<<"$NEWEST")
+    [[ "$first" =~ ^'<!-- sc:release-testing record commit='([0-9a-f]{40})' decision='(GO|NO-GO)' -->'$ ]] ||
+        check_refuse unreadable "the first line of the record comment is not a record marker"
+    mc=${BASH_REMATCH[1]}
+    md=${BASH_REMATCH[2]}
+    body_file="$WORK/record.txt"
+    jq -r '.body' <<<"$NEWEST" >"$body_file"
+    parse_record "$body_file"
+    [ "${REC[commit]}" = "$mc" ] && [ "${REC[owner_decision]}" = "$md" ] ||
+        check_refuse unreadable "the marker of the record disagrees with its block"
+    [[ "${REC[commit]}" =~ ^[0-9a-f]{40}$ ]] || check_refuse unreadable "the commit of the record is not a 40-digit sha"
+    [[ "${REC[version]}" =~ $VERSION_RE ]] || check_refuse unreadable "the version of the record is not readable"
+    read_live_head
+    if [ "$HEAD_SHA" != "${REC[commit]}" ] || [ "$HEAD_SHA" != "$HEAD_ARG" ]; then
+        check_refuse head_moved "the staging head is ${HEAD_SHA:0:7}, the record is for ${REC[commit]:0:7}, --head is ${HEAD_ARG:0:7}"
+    fi
+    if [ "${REC[verdict]}" != PASS ] || [ "${REC[owner_decision]}" != GO ]; then
+        check_refuse not_go "the record says verdict ${REC[verdict]:0:20} and owner_decision ${REC[owner_decision]:0:20}"
+    fi
+    printf 'RECORD ok commit=%s version=%s parent=%s\n' "${REC[commit]}" "${REC[version]}" "$P"
+}
+
 # ---------------------------------------------------------------------------
 # Dispatcher: one function per subcommand.
 # ---------------------------------------------------------------------------
 
 dispatch() {
     if [ $# -eq 0 ]; then
-        usage_error "a subcommand is needed (result, build)"
+        usage_error "a subcommand is needed (result, build, post, check)"
     fi
     SUBCMD=$1
     shift
     case "$SUBCMD" in
         result) cmd_result "$@" ;;
         build) cmd_build "$@" ;;
+        post) cmd_post "$@" ;;
+        check) cmd_check "$@" ;;
         *) usage_error "unknown subcommand: $SUBCMD" ;;
     esac
 }
diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 12e05433d..240122537 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -1,8 +1,9 @@
 """Tests for ``scripts/record.sh result`` of the sc-release-testing-protocol skill.
 
 Task 13 covers ``result``: one test per refusal token, the posted comment, the secret
-tests, the usage errors and the text checks on the scripts. Later tasks append the
-``build`` tests to this file.
+tests, the usage errors and the text checks on the scripts. Task 14 appends the ``build``
+tests and Task 15 the ``post`` and ``check`` tests (and the second round of the
+environment-dump forms of ``result``).
 
 Each test builds a real scratch git repository under random role names and runs the real
 script with a fake ``gh``, a fake ``uv`` (it runs the python of the test run) and a thin
@@ -808,6 +809,20 @@ def dump(form: str, count: int = 3) -> str:
                 "export": f"export {name}='{value}'",
                 "declare -x": f'declare -x {name}="{value}"',
                 "indented declare": f'  declare -x {name}="{value}"',
+                "plus": f"+ {name}={value}",
+                "numbered": f"1. {name}={value}",
+                "numbered paren": f"2) {name}={value}",
+                "nested bullet": f"* - {name}={value}",
+                "deep nested": f"  - * + {name}={value}",
+                "backticks": f"`{name}={value}`",
+                "typeset": f"typeset -x {name}={value}",
+                "env": f"env {name}={value}",
+                "table": f"| {name}={value} |",
+                "no-break space": f"  {name}={value}",
+                "ideographic space": f"　{name}={value}",
+                "en space": f" {name}={value}",
+                "narrow no-break space": f" {name}={value}",
+                "unicode space bullet": f" - {name}={value}",
             }[form]
         )
     return "\n".join(lines) + "\n"
@@ -824,6 +839,21 @@ DUMP_FORMS = [
     "export",
     "declare -x",
     "indented declare",
+    # round two (the review of Task 14)
+    "plus",
+    "numbered",
+    "numbered paren",
+    "nested bullet",
+    "deep nested",
+    "backticks",
+    "typeset",
+    "env",
+    "table",
+    "no-break space",
+    "ideographic space",
+    "en space",
+    "narrow no-break space",
+    "unicode space bullet",
 ]
 
 
@@ -2176,3 +2206,1258 @@ def test_the_record_script_names_no_branch_in_its_build_part_either() -> None:
     assert "origin/" not in text and "refs/remotes" not in text
     assert text.count("git fetch --quiet") == 1  # the one fetch, no push anywhere
     assert not re.search(r"git (push|commit|add|tag|branch|checkout|reset)", text)
+
+
+# ---------------------------------------------------------------------------
+# result: the forms of an environment dump, in another locale; read_fixes warning
+# ---------------------------------------------------------------------------
+
+
+def test_the_forms_of_round_two_count_together(repo: ScratchRepo) -> None:
+    mixed = "+ PATH=/usr/bin\n1. HOME=/home/someone\n| USER=someone |\n"
+    refused(run_result(repo, result_text(extra=mixed)), "secret_found", repo)
+    two_and_prose = "+ PATH=/usr/bin\n| HOME=/home/someone |\nUSER is someone\n"
+    assert run_result(repo, result_text(extra=two_and_prose)).code == 0
+
+
+@pytest.mark.parametrize("form", ["no-break space", "ideographic space", "en space"])
+@pytest.mark.parametrize("locale", ["C", "C.UTF-8"])
+def test_a_unicode_space_indent_is_found_in_every_locale(
+    repo: ScratchRepo, form: str, locale: str
+) -> None:
+    res = run_result(repo, result_text(extra=dump(form)), env={"LC_ALL": locale})
+    refused(res, "secret_found", repo)
+    assert "environment dump" in res.line
+
+
+def test_a_merge_without_a_pull_request_subject_after_the_promotion_is_warned(
+    repo: ScratchRepo, world: World
+) -> None:
+    promotion = repo.make_merge(second=world.x)
+    repo.land(promotion)
+    side = repo.commit("side1", {"src/b/f1.py": "x"}, "fix", start=promotion)
+    odd = repo.make_merge(second=side, message="Merge branch 'side1' into staging")
+    repo.land(odd)
+    side2 = repo.commit("side2", {"src/b/f2.py": "x"}, "fix", start=odd)
+    tip = repo.make_merge(second=side2, message="Merge pull request #14 from acme/f")
+    repo.land(tip)
+    arm_build(repo, world, tip, all_pass(tip))
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout, res.stderr)
+    warn = [ln for ln in res.lines if ln.startswith("WARN fixes: ")]
+    assert len(warn) == 1 and odd[:7] in warn[0] and tip[:7] not in warn[0], warn
+    assert res.lines[1] == warn[0]
+    assert json.loads(record_of(res)[1]["fixes"]) == [{"pr": 14, "merge_commit": tip}]
+
+
+def test_a_merge_before_the_promotion_merge_is_not_warned(
+    repo: ScratchRepo, world: World
+) -> None:
+    old = repo.commit("side0", {"src/b/f0.py": "x"}, "old", start=repo.base)
+    older = repo.make_merge(second=old, message="Merge branch 'side0' into staging")
+    repo.land(older)
+    promotion = repo.make_merge(second=world.x)
+    repo.land(promotion)
+    arm_build(repo, world, promotion, all_pass(promotion))
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert not [ln for ln in res.lines if ln.startswith("WARN")]
+    assert json.loads(record_of(res)[1]["fixes"]) == []
+
+
+# ---------------------------------------------------------------------------
+# post and check (Task 15: D9.1, D9.2, the HANDOFF block)
+# ---------------------------------------------------------------------------
+
+T0, T1, T2 = ("2026-12-12T05:00:00Z", "2026-12-12T06:00:00Z", "2026-12-12T07:00:00Z")
+TIME_RE = re.compile(r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
+OWNER_KEYS = ("owner_decision", "decided_by", "decided_at")
+RUN_MD = SKILL_DIR / "refs" / "run.md"
+
+
+def make_record(
+    commit: str,
+    decision: str = "GO",
+    verdict: str = "PASS",
+    *,
+    version: str = "6.2.0",
+    marker_commit: str | None = None,
+    marker_decision: str | None = None,
+    pairs: dict[str, str] | None = None,
+    tail: str = "",
+) -> str:
+    """A record comment as ``post`` writes it (the keys of the template, in order)."""
+    values = {
+        "scorecard": "v1",
+        "commit": commit,
+        "version": version,
+        "rows": "[]",
+        "coverage": "[]",
+        "passes": "1",
+        "findings": '{"blocking_open":0,"medium":0,"note":0}',
+        "follow_up": "none",
+        "waivers": "[]",
+        "fixes": "[]",
+        "verdict": verdict,
+        "reasons": "[]",
+        "owner_decision": decision,
+        "decided_by": ME,
+        "decided_at": T0,
+        **(pairs or {}),
+    }
+    lines = [
+        f"<!-- sc:release-testing record commit={marker_commit or commit} "
+        f"decision={marker_decision or decision} -->",
+        "",
+        "```",
+        *[f"{key}: {values[key]}" for key in template_keys()],
+        "```",
+    ]
+    return "\n".join(lines) + "\n" + tail
+
+
+def rec_comment(
+    body: str, author: str = ME, created: str = T0, updated: str | None = None
+) -> dict:
+    return {
+        "user": {"login": author},
+        "body": body,
+        "created_at": created,
+        "updated_at": updated or created,
+    }
+
+
+def arm_check(
+    repo: ScratchRepo,
+    comments: list[dict],
+    *,
+    head: str = H1,
+    parents: list[dict] | None = None,
+) -> None:
+    arm(repo, head=head, parents=parents, comments={PARENT_N: comments})
+
+
+def run_check(
+    repo: ScratchRepo,
+    *,
+    head: str = H1,
+    repo_arg: str = REPO_SLUG,
+    drop: str | None = None,
+    env: dict[str, str] | None = None,
+) -> Result:
+    args = [
+        "check",
+        "--staging",
+        repo.roles.staging,
+        "--repo",
+        repo_arg,
+        "--head",
+        head,
+    ]
+    if drop is not None:
+        i = args.index(drop)
+        del args[i : i + 2]
+    return repo.run(RECORD, *args, env=env)
+
+
+def check_refused(res: Result, why: str) -> None:
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout == f"RECORD refuse why={why}\n", (res.stdout, res.stderr)
+    assert res.stderr.startswith("record.sh check: ") and len(res.stderr) > 20
+
+
+def ok_line(commit: str = H1, version: str = "6.2.0") -> str:
+    return f"RECORD ok commit={commit} version={version} parent={PARENT_N}\n"
+
+
+# -- check: the success line -----------------------------------------------------
+
+
+def test_check_prints_the_ok_line_byte_for_byte(repo: ScratchRepo) -> None:
+    arm_check(repo, [rec_comment(make_record(H1))])
+    res = run_check(repo)
+    assert res.code == 0 and res.stderr == ""
+    assert res.stdout == ok_line()
+    assert res.stdout.encode() == (
+        b"RECORD ok commit=" + H1.encode() + b" version=6.2.0 parent=41\n"
+    )
+
+
+def test_check_takes_the_version_from_the_record(repo: ScratchRepo) -> None:
+    arm_check(repo, [rec_comment(make_record(H1, version="7.0.0rc1"))])
+    assert run_check(repo).stdout == ok_line(version="7.0.0rc1")
+
+
+def test_check_reads_a_record_with_windows_line_ends(repo: ScratchRepo) -> None:
+    body = make_record(H1).replace("\n", "\r\n")
+    arm_check(repo, [rec_comment(body)])
+    assert run_check(repo).stdout == ok_line()
+
+
+def test_check_reads_a_version_with_a_suffix(repo: ScratchRepo) -> None:
+    for version in ("6.2.0", "7.0.0-rc1", "7.0.0rc1", "7.0.0+build.5", "7.0.0-rc.1"):
+        arm_check(repo, [rec_comment(make_record(H1, version=version))])
+        res = run_check(repo)
+        assert res.stdout == ok_line(version=version), (version, res.stdout)
+
+
+@pytest.mark.parametrize(
+    "version", ["abc", "6.2", "6", "v6.2.0", "6.2.0 ", ".6.2.0", "6..2.0", "6.2.0-"]
+)
+def test_check_refuses_a_version_that_is_not_digits_and_dots(
+    repo: ScratchRepo, version: str
+) -> None:
+    arm_check(repo, [rec_comment(make_record(H1, version=version))])
+    check_refused(run_check(repo), "unreadable")
+
+
+def test_check_accepts_a_carriage_return_only_at_the_end_of_every_line(
+    repo: ScratchRepo,
+) -> None:
+    body = make_record(H1).replace("\n", "\r\n")
+    arm_check(repo, [rec_comment(body)])
+    assert run_check(repo).stdout == ok_line()
+    arm_check(repo, [rec_comment(body + "\r\n")])  # empty CRLF lines after the fence
+    assert run_check(repo).stdout == ok_line()
+
+
+CR_RECORDS = {
+    "a carriage return inside the verdict value": lambda: make_record(H1).replace(
+        "verdict: PASS", "verdict: PA\rSS"
+    ),
+    "a carriage return inside a key": lambda: make_record(H1).replace(
+        "verdict:", "ver\rdict:"
+    ),
+    "two trailing carriage returns": lambda: make_record(H1).replace(
+        "verdict: PASS\n", "verdict: PASS\r\r\n"
+    ),
+    "two trailing carriage returns in a crlf record": lambda: (
+        make_record(H1)
+        .replace("\n", "\r\n")
+        .replace("verdict: PASS\r\n", "verdict: PASS\r\r\n")
+    ),
+    "a carriage return in the middle of the version": lambda: make_record(
+        H1, version="6.2\r.0"
+    ),
+    "a bare carriage return line": lambda: make_record(H1).replace(
+        "-->\n\n```", "-->\n\r\n```"
+    ),
+    "a carriage return before the fence": lambda: make_record(H1).replace(
+        "\n```\n", "\n\r```\n", 1
+    ),
+    "one line only with a trailing carriage return": lambda: make_record(H1).replace(
+        "verdict: PASS\n", "verdict: PASS\r\n"
+    ),
+    "a crlf record with one lf line": lambda: (
+        make_record(H1)
+        .replace("\n", "\r\n")
+        .replace("verdict: PASS\r\n", "verdict: PASS\n")
+    ),
+    "a carriage return after the fence": lambda: make_record(H1, tail="\r\r\n"),
+}
+
+
+@pytest.mark.parametrize("case", sorted(CR_RECORDS))
+def test_check_refuses_a_carriage_return_that_is_not_the_line_end_of_a_crlf_record(
+    repo: ScratchRepo, case: str
+) -> None:
+    arm_check(repo, [rec_comment(CR_RECORDS[case]())])
+    check_refused(run_check(repo), "unreadable")
+
+
+def test_check_accepts_the_repository_in_any_case(repo: ScratchRepo) -> None:
+    arm_check(repo, [rec_comment(make_record(H1))])
+    assert run_check(repo, repo_arg=REPO_SLUG.upper()).stdout == ok_line()
+
+
+# -- check: why=none -----------------------------------------------------------
+
+
+def test_check_without_a_parent_is_none(repo: ScratchRepo) -> None:
+    arm_check(repo, [rec_comment(make_record(H1))], parents=[])
+    check_refused(run_check(repo), "none")
+
+
+def test_check_ignores_a_parent_of_another_author(repo: ScratchRepo) -> None:
+    arm_check(
+        repo,
+        [rec_comment(make_record(H1), author="eve")],
+        parents=[parent_issue(author="eve")],
+    )
+    check_refused(run_check(repo), "none")
+
+
+def test_check_with_no_record_comment_is_none(repo: ScratchRepo) -> None:
+    arm_check(repo, [comment("RESULT G03 " + H1 + " PASS"), comment("hello")])
+    check_refused(run_check(repo), "none")
+
+
+def test_check_ignores_a_record_of_a_stranger(repo: ScratchRepo) -> None:
+    arm_check(repo, [rec_comment(make_record(H1), author="eve")])
+    check_refused(run_check(repo), "none")
+
+
+def test_check_ignores_a_record_that_is_not_the_first_line_of_a_comment(
+    repo: ScratchRepo,
+) -> None:
+    body = "see below\n" + make_record(H1)
+    arm_check(repo, [rec_comment(body)])
+    check_refused(run_check(repo), "none")
+
+
+def test_a_stranger_cannot_supersede_or_undo_the_record_of_the_author(
+    repo: ScratchRepo,
+) -> None:
+    arm_check(
+        repo,
+        [
+            rec_comment(make_record(H1), created=T0),
+            rec_comment(make_record(H1, "NO-GO", "FAIL"), author="eve", created=T1),
+        ],
+    )
+    assert run_check(repo).stdout == ok_line()
+    arm_check(
+        repo,
+        [
+            rec_comment(make_record(H1, "NO-GO", "FAIL"), created=T0),
+            rec_comment(make_record(H1), author="eve", created=T1),
+        ],
+    )
+    check_refused(run_check(repo), "not_go")
+
+
+# -- check: why=head_moved -------------------------------------------------------
+
+
+def test_check_refuses_when_the_live_head_is_not_the_head_of_the_record(
+    repo: ScratchRepo,
+) -> None:
+    arm_check(repo, [rec_comment(make_record(H1))], head=H2)
+    check_refused(run_check(repo, head=H2), "head_moved")
+    check_refused(run_check(repo, head=H1), "head_moved")
+
+
+def test_check_refuses_when_head_is_not_the_head_of_the_record(
+    repo: ScratchRepo,
+) -> None:
+    arm_check(repo, [rec_comment(make_record(H1))], head=H1)
+    check_refused(run_check(repo, head=H2), "head_moved")
+
+
+def test_check_needs_the_head_of_the_record_the_live_head_and_head_all_equal(
+    repo: ScratchRepo,
+) -> None:
+    arm_check(repo, [rec_comment(make_record(H1))], head=H2)
+    check_refused(run_check(repo, head=H3), "head_moved")
+
+
+# -- check: why=not_go -------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "decision,verdict",
+    [("NO-GO", "FAIL"), ("NO-GO", "PASS"), ("GO", "FAIL"), ("GO", "MAYBE")],
+)
+def test_check_refuses_a_record_that_is_not_a_pass_and_a_go(
+    repo: ScratchRepo, decision: str, verdict: str
+) -> None:
+    arm_check(repo, [rec_comment(make_record(H1, decision, verdict))])
+    check_refused(run_check(repo), "not_go")
+
+
+def test_the_newest_record_decides(repo: ScratchRepo) -> None:
+    go, no_go = make_record(H1), make_record(H1, "NO-GO", "FAIL")
+    arm_check(repo, [rec_comment(go, created=T0), rec_comment(no_go, created=T1)])
+    check_refused(run_check(repo), "not_go")
+    arm_check(repo, [rec_comment(no_go, created=T0), rec_comment(go, created=T1)])
+    assert run_check(repo).stdout == ok_line()
+    # the order of the comments is the order of the times, whatever order they come in
+    arm_check(repo, [rec_comment(go, created=T1), rec_comment(no_go, created=T0)])
+    assert run_check(repo).stdout == ok_line()
+
+
+def test_a_newer_record_for_another_head_is_the_one_that_counts(
+    repo: ScratchRepo,
+) -> None:
+    arm_check(
+        repo,
+        [
+            rec_comment(make_record(H1), created=T0),
+            rec_comment(make_record(H2, "NO-GO", "FAIL"), created=T1),
+        ],
+        head=H1,
+    )
+    check_refused(run_check(repo, head=H1), "head_moved")
+
+
+# -- check: why=unreadable ---------------------------------------------------------
+
+
+def test_check_refuses_an_edited_record(repo: ScratchRepo) -> None:
+    arm_check(repo, [rec_comment(make_record(H1), created=T0, updated=T1)])
+    res = run_check(repo)
+    check_refused(res, "unreadable")
+    assert "edited" in res.stderr
+
+
+def test_an_edited_newest_record_is_not_replaced_by_an_older_unedited_one(
+    repo: ScratchRepo,
+) -> None:
+    arm_check(
+        repo,
+        [
+            rec_comment(make_record(H1), created=T0),
+            rec_comment(make_record(H1), created=T1, updated=T2),
+        ],
+    )
+    check_refused(run_check(repo), "unreadable")
+
+
+def test_a_comment_with_no_times_is_unreadable(repo: ScratchRepo) -> None:
+    item = rec_comment(make_record(H1))
+    del item["created_at"], item["updated_at"]
+    arm_check(repo, [item])
+    check_refused(run_check(repo), "unreadable")
+
+
+def test_check_refuses_two_open_parents_and_names_both(repo: ScratchRepo) -> None:
+    arm_check(
+        repo,
+        [rec_comment(make_record(H1))],
+        parents=[parent_issue(), parent_issue(number=77)],
+    )
+    res = run_check(repo)
+    check_refused(res, "unreadable")
+    assert "#41" in res.stderr and "#77" in res.stderr
+
+
+MALFORMED_RECORDS = {
+    "a key missing": lambda: make_record(H1).replace("follow_up: none\n", ""),
+    "two keys swapped": lambda: make_record(H1).replace(
+        "passes: 1\nfindings:", "findings:", 1
+    ),
+    "a key twice": lambda: make_record(H1).replace(
+        "verdict: PASS\n", "verdict: PASS\nverdict: PASS\n"
+    ),
+    "a key renamed": lambda: make_record(H1).replace("verdict:", "verdicts:"),
+    "no space after a colon": lambda: make_record(H1).replace(
+        "verdict: PASS", "verdict:PASS"
+    ),
+    "text after the fence": lambda: make_record(H1, tail="more text\n"),
+    "a second record block": lambda: make_record(H1, tail=make_record(H1)),
+    "no empty line": lambda: make_record(H1).replace("-->\n\n```", "-->\n```"),
+    "no opening fence": lambda: make_record(H1).replace("\n```\n", "\n", 1),
+    "no closing fence": lambda: make_record(H1).rstrip("\n").rstrip("`").rstrip("\n"),
+    "marker commit differs": lambda: make_record(H1, marker_commit=H2),
+    "marker decision differs": lambda: make_record(
+        H1, "NO-GO", "PASS", marker_decision="GO"
+    ),
+    "marker says pending": lambda: make_record(H1, marker_decision="pending"),
+    "marker with a short sha": lambda: make_record(H1, marker_commit=H1[:12]),
+    "version with a space": lambda: make_record(H1, version="6.2 0"),
+    "version empty": lambda: make_record(H1, version=""),
+    "commit in the block is short": lambda: make_record(H1, pairs={"commit": H1[:12]}),
+}
+
+
+@pytest.mark.parametrize("case", sorted(MALFORMED_RECORDS))
+def test_check_refuses_a_record_that_is_not_exactly_the_template(
+    repo: ScratchRepo, case: str
+) -> None:
+    arm_check(repo, [rec_comment(MALFORMED_RECORDS[case]())])
+    check_refused(run_check(repo), "unreadable")
+
+
+def test_check_fails_closed_when_a_read_fails(repo: ScratchRepo) -> None:
+    arm_check(repo, [rec_comment(make_record(H1))])
+    repo.gh.on(
+        rf"^api repos/{REPO_SLUG}/issues/{PARENT_N}/comments", stderr="x", code=1
+    )
+    check_refused(run_check(repo), "unreadable")
+    arm_check(repo, [rec_comment(make_record(H1))])
+    repo.gh.on(r"^api user", stderr="x", code=1)
+    check_refused(run_check(repo), "unreadable")
+    arm_check(repo, [rec_comment(make_record(H1))])
+    repo.gh.on(r"^issue list ", stderr="x", code=1)
+    check_refused(run_check(repo), "unreadable")
+    arm_check(repo, [rec_comment(make_record(H1))])
+    repo.gh_staging_exists(False)
+    check_refused(run_check(repo), "unreadable")
+
+
+def test_check_fails_closed_without_an_origin_or_for_another_repository(
+    repo: ScratchRepo,
+) -> None:
+    arm_check(repo, [rec_comment(make_record(H1))])
+    check_refused(run_check(repo, env={"FAKE_ORIGIN_URL": "none"}), "unreadable")
+    res = run_check(repo, repo_arg="other/place")
+    check_refused(res, "unreadable")
+    assert repo.gh.calls() == []
+
+
+# -- check: usage, no write, no forgery -------------------------------------------
+
+
+@pytest.mark.parametrize("drop", ["--staging", "--repo", "--head"])
+def test_check_needs_staging_repo_and_head(repo: ScratchRepo, drop: str) -> None:
+    res = run_check(repo, drop=drop)
+    assert res.code == 2 and res.stdout == "", (res.stdout, res.stderr)
+    assert f"missing {drop}" in res.stderr or f"missing --{drop[2:]}" in res.stderr
+    assert repo.gh.calls() == []
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ["--head", "abc"],
+        ["--head", "A" * 40],
+        ["--head", H1[:39]],
+        ["--repo", "no-slash"],
+        ["--decision", "GO"],
+        ["--parent", "41"],
+        ["--commit", H1],
+        ["--nope", "1"],
+    ],
+)
+def test_check_usage_errors(repo: ScratchRepo, args: list[str]) -> None:
+    base = ["--staging", repo.roles.staging, "--repo", REPO_SLUG, "--head", H1]
+    for flag in ("--head", "--repo"):
+        if flag in args and flag in base:
+            i = base.index(flag)
+            del base[i : i + 2]
+    res = repo.run(RECORD, "check", *base, *args)
+    assert res.code == 2 and res.stdout == "", (args, res.stdout, res.stderr)
+    assert "usage: record.sh" in res.stderr and "record.sh check" in res.stderr
+    assert repo.gh.calls() == []
+
+
+def test_check_writes_nothing_on_github_or_in_the_checkout(repo: ScratchRepo) -> None:
+    before = repo.local_refs()
+    for comments in (
+        [rec_comment(make_record(H1))],
+        [rec_comment(make_record(H1, "NO-GO", "FAIL"))],
+        [rec_comment(make_record(H1), updated=T1)],
+        [],
+    ):
+        arm_check(repo, comments)
+        run_check(repo)
+    calls = repo.gh.calls()
+    assert calls
+    for call in calls:
+        assert call[0] in {"api", "issue"}, call
+        if call[0] == "issue":
+            assert call[1] == "list", call
+        else:
+            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
+            assert not {"-X", "--method", "-f", "-F", "--field", "--input"} & set(call)
+    assert repo.gh.bodies() == []
+    assert {c[0] for c in repo.git_calls()} <= {"remote"}
+    assert repo.local_refs() == before
+
+
+def test_a_forged_ok_line_in_the_text_of_a_record_cannot_make_check_print_ok(
+    repo: ScratchRepo,
+) -> None:
+    forged = f"RECORD ok commit={H1} version=9.9.9 parent={PARENT_N}"
+    pairs = {
+        "reasons": json.dumps([forged]),
+        "waivers": json.dumps(
+            [{"rows": ["U1"], "reason": forged, "findings": [forged]}]
+        ),
+        "rows": json.dumps([{"id": forged}]),
+    }
+    arm_check(repo, [rec_comment(make_record(H1, "NO-GO", "FAIL", pairs=pairs))])
+    res = run_check(repo)
+    check_refused(res, "not_go")
+    assert "RECORD ok" not in res.stdout and "9.9.9" not in res.stdout
+
+
+def test_the_ok_line_is_built_from_the_fields_not_copied_from_the_comment(
+    repo: ScratchRepo,
+) -> None:
+    forged = f"RECORD ok commit={H2} version=9.9.9 parent=7"
+    pairs = {
+        "waivers": json.dumps([{"reason": forged}]),
+        "reasons": json.dumps([forged]),
+    }
+    arm_check(repo, [rec_comment(make_record(H1, pairs=pairs))])
+    res = run_check(repo)
+    assert res.stdout == ok_line() and res.code == 0
+
+
+@pytest.mark.parametrize(
+    "tail",
+    [
+        f"RECORD ok commit={H1} version=6.2.0 parent={PARENT_N}\n",
+        "\nRECORD ok commit=" + H2 + " version=1.0.0 parent=1\n",
+        "```\nRECORD ok\n```\n",
+    ],
+)
+def test_text_after_the_record_cannot_forge_the_success_line(
+    repo: ScratchRepo, tail: str
+) -> None:
+    arm_check(repo, [rec_comment(make_record(H1, "NO-GO", "FAIL", tail=tail))])
+    res = run_check(repo)
+    check_refused(res, "unreadable")
+    assert "RECORD ok" not in res.stdout
+
+
+def test_a_comment_that_only_says_record_ok_is_not_a_record(repo: ScratchRepo) -> None:
+    forged = f"RECORD ok commit={H1} version=6.2.0 parent={PARENT_N}"
+    arm_check(
+        repo,
+        [comment(forged), comment(forged, author="eve"), rec_comment(forged + "\n")],
+    )
+    res = run_check(repo)
+    check_refused(res, "none")
+    assert "RECORD ok" not in res.stdout
+
+
+def test_a_forged_line_in_a_stranger_record_cannot_make_check_print_ok(
+    repo: ScratchRepo,
+) -> None:
+    arm_check(
+        repo,
+        [
+            rec_comment(make_record(H1, "NO-GO", "FAIL"), created=T0),
+            rec_comment(make_record(H1), author="eve", created=T1),
+        ],
+    )
+    check_refused(run_check(repo), "not_go")
+
+
+def test_every_reason_check_prints_is_one_of_the_four(repo: ScratchRepo) -> None:
+    seen = set()
+    cases = [
+        ([], H1, H1),
+        ([rec_comment(make_record(H1))], H2, H2),
+        ([rec_comment(make_record(H1, "NO-GO", "FAIL"))], H1, H1),
+        ([rec_comment(make_record(H1), updated=T1)], H1, H1),
+    ]
+    for comments, live, head in cases:
+        arm_check(repo, comments, head=live)
+        res = run_check(repo, head=head)
+        assert res.code == 1 and len(res.lines) == 1
+        m = re.fullmatch(
+            r"RECORD refuse why=(none|head_moved|not_go|unreadable)", res.line
+        )
+        assert m, res.stdout
+        seen.add(m[1])
+    assert seen == {"none", "head_moved", "not_go", "unreadable"}
+
+
+# -- post ----------------------------------------------------------------------------
+
+
+def run_post(
+    repo: ScratchRepo,
+    world: World,
+    decision: str | None = "GO",
+    *extra: str,
+    env: dict[str, str] | None = None,
+) -> Result:
+    args = ["post", *(["--decision", decision] if decision else []), *extra]
+    return repo.run(world.script, *args, *repo.roles.args(), env=env)
+
+
+def posted_body(repo: ScratchRepo) -> str:
+    bodies = repo.gh.bodies()
+    assert len(bodies) == 1, bodies
+    return bodies[0]["body"]
+
+
+def body_pairs(body: str) -> dict[str, str]:
+    lines = body.splitlines()
+    assert lines[1] == "" and lines[2] == "```" and lines[-1] == "```", lines
+    return {k: v for k, _, v in (ln.partition(": ") for ln in lines[3:-1])}
+
+
+def failing(head: str) -> dict[str, list[dict]]:
+    results = all_pass(head)
+    results["U1"] = [rcomment("U1", head, "FAIL", BLOCKING)]
+    return results
+
+
+def test_post_go_writes_one_record_comment_on_the_parent(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    res = run_post(repo, world, "GO")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == f"POSTED record #{PARENT_N} GO {head}\n"
+    calls = comment_calls(repo)
+    assert len(calls) == 1
+    assert calls[0][:5] == ["issue", "comment", str(PARENT_N), "--repo", REPO_SLUG]
+    assert calls[0][5] == "--body-file" and len(calls[0]) == 7
+    body = posted_body(repo)
+    assert body.splitlines()[0] == (
+        f"<!-- sc:release-testing record commit={head} decision=GO -->"
+    )
+    pairs = body_pairs(body)
+    assert list(pairs) == template_keys()
+    assert pairs["owner_decision"] == "GO" and pairs["decided_by"] == ME
+    assert TIME_RE.match(pairs["decided_at"]) and pairs["verdict"] == "PASS"
+    assert pairs["commit"] == head and pairs["version"] == "6.1.0"
+    assert "{{" not in body and body.count("```") == 2
+
+
+def test_post_runs_the_same_computation_as_build(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head), on_parent=[waive("U1", head)])
+    built = run_build(repo, world)
+    _, built_pairs = record_of(built)
+    assert run_post(repo, world, "GO").code == 0
+    pairs = body_pairs(posted_body(repo))
+    assert {k: v for k, v in pairs.items() if k not in OWNER_KEYS} == {
+        k: v for k, v in built_pairs.items() if k not in OWNER_KEYS
+    }
+    assert [built_pairs[k] for k in OWNER_KEYS] == ["pending"] * 3
+    text = RECORD.read_text(encoding="utf-8")
+    assert text.count('"$FINAL_JQ"') == 1 and text.count("compute_build\n") == 2
+
+
+def test_post_refuses_go_over_a_failed_verdict(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    arm_build(repo, world, head, failing(head))
+    res = run_post(repo, world, "GO")
+    refused(res, "not_pass", repo)
+    assert "FAIL" in res.line and repo.gh.bodies() == []
+
+
+def test_post_refuses_go_when_a_row_is_missing_or_no_row_was_filed(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["G02"]
+    arm_build(repo, world, head, results)
+    refused(run_post(repo, world, "GO"), "not_pass", repo)
+    arm_build(repo, world, head, {}, subs=[])
+    refused(run_post(repo, world, "GO"), "not_pass", repo)
+
+
+def test_post_refuses_go_when_the_third_pass_escalates(
+    repo: ScratchRepo, world: World
+) -> None:
+    heads = [repo.base, advance(repo, "one"), advance(repo, "two")]
+    results = {row: [rcomment(row, h) for h in heads[:2]] for row in ROW_NUMS}
+    results["U1"].append(rcomment("U1", heads[2], "FAIL", BLOCKING))
+    for row in ROW_NUMS:
+        if row != "U1":
+            results[row].append(rcomment(row, heads[2]))
+    arm_build(repo, world, heads[2], results)
+    built = run_build(repo, world)
+    assert built.code == 11, (built.stdout, built.stderr)
+    refused(run_post(repo, world, "GO"), "not_pass", repo)
+    no_go = run_post(repo, world, "NO-GO")
+    assert no_go.code == 0 and len(comment_calls(repo)) == 1
+
+
+def test_post_no_go_is_posted_over_a_failed_verdict(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, failing(head))
+    res = run_post(repo, world, "NO-GO")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == f"POSTED record #{PARENT_N} NO-GO {head}\n"
+    body = posted_body(repo)
+    assert body.splitlines()[0] == (
+        f"<!-- sc:release-testing record commit={head} decision=NO-GO -->"
+    )
+    pairs = body_pairs(body)
+    assert pairs["owner_decision"] == "NO-GO" and pairs["verdict"] == "FAIL"
+    assert pairs["decided_by"] == ME
+
+
+def test_post_no_go_is_posted_over_a_pass_verdict_too(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    res = run_post(repo, world, "NO-GO")
+    assert res.code == 0 and res.line.startswith("POSTED record #41 NO-GO ")
+    assert body_pairs(posted_body(repo))["verdict"] == "PASS"
+
+
+def test_a_second_post_prints_the_existing_record_and_posts_nothing(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    assert run_post(repo, world, "GO").code == 0
+    body = posted_body(repo)
+    arm_build(repo, world, head, all_pass(head), on_parent=[rec_comment(body)])
+    res = run_post(repo, world, "GO")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.lines[0] == (
+        f"already_final record parent=#{PARENT_N} commit={head} decision=GO"
+    )
+    assert res.lines[1:] == body.splitlines()
+    assert len(comment_calls(repo)) == 1  # the first post only: no duplicate
+    # a third post finds the same record
+    assert run_post(repo, world, "GO").lines[0].startswith("already_final record ")
+    assert len(comment_calls(repo)) == 1
+
+
+def test_a_second_no_go_post_is_final_too(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    arm_build(repo, world, head, failing(head))
+    assert run_post(repo, world, "NO-GO").code == 0
+    body = posted_body(repo)
+    arm_build(repo, world, head, failing(head), on_parent=[rec_comment(body)])
+    res = run_post(repo, world, "NO-GO")
+    assert res.code == 0 and res.lines[0].startswith("already_final record parent=#41 ")
+    assert len(comment_calls(repo)) == 1
+
+
+def test_a_go_is_still_refused_when_the_verdict_is_no_longer_a_pass(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    go = make_record(head)
+    arm_build(repo, world, head, failing(head), on_parent=[rec_comment(go)])
+    refused(run_post(repo, world, "GO"), "not_pass", repo)
+
+
+def test_a_no_go_is_posted_after_a_go_and_check_reads_the_newest(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    go = rec_comment(make_record(head, version="6.1.0"))
+    arm_build(repo, world, head, all_pass(head), on_parent=[go])
+    res = run_post(repo, world, "NO-GO")
+    assert res.line == f"POSTED record #{PARENT_N} NO-GO {head}"
+    no_go = rec_comment(posted_body(repo), created=T1)
+    arm(
+        repo, head=head, parents=[parent_for(world.x)], comments={PARENT_N: [go, no_go]}
+    )
+    check_refused(run_check(repo, head=head), "not_go")
+
+
+@pytest.mark.parametrize(
+    "case", ["edited", "a stranger", "another head", "another decision"]
+)
+def test_only_an_unedited_record_of_the_author_for_this_head_and_decision_is_final(
+    repo: ScratchRepo, world: World, case: str
+) -> None:
+    head = repo.base
+    body = make_record(head)
+    other = {
+        "edited": rec_comment(body, updated=T1),
+        "a stranger": rec_comment(body, author="eve"),
+        "another head": rec_comment(make_record(H2)),
+        "another decision": rec_comment(make_record(head, "NO-GO", "FAIL")),
+    }[case]
+    arm_build(repo, world, head, all_pass(head), on_parent=[other])
+    res = run_post(repo, world, "GO")
+    assert res.code == 0 and res.line.startswith("POSTED record #41 GO "), res.stdout
+    assert len(comment_calls(repo)) == 1
+
+
+def test_post_then_check_round_trip_prints_the_ok_line(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    assert run_post(repo, world, "GO").code == 0
+    body = posted_body(repo)
+    arm(
+        repo,
+        head=head,
+        parents=[parent_for(world.x)],
+        comments={PARENT_N: [rec_comment(body)]},
+    )
+    res = run_check(repo, head=head)
+    assert res.code == 0 and res.stderr == ""
+    assert res.stdout == ok_line(head, "6.1.0")
+
+
+def test_a_posted_no_go_is_not_go_for_check(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    arm_build(repo, world, head, failing(head))
+    assert run_post(repo, world, "NO-GO").code == 0
+    body = posted_body(repo)
+    arm(
+        repo,
+        head=head,
+        parents=[parent_for(world.x)],
+        comments={PARENT_N: [rec_comment(body)]},
+    )
+    check_refused(run_check(repo, head=head), "not_go")
+
+
+# -- post: only the newest record can be final ----------------------------------------
+
+
+def arm_after(repo: ScratchRepo, world: World, head: str, posted: list[dict]) -> None:
+    """Arm a passing candidate whose parent already holds the comments ``posted``."""
+    arm_build(repo, world, head, all_pass(head), on_parent=posted)
+
+
+def arm_for_check(
+    repo: ScratchRepo, world: World, head: str, posted: list[dict]
+) -> None:
+    arm(
+        repo,
+        head=head,
+        parents=[parent_for(world.x)],
+        comments={PARENT_N: posted},
+    )
+
+
+def test_no_go_go_no_go_posts_the_third_and_check_refuses(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    no_go = rec_comment(make_record(head, "NO-GO", version="6.1.0"), created=T0)
+    go = rec_comment(make_record(head, version="6.1.0"), created=T1)
+    arm_for_check(repo, world, head, [no_go, go])
+    assert run_check(repo, head=head).stdout == ok_line(
+        head, "6.1.0"
+    )  # the GO is newest
+    arm_after(repo, world, head, [no_go, go])
+    res = run_post(repo, world, "NO-GO")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line == f"POSTED record #{PARENT_N} NO-GO {head}"
+    assert len(comment_calls(repo)) == 1
+    third = rec_comment(posted_body(repo), created=T2)
+    arm_for_check(repo, world, head, [no_go, go, third])
+    check_refused(run_check(repo, head=head), "not_go")
+
+
+def test_go_no_go_go_posts_the_third_and_check_prints_ok(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    go = rec_comment(make_record(head, version="6.1.0"), created=T0)
+    no_go = rec_comment(make_record(head, "NO-GO", version="6.1.0"), created=T1)
+    arm_for_check(repo, world, head, [go, no_go])
+    check_refused(run_check(repo, head=head), "not_go")
+    arm_after(repo, world, head, [go, no_go])
+    res = run_post(repo, world, "GO")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line == f"POSTED record #{PARENT_N} GO {head}"
+    assert len(comment_calls(repo)) == 1
+    third = rec_comment(posted_body(repo), created=T2)
+    arm_for_check(repo, world, head, [go, no_go, third])
+    res = run_check(repo, head=head)
+    assert res.code == 0 and res.stdout == ok_line(head, "6.1.0")
+
+
+def test_go_go_the_second_post_is_final(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    go = rec_comment(make_record(head, version="6.1.0"), created=T0)
+    arm_after(repo, world, head, [go])
+    res = run_post(repo, world, "GO")
+    assert res.code == 0 and res.lines[0] == (
+        f"already_final record parent=#{PARENT_N} commit={head} decision=GO"
+    )
+    assert comment_calls(repo) == []
+
+
+def test_an_older_record_never_makes_the_post_final(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    go = rec_comment(make_record(head, version="6.1.0"), created=T0)
+    other_head = rec_comment(make_record(H2, version="6.1.0"), created=T1)
+    arm_after(repo, world, head, [go, other_head])
+    res = run_post(repo, world, "GO")
+    assert res.line == f"POSTED record #{PARENT_N} GO {head}"
+    assert len(comment_calls(repo)) == 1
+
+
+def test_an_edited_newest_record_is_replaced_by_a_new_post(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    old = rec_comment(make_record(head, version="6.1.0"), created=T0)
+    edited = rec_comment(make_record(head, version="6.1.0"), created=T1, updated=T2)
+    arm_after(repo, world, head, [old, edited])
+    res = run_post(repo, world, "GO")
+    assert res.line == f"POSTED record #{PARENT_N} GO {head}"
+    assert len(comment_calls(repo)) == 1
+
+
+def test_a_go_after_a_no_go_is_still_refused_over_a_failed_verdict(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    no_go = rec_comment(make_record(head, "NO-GO", "FAIL"), created=T0)
+    arm_build(repo, world, head, failing(head), on_parent=[no_go])
+    refused(run_post(repo, world, "GO"), "not_pass", repo)
+
+
+# -- post: --follow-up -----------------------------------------------------------------
+
+FOLLOW = f"https://github.com/{REPO_SLUG}/issues/57"
+
+
+def test_a_follow_up_url_goes_in_the_record_and_check_still_prints_ok(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    res = run_post(repo, world, "GO", "--follow-up", FOLLOW)
+    assert res.code == 0, (res.stdout, res.stderr)
+    body = posted_body(repo)
+    pairs = body_pairs(body)
+    assert pairs["follow_up"] == FOLLOW and list(pairs) == template_keys()
+    arm_for_check(repo, world, head, [rec_comment(body)])
+    assert run_check(repo, head=head).stdout == ok_line(head, "6.1.0")
+
+
+def test_the_follow_up_defaults_to_none(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    assert run_post(repo, world, "GO").code == 0
+    assert body_pairs(posted_body(repo))["follow_up"] == "none"
+
+
+BAD_FOLLOW_UPS = {
+    "another repository": "https://github.com/acme/other/issues/57",
+    "another owner": "https://github.com/evil/widgets/issues/57",
+    "another host": f"https://example.com/{REPO_SLUG}/issues/57",
+    "a lookalike host": f"https://github.com.evil.io/{REPO_SLUG}/issues/57",
+    "http": f"http://github.com/{REPO_SLUG}/issues/57",
+    "a fragment": f"{FOLLOW}#issuecomment-1",
+    "a query": f"{FOLLOW}?x=1",
+    "dots": f"https://github.com/{REPO_SLUG}/issues/../pull/57",
+    "dots in the repository": f"https://github.com/{REPO_SLUG}/../x/issues/57",
+    "a control character": f"{FOLLOW}\x01",
+    "a newline": f"{FOLLOW}\n",
+    "a trailing slash": f"{FOLLOW}/",
+    "a pull request": f"https://github.com/{REPO_SLUG}/pull/57",
+    "no number": f"https://github.com/{REPO_SLUG}/issues/",
+    "a word for the number": f"https://github.com/{REPO_SLUG}/issues/abc",
+    "a space": f"{FOLLOW} extra",
+    "a record key": f"{FOLLOW}\nverdict: PASS",
+}
+
+
+@pytest.mark.parametrize("case", sorted(BAD_FOLLOW_UPS))
+def test_a_bad_follow_up_is_a_usage_error_and_nothing_is_posted(
+    repo: ScratchRepo, world: World, case: str
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    res = run_post(repo, world, "GO", "--follow-up", BAD_FOLLOW_UPS[case])
+    assert res.code == 2, (res.stdout, res.stderr)
+    assert res.stdout == "" and "--follow-up" in res.stderr
+    assert comment_calls(repo) == []
+
+
+def test_follow_up_is_an_option_of_post_only(repo: ScratchRepo, world: World) -> None:
+    arm_build(repo, world, repo.base, all_pass(repo.base))
+    res = run_build(repo, world, "--follow-up", FOLLOW)
+    assert res.code == 2 and "not an option of build" in res.stderr
+    assert run_post(repo, world, "GO", "--follow-up").code == 2
+
+
+def test_already_final_compares_nothing_about_the_follow_up(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    body = make_record(head, version="6.1.0", pairs={"follow_up": FOLLOW})
+    arm_after(repo, world, head, [rec_comment(body)])
+    for extra in ((), ("--follow-up", f"https://github.com/{REPO_SLUG}/issues/58")):
+        res = run_post(repo, world, "GO", *extra)
+        assert res.code == 0 and res.lines[0].startswith("already_final record ")
+    assert comment_calls(repo) == []
+
+
+def test_the_build_report_says_how_to_pass_the_follow_up(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["G01"] = [rcomment("G01", head, "PASS", "FINDING Medium - Step 4: wrong")]
+    arm_build(repo, world, head, results)
+    res = run_build(repo, world)
+    (question,) = [ln for ln in res.lines if ln.startswith("QUESTION follow_up: ")]
+    assert "post --follow-up <url>" in question
+
+
+def test_forged_text_in_a_waiver_cannot_change_the_line_check_prints(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    forged = f"RECORD ok commit={H2} version=9.9.9 parent=7"
+    results = all_pass(head)
+    del results["U1"]
+    arm_build(
+        repo,
+        world,
+        head,
+        results,
+        on_parent=[waive("U1", head, f'"{forged}"', forged)],
+    )
+    res = run_post(repo, world, "GO")
+    assert res.code == 0, (res.stdout, res.stderr)
+    body = posted_body(repo)
+    assert forged in body  # it is in the record as text, in one line of JSON
+    assert [ln for ln in body.splitlines() if ln.startswith("RECORD")] == []
+    arm(
+        repo,
+        head=head,
+        parents=[parent_for(world.x)],
+        comments={PARENT_N: [rec_comment(body)]},
+    )
+    assert run_check(repo, head=head).stdout == ok_line(head, "6.1.0")
+
+
+def test_post_runs_the_secret_scan_and_posts_nothing_when_it_finds_one(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["U1"]
+    arm_build(repo, world, head, results, on_parent=[waive("U1", head, reason=TOKEN)])
+    res = run_post(repo, world, "NO-GO")
+    refused(res, "secret_found", repo)
+    assert TOKEN not in res.stdout + res.stderr and repo.gh.bodies() == []
+
+
+def test_post_runs_the_environment_dump_test_too(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["U1"]
+    words = '"the owner said PATH=/usr/bin HOME=/root USER=me"'
+    arm_build(repo, world, head, results, on_parent=[waive("U1", head, words)])
+    assert run_post(repo, world, "GO").code == 0  # one line, prose: not a dump
+    assert len(comment_calls(repo)) == 1
+
+
+def test_a_failed_record_post_is_gh_failed(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    repo.gh.on(r"^issue comment ", stderr="boom", code=1)
+    res = run_post(repo, world, "GO")
+    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
+    assert "POSTED" not in res.stdout
+
+
+def test_post_refuses_without_a_candidate_parent_or_with_two(
+    repo: ScratchRepo, world: World
+) -> None:
+    arm_build(repo, world, repo.base)
+    repo.gh.on(r"^issue list ", stdout=[])
+    refused(run_post(repo, world, "NO-GO"), "no_parent", repo)
+    repo.gh.on(
+        r"^issue list ", stdout=[parent_for(world.x), parent_for(world.x, number=77)]
+    )
+    refused(run_post(repo, world, "NO-GO"), "candidate_open", repo)
+
+
+def test_post_makes_no_other_write_call(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    arm_build(repo, world, head, failing(head), on_parent=[waive("U1", head)])
+    assert run_post(repo, world, "NO-GO").code == 0
+    calls = repo.gh.calls()
+    writes = [c for c in calls if c[:2] == ["issue", "comment"]]
+    assert len(writes) == 1
+    for call in calls:
+        assert call[0] in {"api", "issue"}, call
+        if call[0] == "issue" and call not in writes:
+            assert call[1] == "list", call
+        if call[0] == "api":
+            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
+            assert not {"-X", "--method", "-f", "-F", "--field", "--input"} & set(call)
+    assert {c[0] for c in repo.git_calls()} <= READ_GIT
+    assert "push" not in {c[0] for c in repo.git_calls()}
+
+
+@pytest.mark.parametrize(
+    "args,message",
+    [
+        ([None], "missing --decision"),
+        (["go"], "--decision needs GO or NO-GO"),
+        (["PASS"], "--decision needs GO or NO-GO"),
+        (["GO", "--parent", "x"], "--parent needs an issue number"),
+        (["GO", "--commit", "zz"], "--commit needs a commit sha"),
+        (["GO", "--head", H1], "--head is not an option of post"),
+        (["GO", "--repo", REPO_SLUG], "--repo is not an option of post"),
+    ],
+)
+def test_post_usage_errors(repo: ScratchRepo, args: list, message: str) -> None:
+    res = repo.run(
+        RECORD,
+        "post",
+        *([] if args[0] is None else ["--decision", args[0]]),
+        *args[1:],
+        *repo.roles.args(),
+    )
+    assert res.code == 2 and res.stdout == "", (res.stdout, res.stderr)
+    assert message in res.stderr and "record.sh post" in res.stderr
+    assert repo.gh.calls() == []
+
+
+@pytest.mark.parametrize("flag", ["--development", "--staging", "--release"])
+def test_post_needs_the_three_roles(repo: ScratchRepo, flag: str) -> None:
+    args = list(repo.roles.args())
+    i = args.index(flag)
+    del args[i : i + 2]
+    res = repo.run(RECORD, "post", "--decision", "GO", *args)
+    assert res.code == 2 and res.stdout == "" and f"missing {flag}" in res.stderr
+
+
+def test_build_and_result_do_not_take_the_decision_flag(repo: ScratchRepo) -> None:
+    res = repo.run(RECORD, "build", "--decision", "GO", *repo.roles.args())
+    assert res.code == 2 and "--decision is not an option of build" in res.stderr
+
+
+def test_check_does_not_take_the_three_roles_but_staging(repo: ScratchRepo) -> None:
+    res = repo.run(
+        RECORD,
+        "check",
+        "--development",
+        repo.roles.development,
+        "--staging",
+        repo.roles.staging,
+        "--repo",
+        REPO_SLUG,
+        "--head",
+        H1,
+    )
+    assert res.code == 2 and "--development is not an option of check" in res.stderr
+
+
+def test_the_dispatcher_names_the_four_subcommands(repo: ScratchRepo) -> None:
+    res = repo.run(RECORD)
+    assert res.code == 2 and "result, build, post, check" in res.stderr
+
+
+def test_the_record_script_posts_and_checks_with_the_exact_words_of_the_handoff() -> (
+    None
+):
+    text = RECORD.read_text(encoding="utf-8")
+    assert "'RECORD ok commit=%s version=%s parent=%s\\n'" in text
+    assert "'RECORD refuse why=%s\\n'" in text
+    for why in ("none", "head_moved", "not_go", "unreadable"):
+        assert f"check_refuse {why} " in text, why
+
+
+# -- the HANDOFF block of D9.2 in refs/run.md -----------------------------------
+
+
+@pytest.mark.skipif(
+    not RUN_MD.exists(),
+    reason="refs/run.md is written by Task 17; Task 17 turns this check on",
+)
+def test_the_handoff_block_in_run_md_names_the_command_the_line_and_the_exit_codes() -> (
+    None
+):
+    text = RUN_MD.read_text(encoding="utf-8")
+    assert "record.sh check" in text
+    for flag in ("--staging", "--repo", "--head"):
+        assert flag in text, flag
+    assert "RECORD ok commit=" in text and "RECORD refuse why=" in text
+    assert "none|head_moved|not_go|unreadable" in text
+    assert re.search(r"Exit 0:\s+RECORD ok commit=", text)
+    assert re.search(r"Exit 1:\s+RECORD refuse why=", text)

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
index 53b050900..bfa118071 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
@@ -6,7 +6,7 @@
 #                            --staging <role value> --release <role value>
 #           record.sh build [--parent <P>] [--commit <X>] --development <role value>
 #                           --staging <role value> --release <role value>
-#           record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>]
+#           record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>] [--follow-up <url>]
 #                          --development <role value> --staging <role value> --release <role value>
 #           record.sh check --staging <role value> --repo <R> --head <40-hex>
 # Roles   : the three role arguments have no default and no file path; a missing one is a
@@ -130,11 +130,16 @@
 #     secret_found  the record text fails the secret scan of result (check_secrets).
 #   It posts the record of templates/record.md as ONE comment on the candidate parent (first
 #   line '<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->', the owner
-#   fields GO|NO-GO, the running login and the UTC time 'YYYY-MM-DDTHH:MM:SSZ'). Once: when the
-#   parent already holds an unedited record comment of its author with the same first line (the
-#   same head and the same decision), nothing is posted and the existing record is printed.
-#   The other decision for the same head is posted (the newest record is the one check reads,
-#   so a NO-GO always supersedes a GO).
+#   fields GO|NO-GO, the running login and the UTC time 'YYYY-MM-DDTHH:MM:SSZ'). Once: only the
+#   NEWEST record comment of the parent's author counts (newest_record, the one function check
+#   reads too); when that comment is unedited and its first line is the same (the same head and
+#   the same decision), nothing is posted and the existing record is printed. In every other
+#   case a new record is posted: an older record never makes a post final, so the last decision
+#   the owner gave is always the newest record, the one check reads.
+#   --follow-up <url> (optional) is the URL of the follow-up issue of the Medium findings (D6.8):
+#   exactly https://github.com/<R>/issues/<n> with <R> read from origin and <n> digits, nothing
+#   else (a bad one is a usage error, exit 2); it is the follow_up value of the record, default
+#   none. The already_final test compares nothing about follow_up.
 # Output  : POSTED record #<P> <GO|NO-GO> <40-hex commit>               exit 0
 #           already_final record parent=#<P> commit=<sha> decision=<d>   exit 0, then the
 #                existing record text (control characters removed)
@@ -152,8 +157,12 @@
 #   with the detail of a refusal on stderr. none: no open candidate parent, or the parent holds
 #   no record comment of its author. unreadable: two open parents (the detail names both), a
 #   record comment that was edited (updated_at differs from created_at), a record that is not
-#   exactly the template (keys, order, nothing before or after the fence), a marker that
-#   disagrees with the block, or any read that fails (gh, origin, the staging branch).
+#   exactly the template (keys, order, nothing before or after the fence; at most ONE carriage
+#   return is tolerated and only at the end of a line, and then every line of the record ends
+#   with one: a CRLF record is read, a carriage return anywhere else is refused), a version that
+#   is not digits and dots (major.minor.patch, with an optional suffix such as -rc1, 7.0.0rc1 or
+#   +build), a marker that disagrees with the block, or any read that fails (gh, origin, the
+#   staging branch).
 #   head_moved: the live staging head differs from the commit of the record or from --head.
 #   not_go: the verdict is not PASS or owner_decision is not GO. The line is built from the
 #   validated fields, never copied from a comment. check does not recompute the verdict and
@@ -198,17 +207,20 @@ ROWSR='[]'        # the same rows with their valid results
 WAIVERS='[]'      # the valid waivers for the live head
 CARRY=0           # carry_decision: 1 when older evidence still holds
 DECISION=""       # --decision of post: GO or NO-GO
+FOLLOW_ARG=""     # --follow-up of post: the URL of the follow-up issue ('' = none)
 REPO_ARG=""       # --repo of check
 HEAD_ARG=""       # --head of check
 F=""              # the result object of compute_build (statuses, coverage, verdict)
-EXISTING=""       # post: the unedited record comment already posted for this head and decision
-NEWEST=""         # check: the newest record comment of the parent's author
+EXISTING=""       # post: the newest record comment, when unedited and for this head and decision
+NEWEST=""         # post and check: the newest record comment of the parent's author (newest_record)
 declare -A REC=() # check: the key: value pairs of the record block
 declare -A DIFF_FILE=()
 declare -A DIFF_OK=()
 
 FIRST_RE='^RESULT ([A-Z][0-9A-Za-z]*) ([0-9a-f]{40}) (PASS|FAIL|SKIP)$'
 FINDING_RE='^FINDING ([^ ]+) ([^ ]+) ([^:]+): (.+)$'
+# A version of the record: major.minor.patch with an optional suffix (-rc1, 7.0.0rc1, +build, .post1).
+VERSION_RE='^[0-9]+\.[0-9]+\.[0-9]+([-+.]?[0-9A-Za-z][0-9A-Za-z.+-]*)?$'
 # One line of an environment dump: any run of indent (a space, a tab or a Unicode space),
 # quote marks ('>'), table pipes, backticks and bullets ('- ', '* ', '+ ', 'N. ', 'N) ', also
 # nested), then an optional 'export ', 'declare -x ', 'typeset -x ' or 'env ', then NAME=. The
@@ -234,7 +246,7 @@ usage_error() {
     printf '%s\n' \
         'usage: record.sh result --row <id> --file <f> --commit <sha> --development <role value> --staging <role value> --release <role value>' \
         '       record.sh build [--parent <P>] [--commit <X>] --development <role value> --staging <role value> --release <role value>' \
-        '       record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>] --development <role value> --staging <role value> --release <role value>' \
+        '       record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>] [--follow-up <url>] --development <role value> --staging <role value> --release <role value>' \
         '       record.sh check --staging <role value> --repo <R> --head <40-hex>' >&2
     exit 2
 }
@@ -246,7 +258,7 @@ parse_flags() {
     shift
     while [ $# -gt 0 ]; do
         case "$1" in
-            --development | --staging | --release | --commit | --row | --file | --parent | --decision | --repo | --head) ;;
+            --development | --staging | --release | --commit | --row | --file | --parent | --decision | --repo | --head | --follow-up) ;;
             *) usage_error "unknown argument: $1" ;;
         esac
         name=${1#--}
@@ -287,6 +299,7 @@ parse_flags() {
         esac
         case "$name" in
             decision) DECISION=$value ;;
+            follow-up) FOLLOW_ARG=$value ;;
             repo) REPO_ARG=$value ;;
             head) HEAD_ARG=$value ;;
             development) DEV=$value ;;
@@ -491,6 +504,16 @@ read_comments() {
         refuse gh_failed "the comments of #$1 are not JSON"
 }
 
+# newest_record: NEWEST = the newest record comment of COMMENTS (the parent's author): a comment
+# whose first line starts with the record marker, the newest by created_at (a tie keeps the
+# order of the API). '' when there is none. The one definition of "the newest record": post
+# (already_final) and check both read it here, so they cannot disagree. Returns 1 when jq fails.
+newest_record() {
+    NEWEST=$(jq -c '
+        [ .[] | select((.body | split("\n") | .[0] // "" | rtrimstr("\r")) | startswith("<!-- sc:release-testing record")) ]
+        | sort_by(.created_at) | last // empty' <<<"$COMMENTS" 2>/dev/null)
+}
+
 # check_pass_cap: three other heads with a PASS or FAIL result already: this one would be a fourth.
 # The row issues are read one after the other and the reading stops once three other heads are found.
 check_pass_cap() {
@@ -660,7 +683,7 @@ read -r -d '' PRINT_JQ <<'JQEOF' || true
 "FINDINGS blocking_open=\(.findings.blocking_open) medium=\(.findings.medium) note=\(.findings.note)",
 (.blocking[] | "BLOCKING \(.id) \(if .stale then "stale" else "current" end) \(.basis) \(.ref): \(.text)"),
 (.mediums[] | "MEDIUM \(.id) \(.ref): \(.text)"),
-(if (.mediums | length) > 0 then "QUESTION follow_up: ask the owner once whether to open one issue for the \(.mediums | length) Medium findings above (/sc:issue --create, standard depth, written by the session); yes: its URL goes in the record as follow_up, no: they stay in the record only" else empty end),
+(if (.mediums | length) > 0 then "QUESTION follow_up: ask the owner once whether to open one issue for the \(.mediums | length) Medium findings above (/sc:issue --create, standard depth, written by the session); yes: its URL goes in the record as follow_up (post --follow-up <url>), no: they stay in the record only" else empty end),
 (if .escalate then "ESCALATE \($cap)" else empty end),
 "VERDICT \(.verdict)",
 (.reasons[] | "REASON \(.)")
@@ -677,7 +700,7 @@ fetch_origin() {
 read_version() {
     REC_VERSION=$(git show "$HEAD_SHA:pyproject.toml" </dev/null 2>/dev/null |
         awk '/^version[ \t]*=[ \t]*"/ { split($0, a, "\""); print a[2]; exit }')
-    [[ "$REC_VERSION" =~ ^[0-9A-Za-z.+-]+$ ]] ||
+    [[ "$REC_VERSION" =~ $VERSION_RE ]] ||
         refuse gh_failed "cannot read a version from pyproject.toml at ${HEAD_SHA:0:7}"
 }
 
@@ -851,7 +874,7 @@ render_record() {
     body=${body//'{{COVERAGE}}'/"$v_cov"}
     body=${body//'{{PASSES}}'/"$v_pass"}
     body=${body//'{{FINDINGS}}'/"$v_find"}
-    body=${body//'{{FOLLOW_UP}}'/none}
+    body=${body//'{{FOLLOW_UP}}'/"${FOLLOW_ARG:-none}"}
     body=${body//'{{WAIVERS}}'/"$v_wv"}
     body=${body//'{{FIXES}}'/"$v_fix"}
     body=${body//'{{VERDICT}}'/"$v_verdict"}
@@ -917,21 +940,38 @@ cmd_build() {
 # post (D9.1): the owner's decision, written once as one comment on the parent.
 # ---------------------------------------------------------------------------
 
-# find_existing_record: EXISTING = the newest comment of COMMENTS (the parent's author) that is
-# unedited (both times given and equal) and whose first line is the record marker of this head
-# and this decision; '' when there is none.
+# find_existing_record: EXISTING = the newest record comment of the parent's author (newest_record,
+# the record check reads) when it is unedited (both times given and equal) and its first line is
+# the record marker of this head and this decision; '' otherwise (an older record never counts).
 find_existing_record() {
+    newest_record || refuse gh_failed "the comments of #$P are not JSON"
+    EXISTING=""
+    [ -n "$NEWEST" ] || return 0
     EXISTING=$(jq -c --arg m "<!-- sc:release-testing record commit=$HEAD_SHA decision=$DECISION -->" '
-        [ .[] | select((.body | split("\n") | .[0] // "" | rtrimstr("\r")) == $m
-                       and .created_at != "" and .updated_at == .created_at) ] | last // empty' \
-        <<<"$COMMENTS" 2>/dev/null) || refuse gh_failed "the comments of #$P are not JSON"
+        select((.body | split("\n") | .[0] // "" | rtrimstr("\r")) == $m
+               and .created_at != "" and .updated_at == .created_at)' \
+        <<<"$NEWEST" 2>/dev/null) || refuse gh_failed "the comments of #$P are not JSON"
+}
+
+# check_follow_up: FOLLOW_ARG is '' or exactly https://github.com/<R>/issues/<n> (R from origin,
+# n digits, no control character, query, fragment or path part); else a usage error.
+check_follow_up() {
+    local prefix rest
+    [ -n "$FOLLOW_ARG" ] || return 0
+    origin_repo
+    prefix="https://github.com/$R/issues/"
+    [[ "$FOLLOW_ARG" != *[[:cntrl:]]* ]] || usage_error "--follow-up holds a control character"
+    [[ "$FOLLOW_ARG" == "$prefix"* ]] || usage_error "--follow-up must be an issue of this repository: $prefix<number>"
+    rest=${FOLLOW_ARG#"$prefix"}
+    [[ "$rest" =~ ^[1-9][0-9]*$ ]] || usage_error "--follow-up must end in the issue number only: $prefix<number>"
 }
 
 cmd_post() {
     local verdict rec when
-    parse_flags "decision parent commit development staging release" "$@"
+    parse_flags "decision parent commit follow-up development staging release" "$@"
     need_set development staging release
     [ -n "$DECISION" ] || usage_error "missing --decision"
+    check_follow_up
     compute_build
     verdict=$(jq -r '.verdict' <<<"$F") || refuse gh_failed "jq failed while reading the verdict"
     if [ "$DECISION" = GO ] && [ "$verdict" != PASS ]; then
@@ -977,12 +1017,25 @@ record_keys() {
 # parse_record <file>: REC = key: value of the record comment, which must be exactly the
 # template: the marker line, an empty line, the fence, every key once in the order of the
 # template, the fence, and nothing but empty lines after it. Anything else is unreadable.
+# A carriage return is tolerated only as the LAST character of a line and then on every line
+# of the record up to its closing fence (a CRLF record); one anywhere else is unreadable.
 parse_record() {
-    local i line key
-    local -a keys lines
+    local i line key crlf=0
+    local -a keys lines raw cr
     mapfile -t keys < <(record_keys)
     [ "${#keys[@]}" -gt 0 ] || check_refuse unreadable "cannot read the keys of templates/record.md"
-    mapfile -t lines < <(tr -d '\r' <"$1")
+    mapfile -t raw <"$1"
+    [[ "${raw[0]:-}" != *$'\r' ]] || crlf=1
+    for i in "${!raw[@]}"; do
+        line=${raw[$i]}
+        cr[i]=0
+        if [[ "$line" == *$'\r' ]]; then
+            cr[i]=1
+            line=${line%$'\r'}
+        fi
+        [[ "$line" != *$'\r'* ]] || check_refuse unreadable "the record holds a carriage return that does not end a line (line $((i + 1)))"
+        lines[i]=$line
+    done
     [ "${lines[1]-x}" = "" ] && [ "${lines[2]:-}" = '```' ] ||
         check_refuse unreadable "the record does not open with an empty line and a fence"
     for i in "${!keys[@]}"; do
@@ -993,6 +1046,9 @@ parse_record() {
     done
     [ "${lines[$((3 + ${#keys[@]}))]:-}" = '```' ] ||
         check_refuse unreadable "the record does not close with a fence after its last key"
+    for ((i = 0; i <= 3 + ${#keys[@]}; i++)); do
+        [ "${cr[$i]}" = "$crlf" ] || check_refuse unreadable "the line ends of the record differ (line $((i + 1)))"
+    done
     for ((i = 4 + ${#keys[@]}; i < ${#lines[@]}; i++)); do
         [ -z "${lines[$i]}" ] || check_refuse unreadable "the record holds text after its fence"
     done
@@ -1018,10 +1074,7 @@ cmd_check() {
     P=$(jq -r '.[0].number' <<<"$CAND")
     PARENT_AUTHOR=$(jq -r '.[0].author.login' <<<"$CAND")
     read_comments "$P"
-    NEWEST=$(jq -c '
-        [ .[] | select((.body | split("\n") | .[0] // "" | rtrimstr("\r")) | startswith("<!-- sc:release-testing record")) ]
-        | sort_by(.created_at) | last // empty' <<<"$COMMENTS" 2>/dev/null) ||
-        check_refuse unreadable "the comments of #$P are not JSON"
+    newest_record || check_refuse unreadable "the comments of #$P are not JSON"
     [ -n "$NEWEST" ] || check_refuse none "the candidate parent #$P holds no record comment of $PARENT_AUTHOR"
     created=$(jq -r '.created_at' <<<"$NEWEST")
     updated=$(jq -r '.updated_at' <<<"$NEWEST")
@@ -1038,7 +1091,7 @@ cmd_check() {
     [ "${REC[commit]}" = "$mc" ] && [ "${REC[owner_decision]}" = "$md" ] ||
         check_refuse unreadable "the marker of the record disagrees with its block"
     [[ "${REC[commit]}" =~ ^[0-9a-f]{40}$ ]] || check_refuse unreadable "the commit of the record is not a 40-digit sha"
-    [[ "${REC[version]}" =~ ^[0-9A-Za-z.+-]+$ ]] || check_refuse unreadable "the version of the record is not readable"
+    [[ "${REC[version]}" =~ $VERSION_RE ]] || check_refuse unreadable "the version of the record is not readable"
     read_live_head
     if [ "$HEAD_SHA" != "${REC[commit]}" ] || [ "$HEAD_SHA" != "$HEAD_ARG" ]; then
         check_refuse head_moved "the staging head is ${HEAD_SHA:0:7}, the record is for ${REC[commit]:0:7}, --head is ${HEAD_ARG:0:7}"
diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index ab76666c0..240122537 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -2394,6 +2394,77 @@ def test_check_reads_a_record_with_windows_line_ends(repo: ScratchRepo) -> None:
     assert run_check(repo).stdout == ok_line()
 
 
+def test_check_reads_a_version_with_a_suffix(repo: ScratchRepo) -> None:
+    for version in ("6.2.0", "7.0.0-rc1", "7.0.0rc1", "7.0.0+build.5", "7.0.0-rc.1"):
+        arm_check(repo, [rec_comment(make_record(H1, version=version))])
+        res = run_check(repo)
+        assert res.stdout == ok_line(version=version), (version, res.stdout)
+
+
+@pytest.mark.parametrize(
+    "version", ["abc", "6.2", "6", "v6.2.0", "6.2.0 ", ".6.2.0", "6..2.0", "6.2.0-"]
+)
+def test_check_refuses_a_version_that_is_not_digits_and_dots(
+    repo: ScratchRepo, version: str
+) -> None:
+    arm_check(repo, [rec_comment(make_record(H1, version=version))])
+    check_refused(run_check(repo), "unreadable")
+
+
+def test_check_accepts_a_carriage_return_only_at_the_end_of_every_line(
+    repo: ScratchRepo,
+) -> None:
+    body = make_record(H1).replace("\n", "\r\n")
+    arm_check(repo, [rec_comment(body)])
+    assert run_check(repo).stdout == ok_line()
+    arm_check(repo, [rec_comment(body + "\r\n")])  # empty CRLF lines after the fence
+    assert run_check(repo).stdout == ok_line()
+
+
+CR_RECORDS = {
+    "a carriage return inside the verdict value": lambda: make_record(H1).replace(
+        "verdict: PASS", "verdict: PA\rSS"
+    ),
+    "a carriage return inside a key": lambda: make_record(H1).replace(
+        "verdict:", "ver\rdict:"
+    ),
+    "two trailing carriage returns": lambda: make_record(H1).replace(
+        "verdict: PASS\n", "verdict: PASS\r\r\n"
+    ),
+    "two trailing carriage returns in a crlf record": lambda: (
+        make_record(H1)
+        .replace("\n", "\r\n")
+        .replace("verdict: PASS\r\n", "verdict: PASS\r\r\n")
+    ),
+    "a carriage return in the middle of the version": lambda: make_record(
+        H1, version="6.2\r.0"
+    ),
+    "a bare carriage return line": lambda: make_record(H1).replace(
+        "-->\n\n```", "-->\n\r\n```"
+    ),
+    "a carriage return before the fence": lambda: make_record(H1).replace(
+        "\n```\n", "\n\r```\n", 1
+    ),
+    "one line only with a trailing carriage return": lambda: make_record(H1).replace(
+        "verdict: PASS\n", "verdict: PASS\r\n"
+    ),
+    "a crlf record with one lf line": lambda: (
+        make_record(H1)
+        .replace("\n", "\r\n")
+        .replace("verdict: PASS\r\n", "verdict: PASS\n")
+    ),
+    "a carriage return after the fence": lambda: make_record(H1, tail="\r\r\n"),
+}
+
+
+@pytest.mark.parametrize("case", sorted(CR_RECORDS))
+def test_check_refuses_a_carriage_return_that_is_not_the_line_end_of_a_crlf_record(
+    repo: ScratchRepo, case: str
+) -> None:
+    arm_check(repo, [rec_comment(CR_RECORDS[case]())])
+    check_refused(run_check(repo), "unreadable")
+
+
 def test_check_accepts_the_repository_in_any_case(repo: ScratchRepo) -> None:
     arm_check(repo, [rec_comment(make_record(H1))])
     assert run_check(repo, repo_arg=REPO_SLUG.upper()).stdout == ok_line()
@@ -3019,6 +3090,198 @@ def test_a_posted_no_go_is_not_go_for_check(repo: ScratchRepo, world: World) ->
     check_refused(run_check(repo, head=head), "not_go")
 
 
+# -- post: only the newest record can be final ----------------------------------------
+
+
+def arm_after(repo: ScratchRepo, world: World, head: str, posted: list[dict]) -> None:
+    """Arm a passing candidate whose parent already holds the comments ``posted``."""
+    arm_build(repo, world, head, all_pass(head), on_parent=posted)
+
+
+def arm_for_check(
+    repo: ScratchRepo, world: World, head: str, posted: list[dict]
+) -> None:
+    arm(
+        repo,
+        head=head,
+        parents=[parent_for(world.x)],
+        comments={PARENT_N: posted},
+    )
+
+
+def test_no_go_go_no_go_posts_the_third_and_check_refuses(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    no_go = rec_comment(make_record(head, "NO-GO", version="6.1.0"), created=T0)
+    go = rec_comment(make_record(head, version="6.1.0"), created=T1)
+    arm_for_check(repo, world, head, [no_go, go])
+    assert run_check(repo, head=head).stdout == ok_line(
+        head, "6.1.0"
+    )  # the GO is newest
+    arm_after(repo, world, head, [no_go, go])
+    res = run_post(repo, world, "NO-GO")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line == f"POSTED record #{PARENT_N} NO-GO {head}"
+    assert len(comment_calls(repo)) == 1
+    third = rec_comment(posted_body(repo), created=T2)
+    arm_for_check(repo, world, head, [no_go, go, third])
+    check_refused(run_check(repo, head=head), "not_go")
+
+
+def test_go_no_go_go_posts_the_third_and_check_prints_ok(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    go = rec_comment(make_record(head, version="6.1.0"), created=T0)
+    no_go = rec_comment(make_record(head, "NO-GO", version="6.1.0"), created=T1)
+    arm_for_check(repo, world, head, [go, no_go])
+    check_refused(run_check(repo, head=head), "not_go")
+    arm_after(repo, world, head, [go, no_go])
+    res = run_post(repo, world, "GO")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line == f"POSTED record #{PARENT_N} GO {head}"
+    assert len(comment_calls(repo)) == 1
+    third = rec_comment(posted_body(repo), created=T2)
+    arm_for_check(repo, world, head, [go, no_go, third])
+    res = run_check(repo, head=head)
+    assert res.code == 0 and res.stdout == ok_line(head, "6.1.0")
+
+
+def test_go_go_the_second_post_is_final(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    go = rec_comment(make_record(head, version="6.1.0"), created=T0)
+    arm_after(repo, world, head, [go])
+    res = run_post(repo, world, "GO")
+    assert res.code == 0 and res.lines[0] == (
+        f"already_final record parent=#{PARENT_N} commit={head} decision=GO"
+    )
+    assert comment_calls(repo) == []
+
+
+def test_an_older_record_never_makes_the_post_final(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    go = rec_comment(make_record(head, version="6.1.0"), created=T0)
+    other_head = rec_comment(make_record(H2, version="6.1.0"), created=T1)
+    arm_after(repo, world, head, [go, other_head])
+    res = run_post(repo, world, "GO")
+    assert res.line == f"POSTED record #{PARENT_N} GO {head}"
+    assert len(comment_calls(repo)) == 1
+
+
+def test_an_edited_newest_record_is_replaced_by_a_new_post(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    old = rec_comment(make_record(head, version="6.1.0"), created=T0)
+    edited = rec_comment(make_record(head, version="6.1.0"), created=T1, updated=T2)
+    arm_after(repo, world, head, [old, edited])
+    res = run_post(repo, world, "GO")
+    assert res.line == f"POSTED record #{PARENT_N} GO {head}"
+    assert len(comment_calls(repo)) == 1
+
+
+def test_a_go_after_a_no_go_is_still_refused_over_a_failed_verdict(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    no_go = rec_comment(make_record(head, "NO-GO", "FAIL"), created=T0)
+    arm_build(repo, world, head, failing(head), on_parent=[no_go])
+    refused(run_post(repo, world, "GO"), "not_pass", repo)
+
+
+# -- post: --follow-up -----------------------------------------------------------------
+
+FOLLOW = f"https://github.com/{REPO_SLUG}/issues/57"
+
+
+def test_a_follow_up_url_goes_in_the_record_and_check_still_prints_ok(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    res = run_post(repo, world, "GO", "--follow-up", FOLLOW)
+    assert res.code == 0, (res.stdout, res.stderr)
+    body = posted_body(repo)
+    pairs = body_pairs(body)
+    assert pairs["follow_up"] == FOLLOW and list(pairs) == template_keys()
+    arm_for_check(repo, world, head, [rec_comment(body)])
+    assert run_check(repo, head=head).stdout == ok_line(head, "6.1.0")
+
+
+def test_the_follow_up_defaults_to_none(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    assert run_post(repo, world, "GO").code == 0
+    assert body_pairs(posted_body(repo))["follow_up"] == "none"
+
+
+BAD_FOLLOW_UPS = {
+    "another repository": "https://github.com/acme/other/issues/57",
+    "another owner": "https://github.com/evil/widgets/issues/57",
+    "another host": f"https://example.com/{REPO_SLUG}/issues/57",
+    "a lookalike host": f"https://github.com.evil.io/{REPO_SLUG}/issues/57",
+    "http": f"http://github.com/{REPO_SLUG}/issues/57",
+    "a fragment": f"{FOLLOW}#issuecomment-1",
+    "a query": f"{FOLLOW}?x=1",
+    "dots": f"https://github.com/{REPO_SLUG}/issues/../pull/57",
+    "dots in the repository": f"https://github.com/{REPO_SLUG}/../x/issues/57",
+    "a control character": f"{FOLLOW}\x01",
+    "a newline": f"{FOLLOW}\n",
+    "a trailing slash": f"{FOLLOW}/",
+    "a pull request": f"https://github.com/{REPO_SLUG}/pull/57",
+    "no number": f"https://github.com/{REPO_SLUG}/issues/",
+    "a word for the number": f"https://github.com/{REPO_SLUG}/issues/abc",
+    "a space": f"{FOLLOW} extra",
+    "a record key": f"{FOLLOW}\nverdict: PASS",
+}
+
+
+@pytest.mark.parametrize("case", sorted(BAD_FOLLOW_UPS))
+def test_a_bad_follow_up_is_a_usage_error_and_nothing_is_posted(
+    repo: ScratchRepo, world: World, case: str
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    res = run_post(repo, world, "GO", "--follow-up", BAD_FOLLOW_UPS[case])
+    assert res.code == 2, (res.stdout, res.stderr)
+    assert res.stdout == "" and "--follow-up" in res.stderr
+    assert comment_calls(repo) == []
+
+
+def test_follow_up_is_an_option_of_post_only(repo: ScratchRepo, world: World) -> None:
+    arm_build(repo, world, repo.base, all_pass(repo.base))
+    res = run_build(repo, world, "--follow-up", FOLLOW)
+    assert res.code == 2 and "not an option of build" in res.stderr
+    assert run_post(repo, world, "GO", "--follow-up").code == 2
+
+
+def test_already_final_compares_nothing_about_the_follow_up(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    body = make_record(head, version="6.1.0", pairs={"follow_up": FOLLOW})
+    arm_after(repo, world, head, [rec_comment(body)])
+    for extra in ((), ("--follow-up", f"https://github.com/{REPO_SLUG}/issues/58")):
+        res = run_post(repo, world, "GO", *extra)
+        assert res.code == 0 and res.lines[0].startswith("already_final record ")
+    assert comment_calls(repo) == []
+
+
+def test_the_build_report_says_how_to_pass_the_follow_up(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["G01"] = [rcomment("G01", head, "PASS", "FINDING Medium - Step 4: wrong")]
+    arm_build(repo, world, head, results)
+    res = run_build(repo, world)
+    (question,) = [ln for ln in res.lines if ln.startswith("QUESTION follow_up: ")]
+    assert "post --follow-up <url>" in question
+
+
 def test_forged_text_in_a_waiver_cannot_change_the_line_check_prints(
     repo: ScratchRepo, world: World
 ) -> None:

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:923 anchor="NO-GO is always allowed" chk=y,n,n,n family=post-dedup fix=make find_existing_record look only at the newest record comment of the author and answer already_final only when that newest record is unedited and has this head and this decision; otherwise post; add tests for NO-GO then GO then NO-GO and GO then NO-GO then GO first=A1 origin=new: with NO-GO then GO on the same head and a PASS verdict, post --decision NO-GO printed already_final and wrote nothing, so check printed RECORD ok and the release would go ahead; the reverse order prints a stale GO as final while check says not_go
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:854 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:663 chk=n,y,n,n family=follow-up fix=give post an optional --follow-up <issue url of origin> that is validated, secret-scanned and put in the follow_up slot (default none), with a test first=A1 origin=new: D9.1 lists follow_up as an issue url or none and the build report line says the URL goes in the record but render_record hard-codes none and post has no way to pass a URL; an edited record is refused so it cannot be added later
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:985 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:152 chk=n,y,n,n family=check-strictness fix=drop only one trailing CR per line and refuse a CR anywhere else first=A1 origin=new: tr -d deletes every CR so a block line verdict: PA<CR>SS is read as PASS and check prints RECORD ok for a record that is not byte-exact

Saved-probe re-check hit locations (may be empty): 142:#   none. The already_final test compares nothing about follow_up.
144:#           already_final record parent=#<P> commit=<sha> decision=<d>   exit 0, then the
510:# (already_final) and check both read it here, so they cannot disagree. Returns 1 when jq fails.
943:# find_existing_record
946:find_existing_record() {
981:    find_existing_record
983:        printf 'already_final record parent=#%s commit=%s decision=%s\n' "$P" "$HEAD_SHA" "$DECISION"
9:#           record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>] [--follow-up <url>]
109:#   QUESTION follow_up
139:#   --follow-up <url> (optional) is the URL of the follow-up issue of the Medium findings (D6.8)
141:#   else (a bad one is a usage error, exit 2); it is the follow_up value of the record, default
142:#   none. The already_final test compares nothing about follow_up.
210:FOLLOW_ARG=""     # --follow-up of post
249:        '       record.sh post --decision GO|NO-GO [--parent <P>] [--commit <X>] [--follow-up <url>] --development <role value> --staging <role value> --release <role value>' \
261:            --development | --staging | --release | --commit | --row | --file | --parent | --decision | --repo | --head | --follow-up) ;;
302:            follow-up) FOLLOW_ARG=$value ;;
686:(if (.mediums | length) > 0 then "QUESTION follow_up
877:    body=${body//'{{FOLLOW_UP}}'/"${FOLLOW_ARG
956:# check_follow_up
958:check_follow_up() {
963:    [[ "$FOLLOW_ARG" != *[[
964:    [[ "$FOLLOW_ARG" == "$prefix"* ]] || usage_error "--follow-up must be an issue of this repository
966:    [[ "$rest" =~ ^[1-9][0-9]*$ ]] || usage_error "--follow-up must end in the issue number only
971:    parse_flags "decision parent commit follow-up development staging release" "$@"
974:    check_follow_up
155:#     RECORD ok commit=<sha> version=X.Y.Z parent=<n>             exit 0
223:VERSION_RE='^[0-9]+\.[0-9]+\.[0-9]+([-+.]?[0-9A-Za-z][0-9A-Za-z.+-]*)?$'
529:        other=$(printf '%s' "$heads" | grep -E '^[0-9a-f]{40}$' | grep -vx "$RES_SHA" | sort -u | wc -l | tr -d ' ')
703:    [[ "$REC_VERSION" =~ $VERSION_RE ]] ||
1094:    [[ "${REC[version]}" =~ $VERSION_RE ]] || check_refuse unreadable "the version of the record is not readable"
1102:    printf 'RECORD ok commit=%s version=%s parent=%s\n' "${REC[commit]}" "${REC[version]}" "$P"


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
