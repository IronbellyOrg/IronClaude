1fc97b5bc48645b00a39ac5e6c176a3b7cff9a01
Review one task for spec compliance.

Task brief: ## Task 4: Add the drop-once test

Depends on: Task 2

Edit `tests/sweep/test_asks.py` after the tests of Task 3. Add `test_the_open_ids_of_a_key_are_added_to_drop_once`: `drop` is a local set inside `_dedupe_announcements`, so count reads of `ask_id` instead. `AskEvidence` is a frozen dataclass (src/superclaude/cli/sweep/models.py line 212); define a subclass inside the test that overrides `__getattribute__` to count accesses to `ask_id` in a module-level or closure counter, and build with it 100 open dispatch announcements with an equal block naming `HOLD_PATH` and 100 file asks with the same block, all in one exchange (assistant records, no person's reply). The only reader of `ask_id` of an open announcement on the matching path is `drop.add(c.ask_id)` in the old loop; in the new code it is the single add per key plus the final list comprehension and the id lists.

Assert that, with `_dedupe_announcements`, the number of `ask_id` reads of the announcements at 200 asks is at most 2.5 times the number at 100 asks (linear), that all 100 announcements are dropped and all file asks are kept, and, as the positive control through the same counting subclass, that `_reference_dedupe_announcements` reads `ask_id` more than 3 times as often at 200 asks as at 100.

Acceptance criteria:
- T4.AC1: The test uses the counting subclass of `AskEvidence` and a positive control with the reference loop; it passes after Task 1 and its positive control shows the old pattern is quadratic in `ask_id` reads.
- T4.AC2: `uv run pytest tests/sweep/test_asks.py -q -k drop_once` passes and `uv run pytest tests/sweep -q` passes.
- T4.AC3: `uv run ruff check tests/sweep/test_asks.py` reports no finding.
Global constraints: ## Constraints

- Scope is item 1 of issue 1451 only. Do not touch the ask-format hook (src/superclaude/hooks/), the launch-prompt template, `tests/skills/`, or anything outside `src/superclaude/cli/sweep/asks.py` and `tests/sweep/test_asks.py`.
- The result of `_dedupe_announcements` must not change for any input in which every ask sits on an assistant record (D-1): same kept asks, same order (the returned list is the kept announcements and asks in their existing order, followed by the kept file asks), same `quality` values. Do not cap the number of announcements compared per path (the issue's latest-20 suggestion is rejected in `./source.md`, Summary).
- Signature and return type of `_dedupe_announcements` stay as they are (it is called by `detect_asks` in the same file and by tests); `detect_asks`, `probes.py` and `decision_ingest.py` need no edit.
- All Python commands run through `uv run`. Do not stage or commit anything under `.claude/`.
Start sha: 1fc97b5bc48645b00a39ac5e6c176a3b7cff9a01
Diff against the start snapshot:
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index e33b6a45d..0642d5016 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -1752,6 +1752,40 @@ def test_pinned_matching_edges(row):
     assert quality == want_quality
 
 
+def _ask_id_reads(fn, n):
+    """Reads of ``ask_id`` on ``n`` equal open announcements that ``n`` equal file asks all meet."""
+    reads = [0]
+
+    class _Counted(AskEvidence):
+        def __getattribute__(self, name):
+            if name == "ask_id":
+                reads[0] += 1
+            return super().__getattribute__(name)
+
+    records = [_asst(f"r{i}") for i in range(2 * n)]
+    index = {r["uuid"]: i for i, r in enumerate(records)}
+    announcements = [
+        _Counted(f"d-{k}", "dispatch", BLOCK_NAMING_THE_FILE, record_uuid=f"r{k}")
+        for k in range(n)
+    ]
+    files = [_file_ask(f"file-{k}", f"r{n + k}") for k in range(n)]
+    kept = fn(announcements, files, [], records, index)
+    return reads[0], kept
+
+
+def test_the_open_ids_of_a_key_are_added_to_drop_once():
+    # ``drop`` is local to the function, so the adds are seen through reads of ``ask_id``.
+    reads_100, _ = _ask_id_reads(asks_module._dedupe_announcements, 100)
+    reads_200, kept = _ask_id_reads(asks_module._dedupe_announcements, 200)
+    assert reads_100 > 0
+    assert reads_200 <= 2.5 * reads_100
+    assert len(kept) == 200 and all(a.kind == "file" for a in kept)
+    assert all("unannounced" not in a.quality for a in kept)
+    reference_100, _ = _ask_id_reads(_reference_dedupe_announcements, 100)
+    reference_200, _ = _ask_id_reads(_reference_dedupe_announcements, 200)
+    assert reference_200 > 3 * reference_100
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
