e6faa7715732da48d07485f5747f70230ca1d8c7
Review one task for spec compliance.

Task brief: Task 6: Classify an ask as waiting on a person and deduplicate by id (depends on Task 5). Edit `src/superclaude/cli/sweep/classify.py`: add `_rule_terminal_ask` and register it in `RULES` (near line 346) after `fenced` and before `working`, so a worker with an open ask is never shown only as working or idle. It classifies the row as waiting with its own rule name `terminal_ask`, evidence naming the ask id, session and record time, and one entry per ask id (a session that also has an open Dispatch `question` with the same id yields one row). The row applies to every Orca terminal row and every session row, whether or not it has a Dispatch, and an ask settled only by evidence that answers its id (a matching answer, or the selection's own tool result) yields none, and an unrelated later user record does not settle it (M1). Edit `src/superclaude/cli/sweep/models.py` only if the row needs a field the tail field of Task 5 does not carry.
Acceptance criteria:
- T6.AC1: `uv run pytest tests/sweep/test_classify.py -q` passes with new cases: a no-Dispatch row with a marker ask is waiting by rule `terminal_ask`; the same ask seen on a Dispatch row and by polling is one row; a row with only a grey-suggestion-like text last line and no marker is not an ask.
- T6.AC2: The rule order test in `tests/sweep/test_classify.py` (the one that pins `RULES`) is updated for the new rule and passes.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): the row needed two new defaulted fields (`asks`, `ask_coverage_unknown` on `SessionRow` in models.py) because the tail field of Task 5 is not on the row; `classify_all` copies them from the joined tail. The rule sits directly after `waiting_signal` (before `working`), as the decision record's section 1.2 says (".dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/merged-requirements.md" 1.2); a row has one ask list, so a Dispatch row and its joined transcript are one row. Also in this diff, needed to keep other tests green and not extra scope: the `NEXT_INSPECTION` entry for the new rule in report.py and the `RULE_CLASS` entry in tests/sweep/test_report.py (both tests enumerate every rule). The diff also hardens `src/superclaude/cli/sweep/asks.py` (message, input and options shapes) with a new test, to close the minor finding F1.1 recorded by the Task 5 review. Evidence logs: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/t6-test.log` (all of tests/sweep) and `.../artifacts/t6-classify.log`.
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: e6faa7715732da48d07485f5747f70230ca1d8c7
Diff against the start snapshot: Tracked and new-file diff against the start snapshot (asks.py and test_asks.py were in the start snapshot, so their changes show too):
```diff
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
deleted file mode 100644
index 5027f60b8..000000000
--- a/src/superclaude/cli/sweep/asks.py
+++ /dev/null
@@ -1,223 +0,0 @@
-"""Open asks in the parsed tail of a worker transcript (issue 980).
-
-A pure function over records the sweep already holds: no file, no Orca call, no screen read.
-An ask exists only in two shapes (WORKER-CONTRACT.md WC-19 and S14):
-
-* ``marker``: a line that starts exactly ``DECISION NEEDED:`` in a text block of the last
-  assistant record that has text;
-* ``selection``: an ``AskUserQuestion`` tool use with no tool result after it.
-
-Typed input, the startup placeholder and grey suggestions are screen state and never reach a
-transcript, so they cannot match. Records of type ``api-request-blob`` carry copies of tool
-uses and results and have no ``uuid``; only ``assistant`` and ``user`` records with a ``uuid``
-are read, so a copy can neither mint an ask nor settle one.
-
-What settles an ask: a selection, only its own ``tool_result``; a marker ask, a later human
-user record (not a tool result, not an injected system record, not a bare nudge). Elapsed time
-and a later assistant record settle nothing; a later assistant record only sets ``moved_on``.
-The injected-prefix list is UNVERIFIED against a live capture (decision record, step C1b).
-"""
-
-from __future__ import annotations
-
-import re
-from collections.abc import Callable
-from datetime import datetime
-
-from .models import AskEvidence
-
-MARKER = "DECISION NEEDED:"
-_FENCE = re.compile(r"^\s{0,3}(```|~~~)")
-_ALIAS = re.compile(r"\[ask_id=([^\]\s]+)\]")
-# Injected user records (hooks, system reminders, interrupts) are not a person's reply.
-_INJECTED_PREFIXES = (
-    "<system-reminder>",
-    "<command-",
-    "<local-command",
-    "Stop hook feedback",
-    "[Request interrupted",
-    "Caveat:",
-)
-# A bare nudge does not answer a question.
-_NUDGES = frozenset({"continue", "go on", "keep going", "status", "?"})
-
-ParseTime = Callable[[object], "datetime | None"]
-
-
-def _blocks(record: dict) -> list[dict]:
-    content = (record.get("message") or {}).get("content")
-    if isinstance(content, str):
-        return [{"type": "text", "text": content}]
-    if isinstance(content, list):
-        return [b for b in content if isinstance(b, dict)]
-    return []
-
-
-def _usable(record: object) -> bool:
-    return (
-        isinstance(record, dict)
-        and record.get("type") in ("assistant", "user")
-        and isinstance(record.get("uuid"), str)
-        and bool(record["uuid"])
-    )
-
-
-def _text_of(record: dict) -> str:
-    return "\n".join(
-        b["text"]
-        for b in _blocks(record)
-        if b.get("type") == "text" and isinstance(b.get("text"), str)
-    )
-
-
-def _is_human_reply(record: dict) -> bool:
-    """A user record that is a person's own words: not a result, not injected, not a nudge."""
-    if record.get("type") != "user" or record.get("isMeta"):
-        return False
-    if any(b.get("type") == "tool_result" for b in _blocks(record)):
-        return False
-    text = _text_of(record).strip()
-    if not text or text.startswith(_INJECTED_PREFIXES):
-        return False
-    return text.lower().rstrip(".!") not in _NUDGES
-
-
-def _marker_lines(text_blocks: list[str]) -> list[tuple[int, int, str]]:
-    """``(block index, line index, rest of line)`` for each marker line outside a code fence."""
-    lines = [
-        (i, j, ln)
-        for i, t in enumerate(text_blocks)
-        for j, ln in enumerate(t.splitlines())
-    ]
-    fences = sum(1 for _, _, ln in lines if _FENCE.match(ln))
-    honour_fences = (
-        fences % 2 == 0
-    )  # an unbalanced fence is "unknown": relay, never hide
-    found: list[tuple[int, int, str]] = []
-    in_fence = False
-    for i, j, ln in lines:
-        if honour_fences and _FENCE.match(ln):
-            in_fence = not in_fence
-            continue
-        if in_fence or not ln.startswith(MARKER):
-            continue
-        found.append((i, j, ln[len(MARKER) :].strip()))
-    return found
-
-
-def _marker_asks(
-    records: list[dict], session_id: str, parse_time: ParseTime
-) -> list[AskEvidence]:
-    last = next(
-        (
-            k
-            for k in range(len(records) - 1, -1, -1)
-            if records[k]["type"] == "assistant" and _text_of(records[k]).strip()
-        ),
-        None,
-    )
-    if last is None:
-        return []
-    record = records[last]
-    # A later person's reply settles the ask; a bare nudge, a tool result or an injected
-    # record does not.
-    if any(_is_human_reply(r) for r in records[last + 1 :]):
-        return []
-    moved_on = any(r["type"] == "assistant" for r in records[last + 1 :])
-    blocks = [
-        b["text"]
-        for b in _blocks(record)
-        if b.get("type") == "text" and isinstance(b.get("text"), str)
-    ]
-    marks = _marker_lines(blocks)
-    asks: list[AskEvidence] = []
-    for n, (i, j, rest) in enumerate(marks):
-        lines = blocks[i].splitlines()
-        end = len(lines)
-        for i2, j2, _ in marks[n + 1 :]:
-            if i2 == i:
-                end = j2
-            break
-        body = "\n".join([rest, *lines[j + 1 : end]]).strip()
-        alias = _ALIAS.search(lines[j])
-        asks.append(
-            AskEvidence(
-                ask_id=f"ask1:{session_id}:rec:{record['uuid']}#{n}",
-                kind="marker",
-                question=body,
-                record_uuid=record["uuid"],
-                record_ts=parse_time(record.get("timestamp")),
-                moved_on=moved_on,
-                alias=alias.group(1) if alias else None,
-            )
-        )
-    return asks
-
-
-def _selection_asks(
-    records: list[dict], session_id: str, parse_time: ParseTime
-) -> list[AskEvidence]:
-    answered = {
-        b.get("tool_use_id")
-        for r in records
-        if r["type"] == "user"
-        for b in _blocks(r)
-        if b.get("type") == "tool_result"
-    }
-    asks: list[AskEvidence] = []
-    for k, record in enumerate(records):
-        if record["type"] != "assistant":
-            continue
-        for b in _blocks(record):
-            tid = b.get("id")
-            if (
-                b.get("type") != "tool_use"
-                or b.get("name") != "AskUserQuestion"
-                or not isinstance(tid, str)
-                or tid in answered
-            ):
-                continue
-            questions = (b.get("input") or {}).get("questions")
-            questions = questions if isinstance(questions, list) else []
-            texts: list[str] = []
-            options: list[tuple[str, str]] = []
-            multi = False
-            for q in questions:
-                if not isinstance(q, dict):
-                    continue
-                if isinstance(q.get("question"), str):
-                    texts.append(q["question"])
-                multi = multi or bool(q.get("multiSelect"))
-                for o in q.get("options") or []:
-                    if isinstance(o, dict) and isinstance(o.get("label"), str):
-                        desc = o.get("description")
-                        options.append(
-                            (o["label"], desc if isinstance(desc, str) else "")
-                        )
-            asks.append(
-                AskEvidence(
-                    ask_id=f"ask1:{session_id}:tu:{tid}",
-                    kind="selection",
-                    question="\n".join(texts),
-                    options=tuple(options),
-                    record_uuid=record["uuid"],
-                    tool_use_id=tid,
-                    record_ts=parse_time(record.get("timestamp")),
-                    moved_on=any(r["type"] == "assistant" for r in records[k + 1 :]),
-                    multi_select=multi,
-                )
-            )
-    return asks
-
-
-def detect_asks(
-    parsed: list[object], session_id: str, parse_time: ParseTime
-) -> tuple[AskEvidence, ...]:
-    """The open asks in ``parsed`` (the tail's records, oldest first), in record order."""
-    records = [r for r in parsed if _usable(r)]
-    asks = _selection_asks(records, session_id, parse_time) + _marker_asks(
-        records, session_id, parse_time
-    )
-    return tuple(
-        sorted(asks, key=lambda a: (a.record_ts is None, a.record_ts, a.ask_id))
-    )
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index 8dc639b70..55bb3cdd0 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -249,6 +249,29 @@ def _rule_waiting_signal(row: SessionRow, ctx: SweepContext) -> Classification |
     return None
 
 
