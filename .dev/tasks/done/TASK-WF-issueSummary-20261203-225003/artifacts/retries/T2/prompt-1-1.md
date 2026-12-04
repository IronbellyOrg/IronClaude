77bdad1af7005abf45f67fa2f0414fe9d671801a
Review one task for spec compliance.

Task brief: ## Task 2: Test the guard in test_audit_reader.py

Depends on: Task 1

Add tests to `tests/issue_watch/test_audit_reader.py` using its helpers (`_cycle`, `_raw`, `_ids`, `AuditLog`). Simulate the rotation by wrapping `builtins.open` the way the existing tests in that file do (`test_older_file_is_read_while_budget_remains`, `test_budget_is_counted_across_both_handles`): after the current file is opened, rename `audit.jsonl` to `audit.jsonl.1` and create a new `audit.jsonl`, so that opening `audit.jsonl.1` returns the handle's own inode. Expected line ids are worked out by hand from the bytes, never from the reader, as the module docstring of the file requires.

Acceptance criteria (ids added):
T2.AC1: A test shows the duplicate case: with the rename injected between the two opens, each line id appears exactly once in `tail.lines` and in the right order.
T2.AC2: A test shows the no-race case is unchanged: with no rename, the same fixture returns the same lines as before the guard.
T2.AC3: A test shows that after the injected rotation the walk goes on to the next name (`audit.jsonl.2`, which then holds the older content) when the chain function is given the longer name list of Task 3.
T2.AC4: `uv run pytest tests/issue_watch/test_audit_reader.py -v` passes.
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: 77bdad1af7005abf45f67fa2f0414fe9d671801a
Diff against the start snapshot: diff --git a/tests/issue_watch/test_audit_reader.py b/tests/issue_watch/test_audit_reader.py
index 6f4c00fb2..a4901a184 100644
--- a/tests/issue_watch/test_audit_reader.py
+++ b/tests/issue_watch/test_audit_reader.py
@@ -11,6 +11,7 @@ from __future__ import annotations
 
 import builtins
 import json
+import os
 import random
 from pathlib import Path
 
@@ -423,6 +424,82 @@ def test_a_cut_stream_never_raises_and_returns_the_last_complete_lines(tmp_path)
         assert tail.read_error is None
 
 
+def _rotate_after_current_opens(
+    monkeypatch: pytest.MonkeyPatch, state_dir: Path
+) -> None:
+    """Rotate the files right after ``audit.jsonl`` is opened, as the writer does.
+
+    ``.1`` moves to ``.2``, the open file moves to ``.1`` and a new ``audit.jsonl``
+    appears. The reader's open handle now answers to the name ``audit.jsonl.1``.
+    """
+    real_open = builtins.open
+    done = {"rotated": False}
+
+    def fake(path, mode="r", *args, **kwargs):
+        handle = real_open(path, mode, *args, **kwargs)
+        if Path(path).name == "audit.jsonl" and not done["rotated"]:
+            done["rotated"] = True
+            base = state_dir / "audit.jsonl"
+            if (state_dir / "audit.jsonl.1").exists():
+                os.replace(state_dir / "audit.jsonl.1", state_dir / "audit.jsonl.2")
+            os.replace(base, state_dir / "audit.jsonl.1")
+            base.write_bytes(_raw(_cycle(9)))  # appended after the reader opened
+        return handle
+
+    monkeypatch.setattr(audit, "open", fake, raising=False)
+
+
+def test_a_rotation_between_the_two_opens_counts_each_line_once(tmp_path, monkeypatch):
+    """DC-1: the file opened as ``audit.jsonl`` answers to ``audit.jsonl.1`` next."""
+    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(0)))
+    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2)))
+    _rotate_after_current_opens(monkeypatch, tmp_path)
+
+    tail = AuditLog(tmp_path).read_tail()
+
+    # Lines 1 and 2 once each. Without the guard the same inode is read twice
+    # and the ids come back as [1, 2, 1, 2]. The old ``.1`` (line 0) moved to
+    # ``.2``, which ``read_tail`` never opens, and the new file (line 9) was
+    # appended after the reader had opened the old one.
+    assert _ids(tail) == [_id(1), _id(2)]
+    assert tail.files_read == ("audit.jsonl",)
+    assert tail.skipped == 0
+    assert tail.read_error is None
+
+
+def test_no_rotation_gives_the_same_lines_as_before_the_guard(tmp_path, monkeypatch):
+    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(0)))
+    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2)))
+    opened = _wrap_open(monkeypatch)
+
+    tail = AuditLog(tmp_path).read_tail()
+
+    assert _ids(tail) == [_id(0), _id(1), _id(2)]
+    assert tail.files_read == ("audit.jsonl.1", "audit.jsonl")
+    assert tail.exhausted is False
+    assert set(opened) == {"audit.jsonl", "audit.jsonl.1"}
+
+
+def test_the_walk_goes_on_to_the_next_name_after_a_duplicate_is_skipped(
+    tmp_path, monkeypatch
+):
+    (tmp_path / "audit.jsonl.1").write_bytes(_raw(_cycle(0)))
+    (tmp_path / "audit.jsonl").write_bytes(_raw(_cycle(1)) + _raw(_cycle(2)))
+    _rotate_after_current_opens(monkeypatch, tmp_path)
+    log = AuditLog(tmp_path)
+    names = [log.path, tmp_path / "audit.jsonl.1", tmp_path / "audit.jsonl.2"]
+
+    tail = log._read_chain(names, 1024 * 1024)
+
+    # ``audit.jsonl.1`` is the open inode (skipped); the old ``.1`` (line 0) now
+    # sits under ``audit.jsonl.2`` and is read after it, oldest first.
+    assert _ids(tail) == [_id(0), _id(1), _id(2)]
+    assert tail.files_read == ("audit.jsonl.2", "audit.jsonl")
+    assert tail.exhausted is False
+    assert tail.skipped == 0
+    assert tail.read_error is None
+
+
 def test_audit_tail_has_exactly_the_designed_fields():
     assert audit.AuditTail.__dataclass_fields__.keys() == {
         "lines",


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task adds test functions and a helper only; no symbol of production code changed, so there are no dependents to list. The tests call the private AuditLog._read_chain (src/superclaude/cli/issue_watch/audit.py:276) that Task 1 added, with a three-name list.
Mutation check run by the orchestrator: with `if identity in seen:` replaced by `if False:` in audit.py, test_a_rotation_between_the_two_opens_counts_each_line_once and test_the_walk_goes_on_to_the_next_name_after_a_duplicate_is_skipped fail; the file was restored afterwards.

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
