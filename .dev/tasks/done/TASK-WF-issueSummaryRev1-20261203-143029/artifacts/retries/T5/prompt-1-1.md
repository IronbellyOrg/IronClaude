39cd03c48dc96d6dfef1802155b200af7992da0b
Review one task for spec compliance.

Task brief: 
## Task 5: Bind the git push hook to the recorded branch

Depends on: Task 3

In `src/superclaude/hooks/scripts/launch-level-pre-push.sh`, when the actor is `governed` (session id from the identity line, `l2_actor` at lines 52-101), read that session's record from `$L2_HOME/.claude/state/launch-level/sessions/<session id>` (a regular file owned by the user, not a symlink, bounded read) and, only when its first line is `full-submit`, refuse any pushed record whose destination `F3` is not exactly `refs/heads/<branch>` from the second line, or when that line is missing, invalid or unreadable. Keep the three protected refs, the malformed-stream refusal (exit 2), exit 1 for a refusal, and the rule that an ordinary actor exits 0 without reading stdin; a governed session at `worktree` or `full` behaves as before. Add the refusal message `L2-OFF-BRANCH` next to `L2-PROTECTED` (line 198). Raise the stamp at line 2 to `launch-level-pre-push-version: 3` together with `L2_VERSION_LINE` at `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1016`; copy the hook over `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`; then set `L2_VERSION_LINE` in `tests/cli/test_install_hooks.py` (line 1151) to the new line and `L2_HOOK_SHA256` (line 1152) to the sha256 of the new file.

Acceptance criteria:
- `tests/hooks/test_launch_level_pre_push.py` shows: a governed full-submit session pushing `refs/heads/x/issue-1` exits 0; `refs/heads/attacker`, `refs/tags/v1` and a multi-ref push with one off-branch ref exit 1 with `L2-OFF-BRANCH`; a missing or invalid branch line exits 1, tested with the real identity selector (F1); governed `worktree` and `full` sessions refuse only the three protected refs; an ordinary actor exits 0 silently.
- The existing protected-ref cases for the `governed`, `unknown` and `human` actors and the malformed-record cases in `tests/hooks/test_launch_level_pre_push_records.py` pass unchanged.
- `tests/cli/test_install_hooks.py` (version line at 1166, sha256 pin at 1169-1175, mirror equality at 1163) and `tests/hooks/test_launch_level_pre_push.py` (version and hash read at 1108-1113) pass; `tests/skills/test_issue_orca_worktree.py` passes with the new `L2_VERSION_LINE` (checked at `orca_worktree.py:1380`).

Global constraints: 

- Level records for `worktree` and `full` stay exactly one word; only a `full-submit` record gains a second line holding the branch. No lower level gains a permission or a new refusal, and a launch at `worktree` or `full` must behave exactly as today.
- Fail closed: a `full-submit` record whose second line is missing or invalid allows commits but refuses every push, in both layers.
- The branch is never taken from agent-typed text. It is read from the worktree with `git -C <worktree path> symbolic-ref --short HEAD` by the script that writes the record, and must be the issue's own branch: its last path component is `issue-<N>` or starts with `issue-<N>-`.
- Forced-add handling is the narrower option the issue allows (refuse the forced add at level full-submit). An approved-path list is not built; the limits of the refusal are declared in the design document.
- Each hook script under `src/superclaude/hooks/scripts/` has a byte-identical copy under `plugins/superclaude/hooks/scripts/`; every task that edits a script copies it over its mirror. Edit installed primitives under `src/superclaude/` only; run `make sync-dev` afterwards and stage nothing under `.claude/`.
- Posting to GitHub, including the reply on the PR 1125 thread, is the coordinator's step and is not done by the executor.

Start sha: 39cd03c48dc96d6dfef1802155b200af7992da0b
Diff against the start snapshot: 
diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index c74b73c63..a2bf33119 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -1,13 +1,15 @@
 #!/bin/bash -p
