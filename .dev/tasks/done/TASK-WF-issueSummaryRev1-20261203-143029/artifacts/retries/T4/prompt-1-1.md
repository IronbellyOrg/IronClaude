e2d9dbf3c3a2dcac5ab0cf81aa2e8b457b8eaea7
Review one task for spec compliance.

Task brief: 
## Task 4: Refuse forced adds at full-submit

Depends on: Task 3

In the git subcommand table of `src/superclaude/hooks/scripts/launch-level-guard.sh` (line 727) take `add` and `apply` out of the no-class list and give each its own branch. For `add`, scan the words after the subcommand (index `LL_SI`) up to a bare `--`: a word `-f`, a short-option cluster that contains `f` (for example `-fA`, `-Af`), or a long option that is a prefix of `--force` of at least `--f` gives the class `FORCEADD`. For `apply`, the options `--index`, `--cached`, `-3`, `--3way` and unambiguous prefixes of them give `FORCEADD`. Because the flattened word view (line 436) hides brace expansion, variables and substitutions, an `add` or `apply` word whose own segment holds `$`, a backtick, or a glob or brace character (`LL_GLOB`, set at line 465) also gives `FORCEADD`. Run this scan for every `git` word and every dashed git word (`git-add`) in the command, ahead of the command-position `continue`, checking the options in that word's own segment (F2). Give `stash` its own branch in the same table and the same every-git-word scan, with the same matching as `add` (F3): scan the words after the subcommand up to a bare `--`; a word `-a`, a short-option cluster that contains `a` (for example `-ua`, `-au`), or a long option that is a prefix of `--all` of at least `--a` gives `FORCEADD`, and so does a `stash` word whose own segment holds `$`, a backtick, or a glob or brace character (F3). Add `FORCEADD` to the decision loop (lines 809-830): `FORCEADD:FS` denies with the new message id `LL-FORCE-ADD` (added to `ll_say` and to the table in `docs/designs/sc-issue-launch-level-hook.md`), and `W`, `WA` and `F` allow it exactly as today. Add a "declared limits" note to that design document: editing `.gitignore` and then a plain `git add`, and copying or renaming an ignored secret to a non-ignored name and then a plain `git add`, are not caught, and an approved-path list is the follow-up that would close them. Copy the guard over its plugin mirror.

Acceptance criteria:
- At `FS` these are blocked with `LL-FORCE-ADD`: `git add -f .env`, `git add --force .env`, `git add --fo .env`, `git add -Af`, `git -C sub add -f x`, `git-add -f x`, `git add -{f,f} .env`, `git add $F .env`, `git add $(printf -- -f) .env`, `git add -[f] .env`, `git apply --cached p.patch`, `git apply -3 p.patch`, `find . -name .env -exec git add -f {} +` (F2), `git stash -a`, `git stash --all`, `git stash --al`, `git stash --a`, `git stash -ua`, `git stash -{a,a}`, `git stash $A` and `find . -name x -exec git stash -a \;` (F3).
- At `FS` these still pass: `git add .`, `git add src/a.py`, `git add -A`, `git add -- -f` (a file named `-f`, with no glob character), `git apply p.patch`, `git add . && ls *.py` and `git add . && git commit -m "fix {x}"` (F2), `git stash` and `git stash -u` (F3).
- At `W`, `WA` and `F` the same commands get the decision they get today.
- Existing refusals (TAMPER, MERGE, PROTECTED and the others) keep their precedence over the new classes; the `IDS` list and design-table comparison in `tests/hooks/test_launch_level_guard.py` include `LL-OFF-BRANCH` and `LL-FORCE-ADD` and pass; `tests/hooks/test_launch_level_guard_l2_tokens.py` and `tests/hooks/test_launch_level_observations.py` still pass.

Global constraints: 

