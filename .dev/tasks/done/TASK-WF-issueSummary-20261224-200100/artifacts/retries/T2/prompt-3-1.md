783eabeef3d6af5bb739b71791e4ad0956c426bc
Review one task for spec compliance.

Task brief: ## Task 2: Stop the decision ledger recording one question twice around a background notice

Depends on: Task 1

In `src/superclaude/cli/asks/decision_ingest.py`:

- `_all_asks` starts a new piece at every `_is_human_reply` record. Split with `_ends_exchange` instead, and leave a `<task-notification>` record out of every piece (kept in a piece, `_marker_asks` would treat it as the reply that settles a marker ask and lose the question).
- `_repeats_pending` compares a marker only with pending marker views. Compare it with pending dispatch views too, so a printed copy read after its shell ask was recorded adds nothing. Use the sweep's own copy rule: move the test inside `is_copy` (whole normalised block when the marker has field lines, else the first line key) into one function in `sweep/asks.py` that both call. A dispatch ask whose question could not be read exactly (quality `unparsed`) never hides a marker; keep that flag in its pending view in the cursor. Its person-reply check uses `_ends_exchange`.

`_settle` and `_settled_by` stay as they are.

Covers: REQ-1700001, REQ-1700002

Acceptance criteria:
T2.AC1 A test in `tests/asks/test_decision_cursor.py`: a Bash ask and its receipt, a `<task-notification>` record and the printed `DECISION NEEDED:` copy in one read record exactly one `asked` event, the Bash ask's. It fails on the unchanged code; that output is saved in `./artifacts/t2-before.log`.
T2.AC2 The same records with the ask in one read and the notice and copy in the next also record one event; this fails on the unchanged code too.
T2.AC3 A person's reply between the two copies, a copy with different words, and an `unparsed` dispatch ask each still give two events. A marker ask before a notice with nothing repeating it is recorded once.
T2.AC4 The existing tests of `tests/asks` pass; the caller `src/superclaude/cli/asks/module.py` needs no change.
T2.AC5 Start state: none, launch path unchanged: src/superclaude/cli/asks/module.py:306
(The plan is /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100/TASK-WF-issueSummary-20261224-200100.md; `./artifacts/` is under /home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-200100.)
Global constraints: ## Constraints

- Change only question splitting, question-file joining and reply reading. No change to the decision ledger's record format, ask ids, payload hashes, delivery, or the Decide code (issue 1685 works there). The reader's own cursor file may hold one more field.
- `MACHINE_PREFIXES` and `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` stay as they are.
- Known limit, left for a follow-up issue and not one of the three cases: a printed `DECISION NEEDED:` question and a selection ask are settled exactly as today, so a later background notice still drops a printed one.
- A Bash `orchestration ask` found answered in a transcript is never recorded as `answered` in the decision ledger (existing test `test_a_dispatch_result_is_reported_as_settled_but_never_answers`).
- When in doubt whether a text is an answer, the question stays open: a receipt, a failure, a background notice, a timeout, empty text or an Orca notice answers nothing.
- No paid run and no `--paid-run`. Never run `superclaude install` or copy files into `~/.claude`.


Start sha: 783eabeef3d6af5bb739b71791e4ad0956c426bc
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/asks/decision_ingest.py b/src/superclaude/cli/asks/decision_ingest.py
index b15166782..d9f68ed69 100644
--- a/src/superclaude/cli/asks/decision_ingest.py
+++ b/src/superclaude/cli/asks/decision_ingest.py
@@ -79,6 +79,8 @@ from superclaude.cli.sweep.asks import (
     AskEvidence,
     _bash_answers,
     _blocks,
+    _copy_test,
+    _ends_exchange,
     _is_human_reply,
     _marker_key,
     _result_text,
@@ -808,18 +810,22 @@ def _json_records(data: bytes) -> list[dict[str, Any]]:
 def _all_asks(records: list[dict[str, Any]], session: str) -> list[Any]:
     """Every ask in ``records``, open or already settled (``detect_asks`` reports open ones only).
 
-    The records are cut at each person-looking reply and the tool results are left out, so in
-    each piece nothing settles an ask: a person's reply is the first record of the next piece, and
-    a result is no longer there to answer a selection or Dispatch ask. A marker line that repeats a
-    Bash ask is still one ask when both lie in one piece, as in the detector.
+    The records are cut at each person's reply and the tool results are left out, so in each
+    piece nothing settles an ask: a person's reply is the first record of the next piece, and a
+    result is no longer there to answer a selection or Dispatch ask. A background job notice is
+    left out too: nobody wrote it. A marker line that repeats a Bash ask is still one ask when
+    both lie in one piece, as in the detector; ``_repeats_pending`` covers a printed copy read
+    after its Bash ask.
 
-    shortcut: a marker and the Bash ask it repeats that fall in two different reads are two asks
-    here; upgrade by carrying the open exchange's Bash questions in the cursor.
+    shortcut: a marker read before the Bash ask it repeats, or a question file and its Bash ask
+    in two different reads, are two asks here; upgrade by keeping those in the cursor too.
     """
     pieces: list[list[dict[str, Any]]] = [[]]
     for record in records:
-        if _is_human_reply(record):
+        if _ends_exchange(record):
             pieces.append([record])
+        elif _is_human_reply(record):
+            continue  # a job notice: in a piece it would settle a marker ask
         elif not any(b.get("type") == "tool_result" for b in _blocks(record)):
             pieces[-1].append(record)
     return [a for piece in pieces for a in detect_asks(piece, session, parse_time)]
@@ -883,6 +889,9 @@ def _build(ask: Any, records: list[dict[str, Any]], session: str) -> tuple[dict,
         ],
         "multi_select": bool(ask.multi_select),
     }
