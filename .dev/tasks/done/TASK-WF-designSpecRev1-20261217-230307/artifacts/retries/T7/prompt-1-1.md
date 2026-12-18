bef809aa6550172b994ef1567ab4c96828cf03eb
Review one task for spec compliance.

Task brief: ## Task 7: Build the fold: status, closing order, flags and time to answer

Depends on: Task 3, Task 6

Create `src/superclaude/cli/asks/decision_fold.py` with `fold(sources, *, registered) -> Fold` (rows per ask id, flags, problems, coverage labels, `complete`), `closing_order_key(event)` and `time_to_answer(row)`, following requirements sections 5.7, 7.1, 7.2 and 7.8. Status is a fold of events; closing events are ordered by `(evidence_at or +inf, channel rank selection < chat < relay < dashboard, source name, byte offset)`; two closing events with different terminal states or answer text give the first plus a `double_close` flag, identical text collapses with no flag, and only an owner `corrected` event settles it. The fold enforces the authority table of requirements section 7.1: an `answered`, `withdrawn` or `corrected` event whose `channel` and `by` pair is not a released row is ignored for status and shown with the computed flag `invalid_close`. Annotations and unknown event names never change status. Computed flags: `missing_evidence`, `double_close`, `invalid_close`, `possible_duplicate`, `no_evidence_time`. Time to answer is `evidence_at` minus `asked_at` in seconds, or null with reason `asked_at_missing`, `evidence_at_missing` or `negative`; never from scan time. The fold is deterministic: the same files in any read order give byte-identical output. Add the fold tests to `tests/asks/test_decision_store.py`.

