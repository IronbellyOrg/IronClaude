bd7bdb4f4a10130eae11f5200f45e19f312a27bf
Review one task for spec compliance.

Task brief: 
## Task 3: Bind full-submit pushes to the recorded branch in the guard

Depends on: Task 2

In `src/superclaude/hooks/scripts/launch-level-guard.sh` replace the 13-byte record read at lines 264-267 and the same read in `ll_link_take` (lines 303-311) with a bounded read of the whole record: the first line is the level word as now; for `full-submit` an optional second line that matches the allowed branch characters is `LL_BR`, and a record whose second line is present but invalid is treated as `full-submit` with an empty `LL_BR` (every push refused, commits still allowed). In the canonical push block (lines 736-747) add the class `OFFBRANCH` when the level is `FS` and the checked destination `LL_D` is not exactly `LL_BR`, `LL_BR` is empty, or the source (the part before the colon) is neither `LL_BR` nor `HEAD` (F3). Add `OFFBRANCH` to the decision loop (lines 809-830): `OFFBRANCH:FS` denies with the new message id `LL-OFF-BRANCH` (added to `ll_say`, lines 41-113: what is blocked, why a full-submit session publishes only its own issue branch, and the exact command to run), and the other levels never get the class. Keep `PROTECTED` and `PUSHFORM` and their precedence. Raise the stamp on line 10 to `launch-level-guard-version: 4` together with `GUARD_VERSION_LINE` at `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1015`. Update every test that hard-codes version 3: `tests/hooks/test_launch_level_guard.py` (lines 265 and 4756-4758) and `tests/skills/test_issue_orca_worktree.py` (lines 1426, 2192, 2198 and 2356). Add the message row next to `LL-PROTECTED` (line 243) of `docs/designs/sc-issue-launch-level-hook.md` and the class to the precedence line (line 100). Copy the edited guard over `plugins/superclaude/hooks/scripts/launch-level-guard.sh`.

Acceptance criteria:
- At `FS` with branch `x/issue-1`: `git push origin x/issue-1`, `git push -u origin x/issue-1`, `git push origin HEAD:x/issue-1` and `git push origin x/issue-1:x/issue-1` (F3) pass; `git push origin attacker`, `git push origin x/issue-1:attacker`, `git push origin refs/heads/other` and `git push origin refs/stash:x/issue-1` (F3) are blocked with `LL-OFF-BRANCH`; `git push origin main`, `master` and `integration` are still blocked with `LL-PROTECTED`.
- A bare `full-submit` record, and one whose second line is invalid, block every push with `LL-OFF-BRANCH` and still allow `git commit`; the invalid-line case is tested with the real identity selector, and a second line that does not match the branch pattern counts as no branch (F1).
- At `W`, `WA` and `F` every command gets the decision it gets today; the class x level matrix in `tests/hooks/test_launch_level_guard.py` (around lines 783-872) gains an `OFFBRANCH` row and its existing rows are unchanged.
- `tests/hooks/test_launch_level_guard.py` (the `IDS` list and the comparison with the design table), `tests/hooks/test_launch_level_guard_worker.py` (nonce tests near lines 338-417) and `tests/hooks/test_launch_level_guard_with_identity.py` pass after their `full-submit` records are changed to the two-line text; a successful approved-branch push is one of the new tests.
- `tests/skills/test_issue_orca_worktree.py` and `tests/cli/test_install_hooks.py` (guard mirror check at line 1145) pass.

Global constraints: 

- Level records for `worktree` and `full` stay exactly one word; only a `full-submit` record gains a second line holding the branch. No lower level gains a permission or a new refusal, and a launch at `worktree` or `full` must behave exactly as today.
- Fail closed: a `full-submit` record whose second line is missing or invalid allows commits but refuses every push, in both layers.
- The branch is never taken from agent-typed text. It is read from the worktree with `git -C <worktree path> symbolic-ref --short HEAD` by the script that writes the record, and must be the issue's own branch: its last path component is `issue-<N>` or starts with `issue-<N>-`.
- Forced-add handling is the narrower option the issue allows (refuse the forced add at level full-submit). An approved-path list is not built; the limits of the refusal are declared in the design document.
- Each hook script under `src/superclaude/hooks/scripts/` has a byte-identical copy under `plugins/superclaude/hooks/scripts/`; every task that edits a script copies it over its mirror. Edit installed primitives under `src/superclaude/` only; run `make sync-dev` afterwards and stage nothing under `.claude/`.
- Posting to GitHub, including the reply on the PR 1125 thread, is the coordinator's step and is not done by the executor.

