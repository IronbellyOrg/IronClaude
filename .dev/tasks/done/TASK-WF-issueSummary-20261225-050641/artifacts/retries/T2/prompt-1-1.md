83346764800a0adc252f028cc481486bc06b535b
Review one task for spec compliance.

Task brief: 
## Task 2: Make mark_created keep and retry the folder syncs it owes

Depends on: Task 1

Covers: REQ-1641001

Change `mark_created` in `src/superclaude/cli/asks/decision_store.py` (lines 300-321) and nothing else in the source tree. The first call's list of folders to sync is kept in a small note file beside the marker, `created_marker(ledger, state_home).with_suffix(".unsynced")`, a JSON object `{"folders": [<path>, ...]}` written with `write_atomic` under `private_umask()` before the marker is written. The order becomes: return at once when the marker exists and no note exists; otherwise take the folder list from the note (F1), or compute it as today when there is no note (the marker folder plus the parent of every folder about to be made); write the note when none exists; write the marker only when it is absent; call `_fsync_dir` on every listed folder; remove the note last. A note that does not parse, or does not hold a non-empty list of strings each naming the marker folder or an ancestor of it, is bad content: the call then syncs the marker folder and every ancestor of it (F4). An `OSError` from reading an existing note, other than a missing file, is raised after the marker is written when it is absent, and the note stays for the next call (F1). Update the docstring of `mark_created` to say that a call repeats folder syncs an earlier call owed, and add one `shortcut:` comment that names the known limit: when writing the note itself fails after `write_atomic` made the folders, the list of made folders is lost and the next call syncs only the marker folder.

Dependents that must keep working, unchanged: `_append_locked` in the same file (call at line 346, under `contextlib.suppress(OSError)`), `_create_ledger` in `src/superclaude/cli/asks/decision_commands.py` (call at line 1309, where an `OSError` becomes the stop `io_error`), and `was_created` (reads only the marker path, never the note).

Acceptance criteria:
- `test_a_failed_folder_sync_is_retried_by_the_next_mark` from Task 1 passes: the next call does the missing syncs for the marker folder and every parent folder the first call had to make.
- After a call whose syncs all succeed, no `.unsynced` file is left in the marker folder, and the test of Task 1 asserts that after its second call.
- A new test after the one of Task 1, `test_an_unreadable_note_is_kept_until_a_later_mark_syncs_every_folder`, passes: after a first call whose folder sync fails, a call whose note read raises `OSError` raises it and leaves the note in place, and a later call syncs every owed folder and removes the note (F1).
- A new test after that one, `test_a_junk_note_never_fails_the_append`, passes: with junk bytes in the note file, an append to a new Coordinator ledger has status `appended` (F2).
- The existing marker tests in `tests/asks/test_decision_store.py` pass without an edit to their assertions: `test_a_marker_syncs_its_folder_and_the_folders_above_it_after_the_rename` (sync order after the rename, and no sync on a second call after a clean first call), `test_a_marker_in_an_existing_state_home_syncs_only_what_it_made`, `test_a_marker_is_private_and_a_second_mark_leaves_it_unchanged`, `test_a_marker_that_cannot_be_written_never_fails_the_append` and `test_every_writer_marks_a_coordinator_ledger_and_not_a_worker_ledger`.
- `git diff --stat` shows no source file other than `src/superclaude/cli/asks/decision_store.py`, and the diff of that file touches only `mark_created`.
- `uv run pytest tests/asks/test_decision_store.py tests/asks/test_decision_view.py -q` passes; its output is saved as `./artifacts/t2-store-view.log`.

AC ids: T2.AC1 = bullet 1; T2.AC2 = bullet 2; T2.AC3 = bullet 3; T2.AC4 = bullet 4; T2.AC5 = bullet 5; T2.AC6 = bullet 6; T2.AC7 = bullet 7
Global constraints: 
- Only two delivery files change: `src/superclaude/cli/asks/decision_store.py` and `tests/asks/test_decision_store.py`. No other file under `src/superclaude/cli/asks/` is edited: issue 1685 (pull request 1761, open), issue 1758 and issue 1646 change that folder at the same time. None of the three was merged into `origin/integration` (commit 46dd933c7) when this plan was made on 2026-12-25.
- The shared atomic writer `write_atomic` in `src/superclaude/cli/engine/state.py` is not changed.
- The marker file keeps its path, its three keys (`v`, `ledger`, `created_at`) and its bytes: a call on an existing marker never rewrites it.
- The body of `_append_locked` is not changed: marker errors stay suppressed there, and the sync of the ledger's own file and folder still raises.
- A call of `mark_created` on a marker whose syncs all succeeded does no folder sync and writes nothing (no added cost on every append).
- The fault is confirmed by reading the code only; no crash experiment is part of this plan.
- `.dev/tasks/` is always staged.
Start sha: 83346764800a0adc252f028cc481486bc06b535b
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/asks/decision_store.py b/src/superclaude/cli/asks/decision_store.py
index a3b439947..e46075058 100644
--- a/src/superclaude/cli/asks/decision_store.py
+++ b/src/superclaude/cli/asks/decision_store.py
@@ -298,27 +298,51 @@ def created_marker(ledger: Path, state_home: str | os.PathLike | None = None) ->
 
 
 def mark_created(ledger: Path, state_home: str | os.PathLike | None = None) -> None:
-    """Record that ``ledger`` was created; nothing when its marker exists. May raise ``OSError``."""
+    """Record that ``ledger`` was created. May raise ``OSError``.
+
+    Nothing when its marker exists and no earlier call left a folder sync owed. The folders a
+    call has to sync are listed in a note beside the marker (``.unsynced``) until every sync
+    succeeded, so a call after a failed folder sync repeats them all (issue 1641).
+    """
     marker = created_marker(ledger, state_home)
-    if os.path.lexists(marker):
+    note = marker.with_suffix(".unsynced")
+    noted = os.path.lexists(note)
+    if os.path.lexists(marker) and not noted:
         return
-    record = {
-        "v": 1,
-        "ledger": str(Path(ledger).resolve()),
-        "created_at": iso_utc(utc_now()),
-    }
-    made = []  # the folders write_atomic is about to make, deepest first
-    folder = marker.parent
-    while not folder.exists():
-        made.append(folder)
-        folder = folder.parent
+    # write_atomic syncs the file, not the rename or the folders it makes: the marker folder is
+    # owed a sync, and so is the parent of every folder about to be made (the last one is the
+    # first folder that already exists), so power loss cannot erase a marker whose ledger line
+    # is durable
+    owed = [marker.parent]
+    while not owed[-1].exists():
+        owed.append(owed[-1].parent)
     with private_umask():
-        write_atomic(marker, record)
-        # write_atomic syncs the file, not the rename or the folders it made: sync the marker
-        # folder, and the parent of every folder made (the last one is the first folder that
-        # already existed), so power loss cannot erase a marker whose ledger line is durable
-        for synced in dict.fromkeys([marker.parent, *(m.parent for m in made)]):
-            _fsync_dir(synced)
+        if not noted:
+            # shortcut: when this write fails after it made the folders, the list of made
+            # folders is lost and the next call syncs only the marker folder; upgrade when a
+            # marker lost that way is seen.
+            write_atomic(note, {"folders": [str(folder) for folder in owed]})
+        if not os.path.lexists(marker):
+            record = {
+                "v": 1,
+                "ledger": str(Path(ledger).resolve()),
+                "created_at": iso_utc(utc_now()),
+            }
+            write_atomic(marker, record)
+        if noted:
+            # an earlier call left this note: an OSError from reading it leaves it for the next
+            # call, and bad content means every folder above the marker may be owed
+            above = [marker.parent, *marker.parent.parents]
+            try:
+                listed = json.loads(note.read_bytes())["folders"]
+                owed = [Path(folder) for folder in listed]
+            except (FileNotFoundError, ValueError, RecursionError, TypeError, KeyError):
+                owed = []
+            if not owed or any(folder not in above for folder in owed):
+                owed = above
+        for folder in owed:
+            _fsync_dir(folder)
+        note.unlink(missing_ok=True)
 
 
 def was_created(ledger: Path, state_home: str | os.PathLike | None = None) -> bool:

