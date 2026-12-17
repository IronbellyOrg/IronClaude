9c24940c6cfc5998e8a0999db4c9f2f97a6708d5
Review one task for spec compliance.

Task brief: 
## Task 2: Make cmd_open remove its own older leftover and name any other holder

Depends on: Task 1

Edit `cmd_open` in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (the function at lines 624-715, dispatched at line 980; no other caller).

Define the folder prefix `ironclaude-release-` once, in a shell variable used by the folder line (674) and the new check. Replace the yes/no holder check at lines 700-702 (`other=$(git worktree list --porcelain ... found + 0)` then `fail open why=branch_checked_out_elsewhere "head=$head"`) with a lookup that collects every `worktree <path>` line seen before a `branch refs/heads/<head>` line (git normally holds a branch in one worktree, so the list normally has one path, but the code handles each holder). Decide who owns each holder: it is the script's own leftover only when its parent folder equals `dirname "$folder"` (the `real_path`-resolved temp root) and its name starts with the prefix. If any holder is not an own leftover, stop first with `fail open why=branch_checked_out_elsewhere "head=$head" "folder=<that holder path>"` and remove nothing. Otherwise remove each own leftover with the existing `worktree_remove` (dirty stays and fails `checkout_failed folder=<it>`; a caller inside it fails `inside_checkout`), then the run continues to the `local_branch_ahead` check at line 705.

On the `merge_back_done` return (lines 665-671) remove this version's own leftover folder when it exists before returning, so the folder is computed before that return. Leave the `wrong_state` handling of state `DONE` (lines 661-664) as it is.

Acceptance criteria:
- T2.AC1: All tests added in Task 1 pass, including the changed `test_open_branch_checked_out_elsewhere`, and the unchanged open tests of `tests/skills/test_release_protocol.py` still pass.
- T2.AC2: No `git worktree` call in the script carries `--force` or `-f`, and `open` still writes only `git worktree add`, `git worktree remove`, `git fetch` and `git worktree prune` (the comment above `cmd_open` and `assert_open_only_wrote_its_own_checkout` agree).
- T2.AC3: The header comment of `cmd_open` says it also removes the script's own older leftover checkouts that hold the head branch, and the `folder=` key is named in it.

Global constraints: 

- Edit only `src/superclaude/skills/sc-release-protocol/scripts/release.sh`, `src/superclaude/skills/sc-release-protocol/SKILL.md` and `tests/skills/test_release_protocol.py`. The `.claude/` copies come from `make sync-dev` and are not edited by hand.
- Every fix gets a test that is written and run first, fails on the unchanged code, and is saved with its failing output under `./artifacts/`. New tests read only tracked files (the skill, the script and the scratch repository the test file builds), never a file under `.dev/`.
- `worktree_remove` stays unforced: no `--force` or `-f` on any `git worktree` call, and a dirty checkout stays in place.
- The existing pins stay true: the DONE row prefix `| `DONE` | wave 6, after the `gh release view` line` and the phrase `fails with `why=wrong_state` in `DONE`` (test lines 4026-4029 and 4216), the absence of `outside `TAGGED`` from the DONE row (4217), the wave 5 header text (4037-4042), the wave 5 phrases (4199-4202), the substring `not on `TAGGED`` of The go section (4274) and the wave 6 order (4330-4340).
- Another pull request (issue 1374) may change the result block of the same SKILL.md. Keep every SKILL.md edit small and local, and do not touch the result block, the Return contract section or `templates/result.md`.
- Staging: `.dev/tasks/` stays staged (this package and its `./artifacts/` included); `.dev/issues/` and `.dev/troubleshoot/` are never committed, and no `.claude/` path is staged.
- Decided, no change: the go prompt that printed `Checks: FAILURE` (the script re-reads the checks at the tag, `release.sh:920`) and the go typed before it was asked (SKILL.md lines 82 and 177 already say only the exact reply counts). These two are recorded in the pull request, not changed.

Start sha: 9c24940c6cfc5998e8a0999db4c9f2f97a6708d5
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-release-protocol/scripts/release.sh b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
index 7922e590e..357ab9c17 100755
--- a/src/superclaude/skills/sc-release-protocol/scripts/release.sh
+++ b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
@@ -617,12 +617,30 @@ worktree_remove() {
     git worktree remove "$1" >/dev/null 2>&1 || fail open why=checkout_failed "folder=$1"
 }
 
