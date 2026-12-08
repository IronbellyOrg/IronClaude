d99ca7bda22fc81cd992e03d6d6b68654c970b59
Review one task for spec compliance.

Task brief: ## Task 2: The observer reads `latest.json` directly and no longer scans the folder

Depends on: Task 1

Gate: same as Task 1.

In `src/superclaude/cli/observe/sweepfile.py`, replace the newest-file search with a direct read of `latest.json` in the sweep folder: add `LATEST_NAME = "latest.json"` (a test pins it equal to `LATEST_NAME` of `src/superclaude/cli/sweep/commands.py`, as `_DUPLICATE_NOTE` is pinned), read `<folder>/latest.json` with the existing `_read_bytes` (no symlink follow, size cap), and remove `_newest`, `_NAME`, `SWEEP_DIR_MAX_ENTRIES`, `SWEEP_DIR_YEARLY_FILES` and the `too-many` reason, so no folder scan remains in the reader. The states and reasons of the direct read are fixed here (stage 1's scan skipped symlinks and folders, so some change): a missing `latest.json`, or a missing sweep folder, is ABSENT with reason `no-file`; a `latest.json` that is a symlink or a folder (any non-regular file, through `_read_bytes` with `O_NOFOLLOW`) is UNAVAILABLE with reason `not-regular`; a sweep folder that is itself a file, a permission failure and any other read error is UNAVAILABLE with reason `unreadable`; an oversized or invalid file keeps its stage 1 states and reasons; the file name shown is `latest.json`. In `src/superclaude/cli/observe/collector.py` (`_read_sweep`, near line 244) replace the `_newest(folder)` call and its import with an `os.stat` of `<folder>/latest.json` and make the cache key `(folder, name, st_ino, st_mtime_ns, st_size)` (the atomic swap gives the file a new inode). The fixture folder `src/superclaude/cli/observe/fixtures/sweeps/` holds its one file under the name `latest.json` (move `20261108-120000-sweep.json` with `git mv`) and every reference to the old name is updated; search `src/` and `tests/` for `20261108-120000-sweep`, `-sweep.json`, `SWEEP_NAME`, `NAME`, `scandir`, `_newest`, `SWEEP_DIR_` and `too-many` before the change and list the hits (the stage 1 reader tests are the largest set: `tests/observe/test_sweepfile.py` defines `NAME = "20261203-120000-sweep.json"` near line 27, uses it in about 40 `put(tmp_path, NAME, ...)` calls and asserts `got.file_name == NAME` near line 396, and all of them migrate to `latest.json`; `tests/observe/test_sweep_labels.py` has the default name of `good()` near line 33 and an assertion that names it near line 151). Every test in `tests/observe` that writes a sweep file into a folder the reader reads, or asserts the old file name, is migrated here to the name `latest.json` (so Task 2's own check passes alone); the known sites are `tests/observe/test_collector.py` near line 721 (`SWEEP_NAME = "20261203-120000-sweep.json"`), near line 846 (a second timestamped file written to test newest-file selection: that test is replaced by the swap test of the criteria below) and near line 870 (`file_name.endswith("-sweep.json")`), `tests/observe/test_commands.py` near line 944 (the same `endswith` assertion) and `tests/observe/test_sweep_labels.py` near line 200 (`20261108-115000-sweep.json`), plus any other hit of the search. The help and docstrings that describe the old behavior are updated in the same task: the `--sweep-dir` help in `src/superclaude/cli/observe/commands.py` (near line 516, "Read the newest sweep JSON file from this folder"), the field comment near line 130 ("folder of the sweep JSON files") and the `read_sweep` docstring in `sweepfile.py` (near line 322, "Find and read the newest sweep JSON file"). The reader tests that pinned the old behavior are migrated: in `tests/observe/test_sweepfile.py` the newest-by-mtime-and-suffix test, the `too-many` test (near lines 213 to 220) and the constant test (near lines 617 to 618) are replaced as the criteria below say, the tests that monkeypatch `_newest` (near line 171) now patch the direct read, `test_dir_unreadable` (near lines 227 to 232, which patches `sweepfile.os.scandir` to raise) now makes the direct read raise an `OSError` and expects UNAVAILABLE with `unreadable`, and three tests whose old result came from the scan are rewritten to the reasons fixed above: `test_symlink_is_not_read` (near lines 151 to 157: now UNAVAILABLE `not-regular`), `test_directory_named_like_a_report_is_not_read` (near lines 160 to 162: now UNAVAILABLE `not-regular`) and `test_folder_given_is_a_file` (near lines 127 to 130: now UNAVAILABLE `unreadable`); `test_symlink_swapped_in_after_scan_is_refused` (near lines 165 to 172) is merged into the symlink test. `tests/observe/test_commands.py::test_fixture_replay_reads_its_own_sweep_files_and_never_the_real_folder` (near lines 925 to 946) spies on `os.scandir` to prove fixture mode opens the fixture sweep folder and never `<root>/.dev/sweeps`; with no scan its "opened the fixture folder" assertion would fail, so it is rewritten to spy on `os.open` and `os.stat` and assert a path under the fixture sweep folder is opened and none is under `<root>/.dev/sweeps`. The collector's cache-key `os.stat` keeps `follow_symlinks=False`, and the `_read_sweep` docstring in `collector.py` (near line 245, "Read the newest sweep file, unless its name, mtime and size...") is updated to describe the new key. No release-1 golden file changes.

