d2482b4fb0e07d15d0df291f7f9f3734febfcb64
Review one task for spec compliance.

Task brief: ## Task 5: Add the differential tests and the record-type assertion

Depends on: Task 2

Edit `tests/sweep/test_asks.py` after the tests of Task 4. Add a function `_scene(seed)` using `random.Random(seed)` that builds `(asks, files, answered_dispatch, records, index)`: 4 to 40 records, 20 percent person's replies (the record shape from Task 3), 10 percent tool-result user records (`{"type": "user", "uuid": ..., "message": {"content": [{"type": "tool_result", "tool_use_id": "x", "content": "ok"}]}}`), the rest assistant records; each assistant record hosts 0, 1, 1 or 2 asks chosen from file, file, marker, open dispatch and answered dispatch; a pool of three paths (`w/a.md`, `./w/a.md`, `w/b.md`); each block names one or two paths through `Evidence: p; q`, has two variants (`Recommend: First` or `Recommend: Second`) and gets extra inner spaces after `Category:` in 30 percent of cases; 5 percent of asks use a `record_uuid` that is not in `index`; `index = {uuid: position}`. Every tenth seed builds a heavy scene instead: more than 20 candidates naming one path in one exchange; every seventh seed makes two assistant records share one uuid (D-1: a person's reply is never the later holder; Task 3 names that excluded case).

Add `test_dedupe_announcements_matches_the_reference_loop_on_random_scenes`: for 300 seeds, call `_dedupe_announcements` and `_reference_dedupe_announcements` on copies of the same lists and assert the whole returned lists are equal (ids, `quality`, order), with the seed in the failure message; after the loop assert that across the scenes at least one announcement was dropped, one file ask was removed and one file ask was flagged `unannounced`, so the test cannot pass vacuously.

