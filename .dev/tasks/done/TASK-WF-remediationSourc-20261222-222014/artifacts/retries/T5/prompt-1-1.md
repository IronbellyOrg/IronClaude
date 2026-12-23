8a274894fe767256e92238969212b14448137299
Review one task for spec compliance.

Task brief: ## Task 5: Refuse a shallow marker in the common directory

Depends on: Task 4

In `src/superclaude/hooks/scripts/launch-level-pre-push.sh` keep the common directory that `l2_grafts` computes (lines 360 to 367) in a new global `L2_COMMON`, declared next to `L2_XS=` (line 306). Add `l2_shallow` that calls `l2_refuse PATHS-UNKNOWN 'history is shallow'` when `$L2_COMMON/shallow` exists or is a link (git treats an empty `shallow` file as shallow, so presence is the test; no git call, bash builtins only). Call it at the end of `l2_grafts`, after `l2_rule_changes`, after `l2_candidates` and first in `l2_rule_recheck` (lines 746 to 755 hold the call order of `l2_paths`). Add to `tests/hooks/test_launch_level_pre_push.py` tests built on the shape of the probe `test_m4_shallow_persistent_and_in_call` in `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py` (lines 169 to 198): `test_persistent_shallow_file_is_refused` (a commit that adds `.env`, which `prepare_leak(repo, "plumbing")` builds, then a further commit that removes `.env`; the oid of that last commit is written to `<git-common-dir>/shallow`; the branch is named exactly `feature`, the recorded branch of the full-submit record `FS_REC`, and it is pushed as a NEW branch as a governed full-submit actor with no `publish_feature` step, so git hands the record to the hook and `l2_paths` runs; expected refusal `L2-PATHS-UNKNOWN` with `history is shallow`), `test_empty_shallow_file_is_refused` (the same setup with an empty `shallow` file; its before-log is a refusal with another text, `L2-IGNORED`, so it fails first by text only), a control `test_no_shallow_file_leaves_a_clean_push_allowed`, and `test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual` which uses `git_stub` (line 2377) to write the file before the history walk and remove it afterwards and is marked `pytest.mark.xfail(strict=False, reason="stated residual: a marker that exists only inside one git call is seen by no recheck point")`, so the residual is named in the suite. Do not choose a tip so that the remote tip stays reachable: it cannot hide the leak, every new commit stays visible, because the hook walks with `-c log.showRoot=true` (line 269). The update-push shape (`publish_feature`, then the leak, then the tip into `shallow`) is not used: git itself rejects that push as non-fast-forward before the hook runs (`.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/observations.jsonl` line 6). A shallow marker seen from a linked worktree is not tested: the baseline is keyed by each worktree's top path and the claim helper claims only the main clone, so a version 5 before-log for that case would show a refusal for a missing baseline and prove nothing about the shallow marker; the case is a stated residual and the hook reads the common directory the same way in every worktree.

