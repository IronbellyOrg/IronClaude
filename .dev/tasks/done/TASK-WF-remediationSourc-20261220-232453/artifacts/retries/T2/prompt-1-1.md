806efb2fb035568fcf0184447375d4081c82b1cc
Review one task for spec compliance.

Task brief: Task 2: Add the direct regression test for _repaired_ids. In `tests/asks/test_decision_store.py`, add `_repaired_ids` to the import from `superclaude.cli.asks.decision_store` (the file imports `ReadResult, Source, append, read_source` at line 21 today) and add one test named in the file's long-sentence style, for example `test_a_deeply_nested_damaged_line_is_skipped_by_the_repair_event_scan`. The test builds the damaged line as `b"[" * depth + b'"repaired"' + b"]" * depth` with `depth = 100_000`, appends a newline and one readable line `{"event": "repaired", "event_id": "r1"}` plus a newline, and asserts that `_repaired_ids(data) == {"r1"}`. Add a second assertion in the same test that a damaged line holding only the deep nesting and no readable line gives an empty set, and one that a readable `repaired` line alone still gives `{"r1"}` (the behavior for readable lines is unchanged). AC ids: T2.AC1 = the new test passes with Task 1 applied and raises `RecursionError` from `_repaired_ids` at `decision_store.py:744` when the handler of Task 1 is reverted to `except ValueError:`; T2.AC2 = `uv run pytest tests/asks/test_decision_store.py -q` passes, existing tests included; T2.AC3 = only `tests/asks/test_decision_store.py` changes in this task.
Global constraints: Edit only `src/superclaude/cli/asks/decision_store.py` and `tests/asks/test_decision_store.py`; do not edit `tests/asks/test_decision_rollup.py`, `src/superclaude/cli/asks/module.py` or anything under `.claude/`. Change nothing else in `decision_store.py`: `_ask_ids`, `_scan`, the copy-selection rules, the locking and the file replacement stay as they are. Out of scope, to be left alone: the single try block around the whole copy loop in `src/superclaude/cli/asks/module.py` (lines 343 to 361) and the `ValueError`-only handler in `_scan` at `decision_store.py` line 213. The repository checks named in the Makefile are run on the finished change and the change adds no failure to any of them (this is checked in Task 3, not Task 2); never run `make sync-dev` or write under `.claude/`.
Start sha: 806efb2fb035568fcf0184447375d4081c82b1cc
Diff against the start snapshot: 
diff --git a/tests/asks/test_decision_store.py b/tests/asks/test_decision_store.py
index ae43bb964..3d6acf800 100644
--- a/tests/asks/test_decision_store.py
+++ b/tests/asks/test_decision_store.py
@@ -18,7 +18,13 @@ import pytest
 from superclaude.cli.asks import decision_fold as df
 from superclaude.cli.asks import decision_record as rec
 from superclaude.cli.asks.decision_record import Problem, build_event_id, validate_line
-from superclaude.cli.asks.decision_store import ReadResult, Source, append, read_source
+from superclaude.cli.asks.decision_store import (
+    ReadResult,
+    Source,
+    _repaired_ids,
+    append,
+    read_source,
+)
 from superclaude.cli.asks.store import payload_hash
 
 ASK = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
@@ -1183,3 +1189,20 @@ def test_a_file_level_problem_is_the_coverage_label(root):
     out = df.fold([(W, broken)])
     assert out.coverage == {W: "unreadable:EACCES"} and out.complete is False
     assert [p.reason for p in out.problems] == ["unreadable:EACCES"]
+
+
+def deep_damaged_line() -> bytes:
+    """A line nested far past any parser's depth that still holds the text ``"repaired"``."""
+    depth = 100_000
+    return b"[" * depth + b'"repaired"' + b"]" * depth
+
+
+def test_a_deeply_nested_damaged_line_is_skipped_by_the_repair_event_scan():
+    readable = b'{"event": "repaired", "event_id": "r1"}\n'
+
+    # the damaged line is skipped and the readable repair line after it still counts
+    assert _repaired_ids(deep_damaged_line() + b"\n" + readable) == {"r1"}
+    # a damaged line with no readable line behind it gives nothing
+    assert _repaired_ids(deep_damaged_line() + b"\n") == set()
+    # the behavior for a readable repair line alone is unchanged
+    assert _repaired_ids(readable) == {"r1"}

Codegraph context: index_state: absent (not used this run); call codegraph only when index_state: fresh, never to widen scope. Task 1 (already complete, before this task's start snapshot) changed `src/superclaude/cli/asks/decision_store.py:745` from `except ValueError:` to `except (ValueError, RecursionError):`; read the live file to judge T2.AC1.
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