Acceptance criteria:
- T2.AC1: A test shows a folder holding 10,000 other files still reads `latest.json` without scanning the folder (`os.scandir` and `os.listdir` patched to fail the test if called), and a folder with only old-style timestamped files (and no `latest.json`) reads as ABSENT with reason `no-file`.
- T2.AC2: A test shows the states and reasons fixed in the task text for each fault: missing file and missing folder (ABSENT `no-file`), symlink and folder named `latest.json` (UNAVAILABLE `not-regular`), folder that is a file and an `OSError` on read (UNAVAILABLE `unreadable`); oversized and invalid files keep their stage 1 results; the file name shown is `latest.json`. The three rewritten tests and `test_dir_unreadable` pass in their new form.
- T2.AC3: A test shows the collector cache serves the same read while `latest.json` is unchanged and re-reads after the file is swapped by `os.replace` (new inode) even when size and mtime are equal.
- T2.AC4: Every migrated test of the list in the task text passes with `latest.json` (the five known sites and any other hit), no test in `tests/observe` writes or asserts a `-sweep.json` name (including `NAME` in `test_sweepfile.py` and the two sites in `test_sweep_labels.py`), no test patches `scandir`, the fixture-replay test proves by `os.open` and `os.stat` that only the fixture folder is read, and the `--sweep-dir` help and the two docstrings no longer say "newest".
- T2.AC5: The pin test shows the two `LATEST_NAME` constants are equal, a search of `src/superclaude/cli/observe` finds no `scandir`, `_newest`, `SWEEP_DIR_` or `too-many`, and `uv run pytest tests/observe -q` passes with the recorded release-1 goldens unchanged.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: d99ca7bda22fc81cd992e03d6d6b68654c970b59
Diff against the start snapshot: diff --git a/src/superclaude/cli/observe/collector.py b/src/superclaude/cli/observe/collector.py
index b727fe722..437ac2a52 100644
--- a/src/superclaude/cli/observe/collector.py
+++ b/src/superclaude/cli/observe/collector.py
@@ -27,14 +27,14 @@ from superclaude.cli.observe.parse import (
 )
 from superclaude.cli.observe.questions import merge_questions, window_is_full
 from superclaude.cli.observe.sweepfile import (
-    OK as SWEEP_OK,
-)
-from superclaude.cli.observe.sweepfile import (
+    LATEST_NAME,
     SweepRead,
-    _newest,
     find_sweep_dir,
     read_sweep,
 )
