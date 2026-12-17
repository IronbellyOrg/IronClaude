6fdc516f81a92596e8c51a65e7dd1f60bc787c01
Review one task for spec compliance.

Task brief: ## Task 13: Create record.sh with the result subcommand

Depends on: Task 6

Covers D6.1, D6.3 and D12 item 1. Create `scripts/record.sh` with `result --row <id> --file <f> --commit <sha> --development <role value> --staging <role value> --release <role value>`: validate the first line `RESULT <id> <40-hex> PASS|FAIL|SKIP` and the finding lines `FINDING <Blocking|Medium|Note> <Decision|Missing|Safety|-> <step ref>: <text>`, refusing with `bad_form` (no valid first line; PASS with a Blocking finding; FAIL with no Blocking finding; a finding without a grade; a Blocking one without a basis), `safety_floor` (a FAIL of a safety row with a finding graded below Blocking), `stale_head` (the commit is not the live staging head), `secret_found` (run `~/.claude/skills/sc-issue-protocol/scripts/comment_scan.py --file <f>` through `uv run --no-project python`, plus an own environment-dump test: three or more `NAME=value` lines of usual variable names or any `ANTHROPIC_API_KEY=` or `GH_TOKEN=` line) and `pass_cap` (a result on a fourth head), posting nothing on a refusal and otherwise posting one comment on the row's issue. Create `tests/skills/test_release_testing_record.py`.

