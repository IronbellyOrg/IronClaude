a5daaa5ff35adb148bbdba2cea4b3c98d35e52fc
Review one task for spec compliance.

Task brief: ## Task 4: Refuse an excludes path that ends in a newline in the hook

Depends on: Task 3

Change `l2_exclude_state` in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (lines 569 to 585). Replace the substitution at line 577 by `cfg=$(l2_git config --type=path --get core.excludesFile </dev/null; printf '.%d' "$?")`, take the status from after the last dot, remove exactly one trailing newline from the value, keep the refusal `[[ $cfg != *$'\n'* ]] || l2_refuse PATHS-UNKNOWN 'git failed'` so a value that still holds a newline is refused, and keep the status handling of lines 578 and 579 (status 0 or 1 accepted, anything else goes to `l2_gitfail`). Add to `tests/hooks/test_launch_level_pre_push.py`: `test_excludes_path_ending_in_a_newline_is_refused` and a control `test_unset_and_ordinary_excludes_paths_are_allowed` (no core.excludesFile, then an ordinary file path: clean push allowed). The refusal test sets core.excludesFile through `git config` to a path that ends in a newline (the real file at that path lists `secret.txt`; an empty decoy file sits at the same path without the newline). It does not make the claim through the real claim script, because after Task 3 the claim reports `unavailable` for such a path and writes no baseline. It writes the baseline by hand, in the place and under the key the hook reads (see `l2_exclude_baseline`, `src/superclaude/hooks/scripts/launch-level-pre-push.sh` lines 590 to 601, and the writer helper in `tests/hooks/test_launch_level_pre_push_records.py` lines 142 to 150, whose layout is not to be copied literally): the baseline file key is the first 16 hex digits of the sha256 of the resolved worktree top path (`repo.work.resolve()`); line 1 is the line the fixture's own baseline already holds (the info-exclude word and its digest; a `Repo` clone has a template `info/exclude`, so its digest is not the word `absent`); line 2 is `excludes-file <stripped decoy path> <digest of the empty decoy file>`. The same test asserts `repo.install_l2() == ("unavailable", "the exclude files could not be read")`, so the Python newline rule is checked end to end and the hand-written baseline is left in place. After the hand-written baseline is in place, the real file at the newline path is emptied (F1: that is what makes the push pass on version 5, because the hook hashes the stripped decoy, which is unchanged), and only then a plain `secret.txt` commit is pushed as a governed full-submit actor; expected refusal `L2-PATHS-UNKNOWN`. Say in the test docstring that without the hand-written baseline the version 5 outcome after Task 3 is a refusal with `L2-IGNORE-RULES` (no baseline match), which would hide the original defect.

