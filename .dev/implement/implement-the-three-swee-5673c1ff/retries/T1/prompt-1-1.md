05b87ed8b5ed13bc233002cd057f1972581ae992
Review one task for spec compliance.

Task brief: T1. Source (an inline prompt, persisted at .dev/implement/implement-the-three-swee-5673c1ff/source.md): "implement the three sweep causes in this repo".
T1.AC1: implement the three sweep causes in this repo. (The AC is the source text.) The referent of "the three sweep causes" is the first three causes of a diagnosis of `superclaude sweep` joining 0 of 16 Orca workers to their transcripts, quoted here:
  1. Transcripts of finished workers are not read. `collect` reads transcripts only for folders in `paths` (the root plus `orca worktree ps`); `_scope_guard` then keeps only those folders. The workers' worktree folders no longer exist and are absent from `orca worktree ps`, so their transcripts never reach the join.
  2. The join key does not survive an Orca relaunch. `session_join` is `dispatch.assigneeHandle`; the tab-map keys are `file_name` and `terminal_handle`. The pane key that `file_name` encodes is in `worker-show` as `assigneePaneKey`, but nothing in sweep/ read it, so the `file_name` key could never match. Orca gives a tab a new handle when it relaunches it, while the pane key stays.
  3. Path B refuses any transcript larger than the tail. `_join_path_b` returned "session start not observable: transcript tail only" whenever `tail_complete` was false, so no transcript bigger than the 256 KiB tail could ever join.
Cause 4 of that diagnosis (the ccsession hook that writes the tab map times out) lives outside this repository and is NOT part of this task. The files in scope are under src/superclaude/cli/sweep/ and tests/sweep/.
Global constraints: none (the source has no Constraints, Out of scope, Non-goals or Non-negotiable section).
Start sha: 05b87ed8b5ed13bc233002cd057f1972581ae992
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index 526ae0ff6..2bcf40971 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -38,7 +38,9 @@ from .models import (
 )
 
 # Join path in force. Step 1.0a items 1 and 22 (CLOSED): ``session_join`` is