+# The folder name of every temporary checkout of `open` starts with this prefix, then the kind and the version.
+FOLDER_PREFIX="ironclaude-release-"
+
+# own_leftover <path> <temp root>: succeeds only for a checkout this script makes: a direct child of
+# the temp root whose name starts with the folder prefix. Both halves count: a folder with the prefix
+# in another place is not ours.
+own_leftover() {
+    case "$(basename "$1")" in
+        "$FOLDER_PREFIX"*) ;;
+        *) return 1 ;;
+    esac
+    [ "$(dirname "$1")" = "$2" ]
+}
+
 # open <version> --kind release|back: makes the checkout `/sc:pr-submit` needs and prints the
 # two commands for the session; with an open pull request it only reports it. It never opens a
 # pull request itself. Writes: its own `git worktree add` and `git worktree remove` under
 # ${TMPDIR:-/tmp}, plus `git fetch` and `git worktree prune`, which write only git's metadata.
+# It also removes (never forced, a dirty one stays and is named) the script's own older leftover
+# checkouts that hold the wanted branch, which a finished release leaves behind under another
+# version's folder; a holder that is not its own stops `branch_checked_out_elsewhere` with
+# `folder=<holder>` and nothing removed.
 cmd_open() {
-    local head base wanted folder pr list n title body here tip other
+    local head base wanted folder pr list n title body here tip holders holder root
     case "$KIND" in
         release)
             head=$STG
@@ -662,16 +680,18 @@ cmd_open() {
         *" $ST_WORD "*) ;;
         *) fail open why=wrong_state "state=$ST_WORD" "kind=$KIND" ;;
     esac
+    folder=$(real_path "${TMPDIR:-/tmp}/${FOLDER_PREFIX}$KIND-$VERSION") || fail open why=checkout_failed step=tmpdir
     if [ "$KIND" = back ] && [ "$ST_WORD" = MERGED ]; then
         # Without a tag, `state` keeps printing MERGED after the merge-back lands, so a rerun must
-        # not prepare an empty pull request for a head that development already holds.
+        # not prepare an empty pull request for a head that development already holds. The
+        # checkout of this version is no longer needed either, so it goes.
         if git merge-base --is-ancestor "origin/$REL" "origin/$DEV" 2>/dev/null; then
+            [ ! -e "$folder" ] || worktree_remove "$folder"
             emit open skip why=merge_back_done
             return 0
         fi
         body="Bring release v$VERSION from $REL back into $DEV as a merge commit; no tag was made. The head is frozen: pr-submit records findings and changes nothing."
     fi
-    folder=$(real_path "${TMPDIR:-/tmp}/ironclaude-release-$KIND-$VERSION") || fail open why=checkout_failed step=tmpdir
     # shortcut: the newest 20 open pull requests of one head and base are read; a pair holds one,
     # so 20 is far beyond need; upgrade if that ever changes.
     list=$(gh pr list --repo "$REPO" --state open --base "$base" --head "$head" --json number --limit 20 2>/dev/null) ||
@@ -698,8 +718,17 @@ cmd_open() {
         fi
     fi
     if [ ! -e "$folder" ]; then
-        other=$(git worktree list --porcelain 2>/dev/null | awk -v b="refs/heads/$head" '$1 == "branch" && $2 == b {found = 1} END {print found + 0}')
-        [ "$other" = 0 ] || fail open why=branch_checked_out_elsewhere "head=$head"
+        # Every checkout that holds the head branch. One that is not this script's own stops the run
+        # first and is named; the script's own leftovers (an earlier release's folder) are removed.
+        holders=$(git worktree list --porcelain 2>/dev/null | awk -v b="refs/heads/$head" '$1 == "worktree" {p = substr($0, 10)} $1 == "branch" && $2 == b {print p}')
+        root=$(dirname "$folder")
+        while IFS= read -r holder; do
+            [ -z "$holder" ] || own_leftover "$holder" "$root" ||
+                fail open why=branch_checked_out_elsewhere "head=$head" "folder=$holder"
+        done <<<"$holders"
+        while IFS= read -r holder; do
+            [ -z "$holder" ] || worktree_remove "$holder"
+        done <<<"$holders"
         # -B resets an existing local branch to origin/<head>: that loses nothing only when the local
         # branch is already contained in it, so a local branch with unpublished commits stops here.
         if git show-ref -q --verify "refs/heads/$head" && ! git merge-base --is-ancestor "refs/heads/$head" "$tip"; then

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
