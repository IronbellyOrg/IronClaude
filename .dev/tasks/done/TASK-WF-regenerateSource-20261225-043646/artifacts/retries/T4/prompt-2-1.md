fdc3429689c4dd94f5fa9c7b3f1be16e1cc56a1e
Review one task for spec compliance.

Task brief: the whole section `## Task 4` of the plan file /home/coder/workspaces/worktrees/IronClaude/issue-1368/.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043646/TASK-WF-regenerateSource-20261225-043646.md (read it in full; the AC ids are T4.AC1, T4.AC2, ... in the order of the items under its `Acceptance criteria:` line)
Global constraints: the whole section `## Constraints` of the same plan file /home/coder/workspaces/worktrees/IronClaude/issue-1368/.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043646/TASK-WF-regenerateSource-20261225-043646.md
Start sha: fdc3429689c4dd94f5fa9c7b3f1be16e1cc56a1e
Diff against the start snapshot: saved in the file /home/coder/workspaces/worktrees/IronClaude/issue-1368/.dev/tasks/to-do/TASK-WF-regenerateSource-20261225-043646/artifacts/diffs/T4-r2-1.diff (read it in full; it is `git diff` of the start snapshot against the reviewed tree e042a3e88d8e23c7a06e90b1a195775ede5d1cc7, new files included, for the touched files: src/superclaude/cli/coord_standing/branch.py, tests/cli/test_coordinator_standing_branch.py). The working tree at /home/coder/workspaces/worktrees/IronClaude/issue-1368 holds the reviewed state of those files.
Codegraph context
index_state: fresh
checked_at: 2026-12-25T04:58:38Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1368
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1368
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none. The diff adds new symbols only (REASONS and the update function with its helpers) to src/superclaude/cli/coord_standing/branch.py; Grep for the update function's name over src/ and tests/ finds its definition and the new tests only. Symbols it uses and does not change: tick_lock and TickBusy (src/superclaude/cli/engine/schedule.py:25-53), root_key and LockTimeout (src/superclaude/cli/engine/state.py:28, 127-129), locked and ledger_path (src/superclaude/cli/sweep/ledger.py:569-575, 603-614). The run of this task's test file and lint is saved in ./artifacts/logs/t4-check.log of the package.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/cli/test_coordinator_standing_branch.py b/tests/cli/test_coordinator_standing_branch.py
index 55b60313d..becdd53a6 100644
--- a/tests/cli/test_coordinator_standing_branch.py
+++ b/tests/cli/test_coordinator_standing_branch.py
@@ -333,6 +333,15 @@ def setup(repos, tmp_path, monkeypatch):
         )
         assert answer["reason"] in branch.REASONS
         assert answer["engine_root"] == str(engine_root.resolve())
+        if answer["updated"]:
+            # every updated case: the head commit is the target commit, so no merge commit was made
+            target_commit = git(repos.clone, "rev-parse", "origin/master")
+            assert (
+                git(repos.clone, "rev-parse", "HEAD") == answer["to"] == target_commit
+            )
+            assert (
+                git(repos.clone, "rev-parse", "--abbrev-ref", "HEAD") == "Coordinator"
+            )
         return answer
 
     def lock_files() -> list[Path]:
@@ -512,7 +521,7 @@ def test_update_checks_the_branch_again_once_the_locks_are_held(
     repos, setup, monkeypatch
 ):
     repos.advance({"c.txt": "new\n"})
-    before = git(repos.clone, "rev-parse", "HEAD")
+    before = snapshot(repos.clone)
     real = branch.locked
 
     @contextlib.contextmanager
@@ -529,7 +538,11 @@ def test_update_checks_the_branch_again_once_the_locks_are_held(
         "wrong-branch",
     )
     assert answer["branch"] == "other"
-    assert git(repos.clone, "rev-parse", "other") == before
+    # head commit and file bytes unchanged; the checkout is on the branch the wrapper switched to
+    after = snapshot(repos.clone)
+    assert (after[0], after[1], after[2]) == (before[0], "other", before[2])
+    assert git(repos.clone, "rev-parse", "other") == before[0]
+    assert git(repos.clone, "rev-parse", "Coordinator") == before[0]
     assert not [args for args in setup.calls if args[0] == "merge"]
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T4.AC3 at=tests/cli/test_coordinator_standing_branch.py:495 anchor="the updated cases assert that the head commit equals the target commit" chk=y,n,n,n family=missing-case-assertions fix=in the fixture's update helper assert, whenever answer["reason"] == "updated", that the clone's HEAD equals answer["to"] and equals `git rev-parse origin/master` covers="the updated cases assert that the head commit equals the target commit" first=A1 origin=new: five tests whose answer reports updated true never compare the head commit with the target commit (lines 495, 536, 557, 613, 641); only 359, 374, 569 and 603 do.
F1.2 sev=blocking trigger=B1 ac=T4.AC2 at=tests/cli/test_coordinator_standing_branch.py:511 anchor="every refused or skipped case asserts the unchanged head commit, branch name and file bytes" chk=y,n,n,n family=missing-case-assertions fix=in that test read a.txt bytes and `git rev-parse --abbrev-ref HEAD` after the call and assert the bytes are unchanged and the branch is still "other" covers="every refused or skipped case asserts the unchanged head commit, branch name and file bytes" first=A1 origin=new: the case where the branch is switched while the locks are held asserts the other branch's head commit and that no merge ran, but no file bytes and not the checkout's real branch name (only the answer's branch field).
Saved-probe re-check hit locations (may be empty): tests/cli/test_coordinator_standing_branch.py:371 tests/cli/test_coordinator_standing_branch.py:386 tests/cli/test_coordinator_standing_branch.py:395 tests/cli/test_coordinator_standing_branch.py:456 tests/cli/test_coordinator_standing_branch.py:487 tests/cli/test_coordinator_standing_branch.py:499 tests/cli/test_coordinator_standing_branch.py:507 tests/cli/test_coordinator_standing_branch.py:515 tests/cli/test_coordinator_standing_branch.py:534 tests/cli/test_coordinator_standing_branch.py:566 tests/cli/test_coordinator_standing_branch.py:578 tests/cli/test_coordinator_standing_branch.py:585 tests/cli/test_coordinator_standing_branch.py:594 tests/cli/test_coordinator_standing_branch.py:603 tests/cli/test_coordinator_standing_branch.py:621 tests/cli/test_coordinator_standing_branch.py:629 tests/cli/test_coordinator_standing_branch.py:648 tests/cli/test_coordinator_standing_branch.py:656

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
