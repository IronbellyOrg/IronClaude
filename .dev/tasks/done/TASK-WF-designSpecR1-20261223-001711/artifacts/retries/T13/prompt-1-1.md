eaf68504507bc8b30d92ca7e75e6a4cb928f026e
Review one task for spec compliance.

Task brief: 
## Task 13: Carry the progress band through the view and the snapshot export

Depends on: Task 11

Edit `src/superclaude/cli/observe/view.py`: `View` (line 373) gets a trailing field `progress: ProgressBand | None = None` after `sweep_age_seconds` (the band also carries the whole-document copy of `ConsumedProgress`, so the export reads it from the `View`; D-003), plus the frozen dataclasses `ProgressBand`, `ProjectRow` and `WorktreeRow` (section 3.4 and 6.2 of `./source.md`); `build_view` (line 1324) fills it only when `show_sweep` is true and `SweepRead.progress` is present. The band carries every worktree row in display order, the age in seconds, the stale flag and the coverage. Edit `src/superclaude/cli/observe/export.py` and `src/superclaude/cli/observe/snapshot.schema.json` so the snapshot gains an optional root `progress` holding the producer's progress document unchanged (the sanitized, bounded whole-document copy of Task 5, unknown fields included; D-003). The root of the snapshot stays closed, so the field `progress` is declared, and its inner schema is open (no `additionalProperties: false` inside it); the snapshot `schemaVersion` stays 1. The guard in `tests/observe/test_snapshot_schema.py` (`test_snapshots_carry_no_forbidden_keys_words_or_fixture_input_values`) lowercases the snapshot text and bans the word `worktree`, which the progress document's own keys `worktrees` and `worktreeKey` contain; that guard runs only over the fixture variants, which are built with `show_sweep` off and so carry no `progress`, and it stays unedited (D-003). The snapshot with a `progress` root is checked by a new test beside it that applies the same banned keys and the other banned words and allows `worktree` only inside the progress object's own key names and inside the `reason` values of the Task 1 enum (`worktree-not-readable`; R1:F2). With the sweep group off, the screen and the record stay byte-identical to the recorded release-1 surface. Dependents: `build_view` has 109 callers, mostly tests (`tests/observe/test_view.py`, `test_session.py`, `test_export.py`, `test_snapshot_schema.py`, `test_golden_contract.py`, `test_deep_nesting.py`, `test_sweep_join.py`).

Covers: REQ-1099001, REQ-1099004, REQ-1099006

Acceptance criteria:
- T13.AC1: With `show_sweep` false, `tests/observe/test_golden_contract.py` and the comparison against `tests/observe/golden_release1_surface.json` pass byte for byte.
- T13.AC2: `tests/observe/test_snapshot_schema.py` validates a snapshot with and without the root `progress` object, and rejects an unknown root key other than the declared one.
- T13.AC3: A sweep file whose `progress` object holds an unknown optional field (for example an extra key inside a package entry) gives a snapshot whose root `progress` still holds that field, and that snapshot validates (D-003).
- T13.AC4: `tests/observe/test_view.py` shows the band data for a fixture read: the project row holds the active count (with a `+?` marker when coverage is partial), done over total labelled `known tasks` under partial coverage, open, blocked, the Known measure (fully measurable active worktrees over active plus unknown worktrees, from the project counts of the document, as in `merged-requirements.md` section 6; D-005), awaiting final and the age. When `fit_budget` drops rows, only the task sums lose their tasks and `omittedWorktrees` counts the rows; the worktree counts `activeWorktrees` and `unknownWorktrees` are not decremented (section 4.6 of `./source.md`; D-005). A fixture with one fully measurable active worktree, one unknown worktree and one idle worktree gives Known 1 of 2: the idle worktree is in neither the numerator nor the denominator (D-005).
- T13.AC5: `uv run pytest tests/observe -q` passes with no edit to an existing assertion.
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: eaf68504507bc8b30d92ca7e75e6a4cb928f026e
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/observe/export.py b/src/superclaude/cli/observe/export.py
index cebcff6cd..4c1ff8bc9 100644
--- a/src/superclaude/cli/observe/export.py
+++ b/src/superclaude/cli/observe/export.py
@@ -219,6 +219,10 @@ def snapshot_dict(view: View) -> dict:
         snapshot["sweepState"] = view.sweep_state
         if view.sweep_age_seconds is not None:
             snapshot["sweepAgeSeconds"] = view.sweep_age_seconds
