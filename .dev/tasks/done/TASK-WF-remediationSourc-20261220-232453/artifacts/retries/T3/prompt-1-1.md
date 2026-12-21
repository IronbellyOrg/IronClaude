3aa7444b76540d8d18d7d8337a15f178358ea9aa
Review one task for spec compliance.

Task brief: Task 3: Add the mirror-copy regression tests through copy_mirror. In `tests/asks/test_decision_store.py`, add `Checkout` and `copy_mirror` to the import from `superclaude.cli.asks.decision_store` (and `datetime`, `timezone` from `datetime` if absent) and add two tests that drive `copy_mirror(Source(...), Checkout(...), remaining, now=...)` directly, with every root under `tmp_path`. Do not import fixtures from `tests/asks/test_decision_rollup.py` and do not edit that file: build the files by hand, as that file's `World` helper does. A `Source("issue-989", tmp_path / "issue-989")` has its ledger at `source.path` (`<root>/.dev/decisions/issue-989.jsonl`), and a `Checkout(tmp_path / "Coordinator")` keeps its mirrors in `coordinator.folder`; create both parent folders with `mkdir(parents=True)`, pass `remaining=lambda: 100.0`, and pass a fixed `now`, for example `datetime(2026, 12, 18, 10, 15, tzinfo=timezone.utc)`.
The first test, named for the kept-mirror case, writes a source holding one valid first line, the deeply nested damaged line of Task 2 (the 100000-deep line) and a newline, and a mirror at `coordinator.folder / "issue-989.jsonl"` holding the same first line and then a different second line, so the mirror is not a byte prefix. It asserts that `copy_mirror` returns without raising, with `status == "diverged"` and `reason == "mirror_diverged"`, that the mirror bytes are unchanged and that no `issue-989.diverged-*` file exists (the existing rule: a diverged mirror is kept unless the source holds a `repaired` event the mirror lacks).
The second test, named for the repaired-continuation case, writes the same source plus one readable line `{"event": "repaired", "event_id": "repaired:issue-989.jsonl:later"}` after the damaged line, with the same non-prefix mirror. It asserts that the result has `status == "copied"` and a `renamed` path `issue-989.diverged-20261218T101500Z.jsonl` in the coordinator folder holding the old mirror bytes whole, and that the new mirror equals the source's committed bytes.
AC ids:
T3.AC1 = both tests pass with Task 1 applied, and both fail with `RecursionError` raised through `_install` (`decision_store.py:857`) or `_repaired_from` (`decision_store.py:788`) when the handler of Task 1 is reverted.
T3.AC2 = the first test shows the damaged line does not turn a kept mirror into an exception, and the second shows a readable `repaired` event after a damaged line still triggers the rename-and-recopy, matching the existing behavior covered by `tests/asks/test_decision_rollup.py`.
T3.AC3 = `uv run pytest tests/asks/test_decision_store.py tests/asks/test_decision_rollup.py -q` passes, with `tests/asks/test_decision_rollup.py` unmodified.
T3.AC4 = `uv run ruff check tests/asks/test_decision_store.py` reports no new error.
T3.AC5 = with Tasks 1 to 3 applied, `make lint`, `make test` and `make verify-sync` are run and their output is saved to `./artifacts/t3-make-checks.log`; `make lint` and `make test` report no failure in `src/superclaude/cli/asks/decision_store.py` or `tests/asks/test_decision_store.py`, and the only `make verify-sync` failure lines are `MISSING in .claude/` lines, the closing `Drift detected!` line that they cause and make's own error line for the `verify-sync` target; any other failure line, or any failure line other than those two closing lines that names a path outside `.claude/`, is a new failure.
T3.AC6 = only `tests/asks/test_decision_store.py` changes in this task, and the whole change stays within the two allowed files.
Global constraints: Edit only `src/superclaude/cli/asks/decision_store.py` and `tests/asks/test_decision_store.py`; do not edit `tests/asks/test_decision_rollup.py`, `src/superclaude/cli/asks/module.py` or anything under `.claude/`. Change nothing else in `decision_store.py`: `_ask_ids`, `_scan`, the copy-selection rules, the locking and the file replacement stay as they are. Out of scope, to be left alone: the single try block around the whole copy loop in `src/superclaude/cli/asks/module.py` (lines 343 to 361) and the `ValueError`-only handler in `_scan` at `decision_store.py` line 213. The repository checks named in the Makefile (`make lint`, `make test`, `make verify-sync`) are run on the finished change and the change adds no failure to any of them; a failure that already exists before the change is recorded, not repaired (in this checkout `make verify-sync` already fails with `MISSING in .claude/` lines because the gitignored dev copies are absent); never run `make sync-dev` or write under `.claude/`.
Start sha: 3aa7444b76540d8d18d7d8337a15f178358ea9aa
Diff against the start snapshot:
diff --git a/tests/asks/test_decision_store.py b/tests/asks/test_decision_store.py
--- a/tests/asks/test_decision_store.py
+++ b/tests/asks/test_decision_store.py
@@ -11,6 +11,7 @@ import copy
 import dataclasses
 import itertools
 import json
