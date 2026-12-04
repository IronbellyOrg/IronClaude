dfb7d8da6766ddbbd8cbc0d293fb83b19c10999c
Review one task for spec compliance.

Task brief: ## Task 9: Render checks for the group and the collapsible items

Depends on: Task 6, Task 8

Gate: same as Task 6.

Add render tests at 160, 116 and 80 columns, each with NO_COLOR and with ASCII output, with the "sweep" group present and absent, with both collapsible items collapsed and expanded, in `tests/observe/test_render.py` or a new `tests/observe/test_sweep_group_render.py`, and in `tests/observe/test_height_budget.py` for the longer inspector. Include a failed read after a good read with no limit and with a limit, the skewed read, the open-session line and the watcher-state outcomes.

Acceptance criteria:
- T9.AC1: The lifecycle word, the collapsed and expanded markers and the item names are readable by text alone in the NO_COLOR and ASCII renders, every line fits the width, and `tests/observe/test_height_budget.py` passes at all three widths with the items collapsed and expanded.
- T9.AC2: `uv run pytest tests/observe -q` passes.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: dfb7d8da6766ddbbd8cbc0d293fb83b19c10999c
Diff against the start snapshot: diff --git a/tests/observe/test_height_budget.py b/tests/observe/test_height_budget.py
index 98417b286..5156f0a25 100644
--- a/tests/observe/test_height_budget.py
+++ b/tests/observe/test_height_budget.py
@@ -32,3 +32,34 @@ def test_questions_on_screen_fits_the_height(
     assert len(lines) <= allowed or policy.too_small, (
         f"{len(lines)} rows at height {height}, width {width}"
     )
+
+
+# -- the longer inspector with the sweep group (issue 706, stage 2, task 9) ---------------------------
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+@pytest.mark.parametrize("height", (12, 24, 40, 44))
+@pytest.mark.parametrize("expanded", (False, True))
+def test_the_inspector_with_the_sweep_group_fits_the_height(
+    fake_clock, width, height, expanded
+):
+    import superclaude.cli.observe.view as view_module
+    from superclaude.cli.observe.view import Session, build_view
+    from tests.observe.test_render import framed_screen_lines
+    from tests.observe.test_sweep_items import _inspecting
+    from tests.observe.test_sweep_join import _facts, _read
+
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    both = frozenset({"recommendation", "watcher state"}) if expanded else frozenset()
+    saved = view_module.JOIN_ENABLED
+    view_module.JOIN_ENABLED = True
+    try:
+        session, view = _inspecting(fake_clock, read, both)
+        assert isinstance(session, Session) and build_view  # the inspector is open
+        lines = framed_screen_lines(view, policy_for(width, height=height))
+    finally:
+        view_module.JOIN_ENABLED = saved
+    policy = policy_for(width, height=height)
+    assert len(lines) <= policy.height or policy.too_small, (
+        f"{len(lines)} rows at height {height}, width {width}"
+    )
diff --git a/tests/observe/test_sweep_group_render.py b/tests/observe/test_sweep_group_render.py
new file mode 100644
index 000000000..6d1088f0e
--- /dev/null
+++ b/tests/observe/test_sweep_group_render.py
@@ -0,0 +1,179 @@
+"""The sweep group and its collapsible items on the rendered inspector (issue 706, stage 2,
+task 9): widths 160, 116 and 80, NO_COLOR and ASCII, group present and absent, items collapsed
+and expanded, the failed read, the skewed read, the open-session line and the watcher outcomes."""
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
+    OPEN_SESSION_LINE,
+    SWEEP_NO_ROW,
+    SWEEP_UNAVAILABLE,
+    Session,
+    build_view,
+)
+from tests.observe.test_render import WIDTHS, framed_screen_lines, policy_for, printed
+from tests.observe.test_sweep_items import _inspecting
+from tests.observe.test_sweep_join import (
+    LIMIT,
+    RECOMMENDATION,
+    _facts,
+    _failed_after,
+    _read,
+)
+
+BOTH = frozenset({"recommendation", "watcher state"})
+# colour and glyph modes: (ascii, no_color)
+MODES = ((False, False), (True, False), (False, True), (True, True))
+INSPECTOR_HEIGHT = 120  # tall enough that no group line is scrolled off
+
+
+@pytest.fixture(autouse=True)
+def join_on(monkeypatch):
+    monkeypatch.setattr(view_module, "JOIN_ENABLED", True)
+
+
+def _screen(
+    clock, read, width, ascii=False, no_color=False, expanded=frozenset(), **kw
+):
+    session, view = _inspecting(clock, read, expanded, **kw)
+    policy = policy_for(width, height=INSPECTOR_HEIGHT, ascii=ascii, no_color=no_color)
+    return framed_screen_lines(view, policy), view, policy
+
+
+def _flat(lines):
+    """The screen as words only: frames, padding and line breaks dropped."""
+    return " ".join(
+        "".join(ch for ch in line if ch not in "│┃║|+-─═╭╮╰╯┌┐└┘").split()
+        for line in lines
+    )
+
+
+def _words(lines):
+    return " ".join(
+        " ".join(ln.replace("│", " ").replace("|", " ").split()) for ln in lines
+    )
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+@pytest.mark.parametrize("ascii, no_color", MODES)
+@pytest.mark.parametrize("expanded", (frozenset(), BOTH))
+def test_the_group_reads_by_text_alone_and_fits_the_width(
+    fake_clock, width, ascii, no_color, expanded
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    lines, view, policy = _screen(fake_clock, read, width, ascii, no_color, expanded)
+    assert all(cell_len(ln) <= width for ln in lines)
+    text = _words(lines)
+    for needed in ("lifecycle: running", "recommendation", "watcher state"):
+        assert needed in text, needed
+    assert (OPEN_SESSION_LINE in text) or ("open session: cannot open" in text)
+    if expanded:
+        assert "v recommendation" in text and "v watcher state" in text
+        assert RECOMMENDATION.split()[0] in text and "ask relay" in text
+        assert "> recommendation" not in text
+    else:
+        assert "> recommendation (r to open)" in text
+        assert "> watcher state (w to open)" in text
+        assert "ask relay" not in text and RECOMMENDATION not in text.replace("  ", " ")
+    shown = printed(view, policy)
+    if no_color:
+        assert "\x1b" not in shown  # the text is the same without colour
+    if ascii:
+        assert all(ord(ch) < 128 for ch in shown)
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+@pytest.mark.parametrize("ascii, no_color", MODES)
+def test_the_screen_without_the_group_has_no_sweep_item_text(
+    fake_clock, width, ascii, no_color
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    lines, view, _ = _screen(fake_clock, read, width, ascii, no_color, show=False)
+    text = _words(lines)
+    assert "recommendation" not in text and "watcher state" not in text
+    assert "open session" not in text and "sweep rows" not in text
+    assert view.inspector_help.startswith("Esc back")
+    assert "r rec" not in view.inspector_help
+    assert all(cell_len(ln) <= width for ln in lines)
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+def test_a_failed_read_after_a_good_read_with_and_without_a_limit(fake_clock, width):
+    good = _read(fake_clock, {"w-001": _facts(1)}, age=60)
+    with_limit, _, _ = _screen(
+        fake_clock, _failed_after(good), width, expanded=BOTH, limit=LIMIT
+    )
+    text = _words(with_limit)
+    assert "stale (last good, read 1m ago)" in text and "join: matched" in text
+    assert all(cell_len(ln) <= width for ln in with_limit)
+    without, _, _ = _screen(fake_clock, _failed_after(good), width, expanded=BOTH)
+    text = _words(without)
+    assert SWEEP_UNAVAILABLE in text and "last good" not in text.split("sweep file")[-1]
+    assert "join: matched" not in text
+    assert all(cell_len(ln) <= width for ln in without)
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+def test_a_skewed_read_says_so_and_still_joins(fake_clock, width):
+    read = _read(fake_clock, {"w-001": _facts(1)}, age=-3600)
+    lines, _, _ = _screen(fake_clock, read, width, expanded=BOTH)
+    text = _words(lines)
+    assert "clock skew" in text and "join: matched" in text
+    assert all(cell_len(ln) <= width for ln in lines)
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+def test_the_unmatched_row_reads_unknown_under_the_open_recommendation(
+    fake_clock, width
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    lines, _, _ = _screen(fake_clock, read, width, expanded=BOTH, dispatch="w-002")
+    text = _words(lines)
+    assert (
+        "join: " + SWEEP_NO_ROW in text
+        and "v recommendation sweep: " + SWEEP_NO_ROW in text
+    )
+    assert OPEN_SESSION_LINE.split(":")[0] in text  # for an unjoined row too
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+@pytest.mark.parametrize(
+    "over, expected",
+    [
+        (
+            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=False),
+            "on time as of the sweep run",
+        ),
+        (
+            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=True),
+            "overdue as of the sweep run",
+        ),
+        (
+            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=None),
+            "delivery state unknown",
+        ),
+        (
+            dict(ask_relay_scan=None, ask_relay_lapsed=None),
+            "no ask relay scan recorded",
+        ),
+    ],
+)
+def test_the_four_watcher_state_outcomes_render(fake_clock, width, over, expected):
+    read = _read(fake_clock, {"w-001": _facts(1)}, **over)
+    lines, _, _ = _screen(
+        fake_clock, read, width, expanded=frozenset({"watcher state"})
+    )
+    assert expected in _words(lines)
+    assert all(cell_len(ln) <= width for ln in lines)
+
+
+def test_the_helpers_are_not_confused_by_the_dataclass_import():
+    assert dataclasses.is_dataclass(SweepRead) and Session().expanded == frozenset()
+    assert build_view  # imported for the module's own type checks

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This task adds tests only (tests/observe/test_sweep_group_render.py new; tests/observe/test_height_budget.py appended); no source file changed, so there are no changed symbols and no dependents. The tests reuse helpers of the earlier tasks' test files (test_sweep_items.py, test_sweep_join.py) and the render helpers of test_render.py.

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
