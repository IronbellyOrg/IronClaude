c050496a9ee068a1ed3e31431f0e74b235395fe4
Review one task for spec compliance.

Task brief: 
## Task 14: Add the bar glyph and the band line builders

Depends on: Task 13

Edit `src/superclaude/cli/observe/terminal.py`: add one glyph `bar_empty` (unicode `░`, ASCII `-`) to `GLYPHS` (line 30) next to the existing `block` glyph (line 35, `#` in ASCII); every glyph is read through `glyph()`. Edit `src/superclaude/cli/observe/render.py`: add pure helpers that turn a `ProgressBand` into one clipped line per item for the three width classes of `terminal.py` (80 to 115, 116 to 159, 160 and up; `MIN_WIDTH`, `LINE_WIDTH`, `FULL_WIDTH` at lines 21 to 24). The mock-ups, the column widths, the order rule, the state words and the KPI labels are in `.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md`, sections 5 and 6; the layout arithmetic is in section 6 of `./source.md`. Filled cells are the floor of width times complete over total; a known reason (`plan changed`, `source changed`, `ledger too large`, `ledger nonconforming`, `package unbound`) replaces the bar and the counts with its words; unknown with no reason shows `unknown`; a project with no active worktree shows `0 active` and no percent; a project whose task total is 0 while the active count is above 0 (for example after `fit_budget` dropped every row) shows the active count and no bar and no percent, and divides nothing (R2:F17); stale keeps the last fraction with `stale` beside it; partial coverage labels the fraction `known tasks`; the fraction and the state word are never truncated and the label is cut with the existing truncate glyph. Every file-derived string is cleaned before width calculation.

Covers: REQ-1099001, REQ-1099004

Acceptance criteria:
- T14.AC1: `tests/observe/test_render.py` holds line-level tests at widths 80, 116 and 160 that match the three mock-ups of the requirements file cell for cell, in unicode and in ASCII mode.
- T14.AC2: A worktree label that would wrap at 80 columns is clipped to exactly one line; a worktree with reason `plan changed` shows the words and no counts; a project with zero active worktrees shows `0 active` and no percent; a project with total 0 and 3 active worktrees shows `3 active`, no bar and no percent, and raises no division error (R2:F17).
- T14.AC3: No rendered line is wider than the width given, measured with the same cell-length function the renderer already uses.
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: c050496a9ee068a1ed3e31431f0e74b235395fe4
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/observe/render.py b/src/superclaude/cli/observe/render.py
index 5666b4728..7afeea3b2 100644
--- a/src/superclaude/cli/observe/render.py
+++ b/src/superclaude/cli/observe/render.py
@@ -12,6 +12,7 @@ matched over worker-controlled text.
 
 from __future__ import annotations
 
+import unicodedata
 from dataclasses import dataclass, replace
 from itertools import zip_longest
 
@@ -52,10 +53,13 @@ from superclaude.cli.observe.view import (
     UNAVAILABLE,
     CountsToken,
     DeskView,
+    ProgressBand,
     QuestionLine,
     QuestionsPanel,
     RowView,
     View,
+    WorktreeRow,
+    format_age,
     text_of,
 )
 
@@ -1128,6 +1132,144 @@ def _title_bar(lines: list[str], policy: TerminalPolicy) -> list[Line]:
     return out + [join(seg(" " * (width - cell_len(badge))), seg(badge, "attention"))]
 
 
