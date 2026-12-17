a01d95aae3541113fb91599bea2f0ed660029bc4
Review one task for spec compliance.

Task brief: ## Task 3: Add the `torn` field to the audit reader

Depends on: Task 2

Edit `src/superclaude/cli/issue_watch/audit.py` (design section 3.1 of `./source.md`).

Append `torn: bool = False` as the last field of the frozen dataclass `AuditTail` (line 166, after `read_error`) and extend its docstring by one sentence (torn: the last byte read of a file was not a newline, so a final record may be missing). Append `torn: bool = False` as the last field of the NamedTuple `_Slice` (line 186). In `_tail_raw_lines` (line 193) compute `torn` from the bytes as read, right after `handle.read(n)` and before the first-fragment strip: `data` is non-empty and its last byte is not a newline. Return it as the fifth `_Slice` field. Nothing else in that function changes (`pieces.pop()` stays; a torn piece is still dropped and never counted in `skipped`). In `_read_chain` (line 302) keep a local `torn = False`, set `torn = torn or sl.torn` after `seen.add(identity)` so only slices actually read count, and pass it as the sixth argument of the final `AuditTail(...)`. The two early `AuditTail((), 0, (), False, "audit_unreadable")` returns keep the default. Adding the field makes `test_audit_tail_has_exactly_the_designed_fields` fail until Task 4 updates it, so Phase 2 is committed as one unit (review finding M6).

Covers: REQ-1105005, REQ-1105006

Acceptance criteria:
- T3.AC1: `AuditTail` has the fields `lines`, `skipped`, `files_read`, `exhausted`, `read_error` and `torn`, with `torn` defaulting to false; `lines`, `skipped`, `files_read`, `exhausted` and `read_error` keep their meaning and values for every input.
- T3.AC2: The bytes read, `STATUS_TAIL_BYTES`, the budget arithmetic, the `.1` joining rule, the identity guard and `read_history` behave as before: no extra open, stat, seek or read is added.
- T3.AC3: A file whose final byte is not a newline gives `torn` true, including a window cut mid-line that holds no newline at all; a file ending with a newline and a cut first fragment gives `torn` false.
- T3.AC4: The positional constructions at `audit.py` lines 331, 342 and 359 and the equality asserts at `tests/issue_watch/test_audit_reader.py` lines 302 and 599 stay valid without edits, and `tests/issue_watch/test_slo_helper.py` passes unedited.
(AC ids: T3.AC1, T3.AC2, T3.AC3, T3.AC4)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: a01d95aae3541113fb91599bea2f0ed660029bc4
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/audit.py b/src/superclaude/cli/issue_watch/audit.py
index 116140796..c8a849cc0 100644
--- a/src/superclaude/cli/issue_watch/audit.py
+++ b/src/superclaude/cli/issue_watch/audit.py
@@ -173,7 +173,8 @@ class AuditTail:
     from which at least one byte was read; ``()`` means no audit evidence at all.
     ``exhausted`` is true when the budget stopped the reader before the start of a
     file it was allowed to read. ``read_error`` is ``"audit_unreadable"`` after an
-    ``OSError`` other than a missing file, else ``None``.
+    ``OSError`` other than a missing file, else ``None``. ``torn`` is true when the
+    last byte read of a file was not a newline, so a final record may be missing.
     """
 
     lines: tuple[dict, ...]
@@ -181,6 +182,7 @@ class AuditTail:
     files_read: tuple[str, ...]
     exhausted: bool
     read_error: str | None
+    torn: bool = False
 
 
 class _Slice(NamedTuple):
@@ -188,6 +190,7 @@ class _Slice(NamedTuple):
     consumed: int
     reached_start: bool
     dropped_first: bool
+    torn: bool = False
 
 
 def _tail_raw_lines(handle: IO[bytes], size: int, budget: int) -> _Slice:
@@ -204,6 +207,7 @@ def _tail_raw_lines(handle: IO[bytes], size: int, budget: int) -> _Slice:
     handle.seek(start)
     data = handle.read(n)
     consumed = len(data)
+    torn = bool(data) and data[-1:] != b"\n"  # decided before the first-fragment strip
     dropped_first = False
     if start > 0:
         if data[:1] == b"\n":
@@ -214,7 +218,7 @@ def _tail_raw_lines(handle: IO[bytes], size: int, budget: int) -> _Slice:
             dropped_first = True
     pieces = data.split(b"\n")
     pieces.pop()  # empty after a final newline, else a torn last line (not counted)
-    return _Slice(pieces, consumed, start == 0, dropped_first)
+    return _Slice(pieces, consumed, start == 0, dropped_first, torn)
 
 
 def _parse_tail_lines(raw: list[bytes]) -> tuple[list[dict], int]:
@@ -317,6 +321,7 @@ class AuditLog:
         seen: set[tuple[int, int]] = set()
         read_error: str | None = None
         exhausted = False
+        torn = False
         reached_start = True  # a missing newer file has nothing newer
         with contextlib.ExitStack() as stack:
             for index, path in enumerate(paths):
@@ -343,6 +348,7 @@ class AuditLog:
                     read_error = "audit_unreadable"
                     break
                 seen.add(identity)
+                torn = torn or sl.torn  # only slices actually read count
                 remaining -= sl.consumed
                 reached_start = sl.reached_start
                 if sl.consumed > 0:
@@ -362,6 +368,7 @@ class AuditLog:
             tuple(name for name, _ in reversed(read)),
             exhausted,
             read_error,
+            torn,
         )

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep of `AuditTail(`, `_Slice(`, `_tail_raw_lines(` over **/*.py; codegraph impact at depth 1 for `AuditTail` named the same readers): the new field is defaulted and last, so every positional construction stays valid: src/superclaude/cli/issue_watch/audit.py lines 336 and 347 (the two early returns) and 365 (the final return, now passing `torn` as the sixth argument); src/superclaude/cli/issue_watch/cycle.py lines 2301 and 2305 (`_status_tail`); tests/issue_watch/test_audit_reader.py lines 302 and 599 (equality asserts against `AuditTail((), 0, (), False, None)`, unedited); tests/issue_watch/test_cycle.py lines 7473 and 7484 (the Task 2 spy tails). `read_history` returns the same dataclass and `slo_report` (cycle.py) reads only the original fields. `test_audit_tail_has_exactly_the_designed_fields` (tests/issue_watch/test_audit_reader.py:706) pins the five-field set and is the test the plan assigns to the next task.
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
