afef4d5fb2b53661193767b9ca82d723ea737ba2
Review one task for spec compliance.

Task brief: ## Task 7: Recheck the identity of the directory that holds each rule file, or report it not covered

Depends on: Task 6

In `l2_rule_bytes` (lines 415 to 419 of `src/superclaude/hooks/scripts/launch-level-pre-push.sh`) record next to each rule file's `%i %s %z` the identity `%i %z` of the directory that holds it (`/usr/bin/stat -c '%i %z' -- "${p%/*}"`, the directory `.` when the file is at the top), in a new array parallel to `L2_RSTAT`; compare it in `l2_rule_recheck` (lines 607 to 616) with the same `l2_refuse IGNORE-RULES "rule file $L2_SHOWN changed while the hook read it"`. Add to `tests/hooks/test_launch_level_pre_push.py`: `test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused` (a nested `sub/.gitignore` listing `secret.env` and a plain commit of `sub/secret.env`; a fake git made with `git_stub` renames `sub` away, puts a copy with a weaker `.gitignore` in its place during `check-ignore` and renames the original back afterwards; the control without the stub is refused with `L2-IGNORED`; on version 5 the swapped run is allowed) and its control `test_unchanged_nested_rule_directory_leaves_a_clean_push_allowed`. This check is new and has not been run: the test decides it. If, on this filesystem, the directory identity does not move for the rename-away-and-back shape and the test still passes only by the stub trick, do not claim closure: mark the test `xfail(strict=False)` with a reason naming the shape, write the observed result in `./artifacts/t7-not-covered.md` (what was tried, the `stat` values before and after) and report the shape as not covered in the final plan report. Ancestors above the immediate directory are a stated residual either way. Reference: `test_m3b_nested_rule_dir_renamed_away_and_back` in `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py`.