+from superclaude.cli.observe.sweepfile import (
+    OK as SWEEP_OK,
+)
 
 _SWEEP_FIXTURE_DIR = Path(__file__).parent / "fixtures" / "sweeps"
 
@@ -242,7 +242,10 @@ class Collector:
         return self._sweep_last_good
 
     def _read_sweep(self) -> SweepRead:
-        """Read the newest sweep file, unless its name, mtime and size are those of the last good read."""
+        """Read latest.json, unless its folder, inode, mtime and size are those of the last good read.
+
+        The sweep swaps the file in by rename, so a new run gives it a new inode.
+        """
         fixed = getattr(
             self._source, "sweep_dir", None
         )  # a replay: explicit, no search
@@ -257,13 +260,17 @@ class Collector:
         key: tuple[Any, ...] | None = None
         folder = find_sweep_dir(folder_arg, auto)
         if folder is not None:
-            name, _ = _newest(folder)
-            if name is not None:
-                try:
-                    info = os.stat(folder / name, follow_symlinks=False)
-                    key = (str(folder), name, info.st_mtime_ns, info.st_size)
-                except OSError:
-                    key = None
+            try:
+                info = os.stat(folder / LATEST_NAME, follow_symlinks=False)
+                key = (
+                    str(folder),
+                    LATEST_NAME,
+                    info.st_ino,
+                    info.st_mtime_ns,
+                    info.st_size,
+                )
+            except OSError:
+                key = None
         cache = self._sweep_cache
         if key is not None and cache is not None and cache[0] == key:
             return cache[1]
diff --git a/src/superclaude/cli/observe/commands.py b/src/superclaude/cli/observe/commands.py
index 41a6209f9..7a15e54a8 100644
--- a/src/superclaude/cli/observe/commands.py
+++ b/src/superclaude/cli/observe/commands.py
@@ -127,7 +127,7 @@ class Options:
     run_id: str | None = None
     snapshot: str | None = None
     questions: bool = False  # R2: list the coordinator questions of the one --run Run
-    sweep_dir: str | None = None  # folder of the sweep JSON files
+    sweep_dir: str | None = None  # folder that holds the sweep's latest.json
     sweep_max_age: float | None = None  # seconds; the view derives "stale" from it
 
 
