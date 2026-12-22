e185fcb9aaf51b6cb9a037e329e55de99f064043
Review one task for spec compliance.

Task brief: ## Task 3: Add the exactness tests T1, T2, T3 and the pinned-edge table

Depends on: Task 2

Edit `tests/sweep/test_asks.py` after the tests of Task 2. Use direct-level fixtures: `AskEvidence(ask_id, kind, text, record_uuid=..., source_path=...)` (marker and dispatch announcements have no `source_path`; file asks have `source_path` set), records `{"type": "assistant", "uuid": ...}`, a person's reply record `{"type": "user", "uuid": "h<i>", "message": {"content": "take the first order"}}` (check once with `asks_module._is_human_reply` that it counts as a reply), and `index = {uuid: position}`. Let X be `BLOCK_NAMING_THE_FILE` and P be `HOLD_PATH`; the file ask is `AskEvidence("file-0", "file", X, record_uuid="w", source_path=P)`. Call `asks_module._dedupe_announcements(asks, files, answered_dispatch, records, index)` and assert the full list of kept `ask_id`s in order and the file ask's `quality` tuple (`()` when an announcement named it, `("unannounced",)` only when none passed the person's-reply check).

Add three tests. `test_a_person_reply_cut_is_not_crowded_out_by_older_answered_asks` (T1): 25 pairs of (an assistant record carrying an answered dispatch ask `ans-i` with block X, then a person's reply `h<i>`), then a record `mk` with a marker (block X) and a record `w` with the file ask; call with `asks=[marker]`, `answered_dispatch=[ans-0 .. ans-24]`; expect kept ids `["file-0"]` and `quality == ()`. `test_an_old_answered_dispatch_in_the_same_exchange_still_removes_the_file_ask` (T2): no person's reply; 25 answered dispatch asks naming P in 25 assistant records, `ans-0` with block X and the others with other text, then the file ask; expect kept `[]`. `test_every_equal_open_announcement_in_one_exchange_is_dropped` (T3): 25 open dispatch asks `d0 .. d24`, all with block X, then the file ask; expect kept `["file-0"]` and `quality == ()`.

Add `test_pinned_matching_edges`, a parametrized table with these rows, each asserting the kept ids in order and the file ask's `quality`: a candidate separated from the file ask by a person's reply with differing text (file ask `unannounced`, candidate kept); a differing candidate in the same exchange (both kept, not `unannounced`); the candidate names `./w/a.md` and the file ask's `source_path` is `w/a.md` (they match); a candidate whose uuid is missing from `index` (candidate not used: file ask `unannounced`, candidate kept); a file ask whose uuid is missing from `index` (kept with `unannounced`, candidate kept); one candidate naming `w/a.md; w/b.md` with two file asks on those paths and equal blocks (candidate dropped, both file asks kept); two file asks on one path equal to one open candidate (candidate dropped once, both file asks kept); a file ask with `source_path` None (kept with `unannounced`); an answered and an open equal candidate in one slot (file ask removed and the open candidate dropped); two assistant records sharing a uuid in `index` (the later position is used, result equals the reference loop; a person's reply as the later holder is the excluded case, guarded by the record-type test of Task 5 (D-1)); a candidate and the file ask on the same record (both match).

Acceptance criteria:
- T3.AC1: The three exactness tests and the parametrized edge table exist in tests/sweep/test_asks.py and assert the full kept id list and the `quality` tuple; the expectations of T1, T2 and T3 are the ones listed above and are also checked against `_reference_dedupe_announcements`.
- T3.AC2: All of them pass after Task 1; run against a temporary mutant that keeps only the latest 20 announcements of the per-path list (applied by hand, not committed), T1, T2 and T3 fail.
- T3.AC3: `uv run pytest tests/sweep/test_asks.py -q -k "crowded_out or old_answered or equal_open or pinned_matching"` passes and `uv run pytest tests/sweep -q` passes.
- T3.AC4: `uv run ruff check tests/sweep/test_asks.py` reports no finding.
Global constraints: ## Constraints

- Scope is item 1 of issue 1451 only. Do not touch the ask-format hook (src/superclaude/hooks/), the launch-prompt template, `tests/skills/`, or anything outside `src/superclaude/cli/sweep/asks.py` and `tests/sweep/test_asks.py`.
- The result of `_dedupe_announcements` must not change for any input in which every ask sits on an assistant record (D-1): same kept asks, same order (the returned list is the kept announcements and asks in their existing order, followed by the kept file asks), same `quality` values. Do not cap the number of announcements compared per path (the issue's latest-20 suggestion is rejected in `./source.md`, Summary).
- Signature and return type of `_dedupe_announcements` stay as they are (it is called by `detect_asks` in the same file and by tests); `detect_asks`, `probes.py` and `decision_ingest.py` need no edit.
- All Python commands run through `uv run`. Do not stage or commit anything under `.claude/`.
Start sha: e185fcb9aaf51b6cb9a037e329e55de99f064043
Diff against the start snapshot:
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index 485dc68b3..e33b6a45d 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -1561,6 +1561,197 @@ def test_the_counter_sees_the_reference_loop():
     assert reads_200 > 3 * reads_100
 
 
+def _asst(uuid):
+    return {"type": "assistant", "uuid": uuid}
+
+
+def _human(uuid):
+    return {
+        "type": "user",
+        "uuid": uuid,
+        "message": {"content": "take the first order"},
+    }
+
+
+def _announce(ask_id, uuid, text=BLOCK_NAMING_THE_FILE, kind="dispatch"):
+    return AskEvidence(ask_id, kind, text, record_uuid=uuid)
+
+
+def _file_ask(ask_id, uuid, path=HOLD_PATH, text=BLOCK_NAMING_THE_FILE):
+    return AskEvidence(ask_id, "file", text, record_uuid=uuid, source_path=path)
+
+
+def _dedupe_checked(asks, files, answered_dispatch, records):
+    """Kept ids and each kept file ask's quality, after checking the result against the oracle."""
+    index = {r["uuid"]: i for i, r in enumerate(records)}
+    kept = asks_module._dedupe_announcements(
+        list(asks), list(files), list(answered_dispatch), records, index
+    )
+    reference = _reference_dedupe_announcements(
+        list(asks), list(files), list(answered_dispatch), records, index
+    )
+    assert [(a.ask_id, a.quality) for a in kept] == [
+        (a.ask_id, a.quality) for a in reference
+    ]
+    return [a.ask_id for a in kept], {
+        a.ask_id: a.quality for a in kept if a.kind == "file"
+    }
+
+
+def test_a_person_reply_cut_is_not_crowded_out_by_older_answered_asks():
+    # T1: 25 older answered announcements, each cut off by a person's reply, must not hide the marker.
+    records = []
+    for i in range(25):
+        records += [_asst(f"ans{i}"), _human(f"h{i}")]
+    records += [_asst("mk"), _asst("w")]
+    answered = [_announce(f"ans-{i}", f"ans{i}") for i in range(25)]
+    marker = _announce("mark-0", "mk", kind="marker")
+    kept, quality = _dedupe_checked(
+        [marker], [_file_ask("file-0", "w")], answered, records
+    )
+    assert kept == ["file-0"]
+    assert quality["file-0"] == ()
+
+
+def test_an_old_answered_dispatch_in_the_same_exchange_still_removes_the_file_ask():
+    # T2: only the oldest of 25 answered announcements in the exchange has the equal block.
+    other = BLOCK_NAMING_THE_FILE.replace("Recommend: First", "Recommend: Second")
+    records = [_asst(f"ans{i}") for i in range(25)] + [_asst("w")]
+    answered = [
+        _announce(f"ans-{i}", f"ans{i}", BLOCK_NAMING_THE_FILE if i == 0 else other)
+        for i in range(25)
+    ]
+    kept, _ = _dedupe_checked([], [_file_ask("file-0", "w")], answered, records)
+    assert kept == []
+
+
+def test_every_equal_open_announcement_in_one_exchange_is_dropped():
+    # T3: more than 20 equal open announcements, every one of them is dropped.
+    records = [_asst(f"d{i}") for i in range(25)] + [_asst("w")]
+    opened = [_announce(f"d-{i}", f"d{i}") for i in range(25)]
+    kept, quality = _dedupe_checked(opened, [_file_ask("file-0", "w")], [], records)
+    assert kept == ["file-0"]
+    assert quality["file-0"] == ()
+
+
+_OTHER_BLOCK = BLOCK_NAMING_THE_FILE.replace("Recommend: First", "Recommend: Second")
+_DOT_BLOCK = BLOCK_NAMING_THE_FILE.replace(HOLD_PATH, "./w/a.md")
+_TWO_PATH_BLOCK = BLOCK_NAMING_THE_FILE.replace(HOLD_PATH, "w/a.md; w/b.md")
+
+_EDGE_ROWS = {
+    "reply-between-differing-text": (
+        [_asst("a"), _human("h"), _asst("w")],
+        [_announce("d-0", "a", _OTHER_BLOCK)],
+        [_file_ask("file-0", "w")],
+        [],
+        ["d-0", "file-0"],
+        {"file-0": ("unannounced",)},
+    ),
+    "differing-text-same-exchange": (
+        [_asst("a"), _asst("w")],
+        [_announce("d-0", "a", _OTHER_BLOCK)],
+        [_file_ask("file-0", "w")],
+        [],
+        ["d-0", "file-0"],
+        {"file-0": ()},
+    ),
+    "dot-slash-path-matches": (
+        [_asst("a"), _asst("w")],
+        [_announce("d-0", "a", _DOT_BLOCK)],
+        [_file_ask("file-0", "w", "w/a.md", _DOT_BLOCK)],
+        [],
+        ["file-0"],
+        {"file-0": ()},
+    ),
+    "candidate-uuid-missing-from-index": (
+        [_asst("w")],
+        [_announce("d-0", "zz")],
+        [_file_ask("file-0", "w")],
+        [],
+        ["d-0", "file-0"],
+        {"file-0": ("unannounced",)},
+    ),
+    "file-ask-uuid-missing-from-index": (
+        [_asst("a")],
+        [_announce("d-0", "a")],
+        [_file_ask("file-0", "zz")],
+        [],
+        ["d-0", "file-0"],
+        {"file-0": ("unannounced",)},
+    ),
+    "one-candidate-naming-two-paths": (
+        [_asst("a"), _asst("w1"), _asst("w2")],
+        [_announce("d-0", "a", _TWO_PATH_BLOCK)],
+        [
+            _file_ask("file-0", "w1", "w/a.md", _TWO_PATH_BLOCK),
+            _file_ask("file-1", "w2", "w/b.md", _TWO_PATH_BLOCK),
+        ],
+        [],
+        ["file-0", "file-1"],
+        {"file-0": (), "file-1": ()},
+    ),
+    "two-file-asks-one-open-candidate": (
+        [_asst("a"), _asst("w1"), _asst("w2")],
+        [_announce("d-0", "a")],
+        [_file_ask("file-0", "w1"), _file_ask("file-1", "w2")],
+        [],
+        ["file-0", "file-1"],
+        {"file-0": (), "file-1": ()},
+    ),
+    "file-ask-without-source-path": (
+        [_asst("a"), _asst("w")],
+        [_announce("d-0", "a")],
+        [
+            AskEvidence(
+                "file-0",
+                "file",
+                BLOCK_NAMING_THE_FILE,
+                record_uuid="w",
+                source_path=None,
+            )
+        ],
+        [],
+        ["d-0", "file-0"],
+        {"file-0": ("unannounced",)},
+    ),
+    "answered-and-open-equal-in-one-slot": (
+        [_asst("a"), _asst("b"), _asst("w")],
+        [_announce("d-0", "a")],
+        [_file_ask("file-0", "w")],
+        [_announce("ans-0", "b")],
+        [],
+        {},
+    ),
+    "two-assistant-records-share-a-uuid": (
+        # D-1: index keeps the later position of "s" (record 2), in the same exchange as "w".
+        # A person's reply as the later holder of a shared uuid is the excluded case; the
+        # record-type test of Task 5 guards it.
+        [_asst("s"), _human("h"), _asst("s"), _asst("w")],
+        [_announce("d-0", "s")],
+        [_file_ask("file-0", "w")],
+        [],
+        ["file-0"],
+        {"file-0": ()},
+    ),
+    "candidate-and-file-ask-on-one-record": (
+        [_asst("a")],
+        [_announce("d-0", "a")],
+        [_file_ask("file-0", "a")],
+        [],
+        ["file-0"],
+        {"file-0": ()},
+    ),
+}
+
+
+@pytest.mark.parametrize("row", list(_EDGE_ROWS))
+def test_pinned_matching_edges(row):
+    records, asks, files, answered, want_ids, want_quality = _EDGE_ROWS[row]
+    kept, quality = _dedupe_checked(asks, files, answered, records)
+    assert kept == want_ids
+    assert quality == want_quality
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
