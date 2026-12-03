fb339ef7f4405ce38e59a2e888aded62276b7398
Review one task for spec compliance.

Task brief: ## Task 7: Keep sweep content out of the export and the logs

Depends on: Task 6

Gate: the recorded answers of Q1 and Q7 must be readable in `./artifacts/owner-answers.md`.

In `src/superclaude/cli/observe/export.py` (the row builders `_row_line`, `_row_dict` and `snapshot_dict`; the question builders are not row builders), allow only these new fields into the record and the snapshot, and only when `show_sweep` is on (so the recorded release-1 records and snapshots stay byte-identical, including `tests/observe/golden_release1_records.json`, which is never regenerated; the release-1 harness `tests/observe/release1_surface.py` builds its view with `build_view`'s default `show_sweep` False and no sweep folder, so it stays identical; the real command always passes `show_sweep=True` (`commands.py` near lines 268, 350 and 353), so every live and `--once` record and snapshot then carries the three fields): the sweep state code, the file age in whole seconds (left out when the read is skewed or absent or its `collected_end` is None, and clamped to 0 when the read is within the skew tolerance of `SKEW_TOLERANCE_S` and the age would be negative, so it satisfies the `minimum 0` the schema gives such ages; `sweepAgeSeconds` is declared in the schema as `integer`, `minimum 0`, optional) and, per row, the lifecycle word (the string "unknown" for a row with no joined sweep row; the word is exported only when it is one of the sweep's closed set of lifecycle words, produced by `_lifecycle` in `src/superclaude/cli/sweep/classify.py` near lines 892 to 897 (`unknown`, `settled`, `running`; `report.py` only writes the field) and listed in the schema as an enum with "unknown", and any other text from the file exports as "unknown"). The three schema fields are optional (not in `required`), and a snapshot made with `show_sweep` off omits them. Names: root keys `sweepState` (a fixed enum, declared in the schema: `ok`, `stale`, `skewed`, `none` for no file found, `unavailable` for a failed read and for no read yet, and `notConfigured` when no folder is given; every state `_sweep_text` can produce maps to exactly one of them and no reason text or file text is ever exported; for a failed read that shows last-good facts it is the current read's state, with no age, and `sweepLifecycle` is "unknown" for every row, because last-good facts are never exported) and `sweepAgeSeconds`, row key `sweepLifecycle`. In the plain-text record (`record_text`, header lines then one `name=value | ...` line per row) the two root values are one new line placed after the existing header lines (line 0 and every existing header line unchanged) and `sweepLifecycle=<word>` is appended to each row line; the JSON snapshot carries them as root keys and a row key. The per-row word lives on `RowView`, which `export.py` reads. `View` today carries only `sweep_text`, so this task also adds to `View` (and fills in `build_view`) the state code, the age in seconds (None when skewed or absent) and a per-row lifecycle word, and `export.py` reads those fields, never `sweep_text` or the group lines. Two stage 1 tests pin the opposite and are migrated here: `test_the_record_and_the_snapshot_carry_no_sweep_fact` in `tests/observe/test_sweep_labels.py` (it asserts the word "sweep" is in neither the record nor the snapshot with `show_sweep` on) now asserts that only the three allowed fields appear, and the test next to it that compares the Orca-derived parts with and without a sweep read (`orca_part`, near lines 257 to 266) leaves the three allowed export fields out of the comparison. Evidence, summary, policy, safe-to-close reason, recommendation text, watcher state, worktree path, branch, links, `asks` and question text never enter the record, the snapshot or any log; error messages use fixed reason codes only. The snapshot is closed: add the three fields to `src/superclaude/cli/observe/snapshot.schema.json` (the root and row objects have `additionalProperties` false, pinned in `tests/observe/test_snapshot_schema.py`), and state in the task result whether `SCHEMA_VERSION` (`export.py`) stays 1: it stays 1 only if every reader of the snapshot found by a search of `src/` and `tests/` tolerates the new optional fields; list those readers.

Acceptance criteria:
- T7.AC1: A test in `tests/observe/test_export.py` feeds a sweep file whose `asks` hold a marker string (and a payload question whose ask holds another marker; the question subject, which the record already carries, is not used for a marker) and whose evidence, policy, safe-to-close reason, summary, recommendation, branch, issue link and worktree path hold other markers, and whose lifecycle holds a marker for one row (which must export as "unknown"), with both collapsible items expanded and the question text on screen, exports, and shows none of the markers appear in the record, the snapshot or any log line.
- T7.AC2: A test shows the record and the snapshot carry exactly the keys `sweepState`, `sweepAgeSeconds` and `sweepLifecycle` (the first two at the root, the third per row) and the schema file lists exactly these.
- T7.AC3: A test shows a good read exports the state code and the age as a whole number of seconds, a skewed read, an absent read and an OK read with no `collected_end` export no age, a read a few tenths of a second in the future exports age 0 and validates against the schema, every state `_sweep_text` can produce exports one of the six enum values, a matched row carries its lifecycle word and an unmatched row carries "unknown"; with `show_sweep` off none of the three fields appears and `golden_release1_records.json` and the release-1 snapshot tests pass unchanged.
- T7.AC4: The two migrated stage 1 tests pass in their new form.
- T7.AC5: `tests/observe/test_export.py` and `tests/observe/test_snapshot_schema.py` pass, the snapshot schema gains only the three allowed fields, and the task result lists every snapshot reader found by search and the `SCHEMA_VERSION` outcome.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: fb339ef7f4405ce38e59a2e888aded62276b7398
Diff against the start snapshot: diff --git a/src/superclaude/cli/observe/export.py b/src/superclaude/cli/observe/export.py
index 23aa55028..cebcff6cd 100644
--- a/src/superclaude/cli/observe/export.py
+++ b/src/superclaude/cli/observe/export.py
@@ -64,6 +64,8 @@ def _row_line(row: RowView) -> str:
     ]
     if row.flags:
         fields.append(("flags", ", ".join(row.flags)))