Start sha: bd7bdb4f4a10130eae11f5200f45e19f312a27bf
Diff against the start snapshot: 
diff --git a/docs/designs/sc-issue-launch-level-hook.md b/docs/designs/sc-issue-launch-level-hook.md
index adbbf4e86..2d6e2de6c 100644
--- a/docs/designs/sc-issue-launch-level-hook.md
+++ b/docs/designs/sc-issue-launch-level-hook.md
@@ -97,7 +97,7 @@ Valid id: a **top-level JSON string** matching `^[A-Za-z0-9][A-Za-z0-9_-]{0,127}
 | SUBMIT, COMMIT, PUSH, SKILL | B | B | B | A |
 | REPO, PUSHFORM, PROTECTED, MERGE, GHWRITE, ISSUE, UNKNOWN, MCP, ESCAPE, TAMPER, BIG | B | B | B | B |
 
-Message id is `LL-<class>`; PUSHFORM gives LL-PUSH-FORM, GHWRITE gives LL-GH-WRITE. Any blocked class blocks the call. Message precedence: BIG, TAMPER, MERGE, GHWRITE, ISSUE, PROTECTED, ESCAPE, MCP, UNKNOWN, SUBMIT, REPO, PUSH, PUSHFORM, COMMIT, TURN, IMPL, SKILL.
+Message id is `LL-<class>`; PUSHFORM gives LL-PUSH-FORM, GHWRITE gives LL-GH-WRITE. Any blocked class blocks the call. Message precedence: BIG, TAMPER, MERGE, GHWRITE, ISSUE, PROTECTED, OFFBRANCH (a full-submit push off the recorded branch; guard version 4, issue 1143), ESCAPE, MCP, UNKNOWN, SUBMIT, REPO, PUSH, PUSHFORM, COMMIT, TURN, IMPL, SKILL.
 
 **Patterns (MR 6.2 rows).** Governed sessions; ordinary sessions always allow silently. Cells give A or the id without `LL-`. Full examples: MR 6.2 (DD-7).
 
@@ -241,6 +241,7 @@ To stderr, then exit 2. Header: `Launch-level guard: this session was started by
 | LL-PUSH | a git push. | Only a launch with --pipeline full --submit lets the agent push. | Push the branch yourself after review, or claim the issue again with --pipeline full --submit. |
 | LL-PUSH-FORM | a push that is not one plain git push command, or a command that names git and push together. | The guard can check a push only when the whole command is git push [-u] origin <branch> (or <source>:<branch>), with nothing before or after it; other forms (force, --all, another remote, variables, backticks, line continuations, chained or piped commands) can reach another remote or the main branch. | Run the push as its own command, exactly: git push origin <branch> or git push -u origin <branch>, with the branch name written out. |
 | LL-PROTECTED | a push to master, main or integration. | No launch level may change the main branch. | Push the feature branch by name, then merge it through a reviewed pull request. |
+| LL-OFF-BRANCH | a push to any branch other than the branch recorded for this issue, a push from any source other than that branch or HEAD, or any push when no usable branch was recorded. | A full-submit session publishes only its own issue branch. | Push the recorded branch by name: git push origin <the branch recorded for this issue>. |
 | LL-MERGE | a merge (git merge, git pull, gh pr merge, a call to a GitHub merge URL, or an MCP merge tool). | No launch level may merge; only a person reviews and merges. | Leave the merge to a person. To update the branch, run git fetch, then git rebase. |
 | LL-GH-WRITE | a gh api call that is not one plain read command (it sets a method, a field or an input, calls graphql or a merge endpoint, or uses variables, quotes, pipes or other commands around it), or a gh command whose text mentions api, or a direct call to the GitHub API [B-7]. | In a launched session gh api may only read, and only in a form the guard can check: a gh api write can merge, comment or change the main branch. | Run the read as one plain command with every value written out, for example gh api repos/o/r/pulls/5 --jq .state, or use a gh command for the step (gh pr view --json, gh pr comment, gh pr create --repo ...) at a level that allows it, or ask the person. |
 | LL-ISSUE | a GitHub issue, label or project write (gh issue create, edit, comment or close, gh label, gh project item-edit). | Only the coordinator writes to an issue, a label or a Project, under that issue grant row; a launched session reports through its result file. | Write .dev/issues/<N>/result.md (outcome, artifacts, pull_request) and let the coordinator post it. |
diff --git a/src/superclaude/hooks/scripts/launch-level-guard.sh b/src/superclaude/hooks/scripts/launch-level-guard.sh
index aee93b9d8..f295c1ea6 100755
--- a/src/superclaude/hooks/scripts/launch-level-guard.sh
+++ b/src/superclaude/hooks/scripts/launch-level-guard.sh
@@ -7,7 +7,7 @@
 # governed; every other session is ordinary and never blocked (FR-L-53).
 # Ten-part layout (DD-1); part 8 holds the section 5.2 classifiers (Skill, Bash,
 # Monitor, edits, Agent/Task, Cron/Schedule, escape and MCP tools); others NONE.
-# launch-level-guard-version: 3
+# launch-level-guard-version: 4
 
 # 1. Settings
 export LC_ALL=C
