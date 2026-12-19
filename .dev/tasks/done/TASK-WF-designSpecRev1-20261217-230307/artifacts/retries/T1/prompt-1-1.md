35387dc361fad938b967900b8500bf65c404da83
Review one task for spec compliance.

Task brief: ## Task 1: Create the record module with constants, event ids and line validation

Create `src/superclaude/cli/asks/decision_record.py` (standard library only). It defines the constants `MAX_EVENT_BYTES = 262144`, `MAX_SOURCE_BYTES = 67108864`, `MAX_FOLDER_BYTES = 268435456`, `RECORD_VERSION = 1`, `DASHBOARD_ANSWERS_RELEASED = False` and `WORKER_SESSION_CLOSURE_RELEASED = False`; the closed status set `("asked", "answered", "withdrawn", "corrected")` and the open annotation set `("flagged", "classified", "decided", "repaired", "source_retired")`; `build_event_id(event, **parts)` with the patterns of requirements section 5.5; and `validate_line(raw: bytes)` returning an event or a `Problem(source, offset, reason)`. Validation follows requirements sections 5.1 to 5.4 (flat six-key envelope `v`, `event`, `event_id`, `ask_id`, `at`, `by`; per-event fields and types), UTF-8, the event byte limit (equality allowed) and the versioning rule of section 5.8 (a line with `v` above 1 is a `newer_version` problem). Create `tests/asks/test_decision_store.py` with the schema tests.

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_store.py -v` passes; it holds a valid and an invalid line for each of the nine event names, exact Unicode and embedded newlines round-tripping, an unknown annotation name accepted and kept, and a line of cap minus one, exactly the cap and cap plus one bytes (only the last is refused).
- `build_event_id` returns the documented pattern for every event and raises `ValueError` on a missing part; the same inputs always give the same id, so a repeated observation of one ask yields one id (repeated observations do not cause repeated asks).
- A line with `v` greater than 1 returns a `newer_version` problem and is never treated as valid; an `asked` line holds the verbatim question and ordered options plus its source and time fields (unresolved questions persist with source and presentation information).

AC ids (source order): T1.AC1; T1.AC2; T1.AC3
T1.AC1 = `uv run pytest tests/asks/test_decision_store.py -v` passes; it holds a valid and an invalid line for each of the nine event names, exact Unicode and embedded newlines round-tripping, an unknown annotation name accepted and kept, and a line of cap minus one, exactly the cap and cap plus one bytes (only the last is refused).
T1.AC2 = `build_event_id` returns the documented pattern for every event and raises `ValueError` on a missing part; the same inputs always give the same id, so a repeated observation of one ask yields one id (repeated observations do not cause repeated asks).
T1.AC3 = A line with `v` greater than 1 returns a `newer_version` problem and is never treated as valid; an `asked` line holds the verbatim question and ordered options plus its source and time fields (unresolved questions persist with source and presentation information).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 35387dc361fad938b967900b8500bf65c404da83
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_record.py b/src/superclaude/cli/asks/decision_record.py
new file mode 100644
index 000000000..6ea274c6c
--- /dev/null
+++ b/src/superclaude/cli/asks/decision_record.py
@@ -0,0 +1,389 @@
+"""The record format of the outstanding-decision ledger (issue 989, version 1).
+
+One JSON object per line, UTF-8, ending in LF. Every line carries the six envelope keys ``v``,
+``event``, ``event_id``, ``ask_id``, ``at`` and ``by``; the fields of each event are flat beside
+them. This module only names the events, builds their ``event_id`` and checks one line: it
+touches no file, so every other decision module (store, fold, ingest, commands) can import it.
+
+Two sets of events:
+
+* status events (``STATUS_EVENTS``, closed): ``asked``, ``answered``, ``withdrawn``,
+  ``corrected``. Adding or changing one bumps ``RECORD_VERSION``;
+* annotations (``ANNOTATIONS``, open): they never change status. An unknown event name is kept
+  and ignored by the fold, so ``validate_line`` checks only the envelope of one.
+
+Unknown keys are accepted and kept. A line whose ``v`` is above ``RECORD_VERSION`` is never
+valid: it is a ``newer_version`` problem, not damage (the reader counts it and refuses to
+write to the source).
+"""
+
+from __future__ import annotations
+
+import json
+import re
+from dataclasses import dataclass
+from datetime import datetime
+from typing import Any
+
+RECORD_VERSION = 1
+MAX_EVENT_BYTES = 262144  # one line, without its LF; equality is allowed
+MAX_SOURCE_BYTES = 67108864  # one source file
+MAX_FOLDER_BYTES = 268435456  # one decisions folder
+
+# Both stay False in version 1: worker-session free text and dashboard answers are specified and
+# refused, they only write flags (design section 14).
+DASHBOARD_ANSWERS_RELEASED = False
+WORKER_SESSION_CLOSURE_RELEASED = False
+
+STATUS_EVENTS = ("asked", "answered", "withdrawn", "corrected")
+ANNOTATIONS = ("flagged", "classified", "decided", "repaired", "source_retired")
+
+# ``file`` is reserved for issue 917 and accepted so a later writer does not make damage.
+ASK_KINDS = ("marker", "selection", "dispatch", "file")
+# ``worker_session``, ``relay`` and ``dashboard`` are reserved: the schema accepts them so the
+# fold can show an ``invalid_close``; the writers refuse them in version 1.
+CHANNELS = ("selection", "chat", "worker_session", "relay", "dashboard")
+MATCHES = ("tool_result", "bound_code", "named_by_cli", "confirmed")
+FLAG_REASONS = (
+    "ambiguous_reply",
+    "unverified_source",
+    "hash_mismatch",
+    "selection_not_answered",
+    "machine_record",
+    "context_request",
+    "unresolved_worktree",
+    "torn_tail",
+    "event_conflict",
+    "payload_conflict",
+    "ambiguous_code",
+)
+PIPELINES = ("quick", "standard", "deep")
+DECIDED_STATUSES = ("succeeded", "failed", "cancelled", "timed_out")
+CORRECTED_STATUSES = ("open", "answered", "withdrawn")
+
+_HASH = re.compile(r"[0-9a-f]{64}")
+_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
+
+
+@dataclass(frozen=True)
+class Problem:
+    """A line (or a source) that is not valid: where it is and why."""
+
+    source: str
+    offset: int
+    reason: str
+
+
+Event = dict[str, Any]
+
+
+# ---------------------------------------------------------------- event ids
+
+# Parts each event id is built from, in pattern order (requirements section 5.5).
+_ID_PARTS = {
+    "asked": ("ask_id",),
+    "answered": ("ask_id", "ref"),
+    "withdrawn": ("ask_id", "record_uuid"),
+    "corrected": ("ask_id", "record_uuid"),
+    "classified": ("ask_id", "taxonomy_version"),
+    "decided": ("ask_id", "pipeline", "config", "attempt"),
+    "repaired": ("source", "time"),
+    "source_retired": ("ask_id", "source"),
+}
+
+
+def evidence_ref(evidence: dict) -> str:
+    """The evidence part of an event id: the record uuid, or ``tu:<tool use id>``."""
+    if evidence.get("record_uuid"):
+        return str(evidence["record_uuid"])
+    if evidence.get("tool_use_id"):
+        return f"tu:{evidence['tool_use_id']}"
+    raise ValueError("evidence names neither record_uuid nor tool_use_id")
+
+
+def build_event_id(event: str, **parts: Any) -> str:
+    """The deterministic ``event_id`` of ``event`` (requirements section 5.5).
+
+    Patterns (parts in ``name``): ``asked:<ask_id>``; ``answered:<ask_id>:<ref>`` (``ref`` is
+    ``evidence_ref(...)``); ``withdrawn|corrected:<ask_id>:<record_uuid>``;
+    ``flagged:<reason>:<ask_id>:<ref>`` (``ref`` is an evidence ref, a byte offset, or for
+    ``payload_conflict`` the refused ``payload_hash``; when ``ask_id`` is None the ``source``
+    file name stands in its place); ``classified:<ask_id>:<taxonomy_version>``;
+    ``decided:<ask_id>:<pipeline>:<config>:<attempt>``; ``repaired:<source>:<time>``;
+    ``source_retired:<ask_id>:<source>``. A missing (absent, None or empty) part is a
+    ``ValueError``; the same parts always give the same id, and no observation time takes part.
+    """
+    if event == "flagged":
+        who = "ask_id" if parts.get("ask_id") not in (None, "") else "source"
+        names: tuple[str, ...] = ("reason", who, "ref")
+    elif event in _ID_PARTS:
+        names = _ID_PARTS[event]
+    else:
+        raise ValueError(f"no event_id pattern for event {event!r}")
+    values = []
+    for name in names:
+        value = parts.get(name)
+        if value is None or value == "":
+            raise ValueError(f"event_id of {event!r} needs the part {name!r}")
+        values.append(str(value))
+    return ":".join([event, *values])
+
+
+# --------------------------------------------------------- field type checks
+
+
+def _is_str(value: Any) -> bool:
+    return isinstance(value, str)
+
+
+def _is_nstr(value: Any) -> bool:
+    return value is None or isinstance(value, str)
+
+
+def _is_int(value: Any) -> bool:
+    return isinstance(value, int) and not isinstance(value, bool)
+
+
+def _is_nint(value: Any) -> bool:
+    return value is None or _is_int(value)
+
+
+def _is_count(value: Any) -> bool:
+    return _is_int(value) and value >= 0
+
+
+def _is_number(value: Any) -> bool:
+    return isinstance(value, (int, float)) and not isinstance(value, bool)
+
+
+def _is_time(value: Any) -> bool:
+    if not isinstance(value, str):
+        return False
+    try:
+        datetime.strptime(value, _TIME_FORMAT)
+    except ValueError:
+        return False
+    return True
+
+
+def _is_ntime(value: Any) -> bool:
+    return value is None or _is_time(value)
+
+
+def _is_hash(value: Any) -> bool:
+    return isinstance(value, str) and _HASH.fullmatch(value) is not None
+
+
+def _in(allowed: tuple[str, ...]):
+    return lambda value: isinstance(value, str) and value in allowed
+
+
+def _is_options(value: Any) -> bool:
+    return isinstance(value, list) and all(
+        isinstance(o, dict)
+        and isinstance(o.get("label"), str)
+        and isinstance(o.get("description"), str)
+        for o in value
+    )
+
+
+def _is_evidence(value: Any) -> bool:
+    return (
+        isinstance(value, dict)
+        and isinstance(value.get("transcript"), str)
+        and (
+            isinstance(value.get("record_uuid"), str)
+            or isinstance(value.get("tool_use_id"), str)
+        )
+    )
+
+
+def _is_nobject(value: Any) -> bool:
+    return value is None or isinstance(value, dict)
+
+
+def _is_str_list(value: Any) -> bool:
+    return isinstance(value, list) and all(isinstance(i, str) for i in value)
+
+
+def _is_index_list(value: Any) -> bool:
+    return isinstance(value, list) and all(_is_count(i) for i in value)
+
+
+# A field table is (required, optional): ``{name: check}``. A required key must be present and
+# pass its check; an optional key is checked only when present.
+_ANSWER_FIELDS = {
+    "answer": _is_str,
+    "channel": _in(CHANNELS),
+    "evidence_at": _is_ntime,
+    "match": _in(MATCHES),
+    "payload_hash": _is_hash,
+    "evidence": _is_evidence,
+}
+_ANSWER_OPTIONAL = {
+    "selected_options": _is_index_list,
+    "shared_span": lambda v: isinstance(v, bool),
+}
+
+_FIELDS: dict[str, tuple[dict, dict]] = {
+    "asked": (
+        {
+            "code": _is_str,
+            "worktree": _is_nstr,
+            "session": _is_str,
+            "run": _is_nstr,
+            "dispatch": _is_nstr,
+            "kind": _in(ASK_KINDS),
+            "question": _is_str,
+            "options": _is_options,
+            "payload_hash": _is_hash,
+            "asked_at": _is_ntime,
+        },
+        {},
+    ),
+    "answered": (_ANSWER_FIELDS, _ANSWER_OPTIONAL),
+    "withdrawn": (
+        {
+            **_ANSWER_FIELDS,
+            "channel": _in(("chat",)),
+            "match": _in(("bound_code", "named_by_cli", "confirmed")),
+            "reason": _is_str,
+        },
+        _ANSWER_OPTIONAL,
+    ),
+    "corrected": (
+        {
+            "corrects": _is_str,
+            "status": _in(CORRECTED_STATUSES),
+            "answer": _is_nstr,
+            "channel": _in(("chat",)),
+            "match": _in(("bound_code", "named_by_cli")),
+            "evidence_at": _is_ntime,
+            "payload_hash": _is_hash,
+            "evidence": _is_evidence,
+        },
+        {},
+    ),
+    "flagged": (
+        {
+            "reason": lambda v: isinstance(v, str) and v != "",
+            "candidates": _is_str_list,
+            "words": _is_nstr,
+            "evidence": _is_nobject,
+        },
+        {
+            "offset": _is_count,
+            "refused": lambda v: isinstance(v, dict),
+        },
+    ),
+    "classified": (
+        {"category": _is_str, "complexity": _is_str, "taxonomy_version": _is_str},
+        {},
+    ),
+    "decided": (
+        {
+            "pipeline": _in(PIPELINES),
+            "config": _is_str,
+            "attempt": _is_str,
+            "answer": _is_nstr,
+            "tokens": _is_nint,
+            "seconds": lambda v: v is None or _is_number(v),
+            "result_ref": _is_nstr,
+        },
+        {"status": lambda v: v is None or _in(DECIDED_STATUSES)(v)},
+    ),
+    "repaired": (
+        {"source": _is_str, "evidence_copy": _is_str, "valid_bytes": _is_count},
+        {},
+    ),
+    "source_retired": (
+        {"source": _is_str, "retired_at": _is_time},
+        {},
+    ),
+}
+
+
+# ----------------------------------------------------------------- validation
+
+
+def _check_fields(event: Event, required: dict, optional: dict) -> str | None:
+    for name, check in required.items():
+        if name not in event:
+            return f"missing_field:{name}"
+        if not check(event[name]):
+            return f"bad_field:{name}"
+    for name, check in optional.items():
+        if name in event and not check(event[name]):
+            return f"bad_field:{name}"
+    return None
+
+
+def _check_envelope(event: Event) -> str | None:
+    for key in ("event", "event_id", "by"):
+        if key not in event:
+            return f"missing_field:{key}"
+        if not isinstance(event[key], str) or event[key] == "":
+            return f"bad_field:{key}"
+    for key in ("ask_id", "at"):
+        if key not in event:
+            return f"missing_field:{key}"
+    if not _is_time(event["at"]):
+        return "bad_field:at"
+    name = event["event"]
+    # ask_id is null only on repaired lines and on flagged torn_tail lines.
+    no_ask = name == "repaired" or (
+        name == "flagged" and event.get("reason") == "torn_tail"
+    )
+    ask_id = event["ask_id"]
+    if ask_id is None:
+        if not no_ask and name in _FIELDS:
+            return "bad_field:ask_id"
+    elif not isinstance(ask_id, str) or ask_id == "":
+        return "bad_field:ask_id"
+    if name in _FIELDS:
+        if not event["event_id"].startswith(f"{name}:"):
+            return "bad_field:event_id"
+        if name == "asked" and event["event_id"] != f"asked:{ask_id}":
+            return "bad_field:event_id"
+    return None
+
+
+def validate_line(raw: bytes, *, source: str = "", offset: int = 0) -> Event | Problem:
+    """The event held by one line, or a ``Problem`` saying why the line is not valid.
+
+    ``raw`` is one line with or without its trailing LF. ``source`` and ``offset`` only label a
+    ``Problem``. Reasons: ``oversized``, ``not_utf8``, ``not_json``, ``not_object``,
+    ``embedded_newline``, ``bad_version``, ``newer_version`` (``v`` above ``RECORD_VERSION``;
+    nothing else is checked), ``missing_field:<key>`` and ``bad_field:<key>``.
+    """
+
+    def problem(reason: str) -> Problem:
+        return Problem(source, offset, reason)
+
+    line = raw[:-1] if raw.endswith(b"\n") else raw
+    if len(line) > MAX_EVENT_BYTES:
+        return problem("oversized")
+    if b"\n" in line:
+        return problem("embedded_newline")
+    try:
+        text = line.decode("utf-8")
+    except UnicodeDecodeError:
+        return problem("not_utf8")
+    try:
+        event = json.loads(text)
+    except ValueError:
+        return problem("not_json")
+    if not isinstance(event, dict):
+        return problem("not_object")
+    version = event.get("v")
+    if not _is_int(version) or version < 1:
+        return problem("bad_version")
+    if version > RECORD_VERSION:
+        return problem("newer_version")
+    reason = _check_envelope(event)
+    if reason is None and event["event"] in _FIELDS:
+        reason = _check_fields(event, *_FIELDS[event["event"]])
+        if reason is None and event["event"] == "flagged":
+            if event["reason"] == "torn_tail" and "offset" not in event:
+                reason = "missing_field:offset"
+    return problem(reason) if reason else event
diff --git a/tests/asks/test_decision_store.py b/tests/asks/test_decision_store.py
new file mode 100644
index 000000000..5de701c65
--- /dev/null
+++ b/tests/asks/test_decision_store.py
@@ -0,0 +1,533 @@
+"""The decision-ledger record format (issue 989): constants, event ids, line validation.
+
+Task 1 holds the schema tests only; the locked append and the reader are tested in the
+neighbouring decision test files.
+"""
+
+from __future__ import annotations
+
+import copy
+import json
+
+import pytest
+
+from superclaude.cli.asks import decision_record as rec
+from superclaude.cli.asks.decision_record import Problem, build_event_id, validate_line
+from superclaude.cli.asks.store import payload_hash
+
+ASK = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
+TOOL_ASK = "ask1:6f1c2d40:tu:toolu_01Hk8vQm2xYzA3bC"
+AT = "2026-12-17T19:10:05Z"
+TRANSCRIPT = "/home/coder/.claude/projects/-x/6f1c2d40.jsonl"
+OPTIONS = [
+    {"label": "integration", "description": "the testing branch"},
+    {"label": "master", "description": "the production branch"},
+]
+HASH = payload_hash({"kind": "selection", "question": "Which?", "options": OPTIONS})
+RECORD_EVIDENCE = {"record_uuid": "d4e5f6a7", "transcript": TRANSCRIPT}
+
+
+def envelope(event: str, ask_id: str | None = ASK, **fields) -> dict:
+    line = {
+        "v": 1,
+        "event": event,
+        "event_id": f"{event}:{ask_id}",
+        "ask_id": ask_id,
+        "at": AT,
+        "by": "engine:asks",
+    }
+    line.update(fields)
+    return line
+
+
+def encode(line: dict) -> bytes:
+    return json.dumps(line, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
+
+
+def asked(**over) -> dict:
+    line = envelope(
+        "asked",
+        code="q-ff6c8d",
+        worktree="issue-989",
+        session="6f1c2d40",
+        run=None,
+        dispatch=None,
+        kind="selection",
+        question="Which branch should the fix target?",
+        options=OPTIONS,
+        payload_hash=HASH,
+        asked_at="2026-12-17T19:07:30Z",
+    )
+    line.update(over)
+    return line
+
+
+def answer_fields(**over) -> dict:
+    fields = {
+        "answer": "approved",
+        "channel": "chat",
+        "evidence_at": "2026-12-17T19:20:41Z",
+        "match": "bound_code",
+        "payload_hash": HASH,
+        "evidence": RECORD_EVIDENCE,
+    }
+    fields.update(over)
+    return fields
+
+
+# One valid line for each of the nine event names.
+VALID = {
+    "asked": asked(),
+    "answered": envelope("answered", **answer_fields()),
+    "withdrawn": envelope(
+        "withdrawn", **answer_fields(reason="q-3ed68e: drop it, not needed now")
+    ),
+    "corrected": envelope(
+        "corrected",
+        corrects="answered:x:y",
+        status="answered",
+        answer="no, keep the branch",
+        channel="chat",
+        match="named_by_cli",
+        evidence_at=None,
+        payload_hash=HASH,
+        evidence=RECORD_EVIDENCE,
+    ),
+    "flagged": envelope(
+        "flagged",
+        reason="hash_mismatch",
+        candidates=[ASK],
+        words="approved",
+        evidence=RECORD_EVIDENCE,
+    ),
+    "classified": envelope(
+        "classified",
+        category="plan-approval",
+        complexity="small",
+        taxonomy_version="t/1",
+    ),
+    "decided": envelope(
+        "decided",
+        pipeline="quick",
+        config="q1",
+        attempt="a1",
+        answer=None,
+        tokens=None,
+        seconds=95.2,
+        result_ref=None,
+    ),
+    "repaired": envelope(
+        "repaired",
+        ask_id=None,
+        source="issue-989.jsonl",
+        evidence_copy="/x/issue-989.jsonl.evidence",
+        valid_bytes=40960,
+    ),
+    "source_retired": envelope(
+        "source_retired", source="issue-989.jsonl", retired_at=AT
+    ),
+}
+
+# One broken line for each of the nine event names, with the reason it must give.
+INVALID = {
+    "asked": (asked(question=7), "bad_field:question"),
+    "answered": (
+        envelope("answered", **answer_fields(match="guessed")),
+        "bad_field:match",
+    ),
+    "withdrawn": (
+        envelope("withdrawn", **answer_fields(match="tool_result", reason="r")),
+        "bad_field:match",
+    ),
+    "corrected": (
+        envelope(
+            "corrected",
+            corrects="answered:x:y",
+            status="closed",
+            answer=None,
+            channel="chat",
+            match="bound_code",
+            evidence_at=None,
+            payload_hash=HASH,
+            evidence=RECORD_EVIDENCE,
+        ),
+        "bad_field:status",
+    ),
+    "flagged": (
+        envelope(
+            "flagged", reason="torn_tail", candidates=[], words=None, evidence=None
+        ),
+        "missing_field:offset",
+    ),
+    "classified": (
+        envelope("classified", category="a", complexity="b"),
+        "missing_field:taxonomy_version",
+    ),
+    "decided": (
+        envelope(
+            "decided",
+            pipeline="slow",
+            config="q1",
+            attempt="a1",
+            answer=None,
+            tokens=None,
+            seconds=None,
+            result_ref=None,
+        ),
+        "bad_field:pipeline",
+    ),
+    "repaired": (
+        envelope(
+            "repaired",
+            ask_id=None,
+            source="s.jsonl",
+            evidence_copy="/x",
+            valid_bytes=-1,
+        ),
+        "bad_field:valid_bytes",
+    ),
+    "source_retired": (
+        envelope("source_retired", source="s.jsonl", retired_at="yesterday"),
+        "bad_field:retired_at",
+    ),
+}
+
+
+def test_constants_and_sets():
+    assert rec.MAX_EVENT_BYTES == 262144
+    assert rec.MAX_SOURCE_BYTES == 67108864
+    assert rec.MAX_FOLDER_BYTES == 268435456
+    assert rec.RECORD_VERSION == 1
+    assert rec.DASHBOARD_ANSWERS_RELEASED is False
+    assert rec.WORKER_SESSION_CLOSURE_RELEASED is False
+    assert rec.STATUS_EVENTS == ("asked", "answered", "withdrawn", "corrected")
+    assert rec.ANNOTATIONS == (
+        "flagged",
+        "classified",
+        "decided",
+        "repaired",
+        "source_retired",
+    )
+    assert set(VALID) == set(rec.STATUS_EVENTS) | set(rec.ANNOTATIONS)
+    assert set(INVALID) == set(VALID)
+
+
+@pytest.mark.parametrize("name", sorted(VALID))
+def test_valid_line_for_each_event(name):
+    result = validate_line(encode(VALID[name]))
+    assert result == VALID[name]
+    assert validate_line(encode(VALID[name]) + b"\n") == VALID[name]
+
+
+@pytest.mark.parametrize("name", sorted(INVALID))
+def test_invalid_line_for_each_event(name):
+    line, reason = INVALID[name]
+    result = validate_line(encode(line), source="s.jsonl", offset=12)
+    assert result == Problem("s.jsonl", 12, reason)
+
+
+def test_asked_holds_question_options_source_and_time_verbatim():
+    line = asked(
+        question="Merge PR 12?\n\nLine two, with 'quotes' and \"doubles\"",
+        options=[
+            {"label": "yes", "description": "go"},
+            {"label": "no", "description": ""},
+        ],
+        run="run_0123456789ab",
+        dispatch="d-1",
+        asked_at=None,
+    )
+    event = validate_line(encode(line))
+    assert event == line
+    assert [o["label"] for o in event["options"]] == ["yes", "no"]
+    assert (event["worktree"], event["session"], event["run"], event["dispatch"]) == (
+        "issue-989",
+        "6f1c2d40",
+        "run_0123456789ab",
+        "d-1",
+    )
+    assert event["asked_at"] is None
+
+
+def test_asked_requires_every_source_and_time_field():
+    for key in ("code", "worktree", "session", "run", "dispatch", "kind", "asked_at"):
+        line = asked()
+        del line[key]
+        assert validate_line(encode(line)) == Problem("", 0, f"missing_field:{key}")
+    for bad in (
+        asked(options=[{"label": "a"}]),
+        asked(options={"label": "a", "description": ""}),
+        asked(kind="chat"),
+        asked(payload_hash="A" * 64),
+        asked(payload_hash="0" * 63),
+        asked(asked_at="2026-12-17 19:07:30"),
+    ):
+        assert isinstance(validate_line(encode(bad)), Problem)
+
+
+def test_unicode_and_embedded_newlines_round_trip_exactly():
+    question = 'Café 日本語 😀\nline two\r\n\ttabbed \u2028 sep \\ back "q" \x00 nul'
+    line = asked(question=question, options=[{"label": "é\nb", "description": "😀"}])
+    for ensure_ascii in (False, True):
+        raw = json.dumps(line, ensure_ascii=ensure_ascii).encode("utf-8")
+        assert b"\n" not in raw  # the newlines are JSON-escaped, never raw
+        event = validate_line(raw + b"\n")
+        assert event["question"] == question
+        assert event["options"][0] == {"label": "é\nb", "description": "😀"}
+
+
+def test_unknown_annotation_name_and_unknown_keys_are_kept():
+    line = envelope("brand_new", ask_id=None, extra={"a": [1, 2]}, note="kept")
+    assert validate_line(encode(line)) == line
+    line = asked(future_key=[1, {"x": None}])
+    assert validate_line(encode(line))["future_key"] == [1, {"x": None}]
+    # An unknown event still needs the envelope.
+    broken = copy.deepcopy(envelope("brand_new"))
+    del broken["by"]
+    assert validate_line(encode(broken)) == Problem("", 0, "missing_field:by")
+
+
+def _asked_of_size(size: int, unicode: bool) -> bytes:
+    base = len(encode(asked(question="")))
+    fill = size - base
+    if unicode:  # two-byte characters, one ASCII filler when the gap is odd
+        question = "é" * (fill // 2) + "a" * (fill % 2)
+    else:
+        question = "a" * fill
+    raw = encode(asked(question=question))
+    assert len(raw) == size
+    return raw
+
+
+@pytest.mark.parametrize("unicode", [False, True])
+def test_event_byte_limit_is_exact(unicode):
+    cap = rec.MAX_EVENT_BYTES
+    below = validate_line(_asked_of_size(cap - 1, unicode))
+    at = validate_line(_asked_of_size(cap, unicode))
+    over = validate_line(_asked_of_size(cap + 1, unicode), source="s", offset=5)
+    assert isinstance(below, dict) and isinstance(at, dict)
+    assert over == Problem("s", 5, "oversized")
+    # The trailing LF is not part of the event.
+    assert isinstance(validate_line(_asked_of_size(cap, unicode) + b"\n"), dict)
+    assert validate_line(_asked_of_size(cap + 1, unicode) + b"\n") == Problem(
+        "", 0, "oversized"
+    )
+
+
+def test_newer_version_is_a_problem_and_never_valid():
+    assert validate_line(encode(asked(v=2)), source="s", offset=9) == Problem(
+        "s", 9, "newer_version"
+    )
+    # Nothing else is checked on a newer line: its fields may mean something else.
+    assert validate_line(encode({"v": 7, "shape": "unknown"})) == Problem(
+        "", 0, "newer_version"
+    )
+    for bad in (0, -1, 1.0, True, "1", None):
+        assert validate_line(encode(asked(v=bad))) == Problem("", 0, "bad_version")
+    assert validate_line(encode({"event": "asked"})) == Problem("", 0, "bad_version")
+
+
+@pytest.mark.parametrize(
+    ("raw", "reason"),
+    [
+        (b"", "not_json"),
+        (b"{not json", "not_json"),
+        (b"[1, 2]", "not_object"),
+        (b'"text"', "not_object"),
+        (b"\xff\xfe{}", "not_utf8"),
+        (b'{"v": 1,\n"event": "asked"}', "embedded_newline"),
+    ],
+)
+def test_malformed_lines_give_a_reason(raw, reason):
+    assert validate_line(raw) == Problem("", 0, reason)
+
+
+def test_envelope_checks():
+    for key in ("event", "event_id", "ask_id", "at", "by"):
+        line = asked()
+        del line[key]
+        assert validate_line(encode(line)) == Problem("", 0, f"missing_field:{key}")
+    assert validate_line(encode(asked(at="2026-12-17T19:10:05+00:00"))) == Problem(
+        "", 0, "bad_field:at"
+    )
+    assert validate_line(encode(asked(by=""))) == Problem("", 0, "bad_field:by")
+    assert validate_line(encode(asked(event_id="answered:x"))) == Problem(
+        "", 0, "bad_field:event_id"
+    )
+    assert validate_line(encode(asked(event_id="asked:other"))) == Problem(
+        "", 0, "bad_field:event_id"
+    )
+    # ask_id is null only on repaired and on flagged torn_tail lines.
+    assert validate_line(encode(asked(ask_id=None, event_id="asked:None"))) == Problem(
+        "", 0, "bad_field:ask_id"
+    )
+    torn = envelope(
+        "flagged",
+        ask_id=None,
+        reason="torn_tail",
+        candidates=[],
+        words=None,
+        evidence=None,
+        offset=40960,
+        event_id="flagged:torn_tail:issue-989.jsonl:40960",
+    )
+    assert validate_line(encode(torn)) == torn
+    not_torn = dict(torn, reason="hash_mismatch")
+    assert validate_line(encode(not_torn)) == Problem("", 0, "bad_field:ask_id")
+
+
+def test_closing_events_pin_channel_and_match():
+    for event in ("withdrawn", "corrected"):
+        line = copy.deepcopy(VALID[event])
+        line["channel"] = "dashboard"
+        assert validate_line(encode(line)) == Problem("", 0, "bad_field:channel")
+    # A reserved channel on answered is schema-valid: the fold, not the schema, refuses it.
+    dashboard = envelope("answered", **answer_fields(channel="dashboard"))
+    assert validate_line(encode(dashboard)) == dashboard
+    selection = envelope(
+        "answered",
+        **answer_fields(
+            channel="selection",
+            match="tool_result",
+            evidence={"tool_use_id": "toolu_1", "transcript": TRANSCRIPT},
+            selected_options=[0],
+        ),
+    )
+    assert validate_line(encode(selection)) == selection
+    assert isinstance(
+        validate_line(
+            encode(envelope("answered", **answer_fields(selected_options=[-1])))
+        ),
+        Problem,
+    )
+    assert isinstance(
+        validate_line(encode(envelope("answered", **answer_fields(shared_span="yes")))),
+        Problem,
+    )
+
+
+def test_booleans_are_not_integers():
+    line = copy.deepcopy(VALID["decided"])
+    line["tokens"] = True
+    assert validate_line(encode(line)) == Problem("", 0, "bad_field:tokens")
+    line = copy.deepcopy(VALID["repaired"])
+    line["valid_bytes"] = False
+    assert validate_line(encode(line)) == Problem("", 0, "bad_field:valid_bytes")
+
+
+# ------------------------------------------------------------------ event ids
+
+CASES = [
+    ("asked", {"ask_id": ASK}, f"asked:{ASK}"),
+    ("answered", {"ask_id": ASK, "ref": "d4e5"}, f"answered:{ASK}:d4e5"),
+    (
+        "answered",
+        {"ask_id": TOOL_ASK, "ref": "tu:toolu_01"},
+        f"answered:{TOOL_ASK}:tu:toolu_01",
+    ),
+    ("withdrawn", {"ask_id": ASK, "record_uuid": "f0e1"}, f"withdrawn:{ASK}:f0e1"),
+    ("corrected", {"ask_id": ASK, "record_uuid": "a9b8"}, f"corrected:{ASK}:a9b8"),
+    (
+        "flagged",
+        {"reason": "hash_mismatch", "ask_id": ASK, "ref": "d4e5"},
+        f"flagged:hash_mismatch:{ASK}:d4e5",
+    ),
+    (
+        "flagged",
+        {"reason": "torn_tail", "ask_id": None, "source": "issue-989.jsonl", "ref": 0},
+        "flagged:torn_tail:issue-989.jsonl:0",
+    ),
+    (
+        "flagged",
+        {"reason": "torn_tail", "source": "issue-989.jsonl", "ref": 40960},
+        "flagged:torn_tail:issue-989.jsonl:40960",
+    ),
+    (
+        "flagged",
+        {"reason": "payload_conflict", "ask_id": ASK, "ref": HASH},
+        f"flagged:payload_conflict:{ASK}:{HASH}",
+    ),
+    (
+        "classified",
+        {"ask_id": ASK, "taxonomy_version": "example-only/1"},
+        f"classified:{ASK}:example-only/1",
+    ),
+    (
+        "decided",
+        {"ask_id": ASK, "pipeline": "quick", "config": "q1", "attempt": "a1"},
+        f"decided:{ASK}:quick:q1:a1",
+    ),
+    (
+        "repaired",
+        {"source": "issue-989.jsonl", "time": "2026-12-17T21:15:00Z"},
+        "repaired:issue-989.jsonl:2026-12-17T21:15:00Z",
+    ),
+    (
+        "source_retired",
+        {"ask_id": ASK, "source": "issue-989.jsonl"},
+        f"source_retired:{ASK}:issue-989.jsonl",
+    ),
+]
+
+
+@pytest.mark.parametrize(("event", "parts", "expected"), CASES)
+def test_event_id_patterns(event, parts, expected):
+    assert build_event_id(event, **parts) == expected
+    assert build_event_id(event, **parts) == expected  # same inputs, same id
+
+
+@pytest.mark.parametrize(("event", "parts", "expected"), CASES)
+def test_event_id_missing_part_raises(event, parts, expected):
+    del expected
+    needed = (
+        {"reason", "ref", "source" if parts.get("ask_id") is None else "ask_id"}
+        if event == "flagged"
+        else set(parts)
+    )
+    for name in sorted(needed):
+        short = {k: v for k, v in parts.items() if k != name}
+        with pytest.raises(ValueError):
+            build_event_id(event, **short)
+        with pytest.raises(ValueError):
+            build_event_id(event, **{**parts, name: None})
+        with pytest.raises(ValueError):
+            build_event_id(event, **{**parts, name: ""})
+
+
+def test_event_id_flagged_without_ask_or_source_and_unknown_event():
+    with pytest.raises(ValueError):
+        build_event_id("flagged", reason="torn_tail", ref=1)
+    with pytest.raises(ValueError):
+        build_event_id("brand_new", ask_id=ASK)
+
+
+def test_repeated_observation_of_one_ask_gives_one_event_id():
+    first = build_event_id("asked", ask_id=ASK)
+    again = build_event_id("asked", ask_id=ASK)
+    assert first == again == f"asked:{ASK}"
+    # The id never depends on the observation time or on the question text.
+    assert validate_line(encode(asked(at="2026-12-18T01:00:00Z")))["event_id"] == first
+    assert validate_line(encode(asked(question="Other?")))["event_id"] == first
+
+
+def test_evidence_ref_and_ids_match_the_lines_they_name():
+    assert rec.evidence_ref({"record_uuid": "d4e5", "transcript": "t"}) == "d4e5"
+    assert (
+        rec.evidence_ref({"tool_use_id": "toolu_1", "transcript": "t"}) == "tu:toolu_1"
+    )
+    with pytest.raises(ValueError):
+        rec.evidence_ref({"transcript": "t"})
+    line = envelope(
+        "answered",
+        ask_id=TOOL_ASK,
+        **answer_fields(
+            channel="selection",
+            match="tool_result",
+            evidence={"tool_use_id": "toolu_1", "transcript": TRANSCRIPT},
+        ),
+    )
+    line["event_id"] = build_event_id(
+        "answered", ask_id=TOOL_ASK, ref=rec.evidence_ref(line["evidence"])
+    )
+    assert validate_line(encode(line)) == line
+    assert line["event_id"] == f"answered:{TOOL_ASK}:tu:toolu_1"


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none listed by the orchestrator for this task.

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
