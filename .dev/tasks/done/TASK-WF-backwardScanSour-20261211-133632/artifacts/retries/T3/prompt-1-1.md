f5ce056795f9ac8610aaf33f32767fad1b986520
Review one task for spec compliance.

Task brief: ## Task 3: Read a file above `TRANSCRIPT_TAIL` backward in chunks, and move the tests that pin the old rule

Depends on: Task 2

In `src/superclaude/cli/sweep/probes.py`, keep `TRANSCRIPT_TAIL` (4 MiB; its comment now says a file up to this size is read whole) and add `TRANSCRIPT_CHUNK = 1 * 1024 * 1024` and `TRANSCRIPT_SCAN_CAP = 32 * 1024 * 1024`, marked proposed like the other byte limits. In `_transcript`, a file up to `TRANSCRIPT_TAIL` keeps the existing whole-file read. For a larger file the inner `read()` goes back from the end one chunk at a time: the partial line at a chunk's start is carried into the next earlier chunk and never parsed alone; only the new chunk's whole lines are parsed each time (never the lines of earlier chunks again), split with the same rule as `_tail_from_bytes` (decode, then `str.splitlines()`), not on newline bytes (INV-002); after the first partial line is dropped (the same drop as today when the read did not reach byte 0) it asks `superclaude.cli.sweep.asks.has_human_reply` of the new chunk's records only (earlier chunks are already known to hold no reply; INV-003) and stops at the first of a person's reply found, byte 0, or `TRANSCRIPT_SCAN_CAP` bytes read; the last chunk is clipped so no more than the cap is read. It returns the bytes joined in file order and `complete` True only when the read reached byte 0, so `_tail_from_bytes`, `detect_asks`, `last_record_ts` and the `ask_coverage_unknown` formula are untouched. The read stays inside `_stable` and `_check_inside`. Update the `read_transcript_tail` docstring and the stale comment on `first_record_ts` in `src/superclaude/cli/sweep/models.py` ("for a file over the window this is not the session start"; leave the `tail_complete` comment, which stays true). Move the tests that pin the old rule, re-grepping `TRANSCRIPT_TAIL` before editing: in `tests/sweep/test_asks.py` `test_a_cut_tail_is_known_only_when_a_person_replied_in_it`, `test_a_short_session_behind_a_huge_fixed_record_is_known` (its over-the-window case now reaches byte 0 and reads as complete and known) and `test_ask_cut_off_by_the_first_line_drop_yields_no_ask_and_keeps_tail_incomplete` (patch the limits small so its pad exceeds the cap); in `tests/sweep/test_probes_allowlist.py` `test_byte_limits_are_pinned` (pin the three limits), `test_transcript_tail_boundary` and `test_read_transcript_tail_first_record_ts_over_the_window`. Callers of `read_transcript_tail` in `tests/sweep/test_classify.py` and `tests/sweep/test_terminal_ask.py` must keep passing unchanged.

Acceptance criteria:
- The two tests of Task 2 pass, and a file above `TRANSCRIPT_TAIL` whose last chunk holds a person's reply is read in exactly one chunk (a test that counts bytes with an `open` wrapper asserts one chunk).
- A file up to `TRANSCRIPT_TAIL` whose last chunk holds a person's reply is still read whole, with `tail_complete` True and the same `first_record_ts` as before the change (a regression guard for decision D1).
- A record larger than one chunk placed across a chunk boundary is parsed whole: its ask or timestamp is present in the result.
- The number of JSON parses, counted by a test that patches `probes._json_or_none` (the loop parses with it too, like `_tail_from_bytes`) over a file read in at least four chunks, is at most 2 x the lines read plus the number of chunks (once in the loop, once in the final parse), so a loop that parsed earlier chunks again would exceed it (N1).
- A person's record that is the first complete line after a chunk boundary is not lost by the first-line drop: the stop test and the final parse give the same answer (a fixture that places the reply at a boundary).
- A fixture with a person's reply holding a raw U+2028 inside its JSON string gives the same answer in the loop's stop test and in the final parse (no false "scan cap" row) (INV-002).
- A test that patches `probes.has_human_reply` (the loop must call the name imported into `probes.py`, so the patch sees every call) and counts the records passed to it, over the same file of at least four chunks, finds at most 2 x the number of records in the file (once in the loop, once in the final parse), so a loop that asked of all records read so far on every chunk would exceed it (INV-003).
- Edge fixtures pass: an empty file (`tail_complete` True, no records), a file of exactly one chunk, a one-record file.
- `grep -rn "TRANSCRIPT_TAIL" tests` finds only uses that mean "read whole up to this size", and `uv run pytest tests/sweep tests/asks -q` passes.

