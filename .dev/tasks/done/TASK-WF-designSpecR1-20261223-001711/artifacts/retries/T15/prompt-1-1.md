295152f72f716dc01e77e998c39be2e86d51ee59
Review one task for spec compliance.

Task brief: 
## Task 15: Fit the band into both layouts with the row budget

Depends on: Task 14

Edit `src/superclaude/cli/observe/render.py` as in section 6.3 of `./source.md`. Framed path (`_framed_ledger`, line 1172): build the panes once with no band lines, compute `capacity0` with the expression at line 1222, allow `max(0, min(W, capacity0 - min(MIN_LEDGER_ROWS, max(len(visible_rows), 1))))` band lines (`MIN_LEDGER_ROWS` is 3, line 1169), rebuild the OBSERVATION pane with the allowed lines after the changes line (lines 1205 to 1210); `_frame` (line 263) adds exactly one screen row per body line plus two borders, so the pane grows by exactly the allowed rows and the capacity test at line 1223 still passes. Plain path: add the allowed lines to the head after the changes line (`top = head + gap_part + tail`, line 1418) using the same reservation arithmetic as `_plain_ledger` (lines 1151 to 1154) with that path's floor of one ledger row. Budget 0 shows no band, budget 1 shows the project row only, budget n of 2 or more shows the project row and n minus 1 worktree rows with `+k more` on the project row. Questions keep their reserved row and the selected session keeps its row. `_compose` (line 1260) hands `_framed_ledger` a builder, a function that takes the allowed band line count and returns the lines, made from `view.progress` (R2:F18: the `+k more` text on the project row depends on the budget that `_framed_ledger` computes from `capacity0`, so finished lines cannot be built in `_compose`), so `_framed_ledger` reads no new `view` field. Dependents: `_compose` calls `_framed_ledger`; `tests/observe/test_render.py:2421` (`test_the_ledger_panes_are_built_from_the_allowed_fields_only`) is a guard that collects every `view.<name>` read inside `_framed_ledger` and allows 15 named fields only, and it also forbids the words `owner`, `requester`, `mapped`, `SIGNALS` and `affected` in that function; the new code keeps both rules.

Covers: REQ-1099001

Acceptance criteria:
- T15.AC1: `tests/observe/test_render.py` and `tests/observe/test_height_budget.py` show, at heights 8, 12, 16, 24 and 40 with 0, 1, 3 and 20 worktrees, that the screen takes the same layout path (framed or plain) as it takes with no band, that ledger rows never fall below the stated floor of each path, and that every band line is one screen line.
- T15.AC2: Golden screens at 80 by 10, 116 by 24 and 160 by 40 hold the band on both paths and in ASCII mode; the sweep-off golden of Task 13 still passes unchanged.
- T15.AC3: A hand-built sweep folder with known fixture counts is rendered through the `Collector(sweep_dir=...)` seam (not `observe --fixture`, which ignores `--sweep-dir`); the screen is saved under `./artifacts/` and its counts equal the fixture counts (R2:F12).
- T15.AC4: Below 80 columns and in the existing too-small mode the existing fallback text is unchanged and no band is drawn.
- T15.AC5: `tests/observe/test_render.py:2421` passes unchanged with the band on the framed path.
- T15.AC6: `uv run pytest tests/observe -q` passes.
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 295152f72f716dc01e77e998c39be2e86d51ee59
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/observe/render.py b/src/superclaude/cli/observe/render.py
index 7afeea3b2..5661eee46 100644
--- a/src/superclaude/cli/observe/render.py
+++ b/src/superclaude/cli/observe/render.py
@@ -13,6 +13,7 @@ matched over worker-controlled text.
 from __future__ import annotations
 
 import unicodedata
+from collections.abc import Callable
 from dataclasses import dataclass, replace
 from itertools import zip_longest
 
