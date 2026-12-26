e67fb5ae41ebff255527863fdb161c2afdf93308
Review one task for spec compliance.

Task brief: 
## Task 1: Add a failing test for the retry of a failed folder sync

Covers: REQ-1641001

In `tests/asks/test_decision_store.py`, after `test_a_marker_in_an_existing_state_home_syncs_only_what_it_made`, add the test `test_a_failed_folder_sync_is_retried_by_the_next_mark`. It uses a state home that does not exist yet (`tmp_path / "own-home"`), replaces `ds._fsync_dir` with a stand-in that raises `OSError` on its first call and records the folder on every later call, and calls `mark_created(ledger, home)` three times. Change no source file in this task.

Acceptance criteria:
- The first call raises `OSError` and `was_created(ledger, home)` is true afterwards (the marker is visible although its folders were not synced).
- The second call returns and the recorded folders equal `[marker.parent, marker.parent.parent, home, tmp_path]`: the marker folder and the parent of every folder the first call made, not only the marker folder. The marker bytes are the same before and after the second call.
- The third call records no further folder.
- Run on the unchanged `mark_created` in `src/superclaude/cli/asks/decision_store.py`, the test fails at the second-call assertion (first folder sync fails, the next call does no sync); the failing output of `uv run pytest tests/asks/test_decision_store.py -k failed_folder_sync -q` is saved as `./artifacts/t1-red.log`.

AC ids: T1.AC1 = bullet 1; T1.AC2 = bullet 2; T1.AC3 = bullet 3; T1.AC4 = bullet 4
Global constraints: 
- Only two delivery files change: `src/superclaude/cli/asks/decision_store.py` and `tests/asks/test_decision_store.py`. No other file under `src/superclaude/cli/asks/` is edited: issue 1685 (pull request 1761, open), issue 1758 and issue 1646 change that folder at the same time. None of the three was merged into `origin/integration` (commit 46dd933c7) when this plan was made on 2026-12-25.
- The shared atomic writer `write_atomic` in `src/superclaude/cli/engine/state.py` is not changed.
- The marker file keeps its path, its three keys (`v`, `ledger`, `created_at`) and its bytes: a call on an existing marker never rewrites it.
- The body of `_append_locked` is not changed: marker errors stay suppressed there, and the sync of the ledger's own file and folder still raises.
- A call of `mark_created` on a marker whose syncs all succeeded does no folder sync and writes nothing (no added cost on every append).
- The fault is confirmed by reading the code only; no crash experiment is part of this plan.
- `.dev/tasks/` is always staged.
Start sha: e67fb5ae41ebff255527863fdb161c2afdf93308
Diff against the start snapshot: 
diff --git a/tests/asks/test_decision_store.py b/tests/asks/test_decision_store.py
index 2fd0f59d2..ce76939a5 100644
--- a/tests/asks/test_decision_store.py
+++ b/tests/asks/test_decision_store.py
@@ -1380,6 +1380,32 @@ def test_a_marker_in_an_existing_state_home_syncs_only_what_it_made(
     assert synced == [created_marker(other, home).parent]
 
 
+def test_a_failed_folder_sync_is_retried_by_the_next_mark(tmp_path, monkeypatch):
+    ledger = coordinator_ledger(tmp_path)
+    home = tmp_path / "own-home"  # does not exist yet, so the first call makes three folders
+    marker = created_marker(ledger, home)
+    synced = []
+    calls = 0
+
+    def fail_once(folder):
+        nonlocal calls
+        calls += 1
+        if calls == 1:
+            raise OSError(5, "folder sync failed")
+        synced.append(folder)
+
+    monkeypatch.setattr(ds, "_fsync_dir", fail_once)
+    with pytest.raises(OSError):
+        mark_created(ledger, home)
+    assert was_created(ledger, home)  # the marker is visible although nothing was synced
+    first = marker.read_bytes()
+    mark_created(ledger, home)  # the next call owes every sync of the first one (issue 1641)
+    assert synced == [marker.parent, marker.parent.parent, home, tmp_path]
+    assert marker.read_bytes() == first
+    mark_created(ledger, home)
+    assert len(synced) == 4  # nothing is owed any more
+
+
 def test_an_unreadable_marker_still_counts_as_created(tmp_path):
     ledger = coordinator_ledger(tmp_path)
     home = tmp_path / "own-home"

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-050641/artifacts/t1-red.log (full contents):
F                                                                        [100%]
=================================== FAILURES ===================================
____________ test_a_failed_folder_sync_is_retried_by_the_next_mark _____________
tests/asks/test_decision_store.py:1403: in test_a_failed_folder_sync_is_retried_by_the_next_mark
    assert synced == [marker.parent, marker.parent.parent, home, tmp_path]
E   AssertionError: assert [] == [PosixPath('/..._sync_is_r0')]
E     
E     Right contains 4 more items, first extra item: PosixPath('/tmp/pytest-of-coder/pytest-621/test_a_failed_folder_sync_is_r0/own-home/superclaude/decisions-created')
E     Use -v to get more diff
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1641/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1641/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1641
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/asks/test_decision_store.py::test_a_failed_folder_sync_is_retried_by_the_next_mark
1 failed, 131 deselected, 1 warning in 0.84s
rc=1


Codegraph context
index_state: fresh
checked_at: 2026-12-25T05:15:50Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1641
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1641
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none (this task changed no definition, signature or behaviour of a source symbol; it adds one test).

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