AC ids (in source order):
T3.AC1: The two tests of Task 2 pass, and a file above `TRANSCRIPT_TAIL` whose last chunk holds a person's reply is read in exactly one chunk (a test that counts bytes with an `open` wrapper asserts one chunk).
T3.AC2: A file up to `TRANSCRIPT_TAIL` whose last chunk holds a person's reply is still read whole, with `tail_complete` True and the same `first_record_ts` as before the change (a regression guard for decision D1).
T3.AC3: A record larger than one chunk placed across a chunk boundary is parsed whole: its ask or timestamp is present in the result.
T3.AC4: The number of JSON parses, counted by a test that patches `probes._json_or_none` (the loop parses with it too, like `_tail_from_bytes`) over a file read in at least four chunks, is at most 2 x the lines read plus the number of chunks (once in the loop, once in the final parse), so a loop that parsed earlier chunks again would exceed it (N1).
T3.AC5: A person's record that is the first complete line after a chunk boundary is not lost by the first-line drop: the stop test and the final parse give the same answer (a fixture that places the reply at a boundary).
T3.AC6: A fixture with a person's reply holding a raw U+2028 inside its JSON string gives the same answer in the loop's stop test and in the final parse (no false "scan cap" row) (INV-002).
T3.AC7: A test that patches `probes.has_human_reply` (the loop must call the name imported into `probes.py`, so the patch sees every call) and counts the records passed to it, over the same file of at least four chunks, finds at most 2 x the number of records in the file (once in the loop, once in the final parse), so a loop that asked of all records read so far on every chunk would exceed it (INV-003).
T3.AC8: Edge fixtures pass: an empty file (`tail_complete` True, no records), a file of exactly one chunk, a one-record file.
T3.AC9: `grep -rn "TRANSCRIPT_TAIL" tests` finds only uses that mean "read whole up to this size", and `uv run pytest tests/sweep tests/asks -q` passes.
Global constraints: - Scope: `src/superclaude/cli/sweep/probes.py`, one comment in `src/superclaude/cli/sweep/models.py`, `tests/sweep/`, `docs/user-guide/commands.md`, and this package's `./artifacts/`. Not `.claude/`, not `src/superclaude/core/WORKER-CONTRACT.md`, not `src/superclaude/cli/asks/`.
- The ask rules do not change: `detect_asks`, `has_human_reply`, `_tail_from_bytes` and its `ask_coverage_unknown` formula stay as they are. Only how many bytes are read above 4 MiB, and what is said when a bound stops the read, changes.
- A file up to `TRANSCRIPT_TAIL` (4 MiB, value unchanged) is read whole as PR 1259 does (decision D1 of the source): its `tail_complete` and `first_record_ts` do not change.
- Proposed values, to be measured and not promised: chunk 1 MiB, per-file byte cap 32 MiB. The 90 s sweep time budget (`Budget`) does not change.
- Tasks 2 to 7 edit files under `src/`, `tests/` or `docs/` and wait for the owner's go through COORD-IronClaude; Task 1 is read-only.
- Large-file tests patch the limits small with `monkeypatch.setattr(probes, ..., raising=False)` (for example `TRANSCRIPT_TAIL` 64 KiB, `TRANSCRIPT_CHUNK` 16 KiB, `TRANSCRIPT_SCAN_CAP` 256 KiB) so no test writes a file over a few hundred KiB; the real limits are pinned by `test_byte_limits_are_pinned`.
- Optional per-file cache keyed by path, size and mtime: not built here; the owner decides after Task 6 (recommended only if the 90 s budget is missed).
- No paid run. Gates: `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/`, `make test`, and the read-only sweep of Task 6.
- Delivery is outside the tasks: a separate branch from `origin/integration` named under the worktree rules, a pull request only through `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude (never SuperClaude-Org), no merge by the agent, no issue close, `.dev/tasks` staged, nothing under `.claude/`.
- The goal is per file: the scan-wide `ask_coverage.complete` stays False while any file is unknown or unscanned, whatever the cause, and this plan does not promise it becomes True. Found, not changed: coverage also counts other projects' transcripts (a separate decision for the owner).
- UNVERIFIED until Task 6 measures it: how many of the 345 transcripts over 4 MiB on this host (of 1,847 measured on 2026-12-11) become known, and the wall time.
Start sha: f5ce056795f9ac8610aaf33f32767fad1b986520
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index 72d6992c1..225980e94 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -234,8 +234,8 @@ class TranscriptTail:
     session_id: str | None
     readable: bool
     last_record_ts: datetime | None
-    # Earliest timestamp among the complete records in the tail; for a file over
-    # the window this is not the session start.
+    # Earliest timestamp among the complete records read; for a file whose read stopped before
+    # byte 0 (``tail_complete`` False) this is not the session start.
     first_record_ts: datetime | None
     # True when the read began at byte 0, so the first complete record is the file's first.
     tail_complete: bool
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 4acc98cf1..da4c8aef0 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -112,9 +112,13 @@ ORCA_VERSION_FILE = Path("/opt/Orca/resources/app.asar.unpacked/out/package.json
 OUTPUT_LIMIT = 8 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
 CONTRACT_LIMIT = LEDGER_LIMIT = 1024 * 1024  # proposed (DESIGN 17 open item 19)
 LEDGER_SPLIT = 512 * 1024  # proposed (DESIGN 17 open item 19)
-# 4 MiB of a transcript tail (was 256 KiB, issue 1142): a current session starts with about 1 MB
-# of fixed records, so a smaller window cut every short session and hid its human reply.
+# A transcript up to 4 MiB is read whole (was 256 KiB, issue 1142): a current session starts with
+# about 1 MB of fixed records, so a smaller window cut every short session and hid its human reply.
 TRANSCRIPT_TAIL = 4 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
+# A larger transcript is read backward from its end in chunks of this size, stopping at the first
+# chunk that holds a person's reply, at byte 0, or after TRANSCRIPT_SCAN_CAP bytes (issue 1142).
+TRANSCRIPT_CHUNK = 1 * 1024 * 1024  # proposed, to be measured
+TRANSCRIPT_SCAN_CAP = 32 * 1024 * 1024  # proposed, to be measured
 # How far from byte 0 a cut transcript is read to find its first timestamped record (the
 # session start the tail cannot give). A record that does not end inside it stops the search.
 TRANSCRIPT_HEAD = 1024 * 1024
@@ -980,6 +984,45 @@ def _tail_from_bytes(
     )
 
 
+def _read_backward(handle: BinaryIO, size: int) -> tuple[bytes, bool]:
+    """The end of a ``size``-byte transcript, read back in chunks to a person's reply.
+
+    Goes back one ``TRANSCRIPT_CHUNK`` at a time and stops at the first chunk that holds a
+    person's reply, at byte 0 (``complete`` True), or after ``TRANSCRIPT_SCAN_CAP`` bytes. The
+    partial line at a chunk's start is carried into the next earlier chunk and never parsed
+    alone, and the first partial line of the data returned is dropped, as a cut read always
+    did. Lines are split with ``str.splitlines`` like ``_tail_from_bytes``, so both agree on
+    every record. Only the new chunk's lines are parsed and asked about each time.
+    """
+    wholes: list[bytes] = []  # whole lines of each chunk read, latest chunk first
+    carry = b""  # the partial first line of the chunks read so far, with its newline
+    pos, used = size, 0
+    while pos > 0 and used < TRANSCRIPT_SCAN_CAP:
+        n = min(TRANSCRIPT_CHUNK, pos, TRANSCRIPT_SCAN_CAP - used)
+        pos -= n
+        used += n
+        handle.seek(pos)
+        block = handle.read(n)
+        if pos == 0:  # byte 0 reached: the first line is whole
+            wholes.append(block + carry)
+            return b"".join(reversed(wholes)), True
+        cut = block.find(b"\n")
+        if cut < 0:  # one line spans the chunk: keep carrying it
+            carry = block + carry
+            continue
+        whole = block[cut + 1 :] + carry
+        carry = block[: cut + 1]
+        wholes.append(whole)
+        records = [
+            r
+            for line in whole.decode("utf-8", "replace").splitlines()
+            if line.strip() and isinstance(r := _json_or_none(line), dict)
+        ]
+        if has_human_reply(records):
+            break
+    return b"".join(reversed(wholes)), False
+
+
 def _transcript(
     path: Path, root: Path | None, budget: Budget | None = None
 ) -> tuple[TranscriptTail, str | None]:
@@ -1005,11 +1048,9 @@ def _transcript(
         size = os.stat(path).st_size
         with open(path, "rb") as handle:
             if size > TRANSCRIPT_TAIL:
-                start = _head_start(handle)  # the session start the tail cannot give
-                handle.seek(size - TRANSCRIPT_TAIL)
-                data = handle.read(TRANSCRIPT_TAIL)
-                # Drop bytes up to and including the first newline (a partial line).
-                return (data.split(b"\n", 1)[1] if b"\n" in data else b""), False, start
+                data, complete = _read_backward(handle, size)
+                # The session start a cut read cannot give; a read that reached byte 0 has it.
+                return data, complete, (None if complete else _head_start(handle))
             return handle.read(), True, None
 
     try:
@@ -1028,7 +1069,12 @@ def _transcript(
 
 
 def read_transcript_tail(path: Path, root: Path | None = None) -> TranscriptTail:
-    """The last 4 MiB of a transcript, first partial line dropped (DESIGN 7.1)."""
+    """The end of a transcript, first partial line dropped (DESIGN 7.1).
+
+    A file up to ``TRANSCRIPT_TAIL`` (4 MiB) is read whole. A larger one is read backward from
+    its end in ``TRANSCRIPT_CHUNK`` pieces until a person's reply, byte 0, or
+    ``TRANSCRIPT_SCAN_CAP`` bytes; ``tail_complete`` is True only when byte 0 was reached.
+    """
     return _transcript(path, root)[0]
 
 
diff --git a/tests/sweep/test_asks.py b/tests/sweep/test_asks.py
index c1f2c3d67..970606ca0 100644
--- a/tests/sweep/test_asks.py
+++ b/tests/sweep/test_asks.py
@@ -329,11 +329,21 @@ def test_api_request_blob_copies_neither_mint_nor_settle_an_ask(tmp_path):
     assert only_blob.asks == ()  # a copy without a uuid mints nothing
 
 
+@pytest.fixture
+def small_limits(monkeypatch):
+    """Tail window 64 KiB, chunk 16 KiB, scan cap 128 KiB: long files stay a few hundred KiB."""
+    from superclaude.cli.sweep import probes
+
+    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", 64 * 1024)
+    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", 16 * 1024, raising=False)
+    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", 128 * 1024, raising=False)
+
+
 def test_ask_cut_off_by_the_first_line_drop_yields_no_ask_and_keeps_tail_incomplete(
-    tmp_path,
+    tmp_path, small_limits
 ):
     rec = _selection("toolu_D")
-    pad = TRANSCRIPT_TAIL // 1000 + 50  # about 300 KiB of records after the ask
+    pad = 200  # about 220 KiB of records after the ask, more than the 128 KiB scan cap
     tail = _tail(tmp_path, [rec], pad=pad)
     assert tail.tail_complete is False
     assert tail.asks == ()
@@ -433,7 +443,7 @@ def test_a_failed_bash_ask_result_does_not_settle_it(tmp_path):
     assert _tail(tmp_path, [ask, answered]).asks == ()
 
 
-def test_a_cut_tail_is_known_only_when_a_person_replied_in_it(tmp_path):
+def test_a_cut_tail_is_known_only_when_a_person_replied_in_it(tmp_path, small_limits):
     """The worker's own later messages settle no ask, so an older ask may hide before the cut."""
     busy = [_text("assistant", f"working {i}") for i in range(40)]
     path = tmp_path / f"{SID}.jsonl"
@@ -443,7 +453,9 @@ def test_a_cut_tail_is_known_only_when_a_person_replied_in_it(tmp_path):
     assert cut.ask_coverage_unknown is False  # whole file read: nothing is hidden
     # a tail that starts mid-file (cut) with only assistant records: unknown
     big = "x" * 4000
-    many = [_text("assistant", big) for _ in range(TRANSCRIPT_TAIL // 4000 + 20)]
+    many = [
+        _text("assistant", big) for _ in range(128 * 1024 // 4000 + 20)
+    ]  # over the cap
     path.write_text("\n".join(json.dumps(r) for r in many) + "\n", encoding="utf-8")
     tail = read_transcript_tail(path, tmp_path)
     assert tail.tail_complete is False and tail.ask_coverage_unknown is True
@@ -484,10 +496,10 @@ def test_a_short_session_behind_a_huge_fixed_record_is_known(tmp_path):
     build(300 * 1024)  # over the old 256 KiB window, under the new one
     tail = read_transcript_tail(path, tmp_path)
     assert (tail.tail_complete, tail.ask_coverage_unknown) == (True, False)
-    # over the window: cut inside the record, no reply in the tail
+    # over the window: read back in chunks to byte 0, so the human record is read: still known
     build(TRANSCRIPT_TAIL + 1)
     tail = read_transcript_tail(path, tmp_path)
-    assert (tail.tail_complete, tail.ask_coverage_unknown) == (False, True)
+    assert (tail.tail_complete, tail.ask_coverage_unknown) == (True, False)
 
 
 def _far_reply_tail(tmp_path, monkeypatch, *, ask: bool):
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 205d512fc..5544c80d1 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -1981,6 +1981,8 @@ def test_byte_limits_are_pinned():
     assert probes.LEDGER_LIMIT == MIB
     assert probes.LEDGER_SPLIT == 512 * KIB
     assert probes.TRANSCRIPT_TAIL == 4 * MIB
+    assert probes.TRANSCRIPT_CHUNK == MIB
+    assert probes.TRANSCRIPT_SCAN_CAP == 32 * MIB
     assert probes.OUTPUT_LIMIT == 8 * MIB
     assert probes.WORKER_LIST_PAGE == 100
 
@@ -2094,8 +2096,14 @@ def _transcript_bytes(size: int) -> bytes:
     return data
 
 
+@pytest.fixture
+def cap_at_the_tail(monkeypatch):
+    """Stop the backward read where the old 4 MiB window stopped, so a long file is still cut."""
+    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", probes.TRANSCRIPT_TAIL)
+
+
 @pytest.mark.parametrize(("delta", "complete"), BOUNDARY)
-def test_transcript_tail_boundary(sweep_root, delta, complete):
+def test_transcript_tail_boundary(sweep_root, cap_at_the_tail, delta, complete):
     path = sweep_root.transcript(raw=_transcript_bytes(probes.TRANSCRIPT_TAIL + delta))
 
     tail = probes.read_transcript_tail(path)
@@ -2111,6 +2119,18 @@ def test_transcript_tail_boundary(sweep_root, delta, complete):
     )
 
 
+def test_a_file_just_over_the_tail_is_read_back_to_byte_0_within_the_cap(sweep_root):
+    path = sweep_root.transcript(raw=_transcript_bytes(probes.TRANSCRIPT_TAIL + 1))
+
+    tail = probes.read_transcript_tail(path)
+
+    assert (
+        tail.tail_complete is True
+    )  # byte 0 was reached, so the first record is whole
+    assert tail.first_record_ts == datetime(2026, 11, 8, 7, 0, 0, tzinfo=UTC)
+    assert tail.start_ts is None
+
+
 def _orca_stdout(size: int) -> tuple[bytes, bytes]:
     """A valid ok reply padded so that stdout plus a 10-byte stderr total ``size`` bytes."""
     body = _envelope({"worktrees": []})
@@ -3387,9 +3407,11 @@ def test_read_transcript_tail_first_record_ts_is_minimum(sweep_root):
     assert tail.first_record_ts == datetime(2026, 11, 8, 7, 0, 1, tzinfo=UTC)
 
 
-def test_read_transcript_tail_first_record_ts_over_the_window(sweep_root):
-    # Record A (07:00:00Z) is 100 KiB and holds the byte where the tail starts, so it is
-    # dropped. The first complete tail record is B at 08:00:00Z.
+def test_read_transcript_tail_first_record_ts_over_the_window(
+    sweep_root, cap_at_the_tail
+):
+    # Record A (07:00:00Z) is 100 KiB and holds the byte where the read stops (the cap is the
+    # old 4 MiB window), so it is dropped. The first complete record read is B at 08:00:00Z.
     raw = (
         _record("2026-11-08T07:00:00Z", pad=100 * KIB)
         + _record("2026-11-08T08:00:00Z")
@@ -3488,7 +3510,7 @@ def _cut_transcript() -> bytes:
 
 
 def test_read_transcript_tail_start_ts_is_the_first_timestamped_record_of_a_cut_file(
-    sweep_root,
+    sweep_root, cap_at_the_tail
 ):
     path = sweep_root.transcript(raw=_cut_transcript())
 
@@ -3506,7 +3528,7 @@ def test_read_transcript_tail_start_ts_is_none_when_the_tail_is_complete(sweep_r
 
 
 def test_read_transcript_tail_start_ts_is_none_when_the_first_record_is_over_the_head(
-    sweep_root, monkeypatch
+    sweep_root, cap_at_the_tail, monkeypatch
 ):
     monkeypatch.setattr(probes, "TRANSCRIPT_HEAD", 64 * KIB)
     path = sweep_root.transcript(raw=_cut_transcript())
diff --git a/tests/sweep/test_transcript_backward.py b/tests/sweep/test_transcript_backward.py
new file mode 100644
index 000000000..7d007ce95
--- /dev/null
+++ b/tests/sweep/test_transcript_backward.py
@@ -0,0 +1,248 @@
+"""A transcript above ``TRANSCRIPT_TAIL`` is read backward in chunks (issue 1142, third follow-up).
+
+The limits are patched small (tail window 64 KiB, chunk 16 KiB, scan cap 256 KiB) so no file is
+larger than a few hundred KiB; ``test_byte_limits_are_pinned`` pins the real values.
+"""
+
+from __future__ import annotations
+
+import builtins
+import itertools
+import json
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.sweep import probes
+from superclaude.cli.sweep.probes import read_transcript_tail
+
+SID = "11111111-2222-3333-4444-555555555555"
+TAIL, CHUNK, CAP = 64 * 1024, 16 * 1024, 256 * 1024
+_ids = itertools.count(1)
+
+
+def _text(kind: str, text: str, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
+    return {
+        "type": kind,
+        "uuid": f"uuid-{next(_ids):05d}",
+        "sessionId": SID,
+        "timestamp": ts,
+        "message": {"role": kind, "content": [{"type": "text", "text": text}]},
+    }
+
+
+def _json(record: dict) -> str:
+    return json.dumps(record) + "\n"
+
+
+def _filler(size: int = 1000) -> str:
+    """A record with no person and no ask, a little over ``size`` bytes."""
+    record = {
+        "type": "attachment",
+        "sessionId": SID,
+        "timestamp": "2026-12-02T10:09:00.000Z",
+        "x": "p" * size,
+    }
+    return _json(record)
+
+
+def _write(tmp_path: Path, lines: list[str], name: str = f"{SID}.jsonl") -> Path:
+    path = tmp_path / name
+    path.write_bytes("".join(lines).encode("utf-8"))
+    return path
+
+
+def _long_file(tmp_path: Path) -> Path:
+    """A person's reply first, then 120 filler records: about 135 KiB, nine chunks."""
+    path = _write(tmp_path, [_json(_text("user", "Use format A."))] + [_filler()] * 120)
+    assert path.stat().st_size > 8 * CHUNK
+    return path
+
+
+class _Counting:
+    """A file handle that records the size of every ``read`` call."""
+
+    def __init__(self, handle, log: list[int]):
+        self._handle, self._log = handle, log
+
+    def __enter__(self):
+        return self
+
+    def __exit__(self, *exc):
+        self._handle.close()
+
+    def read(self, *args):
+        data = self._handle.read(*args)
+        self._log.append(len(data))
+        return data
+
+    def __getattr__(self, name):
+        return getattr(self._handle, name)
+
+
+@pytest.fixture
+def limits(monkeypatch):
+    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", TAIL)
+    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", CHUNK)
+    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", CAP)
+
+
+@pytest.fixture
+def reads(monkeypatch):
+    """The size of each ``read`` call the transcript reader makes."""
+    log: list[int] = []
+    real = builtins.open
+    monkeypatch.setattr(
+        probes,
+        "open",
+        lambda path, mode="r": _Counting(real(path, mode), log),
+        raising=False,
+    )
+    return log
+
+
+def test_a_reply_in_the_last_chunk_of_a_large_file_is_read_in_one_chunk(
+    tmp_path, limits, reads
+):
+    lines = [_filler()] * 100 + [_json(_text("user", "Use format A."))]
+    path = _write(tmp_path, lines)
+    assert path.stat().st_size > TAIL
+
+    tail = read_transcript_tail(path)
+
+    assert reads == [CHUNK]
+    assert (tail.tail_complete, tail.ask_coverage_unknown) == (False, False)
+
+
+def test_a_file_up_to_the_tail_is_still_read_whole(tmp_path, limits, reads):
+    """Decision D1: up to ``TRANSCRIPT_TAIL`` the file is read whole, as before the change."""
+    first = _text("assistant", "first", ts="2026-12-02T08:00:00.000Z")
+    lines = [_json(first)] + [_filler()] * 30 + [_json(_text("user", "go"))]
+    path = _write(tmp_path, lines)
+    size = path.stat().st_size
+    assert size < TAIL
+
+    tail = read_transcript_tail(path)
+
+    assert reads == [size]
+    assert tail.tail_complete is True
+    assert tail.first_record_ts == datetime(2026, 12, 2, 8, 0, tzinfo=timezone.utc)
+
+
+def test_a_record_larger_than_a_chunk_across_chunk_boundaries_is_parsed_whole(
+    tmp_path, limits, reads
+):
+    big = _text("assistant", "x" * 40_000 + "\n\nDECISION NEEDED: big?")
+    lines = (
+        [_filler()] * 30
+        + [_json(_text("user", "Use format A."))]
+        + [_json(big)]
+        + [_filler()] * 10
+    )
+    path = _write(tmp_path, lines)
+    assert path.stat().st_size > TAIL
+
+    tail = read_transcript_tail(path)
+
+    assert len(reads) >= 3  # the record spans at least two chunk boundaries
+    assert [a.question for a in tail.asks] == ["big?"]
+    assert tail.last_record_ts is not None
+    assert tail.ask_coverage_unknown is False
+
+
+def test_each_chunk_is_parsed_once_and_never_again_with_the_later_ones(
+    tmp_path, limits, reads, monkeypatch
+):
+    path = _long_file(tmp_path)
+    calls: list[int] = []
+    real = probes._json_or_none
+    monkeypatch.setattr(
+        probes, "_json_or_none", lambda text: (calls.append(1), real(text))[1]
+    )
+
+    tail = read_transcript_tail(path)
+
+    lines = len(path.read_text(encoding="utf-8").splitlines())
+    assert tail.tail_complete is True and len(reads) >= 4
+    # once in the loop, once in the final parse; a loop that parsed the earlier chunks again
+    # on every chunk would pass about 4 times the lines here
+    assert len(calls) <= 2 * lines + len(reads)
+
+
+def test_the_records_of_a_chunk_are_asked_about_once_not_all_read_so_far(
+    tmp_path, limits, reads, monkeypatch
+):
+    path = _long_file(tmp_path)
+    asked: list[int] = []
+    real = probes.has_human_reply
+    monkeypatch.setattr(
+        probes,
+        "has_human_reply",
+        lambda records: (asked.append(len(records)), real(records))[1],
+    )
+
+    read_transcript_tail(path)
+
+    records = len(path.read_text(encoding="utf-8").splitlines())
+    assert len(reads) >= 4
+    assert sum(asked) <= 2 * records  # once in the loop, once in the final parse
+
+
+def test_a_reply_that_is_the_first_whole_line_after_a_chunk_boundary_is_kept(
+    tmp_path, limits, reads
+):
+    reply = _json(_text("user", "Use format A."))
+    filler = _filler()
+    after, size = [reply], len(reply)
+    while size + len(filler) < CHUNK:  # the last chunk then starts inside a filler line
+        after.append(filler)
+        size += len(filler)
+    path = _write(tmp_path, [filler] * 60 + after)
+    assert path.stat().st_size > TAIL
+
+    tail = read_transcript_tail(path)
+
+    assert reads == [
+        CHUNK
+    ]  # the reply was found in the first chunk, not lost to the drop
+    assert (tail.tail_complete, tail.ask_coverage_unknown) == (False, False)
+
+
+def test_a_reply_with_a_raw_line_separator_is_seen_alike_by_the_loop_and_the_final_parse(
+    tmp_path, limits
+):
+    """INV-002: both split with ``splitlines``, which cuts the reply at U+2028 and loses it."""
+    reply = json.dumps(_text("user", "Use format A."), ensure_ascii=False) + "\n"
+    assert " " in reply
+    path = _write(tmp_path, [_filler()] * 20 + [reply] + [_filler()] * 120)
+
+    tail = read_transcript_tail(path)
+
+    assert (
+        tail.tail_complete is True
+    )  # no reply was seen, so the read went on to byte 0
+    assert tail.ask_coverage_unknown is False
+
+
+def test_an_empty_file_a_one_chunk_file_and_a_one_record_file(
+    tmp_path, limits, reads, monkeypatch
+):
+    empty = _write(tmp_path, [], name="empty.jsonl")
+    tail = read_transcript_tail(empty)
+    assert (tail.tail_complete, tail.readable, tail.asks) == (True, False, ())
+
+    one = _write(tmp_path, [_json(_text("user", "hi"))], name="one.jsonl")
+    tail = read_transcript_tail(one)
+    assert (tail.tail_complete, tail.readable) == (True, True)
+
+    monkeypatch.setattr(
+        probes, "TRANSCRIPT_TAIL", CHUNK // 2
+    )  # one chunk, read backward
+    base = len(_filler(0))
+    exact = _write(tmp_path, [_filler(CHUNK - base)], name="exact.jsonl")
+    assert exact.stat().st_size == CHUNK
+    reads.clear()
+    tail = read_transcript_tail(exact)
+    assert reads == [CHUNK]
+    assert (tail.tail_complete, tail.readable) == (True, True)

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
