abe8f6b6dff6742f4ebc50805e0da8cf8785b468
Review one task for spec compliance.

Task brief: 
T10: List the files of a local root commit (`--root` on `_LOCAL_PATHS_TAIL`)
Edit `scripts/worktree_cleanup.py`: add `--root` right after `-m` in `_LOCAL_PATHS_TAIL` (303-306); `_WORKTREE_READ_TAILS` (318) and the `log` read at 3125 follow through the constant, and `_NESTED_PATHS_TAIL` (338) is unchanged. Edit `tests/worktree_cleanup/test_runner.py`: insert `"--root"` after `"-m"` in the `log` entry of `WORKTREE_READS` (566-589) and in the bad-flag `log` entry of the refused list (663-675), so it stays the registered tail plus one added flag. Add to `tests/worktree_cleanup/test_archive.py` (MR section 9) `test_a_secret_name_hidden_by_a_byte_identical_file_in_a_local_root_commit_is_refused`: an orphan branch root commit holding `a.txt` and a byte-identical `secrets.json` with `log.showRoot` set to false in the repository config, asserting in-test that `secrets.json` is absent from the `rev-list --objects HEAD --not --remotes` output and from the old `log` tail output, and the control with `b.txt`. Correct assumption A-005 of the design in the pull request description only; the design file is not edited here.

Acceptance criteria:
T10.AC1: With `log.showRoot=false`, a local orphan root commit that hides `secrets.json` behind a byte-identical `a.txt` is refused with `possible secret in secrets.json (in the local commits)`; the red test fails on the parent commit and passes after (`./artifacts/t10-red.log`), and the control with a harmless name is saved.
T10.AC2: The allowlist accepts the new `log` tail and refuses it with an added flag; no other tail changed.
T10.AC3: If the orphan-root fixture cannot run through `read_work` on the CI git, the test is skipped with the recorded reason and the reason is stated in the pull request description.
Global constraints: 
## Constraints

- Scope: `scripts/worktree_cleanup.py` (save step only), `tests/worktree_cleanup/`, one test in `tests/commands/test_worktrees_command.py`, and two sentences of `docs/user-guide/commands.md`. Nothing else changes.
- MR in the tasks below means `.dev/brainstorms/20261204-091840-worktree-archive-secret-leak-gaps/merged-requirements.md`, the normative requirements the source design points at. It holds the exact regexes, probe table, tree-parser contract, reason strings, test names and test-list edits. "Design" means `./source.md`. Line numbers in `scripts/worktree_cleanup.py` and in the test files were read at commit 94f406cbd and still hold at the time of writing; re-read each range before editing it.
- The two Low findings of review 1206 (Augment on MR) are part of this plan and take precedence over MR where they differ. Finding one: the documentation-host exemption of MR section 4 allows at most nine labels before `.test`, `.example`, `.invalid` or `.localhost`, so a valid name such as `a.b.c.d.e.f.g.h.i.j.test` is refused; Task 5 widens the bound. Finding two: MR's sentence S for item 12 omits that `archive --as` also stops when the process scan fails; Task 13 uses the corrected sentence. The same review's High finding (the cut-tail pattern anchored at the start of the tail) was checked and does not reproduce, because the pattern has no start anchor and is applied with `search`; no task changes it.
- No `--force`, no `git branch -D`, no new file deletion in production code. Test fixtures act only inside their own temporary repositories.
- Every refusal reason names a path, a patch, a folder, a tree-entry part or an index part, never matched text.
- Each task lands as its own commit in task order. An extraction task is behaviour-preserving: every existing test passes unchanged. Each fix task holds its tests, and each of its red tests is run against the parent commit and observed failing before the fix is kept; the evidence goes to `./artifacts/` as the task says.
- Gates that every task must leave green: `uv run pytest tests/worktree_cleanup tests/commands`, `uv run ruff check`, `uv run ruff format --check src/ tests/`.
- One new git read shape (`ls-files -z --cached`, nested folders only) and one changed tail (`--root` on `_LOCAL_PATHS_TAIL`); no other git command or shape is added.
- Items 8, 10 and 11 of issue 1168 are closed as accepted with the one-line reasons of MR section 10 and change no code or test: a quoted non-ASCII staged binary path still refuses and names the path (Task 7 extends the same refusal to unstaged changes), a save with only local commits writes no paths file and its reader treats a missing file as empty, and an untracked or tracked `.superclaude/.gitignore` stays counted as saved state. Those reasons, the follow-up candidates of MR section 21 and the red-run evidence go into the pull request description; no follow-up issue is filed by this work.
Start sha: abe8f6b6dff6742f4ebc50805e0da8cf8785b468
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index a223226e6..c3facdb9e 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -299,9 +299,10 @@ _PATCH_TAIL = ("--binary", "--full-index", "--no-renames", *_DIFF_BASE, "HEAD")
 _NAMES_TAIL = ("--name-only", "-z", "--no-renames", "HEAD")
 _NUMSTAT_TAIL = ("--numstat", "-z", "--no-renames", "HEAD")
 # Every path a local commit adds or changes (rev-list --objects names a blob once, so
-# byte-identical files hide each other); a deletion is left out.
+# byte-identical files hide each other); a deletion is left out. ``--root`` lists the files
+# of a root commit too, which ``log.showRoot=false`` would otherwise leave out.
 _LOCAL_PATHS_TAIL = (
-    "--format=", "--name-only", "-z", "--no-renames", "-m", "--diff-filter=d",
+    "--format=", "--name-only", "-z", "--no-renames", "-m", "--root", "--diff-filter=d",
     "HEAD", "--not", "--remotes",
 )  # fmt: skip
 _WORKTREE_READ_TAILS: frozenset[tuple[str, tuple[str, ...]]] = frozenset(

diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index 40297478d..fbcd4db2f 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -2609,6 +2609,43 @@ def test_a_secret_named_file_whose_bytes_equal_another_committed_file_is_refused
     )
 
 