+    if row.sweep_lifecycle is not None:  # only with the sweep shown; a closed word
+        fields.append(("sweepLifecycle", row.sweep_lifecycle))
     line = " | ".join(f"{name}={value}" for name, value in fields)
     return sanitize(line, "line")  # one line per row, whatever the identifier held
 
@@ -81,6 +83,11 @@ def record_text(view: View) -> str:
         view.ledger_title,
     ]
     lines.extend(view.ledger_empty)
+    if view.sweep_state is not None:  # the two root sweep facts, after the header lines
+        age = ""
+        if view.sweep_age_seconds is not None:
+            age = f" | sweepAgeSeconds={view.sweep_age_seconds}"
+        lines.append(f"sweepState={view.sweep_state}{age}")
     lines.extend(_row_line(row) for row in view.all_rows)
     lines.extend(_question_lines(view))
     return "\n".join(sanitize(line, "line") for line in lines) + "\n"
@@ -152,6 +159,8 @@ def _row_dict(view_row: RowView) -> dict:
     absent = sorted(_KEY_OF_ATTR[a] for a in raw.absent_fields if a in _KEY_OF_ATTR)
     if absent:
         out["absentFields"] = absent
+    if view_row.sweep_lifecycle is not None:
+        out["sweepLifecycle"] = view_row.sweep_lifecycle
     return out
 
 
@@ -204,6 +213,12 @@ def snapshot_dict(view: View) -> dict:
         "counts": _unknown(meta.counts),
         "rows": [_row_dict(row) for row in view.all_rows],
     }
+    if (
+        view.sweep_state is not None
+    ):  # optional fields, present only with the sweep shown
+        snapshot["sweepState"] = view.sweep_state
+        if view.sweep_age_seconds is not None:
+            snapshot["sweepAgeSeconds"] = view.sweep_age_seconds
     if view.questions is not None:
         snapshot["questions"] = _questions_dict(view.questions)
     if meta.collection_state is not None:
diff --git a/src/superclaude/cli/observe/snapshot.schema.json b/src/superclaude/cli/observe/snapshot.schema.json
index 5dd6bf3b0..22209451c 100644
--- a/src/superclaude/cli/observe/snapshot.schema.json
+++ b/src/superclaude/cli/observe/snapshot.schema.json
@@ -92,7 +92,9 @@
         }
       }
     },