+def _rule_terminal_ask(row: SessionRow, ctx: SweepContext) -> Classification | None:
+    """An open ask in the transcript tail (WORKER-CONTRACT.md S14): the worker waits on a person.
+
+    It applies to every row with a readable tail, with or without a Dispatch, and sits before
+    ``working`` so an ask is never shown as only working or idle. Its evidence names each ask id,
+    the session and the record time; the report groups rows by ask id.
+    """
+    if not row.asks or row.transcript_readable is False:
+        return None
+    parts = []
+    for ask in row.asks:
+        when = (
+            ask.record_ts.isoformat() if ask.record_ts is not None else "time unknown"
+        )
+        moved = "; the worker moved on" if ask.moved_on else ""
+        parts.append(
+            f"{ask.kind} ask {ask.ask_id} in session {row.id} at {when}{moved}"
+        )
+    return _classification(
+        C_WAITING, "terminal_ask", "open " + "; open ".join(parts), "a"
+    )
+
+
 def _rule_working(row: SessionRow, ctx: SweepContext) -> Classification | None:
     # The four conditions of DESIGN 7.2 (SP-24), with the names captured from a running
     # worker on 2026-11-16: projection.liveness.verdict "live", projection.outcome
@@ -348,6 +371,7 @@ RULES: tuple[Rule, ...] = (
     Rule("orca_exit_proof", _rule_orca_exit_proof),
     Rule("fenced", _rule_fenced),
     Rule("waiting_signal", _rule_waiting_signal),
+    Rule("terminal_ask", _rule_terminal_ask),
     Rule("working", _rule_working),
     Rule("finished", _rule_finished),
     Rule("idle", _rule_idle),
@@ -911,6 +935,10 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             lifecycle=_lifecycle(o),
             health=_health(contract),
             result=_result(contract),
+            asks=tail.asks if tail is not None else (),
+            ask_coverage_unknown=tail.ask_coverage_unknown
+            if tail is not None
+            else False,
         )
         forced = list(joins.forced.get(o.dispatch, ()))
         if o.dispatch in conflicts:
@@ -940,6 +968,8 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             row_id=f"transcript:{sid}",
             freshness=("stale" if stale else "fresh") if age_ok else "unknown",
             freshness_age_s=int((ctx.now - last).total_seconds()) if age_ok else None,
+            asks=tail.asks,
+            ask_coverage_unknown=tail.ask_coverage_unknown,
         )
         flags = _source_flags(inp.sources, None, tail.path)
         built.append((row, notes, flags, source))
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index b4ea2e5a0..06743b6f9 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -237,6 +237,10 @@ class SessionRow:
     admission: str = "unknown"
     evidence_packet: str = "unknown"
     tests_review: str | None = None
+    # Open asks read from this session's transcript tail (issue 980); empty for every row
+    # built without a readable tail. The ask id is the dedupe key across rows and channels.
+    asks: tuple[AskEvidence, ...] = ()
+    ask_coverage_unknown: bool = False
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index f14c67d1c..20e7749b3 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -66,6 +66,8 @@ NEXT_INSPECTION: dict[str, str] = {
     "fenced": "read the fencing evidence named in the row",
     "waiting_signal": "read what the Evidence cell names: the Orca agent-wait entry and the "
     "worker's last transcript lines, the contract, or the ready Task in Orca task-list",
+    "terminal_ask": "read the open ask in the worker's last transcript lines: the marker "
+    "line, or the selection with its options",
     "working": "read the worker's last transcript lines to confirm it is active",
     "finished": "read the worker's report file and its contract",
     "idle": "read the session's last transcript lines",
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
deleted file mode 100644
index 9cd3f925a..000000000
--- a/tests/sweep/test_asks.py
+++ /dev/null
@@ -1,235 +0,0 @@
-"""Open asks read from a transcript tail (issue 980, WORKER-CONTRACT.md WC-19 and S14).
-
-The transcript records here follow the shape read from a real transcript: an assistant record
-holds the ask, a user record holds its tool result, and ``api-request-blob`` copies carry no
-uuid (``.dev/tasks/.../artifacts/brainstorm/enrichment/transcript-evidence.md``).
-"""
-
-from __future__ import annotations
-
-import json
-from pathlib import Path
-
-import pytest
-
-from superclaude.cli.sweep.models import AskEvidence, TranscriptTail
-from superclaude.cli.sweep.probes import TRANSCRIPT_TAIL, read_transcript_tail
-
-SID = "11111111-2222-3333-4444-555555555555"
-_n = 0
-
-
-def _rec(kind: str, content, ts: str, **extra) -> dict:
-    global _n
-    _n += 1
-    return {
-        "type": kind,
-        "uuid": f"uuid-{_n:04d}",
-        "sessionId": SID,
-        "timestamp": ts,
-        "message": {"role": kind, "content": content},
-        **extra,
-    }
-
-
-def _text(kind: str, text: str, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
-    return _rec(kind, [{"type": "text", "text": text}], ts)
-
-
-def _selection(tid: str = "toolu_01", ts: str = "2026-12-02T10:00:00.000Z") -> dict:
-    block = {
-        "type": "tool_use",
-        "id": tid,
-        "name": "AskUserQuestion",
-        "input": {
-            "questions": [
-                {
-                    "question": "Push merge?",
-                    "header": "Push",
-                    "multiSelect": False,
-                    "options": [
-                        {"label": "Yes", "description": "push now"},
-                        {"label": "No", "description": "stay local"},
-                        {"label": "chat", "description": "talk first"},
-                    ],
-                }
-            ]
-        },
-    }
-    return _rec("assistant", [block], ts)
-
-
-def _result(tid: str, ts: str = "2026-12-02T10:05:00.000Z") -> dict:
-    return _rec(
-        "user",
-        [{"type": "tool_result", "tool_use_id": tid, "content": "ok"}],
-        ts,
-    )
-
-
-def _tail(tmp_path: Path, records: list[dict], pad: int = 0) -> TranscriptTail:
-    path = tmp_path / f"{SID}.jsonl"
-    lines = [json.dumps(r) for r in records]
-    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
-    if pad:
-        with path.open("a", encoding="utf-8") as handle:
-            filler = json.dumps(
-                {
-                    "type": "attachment",
-                    "sessionId": SID,
-                    "timestamp": "2026-12-02T10:09:00.000Z",
-                    "x": "p" * 1000,
-                }
-            )
-            handle.write((filler + "\n") * pad)
-    return read_transcript_tail(path)
-
-
-def test_marker_line_in_the_last_assistant_text_is_an_ask(tmp_path):
-    rec = _text(
-        "assistant",
-        "Done with the plan.\n\nDECISION NEEDED: Merge PR 12?\n- A: yes\n- B: no",
-    )
-    tail = _tail(tmp_path, [_text("user", "go"), rec])
-    assert len(tail.asks) == 1
-    ask = tail.asks[0]
-    assert isinstance(ask, AskEvidence) and ask.kind == "marker"
-    assert ask.question == "Merge PR 12?\n- A: yes\n- B: no"
-    assert ask.ask_id == f"ask1:{SID}:rec:{rec['uuid']}#0"
-    assert ask.record_uuid == rec["uuid"] and ask.record_ts is not None
-    assert not ask.moved_on and not tail.ask_coverage_unknown
-    # a second scan of the same bytes gives the same id
-    assert _tail(tmp_path, [_text("user", "go"), rec]).asks[0].ask_id == ask.ask_id
-
-
-@pytest.mark.parametrize(
-    "text",
-    [
-        "I will print DECISION NEEDED: later.",
-        "See the rule: `DECISION NEEDED:` ends a message.",
-        "  DECISION NEEDED: indented is not the start of the line",
-        "> DECISION NEEDED: quoted",
-        "decision needed: wrong case",
-        "merge the pull request",  # a grey-suggestion-like last text
-    ],
-)
-def test_words_that_merely_contain_the_marker_are_not_an_ask(tmp_path, text):
-    assert _tail(tmp_path, [_text("assistant", text)]).asks == ()
-
-
-def test_marker_inside_a_code_fence_is_not_an_ask_but_an_unbalanced_fence_is(tmp_path):
-    fenced = "Example:\n```\nDECISION NEEDED: not real\n```\nDone."
-    assert _tail(tmp_path, [_text("assistant", fenced)]).asks == ()
-    unbalanced = "```\nDECISION NEEDED: real, the fence never closes"
-    assert len(_tail(tmp_path, [_text("assistant", unbalanced)]).asks) == 1
-
-
-def test_two_marker_lines_in_one_record_get_two_ids(tmp_path):
-    rec = _text(
-        "assistant",
-        "DECISION NEEDED: first?\nDECISION NEEDED: second? [ask_id=alias-7]",
-    )
-    asks = _tail(tmp_path, [rec]).asks
-    assert [a.ask_id.rsplit("#", 1)[1] for a in asks] == ["0", "1"]
-    assert (
-        asks[0].question == "first?" and asks[1].question == "second? [ask_id=alias-7]"
-    )
-    assert asks[0].alias is None and asks[1].alias == "alias-7"
-
-
-def test_pending_selection_is_an_ask_with_options_in_order(tmp_path):
-    rec = _selection("toolu_77")
-    tail = _tail(tmp_path, [_text("user", "go"), rec])
-    ask = tail.asks[0]
-    assert ask.kind == "selection" and ask.question == "Push merge?"
-    assert ask.options == (
-        ("Yes", "push now"),
-        ("No", "stay local"),
-        ("chat", "talk first"),
-    )
-    assert ask.ask_id == f"ask1:{SID}:tu:toolu_77" and ask.tool_use_id == "toolu_77"
-
-
-def test_selection_is_settled_only_by_its_own_tool_result(tmp_path):
-    ask, other = _selection("toolu_A"), _selection("toolu_B")
-    # a result of another tool use leaves the ask open (M1)
-    tail = _tail(tmp_path, [ask, _result("toolu_OTHER")])
-    assert [a.tool_use_id for a in tail.asks] == ["toolu_A"]
-    # its own result settles it, however late
-    assert (
-        _tail(tmp_path, [ask, _result("toolu_A", "2026-12-02T11:45:00.000Z")]).asks
-        == ()
-    )
-    # only the answered one of two is settled
-    tail = _tail(tmp_path, [ask, other, _result("toolu_A")])
-    assert [a.tool_use_id for a in tail.asks] == ["toolu_B"]
-
-
-def test_unrelated_user_records_do_not_settle_a_marker_ask(tmp_path):
-    ask = _text("assistant", "DECISION NEEDED: ship it?")
-    nudge = _text("user", "continue")
-    other_result = _result("toolu_other")
-    system = _text("user", "<system-reminder>\nhook says hi\n</system-reminder>")
-    meta = _rec(
-        "user",
-        [{"type": "text", "text": "wake up"}],
-        "2026-12-02T10:01:00.000Z",
-        isMeta=True,
-    )
-    tail = _tail(tmp_path, [ask, nudge, other_result, system, meta])
-    assert [a.kind for a in tail.asks] == ["marker"]
-
-
-def test_a_later_human_reply_settles_a_marker_ask(tmp_path):
-    ask = _text("assistant", "DECISION NEEDED: ship it?")
-    assert _tail(tmp_path, [ask, _text("user", "yes, ship it")]).asks == ()
-
-
-def test_a_later_assistant_record_marks_the_ask_moved_on_but_keeps_it_open(tmp_path):
-    ask = _text("assistant", "DECISION NEEDED: ship it?")
-    work = _rec(
-        "assistant",
-        [{"type": "tool_use", "id": "t9", "name": "Bash", "input": {}}],
-        "2026-12-02T10:02:00.000Z",
-    )
-    ask_after = _tail(tmp_path, [ask, work]).asks[0]
-    assert ask_after.moved_on is True
-
-
-def test_api_request_blob_copies_neither_mint_nor_settle_an_ask(tmp_path):
-    ask = _selection("toolu_C")
-    blob_copy = {
-        "type": "api-request-blob",
-        "sessionId": SID,
-        "message": ask["message"],
-    }
-    blob_result = {
-        "type": "api-request-blob",
-        "sessionId": SID,
-        "message": {"content": [{"type": "tool_result", "tool_use_id": "toolu_C"}]},
-    }
-    tail = _tail(tmp_path, [ask, blob_copy, blob_result])
-    assert [a.tool_use_id for a in tail.asks] == [
-        "toolu_C"
-    ]  # one ask, not settled by the copy
-    only_blob = _tail(tmp_path, [_text("user", "go"), blob_copy])
-    assert only_blob.asks == ()  # a copy without a uuid mints nothing
-
-
-def test_ask_cut_off_by_the_first_line_drop_yields_no_ask_and_keeps_tail_incomplete(
-    tmp_path,
-):
-    rec = _selection("toolu_D")
-    pad = TRANSCRIPT_TAIL // 1000 + 50  # about 300 KiB of records after the ask
-    tail = _tail(tmp_path, [rec], pad=pad)
-    assert tail.tail_complete is False
-    assert tail.asks == ()
-    assert tail.ask_coverage_unknown is True  # "could not determine", never "no ask"
-
-
-def test_existing_constructors_keep_working_with_the_new_fields():
-    from datetime import datetime, timezone
-
-    now = datetime(2026, 12, 2, tzinfo=timezone.utc)
-    tail = TranscriptTail(Path("x.jsonl"), None, False, None, None, False, now, "p")
-    assert tail.asks == () and tail.ask_coverage_unknown is False
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 7e615f6b4..29b1a6825 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -37,6 +37,7 @@ from superclaude.cli.sweep.models import (
     CLASSES,
     PACKAGE_STATES,
     SAFE_VALUES,
+    AskEvidence,
     ContractRecord,
     OrcaObservation,
     PackageRecord,
@@ -177,6 +178,7 @@ def tail(
     complete: bool = True,
     readable: bool = True,
     mtime: datetime | None = None,
+    asks: tuple[AskEvidence, ...] = (),
 ) -> TranscriptTail:
     name = sid or "unnamed"
     return TranscriptTail(
@@ -188,6 +190,7 @@ def tail(
         tail_complete=complete,
         mtime=mtime if mtime is not None else (last or at(12)),
         project_key="key",
+        asks=asks,
     )
 
 
@@ -274,6 +277,17 @@ def assert_no_sp16(result) -> None:
 # ===========================================================================================
 
 
+def marker_ask(now: datetime, ask_id: str = "ask1:S:rec:u-1#0") -> AskEvidence:
+    """An open marker ask as the transcript reader yields it (issue 980)."""
+    return AskEvidence(
+        ask_id=ask_id,
+        kind="marker",
+        question="Merge PR 12?",
+        record_uuid="u-1",
+        record_ts=now - 10 * MINUTE,
+    )
+
+
 def _rule_cases(now: datetime) -> dict[str, tuple[SessionRow, str, str | None]]:
     # Rule 5 (working) holds the four conditions captured from a running worker on
     # 2026-11-16: liveness `live`, outcome `in_progress`, agentWait present and null.
@@ -317,6 +331,16 @@ def _rule_cases(now: datetime) -> dict[str, tuple[SessionRow, str, str | None]]:
             WAITING,
             "a",
         ),
+        "terminal_ask": (
+            row(
+                person_started=True,
+                transcript_readable=True,
+                last_activity=now - HOUR,
+                asks=(marker_ask(now),),
+            ),
+            WAITING,
+            "a",
+        ),
         "working": (row(orca=live_unwaiting), WORKING, None),
         "finished": (
             row(
@@ -353,6 +377,7 @@ RULE_NAMES = [
     "orca_exit_proof",
     "fenced",
     "waiting_signal",
+    "terminal_ask",
     "working",
     "finished",
     "idle",
@@ -1350,6 +1375,54 @@ def test_r2_b1_row_with_no_observable_start_never_joins_by_path_b(path_b):
 # ===========================================================================================
 
 
+def test_terminal_ask_without_a_dispatch_is_waiting_by_rule_terminal_ask(now):
+    """A person-started or unbound session with an open marker ask is not idle or active."""
+    ask = marker_ask(now)
+    s = tail("S", now - 10 * MINUTE, asks=(ask,))
+    result = run(sweep_input(now, transcripts=[s]), make_ctx(now))
+    c = by_id(result)["transcript:S"]
+    assert c.row.orca is None
+    assert (c.classification.class_name, c.classification.rule) == (
+        WAITING,
+        "terminal_ask",
+    )
+    assert c.classification.waiting_kind == "a"
+    assert ask.ask_id in c.classification.evidence
+    assert "in session S" in c.classification.evidence
+    assert (now - 10 * MINUTE).isoformat() in c.classification.evidence
+
+
+def test_the_same_ask_on_a_dispatch_row_and_by_polling_is_one_row(path_b):
+    """The Dispatch row and its joined transcript are one row, so one ask is one entry."""
+    now = at(12)
+    ask = marker_ask(now)
+    d1 = pane_row("D1", at(10), None, "dispatched")
+    s = tail("S", **S_TAIL, first=at(10, 5), asks=(ask,))
+    result = b_result([d1], [s])
+    assert set(by_id(result)) == {"orca:D1"}
+    c = by_id(result)["orca:D1"]
+    assert c.row.asks == (ask,)
+    assert c.classification.rule == "terminal_ask"
+    assert sum(ask.ask_id in r.classification.evidence for r in result.rows) == 1
+
+
+def test_a_grey_suggestion_like_last_text_is_not_a_terminal_ask(now, tmp_path):
+    """Typed or suggested text never reaches a transcript; a plain last line is no ask."""
+    path = tmp_path / "S.jsonl"
+    record = {
+        "type": "assistant",
+        "uuid": "u-9",
+        "sessionId": "S",
+        "timestamp": "2026-11-08T11:50:00.000Z",
+        "message": {"content": [{"type": "text", "text": "merge the pull request"}]},
+    }
+    path.write_text(json.dumps(record) + "\n", encoding="utf-8")
+    read = probes.read_transcript_tail(path)
+    assert read.asks == ()
+    result = run(sweep_input(now, transcripts=[read]), make_ctx(now))
+    assert all(c.classification.rule != "terminal_ask" for c in result.rows)
+
+
 def test_path_b_window_open_row_joins(path_b):
     d1 = pane_row("D1", at(10), None, "dispatched")
     s = tail("S", **S_TAIL, first=at(10, 5))
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index f7249b98d..f68c4600d 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -1177,6 +1177,7 @@ RULE_CLASS = {
     "orca_exit_proof": (STALLED, None),
     "fenced": (FENCED, None),
     "waiting_signal": (WAITING, "b"),
+    "terminal_ask": (WAITING, "a"),
     "working": (WORKING, None),
     "finished": (FINISHED, None),
     "idle": (IDLE, None),
```
Untracked files: none new in this task.
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents (Grep, leads): RULES and the rule names are enumerated by tests/sweep/test_classify.py and tests/sweep/test_report.py (both updated); SessionRow is built only in classify_all (both construction sites updated) and in test builders using keyword arguments.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
