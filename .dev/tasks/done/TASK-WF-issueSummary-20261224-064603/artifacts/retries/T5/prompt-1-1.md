94704636c78fcf0966995d4046c1135ffc3b68e5
Review one task for spec compliance.

Task brief: ## Task 5: Keep the summary file's permissions when the list is added

Depends on: Task 4

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py`, `_atomic_write` (called only by `cmd_append`) writes through a `mkstemp` file, which is owner-only, and moves it over the summary. Copy the target's permission bits to the temporary file with `shutil.copymode` before `os.replace`. Add a test to `tests/skills/test_issue_allowed_files.py`. Source: "Adding the list to an issue summary sets that file's permissions to owner-only".

Acceptance criteria:
- After `append`, a summary that had mode `0o644` or `0o640` still has that mode; the test fails without the change.
- A refused or failed `append` still writes nothing and leaves no temporary file.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py:249

AC ids:
T5.AC1: After `append`, a summary that had mode `0o644` or `0o640` still has that mode; the test fails without the change.
T5.AC2: A refused or failed `append` still writes nothing and leaves no temporary file.
T5.AC3: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py:249
Global constraints: - Change code, text and tests only. Run no model eval, no `eval_allowed_files.py run` without `--dry-run`, and no other paid model call.
- The study folder `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/` is read only: do not edit, re-lock or re-score anything in it. Its lock check failing after this change is expected.
- The three leftovers are in scope. Coordinator direction of 2026-12-24, word for word: "The three leftovers of issue 1616 are part of this work: do them without asking again. For the time limit of the list builder use 20 minutes (it took about 9 per issue in the test); on a timeout the claim goes on without the list and says so. The finished study of 1616 stays locked and unedited."
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`. Never edit or stage `.claude/`, never run `superclaude install` and never copy files into `~/.claude`.
- Do not change `src/superclaude/agents/issue-allowed-files.md` (its body is pinned by a hash) or `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md`.
Start sha: 94704636c78fcf0966995d4046c1135ffc3b68e5
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py
index 98b532486..5d47f9b0e 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py
@@ -30,6 +30,7 @@ from __future__ import annotations
 import argparse
 import os
 import re
+import shutil
 import sys
 import tempfile
 from dataclasses import dataclass
@@ -205,6 +206,7 @@ def _atomic_write(path: Path, text: str) -> None:
     try:
         with os.fdopen(handle, "w", encoding="utf-8", newline="") as stream:
             stream.write(text)
+        shutil.copymode(path, temp)  # mkstemp made it owner-only
         os.replace(temp, path)
     except BaseException:
         Path(temp).unlink(missing_ok=True)
diff --git a/tests/skills/test_issue_allowed_files.py b/tests/skills/test_issue_allowed_files.py
index b211b82c2..bbb8d4e88 100644
--- a/tests/skills/test_issue_allowed_files.py
+++ b/tests/skills/test_issue_allowed_files.py
@@ -226,6 +226,33 @@ def test_append_replaces_an_existing_block_in_place(tmp_path):
     assert text.endswith(iaf.END + "\n\n## Tail\nkept text\n")
 
 
+@pytest.mark.parametrize("mode", [0o644, 0o640])
+def test_append_keeps_the_permissions_of_the_summary(tmp_path, mode):
+    target = tmp_path / "issue-summary.md"
+    target.write_text(SUMMARY)
+    target.chmod(mode)
+    source = tmp_path / "list.md"
+    source.write_text(table())
+    result = run("append", "--list", source, "--to", target)
+    assert result.returncode == 0
+    assert target.stat().st_mode & 0o777 == mode
+    assert sorted(p.name for p in tmp_path.iterdir()) == ["issue-summary.md", "list.md"]
+
+
+def test_a_failed_write_leaves_the_summary_and_no_temporary_file(tmp_path, monkeypatch):
+    target = tmp_path / "issue-summary.md"
+    target.write_text(SUMMARY)
+
+    def fail(source, destination):
+        raise OSError("no permission bits")
+
+    monkeypatch.setattr(iaf.shutil, "copymode", fail)
+    with pytest.raises(OSError, match="no permission bits"):
+        iaf._atomic_write(target, "new text")
+    assert target.read_text() == SUMMARY
+    assert [p.name for p in tmp_path.iterdir()] == ["issue-summary.md"]
+
+
 def test_append_adds_the_newline_a_summary_without_one_lacks(tmp_path):
     target, _, result = _append(tmp_path, "no trailing newline")
     assert result.returncode == 0

Codegraph context
index_state: stale
checked_at: 2026-12-24T19:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1694
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1694
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no dependent outside the touched files needs a change.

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
