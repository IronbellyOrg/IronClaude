7cffc8a6a145ffce5e44cbf4f642caa9a1c33ff3
Review one task for spec compliance.

Task brief: ## Task 11: Add the forward transcript reader and its cursor

Depends on: Task 10

In `src/superclaude/cli/asks/decision_ingest.py` add `ForwardReader(cursor_path)` with `read(transcripts, *, budget_s) -> ForwardResult(asks, answers, flags, behind)` following requirements section 6.11. Read each registered transcript forward from a stored cursor `(path, inode, byte offset of the last complete LF)`, starting at byte 0, in capped reads (the same 4 MiB cap the sweep uses; the value is UNVERIFIED: read `src/superclaude/cli/sweep/probes.py` around the read cap before copying it), advancing through complete records only so a half-written last line waits; keep the question-to-tool-use mapping across reads so a result on a later read binds to its earlier question; append `asked` and, for a valid selection result, `answered` in the same lock hold; save the cursor only after those events are durable; a changed inode, a shrunk file or lost cursor state rereads from byte 0 (deterministic event ids add nothing); while unread backlog remains label the view `cursor_behind`. The cursor file lives under `engine_dir(root_key(root))` (`src/superclaude/cli/engine/state.py:139` and `:124`; the asks module folder name is UNVERIFIED) and is written with `write_atomic`. Extend `tests/asks/test_decision_cursor.py`.