-    "rows": {"type": "array", "items": {"$ref": "#/definitions/row"}}
+    "rows": {"type": "array", "items": {"$ref": "#/definitions/row"}},
+    "sweepState": {"enum": ["ok", "stale", "skewed", "none", "unavailable", "notConfigured"]},
+    "sweepAgeSeconds": {"type": "integer", "minimum": 0}
   },
   "definitions": {
     "utcTime": {
@@ -151,7 +153,8 @@
         "nextAction": {"$ref": "#/definitions/text"},
         "orderUnknown": {"type": "boolean"},
         "notReobserved": {"type": "boolean"},
-        "absentFields": {"type": "array", "items": {"type": "string"}, "uniqueItems": true}
+        "absentFields": {"type": "array", "items": {"type": "string"}, "uniqueItems": true},
+        "sweepLifecycle": {"enum": ["unknown", "settled", "running"]}
       }
     }
   }
diff --git a/src/superclaude/cli/observe/view.py b/src/superclaude/cli/observe/view.py
index 71737aaa0..1d947f31a 100644
--- a/src/superclaude/cli/observe/view.py
+++ b/src/superclaude/cli/observe/view.py
@@ -160,6 +160,10 @@ INSPECTOR_HELP_SWEEP = (
     "Esc back  j/k move  d/u scroll  r rec  w watcher  x fold  e export  q quit"
 )
 OPEN_SESSION_LINE = "open session: cannot open sessions from here"
+# The export spellings (a closed set, declared in the snapshot schema): the sweep state and
+# the lifecycle word. The lifecycle words are those of classify._lifecycle in the sweep.
+SWEEP_STATES = ("ok", "stale", "skewed", "none", "unavailable", "notConfigured")
+SWEEP_LIFECYCLES = ("unknown", "settled", "running")
 
 
 @dataclass(frozen=True)
@@ -229,6 +233,9 @@ class RowView:
     selected: bool
     inspector: tuple[tuple[str, str], ...]
     raw: Row
+    # The one sweep fact the export carries per row (None unless the sweep is shown): the
+    # lifecycle word, one of the sweep's closed set, else "unknown". Never the group's text.
+    sweep_lifecycle: str | None = None
 
 
 @dataclass(frozen=True)
@@ -414,6 +421,10 @@ class View:
     # r, w and x work and the inspector footer names them.
     sweep_keys: bool = False
     inspector_help: str = INSPECTOR_HELP
+    # The two sweep facts the export carries at the root (None unless the sweep is shown, and
+    # the age None when the read is skewed, absent or has no collected.end).
+    sweep_state: str | None = None
+    sweep_age_seconds: int | None = None
 
     def window(self, capacity: int | None) -> Window:
         """The rows that fit ``capacity`` lines, always including the selected visible row."""
