1b6542399df7427e3b60a8ba8aed1d1a037c0d73
Review one task for spec compliance.

Task brief: ## Task 8: Add promote.sh run

Depends on: Task 7

Covers D3.3, D3.4 (shared steps), D8, D19.4. In `scripts/promote.sh` add `run --parent <P> --commit <X>` with the three role arguments of Task 7. Every step reads first and prints `already_final` when its work is done; it repeats `check` before the merge. Step 1 pushes the bookmark branch `promote-<sha7>` from a temporary checkout made with `git worktree add -b promote-<sha7> <tmp-folder> X` (an allowed internal temporary checkout; the owner's checkout is never switched). Step 2 prints `NEXT open_pr` with the two commands of D3.3 and exits 1. Step 3 loops over `poll-ci-checks.sh --pr <n> --repo <R>` (installed under `~/.claude/skills/sc-pr-submit-protocol/scripts/`, project copy second) for at most 30 minutes counting `clean` only when the `Tests` workflow is listed, refusing `checks_not_green`. Step 4 refuses `pr_head_moved`, prints `WAITING needs_approval pr=<n>` (exit 1) when `reviewDecision` is not `APPROVED` (never approving, never `--admin`), and otherwise merges with `gh pr merge <n> --repo <R> --merge --match-head-commit <head sha>`. Step 5 verifies that the merge commit `M` has second parent `X` and the tree of `X`, with the single refusal token `tree_differs` for either difference (there is no `merge_commit_off`). Step 6 prints `PROMOTED commit=<M> source=<X> pr=<n>`, deletes the bookmark with `git push origin --delete promote-<sha7>` and removes the temporary checkout; a failed cleanup is a warning, never a refusal. The checkout and the bookmark are kept on `NEXT open_pr`, `WAITING needs_approval`, `checks_not_green` and `pr_head_moved`. After a fix merges, `refs/run.md` (Task 17) prints the D8 Coder pin lines `gh workflow run <workflow> --repo <coder-repo> -f sha=<M2>` and `coder update <workspace>` and the skill runs neither; this task only makes `run` print `M2`. Tests extend `tests/skills/test_release_testing_promote.py`.

Acceptance criteria:
- Tests cover `NEXT open_pr`, red checks, no `Tests` run listed (loop bound injected short), a moved head, `WAITING needs_approval`, a successful merge, a pull request merged by hand (`already_final`), a wrong second parent and a different tree (both `tree_differs`).
- A test asserts the exact `gh pr merge` argument vector and that none of the five banned flags can appear.
- Tests assert the checkout and the bookmark still exist after `NEXT open_pr`, `WAITING needs_approval`, `checks_not_green` and `pr_head_moved`, and are gone, with the `PROMOTED` line printed, after a verified merge.

Global constraints: ## Constraints

- The specification is `.dev/designs/20261210-release-testing/design.md` (called "the design"; D-numbers are its paragraph labels) with `.dev/designs/20261210-release-testing/summary.md`. Where this plan and the design differ, the design wins; where the design is silent, follow the nearest existing tool it names (`sc-closeout-protocol` for shape). The "Revision 1" section of `./source.md` lists review findings this plan fixes.
- Python only through `uv run`. The scripts of the skill are bash with `jq`, `gh` and `git`. No file of the skill, its tests or step files types a branch name: the roles are the arguments `--development`, `--staging` and `--release` of every script (D11), the remote is the typed word `origin`, and only SKILL.md Wave 0 reads the identity file and stops `E-NO-ROLE`. Every `gh` call carries `--repo <R>` with `<R>` read from the URL of `origin`; a `gh api` path is `user` or starts with `repos/<R>/`.
- No installed primitive (command, skill, template, script, step file) names a `src/superclaude/` path; use `~/.claude/skills/sc-release-testing-protocol/...` and name the project `.claude/` copy second.
- Never stage or commit anything under `.claude/`. After editing under `src/superclaude/` run `make sync-dev` and `make verify-sync`. `.dev/tasks/` is staged.
- Script tests put a fake `gh` and a thin `git` first on `PATH` (the way `tests/skills/test_closeout_protocol.py` does) and run no network call and no real push.
- Nothing is merged and no GitHub issue or pull request is written except the three pull requests of Phase 7. The rehearsal on a scratch repository, a real promotion and any live session are not part of this build and must not be claimed as run.
- Branches: pull request A uses `<login>/issue-1267-flags` cut from `origin/integration`; pull request B uses `<login>/issue-1267-skill` cut from A's branch and is opened with A's branch as its base; pull request C uses `<login>/issue-1267-steps` cut from B's branch and is based on it. Each is retargeted to the development branch after the one below it merges. All work is done on the one build branch `<login>/issue-1267`, one commit per task with the prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25). Tasks 30 to 32 create the three stacked branches from those commits by cherry-pick in task order (A first, B on A, C on B), and each runs `uv run pytest -q` and `make verify-sync` on its own tip.
- At the end of every phase append one line to `.dev/issues/1267/progress.md` saying what finished and what was not run.

Start sha: 1b6542399df7427e3b60a8ba8aed1d1a037c0d73
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
index e4cee0dcd..e199b5ecb 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
@@ -7,16 +7,34 @@
 #           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
 #           file); this script never reads it and types no branch name. The remote is the
 #           typed word origin; <R> (owner/repo) is read from the URL of origin.
-# Output  : one stdout line.
+#           promote.sh run --parent <P> --commit <X> --development <role value>
+#                          --staging <role value> --release <role value>
+# Output  : check prints one stdout line.
 #   CHECK_OK commit=<40 hex> version=<V> tree=<40 hex>        exit 0
 #   REFUSE <token>: <what to do>                              exit 1
 #   usage text on stderr only                                 exit 2
+#   run prints one line per step (done <step> ..., already_final <step> ..., among them
+#   already_final open_pr pr=<n> when the pull request exists), then one of
+#   NEXT open_pr (two commands follow), WAITING needs_approval pr=<n>   exit 1
+#   PROMOTED commit=<M> source=<X> pr=<n>                               exit 0
+#   or a REFUSE line. Cleanup problems are warning lines on stderr only.
 # Tokens  : no_staging not_on_development already_on_staging version_not_ready
 #           staging_differs release_not_contained (the six lines of check, in that order);
-#           git_old gh_failed git_failed no_origin (generic, shared by every subcommand).
+#           checks_not_green pr_head_moved tree_differs (run);
+#           git_old gh_failed no_origin (generic, shared by every subcommand).
 # Contract: no stdin read, no prompt. check changes no remote and no ref: it runs
 #           git fetch --no-tags origin (remote-tracking copies only), read-only git calls
 #           and one read of a gh api path under repos/<R>/.
+#           run writes in this order and reads before every write: the branch
+#           promote-<sha7> on origin (a bookmark at X), a temporary checkout of it made by
+#           git worktree add -b (the owner's checkout is never switched), one merge of the
+#           pull request (gh pr merge <n> --repo <R> --merge --match-head-commit <head>),
+#           then the removal of the bookmark and the checkout. It never approves a pull
+#           request and has no bypass. The checkout and the bookmark stay on NEXT open_pr,
+#           WAITING needs_approval, checks_not_green and pr_head_moved.
+# Test-only settings (environment): RELEASE_TESTING_POLL_SCRIPT replaces the search for
+#           poll-ci-checks.sh; RELEASE_TESTING_POLL_BOUND (seconds, default 1800) and
+#           RELEASE_TESTING_POLL_INTERVAL (seconds, default 30) shorten the CI wait.
 #
 # Layout  : one cmd_<name> function per subcommand and small shared helpers, so later
 #           subcommands (run, merge) are added to dispatch() without touching check.
@@ -32,6 +50,18 @@ PARENT=""
 PR=""
 R=""
 X=""
+VERSION=""
+TREE_X=""
+BM=""               # the bookmark branch promote-<sha7>
+WT=""               # the temporary checkout of the bookmark
+MERGE_SHA=""        # the merge commit M of the pull request
+PRE_MERGE_CHECK=0   # 1: wait_and_merge repeats check before the merge (run sets it)
+POLL=""
+PR_STATE=""
+PR_HEAD=""
+PR_REVIEW=""
+PR_MERGE_SHA=""
+PR_URL=""
 
 # ---------------------------------------------------------------------------
 # Shared helpers
@@ -41,7 +71,8 @@ X=""
 usage_error() {
     printf 'promote.sh: %s\n' "$1" >&2
     printf '%s\n' \
-        'usage: promote.sh check --commit <X> --development <role value> --staging <role value> --release <role value>' >&2
+        'usage: promote.sh check --commit <X> --development <role value> --staging <role value> --release <role value>' \
+        '       promote.sh run --parent <P> --commit <X> --development <role value> --staging <role value> --release <role value>' >&2
     exit 2
 }
 
@@ -188,7 +219,7 @@ check_version_files() {
     # Case 2: the tag already exists (checked before the entries case: a tagged version
     # with new entries means the next release has not been prepared, not that prep is open).
     tags=$(git ls-remote --tags origin "refs/tags/v$VERSION" </dev/null 2>/dev/null) ||
-        refuse git_failed "git ls-remote --tags origin failed"
+        refuse gh_failed "git ls-remote --tags origin failed"
     if [ -n "$tags" ]; then
         refuse version_not_ready "tag v$VERSION exists, so no release prep is merged on $sha7; start the next release with '/sc:release-prep' (no version prints a proposal)."
     fi
@@ -204,14 +235,19 @@ check_version_files() {
     fi
 }
 
-cmd_check() {
-    local out rc tree_x merged printed
-    parse_flags "commit development staging release" "$@"
-    need_set commit development staging release
-    preflight
+# resolve_commit: X = the full sha of --commit, or refuse not_on_development.
+resolve_commit() {
+    X=$(git rev-parse --verify --quiet "${COMMIT}^{commit}" </dev/null 2>/dev/null) ||
+        refuse not_on_development "$COMMIT is not a commit in this checkout, so it is not on the development branch ($DEV)."
+}
+
+# do_check: the six lines of D3.2. Sets X, VERSION and TREE_X, prints nothing, refuses on a
+# failed line. Shared by check and by run (which repeats it before the merge).
+do_check() {
+    local out rc merged printed
 
     # The fetch only refreshes the remote-tracking copies (no tags, so no local tag appears).
-    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse git_failed "git fetch origin failed"
+    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
 
     # Line 1: the staging branch exists on the remote.
     out=$(gh api "repos/$R/git/ref/heads/$STG" --silent </dev/null 2>&1)
@@ -228,8 +264,7 @@ cmd_check() {
         refuse no_staging "origin lists the staging branch ($STG) but the fetch did not bring it; run again."
 
     # Line 2: X is an ancestor of the development branch.
-    X=$(git rev-parse --verify --quiet "${COMMIT}^{commit}" </dev/null 2>/dev/null) ||
-        refuse not_on_development "$COMMIT is not a commit in this checkout, so it is not on the development branch ($DEV)."
+    resolve_commit
     is_ancestor "$X" "origin/$DEV" ||
         refuse not_on_development "${X:0:7} is not on the development branch ($DEV) of origin: pass a commit that development holds."
 
@@ -239,7 +274,7 @@ cmd_check() {
     if [ "$rc" -eq 0 ]; then
         refuse already_on_staging "${X:0:7} is already on the staging branch ($STG): there is nothing to promote."
     elif [ "$rc" -ne 1 ]; then
-        refuse git_failed "git merge-base --is-ancestor failed on ${X:0:7} and origin/$STG"
+        refuse gh_failed "git merge-base --is-ancestor failed on ${X:0:7} and origin/$STG"
     fi
 
     # Line 4: version files, changelog, tag.
@@ -248,25 +283,327 @@ cmd_check() {
 
     # Line 5: putting X on staging adds nothing and loses nothing. A conflict exits 1 and a
     # different tree exits 0, so the exit code is tested first, then the printed tree.
-    tree_x=$(git rev-parse --verify "${X}^{tree}" </dev/null 2>/dev/null) ||
-        refuse git_failed "cannot read the tree of ${X:0:7}"
+    TREE_X=$(git rev-parse --verify "${X}^{tree}" </dev/null 2>/dev/null) ||
+        refuse gh_failed "cannot read the tree of ${X:0:7}"
     merged=$(git merge-tree --write-tree "origin/$STG" "$X" </dev/null 2>/dev/null)
     rc=$?
     case "$rc" in
         0) ;;
         1) refuse staging_differs "merging ${X:0:7} into the staging branch ($STG) conflicts: staging holds changes development lacks. Open a pull request from staging into development, a person merges it, then run again." ;;
-        *) refuse git_failed "git merge-tree --write-tree failed (exit $rc)" ;;
+        *) refuse gh_failed "git merge-tree --write-tree failed (exit $rc)" ;;
     esac
     printed=${merged%%$'\n'*}
-    if [ "$printed" != "$tree_x" ]; then
+    if [ "$printed" != "$TREE_X" ]; then
         refuse staging_differs "staging holds changes development lacks: open a pull request from staging into development, a person merges it, then run again."
     fi
 
     # Line 6: the release branch is an ancestor of X.
     is_ancestor "origin/$REL" "$X" ||
         refuse release_not_contained "the release branch ($REL) holds changes ${X:0:7} lacks: merge the release branch into development first, then pick a newer commit."
+}
 
-    printf 'CHECK_OK commit=%s version=%s tree=%s\n' "$X" "$VERSION" "$tree_x"
+cmd_check() {
+    parse_flags "commit development staging release" "$@"
+    need_set commit development staging release
+    preflight
+    do_check
+    printf 'CHECK_OK commit=%s version=%s tree=%s\n' "$X" "$VERSION" "$TREE_X"
+}
+
+# ---------------------------------------------------------------------------
+# Pull request helpers (shared by run and, later, merge)
+# ---------------------------------------------------------------------------
+
+# read_pr <n>: one gh pr view. Sets PR_STATE, PR_HEAD, PR_REVIEW, PR_MERGE_SHA, PR_URL.
+read_pr() {
+    local json
+    json=$(gh pr view "$1" --repo "$R" --json state,headRefOid,reviewDecision,mergeCommit,url </dev/null 2>&1) ||
+        refuse gh_failed "gh pr view $1 failed: ${json:-no message}"
+    jq -e . <<<"$json" >/dev/null 2>&1 || refuse gh_failed "gh pr view $1 printed no JSON"
+    PR_STATE=$(jq -r '.state // ""' <<<"$json")
+    PR_HEAD=$(jq -r '.headRefOid // ""' <<<"$json")
+    PR_REVIEW=$(jq -r '.reviewDecision // ""' <<<"$json")
+    PR_MERGE_SHA=$(jq -r '.mergeCommit.oid // ""' <<<"$json")
+    PR_URL=$(jq -r '.url // ""' <<<"$json")
+}
+
+# find_pr: the pull request from the bookmark into the staging branch that is MERGED or OPEN
+# (a closed, unmerged one is ignored; a merged one wins). Sets PR (empty when none) and
+# PR_STATE. A pull request whose URL is not under origin is refused.
+find_pr() {
+    local json url
+    json=$(gh pr list --repo "$R" --head "$BM" --base "$STG" --state all --limit 30 --json number,state,url </dev/null 2>&1) ||
+        refuse gh_failed "gh pr list failed: ${json:-no message}"
+    jq -e 'type == "array"' <<<"$json" >/dev/null 2>&1 || refuse gh_failed "gh pr list printed no JSON array"
+    PR=$(jq -r '(map(select(.state == "MERGED")) + map(select(.state == "OPEN")))[0].number // empty' <<<"$json")
+    PR_STATE=""
+    [ -n "$PR" ] || return 0
+    PR_STATE=$(jq -r --argjson n "$PR" 'map(select(.number == $n))[0].state' <<<"$json")
+    url=$(jq -r --argjson n "$PR" 'map(select(.number == $n))[0].url' <<<"$json")
+    [ "$url" = "https://github.com/$R/pull/$PR" ] ||
+        refuse gh_failed "pull request $PR has the URL $url, which is not a pull request of origin ($R)"
+}
+
+# find_poll_script: POLL = the one-poll script of pr-submit. RELEASE_TESTING_POLL_SCRIPT
+# replaces the search and exists for the tests only.
+find_poll_script() {
+    local cand top
+    POLL=${RELEASE_TESTING_POLL_SCRIPT:-}
+    if [ -z "$POLL" ]; then
+        top=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) || top=""
+        for cand in \
+            "$HOME/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh" \
+            "$top/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh"; do
+            if [ -f "$cand" ]; then
+                POLL=$cand
+                break
+            fi
+        done
+    fi
+    [ -n "$POLL" ] && [ -f "$POLL" ] ||
+        refuse gh_failed "cannot find poll-ci-checks.sh under ~/.claude/skills/sc-pr-submit-protocol/scripts/ or the project .claude/skills/sc-pr-submit-protocol/scripts/"
+}
+
+# now_s: the time in seconds since the epoch, with a fraction where date supports %N.
+now_s() {
+    local t
+    t=$(date +%s.%N 2>/dev/null)
+    [[ "$t" =~ ^[0-9]+\.[0-9]+$ ]] || t=$(date +%s)
+    printf '%s\n' "$t"
+}
+
+# wait_and_merge <pr> <expected head or empty>: steps 3 and 4 of D3.3, shared by run and merge.
+#   - merged already: prints already_final and sets MERGE_SHA (no wait, no write);
+#   - waits for the checks of the head (stops once the wall time since the first poll reaches
+#     RELEASE_TESTING_POLL_BOUND seconds, default 1800, so the run time of a poll counts and
+#     the wait ends at most one poll after the bound; at least one poll always happens; a
+#     sleep of RELEASE_TESTING_POLL_INTERVAL seconds, default 30, follows each poll; both settings
+#     exist so the tests can shorten them): a red check, or no run of the Tests workflow in
+#     time, refuses checks_not_green; a head that is not the expected one (or, with no
+#     expected head, not the head first read) refuses pr_head_moved;
+#   - repeats check first when PRE_MERGE_CHECK is 1 (run does, merge does not);
+#   - a pull request without an approving review prints WAITING needs_approval and exits 1;
+#   - otherwise merges pinned to the head and sets MERGE_SHA. It never approves anything.
+wait_and_merge() {
+    local pr=$1 expect=$2 bound interval start elapsed green=0 why out state head failed
+    read_pr "$pr"
+    if wait_merged "$pr"; then
+        return 0
+    fi
+    if [ -n "$expect" ] && [ "$PR_HEAD" != "$expect" ]; then
+        refuse pr_head_moved "pull request $pr has the head ${PR_HEAD:0:7} instead of ${expect:0:7}: a push changed it. Close that pull request and run again."
+    fi
+    expect=$PR_HEAD
+
+    bound=${RELEASE_TESTING_POLL_BOUND:-1800}
+    interval=${RELEASE_TESTING_POLL_INTERVAL:-30}
+    [[ "$bound" =~ ^[0-9]+(\.[0-9]+)?$ ]] && [[ "$interval" =~ ^[0-9]+(\.[0-9]+)?$ ]] ||
+        usage_error "RELEASE_TESTING_POLL_BOUND and RELEASE_TESTING_POLL_INTERVAL must be numbers of seconds"
+    find_poll_script
+
+    why="no poll answered"
+    start=$(now_s)
+    elapsed=0
+    while :; do
+        out=$(bash "$POLL" --pr "$pr" --repo "$R" </dev/null 2>/dev/null) ||
+            refuse gh_failed "poll-ci-checks.sh failed on pull request $pr"
+        state=$(jq -r '.state // ""' <<<"$out" 2>/dev/null) ||
+            refuse gh_failed "poll-ci-checks.sh printed no JSON for pull request $pr"
+        head=$(jq -r '.head_sha // ""' <<<"$out")
+        case "$state" in
+            findings)
+                failed=$(jq -r '[.checks[]? | select(.bucket == "fail" or .bucket == "cancel") | .name] | join(", ")' <<<"$out")
+                refuse checks_not_green "the checks of pull request $pr are red${failed:+ ($failed)}: fix the cause, then run again."
+                ;;
+            clean)
+                if jq -e 'any(.checks[]?; .workflow == "Tests")' <<<"$out" >/dev/null 2>&1; then
+                    green=1
+                    break
+                fi
+                why="no run of the Tests workflow is listed on pull request $pr"
+                ;;
+            *) why="the checks of pull request $pr are still running" ;;
+        esac
+        # The bound is wall time, so the run time of each poll counts; one poll always happens.
+        elapsed=$(awk -v s="$start" -v n="$(now_s)" 'BEGIN { print n - s }')
+        awk -v e="$elapsed" -v b="$bound" 'BEGIN { exit !(e >= b) }' && break
+        sleep "$interval"
+    done
+    [ "$green" -eq 1 ] || refuse checks_not_green "$why after waiting $(awk -v e="$elapsed" 'BEGIN { printf "%.0f", e }') seconds (the bound is ${bound}): run again when the Tests workflow has finished."
+    [ "$head" = "$expect" ] ||
+        refuse pr_head_moved "the checks ran on ${head:0:7}, not on the head ${expect:0:7} of pull request $pr: a push changed it. Run again."
+
+    # Read first again: a person may have merged it, or pushed, while the checks ran.
+    read_pr "$pr"
+    if wait_merged "$pr"; then
+        return 0
+    fi
+    [ "$PR_HEAD" = "$expect" ] ||
+        refuse pr_head_moved "pull request $pr has the head ${PR_HEAD:0:7} instead of ${expect:0:7}: a push changed it. Run again."
+    if [ "$PRE_MERGE_CHECK" -eq 1 ]; then
+        do_check
+    fi
+    if [ "$PR_REVIEW" != "APPROVED" ]; then
+        printf 'WAITING needs_approval pr=%s\n' "$pr"
+        printf 'a reviewer or the owner approves or merges %s by hand (this script never approves and has no bypass); then run the same command again.\n' "$PR_URL"
+        exit 1
+    fi
+    out=$(gh pr merge "$pr" --repo "$R" --merge --match-head-commit "$expect" </dev/null 2>&1) ||
+        refuse gh_failed "gh pr merge $pr failed: ${out:-no message}"
+    read_pr "$pr"
+    { [ "$PR_STATE" = "MERGED" ] && [ -n "$PR_MERGE_SHA" ]; } ||
+        refuse gh_failed "gh pr merge $pr returned, but the pull request is $PR_STATE with no merge commit"
+    MERGE_SHA=$PR_MERGE_SHA
+    printf 'MERGED pr=%s commit=%s head=%s\n' "$pr" "$MERGE_SHA" "$expect"
+}
+
+# wait_merged <pr>: after read_pr. True (and sets MERGE_SHA, prints already_final) when the
+# pull request is MERGED; refuses when it is closed unmerged; false when it is open.
+wait_merged() {
+    case "$PR_STATE" in
+        OPEN) return 1 ;;
+        MERGED)
+            [ -n "$PR_MERGE_SHA" ] || refuse gh_failed "pull request $1 is merged but gh printed no merge commit"
+            MERGE_SHA=$PR_MERGE_SHA
+            printf 'already_final merge pr=%s commit=%s\n' "$1" "$MERGE_SHA"
+            return 0
+            ;;
+        *) refuse gh_failed "pull request $1 is $PR_STATE: it was closed without a merge." ;;
+    esac
+}
+
+# ---------------------------------------------------------------------------
+# run
+# ---------------------------------------------------------------------------
+
+# worktree_of <branch>: the path of the checkout that has the branch checked out, if any.
+worktree_of() {
+    git worktree list --porcelain </dev/null 2>/dev/null |
+        awk -v b="refs/heads/$1" '$1 == "worktree" { p = substr($0, 10) } $1 == "branch" && $2 == b { print p; exit }'
+}
+
+# remote_tip <branch>: the sha of the branch on origin, empty when it has none.
+remote_tip() {
+    local out
+    out=$(git ls-remote origin "refs/heads/$1" </dev/null 2>/dev/null) || return 1
+    printf '%s\n' "${out%%[[:space:]]*}"
+}
+
+# step_bookmark (step 1, first half): the branch promote-<sha7> on origin at X.
+step_bookmark() {
+    local tip
+    tip=$(remote_tip "$BM") || refuse gh_failed "git ls-remote origin failed"
+    if [ -z "$tip" ]; then
+        git push origin "$X:refs/heads/$BM" </dev/null >/dev/null 2>&1 ||
+            refuse gh_failed "pushing the bookmark $BM to origin failed (the staging rules may refuse a promote-* branch)"
+        printf 'done bookmark branch=%s commit=%s\n' "$BM" "$X"
+    elif [ "$tip" = "$X" ]; then
+        printf 'already_final bookmark branch=%s commit=%s\n' "$BM" "$X"
+    else
+        refuse pr_head_moved "the bookmark $BM on origin is at ${tip:0:7}, not at ${X:0:7}: a stray push changed it. Delete it, then run again."
+    fi
+}
+
+# step_checkout (step 1, second half): the temporary checkout of the bookmark, for pr-submit.
+# The owner's checkout is never switched.
+step_checkout() {
+    local path tip
+    path=$(worktree_of "$BM")
+    if [ -n "$path" ]; then
+        WT=$path
+        printf 'already_final checkout path=%s\n' "$WT"
+        return 0
+    fi
+    WT=$(mktemp -d "${TMPDIR:-/tmp}/promote-${X:0:7}.XXXXXX") || refuse gh_failed "cannot make a temporary folder"
+    if git rev-parse --verify --quiet "refs/heads/$BM" </dev/null >/dev/null 2>&1; then
+        tip=$(git rev-parse "refs/heads/$BM" </dev/null 2>/dev/null)
+        if [ "$tip" != "$X" ]; then
+            rmdir "$WT"
+            refuse pr_head_moved "the local branch $BM is at ${tip:0:7}, not at ${X:0:7}: delete it, then run again."
+        fi
+        git worktree add "$WT" "$BM" </dev/null >/dev/null 2>&1 ||
+            { rmdir "$WT"; refuse gh_failed "git worktree add failed for $BM"; }
+    else
+        git worktree add -b "$BM" "$WT" "$X" </dev/null >/dev/null 2>&1 ||
+            { rmdir "$WT"; refuse gh_failed "git worktree add -b $BM failed"; }
+    fi
+    printf 'done checkout path=%s\n' "$WT"
+}
+
+# step_verify (step 5): the merge commit has X as its second parent and the tree of X.
+step_verify() {
+    local second tree_m shown
+    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
+    git rev-parse --verify --quiet "${MERGE_SHA}^{commit}" </dev/null >/dev/null 2>&1 ||
+        refuse gh_failed "the merge commit ${MERGE_SHA:0:7} is not in this checkout after a fetch"
+    second=$(git rev-parse --verify --quiet "${MERGE_SHA}^2" </dev/null 2>/dev/null) || second=""
+    tree_m=$(git rev-parse --verify "${MERGE_SHA}^{tree}" </dev/null 2>/dev/null) || tree_m=""
+    TREE_X=$(git rev-parse --verify "${X}^{tree}" </dev/null 2>/dev/null) ||
+        refuse gh_failed "cannot read the tree of ${X:0:7}"
+    shown=${second:0:7}
+    [ "$second" = "$X" ] ||
+        refuse tree_differs "the merge commit ${MERGE_SHA:0:7} does not have ${X:0:7} as its second parent (it has ${shown:-none}): do not release it; the owner decides."
+    [ "$tree_m" = "$TREE_X" ] ||
+        refuse tree_differs "the merge commit ${MERGE_SHA:0:7} holds the tree ${tree_m:0:7}, not the tree ${TREE_X:0:7} of ${X:0:7}: do not release it; the owner decides."
+    printf 'done verify commit=%s source=%s tree=%s\n' "$MERGE_SHA" "$X" "$TREE_X"
+}
+
+# step_cleanup (step 6): delete the bookmark and remove the temporary checkout. A failure is
+# a warning on stderr, never a refusal.
+step_cleanup() {
+    local tip path
+    if tip=$(remote_tip "$BM"); then
+        if [ -z "$tip" ]; then
+            printf 'already_final cleanup bookmark=%s\n' "$BM"
+        elif [ "$tip" = "$X" ]; then
+            git push origin --delete "$BM" </dev/null >/dev/null 2>&1 ||
+                printf 'warning: could not delete the bookmark %s on origin; delete it by hand\n' "$BM" >&2
+        else
+            printf 'warning: the bookmark %s on origin is at %s, not at %s; left in place\n' "$BM" "${tip:0:7}" "${X:0:7}" >&2
+        fi
+    else
+        printf 'warning: could not read the bookmark %s on origin; left in place\n' "$BM" >&2
+    fi
+    path=$(worktree_of "$BM")
+    if [ -n "$path" ]; then
+        git worktree remove "$path" </dev/null >/dev/null 2>&1 ||
+            printf 'warning: could not remove the temporary checkout %s; remove it by hand\n' "$path" >&2
+    fi
+    # The local branch was made by step 1 at X; remove it only while it still is at X.
+    if [ -z "$(worktree_of "$BM")" ] && [ "$(git rev-parse --verify --quiet "refs/heads/$BM" </dev/null 2>/dev/null)" = "$X" ]; then
+        git branch -D "$BM" </dev/null >/dev/null 2>&1 ||
+            printf 'warning: could not delete the local branch %s\n' "$BM" >&2
+    fi
+}
+
+cmd_run() {
+    parse_flags "parent commit development staging release" "$@"
+    need_set parent commit development staging release
+    preflight
+    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
+    resolve_commit
+    BM="promote-${X:0:7}"
+    PRE_MERGE_CHECK=1
+
+    # Read first: a merged pull request goes straight to step 5 (no bookmark, no checkout).
+    find_pr
+    if [ "$PR_STATE" != "MERGED" ]; then
+        step_bookmark
+        step_checkout
+        if [ -z "$PR" ]; then
+            printf 'NEXT open_pr\n'
+            printf 'cd %s\n' "$WT"
+            printf '/sc:pr-submit --monitor 3 --frozen-head --head %s --base %s --title "Promote %s to %s" --body "Promotes %s from %s onto %s for release testing. Parent: #%s"\n' \
+                "$BM" "$STG" "${X:0:7}" "$STG" "$X" "$DEV" "$STG" "$PARENT"
+            printf 'when the pull request is open, run this same promote.sh run command again.\n'
+            exit 1
+        fi
+        printf 'already_final open_pr pr=%s\n' "$PR"
+    fi
+    wait_and_merge "$PR" "$X"
+    step_verify
+    step_cleanup
+    printf 'PROMOTED commit=%s source=%s pr=%s\n' "$MERGE_SHA" "$X" "$PR"
 }
 
 # ---------------------------------------------------------------------------
