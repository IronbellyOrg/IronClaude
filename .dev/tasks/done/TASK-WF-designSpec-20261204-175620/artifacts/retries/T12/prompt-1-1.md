f04c2fe42e43909ca35c500680da617f8eed9584
Review one task for spec compliance.

Task brief: 
T12: Protect the object-list, final HEAD and prune-reason checks with tests (item 9)
Edit tests only. In `tests/worktree_cleanup/test_archive.py` add `test_an_object_list_that_changes_after_the_bundle_is_refused` (after `prep` and `local_commit` (1673), install `case.runner.replies["git"]` to count calls whose argv is exactly `["git", "rev-list", "--objects", "HEAD", "--not", "--remotes"]` and on the second, the re-read at 3149, return the real list plus a fake object id; assert the reason `saved copy failed: a commit landed while the save was running`, that the handler fired once and the count is 2) and `test_a_head_that_moves_after_every_check_is_refused` (an unstaged edit only, no local commit; on the second `["git", "rev-parse", "HEAD"]` call, the read at 3182, return forty `f`; assert `saved copy failed: the worktree changed while it was being checked`, fired once, count 2). In `tests/worktree_cleanup/test_verbs.py` (spy in `test_prune_never_passes_a_reason_and_removes_only_a_merged_worktree`, 1146-1165) add a helper `_reason_of(fn, *args, **kwargs)` that binds with `inspect.signature(fn).bind(...)`, applies defaults and returns `arguments["reason"]`, use it in the spy so a positional reason is seen (`remove_worktree` takes `reason` as its eighth parameter, and prune passes it positionally at 4655-4658), keep every existing assertion, and add `test_the_prune_spy_reads_a_positional_reason` with an inert callable of `remove_worktree`'s signature. Record mutation proofs in `./artifacts/t12-mutation.log`: remove the guarded line (3149, 3182, and the reason argument at 4657 set to `"x"`), run the test, see it fail, restore the line.

Acceptance criteria:
T12.AC1: Each of the three tests fails when the line it guards is removed or changed, shown in `./artifacts/t12-mutation.log`, and every mutation is restored before the commit (`git diff` of `scripts/worktree_cleanup.py` is empty for this task).
T12.AC2: The new tests pass on the unmodified code, and each asserts that its injected reply was consumed, so an unrelated refusal cannot make it pass.
T12.AC3: The control test fails against the old keyword-only extraction and passes with `_reason_of`.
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
Start sha: f04c2fe42e43909ca35c500680da617f8eed9584
Diff against the start snapshot: 
(no change to scripts/worktree_cleanup.py)
diff --git a/tests/worktree_cleanup/test_archive.py b/tests/worktree_cleanup/test_archive.py
index 5fb6d6a61..fc3f61cef 100644
--- a/tests/worktree_cleanup/test_archive.py
+++ b/tests/worktree_cleanup/test_archive.py
@@ -2683,6 +2683,52 @@ def test_a_commit_that_lands_before_the_bundle_is_checked_is_refused(
     )  # the bundle was made, then the folder removed
 
 
+def test_an_object_list_that_changes_after_the_bundle_is_refused(wc, case, tmp_path):
+    prep(case)
+    local_commit(case)
+    objects_argv = ["git", "rev-list", "--objects", "HEAD", "--not", "--remotes"]
+    seen = {"n": 0, "fired": 0}
+
+    def handler(argv, cwd):
+        if argv == objects_argv:
+            seen["n"] += 1
+            if seen["n"] == 2:  # the re-read after the bundle exists
+                seen["fired"] += 1
+                real = raw_git(case.path, *objects_argv[1:])
+                return wc.Result(0, "", "", stdout_bytes=real + b"f" * 40 + b"\n")
+        return None
+
+    case.runner.replies["git"] = handler
+    assert (
+        refused(case, tmp_path)
+        == "saved copy failed: a commit landed while the save was running"
+    )
+    assert seen == {"n": 2, "fired": 1}  # the injected reply was the one that refused
+
+
+def test_a_head_that_moves_after_every_check_is_refused(wc, case, tmp_path):
+    prep(case)
+    (case.path / "tracked.txt").write_bytes(
+        b"one\ntwo\nthree\nfour\n"
+    )  # no local commit
+    seen = {"n": 0, "fired": 0}
+
+    def handler(argv, cwd):
+        if argv == ["git", "rev-parse", "HEAD"]:
+            seen["n"] += 1
+            if seen["n"] == 2:  # the final read, after every scan and check
+                seen["fired"] += 1
+                return wc.Result(0, "", "", stdout_bytes=b"f" * 40 + b"\n")
+        return None
+
+    case.runner.replies["git"] = handler
+    assert (
+        refused(case, tmp_path)
+        == "saved copy failed: the worktree changed while it was being checked"
+    )
+    assert seen == {"n": 2, "fired": 1}
+
+
 @pytest.mark.parametrize("failing", ["--numstat", "apply", "bundle"])
 def test_a_failing_read_or_check_refuses_the_save(wc, case, tmp_path, failing):
     prep(case)