@@ -513,8 +513,8 @@ def _check_run(
     "sweep_dir",
     type=click.Path(file_okay=False),
     default=None,
-    help="Read the newest sweep JSON file from this folder (default: .dev/sweeps of the "
-    "nearest parent folder, live only).",
+    help="Read latest.json (the sweep's current file) from this folder (default: "
+    ".dev/sweeps of the nearest parent folder, live only).",
 )
 @click.option(
     "--sweep-max-age",
diff --git a/src/superclaude/cli/observe/fixtures/sweeps/20261108-120000-sweep.json b/src/superclaude/cli/observe/fixtures/sweeps/latest.json
similarity index 100%
rename from src/superclaude/cli/observe/fixtures/sweeps/20261108-120000-sweep.json
rename to src/superclaude/cli/observe/fixtures/sweeps/latest.json
diff --git a/src/superclaude/cli/observe/sweepfile.py b/src/superclaude/cli/observe/sweepfile.py
index 5e34f2eea..d8de5598e 100644
--- a/src/superclaude/cli/observe/sweepfile.py
+++ b/src/superclaude/cli/observe/sweepfile.py
@@ -9,7 +9,6 @@ from __future__ import annotations
 
 import json
 import os
-import re
 import stat
 from dataclasses import dataclass, field, replace
 from datetime import datetime, timezone
@@ -25,18 +24,16 @@ from superclaude.cli.observe.sanitize import sanitize
 # 1,797,752 bytes, so 2 MiB).
 SWEEP_FILE_MAX_BYTES = 2 * 1024 * 1024
 SWEEP_FILE_FACTOR = 8
-# The sweep never deletes reports and leaves two files (.md and .json) per run. Basis: about 4
-# runs a day for a year is 2 * 4 * 365 = 2920 files; the bound leaves room above that, and a
-# folder over it is reported as `too-many` instead of being scanned for ever.
-SWEEP_DIR_MAX_ENTRIES = 5000
-SWEEP_DIR_YEARLY_FILES = 2 * 4 * 365
+# The one file the reader opens: the sweep swaps the same JSON onto it by rename after every
+# successful run (superclaude.cli.sweep.commands.LATEST_NAME is the same text; a test pins it),
+# so the folder is never scanned and its size does not matter.
+LATEST_NAME = "latest.json"
 
 NOT_CONFIGURED = "NOT_CONFIGURED"
 ABSENT = "ABSENT"
 OK = "OK"
 UNAVAILABLE = "UNAVAILABLE"
 
-_NAME = re.compile(r"^\d{8}-\d{6}-sweep(-(\d+))?\.json$")
 # Same text as NOTE_DUPLICATE_DISPATCH in superclaude.cli.sweep.classify (a test pins it).
 _DUPLICATE_NOTE = "conflict: duplicate Dispatch rows disagree"
 _ORCA = "orca:"
@@ -130,38 +127,6 @@ def find_sweep_dir(
     return None
 
 
-def _newest(folder: Path) -> tuple[str | None, str | None]:
-    """(file name, failure reason). Name is None when nothing matched or the scan failed."""
-    best: tuple[int, int] | None = None
-    best_name: str | None = None
-    seen = 0
-    try:
-        with os.scandir(folder) as it:
-            for entry in it:
-                seen += 1
-                if seen > SWEEP_DIR_MAX_ENTRIES:
-                    return None, "too-many"
-                match = _NAME.match(entry.name)
-                if match is None:
-                    continue
-                try:
-                    if not entry.is_file(follow_symlinks=False):
-                        continue
-                    mtime = entry.stat(follow_symlinks=False).st_mtime_ns
-                except OSError:
-                    continue
-                key = (mtime, int(match.group(2)) if match.group(2) else 1)
-                if best is None or key > best:
-                    best, best_name = key, entry.name
-    except FileNotFoundError:
-        return None, "no-file"
-    except NotADirectoryError:
-        return None, "no-file"
-    except OSError:
-        return None, "unreadable"
-    return (best_name, None) if best_name else (None, "no-file")
-
-
 def _read_bytes(path: Path) -> tuple[bytes | None, str | None]:
     flags = os.O_RDONLY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0)
     try:
@@ -169,7 +134,7 @@ def _read_bytes(path: Path) -> tuple[bytes | None, str | None]:
     except FileNotFoundError:
         return None, "no-file"
     except OSError as exc:
-        # A symlink swapped in after the scan fails with ELOOP (or EMLINK on some systems).
+        # A symlink fails with ELOOP (or EMLINK on some systems).
         if exc.errno in (40, 31):
             return None, "not-regular"
         return None, "unreadable"
@@ -319,31 +284,20 @@ def read_sweep(
     auto_search: bool = False,
     cwd: str | None = None,
 ) -> SweepRead:
-    """Find and read the newest sweep JSON file; never raises."""
+    """Read ``latest.json`` in the sweep folder; never raises, never scans the folder."""
     try:
         folder = find_sweep_dir(sweep_dir, auto_search, cwd)
         if folder is None:
             return SweepRead(state=NOT_CONFIGURED)
         where = sanitize(str(folder))
-        name, reason = _newest(folder)
-        if name is None:
-            return replace(
-                _fail(
-                    ABSENT if reason == "no-file" else UNAVAILABLE, reason or "no-file"
-                ),
-                folder=where,
-            )
-        data, reason = _read_bytes(folder / name)
-        shown = sanitize(name)
+        data, reason = _read_bytes(folder / LATEST_NAME)
         if data is None:
+            if reason == "no-file":  # nothing exists, so no file name is shown
+                return replace(_fail(ABSENT, "no-file"), folder=where)
             return replace(
-                _fail(
-                    UNAVAILABLE if reason != "no-file" else ABSENT,
-                    reason or "unreadable",
-                    shown,
-                ),
-                folder=where,
+                _fail(UNAVAILABLE, reason or "unreadable", LATEST_NAME), folder=where
             )
+        shown = LATEST_NAME
         return replace(parse_sweep(data, shown), folder=where)
     except Exception:  # noqa: BLE001 - the observer never stops on this reader
         return _fail(UNAVAILABLE, "unreadable")
diff --git a/tests/observe/test_collector.py b/tests/observe/test_collector.py
index b136c9e78..cc5ef465a 100644
--- a/tests/observe/test_collector.py
+++ b/tests/observe/test_collector.py
@@ -4,6 +4,7 @@ from __future__ import annotations
 
 import dataclasses
 import json
+import os
 import re
 import threading
 import time
@@ -718,7 +719,7 @@ def test_link_without_questions_is_off(fake_clock, argv_log):
 
 # -- the sweep file (issue 706, Task 11) --------------------------------------------------------
 
-SWEEP_NAME = "20261203-120000-sweep.json"
+SWEEP_NAME = "latest.json"  # the one file the reader opens
 
 
 def sweep_doc(tag="a"):
@@ -820,7 +821,7 @@ def test_an_unchanged_file_is_not_read_again_and_reuses_the_read(
     assert len(calls) == 1 and second.sweep is first.sweep
 
 
-def test_changed_failed_deleted_and_newer_files_are_read_again(
+def test_changed_failed_deleted_and_swapped_files_are_read_again(
     tmp_path, fake_clock, argv_log, monkeypatch
 ):
     path = tmp_path / SWEEP_NAME
@@ -843,11 +844,22 @@ def test_changed_failed_deleted_and_newer_files_are_read_again(
     assert collector.run_once().sweep.state == "OK"
     path.unlink()  # a deleted file
     assert collector.run_once().sweep.state == "ABSENT"
-    newer = tmp_path / "20261203-130000-sweep.json"
-    newer.write_text(sweep_doc("n"), encoding="utf-8")  # a different newest file
-    assert collector.run_once().sweep.report_path == "/repo/n.md"
+    path.write_text(sweep_doc("a"), encoding="utf-8")
+    assert collector.run_once().sweep.report_path == "/repo/a.md"
     n = len(calls)
-    assert collector.run_once().sweep.state == "OK" and len(calls) == n
+    # the sweep swaps the file in by rename: a new inode, so it is read again even when the
+    # size and the modification time are equal
+    old = path.stat()
+    swap = tmp_path / ".swap.tmp"
+    swap.write_text(sweep_doc("z"), encoding="utf-8")  # the same length as "a"
+    os.utime(swap, ns=(old.st_atime_ns, old.st_mtime_ns))
+    os.replace(swap, path)
+    new = path.stat()
+    assert (new.st_size, new.st_mtime_ns) == (old.st_size, old.st_mtime_ns)
+    assert new.st_ino != old.st_ino
+    assert collector.run_once().sweep.report_path == "/repo/z.md"
+    assert len(calls) == n + 1
+    assert collector.run_once().sweep.state == "OK" and len(calls) == n + 1
 
 
 def test_a_fixture_collector_reads_its_own_sweep_folder_and_never_searches(
@@ -867,7 +879,7 @@ def test_a_fixture_collector_reads_its_own_sweep_folder_and_never_searches(
         FixtureSource("base"), fake_clock, sweep_dir=tmp_path, sweep_auto_search=True
     )
     result = collector.run_once()
-    assert result.sweep.state == "OK" and result.sweep.file_name.endswith("-sweep.json")
+    assert result.sweep.state == "OK" and result.sweep.file_name == "latest.json"
     assert all(
         d == FixtureSource("base").sweep_dir and auto is False for d, auto in seen
     )
diff --git a/tests/observe/test_commands.py b/tests/observe/test_commands.py
index 2b5d2ddb7..a60975810 100644
--- a/tests/observe/test_commands.py
+++ b/tests/observe/test_commands.py
@@ -930,9 +930,12 @@ def test_fixture_replay_reads_its_own_sweep_files_and_never_the_real_folder(
     root = Path(__file__).resolve().parents[2]
     monkeypatch.chdir(root)  # inside this checkout
     opened = []
-    real_scandir = os.scandir
+    real_open, real_stat = os.open, os.stat
     monkeypatch.setattr(
-        os, "scandir", lambda p=".": opened.append(str(p)) or real_scandir(p)
+        os, "open", lambda p, *a, **k: opened.append(str(p)) or real_open(p, *a, **k)
+    )
+    monkeypatch.setattr(
+        os, "stat", lambda p, *a, **k: opened.append(str(p)) or real_stat(p, *a, **k)
     )
     seen = []
     real = Collector.run_once
@@ -941,6 +944,11 @@ def test_fixture_replay_reads_its_own_sweep_files_and_never_the_real_folder(
     )
     code, _ = once(Options(once=True, fixture="base"), deps_for(fake_clock))
     assert code == 0 and seen[0].sweep.state == "OK"
-    assert seen[0].sweep.file_name.endswith("-sweep.json")
-    assert all(Path(p) != root / ".dev" / "sweeps" for p in opened)
-    assert any(Path(p) == FixtureSource("base").sweep_dir for p in opened)
+    assert seen[0].sweep.file_name == "latest.json"
+    # no scan any more: the proof is the files opened or stat-ed, which are under the fixture
+    # sweep folder and never under the real <root>/.dev/sweeps
+    real_folder = root / ".dev" / "sweeps"
+    assert not any(Path(p).is_relative_to(real_folder) for p in opened)
+    assert any(
+        Path(p) == FixtureSource("base").sweep_dir / "latest.json" for p in opened
+    )
diff --git a/tests/observe/test_sweep_labels.py b/tests/observe/test_sweep_labels.py
index ff20a8250..395fbf69b 100644
--- a/tests/observe/test_sweep_labels.py
+++ b/tests/observe/test_sweep_labels.py
@@ -30,7 +30,7 @@ def _result(clock, **kw):
     return collector.run_once()
 
 
-def good(clock, age, runs=("run-0",), folder=FOLDER, name="20261108-110000-sweep.json"):
+def good(clock, age, runs=("run-0",), folder=FOLDER, name="latest.json"):
     return SweepRead(
         state="OK",
         file_name=name,
@@ -148,7 +148,7 @@ def test_a_failed_read_with_no_limit_is_unknown_at_once(fake_clock):
 def test_last_good_is_stale_until_four_times_the_limit_then_unknown(fake_clock):
     under = text(fake_clock, failed(good(fake_clock, 4 * LIMIT - 1)), LIMIT)
     assert "stale (last good, read 39m ago)" in under
-    assert "20261108-110000-sweep.json" in under
+    assert "latest.json" in under
     over = text(fake_clock, failed(good(fake_clock, 4 * LIMIT)), LIMIT)
     assert over == "sweep data unavailable (parse); age unknown"
 
@@ -197,7 +197,7 @@ def test_last_good_is_dropped_when_the_run_sets_differ(fake_clock):
 
 
 def test_a_cycle_whose_read_was_skipped_still_gets_a_newer_age(tmp_path, fake_clock):
-    (tmp_path / "20261108-115000-sweep.json").write_text(
+    (tmp_path / "latest.json").write_text(
         json.dumps(
             {
                 "schema_version": 1,
diff --git a/tests/observe/test_sweepfile.py b/tests/observe/test_sweepfile.py
index 11c679344..8a62c8d90 100644
--- a/tests/observe/test_sweepfile.py
+++ b/tests/observe/test_sweepfile.py
@@ -13,9 +13,9 @@ import pytest
 from superclaude.cli.observe import sweepfile
 from superclaude.cli.observe.sweepfile import (
     ABSENT,
+    LATEST_NAME,
     NOT_CONFIGURED,
     OK,
-    SWEEP_DIR_MAX_ENTRIES,
     SWEEP_FILE_FACTOR,
     SWEEP_FILE_MAX_BYTES,
     UNAVAILABLE,
@@ -24,7 +24,7 @@ from superclaude.cli.observe.sweepfile import (
     read_sweep,
 )
 
-NAME = "20261203-120000-sweep.json"
+NAME = "latest.json"  # the one file the reader opens (the sweep swaps it in by rename)
 END_ISO = "2026-12-03T12:00:05Z"
 END_EPOCH = datetime(2026, 12, 3, 12, 0, 5, tzinfo=timezone.utc).timestamp()
 MARKER = "ASK-MARKER-9f3a"
@@ -127,23 +127,44 @@ def test_empty_folder(tmp_path):
 def test_folder_given_is_a_file(tmp_path):
     f = tmp_path / "plain"
     f.write_text("x")
-    assert reasons(read_sweep(f)) == (ABSENT, "no-file")
+    # the read goes through the file ("plain/latest.json"), which fails with ENOTDIR
+    assert reasons(read_sweep(f)) == (UNAVAILABLE, "unreadable")
 
 
-def test_newest_by_mtime_and_numeric_suffix(tmp_path):
+def test_only_latest_json_is_read_and_timestamped_reports_are_ignored(tmp_path):
     t = 1_700_000_000_000_000_000
-    put(tmp_path, "20261203-120000-sweep-2.json", doc(report_path="two"), t)
-    put(tmp_path, "20261203-120000-sweep-10.json", doc(report_path="ten"), t)
-    put(tmp_path, "20261203-120000-sweep.json", doc(report_path="one"), t)
+    put(tmp_path, "20261203-120000-sweep.json", doc(report_path="old"), t)
+    put(tmp_path, "20261203-120000-sweep-2.json", doc(report_path="old2"), t)
+    assert reasons(read_sweep(tmp_path)) == (ABSENT, "no-file")  # no latest.json yet
+    put(tmp_path, NAME, doc(report_path="current"), t - 5)  # older mtime, still the one
     got = read_sweep(tmp_path)
-    assert got.state == OK and got.report_path == "ten"  # -10 beats -2, not text order
-    put(tmp_path, "20261203-120000-sweep-2.json", doc(report_path="two"), t + 5)
-    assert read_sweep(tmp_path).report_path == "two"  # mtime wins first
+    assert got.state == OK and got.report_path == "current"
+    assert got.file_name == "latest.json"
+
+
+def test_the_reader_never_scans_the_folder(tmp_path, monkeypatch):
+    for i in range(10_000):  # far above the old 5000-entry bound
+        (tmp_path / f"20261203-{i:06d}-sweep.md").write_text("x")
+    put(tmp_path, NAME, doc(report_path="current"))
+
+    def scanned(*_a, **_k):
+        raise AssertionError("the reader must not list the folder")
+
+    monkeypatch.setattr(sweepfile.os, "scandir", scanned)
+    monkeypatch.setattr(sweepfile.os, "listdir", scanned)
+    got = read_sweep(tmp_path)
+    assert got.state == OK and got.report_path == "current"
+
+
+def test_latest_name_is_the_name_the_sweep_writes():
+    from superclaude.cli.sweep import commands as sweep_commands
+
+    assert LATEST_NAME == sweep_commands.LATEST_NAME == "latest.json"
 
 
 def test_tmp_file_is_ignored(tmp_path):
     put(tmp_path, ".20261203-120000-sweep.json.tmp", doc())
-    put(tmp_path, "20261203-120000-sweep.json.tmp", doc())
+    put(tmp_path, ".latest.json.1.2.tmp", doc())
     put(tmp_path, "20261203-120000-sweep.md", b"# report")
     assert reasons(read_sweep(tmp_path)) == (ABSENT, "no-file")
 
@@ -154,22 +175,13 @@ def test_symlink_is_not_read(tmp_path):
     folder = tmp_path / "sweeps"
     folder.mkdir()
     (folder / NAME).symlink_to(target)
-    assert reasons(read_sweep(folder)) == (ABSENT, "no-file")
+    # O_NOFOLLOW refuses the link (ELOOP); this is also the symlink-swapped-in case
+    assert reasons(read_sweep(folder)) == (UNAVAILABLE, "not-regular")
 
 
-def test_directory_named_like_a_report_is_not_read(tmp_path):
+def test_directory_named_latest_json_is_not_read(tmp_path):
     (tmp_path / NAME).mkdir()
-    assert reasons(read_sweep(tmp_path)) == (ABSENT, "no-file")
-
-
-def test_symlink_swapped_in_after_scan_is_refused(tmp_path, monkeypatch):
-    target = tmp_path / "elsewhere.json"
-    target.write_text(json.dumps(doc()))
-    folder = tmp_path / "sweeps"
-    folder.mkdir()
-    (folder / NAME).symlink_to(target)
-    monkeypatch.setattr(sweepfile, "_newest", lambda _f: (NAME, None))
-    assert reasons(read_sweep(folder)) == (UNAVAILABLE, "not-regular")
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "not-regular")
 
 
 def test_opened_descriptor_must_be_regular(tmp_path, monkeypatch):
@@ -211,24 +223,13 @@ def test_read_never_goes_past_the_limit_plus_one(tmp_path, monkeypatch):
     assert sum(asked) <= 101
 
 
-def test_too_many_entries(tmp_path, monkeypatch):
-    monkeypatch.setattr(sweepfile, "SWEEP_DIR_MAX_ENTRIES", 5)
-    for i in range(6):
-        (tmp_path / f"other-{i}.txt").write_text("x")
-    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "too-many")
-    (tmp_path / "other-5.txt").unlink()
-    (tmp_path / "other-4.txt").unlink()
+def test_file_unreadable(tmp_path, monkeypatch):
     put(tmp_path, NAME, doc())
-    assert (
-        read_sweep(tmp_path).state == OK
-    )  # four others and the report: the bound exactly
-
 
-def test_dir_unreadable(tmp_path, monkeypatch):
-    def boom(_p):
+    def boom(*_a, **_k):
         raise PermissionError
 
-    monkeypatch.setattr(sweepfile.os, "scandir", boom)
+    monkeypatch.setattr(sweepfile.os, "open", boom)
     assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "unreadable")
 
 
@@ -613,11 +614,6 @@ def test_file_limit_is_a_stated_multiple_of_the_measured_fixture(tmp_path):
     assert len(got.rows) == 60
 
 
-def test_dir_limit_covers_a_year_of_two_files_per_run():
-    assert sweepfile.SWEEP_DIR_YEARLY_FILES == 2920
-    assert SWEEP_DIR_MAX_ENTRIES >= sweepfile.SWEEP_DIR_YEARLY_FILES
-
-
 # -- AC9: no process calls -----------------------------------------------------------------------------
 
 # Every import of `subprocess` and every call of `subprocess.*`, `os.system`, `os.popen` in

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents of the changed symbols not in the touched set: `read_sweep` is called by `superclaude.cli.observe.collector.Collector._read_sweep` (in the diff) only; `find_sweep_dir` stays (used by the collector); a repository search finds no remaining reference to `_newest`, `SWEEP_DIR_MAX_ENTRIES`, `SWEEP_DIR_YEARLY_FILES` or `too-many` under src/ or tests/observe (the search list is ./artifacts/task2-search-hits.md of the package, not a retry folder). The sweep side constant `LATEST_NAME` is in src/superclaude/cli/sweep/commands.py (task 1, already complete).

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
