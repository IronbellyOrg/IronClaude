cbb151e9879d4c2c989fe648a13e6252a830e580
Review one task for spec compliance.

Task brief: ## Task 3: Add AuditLog.read_history and its budget constant

Depends on: Task 1

Change `src/superclaude/cli/issue_watch/audit.py`: add a constant for the history budget next to `STATUS_TAIL_BYTES` that covers all five files of the rotation set (`_ROTATIONS` is 4, so `audit.jsonl` plus `.1` to `.4`, each about `ROTATE_BYTES`, line 131) with a margin for the last append before a rotation, and add `AuditLog.read_history(*, budget_bytes=<that constant>) -> AuditTail` that runs the chain walk of Task 1 over `audit.jsonl`, `.1`, `.2`, `.3`, `.4` in that order and returns the lines oldest first (the order `slo_numbers` expects, per its docstring at cycle.py line 2344). The same rules as `read_tail` apply: plain `open(..., "rb")`, sizes from `fstat`, never `O_CREAT`, no lock, no write, `OSError` becomes `read_error`, a damaged line is counted in `skipped`, and an older file is joined only when every newer file was read from its start (no gap is bridged). The docstring of `read_tail` (line 266, "Files `.2` to `.4` are never opened") stays true for `read_tail` and points to `read_history`.

Acceptance criteria (ids added):
T3.AC1: `read_history` on a state directory holding five files returns the lines of all five, oldest first, with `files_read` listing `audit.jsonl.4` to `audit.jsonl` in that order and `exhausted` false.
T3.AC2: With a `budget_bytes` smaller than the set, the newest lines are returned, `exhausted` is true, and no gap is bridged (an older file is not read when a newer one was cut).
T3.AC3: Missing files in the middle of the set (for example no `.3`) do not raise; a missing current file is not an error.
T3.AC4: `read_history` creates, renames and touches no file (same check as `test_read_changes_nothing_and_creates_nothing` in `tests/issue_watch/test_audit_reader.py`).
T3.AC5: The history constant is documented in the comment beside it with the reason for its size.
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: cbb151e9879d4c2c989fe648a13e6252a830e580
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/audit.py b/src/superclaude/cli/issue_watch/audit.py
index 4b707932e..26d98162f 100644
--- a/src/superclaude/cli/issue_watch/audit.py
+++ b/src/superclaude/cli/issue_watch/audit.py
@@ -140,6 +140,13 @@ _ROTATIONS = 4
 # and a larger budget is safe (design section 10.3, constraint DC-1).
 STATUS_TAIL_BYTES = 256 * 1024
 
+# Read budget of ``AuditLog.read_history`` for the SLO report: enough for the whole
+# rotation set, ``audit.jsonl`` plus ``.1`` to ``.4`` (``_ROTATIONS + 1`` files, each
+# rotated at ``ROTATE_BYTES``), plus 1 MiB because a file ends a few lines past
+# ``ROTATE_BYTES`` (rotation runs once per cycle, under the lock). About 26 MiB, read
+# once per report by an operator, never by the poller.
+HISTORY_TAIL_BYTES = (_ROTATIONS + 1) * ROTATE_BYTES + 1024 * 1024
+
 
 def _fsync_dir(path: Path) -> None:
     fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
@@ -267,12 +274,29 @@ class AuditLog:
         the open handle, never ``O_CREAT``, ``append`` or ``rotate_if_needed``.
         ``audit.jsonl.1`` is joined only when the current file was read from its
         start and budget remains, so a gap is never bridged. Files ``.2`` to ``.4``
-        are never opened. ``OSError`` becomes ``read_error``; a damaged line is
-        counted in ``skipped``.
+        are never opened here (``read_history`` reads them). ``OSError`` becomes
+        ``read_error``; a damaged line is counted in ``skipped``.
         """
         paths = [self.path, self.path.with_name(self.path.name + ".1")]
         return self._read_chain(paths, budget_bytes)
 
+    def read_history(self, *, budget_bytes: int = HISTORY_TAIL_BYTES) -> AuditTail:
+        """Read the newest audit lines of the whole rotation set, oldest first.
+
+        Same rules as ``read_tail`` (read-only, lock-free, plain ``open(..., "rb")``,
+        sizes from ``fstat``, never ``O_CREAT``, ``OSError`` becomes ``read_error``,
+        a damaged line is counted in ``skipped``), but over ``audit.jsonl`` and
+        ``.1`` to ``.4`` with ``HISTORY_TAIL_BYTES`` by default. An older file is
+        joined only when every newer file was read from its start, so a gap is never
+        bridged; a missing file in the set is passed over; the handle-identity guard
+        of ``_read_chain`` keeps a rotation during the read from counting a line twice.
+        """
+        paths = [self.path] + [
+            self.path.with_name(f"{self.path.name}.{n}")
+            for n in range(1, _ROTATIONS + 1)
+        ]
+        return self._read_chain(paths, budget_bytes)
+
     def _read_chain(self, paths: Sequence[Path], budget_bytes: int) -> AuditTail:
         """Read the newest lines of ``paths`` (newest file first) within the budget.
 


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b: read_history and HISTORY_TAIL_BYTES are new symbols with no dependents yet (Tasks 4 and 5 add the tests and the caller cycle.slo_report). The one edited existing symbol is the docstring of AuditLog.read_tail (src/superclaude/cli/issue_watch/audit.py); its callers cycle.py:2029, :2049, :2075 and tests/issue_watch/test_audit_reader.py are not affected (no code change). Tests for read_history are Task 4's work, not this task's.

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
