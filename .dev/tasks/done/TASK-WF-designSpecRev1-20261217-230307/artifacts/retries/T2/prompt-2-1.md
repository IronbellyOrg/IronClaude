b8d650633ef128aeba3c4dd4b0e74e8ef76e284b
Review one task for spec compliance.

Task brief: ## Task 2: Implement the locked, idempotent append transaction

Depends on: Task 1

Create `src/superclaude/cli/asks/decision_store.py` with `append(source: Path, event: dict, *, by: str) -> AppendResult` following requirements section 6.3, 6.4, 6.6 and 6.9. Take `decisions.lock` beside the source with `locked(path, lock_name="decisions.lock")` from `src/superclaude/cli/engine/state.py:33` (ten-second wait, `LockTimeout`); under the lock scan for the `event_id` (same id and body returns `duplicate` with zero lines written; same id and different body returns `refused("event_conflict")`, or `payload_conflict` for a changed `asked` payload), refuse a source that holds a line with `v` above 1, write LF first when the file does not end with LF and then a `flagged torn_tail` line whose `offset` names the fragment, write one UTF-8 line plus LF handling short writes, flush and fsync, and fsync the directory on first creation. Create files with mode 0600 and folders with 0700 using `private_umask` (`engine/state.py:109`), entered before `locked(...)` is called because `locked` creates the lock folder with `mkdir(parents=True)` under the process umask (`engine/state.py:45-46`; N-6), refuse symlinks, refuse a source on a network filesystem (read the type from `/proc/self/mountinfo`; unreadable counts as local, and say so in a code comment), and refuse an event over `MAX_EVENT_BYTES` or a source over `MAX_SOURCE_BYTES` before writing. Never rewrite an existing byte. Create `tests/asks/test_decision_append.py` and `tests/asks/test_decision_limits.py`.

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_append.py tests/asks/test_decision_limits.py -v` passes: two processes appending at once lose no line, a duplicate write adds zero lines, a monkeypatched short write is completed, a lock held past ten seconds returns `lock_timeout` without acknowledgement, an fsync failure is not acknowledged, and a final fragment without LF is followed by LF, a `flagged torn_tail` line naming the fragment's original byte offset and then the event (a one-line file's fragment counts as a tail only when it is also the final fragment; review M-4), while a malformed LF-terminated first or interior line gets no flag: it stays an unacknowledged reader problem, `asks outstanding` fails with exit 3 `damaged_source` until operator repair, and appends that do not depend on the fold still work.
- Limits are exact for Unicode input (cap minus one, cap, cap plus one for the event and the source); a refused event leaves the file byte-identical; files are 0600, new folders 0700, and a symlink source is refused.
- A repeated observation of the same ask writes no second line and never produces a second relay-relevant `asked` event; an event is never truncated (oversized input is refused with `oversized`).
- A source in an absent folder, created under a caller umask of 0022, gets a folder of mode 0700 (the private umask is entered before the lock is taken).

AC ids (source order): T2.AC1; T2.AC2; T2.AC3; T2.AC4
T2.AC1 = `uv run pytest tests/asks/test_decision_append.py tests/asks/test_decision_limits.py -v` passes: two processes appending at once lose no line, a duplicate write adds zero lines, a monkeypatched short write is completed, a lock held past ten seconds returns `lock_timeout` without acknowledgement, an fsync failure is not acknowledged, and a final fragment without LF is followed by LF, a `flagged torn_tail` line naming the fragment's original byte offset and then the event (a one-line file's fragment counts as a tail only when it is also the final fragment; review M-4), while a malformed LF-terminated first or interior line gets no flag: it stays an unacknowledged reader problem, `asks outstanding` fails with exit 3 `damaged_source` until operator repair, and appends that do not depend on the fold still work.
T2.AC2 = Limits are exact for Unicode input (cap minus one, cap, cap plus one for the event and the source); a refused event leaves the file byte-identical; files are 0600, new folders 0700, and a symlink source is refused.
T2.AC3 = A repeated observation of the same ask writes no second line and never produces a second relay-relevant `asked` event; an event is never truncated (oversized input is refused with `oversized`).
T2.AC4 = A source in an absent folder, created under a caller umask of 0022, gets a folder of mode 0700 (the private umask is entered before the lock is taken).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: b8d650633ef128aeba3c4dd4b0e74e8ef76e284b
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_store.py b/src/superclaude/cli/asks/decision_store.py
new file mode 100644
index 000000000..4f16b0310
--- /dev/null
+++ b/src/superclaude/cli/asks/decision_store.py
@@ -0,0 +1,327 @@
+"""The one locked writer of the outstanding-decision ledger (issue 989, requirements 6.3 to 6.6, 6.9).
+
+``append`` is the only function here that opens a source for writing. Under the source's
+``decisions.lock`` it looks for the ``event_id``, refuses a source written by a newer format,
+repairs a torn tail, writes one UTF-8 line, and fsyncs before it reports success. It never
+rewrites a byte: a source only grows. Later tasks add the reader, the source lookups and the
+mirror copies to this module.
+"""
+
+from __future__ import annotations
+
+import errno
+import hashlib
+import json
+import os
+import re
+from dataclasses import dataclass
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.engine.clock import iso_utc, utc_now
+from superclaude.cli.engine.state import (
+    LOCK_TIMEOUT_SECONDS,
+    LockTimeout,
+    locked,
+    private_umask,
+)
+
+from .decision_record import (
+    MAX_SOURCE_BYTES,
+    RECORD_VERSION,
+    Problem,
+    build_event_id,
+    evidence_ref,
+    validate_line,
+)
+
+LOCK_NAME = "decisions.lock"
+_ENVELOPE = ("v", "event", "event_id", "ask_id", "at", "by")
+
+_MOUNTINFO = "/proc/self/mountinfo"
+_NETWORK_FS = frozenset({"nfs", "nfs4", "cifs", "smb3", "sshfs", "fuse.sshfs", "9p"})
+_OCTAL_ESCAPE = re.compile(r"\\([0-7]{3})")
+
+# Named so a test can make one short or failing without touching the process-wide ``os``.
+_write = os.write
+_fsync = os.fsync
+
+
+@dataclass(frozen=True)
+class AppendResult:
+    """``appended``, ``duplicate`` (zero lines written) or ``refused`` (with a ``reason``).
+
+    Refusal reasons: ``oversized`` (``detail`` is ``event`` or ``source``), ``invalid_event``,
+    ``event_conflict``, ``payload_conflict``, ``newer_version``, ``symlink``, ``not_local_disk``,
+    and the retryable ``lock_timeout`` and ``io_error``. ``event`` is the stored event (for a
+    duplicate, the original) and ``offset`` its byte offset.
+    """
+
+    status: str
+    reason: str | None = None
+    detail: str | None = None
+    event: dict | None = None
+    offset: int | None = None
+
+    @property
+    def ok(self) -> bool:
+        return self.status in ("appended", "duplicate")
+
+    @property
+    def retryable(self) -> bool:
+        return self.reason in ("lock_timeout", "io_error")
+
+
+def _refused(reason: str, detail: str | None = None) -> AppendResult:
+    return AppendResult("refused", reason, detail)
+
+
+def _on_network_fs(path: Path) -> bool:
+    """True when the longest mount point above ``path`` is a network filesystem."""
+    try:
+        with open(_MOUNTINFO, encoding="utf-8", errors="replace") as handle:
+            text = handle.read()
+    except OSError:
+        return False  # an unreadable mountinfo counts as local disk: a host without /proc still writes
+    target = os.path.realpath(path)
+    best, kind = -1, None
+    for line in text.splitlines():
+        parts = line.split()
+        if len(parts) < 7 or "-" not in parts[5:]:
+            continue
+        sep = parts.index("-", 5)
+        if sep + 1 >= len(parts):
+            continue
+        mount = _OCTAL_ESCAPE.sub(lambda m: chr(int(m[1], 8)), parts[4])
+        inside = mount == "/" or target == mount or target.startswith(mount + "/")
+        if (
+            inside and len(mount) >= best
+        ):  # a later line wins a tie: it is mounted on top
+            best, kind = len(mount), parts[sep + 1]
+    return kind in _NETWORK_FS
+
+
+def _serialize(event: dict, by: str) -> bytes | AppendResult:
+    """The line of ``event`` (envelope keys first, no LF), or the refusal that stops it."""
+    body = dict(event)
+    body.setdefault("v", RECORD_VERSION)
+    body.setdefault("at", iso_utc(utc_now()))
+    body["by"] = by
+    head = {key: body.pop(key) for key in _ENVELOPE if key in body}
+    try:
+        line = json.dumps(
+            {**head, **body}, ensure_ascii=False, separators=(",", ":")
+        ).encode("utf-8")
+    except (TypeError, ValueError) as exc:
+        return _refused("invalid_event", f"not serializable: {exc}")
+    checked = validate_line(line)
+    if isinstance(checked, Problem):
+        if checked.reason == "oversized":
+            return _refused("oversized", "event")
+        return _refused("invalid_event", checked.reason)
+    return line
+
+
+def _body(event: dict) -> dict:
+    """An event without ``at``: two lines with the same ``event_id`` agree when these agree."""
+    return {key: value for key, value in event.items() if key != "at"}
+
+
+def _conflict_flag(stored: dict, by: str) -> dict | None:
+    """The ``flagged`` line that records a refused event, or None when none can be written."""
+    ask_id = stored.get("ask_id")
+    if not ask_id:
+        return None  # a flag with no ask is valid only for torn_tail
+    asked = stored["event"] == "asked"
+    try:
+        if asked:
+            ref = stored["payload_hash"]
+        elif isinstance(stored.get("evidence"), dict):
+            ref = evidence_ref(stored["evidence"])
+        else:
+            canonical = json.dumps(_body(stored), sort_keys=True, ensure_ascii=False)
+            ref = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
+        reason = "payload_conflict" if asked else "event_conflict"
+        event_id = build_event_id("flagged", reason=reason, ask_id=ask_id, ref=ref)
+    except (KeyError, ValueError):
+        return None
+    return {
+        "v": RECORD_VERSION,
+        "event": "flagged",
+        "event_id": event_id,
+        "ask_id": ask_id,
+        "at": stored["at"],
+        "by": by,
+        "reason": reason,
+        "candidates": [ask_id],
+        "words": None,
+        "evidence": None,
+        "refused": stored,
+    }
+
+
+def _dump(event: dict) -> bytes:
+    return json.dumps(event, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
+
+
+@dataclass
+class _Scan:
+    size: int = 0
+    fragment: int | None = None  # byte offset of a final fragment that has no LF
+    newer: bool = False
+    found: tuple[int, dict] | None = (
+        None  # offset and body of the first line with the event_id
+    )
+    seen: bool = False  # the watched id is already in the file
+
+
+def _scan(fd: int, wanted: str, watch: str | None) -> _Scan:
+    """Walk the file once: size, torn fragment, a newer ``v``, the line of ``wanted``, ``watch``.
+
+    A malformed terminated line is ignored here (it is the reader's problem, not an append's);
+    an unterminated final fragment is uncommitted bytes and is never matched.
+    """
+    out = _Scan(size=os.fstat(fd).st_size)
+    with os.fdopen(os.dup(fd), "rb") as handle:
+        handle.seek(0)
+        offset = 0
+        for raw in handle:
+            if not raw.endswith(b"\n"):
+                out.fragment = offset
+                break
+            try:
+                parsed: Any = json.loads(raw)
+            except ValueError:
+                parsed = None
+            if isinstance(parsed, dict):
+                version = parsed.get("v")
+                if isinstance(version, int) and not isinstance(version, bool):
+                    out.newer = out.newer or version > RECORD_VERSION
+                event_id = parsed.get("event_id")
+                if event_id == wanted and out.found is None:
+                    out.found = (offset, parsed)
+                out.seen = out.seen or (watch is not None and event_id == watch)
+            offset += len(raw)
+    return out
+
+
+def _write_all(fd: int, data: bytes) -> None:
+    view = memoryview(data)
+    while view:
+        written = _write(fd, view)
+        if written <= 0:
+            raise OSError(errno.EIO, "write made no progress")
+        view = view[written:]
+
+
+def _fsync_dir(folder: Path) -> None:
+    fd = os.open(folder, os.O_RDONLY)
+    try:
+        _fsync(fd)
+    finally:
+        os.close(fd)
+
+
+def _commit(
+    fd: int, scan: _Scan, source: Path, line: bytes, by: str, at: str
+) -> int | None:
+    """Write ``line`` (after LF and a ``torn_tail`` flag when the file ends in a fragment) and
+    fsync. Returns the line's byte offset, or None, writing nothing, when the source would pass
+    its cap."""
+    prefix = b""
+    if scan.fragment is not None:
+        torn_id = build_event_id(
+            "flagged", reason="torn_tail", source=source.name, ref=scan.fragment
+        )
+        torn = {
+            "v": RECORD_VERSION,
+            "event": "flagged",
+            "event_id": torn_id,
+            "ask_id": None,
+            "at": at,
+            "by": by,
+            "reason": "torn_tail",
+            "candidates": [],
+            "words": None,
+            "evidence": None,
+            "offset": scan.fragment,
+        }
+        prefix = b"\n" + _dump(torn) + b"\n"
+    data = prefix + line + b"\n"
+    if scan.size + len(data) > MAX_SOURCE_BYTES:
+        return None
+    _write_all(fd, data)
+    _fsync(fd)
+    return scan.size + len(prefix)
+
+
+def _append_locked(source: Path, line: bytes, by: str) -> AppendResult:
+    existed = os.path.lexists(source)
+    try:
+        fd = os.open(
+            source,
+            os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW | os.O_CLOEXEC,
+            0o600,
+        )
+    except OSError as exc:
+        if exc.errno == errno.ELOOP:
+            return _refused("symlink")
+        raise
+    try:
+        stored = json.loads(line)
+        flag = _conflict_flag(stored, by)
+        scan = _scan(fd, stored["event_id"], flag["event_id"] if flag else None)
+        if scan.newer:
+            return _refused("newer_version")
+        if scan.found is not None:
+            offset, original = scan.found
+            if _body(original) == _body(stored):
+                # An earlier attempt may have failed its fsync: acknowledge only durable bytes.
+                _fsync(fd)
+                return AppendResult("duplicate", event=original, offset=offset)
+            if flag is not None and not scan.seen:  # the refusal is recorded once
+                flag_line = _dump(flag)
+                if not isinstance(validate_line(flag_line), Problem):
+                    _commit(fd, scan, source, flag_line, by, stored["at"])
+            return _refused(
+                "payload_conflict" if stored["event"] == "asked" else "event_conflict"
+            )
+        offset = _commit(fd, scan, source, line, by, stored["at"])
+        if offset is None:
+            return _refused("oversized", "source")
+        if not existed:
+            _fsync_dir(source.parent)
+        return AppendResult("appended", event=stored, offset=offset)
+    finally:
+        os.close(fd)
+
+
+def append(
+    source: Path,
+    event: dict,
+    *,
+    by: str,
+    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
+) -> AppendResult:
+    """Append ``event`` to ``source`` under its ``decisions.lock`` (requirements 6.3).
+
+    ``event`` carries its ``event`` name, ``event_id``, ``ask_id`` and fields; ``v`` and ``at``
+    are filled in when absent and ``by`` is always set from the argument. The private umask is
+    entered before the lock is taken, because ``locked`` makes its folder with the process umask.
+    Nothing is acknowledged unless the bytes were written and fsynced.
+    """
+    source = Path(source)
+    if any(p.is_symlink() for p in (source, source.parent, source.parent / LOCK_NAME)):
+        return _refused("symlink")
+    if _on_network_fs(source):
+        return _refused("not_local_disk")
+    line = _serialize(event, by)
+    if isinstance(line, AppendResult):
+        return line
+    try:
+        with private_umask(), locked(source, LOCK_NAME, lock_timeout):
+            return _append_locked(source, line, by)
+    except LockTimeout:
+        return _refused("lock_timeout")
+    except OSError as exc:
+        return _refused("io_error", f"{type(exc).__name__}: {exc}")
diff --git a/tests/asks/test_decision_append.py b/tests/asks/test_decision_append.py
new file mode 100644
index 000000000..3149e6e80
--- /dev/null
+++ b/tests/asks/test_decision_append.py
@@ -0,0 +1,357 @@
+"""The locked, idempotent append of the decision ledger (issue 989, Task 2).
+
+Every test writes under ``tmp_path``; the ``source`` fixture asserts it (M-7).
+"""
+
+from __future__ import annotations
+
+import errno
+import inspect
+import json
+import multiprocessing
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.asks import decision_store as ds
+from superclaude.cli.asks.decision_record import (
+    Problem,
+    build_event_id,
+    evidence_ref,
+    validate_line,
+)
+from superclaude.cli.asks.decision_store import LOCK_NAME, append
+from superclaude.cli.asks.store import payload_hash
+from superclaude.cli.engine import state
+from superclaude.cli.engine.state import locked
+
+AT = "2026-12-17T19:10:05Z"
+LATER = "2026-12-17T19:11:00Z"
+BY = "engine:asks"
+ASK = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
+TRANSCRIPT = "/home/coder/.claude/projects/-x/0b7e3a91.jsonl"
+
+
+@pytest.fixture
+def source(tmp_path: Path) -> Path:
+    path = tmp_path / "worktree" / ".dev" / "decisions" / "issue-989.jsonl"
+    assert (
+        tmp_path.resolve() in path.resolve().parents
+    )  # every writable root is temporary
+    return path
+
+
+def asked(n: int = 0, question: str = "Which branch should the fix target?", **over):
+    ask_id = f"ask1:6f1c2d40:rec:00000000-0000-4000-8000-{n:012d}#0"
+    fields = {
+        "kind": "marker",
+        "question": question,
+        "options": [],
+    }
+    event = {
+        "event": "asked",
+        "event_id": build_event_id("asked", ask_id=ask_id),
+        "ask_id": ask_id,
+        "code": f"q-{n:06x}",
+        "worktree": "issue-989",
+        "session": "6f1c2d40",
+        "run": None,
+        "dispatch": None,
+        **fields,
+        "payload_hash": payload_hash(fields),
+        "asked_at": AT,
+    }
+    event.update(over)
+    return event
+
+
+def answered(
+    answer: str = "approved", record: str = "d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70"
+):
+    evidence = {"record_uuid": record, "transcript": TRANSCRIPT}
+    return {
+        "event": "answered",
+        "event_id": build_event_id("answered", ask_id=ASK, ref=evidence_ref(evidence)),
+        "ask_id": ASK,
+        "answer": answer,
+        "channel": "chat",
+        "evidence_at": AT,
+        "match": "bound_code",
+        "payload_hash": "a" * 64,
+        "evidence": evidence,
+    }
+
+
+def lines_of(path: Path) -> list[dict]:
+    data = path.read_bytes()
+    assert data == b"" or data.endswith(b"\n")
+    out = []
+    for raw in data.splitlines():
+        checked = validate_line(raw)
+        assert not isinstance(checked, Problem), (raw, checked)
+        out.append(checked)
+    return out
+
+
+def test_first_append_creates_one_valid_line(source):
+    result = append(source, asked(0, at=AT), by=BY)
+    assert result.status == "appended" and result.ok and not result.retryable
+    assert result.offset == 0
+    [event] = lines_of(source)
+    assert event == result.event
+    assert (event["v"], event["at"], event["by"]) == (1, AT, BY)
+    assert list(event)[:6] == ["v", "event", "event_id", "ask_id", "at", "by"]
+    second = append(source, asked(1, at=AT), by=BY)
+    assert second.offset == len(source.read_bytes().splitlines(keepends=True)[0])
+
+
+def test_a_duplicate_adds_zero_lines_and_returns_the_original(source):
+    first = append(source, asked(0, at=AT), by=BY)
+    before = source.read_bytes()
+    again = append(source, asked(0, at=LATER), by=BY)  # same body, another time
+    assert again.status == "duplicate" and again.ok
+    assert again.event == first.event and again.event["at"] == AT
+    assert again.offset == first.offset == 0
+    assert source.read_bytes() == before
+
+
+def test_a_repeated_observation_of_one_ask_writes_one_line(source):
+    for _ in range(
+        3
+    ):  # three ticks that see the same ask; ``at`` is the clock each time
+        append(source, asked(7), by=BY)
+    assert len(lines_of(source)) == 1
+
+
+def test_event_conflict_is_refused_and_recorded_once(source):
+    append(
+        source,
+        answered(
+            "approved",
+        ),
+        by="coordinator:x",
+    )
+    bad = answered("approved with changes")
+    result = append(source, bad | {"at": LATER}, by="coordinator:x")
+    assert (result.status, result.reason) == ("refused", "event_conflict")
+    original, flag = lines_of(source)
+    assert original["answer"] == "approved"
+    assert flag["event"] == "flagged" and flag["reason"] == "event_conflict"
+    assert flag["event_id"] == (
+        f"flagged:event_conflict:{ASK}:d4e5f6a7-b8c9-4d0e-8f1a-2b3c4d5e6f70"
+    )
+    assert flag["refused"]["answer"] == "approved with changes"
+    assert flag["candidates"] == [ASK] and flag["ask_id"] == ASK
+    settled = source.read_bytes()
+    again = append(source, bad | {"at": "2026-12-17T19:12:00Z"}, by="coordinator:x")
+    assert again.reason == "event_conflict"
+    assert (
+        source.read_bytes() == settled
+    )  # history is never overwritten, the flag is not repeated
+
+
+def test_a_changed_asked_payload_is_a_payload_conflict(source):
+    append(source, asked(0, at=AT), by=BY)
+    revised = asked(0, "Approve the revised plan?", at=LATER)
+    result = append(source, revised, by=BY)
+    assert (result.status, result.reason) == ("refused", "payload_conflict")
+    original, flag = lines_of(source)
+    assert original["question"] == "Which branch should the fix target?"
+    assert flag["reason"] == "payload_conflict"
+    assert flag["event_id"] == (
+        f"flagged:payload_conflict:{revised['ask_id']}:{revised['payload_hash']}"
+    )
+    assert flag["refused"]["question"] == "Approve the revised plan?"
+
+
+def test_exact_unicode_and_newlines_round_trip(source):
+    question = 'é\nü\r\n\u2028 \U0001f600 "quoted" \\ back'
+    append(source, asked(0, question, at=AT), by=BY)
+    raw = source.read_bytes()
+    assert raw.count(b"\n") == 1  # the embedded newlines are JSON escapes
+    assert lines_of(source)[0]["question"] == question
+
+
+def test_an_invalid_event_is_refused_before_anything_is_created(source):
+    broken = asked(0, at=AT)
+    del broken["question"]
+    result = append(source, broken, by=BY)
+    assert (result.status, result.reason) == ("refused", "invalid_event")
+    assert result.detail == "missing_field:question"
+    assert not source.exists() and not source.parent.exists()
+
+
+def test_a_source_holding_a_newer_version_is_refused_byte_identical(source):
+    source.parent.mkdir(parents=True)
+    source.write_bytes(b'{"v":2,"event":"future","event_id":"f:1"}\n')
+    before = source.read_bytes()
+    result = append(source, asked(0, at=AT), by=BY)
+    assert (result.status, result.reason) == ("refused", "newer_version")
+    assert source.read_bytes() == before
+
+
+def test_a_torn_tail_gets_lf_then_a_flag_naming_its_offset_then_the_event(source):
+    first = append(source, asked(0, at=AT), by=BY)
+    head = source.read_bytes()
+    fragment = b'{"v":1,"event":"asked","event_i'
+    with open(source, "ab") as handle:
+        handle.write(fragment)
+    result = append(source, asked(1, at=LATER), by=BY)
+    assert result.status == "appended"
+    data = source.read_bytes()
+    assert data.startswith(head + fragment + b"\n")  # no existing byte was changed
+    rest = data[len(head) + len(fragment) + 1 :].splitlines()
+    assert len(rest) == 2 and data.endswith(b"\n")
+    flag, event = (validate_line(raw) for raw in rest)
+    assert flag["event"] == "flagged" and flag["reason"] == "torn_tail"
+    assert flag["offset"] == len(head) and flag["ask_id"] is None
+    assert flag["event_id"] == f"flagged:torn_tail:{source.name}:{len(head)}"
+    assert event == result.event and result.offset == data.index(rest[1])
+    assert first.offset == 0
+    # The fragment is now one bad line that the flag covers; a retry adds nothing more.
+    assert append(source, asked(1, at=LATER), by=BY).status == "duplicate"
+    assert source.read_bytes() == data
+
+
+def test_a_one_line_file_without_lf_is_a_torn_tail_at_offset_zero(source):
+    source.parent.mkdir(parents=True)
+    source.write_bytes(b'{"v":1,"eve')
+    append(source, asked(0, at=AT), by=BY)
+    flag_raw, _event_raw = source.read_bytes().split(b"\n")[1:3]
+    flag = validate_line(flag_raw)
+    assert flag["reason"] == "torn_tail" and flag["offset"] == 0
+    assert source.read_bytes().startswith(b'{"v":1,"eve\n')
+
+
+def test_a_malformed_terminated_line_gets_no_flag_and_appends_still_work(source):
+    other = source.with_name("other.jsonl")
+    assert append(other, asked(9, at=AT), by=BY).ok
+    # first line malformed, an interior line malformed, the file ends in LF
+    source.write_bytes(b"not json at all\n" + other.read_bytes() + b"{bad\n")
+    before = source.read_bytes()
+    result = append(source, asked(0, at=AT), by=BY)
+    assert result.status == "appended"
+    data = source.read_bytes()
+    assert data.startswith(before)
+    tail = data[len(before) :]
+    assert tail.count(b"\n") == 1  # exactly the event: no torn_tail flag, no other line
+    assert validate_line(tail)["event"] == "asked"
+
+
+def test_a_short_write_is_completed(source, monkeypatch):
+    real = ds._write
+    calls = []
+
+    def short(fd, data):
+        calls.append(len(data))
+        return real(fd, bytes(data[:5]))
+
+    monkeypatch.setattr(ds, "_write", short)
+    result = append(source, asked(0, at=AT), by=BY)
+    assert result.status == "appended" and len(calls) > 3
+    assert lines_of(source) == [result.event]
+
+
+def test_an_fsync_failure_is_not_acknowledged(source, monkeypatch):
+    def boom(fd):
+        raise OSError(errno.EIO, "disk gone")
+
+    monkeypatch.setattr(ds, "_fsync", boom)
+    result = append(source, asked(0, at=AT), by=BY)
+    assert (result.status, result.reason) == ("refused", "io_error")
+    assert result.retryable and not result.ok and result.event is None
+    monkeypatch.undo()
+    # The retry finds the bytes the failed attempt wrote: one line, never two.
+    assert append(source, asked(0, at=AT), by=BY).status == "duplicate"
+    assert len(lines_of(source)) == 1
+
+
+def test_a_duplicate_is_acknowledged_only_after_an_fsync(source, monkeypatch):
+    assert append(source, asked(0, at=AT), by=BY).status == "appended"
+    calls = []
+    real = ds._fsync
+    monkeypatch.setattr(ds, "_fsync", lambda fd: (calls.append(fd), real(fd))[1])
+    assert append(source, asked(0, at=LATER), by=BY).status == "duplicate"
+    assert len(calls) == 1  # the duplicate path syncs the bytes it acknowledges
+
+    def boom(fd):
+        raise OSError(errno.EIO, "disk gone")
+
+    monkeypatch.setattr(ds, "_fsync", boom)
+    retry = append(source, asked(0, at=LATER), by=BY)
+    assert (retry.status, retry.reason) == ("refused", "io_error") and not retry.ok
+    assert len(lines_of(source)) == 1
+
+
+def test_a_lock_held_past_the_wait_returns_lock_timeout_unacknowledged(source):
+    assert state.LOCK_TIMEOUT_SECONDS == 10
+    assert inspect.signature(append).parameters["lock_timeout"].default == 10
+    source.parent.mkdir(parents=True)
+    with locked(source, lock_name=LOCK_NAME):
+        result = append(source, asked(0, at=AT), by=BY, lock_timeout=0.2)
+    assert (result.status, result.reason) == ("refused", "lock_timeout")
+    assert result.retryable and not result.ok
+    assert not source.exists()  # nothing was acknowledged or written
+    assert append(source, asked(0, at=AT), by=BY).status == "appended"
+
+
+def _worker(path: str, start, mine: int, shared: int) -> None:
+    start.wait()
+    source = Path(path)
+    for i in range(mine):  # distinct events of this process
+        assert append(source, asked(1000 * (mine + 1) + i, at=AT), by=BY).ok
+    for i in range(shared):  # the same events from both processes
+        assert append(source, asked(i, at=AT), by=BY).ok
+
+
+def test_two_processes_appending_at_once_lose_no_line(source):
+    ctx = multiprocessing.get_context("fork")
+    start = ctx.Event()
+    procs = [
+        ctx.Process(target=_worker, args=(str(source), start, n, 10)) for n in (30, 40)
+    ]
+    for proc in procs:
+        proc.start()
+    start.set()
+    for proc in procs:
+        proc.join(60)
+        assert proc.exitcode == 0
+    events = lines_of(source)
+    ids = [event["event_id"] for event in events]
+    assert (
+        len(ids) == len(set(ids)) == 30 + 40 + 10
+    )  # nothing lost, the shared ten once
+
+
+def mountinfo(tmp_path: Path, fs: str) -> str:
+    here = tmp_path.resolve()
+    path = tmp_path / "mountinfo"
+    path.write_text(
+        "22 1 8:1 / / rw,relatime - ext4 /dev/sda1 rw\n"
+        f"40 22 0:30 / {here} rw - {fs} server:/export rw\n"
+    )
+    return str(path)
+
+
+def test_a_source_on_a_network_filesystem_is_refused(source, tmp_path, monkeypatch):
+    monkeypatch.setattr(ds, "_MOUNTINFO", mountinfo(tmp_path, "nfs4"))
+    result = append(source, asked(0, at=AT), by=BY)
+    assert (result.status, result.reason) == ("refused", "not_local_disk")
+    assert not source.exists() and not source.parent.exists()
+
+
+def test_local_and_unreadable_mountinfo_both_count_as_local(
+    source, tmp_path, monkeypatch
+):
+    monkeypatch.setattr(ds, "_MOUNTINFO", mountinfo(tmp_path, "ext4"))
+    assert append(source, asked(0, at=AT), by=BY).status == "appended"
+    monkeypatch.setattr(ds, "_MOUNTINFO", str(tmp_path / "missing"))
+    assert append(source, asked(1, at=AT), by=BY).status == "appended"
+    assert len(lines_of(source)) == 2
+
+
+def test_the_flag_lines_are_valid_json_of_one_line_each(source):
+    append(source, answered(), by="coordinator:x")
+    append(source, answered("other"), by="coordinator:x")
+    for raw in source.read_bytes().splitlines():
+        assert b"\n" not in raw and isinstance(json.loads(raw), dict)
diff --git a/tests/asks/test_decision_limits.py b/tests/asks/test_decision_limits.py
new file mode 100644
index 000000000..cfff671ee
--- /dev/null
+++ b/tests/asks/test_decision_limits.py
@@ -0,0 +1,227 @@
+"""Exact size limits, file modes and symlink refusal of the decision append (issue 989, Task 2).
+
+Every test writes under ``tmp_path``; the ``source`` fixture asserts it (M-7).
+"""
+
+from __future__ import annotations
+
+import hashlib
+import json
+import os
+import stat
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.asks import decision_store as ds
+from superclaude.cli.asks.decision_record import (
+    MAX_EVENT_BYTES,
+    MAX_SOURCE_BYTES,
+    build_event_id,
+    validate_line,
+)
+from superclaude.cli.asks.decision_store import append
+from superclaude.cli.asks.store import payload_hash
+
+AT = "2026-12-17T19:10:05Z"
+BY = "engine:asks"
+
+
+@pytest.fixture
+def source(tmp_path: Path) -> Path:
+    path = tmp_path / "worktree" / ".dev" / "decisions" / "issue-989.jsonl"
+    assert (
+        tmp_path.resolve() in path.resolve().parents
+    )  # every writable root is temporary
+    return path
+
+
+def asked(question: str = "Which?", n: int = 0) -> dict:
+    ask_id = f"ask1:6f1c2d40:rec:00000000-0000-4000-8000-{n:012d}#0"
+    fields = {"kind": "marker", "question": question, "options": []}
+    return {
+        "v": 1,
+        "event": "asked",
+        "event_id": build_event_id("asked", ask_id=ask_id),
+        "ask_id": ask_id,
+        "at": AT,
+        "by": BY,
+        "code": "q-000000",
+        "worktree": "issue-989",
+        "session": "6f1c2d40",
+        "run": None,
+        "dispatch": None,
+        **fields,
+        "payload_hash": payload_hash(fields),
+        "asked_at": AT,
+    }
+
+
+def encode(event: dict) -> bytes:
+    return json.dumps(event, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
+
+
+def asked_of_size(size: int, unicode: bool, n: int = 0) -> dict:
+    """An ``asked`` event whose line, without its LF, is exactly ``size`` bytes."""
+    gap = size - len(encode(asked("", n)))
+    # two-byte characters, one ASCII filler when the gap is odd
+    question = "é" * (gap // 2) + "a" * (gap % 2) if unicode else "a" * gap
+    event = asked(question, n)
+    assert len(encode(event)) == size
+    return event
+
+
+def digest(path: Path) -> str:
+    return hashlib.sha256(path.read_bytes()).hexdigest()
+
+
+@pytest.mark.parametrize("unicode", [False, True])
+@pytest.mark.parametrize("delta", [-1, 0, 1])
+def test_event_limit_is_exact_for_ascii_and_unicode(source, unicode, delta):
+    size = MAX_EVENT_BYTES + delta
+    event = asked_of_size(size, unicode)
+    result = append(source, event, by=BY)
+    if delta <= 0:
+        assert result.status == "appended"
+        assert len(source.read_bytes()) == size + 1  # the line and its LF, nothing cut
+        assert validate_line(source.read_bytes()) == result.event
+    else:
+        assert (result.status, result.reason, result.detail) == (
+            "refused",
+            "oversized",
+            "event",
+        )
+        assert not source.exists()  # never truncated, never partly written
+
+
+def test_a_refused_event_leaves_an_existing_file_byte_identical(source):
+    assert append(source, asked("first"), by=BY).ok
+    before = source.read_bytes()
+    result = append(source, asked_of_size(MAX_EVENT_BYTES + 1, True, n=1), by=BY)
+    assert (result.reason, result.detail) == ("oversized", "event")
+    assert source.read_bytes() == before
+
+
+def pad_line(size: int) -> bytes:
+    """One unknown-annotation line of exactly ``size`` bytes including its LF."""
+    note = {
+        "v": 1,
+        "event": "note",
+        "event_id": "note:x",
+        "ask_id": None,
+        "at": AT,
+        "by": "x",
+    }
+    room = size - 1 - len(encode({**note, "pad": ""}))
+    assert room >= 0
+    return encode({**note, "pad": "é" * (room // 2) + "a" * (room % 2)}) + b"\n"
+
+
+def filler(size: int) -> bytes:
+    """Valid lines of at most one event each that add up to exactly ``size`` bytes."""
+    parts, floor = [], 400
+    while size:
+        part = min(size, MAX_EVENT_BYTES)
+        if 0 < size - part < floor:
+            part = size - floor
+        parts.append(pad_line(part))
+        size -= part
+    return b"".join(parts)
+
+
+@pytest.mark.parametrize("delta", [-1, 0, 1])
+def test_source_limit_is_exact(source, delta):
+    event = asked("Which branch?")
+    added = len(encode(event)) + 1
+    source.parent.mkdir(parents=True)
+    source.write_bytes(filler(MAX_SOURCE_BYTES - added + delta))
+    assert source.stat().st_size == MAX_SOURCE_BYTES - added + delta
+    before = digest(source)
+    result = append(source, event, by=BY)
+    if delta <= 0:  # the file ends at cap minus one, or exactly at the cap
+        assert result.status == "appended"
+        assert source.stat().st_size == MAX_SOURCE_BYTES + delta
+    else:
+        assert (result.status, result.reason, result.detail) == (
+            "refused",
+            "oversized",
+            "source",
+        )
+        assert digest(source) == before  # byte-identical
+
+
+def test_a_torn_tail_that_pushes_the_source_over_the_cap_writes_nothing(
+    source, monkeypatch
+):
+    event = asked("Which branch?")
+    source.parent.mkdir(parents=True)
+    source.write_bytes(b"x" * 100)  # a fragment with no LF
+    # Room for the fragment's LF and the event, but not for the torn_tail flag between them.
+    monkeypatch.setattr(ds, "MAX_SOURCE_BYTES", 100 + 1 + len(encode(event)) + 1 + 20)
+    before = source.read_bytes()
+    result = append(source, event, by=BY)
+    assert (result.reason, result.detail) == ("oversized", "source")
+    assert source.read_bytes() == before
+
+
+def test_files_are_0600_and_new_folders_0700(source):
+    assert append(source, asked(), by=BY).ok
+    assert stat.S_IMODE(source.stat().st_mode) == 0o600
+    for folder in (source.parent, source.parent.parent):  # .dev/decisions and .dev
+        assert stat.S_IMODE(folder.stat().st_mode) == 0o700
+    assert stat.S_IMODE((source.parent / ds.LOCK_NAME).stat().st_mode) == 0o600
+
+
+def test_a_folder_created_under_umask_0022_is_0700_and_the_umask_is_restored(source):
+    old = os.umask(0o022)
+    try:
+        assert not source.parent.exists()
+        assert append(
+            source, asked(), by=BY
+        ).ok  # the private umask is entered before the lock
+        assert os.umask(0o022) == 0o022
+    finally:
+        os.umask(old)
+    assert stat.S_IMODE(source.parent.stat().st_mode) == 0o700
+    assert stat.S_IMODE(source.stat().st_mode) == 0o600
+
+
+def test_the_umask_is_restored_when_the_append_is_refused(source):
+    old = os.umask(0o022)
+    try:
+        assert (
+            append(source, asked_of_size(MAX_EVENT_BYTES + 1, False), by=BY).reason
+            == "oversized"
+        )
+        assert os.umask(0o022) == 0o022
+    finally:
+        os.umask(old)
+
+
+def test_a_symlink_source_is_refused_and_its_target_untouched(source, tmp_path):
+    source.parent.mkdir(parents=True)
+    target = tmp_path / "elsewhere.jsonl"
+    target.write_bytes(b"")
+    source.symlink_to(target)
+    result = append(source, asked(), by=BY)
+    assert (result.status, result.reason) == ("refused", "symlink")
+    assert target.read_bytes() == b""
+
+
+def test_a_dangling_symlink_source_is_refused_without_creating_its_target(
+    source, tmp_path
+):
+    source.parent.mkdir(parents=True)
+    target = tmp_path / "missing.jsonl"
+    source.symlink_to(target)
+    assert append(source, asked(), by=BY).reason == "symlink"
+    assert not target.exists()
+
+
+def test_a_symlink_folder_is_refused(source, tmp_path):
+    real = tmp_path / "real-folder"
+    real.mkdir()
+    source.parent.parent.mkdir(parents=True)
+    source.parent.symlink_to(real)
+    assert append(source, asked(), by=BY).reason == "symlink"
+    assert list(real.iterdir()) == []


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none listed by the orchestrator for this task.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/asks/decision_store.py b/src/superclaude/cli/asks/decision_store.py
index 9e5b922f0..4f16b0310 100644
--- a/src/superclaude/cli/asks/decision_store.py
+++ b/src/superclaude/cli/asks/decision_store.py
@@ -276,6 +276,8 @@ def _append_locked(source: Path, line: bytes, by: str) -> AppendResult:
         if scan.found is not None:
             offset, original = scan.found
             if _body(original) == _body(stored):
+                # An earlier attempt may have failed its fsync: acknowledge only durable bytes.
+                _fsync(fd)
                 return AppendResult("duplicate", event=original, offset=offset)
             if flag is not None and not scan.seen:  # the refusal is recorded once
                 flag_line = _dump(flag)
diff --git a/tests/asks/test_decision_append.py b/tests/asks/test_decision_append.py
index 7a730715b..3149e6e80 100644
--- a/tests/asks/test_decision_append.py
+++ b/tests/asks/test_decision_append.py
@@ -266,6 +266,23 @@ def test_an_fsync_failure_is_not_acknowledged(source, monkeypatch):
     assert len(lines_of(source)) == 1
 
 
+def test_a_duplicate_is_acknowledged_only_after_an_fsync(source, monkeypatch):
+    assert append(source, asked(0, at=AT), by=BY).status == "appended"
+    calls = []
+    real = ds._fsync
+    monkeypatch.setattr(ds, "_fsync", lambda fd: (calls.append(fd), real(fd))[1])
+    assert append(source, asked(0, at=LATER), by=BY).status == "duplicate"
+    assert len(calls) == 1  # the duplicate path syncs the bytes it acknowledges
+
+    def boom(fd):
+        raise OSError(errno.EIO, "disk gone")
+
+    monkeypatch.setattr(ds, "_fsync", boom)
+    retry = append(source, asked(0, at=LATER), by=BY)
+    assert (retry.status, retry.reason) == ("refused", "io_error") and not retry.ok
+    assert len(lines_of(source)) == 1
+
+
 def test_a_lock_held_past_the_wait_returns_lock_timeout_unacknowledged(source):
     assert state.LOCK_TIMEOUT_SECONDS == 10
     assert inspect.signature(append).parameters["lock_timeout"].default == 10

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T2.AC1 at=src/superclaude/cli/asks/decision_store.py:278 anchor=src/superclaude/cli/asks/decision_store.py:309 ("Nothing is acknowledged unless the bytes were written and fsynced.") chk=n,y,n,n family=ack-without-fsync fix=in the duplicate branch, fsync the fd before returning `duplicate`: after a failed fsync the line stays in the file, and a retry returns `duplicate` (ok=True) with no fsync, which contradicts the docstring claim first=start origin=new: Narrow overclaim; `test_an_fsync_failure_is_not_acknowledged` (tests/asks/test_decision_append.py:255-265) pins the retry-returns-duplicate behavior.

Saved-probe re-check hit locations (may be empty): 52:    """``appended``, ``duplicate`` (zero lines written) or ``refused`` (with a ``reason``).
57:    duplicate, the original) and ``offset`` its byte offset.
68:        return self.status in ("appended", "duplicate")
220:        _fsync(fd)
254:    _fsync(fd)
280:                _fsync(fd)
281:                return AppendResult("duplicate", event=original, offset=offset)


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