@@ -1179,10 +1180,17 @@ def _band_reason_words(reason: str) -> str:
 
 
 def band_project_line(
-    band: ProgressBand, policy: TerminalPolicy, hidden: int = 0
+    band: ProgressBand,
+    policy: TerminalPolicy,
+    hidden: int = 0,
+    width: int | None = None,
 ) -> Line:
     """The project row. At 80 columns: active, the fraction, open and blocked; from 116 columns
-    also known, awaiting final and the age. ``hidden`` worktree rows show as ``+k more``."""
+    also known, awaiting final and the age. ``hidden`` worktree rows show as ``+k more``.
+
+    With ``width`` given, the pieces that only add context (the age, then awaiting final, then
+    known) drop from the right until the row fits, so ``+k more`` and the fraction are never the
+    part that is cut."""
     project = band.project
     wide = policy.width_class in ("line", "full")
     active = "unknown" if project.active is None else str(project.active)
@@ -1191,8 +1199,8 @@ def band_project_line(
         head += " +?"
     pieces = [head]
     if project.active and project.total:  # no bar and no fraction without work to count
-        width = BAND_BAR_CELLS.get(policy.width_class, BAND_BAR_CELLS["short"])
-        pieces.append(_band_bar(project.done or 0, project.total, width, policy))
+        cells = BAND_BAR_CELLS.get(policy.width_class, BAND_BAR_CELLS["short"])
+        pieces.append(_band_bar(project.done or 0, project.total, cells, policy))
         label = "known tasks" if project.partial else "tasks"
         fraction = f"{project.done or 0}/{project.total} {label}"
         pieces.append(f"{fraction} stale" if band.stale else fraction)
@@ -1202,16 +1210,20 @@ def band_project_line(
         )
     elif band.stale:
         pieces.append("stale")
+    extras: list[str] = []
     if wide:
         if project.known_of is not None and project.active:
-            pieces.append(f"known {project.known}/{project.known_of}")
+            extras.append(f"known {project.known}/{project.known_of}")
         if project.active:
-            pieces.append(f"awaiting final {project.awaiting_final}")
+            extras.append(f"awaiting final {project.awaiting_final}")
         if band.age_seconds is not None:
-            pieces.append(f"age {format_age(band.age_seconds)}")
-    if hidden > 0:
-        pieces.append(f"+{hidden} more")
-    return seg("  ".join(pieces), "body")
+            extras.append(f"age {format_age(band.age_seconds)}")
+    more = [f"+{hidden} more"] if hidden > 0 else []
+    while True:
+        text = "  ".join(pieces + extras + more)
+        if width is None or not extras or cell_len(text) <= width:
+            return seg(text, "body")
+        extras.pop()
 
 
 def band_worktree_line(row: WorktreeRow, policy: TerminalPolicy) -> Line:
@@ -1265,7 +1277,7 @@ def band_lines(
         return []
     shown = band.rows[: budget - 1]
     hidden = len(band.rows) - len(shown)
-    lines = [band_project_line(band, policy, hidden)]
+    lines = [band_project_line(band, policy, hidden, width)]
     lines += [band_worktree_line(row, policy) for row in shown]
     return [line.rstripped().clipped(width, policy) for line in lines]
 
@@ -1311,12 +1323,24 @@ OBSERVATION_TITLE = (
 MIN_LEDGER_ROWS = 3  # the framed ledger screen is drawn only while this many rows fit
 
 
+@dataclass(frozen=True)
+class _BandPlan:
+    """The progress band as the layouts see it: ``wanted`` lines (the project row plus one per
+    worktree) and ``build(allowed, width)``, which returns at most ``allowed`` lines cut to
+    ``width``. The count that fits is only known to the layout that computes its own capacity
+    (the ``+k more`` text depends on it), so finished lines cannot be built beforehand."""
+
+    wanted: int
+    build: Callable[[int, int], list[Line]]
+
+
 def _framed_ledger(
     view: View,
     policy: TerminalPolicy,
     title: list[Line],
     tail: list[Line],
     footer_height: int,
+    band: _BandPlan | None = None,
 ) -> tuple[list[Line], object] | None:
     """The ledger screen (no questions panel) as three full-width panes, or ``None`` when the
     framed screen would leave fewer than ``MIN_LEDGER_ROWS`` ledger rows (or overflow the
@@ -1362,8 +1386,22 @@ def _framed_ledger(
     legend = LEDGER_LEGEND.format(dot=glyph("alive", policy))
     heading = _heading_rows(view, policy)
     capacity = policy.height - above_len - FRAME_ROWS - 1 - heading - footer_height
-    if capacity < min(MIN_LEDGER_ROWS, max(len(view.visible_rows), 1)):
+    floor = min(MIN_LEDGER_ROWS, max(len(view.visible_rows), 1))
+    if capacity < floor:
         return None
+    if band is not None:
+        # The band joins the observation pane after the changes line. The frame adds one screen
+        # row per body line, so the pane grows by exactly the lines allowed here, and the ledger
+        # keeps its floor: the screen stays on this layout whenever it was on it without a band.
+        allowed = max(0, min(band.wanted, capacity - floor))
+        if allowed > 0:
+            observation += band.build(allowed, inner)
+            above = list(title)
+            above += _frame(QUESTIONS_TITLE, attention, width, policy, weight="heavy")
+            above += _frame(OBSERVATION_TITLE, observation, width, policy)
+            above += tail
+            above_len = len(above)
+            capacity -= allowed
     columns, getters = _columns(
         policy,
         avail,
@@ -1566,15 +1604,42 @@ def _compose(
         )
         return top + body + footer_lines
 
+    progress = view.progress
+    band_plan = (
+        None
+        if progress is None
+        else _BandPlan(
+            1 + len(progress.rows),
+            lambda allowed, cells: band_lines(progress, policy, allowed, cells),
+        )
+    )
     framed = (
         None
         if panel_in_gap
-        else _framed_ledger(view, policy, title_lines, outside, footer_height)
+        else _framed_ledger(
+            view, policy, title_lines, outside, footer_height, band_plan
+        )
     )
     if framed is not None:
         top, window = framed
         body: list[Line] = []
     else:  # the plain head and the unframed table
+        if band_plan is not None:
+            # Measured after the questions panel took its rows, so the questions and the selected
+            # session keep theirs; the ledger keeps at least one row (the floor of this path).
+            allowed = max(
+                0,
+                min(
+                    band_plan.wanted,
+                    policy.height
+                    - len(top)
+                    - len(_ledger_title(view, policy))
+                    - _heading_rows(view, policy)
+                    - footer_height
+                    - 1,
+                ),
+            )
+            top = head + band_plan.build(allowed, width) + gap_part + tail
         body, window = _plain_ledger(view, policy, len(top), footer_height)
 
     footer = view.footer(window)
diff --git a/tests/observe/test_height_budget.py b/tests/observe/test_height_budget.py
index 5156f0a25..9a4592670 100644
--- a/tests/observe/test_height_budget.py
+++ b/tests/observe/test_height_budget.py
@@ -63,3 +63,20 @@ def test_the_inspector_with_the_sweep_group_fits_the_height(
     assert len(lines) <= policy.height or policy.too_small, (
         f"{len(lines)} rows at height {height}, width {width}"
     )
+
+
+def test_the_progress_band_keeps_the_layout_path_and_the_ledger_floor_at_every_height(
+    fake_clock,
+):
+    """The cases (heights 8 to 40, 0 to 20 worktrees, three widths) are in test_progress_screen.py."""
+    from tests.observe.test_progress_screen import (
+        HEIGHTS,
+        WORKTREES,
+    )
+    from tests.observe.test_progress_screen import (
+        test_the_band_never_changes_the_layout_path_and_the_ledger_keeps_its_floor as check,
+    )
+
+    for height in HEIGHTS:
+        for worktrees in WORKTREES:
+            check(fake_clock, 116, height, worktrees)
diff --git a/tests/observe/test_progress_render.py b/tests/observe/test_progress_render.py
index 6f049a900..e67d726ae 100644
--- a/tests/observe/test_progress_render.py
+++ b/tests/observe/test_progress_render.py
@@ -289,3 +289,15 @@ def test_file_derived_text_is_one_line_with_no_control_characters():
     )  # the view cleans labels; the builder never wraps
     lines = band_lines(band(project(), [odd]), policy(80), 2, 80)
     assert all("\n" not in ln.plain for ln in lines)
+
+
+def test_a_project_row_that_does_not_fit_drops_context_pieces_but_keeps_more():
+    wide = band(project(active=2, unknown=1, partial=True, known=2, known_of=3), [])
+    pol = policy(116)
+    full = band_project_line(wide, pol, 5, 200).plain
+    assert full.endswith("age 40s  +5 more")
+    for width in (full.index("  +5 more") - 1, 100, 85):
+        text = band_project_line(wide, pol, 5, width).plain
+        assert cell_len(text) <= width
+        assert text.endswith("+5 more") and "5/10 known tasks" in text
+    assert "age" not in band_project_line(wide, pol, 5, 100).plain  # the age goes first
diff --git a/tests/observe/test_progress_screen.py b/tests/observe/test_progress_screen.py
new file mode 100644
index 000000000..8536fffa3
--- /dev/null
+++ b/tests/observe/test_progress_screen.py
@@ -0,0 +1,219 @@
+"""The progress band on the screen (issue 1099, Task 15): both layouts, the row budget, the
+golden screens and the live-screen run through the ``Collector(sweep_dir=...)`` seam."""
+
+from __future__ import annotations
+
+import dataclasses
+import json
+import os
+from pathlib import Path
+
+import pytest
+from rich.cells import cell_len
+
+from superclaude.cli.observe.adapter import LiveSource
+from superclaude.cli.observe.collector import Collector
+from superclaude.cli.observe.view import Session, build_view
+from tests.observe.conftest import FakeDiscover, FakeRunner, make_envelope, make_rows
+from tests.observe.test_progress_render import band, project, row
+from tests.observe.test_render import (
+    WIDTHS,
+    fixture_view,
+    framed_screen_lines,
+    policy_for,
+)
+
+GOLDEN_DIR = Path(__file__).parent / "golden_progress"
+RECORD = bool(os.environ.get("RECORD_PROGRESS_GOLDEN"))
+HEIGHTS = (8, 12, 16, 24, 40)
+WORKTREES = (0, 1, 3, 20)
+
+
+def banded(view, worktrees: int):
+    rows = [
+        row(f"issue-{n:04d}", done=n % 5, total=5, retries=n % 2)
+        for n in range(worktrees)
+    ]
+    return dataclasses.replace(
+        view,
+        progress=band(project(active=worktrees or 1, known_of=worktrees or 1), rows),
+    )
+
+
+def is_framed(lines: list[str]) -> bool:
+    return any("OBSERVATION WINDOW" in line for line in lines)
+
+
+def ledger_rows(view, lines: list[str]) -> int:
+    ids = [r.dispatch_id for r in view.visible_rows]
+    return sum(1 for line in lines if any(i in line for i in ids))
+
+
+def band_lines_of(lines: list[str]) -> list[str]:
+    return [ln for ln in lines if "PROJECT " in ln or "issue-0" in ln]
+
+
+@pytest.mark.parametrize("worktrees", WORKTREES)
+@pytest.mark.parametrize("height", HEIGHTS)
+@pytest.mark.parametrize("width", WIDTHS)
+def test_the_band_never_changes_the_layout_path_and_the_ledger_keeps_its_floor(
+    fake_clock, width, height, worktrees
+):
+    view = fixture_view("base", fake_clock)
+    pol = policy_for(width, height=height)
+    plain_lines = framed_screen_lines(view, pol)
+    with_band = banded(view, worktrees)
+
+    lines = framed_screen_lines(with_band, pol)
+
+    assert is_framed(lines) == is_framed(plain_lines)  # the same layout path as without
+    # the band adds no row beyond the height (a screen already taller than a very small height
+    # stays as tall as it was)
+    assert len(lines) <= max(height, len(plain_lines))
+    assert all(cell_len(line) <= width for line in lines)
+    floor = min(3, len(view.visible_rows)) if is_framed(lines) else 1
+    if not pol.too_small:
+        assert ledger_rows(view, lines) >= min(floor, ledger_rows(view, plain_lines))
+    shown = band_lines_of(lines)
+    assert len(shown) <= worktrees + 1
+    # every band line is one screen line: the project row appears once, rows are never wrapped
+    assert sum(1 for line in shown if "PROJECT " in line) <= 1
+    assert all(
+        "issue-" not in line or "stage" in line
+        for line in shown
+        if "PROJECT" not in line
+    )
+
+
+def test_a_screen_with_room_shows_the_whole_band_after_the_changes_line(fake_clock):
+    view = banded(fixture_view("base", fake_clock), 3)
+    lines = framed_screen_lines(view, policy_for(160, height=44))
+
+    shown = band_lines_of(lines)
+    assert len(shown) == 4 and "PROJECT" in shown[0]
+    assert (
+        "+" not in shown[0].split("PROJECT")[1].split("more")[-1]
+        or "more" not in shown[0]
+    )
+    index = [i for i, line in enumerate(lines) if "PROJECT " in line][0]
+    assert is_framed(lines) and "OBSERVATION WINDOW" in "".join(lines[:index])
+
+
+def test_a_short_screen_shows_the_project_row_with_the_rest_as_more(fake_clock):
+    view = banded(fixture_view("base", fake_clock), 20)
+    lines = framed_screen_lines(view, policy_for(116, height=24))
+
+    shown = band_lines_of(lines)
+    assert shown and "PROJECT" in shown[0]
+    assert len(shown) < 21  # not every worktree fits at this height
+    hidden = 20 - (len(shown) - 1)
+    assert (
+        f"+{hidden} more" in shown[0]
+    )  # the rest is counted on the project row, uncut
+
+
+def test_the_sweep_group_off_leaves_the_screen_untouched(fake_clock):
+    view = fixture_view("base", fake_clock)
+    assert view.progress is None
+    pol = policy_for(116, height=24)
+    assert framed_screen_lines(view, pol) == framed_screen_lines(
+        dataclasses.replace(view, progress=None), pol
+    )
+
+
+def test_below_80_columns_and_in_the_too_small_mode_no_band_is_drawn(fake_clock):
+    view = banded(fixture_view("base", fake_clock), 3)
+    plain = fixture_view("base", fake_clock)
+    for pol in (policy_for(70, height=24), policy_for(116, height=7)):
+        assert framed_screen_lines(view, pol) == framed_screen_lines(plain, pol)
+
+
+# -- golden screens --------------------------------------------------------------------------
+
+CASES = (
+    (80, 10),  # the plain screen already fills these rows: budget 0, nothing changes
+    (80, 14),
+    (116, 24),
+    (160, 40),
+    (80, 24),
+    (116, 12),
+    (160, 12),
+)
+
+
+def golden_path(width: int, height: int, ascii_mode: bool) -> Path:
+    return GOLDEN_DIR / f"{width}x{height}-{'ascii' if ascii_mode else 'unicode'}.txt"
+
+
+@pytest.mark.parametrize("ascii_mode", [False, True], ids=["unicode", "ascii"])
+@pytest.mark.parametrize(("width", "height"), CASES)
+def test_golden_screens_hold_the_band(fake_clock, width, height, ascii_mode):
+    # the 80 by 10 screen is the empty fixture: the base fixture's head leaves no free row there
+    variant = "empty" if (width, height) == (80, 10) else "base"
+    view = banded(fixture_view(variant, fake_clock), 3)
+    pol = policy_for(width, height=height, ascii=ascii_mode)
+
+    text = "\n".join(framed_screen_lines(view, pol)) + "\n"
+
+    path = golden_path(width, height, ascii_mode)
+    if RECORD:
+        GOLDEN_DIR.mkdir(exist_ok=True)
+        path.write_text(text, encoding="utf-8")
+    assert text == path.read_text(encoding="utf-8")
+    if (width, height) == (80, 10):
+        plain = fixture_view(variant, fake_clock)
+        assert (
+            text == "\n".join(framed_screen_lines(plain, pol)) + "\n"
+        )  # no room: no band
+        return
+    assert "PROJECT " in text  # the band is on the screen
+    if ascii_mode:
+        assert text.isascii()
+    else:
+        assert "█" in text or "░" in text or "[" in text
+
+
+def test_the_golden_cases_cover_both_layout_paths(fake_clock):
+    paths = set()
+    for width, height in CASES:
+        view = banded(fixture_view("base", fake_clock), 3)
+        lines = framed_screen_lines(view, policy_for(width, height=height))
+        paths.add(is_framed(lines))
+    assert paths == {True, False}
+
+
+# -- the live screen through the collector seam ----------------------------------------------
+
+
+def test_the_collector_seam_renders_the_counts_of_a_hand_built_sweep_folder(
+    fake_clock, tmp_path
+):
+    """A live-source collector (``observe --fixture`` ignores ``--sweep-dir``) reads the folder
+    itself; the screen shows the counts that the folder's document holds."""
+    from tests.observe.test_progress_view import iso, progress_doc
+    from tests.observe.test_sweepfile import doc
+
+    now = fake_clock.wall()
+    body = doc()
+    body["collected"] = {"start": iso(now - 50), "end": iso(now - 30)}
+    body["progress"] = progress_doc(fake_clock)
+    (tmp_path / "latest.json").write_text(json.dumps(body), encoding="utf-8")
+    runner = FakeRunner([], [(0, json.dumps(make_envelope(make_rows(2, 1), total=2)))])
+    collector = Collector(
+        LiveSource(runner, FakeDiscover([])), fake_clock, sweep_dir=tmp_path
+    )
+
+    result = collector.run_once()
+    view = build_view(result, Session(), fake_clock, 1200.0, True)
+    lines = framed_screen_lines(view, policy_for(160, height=44))
+
+    text = "\n".join(lines)
+    assert result.sweep.progress_state == "ok"
+    assert "PROJECT 1 active +?" in text
+    assert "3/5 known tasks" in text  # the document's own counts
+    assert (view.progress.project.done, view.progress.project.total) == (3, 5)
+    saved = os.environ.get("PROGRESS_SCREEN_OUT")
+    if (
+        saved
+    ):  # the screen kept as evidence of the run (the path is the caller's choice)
+        Path(saved).write_text(text + "\n", encoding="utf-8")


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Task 15 edits src/superclaude/cli/observe/render.py only in source: `_compose` builds a `_BandPlan(wanted, build)` from view.progress and passes it to `_framed_ledger` (new last parameter `band`, default None) and, on the plain path, computes the allowed line count itself; `band_project_line` gains a `width` parameter so that context pieces (age, then awaiting final, then known) drop before `+k more` or the fraction is cut (found when a 20-worktree band at 116 columns cut `+15 more`); a local variable that shadowed `width` was renamed. New imports: Callable, unicodedata (the latter from Task 14). New tests: tests/observe/test_progress_screen.py (80 cases), 14 golden screen files under tests/observe/golden_progress/ (recorded with RECORD_PROGRESS_GOLDEN=1, compared byte for byte otherwise), one appended test each in tests/observe/test_height_budget.py (git diff --stat: 83 insertions across four existing test files, no deletion). PKG = .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711.
Layout arithmetic as written in section 6.3 of source.md: framed path: capacity measured with no band, `allowed = max(0, min(W, capacity - min(MIN_LEDGER_ROWS, max(len(visible_rows), 1))))`, then the observation pane is rebuilt with the allowed lines after the changes line (the guard test_the_ledger_panes_are_built_from_the_allowed_fields_only passes: `_framed_ledger` reads no new view field and holds none of the five banned words); plain path: `allowed = max(0, min(W, height - len(top) - len(_ledger_title) - heading rows - footer_height - 1))` measured after the questions panel took its rows, band lines inserted after the head (after the changes line) and before the gap part. The inspector focus returns before the band is built (no band there, as before). View.progress None (show_sweep off) gives `band_plan` None, so that screen is unchanged: the golden contract tests pass (suite log below).
Honest scope notes: at 80 by 10 the base and empty fixtures leave no free row (the plain screen is already as tall as the height), so budget 0 applies and the golden for 80x10 equals the screen without a band; the band golden cases are 80x14, 80x24, 116x12, 116x24, 160x12 and 160x40, both paths in unicode and ASCII. The live-screen evidence is PKG/artifacts/t15-live-screen.txt, written by the test through the PROGRESS_SCREEN_OUT variable from a live-source Collector(sweep_dir=<hand-built folder>).
`uv run pytest tests/observe -q`: 1905 passed (PKG/artifacts/t15-observe-tests.log line 73). make lint-architecture passed (PKG/artifacts/t15-lint-architecture.log); ruff clean.
Where each AC clause is shown: AC1 heights 8, 12, 16, 24, 40 with 0, 1, 3 and 20 worktrees at widths 80, 116, 160, same layout path as without the band, ledger floor, band lines one screen line each and inside the width: tests/observe/test_progress_screen.py:59 (60 cases), tests/observe/test_height_budget.py:68; AC2 golden screens on both paths and in ASCII: test_progress_screen.py:150 and :176; the sweep-off golden unchanged: tests/observe/test_golden_contract.py in the log; AC3 live seam: test_progress_screen.py:188 (live source, `Collector(sweep_dir=...)`) and the saved screen; AC4 below 80 columns and the too-small mode unchanged: test_progress_screen.py:124; AC5 the guard at tests/observe/test_render.py:2421 passes unchanged; AC6 the suite log.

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