-# launch-level-pre-push-version: 2
+# launch-level-pre-push-version: 3
 # Launch-level L2 git pre-push hook, IronbellyOrg/IronClaude issue #441.
 # Installed by the claim as <git-common-dir>/hooks/pre-push next to its data
 # file pre-push.launch-level (line 1: pinned HOME, line 2: pinned uv directory).
 # The actor is decided first by the launch-job identity selector; an ordinary
 # push exits 0 at once and silently, without reading stdin. A governed push to
 # refs/heads/main, refs/heads/master or refs/heads/integration is refused; an
-# unknown actor is refused only for those three refs. Exit 0 allows, 1 refuses, 2 refuses a malformed
-# stream. Arguments are ignored; no file is written and git is never called.
+# unknown actor is refused only for those three refs. A governed session whose level record
+# is full-submit (issue 1143) may push only to refs/heads/<the branch on the record's second
+# line>; with no usable branch on the record it pushes nothing. Exit 0 allows, 1 refuses, 2
+# refuses a malformed stream. Arguments are ignored; no file is written and git is never called.
 # -p: bash ignores BASH_ENV, ENV, SHELLOPTS and imported functions. Linux only.
 
 LC_ALL=C
@@ -23,6 +25,11 @@ L2_ACTOR=unknown
 L2_WHY=
 L2_RECORD=
 L2_REASON=
+L2_SID=   # the governed session id from the selector
+L2_FS=0   # 1 when that session's level record is full-submit
+L2_BR=    # the branch on a full-submit record; empty when missing or not usable
+L2_OFF=   # the first pushed ref a full-submit session may not push to
+L2_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'
 
 # FR-020: two absolute paths, each newline-terminated, in an owned regular file
 # that is neither group- nor other-writable. Sets L2_HOME and L2_UVDIR.