+def _orphan_root_with_twin(case, twin):
+    """A local root commit holding a.txt and ``twin`` (the same bytes), with log.showRoot off."""
+    prep(case)
+    w = case.path
+    git_in(w, "checkout", "-q", "--orphan", "lonely")
+    git_in(w, "rm", "-r", "-q", "--cached", ".")  # unstages; deletes no file
+    (w / "a.txt").write_bytes(b"same\n")
+    (w / twin).write_bytes(b"same\n")
+    git_in(w, "add", "-f", "a.txt", twin)
+    git_in(w, "commit", "-q", "-m", "root")
+    git_in(w, "config", "log.showRoot", "false")
+
+
+def test_a_secret_name_hidden_by_a_byte_identical_file_in_a_local_root_commit_is_refused(
+    case, tmp_path
+):
+    _orphan_root_with_twin(case, "secrets.json")
+    # the blob is listed once, under a.txt (it sorts first), and the old log tail prints no
+    # path for a root commit under the setting, so neither read names secrets.json
+    objects = raw_git(case.path, "rev-list", "--objects", "HEAD", "--not", "--remotes")
+    old_log = raw_git(
+        case.path, "log", "--format=", "--name-only", "-z", "--no-renames", "-m",
+        "--diff-filter=d", "HEAD", "--not", "--remotes",
+    )  # fmt: skip
+    assert b"secrets.json" not in objects and b"secrets.json" not in old_log
+    assert (
+        refused(case, tmp_path)
+        == "saved copy failed: possible secret in secrets.json (in the local commits)"
+    )
+
+
+def test_a_harmless_twin_in_a_local_root_commit_is_saved(wc, case):
+    _orphan_root_with_twin(case, "b.txt")
+    work = read_work(case)
+    assert isinstance(work, wc.UnsharedWork), getattr(work, "reason", "")
+
+
 def test_a_commit_that_lands_before_the_bundle_is_checked_is_refused(
     wc, case, tmp_path
 ):

diff --git a/tests/worktree_cleanup/test_runner.py b/tests/worktree_cleanup/test_runner.py
index c2d75b072..fcb3dba60 100644
--- a/tests/worktree_cleanup/test_runner.py
+++ b/tests/worktree_cleanup/test_runner.py
@@ -580,6 +580,7 @@ WORKTREE_READS = [
         "-z",
         "--no-renames",
         "-m",
+        "--root",
         "--diff-filter=d",
         "HEAD",
         "--not",
@@ -668,6 +669,7 @@ def test_a_new_shape_with_an_added_flag_or_another_ref_is_refused(wc, folders):
             "-z",
             "--no-renames",
             "-m",
+            "--root",
             "--diff-filter=d",
             "HEAD",
             "--not",

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t10-red.log (full contents, line-numbered) ===
1	E   AssertionError: assert (False)
2	E    +  where False = isinstance(UnsharedWork(working_patch=b'', staged_patch=b'', paths=(), bundle=b'# v2 git bundle\nbad5395fbd2aea5ffd9e3e19d19795fa...5fbd2aea5ffd9e3e19d19795fabef0ac65', objects_digest='f9d7fc7d1d1c4a1ba60db433f692fa50c28a7a15308050c0c421d3078e64be6e'), <class 'worktree_cleanup.ArchiveResult'>)
3	E    +    where <class 'worktree_cleanup.ArchiveResult'> = <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'>.ArchiveResult
4	E    +      where <module 'worktree_cleanup' from '/home/coder/workspaces/worktrees/IronClaude/issue-1168/scripts/worktree_cleanup.py'> = <tests.worktree_cleanup.test_archive.Case object at 0x7bee15f751d0>.wc
5	E   worktree_cleanup.RefusedCommand: option not on the allowlist: --name-only
6	FAILED tests/worktree_cleanup/test_archive.py::test_a_secret_name_hidden_by_a_byte_identical_file_in_a_local_root_commit_is_refused
7	FAILED tests/worktree_cleanup/test_runner.py::test_every_new_read_shape_is_accepted_in_a_registered_worktree_only
8	=================== 2 failed, 922 passed in 77.71s (0:01:17) ===================
9	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t10-test.log (full contents, line-numbered) ===
1	tests/commands/test_routing_plugin_parity.py ......                      [ 88%]
2	tests/commands/test_sweep_command.py ................................... [ 90%]
3	........................................................................ [ 95%]
4	..............                                                           [ 96%]
5	tests/commands/test_workflow_command.py .......................          [ 98%]
6	tests/commands/test_worktrees_command.py ...................             [100%]
7	
8	======================= 1386 passed in 67.46s (0:01:07) ========================
9	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed constant `_LOCAL_PATHS_TAIL` (found by Grep, call sites read): `_WORKTREE_READ_TAILS` (scripts/worktree_cleanup.py, the allowlist entry ("log", _LOCAL_PATHS_TAIL)) and the local-commit path read `_read(runner, worktree, ["log", *_LOCAL_PATHS_TAIL])` (line 3326 in the pre-change file). `_NESTED_PATHS_TAIL` is a separate constant and is not edited. Test dependents updated: tests/worktree_cleanup/test_runner.py (WORKTREE_READS log entry and the bad-flag log entry).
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