Covers: REQ-989001, REQ-989002, REQ-989003

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_cursor.py -v` passes with check J fixtures: a selection ask and its valid result between two ticks give `asked` and `answered` with the record times; a marker ask plus a reply between ticks give `asked` plus a flagged candidate; an ask and its result split across two reads still bind; truncating and rewriting the file adds no duplicate line; a crash before the cursor save adds no duplicate; a read cut by the cap labels the view `cursor_behind`.
- The relay detector `detect_asks` in `src/superclaude/cli/sweep/asks.py` is not modified by this task (`git diff --stat` shows only `decision_ingest.py` and tests).
- Time use is bounded by the `budget_s` argument: with an exhausted budget the reader returns what it finished and `behind: True`.

AC ids (source order): T11.AC1; T11.AC2; T11.AC3
T11.AC1 = `uv run pytest tests/asks/test_decision_cursor.py -v` passes with check J fixtures: a selection ask and its valid result between two ticks give `asked` and `answered` with the record times; a marker ask plus a reply between ticks give `asked` plus a flagged candidate; an ask and its result split across two reads still bind; truncating and rewriting the file adds no duplicate line; a crash before the cursor save adds no duplicate; a read cut by the cap labels the view `cursor_behind`.
T11.AC2 = The relay detector `detect_asks` in `src/superclaude/cli/sweep/asks.py` is not modified by this task (`git diff --stat` shows only `decision_ingest.py` and tests).
T11.AC3 = Time use is bounded by the `budget_s` argument: with an exhausted budget the reader returns what it finished and `behind: True`.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 7cffc8a6a145ffce5e44cbf4f642caa9a1c33ff3
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_ingest.py b/src/superclaude/cli/asks/decision_ingest.py
index d5b512f5d..210bc1d1c 100644
--- a/src/superclaude/cli/asks/decision_ingest.py
+++ b/src/superclaude/cli/asks/decision_ingest.py
@@ -29,18 +29,61 @@ and only build events; the caller appends them:
   of that session: those answers, and for a person-looking reply after a marker or Dispatch ask
   only ``flagged unverified_source`` (or ``flagged machine_record``). No free text closes an ask
   in version 1, so a worker-session reply and a Dispatch ``tool_result`` never write ``answered``.
+
+``ForwardReader`` (requirements 6.11, design 5.2) reads each transcript forward from a stored
+cursor and appends what happened between two ticks: ``asked`` for every ask after the cursor,
+open or already settled, and ``answered`` for a valid selection result, in one hold of the
+source's lock; the cursor is saved only after those lines are durable. The relay detector
+``sweep/asks.py:detect_asks`` is not changed: it reports open asks only, so the reader runs it on
+each stretch of records between two person-looking replies with the tool results left out, where
+every ask is still open.
+
+The two values the plan marked UNVERIFIED, as found:
+
+* The read cap is 4 MiB: ``TRANSCRIPT_TAIL = 4 * 1024 * 1024`` (``sweep/probes.py:121``) is the
+  size up to which the sweep reads a transcript whole (``probes.py:1042``); a larger file is read
+  backward in ``TRANSCRIPT_CHUNK`` pieces of 1 MiB (``probes.py:124``). The reader copies the 4 MiB
+  value by importing it, so the two stay equal.
+* The asks module's folder under ``engine_dir(root_key(root))`` (``engine/state.py:139``, ``:124``)
+  is ``asks``: the engine keeps each module's ``state.json`` at ``engine_dir(key) / <module name>``
+  (``engine/state.py:144-147``, called with ``spec.name`` at ``engine/worker.py:138``) and the
+  asks module is registered as ``name="asks"`` (``asks/module.py:224``). Nothing in the engine
+  removes a file it does not know from that folder, so the cursor file sits beside ``state.json``.
 """
 
 from __future__ import annotations
 
+import hashlib
+import json
+import os
+import time
+from collections.abc import Callable, Iterable
 from dataclasses import dataclass, field
 from datetime import datetime
 from pathlib import Path
 from typing import Any
 
-from superclaude.cli.engine.clock import iso_utc, parse_time
-from superclaude.cli.engine.state import LOCK_TIMEOUT_SECONDS
-from superclaude.cli.sweep.asks import _blocks, _is_human_reply, _result_text, _text_of
+from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
+from superclaude.cli.engine.state import (
+    LOCK_TIMEOUT_SECONDS,
+    LockTimeout,
+    engine_dir,
+    locked,
+    private_umask,
+    root_key,
+    write_atomic,
+)
+from superclaude.cli.sweep.asks import (
+    _PENDING_RESULT,
+    _blocks,
+    _is_human_reply,
+    _result_text,
+    _text_of,
+    _usable,
+    detect_asks,
+)
+from superclaude.cli.sweep.probes import TRANSCRIPT_TAIL
+from superclaude.cli.sweep.report import sanitize
 
 from . import relay, store
 from .decision_fold import Fold, fold
@@ -48,10 +91,16 @@ from .decision_match import refuse_machine_record, short_code
 from .decision_record import RECORD_VERSION, build_event_id, evidence_ref
 from .decision_store import (
     COORDINATOR_SOURCE,
+    LOCK_NAME,
+    AppendResult,
     Checkout,
     Failure,
     GitRunner,
     Source,
+    _append_locked,
+    _on_network_fs,
+    _refused,
+    _serialize,
     append,
     coordinator_checkout,
     read_registered,
@@ -506,6 +555,23 @@ def settle_records(
       ``unverified_source`` holding its verbatim words. A record that ends in ``?`` is never a
       candidate for ``unverified_source`` and, like a nudge, does not end the candidate window.
     """
+    return _settle(records, asks, session=session, transcript=transcript, at=at)[0]
+
+
+def _settle(
+    records: list[Any],
+    asks: list[dict[str, Any]],
+    *,
+    session: str,
+    transcript: str,
+    at: str,
+) -> tuple[list[dict[str, Any]], list[str]]:
+    """``settle_records`` and the ids of the marker and Dispatch asks still in the candidate window.
+
+    The second value is what a later read must still treat as older than its first record: the
+    forward reader keeps those asks (``ForwardReader``), the others were already passed by a
+    person-looking record.
+    """
     usable = [
         r
         for r in records
@@ -569,4 +635,491 @@ def settle_records(
             )
         if refuse_machine_record(text) is None and not question:
             boundary = i
-    return events
+    waiting = [ask_id for ask_id, at_index in position.items() if boundary < at_index]
+    return events, waiting
+
+
+# ------------------------------------------------------ the forward reader and its cursor
+
+READ_CAP = TRANSCRIPT_TAIL  # 4 MiB, the sweep's whole-read size (probes.py:121; see the docstring)
+CURSOR_VERSION = 1
+CURSOR_FOLDER = "asks"  # the asks module's folder under engine_dir (asks/module.py:224)
+CURSOR_NAME = "decision-cursor.json"
+_PENDING_KINDS = ("marker", "selection", "dispatch")
+# An event the ledger can never take (the event itself is wrong, not the file or the lock): its
+# ask is reported as unwritten and the cursor moves on. Every other refusal holds the cursor, so
+# the next tick reads the same bytes again.
+_FINAL_REFUSALS = (
+    "invalid_event",
+    "event_conflict",
+    "payload_conflict",
+    "asked_not_written",
+)
+ANCHOR_BYTES = 256  # the bytes before the offset that must still be the same bytes
+
+
+def cursor_path(
+    root: str | os.PathLike, state_home: str | os.PathLike | None = None
+) -> Path:
+    """``engine_dir(root_key(root)) / asks / decision-cursor.json`` (requirements 6.11 step 7)."""
+    return engine_dir(root_key(root), state_home) / CURSOR_FOLDER / CURSOR_NAME
+
+
+@dataclass(frozen=True)
+class ForwardAsk:
+    """One ask the reader found after a cursor and the record that settled it in the same read.
+
+    ``asked`` is the ``asked`` event of the ask (written now, or already in the ledger).
+    ``settled_by`` is the ``uuid`` of the person-looking reply that ended a marker ask, or of the
+    ``tool_result`` record of a selection or Dispatch ask; None while it is open.
+    """
+
+    asked: dict[str, Any]
+    settled_by: str | None
+
+
+@dataclass
+class ForwardResult:
+    """What one ``ForwardReader.read`` finished (a transcript whose lines are not durable is left out).
+
+    ``behind`` is True while unread backlog remains (a read cut by the cap, a transcript not
+    reached before the budget ended, or a transcript that must be read again): the view then
+    carries the coverage label ``cursor_behind``. ``unwritten`` names what could not be written
+    and why; a transcript-level failure is named by the transcript path.
+    """
+
+    asks: list[ForwardAsk] = field(default_factory=list)
+    answers: list[dict[str, Any]] = field(default_factory=list)
+    flags: list[dict[str, Any]] = field(default_factory=list)
+    behind: bool = False
+    unwritten: list[Unwritten] = field(default_factory=list)
+    lock_timeout: bool = False
+
+
+@dataclass
+class _Pass:
+    """What one ``read`` call knows of the ledger, updated as it writes."""
+
+    registered: list[Source]
+    coordinator: Checkout | Failure
+    rows: dict[str, Any]
+    taken: set[str]
+    seen: set[str]
+    stamp: str
+    run: str | None
+    busy: set[Path] = field(default_factory=set)
+
+
+def _json_records(data: bytes) -> list[dict[str, Any]]:
+    """The records of ``data`` (whole lines only); a line that is not a JSON object is skipped."""
+    found = []
+    for raw in data.split(b"\n"):
+        try:
+            record = json.loads(raw) if raw.strip() else None
+        except ValueError:
+            continue
+        if isinstance(record, dict):
+            found.append(record)
+    return found
+
+
+def _all_asks(records: list[dict[str, Any]], session: str) -> list[Any]:
+    """Every ask in ``records``, open or already settled (``detect_asks`` reports open ones only).
+
+    The records are cut at each person-looking reply and the tool results are left out, so in
+    each piece nothing settles an ask: a person's reply is the first record of the next piece, and
+    a result is no longer there to answer a selection or Dispatch ask. A marker line that repeats a
+    Bash ask is still one ask when both lie in one piece, as in the detector.
+
+    shortcut: a marker and the Bash ask it repeats that fall in two different reads are two asks
+    here; upgrade by carrying the open exchange's Bash questions in the cursor.
+    """
+    pieces: list[list[dict[str, Any]]] = [[]]
+    for record in records:
+        if _is_human_reply(record):
+            pieces.append([record])
+        elif not any(b.get("type") == "tool_result" for b in _blocks(record)):
+            pieces[-1].append(record)
+    return [a for piece in pieces for a in detect_asks(piece, session, parse_time)]
+
+
+def _raw_questions(
+    records: list[dict[str, Any]], tool_use_id: str
+) -> list[dict[str, Any]]:
+    """The questions of an ``AskUserQuestion`` tool use, as the tool use input lists them."""
+    for record in records:
+        for block in _blocks(record):
+            if block.get("type") != "tool_use" or block.get("id") != tool_use_id:
+                continue
+            tool_input = block.get("input")
+            listed = (
+                tool_input.get("questions") if isinstance(tool_input, dict) else None
+            )
+            return [
+                {
+                    "question": q["question"]
+                    if isinstance(q.get("question"), str)
+                    else "",
+                    "options": [
+                        {"label": o["label"], "description": o.get("description") or ""}
+                        for o in (q.get("options") or [])
+                        if isinstance(o, dict) and isinstance(o.get("label"), str)
+                    ],
+                }
+                for q in (listed if isinstance(listed, list) else [])
+                if isinstance(q, dict)
+            ]
+    return []
+
+
+def _build(ask: Any, records: list[dict[str, Any]], session: str) -> tuple[dict, dict]:
+    """``(payload, view)`` of one ask.
+
+    ``payload`` has the shape and the sanitized text of the sweep's ``asks`` rows
+    (``sweep/report.py:1037-1062``), so ``store.payload_hash`` gives the same hash as the one
+    ``record_scan`` stored for the same ask and a later scan finds no ``payload_conflict``.
+    ``view`` is the ask as the matching code reads it: the raw option labels and, for a selection
+    ask, the raw question list, which the result is read against.
+    """
+    payload = {
+        "ask_id": sanitize(ask.ask_id),
+        "kind": ask.kind,
+        "row_id": f"transcript:{session}",
+        "question": sanitize(ask.question),
+        "options": [
+            {"label": sanitize(label), "description": sanitize(desc)}
+            for label, desc in ask.options
+        ],
+        "record_time": iso_utc(ask.record_ts) if ask.record_ts is not None else None,
+    }
+    view = {
+        **payload,
+        "question": ask.question,  # raw: an echo of it is found in a record's own words
+        "payload_hash": store.payload_hash(payload),
+        "options": [
+            {"label": label, "description": desc} for label, desc in ask.options
+        ],
+        "multi_select": bool(ask.multi_select),
+    }
+    if ask.kind == "selection":
+        view["questions"] = _raw_questions(records, ask.tool_use_id)
+    return payload, view
+
+
+def _settled_by(ask: Any, records: list[dict[str, Any]]) -> str | None:
+    """The ``uuid`` of the record that settled ``ask`` inside ``records`` (the detector's rule)."""
+    first = next((i for i, r in enumerate(records) if r["uuid"] == ask.record_uuid), -1)
+    for record in records[first + 1 :]:
+        if record["type"] != "user":
+            continue
+        if ask.kind == "marker":
+            if _is_human_reply(record):
+                return record["uuid"]
+            continue
+        for block in _blocks(record):
+            if (
+                block.get("type") != "tool_result"
+                or block.get("tool_use_id") != ask.tool_use_id
+            ):
+                continue
+            if ask.kind == "selection" or (
+                not block.get("is_error")
+                and not _PENDING_RESULT.search(_result_text(block))
+            ):
+                return record["uuid"]
+    return None
+
+
+def _append_batch(
+    dest: Path, events: list[dict[str, Any]], lock_timeout: float
+) -> list[AppendResult]:
+    """``decision_store.append`` for several events under ONE hold of ``dest``'s lock.
+
+    The same guards as ``append`` (a symlink, a network disk, the line check) and the same locked
+    step per event (``_append_locked``: the ``event_id`` lookup, the torn-tail repair, write, fsync),
+    so the ``asked`` line and the ``answered`` line of one read are durable together or the later
+    one is reported as not written (requirements 6.11 step 4). One result per event, in order.
+    """
+    dest = Path(dest)
+    if any(p.is_symlink() for p in (dest, dest.parent, dest.parent / LOCK_NAME)):
+        return [_refused("symlink")] * len(events)
+    if _on_network_fs(dest):
+        return [_refused("not_local_disk")] * len(events)
+    lines = [_serialize(e, BY) for e in events]
+    done: list[AppendResult] = []
+    lost: set[str] = (
+        set()
+    )  # asks whose ``asked`` line was refused: nothing may follow it
+    try:
+        with private_umask(), locked(dest, LOCK_NAME, lock_timeout):
+            for event, line in zip(events, lines, strict=True):
+                if event["ask_id"] in lost:
+                    done.append(_refused("asked_not_written"))
+                    continue
+                done.append(
+                    line
+                    if isinstance(line, AppendResult)
+                    else _append_locked(dest, line, BY)
+                )
+                if event["event"] == "asked" and not done[-1].ok:
+                    lost.add(event["ask_id"])
+    except LockTimeout:
+        return [_refused("lock_timeout")] * len(events)  # taken before the first line
+    except OSError as exc:
+        reason = f"{type(exc).__name__}: {exc}"
+        done += [_refused("io_error", reason)] * (len(events) - len(done))
+    return done
+
+
+def _anchor(handle: Any, offset: int) -> str:
+    """A hash of the ``ANCHOR_BYTES`` bytes that end at ``offset``.
+
+    A transcript cut to nothing and written again keeps its inode, and may be longer than the old
+    offset by then; the bytes before the offset are what tells it from the file the cursor saw.
+    """
+    first = max(0, offset - ANCHOR_BYTES)
+    handle.seek(first)
+    return hashlib.sha256(handle.read(offset - first)).hexdigest()
+
+
+def _entry_ok(entry: Any) -> bool:
+    return (
+        isinstance(entry, dict)
+        and type(entry.get("inode")) is int
+        and type(entry.get("offset")) is int
+        and entry["offset"] >= 0
+        and isinstance(entry.get("anchor"), str)
+        and isinstance(entry.get("pending"), list)
+        and all(
+            isinstance(v, dict)
+            and isinstance(v.get("ask_id"), str)
+            and v.get("kind") in _PENDING_KINDS
+            for v in entry["pending"]
+        )
+    )
+
+
+class ForwardReader:
+    """Read registered transcripts forward from a stored cursor (requirements 6.11).
+
+    The cursor file holds, for each transcript path, ``inode``, ``offset`` (the byte after the
+    last complete LF that was read) and ``pending``: the asks that were seen and may still be
+    settled by a later record, which is the question-to-tool-use mapping kept across reads. It is
+    written whole with ``write_atomic`` and only after the events of that transcript are durable.
+    A missing or damaged file, a transcript with no entry, a changed inode or a file shorter than
+    its offset reads from byte 0; the deterministic ``event_id`` makes the reread add nothing.
+    One tick reads one cap per transcript and never holds a lock while it reads a file.
+    """
+
+    def __init__(
+        self,
+        cursor_path: Path,
+        *,
+        sources: SourceMap,
+        run_id: str | None = None,
+        read_cap: int = READ_CAP,
+        lock_timeout: float = LOCK_TIMEOUT_SECONDS,
+        clock: Callable[[], float] = time.monotonic,
+    ) -> None:
+        self.cursor_path = Path(cursor_path)
+        self.sources = sources
+        self.run_id = run_id
+        self.read_cap = read_cap
+        self.lock_timeout = lock_timeout
+        self.clock = clock
+        self.entries: dict[str, dict[str, Any]] = {}
+
+    def _load(self) -> dict[str, dict[str, Any]]:
+        try:
+            data = json.loads(self.cursor_path.read_text("utf-8"))
+        except (OSError, ValueError):
+            return {}  # lost cursor state: every transcript starts at byte 0
+        listed = data.get("transcripts") if isinstance(data, dict) else None
+        if not isinstance(listed, dict) or data.get("version") != CURSOR_VERSION:
+            return {}
+        return {k: v for k, v in listed.items() if _entry_ok(v)}
+
+    def _save(self, out: ForwardResult) -> None:
+        try:
+            with private_umask():
+                write_atomic(
+                    self.cursor_path,
+                    {"version": CURSOR_VERSION, "transcripts": self.entries},
+                )
+        except (
+            OSError
+        ):  # the events stay; the next tick reads the same bytes and adds nothing
+            out.unwritten.append(Unwritten(str(self.cursor_path), "cursor_not_saved"))
+
+    def read(
+        self,
+        transcripts: Iterable[Path | str],
+        *,
+        budget_s: float,
+        now: datetime | None = None,
+    ) -> ForwardResult:
+        """Read one capped piece of each transcript, stopping before a transcript once ``budget_s`` is spent."""
+        out = ForwardResult()
+        paths = [Path(t) for t in transcripts]
+        if not paths:
+            return out
+        registered, coordinator = self.sources.registered, self.sources.coordinator
+        if isinstance(
+            registered, Failure
+        ):  # git could not list the worktrees: read nothing
+            out.unwritten = [Unwritten(str(p), registered.reason) for p in paths]
+            out.behind = True
+            return out
+        started = self.clock()
+        ledger, seen = _read_ledger(registered, coordinator)
+        rows = {r.ask_id: r for r in ledger.rows if r.code is not None}
+        state = _Pass(
+            registered,
+            coordinator,
+            rows,
+            {r.code for r in rows.values() if r.status == "open"},
+            seen,
+            iso_utc(now or utc_now()),
+            self.run_id,
+        )
+        self.entries = self._load()
+        for path in paths:
+            if self.clock() - started >= budget_s:
+                out.behind = True
+                break
+            self._one(path, state, out)
+        return out
+
+    def _one(self, path: Path, state: _Pass, out: ForwardResult) -> None:
+        key = str(path)
+        try:
+            handle = open(path, "rb")  # noqa: SIM115 - closed by the with below
+        except OSError:
+            out.unwritten.append(Unwritten(key, "transcript_unreadable"))
+            return
+        with handle:
+            info = os.fstat(handle.fileno())
+            entry = self.entries.get(key)
+            fresh = (
+                entry is None
+                or entry["inode"] != info.st_ino
+                or entry["offset"] > info.st_size
+                or _anchor(handle, entry["offset"]) != entry["anchor"]
+            )
+            start, pending = (0, []) if fresh else (entry["offset"], entry["pending"])
+            handle.seek(start)
+            data = handle.read(self.read_cap)
+            if b"\n" not in data:
+                # a record longer than the cap is read whole; shortcut: no upper bound, add one
+                # if a transcript with a multi-megabyte record ever shows up
+                while more := handle.read(self.read_cap):
+                    data += more
+                    if b"\n" in more:
+                        break
+            cut = data.rfind(b"\n") + 1  # a half-written last line waits for its LF
+            anchor = _anchor(handle, start + cut)
+            handle.seek(start + len(data))
+            if handle.read(1):
+                out.behind = True  # the read stopped before the end of the file
+        records = _json_records(data[:cut])
+        usable = [r for r in records if _usable(r)]
+        session = path.stem
+        source = _worktree_of({"project_key": path.parent.name}, state.registered)
+        dest = _destination(source, state.coordinator)
+
+        events: list[dict[str, Any]] = []
+        built: list[tuple[Any, dict, dict, dict]] = []
+        for ask in _all_asks(usable, session):
+            payload, view = _build(ask, usable, session)
+            ask_id = payload["ask_id"]
+            held = state.rows.get(ask_id)
+            code = held.code if held is not None else short_code(ask_id, state.taken)
+            asked = _asked(payload, code, source, state.run, state.stamp)
+            if held is None:
+                state.taken.add(code)
+                events.append(asked)
+            elif held.payload_hash != view["payload_hash"]:
+                refused = {**asked, "v": RECORD_VERSION, "by": BY}
+                conflict = _flag(
+                    "payload_conflict",
+                    ask_id,
+                    asked["payload_hash"],
+                    state.stamp,
+                    refused,
+                )
+                events.append(conflict)
+                continue  # a conflicting ask is not settled either: it stays as it was
+            built.append((ask, payload, view, asked))
+            if source is None:
+                ref = ask_id.split(":", 2)[-1]
+                events.append(_flag("unresolved_worktree", ask_id, ref, state.stamp))
+        views = [*pending, *(view for _, _, view, _ in built)]
+        settled, waiting = _settle(
+            usable, views, session=session, transcript=key, at=state.stamp
+        )
+        events += settled
+
+        if not self._write(dest, events, state, out):
+            out.behind = True  # the cursor stays: the next tick reads these bytes again
+            return
+        results = {
+            b.get("tool_use_id")
+            for r in usable
+            if r["type"] == "user"
+            for b in _blocks(r)
+            if b.get("type") == "tool_result"
+        }
+        out.asks += [
+            ForwardAsk(asked, _settled_by(ask, usable)) for ask, _, _, asked in built
+        ]
+        out.answers += [e for e in settled if e["event"] == "answered"]
+        out.flags += [e for e in events if e["event"] == "flagged"]
+        self.entries[key] = {
+            "inode": info.st_ino,
+            "offset": start + cut,
+            "anchor": anchor,
+            "pending": [
+                v
+                for v in views
+                if (
+                    v["kind"] == "selection"
+                    and _tool_use_id(v["ask_id"]) not in results
+                )
+                or (v["kind"] != "selection" and v["ask_id"] in waiting)
+            ],
+        }
+        if self.entries[key] != entry:
+            self._save(out)
+
+    def _write(
+        self,
+        dest: Path | Failure,
+        events: list[dict[str, Any]],
+        state: _Pass,
+        out: ForwardResult,
+    ) -> bool:
+        """Append the events the ledger lacks in one lock hold; True when the cursor may move."""
+        todo = [e for e in events if e["event_id"] not in state.seen]
+        if not todo:
+            return True
+        if isinstance(dest, Failure):
+            results = [_refused(dest.reason)] * len(todo)
+        elif dest in state.busy:
+            results = [_refused("lock_timeout")] * len(todo)
+        else:
+            results = _append_batch(dest, todo, self.lock_timeout)
+        hold = False
+        for event, result in zip(todo, results, strict=True):
+            if result.ok:
+                state.seen.add(event["event_id"])
+                continue
+            out.unwritten.append(Unwritten(event["ask_id"], result.reason or "refused"))
+            if result.reason == "lock_timeout":
+                out.lock_timeout = True
+                if isinstance(dest, Path):
+                    state.busy.add(dest)
+            final = result.reason in _FINAL_REFUSALS or (
+                result.reason == "oversized" and result.detail == "event"
+            )
+            hold = hold or not final
+        return not hold
diff --git a/tests/asks/test_decision_cursor.py b/tests/asks/test_decision_cursor.py
index ec1902cd1..b93b01751 100644
--- a/tests/asks/test_decision_cursor.py
+++ b/tests/asks/test_decision_cursor.py
@@ -1,4 +1,4 @@
-"""Recording observed asks in the decision ledger (issue 989, Task 9; Task 11 adds the cursor tests).
+"""Recording observed asks in the decision ledger (issue 989, Task 9) and the forward reader (Task 11).
 
 ``record_scan`` appends one ``asked`` event per own-project ask of a scan to the source of the ask's
 worktree. Every test writes under ``tmp_path``; the ``world`` fixture asserts it (M-7). Check A
@@ -8,7 +8,10 @@ Dispatch ask is the detector's own doing.
 
 from __future__ import annotations
 
+import hashlib
 import json
+import os
+import stat
 import subprocess
 import sys
 from dataclasses import dataclass
@@ -22,8 +25,11 @@ from superclaude.cli.asks import relay, store
 from superclaude.cli.asks.decision_fold import fold
 from superclaude.cli.asks.decision_ingest import (
     BY,
+    ForwardReader,
+    ForwardResult,
     SourceMap,
     Unwritten,
+    cursor_path,
     record_scan,
     source_map,
 )
@@ -37,8 +43,10 @@ from superclaude.cli.asks.decision_store import (
     read_source,
 )
 from superclaude.cli.engine.clock import iso_utc, parse_time
-from superclaude.cli.engine.state import locked
+from superclaude.cli.engine.state import engine_dir, locked, root_key
 from superclaude.cli.sweep.asks import detect_asks
+from superclaude.cli.sweep.report import sanitize
+from tests.asks import test_decision_matching as tm
 from tests.asks.test_decision_append import lines_of
 from tests.asks.test_decision_rollup import FakeGit, porcelain
 
@@ -560,3 +568,768 @@ def test_a_scan_with_no_own_asks_writes_and_reads_nothing(world):
     summary = record_scan(world.payload(), NOW, sources=world.sources)
     assert summary == di.IngestSummary()
     assert not (world.w1 / ".dev").exists()
+
+
+# =====================================================================================
+# Task 11: the forward transcript reader and its cursor (requirements 6.11, check J)
+#
+# Every transcript and cursor file is written under ``tmp_path``. The records come from the
+# builders of ``test_decision_matching`` (``says``, ``uses``, ``person``, ``returns``). A test
+# that builds a SUCCESSFUL tool result through ``returns`` builds a stand-in for a result shape
+# nobody has captured (requirements open item O-2) and carries ``@pytest.mark.stand_in``; the
+# tests with no mark build no result, or only an error result.
+# =====================================================================================
+
+SEL_ID = f"ask1:{SESSION}:tu:toolu_sel"
+MARK_A = f"ask1:{SESSION}:rec:aaaa1111#0"
+MARK_B = f"ask1:{SESSION}:rec:bbbb2222#0"
+PICK_MASTER = tm.pairs((tm.Q_BRANCH, "master"))
+
+
+def tape_path(world: World, tmp_path: Path, folder: Path | None = None) -> Path:
+    """The transcript of ``SESSION`` in the project folder of ``folder`` (default: w1)."""
+    base = tmp_path.resolve() / "projects" / world.key(folder or world.w1)
+    base.mkdir(parents=True, exist_ok=True)
+    assert tmp_path.resolve() in base.parents  # every writable root is temporary
+    return base / f"{SESSION}.jsonl"
+
+
+def put(path: Path, *records: dict, partial: str = "") -> int:
+    """Append whole records (and an unfinished last line) to the transcript; returns its size."""
+    with open(path, "ab") as handle:
+        for item in records:
+            handle.write(json.dumps(item).encode() + b"\n")
+        handle.write(partial.encode())
+    return path.stat().st_size
+
+
+def pick(minute: int = 1, uuid: str = "s1") -> dict:
+    """The tool use of a selection ask with the branch question."""
+    return tm.uses(
+        uuid,
+        "toolu_sel",
+        "AskUserQuestion",
+        {"questions": [{"question": tm.Q_BRANCH, "options": tm.BRANCHES}]},
+        minute,
+    )
+
+
+def reader(world: World, tmp_path: Path, **kw) -> ForwardReader:
+    """A new reader (so nothing is kept in memory between two reads) over the shared cursor file."""
+    cursor = cursor_path(world.main, tmp_path / "state")
+    assert tmp_path.resolve() in cursor.resolve().parents
+    return ForwardReader(cursor, sources=world.sources, **kw)
+
+
+def tick(world: World, tmp_path: Path, tape: Path | list[Path], **kw) -> ForwardResult:
+    paths = tape if isinstance(tape, list) else [tape]
+    return reader(world, tmp_path, **kw).read(paths, budget_s=60.0, now=NOW)
+
+
+def cursor_entry(world: World, tmp_path: Path, tape: Path) -> dict:
+    data = json.loads(cursor_path(world.main, tmp_path / "state").read_text())
+    return data["transcripts"][str(tape)]
+
+
+def events_named(path: Path, name: str) -> list[dict]:
+    return [e for e in lines_of(path) if e["event"] == name]
+
+
+def outstanding_ids(world: World) -> list[str]:
+    folded = fold([("issue-989", read_source(world.w1_file))])
+    return [r.ask_id for r in folded.outstanding]
+
+
+def snapshot(world: World) -> bytes:
+    return world.w1_file.read_bytes()
+
+
+def assert_no_duplicate_lines(path: Path) -> None:
+    ids = [e["event_id"] for e in lines_of(path)]
+    assert len(ids) == len(set(ids))
+
+
+def padding(count: int) -> list[dict]:
+    """Assistant records with no ask in them."""
+    return [
+        {
+            "type": "assistant",
+            "uuid": f"pad{n:04d}",
+            "timestamp": "2026-12-18T09:00:00Z",
+            "message": {
+                "content": [
+                    {"type": "text", "text": f"working on step {n} " + "x" * 40}
+                ]
+            },
+        }
+        for n in range(count)
+    ]
+
+
+# ------------------------------------------------------------- the cursor file
+
+
+def test_the_cursor_lives_in_the_asks_folder_of_the_engine_state_of_the_root(
+    world, tmp_path
+):
+    path = cursor_path(world.main, tmp_path / "state")
+    assert path == (
+        engine_dir(root_key(world.main), tmp_path / "state")
+        / "asks"
+        / "decision-cursor.json"
+    )
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
+
+    tick(world, tmp_path, tape)
+
+    assert path.is_file()
+    assert stat.S_IMODE(path.stat().st_mode) == 0o600
+    assert stat.S_IMODE(path.parent.stat().st_mode) == 0o700
+    assert not list(
+        path.parent.glob("*.tmp.*")
+    )  # write_atomic leaves no temporary file
+    entry = cursor_entry(world, tmp_path, tape)
+    assert entry["inode"] == tape.stat().st_ino
+    assert entry["offset"] == tape.stat().st_size  # the byte after the last complete LF
+    tail = tape.read_bytes()[-di.ANCHOR_BYTES :]
+    assert entry["anchor"] == hashlib.sha256(tail).hexdigest()
+
+
+def test_the_read_cap_is_the_four_mebibytes_the_sweep_reads_whole():
+    assert di.READ_CAP == 4 * 1024 * 1024 == di.TRANSCRIPT_TAIL  # sweep/probes.py:121
+
+
+# ------------------------------------------------------------------ check J
+
+
+@pytest.mark.stand_in
+def test_check_j_a_selection_ask_and_its_valid_result_between_two_ticks_give_asked_and_answered(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(tape, pick(minute=1), tm.returns("u1", "toolu_sel", PICK_MASTER, 2))
+
+    out = tick(world, tmp_path, tape)
+
+    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked", "answered"]
+    [asked] = asked_events(world.w1_file)
+    [answered] = events_named(world.w1_file, "answered")
+    assert (asked["ask_id"], asked["kind"], asked["worktree"]) == (
+        SEL_ID,
+        "selection",
+        "issue-989",
+    )
+    assert asked["asked_at"] == "2026-12-18T08:01:00Z"  # the ask record's time
+    assert asked["at"] == answered["at"] == iso_utc(NOW)  # written at the tick
+    assert answered["answer"] == "master"  # only the label
+    assert (answered["channel"], answered["match"], answered["by"]) == (
+        "selection",
+        "tool_result",
+        BY,
+    )
+    assert answered["evidence_at"] == "2026-12-18T08:02:00Z"  # the result record's time
+    assert answered["evidence"]["tool_use_id"] == "toolu_sel"
+    assert answered["payload_hash"] == asked["payload_hash"]
+    assert [(a.asked["ask_id"], a.settled_by) for a in out.asks] == [(SEL_ID, "u1")]
+    assert [e["event_id"] for e in out.answers] == [answered["event_id"]]
+    assert out.behind is False and out.unwritten == []
+    assert outstanding_ids(world) == []  # only the owner's choice closed it
+
+
+@pytest.mark.stand_in
+def test_check_j_a_selection_ask_in_one_tick_and_its_result_in_the_next(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(tape, pick(minute=1))
+    first = tick(world, tmp_path, tape)
+    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked"]
+    assert [a.settled_by for a in first.asks] == [None]  # open
+    assert outstanding_ids(world) == [SEL_ID]
+
+    put(tape, tm.returns("u1", "toolu_sel", PICK_MASTER, 2))
+    second = tick(world, tmp_path, tape)  # a new reader: the cursor file is all it has
+
+    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked", "answered"]
+    [answered] = events_named(world.w1_file, "answered")
+    assert answered["evidence_at"] == "2026-12-18T08:02:00Z"
+    assert second.asks == [] and len(second.answers) == 1  # the ask was not found again
+    assert outstanding_ids(world) == []
+
+
+def test_check_j_a_marker_ask_and_a_reply_between_ticks_give_asked_and_a_flagged_candidate(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(
+        tape,
+        tm.says("aaaa1111", "Approve the plan?", 1),
+        tm.person("r1", "yes, approve it", 2),
+    )
+
+    out = tick(world, tmp_path, tape)
+
+    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked", "flagged"]
+    [flag] = flags_of(world.w1_file, "unverified_source")
+    assert (flag["ask_id"], flag["candidates"], flag["words"]) == (
+        MARK_A,
+        [MARK_A],
+        "yes, approve it",
+    )
+    assert not events_named(
+        world.w1_file, "answered"
+    )  # a worker-session reply never closes
+    assert outstanding_ids(world) == [MARK_A]
+    [found] = out.asks
+    assert (found.asked["ask_id"], found.settled_by) == (MARK_A, "r1")
+    assert [f["reason"] for f in out.flags] == ["unverified_source"]
+
+
+def test_a_reply_in_a_later_read_still_finds_the_marker_ask_of_an_earlier_one(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
+    tick(world, tmp_path, tape)
+    assert flags_of(world.w1_file, "unverified_source") == []
+
+    put(tape, tm.person("r1", "yes", 2))
+    tick(world, tmp_path, tape)
+
+    [flag] = flags_of(world.w1_file, "unverified_source")
+    assert (flag["ask_id"], flag["candidates"]) == (MARK_A, [MARK_A])
+    assert len(asked_events(world.w1_file)) == 1
+
+    put(
+        tape, tm.person("r2", "and again", 3)
+    )  # a second reply: the ask is behind the first
+    tick(world, tmp_path, tape)
+    assert len(flags_of(world.w1_file, "unverified_source")) == 1
+
+
+@pytest.mark.stand_in
+def test_check_j_an_ask_and_its_result_split_across_two_reads_still_bind(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    size = put(tape, pick(minute=1), tm.returns("u1", "toolu_sel", PICK_MASTER, 2))
+    first_line = tape.read_bytes().index(b"\n") + 1
+    assert first_line < size
+
+    one = reader(world, tmp_path, read_cap=first_line + 1).read(
+        [tape], budget_s=60.0, now=NOW
+    )  # the cap ends inside the second line
+    assert one.behind is True  # the result is still unread
+    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked"]
+    assert cursor_entry(world, tmp_path, tape)["offset"] == first_line
+    pending = cursor_entry(world, tmp_path, tape)["pending"]
+    assert [v["ask_id"] for v in pending] == [SEL_ID]
+
+    two = reader(world, tmp_path, read_cap=first_line + 1).read(
+        [tape], budget_s=60.0, now=NOW
+    )  # a new object: only the cursor file carries the question over
+
+    assert two.behind is False
+    assert [e["event"] for e in lines_of(world.w1_file)] == ["asked", "answered"]
+    assert events_named(world.w1_file, "answered")[0]["answer"] == "master"
+    assert cursor_entry(world, tmp_path, tape)["pending"] == []
+
+
+def test_check_j_an_unresolved_ask_before_the_old_tail_is_found(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    records = [
+        tm.says("aaaa1111", "Approve the plan?", 1),
+        tm.person("r1", "yes", 2),
+        tm.says("bbbb2222", "Skip the flaky test?", 3),  # never answered
+        *padding(40),
+    ]
+    put(tape, *records)
+    assert tape.stat().st_size > 4000
+
+    # What the relay detector finds in a tail that starts after the old asks: nothing.
+    assert detect_asks(records[-10:], SESSION, parse_time) == ()
+
+    asks: list[str] = []
+    settled: dict[str, str | None] = {}
+    for _ in range(40):  # a small cap: many reads, a new reader each time
+        out = tick(world, tmp_path, tape, read_cap=700)
+        for found in out.asks:
+            asks.append(found.asked["ask_id"])
+            settled[found.asked["ask_id"]] = found.settled_by
+        if not out.behind:
+            break
+    else:
+        pytest.fail("the reader never caught up")
+
+    assert asks == [MARK_A, MARK_B]
+    assert settled == {
+        MARK_A: "r1",
+        MARK_B: None,
+    }  # settled and open asks are both reported
+    assert [e["ask_id"] for e in asked_events(world.w1_file)] == [MARK_A, MARK_B]
+    assert sorted(outstanding_ids(world)) == [
+        MARK_A,
+        MARK_B,
+    ]  # the owner answered neither
+
+
+def test_a_settled_ask_is_reported_by_the_reader_though_the_detector_drops_it():
+    records = [tm.says("aaaa1111", "Approve the plan?", 1), tm.person("r1", "yes", 2)]
+    assert detect_asks(records, SESSION, parse_time) == ()  # settled: not an open ask
+    assert [a.ask_id for a in di._all_asks(records, SESSION)] == [MARK_A]
+
+
+def test_check_j_a_half_written_last_line_waits_for_its_lf(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    whole = json.dumps(tm.says("aaaa1111", "Approve the plan?", 1))
+    second = json.dumps(tm.says("bbbb2222", "Skip the flaky test?", 3))
+    size = put(tape, tm.says("aaaa1111", "Approve the plan?", 1), partial=second[:25])
+    assert size == len(whole) + 1 + 25
+
+    out = tick(world, tmp_path, tape)
+
+    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]
+    assert out.behind is False  # a partial line is not backlog
+    assert cursor_entry(world, tmp_path, tape)["offset"] == len(whole) + 1
+
+    with open(tape, "ab") as handle:
+        handle.write(second[25:].encode() + b"\n")
+    again = tick(world, tmp_path, tape)
+
+    assert [a.asked["ask_id"] for a in again.asks] == [MARK_B]
+    assert [e["ask_id"] for e in asked_events(world.w1_file)] == [MARK_A, MARK_B]
+
+
+def test_check_j_a_read_cut_by_the_cap_labels_the_view_cursor_behind(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    put(
+        tape,
+        *(tm.says(f"m{n:03d}aaaa", f"Question number {n}?", n) for n in range(6)),
+    )
+    line = tape.read_bytes().index(b"\n") + 1
+
+    first = tick(world, tmp_path, tape, read_cap=2 * line + 5)
+
+    assert first.behind is True  # unread backlog: the label of the view
+    assert len(first.asks) == 2
+    assert cursor_entry(world, tmp_path, tape)["offset"] == 2 * line
+    seen = len(first.asks)
+    for _ in range(5):
+        step = tick(world, tmp_path, tape, read_cap=2 * line + 5)
+        seen += len(step.asks)
+        if not step.behind:
+            break
+    assert (seen, step.behind) == (6, False)  # caught up: no label
+    assert len(asked_events(world.w1_file)) == 6
+
+
+def test_a_record_longer_than_the_cap_is_still_read_whole(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("aaaa1111", "A long question " + "x" * 3000 + "?", 1))
+    out = tick(world, tmp_path, tape, read_cap=100)
+    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]
+    assert len(asked_events(world.w1_file)) == 1
+
+
+# --------------------------------------------- the same bytes read again add nothing
+
+
+def test_check_j_truncating_and_rewriting_the_file_adds_no_duplicate_line(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    first = [
+        tm.says("aaaa1111", "Approve the plan?", 1),
+        tm.person("r1", "yes", 2),
+        tm.says("bbbb2222", "Skip the flaky test?", 3),
+    ]
+    put(tape, *first)
+    tick(world, tmp_path, tape)
+    before, inode = snapshot(world), tape.stat().st_ino
+
+    # the same records written again after a cut to nothing (same inode, same size)
+    tape.write_bytes(b"")
+    put(tape, *first)
+    assert tape.stat().st_ino == inode
+    tick(world, tmp_path, tape)
+    assert snapshot(world) == before
+
+    # a shorter file than the cursor offset: read again from byte 0
+    tape.write_bytes(b"")
+    put(tape, first[0])
+    tick(world, tmp_path, tape)
+    assert snapshot(world) == before
+
+    # a longer rewrite with other first bytes: the bytes before the old offset changed, so the
+    # reader starts again from byte 0 and adds only what the ledger lacks
+    tape.write_bytes(b"")
+    put(tape, tm.says("cccc3333", "Use A or B?", 1), *first)
+    tick(world, tmp_path, tape)
+    assert tape.stat().st_ino == inode
+    assert [e["ask_id"] for e in asked_events(world.w1_file)] == [
+        MARK_A,
+        MARK_B,
+        f"ask1:{SESSION}:rec:cccc3333#0",
+    ]
+    assert world.w1_file.read_bytes().startswith(before)  # nothing before was touched
+    assert_no_duplicate_lines(world.w1_file)
+
+
+def test_check_j_a_new_file_under_the_same_name_is_read_again_and_adds_nothing(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    records = [tm.says("aaaa1111", "Approve the plan?", 1)]
+    put(tape, *records)
+    tick(world, tmp_path, tape)
+    before, inode = snapshot(world), tape.stat().st_ino
+
+    other = tape.with_name("other.tmp")
+    put(other, *records)
+    os.replace(other, tape)  # the same records in a file with another inode
+    assert tape.stat().st_ino != inode
+    out = tick(world, tmp_path, tape)
+
+    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]  # it was read again ...
+    assert snapshot(world) == before  # ... and the ledger did not change
+    assert cursor_entry(world, tmp_path, tape)["inode"] == tape.stat().st_ino
+
+
+@pytest.mark.parametrize("damage", ["delete", "garbage", "wrong_version", "bad_entry"])
+def test_lost_or_damaged_cursor_state_rereads_from_byte_zero_and_adds_nothing(
+    world, tmp_path, damage
+):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("aaaa1111", "Approve the plan?", 1), tm.person("r1", "ok", 2))
+    tick(world, tmp_path, tape)
+    before = snapshot(world)
+    cursor = cursor_path(world.main, tmp_path / "state")
+    if damage == "delete":
+        cursor.unlink()
+    elif damage == "garbage":
+        cursor.write_text("{not json")
+    elif damage == "wrong_version":
+        cursor.write_text(json.dumps({"version": 99, "transcripts": {}}))
+    else:
+        cursor.write_text(
+            json.dumps({"version": 1, "transcripts": {str(tape): {"inode": "x"}}})
+        )
+
+    out = tick(world, tmp_path, tape)
+
+    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]  # read from byte 0
+    assert snapshot(world) == before
+    assert cursor_entry(world, tmp_path, tape)["offset"] == tape.stat().st_size
+
+
+def test_check_j_a_crash_before_the_cursor_save_adds_no_duplicate(
+    world, tmp_path, monkeypatch
+):
+    tape = tape_path(world, tmp_path)
+    put(
+        tape,
+        tm.says("aaaa1111", "Approve the plan?", 1),
+        tm.person("r1", "yes", 2),
+        pick(minute=3),
+    )
+    cursor = cursor_path(world.main, tmp_path / "state")
+
+    def crash(*args, **kwargs):
+        raise RuntimeError("the process died before the cursor was saved")
+
+    monkeypatch.setattr(di, "write_atomic", crash)
+    with pytest.raises(RuntimeError, match="died"):
+        tick(world, tmp_path, tape)
+    monkeypatch.undo()
+
+    assert not cursor.exists()  # the events are durable, the cursor is not
+    durable = snapshot(world)
+    assert [e["event"] for e in lines_of(world.w1_file)] == [
+        "asked",
+        "asked",
+        "flagged",
+    ]
+
+    out = tick(world, tmp_path, tape)  # a new process, same files
+
+    assert snapshot(world) == durable  # not one byte added
+    assert len(out.asks) == 2  # the reread still reports the asks to the caller
+    assert cursor.exists()
+    assert_no_duplicate_lines(world.w1_file)
+
+
+def test_a_cursor_that_cannot_be_written_is_reported_and_adds_nothing_twice(
+    world, tmp_path, monkeypatch
+):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
+
+    def full(*args, **kwargs):
+        raise OSError(28, "no space left on device")
+
+    monkeypatch.setattr(di, "write_atomic", full)
+    out = tick(world, tmp_path, tape)
+    assert [u.reason for u in out.unwritten] == ["cursor_not_saved"]
+    durable = snapshot(world)
+    monkeypatch.undo()
+
+    tick(world, tmp_path, tape)
+    assert snapshot(world) == durable
+
+
+# -------------------------------------------------- failures keep the cursor where it was
+
+
+def test_a_lock_timeout_leaves_the_cursor_and_the_next_tick_writes_the_lines(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
+    world.w1_file.parent.mkdir(parents=True)
+
+    with locked(world.w1_file, lock_name=LOCK_NAME):
+        out = tick(world, tmp_path, tape, lock_timeout=0.2)
+
+    assert out.lock_timeout is True and out.behind is True
+    assert [(u.ask_id, u.reason) for u in out.unwritten] == [(MARK_A, "lock_timeout")]
+    assert out.asks == [] and not world.w1_file.exists()
+    assert not cursor_path(world.main, tmp_path / "state").exists()
+
+    retry = tick(world, tmp_path, tape)
+    assert [a.asked["ask_id"] for a in retry.asks] == [MARK_A]
+    assert len(asked_events(world.w1_file)) == 1
+
+
+def test_git_that_cannot_list_the_worktrees_reads_nothing_and_says_so(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
+    sources = SourceMap(Failure("worktree_list_failed"), Failure("x"))
+    cursor = cursor_path(world.main, tmp_path / "state")
+
+    out = ForwardReader(cursor, sources=sources).read([tape], budget_s=60.0, now=NOW)
+
+    assert out.behind is True
+    assert [(u.ask_id, u.reason) for u in out.unwritten] == [
+        (str(tape), "worktree_list_failed")
+    ]
+    assert not (world.w1 / ".dev").exists() and not cursor.exists()
+
+
+def test_an_unreadable_transcript_is_named_and_the_others_are_read(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
+    gone = tmp_path / "projects" / "gone.jsonl"
+
+    out = tick(world, tmp_path, [gone, tape])
+
+    assert [(u.ask_id, u.reason) for u in out.unwritten] == [
+        (str(gone), "transcript_unreadable")
+    ]
+    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]
+
+
+# ------------------------------------------------------------------- the time budget
+
+
+def test_with_an_exhausted_budget_the_reader_reads_nothing_and_is_behind(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
+
+    out = reader(world, tmp_path).read([tape], budget_s=0.0, now=NOW)
+
+    assert out.behind is True and out.asks == [] and out.answers == []
+    assert not world.w1_file.exists()
+    assert not cursor_path(world.main, tmp_path / "state").exists()
+
+
+def test_the_budget_is_checked_before_each_transcript_and_the_finished_part_is_returned(
+    world, tmp_path
+):
+    one = tape_path(world, tmp_path)
+    put(one, tm.says("aaaa1111", "Approve the plan?", 1))
+    two = one.with_name("7a7a7a7a.jsonl")
+    put(two, tm.says("bbbb2222", "Skip the flaky test?", 1))
+    times = iter(
+        [0.0, 0.0, 99.0]
+    )  # start, before the first transcript, before the second
+
+    out = reader(world, tmp_path, clock=lambda: next(times)).read(
+        [one, two], budget_s=1.0, now=NOW
+    )
+
+    assert [a.asked["ask_id"] for a in out.asks] == [MARK_A]
+    assert out.behind is True  # the second transcript was not reached
+    saved = json.loads(cursor_path(world.main, tmp_path / "state").read_text())
+    assert set(saved["transcripts"]) == {str(one)}
+
+    done = tick(world, tmp_path, [one, two])  # the next tick has time for both
+    assert done.behind is False
+    assert [a.asked["ask_id"] for a in done.asks] == ["ask1:7a7a7a7a:rec:bbbb2222#0"]
+
+
+# --------------------------------------------------------- selection results that close nothing
+
+
+def test_an_error_result_for_a_selection_ask_flags_it_and_leaves_it_open(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(
+        tape,
+        pick(minute=1),
+        tm.returns("u1", "toolu_sel", "rejected", 2, is_error=True),
+    )
+
+    out = tick(world, tmp_path, tape)
+
+    [flag] = flags_of(world.w1_file, "selection_not_answered")
+    assert (flag["ask_id"], flag["words"]) == (SEL_ID, "rejected")
+    assert not events_named(world.w1_file, "answered") and out.answers == []
+    assert outstanding_ids(world) == [SEL_ID]
+
+
+@pytest.mark.stand_in
+def test_a_successful_result_naming_no_listed_label_flags_it_and_leaves_it_open(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(
+        tape,
+        pick(minute=1),
+        tm.returns("u1", "toolu_sel", tm.pairs((tm.Q_BRANCH, "elsewhere")), 2),
+    )
+    tick(world, tmp_path, tape)
+    assert [f["reason"] for f in events_named(world.w1_file, "flagged")] == [
+        "selection_not_answered"
+    ]
+    assert outstanding_ids(world) == [SEL_ID]
+
+
+@pytest.mark.stand_in
+def test_a_dispatch_result_is_reported_as_settled_but_never_answers(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    put(
+        tape,
+        tm.uses(
+            "d1",
+            "toolu_dsp",
+            "Bash",
+            {"command": "orca orchestration ask --question 'Use A or B?'"},
+            1,
+        ),
+        tm.returns("u1", "toolu_dsp", "A", 2),
+    )
+
+    out = tick(world, tmp_path, tape)
+
+    [found] = out.asks
+    dispatch_id = f"ask1:{SESSION}:tu:toolu_dsp"
+    assert (found.asked["kind"], found.settled_by) == ("dispatch", "u1")
+    assert found.asked["ask_id"] == dispatch_id  # keeps its tu: identity
+    assert not events_named(world.w1_file, "answered")
+    assert outstanding_ids(world) == [dispatch_id]
+
+
+# ------------------------------------------------ where asks go, and the relay's own scan
+
+
+def test_a_transcript_of_an_unregistered_folder_goes_to_the_coordinator_with_a_flag(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path, world.stray)
+    put(tape, tm.says("aaaa1111", "Approve the plan?", 1))
+
+    out = tick(world, tmp_path, tape)
+
+    [event] = asked_events(world.coordinator_file)
+    assert (event["ask_id"], event["worktree"]) == (MARK_A, None)
+    [flag] = flags_of(world.coordinator_file, "unresolved_worktree")
+    assert flag["ask_id"] == MARK_A
+    assert not world.w1_file.exists()
+    assert [f["reason"] for f in out.flags] == ["unresolved_worktree"]
+
+    written = world.coordinator_file.read_bytes()
+    cursor_path(world.main, tmp_path / "state").unlink()  # read it all again
+    tick(world, tmp_path, tape)
+    assert world.coordinator_file.read_bytes() == written
+
+
+def sweep_like_payload(world: World) -> dict:
+    """The asks of the check A transcript as the sweep writes them (``sweep/report.py:1037-1062``)."""
+    found = detect_asks(transcript(), SESSION, parse_time)
+    return world.payload(
+        *(
+            {
+                "ask_id": sanitize(a.ask_id),
+                "kind": a.kind,
+                "row_id": "orca:disp_1"
+                if a.kind == "dispatch"
+                else f"transcript:{SESSION}",
+                "question": sanitize(a.question),
+                "options": [
+                    {"label": sanitize(lb), "description": sanitize(d)}
+                    for lb, d in a.options
+                ],
+                "record_time": iso_utc(a.record_ts),
+                "project_key": world.key(world.w1),
+            }
+            for a in found
+        )
+    )
+
+
+def test_an_ask_that_record_scan_wrote_is_found_again_without_a_line_or_a_conflict(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(tape, *transcript())
+    record_scan(sweep_like_payload(world), NOW, sources=world.sources)
+    written = snapshot(world)
+    assert len(asked_events(world.w1_file)) == 3
+
+    out = tick(world, tmp_path, tape)
+
+    assert len(out.asks) == 3 and out.unwritten == []
+    assert snapshot(world) == written  # same ids, same payload hashes: zero lines
+    assert not flags_of(world.w1_file, "payload_conflict")
+    [dispatch] = [a for a in asked_events(world.w1_file) if a["kind"] == "dispatch"]
+    assert dispatch["dispatch"] == "disp_1"  # the first writer's fields are kept
+
+
+def test_an_ask_the_reader_wrote_first_is_not_written_again_by_record_scan(
+    world, tmp_path
+):
+    tape = tape_path(world, tmp_path)
+    put(tape, *transcript())
+    tick(world, tmp_path, tape)
+    written = snapshot(world)
+    codes = {e["ask_id"]: e["code"] for e in asked_events(world.w1_file)}
+
+    summary = record_scan(sweep_like_payload(world), LATER, sources=world.sources)
+
+    assert (summary.asked, summary.flagged, summary.unchanged) == (0, 0, 3)
+    assert snapshot(world) == written
+    assert codes == {e["ask_id"]: e["code"] for e in asked_events(world.w1_file)}
+    assert sorted(a["kind"] for a in asked_events(world.w1_file)) == [
+        "dispatch",
+        "marker",
+        "selection",
+    ]
+
+
+def test_a_second_pass_over_the_check_a_transcript_writes_nothing(world, tmp_path):
+    tape = tape_path(world, tmp_path)
+    put(tape, *transcript())
+    first = tick(world, tmp_path, tape)
+    written = snapshot(world)
+    kinds = sorted(a.asked["kind"] for a in first.asks)
+    assert kinds == [
+        "dispatch",
+        "marker",
+        "selection",
+    ]  # the marker copy is no fourth ask
+    again = tick(world, tmp_path, tape)
+    assert again.asks == [] and snapshot(world) == written
diff --git a/tests/engine/test_import_boundaries.py b/tests/engine/test_import_boundaries.py
index fda394cbb..e79a6504a 100644
--- a/tests/engine/test_import_boundaries.py
+++ b/tests/engine/test_import_boundaries.py
@@ -38,6 +38,7 @@ ASKS_MAY_IMPORT = {
     "superclaude.cli.sweep.contract",
     "superclaude.cli.sweep.ledger",
     "superclaude.cli.sweep.probes",
+    "superclaude.cli.sweep.report",  # asks/decision_ingest.py: ``sanitize``, so a transcript ask hashes like the sweep's row (issue 989)
     "superclaude.cli.sweep.scope",  # asks/relay.py own_project_keys: the sweep's worktree folder (issue 1399)
 }
 
@@ -197,7 +198,8 @@ def test_the_ask_package_imports_from_outside_itself_only_what_is_listed():
 
 
 def test_the_list_check_fails_on_a_new_import():
-    tree = ast.parse("from superclaude.cli.sweep.report import render\n")
+    # ``sweep.report`` is listed since issue 989 (``sanitize``); ``sweep.classify`` is not
+    tree = ast.parse("from superclaude.cli.sweep.classify import classify\n")
     names = imported_modules(tree, top_level_only=False)
     assert not names <= ASKS_MAY_IMPORT
 


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- settle_records (decision_ingest.py:535, now a thin wrapper over _settle at :569): called by tests/asks/test_decision_matching.py:693 and tests/asks/test_decision_authority.py:633. ForwardReader (decision_ingest.py:902) has no production caller yet; Task 12 hooks it into the module.
- tests/engine/test_import_boundaries.py: the allowed-imports list gained superclaude.cli.sweep.report (line 41). The test at about lines 101-112 used sweep.report as its forbidden example; check that it still tests a real forbidden import and that nothing else in that file or in tests/sweep/test_classify.py:2406 now contradicts it.
- Task evidence: the implementer's log is .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t11-test.log (48 passed in tests/asks/test_decision_cursor.py; 1162 passed in tests/asks plus tests/engine).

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