Covers: REQ-989003, REQ-989004, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_store.py -v` passes with check N fixtures: a selection answer at T1 in one source and a different chat answer at T2 in `Coordinator.jsonl` fold to the T1 answer plus `double_close`; any read order is byte-identical; equal times resolve by channel rank; the same text twice gives no flag; time to answer is null with the right reason for a missing or negative time.
- An `answered` event with a channel and writer pair that is not a released row (for example `dashboard`, `relay`, `worker_session`) leaves the ask open and shows `invalid_close`.
- A closing event with no `asked` line in any source is shown with `missing_evidence`; the resolved answer and its channel and location are returned as separate resolved history, never inside the outstanding list.

AC ids (source order): T7.AC1; T7.AC2; T7.AC3
T7.AC1 = `uv run pytest tests/asks/test_decision_store.py -v` passes with check N fixtures: a selection answer at T1 in one source and a different chat answer at T2 in `Coordinator.jsonl` fold to the T1 answer plus `double_close`; any read order is byte-identical; equal times resolve by channel rank; the same text twice gives no flag; time to answer is null with the right reason for a missing or negative time.
T7.AC2 = An `answered` event with a channel and writer pair that is not a released row (for example `dashboard`, `relay`, `worker_session`) leaves the ask open and shows `invalid_close`.
T7.AC3 = A closing event with no `asked` line in any source is shown with `missing_evidence`; the resolved answer and its channel and location are returned as separate resolved history, never inside the outstanding list.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: bef809aa6550172b994ef1567ab4c96828cf03eb
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_fold.py b/src/superclaude/cli/asks/decision_fold.py
new file mode 100644
index 000000000..38112b6cd
--- /dev/null
+++ b/src/superclaude/cli/asks/decision_fold.py
@@ -0,0 +1,433 @@
+"""The fold of the outstanding-decision ledger (issue 989, requirements 5.7, 7.1, 7.2, 7.8).
+
+``fold`` turns the events of every registered source into one row per ask. It is a pure function
+of the events it is given: the same sources in any order give a byte-identical ``Fold`` (see
+``Fold.to_json``). Status is derived only from closing events (``answered``, ``withdrawn``,
+``corrected``), and a closing event counts only when its ``channel`` and ``by`` pair is a released
+row of the authority table (requirements 7.1). Annotations (``flagged``, ``classified``,
+``decided``, ``repaired``, ``source_retired``) and unknown event names never change status, so
+worker completion, ``asks.json`` resolutions, nudges and Decide output cannot close an entry.
+
+The answer, its channel and its location are returned as ``Fold.resolved`` (separate resolved
+history), never inside the rows of ``Fold.outstanding``.
+"""
+
+from __future__ import annotations
+
+import json
+from collections import defaultdict
+from collections.abc import Iterable
+from dataclasses import asdict, dataclass, replace
+from datetime import datetime
+from typing import Any
+
+from . import decision_record as record
+from .decision_record import Problem
+from .decision_store import ReadResult, Source
+
+CLOSING_EVENTS = ("answered", "withdrawn", "corrected")
+# Policy order of the channels when two closing events carry the same time (requirements 5.7).
+# ``worker_session`` is not in the ordering rule; it ranks last and is not released in version 1.
+CHANNEL_RANK = {
+    "selection": 0,
+    "chat": 1,
+    "relay": 2,
+    "dashboard": 3,
+    "worker_session": 4,
+}
+_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
+
+
+# ------------------------------------------------------------------ ordering
+
+
+def closing_order_key(event: dict, source: str = "", offset: int = 0) -> tuple:
+    """Sort key of a closing event: ``(evidence_at or +inf, channel rank, source name, byte offset)``.
+
+    A null ``evidence_at`` sorts after every time (written here as a leading boolean, because a
+    string and ``+inf`` do not compare). The times are UTC ``YYYY-MM-DDTHH:MM:SSZ``, so string
+    order is time order. This is a policy order, not a claim about which human action came first.
+    """
+    at = event.get("evidence_at")
+    rank = CHANNEL_RANK.get(event.get("channel"), len(CHANNEL_RANK))
+    return (at is None, at or "", rank, source, offset)
+
+
+@dataclass(frozen=True)
+class Located:
+    """An event with the source file name and byte offset it was read from."""
+
+    event: dict
+    source: str
+    offset: int
+
+    @property
+    def key(self) -> tuple:
+        return closing_order_key(self.event, self.source, self.offset)
+
+    @property
+    def event_id(self) -> str:
+        return self.event["event_id"]
+
+
+def _released(event: dict) -> bool:
+    """True when the ``channel`` and ``by`` pair of a closing event is a released authority row.
+
+    ``selection`` is written by the asks engine module, ``chat`` by a coordinator's
+    ``superclaude asks answer``; ``relay`` has no writer in version 1; ``dashboard`` and
+    ``worker_session`` are released only by their constants (both False in version 1).
+    """
+    channel, by = event.get("channel"), event.get("by")
+    if not isinstance(by, str):
+        return False
+    if channel == "selection":
+        return event["event"] == "answered" and by == "engine:asks"
+    if channel == "chat":
+        return by.startswith("coordinator:") and len(by) > len("coordinator:")
+    if channel == "worker_session":
+        return record.WORKER_SESSION_CLOSURE_RELEASED and by == "engine:asks"
+    if channel == "dashboard":
+        return (
+            record.DASHBOARD_ANSWERS_RELEASED
+            and by.startswith("dashboard:")
+            and len(by) > len("dashboard:")
+        )
+    return False
+
+
+# ---------------------------------------------------------------- time to answer
+
+
+def _seconds(
+    status: str | None, asked_at: str | None, evidence_at: str | None
+) -> tuple[int | None, str | None]:
+    if status != "answered":
+        return None, None  # open or withdrawn: no time to answer, and no reason either
+    if not asked_at:
+        return None, "asked_at_missing"
+    if not evidence_at:
+        return None, "evidence_at_missing"
+    seconds = int(
+        (
+            datetime.strptime(evidence_at, _TIME_FORMAT)
+            - datetime.strptime(asked_at, _TIME_FORMAT)
+        ).total_seconds()
+    )
+    if seconds < 0:
+        return None, "negative"  # never clamped
+    return seconds, None
+
+
+def time_to_answer(row: Any) -> tuple[int | None, str | None]:
+    """``(seconds, None)`` or ``(None, reason)`` for a resolved-history entry.
+
+    Seconds are ``evidence_at`` minus ``asked_at``; never computed from scan time. Reasons:
+    ``asked_at_missing``, ``evidence_at_missing``, ``negative``. An entry that is not an answer
+    gives ``(None, None)``. ``row`` needs ``status``, ``asked_at`` and ``evidence_at``.
+    """
+    return _seconds(row.status, row.asked_at, row.evidence_at)
+
+
+# ------------------------------------------------------------------- results
+
+
+@dataclass(frozen=True)
+class Flag:
+    """A computed flag of one ask; ``detail`` lists the event ids (or ask ids) it concerns."""
+
+    name: str
+    ask_id: str
+    detail: tuple[str, ...] = ()
+
+
+@dataclass(frozen=True)
+class Row:
+    """One ask. Holds no answer: that is in ``Fold.resolved``. ``asked`` fields are None when no
+    source holds an ``asked`` line (the row then carries ``missing_evidence``)."""
+
+    ask_id: str
+    status: str  # "open", "answered" or "withdrawn"
+    flags: tuple[str, ...] = ()
+    code: str | None = None
+    kind: str | None = None
+    question: str | None = None
+    options: list | None = None
+    worktree: str | None = None
+    session: str | None = None
+    run: str | None = None
+    dispatch: str | None = None
+    asked_at: str | None = None
+    payload_hash: str | None = None
+    source: str | None = None  # file name of the source that holds the ``asked`` line
+
+
+@dataclass(frozen=True)
+class Resolved:
+    """The resolved history of one answered or withdrawn ask: the closing event that applies."""
+
+    ask_id: str
+    status: str  # "answered" or "withdrawn"
+    answer: str | None
+    channel: str
+    by: str
+    match: str
+    via: str  # the event name that set the status: answered, withdrawn or corrected
+    event_id: str
+    at: str
+    evidence: dict
+    evidence_at: str | None
+    source: str  # file name of the source that holds the closing event
+    offset: int
+    asked_at: str | None
+    seconds: int | None
+    seconds_reason: str | None
+    selected_options: list | None = None
+    shared_span: bool | None = None
+
+
+@dataclass(frozen=True)
+class Fold:
+    """The folded ledger. ``complete`` is False when any source is missing, unreadable, damaged
+    (damage no ``torn_tail`` flag or ``repaired`` range acknowledges) or written by a newer format."""
+
+    rows: list[Row]
+    resolved: list[Resolved]
+    flags: list[Flag]
+    problems: list[Problem]
+    coverage: dict[
+        str, str
+    ]  # source file name -> "ok", "damaged", "newer_version", ...
+    skipped_newer: int
+    complete: bool
+
+    @property
+    def outstanding(self) -> list[Row]:
+        return [row for row in self.rows if row.status == "open"]
+
+    def to_json(self) -> str:
+        """Canonical text of the whole fold: equal folds give equal bytes."""
+        return json.dumps(
+            asdict(self), sort_keys=True, ensure_ascii=False, separators=(",", ":")
+        )
+
+
+# ---------------------------------------------------------------------- fold
+
+
+def _file_name(name: str) -> str:
+    return name if name.endswith(".jsonl") else f"{name}.jsonl"
+
+
+def _label(result: ReadResult) -> str:
+    if result.file_problems:
+        return result.file_problems[0].reason
+    if result.damage:
+        return "damaged"
+    if result.skipped_newer:
+        return "newer_version"
+    return "ok"
+
+
+def _differs(event: dict, other: dict) -> bool:
+    """Different terminal state (answer versus withdrawal) or different answer text."""
+
+    def state(e: dict) -> str:
+        return "withdrawn" if e["event"] == "withdrawn" else "answered"
+
+    return state(event) != state(other) or event.get("answer") != other.get("answer")
+
+
+@dataclass
+class _Settled:
+    applied: Located | None
+    status: str
+    flags: list[Flag]
+
+
+def _settle(ask_id: str, items: list[Located], has_asked: bool) -> _Settled:
+    """Status and computed flags of one ask from its closing events (requirements 5.7, 7.8)."""
+    flags: list[Flag] = []
+    valid = sorted(
+        (loc for loc in items if _released(loc.event)), key=lambda loc: loc.key
+    )
+    invalid = [loc for loc in items if not _released(loc.event)]
+    base = [loc for loc in valid if loc.event["event"] != "corrected"]
+    # A correction counts only when it names a closing event that stands: a base one, or an
+    # earlier correction. Otherwise it is ignored and shown as ``invalid_close``.
+    known = {loc.event_id for loc in base}
+    corrections: list[Located] = []
+    for loc in valid:
+        if loc.event["event"] != "corrected":
+            continue
+        if loc.event["corrects"] in known:
+            corrections.append(loc)
+            known.add(loc.event_id)
+        else:
+            invalid.append(loc)
+    applied = base[0] if base else None
+    if base:
+        first = base[0]
+        clash = [loc for loc in base[1:] if _differs(loc.event, first.event)]
+        involved = [first, *clash]
+        ids = {loc.event_id for loc in involved}
+        settled = any(c.event["corrects"] in ids for c in corrections)
+        if clash and not settled:
+            flags.append(
+                Flag("double_close", ask_id, tuple(loc.event_id for loc in involved))
+            )
+    if corrections:
+        applied = corrections[-1]
+    if invalid:
+        flags.append(
+            Flag(
+                "invalid_close", ask_id, tuple(sorted(loc.event_id for loc in invalid))
+            )
+        )
+    if not has_asked and items:
+        flags.append(
+            Flag(
+                "missing_evidence", ask_id, tuple(sorted(loc.event_id for loc in items))
+            )
+        )
+    if any(loc.event.get("evidence_at") is None for loc in valid):
+        flags.append(
+            Flag(
+                "no_evidence_time",
+                ask_id,
+                tuple(
+                    loc.event_id
+                    for loc in valid
+                    if loc.event.get("evidence_at") is None
+                ),
+            )
+        )
+    if applied is None:
+        status = "open"
+    elif applied.event["event"] == "corrected":
+        status = applied.event["status"]
+    else:
+        status = applied.event["event"]
+    return _Settled(applied, status, flags)
+
+
+def _resolved(loc: Located, status: str, asked_at: str | None) -> Resolved:
+    event = loc.event
+    seconds, reason = _seconds(status, asked_at, event.get("evidence_at"))
+    return Resolved(
+        ask_id=event["ask_id"],
+        status=status,
+        answer=event.get("answer"),
+        channel=event["channel"],
+        by=event["by"],
+        match=event["match"],
+        via=event["event"],
+        event_id=event["event_id"],
+        at=event["at"],
+        evidence=event["evidence"],
+        evidence_at=event.get("evidence_at"),
+        source=loc.source,
+        offset=loc.offset,
+        asked_at=asked_at,
+        seconds=seconds,
+        seconds_reason=reason,
+        selected_options=event.get("selected_options"),
+        shared_span=event.get("shared_span"),
+    )
+
+
+def fold(
+    sources: Iterable[tuple[str, ReadResult]], *, registered: Iterable[Source] = ()
+) -> Fold:
+    """Fold the events of every source into rows, resolved history, flags and coverage.
+
+    ``sources`` pairs each source's file name (``issue-989.jsonl``, ``Coordinator.jsonl``; a name
+    without ``.jsonl`` gets it) with its ``read_source`` or ``read_registered`` result; the name
+    is the "source name" of the closing order. ``registered`` are the registered checkouts: one
+    that has no entry in ``sources`` is missing evidence (``missing_source``), never an empty
+    ledger. The result does not depend on the order of ``sources``.
+    """
+    named = sorted(
+        ((_file_name(name), result) for name, result in sources), key=lambda p: p[0]
+    )
+    asked: dict[str, Located] = {}
+    closers: dict[str, list[Located]] = defaultdict(list)
+    problems: list[Problem] = []
+    coverage: dict[str, str] = {}
+    skipped = 0
+    for name, result in named:
+        coverage[name] = _label(result)
+        skipped += result.skipped_newer
+        problems += [*result.file_problems, *result.damage]
+        for event, offset in zip(result.events, result.offsets, strict=True):
+            loc = Located(event, name, offset)
+            if event["event"] == "asked":
+                held = asked.get(event["ask_id"])
+                if held is None or (name, offset) < (held.source, held.offset):
+                    asked[event["ask_id"]] = loc
+            elif event["event"] in CLOSING_EVENTS:
+                closers[event["ask_id"]].append(loc)
+    for source in registered:
+        name = _file_name(source.name)
+        if name not in coverage:
+            coverage[name] = "missing_source"
+            problems.append(Problem(name, -1, "missing_source"))
+
+    rows: list[Row] = []
+    resolved: list[Resolved] = []
+    flags: list[Flag] = []
+    for ask_id in sorted(asked.keys() | closers.keys()):
+        head = asked.get(ask_id)
+        settled = _settle(ask_id, closers.get(ask_id, []), head is not None)
+        asked_at = head.event["asked_at"] if head else None
+        if settled.applied is not None and settled.status != "open":
+            resolved.append(_resolved(settled.applied, settled.status, asked_at))
+        flags += settled.flags
+        rows.append(_row(ask_id, head, settled.status))
+
+    # Two open asks with one payload_hash in one source file: one line naming both.
+    twins: dict[tuple[str, str], list[str]] = defaultdict(list)
+    for row in rows:
+        if row.status == "open" and row.source is not None and row.payload_hash:
+            twins[(row.source, row.payload_hash)].append(row.ask_id)
+    for ids in twins.values():
+        if len(ids) > 1:
+            flags += [Flag("possible_duplicate", i, tuple(sorted(ids))) for i in ids]
+
+    flags.sort(key=lambda f: (f.ask_id, f.name, f.detail))
+    by_ask: dict[str, list[str]] = defaultdict(list)
+    for flag in flags:
+        by_ask[flag.ask_id].append(flag.name)
+    rows = [replace(row, flags=tuple(sorted(set(by_ask[row.ask_id])))) for row in rows]
+    rows.sort(key=lambda r: (r.asked_at is None, r.asked_at or "", r.ask_id))
+    resolved.sort(key=lambda r: (r.evidence_at is None, r.evidence_at or "", r.ask_id))
+    problems.sort(key=lambda p: (p.source, p.offset, p.reason))
+    return Fold(
+        rows=rows,
+        resolved=resolved,
+        flags=flags,
+        problems=problems,
+        coverage=dict(sorted(coverage.items())),
+        skipped_newer=skipped,
+        complete=all(label == "ok" for label in coverage.values()),
+    )
+
+
+def _row(ask_id: str, head: Located | None, status: str) -> Row:
+    if head is None:
+        return Row(ask_id=ask_id, status=status)
+    e = head.event
+    return Row(
+        ask_id=ask_id,
+        status=status,
+        code=e["code"],
+        kind=e["kind"],
+        question=e["question"],
+        options=e["options"],
+        worktree=e["worktree"],
+        session=e["session"],
+        run=e["run"],
+        dispatch=e["dispatch"],
+        asked_at=e["asked_at"],
+        payload_hash=e["payload_hash"],
+        source=head.source,
+    )
diff --git a/tests/asks/test_decision_store.py b/tests/asks/test_decision_store.py
index 5de701c65..ac62f638d 100644
--- a/tests/asks/test_decision_store.py
+++ b/tests/asks/test_decision_store.py
@@ -1,18 +1,24 @@
-"""The decision-ledger record format (issue 989): constants, event ids, line validation.
+"""The decision-ledger record format and the fold (issue 989).
 
-Task 1 holds the schema tests only; the locked append and the reader are tested in the
-neighbouring decision test files.
+Task 1 holds the schema tests; Task 7 holds the fold tests (status, closing order, authority
+table, flags, time to answer) at the end. The locked append and the reader are tested in the
+neighbouring decision test files. Every fold fixture writes under ``tmp_path``.
 """
 
 from __future__ import annotations
 
 import copy
+import dataclasses
+import itertools
 import json
+from pathlib import Path
 
 import pytest
 
+from superclaude.cli.asks import decision_fold as df
 from superclaude.cli.asks import decision_record as rec
 from superclaude.cli.asks.decision_record import Problem, build_event_id, validate_line
+from superclaude.cli.asks.decision_store import ReadResult, Source, append, read_source
 from superclaude.cli.asks.store import payload_hash
 
 ASK = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
@@ -531,3 +537,569 @@ def test_evidence_ref_and_ids_match_the_lines_they_name():
     )
     assert validate_line(encode(line)) == line
     assert line["event_id"] == f"answered:{TOOL_ASK}:tu:toolu_1"
+
+
+# ===================================================================== the fold (Task 7)
+
+T1 = "2026-12-17T19:08:02Z"
+T2 = "2026-12-17T19:20:41Z"
+W = "issue-989.jsonl"
+COORD = "Coordinator.jsonl"
+
+
+@pytest.fixture
+def root(tmp_path: Path) -> Path:
+    path = tmp_path / "worktrees"
+    path.mkdir()
+    assert (
+        tmp_path.resolve() in path.resolve().parents
+    )  # every writable root is temporary
+    return path
+
+
+def ask_event(n: int = 1, **over) -> dict:
+    """An ``asked`` event of ask number ``n``; each ask has its own payload hash."""
+    ask_id = ASK if n == 1 else f"ask1:6f1c2d40:rec:{n:08d}#0"
+    line = asked(
+        ask_id=ask_id,
+        event_id=f"asked:{ask_id}",
+        code=f"q-{n:06x}",
+        kind="marker",
+        question=f"Question {n}?",
+        options=[],
+        payload_hash=f"{n:064x}",
+        asked_at="2026-12-17T19:00:00Z",
+    )
+    line.update(over)
+    return line
+
+
+def close_event(
+    kind: str = "answered",
+    ask_id: str = ASK,
+    ref: str = "rec1",
+    *,
+    by: str | None = None,
+    **fields,
+) -> dict:
+    """A closing event; a selection channel cites a tool use id, every other one a record."""
+    channel = fields.get("channel", "chat")
+    if channel == "selection":
+        fields.setdefault("match", "tool_result")
+        fields["evidence"] = {"tool_use_id": ref, "transcript": TRANSCRIPT}
+        id_ref = f"tu:{ref}"
+    else:
+        fields["evidence"] = {"record_uuid": ref, "transcript": TRANSCRIPT}
+        id_ref = ref
+    if kind == "withdrawn":
+        fields.setdefault("reason", "drop it")
+    line = envelope(kind, ask_id, **answer_fields(**fields))
+    if kind == "answered":
+        line["event_id"] = build_event_id("answered", ask_id=ask_id, ref=id_ref)
+    else:
+        line["event_id"] = build_event_id(kind, ask_id=ask_id, record_uuid=ref)
+    line["by"] = by or (
+        "engine:asks" if channel == "selection" else "coordinator:COORD"
+    )
+    return line
+
+
+def correction(
+    corrects: str,
+    ask_id: str = ASK,
+    ref: str = "fix1",
+    *,
+    status: str = "answered",
+    answer: str | None = "fixed",
+    **over,
+) -> dict:
+    line = envelope(
+        "corrected",
+        ask_id,
+        corrects=corrects,
+        status=status,
+        answer=answer,
+        channel="chat",
+        match="named_by_cli",
+        evidence_at="2026-12-17T20:00:00Z",
+        payload_hash=HASH,
+        evidence={"record_uuid": ref, "transcript": TRANSCRIPT},
+    )
+    line["event_id"] = build_event_id("corrected", ask_id=ask_id, record_uuid=ref)
+    line["by"] = "coordinator:COORD"
+    line.update(over)
+    return line
+
+
+def write_source(root: Path, name: str, events: list[dict]) -> Path:
+    path = root / name
+    for event in events:
+        assert append(path, event, by=event["by"]).ok
+    assert root.resolve() in path.resolve().parents
+    return path
+
+
+def folded(root: Path, files: dict[str, list[dict]], registered=()) -> df.Fold:
+    return df.fold(
+        [
+            (name, read_source(write_source(root, name, evs)))
+            for name, evs in files.items()
+        ],
+        registered=registered,
+    )
+
+
+def names(fold: df.Fold, ask_id: str = ASK) -> list[str]:
+    return [f.name for f in fold.flags if f.ask_id == ask_id]
+
+
+def test_a_selection_answer_and_a_later_different_chat_answer_fold_to_the_first_plus_double_close(
+    root,
+):
+    selection = close_event(
+        ask_id=ASK,
+        ref="toolu_9",
+        channel="selection",
+        answer="integration",
+        evidence_at=T1,
+    )
+    chat = close_event(ref="rec_chat", answer="master", evidence_at=T2)
+    out = folded(root, {W: [ask_event(), selection], COORD: [chat]})
+    (done,) = out.resolved
+    assert (done.status, done.answer, done.channel, done.source) == (
+        "answered",
+        "integration",
+        "selection",
+        W,
+    )
+    assert done.evidence == selection["evidence"]
+    assert out.outstanding == []
+    (flag,) = [f for f in out.flags if f.name == "double_close"]
+    assert flag.detail == (selection["event_id"], chat["event_id"])
+    assert out.rows[0].flags == ("double_close",)
+
+
+def test_any_read_order_gives_byte_identical_output(root):
+    selection = close_event(
+        ref="toolu_9", channel="selection", answer="integration", evidence_at=T1
+    )
+    chat = close_event(ref="rec_chat", answer="master", evidence_at=T2)
+    sources = [
+        (W, read_source(write_source(root, W, [ask_event(), ask_event(2), selection]))),
+        (COORD, read_source(write_source(root, COORD, [chat]))),
+        (
+            "issue-1.jsonl",
+            read_source(write_source(root, "issue-1.jsonl", [ask_event(3)])),
+        ),
+    ]
+    outputs = {df.fold(order).to_json() for order in itertools.permutations(sources)}
+    assert len(outputs) == 1
+    data = json.loads(outputs.pop())
+    assert [r["ask_id"] for r in data["rows"]] == sorted(
+        r["ask_id"] for r in data["rows"]
+    )
+    assert data["complete"] is True
+
+
+def test_equal_times_resolve_by_channel_rank_then_source_then_offset(root):
+    # The chat answer sits in the source that sorts first; the channel rank still decides.
+    chat = close_event(ref="c1", answer="chat words", evidence_at=T1)
+    selection = close_event(
+        ref="t1", channel="selection", answer="picked", evidence_at=T1
+    )
+    out = folded(root, {"A.jsonl": [chat], "Z.jsonl": [ask_event(), selection]})
+    assert [r.answer for r in out.resolved] == ["picked"]
+    # Same time, same channel: the source name decides, then the byte offset.
+    one = close_event(ref="c1", answer="from Z", evidence_at=T1)
+    two = close_event(ref="c2", answer="from A", evidence_at=T1)
+    out = folded(root, {"Z2.jsonl": [one], "A2.jsonl": [two, ask_event()]})
+    assert out.resolved[0].answer == "from A"
+    first = close_event(ref="c3", answer="first line", evidence_at=T1)
+    second = close_event(ref="c4", answer="second line", evidence_at=T1)
+    out = folded(root, {"B.jsonl": [ask_event(), first, second]})
+    assert out.resolved[0].answer == "first line"
+    assert [f.name for f in out.flags] == ["double_close"]
+    assert out.flags[0].detail == (first["event_id"], second["event_id"])
+
+
+def test_closing_order_key_puts_a_missing_time_last_and_ranks_the_channels():
+    key = df.closing_order_key
+    assert key({"evidence_at": T1, "channel": "chat"}) < key(
+        {"evidence_at": T2, "channel": "chat"}
+    )
+    assert key({"evidence_at": T2, "channel": "chat"}) < key(
+        {"evidence_at": None, "channel": "selection"}
+    )
+    ranks = [
+        key({"evidence_at": T1, "channel": c})
+        for c in ("selection", "chat", "relay", "dashboard")
+    ]
+    assert ranks == sorted(ranks)
+    assert key({"evidence_at": T1, "channel": "chat"}, "a", 9) < key(
+        {"evidence_at": T1, "channel": "chat"}, "b", 0
+    )
+    assert key({"evidence_at": T1, "channel": "chat"}, "a", 1) < key(
+        {"evidence_at": T1, "channel": "chat"}, "a", 2
+    )
+
+
+def test_the_same_text_twice_gives_no_flag(root):
+    one = close_event(ref="c1", answer="approved", evidence_at=T1)
+    two = close_event(ref="c2", answer="approved", evidence_at=T2)
+    out = folded(root, {W: [ask_event(), one], COORD: [two]})
+    assert out.flags == []
+    assert out.rows[0].flags == ()
+    assert len(out.resolved) == 1
+    assert out.resolved[0].event_id == one["event_id"]
+
+
+def test_an_answer_then_a_withdrawal_is_a_double_close_and_the_first_stays(root):
+    answer = close_event(ref="c1", answer="approved", evidence_at=T1)
+    withdrawal = close_event("withdrawn", ref="c2", answer="drop it", evidence_at=T2)
+    out = folded(root, {W: [ask_event(), answer, withdrawal]})
+    assert out.resolved[0].status == "answered"
+    assert names(out) == ["double_close"]
+    # In the other order the withdrawal is first: the entry is withdrawn, never answered.
+    earlier = close_event("withdrawn", ref="c3", answer="drop it", evidence_at=T1)
+    later = close_event(ref="c4", answer="approved", evidence_at=T2)
+    out = folded(root, {"W2.jsonl": [ask_event(), earlier, later]})
+    assert [r.status for r in out.resolved] == ["withdrawn"]
+    assert out.resolved[0].seconds is None and out.resolved[0].seconds_reason is None
+    assert names(out) == ["double_close"]
+
+
+def test_an_owner_correction_settles_a_double_close_and_changes_the_answer(root):
+    one = close_event(ref="c1", answer="yes", evidence_at=T1)
+    two = close_event(ref="c2", answer="no", evidence_at=T2)
+    fix = correction(one["event_id"], answer="no, keep the branch")
+    out = folded(root, {W: [ask_event(), one], COORD: [two, fix]})
+    assert out.flags == []
+    (done,) = out.resolved
+    assert (done.answer, done.via, done.event_id) == (
+        "no, keep the branch",
+        "corrected",
+        fix["event_id"],
+    )
+    # Naming the other event of the conflict settles it as well; the corrected event stays history.
+    out = folded(
+        root,
+        {
+            "W3.jsonl": [
+                ask_event(),
+                one,
+                two,
+                correction(two["event_id"], status="withdrawn", answer="gone"),
+            ]
+        },
+    )
+    assert [(r.status, r.via) for r in out.resolved] == [("withdrawn", "corrected")]
+    assert out.flags == []
+
+
+def test_a_correction_can_reopen_an_entry_and_one_that_names_nothing_is_ignored(root):
+    answer = close_event(ref="c1", answer="yes", evidence_at=T1)
+    reopen = correction(answer["event_id"], status="open", answer=None)
+    out = folded(root, {W: [ask_event(), answer, reopen]})
+    assert [r.ask_id for r in out.outstanding] == [ASK]
+    assert out.resolved == []
+    ghost = correction("answered:no:such:event", ref="fix2")
+    out = folded(root, {"W4.jsonl": [ask_event(), answer, ghost]})
+    assert [r.answer for r in out.resolved] == [
+        "yes"
+    ]  # the ignored correction changed nothing
+    (flag,) = out.flags
+    assert (flag.name, flag.detail) == ("invalid_close", (ghost["event_id"],))
+    # A correction cannot close an entry that nobody closed.
+    out = folded(
+        root, {"W5.jsonl": [ask_event(), correction("answered:x:y", ref="fix3")]}
+    )
+    assert out.resolved == [] and [r.ask_id for r in out.outstanding] == [ASK]
+
+
+def test_a_correction_may_correct_an_earlier_correction(root):
+    answer = close_event(ref="c1", answer="yes", evidence_at=T1)
+    first = correction(
+        answer["event_id"], ref="f1", answer="maybe", evidence_at="2026-12-17T20:00:00Z"
+    )
+    second = correction(
+        first["event_id"], ref="f2", answer="no", evidence_at="2026-12-17T20:10:00Z"
+    )
+    out = folded(root, {W: [ask_event(), answer, second, first]})
+    assert [r.answer for r in out.resolved] == ["no"]
+    assert out.flags == []
+
+
+@pytest.mark.parametrize(
+    ("channel", "by"),
+    [
+        ("dashboard", "dashboard:alice"),
+        ("relay", "coordinator:COORD"),
+        ("relay", "engine:asks"),
+        ("worker_session", "engine:asks"),
+        ("worker_session", "coordinator:COORD"),
+        ("chat", "engine:asks"),
+        ("chat", "agent:claude"),
+        ("chat", "coordinator:"),
+        ("chat", "decide:q1"),
+        ("selection", "coordinator:COORD"),
+        ("selection", "dashboard:alice"),
+    ],
+)
+def test_a_close_from_an_unreleased_channel_and_writer_pair_leaves_the_ask_open(
+    root, channel, by
+):
+    bad = close_event(
+        ref="x1", channel=channel, by=by, human=True
+    )  # a forged human boolean
+    out = folded(root, {W: [ask_event(), bad]})
+    assert [r.ask_id for r in out.outstanding] == [ASK]
+    assert out.resolved == []
+    assert out.rows[0].status == "open"
+    (flag,) = out.flags
+    assert (flag.name, flag.detail) == ("invalid_close", (bad["event_id"],))
+    assert out.rows[0].flags == ("invalid_close",)
+
+
+def test_an_invalid_close_never_blocks_a_valid_one_and_withdrawals_follow_the_same_table(
+    root,
+):
+    bad = close_event(
+        ref="x1",
+        channel="dashboard",
+        by="dashboard:alice",
+        evidence_at="2026-12-17T19:01:00Z",
+    )
+    forged = close_event(
+        "withdrawn", ref="x2", by="engine:asks", evidence_at="2026-12-17T19:02:00Z"
+    )
+    good = close_event(ref="g1", answer="approved", evidence_at=T2)
+    out = folded(root, {W: [ask_event(), bad, forged, good]})
+    assert [(r.answer, r.channel) for r in out.resolved] == [("approved", "chat")]
+    assert names(out) == ["invalid_close"]
+    assert set(out.flags[0].detail) == {bad["event_id"], forged["event_id"]}
+
+
+def test_the_dashboard_and_worker_session_rows_open_only_with_their_constants(
+    root, monkeypatch
+):
+    dash = close_event(
+        ref="d1", channel="dashboard", by="dashboard:alice", answer="yes"
+    )
+    session = close_event(
+        ref="s1",
+        ask_id=ask_event(2)["ask_id"],
+        channel="worker_session",
+        by="engine:asks",
+        answer="yes",
+    )
+    events = {W: [ask_event(), ask_event(2), dash, session]}
+    assert folded(root, events).resolved == []
+    monkeypatch.setattr(rec, "DASHBOARD_ANSWERS_RELEASED", True)
+    monkeypatch.setattr(rec, "WORKER_SESSION_CLOSURE_RELEASED", True)
+    out = folded(root, {"W6.jsonl": events[W]})
+    assert sorted(r.channel for r in out.resolved) == ["dashboard", "worker_session"]
+    relay = close_event(ref="r1", channel="relay", by="coordinator:COORD")
+    assert (
+        folded(root, {"W7.jsonl": [ask_event(), relay]}).resolved == []
+    )  # relay has no writer
+
+
+def test_a_closing_event_with_no_asked_line_is_missing_evidence_and_is_resolved_history(
+    root,
+):
+    answer = close_event(ref="c1", answer="approved", evidence_at=T1)
+    out = folded(root, {COORD: [answer]})
+    assert out.outstanding == []
+    (done,) = out.resolved
+    assert (done.answer, done.channel, done.source, done.offset) == (
+        "approved",
+        "chat",
+        COORD,
+        0,
+    )
+    assert done.asked_at is None and done.seconds_reason == "asked_at_missing"
+    assert out.rows[0].flags == ("missing_evidence",)
+    assert out.rows[0].question is None
+
+
+def test_the_answer_lives_only_in_resolved_history_never_in_the_outstanding_rows(root):
+    answer = close_event(ref="c1", answer="approved", evidence_at=T1)
+    out = folded(root, {W: [ask_event(), ask_event(2), answer]})
+    assert [r.ask_id for r in out.outstanding] == [ask_event(2)["ask_id"]]
+    fields = {f.name for f in dataclasses.fields(df.Row)}
+    assert not fields & {"answer", "channel", "by", "evidence", "evidence_at", "offset"}
+    row_text = json.dumps([dataclasses.asdict(r) for r in out.outstanding])
+    assert "approved" not in row_text
+    assert out.resolved[0].evidence == answer["evidence"]
+
+
+@pytest.mark.parametrize(
+    ("asked_at", "evidence_at", "seconds", "reason"),
+    [
+        ("2026-12-17T19:07:30Z", "2026-12-17T19:20:41Z", 791, None),
+        ("2026-12-17T19:07:30Z", "2026-12-17T19:07:30Z", 0, None),
+        (None, "2026-12-17T19:20:41Z", None, "asked_at_missing"),
+        ("2026-12-17T19:07:30Z", None, None, "evidence_at_missing"),
+        (None, None, None, "asked_at_missing"),
+        ("2026-12-17T19:30:00Z", "2026-12-17T19:20:41Z", None, "negative"),
+    ],
+)
+def test_time_to_answer_is_the_evidence_time_minus_the_ask_time_or_null_with_a_reason(
+    root, asked_at, evidence_at, seconds, reason
+):
+    answer = close_event(ref="c1", answer="approved", evidence_at=evidence_at)
+    out = folded(root, {W: [ask_event(asked_at=asked_at), answer]})
+    (done,) = out.resolved
+    assert df.time_to_answer(done) == (seconds, reason)
+    assert (done.seconds, done.seconds_reason) == (seconds, reason)
+    assert ("no_evidence_time" in names(out)) == (evidence_at is None)
+
+
+def test_time_to_answer_is_null_without_a_reason_while_open_or_withdrawn():
+    class Entry:
+        asked_at = "2026-12-17T19:07:30Z"
+        evidence_at = "2026-12-17T19:20:41Z"
+
+    for status in ("open", "withdrawn"):
+        entry = Entry()
+        entry.status = status
+        assert df.time_to_answer(entry) == (None, None)
+
+
+def test_a_closing_event_without_a_time_sorts_last_and_adds_no_evidence_time(root):
+    undated = close_event(ref="c1", answer="no date", evidence_at=None)
+    dated = close_event(ref="c2", answer="dated", evidence_at=T2)
+    out = folded(root, {W: [ask_event(), undated, dated]})
+    assert out.resolved[0].answer == "dated"
+    assert sorted(names(out)) == ["double_close", "no_evidence_time"]
+    only = folded(root, {"W8.jsonl": [ask_event(), undated]})
+    assert only.resolved[0].answer == "no date" and names(only) == ["no_evidence_time"]
+
+
+def test_two_open_asks_with_one_payload_hash_in_one_source_are_possible_duplicates(
+    root,
+):
+    other = ask_event(2, payload_hash=ask_event()["payload_hash"])
+    out = folded(
+        root,
+        {
+            W: [ask_event(), other],
+            "issue-2.jsonl": [ask_event(3, payload_hash=ask_event()["payload_hash"])],
+        },
+    )
+    dup = [f for f in out.flags if f.name == "possible_duplicate"]
+    assert sorted(f.ask_id for f in dup) == sorted([ASK, other["ask_id"]])
+    assert all(f.detail == tuple(sorted([ASK, other["ask_id"]])) for f in dup)
+    # Once one of them is answered the pair is no longer open: no flag.
+    answered = close_event(ref="c1", answer="approved", evidence_at=T1)
+    out = folded(root, {"W9.jsonl": [ask_event(), other, answered]})
+    assert out.flags == []
+
+
+def test_annotations_and_unknown_events_never_change_status(root):
+    extras = [
+        envelope(
+            "flagged",
+            reason="hash_mismatch",
+            candidates=[ASK],
+            words="approved",
+            evidence=RECORD_EVIDENCE,
+            event_id=f"flagged:hash_mismatch:{ASK}:d4e5f6a7",
+        ),
+        envelope(
+            "classified",
+            category="a",
+            complexity="b",
+            taxonomy_version="t/1",
+            event_id=f"classified:{ASK}:t/1",
+        ),
+        envelope(
+            "decided",
+            pipeline="quick",
+            config="q1",
+            attempt="a1",
+            answer="approve",
+            tokens=1,
+            seconds=1.0,
+            result_ref=None,
+            status="succeeded",
+            event_id=f"decided:{ASK}:quick:q1:a1",
+            by="decide:q1",
+        ),
+        envelope(
+            "source_retired",
+            source=W,
+            retired_at=AT,
+            event_id=f"source_retired:{ASK}:{W}",
+            by="retire",
+        ),
+        envelope(
+            "repaired",
+            ask_id=None,
+            source=W,
+            evidence_copy="/x",
+            valid_bytes=0,
+            event_id="repaired:issue-989.jsonl:t",
+            by="repair",
+        ),
+        envelope(
+            "brand_new", answer="approved", channel="chat", event_id="brand_new:1"
+        ),
+    ]
+    out = folded(root, {W: [ask_event(), *extras]})
+    assert [r.ask_id for r in out.outstanding] == [ASK]
+    assert out.resolved == [] and out.flags == []
+
+
+def test_a_source_that_is_registered_but_not_read_is_missing_evidence_never_empty(root):
+    present = Source("issue-989", root / "issue-989")
+    absent = Source("issue-1", root / "issue-1")
+    out = df.fold([(W, ReadResult())], registered=[present, absent])
+    assert out.complete is False
+    assert out.coverage == {W: "ok", "issue-1.jsonl": "missing_source"}
+    assert [(p.source, p.reason) for p in out.problems] == [
+        ("issue-1.jsonl", "missing_source")
+    ]
+    assert df.fold([(W, ReadResult())], registered=[present]).complete is True
+
+
+def test_damage_makes_the_fold_incomplete_but_the_good_rows_stay(root):
+    path = write_source(root, W, [ask_event()])
+    with open(path, "ab") as handle:
+        handle.write(b"this is not json\n")
+    out = df.fold([(W, read_source(path))])
+    assert [r.ask_id for r in out.outstanding] == [ASK]
+    assert out.complete is False and out.coverage == {W: "damaged"}
+    assert [p.reason for p in out.problems] == ["not_json"]
+
+
+def test_a_torn_tail_that_a_flag_acknowledges_is_not_damage(root):
+    path = write_source(root, W, [ask_event()])
+    with open(path, "ab") as handle:
+        handle.write(b'{"v":1,"event":"answ')  # a fragment with no LF
+    assert append(path, ask_event(2), by="engine:asks").ok  # LF, torn_tail flag, event
+    out = df.fold([(W, read_source(path))])
+    assert out.complete is True and out.coverage == {W: "ok"}
+    assert len(out.rows) == 2
+
+
+def test_a_newer_version_line_is_counted_and_makes_the_fold_incomplete(root):
+    path = write_source(root, W, [ask_event()])
+    with open(path, "ab") as handle:
+        handle.write(b'{"v":2,"event":"asked"}\n')
+    out = df.fold([(W, read_source(path))])
+    assert (out.skipped_newer, out.complete, out.coverage) == (
+        1,
+        False,
+        {W: "newer_version"},
+    )
+    assert out.problems == []
+
+
+def test_a_file_level_problem_is_the_coverage_label(root):
+    broken = ReadResult(
+        problems=[Problem("/x/issue-989.jsonl", -1, "unreadable:EACCES")]
+    )
+    out = df.fold([(W, broken)])
+    assert out.coverage == {W: "unreadable:EACCES"} and out.complete is False
+    assert [p.reason for p in out.problems] == ["unreadable:EACCES"]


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