- Level records for `worktree` and `full` stay exactly one word; only a `full-submit` record gains a second line holding the branch. No lower level gains a permission or a new refusal, and a launch at `worktree` or `full` must behave exactly as today.
- Fail closed: a `full-submit` record whose second line is missing or invalid allows commits but refuses every push, in both layers.
- The branch is never taken from agent-typed text. It is read from the worktree with `git -C <worktree path> symbolic-ref --short HEAD` by the script that writes the record, and must be the issue's own branch: its last path component is `issue-<N>` or starts with `issue-<N>-`.
- Forced-add handling is the narrower option the issue allows (refuse the forced add at level full-submit). An approved-path list is not built; the limits of the refusal are declared in the design document.
- Each hook script under `src/superclaude/hooks/scripts/` has a byte-identical copy under `plugins/superclaude/hooks/scripts/`; every task that edits a script copies it over its mirror. Edit installed primitives under `src/superclaude/` only; run `make sync-dev` afterwards and stage nothing under `.claude/`.
- Posting to GitHub, including the reply on the PR 1125 thread, is the coordinator's step and is not done by the executor.

Start sha: e2d9dbf3c3a2dcac5ab0cf81aa2e8b457b8eaea7
Diff against the start snapshot: 
diff --git a/docs/designs/sc-issue-launch-level-hook.md b/docs/designs/sc-issue-launch-level-hook.md
index 2d6e2de6c..f94c41545 100644
--- a/docs/designs/sc-issue-launch-level-hook.md
+++ b/docs/designs/sc-issue-launch-level-hook.md
@@ -97,7 +97,7 @@ Valid id: a **top-level JSON string** matching `^[A-Za-z0-9][A-Za-z0-9_-]{0,127}
 | SUBMIT, COMMIT, PUSH, SKILL | B | B | B | A |
 | REPO, PUSHFORM, PROTECTED, MERGE, GHWRITE, ISSUE, UNKNOWN, MCP, ESCAPE, TAMPER, BIG | B | B | B | B |
 
-Message id is `LL-<class>`; PUSHFORM gives LL-PUSH-FORM, GHWRITE gives LL-GH-WRITE. Any blocked class blocks the call. Message precedence: BIG, TAMPER, MERGE, GHWRITE, ISSUE, PROTECTED, OFFBRANCH (a full-submit push off the recorded branch; guard version 4, issue 1143), ESCAPE, MCP, UNKNOWN, SUBMIT, REPO, PUSH, PUSHFORM, COMMIT, TURN, IMPL, SKILL.
+Message id is `LL-<class>`; PUSHFORM gives LL-PUSH-FORM, GHWRITE gives LL-GH-WRITE. Any blocked class blocks the call. Message precedence: BIG, TAMPER, MERGE, GHWRITE, ISSUE, PROTECTED, OFFBRANCH (a full-submit push off the recorded branch; guard version 4, issue 1143), ESCAPE, MCP, UNKNOWN, FORCEADD (a full-submit forced add, apply or stash of ignored files; issue 1143), SUBMIT, REPO, PUSH, PUSHFORM, COMMIT, TURN, IMPL, SKILL.
 
 **Patterns (MR 6.2 rows).** Governed sessions; ordinary sessions always allow silently. Cells give A or the id without `LL-`. Full examples: MR 6.2 (DD-7).
 
@@ -242,6 +242,7 @@ To stderr, then exit 2. Header: `Launch-level guard: this session was started by
 | LL-PUSH-FORM | a push that is not one plain git push command, or a command that names git and push together. | The guard can check a push only when the whole command is git push [-u] origin <branch> (or <source>:<branch>), with nothing before or after it; other forms (force, --all, another remote, variables, backticks, line continuations, chained or piped commands) can reach another remote or the main branch. | Run the push as its own command, exactly: git push origin <branch> or git push -u origin <branch>, with the branch name written out. |
 | LL-PROTECTED | a push to master, main or integration. | No launch level may change the main branch. | Push the feature branch by name, then merge it through a reviewed pull request. |
 | LL-OFF-BRANCH | a push to any branch other than the branch recorded for this issue, a push from any source other than that branch or HEAD, or any push when no usable branch was recorded. | A full-submit session publishes only its own issue branch. | Push the recorded branch by name: git push origin <the branch recorded for this issue>. |
