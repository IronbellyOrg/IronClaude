34d38789e516ed1fb296b2b922eacaa906058268
Review one task for spec compliance.

Task brief: ## Task 4: Make a hit bound a named outcome: the byte cap and the time budget

Depends on: Task 3

In `src/superclaude/cli/sweep/probes.py`, handle the two bounds so neither reads as complete. Byte cap: when the loop reaches `TRANSCRIPT_SCAN_CAP` without a person's reply, `_transcript` returns the tail as it does today (`ask_coverage_unknown` True when the tail is readable); for a file above `TRANSCRIPT_TAIL` with no budget reason the cap is the only bound that can stop the read before byte 0, so `_read_transcripts` (the loop that records `transcript <path>` rows) adds, for a tail that is unknown or (N2) not readable and not complete (a last record larger than the cap leaves no readable record, so `ask_coverage_unknown` is False), an `unscanned` `SourceCoverage` whose name starts with `claude project ` and names the file, with a reason that says "scan cap" and the bytes read. It must not be named `transcript <path>`: `_source_flags` in `src/superclaude/cli/sweep/classify.py` turns an `unscanned` row of that name into NOTE_TRANSCRIPT_UNREADABLE and would change that session's classification, while `ASK_SOURCE_PREFIXES` in `src/superclaude/cli/sweep/report.py` already lists `claude project ` as an ask source. Time budget: the loop tests `budget.spent()` between chunks, only when a budget was given (`read_transcript_tail` passes none). A spent budget ends the read with a private exception that is caught inside `_transcript` in both places the read runs, the `_stable` call and the re-read of the `except ReadFailed` branch, and returns `unreadable(mtime, _unscanned(budget.budget_reason()))`, the same text as the skipped-file row (the "unscanned: " prefix stripped once; N5); so a budget stop is never raised out of that branch, and a file that changes on every read is read three times (two tries in `_stable`, one more in the `except ReadFailed` branch), so the bound is per file: at most 3 x the cap, and the budget (INV-001). Add tests in `tests/sweep/test_probes_allowlist.py` with the `FakeClock` and `clock` fixtures used by `test_a_spent_time_budget_skips_every_transcript_and_records_each_as_unscanned`.

Acceptance criteria:
- A test shows that a file larger than the cap with no person's reply gives `ask_coverage_unknown` True and a source row starting `claude project ` whose reason contains "scan cap", that `classify._source_flags` returns no note for that transcript, and that `report` treats the scan as incomplete.
- A file of exactly `TRANSCRIPT_SCAN_CAP` bytes with no reply reaches byte 0 (`tail_complete` True, no cap row), and a file of cap plus one byte gives the cap row; the last chunk never makes the bytes read pass the cap.
- A test with a file above the patched `TRANSCRIPT_TAIL` whose last record is larger than the patched `TRANSCRIPT_SCAN_CAP` gives the cap row and `complete` False (N2).
- A test shows that when the budget is spent after the first chunk, `_read_transcripts` records an `unscanned` `transcript <path>` row whose reason equals the skipped-file row's reason exactly (N5), the file is read once, and the scan is incomplete.
- A test shows that when a file changes during the read and the budget is already spent, `_transcript` returns the unreadable tail with the budget reason instead of raising, and the file is read at most twice (one try in `_stable`, which does not retry on a spent budget, plus the re-read of the `except ReadFailed` branch) with at most 2 x the cap in all; the three-read, 3 x the cap bound holds only when no budget is spent (Task 5) (INV-001, F1).
- `read_transcript_tail` on a file above `TRANSCRIPT_TAIL` works with no budget (no attribute error), and `uv run pytest tests/sweep tests/asks -q` passes.

AC ids (in source order):
T4.AC1: A test shows that a file larger than the cap with no person's reply gives `ask_coverage_unknown` True and a source row starting `claude project ` whose reason contains "scan cap", that `classify._source_flags` returns no note for that transcript, and that `report` treats the scan as incomplete.
T4.AC2: A file of exactly `TRANSCRIPT_SCAN_CAP` bytes with no reply reaches byte 0 (`tail_complete` True, no cap row), and a file of cap plus one byte gives the cap row; the last chunk never makes the bytes read pass the cap.
T4.AC3: A test with a file above the patched `TRANSCRIPT_TAIL` whose last record is larger than the patched `TRANSCRIPT_SCAN_CAP` gives the cap row and `complete` False (N2).
T4.AC4: A test shows that when the budget is spent after the first chunk, `_read_transcripts` records an `unscanned` `transcript <path>` row whose reason equals the skipped-file row's reason exactly (N5), the file is read once, and the scan is incomplete.
T4.AC5: A test shows that when a file changes during the read and the budget is already spent, `_transcript` returns the unreadable tail with the budget reason instead of raising, and the file is read at most twice (one try in `_stable`, which does not retry on a spent budget, plus the re-read of the `except ReadFailed` branch) with at most 2 x the cap in all; the three-read, 3 x the cap bound holds only when no budget is spent (Task 5) (INV-001, F1).
T4.AC6: `read_transcript_tail` on a file above `TRANSCRIPT_TAIL` works with no budget (no attribute error), and `uv run pytest tests/sweep tests/asks -q` passes.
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
Start sha: 34d38789e516ed1fb296b2b922eacaa906058268
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index da4c8aef0..c27834fae 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -984,7 +984,13 @@ def _tail_from_bytes(
     )
 
 
