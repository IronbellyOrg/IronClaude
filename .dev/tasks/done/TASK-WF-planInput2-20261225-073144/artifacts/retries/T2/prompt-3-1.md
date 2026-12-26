6fda5b3b6fad9366c292082c93c9af68fe0b3df6
Review one task for spec compliance.

Task brief: 
## Task 2: Read the current run of request records from session logs and helper logs

Depends on: Task 1

Covers: REQ-1264001, REQ-1264005

In `src/superclaude/cli/sweep/models.py` add a frozen dataclass `RequestRun` (the log's file name, the timestamp of the first and of the newest request record of the current run, and the count) and two fields with defaults on `TranscriptTail` (`models.py:285`): `request_run` (None when the current run is empty) and `helper_request_runs` (a tuple, one `RequestRun` per helper log whose current run is not empty). In `_tail_from_bytes` (`src/superclaude/cli/sweep/probes.py:1282`) fill `request_run` in the pass that already walks the records, with the run rule of the Constraints. This is a rule of its own and does not call `has_human_reply` or the ask detection, which ignore interrupt notices and nudges. Only the fixed fields named in the Constraints are read. One limit, stated in the report section of Task 3: a run whose first record lies before the bytes the sweep read (a log above `TRANSCRIPT_TAIL`, 4 MiB, is read from its end) looks younger than it is.

For helper logs, only helper logs modified inside the sweep's own window (the `window` value the sweep report already prints) are candidates; older ones are outside the scan and are neither read nor counted. Candidates are the `agent-*.jsonl` files directly in `subagents/` and in each folder `subagents/workflows/<name>/` (one fixed level, never following a symlink), listed by a new function beside `_helper_logs` (`probes.py:1408`), whose existing caller (`probes.py:1485`) stays unchanged; a listing that fails (returns None) lists `helper logs` as unscanned with the reason `listing failed`. Of the candidates, the 20 most recently modified are read (ties broken by file name, ascending), each at most its last 64 KiB, inside the sweep's existing `Budget` (`probes.py:204`), never following a symlink. Candidates beyond the 20, and candidates the Budget did not reach, are counted across the whole scan, and when the count is above zero the sweep result holds one `helper logs` row in the existing `SourceCoverage` list (`models.py:433`), with the total count in `coverage` and a fixed reason without a number in `unscanned`, so incomplete discovery shows in the report and is never counted as coverage (M-04). A failed listing uses that same one row, and `listing failed` is then its reason (M-04). Sessions with no Orca worker record (sessions a person started and coordinators) are read the same way; this task changes no discovery rule and no allowlist.

Acceptance criteria:
- `tests/sweep/test_api_retry.py` parses `tests/skills/fixtures/api_retry_hang/silent-session.jsonl` and gets a `RequestRun` whose count is 8 and whose first and newest timestamps equal the first and last `api-request` record of the file; `error-session.jsonl` and `slow-session.jsonl` of the same folder both give `request_run` None, because an assistant record follows their last request record.
- One named test each shows the run is emptied by: a reply, a `<synthetic>` assistant notice, a tool result (a `user` record), an interrupt notice, a typed `continue`; that a record with `isSidechain` true does not empty it in a session log; that a request record more than 420 seconds after the one before starts the run anew with count 1; that records of other types between two request records leave the run unchanged; and that a request record without a parseable timestamp is not counted.
- A test with 21 candidate helper logs shows which 20 are read (the newest by modification time), that the result lists `helper logs` as unscanned with count 1 in `coverage`, and that a helper log older than the window is neither read nor counted (M-04). One test each covers a log in a workflow folder and a failed listing.
- The single call site of `_tail_from_bytes` (`probes.py:1483`) and every existing construction of `TranscriptTail` still work unchanged; `tests/sweep/test_transcript_backward.py`, `tests/sweep/test_turn_end.py`, `tests/sweep/test_readonly.py` and `tests/sweep/test_probes_allowlist.py` pass without edits.
- `ALLOWED_ORCA` and `ALLOWED_GIT` in `probes.py` are byte-identical to their state before this task.
(AC ids: T2.AC1..ACn, one per bullet under Acceptance criteria, in order.)
Global constraints: 
## Constraints

- This plan replaces the plan of package `TASK-WF-issueSummary-20261225-040844`. The section "Hang test of 2026-12-25 and the Decide answer" in `./source.md` says why: Claude Code 2.1.358 writes no retry record for the reproduced hangs, so detection counts `api-request` records instead.
- Detection and reporting only. No task presses Escape, types into a terminal, starts a Claude Code process, adds an engine job, or changes a line of `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` or `src/superclaude/commands/coordinator.md`. The three owner questions (may a program press Escape in a busy session; are sessions a person started acted on or only reported; who sends) stay open and gate nothing in this plan. The coordinator wrote on 2026-12-25 (message msg_e312fe604157): "Build no sender and change no rule until his answers arrive, which I send you word for word."
- Detection is read-only and lives in the existing sweep job. It adds no terminal read, no terminal send and no new entry to `ALLOWED_ORCA` or `ALLOWED_GIT` in `src/superclaude/cli/sweep/probes.py` or to the observer in `src/superclaude/cli/observe/adapter.py`.
- Session logs are untrusted. Detection reads only these fixed fields of a record: `type`, `timestamp`, `sessionId`, `isSidechain`, and `message.model` of an assistant record. No message text, error text or request content is read or stored.
- Words used below. A request record is a log record whose `type` is `api-request` and whose `timestamp` parses. A record ends a run when its `type` is `assistant` or `user`, whatever it holds (a real answer, the error notice Claude Code writes as an assistant record with model `<synthetic>`, a tool result, an interrupt notice, a typed nudge); in a session log a record with `isSidechain` true ends nothing, in a helper log every such record counts. The current run of a log is the request records after the newest record that ends a run, cut again at every gap longer than `REQUEST_GAP_MAX_S` (420 seconds): a request record that follows the one before it by more than that starts the run anew with itself as the first record. A reply is an assistant record whose `message.model` is not `<synthetic>`.
- The numbers come from measurements: attempts of a never-answered request are 305 to 341 seconds apart; a read-only recount that reads whole lines (`.dev/reflect/pre-issue1264-20261225063817/artifacts/f3-recount.txt`) gave 9 marks and 0 false marks under the rule below (M-01). Task 1 reruns the count, and its outputs are the figures of record (M-01).
- A mark is a request to look, never proof that a session needs help: 4 of the 9 marked loops got a real reply by themselves after 15 to 24 minutes.
- `.dev/tasks/` is always staged. The tests named in each task are run with `uv run pytest <file>`; the full suite, `make lint` and `make verify-sync` run once before the commit.
Start sha: 6fda5b3b6fad9366c292082c93c9af68fe0b3df6
Diff against the start snapshot: 
git diff 6fda5b3b6fad9366c292082c93c9af68fe0b3df6 <snapshot of the working tree, untracked files included> -- <the files this task touched>. Files are under /home/coder/workspaces/worktrees/IronClaude/issue-1264/ ; read the current files at their absolute paths.

diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index eeb3fef28..0ac811d21 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -281,6 +281,23 @@ class AskEvidence:
     fields: dict | None = field(default=None, compare=False, hash=False)
 
 
+# Issue 1264: attempts of a never-answered model request were 305 to 341 seconds apart in the
+# hang capture; a longer gap between two request records starts a new run.
+REQUEST_GAP_MAX_S = 420
+
+
+@dataclass(frozen=True)
+class RequestRun:
+    """The current run of ``api-request`` records of one log (issue 1264): the request records
+    after the newest ``assistant`` or ``user`` record, cut again at every gap longer than
+    ``REQUEST_GAP_MAX_S``."""
+
+    log: str  # file name of the log
+    first_ts: datetime
+    newest_ts: datetime
+    count: int
+
+
 @dataclass(frozen=True)
 class TranscriptTail:
     path: Path
@@ -319,6 +336,10 @@ class TranscriptTail:
     # Issue 1699: time of the reply that ended the last turn, set only when the log shows nothing
     # left that would wake the session (no pending job, wakeup, cron or ``worker-start``).
     turn_ended_ts: datetime | None = None
+    # Issue 1264: the current run of request records of this log (None when it is empty), and one
+    # per helper log read whose current run is not empty.
+    request_run: RequestRun | None = None
+    helper_request_runs: tuple[RequestRun, ...] = ()
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 5cbbf2cae..49c1dde72 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -41,6 +41,7 @@ from .models import (
     QUIET_AFTER_S,
     RECEIPT_FILE,
     RECEIPT_KEYS,
+    REQUEST_GAP_MAX_S,
     RUN_CONTRACTS_DIR,
     SCAN_CAP_REASON,
     SHOW_CAP_REASON,
@@ -50,6 +51,7 @@ from .models import (
     ContractRecord,
     OrcaObservation,
     PackageRecord,
+    RequestRun,
     SourceCoverage,
     StatusParse,
     SweepContext,
@@ -135,6 +137,13 @@ LEDGER_SPLIT = 512 * 1024  # proposed (DESIGN 17 open item 19)
 # A transcript up to 4 MiB is read whole (was 256 KiB, issue 1142): a current session starts with
 # about 1 MB of fixed records, so a smaller window cut every short session and hid its human reply.
 TRANSCRIPT_TAIL = 4 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
+# Issue 1264: helper logs read for request runs per session, the bytes read from the end of
+# each, and the one row that says some were not read.
+HELPER_RUN_LOGS = 20
+HELPER_RUN_TAIL = 64 * 1024
+HELPER_RUN_SOURCE = "helper logs"
+HELPER_RUN_UNREAD = "not all helper logs in the window were read"
+HELPER_RUN_UNLISTED = "listing failed"
 # A larger transcript is read backward from its end in chunks of this size, stopping at the first
 # chunk that holds a person's reply, at byte 0, or after TRANSCRIPT_SCAN_CAP bytes (issue 1142).
 TRANSCRIPT_CHUNK = 1 * 1024 * 1024  # proposed, to be measured
@@ -1279,6 +1288,59 @@ def _turn_end_confirmed(
     return None if pending - over else ended
 
 
+class _RequestRunTracker:
+    """The current run of request records of one log (issue 1264), fed record by record.
+
+    A rule of its own: every ``assistant`` or ``user`` record ends the run, whatever it holds.
+    Only ``type``, ``timestamp`` and ``isSidechain`` are read. In a session log a record with
+    ``isSidechain`` true ends nothing; in a helper log every such record counts.
+    """
+
+    def __init__(self, helper: bool = False) -> None:
+        self._helper = helper
+        self._first: datetime | None = None
+        self._newest: datetime | None = None
+        self._count = 0
+
+    def feed(self, record: dict) -> None:
+        kind = record.get("type")
+        if kind in ("assistant", "user"):
+            if self._helper or record.get("isSidechain") is not True:
+                self._first = self._newest = None
+                self._count = 0
+        elif kind == "api-request":
+            ts = parse_time(record.get("timestamp"))
+            if ts is None:
+                return
+            if (
+                self._newest is None
+                or (ts - self._newest).total_seconds() > REQUEST_GAP_MAX_S
+            ):
+                self._first, self._count = ts, 0
+            self._newest = ts
+            self._count += 1
+
+    def run(self, log: str) -> RequestRun | None:
+        if self._first is None or self._newest is None:
+            return None
+        return RequestRun(log, self._first, self._newest, self._count)
+
+
+def _log_pieces(text: str) -> Iterator[tuple[str, object]]:
+    """Each ``str.splitlines`` piece of ``text``; before the pieces of a cut record, that record.
+
+    The ask scan keeps ``str.splitlines`` (INV-002, ``tests/sweep/test_transcript_backward.py``),
+    which cuts a record at a raw U+2028, U+2029 or U+0085 so that no piece parses. The request
+    run rule (issue 1264) reads such a record whole: only a newline ends a record.
+    """
+    for whole in text.split("\n"):
+        pieces = whole.splitlines()
+        if len(pieces) > 1:
+            yield "", _json_or_none(whole)
+        for piece in pieces:
+            yield piece, None
+
+
 def _tail_from_bytes(
     path: Path,
     data: bytes,
@@ -1291,13 +1353,17 @@ def _tail_from_bytes(
     session_id: str | None = None
     last_ts: datetime | None = None
     reply_ts: datetime | None = None
-    for line in data.decode("utf-8", "replace").splitlines():
+    requests = _RequestRunTracker()
+    for line, cut_record in _log_pieces(data.decode("utf-8", "replace")):
+        if isinstance(cut_record, dict):
+            requests.feed(cut_record)
         if not line.strip():
             continue
         record = _json_or_none(line)
         if not isinstance(record, dict):
             continue  # a last line cut mid-object, or not an object
         parsed.append(record)
+        requests.feed(record)
         ts = parse_time(record.get("timestamp"))
         sid = record.get("sessionId")
         if ts is not None:
@@ -1331,6 +1397,7 @@ def _tail_from_bytes(
         # from the records read here only: ``_transcript`` confirms it against the whole log
         # and the helper logs
         turn_ended_ts=_turn_end(parsed)[0] if readable else None,
+        request_run=requests.run(path.name) if readable else None,
     )
 
 
@@ -1428,6 +1495,105 @@ def _helper_logs(path: Path, root: Path | None) -> tuple[Path, ...] | None:
         return None
 
 
+def _helper_run_logs(
+    path: Path, root: Path | None, since: datetime
+) -> list[tuple[float, Path]] | None:
+    """The session's helper logs modified at or after ``since``, with their times (issue 1264).
+
+    ``agent-*.jsonl`` directly in ``subagents/`` and in each ``subagents/workflows/<name>/``:
+    one fixed level, listed and not opened here, no symlink followed. None when a folder is
+    there but cannot be listed safely.
+    """
+    session = path.parent / path.stem
+    folder = session / "subagents"
+    found: list[tuple[float, Path]] = []
+
+    def scan_into(where: Path) -> None:
+        with os.scandir(where) as scan:
+            for e in scan:
+                if not (e.name.startswith("agent-") and e.name.endswith(".jsonl")):
+                    continue
+                try:
+                    if not e.is_file(follow_symlinks=False):
+                        continue
+                    mtime = e.stat(follow_symlinks=False).st_mtime
+                except FileNotFoundError:
+                    continue  # removed during the scan: the other logs are still listed
+                if mtime >= since.timestamp():
+                    found.append((mtime, where / e.name))
+
+    try:
+        if session.is_symlink() or folder.is_symlink():
+            return None
+        _check_inside(folder, root)
+        scan_into(folder)
+        workflows = folder / "workflows"
+        if workflows.is_symlink():
+            return None
+        if workflows.is_dir():
+            with os.scandir(workflows) as scan:
+                names = sorted(e.name for e in scan if e.is_dir(follow_symlinks=False))
+            for name in names:
+                try:
+                    scan_into(workflows / name)
+                except FileNotFoundError:
+                    continue  # one workflow folder removed during the scan
+    except FileNotFoundError:
+        return found
+    except (ReadFailed, OSError, ValueError, OverflowError):
+        return None
+    return found
+
+
+def _helper_request_runs(
+    path: Path,
+    root: Path | None,
+    since: datetime,
+    budget: Budget | None,
+    read: bool = True,
+) -> tuple[tuple[RequestRun, ...], int, bool]:
+    """Request runs of the session's helper logs, the count not read, and listing failed.
+
+    Of the logs modified at or after ``since`` the ``HELPER_RUN_LOGS`` newest are read (ties by
+    file name), each at most its last ``HELPER_RUN_TAIL`` bytes, until the budget is spent.
+    ``read`` False (the session log itself was not read) lists and counts them, opening none.
+    """
+    listed = _helper_run_logs(path, root, since)
+    if listed is None:
+        return (), 0, True
+    if not read:
+        return (), len(listed), False
+    ordered = sorted(listed, key=lambda item: (-item[0], item[1].name))
+    runs: list[RequestRun] = []
+    unread = max(0, len(ordered) - HELPER_RUN_LOGS)
+    for done, (_, log) in enumerate(ordered[:HELPER_RUN_LOGS]):
+        if budget is not None and budget.spent():
+            unread += min(len(ordered), HELPER_RUN_LOGS) - done
+            break
+        try:
+            with open(log, "rb", opener=_nofollow_opener) as handle:
+                info = os.fstat(handle.fileno())
+                if not stat_codes.S_ISREG(info.st_mode):
+                    raise ReadFailed("not a regular file")
+                cut = info.st_size > HELPER_RUN_TAIL
+                if cut:
+                    handle.seek(info.st_size - HELPER_RUN_TAIL)
+                data = handle.read(HELPER_RUN_TAIL)
+        except (ReadFailed, OSError):
+            unread += 1
+            continue
+        lines = data.decode("utf-8", "replace").split("\n")
+        tracker = _RequestRunTracker(helper=True)
+        for line in lines[1:] if cut else lines:  # a cut read starts inside a line
+            record = _json_or_none(line) if line.strip() else None
+            if isinstance(record, dict):
+                tracker.feed(record)
+        run = tracker.run(log.name)
+        if run is not None:
+            runs.append(run)
+    return tuple(runs), unread, False
+
+
 def _transcript(
     path: Path, root: Path | None, budget: Budget | None = None
 ) -> tuple[TranscriptTail, str | None]:
@@ -2967,7 +3133,9 @@ def collect(
     transcript_paths = tuple(
         dict.fromkeys((*paths, *_worker_folders(orca_rows, scope)))
     )
-    transcripts = _read_transcripts(transcript_paths, sources, budget)
+    transcripts = _read_transcripts(
+        transcript_paths, sources, budget, since=ctx.window_start
+    )
     state_dir = Path(
         os.environ.get("XDG_STATE_HOME") or (Path.home() / ".local" / "state")
     )
@@ -3331,9 +3499,12 @@ def _read_transcripts(
     paths: tuple[Path, ...],
     sources: list[SourceCoverage],
     budget: Budget | None = None,
+    since: datetime | None = None,
 ) -> tuple[TranscriptTail, ...]:
+    """``since`` (the sweep's window start) turns on the helper log read of issue 1264."""
     home = Path.home()
     tails: dict[Path, TranscriptTail] = {}
+    helpers_unread, helpers_unlisted = 0, False
     for key in dict.fromkeys(_project_key(p) for p in paths):
         folder = home / ".claude" / "projects" / key
         name = f"claude project {key}"
@@ -3379,8 +3550,21 @@ def _read_transcripts(
                         _unscanned(budget.budget_reason()),
                     )
                 )
+                if since is not None:  # its helper logs are counted, never dropped
+                    _, unread, unlisted = _helper_request_runs(
+                        path, folder, since, budget, read=False
+                    )
+                    helpers_unread += unread
+                    helpers_unlisted = helpers_unlisted or unlisted
                 continue
             tail, reason = _transcript(path, folder, budget)
+            if since is not None:
+                runs, unread, unlisted = _helper_request_runs(
+                    path, folder, since, budget, read=tail.readable
+                )
+                tail = replace(tail, helper_request_runs=runs)
+                helpers_unread += unread
+                helpers_unlisted = helpers_unlisted or unlisted
             tails[path] = tail
             if reason is not None:  # only a problem gets its own row
                 sources.append(
@@ -3402,4 +3586,15 @@ def _read_transcripts(
                         f"{SCAN_CAP_REASON}: {TRANSCRIPT_SCAN_CAP} bytes read without a person's reply",
                     )
                 )
+    if helpers_unread or helpers_unlisted:
+        # One row for the whole scan: the count is in ``coverage`` and the reason holds no
+        # number, so the watcher's fingerprint (name and reason) does not change with the count.
+        sources.append(
+            SourceCoverage(
+                HELPER_RUN_SOURCE,
+                f"{helpers_unread} not read",
+                None,
+                HELPER_RUN_UNLISTED if helpers_unlisted else HELPER_RUN_UNREAD,
+            )
+        )
     return tuple(tails.values())
diff --git a/tests/sweep/test_api_retry.py b/tests/sweep/test_api_retry.py
new file mode 100644
index 000000000..a4f2fe42c
--- /dev/null
+++ b/tests/sweep/test_api_retry.py
@@ -0,0 +1,294 @@
+"""The current run of ``api-request`` records of a session log and its helper logs (issue 1264).
+
+The hang captures are the ones kept in ``tests/skills/fixtures/api_retry_hang/``.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+from datetime import datetime, timedelta, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.sweep import probes
+from superclaude.cli.sweep.models import REQUEST_GAP_MAX_S, RequestRun
+
+CAPTURES = Path(__file__).parents[1] / "skills" / "fixtures" / "api_retry_hang"
+T0 = datetime(2026, 12, 25, 5, 0, tzinfo=timezone.utc)
+
+
+def _record(kind: str, at_s: float | None = 0, **extra) -> dict:
+    base: dict = {"type": kind, "sessionId": "s1"}
+    if at_s is not None:
+        stamp = T0 + timedelta(seconds=at_s)
+        base["timestamp"] = stamp.strftime("%Y-%m-%dT%H:%M:%S.000Z")
+    return {**base, **extra}
+
+
+def request(at_s: float | None) -> dict:
+    return _record("api-request", at_s)
+
+
+def _run(records: list[dict], path: Path = Path("s1.jsonl")) -> RequestRun | None:
+    data = "\n".join(json.dumps(r) for r in records).encode()
+    return probes._tail_from_bytes(path, data, True, T0).request_run
+
+
+def _capture_run(name: str) -> RequestRun | None:
+    path = CAPTURES / name
+    return probes._tail_from_bytes(path, path.read_bytes(), True, T0).request_run
+
+
+def test_the_silent_capture_gives_a_run_of_eight_requests():
+    path = CAPTURES / "silent-session.jsonl"
+    stamps = [
+        probes.parse_time(json.loads(line)["timestamp"])
+        for line in path.read_text().splitlines()
+        if json.loads(line)["type"] == "api-request"
+    ]
+    assert _capture_run("silent-session.jsonl") == RequestRun(
+        "silent-session.jsonl", stamps[0], stamps[-1], 8
+    )
+
+
+@pytest.mark.parametrize("name", ["error-session.jsonl", "slow-session.jsonl"])
+def test_a_capture_whose_last_request_is_followed_by_an_assistant_record_has_no_run(
+    name,
+):
+    assert _capture_run(name) is None
+
+
+TWO = [request(0), request(300)]
+
+
+def test_a_reply_empties_the_run():
+    reply = _record("assistant", 310, message={"model": "claude-opus-5-6"})
+    assert _run([*TWO, reply]) is None
+
+
+def test_a_synthetic_assistant_notice_empties_the_run():
+    notice = _record("assistant", 310, message={"model": "<synthetic>"})
+    assert _run([*TWO, notice]) is None
+
+
+def test_a_tool_result_empties_the_run():
+    content = [{"type": "tool_result", "tool_use_id": "toolu_1"}]
+    assert _run([*TWO, _record("user", 310, message={"content": content})]) is None
+
+
+def test_an_interrupt_notice_empties_the_run():
+    content = [{"type": "text", "text": "[Request interrupted by user]"}]
+    assert _run([*TWO, _record("user", 310, message={"content": content})]) is None
+
+
+def test_a_typed_continue_empties_the_run():
+    assert _run([*TWO, _record("user", 310, message={"content": "continue"})]) is None
+
+
+def test_a_sidechain_record_does_not_empty_the_run_in_a_session_log():
+    side = _record("assistant", 310, isSidechain=True)
+    run = _run([*TWO, side, request(600)])
+    assert run is not None and run.count == 3
+
+
+def test_a_request_after_a_long_gap_starts_the_run_anew():
+    late = 300 + REQUEST_GAP_MAX_S + 1
+    run = _run([*TWO, request(late)])
+    assert run == RequestRun(
+        "s1.jsonl", T0 + timedelta(seconds=late), T0 + timedelta(seconds=late), 1
+    )
+
+
+def test_records_of_other_types_leave_the_run_unchanged():
+    between = [_record("attachment", 100), _record("system", 200), {"type": "mode"}]
+    run = _run([request(0), *between, request(300)])
+    assert run == RequestRun("s1.jsonl", T0, T0 + timedelta(seconds=300), 2)
+
+
+def test_a_request_without_a_parseable_timestamp_is_not_counted():
+    bad = _record("api-request", None, timestamp="not a time")
+    run = _run([*TWO, request(None), bad])
+    assert run is not None and run.count == 2
+
+
+# --- helper logs ---------------------------------------------------------------------------
+
+NOW = datetime(2026, 12, 25, 6, 0, tzinfo=timezone.utc)
+SINCE = NOW - timedelta(hours=24)
+
+
+@pytest.fixture
+def session(tmp_path, monkeypatch):
+    """A project folder under a fake home with one session log; returns (worktree, log)."""
+    monkeypatch.setattr(Path, "home", lambda: tmp_path)
+    worktree = tmp_path / "work"
+    folder = tmp_path / ".claude" / "projects" / probes._project_key(worktree)
+    folder.mkdir(parents=True)
+    log = folder / "s1.jsonl"
+    log.write_text(json.dumps(_record("user", 0)) + "\n")
+    return worktree, log
+
+
+def _helper(log: Path, name: str, age_s: float, sub: str = "") -> Path:
+    folder = log.parent / log.stem / "subagents" / sub
+    folder.mkdir(parents=True, exist_ok=True)
+    path = folder / name
+    path.write_text("\n".join(json.dumps(r) for r in TWO) + "\n")
+    at = (NOW - timedelta(seconds=age_s)).timestamp()
+    os.utime(path, (at, at))
+    return path
+
+
+def _read(worktree: Path):
+    sources: list = []
+    tails = probes._read_transcripts((worktree,), sources, None, since=SINCE)
+    return tails[0], [s for s in sources if s.name == "helper logs"]
+
+
+def test_the_twenty_newest_helper_logs_are_read_and_the_rest_is_counted(session):
+    worktree, log = session
+    # agent-11 is the newest and agent-10 the oldest, so the log left out is in the middle of
+    # the name order: no sort by name, in either direction, picks the same 20.
+    for i in range(21):
+        _helper(log, f"agent-{i:02d}.jsonl", age_s=60 * ((i - 11) % 21 + 1))
+    # before the window: not a candidate, so not in the count either
+    _helper(log, "agent-old.jsonl", age_s=25 * 3600)
+    tail, rows = _read(worktree)
+    assert sorted(r.log for r in tail.helper_request_runs) == [
+        f"agent-{i:02d}.jsonl" for i in range(21) if i != 10
+    ]
+    assert [(r.coverage, r.unscanned) for r in rows] == [
+        ("1 not read", "not all helper logs in the window were read")
+    ]
+
+
+def test_a_helper_log_older_than_the_window_is_neither_read_nor_counted(session):
+    worktree, log = session
+    _helper(log, "agent-old.jsonl", age_s=25 * 3600)
+    tail, rows = _read(worktree)
+    assert tail.helper_request_runs == () and rows == []
+
+
+def test_helper_logs_of_the_same_time_are_picked_by_file_name(session):
+    worktree, log = session
+    for i in range(21):
+        _helper(log, f"agent-{i:02d}.jsonl", age_s=60)
+    tail, _ = _read(worktree)
+    assert sorted(r.log for r in tail.helper_request_runs) == [
+        f"agent-{i:02d}.jsonl" for i in range(20)
+    ]
+
+
+def test_every_user_record_ends_the_run_of_a_helper_log(session):
+    worktree, log = session
+    path = _helper(log, "agent-a.jsonl", age_s=60)
+    side = _record("user", 310, isSidechain=True)
+    path.write_text("\n".join(json.dumps(r) for r in [*TWO, side]) + "\n")
+    tail, rows = _read(worktree)
+    assert tail.helper_request_runs == () and rows == []
+
+
+def test_a_helper_log_in_a_workflow_folder_is_read(session):
+    worktree, log = session
+    _helper(log, "agent-w.jsonl", age_s=60, sub="workflows/review")
+    tail, rows = _read(worktree)
+    assert tail.helper_request_runs == (
+        RequestRun("agent-w.jsonl", T0, T0 + timedelta(seconds=300), 2),
+    )
+    assert rows == []
+
+
+def test_a_failed_listing_is_one_unscanned_row(session):
+    worktree, log = session
+    (log.parent / "elsewhere").mkdir()
+    (log.parent / log.stem).mkdir()
+    (log.parent / log.stem / "subagents").symlink_to(log.parent / "elsewhere")
+    tail, rows = _read(worktree)
+    assert tail.helper_request_runs == ()
+    assert [(r.coverage, r.unscanned) for r in rows] == [
+        ("0 not read", "listing failed")
+    ]
+
+
+def test_without_a_window_no_helper_log_is_read(session):
+    worktree, log = session
+    _helper(log, "agent-a.jsonl", age_s=60)
+    sources: list = []
+    (tail,) = probes._read_transcripts((worktree,), sources, None)
+    assert tail.helper_request_runs == ()
+
+
+class _Spent:
+    def spent(self) -> bool:
+        return True
+
+    def budget_reason(self) -> str:
+        return "unscanned: time budget reached (1 s)"
+
+
+def test_helper_logs_of_a_session_log_the_budget_skipped_are_counted(session):
+    worktree, log = session
+    _helper(log, "agent-a.jsonl", age_s=60)
+    _helper(log, "agent-b.jsonl", age_s=120, sub="workflows/review")
+    sources: list = []
+    tails = probes._read_transcripts((worktree,), sources, _Spent(), since=SINCE)
+    assert tails == ()
+    assert [(s.coverage, s.unscanned) for s in sources if s.name == "helper logs"] == [
+        ("2 not read", "not all helper logs in the window were read")
+    ]
+
+
+def test_helper_logs_of_an_unreadable_session_log_are_counted_and_not_opened(session):
+    worktree, log = session
+    log.write_text("not json\n")  # no record with a timestamp and a session id
+    _helper(log, "agent-a.jsonl", age_s=60)
+    tail, rows = _read(worktree)
+    assert not tail.readable and tail.helper_request_runs == ()
+    assert [(r.coverage, r.unscanned) for r in rows] == [
+        ("1 not read", "not all helper logs in the window were read")
+    ]
+
+
+def test_a_workflow_folder_removed_during_the_listing_does_not_end_it(
+    session, monkeypatch
+):
+    worktree, log = session
+    _helper(log, "agent-a.jsonl", age_s=60, sub="workflows/a-gone")
+    _helper(log, "agent-b.jsonl", age_s=60, sub="workflows/b-kept")
+    real = os.scandir
+
+    def scandir(where):
+        if Path(where).name == "a-gone":
+            raise FileNotFoundError(where)
+        return real(where)
+
+    monkeypatch.setattr(probes.os, "scandir", scandir)
+    tail, rows = _read(worktree)
+    assert [r.log for r in tail.helper_request_runs] == ["agent-b.jsonl"]
+    assert rows == []
+
+
+@pytest.mark.parametrize("separator", ["\u2028", "\u2029", "\u0085"])
+def test_a_reply_holding_a_unicode_line_separator_still_ends_the_run(separator):
+    # Claude Code writes these characters raw inside a JSON string; only "\n" ends a record.
+    reply = _record("assistant", 60, message={"content": f"a{separator}b"})
+    data = "\n".join(
+        json.dumps(r, ensure_ascii=False) for r in [request(0), reply, request(120)]
+    )
+    run = probes._tail_from_bytes(Path("s1.jsonl"), data.encode(), True, T0).request_run
+    assert run is not None and run.count == 1
+
+
+def test_a_helper_reply_holding_a_unicode_line_separator_still_ends_the_run(session):
+    worktree, log = session
+    path = _helper(log, "agent-a.jsonl", age_s=60)
+    reply = _record("assistant", 310, message={"content": "a\u2028b"})
+    path.write_text(
+        "\n".join(json.dumps(r, ensure_ascii=False) for r in [*TWO, reply]) + "\n"
+    )
+    at = (NOW - timedelta(seconds=60)).timestamp()
+    os.utime(path, (at, at))
+    tail, _ = _read(worktree)
+    assert tail.helper_request_runs == ()

Codegraph context
index_state: fresh
checked_at: 2026-12-25T07:40:54Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1264
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1264
call codegraph only when index_state: fresh, never to widen scope
Q2b: TranscriptTail gained two fields with defaults, _read_transcripts one keyword with a default, _tail_from_bytes no parameter. Callers outside the touched files, found by grep: _read_transcripts is called only in probes.collect; _tail_from_bytes only in probes._transcript and in tests; TranscriptTail is built positionally in tests/sweep, which all pass unchanged (1938 passed in tests/sweep). tests/sweep/test_transcript_backward.py pins str.splitlines for the ask scan, and T2.AC4 says that file passes without edits, so those two splits are unchanged and the run rule reads a cut record whole through _log_pieces. The 21-log test was run with the sort key of _helper_request_runs changed to name only, name descending and oldest first: it failed each time, and passes with the original key
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/tests/sweep/test_api_retry.py b/tests/sweep/test_api_retry.py
index 373da0a6a..a4f2fe42c 100644
--- a/tests/sweep/test_api_retry.py
+++ b/tests/sweep/test_api_retry.py
@@ -149,20 +149,38 @@ def _read(worktree: Path):
 
 def test_the_twenty_newest_helper_logs_are_read_and_the_rest_is_counted(session):
     worktree, log = session
-    for i in range(21):  # agent-00 is the newest, agent-20 the oldest inside the window
-        _helper(log, f"agent-{i:02d}.jsonl", age_s=60 * (i + 1))
-    _helper(
-        log, "agent-old.jsonl", age_s=25 * 3600
-    )  # before the window: not a candidate
+    # agent-11 is the newest and agent-10 the oldest, so the log left out is in the middle of
+    # the name order: no sort by name, in either direction, picks the same 20.
+    for i in range(21):
+        _helper(log, f"agent-{i:02d}.jsonl", age_s=60 * ((i - 11) % 21 + 1))
+    # before the window: not a candidate, so not in the count either
+    _helper(log, "agent-old.jsonl", age_s=25 * 3600)
     tail, rows = _read(worktree)
     assert sorted(r.log for r in tail.helper_request_runs) == [
-        f"agent-{i:02d}.jsonl" for i in range(20)
+        f"agent-{i:02d}.jsonl" for i in range(21) if i != 10
     ]
     assert [(r.coverage, r.unscanned) for r in rows] == [
         ("1 not read", "not all helper logs in the window were read")
     ]
 
 
+def test_a_helper_log_older_than_the_window_is_neither_read_nor_counted(session):
+    worktree, log = session
+    _helper(log, "agent-old.jsonl", age_s=25 * 3600)
+    tail, rows = _read(worktree)
+    assert tail.helper_request_runs == () and rows == []
+
+
+def test_helper_logs_of_the_same_time_are_picked_by_file_name(session):
+    worktree, log = session
+    for i in range(21):
+        _helper(log, f"agent-{i:02d}.jsonl", age_s=60)
+    tail, _ = _read(worktree)
+    assert sorted(r.log for r in tail.helper_request_runs) == [
+        f"agent-{i:02d}.jsonl" for i in range(20)
+    ]
+
+
 def test_every_user_record_ends_the_run_of_a_helper_log(session):
     worktree, log = session
     path = _helper(log, "agent-a.jsonl", age_s=60)
Earlier blocking findings of this start (empty on the first review): 
F2.2 sev=blocking trigger=B1 ac=T2.AC3 at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/tests/sweep/test_api_retry.py:153 anchor="shows which 20 are read (the newest by modification time)" chk=y,n,n,n family=helper-order-unproven fix=make file-name order disagree with time order, for example age_s=60 * (21 - i) and expect agent-01 to agent-20 covers="shows which 20 are read (the newest by modification time)" first=A1 origin=late: In the test, agent-00 is the newest log and agent-20 the oldest, so picking by file name gives the same 20 as picking by modification time. The reviewer swapped in a sort by name only, in memory, and the test still passed. The product code (src/superclaude/cli/sweep/probes.py:1566) is correct; only the required proof is missing.
F1.1 sev=blocking trigger=B4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/src/superclaude/cli/sweep/probes.py:3523 anchor="Candidates beyond the 20, and candidates the Budget did not reach, are counted across the whole scan" chk=n,n,n,y family=helper-discovery-uncounted fix=for a session whose own log was skipped or unreadable, still list its helper logs without opening them and add their number to helpers_unread, or set helpers_unlisted when the listing returns None; add one test with a spent budget first=A1 origin=new: When the time budget is spent before a session log is read, or during that read, that session's helper logs are never listed or counted, and with nothing else unread no helper logs row appears. The same condition skips, with no row, the helper logs of a fully read log that holds no record with both a timestamp and a session id.
F1.2 sev=blocking trigger=B4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/src/superclaude/cli/sweep/probes.py:1519 anchor="a listing that fails (returns None) lists `helper logs` as unscanned with the reason `listing failed`" chk=n,n,n,y family=helper-discovery-uncounted fix=catch FileNotFoundError for each entry around e.stat and for each workflow folder, and carry on with the rest; keep the return found answer only for a subagents folder that does not exist first=A1 origin=new: If one helper log is removed between the folder scan and its stat, or one workflow folder is removed before it is scanned, the error ends the whole listing and returns the partial list as a success. The helper logs not yet reached are neither read nor counted, and no row says so.
F2.1 sev=blocking trigger=B4 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1264/src/superclaude/cli/sweep/probes.py:1568 anchor="A record ends a run when its `type` is `assistant` or `user`, whatever it holds" chk=n,n,n,y family=run-end-record-lost fix=split log lines on the newline character instead of str.splitlines in the helper read (probes.py:1568), and in _tail_from_bytes (:1342) together with _read_backward (:1427), which is meant to split the same way; add one test with a reply holding U+2028 covers="whatever it holds" first=A1 origin=late: A reply or tool result whose text holds a raw Unicode line or paragraph separator (U+2028, U+2029, U+0085) is cut into pieces that do not parse, so it does not end the run. Reproduced on the session log path: a request at 05:00, such a reply, then a request at 05:02 gives a run of 2 starting at 05:00, when it should be a run of 1 starting at 05:02. The helper log path uses the same split.
Saved-probe re-check hit locations (may be empty): 
helper-discovery-uncounted: probes.py:1425:        if budget is not None and budget.spent():
helper-discovery-uncounted: probes.py:1492:    except FileNotFoundError:
helper-discovery-uncounted: probes.py:1520:                except FileNotFoundError:
helper-discovery-uncounted: probes.py:1539:                except FileNotFoundError:
helper-discovery-uncounted: probes.py:1541:    except FileNotFoundError:
helper-discovery-uncounted: probes.py:1548:def _helper_request_runs(
helper-discovery-uncounted: probes.py:1570:        if budget is not None and budget.spent():
helper-discovery-uncounted: probes.py:3530:        except FileNotFoundError:
helper-discovery-uncounted: probes.py:3541:            if budget is not None and budget.spent():
helper-discovery-uncounted: probes.py:3554:                    _, unread, unlisted = _helper_request_runs(
helper-discovery-uncounted: probes.py:3562:                runs, unread, unlisted = _helper_request_runs(
helper-discovery-uncounted: probes.py:3563:                    path, folder, since, budget, read=tail.readable
helper-discovery-uncounted: probes.py:3574:                tail.ask_coverage_unknown or not tail.readable
run-end-record-lost: probes.py:1330:    """Each ``str.splitlines`` piece of ``text``; before the pieces of a cut record, that record.
run-end-record-lost: probes.py:1332:    The ask scan keeps ``str.splitlines`` (INV-002, ``tests/sweep/test_transcript_backward.py``),
run-end-record-lost: probes.py:1336:    for whole in text.split("\n"):
run-end-record-lost: probes.py:1337:        pieces = whole.splitlines()
run-end-record-lost: probes.py:1417:    did. Lines are split with ``str.splitlines`` like ``_tail_from_bytes``, so both agree on
run-end-record-lost: probes.py:1444:            for line in whole.decode("utf-8", "replace").splitlines()
run-end-record-lost: probes.py:1585:        lines = data.decode("utf-8", "replace").split("\n")
helper-order-unproven: tests/sweep/test_api_retry.py:150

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
