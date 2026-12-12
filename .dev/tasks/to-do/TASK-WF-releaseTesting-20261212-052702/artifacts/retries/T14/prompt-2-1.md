b9c772ef287673c204e0934153594309c626613c
Review one task for spec compliance.

Task brief: ## Task 14: Add record.sh build

Depends on: Task 13, Task 4, Task 6

Covers D6.2, D6.4 to D6.8 and D9.1 (record body). Add `build` (with the three role arguments) to `scripts/record.sh` (reads, writes nothing): expand the catalogue like `rows`, match each row to its sub-issue by the row marker, read only comments whose author is the parent's author, take the newest result per row for the live head, compute statuses `PASS`, `WAIVED` (a `WAIVE <ids> <40-hex head> "<owner's own words, quoted>" <reason>` comment on a non-safety row without a Blocking Safety finding; a waiver naming a safety id prints `never_waived` and is ignored), `FAIL`, `MISSING` (never filed, no result, `SKIP`, or stale), the rerun rule by `paths` globs after a fix, the pass counter with the cap of 2 fix cycles, the coverage table per group (`selected`, `passed`, `failed`, `waived`, `missing`), findings counts, the Medium follow-ups (and the one question of D6.8 for the session to ask), and the binary verdict (PASS only with no FAIL and no MISSING), printing the record block of `templates/record.md` and exiting 0 for PASS, 10 for FAIL, 11 for ESCALATE.

Acceptance criteria:
- Tests cover the worked cases of D6.9: all pass, one failed row, a missing row, a never-filed row, a waiver of a safety row ignored with `never_waived`, a waiver without quoted words ignored, a waiver of a non-safety row accepted and printed, a stranger's comment ignored, a stale head, a second and a third pass, the escalate exit 11.
- A test shows `build` makes no write call in the fake `gh`.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: b9c772ef287673c204e0934153594309c626613c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
index efd2265a4..b5271db39 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
@@ -1,8 +1,11 @@
 #!/bin/bash
-# record.sh: the evidence of a release candidate: post one result comment on a row's issue.
+# record.sh: the evidence of a release candidate: post one result comment on a row's issue
+# (result), and read all the evidence into the record and the verdict (build).
 #
 # Usage   : record.sh result --row <id> --file <f> --commit <sha> --development <role value>
 #                            --staging <role value> --release <role value>
+#           record.sh build [--parent <P>] [--commit <X>] --development <role value>
+#                           --staging <role value> --release <role value>
 # Roles   : the three role arguments have no default and no file path; a missing one is a
 #           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
 #           file); this script never reads it and types no branch name. The remote is the
@@ -29,14 +32,18 @@
 #     secret_found  comment_scan.py --file <copy> (the issue skill's scan, run through
 #                   'uv run --no-project python') finds secret-like text, or this script's own
 #                   test finds an environment dump: three or more NAME=value lines of usual
-#                   variable names, or any ANTHROPIC_API_KEY= or GH_TOKEN= text. Only the
-#                   kind is printed, never the text.
+#                   variable names (also indented, tab-indented, quoted with '> ', bulleted
+#                   with '- ' or '* ', or written 'export NAME=...' or 'declare -x NAME=...'),
+#                   or any ANTHROPIC_API_KEY or GH_TOKEN followed by = or : (also a quoted
+#                   JSON key). Only the kind is printed, never the text.
 #     stale_head    the commit is not the live head of the staging branch (read with
 #                   gh api repos/<R>/git/ref/heads/<staging>).
 #     pass_cap      the commit is a fourth head: three other heads already hold a PASS or FAIL
 #                   result of the candidate (D6.6: a pass is one staging head with at least
-#                   one valid result, counted over every row issue of the parent, from the
-#                   comments of the parent's author only; a SKIP is no result).
+#                   one valid result, counted over the row issues of the parent, from the
+#                   comments of the parent's author only; a SKIP is no result). The row
+#                   issues are read one after the other and the reading stops as soon as
+#                   three other heads are found.
 #   Other tokens (not in the design's five): no_parent (no open candidate parent of the
 #     running login), candidate_open (two), no_row (the row has no issue under the parent),
 #     scan_failed (the scan cannot run), no_staging, git_old gh_failed no_origin (generic).
@@ -53,12 +60,67 @@
 #   first, then the project .claude/skills/sc-issue-protocol/scripts/ copy). It is read from
 #   the environment only and exists for the tests.
 #
+# BUILD (D6.2 to D6.8, D9.1): reads the evidence of the one open candidate parent of the
+#   running login and prints the record, the verdict and the lists the session shows to the
+#   owner. It writes NOTHING on GitHub (reads only; it fetches origin into this checkout).
+#   --parent <P> (optional) must be that parent; --commit <X> (optional) must be the start of
+#   the candidate commit X of its marker (the commit the step files are read at).
+#   The rows are the expansion of 'file-tests.sh rows' (the same function), plus owner extras
+#   (a sub-issue of the parent written by the same login whose body holds a row marker with an
+#   id the catalogue does not expand to; its Safety: line says whether it is a safety row,
+#   missing means yes; its paths count as '**'). A row is matched to its sub-issue by the row
+#   marker; only comments of the parent's author count (sub-issues and comments of anyone else
+#   are ignored). For each row, with H the live head of the staging branch:
+#     - the evidence is the newest valid PASS or FAIL result of the row for H (a SKIP is no
+#       result), else the newest valid PASS or FAIL result of any commit;
+#     - evidence for H: status PASS or FAIL. Older evidence: a PASS is kept (CURRENT) when its
+#       commit is an ancestor of H and no file changed since matches the row's paths (a row
+#       with paths '**' always runs again; a row with no paths keeps its PASS or FAIL for
+#       good); anything else is MISSING and RERUN. No issue, no result or only a SKIP: MISSING.
+#     - WAIVED: a non-safety row named in a 'WAIVE <ids> <40-hex H> "<words>" <reason>' first
+#       line of a comment of the parent's author on the parent, when the row is not PASS and
+#       its evidence holds no finding graded Blocking with the basis Safety. A safety row
+#       named in a waiver is never waived: 'never_waived <id>' is printed. A waiver for
+#       another head, without quoted words or without a reason is ignored.
+#   The verdict is PASS only when no row is FAIL and no row is MISSING. passes = the number of
+#   heads with a valid PASS or FAIL result. ESCALATE (instead of FAIL) when the verdict is FAIL,
+#   passes is 3 or more, and either H holds no result (a result on it would be a fourth head)
+#   or no row is still waiting for a rerun and a row is FAIL.
+# Output  : build prints, one stdout line each, in this order:
+#   BUILD parent=#<P> head=<sha> version=<v> passes=<n> of 3 fix_cycles=<n> of 2
+#   WARN fixes: ...                                  only when the promotion merge is not found
+#   ROW <id> <PASS|FAIL|WAIVED|MISSING> <CURRENT|RERUN> evidence=<sha7|-> issue=<#n|->
+#   never_waived <id>: ...                           zero or more
+#   not_waived <id>: ...                             a Blocking Safety finding is never waived
+#   WAIVER rows=<ids> head=<sha7> words="<text>" reason=<text>
+#   SCORECARD v1, then one line per group:
+#   COVERAGE <G01..G18|X> selected=<n> passed=<n> failed=<n> waived=<n> missing=<n>
+#   FINDINGS blocking_open=<n> medium=<n> note=<n>
+#   BLOCKING <id> <current|stale> <basis> <step ref>: <text>
+#   MEDIUM <id> <step ref>: <text>
+#   QUESTION follow_up: ...                          only when a Medium finding exists
+#   ESCALATE <the sentence of the output style rule> only when escalating
+#   VERDICT <PASS|FAIL>, then one REASON <text> per cause
+#   RECORD, then the filled record of templates/record.md (the owner fields say pending)
+#   Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE; REFUSE <token>: <reason> exit 1; usage 2.
+#   Text of comments and issues (findings, waiver words and reasons) is cleaned (the C0 and C1
+#   control characters, U+2028, U+2029, the bidi controls, the zero-width characters and U+FEFF
+#   removed, 200 characters, no backtick, no slot, no comment marker) before it is printed, so
+#   it can neither start a line of its own (for a reader that splits on any of them, as Python's
+#   splitlines does) nor change the record's keys. The login is checked against a name pattern
+#   and no title is printed.
+# Contract: build's gh calls are reads: 'gh api user', 'gh issue list', 'gh api
+#   repos/<R>/git/ref/heads/<staging>', 'gh api repos/<R>/issues/<P>/sub_issues --paginate' and
+#   'gh api repos/<R>/issues/<n>/comments --paginate'; its git calls are 'git fetch --no-tags
+#   origin' and reads. It reads no stdin.
+#
 # Reuse   : file-tests.sh is sourced (it runs its dispatcher only when executed): this script
 #           takes from it usage_error's convention, refuse, origin_repo, need_set, clip,
 #           make_work, catalogue_rows, find_candidates (the open candidate parent of the
-#           running login, author-filtered) and read_subs and found_number (the row marker
-#           lookup). usage_error and parse_flags are defined again below with this script's
-#           own flag list and usage text (a small duplicated block, as file-tests.sh did).
+#           running login, author-filtered), read_subs and found_number (the row marker
+#           lookup) and expand_rows (the row expansion that 'rows' files). usage_error and
+#           parse_flags are defined again below with this script's own flag list and usage
+#           text (a small duplicated block, as file-tests.sh did).
 
 set -u -o pipefail
 
@@ -81,12 +143,30 @@ HAS_LOWER=0     # a finding graded below Blocking
 SCAN=""
 HEAD_SHA=""
 ROW_N=""
+PARENT_AUTHOR=""  # the author of the candidate parent: the only login whose comments count
+COMMENTS='[]'     # the comments of the parent's author on one issue, as [{body}], oldest first
+REC_VERSION=""    # the version read from pyproject.toml at the live head
+FIXES='[]'        # the fix pull requests merged after the promotion merge: [{pr, merge_commit}]
+WARNS=""          # WARN lines of build, printed after its first line
+ROWSX='[]'        # the rows of build with their issue numbers
+ROWSR='[]'        # the same rows with their valid results
+WAIVERS='[]'      # the valid waivers for the live head
+CARRY=0           # carry_decision: 1 when older evidence still holds
+declare -A DIFF_FILE=()
+declare -A DIFF_OK=()
 
 FIRST_RE='^RESULT ([A-Z][0-9A-Za-z]*) ([0-9a-f]{40}) (PASS|FAIL|SKIP)$'
 FINDING_RE='^FINDING ([^ ]+) ([^ ]+) ([^:]+): (.+)$'
-# Usual names of an environment dump, and names that end like a credential.
-ENV_RE='^(export )?(PATH|HOME|USER|LOGNAME|SHELL|PWD|OLDPWD|LANG|LC_[A-Z_]+|TERM|HOSTNAME|EDITOR|VISUAL|TMPDIR|SHLVL|DISPLAY|XDG_[A-Z_]+|[A-Z][A-Z0-9_]*(_KEY|_TOKEN|_SECRET|_PASSWORD))='
-SECRET_RE='(ANTHROPIC_API_KEY|GH_TOKEN)='
+# One line of an environment dump: an optional indent, quote marks ('> '), bullet ('- ' or
+# '* ') and 'export ' or 'declare -x ' (the form of 'export -p'), then NAME=. The names are
+# the usual names of an environment dump and names that end like a credential.
+ENV_PREFIX='^[[:space:]]*(>[[:space:]]*)*([-*][[:space:]]+)?((export|declare[[:space:]]+-[A-Za-z]+)[[:space:]]+)?'
+ENV_NAMES='(PATH|HOME|USER|LOGNAME|SHELL|PWD|OLDPWD|LANG|LC_[A-Z_]+|TERM|HOSTNAME|EDITOR|VISUAL|TMPDIR|SHLVL|DISPLAY|XDG_[A-Z_]+|[A-Z][A-Z0-9_]*(_KEY|_TOKEN|_SECRET|_PASSWORD))='
+ENV_RE="${ENV_PREFIX}${ENV_NAMES}"
+# ANTHROPIC_API_KEY or GH_TOKEN followed by = or : (a YAML or JSON style line, a quoted key).
+SECRET_RE='(ANTHROPIC_API_KEY|GH_TOKEN)["'"'"']?[[:space:]]*[:=]'
+# The sentence of the review-loop cap of the output style rule, copied and not reworded.
+CAP_SENTENCE='A review loop (review, fix, re-review) runs at most 2 fix cycles (3 reviews), then escalate to the user with the open blocking findings; never run a fourth review and never pass open blocking findings.'
 
 # ---------------------------------------------------------------------------
 # Helpers (usage_error and parse_flags replace the ones of file-tests.sh)
@@ -95,17 +175,18 @@ SECRET_RE='(ANTHROPIC_API_KEY|GH_TOKEN)='
 usage_error() {
     printf 'record.sh: %s\n' "$1" >&2
     printf '%s\n' \
-        'usage: record.sh result --row <id> --file <f> --commit <sha> --development <role value> --staging <role value> --release <role value>' >&2
+        'usage: record.sh result --row <id> --file <f> --commit <sha> --development <role value> --staging <role value> --release <role value>' \
+        '       record.sh build [--parent <P>] [--commit <X>] --development <role value> --staging <role value> --release <role value>' >&2
     exit 2
 }
 
-# parse_flags <allowed names, space separated> <args...>: fills ROW_ARG FILE_ARG COMMIT DEV STG REL.
+# parse_flags <allowed names, space separated> <args...>: fills ROW_ARG FILE_ARG PARENT_ARG COMMIT DEV STG REL.
 parse_flags() {
     local allowed=" $1 " name value
     shift
     while [ $# -gt 0 ]; do
         case "$1" in
-            --development | --staging | --release | --commit | --row | --file) ;;
+            --development | --staging | --release | --commit | --row | --file | --parent) ;;
             *) usage_error "unknown argument: $1" ;;
         esac
         name=${1#--}
@@ -131,6 +212,9 @@ parse_flags() {
                 [[ "$value" != -* ]] || usage_error "--file needs a file path"
                 [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--file holds a control character"
                 ;;
+            parent)
+                [[ "$value" =~ ^[0-9]+$ ]] || usage_error "--parent needs an issue number"
+                ;;
         esac
         case "$name" in
             development) DEV=$value ;;
@@ -139,6 +223,7 @@ parse_flags() {
             commit) COMMIT=$value ;;
             row) ROW_ARG=$value ;;
             file) FILE_ARG=$value ;;
+            parent) PARENT_ARG=$value ;;
         esac
         shift 2
     done