@@ -597,6 +608,39 @@ def _sweep_text(
     return f"{base}; age unknown"
 
 
+def _sweep_export(
+    read: Any, now: float, max_age: float | None
+) -> tuple[str, int | None]:
+    """(state, age in whole seconds or None) for the export: one of ``SWEEP_STATES``; never
+    a reason or any text of the file. Mirrors ``_sweep_text``'s branches."""
+    if read is None:
+        return "unavailable", None  # no read yet
+    if read.state == "NOT_CONFIGURED":
+        return "notConfigured", None
+    if read.state == "ABSENT":
+        return "none", None
+    if read.state != "OK":
+        return "unavailable", None
+    if _sweep_skewed(read, now):
+        return "skewed", None
+    end = read.collected_end
+    if end is None:
+        return "ok", None
+    age = max(int(now - end), 0)  # within the skew tolerance the age is clamped to 0
+    stale = max_age is not None and now - end > max_age
+    return ("stale" if stale else "ok"), age
+
+
+def _row_lifecycle(row: Row, ctx: "_SweepContext | None") -> str | None:
+    """The exported lifecycle word of one row: only from the current read (last-good facts are
+    never exported) and only one of ``SWEEP_LIFECYCLES``, else "unknown"."""
+    if ctx is None or ctx.read is None or ctx.label is not None:
+        return "unknown"
+    facts = _sweep_outcome(row, ctx.read)[1]
+    word = None if facts is None else facts.lifecycle
+    return word if word in SWEEP_LIFECYCLES else "unknown"
+
+
 @dataclass(frozen=True)
 class _SweepContext:
     """What the sweep group of every row is built from, once per ``build_view``."""
@@ -855,6 +899,7 @@ def _row_view(
     force_not_reobserved: bool = False,
     sweep_text: str | None = None,
     sweep_ctx: _SweepContext | None = None,
+    sweep_shown: bool = False,
 ) -> RowView:
     stamp = parse_timestamp(row.evidence_last_observed_at)
     age = "unknown" if stamp is None else format_age(clock.wall() - stamp)
@@ -888,6 +933,7 @@ def _row_view(
             None if sweep_ctx is None else _sweep_group_lines(row, sweep_ctx),
         ),
         raw=row,
+        sweep_lifecycle=_row_lifecycle(row, sweep_ctx) if sweep_shown else None,
     )
 
 
@@ -1336,6 +1382,9 @@ def build_view(
         if show_sweep
         else None
     )
