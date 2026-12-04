f540cff85e6f29f7e972dbebafd8dea293a8eaa6
Review one task for spec compliance.

Task brief: ## Task 1: Add the handle-identity guard to the shared reader in audit.py

Change `src/superclaude/cli/issue_watch/audit.py`. `AuditLog.read_tail` (line 260) opens `audit.jsonl`, then `audit.jsonl.1`, and its race argument holds only while the budget stays below `ROTATE_BYTES` (comment at lines 134 to 138; design `docs/designs/issue-watcher.md` section 10.3, constraint DC-1). Move the file-chain walk of `read_tail` into one private method that takes the ordered list of file names and the budget, so Task 3 can reuse it, and add the guard to that method: every file it opens is identified by `(st_dev, st_ino)` from `os.fstat` on the open handle, and a file whose identity equals that of a handle already open in this read is skipped (a rotation between the two `open` calls made the same inode answer to two names) and the walk continues with the next name, so the lines are never counted twice. Keep `_tail_raw_lines` and `_parse_tail_lines` as they are. Update the comment above `STATUS_TAIL_BYTES` so it no longer says the race argument depends on the budget staying below `ROTATE_BYTES`, and says the guard now makes a larger budget safe.

Acceptance criteria (ids added):
T1.AC1: `AuditLog.read_tail()` with no argument returns the same `AuditTail` as before for every case in `tests/issue_watch/test_audit_reader.py` (all existing tests in that file pass unchanged), and still opens only `audit.jsonl` and `audit.jsonl.1`.
T1.AC2: When the file opened as `audit.jsonl.1` has the same `(st_dev, st_ino)` as the already open current file, its lines appear once in `AuditTail.lines`, and `AuditTail.files_read` names it once.
T1.AC3: `audit.py` still imports nothing from the `issue_watch` package (the rule enforced by `tests/issue_watch/test_module_boundaries.py`).
T1.AC4: `cycle._streak_for` (cycle.py line 2019), `cycle._last_skip_reasons` (line 2041) and `cycle._roles_warning` (line 2064) keep calling `read_tail()` with no argument and need no edit.
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: f540cff85e6f29f7e972dbebafd8dea293a8eaa6
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/audit.py b/src/superclaude/cli/issue_watch/audit.py
index 55fd88be8..4b707932e 100644
--- a/src/superclaude/cli/issue_watch/audit.py
+++ b/src/superclaude/cli/issue_watch/audit.py
@@ -19,7 +19,7 @@ import os
 import re
 import socket
 import sys
-from collections.abc import Callable
+from collections.abc import Callable, Sequence
 from dataclasses import dataclass
 from pathlib import Path
 from typing import IO, Any, NamedTuple
@@ -132,9 +132,12 @@ ROTATE_BYTES = 5 * 1024 * 1024
 _ROTATIONS = 4
 
 # Read budget of ``AuditLog.read_tail`` for ``status``: bytes read in total, across
-# the current file and ``.1``. Unmeasured; tune after the FU-1 live numbers. It must
-# stay below ``ROTATE_BYTES`` (a pin test checks it): the reader's race argument
-# depends on it (design section 5.4).
+# the current file and ``.1``. Unmeasured; tune after the FU-1 live numbers. A
+# poller runs ``status`` every cycle, so it keeps this small budget (a pin test keeps
+# it below ``ROTATE_BYTES``). The reader no longer depends on that: ``_read_chain``
+# keeps every handle open and skips a file whose ``(st_dev, st_ino)`` equals one
+# already read, so a rotation between two ``open`` calls never counts a line twice
+# and a larger budget is safe (design section 10.3, constraint DC-1).
 STATUS_TAIL_BYTES = 256 * 1024
 
 
