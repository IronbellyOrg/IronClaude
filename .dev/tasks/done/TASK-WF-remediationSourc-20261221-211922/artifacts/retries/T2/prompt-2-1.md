cb981d828539829f943908695f9f6f4eed95d93c
Review one task for spec compliance.

Task brief: ## Task 2: Add the counting helper, the reference loop and the bound test

Depends on: Task 1

Edit `tests/sweep/test_asks.py`; add the new code after the existing test `test_announcement_matching_stays_fast_for_hundreds_of_pairs` (ends at line 1450) and reuse the module's fixtures: `FILE_BLOCK` (line 1204), `HOLD_PATH`, `BLOCK_NAMING_THE_FILE` (line 1380), the class `AskEvidence` (already imported at the top of the file) and `from superclaude.cli.sweep import asks as asks_module` (the existing scale test imports it inside the function; do the same or import at module level if the file already does).

Add a function `_reference_dedupe_announcements(asks, files, answered_dispatch, records, index)` that is the old pair loop written naively (comment: oracle, do not edit, the pair loop before issue 1451): for each file ask it scans `asks` then `answered_dispatch`, a candidate counts when its kind is marker or dispatch and the normalised file path is in `{asks_module._norm_path(t) for t in ask_format.parse(c.question)["evidence"]}`, it skips the candidate when `m` or `n` (from `index.get`) is None or when `asks_module._any_between(humans, min(m, n), max(m, n))`, it sets `named`, then compares `asks_module._norm_block(asks_module._strip_marker(...))`, sets `removed` for an answered equal candidate and adds an open equal candidate to `drop`; kept file asks get `asks_module._merge_ids(f.quality, ("unannounced",))` when not `named`; it returns `[a for a in asks if a.ask_id not in drop] + kept_files`. It uses `humans = [k for k, r in enumerate(records) if asks_module._is_human_reply(r)]` and `dataclasses.replace`. Import `ask_format` from `superclaude.cli.sweep` if the file does not already.

Add a class `_CountingIndex(dict)` that counts reads in `self.reads` by overriding `get` and `__getitem__`, and a helper `_same_path_reads(fn, n)` that builds `n` file asks and `n` announcements all naming `HOLD_PATH` in `2n` assistant records (`{"type": "assistant", "uuid": ...}`) with no person's reply; announcement k has the text `BLOCK_NAMING_THE_FILE.replace("rollout order", f"rollout order {k}")` and file ask k the text `BLOCK_NAMING_THE_FILE.replace("rollout order", f"rollback plan {k}")`, so no two blocks are equal; it calls `fn(announcements, files, [], records, index)` with a `_CountingIndex` and returns `(index.reads, kept)`.

Add `test_same_path_matching_work_grows_linearly`: reads at 100 and at 200 asks with `_dedupe_announcements`; assert the reads at 100 are above zero, the reads at 200 are at most 2.5 times the reads at 100, 400 asks are kept at n=200, and no kept file ask has `unannounced` in its `quality`. Add `test_the_counter_sees_the_reference_loop`: the same helper with `_reference_dedupe_announcements`; assert the reads at 200 are more than 3 times the reads at 100 (measured on the old code: 10,100 and 40,200 reads, ratio 3.98), so the harness is shown to see a quadratic loop.

Acceptance criteria:
- T2.AC1: `_CountingIndex`, `_same_path_reads` and `_reference_dedupe_announcements` exist in tests/sweep/test_asks.py with the oracle comment, and no elapsed-time assertion is used for the bound.
- T2.AC2: `test_same_path_matching_work_grows_linearly` and `test_the_counter_sees_the_reference_loop` pass after Task 1; the bound test would fail on the old loop (shown by the positive control, whose ratio is above 3 at 100 versus 200 asks).
- T2.AC3: `uv run pytest tests/sweep/test_asks.py -q -k "same_path_matching or counter_sees"` passes and `uv run pytest tests/sweep -q` passes.
- T2.AC4: `uv run ruff check tests/sweep/test_asks.py` reports no finding.
Global constraints: ## Constraints