+    if view.progress is not None and view.progress.document is not None:
+        # Issue 1099: the producer's document unchanged (the sanitized, bounded copy, unknown
+        # fields included); its schema inside the snapshot is open.
+        snapshot["progress"] = view.progress.document
     if view.questions is not None:
         snapshot["questions"] = _questions_dict(view.questions)
     if meta.collection_state is not None:
diff --git a/src/superclaude/cli/observe/snapshot.schema.json b/src/superclaude/cli/observe/snapshot.schema.json
index 22209451c..aad70c0ae 100644
--- a/src/superclaude/cli/observe/snapshot.schema.json
+++ b/src/superclaude/cli/observe/snapshot.schema.json
@@ -94,7 +94,8 @@
     },
     "rows": {"type": "array", "items": {"$ref": "#/definitions/row"}},
     "sweepState": {"enum": ["ok", "stale", "skewed", "none", "unavailable", "notConfigured"]},
-    "sweepAgeSeconds": {"type": "integer", "minimum": 0}
+    "sweepAgeSeconds": {"type": "integer", "minimum": 0},
+    "progress": {"type": "object"}
   },
   "definitions": {
     "utcTime": {
diff --git a/src/superclaude/cli/observe/view.py b/src/superclaude/cli/observe/view.py
index 84547b461..dbd78b091 100644
--- a/src/superclaude/cli/observe/view.py
+++ b/src/superclaude/cli/observe/view.py
@@ -10,7 +10,7 @@ from __future__ import annotations
 
 import re
 from collections.abc import Mapping
-from dataclasses import dataclass, replace
+from dataclasses import dataclass, field, replace
 from enum import Enum
 from typing import Any
 
@@ -26,7 +26,8 @@ from superclaude.cli.observe.parse import (
     format_utc_iso,
     parse_timestamp,
 )
-from superclaude.cli.observe.sweepfile import progress_timed
+from superclaude.cli.observe.sanitize import sanitize
+from superclaude.cli.observe.sweepfile import iso_to_epoch, progress_timed
 
 KEY_NAMES = ("up", "down", "enter", "escape", "backspace", "ctrl_c", "text")
 
@@ -370,6 +371,71 @@ class Window:
     more_text: str  # "+N more" or ""
 
 
+@dataclass(frozen=True)
+class ProjectRow:
+    """The roll-up row of the progress band: counts only, never a percent or an estimate.
+
+    ``active`` and ``unknown`` are the worktree counts of the document (they are not decremented
+    when the producer drops rows to fit the file); ``omitted`` counts the dropped rows. The task
+    sums cover the known packages only: they are labelled ``known tasks`` when ``partial``.
+    ``known`` over ``known_of`` is the Known measure: fully measurable active worktrees over
+    active plus unknown worktrees (an idle worktree is in neither).
+    """
+
+    active: int | None
+    unknown: int | None
+    omitted: int | None
+    partial: bool  # coverage is not complete: the active count carries ``+?``
+    done: int | None
+    total: int | None
+    open: int | None
+    blocked: int | None
+    known: int
+    known_of: int | None
+    awaiting_final: int
+
+
+@dataclass(frozen=True)
+class WorktreeRow:
+    """One worktree of the band. ``key`` is the raw identity kept apart from the cleaned
+    ``label``, so two labels that clean to the same text never merge two records."""
+
+    key: str | None
+    label: str
+    active: bool | None
+    stage_word: str | None
+    stage_index: int | None
+    stage_of: int
+    basis: str | None
+    reason: (
+        str | None
+    )  # the worktree reason, else the first reason of an unknown package
+    done: int | None  # sums over the row's known packages (None when none is known)
+    total: int | None
+    blocked: int
+    retries: int | None
+    last_change_at: str | None
+    packages: int
+    milestones: tuple[int, int] | None  # (present, of) of a spec run; None for no run
+    measurable: (
+        bool  # active, and every package known (or a spec run with its milestones)
+    )
+
+
+@dataclass(frozen=True)
+class ProgressBand:
+    """What the terminal draws and the snapshot carries (issue 1099): the project row, every
+    worktree row in display order, the age of the document, the stale flag and the coverage."""
+
+    project: ProjectRow
+    rows: tuple[WorktreeRow, ...]
+    age_seconds: int | None
+    stale: bool
+    coverage: str | None
+    # The sanitized, bounded whole-document copy (unknown fields included) for the export.
+    document: dict | None = field(default=None, compare=False, hash=False, repr=False)
+
+
 @dataclass(frozen=True)
 class View:
     mode: str
@@ -426,6 +492,9 @@ class View:
     # the age None when the read is skewed, absent or has no collected.end).
     sweep_state: str | None = None
     sweep_age_seconds: int | None = None
+    # Issue 1099: the progress band, None unless the sweep is shown and its read holds a believed
+    # ``progress`` object. With the sweep group off this stays None and nothing else changes.
+    progress: ProgressBand | None = None
 
     def window(self, capacity: int | None) -> Window:
         """The rows that fit ``capacity`` lines, always including the selected visible row."""
@@ -563,6 +632,81 @@ def progress_for_view(read: Any, now: float) -> tuple[Any, str | None]:
     return progress, "ok"
 
 
+def _band_row(w: Any) -> WorktreeRow:
+    known = [p for p in w.packages if p.state == "ok" and p.tasks is not None]
+    milestones = (
+        (sum(1 for _, state in w.steps if state == "present"), len(w.steps))
+        if w.steps
+        else None
+    )
+    all_known = bool(w.packages) and len(known) == len(w.packages)
+    return WorktreeRow(
+        key=w.worktree_key,
+        label=sanitize(w.label if w.label is not None else (w.worktree_key or "")),
+        active=w.active,
+        stage_word=w.stage_word,
+        stage_index=w.stage_index,
+        stage_of=3,
+        basis=w.basis,
+        reason=w.reason or next((p.reason for p in w.packages if p.reason), None),
+        done=sum(p.tasks.complete for p in known) if known else None,
+        total=sum(p.tasks.total for p in known) if known else None,
+        blocked=sum(p.tasks.blocked for p in known),
+        retries=w.retries,
+        last_change_at=w.last_change_at,
+        packages=len(w.packages),
+        milestones=milestones,
+        measurable=w.active is True
+        and (all_known or (not w.packages and milestones is not None)),
+    )
+
+
+def _progress_band(read: Any, now: float, max_age: float | None) -> ProgressBand | None:
+    """The band of ``build_view``: None unless the read holds a believed progress object.
+
+    The clock rule is ``progress_for_view``. Stale follows the sweep age and ``--sweep-max-age``
+    (the same rule as the sweep line), or is set when the collector kept an older object; the
+    age counts from the object's own ``observedAt``.
+    """
+    progress, _state = progress_for_view(read, now)
+    if progress is None:
+        return None
+    rows = tuple(_band_row(w) for w in progress.worktrees)
+    project = progress.project
+    tasks = None if project is None else project.tasks
+    active = None if project is None else project.active
+    unknown = None if project is None else project.unknown
+    awaiting = {
+        p.package_key
+        for w in progress.worktrees
+        for p in w.packages
+        if p.phase == "awaiting-final" and p.package_key is not None
+    }
+    observed = iso_to_epoch(progress.observed_at)
+    swept = read.collected_end
+    return ProgressBand(
+        project=ProjectRow(
+            active=active,
+            unknown=unknown,
+            omitted=None if project is None else project.omitted,
+            partial=progress.coverage != "complete",
+            done=None if tasks is None else tasks.complete,
+            total=None if tasks is None else tasks.total,
+            open=None if tasks is None else tasks.open,
+            blocked=None if tasks is None else tasks.blocked,
+            known=sum(1 for r in rows if r.measurable),
+            known_of=None if active is None or unknown is None else active + unknown,
+            awaiting_final=len(awaiting),
+        ),
+        rows=rows,
+        age_seconds=None if observed is None else max(int(now - observed), 0),
+        stale=bool(read.progress_stale)
+        or (max_age is not None and swept is not None and now - swept > max_age),
+        coverage=progress.coverage,
+        document=progress.document,
+    )
+
+
 def _sweep_age(read: Any, now: float) -> str:
     return (
         "unknown"
@@ -1560,6 +1704,11 @@ def build_view(
         inspector_help=INSPECTOR_HELP if sweep_ctx is None else INSPECTOR_HELP_SWEEP,
         sweep_state=None if export_sweep is None else export_sweep[0],
         sweep_age_seconds=None if export_sweep is None else export_sweep[1],
+        progress=(
+            _progress_band(sweep_read, clock.wall(), sweep_max_age)
+            if show_sweep
+            else None
+        ),
         questions=panel,
         desk=_desk(
             panel,
diff --git a/tests/observe/test_progress_view.py b/tests/observe/test_progress_view.py
new file mode 100644
index 000000000..9af8ceab1
--- /dev/null
+++ b/tests/observe/test_progress_view.py
@@ -0,0 +1,343 @@
+"""The progress band in the view and the snapshot (issue 1099, Task 13).
+
+``build_view`` fills ``View.progress`` only when the sweep group is shown and the sweep read holds
+a believed ``progress`` object (the clock rule is ``progress_for_view``); the snapshot export
+carries the producer's document unchanged under an optional root ``progress``.
+"""
+
+from __future__ import annotations
+
+import copy
+import dataclasses
+import json
+from datetime import datetime, timezone
+
+import pytest
+from jsonschema import Draft7Validator
+
+from superclaude.cli.observe import export
+from superclaude.cli.observe.adapter import LiveSource
+from superclaude.cli.observe.collector import Collector
+from superclaude.cli.observe.sweepfile import SweepRead, parse_sweep
+from superclaude.cli.observe.view import ProgressBand, Session, build_view
+from tests.observe.conftest import (
+    SCHEMA,
+    FakeDiscover,
+    FakeRunner,
+    make_envelope,
+    make_rows,
+)
+from tests.observe.test_snapshot_schema import (
+    FORBIDDEN_KEYS,
+    FORBIDDEN_WORDS,
+    _only_keys,
+)
+from tests.observe.test_sweepfile import doc
+
+VALIDATOR = Draft7Validator(SCHEMA)
+LIMIT = 1200.0
+
+
+def iso(epoch: float) -> str:
+    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def tasks(total: int, complete: int, blocked: int = 0) -> dict:
+    return {
+        "total": total,
+        "complete": complete,
+        "open": total - complete,
+        "blocked": blocked,
+        "ruled": 0,
+    }
+
+
+def package(
+    key: str, total: int, complete: int, phase: str = "running", **over
+) -> dict:
+    out = {
+        "packageKey": key,
+        "planRevision": "a" * 16,
+        "sourceRevision": "b" * 16,
+        "inputRevision": "c" * 16,
+        "stage": {"index": 2, "of": 3},
+        "phase": phase,
+        "state": "ok",
+        "reason": None,
+        "tasks": tasks(total, complete),
+        "spec": None,
+    }
+    out.update(over)
+    return out
+
+
+def worktree(key: str, active, packages=(), **over) -> dict:
+    out = {
+        "worktreeKey": key,
+        "label": key,
+        "active": active,
+        "stage": {"word": "implement", "index": 2, "of": 3},
+        "basis": "ledger+plan",
+        "signals": {"retries": 1, "lastChangeAt": None},
+        "steps": [],
+        "packages": list(packages),
+    }
+    out.update(over)
+    return out
+
+
+def progress_doc(clock, **over) -> dict:
+    """One fully measurable active worktree, one unknown worktree and one idle worktree."""
+    seen = iso(clock.wall() - 40)
+    out = {
+        "schemaVersion": 1,
+        "producer": {"name": "superclaude-sweep", "version": "1"},
+        "projectKey": "/repo",
+        "revision": "0123456789abcdef",
+        "generatedAt": seen,
+        "observedAt": seen,
+        "coverage": "partial",
+        "project": {
+            "activeWorktrees": 1,
+            "unknownWorktrees": 1,
+            "omittedWorktrees": 0,
+            "finishedOrIdleWorktrees": 1,
+            "tasks": tasks(5, 3, blocked=1),
+            "stageCounts": {"implement": 1},
+        },
+        "worktrees": [
+            worktree("issue-1374", True, [package("TASK-WF-a-1", 5, 3)]),
+            worktree(
+                "issue-1301",
+                None,
+                [],
+                reason="no-evidence",
+                stage={"word": None, "index": None, "of": 3},
+                basis="unknown",
+            ),
+            worktree(
+                "issue-1099",
+                False,
+                [package("TASK-WF-b-1", 2, 2, phase="awaiting-final")],
+            ),
+        ],
+    }
+    out.update(over)
+    return out
+
+
+def sweep_read(clock, progress=..., **fields) -> SweepRead:
+    body = doc()
+    body["collected"] = {"start": iso(clock.wall() - 50), "end": iso(clock.wall() - 30)}
+    if progress is not ...:
+        body["progress"] = progress
+    read = parse_sweep(json.dumps(body).encode("utf-8"), "latest.json")
+    return dataclasses.replace(read, folder="/repo/.dev/sweeps", **fields)
+
+
+def result_of(clock):
+    rows = make_rows(1, 1)
+    runner = FakeRunner([], [(0, json.dumps(make_envelope(rows, total=1)))])
+    return Collector(LiveSource(runner, FakeDiscover([])), clock).run_once()
+
+
+def view_of(clock, read, show=True, limit=LIMIT):
+    result = dataclasses.replace(result_of(clock), sweep=read)
+    return build_view(result, Session(), clock, limit, show)
+
+
+# -- the band ---------------------------------------------------------------------------------
+
+
+def test_the_band_holds_the_project_row_and_every_worktree_row_in_display_order(
+    fake_clock,
+):
+    view = view_of(fake_clock, sweep_read(fake_clock, progress_doc(fake_clock)))
+
+    band = view.progress
+    assert isinstance(band, ProgressBand)
+    assert [r.key for r in band.rows] == ["issue-1374", "issue-1301", "issue-1099"]
+    project = band.project
+    assert (project.active, project.unknown, project.partial) == (1, 1, True)
+    assert (project.done, project.total, project.open, project.blocked) == (3, 5, 2, 1)
+    assert project.awaiting_final == 1  # the finished-by-tasks package of the idle row
+    assert (band.age_seconds, band.stale, band.coverage) == (40, False, "partial")
+    first, unknown, idle = band.rows
+    assert (first.done, first.total, first.stage_index, first.measurable) == (
+        3,
+        5,
+        2,
+        True,
+    )
+    assert (unknown.active, unknown.reason, unknown.done) == (None, "no-evidence", None)
+    assert idle.active is False and idle.measurable is False
+
+
+def test_known_is_measurable_active_over_active_plus_unknown_and_idle_is_in_neither(
+    fake_clock,
+):
+    view = view_of(fake_clock, sweep_read(fake_clock, progress_doc(fake_clock)))
+
+    project = view.progress.project
+    assert (project.known, project.known_of) == (1, 2)
+
+
+def test_dropped_rows_leave_the_worktree_counts_and_only_the_sums_change(fake_clock):
+    body = progress_doc(fake_clock)
+    body["project"].update(omittedWorktrees=4, tasks=tasks(0, 0))
+    body["worktrees"] = []  # the producer dropped every row
+
+    project = view_of(fake_clock, sweep_read(fake_clock, body)).progress.project
+
+    assert (project.active, project.unknown, project.omitted) == (1, 1, 4)
+    assert (project.total, project.known, project.known_of) == (0, 0, 2)
+
+
+def test_a_complete_coverage_has_no_partial_marker(fake_clock):
+    body = progress_doc(fake_clock, coverage="complete")
+
+    assert (
+        view_of(fake_clock, sweep_read(fake_clock, body)).progress.project.partial
+        is False
+    )
+
+
+def test_a_spec_run_row_carries_its_milestone_count_and_is_measurable(fake_clock):
+    body = progress_doc(fake_clock)
+    body["worktrees"] = [
+        worktree(
+            "issue-1099",
+            True,
+            stage={"word": None, "index": 1, "of": 3},
+            basis="artifact-presence",
+            steps=[
+                {"name": "seed-brief", "state": "present"},
+                {"name": "enrichment", "state": "missing"},
+                {"name": "merged-requirements", "state": "present"},
+                {"name": "return-contract", "state": "absent"},
+            ],
+        )
+    ]
+
+    row = view_of(fake_clock, sweep_read(fake_clock, body)).progress.rows[0]
+
+    assert (row.milestones, row.stage_index, row.measurable) == ((2, 4), 1, True)
+    assert (row.done, row.total) == (None, None)
+
+
+def test_the_label_is_cleaned_and_the_raw_key_is_kept_apart(fake_clock):
+    body = progress_doc(fake_clock)
+    body["worktrees"] = [
+        worktree("same", True, label="la\x1b[31mbel\x1b]0;t\x07"),
+        worktree("same-too", True, label="label"),
+    ]
+
+    rows = view_of(fake_clock, sweep_read(fake_clock, body)).progress.rows
+
+    assert [r.label for r in rows] == ["label", "label"]
+    assert [r.key for r in rows] == ["same", "same-too"]  # two records, never merged
+
+
+def test_the_stale_flag_follows_the_sweep_age_the_limit_and_a_kept_object(fake_clock):
+    body = progress_doc(fake_clock)
+    read = sweep_read(fake_clock, body)
+
+    assert view_of(fake_clock, read, limit=LIMIT).progress.stale is False
+    assert (
+        view_of(fake_clock, read, limit=10.0).progress.stale is True
+    )  # the sweep is older
+    kept = dataclasses.replace(read, progress_stale=True)
+    stale = view_of(fake_clock, kept, limit=LIMIT).progress
+    assert (
+        stale.stale is True and stale.age_seconds == 40
+    )  # the age is the object's own
+
+
+@pytest.mark.parametrize(
+    "case",
+    ["sweep off", "absent", "invalid", "ahead of the clock", "skewed read", "no read"],
+)
+def test_no_band_is_drawn_without_a_believed_object_or_with_the_sweep_off(
+    fake_clock, case
+):
+    ahead = progress_doc(fake_clock)
+    ahead["observedAt"] = iso(fake_clock.wall() + 31)
+    show = True
+    read = sweep_read(fake_clock, progress_doc(fake_clock))
+    if case == "sweep off":
+        show = False
+    elif case == "absent":
+        read = sweep_read(fake_clock)
+    elif case == "invalid":
+        read = sweep_read(fake_clock, "corrupt")
+    elif case == "ahead of the clock":
+        read = sweep_read(fake_clock, ahead)
+    elif case == "skewed read":
+        read = dataclasses.replace(read, collected_end=fake_clock.wall() + 120)
+    else:
+        read = None
+
+    assert view_of(fake_clock, read, show=show).progress is None
+
+
+# -- the snapshot -----------------------------------------------------------------------------
+
+
+def snapshot_of(view) -> dict:
+    return json.loads(export.snapshot_json(view))
+
+
+def test_a_snapshot_validates_with_and_without_the_root_progress_object(fake_clock):
+    with_progress = view_of(
+        fake_clock, sweep_read(fake_clock, progress_doc(fake_clock))
+    )
+    without = view_of(fake_clock, sweep_read(fake_clock))
+
+    snapshot = snapshot_of(with_progress)
+    assert VALIDATOR.is_valid(snapshot) and "progress" in snapshot
+    assert snapshot["schemaVersion"] == 1  # the snapshot version stays 1
+    plain = snapshot_of(without)
+    assert VALIDATOR.is_valid(plain) and "progress" not in plain
+    assert not VALIDATOR.is_valid(
+        {**snapshot, "progressX": {}}
+    )  # still closed at the root
+    assert not VALIDATOR.is_valid({**snapshot, "progress": "text"})
+
+
+def test_an_unknown_optional_field_of_the_document_reaches_the_snapshot_and_validates(
+    fake_clock,
+):
+    body = progress_doc(fake_clock)
+    body["worktrees"][0]["packages"][0]["extraNote"] = "kept"
+    body["futureGroup"] = {"x": [1, 2]}
+
+    snapshot = snapshot_of(view_of(fake_clock, sweep_read(fake_clock, body)))
+
+    assert snapshot["progress"]["worktrees"][0]["packages"][0]["extraNote"] == "kept"
+    assert snapshot["progress"]["futureGroup"] == {"x": [1, 2]}
+    assert VALIDATOR.is_valid(snapshot)
+
+
+def test_the_document_in_the_snapshot_is_the_producers_document_sanitized(fake_clock):
+    body = progress_doc(fake_clock)
+    sent = copy.deepcopy(body)
+
+    snapshot = snapshot_of(view_of(fake_clock, sweep_read(fake_clock, body)))
+
+    assert snapshot["progress"] == sent  # nothing added, dropped or recomputed
+
+
+def test_a_snapshot_with_progress_carries_no_forbidden_key_or_word(fake_clock):
+    """The guard of test_snapshot_schema runs over the fixture variants, which carry no
+    ``progress``. The same banned keys and words apply here; ``worktree`` is allowed only inside
+    the document's own key names and the ``worktree-not-readable`` reason word."""
+    body = progress_doc(fake_clock)
+    body["worktrees"][1]["reason"] = "worktree-not-readable"
+    snapshot = snapshot_of(view_of(fake_clock, sweep_read(fake_clock, body)))
+
+    key_names = {key for _, key in _only_keys(snapshot)}
+    assert key_names.isdisjoint(FORBIDDEN_KEYS), key_names & FORBIDDEN_KEYS
+    text = json.dumps(snapshot).lower()
+    for allowed in ("worktreekey", "worktrees", "worktree-not-readable"):
+        text = text.replace(allowed, "")
+    assert not any(word in text for word in FORBIDDEN_WORDS)
diff --git a/tests/observe/test_snapshot_schema.py b/tests/observe/test_snapshot_schema.py
index 02fdd2b8b..718ddd882 100644
--- a/tests/observe/test_snapshot_schema.py
+++ b/tests/observe/test_snapshot_schema.py
@@ -590,3 +590,23 @@ def test_snapshot_dict_and_json_agree_on_the_questions_group(fake_clock):
     assert (
         json.loads(snapshot_json(view))["questions"] == snapshot_dict(view)["questions"]
     )
+
+
+def test_a_snapshot_with_and_without_the_root_progress_object_validates(fake_clock):
+    from tests.observe.test_progress_view import (
+        progress_doc,
+        snapshot_of,
+        sweep_read,
+        view_of,
+    )
+
+    with_progress = snapshot_of(
+        view_of(fake_clock, sweep_read(fake_clock, progress_doc(fake_clock)))
+    )
+    without = snapshot_of(view_of(fake_clock, sweep_read(fake_clock)))
+
+    assert VALIDATOR.is_valid(with_progress) and "progress" in with_progress
+    assert VALIDATOR.is_valid(without) and "progress" not in without
+    assert not VALIDATOR.is_valid(
+        {**with_progress, "other": 1}
+    )  # the root stays closed
diff --git a/tests/observe/test_view.py b/tests/observe/test_view.py
index ca5dcf566..25cc38506 100644
--- a/tests/observe/test_view.py
+++ b/tests/observe/test_view.py
@@ -1403,3 +1403,31 @@ def test_r3_the_desk_is_none_with_the_link_off_or_no_question_selected(fake_cloc
     off = r3_result(r3_questions(("w-001", "q?")), fake_clock, link=False)
     assert build_view(off, selected, fake_clock).desk is None
     assert build_view(linked, selected, fake_clock).desk is not None
+
+
+# -- the progress band (issue 1099, Task 13); the cases are in test_progress_view.py ------------
+
+
+def test_the_progress_band_data_of_a_fixture_read(fake_clock):
+    from tests.observe.test_progress_view import progress_doc, sweep_read, view_of
+
+    band = view_of(
+        fake_clock, sweep_read(fake_clock, progress_doc(fake_clock))
+    ).progress
+
+    project = band.project
+    assert (project.active, project.partial, project.done, project.total) == (
+        1,
+        True,
+        3,
+        5,
+    )
+    assert (project.open, project.blocked, project.awaiting_final) == (2, 1, 1)
+    assert (project.known, project.known_of, band.age_seconds) == (1, 2, 40)
+    assert len(band.rows) == 3  # every row, in display order
+    assert (
+        view_of(
+            fake_clock, sweep_read(fake_clock, progress_doc(fake_clock)), show=False
+        ).progress
+        is None
+    )


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Task 13 edits src/superclaude/cli/observe/view.py (new frozen dataclasses ProjectRow, WorktreeRow, ProgressBand; View gains the trailing field `progress: ProgressBand | None = None` after sweep_age_seconds; new _band_row and _progress_band; build_view fills `progress` only when show_sweep is true, through progress_for_view from Task 11, which applies the 30 second clock rule and the skew rule), src/superclaude/cli/observe/export.py (snapshot_dict adds the optional root `progress` holding view.progress.document), src/superclaude/cli/observe/snapshot.schema.json (declares `progress` as {"type": "object"}: the root stays closed, the inner schema is open; schemaVersion stays 1), and tests: new tests/observe/test_progress_view.py plus one appended test each in tests/observe/test_view.py and tests/observe/test_snapshot_schema.py (git diff --stat shows 48 insertions and no deletion in the two existing files, so no existing assertion changed). tests/observe/test_snapshot_schema.py::test_snapshots_carry_no_forbidden_keys_words_or_fixture_input_values is unedited. PKG = .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711.
Dependents: build_view has many callers (tests; observe/commands.py and render.py read View but do not construct it with positional progress). `uv run pytest tests/observe -q`: 1805 passed (PKG/artifacts/t13-observe-tests.log line 70), which includes tests/observe/test_golden_contract.py and the comparison against tests/observe/golden_release1_surface.json (show_sweep false). make lint-architecture passed (PKG/artifacts/t13-lint-architecture.log); ruff check and format clean.
Design choices to weigh against the plan text: the document copy rides in ProgressBand.document (field compare=False, hash=False, repr=False so View equality is unchanged); Known = rows that are active and fully measurable (every package ok with counts, or a spec run with milestones) over project.active + project.unknown from the document counts; awaiting final counts distinct package keys with phase awaiting-final over all rows; stale = the collector's progress_stale flag or sweep age over the --sweep-max-age limit (the stale rule of the sweep line); age counts from the object's own observedAt.
Where each AC clause is shown: AC1 golden byte for byte with show_sweep false: tests/observe/test_golden_contract.py in the log, and test_no_band_is_drawn_without_a_believed_object_or_with_the_sweep_off (tests/observe/test_progress_view.py:260, case "sweep off"). AC2 snapshot validates with and without the root progress object and rejects an unknown root key: tests/observe/test_snapshot_schema.py:595 and test_progress_view.py:290. AC3 unknown optional field reaches the snapshot and validates: test_progress_view.py:307. AC4 band data of a fixture read: tests/observe/test_view.py:1411 and test_progress_view.py:152 (project row), :176 (Known 1 of 2 with one measurable active, one unknown and one idle worktree), :185 (dropped rows: worktree counts not decremented, only sums change). AC5 whole suite passes: the log. Guard for the forbidden words with a progress root, allowing `worktree` only inside the document's key names and the worktree-not-readable reason: test_progress_view.py:330. The sanitized label with the raw key kept apart: :228.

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
