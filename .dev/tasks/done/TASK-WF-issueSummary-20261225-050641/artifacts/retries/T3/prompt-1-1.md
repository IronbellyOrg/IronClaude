0bb4140220a4200434fcdfd9d502da086a4bcee2
Review one task for spec compliance.

Task brief: 
## Task 3: Add a test that an append succeeds while the marker's folder sync fails

Depends on: Task 2

Covers: REQ-1641002

In `tests/asks/test_decision_store.py`, after `test_a_marker_that_cannot_be_written_never_fails_the_append`, add the test `test_a_marker_folder_sync_failure_never_fails_the_append_and_the_next_append_retries`. Inside a `monkeypatch.context()`, replace `ds._fsync_dir` with a stand-in that raises `OSError` for a folder at or below the state home of the fixture in `tests/asks/conftest.py` (`tmp_path / "state-home"`) and for the parent of that state home, and calls the real function for every other folder, so the sync of the ledger's own folder really runs. Append one event to a new Coordinator ledger with `append(ledger, marker_event(0), by="engine:asks")`. Outside the context, record folder syncs with a stand-in that also calls the real function, and append a second event.

Acceptance criteria:
- The first append still succeeds when the sync fails: its status is `appended`, `result.ok` is true, `read_source(ledger).events` holds one event, and `was_created(ledger)` is true.
- The second append has status `appended`, and the recorded folders include the marker folder `created_marker(ledger).parent` and the parent of the state home, which shows the retry ran through the append path.
- A third append records no folder under the state home.
- The stand-in fails only marker-side folders, so the test does not hide a failure to save the ledger itself; `_append_locked` is unchanged in `git diff`.
- `uv run pytest tests/asks/test_decision_store.py -q` passes; its output is saved as `./artifacts/t3-store.log`.

AC ids: T3.AC1 = bullet 1; T3.AC2 = bullet 2; T3.AC3 = bullet 3; T3.AC4 = bullet 4; T3.AC5 = bullet 5
Global constraints: 
- Only two delivery files change: `src/superclaude/cli/asks/decision_store.py` and `tests/asks/test_decision_store.py`. No other file under `src/superclaude/cli/asks/` is edited: issue 1685 (pull request 1761, open), issue 1758 and issue 1646 change that folder at the same time. None of the three was merged into `origin/integration` (commit 46dd933c7) when this plan was made on 2026-12-25.
- The shared atomic writer `write_atomic` in `src/superclaude/cli/engine/state.py` is not changed.
- The marker file keeps its path, its three keys (`v`, `ledger`, `created_at`) and its bytes: a call on an existing marker never rewrites it.
- The body of `_append_locked` is not changed: marker errors stay suppressed there, and the sync of the ledger's own file and folder still raises.
- A call of `mark_created` on a marker whose syncs all succeeded does no folder sync and writes nothing (no added cost on every append).
- The fault is confirmed by reading the code only; no crash experiment is part of this plan.
- `.dev/tasks/` is always staged.
Start sha: 0bb4140220a4200434fcdfd9d502da086a4bcee2
Diff against the start snapshot: 
diff --git a/tests/asks/test_decision_store.py b/tests/asks/test_decision_store.py
index ac026ef16..b52902870 100644
--- a/tests/asks/test_decision_store.py
+++ b/tests/asks/test_decision_store.py
@@ -1530,6 +1530,39 @@ def test_a_marker_that_cannot_be_written_never_fails_the_append(tmp_path, monkey
     assert was_created(ledger)  # the next append writes the marker
 
 
+def test_a_marker_folder_sync_failure_never_fails_the_append_and_the_next_append_retries(
+    tmp_path, monkeypatch
+):
+    ledger = coordinator_ledger(tmp_path)
+    state_home = tmp_path / "state-home"  # the state home of tests/asks/conftest.py
+    fsync_dir = ds._fsync_dir
+    synced = []
+
+    def marker_side_fails(folder):
+        # only the marker's folders fail: the ledger's own folder is really synced
+        if folder == tmp_path or state_home in (folder, *folder.parents):
+            raise OSError(5, "folder sync failed")
+        fsync_dir(folder)
+
+    def record(folder):
+        synced.append(folder)
+        fsync_dir(folder)
+
+    with monkeypatch.context() as patched:
+        patched.setattr(ds, "_fsync_dir", marker_side_fails)
+        result = append(ledger, marker_event(0), by="engine:asks")
+        assert result.status == "appended" and result.ok
+        assert len(read_source(ledger).events) == 1
+        assert was_created(ledger)
+    monkeypatch.setattr(ds, "_fsync_dir", record)
+    assert append(ledger, marker_event(1), by="engine:asks").status == "appended"
+    # the retry ran through the append path, up to the parent of the state home
+    assert {created_marker(ledger).parent, tmp_path} <= set(synced)
+    synced.clear()
+    assert append(ledger, marker_event(2), by="engine:asks").status == "appended"
+    assert not [f for f in synced if state_home in (f, *f.parents)]
+
+
 # --- ``asks create-ledger`` (issue 1558) ---------------------------------------------------------
 
 

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-050641/artifacts/t3-store.log (full contents):
........................................................................ [ 51%]
....................................................................     [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1641/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1641/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1641
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
140 passed, 1 warning in 1.98s
rc=0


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