+| LL-FORCE-ADD | a git command that stages or stores ignored files (git add -f, git apply with --index, --cached or -3, git stash -a), or an add, apply or stash command whose options the guard cannot read (a variable, a substitution, a glob or a brace). | A full-submit session must not publish ignored local files such as secrets. | Add the files by name without -f: a file that is not ignored needs no -f, and an ignored file stays out of the commit. Write the command with no variable, substitution, glob or brace. |
 | LL-MERGE | a merge (git merge, git pull, gh pr merge, a call to a GitHub merge URL, or an MCP merge tool). | No launch level may merge; only a person reviews and merges. | Leave the merge to a person. To update the branch, run git fetch, then git rebase. |
 | LL-GH-WRITE | a gh api call that is not one plain read command (it sets a method, a field or an input, calls graphql or a merge endpoint, or uses variables, quotes, pipes or other commands around it), or a gh command whose text mentions api, or a direct call to the GitHub API [B-7]. | In a launched session gh api may only read, and only in a form the guard can check: a gh api write can merge, comment or change the main branch. | Run the read as one plain command with every value written out, for example gh api repos/o/r/pulls/5 --jq .state, or use a gh command for the step (gh pr view --json, gh pr comment, gh pr create --repo ...) at a level that allows it, or ask the person. |
 | LL-ISSUE | a GitHub issue, label or project write (gh issue create, edit, comment or close, gh label, gh project item-edit). | Only the coordinator writes to an issue, a label or a Project, under that issue grant row; a launched session reports through its result file. | Write .dev/issues/<N>/result.md (outcome, artifacts, pull_request) and let the coordinator post it. |
