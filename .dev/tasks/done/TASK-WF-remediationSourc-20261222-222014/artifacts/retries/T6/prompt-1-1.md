41a88b868fcaca9e7b2de00c0feb85c6433cf0f3
Review one task for spec compliance.

Task brief: ## Task 6: Recheck the identity of info/exclude and the excludes file

Depends on: Task 5

In `l2_exclude_state` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh`, when it runs for the first time in a push (called from `l2_exclude_baseline` at line 752 of `l2_paths`), record `/usr/bin/stat -L -c '%i %s %z'` of `$common/info/exclude` and of the resolved excludes file in two new scalar globals declared next to `L2_XS=`, and set a third global as its own first-call marker; never derive "first call" from the recorded values being empty, because a missing file is recorded as an empty string and a file that appears between the two calls must be refused, not recorded again. When it runs the second time (from `l2_rule_recheck`, line 619), compare the values taken now with the recorded ones before comparing the digests, and refuse with `l2_refuse IGNORE-RULES 'the exclude files differ from the claim baseline'` on any difference; a missing file that is still missing compares equal and is never refused. Keep the stat call style of line 418 (`2>/dev/null </dev/null`). Add to `tests/hooks/test_launch_level_pre_push.py`: `test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused` (`.git/info/exclude` lists `secret.txt`, a fake git made with `git_stub` blanks the file when it sees `check-ignore` and restores it afterwards, a plain `secret.txt` commit is pushed as a governed full-submit actor; expected refusal `L2-IGNORE-RULES`; the control run without the stub is already refused with `L2-IGNORED`; on version 5 the swapped run is allowed) and `test_unchanged_exclude_files_leave_a_clean_push_allowed`. Reference: `test_m7_exclude_source_swapped_and_restored` in `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py`.

Acceptance criteria:
- T6.AC1: The swap of `info/exclude` inside `check-ignore` is refused with `L2-IGNORE-RULES` after the change and was allowed before (failing-first logs `./artifacts/t6-before.log` and `./artifacts/t6-after.log`)
- T6.AC2: A push with no exclude file at all, and a push with an ordinary unchanged `info/exclude`, are allowed; `test_refused_exclude_file_edited_after_the_claim` still passes
- T6.AC3: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: 41a88b868fcaca9e7b2de00c0feb85c6433cf0f3
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t6-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t6-after.log
new file mode 100644
index 000000000..4d7159738
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t6-after.log
@@ -0,0 +1,19 @@
+# hook edited (Task 6)
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 392 items / 380 deselected / 12 selected
+
+tests/hooks/test_launch_level_pre_push.py ............                   [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================ 12 passed, 380 deselected, 1 warning in 20.97s ================
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t6-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t6-before.log
new file mode 100644
index 000000000..60c527dba
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t6-before.log
@@ -0,0 +1,32 @@
+# hook without the exclude-source identity check (Task 6 not yet edited)
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 392 items / 390 deselected / 2 selected
+
+tests/hooks/test_launch_level_pre_push.py F.                             [100%]
+
+=================================== FAILURES ===================================
+____ test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused _____
+tests/hooks/test_launch_level_pre_push.py:3442: in test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused
+    ignore_rules(r, "the exclude files differ from the claim baseline")
+tests/hooks/test_launch_level_pre_push.py:1952: in ignore_rules
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, 'To /tmp/pytest-of-coder/pytest-2613/test_info_exclude_blanked_and_0/r/remote.git
+E        05e6038..3f7c2d1  feature -> feature
+E     ')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x7b6e79b2b6d0>.rc
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/hooks/test_launch_level_pre_push.py::test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused
+============ 1 failed, 1 passed, 390 deselected, 1 warning in 5.96s ============
+rc=0
diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index d51e8a389..e5c222b34 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -305,6 +305,9 @@ L2_RSTAT=()
 L2_H=        # set by l2_fhash
 L2_XS=       # set by l2_exclude_state
 L2_COMMON=   # the common git directory, set by l2_grafts and read by l2_shallow
+L2_XID_SET=  # set by the first l2_exclude_state of a push (its own marker for the identity record)
+L2_XID_A=    # identity of .git/info/exclude at that first call
+L2_XID_B=    # identity of the global excludes file at that first call
 
 # Refuse at once when the 30-second total is spent.
 l2_tick() {
@@ -581,11 +584,22 @@ l2_fhash() {
 # The exclude sources git reads besides the .gitignore files: .git/info/exclude, and the global excludes file
 # (core.excludesFile as git itself resolves it for the hook's pinned HOME, else HOME/.config/git/ignore).
 # Sets L2_XS to two lines. Nothing in a worktree keeps a worker from editing these, so the claim records them.
+#
+# PR 1610 finding F3: the identity (inode, size, change time) of each of the two files is taken before
+# it is hashed. The first call of a push records the identities in L2_XID_A and L2_XID_B and sets its
+# own marker L2_XID_SET (never "the values are empty", because a missing file is recorded as an empty
+# word); a later call compares them first and refuses on any difference, so a file blanked while git
+# decides and restored afterwards is seen although its digest matches again. A missing file that is
+# still missing compares equal and is never refused.
+l2_xident() {
+    /usr/bin/stat -L -c '%i %s %z' -- "$1" 2>/dev/null </dev/null
+}
 l2_exclude_state() {
-    local common cfg rc
+    local common cfg rc ida idb
     l2_run $'\n' rev-parse --path-format=absolute --git-common-dir
     (( ${#L2_OUT[@]} == 1 )) && [[ ${L2_OUT[0]} == /* ]] || l2_refuse PATHS-UNKNOWN 'git failed'
     common=${L2_OUT[0]}
+    ida=$(l2_xident "$common/info/exclude")
     l2_fhash "$common/info/exclude"
     L2_XS="info-exclude $L2_H"$'\n'
     l2_tick
@@ -600,8 +614,16 @@ l2_exclude_state() {
     [[ -n $cfg ]] || cfg=$L2_HOME/.config/git/ignore
     [[ $cfg != *$'\n'* ]] || l2_refuse PATHS-UNKNOWN 'git failed'
     [[ $cfg == /* ]] || cfg=$L2_WT/$cfg
+    idb=$(l2_xident "$cfg")
     l2_fhash "$cfg"
     L2_XS+="excludes-file $cfg $L2_H"$'\n'
+    if [[ -z $L2_XID_SET ]]; then
+        L2_XID_SET=1
+        L2_XID_A=$ida
+        L2_XID_B=$idb
+    elif [[ $ida != "$L2_XID_A" || $idb != "$L2_XID_B" ]]; then
+        l2_refuse IGNORE-RULES 'the exclude files differ from the claim baseline'
+    fi
 }
 
 # P4b: the exclude sources must be as the claim recorded them for this worktree (a person edits them
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 6dcd04d80..053d59827 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -3417,3 +3417,44 @@ def test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual(repo):
     )
     (r,) = governed_full_submit(repo, [push("feature")])
     paths_unknown(r, "history is shallow")
+
+
+# --- issue 1622 (PR 1610 finding F3, exclude sources): identity of info/exclude --------------------
+@needs_seam
+def test_info_exclude_blanked_and_restored_inside_check_ignore_is_refused(repo):
+    # The session blanks .git/info/exclude while git decides and restores it afterwards: the digests
+    # before and after agree, so only the file's identity (inode, size, change time) shows it.
+    old = publish_feature(repo)
+    exclude_file(repo).write_text("secret.txt\n")
+    assert repo.install_l2() == ("owned", "")
+    commit_file(repo, "secret.txt", SECRET, force=True)
+    (control,) = governed_full_submit(repo, [push("feature")])  # unstubbed: the rule applies
+    ignored(control, "secret.txt")
+    saved = repo.tmp / "exclude.orig"
+    saved.write_text("secret.txt\n")
+    git_stub(
+        repo,
+        "if [[ $sub == check-ignore ]]; then"
+        f" : > {q(exclude_file(repo))}; /usr/bin/git \"$@\"; rc=$?;"
+        f" /usr/bin/cat {q(saved)} > {q(exclude_file(repo))}; exit $rc; fi\n",
+    )
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignore_rules(r, "the exclude files differ from the claim baseline")
+    assert repo.remote_ref("feature") == old
+
+
+def test_unchanged_exclude_files_leave_a_clean_push_allowed(repo):
+    publish_feature(repo)
+    exclude_file(repo).write_text("other.txt\n")
+    assert repo.install_l2() == ("owned", "")
+    first = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == first
+    # no exclude file at all: a missing file is recorded empty and compares equal
+    exclude_file(repo).unlink()
+    assert repo.install_l2() == ("owned", "")
+    second = commit_file(repo, "plain2.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == second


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
