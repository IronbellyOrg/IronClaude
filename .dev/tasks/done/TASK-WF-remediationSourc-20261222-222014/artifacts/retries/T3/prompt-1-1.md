3fb4de5c0ca637930cb0e894a0c0ef317f6bdc2e
Review one task for spec compliance.

Task brief: ## Task 3: Give the claim script the same words and the same newline rule

Depends on: Task 2

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` change `_l2_exclude_hash` (line 1570): `os.lstat` the path; when it is a link, `os.stat` it and return `irregular` if that raises (a dangling link or a loop), otherwise treat the result as the file; a result that is not a regular file is `irregular`; a missing path is `absent`; then read and hash as today (`unreadable` when the read fails). Change `_l2_exclude_state` (line 1588): where it strips trailing newlines of the git command output (`rstrip("\n")` at line 1614 and the matching lines for the top and common directory values), remove exactly one trailing newline with `removesuffix("\n")`, and return `None` (state unavailable) when a newline remains in the value. Add tests to `tests/skills/test_issue_l2_install.py`: `test_exclude_hash_agrees_with_the_hook` which, for each of an ordinary file, a link to a file, a dangling link, a folder, a missing path, an unreadable file (mode 000 when the user is not root) and a path with a backslash, computes the hook word by running the hook's own `l2_fhash` function text (extracted from `src/superclaude/hooks/scripts/launch-level-pre-push.sh` with a regular expression, executed in `/bin/bash -p` with a minimal environment, as the helper `hook_word` of `.dev/troubleshoot/security-issue-1622-six-open-review-20261222192258/probes/test_m1_m9_probes.py` does) and asserts it equals `_l2_exclude_hash(path)`; and `test_exclude_state_is_unavailable_for_a_path_ending_in_a_newline` (core.excludesFile set to a path that ends in a newline, `_l2_exclude_state` returns `None`, and a path with no newline still returns the state).

Acceptance criteria:
- T3.AC1: `_l2_exclude_hash` and the hook's `l2_fhash` give the same word for every case listed in `test_exclude_hash_agrees_with_the_hook`, including a link to a file (a digest on both sides) and a dangling link (`irregular` on both sides)
- T3.AC2: `_l2_exclude_state` returns `None` for a path with a trailing newline and the unchanged state for an ordinary path; the dependents `_l2_write_exclude_baseline` (orca_worktree.py:1627) and `_l2_with_baseline` (orca_worktree.py:1668) still pass their existing tests in `tests/skills/test_issue_l2_install.py`
- T3.AC3: `uv run pytest tests/skills/test_issue_l2_install.py -q` passes; the failing-before output is in `./artifacts/t3-before.log` and the passing output in `./artifacts/t3-after.log`
- T3.AC4: With both sides now giving a digest, `uv run pytest tests/hooks/test_launch_level_pre_push.py -k "symlinked_excludes_file or backslash_in" -q` passes (both symlink tests and both backslash tests), saved in `./artifacts/t3-hook-after.log`; this is the first point at which `test_symlinked_excludes_file_target_edit_is_refused` proves the fix, because the refusal now comes from the digest of the emptied target differing from the digest recorded at the claim and not from a baseline mismatch between the two sides
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: 3fb4de5c0ca637930cb0e894a0c0ef317f6bdc2e
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t3-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t3-after.log
new file mode 100644
index 000000000..5b3bdf1a8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t3-after.log
@@ -0,0 +1,19 @@
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 60 items
+
+tests/skills/test_issue_l2_install.py ...............ss................. [ 56%]
+..........................                                               [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================== 58 passed, 2 skipped, 1 warning in 15.78s ===================
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t3-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t3-before.log
new file mode 100644
index 000000000..1b846a622
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t3-before.log
@@ -0,0 +1,41 @@
+# Python twin not yet edited; hook already edited by Task 2
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 60 items / 58 deselected / 2 selected
+
+tests/skills/test_issue_l2_install.py FF                                 [100%]
+
+=================================== FAILURES ===================================
+____________________ test_exclude_hash_agrees_with_the_hook ____________________
+tests/skills/test_issue_l2_install.py:785: in test_exclude_hash_agrees_with_the_hook
+    assert ours == theirs, (name, ours, theirs)
+E   AssertionError: ('link-to-file', 'irregular', '72df4fed8dd134cf0ae45ad4cc200223e3437c44785eabc32186c51755b5372c')
+E   assert 'irregular' == '72df4fed8dd1...6c51755b5372c'
+E     
+E     - 72df4fed8dd134cf0ae45ad4cc200223e3437c44785eabc32186c51755b5372c
+E     + irregular
+_______ test_exclude_state_is_unavailable_for_a_path_ending_in_a_newline _______
+tests/skills/test_issue_l2_install.py:800: in test_exclude_state_is_unavailable_for_a_path_ending_in_a_newline
+    assert orca._l2_exclude_state(str(l2.work), str(l2.home)) is None
+E   AssertionError: assert ('4703ce75c26dc57b', 'info-exclude 6671fe83b7a07c8932ee89164d1f2793b2318058eb8b98dc5c06ee0a5a3b0ec1\nexcludes-file /tm...ytest-2591/test_exclude_state_is_unavaila0/ex-file e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855\n') is None
+E    +  where ('4703ce75c26dc57b', 'info-exclude 6671fe83b7a07c8932ee89164d1f2793b2318058eb8b98dc5c06ee0a5a3b0ec1\nexcludes-file /tm...ytest-2591/test_exclude_state_is_unavaila0/ex-file e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855\n') = <function _l2_exclude_state at 0x74b7cfce59e0>('/tmp/pytest-of-coder/pytest-2591/test_exclude_state_is_unavaila0/clone', '/tmp/pytest-of-coder/pytest-2591/test_exclude_state_is_unavaila0/home')
+E    +    where <function _l2_exclude_state at 0x74b7cfce59e0> = orca._l2_exclude_state
+E    +    and   '/tmp/pytest-of-coder/pytest-2591/test_exclude_state_is_unavaila0/clone' = str(PosixPath('/tmp/pytest-of-coder/pytest-2591/test_exclude_state_is_unavaila0/clone'))
+E    +      where PosixPath('/tmp/pytest-of-coder/pytest-2591/test_exclude_state_is_unavaila0/clone') = <tests.skills.test_issue_l2_install.L2 object at 0x74b7ce43b550>.work
+E    +    and   '/tmp/pytest-of-coder/pytest-2591/test_exclude_state_is_unavaila0/home' = str(PosixPath('/tmp/pytest-of-coder/pytest-2591/test_exclude_state_is_unavaila0/home'))
+E    +      where PosixPath('/tmp/pytest-of-coder/pytest-2591/test_exclude_state_is_unavaila0/home') = <tests.skills.test_issue_l2_install.L2 object at 0x74b7ce43b550>.home
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/skills/test_issue_l2_install.py::test_exclude_hash_agrees_with_the_hook
+FAILED tests/skills/test_issue_l2_install.py::test_exclude_state_is_unavailable_for_a_path_ending_in_a_newline
+================= 2 failed, 58 deselected, 1 warning in 43.22s =================
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t3-hook-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t3-hook-after.log
new file mode 100644
index 000000000..749ea520c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t3-hook-after.log
@@ -0,0 +1,19 @@
+# both sides now edited
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 384 items / 380 deselected / 4 selected
+
+tests/hooks/test_launch_level_pre_push.py ....                           [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================= 4 passed, 380 deselected, 1 warning in 7.37s =================
+rc=0
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index dd0952f62..34a0f95ca 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1570,12 +1570,19 @@ def _l2_preconditions(
 def _l2_exclude_hash(path: str) -> str:
     """The sha256 of one exclude file, or "absent", "irregular" or "unreadable".
 
-    The hook computes the same words with ``l2_fhash`` (launch-level-pre-push.sh).
+    The hook computes the same words with ``l2_fhash`` (launch-level-pre-push.sh). A link is
+    followed, as git follows it: a link to a regular file gives that file's digest, a dangling
+    link or a link loop gives "irregular" (PR 1610 finding F1).
     """
     try:
         st = os.lstat(path)
     except OSError:
         return "absent"
+    if stat.S_ISLNK(st.st_mode):
+        try:
+            st = os.stat(path)
+        except OSError:
+            return "irregular"
     if not stat.S_ISREG(st.st_mode):
         return "irregular"
     try:
@@ -1609,10 +1616,14 @@ def _l2_exclude_state(wt: str, home: str) -> tuple[str, str] | None:
     cfg = run([*git, "config", "--type=path", "--get", "core.excludesFile"], env=env)
     if not (top.ok and common.ok) or cfg.rc not in (0, 1) or cfg.timed_out:
         return None
-    top_dir = top.out.rstrip("\n")
-    common_dir = common.out.rstrip("\n")
-    excludes = cfg.out.rstrip("\n") if cfg.rc == 0 else ""
-    if not (os.path.isabs(top_dir) and os.path.isabs(common_dir)) or "\n" in excludes:
+    # Exactly one trailing newline is git's line end; a value that still holds a newline is not
+    # one path the hook can read back, so no state is recorded (PR 1610 finding F5).
+    top_dir = top.out.removesuffix("\n")
+    common_dir = common.out.removesuffix("\n")
+    excludes = cfg.out.removesuffix("\n") if cfg.rc == 0 else ""
+    if "\n" in top_dir or "\n" in common_dir or "\n" in excludes:
+        return None
+    if not (os.path.isabs(top_dir) and os.path.isabs(common_dir)):
         return None
     excludes = excludes or f"{home}/.config/git/ignore"
     if not excludes.startswith("/"):
diff --git a/tests/skills/test_issue_l2_install.py b/tests/skills/test_issue_l2_install.py
index 87bb7188e..fb89bd904 100644
--- a/tests/skills/test_issue_l2_install.py
+++ b/tests/skills/test_issue_l2_install.py
@@ -9,6 +9,7 @@ fixture environment, as ``tests/hooks/test_launch_level_pre_push.py`` does.
 import errno
 import importlib.util
 import os
+import re
 import shutil
 import stat
 import subprocess
@@ -717,3 +718,91 @@ def test_existing_entry_longer_than_packaged_is_a_conflict(l2):
         f.write(b"# appended\n")
     state, reason = l2.install()
     assert state == "conflict" and reason.startswith(("stale:", "foreign:"))
+
+
+# --- issue 1622 (PR 1610 findings F1, F5, F6): the claim and the hook give the same words ----
+def hook_word(path, home):
+    """The word the hook's own ``l2_fhash`` gives for ``path`` (the function text only)."""
+    text = HOOK.read_text()
+    fn = re.search(r"^l2_fhash\(\) \{\n.*?^\}\n", text, re.S | re.M).group(0)
+    script = "L2_H=\n" + fn + 'l2_fhash "$1"\nprintf "%s" "$L2_H"\n'
+    done = subprocess.run(
+        ["/bin/bash", "-p", "-c", script, "_", str(path)],
+        env={"HOME": str(home), "PATH": "/usr/bin:/bin", "LC_ALL": "C"},
+        capture_output=True,
+        text=True,
+        timeout=20,
+    )
+    assert done.returncode == 0, done.stderr
+    return done.stdout
+
+
+def _word_cases(tmp: Path):
+    ordinary = tmp / "plain-file"
+    ordinary.write_text("secret.txt\n")
+    link = tmp / "link-to-file"
+    link.symlink_to(ordinary)
+    dangling = tmp / "dangling-link"
+    dangling.symlink_to(tmp / "no-such-target")
+    loop_a, loop_b = tmp / "loop-a", tmp / "loop-b"
+    loop_a.symlink_to(loop_b)
+    loop_b.symlink_to(loop_a)
+    folder = tmp / "a-folder"
+    folder.mkdir()
+    backslash = tmp / "ex\\clude"
+    backslash.write_text("other.txt\n")
+    cases = {
+        "ordinary": ordinary,
+        "link-to-file": link,
+        "dangling-link": dangling,
+        "link-loop": loop_a,
+        "folder": folder,
+        "missing": tmp / "never-created",
+        "backslash": backslash,
+    }
+    if os.geteuid() != 0:
+        locked = tmp / "locked-file"
+        locked.write_text("x\n")
+        locked.chmod(0)
+        cases["unreadable"] = locked
+    return cases
+
+
+def test_exclude_hash_agrees_with_the_hook(l2):
+    expected = {
+        "link-to-file": "digest",
+        "ordinary": "digest",
+        "backslash": "digest",
+        "dangling-link": "irregular",
+        "link-loop": "irregular",
+        "folder": "irregular",
+        "missing": "absent",
+        "unreadable": "unreadable",
+    }
+    for name, path in _word_cases(l2.tmp).items():
+        theirs = hook_word(path, l2.home)
+        ours = orca._l2_exclude_hash(str(path))
+        assert ours == theirs, (name, ours, theirs)
+        if expected[name] == "digest":
+            assert len(ours) == 64 and set(ours) <= set("0123456789abcdef"), (name, ours)
+        else:
+            assert ours == expected[name], (name, ours)
+    # a link is followed: its word is the digest of the file it names
+    link_word = orca._l2_exclude_hash(str(l2.tmp / "link-to-file"))
+    assert link_word == orca._l2_exclude_hash(str(l2.tmp / "plain-file"))
+
+
+def test_exclude_state_is_unavailable_for_a_path_ending_in_a_newline(l2):
+    # F5: a path whose last character is a newline was stripped to a decoy path before it was hashed.
+    base = l2.tmp / "ex-file"
+    base.write_text("")
+    l2.git("config", "core.excludesFile", str(base) + "\n")
+    assert orca._l2_exclude_state(str(l2.work), str(l2.home)) is None
+    # a path without a newline still gives the state: two lines, info-exclude then excludes-file
+    l2.git("config", "core.excludesFile", str(base))
+    state = orca._l2_exclude_state(str(l2.work), str(l2.home))
+    assert state is not None
+    lines = state[1].splitlines()
+    assert lines[0].startswith("info-exclude ") and lines[1].startswith(
+        f"excludes-file {base} "
+    ), lines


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