Acceptance criteria:
- T5.AC1: A persistent `shallow` file (a non-empty marker as in the probe's shape, and an empty one) makes a governed push of the new branch `feature` that carries a leak commit refuse with `L2-PATHS-UNKNOWN` and the text `history is shallow`, which version 5 does not emit; the observed version 5 outcome of each test is recorded as it is in `./artifacts/t5-before.log` (the plan does not predict it), and the passing run is in `./artifacts/t5-after.log`
- T5.AC2: The existing graft test `test_graft_made_after_the_check_cannot_hide_a_commit` and the control `test_allowed_new_branch` still pass
- T5.AC3: The in-call toggle is recorded as an xfail residual test, and the plan's final report says the in-call case and the linked-worktree case are not covered
- T5.AC4: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: 8a274894fe767256e92238969212b14448137299
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t5-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t5-after.log
new file mode 100644
index 000000000..d2ff9264c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t5-after.log
@@ -0,0 +1,21 @@
+# hook edited (Task 5)
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 390 items / 383 deselected / 7 selected
+
+tests/hooks/test_launch_level_pre_push.py ......x                        [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+XFAIL tests/hooks/test_launch_level_pre_push.py::test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual - stated residual: a marker that exists only inside one git call is seen by no recheck point
+=========== 6 passed, 383 deselected, 1 xfailed, 1 warning in 10.35s ===========
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t5-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t5-before.log
new file mode 100644
index 000000000..4daca53e6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t5-before.log
@@ -0,0 +1,43 @@
+# hook without the shallow check (Task 5 not yet edited); the observed outcome is recorded, not predicted
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 390 items / 386 deselected / 4 selected
+
+tests/hooks/test_launch_level_pre_push.py FF.x                           [100%]
+
+=================================== FAILURES ===================================
+___________________ test_persistent_shallow_file_is_refused ____________________
+tests/hooks/test_launch_level_pre_push.py:3379: in test_persistent_shallow_file_is_refused
+    paths_unknown(r, "history is shallow")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (1, "launch-level pre-push: L2-IGNORE-RULES: a governed launch session may not push while it cannot prove or while it ...nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-2609/test_persistent_shallow_file_i0/r/remote.git'
+E     ")
+E   assert (1 == 1 and 0 == 1)
+E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x7a447e920c50>.rc
+E    +  and   0 = len([])
+______________________ test_empty_shallow_file_is_refused ______________________
+tests/hooks/test_launch_level_pre_push.py:3389: in test_empty_shallow_file_is_refused
+    paths_unknown(r, "history is shallow")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (1, "launch-level pre-push: L2-IGNORED: a governed launch session may not push .env, which the ignore rules match and ...nerror: failed to push some refs to '/tmp/pytest-of-coder/pytest-2609/test_empty_shallow_file_is_ref0/r/remote.git'
+E     ")
+E   assert (1 == 1 and 0 == 1)
+E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x7a447d98bd90>.rc
+E    +  and   0 = len([])
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+XFAIL tests/hooks/test_launch_level_pre_push.py::test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual - stated residual: a marker that exists only inside one git call is seen by no recheck point
+====== 2 failed, 1 passed, 386 deselected, 1 xfailed, 1 warning in 7.70s =======
+rc=0
+# observed on the hook before the edit (summary of the failures above): the persistent marker was refused with L2-IGNORE-RULES, not with the text 'history is shallow'; the empty marker was refused with L2-IGNORED; the clean control passed; the in-call toggle test xfailed (the stated residual).
diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index a015e2b6d..d51e8a389 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -304,6 +304,7 @@ L2_RFILES=() # every rule file P2 hashed, with its identity (inode, size, change
 L2_RSTAT=()
 L2_H=        # set by l2_fhash
 L2_XS=       # set by l2_exclude_state
+L2_COMMON=   # the common git directory, set by l2_grafts and read by l2_shallow
 
 # Refuse at once when the 30-second total is spent.
 l2_tick() {
@@ -363,7 +364,18 @@ l2_grafts() {
     (( ${#L2_OUT[@]} == 1 )) && [[ -n ${L2_OUT[0]} ]] || l2_refuse PATHS-UNKNOWN 'git failed'
     dir=${L2_OUT[0]}
     [[ $dir == /* ]] || dir=$L2_WT/$dir
+    L2_COMMON=$dir
     [[ ! -e $dir/info/grafts && ! -L $dir/info/grafts ]] || l2_refuse PATHS-UNKNOWN 'history grafts present'
+    l2_shallow
+}
+
+# PR 1610 finding F4: a shallow marker in the common directory makes every history walk stop at
+# its boundary, so a commit below it (and its paths) would never be listed. git treats an empty
+# shallow file as shallow too, so the file's presence, even as a link, is the test. Bash builtins
+# only, no git call. It runs at the end of l2_grafts and again after each later walk and before
+# the rule recheck; a marker that exists only inside one git call is a stated residual.
+l2_shallow() {
+    [[ ! -e $L2_COMMON/shallow && ! -L $L2_COMMON/shallow ]] || l2_refuse PATHS-UNKNOWN 'history is shallow'
 }
 
 # P1: every pushed object must be in this clone. batch-check prints "<oid> missing" and exits 0.
@@ -614,6 +626,7 @@ l2_exclude_baseline() {
 # appeared. A helper that swaps a rule file only while git decides is caught here.
 l2_rule_recheck() {
     local i p now
+    l2_shallow
     for i in "${!L2_RFILES[@]}"; do
         p=${L2_RFILES[i]}
         now=$(/usr/bin/stat -c '%i %s %z' -- "$p" 2>/dev/null </dev/null)
@@ -756,9 +769,11 @@ l2_paths() {
     l2_rule_bytes
     l2_rule_indexed
     l2_rule_changes
+    l2_shallow
     l2_rule_untracked
     l2_exclude_baseline
     l2_candidates
+    l2_shallow
     l2_ignored
     l2_rule_recheck
     l2_allow
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 043a9a71a..6dcd04d80 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -3358,3 +3358,62 @@ def test_unknown_boundary(repo, case):
     assert repo.remote_ref("main") == repo.rules_oid
     allowed(feature)
     assert repo.remote_ref("feature") == commit
+
+
+# --- issue 1622 (PR 1610 finding F4): a shallow marker in the common directory -----------------
+# The shape of the probe test_m4_shallow_persistent_and_in_call: a leak commit, then a commit that
+# removes .env again, the last commit written into <git-common-dir>/shallow, and the branch pushed
+# as a NEW branch named feature (the recorded branch of FS_REC), so git hands the record to the
+# hook. An update push is no shape: git rejects it as non-fast-forward before the hook runs.
+def shallow_leak_branch(repo):
+    prepare_leak(repo, "plumbing")  # seeds the rules; the leak commit adds .env on feature
+    repo.git("rm", "-q", "-f", ".env")
+    repo.git("commit", "-q", "-m", "drop .env again")
+    return repo.git("rev-parse", "HEAD")
+
+
+def test_persistent_shallow_file_is_refused(repo):
+    tip = shallow_leak_branch(repo)
+    (repo.work / ".git/shallow").write_text(tip + "\n")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "history is shallow")
+    assert repo.remote_ref("feature") is None
+
+
+def test_empty_shallow_file_is_refused(repo):
+    # git treats an empty shallow file as shallow too. The history is complete here, so the version 5
+    # hook refuses the leak commit as L2-IGNORED: it fails first by text only.
+    shallow_leak_branch(repo)
+    (repo.work / ".git/shallow").write_text("")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "history is shallow")
+    assert repo.remote_ref("feature") is None
+
+
+def test_no_shallow_file_leaves_a_clean_push_allowed(repo):
+    seed_rules(repo)
+    repo.git("checkout", "-q", "feature")
+    new = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+@needs_seam
+@pytest.mark.xfail(
+    strict=False,
+    reason="stated residual: a marker that exists only inside one git call is seen by no recheck point",
+)
+def test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual(repo):
+    # The stub writes the marker before the candidates walk and removes it afterwards, so the walk
+    # sees a shortened history and no later check sees the file. Wanted: a refusal. Not covered.
+    tip = shallow_leak_branch(repo)
+    shallow = repo.work / ".git/shallow"
+    git_stub(
+        repo,
+        "if [[ $sub == log && \" $* \" == *' --diff-filter=A '* ]]; then"
+        f" printf '%s\\n' {tip} > {q(shallow)}; /usr/bin/git \"$@\"; rc=$?;"
+        f" /usr/bin/rm -f {q(shallow)}; exit $rc; fi\n",
+    )
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "history is shallow")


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