-def _read_backward(handle: BinaryIO, size: int) -> tuple[bytes, bool]:
+class _BudgetSpent(Exception):
+    """The sweep's time budget ran out between two chunks of one transcript read."""
+
+
+def _read_backward(
+    handle: BinaryIO, size: int, budget: Budget | None = None
+) -> tuple[bytes, bool]:
     """The end of a ``size``-byte transcript, read back in chunks to a person's reply.
 
     Goes back one ``TRANSCRIPT_CHUNK`` at a time and stops at the first chunk that holds a
@@ -992,12 +998,15 @@ def _read_backward(handle: BinaryIO, size: int) -> tuple[bytes, bool]:
     partial line at a chunk's start is carried into the next earlier chunk and never parsed
     alone, and the first partial line of the data returned is dropped, as a cut read always
     did. Lines are split with ``str.splitlines`` like ``_tail_from_bytes``, so both agree on
-    every record. Only the new chunk's lines are parsed and asked about each time.
+    every record. Only the new chunk's lines are parsed and asked about each time. A spent
+    ``budget`` (when one is given) ends the read with ``_BudgetSpent`` before the next chunk.
     """
     wholes: list[bytes] = []  # whole lines of each chunk read, latest chunk first
     carry = b""  # the partial first line of the chunks read so far, with its newline
     pos, used = size, 0
     while pos > 0 and used < TRANSCRIPT_SCAN_CAP:
+        if budget is not None and budget.spent():
+            raise _BudgetSpent
         n = min(TRANSCRIPT_CHUNK, pos, TRANSCRIPT_SCAN_CAP - used)
         pos -= n
         used += n