diff --git a/tests/asks/test_decision_store.py b/tests/asks/test_decision_store.py
index ce76939a5..ac026ef16 100644
--- a/tests/asks/test_decision_store.py
+++ b/tests/asks/test_decision_store.py
@@ -1382,7 +1382,7 @@ def test_a_marker_in_an_existing_state_home_syncs_only_what_it_made(
 
 def test_a_failed_folder_sync_is_retried_by_the_next_mark(tmp_path, monkeypatch):
     ledger = coordinator_ledger(tmp_path)
-    home = tmp_path / "own-home"  # does not exist yet, so the first call makes three folders
+    home = tmp_path / "own-home"  # not there yet: the first call makes three folders
     marker = created_marker(ledger, home)
     synced = []
     calls = 0
@@ -1397,15 +1397,84 @@ def test_a_failed_folder_sync_is_retried_by_the_next_mark(tmp_path, monkeypatch)
     monkeypatch.setattr(ds, "_fsync_dir", fail_once)
     with pytest.raises(OSError):
         mark_created(ledger, home)
-    assert was_created(ledger, home)  # the marker is visible although nothing was synced
+    assert was_created(ledger, home)  # visible although nothing was synced
     first = marker.read_bytes()
-    mark_created(ledger, home)  # the next call owes every sync of the first one (issue 1641)
+    mark_created(ledger, home)  # owes every sync of the first call (issue 1641)
     assert synced == [marker.parent, marker.parent.parent, home, tmp_path]
     assert marker.read_bytes() == first
+    assert not list(marker.parent.glob("*.unsynced"))
     mark_created(ledger, home)
     assert len(synced) == 4  # nothing is owed any more
 
 
+def test_an_unreadable_note_is_kept_until_a_later_mark_syncs_every_folder(
+    tmp_path, monkeypatch
+):
+    ledger = coordinator_ledger(tmp_path)
+    home = tmp_path / "own-home"
+    marker = created_marker(ledger, home)
+    note = marker.with_suffix(".unsynced")
+    synced = []
+
+    def refuse(folder):
+        raise OSError(5, "folder sync failed")
+
+    monkeypatch.setattr(ds, "_fsync_dir", refuse)
+    with pytest.raises(OSError):
+        mark_created(ledger, home)
+    assert note.exists()
+    monkeypatch.setattr(ds, "_fsync_dir", synced.append)
+    read_bytes = Path.read_bytes
+
+    def unreadable(path):
+        if path == note:
+            raise PermissionError(13, "permission denied")
+        return read_bytes(path)
+
+    marker.unlink()
+    with monkeypatch.context() as patched:
+        patched.setattr(Path, "read_bytes", unreadable)
+        with pytest.raises(PermissionError):
+            mark_created(ledger, home)
+    assert was_created(ledger, home)  # an absent marker is written before the error
+    assert note.exists() and synced == []
+    mark_created(ledger, home)
+    assert synced == [marker.parent, marker.parent.parent, home, tmp_path]
+    assert not note.exists()
+
+
+@pytest.mark.parametrize(
+    "junk",
+    [
+        b"\xff not json",
+        b"[" * 100_000,
+        b"[]",
+        b'{"folders": []}',
+        b'{"folders": [7]}',
+        b'{"folders": ["/somewhere/else"]}',
+    ],
+    ids=["bytes", "deep", "list", "empty", "number", "outside"],
+)
+def test_a_junk_note_never_fails_the_append(tmp_path, monkeypatch, junk):
+    ledger = coordinator_ledger(tmp_path)
+    marker = created_marker(ledger)
+    note = marker.with_suffix(".unsynced")
+    note.parent.mkdir(parents=True)
+    note.write_bytes(junk)
+    synced = []
+    fsync_dir = ds._fsync_dir
+
+    def record(folder):
+        synced.append(folder)
+        fsync_dir(folder)
+
+    monkeypatch.setattr(ds, "_fsync_dir", record)
+    assert append(ledger, marker_event(0), by="engine:asks").status == "appended"
+    assert was_created(ledger) and not note.exists()
+    # junk says nothing about what is owed, so every folder above the marker is synced
+    assert {marker.parent, tmp_path, Path(tmp_path.anchor)} <= set(synced)
+
+
 def test_an_unreadable_marker_still_counts_as_created(tmp_path):
     ledger = coordinator_ledger(tmp_path)
     home = tmp_path / "own-home"

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-050641/artifacts/t2-store-view.log (full contents):
........................................................................ [ 31%]
........................................................................ [ 63%]
........................................................................ [ 95%]
...........                                                              [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1641/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1641/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1641
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
227 passed, 1 warning in 40.71s
rc=0


Codegraph context
index_state: fresh
checked_at: 2026-12-25T05:15:50Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1641
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1641
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of mark_created not in the diff (confirmed by Grep and Read of each call site):
- src/superclaude/cli/asks/decision_store.py:_append_locked calls mark_created(source) under contextlib.suppress(OSError); unchanged.
- src/superclaude/cli/asks/decision_commands.py:1309 (_create_ledger) calls decision_store.mark_created(source); an OSError becomes the stop io_error; unchanged.
- was_created in decision_store.py reads only the marker path; unchanged.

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