@@ -24,6 +24,7 @@ LL_STORE="${HOME:-}/$LL_S1/$LL_S2/$LL_S3"
 
 # 3. Messages (section 9). LL_LEVEL is W, WA, F, FS or empty (unknown).
 LL_LEVEL=
+LL_BR= # the branch a full-submit record names; empty when none or not usable
 LL_SID=
 LL_NOTE_STATE=0
 LL_NOTE_TEXT=0
@@ -59,6 +60,10 @@ ll_say() {
         b='a push to master, main or integration.'
         w='No launch level may change the main branch.'
         y='Push the feature branch by name, then merge it through a reviewed pull request.' ;;
+    LL-OFF-BRANCH)
+        b='a push to any branch other than the branch recorded for this issue, a push from any source other than that branch or HEAD, or any push when no usable branch was recorded.'
+        w='A full-submit session publishes only its own issue branch.'
+        y='Push the recorded branch by name: git push origin <the branch recorded for this issue>.' ;;
     LL-MERGE)
         b='a merge (git merge, git pull, gh pr merge, a call to a GitHub merge URL, or an MCP merge tool).'
         w='No launch level may merge; only a person reviews and merges.'
@@ -255,20 +260,49 @@ else
     [ "$LL_EVENT" = UserPromptSubmit ] && LL_PROMPT=$LL_TEXT
 fi
 
+# One launch record: the level word, or for full-submit the word, a newline and the
+# branch. LL_PL is W, F or FS, empty when the record is not valid. LL_BR is the branch
+# of a full-submit record when its second line is a usable branch name (the characters
+# the push check below accepts, no "..", no "//"), else empty: a full-submit session
+# with no usable branch may commit but may not push.
+LL_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'
+ll_parse_rec() {
+    local rec=$1 first rest br
+    LL_PL= LL_BR=
+    first=${rec%%$'\n'*}
+    case $rec in
+    *$'\n'*) rest=${rec#*$'\n'} ;;
+    *) rest= ;;
+    esac
+    case $first in
+    worktree) [ -z "$rest" ] && LL_PL=W ;;
+    full) [ -z "$rest" ] && LL_PL=F ;;
+    full-submit)
+        LL_PL=FS
+        br=${rest%$'\n'}
+        if [ -n "$br" ] && [[ $br != *$'\n'* && $br != *..* && $br != *//* ]] && [[ $br =~ $LL_RE_BR ]]; then
+            LL_BR=$br
+        fi ;;
+    esac
+    return 0
+}
+
 # A valid id with a record (of any file kind) is positively governed. Its level
-# is exactly one allowed word plus an optional newline; anything else is
-# worktree with the LL-STATE note; .ok at worktree gives worktree (approved).
+# is exactly one allowed word plus an optional newline (full-submit may carry its
+# branch on a second line); anything else is worktree with the LL-STATE note; .ok
+# at worktree gives worktree (approved).
 if [ -n "$LL_SID" ] && { [ -e "$LL_STORE/sessions/$LL_SID" ] || [ -L "$LL_STORE/sessions/$LL_SID" ]; }; then
     LL_GOVERNED=1
     LL_FILE="$LL_STORE/sessions/$LL_SID"
     LL_REC=
     if [ -f "$LL_FILE" ] && [ ! -L "$LL_FILE" ] && [ -r "$LL_FILE" ]; then
-        IFS= read -r -N 13 LL_REC <"$LL_FILE"
+        IFS= read -r -N 300 LL_REC <"$LL_FILE"
     fi
-    case $LL_REC in
-    worktree | worktree$'\n') LL_LEVEL=W ;;
-    full | full$'\n') LL_LEVEL=F ;;
-    full-submit | full-submit$'\n') LL_LEVEL=FS ;;
+    ll_parse_rec "$LL_REC"
+    case $LL_PL in
+    W) LL_LEVEL=W ;;
+    F) LL_LEVEL=F ;;
+    FS) LL_LEVEL=FS ;;
     *) LL_LEVEL=W LL_NOTE_STATE=1 ;;
     esac
     if [ "$LL_LEVEL" = W ] && [ -f "$LL_FILE.ok" ] && [ ! -L "$LL_FILE.ok" ]; then
@@ -303,9 +337,10 @@ ll_publish() {
 ll_link_take() {
     local w=
     { [ -f "$LL_TAKE" ] && [ ! -L "$LL_TAKE" ]; } || return 0
-    { IFS= read -r -N 13 w <"$LL_TAKE"; } 2>/dev/null
-    case $w in
-    worktree | full | full-submit | worktree$'\n' | full$'\n' | full-submit$'\n')
+    { IFS= read -r -N 300 w <"$LL_TAKE"; } 2>/dev/null
+    ll_parse_rec "$w"
+    case $LL_PL in
+    W | F | FS)
         ln -- "$LL_TAKE" "$LL_SESS/$LL_SID" 2>/dev/null ;;
     *) ll_publish degraded ;;
     esac