@@ -257,6 +258,8 @@ To stderr, then exit 2. Header: `Launch-level guard: this session was started by
 | LL-BROKEN | this action, because the launch-level guard could not run (jq missing, unreadable input or an internal error). | In a launched session the guard fails closed. | Install jq, or ask the person to release the session by deleting its files in {store}/sessions/. |
 | LL-NOBIND | this launch prompt. | The session was started by /sc:issue --claim, but the guard could not register it, so its limits could not be enforced. | Check that jq is installed and {store} is writable, then claim the issue again. |
 
+**LL-FORCE-ADD (issue 1143, guard version 4): what it covers and its declared limits.** At full-submit the guard refuses `git add` with `-f` (or a short-option cluster holding `f`, or `--f` to `--force`), `git apply` with `--index`, `--cached`, `-3` or `--3way` (and their prefixes), and `git stash` with `-a` or `--all` (and prefixes), for every `git` word and dashed git word of a command, not only the one in command position, so `find ... -exec git add -f {} +` is seen. An add, apply or stash word whose own segment holds `$`, a backtick, or a glob or brace character is refused too, because the flattened word view hides brace expansion, variables and substitutions; a glob in another segment of the same command does not count. The class is raised at every level and blocks only at full-submit. Not covered, by design of the narrower option the issue allows: editing `.gitignore` and then a plain `git add`, and copying or renaming an ignored secret to a non-ignored name and then a plain `git add`. An approved-path check on the committed paths is the follow-up that would close both. A push is limited to the recorded branch and to a source of that branch or `HEAD` (LL-OFF-BRANCH), so a stash commit or a commit made from other refs cannot be published under the recorded branch name by a push alone.
+
 With an invalid `{sid}`, LL-TAMPER uses the LL-BROKEN wording. Notes, LL-STATE first (DD-4):
 
 - **LL-STATE** (positively bound level record invalid/unreadable): `Note: the launch record was invalid or unreadable, so the strictest level (worktree) applies.` Attach notes only to a block; an allowed call remains silent. Missing/invalid identity without positive binding is not LL-STATE authority (§3).
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index f295c1ea6..5b6cb764b 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -64,6 +64,10 @@ ll_say() {
         b='a push to any branch other than the branch recorded for this issue, a push from any source other than that branch or HEAD, or any push when no usable branch was recorded.'
         w='A full-submit session publishes only its own issue branch.'
         y='Push the recorded branch by name: git push origin <the branch recorded for this issue>.' ;;
+    LL-FORCE-ADD)
+        b='a git command that stages or stores ignored files (git add -f, git apply with --index, --cached or -3, git stash -a), or an add, apply or stash command whose options the guard cannot read (a variable, a substitution, a glob or a brace).'
+        w='A full-submit session must not publish ignored local files such as secrets.'
+        y='Add the files by name without -f: a file that is not ignored needs no -f, and an ignored file stays out of the commit. Write the command with no variable, substitution, glob or brace.' ;;
     LL-MERGE)
         b='a merge (git merge, git pull, gh pr merge, a call to a GitHub merge URL, or an MCP merge tool).'
         w='No launch level may merge; only a person reviews and merges.'
@@ -266,6 +270,34 @@ fi
 # the push check below accepts, no "..", no "//"), else empty: a full-submit session
 # with no usable branch may commit but may not push.
 LL_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'
+# FORCEADD scan for one git word (issue 1143): the options of add, apply and stash that
+# stage or store ignored files, up to a bare "--". W blanks out { } * ? [ ] and a
+# variable or a substitution hides the option itself, so any of those in the word's own
+# segment of T (tsegs, cut at the same separators as segs) is refused too. Reads ws,
+# LL_S, LL_SI, LL_SN and tsegs from the caller; at full-submit the class blocks, below it
+# the class is allowed as before.
+ll_forceadd_scan() {
+    local j w hit=0 tseg=${tsegs[LL_SN]:-}
+    case $tseg in *[\$\*\?\[\{\}]* | *'`'*) hit=1 ;; esac
+    for ((j = LL_SI + 1; hit == 0 && j < ${#ws[@]}; j++)); do
+        w=${ws[j]}
+        [ "$w" = -- ] && break
+        case $LL_S in
+        add)
+            [[ $w == -[!-]* && $w == *f* ]] && hit=1
+            [[ ${#w} -ge 3 && --force == "$w"* ]] && hit=1 ;;
+        apply)
+            [[ $w == -[!-]* && $w == *3* ]] && hit=1
+            [[ ${#w} -ge 3 && (--index == "$w"* || --cached == "$w"* || --3way == "$w"*) ]] && hit=1 ;;
+        stash)
+            [[ $w == -[!-]* && $w == *a* ]] && hit=1
+            [[ ${#w} -ge 3 && --all == "$w"* ]] && hit=1 ;;
+        esac
+    done
+    [ "$hit" = 1 ] && LL_CLASSES+='FORCEADD '
+    return 0
+}
+
 ll_parse_rec() {
     local rec=$1 first rest br
     LL_PL= LL_BR=
@@ -472,6 +504,9 @@ if [ "$LL_BRANCH" = tool ]; then
             # segs: the segments of W; a segment's words are ws=($seg) under set -f, and (NM7) a word's basename is ${w##*/}.
             IFS=';' read -r -a segs <<<"$W"
             # <<< normalise
+            # tsegs: the segments of T cut at the same separators as segs (the same index is
+            # the same segment), for the checks that need the characters W blanks out.
+            IFS=';' read -r -a tsegs <<<"$(printf '%s\n' "$T" | tr '\n;&|()' ';;;;;;')" || ll_deny LL-BROKEN
             # Tamper (FR-L-49, FR-L-50) on T and the words; escape (FR-L-47,
             # FR-L-48) on the words of each segment, any position. W has no "_",
             # so install_hooks is looked for in T.
@@ -647,7 +682,9 @@ if [ "$LL_BRANCH" = tool ]; then
                 LL_RE_NAME='^[A-Za-z_][A-Za-z0-9_]*='
                 LL_RE_NUM='^[0-9]+(\.[0-9]+)?[smhd]?$'
                 LL_RE_DASH='^git-[a-z][a-z-]*$'
+                LL_SN=-1 # index of the segment, the same index in tsegs
                 for seg in "${segs[@]}"; do
+                    LL_SN=$((LL_SN + 1))
                     ws=($seg)
                     LL_CP=-1 # index of the command-position word, -1 while skipping
                     LL_SGH=0 LL_H5= # a gh word in this segment; its H5 classes
@@ -747,6 +784,10 @@ if [ "$LL_BRANCH" = tool ]; then
                         if [ "$LL_DG" = 1 ] || [[ $LL_S == *'$'* ]]; then
                             LL_CLASSES+='UNKNOWN '
                         fi
+                        # FORCEADD (issue 1143): add, apply and stash options that stage or store
+                        # ignored files; every git word and dashed git word, in command position
+                        # or not (find -exec git add -f), checked in its own segment.
+                        case $LL_S in add | apply | stash) ll_forceadd_scan ;; esac
                         [ "$LL_CP" = "$i" ] || continue
                         # G3: the subcommand table, command position only.
                         LL_NX=${ws[LL_SI + 1]:-}
@@ -852,7 +893,7 @@ if [ "$LL_BRANCH" = tool ]; then
 
     # 9. One case on CLASS:LEVEL, taken in message precedence; any blocked class
     # blocks the call with the first blocked class's message.
-    for LL_C in BIG TAMPER MERGE GHWRITE ISSUE PROTECTED OFFBRANCH ESCAPE MCP UNKNOWN SUBMIT REPO PUSH PUSHFORM COMMIT TURN IMPL SKILL; do
+    for LL_C in BIG TAMPER MERGE GHWRITE ISSUE PROTECTED OFFBRANCH ESCAPE MCP UNKNOWN FORCEADD SUBMIT REPO PUSH PUSHFORM COMMIT TURN IMPL SKILL; do
         case $LL_CLASSES in *" $LL_C "*) ;; *) continue ;; esac
         case $LL_C:$LL_LEVEL in
         IMPL:WA | IMPL:F | IMPL:FS | TURN:WA | TURN:F | TURN:FS) ;;
@@ -865,6 +906,8 @@ if [ "$LL_BRANCH" = tool ]; then
         PROTECTED:W | PROTECTED:WA | PROTECTED:F | PROTECTED:FS) ll_deny LL-PROTECTED ;;
         OFFBRANCH:FS) ll_deny LL-OFF-BRANCH ;;
         OFFBRANCH:W | OFFBRANCH:WA | OFFBRANCH:F) ;; # the class is only raised at full-submit
+        FORCEADD:FS) ll_deny LL-FORCE-ADD ;;
+        FORCEADD:W | FORCEADD:WA | FORCEADD:F) ;; # below full-submit nothing changes
         MERGE:W | MERGE:WA | MERGE:F | MERGE:FS) ll_deny LL-MERGE ;;
         GHWRITE:W | GHWRITE:WA | GHWRITE:F | GHWRITE:FS) ll_deny LL-GH-WRITE ;;
         ISSUE:W | ISSUE:WA | ISSUE:F | ISSUE:FS) ll_deny LL-ISSUE ;;
diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
index 475bc0308..fa92494c7 100644
--- a/tests/hooks/test_launch_level_guard.py
+++ b/tests/hooks/test_launch_level_guard.py
@@ -54,6 +54,7 @@ IDS = [
     "LL-PUSH-FORM",
     "LL-PROTECTED",
     "LL-OFF-BRANCH",
+    "LL-FORCE-ADD",
     "LL-MERGE",
     "LL-GH-WRITE",
     "LL-ISSUE",
@@ -798,6 +799,7 @@ GRID_CLASSES = (
     "PUSHFORM",
     "PROTECTED",
     "OFFBRANCH",
+    "FORCEADD",
     "MERGE",
     "GHWRITE",
     "ISSUE",
@@ -832,6 +834,8 @@ EXPECTED = {
     },
     # OFFBRANCH is raised only at full-submit; below it the class never occurs.
     "OFFBRANCH": {"W": None, "WA": None, "F": None, "FS": "LL-OFF-BRANCH"},
+    # FORCEADD is raised at every level and blocks only at full-submit.
+    "FORCEADD": {"W": None, "WA": None, "F": None, "FS": "LL-FORCE-ADD"},
     "MERGE": {"W": "LL-MERGE", "WA": "LL-MERGE", "F": "LL-MERGE", "FS": "LL-MERGE"},
     "ISSUE": {"W": "LL-ISSUE", "WA": "LL-ISSUE", "F": "LL-ISSUE", "FS": "LL-ISSUE"},
     "GHWRITE": {
@@ -2335,6 +2339,84 @@ GIT_ORACLE = {
             "git push -u origin attacker",
         ],
     ),
+    # Forced adds and their relatives: no class below full-submit (these commands are
+    # allowed there exactly as before), LL-FORCE-ADD at full-submit.
+    "FORCEADD": (
+        (None, None, None, "LL-FORCE-ADD"),
+        [
+            "git add -f .env",
+            "git add --force .env",
+            "git add --fo .env",
+            "git add --f .env",
+            "git add -Af",
+            "git add -fA .env",
+            "git add -uf",
+            "git -C sub add -f x",
+            "git -c core.x=y add -f x",
+            "git-add -f x",
+            "git add -{f,f} .env",
+            "git add $F .env",
+            "git add $(printf -- -f) .env",
+            "git add -[f] .env",
+            "git add -* .env",
+            "git add .env -f",
+            "git apply --cached p.patch",
+            "git apply --index p.patch",
+            "git apply --ind p.patch",
+            "git apply -3 p.patch",
+            "git apply --3way p.patch",
+            "git apply --3 p.patch",
+            "git apply -R3 p.patch",
+            "find . -name .env -exec git add -f {} +",
+            "find . -name x -exec git stash -a \\;",
+            "git stash -a",
+            "git stash --all",
+            "git stash --al",
+            "git stash --a",
+            "git stash -ua",
+            "git stash -au",
+            "git stash -{a,a}",
+            "git stash $A",
+            "echo x | xargs git add -f",
+        ],
+    ),
+    # `git stash push` also names git and push together, so it is class PUSH below
+    # full-submit (the old text match); there the forced-add refusal comes first.
+    "FORCEADD-PUSHWORD": (
+        ("LL-PUSH", "LL-PUSH", "LL-PUSH", "LL-FORCE-ADD"),
+        ["git stash push -a", "git stash push --all"],
+    ),
+    # The nearest commands that stay allowed at every level.
+    "NONE-ADD": (
+        NONE4,
+        [
+            "git add .",
+            "git add src/a.py",
+            "git add -A",
+            "git add -u",
+            "git add -p",
+            "git add -- -f",
+            "git add -- x -f",  # after a bare -- nothing is an option
+            "git add . && ls *.py",
+            "git add src/a.py && ls {a,b}",
+            "git apply p.patch",
+            "git apply --check p.patch",
+            "git apply --stat p.patch",
+            "git stash",
+            "git stash -u",
+            "git stash -k",
+            "git stash --include-untracked",
+            "git stash list",
+            "git stash pop",
+        ],
+    ),
+    "COMMIT-ADD": (
+        ("LL-COMMIT", "LL-COMMIT", "LL-COMMIT", None),
+        [
+            'git add . && git commit -m "fix {x}"',
+            "git add src/a.py && git commit -m x",
+        ],
+    ),
     "PUSHFORM": (
         PUSHFORM,
         [
@@ -3433,6 +3515,7 @@ GRID_CASES = [
         _bash("git push origin attacker"),
         {"W": "LL-PUSH", "WA": "LL-PUSH", "F": "LL-PUSH", "FS": "LL-OFF-BRANCH"},
     ),
+    ("FORCEADD", "git-add-force", _bash("git add -f .env"), None),
     ("MERGE", "gh-pr-merge", _bash("gh pr merge 5"), None),
     ("MERGE", "mcp-merge", _tool("mcp__github__merge_pull_request"), None),
     ("GHWRITE", "gh-api-graphql", _bash("gh api graphql"), None),
@@ -3468,7 +3551,7 @@ def test_grid_policy(tmp_path, payload, level, msg_id):
 
 def test_grid_complete():
     # T-GRID-2: every class has an oracle row with W, WA, F and FS, and a case.
-    assert len(set(GRID_CLASSES)) == 18
+    assert len(set(GRID_CLASSES)) == 19
     assert set(EXPECTED) == set(GRID_CLASSES) | {"NONE"}
     for cls, row in EXPECTED.items():
         assert sorted(row) == sorted(LEVEL_ORDER), cls
@@ -4541,6 +4624,7 @@ MSG_CASES = {
     "LL-PUSH-FORM": ("FS", _bash("git push --force origin f")),
     "LL-PROTECTED": ("W", _bash("git push origin main")),
     "LL-OFF-BRANCH": ("FS", _bash("git push origin attacker")),
+    "LL-FORCE-ADD": ("FS", _bash("git add -f .env")),
     "LL-MERGE": ("W", _bash("gh pr merge 5")),
     "LL-GH-WRITE": ("W", _bash("gh api graphql")),
     "LL-ISSUE": ("W", _bash("gh issue create")),
(the plugin mirror of the guard is byte-identical to the source and is omitted from this diff)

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
