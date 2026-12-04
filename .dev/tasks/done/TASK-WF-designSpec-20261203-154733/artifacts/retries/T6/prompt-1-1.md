5cbe93d21da04275c3fdbc85e57d40632d6cc02a
Review one task for spec compliance.

Task brief: ## Task 6: Show the recommendation text and the watcher state as collapsible items, and the open-session line

Depends on: Task 5

Gate: the recorded answers of Q5, Q6 and Q7 must be readable in `./artifacts/owner-answers.md`; if the record says anything else, stop and report.

In `src/superclaude/cli/observe/view.py`: add `expanded: frozenset[str] = frozenset()` to `Session` (a frozen dataclass changed only by `apply_cycle` and `apply_key`). In `apply_key`, with the inspector focus only: `r` toggles the item "recommendation", `w` toggles "watcher state", `x` collapses all; the other inspector keys (`d`, `u`, `escape`) keep working. In the "sweep" group of Task 5, after the join lines and before the counts line (which stays the last line of the group), add the two items: collapsed (the default) each is one short line (`> recommendation (r to open)`, `> watcher state (w to open)`, with `>` for ASCII and the same text for Unicode); expanded it is `v recommendation` with the matched row's `recommendation` text verbatim under it, and `v watcher state` with the line "ask relay: last complete scan <time>, delivery on time as of the sweep run" or "delivery overdue as of the sweep run" (`lapsed` is computed when the sweep runs, so the wording never claims it is current; the age of the file is on the sweep file line), or "delivery state unknown" when a scan is recorded but `ask_relay_lapsed` is None (the sweep writes `lapsed` as null for a scan time in the future), or "unavailable (no ask relay scan recorded)" when the file has none (values from `SweepRead.ask_relay_scan` and `ask_relay_lapsed`; the line names the ask relay and never calls it sweep freshness). The two items have different scopes. The recommendation item is a fact about one sweep row: for an unmatched row (and for every row while `JOIN_ENABLED` is False) it shows the items collapsed and, when expanded, "unknown (no sweep row)" under it. The watcher-state item is a fact about the whole sweep file, so it is built from the file-level read (`SweepRead.ask_relay_scan` and `ask_relay_lapsed`, or those of `last_good` when the last-good rule of Task 5 applies, labelled as that rule says) for every row, matched or not, and whatever `JOIN_ENABLED` is; when there is no usable read it expands to "unavailable (sweep data unavailable)". The state is per item name, so choosing another row keeps it; a new session starts with nothing expanded, so never all items are shown at once by default. After the items add the open-session line `open session: cannot open sessions from here` (Q5), shown for joined and unjoined rows alike. The new keys work only in inspector focus, so only the inspector footer advertises them: `View.help_line` (chosen from `KEYS_LINE`, `QUESTIONS_KEYS_LINE` and `QUESTIONS_LINK_KEYS_LINE`, near `view.py` line 1242) is the list footer and is not changed (the list line `QUESTIONS_LINK_KEYS_LINE` is already about 75 characters, so adding there would wrap at 80 columns). The inspector footer `INSPECTOR_HELP` (near `view.py` line 135, about 49 characters, imported by `render.py` near line 42 and clipped to one line near `render.py` line 1419) is a module constant with no switch, so add a second constant for the sweep variant (a short form such as `r rec  w watcher  x fold`, written so the whole footer, "q quit" included, fits 80 columns) and a `View` field `inspector_help` that `build_view` fills with the sweep variant only when the group is shown (`show_sweep` on and a read other than "not configured", the gate of Task 5) and the default otherwise; `render.py` reads that field instead of the constant. `r`, `w` and `x` are ignored when the group is not shown: `apply_key(session, key, view, clock)` receives the `View`, which today carries no such flag, so add a defaulted `View` field `sweep_keys: bool = False` that `build_view` sets under the same gate as `inspector_help`, and a test shows the three keys leave `Session` equal when it is False. `KEYS_LITERAL` is a test-local name in `tests/observe/test_linkoff_screen_reference.py` and stays unchanged. The expanded text is rebuilt from the row on every cycle. Neither item adds an Orca command, a write path or an action.