+    export_sweep = (
+        _sweep_export(sweep_read, clock.wall(), sweep_max_age) if show_sweep else None
+    )
     sweep_ctx = (
         _sweep_context(
             sweep_read,
@@ -1399,6 +1448,7 @@ def build_view(
             mode=mode,
             sweep_text=sweep_text,
             sweep_ctx=sweep_ctx,
+            sweep_shown=export_sweep is not None,
             **extra,
         )
 
@@ -1487,6 +1537,8 @@ def build_view(
         sweep_text=sweep_text,
         sweep_keys=sweep_ctx is not None,
         inspector_help=INSPECTOR_HELP if sweep_ctx is None else INSPECTOR_HELP_SWEEP,
+        sweep_state=None if export_sweep is None else export_sweep[0],
+        sweep_age_seconds=None if export_sweep is None else export_sweep[1],
         questions=panel,
         desk=_desk(
             panel,
diff --git a/tests/observe/test_export.py b/tests/observe/test_export.py
index a94dea0ed..e3d75fbb2 100644
--- a/tests/observe/test_export.py
+++ b/tests/observe/test_export.py
@@ -360,3 +360,202 @@ def test_the_record_keeps_the_question_lines_in_a_failed_state(fake_clock):
     assert "FAILED (consumer-fenced)" in text
     assert "this terminal does not hold the named Run" in text
     assert text.count("reason unknown") == 2
+
+
+# -- the sweep facts the export may carry (issue 706, stage 2, task 7) ----------------------------
+
+import dataclasses as _dc  # noqa: E402
+import logging as _logging  # noqa: E402
+
+from superclaude.cli.observe.sweepfile import (  # noqa: E402
+    SweepRead,
+    SweepRowFacts,
+    read_sweep,
+)
+from superclaude.cli.observe.view import SWEEP_STATES  # noqa: E402
+from tests.observe.test_render import ok_message, r3_rows  # noqa: E402
+from tests.observe.test_snapshot_schema import SCHEMA  # noqa: E402
+from tests.observe.test_sweepfile import doc, orca_row  # noqa: E402
+
+try:
+    from jsonschema import Draft7Validator as _Validator
+except ImportError:  # pragma: no cover
+    _Validator = None
+
+_MARK = "MARKER-7c1e"
+
+
+def _sweep_view(clock, read, limit=600.0, show=True, session=None):
+    runner = FakeRunner([], [(0, json.dumps(make_envelope(make_rows(2, 1), total=2)))])
+    result = Collector(LiveSource(runner, FakeDiscover([])), clock).run_once()
+    result = _dc.replace(result, sweep=read)
+    return build_view(result, session or Session(), clock, limit, show)
+
+
+def _good(clock, age=30, rows=None, **over):
+    data = dict(
+        state="OK",
+        file_name="latest.json",
+        collected_end=clock.wall() - age,
+        scope_runs=("run-0",),
+        rows=rows or {},
+        folder="/repo/.dev/sweeps",
+    )
+    data.update(over)
+    return SweepRead(**data)
+
+
+def test_no_sweep_content_reaches_the_record_the_snapshot_or_a_log(
+    fake_clock, tmp_path, caplog
+):
+    marked = orca_row(
+        1,
+        row_id="orca:w-001",
+        evidence=f"evidence {_MARK}-ev",
+        policy=f"policy {_MARK}-po",
+        safe_to_close={"terminal": False, "worktree": False, "reason": f"{_MARK}-sc"},
+    )
+    marked["detail"].update(
+        summary=f"summary {_MARK}-su",
+        recommendation=f"rec {_MARK}-re",
+        branch=f"branch/{_MARK}-br",
+        worktree_path=f"/wt/{_MARK}-wt",
+    )
+    marked["detail"]["links"]["issue"]["url"] = f"https://x.invalid/{_MARK}-iu"
+    marked["detail"]["dimensions"]["lifecycle"] = f"{_MARK}-lc"
+    other = orca_row(2, row_id="orca:w-002")  # a normal closed lifecycle word
+    sweep = doc(
+        rows=[marked, other],
+        asks=[{"ask_id": "a1", "question": f"ask {_MARK}-ak", "row_id": "orca:w-001"}],
+        scope={"runs": ["run-0"], "root": "/repo", "worktrees": 1},
+    )
+    (tmp_path / "latest.json").write_text(json.dumps(sweep), encoding="utf-8")
+    read = read_sweep(tmp_path)
+    assert f"{_MARK}-ak" not in repr(read)  # the reader never holds the asks
+    questions = r3_rows([("w-001", f"question {_MARK}-qs")])
+    worker = (0, json.dumps(make_envelope(make_rows(2, 1), total=2)))
+    runner = FakeRunner([], [routed_runner_responses(worker, ok_message(questions))])
+    result = Collector(
+        LiveSource(runner, FakeDiscover([])),
+        fake_clock,
+        run_id=QRUN,
+        questions=True,
+        link=True,
+    ).run_once()
+    result = _dc.replace(result, sweep=read)
+    first = build_view(result, Session(), fake_clock, 600.0, True)
+    identity = next(r.identity for r in first.all_rows if r.dispatch_id == "w-001")
+    session = Session(
+        focus="inspector",
+        selected=identity,
+        expanded=frozenset({"recommendation", "watcher state"}),
+        selected_question=(QRUN, "msg_000000000000"),
+    )
+    with caplog.at_level(_logging.DEBUG):
+        view = build_view(result, session, fake_clock, 600.0, True)
+        record = record_text(view)
+        snapshot = snapshot_json(view)
+    # sanity: the markers are on the screen (the inspector and the question), so the check
+    # below is a real one
+    on_screen = repr(view.inspector) + repr(view.questions)
+    for tag in ("ev", "po", "sc", "su", "re", "br", "wt", "iu", "qs"):
+        assert f"{_MARK}-{tag}" in on_screen, tag
+    for tag in ("ev", "po", "sc", "su", "re", "br", "wt", "iu", "ak", "qs", "lc"):
+        assert f"{_MARK}-{tag}" not in record + snapshot + caplog.text, tag
+    rows = {r["dispatchId"]: r for r in json.loads(snapshot)["rows"]}
+    assert rows["w-001"]["sweepLifecycle"] == "unknown"  # a marker word is not exported
+    assert rows["w-002"]["sweepLifecycle"] == "running"  # a closed word is exported
+
+
+def test_the_record_and_the_snapshot_carry_exactly_the_three_sweep_keys_and_the_schema(
+    fake_clock,
+):
+    read = _good(fake_clock, 42, rows={"w-001": SweepRowFacts(lifecycle="running")})
+    view = _sweep_view(fake_clock, read)
+    record = record_text(view).splitlines()
+    snapshot = json.loads(snapshot_json(view))
+    assert "sweepState=ok | sweepAgeSeconds=42" in record
+    assert {k for k in snapshot if k.startswith("sweep")} == {
+        "sweepState",
+        "sweepAgeSeconds",
+    }
+    assert snapshot["sweepState"] == "ok" and snapshot["sweepAgeSeconds"] == 42
+    words = {r["dispatchId"]: r["sweepLifecycle"] for r in snapshot["rows"]}
+    assert words == {"w-001": "running", "w-002": "unknown"}
+    assert any(
+        ln.startswith("dispatchId=w-001") and ln.endswith("sweepLifecycle=running")
+        for ln in record
+    )
+    # the schema file lists exactly these three optional fields
+    props = SCHEMA["properties"]
+    assert {k for k in props if k.startswith("sweep")} == {
+        "sweepState",
+        "sweepAgeSeconds",
+    }
+    assert set(props["sweepState"]["enum"]) == set(SWEEP_STATES)
+    row_props = SCHEMA["definitions"]["row"]["properties"]
+    assert {k for k in row_props if k.startswith("sweep")} == {"sweepLifecycle"}
+    assert not any(
+        k.startswith("sweep")
+        for k in (*SCHEMA["required"], *SCHEMA["definitions"]["row"]["required"])
+    )  # optional
+    if _Validator is not None:
+        _Validator(SCHEMA).validate(snapshot)
+
+
+@pytest.mark.parametrize(
+    "case, state, age",
+    [
+        ("good", "ok", 30),
+        ("stale", "stale", 700),
+        ("skewed", "skewed", None),
+        ("future-within-tolerance", "ok", 0),
+        ("no-collected-end", "ok", None),
+        ("absent", "none", None),
+        ("unavailable", "unavailable", None),
+        ("not-configured", "notConfigured", None),
+        ("no-read", "unavailable", None),
+        ("failed-with-last-good", "unavailable", None),
+    ],
+)
+def test_every_state_of_the_sweep_line_exports_one_enum_value_and_the_right_age(
+    fake_clock, case, state, age
+):
+    clock = fake_clock
+    reads = {
+        "good": _good(clock, 30),
+        "stale": _good(clock, 700),
+        "skewed": _good(clock, -3600),
+        "future-within-tolerance": _good(clock, -0.4),
+        "no-collected-end": _good(clock, 0, collected_end=None),
+        "absent": SweepRead(state="ABSENT", reason="no-file", folder="/f"),
+        "unavailable": SweepRead(state="UNAVAILABLE", reason="parse", folder="/f"),
+        "not-configured": SweepRead(state="NOT_CONFIGURED"),
+        "no-read": None,
+        "failed-with-last-good": SweepRead(
+            state="UNAVAILABLE",
+            reason="parse",
+            folder="/repo/.dev/sweeps",
+            last_good=_good(
+                clock, 60, rows={"w-001": SweepRowFacts(lifecycle="running")}
+            ),
+        ),
+    }
+    view = _sweep_view(clock, reads[case])
+    snapshot = json.loads(snapshot_json(view))
+    assert snapshot["sweepState"] == state and state in SWEEP_STATES
+    assert snapshot.get("sweepAgeSeconds") == age
+    if _Validator is not None:
+        _Validator(SCHEMA).validate(
+            snapshot
+        )  # an age within tolerance is 0, never negative
+    if case in ("failed-with-last-good", "absent", "unavailable", "not-configured"):
+        # last-good facts are never exported, and a read with no usable rows has none
+        assert all(r["sweepLifecycle"] == "unknown" for r in snapshot["rows"])
+
+
+def test_with_the_sweep_off_none_of_the_three_fields_appears(fake_clock):
+    read = _good(fake_clock, 30, rows={"w-001": SweepRowFacts(lifecycle="running")})
+    view = _sweep_view(fake_clock, read, show=False)
+    assert "sweep" not in record_text(view).lower()
+    assert "sweep" not in snapshot_json(view).lower()
diff --git a/tests/observe/test_sweep_labels.py b/tests/observe/test_sweep_labels.py
index 395fbf69b..87f0b95a8 100644
--- a/tests/observe/test_sweep_labels.py
+++ b/tests/observe/test_sweep_labels.py
@@ -53,8 +53,29 @@ def text(clock, sweep, limit=None):
     return view_of(clock, sweep, limit).sweep_text
 
 
+def _record_without_sweep(view):
+    """The record with the three allowed sweep export fields taken out (the root line and the
+    ``sweepLifecycle`` part of each row line)."""
+    out = []
+    for line in record_text(view).splitlines():
+        if line.startswith("sweepState="):
+            continue
+        out.append(line.replace(" | sweepLifecycle=", "\x00").split("\x00")[0])
+    return out
+
+
+def _snapshot_without_sweep(view):
+    data = json.loads(snapshot_json(view))
+    data.pop("sweepState", None)
+    data.pop("sweepAgeSeconds", None)
+    for row in data["rows"]:
+        row.pop("sweepLifecycle", None)
+    return data
+
+
 def orca_part(view):
-    """Everything Orca-derived, with the sweep text taken out of the screen strip."""
+    """Everything Orca-derived, with the sweep text taken out of the screen strip and the
+    three allowed export fields (sweepState, sweepAgeSeconds, sweepLifecycle) left out."""
     strip = view.screen_header2
     if view.sweep_text:
         strip = strip.replace("  " + view.sweep_text, "")
@@ -65,8 +86,8 @@ def orca_part(view):
         view.counts_tokens,
         view.screen_counts_tokens,
         strip,
-        record_text(view),
-        snapshot_json(view),
+        _record_without_sweep(view),
+        _snapshot_without_sweep(view),
         tuple(
             tuple(f for f in rv.inspector if f[0] != "sweep") for rv in view.all_rows
         ),
@@ -260,10 +281,30 @@ def test_orca_derived_lines_are_identical_in_every_case(make, limit):
     assert orca_part(view_of(clock, make(clock), limit)) == base
 
 
-def test_the_record_and_the_snapshot_carry_no_sweep_fact(fake_clock):
+def test_the_record_and_the_snapshot_carry_only_the_three_allowed_sweep_fields(
+    fake_clock,
+):
     view = view_of(fake_clock, good(fake_clock, 120), LIMIT)
-    assert "sweep" not in record_text(view).lower()
-    assert "sweep" not in snapshot_json(view).lower()
+    record, snapshot = record_text(view), json.loads(snapshot_json(view))
+    # the only places the word "sweep" appears: the root line and the row suffix
+    assert [ln for ln in record.splitlines() if "sweep" in ln.lower()] == [
+        "sweepState=ok | sweepAgeSeconds=120",
+        *(
+            ln
+            for ln in record.splitlines()
+            if ln.startswith("dispatchId=") and "sweep" in ln.lower()
+        ),
+    ]
+    assert {k for k in snapshot if "sweep" in k.lower()} == {
+        "sweepState",
+        "sweepAgeSeconds",
+    }
+    assert all(
+        {k for k in row if "sweep" in k.lower()} == {"sweepLifecycle"}
+        for row in snapshot["rows"]
+    )
+    # none of the sweep file's text, only the closed words
+    assert "latest.json" not in record and "latest.json" not in json.dumps(snapshot)
 
 
 def test_the_inspector_carries_the_same_line(fake_clock):

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents: `record_text`, `_row_line`, `snapshot_dict` and `_row_dict` are called by commands.py and tests (signatures unchanged); the new View fields `sweep_state` and `sweep_age_seconds` and the new RowView field `sweep_lifecycle` are defaulted, so no construction site changes. The readers of the snapshot and the SCHEMA_VERSION outcome are in the package file ./artifacts/task7-snapshot-readers.md (a package artifact, not a retry folder). The release-1 harness (tests/observe/release1_surface.py) builds its view with the default show_sweep False, so the recorded goldens are untouched.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T7.AC5 at=.dev/tasks/to-do/TASK-WF-designSpec-20261203-154733/artifacts/task7-snapshot-readers.md:3 anchor="the task result lists every snapshot reader found by search" chk=amiss:y,false:n,harm:n,constraint:n family=readers-list fix=add the missing readers first=start origin=new: reader list incomplete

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