@@ -1048,18 +1057,27 @@ def _transcript(
         size = os.stat(path).st_size
         with open(path, "rb") as handle:
             if size > TRANSCRIPT_TAIL:
-                data, complete = _read_backward(handle, size)
+                data, complete = _read_backward(handle, size, budget)
                 # The session start a cut read cannot give; a read that reached byte 0 has it.
                 return data, complete, (None if complete else _head_start(handle))
             return handle.read(), True, None
 
+    def budget_stop() -> tuple[TranscriptTail, str]:
+        # Only a given budget raises _BudgetSpent. The reason is the skipped-file row's text.
+        assert budget is not None
+        return unreadable(mtime, _unscanned(budget.budget_reason()) or "")
+
     try:
         result = _stable(path, read, budget)
         reason = None
+    except _BudgetSpent:
+        return budget_stop()
     except ReadFailed as exc:
         reason = str(exc)
         try:  # keep the last read so the row still has data; the reason forces could not determine
             result = read()
+        except _BudgetSpent:  # never raised out of this branch
+            return budget_stop()
         except OSError:
             return unreadable(mtime, "transcript not readable")
     except OSError:
@@ -2412,4 +2430,20 @@ def _read_transcripts(
                 sources.append(
                     SourceCoverage(f"transcript {path}", "unscanned", None, reason)
                 )
+            elif not tail.tail_complete and (
+                tail.ask_coverage_unknown or not tail.readable
+            ):
+                # Issue 1142: a file above TRANSCRIPT_TAIL read back to the byte cap with no
+                # person's reply (or, when its last record is larger than the cap, with no
+                # readable record at all) is a named outcome, never silent. The row is named
+                # `claude project ...`, not `transcript ...`, so classify.py adds no unreadable
+                # note, and report.ASK_SOURCE_PREFIXES still makes the ask scan incomplete.
+                sources.append(
+                    SourceCoverage(
+                        f"{name} {file_name}",
+                        "unscanned",
+                        None,
+                        f"scan cap: {TRANSCRIPT_SCAN_CAP} bytes read without a person's reply",
+                    )
+                )
     return tuple(tails.values())
diff --git a/tests/sweep/conftest.py b/tests/sweep/conftest.py
index 618280b92..89798946a 100644
--- a/tests/sweep/conftest.py
+++ b/tests/sweep/conftest.py
@@ -362,3 +362,42 @@ def sweep_root(tmp_path, sweep_home) -> SweepRoot:
     return SweepRoot(
         root=root, home=sweep_home.home, state=sweep_home.state, base=tmp_path
     )
+
+
+class _CountingFile:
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
+def reads(monkeypatch) -> list[int]:
+    """The size of each ``read`` call the sweep reader makes through ``probes.open``."""
+    import builtins
+
+    from superclaude.cli.sweep import probes
+
+    log: list[int] = []
+    real = builtins.open
+    monkeypatch.setattr(
+        probes,
+        "open",
+        lambda path, mode="r": _CountingFile(real(path, mode), log),
+        raising=False,
+    )
+    return log
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 5544c80d1..6ca703a27 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -3498,6 +3498,144 @@ def test_every_transcript_is_read_while_the_budget_holds_or_is_absent(
     assert not any(s.name.startswith("transcript ") for s in sources)
 
 
+# --- A hit bound is a named outcome: the byte cap and the time budget (issue 1142) -----------
+
+
+@pytest.fixture
+def scan_limits(monkeypatch):
+    """Tail window 64 KiB, chunk 16 KiB, scan cap 256 KiB: long files stay a few hundred KiB."""
+    monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", 64 * KIB)
+    monkeypatch.setattr(probes, "TRANSCRIPT_CHUNK", 16 * KIB)
+    monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", 256 * KIB)
+
+
+def _no_reply_records(count: int) -> bytes:
+    """``count`` records of about 1 KB each, none of them a person's reply."""
+    return b"".join(_record("2026-11-08T08:00:00Z", pad=1000) for _ in range(count))
+
+
+def _ask_coverage(sources: list) -> dict:
+    return report._ask_coverage(SimpleNamespace(rows=(), sources=tuple(sources)))
+
+
+def _cap_rows(sources: list) -> list:
+    return [s for s in sources if "scan cap" in (s.unscanned or "")]
+
+
+def test_a_file_over_the_cap_with_no_reply_is_a_named_scan_cap_row(
+    sweep_root, scan_limits
+):
+    from superclaude.cli.sweep.classify import _source_flags
+
+    path = sweep_root.transcript(raw=_no_reply_records(300))  # over 256 KiB
+    sources: list = []
+
+    (tail,) = probes._read_transcripts((sweep_root.root,), sources, None)
+
+    assert tail.ask_coverage_unknown is True
+    (row,) = _cap_rows(sources)
+    assert row.name.startswith("claude project ") and row.name.endswith(path.name)
+    assert row.coverage == "unscanned"
+    assert not any(s.name == f"transcript {path}" for s in sources)
+    assert _source_flags(tuple(sources), None, path) == ()  # no unreadable note
+    coverage = _ask_coverage(sources)
+    assert coverage["complete"] is False
+    assert coverage["unscanned_sources"] == [report.sanitize(row.name)]
+
+
+@pytest.mark.parametrize(
+    ("delta", "cap_row"), [(0, False), (1, True)], ids=["exactly-the-cap", "cap-plus-1"]
+)
+def test_the_scan_cap_boundary_and_the_bytes_read(
+    sweep_root, scan_limits, reads, delta, cap_row
+):
+    sweep_root.transcript(raw=_transcript_bytes(256 * KIB + delta))
+    sources: list = []
+
+    (tail,) = probes._read_transcripts((sweep_root.root,), sources, None)
+
+    assert bool(_cap_rows(sources)) is cap_row
+    assert tail.tail_complete is (not cap_row)  # exactly the cap reaches byte 0
+    assert sum(reads) == 256 * KIB  # the last chunk is clipped: never past the cap
+
+
+def test_a_last_record_larger_than_the_cap_leaves_no_record_and_a_cap_row(
+    sweep_root, scan_limits
+):
+    raw = _record("2026-11-08T07:00:00Z") + _record(
+        "2026-11-08T08:00:00Z", pad=270 * KIB
+    )
+    sweep_root.transcript(raw=raw)
+    sources: list = []
+
+    (tail,) = probes._read_transcripts((sweep_root.root,), sources, None)
+
+    assert (tail.readable, tail.tail_complete) == (False, False)
+    assert tail.ask_coverage_unknown is False  # no record: the flag cannot say it
+    assert len(_cap_rows(sources)) == 1
+    assert _ask_coverage(sources)["complete"] is False
+
+
+def test_a_budget_spent_after_the_first_chunk_ends_the_read_with_the_budget_row(
+    sweep_root, scan_limits, reads, clock, monkeypatch
+):
+    path = sweep_root.transcript(raw=_no_reply_records(300))
+    budget = probes.Budget(clock=clock)
+
+    def spend(
+        records,
+    ):  # runs after the first chunk: the budget is gone before the second
+        clock.advance(100.0)
+        return False
+
+    monkeypatch.setattr(probes, "has_human_reply", spend)
+    sources: list = []
+
+    (tail,) = probes._read_transcripts((sweep_root.root,), sources, budget)
+
+    assert reads == [16 * KIB]  # the file was read once, one chunk
+    assert tail.readable is False
+    (row,) = [s for s in sources if s.name == f"transcript {path}"]
+    assert row.coverage == "unscanned"
+    assert row.unscanned == probes._unscanned(budget.budget_reason())
+    assert row.unscanned == "time budget reached (90 s)"  # the skipped-file row's text
+    assert not _cap_rows(sources)
+    assert _ask_coverage(sources)["complete"] is False
+
+
+def test_a_file_that_changes_while_the_budget_is_spent_is_not_raised_out_and_read_twice_at_most(
+    sweep_root, scan_limits, reads, clock, monkeypatch
+):
+    reply = {
+        "type": "user",
+        "uuid": "u-1",
+        "sessionId": "s1",
+        "timestamp": "2026-11-08T08:00:00Z",
+        "message": {"role": "user", "content": [{"type": "text", "text": "Use A."}]},
+    }
+    raw = _no_reply_records(100) + (json.dumps(reply) + "\n").encode("utf-8")
+    path = sweep_root.transcript(raw=raw)  # over 64 KiB, the reply in the last chunk
+    budget = probes.Budget(clock=clock)
+    keys: list = []
+
+    def changing_key(
+        _path,
+    ):  # the file differs after the first read, and the budget is gone
+        keys.append(1)
+        if len(keys) == 2:
+            clock.advance(100.0)
+        return (len(keys), len(keys))
+
+    monkeypatch.setattr(probes, "_stat_key", changing_key)
+
+    tail, reason = probes._transcript(path, None, budget)
+
+    assert reason == "time budget reached (90 s)"
+    assert tail.readable is False
+    assert 1 <= len(reads) <= 2  # one try in _stable, at most one re-read
+    assert sum(reads) <= 2 * 256 * KIB
+
+
 def _cut_transcript() -> bytes:
     """A record with no timestamp, then A (07:00:00Z, 100 KiB); the tail starts at B (08:00:00Z)."""
     untimed = b'{"type":"custom-title","customTitle":"t","sessionId":"s1"}\n'
diff --git a/tests/sweep/test_transcript_backward.py b/tests/sweep/test_transcript_backward.py
index 7d007ce95..973669192 100644
--- a/tests/sweep/test_transcript_backward.py
+++ b/tests/sweep/test_transcript_backward.py
@@ -6,7 +6,6 @@ larger than a few hundred KiB; ``test_byte_limits_are_pinned`` pins the real val
 
 from __future__ import annotations
 
-import builtins
 import itertools
 import json
 from datetime import datetime, timezone
@@ -60,27 +59,6 @@ def _long_file(tmp_path: Path) -> Path:
     return path
 
 
-class _Counting:
-    """A file handle that records the size of every ``read`` call."""
-
-    def __init__(self, handle, log: list[int]):
-        self._handle, self._log = handle, log
-
-    def __enter__(self):
-        return self
-
-    def __exit__(self, *exc):
-        self._handle.close()
-
-    def read(self, *args):
-        data = self._handle.read(*args)
-        self._log.append(len(data))
-        return data
-
-    def __getattr__(self, name):
-        return getattr(self._handle, name)
-
-
 @pytest.fixture
 def limits(monkeypatch):
     monkeypatch.setattr(probes, "TRANSCRIPT_TAIL", TAIL)
@@ -88,20 +66,6 @@ def limits(monkeypatch):
     monkeypatch.setattr(probes, "TRANSCRIPT_SCAN_CAP", CAP)
 
 
-@pytest.fixture
-def reads(monkeypatch):
-    """The size of each ``read`` call the transcript reader makes."""
-    log: list[int] = []
-    real = builtins.open
-    monkeypatch.setattr(
-        probes,
-        "open",
-        lambda path, mode="r": _Counting(real(path, mode), log),
-        raising=False,
-    )
-    return log
-
-
 def test_a_reply_in_the_last_chunk_of_a_large_file_is_read_in_one_chunk(
     tmp_path, limits, reads
 ):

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