@@ -275,12 +612,13 @@ cmd_check() {
 
 dispatch() {
     if [ $# -eq 0 ]; then
-        usage_error "a subcommand is needed (check)"
+        usage_error "a subcommand is needed (check or run)"
     fi
     SUBCMD=$1
     shift
     case "$SUBCMD" in
         check) cmd_check "$@" ;;
+        run) cmd_run "$@" ;;
         *) usage_error "unknown subcommand: $SUBCMD" ;;
     esac
 }
diff --git a/tests/skills/release_testing_fakes.py b/tests/skills/release_testing_fakes.py
index 9ef9ed08c..f8b72d56a 100644
--- a/tests/skills/release_testing_fakes.py
+++ b/tests/skills/release_testing_fakes.py
@@ -86,12 +86,15 @@ FAKE_GH = r"""
 import json
 import os
 import re
+import subprocess
 import sys
 
 STATE = os.environ["FAKE_GH_STATE"]
 CALLS = os.environ["FAKE_GH_CALLS"]
 argv = sys.argv[1:]
 
+with open(CALLS, encoding="utf-8") as fh:
+    prior = [" ".join(json.loads(line)) for line in fh if line.strip()]
 with open(CALLS, "a", encoding="utf-8") as fh:
     fh.write(json.dumps(argv) + "\n")
 
@@ -100,6 +103,8 @@ with open(STATE, encoding="utf-8") as fh:
 
 
 def answer(resp):
+    for cmd in resp.get("run", []):
+        subprocess.run(cmd, check=True, capture_output=True, stdin=subprocess.DEVNULL)
     out = resp.get("stdout", "")
     if not isinstance(out, str):
         out = json.dumps(out)
@@ -113,6 +118,8 @@ if state.get("fail_all"):
 
 text = " ".join(argv)
 for rule in reversed(state["rules"]):
+    if rule.get("after") and not any(re.search(rule["after"], p) for p in prior):
+        continue
     if re.search(rule["pattern"], text):
         i = min(rule["used"], len(rule["responses"]) - 1)
         rule["used"] += 1
@@ -196,12 +203,20 @@ class FakeGh:
         stdout: object = "",
         stderr: str = "",
         code: int = 0,
+        after: str | None = None,
+        run: list[list[str]] | None = None,
+    ) -> None:
+        """Add a rule. ``after``: the rule applies only once an earlier call matched this
+        pattern. ``run``: commands (argument lists) the fake executes before it answers,
+        so a fake ``gh pr merge`` can really move a branch of the scratch ``origin``."""
+        resp = {"stdout": stdout, "stderr": stderr, "code": code, "run": run or []}
+        self.on_seq(pattern, [resp], after=after)
+
+    def on_seq(
+        self, pattern: str, responses: list[dict], after: str | None = None
     ) -> None:
-        self.on_seq(pattern, [{"stdout": stdout, "stderr": stderr, "code": code}])
-
-    def on_seq(self, pattern: str, responses: list[dict]) -> None:
         self.state["rules"].append(
-            {"pattern": pattern, "responses": responses, "used": 0}
+            {"pattern": pattern, "responses": responses, "used": 0, "after": after}
         )
         self._save()
 
@@ -418,6 +433,54 @@ class ScratchRepo:
         """Fetch ``origin`` into ``work`` (without tags), as a clone at rest would."""
         self.git(self.work, "fetch", "-q", "--no-tags", "origin")
 
+    def make_merge(
+        self,
+        second: str | None = None,
+        extra: dict[str, str | None] | None = None,
+        message: str = "Merge pull request #7",
+    ) -> str:
+        """Build, but do not push, a merge commit on the tip of the staging branch.
+
+        Its second parent is ``second`` (default the candidate ``x``); ``extra`` files are
+        added to the merge, which makes its tree differ from the tree of ``second``.
+        """
+        self.git(self.seed, "fetch", "-q", "--no-tags", "origin")
+        self.git(
+            self.seed,
+            "checkout",
+            "-q",
+            "-B",
+            "tmp-merge",
+            f"origin/{self.roles.staging}",
+        )
+        self.git(self.seed, "merge", "--no-ff", "--no-commit", "-q", second or self.x)
+        self._write(extra or {})
+        self.git(self.seed, "add", "-A")
+        self.git(self.seed, "commit", "-q", "-m", message)
+        sha = self.git(self.seed, "rev-parse", "HEAD")
+        self.git(self.seed, "checkout", "-q", self.roles.development)
+        return sha
+
+    def land_commands(self, sha: str) -> list[list[str]]:
+        """The command that moves the staging branch of ``origin`` to ``sha``."""
+        return [
+            [
+                str(GIT),
+                "-C",
+                str(self.seed),
+                "push",
+                "-q",
+                "origin",
+                f"{sha}:refs/heads/{self.roles.staging}",
+            ]
+        ]
+
+    def land(self, sha: str) -> None:
+        """Move the staging branch of ``origin`` to ``sha`` now (a merge by hand)."""
+        self.git(
+            self.seed, "push", "-q", "origin", f"{sha}:refs/heads/{self.roles.staging}"
+        )
+
     # -- reading ----------------------------------------------------------
 
     def local_refs(self) -> list[str]:
diff --git a/tests/skills/test_release_testing_promote.py b/tests/skills/test_release_testing_promote.py
index 1c16ff7c2..eeb3fe2cb 100644
--- a/tests/skills/test_release_testing_promote.py
+++ b/tests/skills/test_release_testing_promote.py
@@ -11,8 +11,10 @@ script with a fake ``gh`` and a thin ``git`` first on ``PATH``. No network, no r
 
 from __future__ import annotations
 
+import json
 import os
 import re
+import time
 from pathlib import Path
 
 import pytest
@@ -272,12 +274,12 @@ def test_git_new_enough_passes(repo: ScratchRepo, version: str) -> None:
     assert res.code == 0, (res.stdout, res.stderr)
 
 
-def test_git_failed_when_the_fetch_fails(repo: ScratchRepo) -> None:
-    refused(check(repo, env={"FAKE_GIT_FAIL_SUBCOMMAND": "fetch"}), "git_failed")
+def test_gh_failed_when_the_fetch_fails(repo: ScratchRepo) -> None:
+    refused(check(repo, env={"FAKE_GIT_FAIL_SUBCOMMAND": "fetch"}), "gh_failed")
 
 
-def test_git_failed_when_the_tag_listing_fails(repo: ScratchRepo) -> None:
-    refused(check(repo, env={"FAKE_GIT_LS_REMOTE": "FAIL"}), "git_failed")
+def test_gh_failed_when_the_tag_listing_fails(repo: ScratchRepo) -> None:
+    refused(check(repo, env={"FAKE_GIT_LS_REMOTE": "FAIL"}), "gh_failed")
 
 
 @pytest.mark.parametrize("url", ["none", "/srv/not/a/github/url", "git@example.com:x"])
@@ -462,7 +464,8 @@ def test_every_gh_call_reads_a_repos_path_of_origin() -> None:
     ]
     assert calls, "promote.sh should call gh"
     for line in calls:
-        assert 'gh api "repos/$R/' in line, line
+        # Either a gh api path under repos/<R>/ or a command that carries --repo <R>.
+        assert 'gh api "repos/$R/' in line or '--repo "$R"' in line, line
 
 
 def test_the_fixture_roles_are_not_typed_in_the_script() -> None:
@@ -470,3 +473,564 @@ def test_the_fixture_roles_are_not_typed_in_the_script() -> None:
     roles = random_roles()
     for value in (roles.development, roles.staging, roles.release):
         assert value not in text
+
+
+# ---------------------------------------------------------------------------
+# run (Task 8)
+# ---------------------------------------------------------------------------
+
+PARENT = "41"
+PR_NUMBER = 7
+PR_URL = f"https://github.com/{REPO_SLUG}/pull/{PR_NUMBER}"
+MERGE_CALL = rf"^pr merge {PR_NUMBER} "
+# A short bound and interval, so the 30 minute wait of the real script takes a moment.
+POLL_BOUND = "0.6"
+POLL_INTERVAL = "0.1"
+
+
+def bookmark(repo: ScratchRepo) -> str:
+    return f"promote-{repo.x[:7]}"
+
+
+def poll_json(
+    head: str,
+    state: str = "clean",
+    workflows: tuple[str, ...] = ("Tests",),
+    bucket: str = "pass",
+) -> dict:
+    """One line of poll-ci-checks.sh output."""
+    return {
+        "pr": PR_NUMBER,
+        "head_sha": head,
+        "source": "ci",
+        "state": state,
+        "checks": [
+            {"name": "unit", "state": "X", "bucket": bucket, "link": "", "workflow": w}
+            for w in workflows
+        ],
+        "merge_state": {"mergeable": "MERGEABLE", "status": "CLEAN"},
+    }
+
+
+class Poll:
+    """A fake poll-ci-checks.sh that answers its i-th call with ``outputs[i]``."""
+
+    def __init__(
+        self, repo: ScratchRepo, outputs: list[dict], delay: float = 0
+    ) -> None:
+        """``delay``: seconds each fake poll itself takes before it answers."""
+        self.dir = repo.root / "poll"
+        self.dir.mkdir()
+        for i, out in enumerate(outputs):
+            (self.dir / f"poll-{i}.json").write_text(json.dumps(out), encoding="utf-8")
+        self.script = self.dir / "poll.sh"
+        self.script.write_text(
+            "#!/bin/bash\n"
+            f"sleep {delay}\n"
+            'dir=$(dirname "$0")\n'
+            'n=$(cat "$dir/count" 2>/dev/null || echo 0)\n'
+            'echo $((n + 1)) > "$dir/count"\n'
+            'printf \'%s\\n\' "$*" >> "$dir/args"\n'
+            'f="$dir/poll-$n.json"\n'
+            '[ -f "$f" ] || f=$(ls "$dir"/poll-*.json | sort -V | tail -n 1)\n'
+            'cat "$f"\n',
+            encoding="utf-8",
+        )
+        self.script.chmod(0o755)
+
+    def env(self) -> dict[str, str]:
+        return {
+            "RELEASE_TESTING_POLL_SCRIPT": str(self.script),
+            "RELEASE_TESTING_POLL_BOUND": POLL_BOUND,
+            "RELEASE_TESTING_POLL_INTERVAL": POLL_INTERVAL,
+        }
+
+    @property
+    def count(self) -> int:
+        path = self.dir / "count"
+        return int(path.read_text(encoding="utf-8")) if path.exists() else 0
+
+    @property
+    def args(self) -> list[str]:
+        path = self.dir / "args"
+        return path.read_text(encoding="utf-8").splitlines() if path.exists() else []
+
+
+def view_json(state: str, head: str, review: str, merge: str | None) -> dict:
+    return {
+        "state": state,
+        "headRefOid": head,
+        "reviewDecision": review,
+        "mergeCommit": {"oid": merge} if merge else None,
+        "url": PR_URL,
+    }
+
+
+def gh_pr(
+    repo: ScratchRepo,
+    *,
+    state: str = "OPEN",
+    head: str | None = None,
+    review: str = "APPROVED",
+    merge: str | None = None,
+    listed: bool = True,
+) -> None:
+    """Teach the fake gh the pull request of the bookmark (or that there is none)."""
+    row = {"number": PR_NUMBER, "state": state, "url": PR_URL}
+    repo.gh.on(r"^pr list ", stdout=[row] if listed else [])
+    repo.gh.on(
+        rf"^pr view {PR_NUMBER} ",
+        stdout=view_json(state, head or repo.x, review, merge),
+    )
+
+
+def gh_merge_flow(
+    repo: ScratchRepo, merge: str, *, head: str | None = None, review: str = "APPROVED"
+) -> None:
+    """An open pull request that the fake ``gh pr merge`` really merges (lands ``merge``)."""
+    gh_pr(repo, head=head, review=review)
+    repo.gh.on(MERGE_CALL, run=repo.land_commands(merge))
+    repo.gh.on(
+        rf"^pr view {PR_NUMBER} ",
+        stdout=view_json("MERGED", head or repo.x, review, merge),
+        after=MERGE_CALL,
+    )
+
+
+def run_cmd(
+    repo: ScratchRepo,
+    poll: Poll | None = None,
+    *,
+    drop: str | None = None,
+    env: dict[str, str] | None = None,
+) -> Result:
+    args = ["run", "--parent", PARENT, "--commit", repo.x, *repo.roles.args()]
+    if drop is not None:
+        i = args.index(drop)
+        del args[i : i + 2]
+    return repo.run(PROMOTE, *args, env={**(poll.env() if poll else {}), **(env or {})})
+
+
+def run_refused(res: Result, token: str) -> str:
+    """Assert that ``run`` ended on a ``REFUSE <token>:`` line (its last), exit 1."""
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stderr == ""
+    assert res.lines[-1].startswith(f"REFUSE {token}: "), res.stdout
+    assert [x for x in res.lines if x.startswith("REFUSE")] == [res.lines[-1]]
+    return res.lines[-1]
+
+
+def merge_calls(repo: ScratchRepo) -> list[list[str]]:
+    return [c for c in repo.gh.calls() if c[:2] == ["pr", "merge"]]
+
+
+def checkout_path(res: Result) -> str:
+    """The temporary checkout, from the line the script prints for it."""
+    for line in res.lines:
+        if line.startswith(("done checkout path=", "already_final checkout path=")):
+            return line.split("path=", 1)[1]
+    raise AssertionError(res.stdout)
+
+
+def bookmark_on_origin(repo: ScratchRepo) -> bool:
+    return any(
+        r.startswith(f"refs/heads/{bookmark(repo)} ") for r in repo.remote_refs()
+    )
+
+
+def checkout_exists(repo: ScratchRepo) -> bool:
+    listing = repo.git(repo.work, "worktree", "list", "--porcelain")
+    return f"branch refs/heads/{bookmark(repo)}" in listing.splitlines()
+
+
+def assert_kept(repo: ScratchRepo, path: str) -> None:
+    assert bookmark_on_origin(repo)
+    assert checkout_exists(repo)
+    assert Path(path).is_dir()
+
+
+def assert_gone(repo: ScratchRepo, path: str) -> None:
+    assert not bookmark_on_origin(repo)
+    assert not checkout_exists(repo)
+    assert not Path(path).exists()
+
+
+def test_run_pushes_the_bookmark_and_prints_next_open_pr(repo: ScratchRepo) -> None:
+    gh_pr(repo, listed=False)
+    owner_branch = repo.git(repo.work, "symbolic-ref", "--short", "HEAD")
+    res = run_cmd(repo)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stderr == ""
+    path = checkout_path(res)
+    i = res.lines.index("NEXT open_pr")
+    assert res.lines[i + 1] == f"cd {path}"
+    submit = res.lines[i + 2]
+    assert submit.startswith(
+        f"/sc:pr-submit --monitor 3 --frozen-head --head {bookmark(repo)} "
+        f"--base {repo.roles.staging} "
+    )
+    assert f"Parent: #{PARENT}" in submit
+    assert_kept(repo, path)
+    tip = [
+        r for r in repo.remote_refs() if r.startswith(f"refs/heads/{bookmark(repo)} ")
+    ]
+    assert tip == [f"refs/heads/{bookmark(repo)} {repo.x}"]
+    # The checkout is made as D3.3 says, and the owner's checkout is never switched.
+    assert ["worktree", "add", "-b", bookmark(repo), path, repo.x] in repo.git_calls()
+    assert repo.git(repo.work, "symbolic-ref", "--short", "HEAD") == owner_branch
+    assert repo.git(repo.work, "status", "--porcelain") == ""
+    assert merge_calls(repo) == []
+
+
+def test_run_twice_before_the_pull_request_repeats_no_write(repo: ScratchRepo) -> None:
+    gh_pr(repo, listed=False)
+    first = run_cmd(repo)
+    before = repo.remote_refs()
+    pushes = [c for c in repo.git_calls() if c[0] == "push"]
+    second = run_cmd(repo)
+    assert second.code == 1
+    path = checkout_path(first)
+    assert (
+        f"already_final bookmark branch={bookmark(repo)} commit={repo.x}"
+        in second.lines
+    )
+    assert f"already_final checkout path={path}" in second.lines
+    assert "NEXT open_pr" in second.lines
+    assert repo.remote_refs() == before
+    assert [c for c in repo.git_calls() if c[0] == "push"] == pushes
+    assert len([c for c in repo.git_calls() if c[:2] == ["worktree", "add"]]) == 1
+
+
+def test_run_refuses_red_checks_and_keeps_the_bookmark(repo: ScratchRepo) -> None:
+    gh_pr(repo)
+    poll = Poll(repo, [poll_json(repo.x, "findings", bucket="fail")])
+    res = run_cmd(repo, poll)
+    line = run_refused(res, "checks_not_green")
+    assert "red" in line and "(unit)" in line
+    assert bookmark_on_origin(repo) and checkout_exists(repo)
+    assert merge_calls(repo) == []
+
+
+def test_run_refuses_when_no_tests_run_is_listed(repo: ScratchRepo) -> None:
+    gh_pr(repo)
+    poll = Poll(repo, [poll_json(repo.x, "clean", workflows=("Lint",))])
+    res = run_cmd(repo, poll)
+    line = run_refused(res, "checks_not_green")
+    assert "Tests" in line
+    assert poll.count > 1, "the loop should poll until its bound"
+    assert bookmark_on_origin(repo) and checkout_exists(repo)
+    assert merge_calls(repo) == []
+
+
+def test_run_polls_the_pr_of_origin_until_the_checks_are_clean(
+    repo: ScratchRepo,
+) -> None:
+    gh_pr(repo, review="REVIEW_REQUIRED")
+    poll = Poll(repo, [poll_json(repo.x, "polling"), poll_json(repo.x, "clean")])
+    run_cmd(repo, poll)
+    assert poll.count == 2
+    assert poll.args == [f"--pr {PR_NUMBER} --repo {REPO_SLUG}"] * 2
+
+
+def test_the_ci_wait_is_bounded_by_wall_time_not_by_attempts(
+    repo: ScratchRepo,
+) -> None:
+    """Each fake poll takes 1 s, the bound is 2 s: counting attempts (4) would wait 5 s or more."""
+    gh_pr(repo)
+    poll = Poll(repo, [poll_json(repo.x, "polling")], delay=1)
+    env = {
+        **poll.env(),
+        "RELEASE_TESTING_POLL_BOUND": "2",
+        "RELEASE_TESTING_POLL_INTERVAL": "0.5",
+    }
+    began = time.monotonic()
+    res = run_cmd(repo, env=env)
+    took = time.monotonic() - began
+    line = run_refused(res, "checks_not_green")
+    assert poll.count == 2, "stops after the poll that passes the bound"
+    assert took < 2 + 1 + 1.5, f"took {took:.1f}s: more than the bound plus one poll"
+    waited = re.search(r"after waiting (\d+) seconds \(the bound is 2\)", line)
+    assert waited and 2 <= int(waited.group(1)) <= 4, line
+
+
+def test_the_ci_wait_always_makes_one_poll(repo: ScratchRepo) -> None:
+    gh_pr(repo, review="REVIEW_REQUIRED")
+    poll = Poll(repo, [poll_json(repo.x)], delay=1)
+    env = {**poll.env(), "RELEASE_TESTING_POLL_BOUND": "0"}
+    res = run_cmd(repo, env=env)
+    assert poll.count == 1
+    assert f"WAITING needs_approval pr={PR_NUMBER}" in res.lines
+
+
+def test_a_rerun_with_an_open_pull_request_prints_already_final_open_pr_once(
+    repo: ScratchRepo,
+) -> None:
+    gh_pr(repo, review="REVIEW_REQUIRED")
+    poll = Poll(repo, [poll_json(repo.x)])
+    res = run_cmd(repo, poll)
+    assert res.lines.count(f"already_final open_pr pr={PR_NUMBER}") == 1, res.stdout
+    assert "NEXT open_pr" not in res.lines
+    assert res.lines.index(f"already_final open_pr pr={PR_NUMBER}") < res.lines.index(
+        f"WAITING needs_approval pr={PR_NUMBER}"
+    )
+
+
+@pytest.mark.parametrize("where", ["pull request", "poll"])
+def test_run_refuses_a_moved_head(repo: ScratchRepo, where: str) -> None:
+    other = repo.base
+    if where == "pull request":
+        gh_pr(repo, head=other)
+        poll = Poll(repo, [poll_json(repo.x)])
+    else:
+        gh_pr(repo)
+        poll = Poll(repo, [poll_json(other)])
+    res = run_cmd(repo, poll)
+    line = run_refused(res, "pr_head_moved")
+    assert other[:7] in line
+    assert bookmark_on_origin(repo) and checkout_exists(repo)
+    assert merge_calls(repo) == []
+    if where == "pull request":
+        assert poll.count == 0, "a moved head is refused before any wait"
+
+
+@pytest.mark.parametrize("review", ["REVIEW_REQUIRED", "CHANGES_REQUESTED", ""])
+def test_run_waits_for_an_approval_and_never_merges(
+    repo: ScratchRepo, review: str
+) -> None:
+    gh_pr(repo, review=review)
+    poll = Poll(repo, [poll_json(repo.x)])
+    res = run_cmd(repo, poll)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert f"WAITING needs_approval pr={PR_NUMBER}" in res.lines
+    assert not any(line.startswith(("REFUSE", "PROMOTED")) for line in res.lines)
+    assert bookmark_on_origin(repo) and checkout_exists(repo)
+    assert merge_calls(repo) == []
+    # The script never approves: every gh call is a read (the repeated check reads one api path).
+    for call in repo.gh.calls():
+        assert call[:2] in (["pr", "list"], ["pr", "view"]) or (
+            call[0] == "api" and not GH_WRITE_FLAGS & set(call)
+        ), call
+
+
+def test_run_merges_verifies_and_cleans_up(repo: ScratchRepo) -> None:
+    m = repo.make_merge()
+    gh_merge_flow(repo, m)
+    poll = Poll(repo, [poll_json(repo.x, "polling"), poll_json(repo.x)])
+    res = run_cmd(repo, poll)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stderr == ""
+    assert res.lines[-1] == f"PROMOTED commit={m} source={repo.x} pr={PR_NUMBER}"
+    assert f"MERGED pr={PR_NUMBER} commit={m} head={repo.x}" in res.lines
+    # The exact merge line, pinned to the head, and no other flag anywhere.
+    assert merge_calls(repo) == [
+        [
+            "pr",
+            "merge",
+            str(PR_NUMBER),
+            "--repo",
+            REPO_SLUG,
+            "--merge",
+            "--match-head-commit",
+            repo.x,
+        ]
+    ]
+    used = {arg for call in repo.gh.calls() for arg in call}
+    assert not used & set(BANNED_FLAGS)
+    for call in repo.gh.calls():
+        assert "--repo" in call or call[1].startswith(f"repos/{REPO_SLUG}/"), call
+    # The merge commit is on staging with X as second parent and the tree of X.
+    assert repo.git(repo.work, "rev-parse", f"{m}^2") == repo.x
+    assert repo.git(repo.work, "rev-parse", f"{m}^{{tree}}") == repo.git(
+        repo.work, "rev-parse", f"{repo.x}^{{tree}}"
+    )
+    # The bookmark and the checkout are gone, the local branch with them.
+    assert not bookmark_on_origin(repo)
+    assert not checkout_exists(repo)
+    assert not Path(repo.tmp / f"promote-{repo.x[:7]}").exists()
+    assert not [p for p in repo.tmp.iterdir() if p.name.startswith("promote-")]
+    assert not repo.git(repo.work, "branch", "--list", bookmark(repo))
+    assert ["push", "origin", "--delete", bookmark(repo)] in repo.git_calls()
+
+
+def test_the_merge_checkout_and_bookmark_exist_until_the_merge(
+    repo: ScratchRepo,
+) -> None:
+    """A run stopped before the merge keeps both; the run that merges removes both."""
+    gh_pr(repo, review="REVIEW_REQUIRED")
+    poll = Poll(repo, [poll_json(repo.x)])
+    waiting = run_cmd(repo, poll)
+    path = checkout_path(waiting)
+    assert_kept(repo, path)
+    m = repo.make_merge()
+    gh_merge_flow(repo, m)
+    done = run_cmd(repo, poll)
+    assert done.code == 0, (done.stdout, done.stderr)
+    assert (
+        f"already_final bookmark branch={bookmark(repo)} commit={repo.x}" in done.lines
+    )
+    assert checkout_path(done) == path
+    assert done.lines[-1].startswith("PROMOTED ")
+    assert_gone(repo, path)
+
+
+@pytest.mark.parametrize("leftovers", [True, False])
+def test_a_pull_request_merged_by_hand_is_already_final(
+    repo: ScratchRepo, leftovers: bool
+) -> None:
+    path = ""
+    if leftovers:
+        gh_pr(repo, listed=False)
+        path = checkout_path(run_cmd(repo))
+        assert_kept(repo, path)
+    m = repo.make_merge()
+    repo.land(m)
+    gh_pr(repo, state="MERGED", merge=m)
+    poll = Poll(repo, [poll_json(repo.x)])
+    calls_before = len(repo.git_calls())
+    res = run_cmd(repo, poll)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert f"already_final merge pr={PR_NUMBER} commit={m}" in res.lines
+    assert res.lines[-1] == f"PROMOTED commit={m} source={repo.x} pr={PR_NUMBER}"
+    assert merge_calls(repo) == []
+    assert poll.count == 0
+    assert not bookmark_on_origin(repo) and not checkout_exists(repo)
+    if leftovers:
+        assert not Path(path).exists()
+    else:
+        # Nothing was written: no bookmark, no checkout, no push.
+        new = repo.git_calls()[calls_before:]
+        assert not [c for c in new if c[0] == "push" or c[:2] == ["worktree", "add"]]
+
+
+def test_run_repeats_check_before_the_merge(repo: ScratchRepo) -> None:
+    """A fix that reached staging after the pull request opened stops the merge."""
+    gh_merge_flow(repo, repo.make_merge())
+    repo.commit(repo.roles.staging, {"fix.txt": "a fix\n"}, "fix on staging only")
+    poll = Poll(repo, [poll_json(repo.x)])
+    run_refused(run_cmd(repo, poll), "staging_differs")
+    assert merge_calls(repo) == []
+    assert bookmark_on_origin(repo) and checkout_exists(repo)
+
+
+@pytest.mark.parametrize("flaw", ["second parent", "tree"])
+def test_run_refuses_a_merge_commit_that_is_not_the_candidate(
+    repo: ScratchRepo, flaw: str
+) -> None:
+    if flaw == "second parent":
+        side = repo.commit(
+            "side-" + repo.roles.release, {"side.txt": "s\n"}, "side", start=repo.base
+        )
+        m = repo.make_merge(second=side)
+    else:
+        m = repo.make_merge(extra={"extra.txt": "not in the candidate\n"})
+    gh_merge_flow(repo, m)
+    poll = Poll(repo, [poll_json(repo.x)])
+    res = run_cmd(repo, poll)
+    line = run_refused(res, "tree_differs")
+    assert m[:7] in line
+    assert "PROMOTED" not in res.stdout
+    assert "merge_commit_off" not in res.stdout
+
+
+def test_a_hand_merge_that_is_not_a_merge_of_the_candidate_is_tree_differs(
+    repo: ScratchRepo,
+) -> None:
+    """A squash-like commit has no second parent at all."""
+    repo.git(repo.seed, "checkout", "-q", "-B", "tmp-flat", repo.x)
+    repo.git(repo.seed, "commit", "-q", "--allow-empty", "-m", "flat")
+    flat = repo.git(repo.seed, "rev-parse", "HEAD")
+    repo.git(repo.seed, "checkout", "-q", repo.roles.development)
+    repo.land(flat)
+    gh_pr(repo, state="MERGED", merge=flat)
+    run_refused(run_cmd(repo), "tree_differs")
+
+
+def test_a_failed_gh_merge_is_gh_failed_and_keeps_everything(
+    repo: ScratchRepo,
+) -> None:
+    gh_pr(repo)
+    repo.gh.on(MERGE_CALL, stderr="gh: merge blocked by a rule", code=1)
+    poll = Poll(repo, [poll_json(repo.x)])
+    line = run_refused(run_cmd(repo, poll), "gh_failed")
+    assert "merge blocked by a rule" in line
+    assert bookmark_on_origin(repo) and checkout_exists(repo)
+
+
+def test_a_closed_pull_request_is_ignored_and_a_new_one_is_asked_for(
+    repo: ScratchRepo,
+) -> None:
+    repo.gh.on(
+        r"^pr list ",
+        stdout=[{"number": PR_NUMBER, "state": "CLOSED", "url": PR_URL}],
+    )
+    res = run_cmd(repo)
+    assert res.code == 1
+    assert "NEXT open_pr" in res.lines
+
+
+def test_a_pull_request_url_outside_origin_is_refused(repo: ScratchRepo) -> None:
+    repo.gh.on(
+        r"^pr list ",
+        stdout=[
+            {
+                "number": PR_NUMBER,
+                "state": "OPEN",
+                "url": f"https://github.com/other/place/pull/{PR_NUMBER}",
+            }
+        ],
+    )
+    run_refused(run_cmd(repo), "gh_failed")
+
+
+def test_a_failed_cleanup_is_a_warning_not_a_refusal(repo: ScratchRepo) -> None:
+    gh_pr(repo, listed=False)
+    path = checkout_path(run_cmd(repo))  # leaves the bookmark and the checkout
+    gh_merge_flow(repo, repo.make_merge())
+    poll = Poll(repo, [poll_json(repo.x)])
+    res = run_cmd(repo, poll, env={"FAKE_GIT_FAIL_SUBCOMMAND": "push"})
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.lines[-1].startswith("PROMOTED commit=")
+    assert "warning: could not delete the bookmark" in res.stderr
+    assert bookmark_on_origin(repo)
+    assert not Path(path).exists(), "the checkout is still removed"
+
+
+def test_run_without_a_required_argument_is_a_usage_error(repo: ScratchRepo) -> None:
+    for drop in ["--parent", "--commit", "--development", "--staging", "--release"]:
+        res = run_cmd(repo, drop=drop)
+        assert res.code == 2, drop
+        assert f"missing {drop}" in res.stderr
+    assert repo.git_calls() == []
+    assert repo.gh.calls() == []
+
+
+def test_run_takes_no_pr_argument(repo: ScratchRepo) -> None:
+    res = repo.run(
+        PROMOTE,
+        "run",
+        "--parent",
+        PARENT,
+        "--commit",
+        repo.x,
+        "--pr",
+        "3",
+        *repo.roles.args(),
+    )
+    assert res.code == 2
+    assert "not an option of run" in res.stderr
+
+
+def test_a_bad_poll_setting_is_a_usage_error(repo: ScratchRepo) -> None:
+    gh_pr(repo)
+    poll = Poll(repo, [poll_json(repo.x)])
+    res = run_cmd(repo, poll, env={"RELEASE_TESTING_POLL_BOUND": "soon"})
+    assert res.code == 2
+    assert "RELEASE_TESTING_POLL_BOUND" in res.stderr
+
+
+def test_the_wait_and_merge_steps_live_in_one_function() -> None:
+    """Task 9 (merge) calls the same function, so the merge line exists once."""
+    text = PROMOTE.read_text(encoding="utf-8")
+    assert text.count("wait_and_merge() {") == 1
+    assert text.count("gh pr merge") >= 1
+    assert len(re.findall(r"^\s*out=\$\(gh pr merge ", text, flags=re.M)) == 1

Codegraph context: index_state: unverified (graph:foreign_index); checked_at: 2026-12-12T05:31:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-testing-skill; projectPath: none. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Dependents of the changed file not in the diff: tests/skills/test_worker_contract.py, tests/skills/test_issue_protocol.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md, docs/designs/sc-issue-command.md, docs/designs/peer-coordinator-checks.md (all mention issue_prepare; none changed by this task).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
index e0917598b..e199b5ecb 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh
@@ -13,14 +13,15 @@
 #   CHECK_OK commit=<40 hex> version=<V> tree=<40 hex>        exit 0
 #   REFUSE <token>: <what to do>                              exit 1
 #   usage text on stderr only                                 exit 2
-#   run prints one line per step (done <step> ..., already_final <step> ...), then one of
+#   run prints one line per step (done <step> ..., already_final <step> ..., among them
+#   already_final open_pr pr=<n> when the pull request exists), then one of
 #   NEXT open_pr (two commands follow), WAITING needs_approval pr=<n>   exit 1
 #   PROMOTED commit=<M> source=<X> pr=<n>                               exit 0
 #   or a REFUSE line. Cleanup problems are warning lines on stderr only.
 # Tokens  : no_staging not_on_development already_on_staging version_not_ready
 #           staging_differs release_not_contained (the six lines of check, in that order);
 #           checks_not_green pr_head_moved tree_differs (run);
-#           git_old gh_failed git_failed no_origin (generic, shared by every subcommand).
+#           git_old gh_failed no_origin (generic, shared by every subcommand).
 # Contract: no stdin read, no prompt. check changes no remote and no ref: it runs
 #           git fetch --no-tags origin (remote-tracking copies only), read-only git calls
 #           and one read of a gh api path under repos/<R>/.
@@ -218,7 +219,7 @@ check_version_files() {
     # Case 2: the tag already exists (checked before the entries case: a tagged version
     # with new entries means the next release has not been prepared, not that prep is open).
     tags=$(git ls-remote --tags origin "refs/tags/v$VERSION" </dev/null 2>/dev/null) ||
-        refuse git_failed "git ls-remote --tags origin failed"
+        refuse gh_failed "git ls-remote --tags origin failed"
     if [ -n "$tags" ]; then
         refuse version_not_ready "tag v$VERSION exists, so no release prep is merged on $sha7; start the next release with '/sc:release-prep' (no version prints a proposal)."
     fi
@@ -246,7 +247,7 @@ do_check() {
     local out rc merged printed
 
     # The fetch only refreshes the remote-tracking copies (no tags, so no local tag appears).
-    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse git_failed "git fetch origin failed"
+    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
 
     # Line 1: the staging branch exists on the remote.
     out=$(gh api "repos/$R/git/ref/heads/$STG" --silent </dev/null 2>&1)
@@ -273,7 +274,7 @@ do_check() {
     if [ "$rc" -eq 0 ]; then
         refuse already_on_staging "${X:0:7} is already on the staging branch ($STG): there is nothing to promote."
     elif [ "$rc" -ne 1 ]; then
-        refuse git_failed "git merge-base --is-ancestor failed on ${X:0:7} and origin/$STG"
+        refuse gh_failed "git merge-base --is-ancestor failed on ${X:0:7} and origin/$STG"
     fi
 
     # Line 4: version files, changelog, tag.
@@ -283,13 +284,13 @@ do_check() {
     # Line 5: putting X on staging adds nothing and loses nothing. A conflict exits 1 and a
     # different tree exits 0, so the exit code is tested first, then the printed tree.
     TREE_X=$(git rev-parse --verify "${X}^{tree}" </dev/null 2>/dev/null) ||
-        refuse git_failed "cannot read the tree of ${X:0:7}"
+        refuse gh_failed "cannot read the tree of ${X:0:7}"
     merged=$(git merge-tree --write-tree "origin/$STG" "$X" </dev/null 2>/dev/null)
     rc=$?
     case "$rc" in
         0) ;;
         1) refuse staging_differs "merging ${X:0:7} into the staging branch ($STG) conflicts: staging holds changes development lacks. Open a pull request from staging into development, a person merges it, then run again." ;;
-        *) refuse git_failed "git merge-tree --write-tree failed (exit $rc)" ;;
+        *) refuse gh_failed "git merge-tree --write-tree failed (exit $rc)" ;;
     esac
     printed=${merged%%$'\n'*}
     if [ "$printed" != "$TREE_X" ]; then
@@ -363,10 +364,20 @@ find_poll_script() {
         refuse gh_failed "cannot find poll-ci-checks.sh under ~/.claude/skills/sc-pr-submit-protocol/scripts/ or the project .claude/skills/sc-pr-submit-protocol/scripts/"
 }
 
+# now_s: the time in seconds since the epoch, with a fraction where date supports %N.
+now_s() {
+    local t
+    t=$(date +%s.%N 2>/dev/null)
+    [[ "$t" =~ ^[0-9]+\.[0-9]+$ ]] || t=$(date +%s)
+    printf '%s\n' "$t"
+}
+
 # wait_and_merge <pr> <expected head or empty>: steps 3 and 4 of D3.3, shared by run and merge.
 #   - merged already: prints already_final and sets MERGE_SHA (no wait, no write);
-#   - waits for the checks of the head (at most RELEASE_TESTING_POLL_BOUND seconds, default
-#     1800, one poll per RELEASE_TESTING_POLL_INTERVAL seconds, default 30; both settings
+#   - waits for the checks of the head (stops once the wall time since the first poll reaches
+#     RELEASE_TESTING_POLL_BOUND seconds, default 1800, so the run time of a poll counts and
+#     the wait ends at most one poll after the bound; at least one poll always happens; a
+#     sleep of RELEASE_TESTING_POLL_INTERVAL seconds, default 30, follows each poll; both settings
 #     exist so the tests can shorten them): a red check, or no run of the Tests workflow in
 #     time, refuses checks_not_green; a head that is not the expected one (or, with no
 #     expected head, not the head first read) refuses pr_head_moved;
@@ -374,7 +385,7 @@ find_poll_script() {
 #   - a pull request without an approving review prints WAITING needs_approval and exits 1;
 #   - otherwise merges pinned to the head and sets MERGE_SHA. It never approves anything.
 wait_and_merge() {
-    local pr=$1 expect=$2 bound interval attempts i green=0 why out state head failed
+    local pr=$1 expect=$2 bound interval start elapsed green=0 why out state head failed
     read_pr "$pr"
     if wait_merged "$pr"; then
         return 0
@@ -388,11 +399,12 @@ wait_and_merge() {
     interval=${RELEASE_TESTING_POLL_INTERVAL:-30}
     [[ "$bound" =~ ^[0-9]+(\.[0-9]+)?$ ]] && [[ "$interval" =~ ^[0-9]+(\.[0-9]+)?$ ]] ||
         usage_error "RELEASE_TESTING_POLL_BOUND and RELEASE_TESTING_POLL_INTERVAL must be numbers of seconds"
-    attempts=$(awk -v b="$bound" -v i="$interval" 'BEGIN { n = (i > 0) ? b / i : 1; m = int(n); if (m < n) m++; if (m < 1) m = 1; print m }')
     find_poll_script
 
     why="no poll answered"
-    for ((i = 1; i <= attempts; i++)); do
+    start=$(now_s)
+    elapsed=0
+    while :; do
         out=$(bash "$POLL" --pr "$pr" --repo "$R" </dev/null 2>/dev/null) ||
             refuse gh_failed "poll-ci-checks.sh failed on pull request $pr"
         state=$(jq -r '.state // ""' <<<"$out" 2>/dev/null) ||
@@ -412,9 +424,12 @@ wait_and_merge() {
                 ;;
             *) why="the checks of pull request $pr are still running" ;;
         esac
-        [ "$i" -lt "$attempts" ] && sleep "$interval"
+        # The bound is wall time, so the run time of each poll counts; one poll always happens.
+        elapsed=$(awk -v s="$start" -v n="$(now_s)" 'BEGIN { print n - s }')
+        awk -v e="$elapsed" -v b="$bound" 'BEGIN { exit !(e >= b) }' && break
+        sleep "$interval"
     done
-    [ "$green" -eq 1 ] || refuse checks_not_green "$why after waiting ${bound} seconds: run again when the Tests workflow has finished."
+    [ "$green" -eq 1 ] || refuse checks_not_green "$why after waiting $(awk -v e="$elapsed" 'BEGIN { printf "%.0f", e }') seconds (the bound is ${bound}): run again when the Tests workflow has finished."
     [ "$head" = "$expect" ] ||
         refuse pr_head_moved "the checks ran on ${head:0:7}, not on the head ${expect:0:7} of pull request $pr: a push changed it. Run again."
 
@@ -477,10 +492,10 @@ remote_tip() {
 # step_bookmark (step 1, first half): the branch promote-<sha7> on origin at X.
 step_bookmark() {
     local tip
-    tip=$(remote_tip "$BM") || refuse git_failed "git ls-remote origin failed"
+    tip=$(remote_tip "$BM") || refuse gh_failed "git ls-remote origin failed"
     if [ -z "$tip" ]; then
         git push origin "$X:refs/heads/$BM" </dev/null >/dev/null 2>&1 ||
-            refuse git_failed "pushing the bookmark $BM to origin failed (the staging rules may refuse a promote-* branch)"
+            refuse gh_failed "pushing the bookmark $BM to origin failed (the staging rules may refuse a promote-* branch)"
         printf 'done bookmark branch=%s commit=%s\n' "$BM" "$X"
     elif [ "$tip" = "$X" ]; then
         printf 'already_final bookmark branch=%s commit=%s\n' "$BM" "$X"
@@ -499,7 +514,7 @@ step_checkout() {
         printf 'already_final checkout path=%s\n' "$WT"
         return 0
     fi
-    WT=$(mktemp -d "${TMPDIR:-/tmp}/promote-${X:0:7}.XXXXXX") || refuse git_failed "cannot make a temporary folder"
+    WT=$(mktemp -d "${TMPDIR:-/tmp}/promote-${X:0:7}.XXXXXX") || refuse gh_failed "cannot make a temporary folder"
     if git rev-parse --verify --quiet "refs/heads/$BM" </dev/null >/dev/null 2>&1; then
         tip=$(git rev-parse "refs/heads/$BM" </dev/null 2>/dev/null)
         if [ "$tip" != "$X" ]; then
@@ -507,10 +522,10 @@ step_checkout() {
             refuse pr_head_moved "the local branch $BM is at ${tip:0:7}, not at ${X:0:7}: delete it, then run again."
         fi
         git worktree add "$WT" "$BM" </dev/null >/dev/null 2>&1 ||
-            { rmdir "$WT"; refuse git_failed "git worktree add failed for $BM"; }
+            { rmdir "$WT"; refuse gh_failed "git worktree add failed for $BM"; }
     else
         git worktree add -b "$BM" "$WT" "$X" </dev/null >/dev/null 2>&1 ||
-            { rmdir "$WT"; refuse git_failed "git worktree add -b $BM failed"; }
+            { rmdir "$WT"; refuse gh_failed "git worktree add -b $BM failed"; }
     fi
     printf 'done checkout path=%s\n' "$WT"
 }
@@ -518,13 +533,13 @@ step_checkout() {
 # step_verify (step 5): the merge commit has X as its second parent and the tree of X.
 step_verify() {
     local second tree_m shown
-    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse git_failed "git fetch origin failed"
+    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
     git rev-parse --verify --quiet "${MERGE_SHA}^{commit}" </dev/null >/dev/null 2>&1 ||
-        refuse git_failed "the merge commit ${MERGE_SHA:0:7} is not in this checkout after a fetch"
+        refuse gh_failed "the merge commit ${MERGE_SHA:0:7} is not in this checkout after a fetch"
     second=$(git rev-parse --verify --quiet "${MERGE_SHA}^2" </dev/null 2>/dev/null) || second=""
     tree_m=$(git rev-parse --verify "${MERGE_SHA}^{tree}" </dev/null 2>/dev/null) || tree_m=""
     TREE_X=$(git rev-parse --verify "${X}^{tree}" </dev/null 2>/dev/null) ||
-        refuse git_failed "cannot read the tree of ${X:0:7}"
+        refuse gh_failed "cannot read the tree of ${X:0:7}"
     shown=${second:0:7}
     [ "$second" = "$X" ] ||
         refuse tree_differs "the merge commit ${MERGE_SHA:0:7} does not have ${X:0:7} as its second parent (it has ${shown:-none}): do not release it; the owner decides."
@@ -565,7 +580,7 @@ cmd_run() {
     parse_flags "parent commit development staging release" "$@"
     need_set parent commit development staging release
     preflight
-    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse git_failed "git fetch origin failed"
+    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
     resolve_commit
     BM="promote-${X:0:7}"
     PRE_MERGE_CHECK=1
@@ -583,6 +598,7 @@ cmd_run() {
             printf 'when the pull request is open, run this same promote.sh run command again.\n'
             exit 1
         fi
+        printf 'already_final open_pr pr=%s\n' "$PR"
     fi
     wait_and_merge "$PR" "$X"
     step_verify
diff --git a/tests/skills/test_release_testing_promote.py b/tests/skills/test_release_testing_promote.py
index af490a834..eeb3fe2cb 100644
--- a/tests/skills/test_release_testing_promote.py
+++ b/tests/skills/test_release_testing_promote.py
@@ -14,6 +14,7 @@ from __future__ import annotations
 import json
 import os
 import re
+import time
 from pathlib import Path
 
 import pytest
@@ -273,12 +274,12 @@ def test_git_new_enough_passes(repo: ScratchRepo, version: str) -> None:
     assert res.code == 0, (res.stdout, res.stderr)
 
 
-def test_git_failed_when_the_fetch_fails(repo: ScratchRepo) -> None:
-    refused(check(repo, env={"FAKE_GIT_FAIL_SUBCOMMAND": "fetch"}), "git_failed")
+def test_gh_failed_when_the_fetch_fails(repo: ScratchRepo) -> None:
+    refused(check(repo, env={"FAKE_GIT_FAIL_SUBCOMMAND": "fetch"}), "gh_failed")
 
 
-def test_git_failed_when_the_tag_listing_fails(repo: ScratchRepo) -> None:
-    refused(check(repo, env={"FAKE_GIT_LS_REMOTE": "FAIL"}), "git_failed")
+def test_gh_failed_when_the_tag_listing_fails(repo: ScratchRepo) -> None:
+    refused(check(repo, env={"FAKE_GIT_LS_REMOTE": "FAIL"}), "gh_failed")
 
 
 @pytest.mark.parametrize("url", ["none", "/srv/not/a/github/url", "git@example.com:x"])
@@ -514,7 +515,10 @@ def poll_json(
 class Poll:
     """A fake poll-ci-checks.sh that answers its i-th call with ``outputs[i]``."""
 
-    def __init__(self, repo: ScratchRepo, outputs: list[dict]) -> None:
+    def __init__(
+        self, repo: ScratchRepo, outputs: list[dict], delay: float = 0
+    ) -> None:
+        """``delay``: seconds each fake poll itself takes before it answers."""
         self.dir = repo.root / "poll"
         self.dir.mkdir()
         for i, out in enumerate(outputs):
@@ -522,6 +526,7 @@ class Poll:
         self.script = self.dir / "poll.sh"
         self.script.write_text(
             "#!/bin/bash\n"
+            f"sleep {delay}\n"
             'dir=$(dirname "$0")\n'
             'n=$(cat "$dir/count" 2>/dev/null || echo 0)\n'
             'echo $((n + 1)) > "$dir/count"\n'
@@ -727,6 +732,49 @@ def test_run_polls_the_pr_of_origin_until_the_checks_are_clean(
     assert poll.args == [f"--pr {PR_NUMBER} --repo {REPO_SLUG}"] * 2
 
 
+def test_the_ci_wait_is_bounded_by_wall_time_not_by_attempts(
+    repo: ScratchRepo,
+) -> None:
+    """Each fake poll takes 1 s, the bound is 2 s: counting attempts (4) would wait 5 s or more."""
+    gh_pr(repo)
+    poll = Poll(repo, [poll_json(repo.x, "polling")], delay=1)
+    env = {
+        **poll.env(),
+        "RELEASE_TESTING_POLL_BOUND": "2",
+        "RELEASE_TESTING_POLL_INTERVAL": "0.5",
+    }
+    began = time.monotonic()
+    res = run_cmd(repo, env=env)
+    took = time.monotonic() - began
+    line = run_refused(res, "checks_not_green")
+    assert poll.count == 2, "stops after the poll that passes the bound"
+    assert took < 2 + 1 + 1.5, f"took {took:.1f}s: more than the bound plus one poll"
+    waited = re.search(r"after waiting (\d+) seconds \(the bound is 2\)", line)
+    assert waited and 2 <= int(waited.group(1)) <= 4, line
+
+
+def test_the_ci_wait_always_makes_one_poll(repo: ScratchRepo) -> None:
+    gh_pr(repo, review="REVIEW_REQUIRED")
+    poll = Poll(repo, [poll_json(repo.x)], delay=1)
+    env = {**poll.env(), "RELEASE_TESTING_POLL_BOUND": "0"}
+    res = run_cmd(repo, env=env)
+    assert poll.count == 1
+    assert f"WAITING needs_approval pr={PR_NUMBER}" in res.lines
+
+
+def test_a_rerun_with_an_open_pull_request_prints_already_final_open_pr_once(
+    repo: ScratchRepo,
+) -> None:
+    gh_pr(repo, review="REVIEW_REQUIRED")
+    poll = Poll(repo, [poll_json(repo.x)])
+    res = run_cmd(repo, poll)
+    assert res.lines.count(f"already_final open_pr pr={PR_NUMBER}") == 1, res.stdout
+    assert "NEXT open_pr" not in res.lines
+    assert res.lines.index(f"already_final open_pr pr={PR_NUMBER}") < res.lines.index(
+        f"WAITING needs_approval pr={PR_NUMBER}"
+    )
+
+
 @pytest.mark.parametrize("where", ["pull request", "poll"])
 def test_run_refuses_a_moved_head(repo: ScratchRepo, where: str) -> None:
     other = repo.base

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:482 anchor=".dev/designs/20261210-release-testing/design.md:85 step 1 Refusal column: gh_failed" chk=n,n,n,y family=token-set fix=refuse gh_failed (not git_failed) in step 1 and wherever a git or gh command fails; the design lists only git_old and gh_failed as generic tokens covers="Where this plan and the design differ, the design wins" first=A1 origin=new: step 1 refuses git_failed where the design says gh_failed (orchestrator read design.md:16 and :85)
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:395 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:368 "at most RELEASE_TESTING_POLL_BOUND seconds" chk=n,y,n,n family=ci-bound fix=measure the bound against elapsed time (SECONDS) so poll runtime counts toward the bound first=A1 origin=new: the loop counts attempts, so the real wait can exceed the stated bound and the message "after waiting 1800 seconds" can be untrue
F1.3 sev=blocking trigger=B1 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:574 anchor="Every step reads first and prints `already_final` when its work is done" chk=y,n,n,n family=already-final fix=print already_final open_pr pr=<n> in cmd_run when find_pr finds an OPEN pull request, and assert step 2 on a rerun first=A1 origin=new: step 2 prints nothing on a rerun when the pull request already exists

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:36
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:378
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:398
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:401
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:432
tests/skills/test_release_testing_promote.py:487
tests/skills/test_release_testing_promote.py:544
tests/skills/test_release_testing_promote.py:743
tests/skills/test_release_testing_promote.py:752
tests/skills/test_release_testing_promote.py:759
tests/skills/test_release_testing_promote.py:1026
tests/skills/test_release_testing_promote.py:1028
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:16
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:17
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:376
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:460
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:468
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:501
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:514
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:557
src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:601
tests/skills/test_release_testing_promote.py:630
tests/skills/test_release_testing_promote.py:694
tests/skills/test_release_testing_promote.py:697
tests/skills/test_release_testing_promote.py:765
tests/skills/test_release_testing_promote.py:771
tests/skills/test_release_testing_promote.py:773
tests/skills/test_release_testing_promote.py:869
tests/skills/test_release_testing_promote.py:877
tests/skills/test_release_testing_promote.py:892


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
