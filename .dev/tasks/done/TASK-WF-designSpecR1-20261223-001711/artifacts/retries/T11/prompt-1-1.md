9ac030e22a75789a50827ede38972d875c402324
Review one task for spec compliance.

Task brief: 
## Task 11: Read the progress object in parse_sweep

Depends on: Task 5

Edit `src/superclaude/cli/observe/sweepfile.py`: `SweepRead` (line 73) gets `progress: ConsumedProgress | None = None` and `progress_state: str | None = None` with the values `ok`, `absent`, `invalid` and `unsupported-version`; `parse_sweep` (line 268) fills them from `doc.get("progress")` through `parse_consumer`, which also fills the bounded whole-document copy with its unknown fields (D-003), every string passes `sanitize`, and a bad object sets only `progress_state`, leaving every other field exactly as before. Two reader rules of `merged-requirements.md` (section 4, consumer rule 8) are implemented here. First, `build_view` in `src/superclaude/cli/observe/view.py`, next to the existing skew rule (`_sweep_skewed`), where the observer's clock is (R2:F9; `parse_sweep` has no clock and stays pure), treats a document whose `generatedAt` or `observedAt` is more than 30 seconds ahead of that clock (the value already used for `sweep_age_seconds`) as `invalid` and draws no band; no band is drawn either while the sweep read is `skewed` (R2:F9). Second, within one observer session an `observedAt` older than the last accepted one is not shown as newer: `Collector._read_sweep` (line 244), which already caches the whole `SweepRead` by folder, inode, modification time and size, keeps the last accepted progress object of the session and, when a newly read document has an older `observedAt`, keeps the last accepted object and marks it stale, and keeps that object across a cached read of an unchanged file (R2:F9); no protection across restarts is claimed. Dependents that must keep working: `read_sweep` (line 317), the collector, `src/superclaude/cli/observe/commands.py` and the observer tests that build a `SweepRead` (for example `tests/observe/test_sweepfile.py`, `tests/observe/test_collector.py`, `tests/observe/test_sweep_join.py`).

Covers: REQ-1099001, REQ-1099006