Acceptance criteria:
- T4.AC1: With the hand-written baseline and the emptied real file, the push is allowed on the unchanged version 5 hook (the hook strips the newline, hashes the decoy and finds the digest equal) and refused with `L2-PATHS-UNKNOWN` after the edit; the before-log `./artifacts/t4-before.log` is taken on the unchanged hook after Task 3 and the after-log is `./artifacts/t4-after.log`; the `install_l2()` assertion holds in both logs
- T4.AC2: The existing test `test_claim_records_the_exclude_baseline` and `test_refused_exclude_file_edited_after_the_claim` in `tests/hooks/test_launch_level_pre_push.py` still pass
- T4.AC3: Start state: none, launch path unchanged: src/superclaude/hooks/scripts/launch-level-pre-push.sh:760
Global constraints: - Source files only: never install a hook, never run the claim script against a real worktree, never stage or commit anything under `.claude/`. Use `make sync-dev` and `make verify-sync` for the mirror, and stage only the `src/` and `plugins/` side.
- The seam line `L2_GIT=/usr/bin/git` of `src/superclaude/hooks/scripts/launch-level-pre-push.sh` (line 26) stays a single line, because the tests replace it. The hook header limits stay true except where Task 8 changes them on purpose: git read-only, a cleared environment, no file written, only `/usr/bin/stat` and `/usr/bin/sha256sum` besides git.
- The hook and the Python twin (`_l2_exclude_hash`, `_l2_exclude_state` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) must give the same word for the same file; if they disagree every governed push is refused. Because the two sides are edited in different tasks, a test that needs both sides to agree is run only after the later of the two tasks (Task 2 changes the hook, Task 3 the Python side).
- Every edit of the hook is also made to the plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` by Task 9 (byte-identical copy), not task by task. Until Task 9 the digest and mirror tests in `tests/cli/test_install_hooks.py` and `tests/hooks/test_launch_level_pre_push.py` (the pin reads at lines 1112 to 1115) are expected to fail; run only the tests a task names.
- Failing-first evidence: before editing the hook or the Python file in a task, run the task's new tests and save the output to `./artifacts/t<N>-before.log`; after the edit save the passing output to `./artifacts/t<N>-after.log`. A task that runs a second command after its edit gives that output its own file name; no log is overwritten. Where a task says a before-log is not a failing-first proof, it says why.
- Carry into the CHANGELOG sentence of Task 10, and tell the coordinator for the pull request text, the F2 residuals that no test here can show: a remote on a host other than github.com that needs credentials the cleared environment lacks refuses every governed new-branch push, the remote's ref count may exceed the argument or record caps, and the hook header's promise changes on purpose for a new-branch push (a network read, and a login helper run on that call; C1). The pull request names issue 1622 once and says Refs, not Fixes, and no hook is installed by this plan; both are coordinator submit steps, not tasks.
- Review thread replies on PR 1610 and the decision on how to publish are coordinator actions, not tasks of this plan.
Start sha: a5daaa5ff35adb148bbdba2cea4b3c98d35e52fc
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t4-after.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t4-after.log
new file mode 100644
index 000000000..46497b389
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t4-after.log
@@ -0,0 +1,19 @@
+# hook edited (Task 4)
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 386 items / 378 deselected / 8 selected
+
+tests/hooks/test_launch_level_pre_push.py ........                       [100%]
+
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+================ 8 passed, 378 deselected, 1 warning in 16.09s =================
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t4-before.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t4-before.log
new file mode 100644
index 000000000..56c2fedbf
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/artifacts/t4-before.log
@@ -0,0 +1,32 @@
+# hook with Task 2 edit only; the newline rule of the hook (Task 4) is not edited yet; claim already on the Task 3 Python side
+============================= test session starts ==============================
+platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.5.0
+benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
+rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1622
+configfile: pyproject.toml
+plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
+collected 386 items / 384 deselected / 2 selected
+
+tests/hooks/test_launch_level_pre_push.py F.                             [100%]
+
+=================================== FAILURES ===================================
+______________ test_excludes_path_ending_in_a_newline_is_refused _______________
+tests/hooks/test_launch_level_pre_push.py:2344: in test_excludes_path_ending_in_a_newline_is_refused
+    paths_unknown(r, "git failed")
+tests/hooks/test_launch_level_pre_push.py:1615: in paths_unknown
+    assert r.rc == 1 and len(lines) == 1, (r.rc, r.err)
+E   AssertionError: (0, 'To /tmp/pytest-of-coder/pytest-2603/test_excludes_path_ending_in_a0/r/remote.git
+E        9847123..38289b6  feature -> feature
+E     ')
+E   assert (0 == 1)
+E    +  where 0 = <tests.hooks.test_launch_level_pre_push.Result object at 0x7fd808c9bc50>.rc
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:93
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+=========================== short test summary info ============================
+FAILED tests/hooks/test_launch_level_pre_push.py::test_excludes_path_ending_in_a_newline_is_refused
+============ 1 failed, 1 passed, 384 deselected, 1 warning in 4.22s ============
+rc=0
diff --git a/src/superclaude/hooks/scripts/launch-level-pre-push.sh b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
index e40cb6b18..a015e2b6d 100755
--- a/src/superclaude/hooks/scripts/launch-level-pre-push.sh
+++ b/src/superclaude/hooks/scripts/launch-level-pre-push.sh
@@ -577,9 +577,14 @@ l2_exclude_state() {
     l2_fhash "$common/info/exclude"
     L2_XS="info-exclude $L2_H"$'\n'
     l2_tick
-    cfg=$(l2_git config --type=path --get core.excludesFile </dev/null)
-    rc=$?
+    # The status rides in the substitution after a dot, so that no trailing newline of the value is
+    # lost: exactly one (git's own line end) is removed, and a value that still holds a newline is
+    # refused below, because git would read a file the hook cannot hash by that name (PR 1610 F5).
+    cfg=$(l2_git config --type=path --get core.excludesFile </dev/null; printf '.%d' "$?")
+    rc=${cfg##*.}
+    cfg=${cfg%.*}
     (( rc == 0 || rc == 1 )) || l2_gitfail "$rc"
+    [[ $cfg != *$'\n' ]] || cfg=${cfg%$'\n'}
     [[ -n $cfg ]] || cfg=$L2_HOME/.config/git/ignore
     [[ $cfg != *$'\n'* ]] || l2_refuse PATHS-UNKNOWN 'git failed'
     [[ $cfg == /* ]] || cfg=$L2_WT/$cfg
diff --git a/tests/hooks/test_launch_level_pre_push.py b/tests/hooks/test_launch_level_pre_push.py
index 7f686ae83..043a9a71a 100644
--- a/tests/hooks/test_launch_level_pre_push.py
+++ b/tests/hooks/test_launch_level_pre_push.py
@@ -2306,6 +2306,61 @@ def test_backslash_in_repository_path_unchanged_is_allowed(make):
     assert repo.remote_ref("feature") == new
 
 
+# --- issue 1622 (PR 1610 finding F5): an excludes path that ends in a newline -----------------
+def write_exclude_baseline(repo, excludes_path, content=b""):
+    """Hand-write the exclude baseline of ``repo.work`` for a decoy excludes path.
+
+    The key is the first 16 hex digits of the sha256 of the resolved worktree top path; line 1 is
+    the line the fixture's own baseline already holds (the info-exclude word, whose digest is not
+    "absent" because a clone has a template info/exclude); line 2 names ``excludes_path`` with the
+    digest of ``content``.
+    """
+    key = hashlib.sha256(str(repo.work.resolve()).encode()).hexdigest()[:16]
+    target = repo.hook.parent / f"pre-push.launch-level.exclude-{key}"
+    first = target.read_text().splitlines()[0]
+    digest = hashlib.sha256(content).hexdigest()
+    target.write_text(f"{first}\nexcludes-file {excludes_path} {digest}\n")
+    target.chmod(0o644)
+
+
+def test_excludes_path_ending_in_a_newline_is_refused(repo):
+    # F5: the hook stripped every trailing newline of the git config value and hashed a decoy file
+    # at the stripped path, while git read the real file at the path with its newline. The claim
+    # (Task 3) now records nothing for such a path, so the baseline is written by hand here; without
+    # it the version 5 outcome after Task 3 would be an L2-IGNORE-RULES refusal (no baseline match),
+    # which would hide the original defect.
+    publish_feature(repo)
+    decoy = repo.tmp / "ex-file"
+    decoy.write_text("")  # the file at the stripped path: empty
+    real = Path(str(decoy) + "\n")  # the file git really reads
+    real.write_text("secret.txt\n")
+    repo.git("config", "core.excludesFile", str(decoy) + "\n")
+    assert repo.git("check-ignore", "--no-index", "secret.txt", check=False)
+    assert repo.install_l2() == ("unavailable", "the exclude files could not be read")
+    write_exclude_baseline(repo, decoy)
+    real.write_text("")  # the session weakens the file git really reads
+    new = commit_file(repo, "secret.txt", SECRET)
+    (r,) = governed_full_submit(repo, [push("feature")])
+    paths_unknown(r, "git failed")
+    assert repo.remote_ref("feature") != new
+
+
+def test_unset_and_ordinary_excludes_paths_are_allowed(repo):
+    publish_feature(repo)
+    first = commit_file(repo, "plain.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)  # core.excludesFile unset: the default path under HOME is used
+    assert repo.remote_ref("feature") == first
+    ordinary = repo.tmp / "ex-ordinary"
+    ordinary.write_text("other.txt\n")
+    repo.git("config", "core.excludesFile", str(ordinary))
+    assert repo.install_l2() == ("owned", "")
+    second = commit_file(repo, "plain2.txt")
+    (r,) = governed_full_submit(repo, [push("feature")])
+    allowed(r)
+    assert repo.remote_ref("feature") == second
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