Add `test_detect_asks_agrees_with_the_reference_loop_on_real_records` for about 40 seeds: build records with the existing helpers (`_bash` carrying `--question '<BLOCK_NAMING_THE_FILE>'` with `_result`, `_text("user", ...)` for a person's reply, `_text("assistant", "I wrote the hold.\n\n" + BLOCK_NAMING_THE_FILE)`, `_write(tool_id, HOLD_PATH, HOLD_FILE)` with `_result`), run `_tail(tmp_path, records)` once as is and once inside `monkeypatch.context()` with `mp.setattr(asks_module, "_dedupe_announcements", _reference_dedupe_announcements)`, and compare the resulting `asks`.

Add `test_every_ask_sits_on_an_assistant_record`: for a transcript built with the same helpers, assert that for every ask the three producers return (the marker, dispatch and file ask detectors that `detect_asks` combines, at lines 104, 369 and 496), `records[index[ask.record_uuid]]["type"] == "assistant"`, so a future ask kind on a person's record fails loudly instead of silently breaking the exact index.

Acceptance criteria:
- T5.AC1: The differential test passes for all 300 seeds and its reachability assertions hold; the same comparison through `detect_asks` passes; the record-type assertion passes.
- T5.AC2: Run against the temporary latest-20 mutant of Task 3, the differential test fails on at least one heavy scene.
- T5.AC3: With the old `_dedupe_announcements` body restored temporarily (taken from the base commit's copy of src/superclaude/cli/sweep/asks.py and never kept), T1 to T3, the pinned-edge table and both differential tests pass and the bound and drop-once tests fail; with the change of Task 1 re-applied, the same tests pass (D-3).
- T5.AC4: `uv run pytest tests/sweep -q` passes, and `uv run pytest tests/asks -q` passes.
- T5.AC5: `uv run ruff check tests/sweep/test_asks.py` reports no finding; no file outside src/superclaude/cli/sweep/asks.py and tests/sweep/test_asks.py was changed.
- T5.AC6: `uv run mypy src/superclaude/cli/sweep/asks.py tests/sweep/test_asks.py` reports no more errors than the same run on the base commit's copy of the two files (D-2).
Global constraints: ## Constraints

- Scope is item 1 of issue 1451 only. Do not touch the ask-format hook (src/superclaude/hooks/), the launch-prompt template, `tests/skills/`, or anything outside `src/superclaude/cli/sweep/asks.py` and `tests/sweep/test_asks.py`.
- The result of `_dedupe_announcements` must not change for any input in which every ask sits on an assistant record (D-1): same kept asks, same order (the returned list is the kept announcements and asks in their existing order, followed by the kept file asks), same `quality` values. Do not cap the number of announcements compared per path (the issue's latest-20 suggestion is rejected in `./source.md`, Summary).
- Signature and return type of `_dedupe_announcements` stay as they are (it is called by `detect_asks` in the same file and by tests); `detect_asks`, `probes.py` and `decision_ingest.py` need no edit.
- All Python commands run through `uv run`. Do not stage or commit anything under `.claude/`.
Start sha: d2482b4fb0e07d15d0df291f7f9f3734febfcb64
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index be038e88b..9762a8255 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -605,13 +605,13 @@ def _dedupe_announcements(
             if m is None
             else slots.get((_norm_path(f.source_path or ""), bisect_right(humans, m)))
         )
-        entry = None if slot is None else slot.get(_norm_block(_strip_marker(f.question)))
+        equal = None if slot is None else slot.get(_norm_block(_strip_marker(f.question)))
         removed = False
-        if entry is not None:
-            removed = entry[0]
+        if equal is not None:
+            removed = equal[0]
             # Consume once: a second equal file ask of the same key still sees the answered flag.
-            drop.update(entry[1])
-            entry[1].clear()
+            drop.update(equal[1])
+            equal[1].clear()
         if removed:
             continue
         kept_files.append(
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 0642d5016..60eb48905 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -9,6 +9,7 @@ from __future__ import annotations
 
 import dataclasses
 import json
+import random
 import re
 from pathlib import Path
 
@@ -1786,6 +1787,195 @@ def test_the_open_ids_of_a_key_are_added_to_drop_once():
     assert reference_200 > 3 * reference_100
 
 
+_SCENE_PATHS = ("w/a.md", "./w/a.md", "w/b.md")
+
+
+def _scene_block(rng, paths, variant=None):
+    variant = variant or rng.choice(("First", "Second"))
+    block = BLOCK_NAMING_THE_FILE.replace(HOLD_PATH, "; ".join(paths)).replace(
+        "Recommend: First", f"Recommend: {variant}"
+    )
+    if rng.random() < 0.3:
+        block = block.replace(
+            "Category: open-decision",
+            "Category:" + " " * rng.randint(2, 4) + "open-decision",
+        )
+    return block
+
+
+def _heavy_specs(rng):
+    """More than 20 candidates naming one path in one exchange, the oldest the only equal open one."""
+    records = [_human(f"h{i}") for i in range(rng.randint(0, 2))]
+    first = len(records)
+    count = rng.randint(21, 30)
+    records += [_asst(f"a{i}") for i in range(count)]
+    specs: list[tuple[int, str, str, str | None]] = []
+    for i in range(count):
+        role = "open" if i == 0 else rng.choice(("open", "answered", "marker"))
+        path = rng.choice(("w/a.md", "./w/a.md"))
+        variant = "First" if i == 0 else "Second"
+        specs.append((first + i, role, _scene_block(rng, [path], variant), None))
+    for j in range(rng.randint(2, 4)):
+        records.append(_asst(f"w{j}"))
+        variant = "First" if j == 0 else "Second"
+        specs.append(
+            (len(records) - 1, "file", _scene_block(rng, ["w/a.md"], variant), "w/a.md")
+        )
+    return records, specs
+
+
+def _normal_specs(rng):
+    records: list[dict] = []
+    specs: list[tuple[int, str, str, str | None]] = []
+    for i in range(rng.randint(4, 40)):
+        roll = rng.random()
+        if roll < 0.2:
+            records.append(_human(f"h{i}"))
+        elif roll < 0.3:
+            records.append(
+                {
+                    "type": "user",
+                    "uuid": f"t{i}",
+                    "message": {
+                        "content": [
+                            {"type": "tool_result", "tool_use_id": "x", "content": "ok"}
+                        ]
+                    },
+                }
+            )
+        else:
+            records.append(_asst(f"a{i}"))
+            for _ in range(rng.choice((0, 1, 1, 2))):
+                role = rng.choice(("file", "file", "marker", "open", "answered"))
+                paths = rng.sample(_SCENE_PATHS, rng.choice((1, 2)))
+                source = rng.choice(_SCENE_PATHS) if role == "file" else None
+                if role == "file" and rng.random() < 0.8:
+                    paths = [source]
+                specs.append((i, role, _scene_block(rng, paths), source))
+    return records, specs
+
+
+def _scene(seed):
+    """``(asks, files, answered_dispatch, records, index)`` for one seeded random transcript."""
+    rng = random.Random(seed)
+    records, specs = _heavy_specs(rng) if seed % 10 == 0 else _normal_specs(rng)
+    if seed % 7 == 0:
+        # D-1: two assistant records share one uuid; a person's reply is never the later holder.
+        assistant = [k for k, r in enumerate(records) if r["type"] == "assistant"]
+        if len(assistant) >= 2:
+            first, second = sorted(rng.sample(assistant, 2))
+            records[second]["uuid"] = records[first]["uuid"]
+    index = {r["uuid"]: k for k, r in enumerate(records)}
+    asks, files, answered = [], [], []
+    for n, (position, role, text, source) in enumerate(specs):
+        uuid = f"missing-{n}" if rng.random() < 0.05 else records[position]["uuid"]
+        ask_id = f"{role}-{n}"
+        if role == "file":
+            files.append(
+                AskEvidence(ask_id, "file", text, record_uuid=uuid, source_path=source)
+            )
+        elif role == "marker":
+            asks.append(AskEvidence(ask_id, "marker", text, record_uuid=uuid))
+        elif role == "open":
+            asks.append(AskEvidence(ask_id, "dispatch", text, record_uuid=uuid))
+        else:
+            answered.append(AskEvidence(ask_id, "dispatch", text, record_uuid=uuid))
+    return asks, files, answered, records, index
+
+
+def _outcome(kept):
+    return [(a.ask_id, a.kind, a.quality) for a in kept]
+
+
+def test_dedupe_announcements_matches_the_reference_loop_on_random_scenes():
+    dropped = removed = flagged = 0
+    for seed in range(300):
+        asks, files, answered, records, index = _scene(seed)
+        got = asks_module._dedupe_announcements(
+            list(asks), list(files), list(answered), records, index
+        )
+        want = _reference_dedupe_announcements(
+            list(asks), list(files), list(answered), records, index
+        )
+        assert _outcome(got) == _outcome(want), f"seed {seed}"
+        kept_ids = {a.ask_id for a in want}
+        dropped += any(a.ask_id not in kept_ids for a in asks)
+        removed += any(f.ask_id not in kept_ids for f in files)
+        flagged += any("unannounced" in a.quality for a in want if a.kind == "file")
+    assert dropped and removed and flagged
+
+
+def _transcript_records(rng):
+    """Real-shaped records: markers, Bash asks (some answered), a person's replies and file writes."""
+    records = []
+    for i in range(rng.randint(3, 12)):
+        variant = rng.choice(("First", "Second"))
+        block = BLOCK_NAMING_THE_FILE.replace("Recommend: First", f"Recommend: {variant}")
+        path = rng.choice((HOLD_PATH, "/work/holds/hold-2.md"))
+        block = block.replace(HOLD_PATH, path)
+        piece = rng.choice(("bash", "bash-answered", "marker", "reply", "file", "file"))
+        if piece.startswith("bash"):
+            command = f"orca-ide orchestration ask --question '{block}' --timeout-ms 1500000"
+            records.append(_bash(f"toolu_B{i}", command))
+            if piece == "bash-answered":
+                records.append(_result(f"toolu_B{i}"))
+        elif piece == "marker":
+            records.append(_text("assistant", "I wrote the hold.\n\n" + block))
+        elif piece == "reply":
+            records.append(_text("user", "take the first order"))
+        else:
+            content = HOLD_FILE.replace(HOLD_PATH, path).replace(
+                "Recommend: First", f"Recommend: {variant}"
+            )
+            records += [_write(f"toolu_W{i}", path, content), _result(f"toolu_W{i}")]
+    return records
+
+
+def test_detect_asks_agrees_with_the_reference_loop_on_real_records(
+    tmp_path, monkeypatch
+):
+    announced = unannounced = 0
+    for seed in range(40):
+        records = _transcript_records(random.Random(seed))
+        got = _outcome(_tail(tmp_path, records).asks)
+        with monkeypatch.context() as mp:
+            mp.setattr(
+                asks_module, "_dedupe_announcements", _reference_dedupe_announcements
+            )
+            want = _outcome(_tail(tmp_path, records).asks)
+        assert got == want, f"seed {seed}"
+        files = [q for _, kind, q in got if kind == "file"]
+        announced += any("unannounced" not in q for q in files)
+        unannounced += any("unannounced" in q for q in files)
+    assert announced and unannounced
+
+
+def test_every_ask_sits_on_an_assistant_record():
+    command = (
+        f"orca-ide orchestration ask --question '{BLOCK_NAMING_THE_FILE}' --timeout-ms 1500000"
+    )
+    records = [
+        _text("user", "go"),
+        _text("assistant", "I wrote the hold.\n\n" + BLOCK_NAMING_THE_FILE),
+        _bash("toolu_D", command),
+        _result("toolu_D"),
+        _bash("toolu_O", command),
+        _write("toolu_W", HOLD_PATH, HOLD_FILE),
+        _result("toolu_W"),
+    ]
+    index = {r["uuid"]: k for k, r in enumerate(records)}
+
+    def parse_time(value):
+        return None
+
+    markers = asks_module._marker_asks(records, SID, parse_time)
+    dispatch = [a for a, _ in asks_module._dispatch_all(records, SID, parse_time)]
+    files = asks_module._file_asks(records, SID, parse_time)
+    assert markers and dispatch and files
+    for ask in [*markers, *dispatch, *files]:
+        assert records[index[ask.record_uuid]]["type"] == "assistant", ask.ask_id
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
