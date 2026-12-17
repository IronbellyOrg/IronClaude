2ba8d5b764535a5610f87b0cff07c113276aa47e
Review one task for spec compliance.

Task brief: ## Task 12: Show the age, the skew label and the stale label in the view

Depends on: Task 11

Gate: same as Task 10. The stale label needs no number from the owner: it is built behind `--sweep-max-age` now and only the choice of a number waits for the first DECISION NEEDED line.

In `src/superclaude/cli/observe/view.py`, compute the sweep file's age as the injected clock's wall time (`view.py` line 559) minus `collected_end`, on every cycle. A `collected_end` more than `SKEW_TOLERANCE_S = 1.0` seconds in the future shows the label "clock skew" and no age, and a skewed read is never used as last good. With no limit set the view shows the age and the note "no age limit set", never the word stale, and after a failed read shows "unknown" at once with no last-good fact. With `--sweep-max-age` set, a good read whose age is over the limit is labelled "stale"; after a failed read the previous good facts are labelled "stale (last good, read <age> ago)" only while the sweep folder the reader resolved is the folder of that last good read and the Run set the observer shows equals the `scope.runs` recorded in that last good read (read how `view.py` near line 603 and `snapshot.scope` expose the Runs first, and state the comparison used in the task result) and its age is under four times the limit, and then show "unknown". The constant `SKEW_TOLERANCE_S` has no field evidence behind it; say so in a code comment.

Acceptance criteria:
- T12.AC1: `tests/observe/test_view.py` covers: no file, a good read under the limit, a good read over the limit labelled stale, a skewed read (label "clock skew", no age), no limit with the note "no age limit set", a failed read with no limit (unknown at once, no last-good fact, no stale label, and the note "no age limit set" still shown), and a failed read with a limit (last good labelled stale until four times the limit, then unknown).
- T12.AC2: A test shows a skewed read followed by a failed read, with a limit set, gives "unknown" and never shows the skewed read's facts as last good.
- T12.AC3: A test shows a cycle whose read was skipped still gets a newer age than the cycle before it.
- T12.AC4: A test shows the last-good facts are dropped when the resolved sweep folder or the Run set differs from the recorded one.
- T12.AC5: A test run from a temporary folder with no ancestor `.dev/sweeps` shows the view says "sweep file: not configured".
- T12.AC6: Orca-derived lines are identical in every case above.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.
Start sha: 2ba8d5b764535a5610f87b0cff07c113276aa47e
Diff against the start snapshot: diff --git a/src/superclaude/cli/observe/collector.py b/src/superclaude/cli/observe/collector.py
index 2452e3b26..b727fe722 100644
--- a/src/superclaude/cli/observe/collector.py
+++ b/src/superclaude/cli/observe/collector.py
@@ -9,7 +9,7 @@ from __future__ import annotations
 
 import os
 import threading
-from dataclasses import dataclass
+from dataclasses import dataclass, replace
 from pathlib import Path
 from typing import Any, Protocol
 
@@ -231,6 +231,11 @@ class Collector:
         }
 
     # -- the sweep file --------------------------------------------------------------------
+    @property
+    def sweep_max_age(self) -> float | None:
+        """The ``--sweep-max-age`` limit in seconds, None when no limit is set."""
+        return self._sweep_max_age
+
     @property
     def sweep_last_good(self) -> SweepRead | None:
         """The previous good read; kept only when a max age is set, else always None."""
@@ -269,6 +274,8 @@ class Collector:
                 self._sweep_last_good = read
         else:
             self._sweep_cache = None
+            if self._sweep_last_good is not None:  # only ever set when a limit is set
+                read = replace(read, last_good=self._sweep_last_good)
         return read
 
     def _question_fields(
diff --git a/src/superclaude/cli/observe/commands.py b/src/superclaude/cli/observe/commands.py
index 0a3b8f4b7..41a6209f9 100644
--- a/src/superclaude/cli/observe/commands.py
+++ b/src/superclaude/cli/observe/commands.py
@@ -265,7 +265,7 @@ def run_once(options: Options, deps: Deps) -> int:
     )
     result = collector.run_once()
     session = apply_cycle(Session(), result, clock)