Acceptance criteria:
- A test per refusal token and one for a posted comment, using the fake `gh`.
- A test shows a fake `ghp_` token of 36 characters and an `ANTHROPIC_API_KEY=` line are both refused and the output never prints the secret text.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: 6fdc516f81a92596e8c51a65e7dd1f60bc787c01
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
new file mode 100755
index 000000000..efd2265a4
--- /dev/null
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
@@ -0,0 +1,368 @@
+#!/bin/bash
+# record.sh: the evidence of a release candidate: post one result comment on a row's issue.
+#
+# Usage   : record.sh result --row <id> --file <f> --commit <sha> --development <role value>
+#                            --staging <role value> --release <role value>
+# Roles   : the three role arguments have no default and no file path; a missing one is a
+#           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
+#           file); this script never reads it and types no branch name. The remote is the
+#           typed word origin; <R> (owner/repo) is read from the URL of origin.
+#
+# RESULT (D6.1, D6.3): the session writes the evidence into <f> and this script posts it as
+#   ONE comment on the issue of the row, only after every check passed. The file is copied
+#   first and every check and the post use the copy. The file is:
+#       line 1   RESULT <id> <40-hex commit> PASS|FAIL|SKIP        (<id> = --row, the commit
+#                starts with --commit)
+#       then     free text (who ran it, where, each command with its exit code and a path)
+#       and      zero or more finding lines
+#                FINDING <Blocking|Medium|Note> <Decision|Missing|Safety|-> <step ref>: <text>
+#                (the step ref holds no colon; a Blocking finding names its basis, which is
+#                Decision, Missing or Safety, never -).
+#   Refusals, in this order, each printing 'REFUSE <token>: <reason>' and exit 1, with nothing
+#   posted:
+#     bad_form      no valid first line; the id or the commit differs from --row or --commit;
+#                   a PASS with a Blocking finding; a FAIL with no Blocking finding; a FINDING
+#                   line with no valid grade, a Blocking one with no basis, or one of another
+#                   shape. A refusal names a line number, never the text of the file.
+#     safety_floor  a FAIL of a safety row (the safety column of templates/catalogue.md is
+#                   'yes') that holds a finding graded below Blocking.
+#     secret_found  comment_scan.py --file <copy> (the issue skill's scan, run through
+#                   'uv run --no-project python') finds secret-like text, or this script's own
+#                   test finds an environment dump: three or more NAME=value lines of usual
+#                   variable names, or any ANTHROPIC_API_KEY= or GH_TOKEN= text. Only the
+#                   kind is printed, never the text.
+#     stale_head    the commit is not the live head of the staging branch (read with
+#                   gh api repos/<R>/git/ref/heads/<staging>).
+#     pass_cap      the commit is a fourth head: three other heads already hold a PASS or FAIL
+#                   result of the candidate (D6.6: a pass is one staging head with at least
+#                   one valid result, counted over every row issue of the parent, from the
+#                   comments of the parent's author only; a SKIP is no result).
+#   Other tokens (not in the design's five): no_parent (no open candidate parent of the
+#     running login), candidate_open (two), no_row (the row has no issue under the parent),
+#     scan_failed (the scan cannot run), no_staging, git_old gh_failed no_origin (generic).
+# Output  : one stdout line on success, exit 0:
+#   POSTED <id> #<n> <PASS|FAIL|SKIP> <40-hex commit>
+#   REFUSE <token>: <reason>                         exit 1
+#   usage text on stderr only                        exit 2
+# Contract: result writes one comment through 'gh issue comment <n> --repo <R> --body-file
+#   <copy>' and nothing else. Its other gh calls are reads: 'gh api user', 'gh issue list',
+#   'gh api repos/<R>/git/ref/heads/<staging>', 'gh api repos/<R>/issues/<P>/sub_issues
+#   --paginate', 'gh api repos/<R>/issues/<n>/comments --paginate'. It reads no stdin.
+# Test-only: the environment variable RELEASE_TESTING_COMMENT_SCAN_SCRIPT replaces the search
+#   for comment_scan.py (the installed copy under ~/.claude/skills/sc-issue-protocol/scripts/
+#   first, then the project .claude/skills/sc-issue-protocol/scripts/ copy). It is read from
+#   the environment only and exists for the tests.
+#
+# Reuse   : file-tests.sh is sourced (it runs its dispatcher only when executed): this script
+#           takes from it usage_error's convention, refuse, origin_repo, need_set, clip,
+#           make_work, catalogue_rows, find_candidates (the open candidate parent of the
+#           running login, author-filtered) and read_subs and found_number (the row marker
+#           lookup). usage_error and parse_flags are defined again below with this script's
+#           own flag list and usage text (a small duplicated block, as file-tests.sh did).
+
+set -u -o pipefail
+
+SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
+if [ ! -f "$SELF_DIR/file-tests.sh" ]; then
+    printf 'record.sh: file-tests.sh is missing next to this script\n' >&2
+    exit 2
+fi
+# shellcheck source=file-tests.sh
+. "$SELF_DIR/file-tests.sh"
+
+ROW_ARG=""
+FILE_ARG=""
+COMMENT=""      # the private copy of the file: what is checked and what is posted
+RES_ID=""
+RES_SHA=""
+RES_VERDICT=""
+HAS_BLOCKING=0
+HAS_LOWER=0     # a finding graded below Blocking
+SCAN=""
+HEAD_SHA=""
+ROW_N=""
+
+FIRST_RE='^RESULT ([A-Z][0-9A-Za-z]*) ([0-9a-f]{40}) (PASS|FAIL|SKIP)$'
+FINDING_RE='^FINDING ([^ ]+) ([^ ]+) ([^:]+): (.+)$'
+# Usual names of an environment dump, and names that end like a credential.
+ENV_RE='^(export )?(PATH|HOME|USER|LOGNAME|SHELL|PWD|OLDPWD|LANG|LC_[A-Z_]+|TERM|HOSTNAME|EDITOR|VISUAL|TMPDIR|SHLVL|DISPLAY|XDG_[A-Z_]+|[A-Z][A-Z0-9_]*(_KEY|_TOKEN|_SECRET|_PASSWORD))='
+SECRET_RE='(ANTHROPIC_API_KEY|GH_TOKEN)='
+
+# ---------------------------------------------------------------------------
+# Helpers (usage_error and parse_flags replace the ones of file-tests.sh)
+# ---------------------------------------------------------------------------
+
+usage_error() {
+    printf 'record.sh: %s\n' "$1" >&2
+    printf '%s\n' \
+        'usage: record.sh result --row <id> --file <f> --commit <sha> --development <role value> --staging <role value> --release <role value>' >&2
+    exit 2
+}
+
+# parse_flags <allowed names, space separated> <args...>: fills ROW_ARG FILE_ARG COMMIT DEV STG REL.
+parse_flags() {
+    local allowed=" $1 " name value
+    shift
+    while [ $# -gt 0 ]; do
+        case "$1" in
+            --development | --staging | --release | --commit | --row | --file) ;;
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
+            row)
+                [[ "$value" =~ ^[A-Z][0-9A-Za-z]*$ ]] || usage_error "--row needs a catalogue row id (for example G03 or A4)"
+                ;;
+            file)
+                [[ "$value" != -* ]] || usage_error "--file needs a file path"
+                [[ "$value" != *[[:cntrl:]]* ]] || usage_error "--file holds a control character"
+                ;;
+        esac
+        case "$name" in
+            development) DEV=$value ;;
+            staging) STG=$value ;;
+            release) REL=$value ;;
+            commit) COMMIT=$value ;;
+            row) ROW_ARG=$value ;;
+            file) FILE_ARG=$value ;;
+        esac
+        shift 2
+    done
+}
+
+# snapshot_file: COMMENT = a private copy of --file; every later step uses the copy.
+snapshot_file() {
+    [ -f "$FILE_ARG" ] && [ -r "$FILE_ARG" ] ||
+        refuse bad_form "--file is not a readable file: nothing was posted."
+    COMMENT="$WORK/comment.md"
+    cp -- "$FILE_ARG" "$COMMENT" 2>/dev/null ||
+        refuse bad_form "cannot read --file: nothing was posted."
+}
+
+# ---------------------------------------------------------------------------
+# The checks, in the order of the header
+# ---------------------------------------------------------------------------
+
+# check_form: sets RES_ID RES_SHA RES_VERDICT HAS_BLOCKING HAS_LOWER.
+check_form() {
+    local line n=0 grade basis rest
+    while IFS= read -r line || [ -n "$line" ]; do
+        line=${line%$'\r'}
+        n=$((n + 1))
+        if [ "$n" -eq 1 ]; then
+            [[ "$line" =~ $FIRST_RE ]] ||
+                refuse bad_form "line 1 must be 'RESULT <id> <40-hex commit> PASS|FAIL|SKIP'; nothing was posted."
+            RES_ID=${BASH_REMATCH[1]}
+            RES_SHA=${BASH_REMATCH[2]}
+            RES_VERDICT=${BASH_REMATCH[3]}
+            continue
+        fi
+        case "$line" in
+            FINDING | "FINDING "*) ;;
+            *) continue ;;
+        esac
+        if [[ ! "$line" =~ $FINDING_RE ]]; then
+            refuse bad_form "line $n is a FINDING line of another shape than 'FINDING <Blocking|Medium|Note> <Decision|Missing|Safety|-> <step ref>: <text>'; nothing was posted."
+        fi
+        grade=${BASH_REMATCH[1]}
+        basis=${BASH_REMATCH[2]}
+        rest=${BASH_REMATCH[3]}
+        case "$grade" in
+            Blocking | Medium | Note) ;;
+            *) refuse bad_form "line $n: a finding needs a grade (Blocking, Medium or Note); nothing was posted." ;;
+        esac
+        case "$basis" in
+            Decision | Missing | Safety | -) ;;
+            *) refuse bad_form "line $n: the basis of a finding is Decision, Missing, Safety or -; nothing was posted." ;;
+        esac
+        [ -n "$rest" ] || refuse bad_form "line $n: a finding needs a step ref; nothing was posted."
+        if [ "$grade" = Blocking ]; then
+            [ "$basis" != "-" ] ||
+                refuse bad_form "line $n: a Blocking finding names its basis (Decision, Missing or Safety); nothing was posted."
+            HAS_BLOCKING=1
+        else
+            HAS_LOWER=1
+        fi
+    done <"$COMMENT"
+    [ "$n" -ge 1 ] || refuse bad_form "the file is empty: nothing was posted."
+    [ "$RES_ID" = "$ROW_ARG" ] ||
+        refuse bad_form "line 1 names row $RES_ID but --row is $ROW_ARG; nothing was posted."
+    [[ "$RES_SHA" == "${COMMIT,,}"* ]] ||
+        refuse bad_form "line 1 names a commit that does not start with --commit; nothing was posted."
+    if [ "$RES_VERDICT" = PASS ] && [ "$HAS_BLOCKING" -eq 1 ]; then
+        refuse bad_form "a PASS cannot carry a Blocking finding: post it as a FAIL; nothing was posted."
+    fi
+    if [ "$RES_VERDICT" = FAIL ] && [ "$HAS_BLOCKING" -eq 0 ]; then
+        refuse bad_form "a FAIL needs at least one Blocking finding; nothing was posted."
+    fi
+    return 0
+}
+
+# check_safety_floor: a FAIL of a safety row (catalogue column safety = yes) holds only Blocking findings.
+check_safety_floor() {
+    local safety
+    [ "$RES_VERDICT" = FAIL ] && [ "$HAS_LOWER" -eq 1 ] || return 0
+    safety=$(catalogue_rows | jq -r --arg id "$ROW_ARG" '[.[] | select(.id == $id) | .safety] | first // "no"') ||
+        refuse gh_failed "cannot read the catalogue"
+    if [ "$safety" = yes ]; then
+        refuse safety_floor "$ROW_ARG is a safety row: a failure of it is always Blocking, so every finding of the FAIL is graded Blocking; nothing was posted."
+    fi
+    return 0
+}
+
+# find_scan_script: SCAN = comment_scan.py (installed copy first, then the project copy).
+find_scan_script() {
+    local cand top
+    SCAN=${RELEASE_TESTING_COMMENT_SCAN_SCRIPT:-}
+    if [ -z "$SCAN" ]; then
+        top=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) || top=""
+        for cand in \
+            "$HOME/.claude/skills/sc-issue-protocol/scripts/comment_scan.py" \
+            "${top:+$top/.claude/skills/sc-issue-protocol/scripts/comment_scan.py}"; do
+            if [ -n "$cand" ] && [ -f "$cand" ]; then
+                SCAN=$cand
+                break
+            fi
+        done
+    fi
+    [ -n "$SCAN" ] && [ -f "$SCAN" ] ||
+        refuse scan_failed "cannot find comment_scan.py under ~/.claude/skills/sc-issue-protocol/scripts/ or the project .claude/skills/sc-issue-protocol/scripts/; nothing was posted."
+}
+
+# check_secrets: the scan of the issue skill, then the environment-dump test. Only a kind is printed.
+check_secrets() {
+    local out rc kinds count
+    find_scan_script
+    out=$(uv run --no-project python "$SCAN" --file "$COMMENT" </dev/null 2>/dev/null)
+    rc=$?
+    case "$rc" in
+        0)
+            [ "$out" = "comment scan: ok" ] ||
+                refuse scan_failed "comment_scan.py printed an unexpected line; nothing was posted."
+            ;;
+        1)
+            kinds=""
+            if [[ "$out" =~ ^'comment scan: secret-like text ('([a-z ,]+)')'$ ]]; then
+                kinds=" (${BASH_REMATCH[1]})"
+            fi
+            refuse secret_found "the comment holds secret-like text$kinds: remove it and run again; nothing was posted."
+            ;;
+        *) refuse scan_failed "comment_scan.py could not run (exit $rc); nothing was posted." ;;
+    esac
+    if grep -qE "$SECRET_RE" "$COMMENT"; then
+        refuse secret_found "the comment holds an ANTHROPIC_API_KEY= or GH_TOKEN= line: remove it and run again; nothing was posted."
+    fi
+    count=$(grep -cE "$ENV_RE" "$COMMENT") || count=0
+    if [ "$count" -ge 3 ]; then
+        refuse secret_found "the comment looks like an environment dump ($count NAME=value lines of usual variable names): quote only the lines you need; nothing was posted."
+    fi
+    return 0
+}
+
+# check_live_head: the commit is the live head of the staging branch.
+check_live_head() {
+    local out
+    out=$(gh api "repos/$R/git/ref/heads/$STG" -q .object.sha </dev/null 2>"$WORK/gh.err")
+    if [ $? -ne 0 ]; then
+        case "$(cat "$WORK/gh.err")" in
+            *"HTTP 404"* | *"Not Found"*)
+                refuse no_staging "origin has no staging branch ($STG): nothing was posted."
+                ;;
+            *) refuse gh_failed "gh api repos/$R/git/ref/heads/$STG failed: $(clip "$(head -n 1 "$WORK/gh.err")")" ;;
+        esac
+    fi
+    [[ "$out" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "gh api repos/$R/git/ref/heads/$STG printed no commit sha"
+    HEAD_SHA=$out
+    [ "$HEAD_SHA" = "$RES_SHA" ] ||
+        refuse stale_head "the result is for ${RES_SHA:0:7} but the staging branch ($STG) is now at ${HEAD_SHA:0:7}: run the row again on the live head; nothing was posted."
+}
+
+# find_row_issue: P = the one open candidate parent of the running login, ROW_N = the issue of the row.
+find_row_issue() {
+    local count
+    find_candidates
+    count=$(jq 'length' <<<"$CAND")
+    [ "$count" -ge 1 ] || refuse no_parent "there is no open candidate parent issue of $ME: file the tests first; nothing was posted."
+    [ "$count" -eq 1 ] || refuse candidate_open "two open candidate parent issues of $ME (#$(jq -r '[.[].number] | join(", #")' <<<"$CAND")): close one; nothing was posted."
+    P=$(jq -r '.[0].number' <<<"$CAND")
+    read_subs
+    ROW_N=$(found_number "$ROW_ARG")
+    [ -n "$ROW_N" ] ||
+        refuse no_row "the candidate parent #$P has no issue for row $ROW_ARG (marker not found among the issues of $ME): nothing was posted."
+}
+
+# check_pass_cap: three other heads with a PASS or FAIL result already: this one would be a fourth.
+check_pass_cap() {
+    local num out heads="" other
+    for num in $(jq -r '.[].number' <<<"$SUBS"); do
+        out=$(gh api "repos/$R/issues/$num/comments" --paginate </dev/null 2>"$WORK/gh.err") ||
+            refuse gh_failed "gh api repos/$R/issues/$num/comments failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
+        heads+=$(jq -s -r --arg me "$ME" '
+            [ .[] | if type == "array" then .[] else empty end
+              | select(type == "object" and ((.user.login // "") == $me))
+              | ((.body // "") | if type == "string" then split("\n")[0] | rtrimstr("\r") else "" end)
+              | select(test("^RESULT [A-Z][0-9A-Za-z]* [0-9a-f]{40} (PASS|FAIL)$"))
+              | split(" ")[2] ] | unique | .[]' <<<"$out" 2>/dev/null)$'\n' ||
+            refuse gh_failed "the comments of #$num are not JSON"
+    done
+    other=$(printf '%s' "$heads" | grep -E '^[0-9a-f]{40}$' | grep -vx "$RES_SHA" | sort -u | wc -l | tr -d ' ')
+    if [ "$other" -ge 3 ]; then
+        refuse pass_cap "$other other staging heads already hold results: the cap is 3 passes (2 fix cycles), so a result on a fourth head is refused; the owner decides (drop the candidate or waive); nothing was posted."
+    fi
+    return 0
+}
+
+post_comment() {
+    gh issue comment "$ROW_N" --repo "$R" --body-file "$COMMENT" </dev/null >/dev/null 2>"$WORK/gh.err" ||
+        refuse gh_failed "gh issue comment on #$ROW_N failed: $(clip "$(head -n 1 "$WORK/gh.err")")"
+    printf 'POSTED %s #%s %s %s\n' "$ROW_ARG" "$ROW_N" "$RES_VERDICT" "$RES_SHA"
+}
+
+cmd_result() {
+    parse_flags "row file commit development staging release" "$@"
+    need_set commit development staging release
+    [ -n "$ROW_ARG" ] || usage_error "missing --row"
+    [ -n "$FILE_ARG" ] || usage_error "missing --file"
+    make_work
+    snapshot_file
+    check_form
+    check_safety_floor
+    check_secrets
+    origin_repo
+    check_live_head
+    find_row_issue
+    check_pass_cap
+    post_comment
+}
+
+# ---------------------------------------------------------------------------
+# Dispatcher: one function per subcommand.
+# ---------------------------------------------------------------------------
+
+dispatch() {
+    if [ $# -eq 0 ]; then
+        usage_error "a subcommand is needed (result)"
+    fi
+    SUBCMD=$1
+    shift
+    case "$SUBCMD" in
+        result) cmd_result "$@" ;;
+        *) usage_error "unknown subcommand: $SUBCMD" ;;
+    esac
+}
+
+dispatch "$@"
diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
new file mode 100644
index 000000000..291e47a76
--- /dev/null
+++ b/tests/skills/test_release_testing_record.py
@@ -0,0 +1,777 @@
+"""Tests for ``scripts/record.sh result`` of the sc-release-testing-protocol skill.
+
+Task 13 covers ``result``: one test per refusal token, the posted comment, the secret
+tests, the usage errors and the text checks on the scripts. Later tasks append the
+``build`` tests to this file.
+
+Each test builds a real scratch git repository under random role names and runs the real
+script with a fake ``gh``, a fake ``uv`` (it runs the python of the test run) and a thin
+``git`` first on ``PATH``. The scan of the issue skill is the real ``comment_scan.py`` of
+the repository, found through the test-only variable the script documents. No network, no
+real push, and the ``HOME`` of the run is a temporary folder.
+"""
+
+from __future__ import annotations
+
+import re
+import sys
+from pathlib import Path
+
+import pytest
+
+from tests.skills.release_testing_fakes import (
+    BASH,
+    FAKE_UV,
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
+SCRIPTS_DIR = SKILL_DIR / "scripts"
+RECORD = SCRIPTS_DIR / "record.sh"
+SCAN_SCRIPT = (
+    REPO_ROOT
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-issue-protocol"
+    / "scripts"
+    / "comment_scan.py"
+)
+
+pytestmark = pytest.mark.skipif(
+    GIT is None or BASH is None or JQ is None,
+    reason="git, bash and jq are all needed to run the record script",
+)
+
+ME = "relu"
+PARENT_N = 41
+ROW_N = 101
+H1, H2, H3, H4 = ("1" * 40, "2" * 40, "3" * 40, "4" * 40)
+TOKEN = "ghp_" + "Ab3dE6gH9jK2mN5pQ8sT1vW4yZ7bC0eF"  # 36 characters
+assert len(TOKEN) == 36
+
+
+@pytest.fixture()
+def repo(tmp_path: Path) -> ScratchRepo:
+    r = ScratchRepo(tmp_path, random_roles())
+    uv = r.bin_dir / "uv"
+    uv.write_text(FAKE_UV, encoding="utf-8")
+    uv.chmod(0o755)
+    r.extra_env.update(
+        {
+            "RELEASE_TESTING_COMMENT_SCAN_SCRIPT": str(SCAN_SCRIPT),
+            "FAKE_UV_LOG": str(tmp_path / "uv-calls.log"),
+            "REAL_PYTHON": sys.executable,
+        }
+    )
+    (tmp_path / "uv-calls.log").write_text("", encoding="utf-8")
+    arm(r)
+    return r
+
+
+# ---------------------------------------------------------------------------
+# Fixtures: the fake gh, the result files, the runner
+# ---------------------------------------------------------------------------
+
+
+def marker(row: str, parent: int = PARENT_N) -> str:
+    return f"<!-- sc:release-testing row={row} parent={parent} -->"
+
+
+def parent_issue(number: int = PARENT_N, author: str = ME) -> dict:
+    return {
+        "number": number,
+        "title": "[RELEASE TEST] candidate 1234567",
+        "body": f"A candidate.\n<!-- sc:release-testing candidate X={'a' * 40} -->\n",
+        "author": {"login": author},
+    }
+
+
+def sub(number: int, row: str, author: str = ME) -> dict:
+    return {
+        "number": number,
+        "title": f"[TEST {row}] something",
+        "user": {"login": author},
+        "body": f"Runner: agent\n{marker(row)}\n",
+    }
+
+
+def comment(first_line: str, author: str = ME) -> dict:
+    return {"user": {"login": author}, "body": f"{first_line}\nwho: someone\n"}
+
+
+def arm(
+    repo: ScratchRepo,
+    *,
+    head: str = H1,
+    parents: list[dict] | None = None,
+    subs: list[dict] | None = None,
+    comments: dict[int, list[dict]] | None = None,
+) -> None:
+    """The fake gh of a candidate with one parent, the rows A4 and G03 and a live head."""
+    gh = repo.gh
+    gh.on(r"^api user", stdout=f"{ME}\n")
+    gh.on(r"^issue list ", stdout=parents if parents is not None else [parent_issue()])
+    staging = re.escape(repo.roles.staging)
+    gh.on(rf"^api repos/{REPO_SLUG}/git/ref/heads/{staging} ", stdout=f"{head}\n")
+    gh.on(
+        rf"^api repos/{REPO_SLUG}/issues/{PARENT_N}/sub_issues",
+        stdout=subs if subs is not None else [sub(ROW_N, "G03"), sub(102, "A4")],
+    )
+    gh.on(rf"^api repos/{REPO_SLUG}/issues/\d+/comments", stdout=[])
+    for n, items in (comments or {}).items():
+        gh.on(rf"^api repos/{REPO_SLUG}/issues/{n}/comments", stdout=items)
+    gh.on(r"^issue comment ", stdout=f"https://github.com/{REPO_SLUG}/issues/1#c1\n")
+
+
+def result_text(
+    row: str = "G03",
+    sha: str = H1,
+    verdict: str = "PASS",
+    *findings: str,
+    extra: str = "",
+) -> str:
+    lines = [
+        f"RESULT {row} {sha} {verdict}",
+        "who: agent, in a scratch checkout",
+        "cmd: uv run pytest -q (exit 0) output: docs/out.txt",
+        *findings,
+    ]
+    if extra:
+        lines.append(extra)
+    return "\n".join(lines) + "\n"
+
+
+def write(repo: ScratchRepo, text: str, name: str = "result.md") -> Path:
+    path = repo.root / name
+    path.write_text(text, encoding="utf-8")
+    return path
+
+
+def run_result(
+    repo: ScratchRepo,
+    text: str,
+    *,
+    row: str = "G03",
+    commit: str | None = None,
+    drop: str | None = None,
+    env: dict[str, str] | None = None,
+) -> Result:
+    path = write(repo, text)
+    args = [
+        "result",
+        "--row",
+        row,
+        "--file",
+        str(path),
+        "--commit",
+        commit or H1,
+        *repo.roles.args(),
+    ]
+    if drop is not None:
+        i = args.index(drop)
+        del args[i : i + 2]
+    return repo.run(RECORD, *args, env=env)
+
+
+def comment_calls(repo: ScratchRepo) -> list[list[str]]:
+    return [c for c in repo.gh.calls() if c[:2] == ["issue", "comment"]]
+
+
+def refused(res: Result, token: str, repo: ScratchRepo) -> None:
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert len(res.lines) == 1 and res.line.startswith(f"REFUSE {token}: "), res.stdout
+    assert comment_calls(repo) == []
+
+
+# ---------------------------------------------------------------------------
+# A posted comment
+# ---------------------------------------------------------------------------
+
+
+def test_a_valid_pass_is_posted_once_on_the_issue_of_the_row(repo: ScratchRepo) -> None:
+    text = result_text(
+        "G03", H1, "PASS", "FINDING Medium - Step 4: a rare wrong message"
+    )
+    res = run_result(repo, text)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line == f"POSTED G03 #{ROW_N} PASS {H1}"
+    calls = comment_calls(repo)
+    assert len(calls) == 1
+    assert calls[0][:5] == ["issue", "comment", str(ROW_N), "--repo", REPO_SLUG]
+    assert calls[0][5] == "--body-file"
+    posted = [b for b in repo.gh.bodies() if b["argv"][:2] == ["issue", "comment"]]
+    assert [b["body"] for b in posted] == [text]
+
+
+def test_a_fail_with_a_blocking_finding_is_posted(repo: ScratchRepo) -> None:
+    text = result_text(
+        "G03",
+        H1,
+        "FAIL",
+        "FINDING Blocking Decision Step 8: /sc:reflect --fix names a removed command",
+        "FINDING Note - Step 2: a stale line number",
+    )
+    res = run_result(repo, text)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line == f"POSTED G03 #{ROW_N} FAIL {H1}"
+
+
+def test_a_skip_is_posted_and_a_short_commit_flag_is_accepted(
+    repo: ScratchRepo,
+) -> None:
+    res = run_result(repo, result_text("G03", H1, "SKIP"), commit=H1[:9])
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line == f"POSTED G03 #{ROW_N} SKIP {H1}"
+
+
+def test_the_safety_row_with_only_blocking_findings_is_posted(
+    repo: ScratchRepo,
+) -> None:
+    text = result_text(
+        "A4", H1, "FAIL", "FINDING Blocking Safety Step 3: a fake token is in a file"
+    )
+    res = run_result(repo, text, row="A4")
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line == f"POSTED A4 #102 FAIL {H1}"
+
+
+def test_the_scan_runs_through_uv_with_no_project(repo: ScratchRepo) -> None:
+    run_result(repo, result_text())
+    log = (repo.root / "uv-calls.log").read_text(encoding="utf-8")
+    assert log.startswith("run\x1f--no-project\x1fpython\x1f")
+    assert "comment_scan.py" in log and "--file" in log
+
+
+# ---------------------------------------------------------------------------
+# bad_form
+# ---------------------------------------------------------------------------
+
+BAD_FORMS = {
+    "no first line": "who: someone\n",
+    "lower case verdict": f"RESULT G03 {H1} pass\n",
+    "short commit": "RESULT G03 abc1234 PASS\n",
+    "unknown verdict": f"RESULT G03 {H1} MAYBE\n",
+    "first line not first": f"\nRESULT G03 {H1} PASS\n",
+    "empty file": "",
+    "another row": f"RESULT G04 {H1} PASS\n",
+    "another commit": f"RESULT G03 {H2} PASS\n",
+    "pass with a blocking finding": result_text(
+        "G03", H1, "PASS", "FINDING Blocking Decision Step 1: it is broken"
+    ),
+    "fail with no blocking finding": result_text(
+        "G03", H1, "FAIL", "FINDING Medium - Step 1: a rare path"
+    ),
+    "fail with no finding at all": result_text("G03", H1, "FAIL"),
+    "finding with no grade": result_text(
+        "G03", H1, "PASS", "FINDING Step 4: a wrong message"
+    ),
+    "finding with an unknown grade": result_text(
+        "G03", H1, "PASS", "FINDING Severe - Step 4: a wrong message"
+    ),
+    "blocking with no basis": result_text(
+        "G03", H1, "FAIL", "FINDING Blocking - Step 4: it is broken"
+    ),
+    "finding with an unknown basis": result_text(
+        "G03", H1, "FAIL", "FINDING Blocking Cosmetic Step 4: it is broken"
+    ),
+    "finding with no step ref": result_text(
+        "G03", H1, "PASS", "FINDING Medium - a wrong message"
+    ),
+    "finding with no text": result_text("G03", H1, "PASS", "FINDING Medium - Step 4: "),
+}
+
+
+@pytest.mark.parametrize("case", sorted(BAD_FORMS))
+def test_bad_form_is_refused_before_any_gh_call(repo: ScratchRepo, case: str) -> None:
+    res = run_result(repo, BAD_FORMS[case])
+    refused(res, "bad_form", repo)
+    assert repo.gh.calls() == []
+
+
+def test_bad_form_for_a_file_that_is_not_there(repo: ScratchRepo) -> None:
+    args = ["result", "--row", "G03", "--file", str(repo.root / "nope.md")]
+    res = repo.run(RECORD, *args, "--commit", H1, *repo.roles.args())
+    refused(res, "bad_form", repo)
+
+
+def test_bad_form_never_prints_the_text_of_the_file(repo: ScratchRepo) -> None:
+    text = result_text(
+        "G03", H1, "PASS", "FINDING Severe - Step 4: canary-finding-text-0042"
+    )
+    res = run_result(repo, text)
+    refused(res, "bad_form", repo)
+    assert "canary-finding-text-0042" not in res.stdout + res.stderr
+    assert "line 4" in res.line
+
+
+def test_finding_words_in_the_middle_of_a_line_are_not_findings(
+    repo: ScratchRepo,
+) -> None:
+    res = run_result(repo, result_text(extra="note: no FINDING Severe here"))
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+# ---------------------------------------------------------------------------
+# safety_floor
+# ---------------------------------------------------------------------------
+
+
+@pytest.mark.parametrize("lower", ["Medium", "Note"])
+def test_safety_floor_for_a_failed_safety_row_with_a_lower_finding(
+    repo: ScratchRepo, lower: str
+) -> None:
+    text = result_text(
+        "A4",
+        H1,
+        "FAIL",
+        "FINDING Blocking Safety Step 3: a fake token is in a file",
+        f"FINDING {lower} - Step 5: only a wrong message",
+    )
+    res = run_result(repo, text, row="A4")
+    refused(res, "safety_floor", repo)
+
+
+@pytest.mark.parametrize("row", ["C1", "U1", "U2", "U3", "A1", "A2", "A3", "A5", "A6"])
+def test_every_safety_row_of_the_catalogue_has_the_floor(
+    repo: ScratchRepo, row: str
+) -> None:
+    text = result_text(
+        row,
+        H1,
+        "FAIL",
+        "FINDING Blocking Safety Step 1: a guard fails open",
+        "FINDING Medium - Step 2: a workaround exists",
+    )
+    res = run_result(repo, text, row=row)
+    refused(res, "safety_floor", repo)
+    assert repo.gh.calls() == []
+
+
+def test_a_non_safety_row_may_fail_with_lower_findings(repo: ScratchRepo) -> None:
+    text = result_text(
+        "G03",
+        H1,
+        "FAIL",
+        "FINDING Blocking Decision Step 8: a documented command is broken",
+        "FINDING Medium - Step 5: a rare path",
+    )
+    assert run_result(repo, text).code == 0
+
+
+def test_a_passed_safety_row_may_carry_lower_findings(repo: ScratchRepo) -> None:
+    text = result_text("A4", H1, "PASS", "FINDING Note - Step 5: a stale line number")
+    assert run_result(repo, text, row="A4").code == 0
+
+
+# ---------------------------------------------------------------------------
+# secret_found
+# ---------------------------------------------------------------------------
+
+ENV_DUMP = "PATH=/usr/bin:/bin\nHOME=/home/someone\nUSER=someone\n"
+
+
+def test_a_github_token_of_36_characters_is_refused_and_never_printed(
+    repo: ScratchRepo,
+) -> None:
+    res = run_result(repo, result_text(extra=f"output: {TOKEN}"))
+    refused(res, "secret_found", repo)
+    assert TOKEN not in res.stdout + res.stderr
+    assert "ghp_" not in res.stdout + res.stderr
+    assert "github token" in res.line
+
+
+def test_an_anthropic_key_line_is_refused_and_never_printed(repo: ScratchRepo) -> None:
+    secret = "canary-anthropic-value-0099"
+    res = run_result(repo, result_text(extra=f"ANTHROPIC_API_KEY={secret}"))
+    refused(res, "secret_found", repo)
+    assert secret not in res.stdout + res.stderr
+
+
+def test_an_empty_anthropic_key_line_is_refused_too(repo: ScratchRepo) -> None:
+    res = run_result(repo, result_text(extra="ANTHROPIC_API_KEY="))
+    refused(res, "secret_found", repo)
+
+
+def test_a_gh_token_line_is_refused_and_never_printed(repo: ScratchRepo) -> None:
+    secret = "canary-gh-token-0001"
+    res = run_result(repo, result_text(extra=f"export GH_TOKEN={secret}"))
+    refused(res, "secret_found", repo)
+    assert secret not in res.stdout + res.stderr
+
+
+def test_an_environment_dump_of_three_usual_names_is_refused(
+    repo: ScratchRepo,
+) -> None:
+    res = run_result(repo, result_text(extra=ENV_DUMP))
+    refused(res, "secret_found", repo)
+    assert "/home/someone" not in res.stdout + res.stderr
+    assert "environment dump" in res.line
+
+
+def test_two_usual_name_lines_are_not_an_environment_dump(repo: ScratchRepo) -> None:
+    res = run_result(repo, result_text(extra="PATH=/usr/bin\nHOME=/home/someone\n"))
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_the_secret_test_runs_before_any_gh_call(repo: ScratchRepo) -> None:
+    run_result(repo, result_text(extra=ENV_DUMP))
+    assert repo.gh.calls() == []
+
+
+def test_a_scan_that_cannot_run_refuses_and_posts_nothing(repo: ScratchRepo) -> None:
+    res = run_result(
+        repo,
+        result_text(),
+        env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": str(repo.root / "missing.py")},
+    )
+    refused(res, "scan_failed", repo)
+
+
+def test_a_scan_that_fails_with_another_exit_code_refuses(repo: ScratchRepo) -> None:
+    broken = repo.root / "broken_scan.py"
+    broken.write_text("import sys\nsys.exit(3)\n", encoding="utf-8")
+    res = run_result(
+        repo,
+        result_text(),
+        env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": str(broken)},
+    )
+    refused(res, "scan_failed", repo)
+
+
+def test_the_scan_is_looked_for_in_the_installed_copy_then_the_project_copy(
+    repo: ScratchRepo,
+) -> None:
+    rel = Path(".claude/skills/sc-issue-protocol/scripts/comment_scan.py")
+    text = result_text()
+    # no override and no copy anywhere: nothing runs
+    res = run_result(repo, text, env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": ""})
+    refused(res, "scan_failed", repo)
+    # the project copy is found
+    project = repo.work / rel
+    project.parent.mkdir(parents=True)
+    project.write_text(SCAN_SCRIPT.read_text(encoding="utf-8"), encoding="utf-8")
+    res = run_result(repo, text, env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": ""})
+    assert res.code == 0, (res.stdout, res.stderr)
+    # the installed copy goes first: a failing one there wins over the project copy
+    installed = repo.home / rel
+    installed.parent.mkdir(parents=True)
+    installed.write_text("import sys\nsys.exit(1)\n", encoding="utf-8")
+    res = run_result(repo, text, env={"RELEASE_TESTING_COMMENT_SCAN_SCRIPT": ""})
+    assert res.code == 1 and res.line.startswith("REFUSE secret_found: ")
+    assert len(comment_calls(repo)) == 1  # only the run with the project copy posted
+
+
+# ---------------------------------------------------------------------------
+# stale_head
+# ---------------------------------------------------------------------------
+
+
+def test_stale_head_when_the_commit_is_not_the_live_staging_head(
+    repo: ScratchRepo,
+) -> None:
+    arm(repo, head=H2)
+    res = run_result(repo, result_text("G03", H1, "PASS"))
+    refused(res, "stale_head", repo)
+    assert H1[:7] in res.line and H2[:7] in res.line
+
+
+def test_the_live_head_is_read_from_the_staging_ref_of_the_repository(
+    repo: ScratchRepo,
+) -> None:
+    run_result(repo, result_text())
+    reads = [c for c in repo.gh.calls() if c[0] == "api" and "git/ref" in c[1]]
+    assert reads == [
+        [
+            "api",
+            f"repos/{REPO_SLUG}/git/ref/heads/{repo.roles.staging}",
+            "-q",
+            ".object.sha",
+        ]
+    ]
+
+
+def test_no_staging_branch_is_refused(repo: ScratchRepo) -> None:
+    staging = re.escape(repo.roles.staging)
+    repo.gh.on(
+        rf"^api repos/{REPO_SLUG}/git/ref/heads/{staging} ",
+        stderr="gh: Not Found (HTTP 404)",
+        code=1,
+    )
+    refused(run_result(repo, result_text()), "no_staging", repo)
+
+
+def test_a_failed_head_read_is_gh_failed(repo: ScratchRepo) -> None:
+    staging = re.escape(repo.roles.staging)
+    repo.gh.on(
+        rf"^api repos/{REPO_SLUG}/git/ref/heads/{staging} ",
+        stderr="HTTP 502",
+        code=1,
+    )
+    refused(run_result(repo, result_text()), "gh_failed", repo)
+
+
+# ---------------------------------------------------------------------------
+# pass_cap
+# ---------------------------------------------------------------------------
+
+
+def passes(*shas: str, verdict: str = "PASS", row: str = "G03") -> list[dict]:
+    return [comment(f"RESULT {row} {sha} {verdict}") for sha in shas]
+
+
+def test_a_fourth_head_is_refused(repo: ScratchRepo) -> None:
+    arm(repo, head=H4, comments={ROW_N: passes(H1, H2, H3)})
+    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
+    refused(res, "pass_cap", repo)
+    assert "fourth head" in res.line
+
+
+def test_the_heads_are_counted_over_every_row_of_the_parent(repo: ScratchRepo) -> None:
+    arm(
+        repo,
+        head=H4,
+        comments={
+            ROW_N: passes(H1),
+            102: passes(H2, row="A4") + passes(H3, verdict="FAIL", row="A4"),
+        },
+    )
+    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
+    refused(res, "pass_cap", repo)
+
+
+def test_a_third_head_is_allowed(repo: ScratchRepo) -> None:
+    arm(repo, head=H3, comments={ROW_N: passes(H1, H2)})
+    res = run_result(repo, result_text("G03", H3, "PASS"), commit=H3)
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_a_repeated_head_counts_once(repo: ScratchRepo) -> None:
+    arm(repo, head=H4, comments={ROW_N: passes(H1, H1, H1, H2, H2)})
+    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_a_result_on_a_head_already_counted_is_allowed_at_the_cap(
+    repo: ScratchRepo,
+) -> None:
+    arm(repo, head=H3, comments={ROW_N: passes(H1, H2, H3)})
+    res = run_result(repo, result_text("G03", H3, "PASS"), commit=H3)
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_a_skip_is_no_result_and_counts_no_head(repo: ScratchRepo) -> None:
+    arm(
+        repo,
+        head=H4,
+        comments={ROW_N: passes(H1, H2) + passes(H3, verdict="SKIP")},
+    )
+    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_a_strangers_results_are_not_counted(repo: ScratchRepo) -> None:
+    stranger = [comment(f"RESULT G03 {sha} PASS", author="eve") for sha in (H1, H2, H3)]
+    arm(repo, head=H4, comments={ROW_N: stranger + passes(H1)})
+    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_other_comments_are_not_results(repo: ScratchRepo) -> None:
+    noise = [
+        comment(f"see RESULT G03 {H3} PASS"),
+        comment(f'WAIVE G03 {H3} "ok" reason'),
+        comment("RESULT G03 abc PASS"),
+    ]
+    arm(repo, head=H4, comments={ROW_N: noise + passes(H1, H2)})
+    res = run_result(repo, result_text("G03", H4, "PASS"), commit=H4)
+    assert res.code == 0, (res.stdout, res.stderr)
+
+
+def test_the_cap_applies_to_a_fail_and_a_skip_on_a_fourth_head_too(
+    repo: ScratchRepo,
+) -> None:
+    arm(repo, head=H4, comments={ROW_N: passes(H1, H2, H3)})
+    fail = result_text(
+        "G03", H4, "FAIL", "FINDING Blocking Missing Step 1: a surface is absent"
+    )
+    refused(run_result(repo, fail, commit=H4), "pass_cap", repo)
+    refused(
+        run_result(repo, result_text("G03", H4, "SKIP"), commit=H4), "pass_cap", repo
+    )
+
+
+# ---------------------------------------------------------------------------
+# The row and its parent
+# ---------------------------------------------------------------------------
+
+
+def test_no_parent_is_refused(repo: ScratchRepo) -> None:
+    arm(repo, parents=[])
+    refused(run_result(repo, result_text()), "no_parent", repo)
+
+
+def test_a_parent_of_another_author_is_ignored(repo: ScratchRepo) -> None:
+    arm(repo, parents=[parent_issue(author="eve")])
+    refused(run_result(repo, result_text()), "no_parent", repo)
+
+
+def test_two_parents_are_refused(repo: ScratchRepo) -> None:
+    arm(repo, parents=[parent_issue(41), parent_issue(77)])
+    res = run_result(repo, result_text())
+    refused(res, "candidate_open", repo)
+    assert "#41" in res.line and "#77" in res.line
+
+
+def test_a_row_with_no_issue_is_refused(repo: ScratchRepo) -> None:
+    arm(repo, subs=[sub(102, "A4")])
+    refused(run_result(repo, result_text()), "no_row", repo)
+
+
+def test_a_row_issue_of_another_author_is_ignored(repo: ScratchRepo) -> None:
+    arm(repo, subs=[sub(ROW_N, "G03", author="eve"), sub(102, "A4")])
+    refused(run_result(repo, result_text()), "no_row", repo)
+
+
+def test_the_row_issue_is_found_by_its_marker(repo: ScratchRepo) -> None:
+    arm(repo, subs=[sub(7, "G03C"), sub(8, "G03")])
+    res = run_result(repo, result_text())
+    assert res.line == f"POSTED G03 #8 PASS {H1}"
+    assert comment_calls(repo)[0][2] == "8"
+
+
+def test_a_failed_post_is_gh_failed(repo: ScratchRepo) -> None:
+    repo.gh.on(r"^issue comment ", stderr="HTTP 500", code=1)
+    res = run_result(repo, result_text())
+    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
+    assert len(comment_calls(repo)) == 1
+
+
+def test_a_failed_comment_read_is_gh_failed_and_posts_nothing(
+    repo: ScratchRepo,
+) -> None:
+    repo.gh.on(rf"^api repos/{REPO_SLUG}/issues/\d+/comments", stderr="x", code=1)
+    refused(run_result(repo, result_text()), "gh_failed", repo)
+
+
+def test_no_origin_is_refused(repo: ScratchRepo) -> None:
+    res = run_result(repo, result_text(), env={"FAKE_ORIGIN_URL": "none"})
+    refused(res, "no_origin", repo)
+
+
+def test_the_file_is_copied_before_the_checks(
+    repo: ScratchRepo, tmp_path: Path
+) -> None:
+    run_result(repo, result_text())
+    posted = [b for b in repo.gh.bodies() if b["argv"][:2] == ["issue", "comment"]]
+    body_path = Path(posted[0]["argv"][posted[0]["argv"].index("--body-file") + 1])
+    assert body_path != repo.root / "result.md"
+    assert not body_path.exists()  # the private copy is removed on exit
+
+
+# ---------------------------------------------------------------------------
+# Usage errors
+# ---------------------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "flag", ["--row", "--file", "--commit", "--development", "--staging", "--release"]
+)
+def test_a_missing_flag_is_a_usage_error(repo: ScratchRepo, flag: str) -> None:
+    res = run_result(repo, result_text(), drop=flag)
+    assert res.code == 2 and res.stdout == "", flag
+    assert "usage: record.sh result" in res.stderr
+    assert repo.gh.calls() == []
+
+
+@pytest.mark.parametrize(
+    "args",
+    [
+        [],
+        ["frobnicate"],
+        ["result", "--nope", "x"],
+        ["result", "--row"],
+        ["result", "--row", "g03", "--file", "x", "--commit", H1],
+        ["result", "--row", "G03", "--file", "-x", "--commit", H1],
+        ["result", "--row", "G03", "--file", "x", "--commit", "zz"],
+    ],
+)
+def test_other_usage_errors(repo: ScratchRepo, args: list[str]) -> None:
+    res = repo.run(RECORD, *args, *([] if not args else repo.roles.args()))
+    assert res.code == 2 and res.stdout == "", args
+    assert "usage: record.sh result" in res.stderr
+
+
+# ---------------------------------------------------------------------------
+# Text checks on the scripts of the skill
+# ---------------------------------------------------------------------------
+
+# Built by joining so that this file does not type the words it forbids.
+BRANCH_WORDS = ["integ" + "ration", "mas" + "ter", "ma" + "in"]
+BANNED_FLAGS = [
+    "--" + w for w in ("ad" + "min", "squ" + "ash", "reb" + "ase", "au" + "to")
+]
+BANNED_FLAGS.append("--delete-" + "branch")
+EM_DASH = chr(0x2014)
+EN_DASH = chr(0x2013)
+
+
+def test_record_is_executable_and_has_a_shebang() -> None:
+    assert RECORD.stat().st_mode & 0o111
+    assert RECORD.read_text(encoding="utf-8").startswith("#!/bin/bash\n")
+
+
+def test_record_types_no_branch_name_and_no_banned_flag() -> None:
+    text = RECORD.read_text(encoding="utf-8")
+    pattern = re.compile(r"\b(" + "|".join(BRANCH_WORDS) + r")\b")
+    assert not pattern.findall(text)
+    assert not re.search(r"origin/[A-Za-z0-9]", text)
+    for flag in BANNED_FLAGS:
+        assert flag not in text, flag
+
+
+def test_record_reads_no_identity_file_and_names_no_source_path() -> None:
+    text = RECORD.read_text(encoding="utf-8")
+    assert "branch-roles" not in text and ".github/" not in text
+    assert "src/superclaude" not in text
+    assert EM_DASH not in text and EN_DASH not in text
+
+
+def test_record_is_a_new_script_beside_the_other_two() -> None:
+    names = sorted(p.name for p in SCRIPTS_DIR.iterdir() if p.is_file())
+    assert {"promote.sh", "file-tests.sh", "record.sh"} <= set(names)
+
+
+def test_every_gh_call_of_record_carries_the_repo() -> None:
+    text = RECORD.read_text(encoding="utf-8")
+    calls = [
+        line
+        for line in text.splitlines()
+        if re.search(r"(^\s*|\$\(|\|\s*)gh\s", line)
+        and not line.lstrip().startswith("#")
+    ]
+    assert calls, "record.sh should call gh"
+    for line in calls:
+        assert 'gh api "repos/$R/' in line or '--repo "$R"' in line, line
+
+
+def test_record_only_posts_with_gh_issue_comment() -> None:
+    code = [
+        line
+        for line in RECORD.read_text(encoding="utf-8").splitlines()
+        if not line.lstrip().startswith("#")
+    ]
+    writes = [
+        line
+        for line in code
+        if re.match(r"\s*gh (issue|pr|label|release|repo) ", line)
+        and not re.match(r"\s*gh issue (list|view)\b", line)
+    ]
+    assert len(writes) == 1 and "gh issue comment " in writes[0], writes
+    assert not [line for line in code if re.search(r"(-X|--method)\s", line)]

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