+    if ask.kind == "dispatch":
+        # a printed copy of this question is dropped only while this is true
+        view["hides_copy"] = "unparsed" not in ask.quality
     if ask.kind == "selection":
         view["questions"] = _raw_questions(records, ask.tool_use_id)
     return payload, view
@@ -891,16 +900,18 @@ def _build(ask: Any, records: list[dict[str, Any]], session: str) -> tuple[dict,
 def _repeats_pending(
     ask: Any, pending: list[dict[str, Any]], usable: list[dict[str, Any]]
 ) -> bool:
-    """True when a marker ``ask`` only repeats a marker view that the cursor still holds pending.
-
-    A person's reply before the ask's own record in this batch makes it a new question again. The
-    question is compared by ``_marker_key`` on both sides; a view always carries its raw question,
-    so there is no ``payload_hash`` fallback (issue 1452, owner ruling D1).
-
-    shortcut: the guard sees a person's reply only inside the current batch, so a question mark
-    reply or a machine record reply in an earlier read keeps the old view pending, and ``_settle``
-    and this guard also differ on a question mark reply inside the batch (see ``_settle``); carry
-    the last reply in the cursor if a real transcript shows it.
+    """True when a marker ``ask`` only repeats a view that the cursor still holds pending.
+
+    A person's reply before the ask's own record in this batch makes it a new question again. A
+    marker view is compared by ``_marker_key``; a Dispatch view by the detector's copy rule, and
+    only while its ``hides_copy`` is true. A view always carries its raw question, so there is no
+    ``payload_hash`` fallback (issue 1452, owner ruling D1).
+
+    shortcut: for a marker view the guard sees a person's reply only inside the current batch, so
+    a question mark reply or a machine record reply in an earlier read keeps the old view pending,
+    and ``_settle`` and this guard also differ on a question mark reply inside the batch (see
+    ``_settle``); carry the last reply in the cursor if a real transcript shows it. A Dispatch
+    view carries an earlier read's reply in ``hides_copy``.
     shortcut: ``record_scan`` and the forward reader write rows from different earliest copies, so
     one question can still get two rows; give the sweep copy's id to the reader if that shows up.
     """
@@ -910,17 +921,21 @@ def _repeats_pending(
     if not key[0]:
         return False
     at = _position(usable, ask.ask_id)
-    if at < 0 or any(_is_human_reply(r) for r in usable[:at]):
+    if at < 0 or any(_ends_exchange(r) for r in usable[:at]):
         return False
-    return any(
-        v["kind"] == "marker"
-        and isinstance(v.get("question"), str)
-        and _marker_key(
-            AskEvidence(ask_id=v["ask_id"], kind="marker", question=v["question"])
-        )
-        == key
-        for v in pending
-    )
+    same = _copy_test(ask.question)
+    for v in pending:
+        if not isinstance(v.get("question"), str):
+            continue
+        if v["kind"] == "marker":
+            held = AskEvidence(
+                ask_id=v["ask_id"], kind="marker", question=v["question"]
+            )
+            if _marker_key(held) == key:
+                return True
+        elif v["kind"] == "dispatch" and v.get("hides_copy") and same(v["question"]):
+            return True
+    return False
 
 
 def _settled_by(ask: Any, records: list[dict[str, Any]]) -> str | None:
@@ -1195,12 +1210,18 @@ class ForwardReader:
         ]
         out.answers += [e for e in settled if e["event"] == "answered"]
         out.flags += [e for e in events if e["event"] == "flagged"]
+        # a reply ending in "?" keeps the ask pending, but a later printed copy is a new question
+        last_reply = max(
+            (i for i, r in enumerate(usable) if _ends_exchange(r)), default=-1
+        )
         self.entries[key] = {
             "inode": info.st_ino,
             "offset": start + cut,
             "anchor": anchor,
             "pending": [
-                v
+                {**v, "hides_copy": False}
+                if v.get("hides_copy") and last_reply > _position(usable, v["ask_id"])
+                else v
                 for v in views
                 if (
                     v["kind"] == "selection"
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 9578abb0f..982e9ac92 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -843,6 +843,25 @@ def has_human_reply(parsed: list[object]) -> bool:
     return any(_ends_exchange(r) for r in parsed if _usable(r))
 
 
+def _copy_test(marker: str) -> Callable[[str], bool]:
+    """Whether a Bash ask's question is the one the marker question ``marker`` repeats.
+
+    A marker with field lines repeats only an equal whole block; a bare legacy marker keeps the
+    first-line rule (issue 1118: "Use A" must not hide "Use A or B?")."""
+    whole = _norm_block(marker) if _has_fields(marker) else None
+    key = _first_line_key(marker)
+
+    def same(asked: str) -> bool:
+        asked = _strip_marker(asked)
+        if whole is not None:
+            full = _norm_block(asked)
+            return bool(full) and full == whole
+        first = _first_line_key(asked)
+        return bool(first) and first == key
+
+    return same
+
+
 def detect_asks(
     parsed: list[object], session_id: str, parse_time: ParseTime
 ) -> tuple[AskEvidence, ...]:
@@ -858,29 +877,15 @@ def detect_asks(
     # with the same wording is its own ask.
     index = {r["uuid"]: k for k, r in enumerate(records)}
     # A question that could not be read exactly (unbalanced quote, substitution) never hides a marker.
-    bash = [
-        (
-            k,
-            _first_line_key(_strip_marker(q)),
-            _norm_block(_strip_marker(q)),
-        )
-        for k, q, unparsed in _bash_questions(records)
-        if not unparsed
-    ]
+    bash = [(k, q) for k, q, unparsed in _bash_questions(records) if not unparsed]
 
     def is_copy(ask: AskEvidence) -> bool:
         m = index.get(ask.record_uuid)
         if m is None:
             return False
-        key = _first_line_key(ask.question)
-        # a block with field lines is a copy only of an equal whole block; a bare legacy marker keeps
-        # the first-line rule (issue 1118: "Use A" must not hide "Use A or B?")
-        whole = _norm_block(ask.question) if _has_fields(ask.question) else None
-        for b, q, full in bash:
-            if whole is not None:
-                if not full or full != whole:
-                    continue
-            elif not q or q != key:
+        same = _copy_test(ask.question)
+        for b, q in bash:
+            if not same(q):
                 continue
             low, high = sorted((m, b))
             if not any(_ends_exchange(r) for r in records[low + 1 : high]):
diff --git a/tests/asks/test_decision_cursor.py b/tests/asks/test_decision_cursor.py
index 58f8d6f12..372f2ca51 100644
--- a/tests/asks/test_decision_cursor.py
+++ b/tests/asks/test_decision_cursor.py
@@ -1430,3 +1430,111 @@ def test_a_later_reply_in_a_later_tick_settles_the_old_pending_view_after_a_skip
     assert [e["ask_id"] for e in flags_of(world.w1_file, "unverified_source")] == [old]
     assert pending_ids(world, tmp_path, tape) == []  # the reply settled it
     assert [e["ask_id"] for e in asked_events(world.w1_file)] == [old]
+
+
+# ------------------------------------- one question around a background job notice (issue 1700)
+
+NOTICE = "<task-notification>\n<status>completed</status>\n</task-notification>"
+
+
+def bash_ask(question: str, quote: str = "'") -> list[dict]:
+    command = f"orca orchestration ask --question {quote}{question}{quote}"
+    return [
+        tm.uses("d1", "toolu_dsp", "Bash", {"command": command}, 1),
+        tm.returns("u1", "toolu_dsp", "Question msg_1 sent.", 2),
+    ]
+
+
+def recorded(world, tmp_path, *reads: list[dict]) -> list[str]:
+    """The kinds of the ``asked`` events after one tick for each read."""
+    tape = tape_path(world, tmp_path)
+    for records in reads:
+        put(tape, *records)
+        tick(world, tmp_path, tape)
+    return [e["kind"] for e in asked_events(world.w1_file)]
+
+
+@pytest.mark.stand_in
+@pytest.mark.parametrize("split", [False, True], ids=["one-read", "two-reads"])
+def test_a_notice_between_an_ask_and_its_printed_copy_records_one_question(
+    world, tmp_path, split
+):
+    after = [tm.person("n1", NOTICE, 3), tm.says("a1", "Use A or B?", 4)]
+    ask = bash_ask("Use A or B?")
+    reads = [ask, after] if split else [[*ask, *after]]
+    assert recorded(world, tmp_path, *reads) == ["dispatch"]
+
+
+@pytest.mark.stand_in
+@pytest.mark.parametrize("split", [False, True], ids=["one-read", "two-reads"])
+@pytest.mark.parametrize(
+    ("asked", "quote", "between", "printed"),
+    [
+        ("Use A or B?", "'", "Ask me again.", "Use A or B?"),
+        ("Use A or B?", "'", "Why?", "Use A or B?"),
+        ("Use A or B?", "'", NOTICE, "Use C or D?"),
+        ("Use A or B? $HOME", '"', NOTICE, "Use A or B? $HOME"),
+    ],
+    ids=["persons-reply", "persons-question", "other-words", "unparsed-ask"],
+)
+def test_two_real_questions_stay_two(
+    world, tmp_path, split, asked, quote, between, printed
+):
+    after = [tm.person("n1", between, 3), tm.says("a1", printed, 4)]
+    ask = bash_ask(asked, quote)
+    reads = [ask, after] if split else [[*ask, *after]]
+    assert recorded(world, tmp_path, *reads) == ["dispatch", "marker"]
+
+
+def test_a_printed_question_before_a_notice_is_still_recorded_once(world, tmp_path):
+    said = tm.says("a1", "Use A or B?", 1)
+    assert recorded(world, tmp_path, [said, tm.person("n1", NOTICE, 2)]) == ["marker"]
+
+
+@pytest.mark.stand_in
+@pytest.mark.parametrize("reply", ["Why?", "Ask me again."])
+def test_a_reply_read_before_the_printed_copy_keeps_two_questions(
+    world, tmp_path, reply
+):
+    ask = bash_ask("Use A or B?")
+    reads = [[*ask, tm.person("n1", reply, 3)], [tm.says("a1", "Use A or B?", 4)]]
+    assert recorded(world, tmp_path, *reads) == ["dispatch", "marker"]
+
+
+@pytest.mark.stand_in
+def test_a_notice_read_with_the_ask_still_lets_the_later_copy_match(world, tmp_path):
+    ask = bash_ask("Use A or B?")
+    reads = [[*ask, tm.person("n1", NOTICE, 3)], [tm.says("a1", "Use A or B?", 4)]]
+    assert recorded(world, tmp_path, *reads) == ["dispatch"]
+
+
+@pytest.mark.stand_in
+def test_the_saved_shell_question_holds_one_more_field(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+
+    def extra() -> dict:
+        views = cursor_entry(world, tmp_path, tape)["pending"]
+        held = {v["kind"]: v for v in views}
+        added = held["dispatch"].keys() - held["marker"].keys()
+        return {name: held["dispatch"][name] for name in added}
+
+    put(tape, tm.says("a1", "Approve the plan?", 0), *bash_ask("Use A or B?"))
+    tick(world, tmp_path, tape)
+    assert extra() == {"hides_copy": True}
+    put(tape, tm.person("n1", "Why?", 3))
+    tick(world, tmp_path, tape)
+    assert extra() == {"hides_copy": False}
+
+
+@pytest.mark.stand_in
+def test_a_failed_write_does_not_save_the_reply_it_did_not_record(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    other = tape_path(world, tmp_path, world.w2)
+    put(tape, *bash_ask("Use A or B?"))
+    tick(world, tmp_path, tape)
+    put(tape, tm.says("a1", "Use A or B?", 3), tm.person("n1", "Ask me again.", 4))
+    put(other, tm.says("a2", "Skip the test?", 5))
+    with locked(world.w1_file, lock_name=LOCK_NAME):
+        tick(world, tmp_path, [tape, other], lock_timeout=0.2)
+    tick(world, tmp_path, tape)
+    assert [e["kind"] for e in asked_events(world.w1_file)] == ["dispatch"]


Codegraph context
index_state: fresh
checked_at: 2026-12-24T20:04:21Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1700
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1700
call codegraph only when index_state: fresh, never to widen scope
Dependents of changed symbols outside the task's files: detect_asks is called by src/superclaude/cli/sweep/probes.py:1110; ForwardReader is constructed at src/superclaude/cli/asks/module.py:306; neither call changed. _all_asks, _build and _repeats_pending are called only inside decision_ingest.py.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/cli/asks/decision_ingest.py b/src/superclaude/cli/asks/decision_ingest.py
index 1329d132a..d9f68ed69 100644
--- a/src/superclaude/cli/asks/decision_ingest.py
+++ b/src/superclaude/cli/asks/decision_ingest.py
@@ -814,7 +814,8 @@ def _all_asks(records: list[dict[str, Any]], session: str) -> list[Any]:
     piece nothing settles an ask: a person's reply is the first record of the next piece, and a
     result is no longer there to answer a selection or Dispatch ask. A background job notice is
     left out too: nobody wrote it. A marker line that repeats a Bash ask is still one ask when
-    both lie in one piece, as in the detector; ``_repeats_pending`` covers a later read.
+    both lie in one piece, as in the detector; ``_repeats_pending`` covers a printed copy read
+    after its Bash ask.
 
     shortcut: a marker read before the Bash ask it repeats, or a question file and its Bash ask
     in two different reads, are two asks here; upgrade by keeping those in the cursor too.
@@ -887,8 +888,10 @@ def _build(ask: Any, records: list[dict[str, Any]], session: str) -> tuple[dict,
             {"label": label, "description": desc} for label, desc in ask.options
         ],
         "multi_select": bool(ask.multi_select),
-        "unparsed": "unparsed" in ask.quality,
     }
+    if ask.kind == "dispatch":
+        # a printed copy of this question is dropped only while this is true
+        view["hides_copy"] = "unparsed" not in ask.quality
     if ask.kind == "selection":
         view["questions"] = _raw_questions(records, ask.tool_use_id)
     return payload, view
@@ -901,13 +904,14 @@ def _repeats_pending(
 
     A person's reply before the ask's own record in this batch makes it a new question again. A
     marker view is compared by ``_marker_key``; a Dispatch view by the detector's copy rule, and
-    one whose question could not be read exactly hides nothing. A view always carries its raw
-    question, so there is no ``payload_hash`` fallback (issue 1452, owner ruling D1).
-
-    shortcut: the guard sees a person's reply only inside the current batch, so a question mark
-    reply or a machine record reply in an earlier read keeps the old view pending, and ``_settle``
-    and this guard also differ on a question mark reply inside the batch (see ``_settle``); carry
-    the last reply in the cursor if a real transcript shows it.
+    only while its ``hides_copy`` is true. A view always carries its raw question, so there is no
+    ``payload_hash`` fallback (issue 1452, owner ruling D1).
+
+    shortcut: for a marker view the guard sees a person's reply only inside the current batch, so
+    a question mark reply or a machine record reply in an earlier read keeps the old view pending,
+    and ``_settle`` and this guard also differ on a question mark reply inside the batch (see
+    ``_settle``); carry the last reply in the cursor if a real transcript shows it. A Dispatch
+    view carries an earlier read's reply in ``hides_copy``.
     shortcut: ``record_scan`` and the forward reader write rows from different earliest copies, so
     one question can still get two rows; give the sweep copy's id to the reader if that shows up.
     """
@@ -929,9 +933,8 @@ def _repeats_pending(
             )
             if _marker_key(held) == key:
                 return True
-        elif v["kind"] == "dispatch" and not (v.get("unparsed") or v.get("replied")):
-            if same(v["question"]):
-                return True
+        elif v["kind"] == "dispatch" and v.get("hides_copy") and same(v["question"]):
+            return True
     return False
 
 
@@ -1187,15 +1190,6 @@ class ForwardReader:
                 ref = ask_id.split(":", 2)[-1]
                 events.append(_flag("unresolved_worktree", ask_id, ref, state.stamp))
         views = [*pending, *(view for _, _, view, _ in built)]
-        # after a person's reply a printed copy of a Dispatch ask is a new question, also when
-        # the reply ends in "?" and the ask stays pending
-        replied = max(
-            (i for i, r in enumerate(usable) if _ends_exchange(r)), default=-1
-        )
-        for view in views:
-            if view["kind"] == "dispatch":
-                if replied > _position(usable, view["ask_id"]):
-                    view["replied"] = True
         settled, waiting = _settle(
             usable, views, session=session, transcript=key, at=state.stamp
         )
@@ -1216,12 +1210,18 @@ class ForwardReader:
         ]
         out.answers += [e for e in settled if e["event"] == "answered"]
         out.flags += [e for e in events if e["event"] == "flagged"]
