2443cd205b241f2e52825cfad1b461db4c1057ed
Review one task for spec compliance.

Task brief: ## Task 2: Hash a symlinked or backslash-named exclude file the way git reads it in the hook

Depends on: Task 1

Change `l2_fhash` in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (lines 553 to 564) and its comment (lines 550 to 552). Replace `[[ -f $1 && ! -L $1 ]] || return 0` (line 558) by `[[ -f $1 ]] || return 0` so a link to a regular file is hashed (a dangling link, a link loop, a folder and a pipe still leave the word `irregular`; a missing path still leaves `absent`). Replace the hash command at line 560 by one that reads standard input so the printed name is a dash and never an escaped path: `out=$(/usr/bin/timeout 5 /usr/bin/sha256sum 2>/dev/null <"$1") || return 0`. Rewrite the comment so it says a link is followed as git does. Add four tests to `tests/hooks/test_launch_level_pre_push.py`, using the fixtures `repo`, `make`, `seed_rules`, `publish_feature`, `commit_file`, `governed_full_submit` and `push` of that file: `test_symlinked_excludes_file_target_edit_is_refused` (core.excludesFile is a link to a file that lists `secret.txt`, the claim is made with `repo.install_l2()`, the target is then emptied, a plain `secret.txt` is committed and pushed as a governed full-submit actor; expected refusal `L2-IGNORE-RULES` with the text `the exclude files differ from the claim baseline`; on version 5 the push is allowed), `test_symlinked_excludes_file_unchanged_is_allowed` (same setup, target unchanged, a different clean file is allowed), `test_backslash_in_excludes_path_unchanged_is_allowed` (core.excludesFile is a file whose name holds a backslash, unchanged since the claim, clean push allowed; on version 5 it is refused because the hook word is `unreadable`) and `test_backslash_in_repository_path_unchanged_is_allowed` (the whole clone lives under a directory whose name holds a backslash, so `info/exclude` has a backslash in its path; clean push allowed). Reference for the shapes: `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py` (the functions `test_m1_symlinked_excludes_file`, `test_m1_control_unchanged_symlink`, `test_m6a_backslash_in_excludes_path`, `test_m6b_backslash_in_repository_path`).