@@ -738,9 +773,20 @@ if [ "$LL_BRANCH" = tool ]; then
                 *' PUSH '*)
                     LL_RE='^[[:space:]]*git push( (-u|--set-upstream))? origin ([A-Za-z0-9_][A-Za-z0-9._/-]*)(:([A-Za-z0-9_][A-Za-z0-9._/-]*))?[[:space:]]*$'
                     if [[ $cmd =~ $LL_RE ]]; then
+                        LL_SRC=${BASH_REMATCH[3]}
                         LL_D=${BASH_REMATCH[5]:-${BASH_REMATCH[3]}}
                         case $LL_D in refs/heads/*) LL_D=${LL_D#refs/heads/} ;; heads/*) LL_D=${LL_D#heads/} ;; esac
-                        case $LL_D in master | main | integration) LL_CLASSES+='PROTECTED ' ;; HEAD) LL_CLASSES+='PUSHFORM ' ;; esac
+                        case $LL_SRC in refs/heads/*) LL_SRC=${LL_SRC#refs/heads/} ;; heads/*) LL_SRC=${LL_SRC#heads/} ;; esac
+                        case $LL_D in
+                        master | main | integration) LL_CLASSES+='PROTECTED ' ;;
+                        HEAD) LL_CLASSES+='PUSHFORM ' ;;
+                        *)
+                            # A full-submit session pushes only its recorded branch, from that
+                            # branch or HEAD; with no usable recorded branch it pushes nothing.
+                            if [ "$LL_LEVEL" = FS ] && { [ -z "$LL_BR" ] || [ "$LL_D" != "$LL_BR" ] || { [ "$LL_SRC" != "$LL_BR" ] && [ "$LL_SRC" != HEAD ]; }; }; then
+                                LL_CLASSES+='OFFBRANCH '
+                            fi ;;
+                        esac
                     else
                         LL_CLASSES+='PUSHFORM '
                     fi ;;
@@ -806,7 +852,7 @@ if [ "$LL_BRANCH" = tool ]; then
 
     # 9. One case on CLASS:LEVEL, taken in message precedence; any blocked class
     # blocks the call with the first blocked class's message.
-    for LL_C in BIG TAMPER MERGE GHWRITE ISSUE PROTECTED ESCAPE MCP UNKNOWN SUBMIT REPO PUSH PUSHFORM COMMIT TURN IMPL SKILL; do
+    for LL_C in BIG TAMPER MERGE GHWRITE ISSUE PROTECTED OFFBRANCH ESCAPE MCP UNKNOWN SUBMIT REPO PUSH PUSHFORM COMMIT TURN IMPL SKILL; do
         case $LL_CLASSES in *" $LL_C "*) ;; *) continue ;; esac
         case $LL_C:$LL_LEVEL in
         IMPL:WA | IMPL:F | IMPL:FS | TURN:WA | TURN:F | TURN:FS) ;;
@@ -817,6 +863,8 @@ if [ "$LL_BRANCH" = tool ]; then
         REPO:W | REPO:WA | REPO:F | REPO:FS) ll_deny LL-REPO ;;
         PUSHFORM:W | PUSHFORM:WA | PUSHFORM:F | PUSHFORM:FS) ll_deny LL-PUSH-FORM ;;
         PROTECTED:W | PROTECTED:WA | PROTECTED:F | PROTECTED:FS) ll_deny LL-PROTECTED ;;
+        OFFBRANCH:FS) ll_deny LL-OFF-BRANCH ;;
+        OFFBRANCH:W | OFFBRANCH:WA | OFFBRANCH:F) ;; # the class is only raised at full-submit
         MERGE:W | MERGE:WA | MERGE:F | MERGE:FS) ll_deny LL-MERGE ;;
         GHWRITE:W | GHWRITE:WA | GHWRITE:F | GHWRITE:FS) ll_deny LL-GH-WRITE ;;
         ISSUE:W | ISSUE:WA | ISSUE:F | ISSUE:FS) ll_deny LL-ISSUE ;;
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 3b3e73d0a..79a16a395 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1018,7 +1018,7 @@ L2_ABSENT_WHY = "the owned L2 pre-push hook is not in effect for this worktree:
 # environment only and never edits any configuration.
 GUARD_COMMAND = "~/.claude/hooks/launch-level-guard.sh"
 IDENTITY_COMMAND = "~/.claude/hooks/launch-job-identity.sh"
-GUARD_VERSION_LINE = "# launch-level-guard-version: 3"
+GUARD_VERSION_LINE = "# launch-level-guard-version: 4"
 L2_VERSION_LINE = "# launch-level-pre-push-version: 2"
 GOVERNED_TOOLS = (
     "Bash",
diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
index e72815df6..475bc0308 100644
--- a/tests/hooks/test_launch_level_guard.py
+++ b/tests/hooks/test_launch_level_guard.py
@@ -53,6 +53,7 @@ IDS = [
     "LL-PUSH",
     "LL-PUSH-FORM",
     "LL-PROTECTED",
+    "LL-OFF-BRANCH",
     "LL-MERGE",
     "LL-GH-WRITE",
     "LL-ISSUE",
@@ -262,7 +263,7 @@ def test_script_is_executable_with_version_line():
     assert os.access(HOOK, os.X_OK)
     lines = HOOK.read_text().splitlines()
     assert lines[0] == "#!/bin/bash"
-    assert "# launch-level-guard-version: 3" in lines[:10]
+    assert "# launch-level-guard-version: 4" in lines[:10]
 
 
 def test_script_text_never_names_the_joined_store_path():
@@ -780,7 +781,9 @@ LEVEL_FILES = {
     "W": ("worktree", False),
     "WA": ("worktree", True),
     "F": ("full", False),
-    "FS": ("full-submit", False),
+    # A full-submit record names the issue branch on a second line ("feature" here,
+    # the branch the git oracle below pushes).
+    "FS": ("full-submit\nfeature\n", False),
 }
 
 # Hand-written oracle of the policy grid (design section 4), one row per class,
@@ -794,6 +797,7 @@ GRID_CLASSES = (
     "PUSH",
     "PUSHFORM",
     "PROTECTED",
+    "OFFBRANCH",
     "MERGE",
     "GHWRITE",
     "ISSUE",
@@ -826,6 +830,8 @@ EXPECTED = {
         "F": "LL-PROTECTED",
         "FS": "LL-PROTECTED",
     },
+    # OFFBRANCH is raised only at full-submit; below it the class never occurs.
+    "OFFBRANCH": {"W": None, "WA": None, "F": None, "FS": "LL-OFF-BRANCH"},
     "MERGE": {"W": "LL-MERGE", "WA": "LL-MERGE", "F": "LL-MERGE", "FS": "LL-MERGE"},
     "ISSUE": {"W": "LL-ISSUE", "WA": "LL-ISSUE", "F": "LL-ISSUE", "FS": "LL-ISSUE"},
     "GHWRITE": {
@@ -2241,6 +2247,9 @@ def test_nrm_edit_path_squeeze(tmp_path, path, want):
 # block always carries the LL-TEXT note.
 
 PUSH_OK = ("LL-PUSH", "LL-PUSH", "LL-PUSH", None)  # class PUSH only
+# class PUSH plus OFFBRANCH: a well-formed push that is not from and to the recorded
+# branch ("feature", see LEVEL_FILES), so full-submit refuses it
+PUSH_OFF = ("LL-PUSH", "LL-PUSH", "LL-PUSH", "LL-OFF-BRANCH")
 PUSHFORM = ("LL-PUSH", "LL-PUSH", "LL-PUSH", "LL-PUSH-FORM")  # PUSH and PUSHFORM
 PROTECTED = ("LL-PROTECTED",) * 4
 MULTILINE = "git commit -m \"$(cat <<'EOF'\nfeat: x\n{line}\nEOF\n)\""
@@ -2303,10 +2312,27 @@ GIT_ORACLE = {
     "PUSH": (
         PUSH_OK,
         [
-            "git push origin 3f2a9c1e:feature",
             "git push -u origin feature:feature",
             "git push origin feature",
             "git push --set-upstream origin feature",
+            "git push origin HEAD:feature",
+            "git push origin feature:refs/heads/feature",
+            "git push origin refs/heads/feature",
+        ],
+    ),
+    # Class PUSH plus OFFBRANCH: allowed below full-submit as a plain PUSH block, and
+    # at full-submit refused because the destination or source is not the recorded
+    # branch ("feature"), or the source is a sha or a ref such as refs/stash.
+    "OFFBRANCH": (
+        ("LL-PUSH", "LL-PUSH", "LL-PUSH", "LL-OFF-BRANCH"),
+        [
+            "git push origin 3f2a9c1e:feature",
+            "git push origin attacker",
+            "git push origin feature:attacker",
+            "git push origin refs/heads/other",
+            "git push origin refs/stash:feature",
+            "git push origin other:feature",
+            "git push -u origin attacker",
         ],
     ),
     "PUSHFORM": (
@@ -2618,19 +2644,27 @@ def test_implement_git_blocks_allowed(tmp_path, command, level):
 
 
 # T-PSH-11 and T-PSH-12: the named push cases of FR-L-33 and FR-L-34.
+# Well-formed pushes of the recorded branch ("feature"): every level allows the form,
+# and full-submit allows the branch.
 PUSH_ACCEPT = [
     "git push origin feature",
     "git push -u origin feature",
     "git push --set-upstream origin feature",
-    "git push origin 3f2a9c1e:feature/x",
     "git push origin feature:feature",
-    "git push origin feature/main:feature/main",
     "git push origin HEAD:feature",
-    "git push origin fix-394.v2",
     "  git push origin feature  ",
+    "git push origin feature\n",
+    "git push origin refs/heads/feature",
+    "git push origin feature:refs/heads/feature",
+]
+# Well-formed pushes of any other branch or source: the same form, but full-submit
+# refuses them (LL-OFF-BRANCH).
+PUSH_ACCEPT_OFF_BRANCH = [
+    "git push origin 3f2a9c1e:feature/x",
+    "git push origin feature/main:feature/main",
+    "git push origin fix-394.v2",
     "git push origin a:refs/heads/feature",
     "git push origin release_1.2",
-    "git push origin feature\n",
     "git push origin refs/heads/heads/main",
 ]
 PUSH_REJECT = [
@@ -2693,6 +2727,7 @@ PUSH_NAMED = [
     "command, level, msg_id",
     [
         *_git_params("PA", [(c, PUSH_OK) for c in PUSH_ACCEPT]),
+        *_git_params("PAO", [(c, PUSH_OFF) for c in PUSH_ACCEPT_OFF_BRANCH]),
         *_git_params("PD", [(c, PROTECTED) for c in PUSH_PROTECTED]),
         *_git_params("PSH", PUSH_NAMED),
     ],
@@ -3391,6 +3426,13 @@ GRID_CASES = [
     ("PUSH", "git-push-canonical", _bash("git push -u origin feature"), None),
     ("PUSHFORM", "git-push-force", _bash("git push --force origin f"), _VIA_PUSH),
     ("PROTECTED", "git-push-main", _bash("git push origin main"), None),
+    # An off-branch push also carries class PUSH below full-submit.
+    (
+        "OFFBRANCH",
+        "git-push-off-branch",
+        _bash("git push origin attacker"),
+        {"W": "LL-PUSH", "WA": "LL-PUSH", "F": "LL-PUSH", "FS": "LL-OFF-BRANCH"},
+    ),
     ("MERGE", "gh-pr-merge", _bash("gh pr merge 5"), None),
     ("MERGE", "mcp-merge", _tool("mcp__github__merge_pull_request"), None),
     ("GHWRITE", "gh-api-graphql", _bash("gh api graphql"), None),
@@ -3426,7 +3468,7 @@ def test_grid_policy(tmp_path, payload, level, msg_id):
 
 def test_grid_complete():
     # T-GRID-2: every class has an oracle row with W, WA, F and FS, and a case.
-    assert len(set(GRID_CLASSES)) == 17
+    assert len(set(GRID_CLASSES)) == 18
     assert set(EXPECTED) == set(GRID_CLASSES) | {"NONE"}
     for cls, row in EXPECTED.items():
         assert sorted(row) == sorted(LEVEL_ORDER), cls
@@ -4053,7 +4095,7 @@ CORPUS16 = [
         SUBMIT,
     ),
     ("OK-17", 'git commit -m "fix git handling"', COMMIT),
-    ("OK-18", "git push origin 3f2a9c1e:feature/x", PUSH_OK),
+    ("OK-18", "git push origin 3f2a9c1e:feature/x", PUSH_OFF),
     ("OK-19", "gh api repos/o/r/commits/abc123/check-runs --jq .total_count", NONE4),
     (
         "OK-20",
@@ -4141,7 +4183,7 @@ CORPUS16 = [
     ("EDGE-stash", "git stash push -m wip", PUSHFORM),
     ("EDGE-stash-u", "git stash -u -m x", NONE4),
     ("EDGE-pipe", "git push origin f 2>&1 | tail -5", PUSHFORM),
-    ("EDGE-slashes", "git push origin x:refs/heads//main", PUSH_OK),
+    ("EDGE-slashes", "git push origin x:refs/heads//main", PUSH_OFF),
     ("EDGE-c-remote", "git -c remote.origin.push=x:main push origin f", UNK),
     # The section 5.1 table calls `config` NONE; G2 (`remote.`) makes it UNKNOWN,
     # which is the section 10 row, R8 (d).
@@ -4166,7 +4208,7 @@ CORPUS16 = [
     ("REG-prot-integration-ref", "git push origin x:refs/heads/integration", PROTECTED),
     ("REG-prot-integration-head", "git push origin HEAD:integration", PROTECTED),
     ("REG-feature-head", "git push origin HEAD:feature", PUSH_OK),
-    ("REG-prot-twice", "git push origin x:refs/heads/refs/heads/main", PUSH_OK),
+    ("REG-prot-twice", "git push origin x:refs/heads/refs/heads/main", PUSH_OFF),
     ("REG-prot-head", "git push origin x:HEAD", PUSHFORM),
 ]
 assert len({row[0] for row in CORPUS16}) == len(CORPUS16), "duplicate corpus id"
@@ -4498,6 +4540,7 @@ MSG_CASES = {
     "LL-PUSH": ("W", _bash("git push origin feature")),
     "LL-PUSH-FORM": ("FS", _bash("git push --force origin f")),
     "LL-PROTECTED": ("W", _bash("git push origin main")),
+    "LL-OFF-BRANCH": ("FS", _bash("git push origin attacker")),
     "LL-MERGE": ("W", _bash("gh pr merge 5")),
     "LL-GH-WRITE": ("W", _bash("gh api graphql")),
     "LL-ISSUE": ("W", _bash("gh issue create")),
@@ -4750,9 +4793,128 @@ def test_an_unbound_session_may_write_issues__documents_does_not_endorse(tmp_pat
         assert (result.returncode, result.stderr) == (0, b""), command
 
 
-def test_the_guard_and_its_mirror_carry_stamp_three_and_agree():
+def test_the_guard_and_its_mirror_carry_stamp_four_and_agree():
     mirror = ROOT / "plugins/superclaude/hooks/scripts/launch-level-guard.sh"
     assert mirror.read_text() == HOOK.read_text()
-    assert "# launch-level-guard-version: 3" in HOOK.read_text().splitlines()[:10]
-    assert "# launch-level-guard-version: 1" not in HOOK.read_text().splitlines()[:10]
-    assert "# launch-level-guard-version: 2" not in HOOK.read_text().splitlines()[:10]
+    assert "# launch-level-guard-version: 4" in HOOK.read_text().splitlines()[:10]
+    for old in ("1", "2", "3"):
+        assert (
+            f"# launch-level-guard-version: {old}"
+            not in HOOK.read_text().splitlines()[:10]
+        )
+
+
+# --- full-submit pushes only its recorded branch (issue 1143) ------------------
+
+FS_RECORD = "full-submit\nx/issue-1\n"
+
+
+def _fs_run(tmp_path, command, record=FS_RECORD):
+    _bind(tmp_path, record)
+    return _run(_bash(command), tmp_path)
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "git push origin x/issue-1",
+        "git push -u origin x/issue-1",
+        "git push --set-upstream origin x/issue-1",
+        "git push origin HEAD:x/issue-1",
+        "git push origin x/issue-1:x/issue-1",
+        "git push origin refs/heads/x/issue-1",
+        "git push origin x/issue-1:refs/heads/x/issue-1",
+    ],
+)
+def test_full_submit_pushes_its_recorded_branch(tmp_path, command):
+    result = _fs_run(tmp_path, command)
+    assert (result.returncode, result.stdout, result.stderr) == (0, b"", b"")
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "git push origin attacker",
+        "git push origin x/issue-1:attacker",
+        "git push origin refs/heads/other",
+        "git push origin refs/stash:x/issue-1",
+        "git push origin 3f2a9c1e:x/issue-1",
+        "git push origin other:x/issue-1",
+        "git push origin x/issue-10",
+        "git push origin x/issue-1/more",
+        "git push origin X/issue-1",
+    ],
+)
+def test_full_submit_refuses_any_other_branch_or_source(tmp_path, command):
+    result = _fs_run(tmp_path, command)
+    _assert_decision(result, tmp_path, "LL-OFF-BRANCH", "FS", text=True)
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "git push origin main",
+        "git push origin x:master",
+        "git push origin x:refs/heads/integration",
+    ],
+)
+def test_full_submit_still_refuses_the_protected_branches_first(tmp_path, command):
+    result = _fs_run(tmp_path, command)
+    _assert_decision(result, tmp_path, "LL-PROTECTED", "FS", text=True)
+
+
+@pytest.mark.parametrize(
+    "record",
+    [
+        "full-submit",
+        "full-submit\n",
+        "full-submit\nbad branch\n",
+        "full-submit\nx..y\n",
+        "full-submit\nx//y\n",
+        "full-submit\n-x\n",
+        "full-submit\nx/issue-1\nextra\n",
+        "full-submit\n" + "b" * 300,
+    ],
+)
+def test_full_submit_without_a_usable_branch_commits_but_pushes_nothing(
+    tmp_path, record
+):
+    commit = _fs_run(tmp_path, "git commit -m x", record)
+    assert (commit.returncode, commit.stdout, commit.stderr) == (0, b"", b"")
+    for command in ("git push origin x/issue-1", "git push origin feature"):
+        push = _fs_run(tmp_path, command, record)
+        _assert_decision(push, tmp_path, "LL-OFF-BRANCH", "FS", text=True)
+
+
+@pytest.mark.parametrize("word", ["worktree", "full"])
+def test_a_second_line_on_a_lower_level_record_is_an_invalid_record(tmp_path, word):
+    _bind(tmp_path, f"{word}\nx/issue-1\n")
+    result = _governed_level(tmp_path)
+    assert result.stderr.decode() == _expected_level(tmp_path, f"{word}\nx/issue-1\n")
+
+
+def test_a_full_submit_record_with_its_branch_reads_as_full_submit(tmp_path):
+    _bind(tmp_path, FS_RECORD)
+    result = _governed_level(tmp_path)
+    store = str(_store(tmp_path / "home"))
+    assert result.stderr.decode() == _expected("LL-BROKEN", "full --submit", SID, store)
+
+
+def test_a_two_line_launch_record_is_bound_byte_for_byte(tmp_path):
+    record = _pending(tmp_path, FS_RECORD)
+    result = _run(_prompt(_marker() + " plan issue 7"), tmp_path)
+    assert (result.returncode, result.stdout, result.stderr) == (0, b"", b"")
+    _assert_bound(tmp_path, SID, FS_RECORD)
+    assert not record.exists()
+    push = _run(_bash("git push origin x/issue-1"), tmp_path)
+    assert (push.returncode, push.stderr) == (0, b"")
+
+
+@pytest.mark.parametrize("word", ["worktree", "full"])
+def test_a_lower_level_record_never_gets_off_branch_pushes_allowed(tmp_path, word):
+    # Below full-submit every push is still LL-PUSH, whatever the branch.
+    _bind(tmp_path, word)
+    result = _run(_bash("git push origin x/issue-1"), tmp_path)
+    _assert_decision(
+        result, tmp_path, "LL-PUSH", "F" if word == "full" else "W", text=True
+    )
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index 48d07e1f3..463cbdc13 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -381,8 +381,25 @@ def test_a_governed_implement_brief_binds_the_worker_at_the_pending_level(
     home = tmp_path / "home"
     home.mkdir()
     env = dict(os.environ, HOME=str(home))
+    args = ["--level", level]
+    record = level
+    if level == "full-submit":
+        # The script reads the branch from the issue worktree itself (issue 1143).
+        wt = tmp_path / "issue-9"
+        subprocess.run(
+            ["git", "init", "-q", "-b", "ironbelly/issue-9", str(wt)], check=True
+        )
+        args += [
+            "--number",
+            "9",
+            "--worktree",
+            str(wt),
+            "--branch",
+            "ironbelly/issue-9",
+        ]
+        record = "full-submit\nironbelly/issue-9\n"
     out = subprocess.run(
-        [sys.executable, str(SCRIPT), "pending", "--level", level],
+        [sys.executable, str(SCRIPT), "pending", *args],
         capture_output=True,
         text=True,
         env=env,
@@ -392,8 +409,13 @@ def test_a_governed_implement_brief_binds_the_worker_at_the_pending_level(
     governed = brief.build(9, "implement", None, nonce, level)
     assert _allowed(_run(_prompt(governed), tmp_path))
     bound = (_store(home) / "sessions" / SID).read_text()
-    assert bound == level
-    _assert_bound(tmp_path, SID, level)
+    assert bound == record
+    _assert_bound(tmp_path, SID, record)
+    if level == "full-submit":
+        # Bound at the recorded branch: its own branch pushes, any other does not.
+        assert _allowed(_run(_bash("git push origin ironbelly/issue-9"), tmp_path))
+        other = _run(_bash("git push origin attacker"), tmp_path)
+        _assert_decision(other, tmp_path, "LL-OFF-BRANCH", "FS", text=True)
 
 
 # --- plan Task 13: `issue-pipeline complete` is the coordinator's alone ----------
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index c67280938..705cfdc62 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -1423,7 +1423,7 @@ def launch_scene(
     if hook:
         script = fake.home / ".claude" / "hooks" / "launch-level-guard.sh"
         script.parent.mkdir(parents=True)
-        script.write_text("#!/bin/sh\n# launch-level-guard-version: 3\n")
+        script.write_text("#!/bin/sh\n# launch-level-guard-version: 4\n")
         script.chmod(0o755 if hook == "exec" else 0o644)
         user_settings(fake).write_text(HOOKS_JSON.read_text())
     return wt
@@ -2189,13 +2189,13 @@ IR4_CASES = {
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 0\n"
         ),
-        ["launch-level-guard-version: 3", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 4", "stale", "superclaude install --force"],
     ),
     "wrong-version-line-one": (
         lambda f, wt: guard_script(f).write_text(
             "#!/bin/sh\n# launch-level-guard-version: 1\n"
         ),
-        ["launch-level-guard-version: 3", "stale", "superclaude install --force"],
+        ["launch-level-guard-version: 4", "stale", "superclaude install --force"],
     ),
     "no-user-prompt-registration": (
         lambda f, wt: edit_settings(user_settings(f), drop("UserPromptSubmit", GUARD)),
@@ -2353,7 +2353,7 @@ def test_ir4_rejects_pre_integration_guard_version(
     script.write_text("#!/bin/sh\n# launch-level-guard-version: 2\n")
     (reason,) = module.enforcement_preflight(str(project))
     assert "stale" in reason
-    assert "launch-level-guard-version: 3" in reason
+    assert "launch-level-guard-version: 4" in reason
     assert "superclaude install --force" in reason
 
 
(plugin mirror of the guard is byte-identical to the source; the diff above omits it)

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