+        # a reply ending in "?" keeps the ask pending, but a later printed copy is a new question
+        last_reply = max(
+            (i for i, r in enumerate(usable) if _ends_exchange(r)), default=-1
+        )
         self.entries[key] = {
             "inode": info.st_ino,
             "offset": start + cut,
             "anchor": anchor,
             "pending": [
-                v
+                {**v, "hides_copy": False}
+                if v.get("hides_copy") and last_reply > _position(usable, v["ask_id"])
+                else v
                 for v in views
                 if (
                     v["kind"] == "selection"
diff --git a/tests/asks/test_decision_cursor.py b/tests/asks/test_decision_cursor.py
index 2a2fbe2bc..372f2ca51 100644
--- a/tests/asks/test_decision_cursor.py
+++ b/tests/asks/test_decision_cursor.py
@@ -1499,3 +1499,42 @@ def test_a_reply_read_before_the_printed_copy_keeps_two_questions(
     ask = bash_ask("Use A or B?")
     reads = [[*ask, tm.person("n1", reply, 3)], [tm.says("a1", "Use A or B?", 4)]]
     assert recorded(world, tmp_path, *reads) == ["dispatch", "marker"]
+
+
+@pytest.mark.stand_in
+def test_a_notice_read_with_the_ask_still_lets_the_later_copy_match(world, tmp_path):
+    ask = bash_ask("Use A or B?")
+    reads = [[*ask, tm.person("n1", NOTICE, 3)], [tm.says("a1", "Use A or B?", 4)]]
+    assert recorded(world, tmp_path, *reads) == ["dispatch"]
+
+
+@pytest.mark.stand_in
+def test_the_saved_shell_question_holds_one_more_field(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+
+    def extra() -> dict:
+        views = cursor_entry(world, tmp_path, tape)["pending"]
+        held = {v["kind"]: v for v in views}
+        added = held["dispatch"].keys() - held["marker"].keys()
+        return {name: held["dispatch"][name] for name in added}
+
+    put(tape, tm.says("a1", "Approve the plan?", 0), *bash_ask("Use A or B?"))
+    tick(world, tmp_path, tape)
+    assert extra() == {"hides_copy": True}
+    put(tape, tm.person("n1", "Why?", 3))
+    tick(world, tmp_path, tape)
+    assert extra() == {"hides_copy": False}
+
+
+@pytest.mark.stand_in
+def test_a_failed_write_does_not_save_the_reply_it_did_not_record(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    other = tape_path(world, tmp_path, world.w2)
+    put(tape, *bash_ask("Use A or B?"))
+    tick(world, tmp_path, tape)
+    put(tape, tm.says("a1", "Use A or B?", 3), tm.person("n1", "Ask me again.", 4))
+    put(other, tm.says("a2", "Skip the test?", 5))
+    with locked(world.w1_file, lock_name=LOCK_NAME):
+        tick(world, tmp_path, [tape, other], lock_timeout=0.2)
+    tick(world, tmp_path, tape)
+    assert [e["kind"] for e in asked_events(world.w1_file)] == ["dispatch"]

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T2.AC3 at=src/superclaude/cli/asks/decision_ingest.py:932 anchor="A person's reply between the two copies, a copy with different words, and an `unparsed` dispatch ask each still give two events." chk=y,n,n,n family=dispatch-view-outlives-reply fix=Mark a pending dispatch view that a person's reply follows, let it hide nothing, and test the reply "Why?" first=A1 origin=new: A reply ending in "?" keeps the ask pending, and a printed copy read later is dropped, so two real questions give one event.
F2.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/asks/decision_ingest.py:1198 anchor="The reader's own cursor file may hold one more field." chk=n,n,n,y family=cursor-extra-fields fix=Use one saved key for both meanings, for example one "hides no copy" flag set when the question is unreadable and again when a person replies; the same key can carry the state F2.1 needs covers="may hold one more field" first=A2 origin=fix-induced: The reader's saved bookmark file now holds two new fields per open question, `unparsed` (`:890`) and `replied` (`:1198`).
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/asks/decision_ingest.py lines 817 900 901 903 911 927 1026 1031 1040 1143 1167 1168 1192 1213 1221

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