@@ -267,60 +270,70 @@ class AuditLog:
         are never opened. ``OSError`` becomes ``read_error``; a damaged line is
         counted in ``skipped``.
         """
+        paths = [self.path, self.path.with_name(self.path.name + ".1")]
+        return self._read_chain(paths, budget_bytes)
+
+    def _read_chain(self, paths: Sequence[Path], budget_bytes: int) -> AuditTail:
+        """Read the newest lines of ``paths`` (newest file first) within the budget.
+
+        The walk behind ``read_tail``. Every handle stays open until the read ends,
+        and each is identified by ``(st_dev, st_ino)`` from ``os.fstat`` on the open
+        handle. A file whose identity equals one already read is skipped and the
+        walk goes on with the next name: a rotation between two ``open`` calls can
+        make one inode answer to two names, and its lines must count once. An older
+        file is joined only when every newer file was read from its start and budget
+        remains, so a gap is never bridged; a missing file is passed over. An
+        ``OSError`` on the first path returns no evidence; on a later path it keeps
+        the lines already read and sets ``read_error``.
+        """
         remaining = budget_bytes
-        names: list[str] = []
-        raw_current: list[bytes] = []
-        raw_older: list[bytes] = []
+        read: list[tuple[str, list[bytes]]] = []  # (name, raw lines), newest first
+        seen: set[tuple[int, int]] = set()
         read_error: str | None = None
         exhausted = False
+        reached_start = True  # a missing newer file has nothing newer
         with contextlib.ExitStack() as stack:
-            try:
-                current = stack.enter_context(open(self.path, "rb"))
-            except FileNotFoundError:
-                current = None
-            except OSError:
-                return AuditTail((), 0, (), False, "audit_unreadable")
-            reached_start = True  # a missing current file has nothing newer
-            if current is not None:
+            for index, path in enumerate(paths):
+                if index > 0 and (not reached_start or remaining <= 0):
+                    break
                 try:
-                    size = os.fstat(current.fileno()).st_size
-                    sl = _tail_raw_lines(current, size, remaining)
+                    handle = stack.enter_context(open(path, "rb"))
+                except FileNotFoundError:
+                    continue
                 except OSError:
-                    return AuditTail((), 0, (), False, "audit_unreadable")
-                raw_current = sl.lines
-                remaining -= sl.consumed
-                reached_start = sl.reached_start
-                if sl.consumed > 0:
-                    names.append(self.path.name)
-                if not reached_start or remaining <= 0:
-                    exhausted = True  # conservative when no budget is left for .1
-            if reached_start and remaining > 0:
-                older_path = self.path.with_name(self.path.name + ".1")
+                    if index == 0:
+                        return AuditTail((), 0, (), False, "audit_unreadable")
+                    read_error = "audit_unreadable"
+                    break
                 try:
-                    older = stack.enter_context(open(older_path, "rb"))
-                except FileNotFoundError:
-                    older = None
+                    info = os.fstat(handle.fileno())
+                    identity = (info.st_dev, info.st_ino)
+                    if identity in seen:
+                        continue
+                    sl = _tail_raw_lines(handle, info.st_size, remaining)
                 except OSError:
-                    older = None
+                    if index == 0:
+                        return AuditTail((), 0, (), False, "audit_unreadable")
                     read_error = "audit_unreadable"
-                if older is not None:
-                    try:
-                        size = os.fstat(older.fileno()).st_size
-                        osl = _tail_raw_lines(older, size, remaining)
-                    except OSError:
-                        read_error = "audit_unreadable"
-                    else:
-                        raw_older = osl.lines
-                        if osl.consumed > 0:
-                            names.insert(0, older_path.name)
-                        if not osl.reached_start:
-                            exhausted = True
-        older_lines, skipped_older = _parse_tail_lines(raw_older)
-        current_lines, skipped_current = _parse_tail_lines(raw_current)
+                    break
+                seen.add(identity)
+                remaining -= sl.consumed
+                reached_start = sl.reached_start
+                if sl.consumed > 0:
+                    read.append((path.name, sl.lines))
+                # Conservative when no budget is left for a file still to come.
+                if not reached_start or (remaining <= 0 and index < len(paths) - 1):
+                    exhausted = True
+        lines: list[dict] = []
+        skipped = 0
+        for _, raw in reversed(read):
+            parsed, damaged = _parse_tail_lines(raw)
+            lines += parsed
+            skipped += damaged
         return AuditTail(
-            tuple(older_lines + current_lines),
-            skipped_older + skipped_current,
-            tuple(names),
+            tuple(lines),
+            skipped,
+            tuple(name for name, _ in reversed(read)),
             exhausted,
             read_error,
         )


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents of read_tail not in the diff (codegraph_callers, confirmed by Read): src/superclaude/cli/issue_watch/cycle.py:2029 (_streak_for), :2049 (_last_skip_reasons), :2075 (_roles_warning); tests/issue_watch/test_audit_reader.py:377 and :402. All call read_tail with no argument or a keyword budget; the signature is unchanged.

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