+from datetime import datetime, timezone
 from pathlib import Path
@@ -19,10 +20,12 @@
 from superclaude.cli.asks.decision_store import (
+    Checkout,
     ReadResult,
     Source,
     _repaired_ids,
     append,
+    copy_mirror,
     read_source,
 )
@@ -1206,3 +1209,49 @@ (end of file)
+COPY_NOW = datetime(2026, 12, 18, 10, 15, tzinfo=timezone.utc)
+FIRST_LINE = b'{"v": 1, "event": "asked"}\n'
+# a mirror that is not a byte prefix of any source below
+OLD_MIRROR = FIRST_LINE + b'{"event_id": "m2"}\n'
+
+
+def mirror_scene(tmp_path: Path, source_bytes: bytes) -> tuple[Source, Checkout]:
+    """A source holding ``source_bytes`` and a Coordinator mirror that is not a prefix of it."""
+    source = Source("issue-989", tmp_path / "issue-989")
+    coordinator = Checkout(tmp_path / "Coordinator")
+    source.path.parent.mkdir(parents=True)
+    coordinator.folder.mkdir(parents=True)
+    source.path.write_bytes(source_bytes)
+    (coordinator.folder / "issue-989.jsonl").write_bytes(OLD_MIRROR)
+    return source, coordinator
+
+
+def test_a_deeply_nested_damaged_line_does_not_stop_the_copy_that_keeps_a_diverged_mirror(
+    tmp_path,
+):
+    source, coordinator = mirror_scene(
+        tmp_path, FIRST_LINE + deep_damaged_line() + b"\n"
+    )
+
+    result = copy_mirror(source, coordinator, lambda: 100.0, now=COPY_NOW)
+
+    assert (result.status, result.reason) == ("diverged", "mirror_diverged")
+    assert (coordinator.folder / "issue-989.jsonl").read_bytes() == OLD_MIRROR
+    assert list(coordinator.folder.glob("issue-989.diverged-*")) == []
+
+
+def test_a_readable_repair_event_after_a_deeply_nested_damaged_line_still_renames_and_recopies(
+    tmp_path,
+):
+    repair = b'{"event": "repaired", "event_id": "repaired:issue-989.jsonl:later"}\n'
+    committed = FIRST_LINE + deep_damaged_line() + b"\n" + repair
+    source, coordinator = mirror_scene(tmp_path, committed)
+
+    result = copy_mirror(source, coordinator, lambda: 100.0, now=COPY_NOW)
+
+    renamed = coordinator.folder / "issue-989.diverged-20261218T101500Z.jsonl"
+    assert (result.status, result.renamed) == ("copied", renamed)
+    assert renamed.read_bytes() == OLD_MIRROR
+    assert (coordinator.folder / "issue-989.jsonl").read_bytes() == committed
(`deep_damaged_line()` is the Task 2 helper at tests/asks/test_decision_store.py:1194-1197: `b"[" * 100_000 + b'"repaired"' + b"]" * 100_000`. The diff of Task 1 and Task 2 lies before this start snapshot.)

Codegraph context: index_state: absent (not used this run); call codegraph only when index_state: fresh, never to widen scope. Task 1 (before this task's start snapshot) changed `src/superclaude/cli/asks/decision_store.py:745` from `except ValueError:` to `except (ValueError, RecursionError):`; read the live file to judge T3.AC1.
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