Acceptance criteria:
- T11.AC1: A sweep file with a valid `progress` object gives `progress_state` `ok` and the parsed band data; a file with a corrupt object gives `invalid`, with an unknown major version gives `unsupported-version`, and without the key gives `absent`; in the three failure cases every other `SweepRead` field equals the value read from the same file without `progress`.
- T11.AC2: Strings carrying control characters or terminal escapes come out sanitized, and the raw keys are kept apart from the cleaned labels.
- T11.AC3: A document whose `observedAt` is 31 seconds ahead of the observer's clock gives `invalid`, one that is 29 seconds ahead is accepted; in one collector session a second read whose `observedAt` is older than the first accepted one keeps the first object, marked stale, and is never shown as newer.
- T11.AC4: A document whose `generatedAt` is 31 seconds ahead of the observer's clock while its `observedAt` is fine gives `invalid`; the retained object keeps its own age (counted from its own `observedAt`) and the age is not reset when a read with an older `observedAt` is refused (R2:F10).
- T11.AC5: `uv run pytest tests/observe -q` passes with no edit to an existing test.
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 9ac030e22a75789a50827ede38972d875c402324
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/observe/collector.py b/src/superclaude/cli/observe/collector.py
index 251f87adb..048dd6bb4 100644
--- a/src/superclaude/cli/observe/collector.py
+++ b/src/superclaude/cli/observe/collector.py
@@ -30,6 +30,8 @@ from superclaude.cli.observe.sweepfile import (
     LATEST_NAME,
     SweepRead,
     find_sweep_dir,
+    iso_to_epoch,
+    progress_timed,
     read_sweep,
 )
 from superclaude.cli.observe.sweepfile import (
@@ -170,6 +172,9 @@ class Collector:
         # (folder, name, st_mtime_ns, size) and the read it produced; only a successful read.
         self._sweep_cache: tuple[tuple[Any, ...], SweepRead] | None = None
         self._sweep_last_good: SweepRead | None = None
+        # Issue 1099: the last progress object of this session that was believed (its times are
+        # not ahead of the clock). Kept in memory only: nothing protects across a restart.
+        self._progress_kept: Any = None
         self._source = source
         self._clock = clock
         self._interval = interval
@@ -241,6 +246,28 @@ class Collector:
         """The previous good read; kept only when a max age is set, else always None."""
         return self._sweep_last_good
 
+    def _keep_newest_progress(self, read: SweepRead) -> SweepRead:
+        """Never show an older progress object as newer within one session (issue 1099).
+
+        A newly read object that is believed (its times are not ahead of the clock) becomes the
+        kept one, unless its ``observedAt`` is older than the kept one's: then the kept object
+        replaces it and ``progress_stale`` is set. The kept object is not changed, so its age
+        still counts from its own ``observedAt``. The cache holds the result, so a cached read
+        of an unchanged file returns the same object.
+        """
+        new = read.progress
+        if new is None or not progress_timed(new, self._clock.wall()):
+            return read
+        kept = self._progress_kept
+        kept_at = None if kept is None else iso_to_epoch(kept.observed_at)
+        new_at = iso_to_epoch(new.observed_at)
+        if kept_at is not None and new_at is not None and new_at < kept_at:
+            return replace(
+                read, progress=kept, progress_state="ok", progress_stale=True
+            )
+        self._progress_kept = new
+        return read
+
     def _read_sweep(self) -> SweepRead:
         """Read latest.json, unless its folder, inode, mtime and size are those of the last good read.
 
@@ -277,6 +304,7 @@ class Collector:
             return cache[1]
         read = read_sweep(folder_arg, auto)
         if read.state == SWEEP_OK:
+            read = self._keep_newest_progress(read)
             self._sweep_cache = (key, read) if key is not None else None
             if self._sweep_max_age is not None:
                 self._sweep_last_good = read
diff --git a/src/superclaude/cli/observe/sweepfile.py b/src/superclaude/cli/observe/sweepfile.py
index 90be0d5b8..fa3f6b588 100644
--- a/src/superclaude/cli/observe/sweepfile.py
+++ b/src/superclaude/cli/observe/sweepfile.py
@@ -18,6 +18,7 @@ from types import MappingProxyType
 from typing import Any, Mapping
 
 from superclaude.cli.observe.sanitize import sanitize
+from superclaude.contracts import progress as progress_contract
 
 # A report is 100 sessions (the largest grid cell: 100 sessions over 10 Runs) with person rows,
 # `detail` on every row and an `asks` list; test_sweepfile measures that file and asserts the
@@ -89,6 +90,14 @@ class SweepRead:
     cut: bool = False
     ask_relay_scan: str | None = None
     ask_relay_lapsed: bool | None = None
+    # Issue 1099: the ``progress`` object of the file. ``progress_state`` is ``ok``, ``absent``,
+    # ``invalid`` or ``unsupported-version`` (None only for a read that never parsed a file);
+    # ``progress`` holds the parsed object only when the state is ``ok``. A bad object sets
+    # these two fields and nothing else. ``progress_stale`` is set only by the collector, when a
+    # newer read held an older ``observedAt`` and the last accepted object was kept instead.
+    progress: "progress_contract.ConsumedProgress | None" = None
+    progress_state: str | None = None
+    progress_stale: bool = False
     # The folder the reader resolved (None when it found none). Set by read_sweep only.
     folder: str | None = None
     # Set only by the collector, on a failed read while a max age is set: the previous good
@@ -295,6 +304,7 @@ def parse_sweep(data: bytes, file_name: str | None = None) -> SweepRead:
     net = _dict(doc.get("safety_net"))
     lapsed = net.get("lapsed")
     rows, sweep_rows, bad_rows = _rows(doc["rows"])
+    consumed = progress_contract.parse_consumer(doc.get("progress"), sanitize)
     return SweepRead(
         state=OK,
         file_name=file_name,
@@ -311,9 +321,31 @@ def parse_sweep(data: bytes, file_name: str | None = None) -> SweepRead:
         or summary.get("total_is_lower_bound") is True,
         ask_relay_scan=_text(net.get("last_scan_at")),
         ask_relay_lapsed=lapsed if isinstance(lapsed, bool) else None,
+        progress=consumed if consumed.state == "ok" else None,
+        progress_state=consumed.state,
     )
 
 
+# A progress document dated more than this far ahead of the observer's clock is not believed.
+PROGRESS_FUTURE_S = 30.0
+
+
+def iso_to_epoch(value: object) -> float | None:
+    """Seconds since the epoch of an ISO 8601 text (``Z`` accepted); None when it is not one."""
+    return _epoch(value)
+
+
+def progress_timed(progress: "progress_contract.ConsumedProgress", now: float) -> bool:
+    """False when ``generatedAt`` or ``observedAt`` cannot be read as a time, or lies more than
+    ``PROGRESS_FUTURE_S`` ahead of ``now`` (the observer's clock); a document that is not
+    believed is shown as ``invalid``."""
+    for text in (progress.generated_at, progress.observed_at):
+        when = _epoch(text)
+        if when is None or when - now > PROGRESS_FUTURE_S:
+            return False
+    return True
+
+
 def read_sweep(
     sweep_dir: str | os.PathLike[str] | None,
     auto_search: bool = False,
diff --git a/src/superclaude/cli/observe/view.py b/src/superclaude/cli/observe/view.py
index 1d947f31a..84547b461 100644
--- a/src/superclaude/cli/observe/view.py
+++ b/src/superclaude/cli/observe/view.py
@@ -26,6 +26,7 @@ from superclaude.cli.observe.parse import (
     format_utc_iso,
     parse_timestamp,
 )
+from superclaude.cli.observe.sweepfile import progress_timed
 
 KEY_NAMES = ("up", "down", "enter", "escape", "backspace", "ctrl_c", "text")
 
@@ -542,6 +543,26 @@ def _sweep_skewed(read: Any, now: float) -> bool:
     return end is not None and end - now > SKEW_TOLERANCE_S
 
 
+def progress_for_view(read: Any, now: float) -> tuple[Any, str | None]:
+    """``(progress object, state)`` that the band of ``build_view`` may draw (issue 1099).
+
+    The observer's clock is here, and ``parse_sweep`` has none: a document whose ``generatedAt``
+    or ``observedAt`` is more than 30 seconds ahead of ``now`` (or is not a time) is ``invalid``,
+    and nothing is drawn while the sweep read itself is skewed (state ``skewed``). The object is
+    None whenever the state is not ``ok``; a stale retained object keeps its own ``observedAt``.
+    """
+    if read is None or read.state != "OK":
+        return None, None
+    if _sweep_skewed(read, now):
+        return None, "skewed"
+    progress = getattr(read, "progress", None)
+    if progress is None:
+        return None, getattr(read, "progress_state", None)
+    if not progress_timed(progress, now):
+        return None, "invalid"
+    return progress, "ok"
+
+
 def _sweep_age(read: Any, now: float) -> str:
     return (
         "unknown"
diff --git a/tests/observe/test_progress_read.py b/tests/observe/test_progress_read.py
new file mode 100644
index 000000000..75be22b86
--- /dev/null
+++ b/tests/observe/test_progress_read.py
@@ -0,0 +1,264 @@
+"""The observer reads the ``progress`` object of the sweep file (issue 1099, Task 11).
+
+``parse_sweep`` gives ``SweepRead.progress`` and ``progress_state``; the observer's clock rules
+live in ``view.progress_for_view`` (the rule ``build_view`` applies from Task 13) and in the
+collector, which keeps the newest believed object of a session.
+"""
+
+from __future__ import annotations
+
+import dataclasses
+import json
+from datetime import datetime, timezone
+
+import pytest
+
+from superclaude.cli.observe import sweepfile, view
+from superclaude.cli.observe.sanitize import sanitize
+from superclaude.cli.observe.sweepfile import parse_sweep
+
+from .test_collector import sweep_collector
+from .test_sweepfile import doc, put
+
+NAME = "latest.json"
+NOW = datetime(2026, 12, 3, 12, 0, 10, tzinfo=timezone.utc).timestamp()
+
+
+def iso(epoch: float) -> str:
+    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def progress_doc(observed_at: str, generated_at: str | None = None, **over) -> dict:
+    out = {
+        "schemaVersion": 1,
+        "producer": {"name": "superclaude-sweep", "version": "1"},
+        "projectKey": "/repo",
+        "revision": "0123456789abcdef",
+        "generatedAt": generated_at or observed_at,
+        "observedAt": observed_at,
+        "coverage": "complete",
+        "project": {
+            "activeWorktrees": 1,
+            "unknownWorktrees": 0,
+            "omittedWorktrees": 0,
+            "finishedOrIdleWorktrees": 0,
+            "tasks": {"total": 4, "complete": 1, "open": 3, "blocked": 0, "ruled": 0},
+            "stageCounts": {"implement": 1},
+        },
+        "worktrees": [
+            {
+                "worktreeKey": "issue-9",
+                "label": "issue-9",
+                "active": True,
+                "stage": {"word": "implement", "index": 2, "of": 3},
+                "basis": "ledger+plan",
+                "signals": {"retries": 0, "lastChangeAt": None},
+                "steps": [],
+                "packages": [
+                    {
+                        "packageKey": "TASK-WF-x-20261223-000000",
+                        "phase": "running",
+                        "state": "ok",
+                        "reason": None,
+                        "stage": {"index": 2, "of": 3},
+                        "tasks": {
+                            "total": 4,
+                            "complete": 1,
+                            "open": 3,
+                            "blocked": 0,
+                            "ruled": 0,
+                        },
+                        "spec": None,
+                    }
+                ],
+            }
+        ],
+    }
+    out.update(over)
+    return out
+
+
+def read_of(progress: object = ...) -> sweepfile.SweepRead:
+    """``parse_sweep`` of a sweep file; the ``progress`` key is left out when none is given."""
+    body = doc()
+    if progress is not ...:
+        body["progress"] = progress
+    return parse_sweep(json.dumps(body).encode("utf-8"), NAME)
+
+
+def test_a_valid_progress_object_is_ok_and_parsed() -> None:
+    read = read_of(progress_doc("2026-12-03T12:00:05Z"))
+
+    assert (read.state, read.progress_state) == ("OK", "ok")
+    assert read.progress is not None and read.progress.state == "ok"
+    assert read.progress.project.active == 1
+    assert read.progress.project.tasks.total == 4
+    row = read.progress.worktrees[0]
+    assert (row.worktree_key, row.stage_index, row.basis) == (
+        "issue-9",
+        2,
+        "ledger+plan",
+    )
+    assert row.packages[0].tasks.complete == 1
+    assert read.progress.document["worktrees"][0]["worktreeKey"] == "issue-9"
+
+
+@pytest.mark.parametrize(
+    ("progress", "state"),
+    [
+        (None, "absent"),  # the key is present but null
+        ("corrupt", "invalid"),
+        ([1, 2], "invalid"),
+        ({"observedAt": "2026-12-03T12:00:05Z"}, "invalid"),  # no schemaVersion
+        ({"schemaVersion": True}, "invalid"),
+        (
+            {"schemaVersion": 2, "observedAt": "2026-12-03T12:00:05Z"},
+            "unsupported-version",
+        ),
+    ],
+)
+def test_a_bad_progress_object_sets_only_the_progress_fields(progress, state) -> None:
+    plain = read_of()  # the same file without the key
+    bad = read_of(progress)
+
+    assert plain.progress_state == "absent" and plain.progress is None
+    assert (bad.progress, bad.progress_state) == (None, state)
+    assert dataclasses.replace(bad, progress_state=None) == dataclasses.replace(
+        plain, progress_state=None
+    )
+
+
+def test_strings_are_sanitized_and_raw_keys_stay_apart_from_the_cleaned_labels() -> (
+    None
+):
+    esc, osc = "\x1b[31m", "\x1b]0;title\x07"
+    body = progress_doc("2026-12-03T12:00:05Z")
+    first = dict(body["worktrees"][0])
+    first.update(worktreeKey=f"wt{esc}", label=f"label{osc}text\n")
+    second = dict(body["worktrees"][0])
+    second.update(
+        worktreeKey="wt", label="labeltext "
+    )  # cleans to the same text as the first
+    body["worktrees"] = [first, second]
+    body["worktrees"][0]["packages"][0]["packageKey"] = f"pkg{esc}"
+
+    read = read_of(body)
+
+    rows = read.progress.worktrees
+    assert (
+        len(rows) == 2
+    )  # two records are never merged because their cleaned text matches
+    assert rows[0].worktree_key == sanitize(f"wt{esc}") == rows[1].worktree_key
+    assert rows[0].label == sanitize(f"label{osc}text\n")
+    assert rows[0].packages[0].package_key == sanitize(f"pkg{esc}")
+    text = json.dumps(read.progress.document)
+    assert (
+        "\\u001b" not in text
+        and "\\u0007" not in text
+        and "\\n" not in text.replace("\\\\n", "")
+    )
+
+
+@pytest.mark.parametrize(
+    ("observed", "generated", "state"),
+    [
+        (NOW + 31, NOW, "invalid"),
+        (NOW + 29, NOW + 29, "ok"),
+        (NOW, NOW + 31, "invalid"),  # generatedAt ahead while observedAt is fine
+        (NOW, NOW + 30, "ok"),
+        (NOW - 3600, NOW - 3600, "ok"),  # old is not ahead
+    ],
+)
+def test_a_time_more_than_thirty_seconds_ahead_of_the_clock_is_invalid(
+    observed, generated, state
+) -> None:
+    read = read_of(progress_doc(iso(observed), iso(generated)))
+    assert read.progress_state == "ok"  # the reader is pure: no clock here
+
+    progress, shown = view.progress_for_view(read, NOW)
+
+    assert shown == state
+    assert (progress is None) == (state == "invalid")
+
+
+def test_a_time_that_is_not_a_time_is_invalid_and_a_skewed_read_draws_nothing() -> None:
+    odd = read_of(progress_doc("yesterday"))
+    assert view.progress_for_view(odd, NOW) == (None, "invalid")
+
+    skewed = read_of(progress_doc(iso(NOW)))
+    skewed = dataclasses.replace(
+        skewed, collected_end=NOW + 120
+    )  # the sweep read itself
+    assert view.progress_for_view(skewed, NOW) == (None, "skewed")
+
+    assert view.progress_for_view(None, NOW) == (None, None)
+    assert view.progress_for_view(read_of(), NOW) == (None, "absent")
+
+
+def put_progress(folder, observed, n, **kwargs) -> None:
+    body = doc()
+    body["progress"] = progress_doc(observed, **kwargs)
+    put(folder, NAME, body, mtime_ns=1_000_000_000 * (10 + n))
+
+
+def test_an_older_observed_at_never_shows_as_newer_within_one_session(
+    tmp_path, fake_clock, argv_log
+) -> None:
+    base = fake_clock.wall()
+    collector = sweep_collector(tmp_path, fake_clock, argv_log)
+    put_progress(tmp_path, iso(base - 10), 1)
+    first = collector.run_once().sweep
+    assert first.progress_stale is False and first.progress.observed_at == iso(
+        base - 10
+    )
+
+    put_progress(tmp_path, iso(base - 70), 2)  # a file whose observedAt is older
+    second = collector.run_once().sweep
+    assert second.progress_stale is True
+    assert second.progress is first.progress  # the first object, unchanged
+    assert second.progress.observed_at == iso(base - 10)  # it keeps its own age
+    again = collector.run_once().sweep  # an unchanged file: the same retained object
+    assert again is second
+
+    put_progress(tmp_path, iso(base - 5), 3)  # a newer one is accepted
+    third = collector.run_once().sweep
+    assert third.progress_stale is False and third.progress.observed_at == iso(base - 5)
+
+
+def test_a_document_that_is_not_believed_never_becomes_the_kept_object(
+    tmp_path, fake_clock, argv_log
+) -> None:
+    base = fake_clock.wall()
+    collector = sweep_collector(tmp_path, fake_clock, argv_log)
+    put_progress(tmp_path, iso(base - 20), 1)
+    first = collector.run_once().sweep
+
+    put_progress(
+        tmp_path, iso(base + 31), 2
+    )  # 31 seconds ahead of the observer's clock
+    future = collector.run_once().sweep
+    assert future.progress_stale is False
+    # the file's own collected.end is a fixed date, so give the read a sweep time near the clock
+    unskewed = dataclasses.replace(future, collected_end=base - 5)
+    assert view.progress_for_view(unskewed, base) == (None, "invalid")
+
+    put_progress(
+        tmp_path, iso(base - 10), 3
+    )  # newer than the first, older than the future one
+    later = collector.run_once().sweep
+    assert later.progress_stale is False  # the future-dated object never won
+    assert later.progress.observed_at == iso(base - 10) != first.progress.observed_at
+
+
+def test_a_read_without_progress_keeps_the_session_object_for_the_next_read(
+    tmp_path, fake_clock, argv_log
+) -> None:
+    base = fake_clock.wall()
+    collector = sweep_collector(tmp_path, fake_clock, argv_log)
+    put_progress(tmp_path, iso(base - 10), 1)
+    first = collector.run_once().sweep
+    put(tmp_path, NAME, doc(), mtime_ns=1_000_000_000 * 12)  # a file without the key
+    assert collector.run_once().sweep.progress_state == "absent"
+
+    put_progress(tmp_path, iso(base - 60), 3)
+    assert collector.run_once().sweep.progress is first.progress


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Task 11 edits src/superclaude/cli/observe/sweepfile.py (SweepRead gains progress, progress_state and progress_stale, all with defaults, so every existing constructor call is valid; parse_sweep fills the first two through progress_contract.parse_consumer(doc.get("progress"), sanitize); new PROGRESS_FUTURE_S, iso_to_epoch, progress_timed), src/superclaude/cli/observe/view.py (new pure function progress_for_view(read, now), placed next to _sweep_skewed; the import of progress_timed), src/superclaude/cli/observe/collector.py (new _keep_newest_progress called from _read_sweep before the read is cached; new _progress_kept field), and one new test file tests/observe/test_progress_read.py. No existing test file is edited (git status shows only the new file under tests/observe). PKG = .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711.
Scope note for the reviewer: View has no progress field until Task 13 (the plan gives View its trailing `progress` field there and says build_view fills it), so the clock rule of this task is the pure function `progress_for_view`, which build_view calls from Task 13; this task's AC tests it directly. The retained-object rule lives in the collector, as the plan says.
Dependents of SweepRead: read_sweep, the collector, observe/commands.py, view.py (_sweep_text, _sweep_export, _sweep_context, _last_good_usable) and the observer tests that build a SweepRead; all pass (PKG/artifacts/t11-observe-tests.log line 68: 1770 passed for `tests/observe`). make lint-architecture passed (PKG/artifacts/t11-lint-architecture.log); ruff check and format clean.
Where each AC clause is shown (all in tests/observe/test_progress_read.py):
- AC1 ok and parsed: test_a_valid_progress_object_is_ok_and_parsed (line 89). invalid, unsupported-version and absent with every other field equal to the same file without progress: test_a_bad_progress_object_sets_only_the_progress_fields (line 120, parametrized).
- AC2 sanitized strings and raw keys apart: test_strings_are_sanitized_and_raw_keys_stay_apart_from_the_cleaned_labels (line 131).
- AC3 31 seconds ahead invalid, 29 accepted: test_a_time_more_than_thirty_seconds_ahead_of_the_clock_is_invalid (line 172); an older observedAt keeps the first object marked stale: test_an_older_observed_at_never_shows_as_newer_within_one_session (line 204), which also shows an unchanged file returns the same retained read.
- AC4 generatedAt 31 seconds ahead while observedAt is fine gives invalid (same parametrized test, line 172); the retained object keeps its own observedAt and is not reset (line 204 test asserts second.progress is first.progress and its observed_at is unchanged); an object that is not believed never becomes the kept one: test at line 228; a file without the key does not drop the kept object: test at line 253.
- AC5 `uv run pytest tests/observe -q` passes with no edit to an existing test: the log above.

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