- Scope is item 1 of issue 1451 only. Do not touch the ask-format hook (src/superclaude/hooks/), the launch-prompt template, `tests/skills/`, or anything outside `src/superclaude/cli/sweep/asks.py` and `tests/sweep/test_asks.py`.
- The result of `_dedupe_announcements` must not change for any input in which every ask sits on an assistant record (D-1): same kept asks, same order (the returned list is the kept announcements and asks in their existing order, followed by the kept file asks), same `quality` values. Do not cap the number of announcements compared per path (the issue's latest-20 suggestion is rejected in `./source.md`, Summary).
- Signature and return type of `_dedupe_announcements` stay as they are (it is called by `detect_asks` in the same file and by tests); `detect_asks`, `probes.py` and `decision_ingest.py` need no edit.
- All Python commands run through `uv run`. Do not stage or commit anything under `.claude/`.
Start sha: cb981d828539829f943908695f9f6f4eed95d93c
Diff against the start snapshot:
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index aa149d039..485dc68b3 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -7,12 +7,15 @@ uuid (``.dev/tasks/.../artifacts/brainstorm/enrichment/transcript-evidence.md``)
 
 from __future__ import annotations
 
+import dataclasses
 import json
 import re
 from pathlib import Path
 
 import pytest
 
+from superclaude.cli.sweep import ask_format
+from superclaude.cli.sweep import asks as asks_module
 from superclaude.cli.sweep.models import AskEvidence, TranscriptTail
 from superclaude.cli.sweep.probes import TRANSCRIPT_TAIL, read_transcript_tail
 
@@ -1450,6 +1453,114 @@ def test_announcement_matching_stays_fast_for_hundreds_of_pairs():
     assert all("unannounced" not in a.quality for a in kept)
 
 
+def _reference_dedupe_announcements(asks, files, answered_dispatch, records, index):
+    """Oracle, do not edit: the pair loop of ``_dedupe_announcements`` before issue 1451."""
+    drop: set[str] = set()
+    kept_files: list[AskEvidence] = []
+    humans = [k for k, r in enumerate(records) if asks_module._is_human_reply(r)]
+    by_path: dict[str, list[tuple[AskEvidence, str, bool]]] = {}
+    for answered, group in ((False, asks), (True, answered_dispatch)):
+        for c in group:
+            if c.kind not in ("marker", "dispatch"):
+                continue
+            block = asks_module._norm_block(asks_module._strip_marker(c.question))
+            named_paths = {
+                asks_module._norm_path(token)
+                for token in ask_format.parse(c.question)["evidence"]
+            }
+            for named_path in named_paths:
+                by_path.setdefault(named_path, []).append((c, block, answered))
+    for f in files:
+        path = f.source_path or ""
+        named = False
+        removed = False
+        f_block = asks_module._norm_block(asks_module._strip_marker(f.question))
+        m = index.get(f.record_uuid)
+        for c, block, answered in by_path.get(asks_module._norm_path(path), []):
+            n = index.get(c.record_uuid)
+            if (
+                m is None
+                or n is None
+                or asks_module._any_between(humans, min(m, n), max(m, n))
+            ):
+                continue
+            named = True
+            if block != f_block:
+                continue
+            if answered:
+                removed = True
+            else:
+                drop.add(c.ask_id)
+        if removed:
+            continue
+        kept_files.append(
+            f
+            if named
+            else dataclasses.replace(
+                f, quality=asks_module._merge_ids(f.quality, ("unannounced",))
+            )
+        )
+    return [a for a in asks if a.ask_id not in drop] + kept_files
+
+
+class _CountingIndex(dict):
+    """A ``record uuid -> position`` index that counts how often it is read."""
+
+    def __init__(self, *args, **kwargs):
+        super().__init__(*args, **kwargs)
+        self.reads = 0
+
+    def get(self, key, default=None):
+        self.reads += 1
+        return super().get(key, default)
+
+    def __getitem__(self, key):
+        self.reads += 1
+        return super().__getitem__(key)
+
+
+def _same_path_reads(fn, n):
+    """Index reads of ``fn`` for ``n`` file asks and ``n`` announcements that all name HOLD_PATH."""
+    records = [{"type": "assistant", "uuid": f"r{i}"} for i in range(2 * n)]
+    index = _CountingIndex({r["uuid"]: i for i, r in enumerate(records)})
+    announcements = [
+        AskEvidence(
+            f"a{k}",
+            "marker",
+            BLOCK_NAMING_THE_FILE.replace("rollout order", f"rollout order {k}"),
+            record_uuid=f"r{k}",
+        )
+        for k in range(n)
+    ]
+    files = [
+        AskEvidence(
+            f"f{k}",
+            "file",
+            BLOCK_NAMING_THE_FILE.replace("rollout order", f"rollback plan {k}"),
+            record_uuid=f"r{n + k}",
+            source_path=HOLD_PATH,
+        )
+        for k in range(n)
+    ]
+    kept = fn(announcements, files, [], records, index)
+    return index.reads, kept
+
+
+def test_same_path_matching_work_grows_linearly():
+    reads_100, _ = _same_path_reads(asks_module._dedupe_announcements, 100)
+    reads_200, kept = _same_path_reads(asks_module._dedupe_announcements, 200)
+    assert reads_100 > 0
+    assert reads_200 <= 2.5 * reads_100
+    assert len(kept) == 400
+    assert all("unannounced" not in a.quality for a in kept if a.kind == "file")
+
+
+def test_the_counter_sees_the_reference_loop():
+    reads_100, _ = _same_path_reads(_reference_dedupe_announcements, 100)
+    reads_200, _ = _same_path_reads(_reference_dedupe_announcements, 200)
+    assert reads_200 > 3 * reads_100
+
+
 def test_a_differing_announcement_keeps_both_asks(tmp_path):
     other = BLOCK_NAMING_THE_FILE.replace("Recommend: First", "Recommend: Second")
     said = _text("assistant", "I wrote the hold.\n\n" + other)
Codegraph context: index_state: fresh; checked_at: 2026-12-21T21:23:47Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1451; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1451. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff (Q2b): none; the changes are in a test file or in a function whose only production caller is detect_asks (src/superclaude/cli/sweep/asks.py).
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