-    view = build_view(result, session, clock)
+    view = build_view(result, session, clock, options.sweep_max_age, True)
     if options.width is not None:  # the width-bound screen, through a recorded console
         policy = _policy_maker(options, deps)()
         styled = policy.color_system is not None and _stdout_is_tty(deps)
@@ -328,6 +328,7 @@ def run_loop(
 ) -> int:
     """Poll, read keys, redraw. Keys change the session only; ``q`` or Ctrl-C ends it."""
     session = Session()
+    limit = getattr(collector, "sweep_max_age", None)  # a stand-in collector has none
     seen = -1
     written = 0
     message: str | None = None
@@ -346,10 +347,10 @@ def run_loop(
                         result.cycle
                     )  # exactly one write per cycle, after failures too
                     failure = _write_snapshot(
-                        build_view(result, session, clock), snapshot_file
+                        build_view(result, session, clock, limit, True), snapshot_file
                     )
                     message = failure or message
-            view = build_view(result, session, clock)
+            view = build_view(result, session, clock, limit, True)
             key = keys.read(READ_TIMEOUT)
             if key is not None:
                 session, effect = apply_key(session, key, view, clock)
@@ -364,7 +365,7 @@ def run_loop(
                         message = f"exported {target}"
                     except OSError as exc:
                         message = f"export failed: {exc}"
-                view = build_view(result, session, clock)
+                view = build_view(result, session, clock, limit, True)
             if keys.consume_redraw():
                 dirty = True
             now = clock.monotonic()
diff --git a/src/superclaude/cli/observe/sweepfile.py b/src/superclaude/cli/observe/sweepfile.py
index 1f05b0707..5e34f2eea 100644
--- a/src/superclaude/cli/observe/sweepfile.py
+++ b/src/superclaude/cli/observe/sweepfile.py
@@ -11,7 +11,7 @@ import json
 import os
 import re
 import stat
-from dataclasses import dataclass, field
+from dataclasses import dataclass, field, replace
 from datetime import datetime, timezone
 from pathlib import Path
 from types import MappingProxyType
@@ -82,6 +82,11 @@ class SweepRead:
     cut: bool = False
     ask_relay_scan: str | None = None
     ask_relay_lapsed: bool | None = None
+    # The folder the reader resolved (None when it found none). Set by read_sweep only.
+    folder: str | None = None
+    # Set only by the collector, on a failed read while a max age is set: the previous good
+    # read. The reader never sets it.
+    last_good: "SweepRead | None" = None
 
 
 class _DuplicateKey(Exception):
@@ -319,19 +324,26 @@ def read_sweep(
         folder = find_sweep_dir(sweep_dir, auto_search, cwd)
         if folder is None:
             return SweepRead(state=NOT_CONFIGURED)
+        where = sanitize(str(folder))
         name, reason = _newest(folder)
         if name is None:
-            return _fail(
-                ABSENT if reason == "no-file" else UNAVAILABLE, reason or "no-file"
+            return replace(
+                _fail(
+                    ABSENT if reason == "no-file" else UNAVAILABLE, reason or "no-file"
+                ),
+                folder=where,
             )
         data, reason = _read_bytes(folder / name)
         shown = sanitize(name)
         if data is None:
-            return _fail(
-                UNAVAILABLE if reason != "no-file" else ABSENT,
-                reason or "unreadable",
-                shown,
+            return replace(
+                _fail(
+                    UNAVAILABLE if reason != "no-file" else ABSENT,
+                    reason or "unreadable",
+                    shown,
+                ),
+                folder=where,
             )
-        return parse_sweep(data, shown)
+        return replace(parse_sweep(data, shown), folder=where)
     except Exception:  # noqa: BLE001 - the observer never stops on this reader
         return _fail(UNAVAILABLE, "unreadable")
diff --git a/src/superclaude/cli/observe/view.py b/src/superclaude/cli/observe/view.py
index f4eb9855b..af3a56d30 100644
--- a/src/superclaude/cli/observe/view.py
+++ b/src/superclaude/cli/observe/view.py
@@ -33,6 +33,13 @@ PRODUCER_NAME = "superclaude-observe"
 STALE_SECONDS = (
     45.0  # three intervals without a successful poll, on the monotonic clock
 )
+# A sweep file's collected_end this far past the clock reads as clock skew. No field evidence
+# is behind this number; revisit it if the file ever crosses hosts.
+SKEW_TOLERANCE_S = 1.0
+SWEEP_LAST_GOOD_FACTOR = (
+    4  # last-good facts show only while younger than this many limits
+)
+SWEEP_NO_LIMIT = "no age limit set"
 HISTORICAL_STATES = ("released", "retained")
 CHANGE_KEY_FIELDS = (
     "stage_worker",
@@ -376,6 +383,9 @@ class View:
     # scope, the unknown source counts, ``runs seen`` and the three unavailable tokens.
     screen_header1: str = ""
     screen_counts_tokens: tuple[CountsToken, ...] = ()
+    # Screen and inspector only (never the record or snapshot): the sweep line, None when no
+    # sweep read exists.
+    sweep_text: str | None = None
 
     def window(self, capacity: int | None) -> Window:
         """The rows that fit ``capacity`` lines, always including the selected visible row."""
@@ -488,7 +498,79 @@ def _field(row: Row, attr: str) -> str:
     return text_of(value)
 
 
-def _inspector(row: Row, result: Any, snapshot: Any) -> tuple[tuple[str, str], ...]:
+def _sweep_skewed(read: Any, now: float) -> bool:
+    end = read.collected_end
+    return end is not None and end - now > SKEW_TOLERANCE_S
+
+
+def _sweep_age(read: Any, now: float) -> str:
+    return (
+        "unknown"
+        if read.collected_end is None
+        else format_age(now - read.collected_end)
+    )
+
+
+def _last_good_usable(
+    read: Any, now: float, max_age: float | None, rows: tuple[Row, ...]
+) -> bool:
+    """The previous good read may be shown only when all of these hold: a limit is set; it is
+    a good, unskewed read; it came from the folder the reader resolved now; every Run the
+    observer shows (the ``run_id`` of each merged row) equals its recorded ``scope_runs`` as a
+    set (a row with an unknown Run is not a string, so it makes the sets differ and drops
+    the facts); and its age is under four times the limit."""
+    last = read.last_good
+    if max_age is None or last is None or last.state != "OK":
+        return False
+    if _sweep_skewed(last, now) or last.collected_end is None:
+        return False
+    if last.folder is None or last.folder != read.folder:
+        return False
+    shown = {r.run_id for r in rows}
+    if shown != set(last.scope_runs):
+        return False
+    return now - last.collected_end < SWEEP_LAST_GOOD_FACTOR * max_age
+
+
+def _sweep_text(
+    read: Any, now: float, max_age: float | None, rows: tuple[Row, ...]
+) -> str | None:
+    """The one sweep line (screen and inspector); None when no sweep read exists."""
+    if read is None:
+        return None
+    state = read.state
+    if state == "NOT_CONFIGURED":
+        return "sweep file: not configured"
+    if state == "OK":
+        if _sweep_skewed(read, now):
+            return "sweep file: clock skew"
+        text = f"sweep file: age {_sweep_age(read, now)}"
+        if max_age is None:
+            return f"{text} ({SWEEP_NO_LIMIT})"
+        if read.collected_end is None or now - read.collected_end > max_age:
+            return f"{text}, stale"
+        return text
+    base = (
+        "sweep file: none found"
+        if state == "ABSENT"
+        else f"sweep data unavailable ({read.reason or 'unreadable'})"
+    )
+    if max_age is None:
+        return f"{base}; age unknown ({SWEEP_NO_LIMIT})" if state != "ABSENT" else base
+    if read.last_good is None:
+        return base if state == "ABSENT" else f"{base}; age unknown"
+    if _last_good_usable(read, now, max_age, rows):
+        last = read.last_good
+        return (
+            f"{base}; last good {last.file_name or 'file'}: "
+            f"stale (last good, read {_sweep_age(last, now)} ago)"
+        )
+    return f"{base}; age unknown"
+
+
+def _inspector(
+    row: Row, result: Any, snapshot: Any, sweep_text: str | None = None
+) -> tuple[tuple[str, str], ...]:
     lines: list[tuple[str, str]] = [
         ("dispatchId", _field(row, "dispatch_id")),
         ("taskId", _field(row, "task_id")),
@@ -530,6 +612,8 @@ def _inspector(row: Row, result: Any, snapshot: Any) -> tuple[tuple[str, str], .
     if snapshot is not None:
         lines.append(("runs seen", aggregate(len(runs), unknown_runs)))
     lines.extend((fact, UNAVAILABLE) for fact in UNAVAILABLE_FACTS)
+    if sweep_text is not None:
+        lines.append(("sweep", sweep_text))
     if snapshot is not None:
         lines.extend(("source warning", warning) for warning in snapshot.warnings)
     if result.diagnostic:
@@ -554,6 +638,7 @@ def _row_view(
     changed: bool,
     mode: str,
     force_not_reobserved: bool = False,
+    sweep_text: str | None = None,
 ) -> RowView:
     stamp = parse_timestamp(row.evidence_last_observed_at)
     age = "unknown" if stamp is None else format_age(clock.wall() - stamp)
@@ -579,7 +664,7 @@ def _row_view(
         frozen=frozen,
         historical=is_historical(row),
         selected=selected,
-        inspector=_inspector(row, result, snapshot),
+        inspector=_inspector(row, result, snapshot, sweep_text),
         raw=row,
     )
 
@@ -965,8 +1050,18 @@ def _changes(rows: tuple[Row, ...], session: Session) -> tuple[frozenset, int]:
     return frozenset(flagged), len(flagged) + removed
 
 
-def build_view(result: Any, session: Session, clock: Any) -> View:
-    """Pure: the same inputs always give an equal ``View``. ``result`` is a ``CycleResult``."""
+def build_view(
+    result: Any,
+    session: Session,
+    clock: Any,
+    sweep_max_age: float | None = None,
+    show_sweep: bool = False,
+) -> View:
+    """Pure: the same inputs always give an equal ``View``. ``result`` is a ``CycleResult``.
+
+    ``sweep_max_age`` is the ``--sweep-max-age`` limit in seconds (None: no limit).
+    ``show_sweep`` switches the sweep line on (the commands do); off, the screen is the
+    recorded release-1 and link-off surface, byte for byte."""
     snapshot = result.snapshot
     coverage = result.coverage
     state = source_state(result, clock)
@@ -1010,11 +1105,17 @@ def build_view(result: Any, session: Session, clock: Any) -> View:
     if result.code == "overrun":
         cells.append(f"cycle overran ({int(result.duration)}s)")
     header2 = "  ".join(cells)
+    sweep_text = (
+        _sweep_text(getattr(result, "sweep", None), clock.wall(), sweep_max_age, rows)
+        if show_sweep
+        else None
+    )
     screen_header2 = "  ".join(
         [
             panel.screen_cell if panel is not None and c == messages_cell else c
             for c in cells
         ]
+        + ([sweep_text] if sweep_text is not None else [])
     )
 
     collected_text = _collected_text(coverage)
@@ -1058,6 +1159,7 @@ def build_view(result: Any, session: Session, clock: Any) -> View:
             selected=row.identity == session.selected,
             changed=row.identity in flagged,
             mode=mode,
+            sweep_text=sweep_text,
             **extra,
         )
 
@@ -1143,6 +1245,7 @@ def build_view(result: Any, session: Session, clock: Any) -> View:
         screen_header2=screen_header2,
         screen_header1=screen_header1,
         screen_counts_tokens=tuple(screen_tokens),
+        sweep_text=sweep_text,
         questions=panel,
         desk=_desk(
             panel,
diff --git a/tests/observe/test_collector.py b/tests/observe/test_collector.py
index dec9123b2..b136c9e78 100644
--- a/tests/observe/test_collector.py
+++ b/tests/observe/test_collector.py
@@ -788,6 +788,23 @@ def test_last_good_is_kept_after_a_failed_read_only_when_a_limit_is_set(
     assert no_limit.sweep_last_good is None
 
 
+def test_a_failed_read_carries_the_previous_good_read_only_when_a_limit_is_set(
+    tmp_path, fake_clock, argv_log
+):
+    path = tmp_path / SWEEP_NAME
+    path.write_text(sweep_doc(), encoding="utf-8")
+    with_limit = sweep_collector(tmp_path, fake_clock, argv_log, max_age=60.0)
+    no_limit = sweep_collector(tmp_path, fake_clock, argv_log)
+    firsts = [c.run_once().sweep for c in (with_limit, no_limit)]
+    assert all(f.state == "OK" and f.last_good is None for f in firsts)
+    assert firsts[0].folder == str(tmp_path)
+    path.unlink()
+    failed_limit, failed_none = (c.run_once().sweep for c in (with_limit, no_limit))
+    assert failed_limit.state == failed_none.state == "ABSENT"
+    assert failed_limit.last_good is firsts[0]
+    assert failed_none.last_good is None
+
+
 def test_an_unchanged_file_is_not_read_again_and_reuses_the_read(
     tmp_path, fake_clock, argv_log, monkeypatch
 ):
diff --git a/tests/observe/test_sweep_labels.py b/tests/observe/test_sweep_labels.py
new file mode 100644
index 000000000..1549c1709
--- /dev/null
+++ b/tests/observe/test_sweep_labels.py
@@ -0,0 +1,265 @@
+"""The sweep line of the view: age, "clock skew", "stale", last good (issue 706, Task 12)."""
+
+from __future__ import annotations
+
+import dataclasses
+import json
+
+import pytest
+
+from superclaude.cli.observe.adapter import LiveSource
+from superclaude.cli.observe.collector import Collector
+from superclaude.cli.observe.export import record_text, snapshot_json
+from superclaude.cli.observe.sweepfile import SweepRead
+from superclaude.cli.observe.view import SKEW_TOLERANCE_S, Session, build_view
+from tests.observe.conftest import (
+    FakeClock,
+    FakeDiscover,
+    FakeRunner,
+    make_envelope,
+    make_rows,
+)
+
+LIMIT = 600.0
+FOLDER = "/repo/.dev/sweeps"
+
+
+def _result(clock, **kw):
+    runner = FakeRunner([], [(0, json.dumps(make_envelope(make_rows(2, 1), total=2)))])
+    collector = Collector(LiveSource(runner, FakeDiscover([])), clock, **kw)
+    return collector.run_once()
+
+
+def good(clock, age, runs=("run-0",), folder=FOLDER, name="20261108-110000-sweep.json"):
+    return SweepRead(
+        state="OK",
+        file_name=name,
+        collected_end=clock.wall() - age,
+        scope_runs=runs,
+        folder=folder,
+    )
+
+
+def failed(last_good=None, state="UNAVAILABLE", folder=FOLDER, reason="parse"):
+    return SweepRead(state=state, reason=reason, folder=folder, last_good=last_good)
+
+
+def view_of(clock, sweep, limit=None, show=True):
+    result = dataclasses.replace(_result(clock), sweep=sweep)
+    return build_view(result, Session(), clock, limit, show)
+
+
+def text(clock, sweep, limit=None):
+    return view_of(clock, sweep, limit).sweep_text
+
+
+def orca_part(view):
+    """Everything Orca-derived, with the sweep text taken out of the screen strip."""
+    strip = view.screen_header2
+    if view.sweep_text:
+        strip = strip.replace("  " + view.sweep_text, "")
+    return (
+        view.header1,
+        view.header2,
+        view.freshness_cells,
+        view.counts_tokens,
+        view.screen_counts_tokens,
+        strip,
+        record_text(view),
+        snapshot_json(view),
+        tuple(
+            tuple(f for f in rv.inspector if f[0] != "sweep") for rv in view.all_rows
+        ),
+    )
+
+
+# -- the states ------------------------------------------------------------------------------
+
+
+def test_the_fixed_texts_for_not_configured_absent_and_unavailable(fake_clock):
+    assert (
+        text(fake_clock, SweepRead(state="NOT_CONFIGURED"))
+        == "sweep file: not configured"
+    )
+    assert text(fake_clock, SweepRead(state="ABSENT", reason="no-file")) == (
+        "sweep file: none found"
+    )
+    assert text(fake_clock, failed(reason="schema")).startswith(
+        "sweep data unavailable (schema)"
+    )
+
+
+def test_no_sweep_read_adds_nothing(fake_clock):
+    assert text(fake_clock, None) is None
+    view = view_of(fake_clock, None)
+    assert all(f[0] != "sweep" for rv in view.all_rows for f in rv.inspector)
+
+
+def test_a_good_read_under_the_limit_shows_its_age_and_no_label(fake_clock):
+    shown = text(fake_clock, good(fake_clock, 120), LIMIT)
+    assert shown == "sweep file: age 2m"
+    assert "stale" not in shown and "no age limit" not in shown
+
+
+def test_a_good_read_over_the_limit_is_labelled_stale(fake_clock):
+    shown = text(fake_clock, good(fake_clock, LIMIT + 60), LIMIT)
+    assert shown == "sweep file: age 11m, stale"
+
+
+def test_a_skewed_read_says_clock_skew_and_shows_no_age(fake_clock):
+    future = dataclasses.replace(
+        good(fake_clock, 0), collected_end=fake_clock.wall() + SKEW_TOLERANCE_S + 1
+    )
+    for limit in (None, LIMIT):
+        shown = text(fake_clock, future, limit)
+        assert shown == "sweep file: clock skew"
+    within = dataclasses.replace(
+        good(fake_clock, 0), collected_end=fake_clock.wall() + SKEW_TOLERANCE_S
+    )
+    assert "clock skew" not in text(fake_clock, within, LIMIT)
+
+
+def test_no_limit_shows_the_age_and_the_note_and_never_stale(fake_clock):
+    shown = text(fake_clock, good(fake_clock, 86400), None)
+    assert shown == "sweep file: age 24h (no age limit set)"
+    assert "stale" not in shown
+
+
+def test_a_failed_read_with_no_limit_is_unknown_at_once(fake_clock):
+    # no limit: the collector keeps no last good, so none can be attached
+    shown = text(fake_clock, failed(), None)
+    assert shown == "sweep data unavailable (parse); age unknown (no age limit set)"
+    assert "stale" not in shown and "20261108" not in shown
+    # even a last good that is somehow attached is never shown without a limit
+    shown = text(fake_clock, failed(good(fake_clock, 30)), None)
+    assert "stale" not in shown and "20261108" not in shown
+    assert "no age limit set" in shown
+
+
+# -- last good ---------------------------------------------------------------------------------
+
+
+def test_last_good_is_stale_until_four_times_the_limit_then_unknown(fake_clock):
+    under = text(fake_clock, failed(good(fake_clock, 4 * LIMIT - 1)), LIMIT)
+    assert "stale (last good, read 39m ago)" in under
+    assert "20261108-110000-sweep.json" in under
+    over = text(fake_clock, failed(good(fake_clock, 4 * LIMIT)), LIMIT)
+    assert over == "sweep data unavailable (parse); age unknown"
+
+
+def test_last_good_also_labels_an_absent_file(fake_clock):
+    shown = text(
+        fake_clock,
+        failed(good(fake_clock, 90), state="ABSENT", reason="no-file"),
+        LIMIT,
+    )
+    assert shown.startswith("sweep file: none found; last good")
+    assert "stale (last good, read 1m ago)" in shown
+
+
+def test_a_skewed_read_then_a_failed_read_is_unknown_and_shows_no_skewed_facts(
+    fake_clock,
+):
+    skewed = dataclasses.replace(
+        good(fake_clock, 0, name="SKEWED.json"),
+        collected_end=fake_clock.wall() + 3600,
+    )
+    shown = text(fake_clock, failed(skewed), LIMIT)
+    assert shown == "sweep data unavailable (parse); age unknown"
+    assert "SKEWED" not in shown and "stale" not in shown
+
+
+def test_last_good_is_dropped_when_the_folder_differs(fake_clock):
+    other = good(fake_clock, 60, folder="/elsewhere/.dev/sweeps")
+    assert text(fake_clock, failed(other), LIMIT).endswith("; age unknown")
+    assert "stale" not in text(fake_clock, failed(other), LIMIT)
+    nowhere = SweepRead(state="NOT_CONFIGURED", last_good=good(fake_clock, 60))
+    assert text(fake_clock, nowhere, LIMIT) == "sweep file: not configured"
+
+
+def test_last_good_is_dropped_when_the_run_sets_differ(fake_clock):
+    # the observer shows exactly run-0 (make_rows(2, 1)); the sets must be equal
+    assert "last good" in text(
+        fake_clock, failed(good(fake_clock, 60, runs=("run-0",))), LIMIT
+    )
+    for runs in (("run-0", "run-9"), ("run-9",), ()):
+        shown = text(fake_clock, failed(good(fake_clock, 60, runs=runs)), LIMIT)
+        assert shown.endswith("; age unknown") and "stale" not in shown
+
+
+# -- age on every cycle, no file, Orca lines ---------------------------------------------------
+
+
+def test_a_cycle_whose_read_was_skipped_still_gets_a_newer_age(tmp_path, fake_clock):
+    (tmp_path / "20261108-115000-sweep.json").write_text(
+        json.dumps(
+            {
+                "schema_version": 1,
+                "observed_at": "2026-11-08T11:59:00Z",
+                "collected": {
+                    "start": "2026-11-08T11:58:00Z",
+                    "end": "2026-11-08T11:59:00Z",
+                },
+                "scope": {"runs": ["run-0"], "root": "/repo"},
+                "rows": [],
+            }
+        ),
+        encoding="utf-8",
+    )
+    runner = FakeRunner([], [(0, json.dumps(make_envelope(make_rows(2, 1), total=2)))])
+    collector = Collector(
+        LiveSource(runner, FakeDiscover([])), fake_clock, sweep_dir=tmp_path
+    )
+    first = collector.run_once()
+    one = build_view(first, Session(), fake_clock, None, True).sweep_text
+    fake_clock.advance(600)
+    second = collector.run_once()
+    assert second.sweep is first.sweep  # the file was not read again
+    two = build_view(second, Session(), fake_clock, None, True).sweep_text
+    assert one == "sweep file: age 1m (no age limit set)"
+    assert two == "sweep file: age 11m (no age limit set)"
+
+
+def test_from_a_folder_with_no_ancestor_sweeps_the_screen_says_not_configured(
+    tmp_path, monkeypatch, fake_clock
+):
+    monkeypatch.chdir(tmp_path)
+    result = _result(fake_clock, sweep_auto_search=True)
+    view = build_view(result, Session(), fake_clock, None, True)
+    assert view.sweep_text == "sweep file: not configured"
+    assert "sweep file: not configured" in view.screen_header2
+    from superclaude.cli.observe.render import screen_lines
+    from superclaude.cli.observe.terminal import resolve_policy
+
+    lines = screen_lines(view, resolve_policy({}, "utf-8", {"ascii": False}, 160, 40))
+    assert any("sweep file: not configured" in line for line in lines)
+
+
+@pytest.mark.parametrize(
+    "make",
+    (
+        lambda c: SweepRead(state="NOT_CONFIGURED"),
+        lambda c: SweepRead(state="ABSENT", reason="no-file"),
+        lambda c: failed(),
+        lambda c: good(c, 120),
+        lambda c: good(c, 5000),
+        lambda c: dataclasses.replace(good(c, 0), collected_end=c.wall() + 99),
+        lambda c: failed(good(c, 60)),
+    ),
+)
+@pytest.mark.parametrize("limit", (None, LIMIT))
+def test_orca_derived_lines_are_identical_in_every_case(make, limit):
+    clock = FakeClock()
+    base = orca_part(view_of(clock, None, limit, show=False))
+    assert orca_part(view_of(clock, make(clock), limit)) == base
+
+
+def test_the_record_and_the_snapshot_carry_no_sweep_fact(fake_clock):
+    view = view_of(fake_clock, good(fake_clock, 120), LIMIT)
+    assert "sweep" not in record_text(view).lower()
+    assert "sweep" not in snapshot_json(view).lower()
+
+
+def test_the_inspector_carries_the_same_line(fake_clock):
+    view = view_of(fake_clock, good(fake_clock, 120), LIMIT)
+    assert ("sweep", "sweep file: age 2m") in view.all_rows[0].inspector

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/observe/view.py b/src/superclaude/cli/observe/view.py
index 950f94052..af3a56d30 100644
--- a/src/superclaude/cli/observe/view.py
+++ b/src/superclaude/cli/observe/view.py
@@ -516,9 +516,9 @@ def _last_good_usable(
 ) -> bool:
     """The previous good read may be shown only when all of these hold: a limit is set; it is
     a good, unskewed read; it came from the folder the reader resolved now; every Run the
-    observer shows (a known ``run_id`` of a merged row) is in its ``scope_runs`` (set
-    membership; a row with an unknown Run cannot be matched, so it drops the facts); and its
-    age is under four times the limit."""
+    observer shows (the ``run_id`` of each merged row) equals its recorded ``scope_runs`` as a
+    set (a row with an unknown Run is not a string, so it makes the sets differ and drops
+    the facts); and its age is under four times the limit."""
     last = read.last_good
     if max_age is None or last is None or last.state != "OK":
         return False
@@ -527,7 +527,7 @@ def _last_good_usable(
     if last.folder is None or last.folder != read.folder:
         return False
     shown = {r.run_id for r in rows}
-    if not all(isinstance(run, str) and run in last.scope_runs for run in shown):
+    if shown != set(last.scope_runs):
         return False
     return now - last.collected_end < SWEEP_LAST_GOOD_FACTOR * max_age
 
diff --git a/tests/observe/test_sweep_labels.py b/tests/observe/test_sweep_labels.py
index a63333ac3..1549c1709 100644
--- a/tests/observe/test_sweep_labels.py
+++ b/tests/observe/test_sweep_labels.py
@@ -177,12 +177,12 @@ def test_last_good_is_dropped_when_the_folder_differs(fake_clock):
     assert text(fake_clock, nowhere, LIMIT) == "sweep file: not configured"
 
 
-def test_last_good_is_dropped_when_a_shown_run_is_not_in_its_scope_runs(fake_clock):
-    # the observer shows run-0 (make_rows(2, 1))
+def test_last_good_is_dropped_when_the_run_sets_differ(fake_clock):
+    # the observer shows exactly run-0 (make_rows(2, 1)); the sets must be equal
     assert "last good" in text(
-        fake_clock, failed(good(fake_clock, 60, runs=("run-0", "run-9"))), LIMIT
+        fake_clock, failed(good(fake_clock, 60, runs=("run-0",))), LIMIT
     )
-    for runs in (("run-9",), ()):
+    for runs in (("run-0", "run-9"), ("run-9",), ()):
         shown = text(fake_clock, failed(good(fake_clock, 60, runs=runs)), LIMIT)
         assert shown.endswith("; age unknown") and "stale" not in shown
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T12.AC4 at=src/superclaude/cli/observe/view.py:530 anchor=the Run set the observer shows equals the scope.runs recorded in that last good read chk=y,n,n,n family=runset-equality fix=compare the shown Run set for equality with set(last.scope_runs) and change the test first=A1 origin=new: the code keeps the last good whenever every shown Run is in scope_runs (subset); the plan says the sets must be equal.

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