Acceptance criteria:
- T7.AC1: Either the nested-directory test is a passing failing-first regression test (refused after the change, allowed before; logs `./artifacts/t7-before.log` and `./artifacts/t7-after.log`), or `./artifacts/t7-not-covered.md` records why the shape is not covered and the test is an xfail that names it
- T7.AC2: The existing test `test_rule_file_swapped_while_git_decides` and the controls `test_allowed_new_branch` and `test_unchanged_nested_rule_directory_leaves_a_clean_push_allowed` pass
- T7.AC3: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: afef4d5fb2b53661193767b9ca82d723ea737ba2
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t7-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t7-after.log
new file mode 100644
index 000000000..d7eb61925
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t7-after.log
@@ -0,0 +1,19 @@
+# hook edited (Task 7)
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 394 items / 389 deselected / 5 selected
+
+tests/hooks/test_launch_level_pre_push.py .....                          [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================= 5 passed, 389 deselected, 1 warning in 8.07s =================
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t7-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t7-before.log
new file mode 100644
index 000000000..867b5e5df
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t7-before.log
@@ -0,0 +1,34 @@
+# final Task 7 tests run against the hook with the Task 7 edit taken out (the hook file was restored byte for byte after the run)
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 394 items / 392 deselected / 2 selected
+
+tests/hooks/test_launch_level_pre_push.py F.                             [100%]
+
+=================================== FAILURES ===================================
+_ test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused _
+tests/hooks/test_launch_level_pre_push.py:3469: in test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused
+    ignore_rules(r, "rule file sub/deep/.gitignore changed while the hook read it")
+tests/hooks/test_launch_level_pre_push.py:1952: in ignore_rules
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, 'To /tmp/pytest-of-coder/pytest-2621/test_nested_rule_directory_ren0/r/remote.git
+E        f0966e2..f4f710f  feature -> feature
+E     ')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x75d873b36a90>.rc
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+  /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.py:93: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1622/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1622
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/hooks/test_launch_level_pre_push.py::test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused
+============ 1 failed, 1 passed, 392 deselected, 1 warning in 4.83s ============
+
+rc=1
diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index e5c222b34..862194d6f 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -302,6 +302,7 @@ declare -A L2_TIPRULES=()   # "<tip> <path>": a rule file that the pushed tip ho
 declare -A L2_RSEEN=()      # "k<path>": a rule file already recorded in L2_RFILES
 L2_RFILES=() # every rule file P2 hashed, with its identity (inode, size, change time) before the hash
 L2_RSTAT=()
+L2_RDSTAT=() # the identity (inode, change time) of the folder that holds each rule file, parallel to L2_RSTAT
 L2_H=        # set by l2_fhash
 L2_XS=       # set by l2_exclude_state
 L2_COMMON=   # the common git directory, set by l2_grafts and read by l2_shallow
@@ -399,7 +400,7 @@ l2_objects() {
 # The rule files of a tip are listed with an empty-tree diff (probe 12: ls-tree rejects a :(glob)
 # pathspec, and a full listing is unbounded); the empty tree id is asked of git, never hardcoded.
 l2_rule_bytes() {
-    local empty tip i n p paths ids
+    local empty tip i n p d paths ids
     L2_TIPS=()
     l2_run $'\n' hash-object -t tree --stdin </dev/null
     empty=${L2_OUT[0]}
@@ -431,6 +432,11 @@ l2_rule_bytes() {
                 L2_RSEEN["k$p"]=1
                 L2_RFILES+=("$p")
                 L2_RSTAT+=("$(/usr/bin/stat -c '%i %s %z' -- "$p" 2>/dev/null </dev/null)")
+                # PR 1610 finding F3: also the identity (inode, change time) of the folder that holds
+                # the rule file, so a folder renamed away and back around the ignore decision is seen
+                # (the restored file keeps its own identity). A rule file at the top sits in ".".
+                if [[ $p == */* ]]; then d=${p%/*}; else d=.; fi
+                L2_RDSTAT+=("$(/usr/bin/stat -c '%i %z' -- "$d" 2>/dev/null </dev/null)")
             fi
         done
         (( ${#paths[@]} > 0 )) || continue
@@ -647,12 +653,14 @@ l2_exclude_baseline() {
 # change time, which a swap and a restore both move), and no new rule file or exclude change may have
 # appeared. A helper that swaps a rule file only while git decides is caught here.
 l2_rule_recheck() {
-    local i p now
+    local i p d now dnow
     l2_shallow
     for i in "${!L2_RFILES[@]}"; do
         p=${L2_RFILES[i]}
         now=$(/usr/bin/stat -c '%i %s %z' -- "$p" 2>/dev/null </dev/null)
-        if [[ $now != "${L2_RSTAT[i]}" ]]; then
+        if [[ $p == */* ]]; then d=${p%/*}; else d=.; fi
+        dnow=$(/usr/bin/stat -c '%i %z' -- "$d" 2>/dev/null </dev/null)
+        if [[ $now != "${L2_RSTAT[i]}" || $dnow != "${L2_RDSTAT[i]}" ]]; then
             l2_show "$p"
             l2_refuse IGNORE-RULES "rule file $L2_SHOWN changed while the hook read it"
         fi
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 053d59827..92134441d 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -3443,6 +3443,41 @@ def test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused(repo):
     assert repo.remote_ref("feature") == old
 
 
+# --- issue 1622 (PR 1610 finding F3, nested rule folder): the folder that holds a rule file -------
+@needs_seam
+def test_nested_rule_directory_renamed_away_and_back_inside_check_ignore_is_refused(repo):
+    # A nested rule folder renamed away and back while git decides: a folder with a weaker rule
+    # file stands in its place during check-ignore. The rule file's own identity is the same
+    # afterwards, so only the identity of the folder that holds it shows the swap.
+    # Two levels deep, so that the swap changes neither the root folder (whose own rule file would
+    # refuse it) nor a folder that holds a rule file other than the one under test.
+    publish_with(repo, "sub/deep/.gitignore", "secret.env\n")
+    old = repo.remote_ref("feature")
+    commit_file(repo, "sub/deep/secret.env", SECRET, force=True)
+    (control,) = governed_full_submit(repo, [push("feature")])  # unstubbed: the rule applies
+    ignored(control, "sub/deep/secret.env")
+    sub = repo.work / "sub/deep"
+    git_stub(
+        repo,
+        "if [[ $sub == check-ignore ]]; then"
+        f" /usr/bin/mv {q(sub)} {q(str(sub) + '.orig')}; /usr/bin/mkdir {q(sub)};"
+        f" printf 'weak\\n' > {q(sub / '.gitignore')}; /usr/bin/git \"$@\"; rc=$?;"
+        f" /usr/bin/rm -rf {q(sub)}; /usr/bin/mv {q(str(sub) + '.orig')} {q(sub)};"
+        " exit $rc; fi\n",
+    )
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignore_rules(r, "rule file sub/deep/.gitignore changed while the hook read it")
+    assert repo.remote_ref("feature") == old
+
+
+def test_unchanged_nested_rule_directory_leaves_a_clean_push_allowed(repo):
+    publish_with(repo, "sub/deep/.gitignore", "secret.env\n")
+    new = commit_file(repo, "sub/deep/plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
 def test_unchanged_exclude_files_leave_a_clean_push_allowed(repo):
     publish_feature(repo)
     exclude_file(repo).write_text("other.txt\n")


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:30:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1622
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1622
call codegraph only when index_state: fresh, never to widen scope
(Q2b: the hook is shell and is not indexed; dependents were read with Grep and Read.)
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