+# -- the progress band (issue 1099) -------------------------------------------------------------
+#
+# Pure builders: a ``ProgressBand`` becomes one screen line per item. The band carries counts and
+# state words, never a percent or an estimate. A line is never wrapped: it is cut to the width it
+# is given, signals first, because the tail of the line is the part that drops. The fraction and
+# the state word come before the signals, so they survive a cut.
+
+BAND_BAR_CELLS = {"short": 10, "line": 14, "full": 20}
+BAND_LABEL_CELLS = 24
+BAND_STAGE_CELLS = 15  # the stage text and its gap
+# Known reasons that replace the bar and the counts, in the words the person reads.
+BAND_REASON_WORDS = {
+    "plan-changed": "plan changed",
+    "source-changed": "source changed",
+    "ledger-over-bound": "ledger too large",
+    "ledger-nonconforming": "ledger nonconforming",
+    "package-unbound": "package unbound",
+}
+
+
+def _band_bar(done: int, total: int, width: int, policy: TerminalPolicy) -> str:
+    """``[###---]``: the filled cells are the floor of ``width`` times ``done`` over ``total``."""
+    filled = min(width, max(0, (width * done) // total)) if total > 0 else 0
+    return (
+        "["
+        + glyph("block", policy) * filled
+        + glyph("bar_empty", policy) * (width - filled)
+        + "]"
+    )
+
+
+def _band_clean(text: str) -> str:
+    """One line of text: a line break or tab becomes a space and any other control character
+    goes. The view already ran ``sanitize``; this keeps the builders safe on their own and never
+    escapes a second time."""
+    return "".join(
+        " " if ch in "\n\r\t\v\f" else ch
+        for ch in text
+        if ch in "\n\r\t\v\f" or unicodedata.category(ch) not in ("Cc", "Cf", "Cs")
+    )
+
+
+def _band_reason_words(reason: str) -> str:
+    return _band_clean(BAND_REASON_WORDS.get(reason, reason.replace("-", " ")))
+
+
+def band_project_line(
+    band: ProgressBand, policy: TerminalPolicy, hidden: int = 0
+) -> Line:
+    """The project row. At 80 columns: active, the fraction, open and blocked; from 116 columns
+    also known, awaiting final and the age. ``hidden`` worktree rows show as ``+k more``."""
+    project = band.project
+    wide = policy.width_class in ("line", "full")
+    active = "unknown" if project.active is None else str(project.active)
+    head = f"PROJECT {active} active"
+    if project.partial or (project.unknown or 0) > 0:
+        head += " +?"
+    pieces = [head]
+    if project.active and project.total:  # no bar and no fraction without work to count
+        width = BAND_BAR_CELLS.get(policy.width_class, BAND_BAR_CELLS["short"])
+        pieces.append(_band_bar(project.done or 0, project.total, width, policy))
+        label = "known tasks" if project.partial else "tasks"
+        fraction = f"{project.done or 0}/{project.total} {label}"
+        pieces.append(f"{fraction} stale" if band.stale else fraction)
+        pieces.append(f"open {project.open}" if project.open is not None else "open ?")
+        pieces.append(
+            f"blocked {project.blocked}" if project.blocked is not None else "blocked ?"
+        )
+    elif band.stale:
+        pieces.append("stale")
+    if wide:
+        if project.known_of is not None and project.active:
+            pieces.append(f"known {project.known}/{project.known_of}")
+        if project.active:
+            pieces.append(f"awaiting final {project.awaiting_final}")
+        if band.age_seconds is not None:
+            pieces.append(f"age {format_age(band.age_seconds)}")
+    if hidden > 0:
+        pieces.append(f"+{hidden} more")
+    return seg("  ".join(pieces), "body")
+
+
+def band_worktree_line(row: WorktreeRow, policy: TerminalPolicy) -> Line:
+    """One worktree row: indent, label (24 cells, cut with the truncate glyph), stage, then the
+    bar and the counts, or the state words; blocked, retries and last change join from 116
+    columns. Never a percent."""
+    width_class = policy.width_class
+    bar_cells = BAND_BAR_CELLS.get(width_class, BAND_BAR_CELLS["short"])
+    label = clip(_band_clean(row.label), BAND_LABEL_CELLS, policy)
+    label += " " * max(BAND_LABEL_CELLS - cell_len(label), 0)
+    stage = f"stage {row.stage_index}/{row.stage_of}" if row.stage_index else "stage ?"
+    if row.milestones is not None and width_class == "full":
+        stage += " spec"
+    stage += " " * max(BAND_STAGE_CELLS - cell_len(stage), 1)
+    role = "body"
+    tail = ""
+    if row.milestones is not None:
+        done, of = row.milestones
+        body = f"{_band_bar(done, of, bar_cells, policy)}   {done}/{of} milestones"
+        if width_class == "full" and row.basis:
+            tail = f"  basis {row.basis}"
+    elif row.done is not None and row.total:
+        body = (
+            f"{_band_bar(row.done, row.total, bar_cells, policy)}"
+            f"   {row.done}/{row.total} tasks"
+        )
+        signals = []
+        if row.blocked > 0:
+            signals.append(f"{row.blocked} blocked")
+        if row.retries:
+            signals.append(f"retries {row.retries}")
+        if row.last_change_age_seconds is not None:
+            age = format_age(row.last_change_age_seconds)
+            signals.append(f"last change {age}" if width_class == "full" else age)
+        if signals and width_class != "short":
+            tail = "    " + "  ".join(signals)
+    elif row.reason is not None:
+        body, role = _band_reason_words(row.reason), "muted"
+    else:
+        body, role = "unknown", "muted"
+    return join(seg("  " + label + stage, "body"), seg(body, role), seg(tail, "body"))
+
+
+def band_lines(
+    band: ProgressBand | None, policy: TerminalPolicy, budget: int, width: int
+) -> list[Line]:
+    """At most ``budget`` lines, each cut to ``width`` cells. Budget 0: none; 1: the project row
+    only; n of 2 or more: the project row and n minus 1 worktree rows, the rest as ``+k more`` on
+    the project row. Worktree rows keep the order the producer gave (blocked, stage, key)."""
+    if band is None or budget <= 0:
+        return []
+    shown = band.rows[: budget - 1]
+    hidden = len(band.rows) - len(shown)
+    lines = [band_project_line(band, policy, hidden)]
+    lines += [band_worktree_line(row, policy) for row in shown]
+    return [line.rstripped().clipped(width, policy) for line in lines]
+
+
 def _plain_ledger(
     view: View, policy: TerminalPolicy, top_len: int, footer_height: int
 ) -> tuple[list[Line], object]:
diff --git a/src/superclaude/cli/observe/terminal.py b/src/superclaude/cli/observe/terminal.py
index 618a6257b..eb1b49f9a 100644
--- a/src/superclaude/cli/observe/terminal.py
+++ b/src/superclaude/cli/observe/terminal.py
@@ -33,6 +33,10 @@ GLYPHS: dict[str, tuple[str, str]] = {
     "hrule": ("─", "-"),
     "alive": ("●", "o"),
     "block": ("█", "#"),  # the big-digit font of the count strip
+    "bar_empty": (
+        "░",
+        "-",
+    ),  # the unfilled cells of a progress bar (the filled ones are ``block``)
     # Frame borders: rounded for the quiet panes, heavy for the one that asks for attention. The
     # ASCII forms are the same for both weights. A box character is never written as a literal:
     # ``ascii_safe`` would turn it into ``?``; always go through ``glyph()``.
diff --git a/src/superclaude/cli/observe/view.py b/src/superclaude/cli/observe/view.py
index dbd78b091..2cfd3087c 100644
--- a/src/superclaude/cli/observe/view.py
+++ b/src/superclaude/cli/observe/view.py
@@ -415,6 +415,9 @@ class WorktreeRow:
     blocked: int
     retries: int | None
     last_change_at: str | None
+    last_change_age_seconds: (
+        int | None
+    )  # now minus ``last_change_at``; the renderer has no clock
     packages: int
     milestones: tuple[int, int] | None  # (present, of) of a spec run; None for no run
     measurable: (
@@ -632,7 +635,8 @@ def progress_for_view(read: Any, now: float) -> tuple[Any, str | None]:
     return progress, "ok"
 
 
-def _band_row(w: Any) -> WorktreeRow:
+def _band_row(w: Any, now: float) -> WorktreeRow:
+    changed = iso_to_epoch(w.last_change_at)
     known = [p for p in w.packages if p.state == "ok" and p.tasks is not None]
     milestones = (
         (sum(1 for _, state in w.steps if state == "present"), len(w.steps))
@@ -654,6 +658,7 @@ def _band_row(w: Any) -> WorktreeRow:
         blocked=sum(p.tasks.blocked for p in known),
         retries=w.retries,
         last_change_at=w.last_change_at,
+        last_change_age_seconds=None if changed is None else max(int(now - changed), 0),
         packages=len(w.packages),
         milestones=milestones,
         measurable=w.active is True
@@ -671,7 +676,7 @@ def _progress_band(read: Any, now: float, max_age: float | None) -> ProgressBand
     progress, _state = progress_for_view(read, now)
     if progress is None:
         return None
-    rows = tuple(_band_row(w) for w in progress.worktrees)
+    rows = tuple(_band_row(w, now) for w in progress.worktrees)
     project = progress.project
     tasks = None if project is None else project.tasks
     active = None if project is None else project.active
diff --git a/tests/observe/test_progress_render.py b/tests/observe/test_progress_render.py
new file mode 100644
index 000000000..6f049a900
--- /dev/null
+++ b/tests/observe/test_progress_render.py
@@ -0,0 +1,291 @@
+"""The band line builders (issue 1099, Task 14): the three mock-ups of section 5 of
+``.dev/brainstorms/20261222-issue-1099-progress-bars-kpis/merged-requirements.md``, cell for cell,
+in unicode and in ASCII mode, and the state rules."""
+
+from __future__ import annotations
+
+import re
+
+import pytest
+from rich.cells import cell_len
+
+from superclaude.cli.observe.render import (
+    BAND_REASON_WORDS,
+    band_lines,
+    band_project_line,
+    band_worktree_line,
+)
+from superclaude.cli.observe.terminal import GLYPHS, glyph, resolve_policy
+from superclaude.cli.observe.view import ProgressBand, ProjectRow, WorktreeRow
+
+
+def policy(width: int, ascii_mode: bool = True):
+    return resolve_policy({}, "utf-8", {"ascii": True} if ascii_mode else {}, width, 40)
+
+
+def project(**over) -> ProjectRow:
+    data = dict(
+        active=3,
+        unknown=0,
+        omitted=0,
+        partial=False,
+        done=5,
+        total=10,
+        open=5,
+        blocked=1,
+        known=3,
+        known_of=3,
+        awaiting_final=0,
+    )
+    data.update(over)
+    return ProjectRow(**data)
+
+
+def row(key: str, **over) -> WorktreeRow:
+    data = dict(
+        key=key,
+        label=key,
+        active=True,
+        stage_word="implement",
+        stage_index=2,
+        stage_of=3,
+        basis="ledger+plan",
+        reason=None,
+        done=3,
+        total=5,
+        blocked=0,
+        retries=0,
+        last_change_at=None,
+        last_change_age_seconds=None,
+        packages=1,
+        milestones=None,
+        measurable=True,
+    )
+    data.update(over)
+    return WorktreeRow(**data)
+
+
+def band(project_row: ProjectRow, rows, **over) -> ProgressBand:
+    data = dict(age_seconds=40, stale=False, coverage="complete")
+    data.update(over)
+    return ProgressBand(project=project_row, rows=tuple(rows), **data)
+
+
+def uni(text: str) -> str:
+    """The unicode form of an ASCII mock-up: only the cells inside ``[...]`` change."""
+    return re.sub(
+        r"\[([#-]+)\]",
+        lambda m: (
+            "["
+            + m.group(1)
+            .replace("#", GLYPHS["block"][0])
+            .replace("-", GLYPHS["bar_empty"][0])
+            + "]"
+        ),
+        text,
+    )
+
+
+SPEC = dict(
+    stage_index=1,
+    done=None,
+    total=None,
+    milestones=(2, 4),
+    basis="artifact-presence",
+    stage_word=None,
+)
+
+# The mock-ups, with the two-cell indent of a worktree row; the documents' own indent of the
+# mock-up block is dropped.
+MOCKS = {
+    80: (
+        band(
+            project(),
+            [
+                row("issue-1374"),
+                row("issue-1099", **SPEC),
+                row("issue-hidden"),
+            ],
+        ),
+        3,
+        [
+            "PROJECT 3 active  [#####-----]  5/10 tasks  open 5  blocked 1  +1 more",
+            "  issue-1374              stage 2/3      [######----]   3/5 tasks",
+            "  issue-1099              stage 1/3      [#####-----]   2/4 milestones",
+        ],
+    ),
+    116: (
+        band(
+            project(active=2, unknown=1, partial=True, known=2, known_of=3),
+            [
+                row(
+                    "issue-1374",
+                    blocked=1,
+                    retries=1,
+                    last_change_age_seconds=1200,
+                ),
+                row(
+                    "issue-1301",
+                    active=None,
+                    done=None,
+                    total=None,
+                    reason="plan-changed",
+                ),
+            ],
+        ),
+        3,
+        [
+            "PROJECT 2 active +?  [#######-------]  5/10 known tasks  open 5  blocked 1  known 2/3  awaiting final 0  age 40s",
+            "  issue-1374              stage 2/3      [########------]   3/5 tasks    1 blocked  retries 1  20m",
+            "  issue-1301              stage 2/3      plan changed",
+        ],
+    ),
+    160: (
+        band(
+            project(active=2, unknown=1, partial=True, known=2, known_of=3),
+            [
+                row(
+                    "issue-1374 +2 pkgs",
+                    blocked=1,
+                    retries=1,
+                    last_change_age_seconds=1200,
+                ),
+                row("issue-1099", **SPEC),
+            ],
+        ),
+        3,
+        [
+            "PROJECT 2 active +?  [##########----------]  5/10 known tasks  open 5  blocked 1  known 2/3  awaiting final 0  age 40s",
+            "  issue-1374 +2 pkgs      stage 2/3      [############--------]   3/5 tasks    1 blocked  retries 1  last change 20m",
+            "  issue-1099              stage 1/3 spec [##########----------]   2/4 milestones  basis artifact-presence",
+        ],
+    ),
+}
+
+
+@pytest.mark.parametrize("width", sorted(MOCKS))
+@pytest.mark.parametrize("ascii_mode", [True, False], ids=["ascii", "unicode"])
+def test_the_three_mockups_match_cell_for_cell(width, ascii_mode):
+    progress_band, budget, expected = MOCKS[width]
+    pol = policy(width, ascii_mode)
+
+    lines = [ln.plain for ln in band_lines(progress_band, pol, budget, width)]
+
+    assert lines == ([uni(t) for t in expected] if not ascii_mode else expected)
+    assert all(cell_len(line) <= width for line in lines)
+
+
+def test_the_unicode_and_ascii_bar_glyphs_come_from_the_glyph_table():
+    assert GLYPHS["bar_empty"] == ("░", "-")
+    assert glyph("bar_empty", policy(80, False)) == "░"
+    assert glyph("bar_empty", policy(80, True)) == "-"
+    assert glyph("block", policy(80, True)) == "#"
+
+
+def test_filled_cells_are_the_floor_of_width_times_complete_over_total():
+    pol = policy(80)
+    for done, total, filled in (
+        (1, 3, 3),
+        (2, 3, 6),
+        (0, 5, 0),
+        (5, 5, 10),
+        (9, 10, 9),
+    ):
+        text = band_worktree_line(row("a", done=done, total=total), pol).plain
+        assert f"[{'#' * filled}{'-' * (10 - filled)}]" in text
+
+
+def test_a_label_that_would_wrap_is_cut_to_one_line_inside_the_width():
+    long = row("x" * 80)
+    for width in (80, 116, 160):
+        lines = band_lines(band(project(), [long]), policy(width), 2, width)
+        assert len(lines) == 2
+        assert all("\n" not in ln.plain and cell_len(ln.plain) <= width for ln in lines)
+        assert ">" in lines[1].plain  # the house truncate glyph
+        assert (
+            "stage 2/3" in lines[1].plain
+        )  # the stage and the fraction survive the cut
+
+
+def test_a_known_reason_replaces_the_bar_and_the_counts_with_its_words():
+    for reason, words in BAND_REASON_WORDS.items():
+        text = band_worktree_line(
+            row("a", done=None, total=None, reason=reason), policy(116)
+        ).plain
+        assert text.rstrip().endswith(words) and "[" not in text and "/5" not in text
+    assert (
+        "no evidence"
+        in band_worktree_line(
+            row("a", active=None, done=None, total=None, reason="no-evidence"),
+            policy(80),
+        ).plain
+    )
+
+
+def test_unknown_with_no_reason_shows_unknown_and_never_a_percent():
+    text = band_worktree_line(
+        row("a", active=None, done=None, total=None), policy(80)
+    ).plain
+    assert text.rstrip().endswith("unknown")
+    for width in (80, 116, 160):
+        for _, (progress_band, budget, _expected) in MOCKS.items():
+            joined = "".join(
+                ln.plain
+                for ln in band_lines(progress_band, policy(width), budget, width)
+            )
+            assert "%" not in joined
+
+
+def test_zero_active_worktrees_shows_0_active_and_no_bar_or_percent():
+    line = band_project_line(
+        band(project(active=0, done=0, total=0, open=0, blocked=0), []), policy(116)
+    ).plain
+    assert line.startswith("PROJECT 0 active") and "[" not in line and "%" not in line
+    assert "known" not in line and "awaiting" not in line
+
+
+def test_total_zero_with_active_worktrees_shows_the_count_and_divides_nothing():
+    for width in (80, 116, 160):
+        line = band_project_line(
+            band(project(active=3, done=0, total=0, open=0, blocked=0), []),
+            policy(width),
+        ).plain
+        assert line.startswith("PROJECT 3 active") and "[" not in line
+        assert "%" not in line and "tasks" not in line
+
+
+def test_stale_keeps_the_last_fraction_with_stale_beside_it():
+    line = band_project_line(band(project(), [], stale=True), policy(80)).plain
+    assert "5/10 tasks stale" in line
+
+
+def test_the_budget_decides_the_lines_and_the_rest_shows_as_more_on_the_project_row():
+    many = band(project(), [row(f"issue-{n}") for n in range(5)])
+    pol = policy(116)
+    assert band_lines(many, pol, 0, 116) == []
+    assert band_lines(None, pol, 5, 116) == []
+    only = band_lines(many, pol, 1, 116)
+    assert len(only) == 1 and only[0].plain.endswith("+5 more")
+    three = band_lines(many, pol, 3, 116)
+    assert len(three) == 3 and three[0].plain.endswith("+3 more")
+    assert [ln.plain.split()[0] for ln in three[1:]] == ["issue-0", "issue-1"]
+    everything = band_lines(many, pol, 6, 116)
+    assert len(everything) == 6 and "more" not in everything[0].plain
+
+
+def test_a_narrow_width_cuts_the_tail_and_no_line_is_wider_than_the_width():
+    signals = row("issue-1374", blocked=1, retries=1, last_change_age_seconds=1200)
+    for width in (80, 90, 116, 130, 160, 200):
+        lines = band_lines(band(project(), [signals]), policy(width), 2, width)
+        assert all(cell_len(ln.plain) <= width for ln in lines)
+    cut = band_lines(band(project(), [signals]), policy(116), 2, 70)
+    assert all(cell_len(ln.plain) <= 70 for ln in cut)
+    assert "3/5 tasks" in cut[1].plain  # the fraction comes before the signals
+
+
+def test_file_derived_text_is_one_line_with_no_control_characters():
+    odd = row(
+        "a", label="bad\nlabel"
+    )  # the view cleans labels; the builder never wraps
+    lines = band_lines(band(project(), [odd]), policy(80), 2, 80)
+    assert all("\n" not in ln.plain for ln in lines)
diff --git a/tests/observe/test_render.py b/tests/observe/test_render.py
index 22619b25b..6499e1631 100644
--- a/tests/observe/test_render.py
+++ b/tests/observe/test_render.py
@@ -2445,3 +2445,21 @@ def test_the_ledger_panes_are_built_from_the_allowed_fields_only():
     for invented in ("owner", "requester", "mapped", "SIGNALS", "affected"):
         assert invented not in source
         assert invented not in render_module.OBSERVATION_TITLE
+
+
+# -- the progress band lines (issue 1099, Task 14); the cases are in test_progress_render.py ----
+
+
+def test_the_progress_band_lines_match_the_three_mockups_at_80_116_and_160():
+    from rich.cells import cell_len
+
+    from tests.observe.test_progress_render import MOCKS, policy, uni
+
+    for width, (progress_band, budget, expected) in MOCKS.items():
+        for ascii_mode in (True, False):
+            from superclaude.cli.observe.render import band_lines
+
+            lines = band_lines(progress_band, policy(width, ascii_mode), budget, width)
+            want = expected if ascii_mode else [uni(t) for t in expected]
+            assert [ln.plain for ln in lines] == want
+            assert all(cell_len(ln.plain) <= width for ln in lines)


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Task 14 edits src/superclaude/cli/observe/terminal.py (GLYPHS gains `bar_empty`: unicode ░, ASCII `-`, next to `block`), src/superclaude/cli/observe/render.py (new pure builders band_project_line, band_worktree_line, band_lines, plus _band_bar, _band_clean, _band_reason_words, constants BAND_BAR_CELLS (10, 14, 20), BAND_LABEL_CELLS (24), BAND_STAGE_CELLS (15), BAND_REASON_WORDS; imports ProgressBand, WorktreeRow, format_age from view; `import unicodedata`), src/superclaude/cli/observe/view.py (WorktreeRow gains `last_change_age_seconds`, filled by _band_row(w, now): the renderer has no clock, so the age of the last change is computed in the view; this extends Task 13's dataclass by one field), and tests: new tests/observe/test_progress_render.py, one appended test in tests/observe/test_render.py (git diff --stat shows 66 insertions and no deletion across the three existing test files, so no existing assertion changed). The builders are not yet called by the screen; the layout wiring (framed and plain path, row budget) is Task 15, which depends on this task. PKG = .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711.
Layout reading used: the cells follow the three mock-ups of merged-requirements.md section 5 literally (label 24 cells then the stage field of 15 cells, bar of 10, 14 or 20 cells, three spaces before the counts, four before the signals, two between project pieces); the 160 column mock-up row of a spec run has `stage 1/3 spec` and `basis artifact-presence`. A known reason replaces the bar and counts only when the row has no counts or milestones to show (the producer gives these reasons null counts). Percent is never printed.
`uv run pytest tests/observe -q`: 1823 passed (PKG/artifacts/t14-observe-tests.log line 71). make lint-architecture passed (PKG/artifacts/t14-lint-architecture.log); ruff check and format clean.
Where each AC clause is shown: AC1 the three mock-ups cell for cell in unicode and ASCII at 80, 116 and 160: tests/observe/test_progress_render.py:168 (six cases) and tests/observe/test_render.py:2453; AC2 a worktree label that would wrap is clipped to one line: test_progress_render.py:198; reason `plan changed` shows words and no counts: :210; a project with zero active shows `0 active` and no percent: :239; total 0 with 3 active shows `3 active`, no bar, no percent, no division error: :247; AC3 no line wider than the width, measured with cell_len: the mock-up test, :198 and :276.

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