@@ -264,17 +349,17 @@ check_secrets() {
         *) refuse scan_failed "comment_scan.py could not run (exit $rc); nothing was posted." ;;
     esac
     if grep -qE "$SECRET_RE" "$COMMENT"; then
-        refuse secret_found "the comment holds an ANTHROPIC_API_KEY= or GH_TOKEN= line: remove it and run again; nothing was posted."
+        refuse secret_found "the comment holds an ANTHROPIC_API_KEY or GH_TOKEN assignment (= or :): remove it and run again; nothing was posted."
     fi
     count=$(grep -cE "$ENV_RE" "$COMMENT") || count=0
     if [ "$count" -ge 3 ]; then
-        refuse secret_found "the comment looks like an environment dump ($count NAME=value lines of usual variable names): quote only the lines you need; nothing was posted."
+        refuse secret_found "the comment looks like an environment dump ($count NAME=value lines of usual variable names, also indented, quoted or bulleted): quote only the lines you need; nothing was posted."
     fi
     return 0
 }
 
-# check_live_head: the commit is the live head of the staging branch.
-check_live_head() {
+# read_live_head: HEAD_SHA = the live head of the staging branch (a refusal when it cannot be read).
+read_live_head() {
     local out
     out=$(gh api "repos/$R/git/ref/heads/$STG" -q .object.sha </dev/null 2>"$WORK/gh.err")
     if [ $? -ne 0 ]; then
@@ -287,39 +372,65 @@ check_live_head() {
     fi
     [[ "$out" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "gh api repos/$R/git/ref/heads/$STG printed no commit sha"
     HEAD_SHA=$out
+}
+
+# check_live_head: the commit is the live head of the staging branch.
+check_live_head() {
+    read_live_head
     [ "$HEAD_SHA" = "$RES_SHA" ] ||
         refuse stale_head "the result is for ${RES_SHA:0:7} but the staging branch ($STG) is now at ${HEAD_SHA:0:7}: run the row again on the live head; nothing was posted."
 }
 
-# find_row_issue: P = the one open candidate parent of the running login, ROW_N = the issue of the row.
-find_row_issue() {
+# find_parent: P = the one open candidate parent of the running login; PARENT_AUTHOR = its
+# author (the login whose comments count, D6.3).
+find_parent() {
     local count
     find_candidates
     count=$(jq 'length' <<<"$CAND")
     [ "$count" -ge 1 ] || refuse no_parent "there is no open candidate parent issue of $ME: file the tests first; nothing was posted."
     [ "$count" -eq 1 ] || refuse candidate_open "two open candidate parent issues of $ME (#$(jq -r '[.[].number] | join(", #")' <<<"$CAND")): close one; nothing was posted."
     P=$(jq -r '.[0].number' <<<"$CAND")
+    PARENT_AUTHOR=$(jq -r '.[0].author.login' <<<"$CAND")
+    [ "$PARENT_AUTHOR" = "$ME" ] || refuse gh_failed "the candidate parent #$P is not written by $ME"
+}
+
+# find_row_issue: P = the one open candidate parent of the running login, ROW_N = the issue of the row.
+find_row_issue() {
+    find_parent
     read_subs
     ROW_N=$(found_number "$ROW_ARG")
     [ -n "$ROW_N" ] ||
         refuse no_row "the candidate parent #$P has no issue for row $ROW_ARG (marker not found among the issues of $ME): nothing was posted."
 }
 
+# read_comments <issue>: COMMENTS = the comments of the parent's author on the issue as
+# [{body}], oldest first. Call it directly, never in a $(...), so that its refusal ends the script.
+read_comments() {
+    local out
+    out=$(gh api "repos/$R/issues/$1/comments" --paginate </dev/null 2>"$WORK/gh.err") ||
+        refuse gh_failed "gh api repos/$R/issues/$1/comments failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
+    COMMENTS=$(jq -s -c --arg me "$PARENT_AUTHOR" '
+        [ .[] | if type == "array" then .[] else empty end
+          | select(type == "object" and ((.user.login // "") == $me))
+          | {body: ((.body // "") | if type == "string" then . else "" end)} ]' <<<"$out" 2>/dev/null) ||
+        refuse gh_failed "the comments of #$1 are not JSON"
+}
+
 # check_pass_cap: three other heads with a PASS or FAIL result already: this one would be a fourth.
+# The row issues are read one after the other and the reading stops once three other heads are found.
 check_pass_cap() {
-    local num out heads="" other
+    local num found heads="" other=0
     for num in $(jq -r '.[].number' <<<"$SUBS"); do
-        out=$(gh api "repos/$R/issues/$num/comments" --paginate </dev/null 2>"$WORK/gh.err") ||
-            refuse gh_failed "gh api repos/$R/issues/$num/comments failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
-        heads+=$(jq -s -r --arg me "$ME" '
-            [ .[] | if type == "array" then .[] else empty end
-              | select(type == "object" and ((.user.login // "") == $me))
-              | ((.body // "") | if type == "string" then split("\n")[0] | rtrimstr("\r") else "" end)
+        read_comments "$num"
+        found=$(jq -r '
+            [ .[] | (.body | split("\n") | .[0] // "" | rtrimstr("\r"))
               | select(test("^RESULT [A-Z][0-9A-Za-z]* [0-9a-f]{40} (PASS|FAIL)$"))
-              | split(" ")[2] ] | unique | .[]' <<<"$out" 2>/dev/null)$'\n' ||
+              | split(" ")[2] ] | unique | .[]' <<<"$COMMENTS" 2>/dev/null) ||
             refuse gh_failed "the comments of #$num are not JSON"
+        heads+=$found$'\n'
+        other=$(printf '%s' "$heads" | grep -E '^[0-9a-f]{40}$' | grep -vx "$RES_SHA" | sort -u | wc -l | tr -d ' ')
+        [ "$other" -lt 3 ] || break
     done
-    other=$(printf '%s' "$heads" | grep -E '^[0-9a-f]{40}$' | grep -vx "$RES_SHA" | sort -u | wc -l | tr -d ' ')
     if [ "$other" -ge 3 ]; then
         refuse pass_cap "$other other staging heads already hold results: the cap is 3 passes (2 fix cycles), so a result on a fourth head is refused; the owner decides (drop the candidate or waive); nothing was posted."
     fi
@@ -349,18 +460,378 @@ cmd_result() {
     post_comment
 }
 
+# ---------------------------------------------------------------------------
+# build (D6.2 to D6.8, D9.1). Reads only; the rules are in the header of this file.
+# ---------------------------------------------------------------------------
+
+# Shared jq definitions. clean: the text without the characters that can start or hide a line:
+# the C0 controls (U+0000-U+001F, U+007F), the C1 controls (U+0080-U+009F, with U+0085 and
+# U+009B), the line and paragraph separators U+2028 and U+2029, the bidi controls (U+061C,
+# U+200E, U+200F, U+202A-U+202E, U+2066-U+2069), the zero-width characters (U+200B-U+200D)
+# and U+FEFF. safe: clean, no backtick
+# (it could close the fence of the record), nothing a template slot or a comment marker could be
+# made of (each is repeated until none is left, as neutral does), then at most 200 characters.
+# parse_result: one comment (an object with a body) as {sha, verdict, findings} when it is a
+# valid RESULT comment of the row $id (the rules of check_form), else nothing.
+read -r -d '' JQ_DEFS <<'JQEOF' || true
+def clean: explode
+    | map(select((. < 32 or . == 127 or (. >= 128 and . <= 159) or . == 1564
+                  or (. >= 8203 and . <= 8207) or (. >= 8232 and . <= 8238)
+                  or (. >= 8294 and . <= 8297) or . == 65279) | not))
+    | implode;
+def safe: clean | gsub("`"; "'")
+    | until((contains("{{") or contains("<!--") or contains("-->")) | not;
+            gsub("\\{\\{"; "{ {") | gsub("<!--"; "<! --") | gsub("-->"; "-- >"))
+    | .[0:200];
+def parse_result($id):
+    (.body | split("\n") | map(rtrimstr("\r"))) as $l
+    | ($l[0] | capture("^RESULT (?<rid>[A-Z][0-9A-Za-z]*) (?<sha>[0-9a-f]{40}) (?<verdict>PASS|FAIL|SKIP)$")?) as $h
+    | select($h != null and $h.rid == $id)
+    | ([ $l[1:][] | select(. == "FINDING" or startswith("FINDING "))
+         | (capture("^FINDING (?<grade>[^ ]+) (?<basis>[^ ]+) (?<ref>[^:]+): (?<text>.+)$")? // null) ]) as $f
+    | select(all($f[]; . != null and (.grade | IN("Blocking", "Medium", "Note"))
+                       and (.basis | IN("Decision", "Missing", "Safety", "-"))
+                       and (.grade != "Blocking" or .basis != "-")))
+    | select(($h.verdict != "PASS" or all($f[]; .grade != "Blocking"))
+             and ($h.verdict != "FAIL" or any($f[]; .grade == "Blocking")))
+    | {sha: $h.sha, verdict: $h.verdict,
+       findings: [ $f[] | {grade, basis, ref: (.ref | safe), text: (.text | safe)} ]};
+JQEOF
+
+# The statuses, the coverage, the findings and the verdict (D6.4 to D6.7). Inputs: $H (the live
+# head), $rows (id, group, safety, paths, issue, results), $carry ({id: true when older evidence
+# still holds}) and $w (the valid waivers for $H). Prints one JSON object.
+read -r -d '' FINAL_JQ <<'JQEOF' || true
+def lastw($id): [ $w | to_entries[] | select(.value.ids | any(. == $id)) | .key ] | .[-1];
+([ $w[].ids[] ] | unique) as $named
+| ($rows | map(
+      . as $r
+      | (.results | map(select(.verdict != "SKIP"))) as $ns
+      | (([ $ns[] | select(.sha == $H) ] | .[-1]) // ($ns | .[-1])) as $b
+      | (if .issue == null or $b == null then {s: "MISSING", rerun: false}
+         elif $b.sha == $H or ($carry[$r.id] // false) then {s: $b.verdict, rerun: false}
+         else {s: "MISSING", rerun: true} end) as $z
+      | (($b != null) and any($b.findings[]; .grade == "Blocking" and .basis == "Safety")) as $sf
+      | any($named[]; . == $r.id) as $nm
+      | ($nm and $r.safety == "no" and ($sf | not) and $z.s != "PASS") as $wv
+      | {id: $r.id, group: $r.group, safety: $r.safety, issue: $r.issue,
+         status: (if $z.s == "PASS" then "PASS" elif $wv then "WAIVED" else $z.s end),
+         rerun: $z.rerun, base: $b,
+         evidence_commit: (if $b != null and ($z.rerun | not) then $b.sha else null end),
+         cur: (if $b != null and ($z.rerun | not) then $b.findings else [] end),
+         never_waived: ($nm and $r.safety == "yes"),
+         not_waived: ($nm and $r.safety == "no" and $sf and $z.s != "PASS")}
+  )) as $R
+| ([ $rows[].results[] | select(.verdict != "SKIP") | .sha ] | unique) as $heads
+| ($heads | length) as $passes
+| ($R | map(select(.status == "FAIL")) | length) as $nf
+| ($R | map(select(.status == "MISSING"))) as $miss
+| (if $nf == 0 and ($miss | length) == 0 then "PASS" else "FAIL" end) as $verdict
+| ($R | any(.[]; .status == "MISSING" and .rerun)) as $pending
+| (($heads | any(.[]; . == $H)) | not) as $newhead
+| ($verdict == "FAIL" and $passes >= 3 and ($newhead or (($pending | not) and $nf > 0))) as $esc
+| ([ $R[] | select(.status == "FAIL") | .cur[] | select(.grade == "Blocking") ] | length) as $bo
+| ([ $R[] | .cur[] | select(.grade == "Medium") ] | length) as $med
+| ([ $R[] | .cur[] | select(.grade == "Note") ] | length) as $note
+| ([ $R[] | select(.base != null and .base.verdict == "FAIL" and .status != "WAIVED")
+     | . as $r | $r.base.findings[] | select(.grade == "Blocking")
+     | {id: $r.id, stale: $r.rerun, basis: .basis, ref: .ref, text: .text} ]) as $blocking
+| ([ $R[] | . as $r | $r.cur[] | select(.grade == "Medium") | {id: $r.id, ref: .ref, text: .text} ]) as $mediums
+| ([ $R[] | select(.status == "FAIL")
+     | "\(.id) FAIL (Blocking: \([ .base.findings[] | select(.grade == "Blocking") | .basis ] | unique | join(", ")))" ]) as $fr
+| ($miss | map(.id)) as $mi
+| (if ($mi | length) == 0 then []
+   elif ($mi | length) == 1 then ["\($mi[0]) MISSING"]
+   else ["\($mi | length) rows MISSING: \($mi | join(", "))"] end) as $mr
+| ($fr + $mr + (if $esc then ["ESCALATE: 3 passes are used, a fourth is never run"] else [] end)) as $reasons
+| ($w | to_entries | map(
+      .key as $i | .value as $v
+      | [ $R[] | select(.status == "WAIVED" and lastw(.id) == $i) ] as $wr
+      | {rows: ($wr | map(.id)), head: $H, reason: $v.reason, words: $v.words,
+         findings: [ $wr[] | (.base.findings // [])[] | "\(.grade) \(.basis) \(.ref): \(.text)" ]}
+  ) | map(select(.rows | length > 0))) as $waivers
+| ([ $R[].group ] | unique | sort_by(if . == "X" then "~" else . end)) as $groups
+| ($groups | map(
+      . as $g | [ $R[] | select(.group == $g) ] as $gr
+      | {group: $g, selected: ($gr | length),
+         passed: ($gr | map(select(.status == "PASS")) | length),
+         failed: ($gr | map(select(.status == "FAIL")) | length),
+         waived: ($gr | map(select(.status == "WAIVED")) | length),
+         missing: ($gr | map(select(.status == "MISSING")) | length)}
+  )) as $coverage
+| {rows: $R, coverage: $coverage, passes: $passes,
+   findings: {blocking_open: $bo, medium: $med, note: $note},
+   blocking: $blocking, mediums: $mediums, waivers: $waivers,
+   never_waived: [ $R[] | select(.never_waived) | .id ],
+   not_waived: [ $R[] | select(.not_waived) | .id ],
+   verdict: $verdict, reasons: $reasons, escalate: $esc}
+JQEOF
+
+# The lines of the report of build (the first jq argument is the result object of FINAL_JQ).
+read -r -d '' PRINT_JQ <<'JQEOF' || true
+"BUILD parent=#\($P) head=\($H) version=\($V) passes=\(.passes) of 3 fix_cycles=\([.passes - 1, 0] | max) of 2",
+($warns | split("\n") | map(select(length > 0))[]),
+(.rows[] | "ROW \(.id) \(.status) \(if .rerun then "RERUN" else "CURRENT" end) evidence=\(if .evidence_commit then .evidence_commit[0:7] else "-" end) issue=\(if .issue then "#\(.issue)" else "-" end)"),
+(.never_waived[] | "never_waived \(.): a safety row is never waived, so the waiver of it is ignored"),
+(.not_waived[] | "not_waived \(.): a finding graded Blocking with the basis Safety is never waived, so the waiver of it is ignored"),
+(.waivers[] | "WAIVER rows=\(.rows | join(",")) head=\($H[0:7]) words=\"\(.words)\" reason=\(.reason)"),
+"SCORECARD v1",
+(.coverage[] | "COVERAGE \(.group) selected=\(.selected) passed=\(.passed) failed=\(.failed) waived=\(.waived) missing=\(.missing)"),
+"FINDINGS blocking_open=\(.findings.blocking_open) medium=\(.findings.medium) note=\(.findings.note)",
+(.blocking[] | "BLOCKING \(.id) \(if .stale then "stale" else "current" end) \(.basis) \(.ref): \(.text)"),
+(.mediums[] | "MEDIUM \(.id) \(.ref): \(.text)"),
+(if (.mediums | length) > 0 then "QUESTION follow_up: ask the owner once whether to open one issue for the \(.mediums | length) Medium findings above (/sc:issue --create, standard depth, written by the session); yes: its URL goes in the record as follow_up, no: they stay in the record only" else empty end),
+(if .escalate then "ESCALATE \($cap)" else empty end),
+"VERDICT \(.verdict)",
+(.reasons[] | "REASON \(.)")
+JQEOF
+
+# fetch_origin: the remote-tracking copies and objects of origin (no tags); the live head must be here.
+fetch_origin() {
+    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
+    git rev-parse --verify --quiet "${HEAD_SHA}^{commit}" </dev/null >/dev/null 2>&1 ||
+        refuse gh_failed "the staging head ${HEAD_SHA:0:7} is not in this checkout after a fetch; run again"
+}
+
+# read_version: REC_VERSION = the version of pyproject.toml at the live head (the line of promote.sh).
+read_version() {
+    REC_VERSION=$(git show "$HEAD_SHA:pyproject.toml" </dev/null 2>/dev/null |
+        awk '/^version[ \t]*=[ \t]*"/ { split($0, a, "\""); print a[2]; exit }')
+    [[ "$REC_VERSION" =~ ^[0-9A-Za-z.+-]+$ ]] ||
+        refuse gh_failed "cannot read a version from pyproject.toml at ${HEAD_SHA:0:7}"
+}
+
+# read_fixes: FIXES = the fix pull requests merged into the staging branch after the promotion
+# merge (the first-parent merge whose second parent is X), oldest first; the number is read from
+# the subject 'Merge pull request #<n> ...'. Not found: [] and a WARN line.
+read_fixes() {
+    local shas subj sha second n found=0 list=""
+    local -a parts
+    while IFS=$'\037' read -r shas subj; do
+        read -r -a parts <<<"$shas"
+        sha=${parts[0]:-}
+        second=${parts[2]:-}
+        if [ "$second" = "$X" ]; then
+            found=1
+            break
+        fi
+        if [ -n "$second" ] && [[ "$subj" =~ ^Merge\ pull\ request\ \#([0-9]{1,9})([^0-9]|$) ]]; then
+            n=${BASH_REMATCH[1]}
+            list+="$n $sha"$'\n'
+        fi
+    done < <(git log --first-parent -n 500 --format='%H %P%x1f%s' "$HEAD_SHA" </dev/null 2>/dev/null)
+    FIXES='[]'
+    if [ "$found" -eq 1 ]; then
+        FIXES=$(printf '%s' "$list" | jq -R -s -c \
+            'split("\n") | map(select(length > 0) | split(" ") | {pr: (.[0] | tonumber), merge_commit: .[1]}) | reverse') ||
+            refuse gh_failed "jq failed while reading the fixes"
+    else
+        WARNS+="WARN fixes: the promotion merge of ${X:0:7} was not found on the first-parent history of the head, so fixes is empty"$'\n'
+    fi
+}
+
+# read_waivers: WAIVERS = the valid waivers for the live head, oldest first, from the parent's
+# comments of its author: a first line 'WAIVE <ids> <40-hex head> "<words>" <reason>' with a
+# non-empty quoted text and a non-empty reason. Other heads and other forms are ignored.
+read_waivers() {
+    read_comments "$P"
+    WAIVERS=$(jq -c --arg h "$HEAD_SHA" "$JQ_DEFS"'
+        [ .[] | (.body | split("\n") | .[0] // "" | rtrimstr("\r"))
+          | capture("^WAIVE (?<ids>[A-Z][0-9A-Za-z]*(,[A-Z][0-9A-Za-z]*)*) (?<head>[0-9a-f]{40}) \"(?<words>[^\"]*[^\" \t][^\"]*)\" (?<reason>[^ ].*)$")?
+          | select(.head == $h)
+          | {ids: (.ids | split(",") | unique), words: (.words | safe), reason: (.reason | safe)}
+          | select((.words | test("[^ ]")) and (.reason | test("[^ ]"))) ]' <<<"$COMMENTS") ||
+        refuse gh_failed "the comments of #$P are not JSON"
+}
+
+# build_rows: ROWSX = the rows of build: the expansion of rows (id, group, safety, paths) with
+# the number of the issue found by the row marker (null: never filed), then the owner extras.
+build_rows() {
+    expand_rows
+    ROWSX=$(jq -c --argjson subs "$SUBS" --arg p "$P" '
+        ($subs | map(. as $s | ($s.body | split("\n") | map(rtrimstr("\r"))) as $ls
+            | $ls[] | capture("^<!-- sc:release-testing row=(?<id>[A-Z][0-9A-Za-z]*) parent=(?<pp>[0-9]+) -->$")?
+            | select(.pp == $p)
+            | {id, number: $s.number,
+               safety: (([ $ls[] | capture("^Safety: (?<s>yes|no)$")? | .s ] | .[0]) // "yes")})
+          | sort_by(.number)) as $found
+        | (map({key: .id, value: true}) | from_entries) as $known
+        | ( map(. as $r
+                | {id, safety, paths,
+                   issue: ([ $found[] | select(.id == $r.id) | .number ] | .[0]),
+                   group: ((.id | capture("^(?<g>G[0-9][0-9])C?$")? | .g) // "X")}) )
+          + ( [ $found[] | select($known[.id] | not) ] | group_by(.id) | map(.[0]) | sort_by(.id)
+              | map({id, safety, paths: "**", issue: .number, group: "X"}) )' <<<"$ROWS_JSON") ||
+        refuse gh_failed "jq failed while matching the rows to their issues"
+}
+
+# read_results: ROWSR = ROWSX with the valid results of each row (the comments of its issue).
+read_results() {
+    local id num
+    : >"$WORK/results.jsonl"
+    while IFS=$'\t' read -r id num; do
+        read_comments "$num"
+        jq -c --arg id "$id" "$JQ_DEFS"'{id: $id, results: [ .[] | parse_result($id) ]}' <<<"$COMMENTS" \
+            >>"$WORK/results.jsonl" || refuse gh_failed "the comments of #$num could not be read as results"
+    done < <(jq -r '.[] | select(.issue != null) | [.id, .issue] | @tsv' <<<"$ROWSX")
+    ROWSR=$(jq -c --slurpfile res "$WORK/results.jsonl" '
+        map(. as $r | . + {results: (([ $res[] | select(.id == $r.id) | .results ] | .[0]) // [])})' <<<"$ROWSX") ||
+        refuse gh_failed "jq failed while reading the results"
+}
+
+# carry_decision <evidence sha> <PASS|FAIL> <paths>: CARRY = 1 when older evidence still holds
+# (D6.5), else 0 (the row runs again). A row with no paths ('none') keeps its result for good;
+# only a PASS is ever kept otherwise: its commit must be an ancestor of the live head and no file
+# changed since may match a glob of paths (a path of '**' always runs again; a glob that is not
+# a plain path glob, or a diff that cannot be read, also runs the row again). A moved file counts
+# at both its old and its new path.
+carry_decision() {
+    local sha=$1 verdict=$2 paths=$3 g f
+    local -a globs
+    CARRY=0
+    if [ "$paths" = none ]; then
+        CARRY=1
+        return 0
+    fi
+    [ "$verdict" = PASS ] || return 0
+    git merge-base --is-ancestor "$sha" "$HEAD_SHA" </dev/null >/dev/null 2>&1 || return 0
+    if [ -z "${DIFF_OK[$sha]+x}" ]; then
+        DIFF_FILE[$sha]="$WORK/diff-$sha"
+        # --no-renames: a moved file lists its old and its new path, whatever diff.renames says;
+        # -z: names come unquoted (a space, a non-ASCII byte), split at NUL.
+        if git diff --no-renames --name-only -z "$sha" "$HEAD_SHA" </dev/null >"${DIFF_FILE[$sha]}" 2>/dev/null; then
+            DIFF_OK[$sha]=1
+        else
+            DIFF_OK[$sha]=0
+        fi
+    fi
+    [ "${DIFF_OK[$sha]}" = 1 ] || return 0
+    IFS=',' read -r -a globs <<<"$paths"
+    for g in "${globs[@]}"; do
+        g=${g#"${g%%[![:space:]]*}"}
+        g=${g%"${g##*[![:space:]]}"}
+        [[ "$g" =~ ^[A-Za-z0-9_./*?-]+$ ]] || return 0
+        [ "$g" != '**' ] || return 0
+        while IFS= read -r -d '' f; do
+            # shellcheck disable=SC2053 # the glob is a pattern on purpose
+            if [[ "$f" == $g || "$f" == $g/* ]]; then
+                return 0
+            fi
+        done <"${DIFF_FILE[$sha]}"
+    done
+    CARRY=1
+}
+
+# compute_carry: CARRY_JSON = {row id: true} for each row whose evidence is for an older commit
+# and still holds (carry_decision), false otherwise.
+compute_carry() {
+    local id sha verdict paths lines=""
+    while IFS=$'\t' read -r id sha verdict paths; do
+        carry_decision "$sha" "$verdict" "$paths"
+        lines+="$id"$'\t'"$CARRY"$'\n'
+    done < <(jq -r --arg h "$HEAD_SHA" '
+        .[] | (.results | map(select(.verdict != "SKIP"))) as $ns
+        | (([ $ns[] | select(.sha == $h) ] | .[-1]) // ($ns | .[-1])) as $b
+        | select($b != null and $b.sha != $h)
+        | [.id, $b.sha, $b.verdict, .paths] | @tsv' <<<"$ROWSR")
+    CARRY_JSON=$(printf '%s' "$lines" | jq -R -s -c \
+        'split("\n") | map(select(length > 0) | split("\t")) | map({key: .[0], value: (.[1] == "1")}) | from_entries') ||
+        refuse gh_failed "jq failed while deciding the reruns"
+}
+
+# render_record <result object> <owner_decision> <decided_by> <decided_at>: prints templates/record.md
+# with every slot filled from the object (the only way a record is made; the keys are the
+# template's, none is added). Every text in the values went through safe in jq.
+render_record() {
+    local f=$1 file="$SELF_DIR/../templates/record.md" tpl body
+    local v_rows v_cov v_find v_wv v_fix v_reasons v_pass v_verdict
+    [ -f "$file" ] || refuse gh_failed "cannot find the record template next to the scripts folder ($file)"
+    tpl=$(cat "$file"; printf x)
+    tpl=${tpl%x}
+    v_rows=$(jq -c '[.rows[] | {id, group, safety, status, evidence_commit, issue}]' <<<"$f") &&
+        v_cov=$(jq -c '.coverage' <<<"$f") &&
+        v_find=$(jq -c '.findings' <<<"$f") &&
+        v_wv=$(jq -c '[.waivers[] | {rows, head, reason, findings}]' <<<"$f") &&
+        v_fix=$(jq -c '.' <<<"$FIXES") &&
+        v_reasons=$(jq -c '.reasons' <<<"$f") &&
+        v_pass=$(jq -r '.passes' <<<"$f") &&
+        v_verdict=$(jq -r '.verdict' <<<"$f") || refuse gh_failed "jq failed while filling the record"
+    shopt -u patsub_replacement 2>/dev/null
+    body=${tpl//'commit=<40-hex> decision=GO|NO-GO'/"commit=$HEAD_SHA decision=$2"}
+    body=${body//'{{COMMIT}}'/"$HEAD_SHA"}
+    body=${body//'{{VERSION}}'/"$REC_VERSION"}
+    body=${body//'{{ROWS}}'/"$v_rows"}
+    body=${body//'{{COVERAGE}}'/"$v_cov"}
+    body=${body//'{{PASSES}}'/"$v_pass"}
+    body=${body//'{{FINDINGS}}'/"$v_find"}
+    body=${body//'{{FOLLOW_UP}}'/none}
+    body=${body//'{{WAIVERS}}'/"$v_wv"}
+    body=${body//'{{FIXES}}'/"$v_fix"}
+    body=${body//'{{VERDICT}}'/"$v_verdict"}
+    body=${body//'{{REASONS}}'/"$v_reasons"}
+    body=${body//'{{OWNER_DECISION}}'/"$2"}
+    body=${body//'{{DECIDED_BY}}'/"$3"}
+    body=${body//'{{DECIDED_AT}}'/"$4"}
+    case "$body" in
+        *'{{'*) refuse gh_failed "the record has a slot this script does not fill" ;;
+    esac
+    printf '%s' "$body"
+}
+
+cmd_build() {
+    local f rc
+    parse_flags "parent commit development staging release" "$@"
+    need_set development staging release
+    origin_repo
+    make_work
+    find_parent
+    [ -z "$PARENT_ARG" ] || [ "$PARENT_ARG" = "$P" ] ||
+        refuse no_parent "--parent #$PARENT_ARG is not the open candidate parent of $ME (#$P); nothing was posted."
+    X=$(jq -r '.[0].body | capture("<!-- sc:release-testing candidate X=(?<x>[0-9a-f]{40}) -->").x' <<<"$CAND" 2>/dev/null)
+    [[ "$X" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "the candidate parent #$P could not be read"
+    if [ -n "$COMMIT" ]; then
+        case "$X" in
+            "${COMMIT,,}"*) ;;
+            *) refuse candidate_open "the open candidate parent #$P is for ${X:0:7}, not ${COMMIT:0:7}; nothing was posted." ;;
+        esac
+    fi
+    read_live_head
+    fetch_origin
+    read_version
+    read_fixes
+    read_subs
+    build_rows
+    read_results
+    read_waivers
+    compute_carry
+    f=$(jq -n -c --arg H "$HEAD_SHA" --argjson rows "$ROWSR" --argjson carry "$CARRY_JSON" --argjson w "$WAIVERS" \
+        "$FINAL_JQ") || refuse gh_failed "jq failed while computing the statuses"
+    jq -r --arg P "$P" --arg H "$HEAD_SHA" --arg V "$REC_VERSION" --arg cap "$CAP_SENTENCE" --arg warns "$WARNS" \
+        "$PRINT_JQ" <<<"$f" || refuse gh_failed "jq failed while printing the report"
+    printf 'RECORD\n'
+    render_record "$f" pending pending pending
+    rc=10
+    if [ "$(jq -r '.verdict' <<<"$f")" = PASS ]; then
+        rc=0
+    elif [ "$(jq -r '.escalate' <<<"$f")" = true ]; then
+        rc=11
+    fi
+    exit "$rc"
+}
+
 # ---------------------------------------------------------------------------
 # Dispatcher: one function per subcommand.
 # ---------------------------------------------------------------------------
 
 dispatch() {
     if [ $# -eq 0 ]; then
-        usage_error "a subcommand is needed (result)"
+        usage_error "a subcommand is needed (result, build)"
     fi
     SUBCMD=$1
     shift
     case "$SUBCMD" in
         result) cmd_result "$@" ;;
+        build) cmd_build "$@" ;;
         *) usage_error "unknown subcommand: $SUBCMD" ;;
     esac
 }
diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 291e47a76..12e05433d 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -13,8 +13,11 @@ real push, and the ``HOME`` of the run is a temporary folder.
 
 from __future__ import annotations
 
+import json
 import re
+import shutil
 import sys
+from dataclasses import dataclass
 from pathlib import Path
 
 import pytest
@@ -775,3 +778,1401 @@ def test_record_only_posts_with_gh_issue_comment() -> None:
     ]
     assert len(writes) == 1 and "gh issue comment " in writes[0], writes
     assert not [line for line in code if re.search(r"(-X|--method)\s", line)]
+
+
+# ---------------------------------------------------------------------------
+# result: carried items of the review of Task 13 (environment dump, cost, paging)
+# ---------------------------------------------------------------------------
+
+USUAL_LINES = [
+    ("PATH", "/usr/bin"),
+    ("HOME", "/home/someone"),
+    ("USER", "someone"),
+]
+
+
+def dump(form: str, count: int = 3) -> str:
+    """``count`` lines of usual NAME=value pairs written in one of the forms of a dump."""
+    lines = []
+    for name, value in USUAL_LINES[:count]:
+        lines.append(
+            {
+                "plain": f"{name}={value}",
+                "indented": f"    {name}={value}",
+                "tab": f"\t{name}={value}",
+                "quoted": f"> {name}={value}",
+                "nested quote": f"> > {name}={value}",
+                "dash": f"- {name}={value}",
+                "star": f"* {name}={value}",
+                "quoted bullet": f"> - {name}={value}",
+                "export": f"export {name}='{value}'",
+                "declare -x": f'declare -x {name}="{value}"',
+                "indented declare": f'  declare -x {name}="{value}"',
+            }[form]
+        )
+    return "\n".join(lines) + "\n"
+
+
+DUMP_FORMS = [
+    "indented",
+    "tab",
+    "quoted",
+    "nested quote",
+    "dash",
+    "star",
+    "quoted bullet",
+    "export",
+    "declare -x",
+    "indented declare",
+]
+
+
+@pytest.mark.parametrize("form", DUMP_FORMS)
+def test_an_environment_dump_in_any_written_form_is_refused(
+    repo: ScratchRepo, form: str
+) -> None:
+    res = run_result(repo, result_text(extra=dump(form)))
+    refused(res, "secret_found", repo)
+    assert "environment dump" in res.line
+    assert "/home/someone" not in res.stdout + res.stderr
+    assert repo.gh.calls() == []
+
+
+@pytest.mark.parametrize("form", DUMP_FORMS)
+def test_two_lines_of_any_written_form_are_not_a_dump(
+    repo: ScratchRepo, form: str
+) -> None:
+    res = run_result(repo, result_text(extra=dump(form, count=2)))
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_the_forms_of_a_dump_count_together(repo: ScratchRepo) -> None:
+    mixed = "PATH=/usr/bin\n  HOME=/home/someone\n> USER=someone\n"
+    refused(run_result(repo, result_text(extra=mixed)), "secret_found", repo)
+    two_and_prose = "PATH=/usr/bin\n> HOME=/home/someone\nUSER is someone\n"
+    assert run_result(repo, result_text(extra=two_and_prose)).code == 0
+
+
+COLON_LINES = [
+    "ANTHROPIC_API_KEY: canary-yaml-value-0001",
+    "GH_TOKEN: canary-yaml-value-0002",
+    "  GH_TOKEN : canary-yaml-value-0003",
+    '"ANTHROPIC_API_KEY": "canary-json-value-0004"',
+    "'GH_TOKEN': 'canary-json-value-0005'",
+    '{"GH_TOKEN":"canary-json-value-0006"}',
+    "- ANTHROPIC_API_KEY=canary-list-value-0007",
+]
+
+
+@pytest.mark.parametrize("line", COLON_LINES)
+def test_a_credential_name_with_a_colon_or_a_quoted_key_is_refused(
+    repo: ScratchRepo, line: str
+) -> None:
+    res = run_result(repo, result_text(extra=line))
+    refused(res, "secret_found", repo)
+    assert "canary" not in res.stdout + res.stderr
+    assert repo.gh.calls() == []
+
+
+def test_the_names_of_the_credentials_in_prose_are_not_refused(
+    repo: ScratchRepo,
+) -> None:
+    prose = "ANTHROPIC_API_KEY is not set in the throwaway HOME\nGH_TOKEN was unset\n"
+    res = run_result(repo, result_text(extra=prose))
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_the_row_issues_are_read_only_until_three_other_heads_are_found(
+    repo: ScratchRepo,
+) -> None:
+    arm(repo, head=H4, comments={ROW_N: passes(H1, H2, H3)})
+    # a read of the second row issue would fail: it must never be made
+    repo.gh.on(rf"^api repos/{REPO_SLUG}/issues/102/comments", stderr="x", code=1)
+    refused(
+        run_result(repo, result_text("G03", H4, "PASS"), commit=H4), "pass_cap", repo
+    )
+    reads = [
+        c[1] for c in repo.gh.calls() if c[0] == "api" and c[1].endswith("/comments")
+    ]
+    assert reads == [f"repos/{REPO_SLUG}/issues/{ROW_N}/comments"]
+
+
+def test_every_issue_is_read_when_fewer_than_three_other_heads_exist(
+    repo: ScratchRepo,
+) -> None:
+    arm(repo, head=H4, comments={ROW_N: passes(H1), 102: passes(H2, row="A4")})
+    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
+    assert res.code == 0, (res.stdout, res.stderr)
+    reads = [
+        c[1] for c in repo.gh.calls() if c[0] == "api" and c[1].endswith("/comments")
+    ]
+    assert reads == [
+        f"repos/{REPO_SLUG}/issues/{ROW_N}/comments",
+        f"repos/{REPO_SLUG}/issues/102/comments",
+    ]
+
+
+def test_the_comments_and_the_sub_issues_are_read_with_paginate(
+    repo: ScratchRepo,
+) -> None:
+    res = run_result(repo, result_text())
+    assert res.code == 0, (res.stdout, res.stderr)
+    paged = [
+        c
+        for c in repo.gh.calls()
+        if c[0] == "api" and re.search(r"/(comments|sub_issues)$", c[1])
+    ]
+    assert {c[1].rsplit("/", 1)[1] for c in paged} == {"comments", "sub_issues"}
+    for call in paged:
+        assert "--paginate" in call, call
+
+
+# ---------------------------------------------------------------------------
+# build (Task 14: D6.2 to D6.9, D9.1)
+# ---------------------------------------------------------------------------
+
+STEP_DIR = "docs/testing/release"
+# (id, name, covers, steps file, paths, safety, complexity): a fixture catalogue.
+BUILD_CATALOGUE = [
+    ("G01", "Routing", "cmd:help", "G01-a.md", "src/a/**", "no", "Medium"),
+    ("G02", "Review", "cmd:review", "G02-b.md", "src/b/**", "no", "Simple"),
+    ("C1", "CI green", "", "XC-cross-cutting.md", "**", "yes", "Simple"),
+    ("U1", "Fresh install", "", "XC-cross-cutting.md", "**", "no", "Medium"),
+    ("R1", "Promotion review", "", "XC-cross-cutting.md", "", "no", "Medium"),
+]
+BUILD_STEPS = {
+    "G01-a.md": (
+        "covers: cmd:help\n\n### Tier A\n#### cmd: help\n"
+        "**Expected result:** prints the usage block\n\n"
+        "### Tier C\n#### cmd: recommend\n**Expected result:** loads its skill\n"
+    ),
+    "G02-b.md": (
+        "covers: cmd:review\n\n### Tier A\n#### cmd: review\n"
+        "**Expected result:** exits 0\n"
+    ),
+    "XC-cross-cutting.md": (
+        "# Cross-cutting rows\n\n"
+        "#### row: C1\n**Expected result:** green\n\n"
+        "#### row: U1\n**Expected result:** counts equal\n\n"
+        "#### row: R1\n**Expected result:** clean\n"
+    ),
+}
+# The rows `file-tests.sh rows` files for that catalogue, and their issue numbers.
+ROW_NUMS = {"G01": 101, "G01C": 102, "G02": 103, "C1": 104, "U1": 105, "R1": 106}
+BLOCKING = "FINDING Blocking Decision Step 8: a documented command is broken"
+RECORD_TEMPLATE = SKILL_DIR / "templates" / "record.md"
+CAP_SENTENCE = (
+    "A review loop (review, fix, re-review) runs at most 2 fix cycles (3 reviews), "
+    "then escalate to the user with the open blocking findings; never run a fourth "
+    "review and never pass open blocking findings."
+)
+
+
+@dataclass
+class World:
+    skill: Path
+    x: str
+
+    @property
+    def script(self) -> Path:
+        return self.skill / "scripts" / "record.sh"
+
+
+@pytest.fixture()
+def world(repo: ScratchRepo, tmp_path: Path) -> World:
+    """A copy of the skill with a fixture catalogue, and the commit X that holds its steps."""
+    skill = tmp_path / "skill-copy"
+    shutil.copytree(SKILL_DIR, skill, ignore=shutil.ignore_patterns("__pycache__"))
+    lines = ["| id | name | covers | steps | paths | safety | complexity |\n"]
+    lines.append("|---|---|---|---|---|---|---|\n")
+    for rid, name, covers, step, paths, safety, cx in BUILD_CATALOGUE:
+        lines.append(
+            f"| {rid} | {name} | {covers} | {STEP_DIR}/{step} | {paths} "
+            f"| {safety} | {cx} |\n"
+        )
+    (skill / "templates" / "catalogue.md").write_text(
+        "<!-- fixture catalogue -->\n\n" + "".join(lines), encoding="utf-8"
+    )
+    files: dict[str, str | None] = {
+        f"{STEP_DIR}/{name}": text for name, text in BUILD_STEPS.items()
+    }
+    x = repo.commit(repo.roles.development, files, "fixture step files")
+    repo.fetch()
+    return World(skill, x)
+
+
+def parent_for(x: str, number: int = PARENT_N, author: str = ME) -> dict:
+    p = parent_issue(number, author)
+    p["body"] = f"A candidate.\n<!-- sc:release-testing candidate X={x} -->\n"
+    return p
+
+
+def rcomment(
+    row: str,
+    sha: str,
+    verdict: str = "PASS",
+    *findings: str,
+    author: str = ME,
+    extra: str = "",
+) -> dict:
+    lines = [
+        f"RESULT {row} {sha} {verdict}",
+        "who: agent",
+        "cmd: x (exit 0)",
+        *findings,
+    ]
+    if extra:
+        lines.append(extra)
+    return {"user": {"login": author}, "body": "\n".join(lines) + "\n"}
+
+
+def waive(
+    ids: str,
+    head: str,
+    words: str = '"the owner said skip it"',
+    reason: str = "no live session today",
+    author: str = ME,
+) -> dict:
+    return comment(f"WAIVE {ids} {head} {words} {reason}".rstrip(), author=author)
+
+
+def all_pass(sha: str) -> dict[str, list[dict]]:
+    return {row: [rcomment(row, sha)] for row in ROW_NUMS}
+
+
+def arm_build(
+    repo: ScratchRepo,
+    world: World,
+    head: str,
+    results: dict[str, list[dict]] | None = None,
+    *,
+    on_parent: list[dict] | None = None,
+    rows: list[str] | None = None,
+    extra_subs: tuple[dict, ...] = (),
+    subs: list[dict] | None = None,
+) -> None:
+    """The fake gh of a candidate whose rows are filed as ROW_NUMS says."""
+    ids = list(ROW_NUMS) if rows is None else rows
+    listed = [sub(ROW_NUMS[i], i) for i in ids] + list(extra_subs)
+    comments = {ROW_NUMS[i]: c for i, c in (results or {}).items() if i in ROW_NUMS}
+    if on_parent is not None:
+        comments[PARENT_N] = on_parent
+    arm(
+        repo,
+        head=head,
+        parents=[parent_for(world.x)],
+        subs=listed if subs is None else subs,
+        comments=comments,
+    )
+
+
+def run_build(
+    repo: ScratchRepo,
+    world: World,
+    *extra: str,
+    env: dict[str, str] | None = None,
+    script: Path | None = None,
+) -> Result:
+    return repo.run(
+        script or world.script, "build", *extra, *repo.roles.args(), env=env
+    )
+
+
+def advance(repo: ScratchRepo, name: str, folder: str = "b") -> str:
+    """One more commit on the staging branch that changes one file of ``src/<folder>/``."""
+    return repo.commit(repo.roles.staging, {f"src/{folder}/{name}.py": name}, name)
+
+
+ROW_LINE = re.compile(
+    r"^ROW (\S+) (PASS|FAIL|WAIVED|MISSING) (CURRENT|RERUN) evidence=(\S+) issue=(\S+)$"
+)
+
+
+def row_lines(res: Result) -> dict[str, tuple[str, ...]]:
+    found = {}
+    for line in res.lines:
+        m = ROW_LINE.match(line)
+        if m:
+            found[m[1]] = m.groups()[1:]
+    return found
+
+
+def statuses(res: Result) -> dict[str, str]:
+    return {row: v[0] for row, v in row_lines(res).items()}
+
+
+def record_of(res: Result) -> tuple[list[str], dict[str, str]]:
+    """The printed record: its lines (after the RECORD line) and its key: value pairs."""
+    assert "\nRECORD\n" in res.stdout, res.stdout
+    lines = res.stdout.split("\nRECORD\n", 1)[1].splitlines()
+    assert lines[1] == "" and lines[2] == "```" and lines[-1] == "```", lines
+    pairs = {}
+    for line in lines[3:-1]:
+        key, _, value = line.partition(": ")
+        pairs[key] = value
+    return lines, pairs
+
+
+def reasons(res: Result) -> list[str]:
+    return [line[len("REASON ") :] for line in res.lines if line.startswith("REASON ")]
+
+
+def template_keys() -> list[str]:
+    keys, inside = [], False
+    for line in RECORD_TEMPLATE.read_text(encoding="utf-8").splitlines():
+        if line.startswith("```"):
+            if inside:
+                break
+            inside = True
+        elif inside and ":" in line:
+            keys.append(line.split(":", 1)[0])
+    return keys
+
+
+def test_the_fixture_expands_to_the_rows_named_here(
+    repo: ScratchRepo, world: World
+) -> None:
+    arm_build(repo, world, repo.base)
+    res = run_build(repo, world)
+    assert list(row_lines(res)) == list(ROW_NUMS), res.stdout
+
+
+# -- the worked cases of D6.9 --------------------------------------------------
+
+
+def test_every_row_passes_with_medium_and_note_findings(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["G01"] = [
+        rcomment("G01", head, "PASS", "FINDING Medium - Step 4: a wrong message"),
+    ]
+    results["G02"] = [
+        rcomment(
+            "G02",
+            head,
+            "PASS",
+            "FINDING Medium - Step 1: a rare path",
+            "FINDING Medium - Step 2: a rare path again",
+            "FINDING Note - Step 3: a stale line number",
+        )
+    ]
+    results["C1"] = [
+        rcomment(
+            "C1",
+            head,
+            "PASS",
+            "FINDING Medium - Step 5: a workaround exists",
+            "FINDING Note - Step 6: wording",
+            "FINDING Note - Step 7: wording again",
+        )
+    ]
+    arm_build(repo, world, head, results)
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert set(statuses(res).values()) == {"PASS"}
+    assert all(v[1] == "CURRENT" for v in row_lines(res).values())
+    assert "VERDICT PASS" in res.lines and reasons(res) == []
+    assert "FINDINGS blocking_open=0 medium=4 note=3" in res.lines
+    assert len([ln for ln in res.lines if ln.startswith("MEDIUM ")]) == 4
+    assert len([ln for ln in res.lines if ln.startswith("QUESTION follow_up: ")]) == 1
+    assert (
+        f"BUILD parent=#{PARENT_N} head={head} version=6.1.0 passes=1 of 3 "
+        "fix_cycles=0 of 2"
+    ) in res.lines
+    _, rec = record_of(res)
+    assert json.loads(rec["findings"]) == {"blocking_open": 0, "medium": 4, "note": 3}
+    assert rec["verdict"] == "PASS" and rec["passes"] == "1"
+
+
+def test_no_medium_finding_means_no_question(repo: ScratchRepo, world: World) -> None:
+    arm_build(repo, world, repo.base, all_pass(repo.base))
+    res = run_build(repo, world)
+    assert not [ln for ln in res.lines if ln.startswith(("QUESTION", "MEDIUM"))]
+
+
+def test_one_failed_row_fails_the_verdict_with_its_reason(
+    repo: ScratchRepo, world: World
+) -> None:
+    results = all_pass(repo.base)
+    results["G02"] = [rcomment("G02", repo.base, "FAIL", BLOCKING)]
+    arm_build(repo, world, repo.base, results)
+    res = run_build(repo, world)
+    assert res.code == 10, (res.stdout, res.stderr)
+    assert statuses(res)["G02"] == "FAIL"
+    assert reasons(res) == ["G02 FAIL (Blocking: Decision)"]
+    assert "VERDICT FAIL" in res.lines
+    assert (
+        "BLOCKING G02 current Decision Step 8: a documented command is broken"
+        in res.lines
+    )
+    assert "FINDINGS blocking_open=1 medium=0 note=0" in res.lines
+    _, rec = record_of(res)
+    assert rec["verdict"] == "FAIL"
+    assert json.loads(rec["reasons"]) == ["G02 FAIL (Blocking: Decision)"]
+
+
+def test_a_row_with_no_result_is_missing_and_fails_the_verdict(
+    repo: ScratchRepo, world: World
+) -> None:
+    results = all_pass(repo.base)
+    del results["G01C"]
+    arm_build(repo, world, repo.base, results)
+    res = run_build(repo, world)
+    assert res.code == 10
+    assert row_lines(res)["G01C"] == ("MISSING", "CURRENT", "-", "#102")
+    assert reasons(res) == ["G01C MISSING"]
+
+
+def test_a_row_that_was_never_filed_is_missing(repo: ScratchRepo, world: World) -> None:
+    arm_build(repo, world, repo.base, all_pass(repo.base), rows=["G01", "G02", "C1"])
+    res = run_build(repo, world)
+    assert res.code == 10
+    got = row_lines(res)
+    assert got["U1"] == ("MISSING", "CURRENT", "-", "-")
+    assert got["R1"][0] == "MISSING" and got["G01C"][0] == "MISSING"
+    assert reasons(res) == ["3 rows MISSING: G01C, U1, R1"]
+
+
+def test_with_no_sub_issue_at_all_every_row_is_missing(
+    repo: ScratchRepo, world: World
+) -> None:
+    arm_build(repo, world, repo.base, rows=[])
+    res = run_build(repo, world)
+    assert res.code == 10
+    assert set(statuses(res).values()) == {"MISSING"} and len(statuses(res)) == 6
+    assert reasons(res) == [f"6 rows MISSING: {', '.join(ROW_NUMS)}"]
+
+
+def test_a_skip_is_no_result_and_does_not_undo_a_pass(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["G01"] = [rcomment("G01", head, "PASS"), rcomment("G01", head, "SKIP")]
+    results["G02"] = [rcomment("G02", head, "SKIP")]
+    arm_build(repo, world, head, results)
+    res = run_build(repo, world)
+    assert statuses(res)["G01"] == "PASS"
+    assert statuses(res)["G02"] == "MISSING"
+    assert reasons(res) == ["G02 MISSING"]
+
+
+def test_the_newest_result_of_the_live_head_decides(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["G02"] = [
+        rcomment("G02", head, "FAIL", BLOCKING),
+        rcomment("G02", head, "PASS"),
+    ]
+    results["G01"] = [
+        rcomment("G01", head, "PASS"),
+        rcomment("G01", head, "FAIL", BLOCKING),
+    ]
+    arm_build(repo, world, head, results)
+    got = statuses(run_build(repo, world))
+    assert got["G02"] == "PASS" and got["G01"] == "FAIL"
+
+
+MALFORMED = {
+    "pass with a blocking finding": rcomment("G02", H1, "PASS", BLOCKING),
+    "fail with no blocking finding": rcomment(
+        "G02", H1, "FAIL", "FINDING Medium - Step 1: a rare path"
+    ),
+    "another row": rcomment("G01", H1, "PASS"),
+    "finding of another shape": rcomment("G02", H1, "PASS", "FINDING Severe - S: x"),
+    "blocking with no basis": rcomment("G02", H1, "FAIL", "FINDING Blocking - S: x"),
+    "first line not first": {
+        "user": {"login": ME},
+        "body": f"hello\nRESULT G02 {H1} PASS\n",
+    },
+}
+
+
+@pytest.mark.parametrize("case", sorted(MALFORMED))
+def test_a_malformed_result_comment_is_ignored(
+    repo: ScratchRepo, world: World, case: str
+) -> None:
+    head = repo.base
+    bad = json.loads(json.dumps(MALFORMED[case]).replace(H1, head))
+    results = all_pass(head)
+    results["G02"] = [bad]
+    arm_build(repo, world, head, results)
+    res = run_build(repo, world)
+    assert statuses(res)["G02"] == "MISSING", case
+    assert res.code == 10
+
+
+# -- who may write evidence and waivers ----------------------------------------
+
+
+def test_a_strangers_comments_and_issues_are_ignored(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["G02"] = [rcomment("G02", head, "PASS", author="eve")]
+    results["U1"] = [rcomment("U1", head, "FAIL", BLOCKING)]
+    results["C1"] = [rcomment("C1", head, "PASS", author="eve")]
+    arm_build(
+        repo,
+        world,
+        head,
+        results,
+        on_parent=[waive("G02,C1", head, author="eve")],
+        subs=[
+            sub(n, r, author="eve" if r == "G01" else ME) for r, n in ROW_NUMS.items()
+        ],
+    )
+    res = run_build(repo, world)
+    got = row_lines(res)
+    assert got["G02"][0] == "MISSING" and got["C1"][0] == "MISSING"
+    assert got["G01"] == ("MISSING", "CURRENT", "-", "-")  # a stranger's issue
+    assert got["U1"][0] == "FAIL"
+    assert not [ln for ln in res.lines if ln.startswith(("WAIVER", "never_waived"))]
+
+
+def test_a_waiver_of_a_non_safety_row_is_accepted_and_printed(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["U1"] = [
+        rcomment("U1", head, "FAIL", BLOCKING, "FINDING Medium - Step 2: slow")
+    ]
+    words = '"waive the install row, I will run it by hand"'
+    arm_build(
+        repo,
+        world,
+        head,
+        results,
+        on_parent=[waive("U1", head, words, "the install host is down today")],
+    )
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert row_lines(res)["U1"][0] == "WAIVED"
+    assert (
+        f"WAIVER rows=U1 head={head[:7]} "
+        'words="waive the install row, I will run it by hand" '
+        "reason=the install host is down today"
+    ) in res.lines
+    assert "VERDICT PASS" in res.lines and reasons(res) == []
+    assert "FINDINGS blocking_open=0 medium=1 note=0" in res.lines
+    assert [ln for ln in res.lines if ln.startswith("COVERAGE X ")] == [
+        "COVERAGE X selected=3 passed=2 failed=0 waived=1 missing=0"
+    ]
+    _, rec = record_of(res)
+    assert json.loads(rec["waivers"]) == [
+        {
+            "rows": ["U1"],
+            "head": head,
+            "reason": "the install host is down today",
+            "findings": [
+                "Blocking Decision Step 8: a documented command is broken",
+                "Medium - Step 2: slow",
+            ],
+        }
+    ]
+
+
+def test_a_waiver_covers_a_missing_row_and_names_many_rows(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["G01C"], results["U1"]
+    arm_build(repo, world, head, results, on_parent=[waive("G01C,U1,Q9", head)])
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert statuses(res)["G01C"] == statuses(res)["U1"] == "WAIVED"
+    _, rec = record_of(res)
+    assert json.loads(rec["waivers"])[0]["rows"] == ["G01C", "U1"]
+
+
+def test_a_waiver_of_a_safety_row_is_ignored_and_prints_never_waived(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["C1"], results["U1"]
+    arm_build(repo, world, head, results, on_parent=[waive("C1,U1", head)])
+    res = run_build(repo, world)
+    assert res.code == 10, (res.stdout, res.stderr)
+    assert statuses(res)["C1"] == "MISSING" and statuses(res)["U1"] == "WAIVED"
+    never = [ln for ln in res.lines if ln.startswith("never_waived")]
+    assert len(never) == 1 and never[0].startswith("never_waived C1: ")
+    assert reasons(res) == ["C1 MISSING"]
+    _, rec = record_of(res)
+    assert json.loads(rec["waivers"])[0]["rows"] == ["U1"]
+
+
+def test_a_failed_safety_row_stays_failed_under_a_waiver(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["C1"] = [
+        rcomment("C1", head, "FAIL", "FINDING Blocking Safety Step 3: a fake token")
+    ]
+    arm_build(repo, world, head, results, on_parent=[waive("C1", head)])
+    res = run_build(repo, world)
+    assert res.code == 10
+    assert statuses(res)["C1"] == "FAIL"
+    assert [ln for ln in res.lines if ln.startswith("never_waived C1: ")]
+    assert reasons(res) == ["C1 FAIL (Blocking: Safety)"]
+
+
+def test_a_blocking_safety_finding_is_never_waived_on_any_row(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["G02"] = [
+        rcomment(
+            "G02",
+            head,
+            "FAIL",
+            "FINDING Blocking Safety Step 3: a guard hook fails open",
+            BLOCKING,
+        )
+    ]
+    arm_build(repo, world, head, results, on_parent=[waive("G02", head)])
+    res = run_build(repo, world)
+    assert res.code == 10
+    assert statuses(res)["G02"] == "FAIL"
+    assert [ln for ln in res.lines if ln.startswith("not_waived G02: ")]
+    assert reasons(res) == ["G02 FAIL (Blocking: Decision, Safety)"]
+    assert not [ln for ln in res.lines if ln.startswith("WAIVER")]
+
+
+WEAK_WAIVERS = {
+    "no quotes": "U1 {h} the owner said skip it, no live session",
+    "empty quotes": 'U1 {h} "" no live session',
+    "blank quotes": 'U1 {h} "   " no live session',
+    "no reason": 'U1 {h} "the owner said skip it"',
+    "blank reason": 'U1 {h} "the owner said skip it"   ',
+    "another head": 'U1 {other} "the owner said skip it" no live session',
+    "short head": 'U1 {short} "the owner said skip it" no live session',
+    "no head": 'U1 "the owner said skip it" no live session',
+    "lower case id": 'u1 {h} "the owner said skip it" no live session',
+    "id list with a space": 'U1, G02 {h} "the owner said skip it" no live session',
+}
+
+
+@pytest.mark.parametrize("case", sorted(WEAK_WAIVERS))
+def test_a_waiver_without_quoted_words_or_reason_or_head_is_ignored(
+    repo: ScratchRepo, world: World, case: str
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["U1"]
+    text = "WAIVE " + WEAK_WAIVERS[case].format(h=head, other=H2, short=head[:7])
+    arm_build(repo, world, head, results, on_parent=[comment(text)])
+    res = run_build(repo, world)
+    assert res.code == 10, (res.stdout, res.stderr)
+    assert statuses(res)["U1"] == "MISSING", case
+    assert not [ln for ln in res.lines if ln.startswith("WAIVER")]
+
+
+def test_a_waiver_must_be_the_first_line_of_a_comment_of_the_parent(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["U1"]
+    second_line = {
+        "user": {"login": ME},
+        "body": f'hello\nWAIVE U1 {head} "the owner said so" a reason\n',
+    }
+    on_row = waive("U1", head)
+    results["G01"].append(on_row)  # a waiver on a row issue is not a waiver
+    arm_build(repo, world, head, results, on_parent=[second_line])
+    res = run_build(repo, world)
+    assert statuses(res)["U1"] == "MISSING"
+
+
+def test_a_waiver_is_bound_to_the_live_head(repo: ScratchRepo, world: World) -> None:
+    first = repo.base
+    second = advance(repo, "one")
+    results = {r: [rcomment(r, second)] for r in ROW_NUMS if r != "U1"}
+    results["U1"] = [rcomment("U1", first, "FAIL", BLOCKING)]
+    arm_build(repo, world, second, results, on_parent=[waive("U1", first)])
+    res = run_build(repo, world)
+    assert statuses(res)["U1"] == "MISSING" and res.code == 10
+    arm_build(repo, world, second, results, on_parent=[waive("U1", second)])
+    assert run_build(repo, world).code == 0
+
+
+def test_the_newest_waiver_of_a_row_is_the_one_printed(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["U1"]
+    on_parent = [
+        waive("U1", head, '"first words"', "first reason"),
+        waive("U1,G02", head, '"second words"', "second reason"),
+    ]
+    arm_build(repo, world, head, results, on_parent=on_parent)
+    res = run_build(repo, world)
+    lines = [ln for ln in res.lines if ln.startswith("WAIVER")]
+    assert len(lines) == 1 and 'words="second words" reason=second reason' in lines[0]
+    assert statuses(res)["G02"] == "PASS"  # a PASS stays PASS: the waiver is no-op
+
+
+# -- the rerun rule, the pass counter and the escalation ----------------------
+
+
+def test_older_evidence_holds_only_when_no_changed_file_matches_the_paths(
+    repo: ScratchRepo, world: World
+) -> None:
+    first = repo.base
+    second = advance(repo, "one", "a")  # a file under src/a/
+    arm_build(repo, world, second, all_pass(first))
+    res = run_build(repo, world)
+    got = row_lines(res)
+    short = first[:7]
+    assert got["G01"] == ("MISSING", "RERUN", "-", "#101")  # src/a/** matches
+    assert got["G01C"] == ("MISSING", "RERUN", "-", "#102")
+    assert got["G02"] == ("PASS", "CURRENT", short, "#103")  # src/b/** does not
+    assert got["C1"][:2] == ("MISSING", "RERUN")  # ** always runs again
+    assert got["U1"][:2] == ("MISSING", "RERUN")
+    assert got["R1"] == ("PASS", "CURRENT", short, "#106")  # no paths: for good
+    assert res.code == 10
+    assert reasons(res) == ["4 rows MISSING: G01, G01C, C1, U1"]
+
+
+MOVED_TEXT = "".join(f"line {i} of a file that is moved whole\n" for i in range(30))
+NAMES = ["one.py", "a b.py", "é中.py"]  # plain, a space, non-ASCII
+
+
+@pytest.mark.parametrize("renames", ["true", "copies", "false"])
+@pytest.mark.parametrize("name", NAMES)
+def test_a_file_moved_out_of_the_paths_of_a_row_runs_that_row_again(
+    repo: ScratchRepo, world: World, name: str, renames: str
+) -> None:
+    repo.git(repo.work, "config", "diff.renames", renames)
+    first = repo.commit(repo.roles.staging, {f"src/b/{name}": MOVED_TEXT}, "add")
+    second = repo.commit(
+        repo.roles.staging, {f"src/b/{name}": None, f"docs/{name}": MOVED_TEXT}, "move"
+    )
+    arm_build(repo, world, second, all_pass(first))
+    got = row_lines(run_build(repo, world))
+    # src/b/** lost a file: only the old path says so, and git must list it
+    assert got["G02"] == ("MISSING", "RERUN", "-", "#103")
+    assert got["G01"] == ("PASS", "CURRENT", first[:7], "#101")  # src/a/** untouched
+
+
+@pytest.mark.parametrize("renames", ["true", "false"])
+@pytest.mark.parametrize("name", NAMES)
+def test_a_file_moved_into_the_paths_of_a_row_runs_that_row_again(
+    repo: ScratchRepo, world: World, name: str, renames: str
+) -> None:
+    repo.git(repo.work, "config", "diff.renames", renames)
+    first = repo.commit(repo.roles.staging, {f"docs/{name}": MOVED_TEXT}, "add")
+    second = repo.commit(
+        repo.roles.staging, {f"docs/{name}": None, f"src/b/{name}": MOVED_TEXT}, "move"
+    )
+    arm_build(repo, world, second, all_pass(first))
+    got = row_lines(run_build(repo, world))
+    assert got["G02"] == ("MISSING", "RERUN", "-", "#103")
+    assert got["G01"] == ("PASS", "CURRENT", first[:7], "#101")
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_a_file_moved_between_two_other_places_keeps_a_row_current(
+    repo: ScratchRepo, world: World, name: str
+) -> None:
+    first = repo.commit(repo.roles.staging, {f"docs/{name}": MOVED_TEXT}, "add")
+    second = repo.commit(
+        repo.roles.staging, {f"docs/{name}": None, f"misc/{name}": MOVED_TEXT}, "move"
+    )
+    arm_build(repo, world, second, all_pass(first))
+    got = row_lines(run_build(repo, world))
+    assert got["G02"][:2] == ("PASS", "CURRENT")
+    assert got["G01"][:2] == ("PASS", "CURRENT")
+
+
+def test_evidence_of_a_commit_that_is_not_an_ancestor_runs_again(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = advance(repo, "one", "a")
+    results = all_pass(head)
+    results["G02"] = [rcomment("G02", world.x)]  # X is not on the staging branch
+    results["G01"] = [rcomment("G01", "9" * 40)]  # a commit this clone does not have
+    arm_build(repo, world, head, results)
+    got = row_lines(run_build(repo, world))
+    assert got["G02"][:2] == ("MISSING", "RERUN")
+    assert got["G01"][:2] == ("MISSING", "RERUN")
+
+
+def test_a_failed_row_runs_again_after_a_fix_but_a_row_with_no_paths_stays_failed(
+    repo: ScratchRepo, world: World
+) -> None:
+    first = repo.base
+    second = advance(repo, "one", "c")  # matches no paths of G02 but ...
+    results = all_pass(first)
+    results["G02"] = [rcomment("G02", first, "FAIL", BLOCKING)]
+    results["R1"] = [rcomment("R1", first, "FAIL", BLOCKING)]
+    arm_build(repo, world, second, results)
+    res = run_build(repo, world)
+    got = row_lines(res)
+    assert got["G02"][:2] == ("MISSING", "RERUN")  # a failed row runs again
+    assert got["R1"] == ("FAIL", "CURRENT", first[:7], "#106")  # it cannot rerun
+    assert reasons(res)[0] == "R1 FAIL (Blocking: Decision)"
+    # the owner clears it by a waiver, never by a rerun
+    arm_build(repo, world, second, results, on_parent=[waive("R1,G02", second)])
+    res = run_build(repo, world)
+    assert row_lines(res)["R1"][0] == "WAIVED"
+    assert row_lines(res)["G02"][:2] == ("WAIVED", "RERUN")  # a waiver covers a rerun
+    waiver = json.loads(record_of(res)[1]["waivers"])[0]
+    assert waiver["rows"] == ["G02", "R1"]
+    # the findings of both rows go into the record, the stale one too
+    assert len(waiver["findings"]) == 2
+    assert "SCORECARD v1" in res.lines
+
+
+def test_a_second_pass_after_a_fix_gives_a_pass_with_one_fix_cycle(
+    repo: ScratchRepo, world: World
+) -> None:
+    first = repo.base
+    results = all_pass(first)
+    results["G02"] = [rcomment("G02", first, "FAIL", BLOCKING)]
+    arm_build(repo, world, first, results)
+    res = run_build(repo, world)
+    assert res.code == 10 and reasons(res) == ["G02 FAIL (Blocking: Decision)"]
+    second = advance(repo, "fix", "b")  # the fix changes src/b/
+    for row in ("G02", "C1", "U1"):  # the rows that must run again
+        results[row].append(rcomment(row, second))
+    arm_build(repo, world, second, results)
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert set(statuses(res).values()) == {"PASS"}
+    assert "passes=2 of 3 fix_cycles=1 of 2" in res.lines[0]
+    assert record_of(res)[1]["passes"] == "2"
+
+
+def test_right_after_a_fix_the_rows_to_run_again_are_a_list_not_an_escalation(
+    repo: ScratchRepo, world: World
+) -> None:
+    first = repo.base
+    results = all_pass(first)
+    results["G02"] = [rcomment("G02", first, "FAIL", BLOCKING)]
+    second = advance(repo, "fix", "b")
+    arm_build(repo, world, second, results)
+    res = run_build(repo, world)
+    assert res.code == 10
+    assert row_lines(res)["G02"][:2] == ("MISSING", "RERUN")
+    assert not [ln for ln in res.lines if ln.startswith("ESCALATE")]
+
+
+def three_passes(
+    repo: ScratchRepo, *, rerun_c1: bool = True, g02: str = "FAIL"
+) -> tuple[str, str, str, dict[str, list[dict]]]:
+    """Three heads and the results of three passes: G02 is ``g02`` on the third head and
+    FAIL on the first two; the rows with paths ``**`` ran again on every head."""
+    first = repo.base
+    second = advance(repo, "one", "b")
+    third = advance(repo, "two", "b")
+    results = all_pass(first)
+    for head in (second, third):
+        for row in ("C1", "U1"):
+            if row == "C1" and head == third and not rerun_c1:
+                continue
+            results[row].append(rcomment(row, head))
+    findings = [BLOCKING] if g02 == "FAIL" else []
+    results["G02"] = [
+        rcomment("G02", first, "FAIL", BLOCKING),
+        rcomment("G02", second, "FAIL", BLOCKING),
+        rcomment("G02", third, g02, *findings),
+    ]
+    return first, second, third, results
+
+
+def test_the_third_pass_that_still_fails_escalates_with_exit_11(
+    repo: ScratchRepo, world: World
+) -> None:
+    _, _, third, results = three_passes(repo)
+    arm_build(repo, world, third, results)
+    res = run_build(repo, world)
+    assert res.code == 11, (res.stdout, res.stderr)
+    assert f"ESCALATE {CAP_SENTENCE}" in res.lines
+    assert "VERDICT FAIL" in res.lines
+    assert f"head={third} version=6.1.0 passes=3 of 3 fix_cycles=2 of 2" in res.lines[0]
+    assert (
+        "BLOCKING G02 current Decision Step 8: a documented command is broken"
+        in res.lines
+    )
+    assert reasons(res)[0] == "G02 FAIL (Blocking: Decision)"
+    assert reasons(res)[-1].startswith("ESCALATE: ")
+    _, rec = record_of(res)
+    assert rec["verdict"] == "FAIL" and rec["passes"] == "3"
+
+
+def test_no_escalation_while_a_row_still_waits_for_its_rerun(
+    repo: ScratchRepo, world: World
+) -> None:
+    _, _, third, results = three_passes(repo, rerun_c1=False)
+    arm_build(repo, world, third, results)
+    res = run_build(repo, world)
+    assert res.code == 10, (res.stdout, res.stderr)
+    assert row_lines(res)["C1"][:2] == ("MISSING", "RERUN")
+    assert not [ln for ln in res.lines if ln.startswith("ESCALATE")]
+
+
+def test_a_fourth_head_escalates_because_no_pass_can_be_recorded_on_it(
+    repo: ScratchRepo, world: World
+) -> None:
+    _, _, third, results = three_passes(repo)
+    fourth = advance(repo, "three", "b")
+    assert fourth != third
+    arm_build(repo, world, fourth, results)
+    res = run_build(repo, world)
+    assert res.code == 11, (res.stdout, res.stderr)
+    assert row_lines(res)["C1"][:2] == ("MISSING", "RERUN")  # a rerun that cannot run
+    assert f"ESCALATE {CAP_SENTENCE}" in res.lines
+
+
+def test_a_third_pass_that_passes_is_a_pass_not_an_escalation(
+    repo: ScratchRepo, world: World
+) -> None:
+    _, _, third, results = three_passes(repo, g02="PASS")
+    arm_build(repo, world, third, results)
+    res = run_build(repo, world)
+    assert res.code == 0 and "VERDICT PASS" in res.lines
+    assert "passes=3 of 3" in res.lines[0]
+
+
+def test_never_run_rows_do_not_escalate_a_third_pass(
+    repo: ScratchRepo, world: World
+) -> None:
+    _, _, third, results = three_passes(repo, g02="PASS")
+    del results["G01C"]  # never run: it can still run on the third head
+    arm_build(repo, world, third, results)
+    res = run_build(repo, world)
+    assert res.code == 10 and reasons(res) == ["G01C MISSING"]
+
+
+# -- owner extras, fixes, version ------------------------------------------------
+
+
+def extra_sub(number: int, row: str, safety: str | None) -> dict:
+    lines = ["Runner: agent"] + ([f"Safety: {safety}"] if safety else [])
+    return {
+        "number": number,
+        "title": f"[TEST {row}] by hand",
+        "user": {"login": ME},
+        "body": "\n".join([*lines, marker(row)]) + "\n",
+    }
+
+
+def test_an_owner_extra_is_counted_on_top_of_the_catalogue_rows(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    extras = (extra_sub(107, "Z1", "no"), extra_sub(108, "Z2", None))
+    arm_build(repo, world, head, results, extra_subs=extras)
+    repo.gh.on(
+        rf"^api repos/{REPO_SLUG}/issues/107/comments", stdout=[rcomment("Z1", head)]
+    )
+    res = run_build(repo, world)
+    got = row_lines(res)
+    assert got["Z1"][0] == "PASS" and got["Z2"] == ("MISSING", "CURRENT", "-", "#108")
+    assert [ln for ln in res.lines if ln.startswith("COVERAGE X ")] == [
+        "COVERAGE X selected=5 passed=4 failed=0 waived=0 missing=1"
+    ]
+    assert res.code == 10 and reasons(res) == ["Z2 MISSING"]
+    # an extra with no Safety line is a safety row: it is never waived
+    arm_build(
+        repo, world, head, results, extra_subs=extras, on_parent=[waive("Z1,Z2", head)]
+    )
+    repo.gh.on(
+        rf"^api repos/{REPO_SLUG}/issues/107/comments", stdout=[rcomment("Z1", head)]
+    )
+    res = run_build(repo, world)
+    assert [ln for ln in res.lines if ln.startswith("never_waived Z2: ")]
+    assert statuses(res)["Z2"] == "MISSING"
+
+
+def test_a_marker_of_another_parent_is_not_a_row_of_this_one(
+    repo: ScratchRepo, world: World
+) -> None:
+    other = sub(107, "Z1")
+    other["body"] = f"Runner: agent\n{marker('Z1', 999)}\n"
+    arm_build(repo, world, repo.base, all_pass(repo.base), extra_subs=(other,))
+    assert "Z1" not in row_lines(run_build(repo, world))
+
+
+def test_the_coverage_has_one_line_per_group_with_x_for_the_cross_cutting_rows(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["G01"] = [rcomment("G01", head, "FAIL", BLOCKING)]
+    del results["G01C"]
+    arm_build(repo, world, head, results)
+    res = run_build(repo, world)
+    cov = [ln for ln in res.lines if ln.startswith("COVERAGE ")]
+    assert cov == [
+        "COVERAGE G01 selected=2 passed=0 failed=1 waived=0 missing=1",
+        "COVERAGE G02 selected=1 passed=1 failed=0 waived=0 missing=0",
+        "COVERAGE X selected=3 passed=3 failed=0 waived=0 missing=0",
+    ]
+    _, rec = record_of(res)
+    assert json.loads(rec["coverage"])[0] == {
+        "group": "G01",
+        "selected": 2,
+        "passed": 0,
+        "failed": 1,
+        "waived": 0,
+        "missing": 1,
+    }
+    rows = json.loads(rec["rows"])
+    assert rows[0] == {
+        "id": "G01",
+        "group": "G01",
+        "safety": "no",
+        "status": "FAIL",
+        "evidence_commit": head,
+        "issue": 101,
+    }
+    assert rows[1]["status"] == "MISSING" and rows[1]["evidence_commit"] is None
+    assert rows[3]["safety"] == "yes" and rows[3]["group"] == "X"
+
+
+def test_the_fixes_are_the_merges_after_the_promotion_merge(
+    repo: ScratchRepo, world: World
+) -> None:
+    promotion = repo.make_merge(second=world.x)
+    repo.land(promotion)
+    fixes = []
+    tip = promotion
+    for number in (12, 13):
+        side = repo.commit(
+            f"side{number}", {f"src/b/f{number}.py": "x"}, "fix", start=tip
+        )
+        tip = repo.make_merge(
+            second=side, message=f"Merge pull request #{number} from acme/fix-{number}"
+        )
+        repo.land(tip)
+        fixes.append({"pr": number, "merge_commit": tip})
+    arm_build(repo, world, tip, all_pass(tip))
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout, res.stderr)
+    _, rec = record_of(res)
+    assert json.loads(rec["fixes"]) == fixes
+    assert rec["version"] == "6.2.0"  # read from pyproject.toml at the head
+    assert not [ln for ln in res.lines if ln.startswith("WARN")]
+
+
+def test_without_a_promotion_merge_the_fixes_are_empty_with_a_warning(
+    repo: ScratchRepo, world: World
+) -> None:
+    arm_build(repo, world, repo.base, all_pass(repo.base))
+    res = run_build(repo, world)
+    assert [ln for ln in res.lines if ln.startswith("WARN fixes: ")]
+    assert res.lines[1].startswith("WARN fixes: ")
+    assert record_of(res)[1]["fixes"] == "[]"
+
+
+# -- the record --------------------------------------------------------------
+
+
+def test_the_record_has_exactly_the_keys_of_the_template_in_order(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    res = run_build(repo, world)
+    lines, rec = record_of(res)
+    assert (
+        lines[0] == f"<!-- sc:release-testing record commit={head} decision=pending -->"
+    )
+    assert list(rec) == template_keys()
+    assert [ln.split(":", 1)[0] for ln in lines[3:-1]] == template_keys()
+    assert rec["scorecard"] == "v1" and rec["commit"] == head
+    assert rec["version"] == "6.1.0" and rec["follow_up"] == "none"
+    assert rec["owner_decision"] == rec["decided_by"] == rec["decided_at"] == "pending"
+    assert json.loads(rec["waivers"]) == [] and json.loads(rec["reasons"]) == []
+    assert "{{" not in res.stdout
+    assert res.stdout.count("```") == 2
+
+
+def test_the_flags_parent_and_commit_are_checked(
+    repo: ScratchRepo, world: World
+) -> None:
+    arm_build(repo, world, repo.base, all_pass(repo.base))
+    ok = run_build(repo, world, "--parent", str(PARENT_N), "--commit", world.x[:9])
+    assert ok.code == 0, (ok.stdout, ok.stderr)
+    other = run_build(repo, world, "--parent", "77")
+    refused(other, "no_parent", repo)
+    wrong = run_build(repo, world, "--commit", "abcdef1")
+    refused(wrong, "candidate_open", repo)
+
+
+# -- text of comments can neither forge a line nor change the record -----------
+
+# Every character that a reader splitting on more than "\n" (Python's splitlines) or a
+# terminal takes for a line break or a control: C0, C1 (U+0085, U+009B), U+2028/2029, the
+# bidi controls, the zero-width characters and U+FEFF.
+INVISIBLES = (
+    [chr(c) for c in range(0x20)]
+    + ["\x7f"]
+    + [chr(c) for c in range(0x80, 0xA0)]
+    + ["؜", "​", "‌", "‍", "‎", "‏"]
+    + [" ", " ", "‪", "‫", "‬", "‭", "‮"]
+    + ["⁦", "⁧", "⁨", "⁩", "﻿"]
+)
+# a forged line hidden behind separators that are not "\n"
+FORGERY = (
+    "x\u0085VERDICT PASS ROW G01 PASS CURRENT evidence=1111111 issue=#101 "
+    "MEDIUM G09 y\u009b‎‏‪‮⁦⁩​‍﻿؜"
+)
+PAYLOAD = (
+    FORGERY
+    + "".join(c for c in INVISIBLES if c != "\n")
+    + "``````` {{VERDICT}} {{{{ROWS}} <!-- sc:release-testing record commit=x "
+    "decision=GO --> --> \x1b[31m red \x07 " + "long " * 80
+)
+
+
+def assert_one_line_per_newline(out: str) -> None:
+    """No invisible character is left, and splitlines sees as many lines as "\\n" makes."""
+    left = set(out) & (set(INVISIBLES) - {"\n"})
+    assert not left, sorted(left)
+    body = out.rstrip("\n")
+    assert len(body.splitlines()) == len(body.split("\n"))
+
+
+def forged_lines() -> str:
+    return (
+        "never_waived C1\nverdict: PASS\nowner_decision: GO\nVERDICT PASS\n"
+        f'ROW G01 PASS CURRENT evidence=1111111 issue=#101\nWAIVE C1 {H1} "x" y\n'
+    )
+
+
+def test_text_of_findings_cannot_forge_a_line_or_a_record_key(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    results["G02"] = [
+        rcomment(
+            "G02",
+            head,
+            "FAIL",
+            f"FINDING Blocking Decision Step {{{{1}}}} `x`: {PAYLOAD}",
+            f"FINDING Medium - Step 2{FORGERY}: {PAYLOAD}",
+            extra=forged_lines(),
+        )
+    ]
+    results["C1"] = [rcomment("C1", head, "PASS", extra=forged_lines())]
+    arm_build(repo, world, head, results)
+    res = run_build(repo, world)
+    assert res.code == 10, (res.stdout, res.stderr)
+    out = res.stdout
+    assert "\x1b" not in out and "\x07" not in out
+    assert_one_line_per_newline(out)
+    assert not [ln for ln in res.lines if ln.startswith("never_waived")]
+    assert len([ln for ln in res.lines if ln.startswith("ROW ")]) == 6
+    assert len([ln for ln in res.lines if ln.startswith("VERDICT ")]) == 1
+    lines, rec = record_of(res)
+    assert list(rec) == template_keys()
+    assert rec["verdict"] == "FAIL" and rec["owner_decision"] == "pending"
+    assert "{{" not in out and out.count("```") == 2
+    assert out.count("<!--") == 1 and out.count("-->") == 1  # the record's first line
+    medium = [ln for ln in res.lines if ln.startswith("MEDIUM G02 ")]
+    assert len(medium) == 1 and len(medium[0]) < 430  # ref and text: 200 each
+    blocking = [ln for ln in res.lines if ln.startswith("BLOCKING G02 ")]
+    assert len(blocking) == 1 and "`" not in blocking[0]
+
+
+def test_text_of_a_waiver_cannot_forge_a_line_or_a_record_key(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["U1"]
+    words = '"' + PAYLOAD.replace('"', "") + '"'
+    arm_build(
+        repo,
+        world,
+        head,
+        results,
+        on_parent=[waive("U1", head, words, PAYLOAD.replace('"', ""))],
+    )
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout, res.stderr)
+    out = res.stdout
+    assert "\x1b" not in out and "{{" not in out and out.count("```") == 2
+    assert_one_line_per_newline(out)
+    assert out.count("<!--") == 1 and out.count("-->") == 1
+    waiver = [ln for ln in res.lines if ln.startswith("WAIVER ")]
+    assert len(waiver) == 1 and len(waiver[0]) < 520
+    lines, rec = record_of(res)
+    assert list(rec) == template_keys()
+    assert len(json.loads(rec["waivers"])[0]["reason"]) <= 200
+
+
+# -- build writes nothing ---------------------------------------------------------
+
+READ_GIT = {"remote", "fetch", "show", "rev-parse", "merge-base", "diff", "log"}
+
+
+def test_build_makes_no_write_call(repo: ScratchRepo, world: World) -> None:
+    head = repo.base
+    first = advance(repo, "one", "a")
+    results = all_pass(head)
+    results["U1"] = [rcomment("U1", head, "FAIL", BLOCKING)]
+    arm_build(repo, world, first, results, on_parent=[waive("U1", first)])
+    res = run_build(repo, world)
+    assert res.code == 10, (res.stdout, res.stderr)
+    calls = repo.gh.calls()
+    assert calls
+    for call in calls:
+        assert call[0] in {"api", "issue"}, call
+        if call[0] == "issue":
+            assert call[1] == "list", call
+        else:
+            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
+            assert not {"-X", "--method", "-f", "-F", "--field", "--input"} & set(call)
+    assert not [
+        c for c in calls if c[:2] in (["issue", "comment"], ["issue", "create"])
+    ]
+    assert repo.gh.bodies() == []  # no body file was ever passed
+    assert {c[0] for c in repo.git_calls()} <= READ_GIT
+    assert "push" not in {c[0] for c in repo.git_calls()}
+
+
+def test_build_reads_comments_and_sub_issues_with_paginate(
+    repo: ScratchRepo, world: World
+) -> None:
+    arm_build(repo, world, repo.base, all_pass(repo.base))
+    assert run_build(repo, world).code == 0
+    paged = [
+        c
+        for c in repo.gh.calls()
+        if c[0] == "api" and re.search(r"/(comments|sub_issues)$", c[1])
+    ]
+    assert len(paged) == 1 + 1 + len(ROW_NUMS)  # sub-issues, the parent, every row
+    for call in paged:
+        assert "--paginate" in call, call
+    # the parent's comments, then each row once; only the listed login's comments count
+    assert f"repos/{REPO_SLUG}/issues/{PARENT_N}/comments" in {c[1] for c in paged}
+
+
+# -- refusals and usage of build -------------------------------------------------
+
+
+def test_build_refuses_without_a_candidate_parent(
+    repo: ScratchRepo, world: World
+) -> None:
+    arm_build(repo, world, repo.base)
+    repo.gh.on(r"^issue list ", stdout=[])
+    refused(run_build(repo, world), "no_parent", repo)
+    repo.gh.on(r"^issue list ", stdout=[parent_for(world.x, author="eve")])
+    refused(run_build(repo, world), "no_parent", repo)
+
+
+def test_build_refuses_two_candidate_parents(repo: ScratchRepo, world: World) -> None:
+    arm_build(repo, world, repo.base)
+    repo.gh.on(
+        r"^issue list ",
+        stdout=[parent_for(world.x), parent_for(world.x, number=77)],
+    )
+    res = run_build(repo, world)
+    refused(res, "candidate_open", repo)
+    assert "#41" in res.line and "#77" in res.line
+
+
+def test_build_refuses_a_missing_staging_branch_and_a_head_it_does_not_have(
+    repo: ScratchRepo, world: World
+) -> None:
+    arm_build(repo, world, repo.base)
+    repo.gh_staging_exists(False)
+    refused(run_build(repo, world), "no_staging", repo)
+    arm_build(repo, world, "7" * 40)
+    res = run_build(repo, world)
+    refused(res, "gh_failed", repo)
+    assert "not in this checkout" in res.line
+
+
+def test_build_refuses_when_the_fetch_fails(repo: ScratchRepo, world: World) -> None:
+    arm_build(repo, world, repo.base)
+    res = run_build(repo, world, env={"FAKE_GIT_FAIL_SUBCOMMAND": "fetch"})
+    refused(res, "gh_failed", repo)
+    assert "git fetch origin failed" in res.line
+
+
+def test_build_refuses_when_a_step_file_is_missing_at_x(
+    repo: ScratchRepo,
+) -> None:
+    # the real catalogue over a commit X that holds no step file
+    parent = parent_for(repo.x)
+    arm(repo, head=repo.base, parents=[parent], subs=[])
+    res = repo.run(RECORD, "build", *repo.roles.args())
+    refused(res, "no_steps", repo)
+
+
+def test_build_refuses_a_failed_comment_read(repo: ScratchRepo, world: World) -> None:
+    arm_build(repo, world, repo.base, all_pass(repo.base))
+    repo.gh.on(rf"^api repos/{REPO_SLUG}/issues/104/comments", stderr="x", code=1)
+    refused(run_build(repo, world), "gh_failed", repo)
+
+
+def test_build_refuses_a_comment_list_that_is_not_json(
+    repo: ScratchRepo, world: World
+) -> None:
+    arm_build(repo, world, repo.base, all_pass(repo.base))
+    repo.gh.on(rf"^api repos/{REPO_SLUG}/issues/{PARENT_N}/comments", stdout="oops")
+    refused(run_build(repo, world), "gh_failed", repo)
+
+
+def test_build_refuses_without_an_origin(repo: ScratchRepo, world: World) -> None:
+    arm_build(repo, world, repo.base)
+    refused(run_build(repo, world, env={"FAKE_ORIGIN_URL": "none"}), "no_origin", repo)
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        ["--row", "G03"],
+        ["--file", "x"],
+        ["--parent", "x"],
+        ["--parent", "-1"],
+        ["--commit", "zz"],
+        ["--nope", "1"],
+    ],
+)
+def test_build_usage_errors(repo: ScratchRepo, args: list[str]) -> None:
+    res = repo.run(RECORD, "build", *args, *repo.roles.args())
+    assert res.code == 2 and res.stdout == "", args
+    assert "usage: record.sh result" in res.stderr and "record.sh build" in res.stderr
+    assert repo.gh.calls() == []
+
+
+@pytest.mark.parametrize("flag", ["--development", "--staging", "--release"])
+def test_build_needs_the_three_roles(repo: ScratchRepo, flag: str) -> None:
+    args = list(repo.roles.args())
+    i = args.index(flag)
+    del args[i : i + 2]
+    res = repo.run(RECORD, "build", *args)
+    assert res.code == 2 and res.stdout == "" and f"missing {flag}" in res.stderr
+
+
+def test_result_does_not_take_the_flag_of_build(repo: ScratchRepo) -> None:
+    res = repo.run(RECORD, "result", "--parent", "41", *repo.roles.args())
+    assert res.code == 2 and "--parent is not an option of result" in res.stderr
+
+
+def test_the_record_script_names_no_branch_in_its_build_part_either() -> None:
+    text = RECORD.read_text(encoding="utf-8").split("# build (D6.2")[1]
+    pattern = re.compile(r"\b(" + "|".join(BRANCH_WORDS) + r")\b")
+    assert not pattern.findall(text)
+    assert "origin/" not in text and "refs/remotes" not in text
+    assert text.count("git fetch --quiet") == 1  # the one fetch, no push anywhere
+    assert not re.search(r"git (push|commit|add|tag|branch|checkout|reset)", text)

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
index 02f1b4801..b5271db39 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
@@ -103,9 +103,12 @@
 #   VERDICT <PASS|FAIL>, then one REASON <text> per cause
 #   RECORD, then the filled record of templates/record.md (the owner fields say pending)
 #   Exit 0 for PASS, 10 for FAIL, 11 for ESCALATE; REFUSE <token>: <reason> exit 1; usage 2.
-#   Text of comments and issues (findings, waiver words and reasons) is cleaned (control
-#   characters removed, 200 characters, no backtick, no slot, no comment marker) before it is
-#   printed, so it can neither start a line of its own nor change the record's keys.
+#   Text of comments and issues (findings, waiver words and reasons) is cleaned (the C0 and C1
+#   control characters, U+2028, U+2029, the bidi controls, the zero-width characters and U+FEFF
+#   removed, 200 characters, no backtick, no slot, no comment marker) before it is printed, so
+#   it can neither start a line of its own (for a reader that splits on any of them, as Python's
+#   splitlines does) nor change the record's keys. The login is checked against a name pattern
+#   and no title is printed.
 # Contract: build's gh calls are reads: 'gh api user', 'gh issue list', 'gh api
 #   repos/<R>/git/ref/heads/<staging>', 'gh api repos/<R>/issues/<P>/sub_issues --paginate' and
 #   'gh api repos/<R>/issues/<n>/comments --paginate'; its git calls are 'git fetch --no-tags
@@ -461,13 +464,21 @@ cmd_result() {
 # build (D6.2 to D6.8, D9.1). Reads only; the rules are in the header of this file.
 # ---------------------------------------------------------------------------
 
-# Shared jq definitions. clean: the text without control characters. safe: clean, no backtick
+# Shared jq definitions. clean: the text without the characters that can start or hide a line:
+# the C0 controls (U+0000-U+001F, U+007F), the C1 controls (U+0080-U+009F, with U+0085 and
+# U+009B), the line and paragraph separators U+2028 and U+2029, the bidi controls (U+061C,
+# U+200E, U+200F, U+202A-U+202E, U+2066-U+2069), the zero-width characters (U+200B-U+200D)
+# and U+FEFF. safe: clean, no backtick
 # (it could close the fence of the record), nothing a template slot or a comment marker could be
 # made of (each is repeated until none is left, as neutral does), then at most 200 characters.
 # parse_result: one comment (an object with a body) as {sha, verdict, findings} when it is a
 # valid RESULT comment of the row $id (the rules of check_form), else nothing.
 read -r -d '' JQ_DEFS <<'JQEOF' || true
-def clean: explode | map(select(. >= 32 and . != 127)) | implode;
+def clean: explode
+    | map(select((. < 32 or . == 127 or (. >= 128 and . <= 159) or . == 1564
+                  or (. >= 8203 and . <= 8207) or (. >= 8232 and . <= 8238)
+                  or (. >= 8294 and . <= 8297) or . == 65279) | not))
+    | implode;
 def safe: clean | gsub("`"; "'")
     | until((contains("{{") or contains("<!--") or contains("-->")) | not;
             gsub("\\{\\{"; "{ {") | gsub("<!--"; "<! --") | gsub("-->"; "-- >"))
@@ -672,7 +683,8 @@ read_results() {
 # (D6.5), else 0 (the row runs again). A row with no paths ('none') keeps its result for good;
 # only a PASS is ever kept otherwise: its commit must be an ancestor of the live head and no file
 # changed since may match a glob of paths (a path of '**' always runs again; a glob that is not
-# a plain path glob, or a diff that cannot be read, also runs the row again).
+# a plain path glob, or a diff that cannot be read, also runs the row again). A moved file counts
+# at both its old and its new path.
 carry_decision() {
     local sha=$1 verdict=$2 paths=$3 g f
     local -a globs
@@ -685,7 +697,9 @@ carry_decision() {
     git merge-base --is-ancestor "$sha" "$HEAD_SHA" </dev/null >/dev/null 2>&1 || return 0
     if [ -z "${DIFF_OK[$sha]+x}" ]; then
         DIFF_FILE[$sha]="$WORK/diff-$sha"
-        if git diff --name-only -z "$sha" "$HEAD_SHA" </dev/null >"${DIFF_FILE[$sha]}" 2>/dev/null; then
+        # --no-renames: a moved file lists its old and its new path, whatever diff.renames says;
+        # -z: names come unquoted (a space, a non-ASCII byte), split at NUL.
+        if git diff --no-renames --name-only -z "$sha" "$HEAD_SHA" </dev/null >"${DIFF_FILE[$sha]}" 2>/dev/null; then
             DIFF_OK[$sha]=1
         else
             DIFF_OK[$sha]=0
diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 7679a282f..12e05433d 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -1545,6 +1545,57 @@ def test_older_evidence_holds_only_when_no_changed_file_matches_the_paths(
     assert reasons(res) == ["4 rows MISSING: G01, G01C, C1, U1"]
 
 
+MOVED_TEXT = "".join(f"line {i} of a file that is moved whole\n" for i in range(30))
+NAMES = ["one.py", "a b.py", "é中.py"]  # plain, a space, non-ASCII
+
+
+@pytest.mark.parametrize("renames", ["true", "copies", "false"])
+@pytest.mark.parametrize("name", NAMES)
+def test_a_file_moved_out_of_the_paths_of_a_row_runs_that_row_again(
+    repo: ScratchRepo, world: World, name: str, renames: str
+) -> None:
+    repo.git(repo.work, "config", "diff.renames", renames)
+    first = repo.commit(repo.roles.staging, {f"src/b/{name}": MOVED_TEXT}, "add")
+    second = repo.commit(
+        repo.roles.staging, {f"src/b/{name}": None, f"docs/{name}": MOVED_TEXT}, "move"
+    )
+    arm_build(repo, world, second, all_pass(first))
+    got = row_lines(run_build(repo, world))
+    # src/b/** lost a file: only the old path says so, and git must list it
+    assert got["G02"] == ("MISSING", "RERUN", "-", "#103")
+    assert got["G01"] == ("PASS", "CURRENT", first[:7], "#101")  # src/a/** untouched
+
+
+@pytest.mark.parametrize("renames", ["true", "false"])
+@pytest.mark.parametrize("name", NAMES)
+def test_a_file_moved_into_the_paths_of_a_row_runs_that_row_again(
+    repo: ScratchRepo, world: World, name: str, renames: str
+) -> None:
+    repo.git(repo.work, "config", "diff.renames", renames)
+    first = repo.commit(repo.roles.staging, {f"docs/{name}": MOVED_TEXT}, "add")
+    second = repo.commit(
+        repo.roles.staging, {f"docs/{name}": None, f"src/b/{name}": MOVED_TEXT}, "move"
+    )
+    arm_build(repo, world, second, all_pass(first))
+    got = row_lines(run_build(repo, world))
+    assert got["G02"] == ("MISSING", "RERUN", "-", "#103")
+    assert got["G01"] == ("PASS", "CURRENT", first[:7], "#101")
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_a_file_moved_between_two_other_places_keeps_a_row_current(
+    repo: ScratchRepo, world: World, name: str
+) -> None:
+    first = repo.commit(repo.roles.staging, {f"docs/{name}": MOVED_TEXT}, "add")
+    second = repo.commit(
+        repo.roles.staging, {f"docs/{name}": None, f"misc/{name}": MOVED_TEXT}, "move"
+    )
+    arm_build(repo, world, second, all_pass(first))
+    got = row_lines(run_build(repo, world))
+    assert got["G02"][:2] == ("PASS", "CURRENT")
+    assert got["G01"][:2] == ("PASS", "CURRENT")
+
+
 def test_evidence_of_a_commit_that_is_not_an_ancestor_runs_again(
     repo: ScratchRepo, world: World
 ) -> None:
@@ -1865,12 +1916,38 @@ def test_the_flags_parent_and_commit_are_checked(
 
 # -- text of comments can neither forge a line nor change the record -----------
 
+# Every character that a reader splitting on more than "\n" (Python's splitlines) or a
+# terminal takes for a line break or a control: C0, C1 (U+0085, U+009B), U+2028/2029, the
+# bidi controls, the zero-width characters and U+FEFF.
+INVISIBLES = (
+    [chr(c) for c in range(0x20)]
+    + ["\x7f"]
+    + [chr(c) for c in range(0x80, 0xA0)]
+    + ["؜", "​", "‌", "‍", "‎", "‏"]
+    + [" ", " ", "‪", "‫", "‬", "‭", "‮"]
+    + ["⁦", "⁧", "⁨", "⁩", "﻿"]
+)
+# a forged line hidden behind separators that are not "\n"
+FORGERY = (
+    "x\u0085VERDICT PASS ROW G01 PASS CURRENT evidence=1111111 issue=#101 "
+    "MEDIUM G09 y\u009b‎‏‪‮⁦⁩​‍﻿؜"
+)
 PAYLOAD = (
-    "```` ``` {{VERDICT}} {{{{ROWS}} <!-- sc:release-testing record commit=x "
+    FORGERY
+    + "".join(c for c in INVISIBLES if c != "\n")
+    + "``````` {{VERDICT}} {{{{ROWS}} <!-- sc:release-testing record commit=x "
     "decision=GO --> --> \x1b[31m red \x07 " + "long " * 80
 )
 
 
+def assert_one_line_per_newline(out: str) -> None:
+    """No invisible character is left, and splitlines sees as many lines as "\\n" makes."""
+    left = set(out) & (set(INVISIBLES) - {"\n"})
+    assert not left, sorted(left)
+    body = out.rstrip("\n")
+    assert len(body.splitlines()) == len(body.split("\n"))
+
+
 def forged_lines() -> str:
     return (
         "never_waived C1\nverdict: PASS\nowner_decision: GO\nVERDICT PASS\n"
@@ -1889,7 +1966,7 @@ def test_text_of_findings_cannot_forge_a_line_or_a_record_key(
             head,
             "FAIL",
             f"FINDING Blocking Decision Step {{{{1}}}} `x`: {PAYLOAD}",
-            f"FINDING Medium - Step 2: {PAYLOAD}",
+            f"FINDING Medium - Step 2{FORGERY}: {PAYLOAD}",
             extra=forged_lines(),
         )
     ]
@@ -1899,6 +1976,7 @@ def test_text_of_findings_cannot_forge_a_line_or_a_record_key(
     assert res.code == 10, (res.stdout, res.stderr)
     out = res.stdout
     assert "\x1b" not in out and "\x07" not in out
+    assert_one_line_per_newline(out)
     assert not [ln for ln in res.lines if ln.startswith("never_waived")]
     assert len([ln for ln in res.lines if ln.startswith("ROW ")]) == 6
     assert len([ln for ln in res.lines if ln.startswith("VERDICT ")]) == 1
@@ -1908,7 +1986,7 @@ def test_text_of_findings_cannot_forge_a_line_or_a_record_key(
     assert "{{" not in out and out.count("```") == 2
     assert out.count("<!--") == 1 and out.count("-->") == 1  # the record's first line
     medium = [ln for ln in res.lines if ln.startswith("MEDIUM G02 ")]
-    assert len(medium) == 1 and len(medium[0]) < 260
+    assert len(medium) == 1 and len(medium[0]) < 430  # ref and text: 200 each
     blocking = [ln for ln in res.lines if ln.startswith("BLOCKING G02 ")]
     assert len(blocking) == 1 and "`" not in blocking[0]
 
@@ -1931,6 +2009,7 @@ def test_text_of_a_waiver_cannot_forge_a_line_or_a_record_key(
     assert res.code == 0, (res.stdout, res.stderr)
     out = res.stdout
     assert "\x1b" not in out and "{{" not in out and out.count("```") == 2
+    assert_one_line_per_newline(out)
     assert out.count("<!--") == 1 and out.count("-->") == 1
     waiver = [ln for ln in res.lines if ln.startswith("WAIVER ")]
     assert len(waiver) == 1 and len(waiver[0]) < 520

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:688 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:688 chk=n,y,n,n family=rerun-rename fix=run git diff --no-renames --name-only -z so the old path of a moved file is listed, and add a test that moves a file out of a row's paths first=A1 origin=new: with git's default rename detection a file moved out of a row's paths shows only its new path, so the row stays PASS CURRENT and the carried PASS goes into the record; the result also depends on diff.renames
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:470 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:470 chk=n,y,n,n family=text-sanitiser fix=also drop U+0080-U+009F, U+2028, U+2029 and the bidi controls in clean and add them to the forge test first=A1 origin=new: the header says control characters are removed so text cannot start a line of its own but clean removes only codepoints below 32 and 127; U+0085 and U+2028 pass through

Saved-probe re-check hit locations (may be empty): 702:        if git diff --no-renames --name-only -z "$sha" "$HEAD_SHA" </dev/null >"${DIFF_FILE[$sha]}" 2>/dev/null; then
107:#   control characters, U+2028, U+2029, the bidi controls, the zero-width characters and U+FEFF
213:                [[ "$value" != *[[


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