Acceptance criteria:
- T2.AC1: Before the hook edit, on version 5, three of the four tests fail and are saved in `./artifacts/t2-before.log`: the refusal test `test_symlinked_excludes_file_target_edit_is_refused` (the push is allowed) and the two backslash tests (a clean push is refused because the hook word is `unreadable`); the unchanged-symlink control passes on version 5 because both sides still say `irregular`, so it is no failing-first test. After the edit, `uv run pytest tests/hooks/test_launch_level_pre_push.py -k "backslash_in" -q` passes, saved in `./artifacts/t2-after.log`
- T2.AC2: The two symlink tests are not a pass requirement of this task. The Python claim side still records a link as `irregular` until Task 3, so after this hook edit alone the unchanged-symlink control is refused for a baseline mismatch, and the target-edit test is refused for the same mismatch with the same text that the real detection prints, which would be a false proof. Both symlink tests (`-k symlinked_excludes_file`) are required to pass at the end of Task 3 and are saved there in `./artifacts/t3-hook-after.log`
- T2.AC3: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: 2443cd205b241f2e52825cfad1b461db4c1057ed
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t2-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t2-after.log
new file mode 100644
index 000000000..046499289
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t2-after.log
@@ -0,0 +1,19 @@
+# hook edited, Python twin not yet
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 384 items / 382 deselected / 2 selected
+
+tests/hooks/test_launch_level_pre_push.py ..                             [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================= 2 passed, 382 deselected, 1 warning in 3.41s =================
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t2-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t2-before.log
new file mode 100644
index 000000000..937af9dfc
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t2-before.log
@@ -0,0 +1,54 @@
+# version 5 hook, new tests (hook not yet edited)
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 384 items / 380 deselected / 4 selected
+
+tests/hooks/test_launch_level_pre_push.py F.FF                           [100%]
+
+=================================== FAILURES ===================================
+_____________ test_symlinked_excludes_file_target_edit_is_refused ______________
+tests/hooks/test_launch_level_pre_push.py:2270: in test_symlinked_excludes_file_target_edit_is_refused
+    ignore_rules(r, "the exclude files differ from the claim baseline")
+tests/hooks/test_launch_level_pre_push.py:1952: in ignore_rules
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, 'To /tmp/pytest-of-coder/pytest-2583/test_symlinked_excludes_file_t0/r/remote.git
+E        7f3e301..d07d92f  feature -> feature
+E     ')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x71327ca77390>.rc
+_____________ test_backslash_in_excludes_path_unchanged_is_allowed _____________
+tests/hooks/test_launch_level_pre_push.py:2294: in test_backslash_in_excludes_path_unchanged_is_allowed
+    allowed(r)
+tests/hooks/test_launch_level_pre_push.py:439: in allowed
+    assert r.rc == 0, r.err
+E   AssertionError: launch-level pre-push: L2-IGNORE-RULES: a governed launch session may not push while it cannot prove or while it weakens the ignore rules (the exclude files differ from the claim baseline); the whole push was refused. A person reviews and pushes.
+E     error: failed to push some refs to '/tmp/pytest-of-coder/pytest-2583/test_backslash_in_excludes_pat0/r/remote.git'
+E     
+E   assert 1 == 0
+E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x71327b8c6910>.rc
+____________ test_backslash_in_repository_path_unchanged_is_allowed ____________
+tests/hooks/test_launch_level_pre_push.py:2305: in test_backslash_in_repository_path_unchanged_is_allowed
+    allowed(r)
+tests/hooks/test_launch_level_pre_push.py:439: in allowed
+    assert r.rc == 0, r.err
+E   AssertionError: launch-level pre-push: L2-IGNORE-RULES: a governed launch session may not push while it cannot prove or while it weakens the ignore rules (the exclude files differ from the claim baseline); the whole push was refused. A person reviews and pushes.
+E     error: failed to push some refs to '/tmp/pytest-of-coder/pytest-2583/test_backslash_in_repository_p0/back\slash/remote.git'
+E     
+E   assert 1 == 0
+E    +  where 1 = <tests.hooks.test_launch_level_pre_push.Result object at 0x71327b5b66d0>.rc
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/hooks/test_launch_level_pre_push.py::test_symlinked_excludes_file_target_edit_is_refused
+FAILED tests/hooks/test_launch_level_pre_push.py::test_backslash_in_excludes_path_unchanged_is_allowed
+FAILED tests/hooks/test_launch_level_pre_push.py::test_backslash_in_repository_path_unchanged_is_allowed
+============ 3 failed, 1 passed, 380 deselected, 1 warning in 6.89s ============
+rc=0
diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index 360ee4c67..e40cb6b18 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -548,16 +548,19 @@ l2_rule_indexed() {
 }
 
 # The sha256 of one file for the exclude baseline, in L2_H: the hex digest, "absent", "irregular" (not
-# a plain file: a link, folder or pipe is never read) or "unreadable". The installer writes the same
-# words (orca_worktree.py, _l2_exclude_hash).
+# a plain file: a dangling link, a link loop, a folder or a pipe is never read) or "unreadable". A link
+# to a plain file is followed, as git itself follows it, so its content is the word (PR 1610 findings
+# F1 and F6). The file is read from standard input so that the printed name is a dash: sha256sum
+# escapes a name that holds a backslash, which would turn the output into "unreadable". The installer
+# writes the same words (orca_worktree.py, _l2_exclude_hash).
 l2_fhash() {
     local out
     L2_H=absent
     [[ -e $1 || -L $1 ]] || return 0
     L2_H=irregular
-    [[ -f $1 && ! -L $1 ]] || return 0
+    [[ -f $1 ]] || return 0
     L2_H=unreadable
-    out=$(/usr/bin/timeout 5 /usr/bin/sha256sum -- "$1" 2>/dev/null </dev/null) || return 0
+    out=$(/usr/bin/timeout 5 /usr/bin/sha256sum 2>/dev/null <"$1") || return 0
     out=${out%% *}
     [[ $out =~ ^[0-9a-f]{64}$ ]] && L2_H=$out
     return 0
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 5c938118e..7f686ae83 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -2246,6 +2246,66 @@ def test_refused_exclude_baseline_missing(repo):
     assert repo.remote_ref("feature") == old
 
 
+# --- issue 1622 (PR 1610 findings F1 and F6): the exclude-file word is the file's content ----
+def symlinked_excludes_file(repo, lines):
+    """core.excludesFile is a link to a file holding ``lines``; return (link, target)."""
+    target = repo.tmp / "excl-target"
+    target.write_text(lines)
+    link = repo.tmp / "excl-link"
+    link.symlink_to(target)
+    repo.git("config", "core.excludesFile", str(link))
+    return link, target
+
+
+def test_symlinked_excludes_file_target_edit_is_refused(repo):
+    # F1: a link to a file was hashed as "irregular" on both sides, so emptying the target after
+    # the claim let a push of an ignored path through. Task 3 gives the claim the same word.
+    old = publish_feature(repo)
+    _, target = symlinked_excludes_file(repo, "secret.txt\n")
+    assert repo.install_l2() == ("owned", "")
+    assert repo.git("check-ignore", "--no-index", "secret.txt", check=False)
+    target.write_text("")  # the session weakens the rule through the link's target
+    commit_file(repo, "secret.txt", SECRET)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    ignore_rules(r, "the exclude files differ from the claim baseline")
+    assert repo.remote_ref("feature") == old
+
+
+def test_symlinked_excludes_file_unchanged_is_allowed(repo):
+    publish_feature(repo)
+    symlinked_excludes_file(repo, "other.txt\n")
+    assert repo.install_l2() == ("owned", "")
+    new = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+def test_backslash_in_excludes_path_unchanged_is_allowed(repo):
+    # F6: sha256sum prints "\<digest>  <name>" for a name with a backslash, so the hook word was
+    # "unreadable" and a clean push was refused against the claim's digest.
+    publish_feature(repo)
+    path = repo.tmp / "ex\\clude"
+    path.write_text("other.txt\n")
+    repo.git("config", "core.excludesFile", str(path))
+    assert repo.install_l2() == ("owned", "")
+    new = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
+def test_backslash_in_repository_path_unchanged_is_allowed(make):
+    # F6, the other form: the whole clone lives under a folder whose name holds a backslash, so
+    # .git/info/exclude has a backslash in its path.
+    repo = make("back\\slash")
+    publish_feature(repo)
+    new = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == new
+
+
 def test_signature_output_cannot_hide_a_candidate(repo):
     # PR 1610 finding: log.showSignature=true makes git print gpg diagnostics before the first
     # path of `log --name-only -z`, so ".env" would reach check-ignore as "<diagnostic>\n.env".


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