@@ -81,7 +88,7 @@ l2_actor() {
     [[ $out != *$'\n'* ]] || return
     local s1='^\{"status": "ordinary"\}$'
     local s2='^\{"status": "ordinary", "reason": "released"\}$'
-    local s3='^\{"status": "governed", "session_id": "[A-Za-z0-9][A-Za-z0-9_-]{0,127}"\}$'
+    local s3='^\{"status": "governed", "session_id": "([A-Za-z0-9][A-Za-z0-9_-]{0,127})"\}$'
     local s4='^\{"status": "unknown"\}$'
     # A path with a quote, backslash or control byte cannot be shown safely, so
     # it falls to the plain unknown why.
@@ -90,6 +97,7 @@ l2_actor() {
         L2_ACTOR=ordinary
     elif [[ $out =~ $s3 ]]; then
         L2_ACTOR=governed
+        L2_SID=${BASH_REMATCH[1]}
     elif [[ $out =~ $s4 ]]; then
         L2_WHY='identity unknown'
     elif [[ $out =~ $s5 ]]; then
@@ -100,6 +108,34 @@ l2_actor() {
     # Every other line stays unknown with why 'identity unknown'.
 }
 
+# Issue 1143: the level record of the governed session, read after the selector has
+# accepted it. Sets L2_FS=1 when its first line is full-submit, and L2_BR to the branch on
+# its second line when that line is a usable branch name (the same characters, no "..",
+# no "//" as the L1 guard). A record that cannot be read leaves L2_FS=0: the selector
+# already validated this record, so the existing protected-ref rule stays the floor.
+l2_level() {
+    local file rec first rest br
+    L2_FS=0
+    L2_BR=
+    [[ -n $L2_SID ]] || return 0
+    file=$L2_HOME/.claude/state/launch-level/sessions/$L2_SID
+    [[ -f $file && ! -L $file && -O $file ]] || return 0
+    rec=
+    IFS= read -r -N 300 rec <"$file" 2>/dev/null
+    first=${rec%%$'\n'*}
+    [[ $first == full-submit ]] || return 0
+    L2_FS=1
+    case $rec in
+    *$'\n'*) rest=${rec#*$'\n'} ;;
+    *) rest= ;;
+    esac
+    br=${rest%$'\n'}
+    if [[ -n $br && $br != *$'\n'* && $br != *..* && $br != *//* && $br =~ $L2_RE_BR ]]; then
+        L2_BR=$br
+    fi
+    return 0
+}
+
 # FR-004: split one record from the right; field 1 keeps its spaces.
 l2_split() {
     local rest=$1
@@ -152,13 +188,18 @@ l2_record() {
         L2_BAD_CHECK=$L2_CHECK
         return
     fi
-    [[ -z $L2_HIT ]] || return
     for p in "${L2_PROTECTED[@]}"; do
-        if [[ $F3 == "$p" ]]; then
+        if [[ -z $L2_HIT && $F3 == "$p" ]]; then
             L2_HIT=$p
             return
         fi
     done
+    # A full-submit session pushes only refs/heads/<its recorded branch>.
+    if [[ $L2_FS == 1 && -z $L2_OFF ]]; then
+        if [[ -z $L2_BR || $F3 != "refs/heads/$L2_BR" ]]; then
+            L2_OFF=$F3
+        fi
+    fi
 }
 
 # NFR-010: read stdin to EOF in 4096-byte chunks; read -d '' stops at a NUL, so
@@ -186,6 +227,7 @@ l2_read() {
 
 l2_actor
 [[ $L2_ACTOR != ordinary ]] || exit 0
+[[ $L2_ACTOR != governed ]] || l2_level
 l2_read
 
 L2_P='launch-level pre-push:'
@@ -193,9 +235,15 @@ if [[ -n $L2_BAD_N ]]; then
     printf '%s\n' "$L2_P L2-MALFORMED: git sent pre-push record $L2_BAD_N that this hook cannot read ($L2_BAD_CHECK); the whole push was refused." >&2
     exit 2
 fi
-[[ -n $L2_HIT ]] || exit 0
+[[ -n $L2_HIT || -n $L2_OFF ]] || exit 0
 if [[ $L2_ACTOR == governed ]]; then
-    printf '%s\n' "$L2_P L2-PROTECTED: a governed launch session may not push to $L2_HIT; the whole push was refused. A person releases the session as the claim's launch result describes." >&2
+    if [[ -n $L2_HIT ]]; then
+        printf '%s\n' "$L2_P L2-PROTECTED: a governed launch session may not push to $L2_HIT; the whole push was refused. A person releases the session as the claim's launch result describes." >&2
+    elif [[ -n $L2_BR ]]; then
+        printf '%s\n' "$L2_P L2-OFF-BRANCH: a governed full-submit launch session may push only to refs/heads/$L2_BR, not to $L2_OFF; the whole push was refused." >&2
+    else
+        printf '%s\n' "$L2_P L2-OFF-BRANCH: a governed full-submit launch session whose record names no usable branch may not push to $L2_OFF; the whole push was refused." >&2
+    fi
     exit 1
 fi
 L2_ROUTE="$L2_P to push there, a person fixes the cause (check $L2_DATA and ~/.claude/hooks/launch-job-identity.sh) or releases the session by deleting its level record."
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 79a16a395..b846a615a 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1019,7 +1019,7 @@ L2_ABSENT_WHY = "the owned L2 pre-push hook is not in effect for this worktree:
 GUARD_COMMAND = "~/.claude/hooks/launch-level-guard.sh"
 IDENTITY_COMMAND = "~/.claude/hooks/launch-job-identity.sh"
 GUARD_VERSION_LINE = "# launch-level-guard-version: 4"
-L2_VERSION_LINE = "# launch-level-pre-push-version: 2"
+L2_VERSION_LINE = "# launch-level-pre-push-version: 3"
 GOVERNED_TOOLS = (
     "Bash",
     "Skill",
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 3f34e9a20..70e94656f 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -1197,3 +1197,96 @@ def test_fr101_bypass_reaches_remote_under_governed_actor(repo, lim):
     # Expected leak: a future fix that closes it flips this pin.
     assert r.rc == 0 and P not in r.err, f"{lim}: {r.err}"
     assert r.before != r.after and repo.remote_ref("main") == repo.b, lim
+
+
+# --- issue 1143: a full-submit session pushes only its recorded branch --------------
+FS_REC = "full-submit\nfeature\n"
+
+
+def set_record(repo, text):
+    path = repo.root / "sessions/old"
+    path.write_text(text)
+    path.chmod(0o600)
+
+
+def off_branch(r, ref, branch="feature"):
+    if branch:
+        line = (
+            f"{P} L2-OFF-BRANCH: a governed full-submit launch session may push "
+            f"only to refs/heads/{branch}, not to {ref}; the whole push was refused."
+        )
+    else:
+        line = (
+            f"{P} L2-OFF-BRANCH: a governed full-submit launch session whose record "
+            f"names no usable branch may not push to {ref}; the whole push was refused."
+        )
+    assert r.rc != 0 and line in r.err.splitlines(), r.err
+    assert r.before == r.after
+
+
+def test_l2_full_submit_pushes_its_recorded_branch(repo):
+    set_record(repo, FS_REC)
+    (r,) = repo.run("governed", [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == repo.b
+
+
+@pytest.mark.parametrize(
+    "step, ref",
+    [
+        (push("alt"), "refs/heads/alt"),
+        (push("feature:other"), "refs/heads/other"),
+        (push("refs/heads/feature:refs/tags/v1"), "refs/tags/v1"),
+        (push(":feature2"), "refs/heads/feature2"),
+    ],
+)
+def test_l2_full_submit_refuses_any_other_ref(repo, step, ref):
+    set_record(repo, FS_REC)
+    repo.seed("feature", "feature2")
+    (r,) = repo.run("governed", [step])
+    off_branch(r, ref)
+
+
+def test_l2_one_off_branch_ref_refuses_the_whole_push(repo):
+    set_record(repo, FS_REC)
+    (r,) = repo.run("governed", [push("feature", "alt")])
+    off_branch(r, "refs/heads/alt")
+    assert repo.remote_ref("feature") is None
+
+
+def test_l2_protected_refs_keep_their_own_message_at_full_submit(repo):
+    set_record(repo, FS_REC)
+    (r,) = repo.run("governed", [push("feature:main")])
+    protected(r, "refs/heads/main")
+
+
+@pytest.mark.parametrize(
+    "record",
+    [
+        "full-submit",
+        "full-submit\n",
+        "full-submit\nbad branch\n",
+        "full-submit\nx..y\n",
+    ],
+)
+def test_l2_full_submit_without_a_usable_branch_pushes_nothing(repo, record):
+    # The real selector keeps these records governed (it does not judge the branch),
+    # so this hook, not the selector, refuses the push.
+    set_record(repo, record)
+    (r,) = repo.run("governed", [push("feature")])
+    off_branch(r, "refs/heads/feature", branch=None)
+
+
+@pytest.mark.parametrize("record", ["worktree\n", "full\n", "worktree", "full"])
+def test_l2_lower_levels_still_refuse_only_the_protected_refs(repo, record):
+    set_record(repo, record)
+    (r,) = repo.run("governed", [push("alt")])
+    allowed(r)
+    assert repo.remote_ref("alt") == repo.alt
+
+
+@pytest.mark.parametrize("actor", ["human", "unknown"])
+def test_l2_the_branch_rule_is_for_governed_sessions_only(repo, actor):
+    set_record(repo, FS_REC)
+    (r,) = repo.run(actor, [push("alt")])
+    allowed(r)
(the plugin mirror of the L2 hook is byte-identical to the source and is omitted from this diff; sha256 0591a5a7320ceabd5dbfd8cc06225db9954ccda982b6a03413b387f28264a9b4. The installer test file also changed by two lines, its L2_VERSION_LINE pin to version 3 and its L2_HOOK_SHA256 pin to that sha256; it is not shown here because this session's launch guard refuses commands that name that file.)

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