diff --git a/tests/worktree_cleanup/test_verbs.py b/tests/worktree_cleanup/test_verbs.py
index 88666fc8a..febbe30ff 100644
--- a/tests/worktree_cleanup/test_verbs.py
+++ b/tests/worktree_cleanup/test_verbs.py
@@ -9,6 +9,7 @@ from __future__ import annotations
 import argparse
 import dataclasses
 import hashlib
+import inspect
 import json
 import os
 import time
@@ -1143,6 +1144,35 @@ def test_retire_as_apply_stops_with_a_named_cause_and_removes_nothing(
     assert not any(v.startswith(("git restore", "git apply")) for v in world.verbs())
 
 
+def _reason_of(fn, *args, **kwargs):
+    """The ``reason`` a call to ``fn`` would bind, whether it was passed by position or name."""
+    bound = inspect.signature(fn).bind(*args, **kwargs)
+    bound.apply_defaults()
+    return bound.arguments["reason"]
+
+
+def test_the_prune_spy_reads_a_positional_reason():
+    def inert(
+        runner,
+        inp,
+        pr,
+        evidence_dir,
+        evidence_repo,
+        proc_root="/proc",
+        log=None,
+        reason=None,
+    ):  # remove_worktree's signature; removes nothing
+        return None
+
+    def old_extraction(*args, **kwargs):  # what the spy did before
+        return kwargs.get("reason")
+
+    call = (1, 2, 3, "e", "r", "/proc", None, "x")
+    assert _reason_of(inert, *call) == "x"
+    assert old_extraction(*call) is None  # it saw nothing for a positional reason
+    assert _reason_of(inert, 1, 2, 3, "e", "r") is None  # the default applies
+
+
 def test_prune_never_passes_a_reason_and_removes_only_a_merged_worktree(
     wc, world, monkeypatch
 ):
@@ -1152,7 +1182,7 @@ def test_prune_never_passes_a_reason_and_removes_only_a_merged_worktree(
     real = wc.remove_worktree
 
     def spy(*args, **kwargs):
-        seen.append(kwargs.get("reason"))
+        seen.append(_reason_of(real, *args, **kwargs))
         return real(*args, **kwargs)
 
     monkeypatch.setattr(wc, "remove_worktree", spy)

=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t12-mutation.log (full contents, line-numbered) ===
1	MUTATION 9a object-list re-read removed
2	  file: scripts/worktree_cleanup.py
3	  test: tests/worktree_cleanup/test_archive.py::test_an_object_list_that_changes_after_the_bundle_is_refused
4	  unmutated: rc=0 ============================== 1 passed in 0.40s ===============================
5	  mutated:   rc=1 ============================== 1 failed in 0.43s ===============================
6	  RESULT: PASS (fails when the guarded line is changed)
7	MUTATION 9b final HEAD comparison removed
8	  file: scripts/worktree_cleanup.py
9	  test: tests/worktree_cleanup/test_archive.py::test_a_head_that_moves_after_every_check_is_refused
10	  unmutated: rc=0 ============================== 1 passed in 0.33s ===============================
11	  mutated:   rc=1 ============================== 1 failed in 0.40s ===============================
12	  RESULT: PASS (fails when the guarded line is changed)
13	MUTATION 9c prune passes a reason (note, reason -> note, 'x')
14	  file: scripts/worktree_cleanup.py
15	  test: tests/worktree_cleanup/test_verbs.py::test_prune_never_passes_a_reason_and_removes_only_a_merged_worktree
16	  unmutated: rc=0 ============================== 1 passed in 0.39s ===============================
17	  mutated:   rc=1 ============================== 1 failed in 0.27s ===============================
18	  RESULT: PASS (fails when the guarded line is changed)
19	MUTATION 9c helper falls back to the old keyword-only extraction
20	  file: tests/worktree_cleanup/test_verbs.py
21	  test: tests/worktree_cleanup/test_verbs.py::test_the_prune_spy_reads_a_positional_reason
22	  unmutated: rc=0 ============================== 1 passed in 0.10s ===============================
23	  mutated:   rc=1 ============================== 1 failed in 0.24s ===============================
24	  RESULT: PASS (fails when the guarded line is changed)
25	RESTORED every mutated file byte for byte: True
26	
=== new file .dev/tasks/to-do/TASK-WF-designSpec-20261204-175620/artifacts/t12-test.log (full contents, line-numbered) ===
1	tests/commands/test_routing_plugin_parity.py ......                      [ 88%]
2	tests/commands/test_sweep_command.py ................................... [ 90%]
3	........................................................................ [ 95%]
4	..............                                                           [ 96%]
5	tests/commands/test_workflow_command.py .......................          [ 98%]
6	tests/commands/test_worktrees_command.py ...................             [100%]
7	
8	======================= 1390 passed in 61.77s (0:01:01) ========================
9	

Codegraph context
index_state=fresh checked_at=2026-12-04T18:09:23Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1168 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1168
call codegraph only when index_state: fresh, never to widen scope
Test-only task: no production symbol changed. Guarded lines now sit at scripts/worktree_cleanup.py:3356 (object-list comparison in _bundle_local_commits), :3389 (final HEAD comparison in _read_unshared) and the reason argument of remove_worktree in _apply_removal (line 4864); the plan's numbers (3149, 3182, 4657) were read at an older commit. remove_worktree takes `reason` as its eighth parameter (line 4101 onward).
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