Acceptance criteria:
- T6.AC1: A test shows a new `Session` has `expanded` empty and the inspector shows both items collapsed, one short line each, with the full text absent.
- T6.AC2: A test drives `apply_key` with `r`, `w` and `x` (inspector focus) and shows `r` expands only the recommendation, `w` only the watcher state, `x` collapses both, a second `r` collapses it, the keys do nothing in list focus, and the choice survives moving to another row.
- T6.AC3: A test shows the expanded recommendation equals the matched row's `recommendation`, and for an unmatched row (and for every row with `JOIN_ENABLED` False) the expanded recommendation shows "unknown (no sweep row)".
- T6.AC4: A separate test shows the expanded watcher state is the same for a matched row, an unmatched row and a row whose dispatch id is empty, with `JOIN_ENABLED` True and False, and shows its four outcomes from the file-level read (on time as of the sweep run, overdue as of the sweep run, delivery state unknown for a recorded scan with a null `lapsed`, and unavailable when no scan is recorded), never "on time" or "overdue" for the unknown flag; under the last-good rule it uses the last-good read and carries the stale label, and with no usable read it shows "unavailable (sweep data unavailable)".
- T6.AC5: A test shows the open-session line appears for a joined and an unjoined row, and the adapter's allowed argv shapes and `FORBIDDEN_PREFIXES` equal the stored copy.
- T6.AC6: The inspector footer has the three new keys only when the group is shown (a "not configured" read and `show_sweep` off both leave it unchanged) and still shows "q quit" within 80 columns; `View.help_line` (the list footer) is unchanged; the recorded release-1 golden screens and `tests/observe/test_linkoff_screen_reference.py` pass unchanged; `uv run pytest tests/observe -q` passes.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: 5cbe93d21da04275c3fdbc85e57d40632d6cc02a
Diff against the start snapshot: diff --git a/src/superclaude/cli/observe/render.py b/src/superclaude/cli/observe/render.py
index 7143c6192..5666b4728 100644
--- a/src/superclaude/cli/observe/render.py
+++ b/src/superclaude/cli/observe/render.py
@@ -40,7 +40,6 @@ from superclaude.cli.observe.view import (
     FROZEN_MARKER,
     INSPECTOR_ABOVE_TEXT,
     INSPECTOR_BELOW_TEXT,
-    INSPECTOR_HELP,
     INSPECTOR_TITLE,
     LEDGER_LEGEND,
     NO_MATCH_TEXT,
@@ -1419,7 +1418,7 @@ def _compose(
     top = head + gap_part + tail
 
     if view.focus == "inspector" and view.inspector is not None:
-        footer_lines = [seg(clip(INSPECTOR_HELP, width, policy), "muted")]
+        footer_lines = [seg(clip(view.inspector_help, width, policy), "muted")]
         body = _inspector_lines(
             view, policy, max(policy.height - len(top) - len(footer_lines), 1)
         )
diff --git a/src/superclaude/cli/observe/view.py b/src/superclaude/cli/observe/view.py
index 83e27d6e1..71737aaa0 100644
--- a/src/superclaude/cli/observe/view.py
+++ b/src/superclaude/cli/observe/view.py
@@ -153,6 +153,13 @@ SWEEP_PR_UNKNOWN = "unknown (no source)"
 # would collapse into one key); the collapsible items and the open-session line stay in the
 # inspector, where the keys that open them work.
 DESK_SWEEP_LABELS = ("sweep file", "sweep class", "sweep summary", "sweep lifecycle")
+# Task 6: the two collapsible items, their keys (inspector focus only), the footer that names
+# them and the open-session line (the observer cannot open a session).
+SWEEP_ITEM_KEYS = {"recommendation": "r", "watcher state": "w"}
+INSPECTOR_HELP_SWEEP = (
+    "Esc back  j/k move  d/u scroll  r rec  w watcher  x fold  e export  q quit"
+)
+OPEN_SESSION_LINE = "open session: cannot open sessions from here"
 
 
 @dataclass(frozen=True)
@@ -187,6 +194,9 @@ class Session:
     selected_question: tuple | None = (
         None  # (Run id, message id); only with the link on
     )
+    # The collapsible sweep items the person opened ("recommendation", "watcher state"); kept
+    # per item name, so choosing another row keeps it. A new session starts with none.
+    expanded: frozenset = frozenset()
 
 
 @dataclass(frozen=True)
@@ -400,6 +410,10 @@ class View:
     # Screen and inspector only (never the record or snapshot): the sweep line, None when no
     # sweep read exists.
     sweep_text: str | None = None
+    # Set only when the sweep group is shown (show_sweep on and a configured folder): the keys
+    # r, w and x work and the inspector footer names them.
+    sweep_keys: bool = False
+    inspector_help: str = INSPECTOR_HELP
 
     def window(self, capacity: int | None) -> Window:
         """The rows that fit ``capacity`` lines, always including the selected visible row."""
@@ -593,6 +607,7 @@ class _SweepContext:
     )  # "stale (last good, read <age> ago)" when ``read`` is the last good one
     file_line: str  # the stage 1 sweep file line
     observer_rows: int  # the rows the observer collected
+    expanded: frozenset = frozenset()  # the collapsible items the person opened
 
 
 def _sweep_context(
@@ -601,6 +616,7 @@ def _sweep_context(
     now: float,
     max_age: float | None,
     rows: tuple[Row, ...],
+    expanded: frozenset = frozenset(),
 ) -> _SweepContext | None:
     """None when no group is shown: no read, or a folder that is not configured."""
     if read is None or sweep_text is None or read.state == "NOT_CONFIGURED":
@@ -608,12 +624,40 @@ def _sweep_context(
     if (
         read.state == "OK"
     ):  # a stale or skewed read still joins; only its file line says so
-        return _SweepContext(read, None, sweep_text, len(rows))
+        return _SweepContext(read, None, sweep_text, len(rows), expanded)
     if _last_good_usable(read, now, max_age, rows):
         last = read.last_good
         label = f"stale (last good, read {_sweep_age(last, now)} ago)"
-        return _SweepContext(last, label, sweep_text, len(rows))
-    return _SweepContext(None, None, sweep_text, len(rows))  # no usable rows
+        return _SweepContext(last, label, sweep_text, len(rows), expanded)
+    return _SweepContext(None, None, sweep_text, len(rows), expanded)  # no usable rows
+
+
+def _item_lines(
+    name: str, ctx: _SweepContext, body: str
+) -> tuple[tuple[str, str], ...]:
+    """One collapsible item: a short line when collapsed, the heading and its text when open."""
+    if name not in ctx.expanded:
+        key = SWEEP_ITEM_KEYS[name]
+        return (("sweep", f"> {name} ({key} to open)"),)
+    return (("sweep", f"v {name}"), ("sweep", f"  {body}"))
+
+
+def _watcher_text(ctx: _SweepContext) -> str:
+    """The ask relay's last complete scan and its overdue flag, from the file-level read: the
+    same for every row, whatever the join. The line names the ask relay and says the flag was
+    computed when the sweep ran."""
+    read = ctx.read
+    if read is None:
+        return f"unavailable ({SWEEP_UNAVAILABLE})"
+    suffix = f" ({ctx.label})" if ctx.label else ""
+    if read.ask_relay_scan is None:
+        return "unavailable (no ask relay scan recorded)" + suffix
+    base = f"ask relay: last complete scan {read.ask_relay_scan}, "
+    if read.ask_relay_lapsed is True:
+        return base + "delivery overdue as of the sweep run" + suffix
+    if read.ask_relay_lapsed is False:
+        return base + "delivery on time as of the sweep run" + suffix
+    return base + "delivery state unknown" + suffix
 
 
 def _sweep_outcome(row: Row, read: Any) -> tuple[str, Any]:
@@ -694,6 +738,17 @@ def _sweep_group_lines(
             f"sweep rows {read.sweep_rows}, observer rows {ctx.observer_rows}, "
             f"sweep cut: {'yes' if read.cut else 'no'}"
         )
+    # the recommendation is a fact about one sweep row; the watcher state is about the file
+    facts = None if read is None else _sweep_outcome(row, read)[1]
+    if read is None:
+        rec_body = SWEEP_UNAVAILABLE
+    elif facts is None:
+        rec_body = _sweep_outcome(row, read)[0]
+    else:
+        rec_body = _known(facts.recommendation) + suffix
+    lines.extend(_item_lines("recommendation", ctx, rec_body))
+    lines.extend(_item_lines("watcher state", ctx, _watcher_text(ctx)))
+    lines.append(("sweep", OPEN_SESSION_LINE))
     lines.extend(items)
     lines.append(("sweep", counts + suffix))
     return tuple(lines)
@@ -1282,7 +1337,14 @@ def build_view(
         else None
     )
     sweep_ctx = (
-        _sweep_context(sweep_read, sweep_text, clock.wall(), sweep_max_age, rows)
+        _sweep_context(
+            sweep_read,
+            sweep_text,
+            clock.wall(),
+            sweep_max_age,
+            rows,
+            session.expanded,
+        )
         if show_sweep
         else None
     )
@@ -1423,6 +1485,8 @@ def build_view(
         screen_header1=screen_header1,
         screen_counts_tokens=tuple(screen_tokens),
         sweep_text=sweep_text,
+        sweep_keys=sweep_ctx is not None,
+        inspector_help=INSPECTOR_HELP if sweep_ctx is None else INSPECTOR_HELP_SWEEP,
         questions=panel,
         desk=_desk(
             panel,
@@ -1544,6 +1608,11 @@ def apply_key(
         top = session.inspector_scroll + step
         top = min(max(top, 0), max(inspector_line_bound(view.inspector) - 1, 0))
         return replace(session, inspector_scroll=top), Effect.NONE
+    if inspecting and view.sweep_keys and char in ("r", "w", "x"):
+        if char == "x":  # collapse all
+            return replace(session, expanded=frozenset()), Effect.NONE
+        item = "recommendation" if char == "r" else "watcher state"
+        return replace(session, expanded=session.expanded ^ {item}), Effect.NONE
     if char == "q":
         return replace(session), Effect.QUIT
     if char == "e":
diff --git a/tests/observe/test_sweep_items.py b/tests/observe/test_sweep_items.py
new file mode 100644
index 000000000..bbe0a5ee4
--- /dev/null
+++ b/tests/observe/test_sweep_items.py
@@ -0,0 +1,240 @@
+"""The collapsible sweep items, the keys r, w and x and the open-session line (issue 706, stage 2,
+task 6)."""
+
+from __future__ import annotations
+
+import dataclasses
+
+import pytest
+from rich.cells import cell_len
+
+import superclaude.cli.observe.view as view_module
+from superclaude.cli.observe.sweepfile import SweepRead
+from superclaude.cli.observe.view import (
+    INSPECTOR_HELP,
+    INSPECTOR_HELP_SWEEP,
+    OPEN_SESSION_LINE,
+    SWEEP_NO_ROW,
+    SWEEP_UNAVAILABLE,
+    Key,
+    Session,
+    apply_key,
+    build_view,
+)
+from tests.observe import test_adapter
+from tests.observe.test_render import framed_screen_lines, policy_for
+from tests.observe.test_sweep_join import (
+    LIMIT,
+    RECOMMENDATION,
+    _facts,
+    _failed_after,
+    _read,
+    _result,
+)
+
+
+@pytest.fixture(autouse=True)
+def join_on(monkeypatch):
+    monkeypatch.setattr(view_module, "JOIN_ENABLED", True)
+
+
+def _view(
+    clock,
+    read,
+    session=None,
+    limit=None,
+    show=True,
+    dispatches=("w-001", "w-002"),
+    **kw,
+):
+    result = dataclasses.replace(_result(clock, dispatches, **kw), sweep=read)
+    return build_view(result, session or Session(), clock, limit, show)
+
+
+def _inspecting(clock, read, expanded=frozenset(), dispatch="w-001", **kw):
+    first = _view(clock, read, **kw)
+    identity = next(r.identity for r in first.all_rows if r.dispatch_id == dispatch)
+    session = Session(focus="inspector", selected=identity, expanded=expanded)
+    return session, _view(clock, read, session, **kw)
+
+
+def _lines(view):
+    return [text for label, text in view.inspector if label == "sweep"]
+
+
+def _press(session, view, clock, char):
+    new, effect = apply_key(session, Key("text", char), view, clock)
+    return new
+
+
+def test_a_new_session_shows_both_items_collapsed_on_one_short_line_each(fake_clock):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    assert Session().expanded == frozenset()
+    _, view = _inspecting(fake_clock, read)
+    lines = _lines(view)
+    assert "> recommendation (r to open)" in lines
+    assert "> watcher state (w to open)" in lines
+    flat = "\n".join(lines)
+    assert RECOMMENDATION not in flat and "ask relay" not in flat
+    assert not any(t.startswith("v ") for t in lines)
+
+
+def test_r_w_and_x_toggle_only_in_inspector_focus_and_the_choice_survives_a_move(
+    fake_clock,
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    session, view = _inspecting(fake_clock, read)
+    session = _press(session, view, fake_clock, "r")
+    assert session.expanded == {"recommendation"}
+    session = _press(session, view, fake_clock, "w")
+    assert session.expanded == {"recommendation", "watcher state"}
+    moved = _press(session, view, fake_clock, "j")  # another row: the choice is kept
+    assert moved.expanded == session.expanded
+    session = _press(session, view, fake_clock, "r")  # a second r collapses it
+    assert session.expanded == {"watcher state"}
+    session = _press(session, view, fake_clock, "x")  # x collapses all
+    assert session.expanded == frozenset()
+    # list focus: the keys do nothing
+    listing = _view(fake_clock, read)
+    for char in "rwx":
+        assert _press(Session(), listing, fake_clock, char) == Session()
+
+
+def test_the_keys_do_nothing_when_the_group_is_not_shown(fake_clock):
+    for read, show in (
+        (_read(fake_clock, {"w-001": _facts(1)}), False),
+        (SweepRead(state="NOT_CONFIGURED"), True),
+    ):
+        first = _view(fake_clock, read, show=show)
+        identity = first.all_rows[0].identity
+        session = Session(focus="inspector", selected=identity)
+        view = _view(fake_clock, read, session, show=show)
+        assert view.sweep_keys is False and view.inspector_help == INSPECTOR_HELP
+        for char in "rwx":
+            assert _press(session, view, fake_clock, char) == session
+
+
+def test_the_expanded_recommendation_is_the_matched_rows_and_unknown_when_unmatched(
+    fake_clock,
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    both = frozenset({"recommendation"})
+    _, view = _inspecting(fake_clock, read, both)
+    lines = _lines(view)
+    assert lines[lines.index("v recommendation") + 1] == f"  {RECOMMENDATION}"
+    _, other = _inspecting(fake_clock, read, both, dispatch="w-002")  # no sweep row
+    lines = _lines(other)
+    assert lines[lines.index("v recommendation") + 1] == f"  {SWEEP_NO_ROW}"
+
+
+def test_the_recommendation_is_unknown_for_every_row_with_the_join_off(
+    fake_clock, monkeypatch
+):
+    monkeypatch.setattr(view_module, "JOIN_ENABLED", False)
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    _, view = _inspecting(fake_clock, read, frozenset({"recommendation"}))
+    lines = _lines(view)
+    assert lines[lines.index("v recommendation") + 1] == f"  {SWEEP_NO_ROW}"
+
+
+@pytest.mark.parametrize(
+    "over, expected",
+    [
+        (
+            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=False),
+            "ask relay: last complete scan 2026-11-08T11:50:00Z, "
+            "delivery on time as of the sweep run",
+        ),
+        (
+            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=True),
+            "ask relay: last complete scan 2026-11-08T11:50:00Z, "
+            "delivery overdue as of the sweep run",
+        ),
+        (
+            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=None),
+            "ask relay: last complete scan 2026-11-08T11:50:00Z, "
+            "delivery state unknown",
+        ),
+        (
+            dict(ask_relay_scan=None, ask_relay_lapsed=None),
+            "unavailable (no ask relay scan recorded)",
+        ),
+    ],
+)
+def test_the_watcher_state_is_the_file_level_read_for_every_row_and_join_setting(
+    fake_clock, monkeypatch, over, expected
+):
+    read = _read(fake_clock, {"w-001": _facts(1)}, **over)
+    both = frozenset({"watcher state"})
+    for join in (True, False):
+        monkeypatch.setattr(view_module, "JOIN_ENABLED", join)
+        for dispatch in ("w-001", "w-002"):  # matched (when joined) and unmatched
+            _, view = _inspecting(fake_clock, read, both, dispatch=dispatch)
+            lines = _lines(view)
+            assert lines[lines.index("v watcher state") + 1] == f"  {expected}"
+    _, empty = _inspecting(fake_clock, read, both, missing=("w-002",))
+    assert f"  {expected}" in _lines(empty)  # a row with no dispatch id too
+
+
+def test_the_watcher_state_under_last_good_is_labelled_and_without_a_read_unavailable(
+    fake_clock,
+):
+    good = _read(
+        fake_clock,
+        {"w-001": _facts(1)},
+        age=60,
+        ask_relay_scan="2026-11-08T11:50:00Z",
+        ask_relay_lapsed=False,
+    )
+    both = frozenset({"watcher state"})
+    _, view = _inspecting(fake_clock, _failed_after(good), both, limit=LIMIT)
+    lines = _lines(view)
+    shown = lines[lines.index("v watcher state") + 1]
+    assert shown.endswith(
+        "delivery on time as of the sweep run (stale (last good, read 1m ago))"
+    )
+    _, none = _inspecting(
+        fake_clock,
+        SweepRead(state="UNAVAILABLE", reason="parse", folder=good.folder),
+        both,
+    )
+    lines = _lines(none)
+    assert (
+        lines[lines.index("v watcher state") + 1]
+        == f"  unavailable ({SWEEP_UNAVAILABLE})"
+    )
+
+
+def test_the_open_session_line_shows_for_a_joined_and_an_unjoined_row(fake_clock):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    for dispatch in ("w-001", "w-002"):
+        _, view = _inspecting(fake_clock, read, dispatch=dispatch)
+        lines = _lines(view)
+        assert OPEN_SESSION_LINE in lines
+        assert lines[-1].startswith("sweep rows ")  # the counts line stays last
+        assert lines.index(OPEN_SESSION_LINE) == len(lines) - 2
+
+
+def test_no_key_reaches_the_adapter_and_the_forbidden_prefixes_are_the_stored_copy():
+    test_adapter.test_allowed_shapes_forbidden_prefixes_and_call_cap_are_the_stored_copy()
+
+
+@pytest.mark.parametrize("width", (160, 116, 80))
+def test_the_inspector_footer_names_the_keys_only_with_the_group_and_still_fits(
+    fake_clock, width
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    policy = policy_for(width, height=40)
+    for show, expected in ((True, INSPECTOR_HELP_SWEEP), (False, INSPECTOR_HELP)):
+        session, _ = _inspecting(fake_clock, read, show=show)
+        view = _view(fake_clock, read, session, show=show)
+        lines = framed_screen_lines(view, policy)
+        footer = next(ln for ln in reversed(lines) if ln.strip())
+        assert footer.strip() == expected
+        assert "q quit" in footer and cell_len(footer) <= width
+    assert cell_len(INSPECTOR_HELP_SWEEP) <= 80
+    plain, grouped = (
+        _view(fake_clock, read, show=False),
+        _view(fake_clock, read, show=True),
+    )
+    assert plain.help_line == grouped.help_line  # the list footer is unchanged
diff --git a/tests/observe/test_sweep_join.py b/tests/observe/test_sweep_join.py
index ace41bb56..3cf5cf1b8 100644
--- a/tests/observe/test_sweep_join.py
+++ b/tests/observe/test_sweep_join.py
@@ -281,6 +281,9 @@ def test_a_matched_row_shows_the_verbatim_facts_in_order(fake_clock):
         "branch: login/issue-1-words",
         "worktree path: /wt/issue-1",
         "dispatch id: w-001",
+        "> recommendation (r to open)",
+        "> watcher state (w to open)",
+        "open session: cannot open sessions from here",
         "sweep rows 1, observer rows 2, sweep cut: no",
     ]
 
@@ -362,7 +365,10 @@ def test_last_good_shows_its_facts_labelled_stale_with_a_limit_inside_the_window
     view = _view(fake_clock, _failed_after(good), limit=LIMIT)
     lines = _group(view, "w-001")
     label = "stale (last good, read 1m ago)"
-    assert all(label in t for t in lines[1:]), lines  # every line after the file line
+    fixed = ("> ", "open session")  # the collapsed items and the open-session line
+    assert all(label in t for t in lines[1:] if not t.startswith(fixed)), (
+        lines
+    )  # every fact line after the file line
     assert f"join: matched ({label})" in lines
     assert any(t.startswith("class and rule: working / R3") for t in lines)
     assert lines[-1].startswith("sweep rows 1, observer rows 2, sweep cut: no")
@@ -406,7 +412,7 @@ def test_the_group_sits_before_the_unavailable_facts(fake_clock):
     labels = [label for label, _ in _row(view, "w-001").inspector]
     assert labels.index("sweep") < labels.index("report status")
     assert (
-        labels.count("sweep") == 14
+        labels.count("sweep") == 17
     )  # file line, join, 10 fact lines, dispatch id, counts
 
 

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents: `Session` is built only in commands.py (defaulted new field) and tests; `View` is built only in `build_view` (defaulted new fields); `INSPECTOR_HELP` is no longer imported by render.py (the footer reads `view.inspector_help`, which defaults to it); `apply_key` callers (commands.py, tests) are unchanged in signature. `KEYS_LITERAL` is test-local and unchanged. The stage 1 adapter test `test_allowed_shapes_forbidden_prefixes_and_call_cap_are_the_stored_copy` is called from the new tests. The task 5 tests that pinned the exact group lines were migrated to hold the three new lines (the collapsed items and the open-session line, before the counts line) in tests/observe/test_sweep_join.py, as the plan places those lines in this task.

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