-# ``dispatch.assigneeHandle``, compared with ``TabMapEntry.terminal_handle`` (path B).
+# ``dispatch.assigneeHandle``, compared with ``TabMapEntry.terminal_handle`` (path B). Orca
+# changes the handle when it relaunches a tab, so a row also joins by its pane key
+# (``dispatch.assigneePaneKey``), compared with ``TabMapEntry.file_name`` (``_row_keys``).
 JOIN_PATH = "B"
 
 (
@@ -764,8 +766,9 @@ def _join_path_b(
     conflicts: set[str],
 ) -> None:
     windows = {r.dispatch: _window(r, collected_start, conflicts) for r in rows}
-    first = tail.first_record_ts
-    if not tail.tail_complete or first is None:
+    # A cut tail holds no session start; the head of the file gives it (``start_ts``).
+    first = tail.first_record_ts if tail.tail_complete else tail.start_ts
+    if first is None:
         observable = False
         for r in rows:
             if windows[r.dispatch] is not None:
@@ -824,9 +827,7 @@ def _join_transcripts(
                 j.left[idx] = NOTE_SEVERAL_ROWS
             continue
         keys = {k for e in tab_map if e.session_id == sid for k in _entry_keys(e)}
-        b_rows = [
-            r for r in rows if r.session_join is not None and r.session_join in keys
-        ]
+        b_rows = [r for r in rows if _row_keys(r) & keys]
         if b_rows:
             _join_path_b(j, idx, tail, b_rows, collected_start, conflicts)
     return j
@@ -836,6 +837,14 @@ def _entry_keys(entry: TabMapEntry) -> tuple[str, str]:
     return entry.file_name, entry.terminal_handle
 
 
+def _row_keys(row: OrcaObservation) -> set[str]:
+    """What a Dispatch row can be found by in the tab map: its terminal handle and pane file name."""
+    keys = {row.session_join} if row.session_join is not None else set()
+    if row.pane_key:
+        keys.add(row.pane_key.replace(":", "+"))  # the tab map writes ":" as "+"
+    return keys
+
+
 def _origin_unknown(inp: SweepInput, ctx: SweepContext) -> tuple[str, ...]:
     """The five list-incomplete cases (SPEC FR-010 and R3-B3), in note order.
 
@@ -896,12 +905,10 @@ def _guard(
     rows = [r for r in rows if r.status != "ready"]
     return _Guard(
         origin=_origin_unknown(inp, ctx),
-        unobservable=any(r.session_join is None for r in rows),
+        unobservable=any(not _row_keys(r) for r in rows),
         no_join=bool(rows) and not j.joined,
         unmatched=path_b
-        and any(
-            r.session_join is not None and r.session_join not in keys for r in rows
-        ),
+        and any(_row_keys(r) and not _row_keys(r) & keys for r in rows),
         earlier_pane=path_b and bool(rows),
     )
 
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index b60cef6d0..c4f7e1fea 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -182,6 +182,10 @@ class OrcaObservation:
     task_spec_text: str | None = None
     # Reserved: the agentWait time. No code sets it: no captured field names a wait time.
     agent_wait_since: datetime | None = None
+    # worker-show ``dispatch.assigneePaneKey``: the Orca tab and pane, kept when Orca relaunches
+    # the tab. The tab map names its files by it (":" written as "+"), while ``session_join``
+    # (the terminal handle) changes on every relaunch.
+    pane_key: str | None = None
 
 
 @dataclass(frozen=True)
@@ -242,6 +246,10 @@ class TranscriptTail:
     # True when the tail is cut and holds no assistant record, so an ask could be outside it:
     # "ask coverage unknown", never "no ask".
     ask_coverage_unknown: bool = False
+    # Time of the file's first timestamped record, read from byte 0 when the tail is cut
+    # (``tail_complete`` False); None when the tail is complete or no such record lies in the
+    # first TRANSCRIPT_HEAD bytes. It is the session start that ``first_record_ts`` is not.
+    start_ts: datetime | None = None
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 5bfa62841..83df8cf9b 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -22,6 +22,7 @@ from concurrent.futures import ThreadPoolExecutor
 from dataclasses import dataclass, field, replace
 from datetime import datetime, timedelta, timezone
 from pathlib import Path
+from typing import BinaryIO
 
 import yaml
 
@@ -112,6 +113,9 @@ OUTPUT_LIMIT = 8 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
 CONTRACT_LIMIT = LEDGER_LIMIT = 1024 * 1024  # proposed (DESIGN 17 open item 19)
 LEDGER_SPLIT = 512 * 1024  # proposed (DESIGN 17 open item 19)
 TRANSCRIPT_TAIL = 256 * 1024  # proposed (DESIGN 17 open item 19)
+# How far from byte 0 a cut transcript is read to find its first timestamped record (the
+# session start the tail cannot give). A record that does not end inside it stops the search.
+TRANSCRIPT_HEAD = 1024 * 1024
 # Bounds on the Orca worker reads, all in one place (issue 590). The worker list is read in
 # pages of ``WORKER_LIST_PAGE`` (100) workers, at most ``WORKER_LIST_MAX_PAGES`` (50) pages per
 # Run; ``SHOW_THREADS`` (5) threads read the ``worker-show`` replies; ``Budget.__init__`` allows
@@ -577,6 +581,7 @@ def parse_worker_show(
         dispatch=dispatch or "",
         run=run,
         session_join=_text(_get(show, "dispatch", "assigneeHandle")),
+        pane_key=_text(_get(show, "dispatch", "assigneePaneKey")),
         dispatch_started=parse_time(_get(show, "dispatch", "dispatchedAt")),
         dispatch_ended=parse_time(_get(show, "dispatch", "completedAt")),
         dispatch_status=_text(_get(show, "dispatch", "status")),
@@ -906,8 +911,32 @@ def read_contract(path: Path, root: Path | None = None) -> ContractRecord | None
     return _contract(path, root)[0]
 
 
+def _head_start(handle: BinaryIO) -> datetime | None:
+    """Time of the first timestamped record from byte 0, or None.
+
+    Reads whole lines only and at most ``TRANSCRIPT_HEAD`` bytes; the first records of a Claude
+    transcript (``last-prompt``, ``custom-title``) can carry no timestamp, so it reads on.
+    """
+    handle.seek(0)
+    used = 0
+    while used < TRANSCRIPT_HEAD:
+        line = handle.readline(TRANSCRIPT_HEAD - used)
+        if not line.endswith(b"\n"):
+            return None  # a record cut by the limit, or the end of the file
+        used += len(line)
+        record = _json_or_none(line.decode("utf-8", "replace"))
+        ts = parse_time(record.get("timestamp")) if isinstance(record, dict) else None
+        if ts is not None:
+            return ts
+    return None
+
+
 def _tail_from_bytes(
-    path: Path, data: bytes, complete: bool, mtime: datetime
+    path: Path,
+    data: bytes,
+    complete: bool,
+    mtime: datetime,
+    start_ts: datetime | None = None,
 ) -> TranscriptTail:
     stamps: list[datetime] = []
     parsed: list[object] = []
@@ -945,6 +974,7 @@ def _tail_from_bytes(
         project_key=path.parent.name,
         asks=asks,
         ask_coverage_unknown=readable and not complete and not saw_reply,
+        start_ts=start_ts if readable and not complete else None,
     )
 
 
@@ -969,15 +999,16 @@ def _transcript(
     except OSError:
         return unreadable(epoch, "transcript not readable")
 
-    def read() -> tuple[bytes, bool]:
+    def read() -> tuple[bytes, bool, datetime | None]:
         size = os.stat(path).st_size
         with open(path, "rb") as handle:
             if size > TRANSCRIPT_TAIL:
+                start = _head_start(handle)  # the session start the tail cannot give
                 handle.seek(size - TRANSCRIPT_TAIL)
                 data = handle.read(TRANSCRIPT_TAIL)
                 # Drop bytes up to and including the first newline (a partial line).
-                return (data.split(b"\n", 1)[1] if b"\n" in data else b""), False
-            return handle.read(), True
+                return (data.split(b"\n", 1)[1] if b"\n" in data else b""), False, start
+            return handle.read(), True, None
 
     try:
         result = _stable(path, read, budget)
@@ -990,8 +1021,8 @@ def _transcript(
             return unreadable(mtime, "transcript not readable")
     except OSError:
         return unreadable(mtime, "transcript not readable")
-    data, complete = result  # type: ignore[misc]
-    return _tail_from_bytes(path, data, complete, mtime), reason
+    data, complete, start_ts = result  # type: ignore[misc]
+    return _tail_from_bytes(path, data, complete, mtime, start_ts), reason
 
 
 def read_transcript_tail(path: Path, root: Path | None = None) -> TranscriptTail:
@@ -1919,7 +1950,12 @@ def collect(
     contracts = _read_contracts(
         orca_rows, paths, started, sources, budget, root=root.resolve()
     )
-    transcripts = _read_transcripts(paths, sources, budget)
+    # A worker's own folder is read too when its worktree is gone: it is not in ``paths`` (the
+    # root plus ``worktree ps``), yet its transcript is the one the worker row must join.
+    transcript_paths = tuple(
+        dict.fromkeys((*paths, *_worker_folders(orca_rows, scope)))
+    )
+    transcripts = _read_transcripts(transcript_paths, sources, budget)
     state_dir = Path(
         os.environ.get("XDG_STATE_HOME") or (Path.home() / ".local" / "state")
     )
@@ -1935,7 +1971,15 @@ def collect(
     sources.append(SourceCoverage("remote hosts", "unknown", None, None))
 
     orca_rows, contracts, transcripts, tab_map, worktrees, removed = _scope_guard(
-        scope, paths, state, orca_rows, contracts, transcripts, tab_map, worktrees
+        scope,
+        paths,
+        state,
+        orca_rows,
+        contracts,
+        transcripts,
+        tab_map,
+        worktrees,
+        transcript_paths,
     )
     if removed:
         sources.append(
@@ -1964,6 +2008,21 @@ def collect(
     )
 
 
+def _worker_folders(
+    orca_rows: list[OrcaObservation], scope: ProjectScope
+) -> tuple[Path, ...]:
+    """The in-scope worktree folder of each worker row, whether or not it still exists."""
+    folders: list[Path] = []
+    for o in orca_rows:
+        if o.worktree_path is None or not scope.contains(o.worktree_path):
+            continue
+        try:
+            folders.append(Path(o.worktree_path).resolve())
+        except (OSError, RuntimeError):
+            continue
+    return tuple(folders)
+
+
 def _scope_guard(
     scope: ProjectScope,
     paths: tuple[Path, ...],
@@ -1973,6 +2032,7 @@ def _scope_guard(
     transcripts: tuple[TranscriptTail, ...],
     tab_map: tuple[TabMapEntry, ...],
     worktrees: list[WorktreeState],
+    transcript_paths: tuple[Path, ...] | None = None,
 ) -> tuple[
     list[OrcaObservation],
     tuple[ContractRecord, ...],
@@ -1982,7 +2042,10 @@ def _scope_guard(
     int,
 ]:
     """Drop anything still outside the project scope; returns the cleaned data and the removed count."""
-    keys = {_project_key(p) for p in paths}
+    keys = {
+        _project_key(p)
+        for p in (paths if transcript_paths is None else transcript_paths)
+    }
     kept_worktrees = [w for w in worktrees if scope.contains(w.path)]
     kept_transcripts = tuple(t for t in transcripts if t.project_key in keys)
     kept_contracts = tuple(
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 9aac88562..21078a3b5 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -15,6 +15,7 @@ from __future__ import annotations
 import ast
 import builtins
 import json
+from dataclasses import replace
 from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
@@ -101,6 +102,7 @@ UTC = timezone.utc
 HOUR = timedelta(hours=1)
 MINUTE = timedelta(minutes=1)
 PANE = "tab1+leaf1"  # a tab-map file name (pane key with ":" written as "+")
+PANE_KEY = "tab1:leaf1"  # the same pane as worker-show gives it (``assigneePaneKey``)
 HANDLE = "term-1"  # the third line of the same tab-map file
 
 
@@ -1650,6 +1652,48 @@ def test_path_b_incomplete_tail_has_no_session_start(path_b):
     assert N_TAIL in c.classification.notes
 
 
+def test_path_b_cut_tail_joins_when_the_file_head_gives_the_start_in_the_window(path_b):
+    d1 = pane_row("D1", at(10), at(11), "completed")
+    s = replace(
+        tail("S", **S_TAIL, first=at(10, 40), complete=False), start_ts=at(10, 5)
+    )
+    result = b_result([d1], [s])
+    assert set(by_id(result)) == {"orca:D1"}
+    c = by_id(result)["orca:D1"]
+    assert c.row.transcript_path == s.path
+    assert c.row.person_started is False
+    assert N_JOINED in c.classification.notes
+
+
+def test_path_b_cut_tail_with_a_head_start_after_the_window_does_not_join(path_b):
+    d1 = pane_row("D1", at(10), at(11), "completed")
+    s = replace(
+        tail("S", **S_TAIL, first=at(11, 40), complete=False), start_ts=at(11, 30)
+    )
+    result = b_result([d1], [s])
+    assert_unknown(by_id(result)["orca:D1"], N_MOVED)
+    assert by_id(result)["transcript:S"].row.person_started is None
+
+
+def test_path_b_joins_by_pane_key_when_orca_gave_the_tab_a_new_handle(path_b):
+    # The tab-map file is named by the pane key; its third line holds the newer handle.
+    d1 = pane_row("D1", at(10), at(11), "completed", join="term-old", pane_key=PANE_KEY)
+    s = tail("S", **S_TAIL, first=at(10, 5))
+    result = b_result([d1], [s], (entry("S", pane=PANE, handle="term-new"),))
+    assert set(by_id(result)) == {"orca:D1"}
+    c = by_id(result)["orca:D1"]
+    assert c.row.transcript_path == s.path
+    assert N_JOINED in c.classification.notes
+
+
+def test_path_b_without_a_pane_key_a_changed_handle_joins_nothing(path_b):
+    d1 = pane_row("D1", at(10), at(11), "completed", join="term-old")
+    result = b_result(
+        [d1], [tail("S", **S_TAIL, first=at(10, 5))], (entry("S", handle="term-new"),)
+    )
+    assert by_id(result)["orca:D1"].row.transcript_path is None
+
+
 def _proven_row(dispatch, start, end, report="d1", **kw):
     """A pane row whose Orca outcome and parsed contract both say it finished."""
     return pane_row(
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 09cf7a56d..bf824b22f 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -3405,6 +3405,93 @@ def test_read_transcript_tail_first_record_ts_over_256k(sweep_root):
     assert tail.tail_complete is False
 
 
+def _cut_transcript() -> bytes:
+    """A record with no timestamp, then A (07:00:00Z, 100 KiB); the tail starts at B (08:00:00Z)."""
+    untimed = b'{"type":"custom-title","customTitle":"t","sessionId":"s1"}\n'
+    return (
+        untimed
+        + _record("2026-11-08T07:00:00Z", pad=100 * KIB)
+        + _record("2026-11-08T08:00:00Z")
+        + _record("2026-11-08T08:00:30Z", pad=200 * KIB)
+    )
+
+
+def test_read_transcript_tail_start_ts_is_the_first_timestamped_record_of_a_cut_file(
+    sweep_root,
+):
+    path = sweep_root.transcript(raw=_cut_transcript())
+
+    tail = probes.read_transcript_tail(path)
+
+    assert tail.tail_complete is False
+    assert tail.first_record_ts == datetime(2026, 11, 8, 8, 0, 0, tzinfo=UTC)
+    assert tail.start_ts == datetime(2026, 11, 8, 7, 0, 0, tzinfo=UTC)
+
+
+def test_read_transcript_tail_start_ts_is_none_when_the_tail_is_complete(sweep_root):
+    path = sweep_root.transcript(stamps=("2026-11-08T07:00:00Z",))
+
+    assert probes.read_transcript_tail(path).start_ts is None
+
+
+def test_read_transcript_tail_start_ts_is_none_when_the_first_record_is_over_the_head(
+    sweep_root, monkeypatch
+):
+    monkeypatch.setattr(probes, "TRANSCRIPT_HEAD", 64 * KIB)
+    path = sweep_root.transcript(raw=_cut_transcript())
+
+    tail = probes.read_transcript_tail(path)
+
+    assert tail.tail_complete is False
+    assert tail.start_ts is None
+
+
+def test_worker_show_reads_the_pane_key():
+    show = {
+        "dispatch": {
+            "id": DISPATCH,
+            "assigneeHandle": "term_x",
+            "assigneePaneKey": "tab1:leaf1",
+        }
+    }
+
+    obs = probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, show)
+
+    assert (obs.session_join, obs.pane_key) == ("term_x", "tab1:leaf1")
+    assert (
+        probes.parse_worker_show(RUN, {"dispatchId": DISPATCH}, None).pane_key is None
+    )
+
+
+def test_collect_joins_a_worker_whose_worktree_is_gone_by_its_pane_key(
+    sweep_root, patch_orca, patch_git, clock
+):
+    # Causes 1 and 2 of the sweep join: the worktree folder no longer exists (so it is not in
+    # ``worktree ps``) and Orca gave the tab a new handle; only the pane key still matches.
+    gone = _FIXTURE_W[0] / "wt-gone"
+    _stock_run(patch_orca, RUN1, _rows([did(1)], path=gone))
+    show = _show_result(
+        did(1), RUN1, assigneeHandle="term_new", assigneePaneKey="tab1:leaf1"
+    )
+    show["worker"] = {"worktreeId": _worker_id(gone)}
+    patch_orca.respond(ws(did(1)), show)
+    _stock_ps(patch_orca)
+    transcript = sweep_root.transcript(
+        "sess-gone",
+        stamps=("2026-11-08T07:30:00Z", "2026-11-08T07:45:00Z"),
+        worktree=gone,
+    )
+    sweep_root.tab_entry("tab1+leaf1", "sess-gone", gone, "term_old")
+
+    inp = _collect(sweep_root, clock)
+    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
+
+    assert [t.session_id for t in inp.transcripts] == ["sess-gone"]
+    (worker,) = [c for c in result.rows if c.row.row_id == f"orca:{did(1)}"]
+    assert worker.row.transcript_path == transcript
+    assert worker.row.person_started is False
+
+
 def test_worker_show_dispatch_times_sqlite_form():
     show = {
         "dispatch": {
```
Codegraph context: index_state: fresh (checked 2026-12-11T01:19:26Z, before the edits, so rows about files this task changed are leads only); worktree_root: /home/coder/workspaces/worktrees/IronClaude/Coordinator; projectPath: /home/coder/workspaces/worktrees/IronClaude/Coordinator. call codegraph only when index_state: fresh, never to widen scope. Dependents of the changed symbols (`_tail_from_bytes`, `_scope_guard`, `_join_transcripts`, `_guard`, `_entry_keys`, `TranscriptTail`, `OrcaObservation`), found with Grep on the floor and all inside the touched files: `_tail_from_bytes` is called only by `_transcript` (probes.py); `_scope_guard` only by `collect` (probes.py); `_join_transcripts` and `_guard` only by `classify_all` (classify.py); `first_record_ts` and `tail_complete` are read only in `_join_path_b`; no other module constructs `TranscriptTail` or `OrcaObservation` outside tests, which use keyword arguments or the unchanged positional prefix.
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
