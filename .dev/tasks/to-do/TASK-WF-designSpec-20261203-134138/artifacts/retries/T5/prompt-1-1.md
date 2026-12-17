fb6287b2d1e4f8c9310fa3d2aa02bcccbfe0e5d1
Review one task for spec compliance.

Task brief: ## Task 5: Add the missing scale-grid combinations

Depends on: Task 4

Add only the combinations that `./artifacts/scale-grid-inventory.md` marks "missing", as tests in `tests/observe/test_fixtures.py` or a new `tests/observe/test_scale_grid.py`. Use `make_rows` and the existing fixture variants; render through the same helpers `tests/observe/test_render.py` uses, at 160, 116 and 80 columns, with NO_COLOR and with ASCII output.

Acceptance criteria:
- T5.AC1: Every cell and case marked "missing" in `./artifacts/scale-grid-inventory.md` now has a named test, and `uv run pytest tests/observe/ -v` passes.
- T5.AC2: Each new render test asserts the visible counts line (the "collected N / reported N" style line the guide shows at `docs/user-guide/observer.md` line 59) and that no row is dropped silently.
- T5.AC3: No test calls synthetic Run counts real orchestrator capacity, and none changes a file under `src/`.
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
Start sha: fb6287b2d1e4f8c9310fa3d2aa02bcccbfe0e5d1
Diff against the start snapshot: diff --git a/tests/observe/test_scale_grid.py b/tests/observe/test_scale_grid.py
new file mode 100644
index 000000000..abcd4a4b9
--- /dev/null
+++ b/tests/observe/test_scale_grid.py
@@ -0,0 +1,226 @@
+"""Scale grid: the nine size cells and the six cases, rendered at 160, 116 and 80 columns.
+
+The session and Run counts here are synthetic test inputs, nothing more. Each render test checks
+that every line fits the width, the visible ``collected N / reported N`` line, and that no row is
+dropped silently (the footer ``shown X/Y`` total, or a line that names the loss).
+"""
+# ruff: noqa: E741  (``l`` is a screen line in the comprehensions below)
+
+from __future__ import annotations
+
+import copy
+import json
+import re
+
+import pytest
+from rich.cells import cell_len
+
+from superclaude.cli.observe.adapter import LiveSource
+from superclaude.cli.observe.collector import Collector
+from superclaude.cli.observe.view import Session, build_view
+from tests.observe.conftest import (
+    FakeDiscover,
+    FakeRunner,
+    make_envelope,
+    make_rows,
+    strip_sgr,
+)
+from tests.observe.test_render import (
+    WIDTHS,
+    fixture_view,
+    policy_for,
+    printed,
+    screen_lines,
+)
+
+CELLS = [(n, r) for n in (50, 80, 100) for r in (5, 8, 10)]
+CASES = [
+    "uneven",
+    "shared-unmapped",
+    "historical",
+    "duplicate-out-of-order",
+    "stale",
+    "missing-fields",
+]
+
+
+# -- one helper per case: rows in, rows out -----------------------------------------------------------
+
+
+def uneven_rows(rows, n_runs):
+    """Run 0 owns 60% of the sessions; the other Runs share the rest."""
+    for i, row in enumerate(rows):
+        others = n_runs - 1
+        row["runId"] = "run-0" if i < len(rows) * 6 // 10 else f"run-{1 + i % others}"
+    return rows
+
+
+def shared_unmapped_rows(rows, n_runs):
+    """Rows 0 and 1 share one worktree, row 2 has no worktree id, the rest have their own."""
+    for i, row in enumerate(rows):
+        row["resource"] = {
+            "id": f"res-{i:03d}",
+            "ownershipState": "owned",
+            "releaseState": "held",
+            "worktreeId": "wt-shared" if i < 2 else f"wt-{i:03d}",
+            "ownerDispatchId": row["dispatchId"],
+            "originDispatchId": row["dispatchId"],
+            "recoveryAttemptCount": 0,
+        }
+    del rows[2]["resource"]["worktreeId"]
+    return rows
+
+
+def historical_rows(rows, n_runs):
+    """Every fourth row ends as released, retained or orphaned."""
+    ends = ["released", "retained", "orphaned"]
+    for i, row in enumerate(rows):
+        if i % 4 == 1:
+            row["terminalState"] = ends[(i // 4) % 3]
+            row["workerState"] = "exited"
+            row["projection"]["liveness"]["verdict"] = "ended"
+    return rows
+
+
+def duplicate_rows(rows, n_runs):
+    """Row 1 repeats row 0's dispatchId with an earlier observedAt (an out-of-order repeat)."""
+    rows[1] = copy.deepcopy(rows[0])
+    earlier = "2026-11-08T11:00:00Z"
+    rows[1]["projection"]["liveness"]["observedAt"] = earlier
+    rows[1]["projection"]["evidence"]["lastObservedAt"] = earlier
+    return rows
+
+
+def missing_field_rows(rows, n_runs):
+    """Row 0 has no dispatchId, row 1 no runId, row 2 no taskId."""
+    del rows[0]["dispatchId"]
+    del rows[1]["runId"]
+    del rows[2]["taskId"]
+    return rows
+
+
+ROW_CASES = {
+    "even": lambda rows, n_runs: rows,  # the make_rows output as it comes
+    "uneven": uneven_rows,
+    "shared-unmapped": shared_unmapped_rows,
+    "historical": historical_rows,
+    "duplicate-out-of-order": duplicate_rows,
+    "missing-fields": missing_field_rows,
+}
+
+
+def case_view(clock, case, n_rows, n_runs):
+    """The view of ``case`` built from ``make_rows(n_rows, n_runs)``; ``stale`` reads twice, and
+    the second read fails after a good first read."""
+    rows = make_rows(n_rows, n_runs)
+    if case == "stale":
+        good = (0, json.dumps(make_envelope(rows, total=n_rows)))
+        runner = FakeRunner([], [good, (1, "boom")])
+        collector = Collector(LiveSource(runner, FakeDiscover([])), clock)
+        collector.run_once()
+        return build_view(collector.run_once(), Session(), clock)
+    rows = ROW_CASES[case](rows, n_runs)
+    runner = FakeRunner([], [(0, json.dumps(make_envelope(rows, total=n_rows)))])
+    result = Collector(LiveSource(runner, FakeDiscover([])), clock).run_once()
+    return build_view(result, Session(), clock)
+
+
+def collected_for(case, n_rows):
+    """The ``collected N / reported N`` line each case must show. A repeated dispatchId is one
+    session; the other cases collect every row."""
+    n = n_rows - 1 if case == "duplicate-out-of-order" else n_rows
+    return f"collected {n} / reported {n_rows}"
+
+
+def ended_count(n_rows, n_runs):
+    """How many rows the screen hides as historical: the released and retained ones (an
+    orphaned row stays on the list)."""
+    rows = historical_rows(make_rows(n_rows, n_runs), n_runs)
+    return sum(1 for r in rows if r["terminalState"] in ("released", "retained"))
+
+
+# -- shared checks ------------------------------------------------------------------------------------
+
+
+def footer_total(lines):
+    """The ``(shown, total)`` pair of the one footer line."""
+    footer = [l for l in lines if re.search(r"shown \d+/\d+$", l)]
+    assert len(footer) == 1
+    return tuple(map(int, re.search(r"shown (\d+)/(\d+)$", footer[0]).groups()))
+
+
+def check_screen(lines, width, collected, total, loss_line=None):
+    """Fits the width; shows the exact counts line; the footer total is every row the screen
+    does not name as lost."""
+    assert all(cell_len(line) <= width for line in lines), [
+        l for l in lines if cell_len(l) > width
+    ]
+    assert any(l.startswith(collected) for l in lines), collected
+    shown, footer_y = footer_total(lines)
+    assert footer_y == total and shown <= footer_y
+    if loss_line is not None:
+        assert any(loss_line in l for l in lines), loss_line
+
+
+# -- the nine size cells: NO_COLOR and ASCII renders ----------------------------------------------------------
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+@pytest.mark.parametrize("n_rows,n_runs", CELLS)
+def test_size_cell_renders_with_no_color(fake_clock, n_rows, n_runs, width):
+    view = case_view(fake_clock, "even", n_rows, n_runs)
+    policy = policy_for(width, height=30, no_color=True)
+    check_screen(
+        screen_lines(view, policy),
+        width,
+        f"collected {n_rows} / reported {n_rows}",
+        n_rows,
+    )
+    out = printed(view, policy)
+    assert all(cell_len(line) <= width for line in strip_sgr(out).splitlines())
+    # NO_COLOR draws the same text as the coloured screen, only without styles
+    assert strip_sgr(out) == strip_sgr(printed(view, policy_for(width, height=30)))
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+@pytest.mark.parametrize("n_rows,n_runs", CELLS)
+def test_size_cell_renders_in_ascii(fake_clock, n_rows, n_runs, width):
+    view = case_view(fake_clock, "even", n_rows, n_runs)
+    policy = policy_for(width, height=30, ascii=True)
+    lines = screen_lines(view, policy)
+    check_screen(lines, width, f"collected {n_rows} / reported {n_rows}", n_rows)
+    out = printed(view, policy)
+    assert out.isascii() and "\n".join(lines).isascii()
+    assert all(cell_len(line) <= width for line in strip_sgr(out).splitlines())
+
+
+# -- the six cases at each of the nine size cells ---------------------------------------------------------
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+@pytest.mark.parametrize("n_rows,n_runs", CELLS)
+@pytest.mark.parametrize("case", CASES)
+def test_case_at_size_cell_fits_counts_and_drops_no_row_silently(
+    fake_clock, case, n_rows, n_runs, width
+):
+    view = case_view(fake_clock, case, n_rows, n_runs)
+    lines = screen_lines(view, policy_for(width, height=30))
+    total, loss_line = n_rows, None
+    if case == "historical":
+        ended = ended_count(n_rows, n_runs)
+        total, loss_line = n_rows - ended, f"{ended} historical hidden (h)"
+    elif case == "duplicate-out-of-order":
+        total, loss_line = n_rows - 1, "1 duplicate rows ignored"
+    elif case == "stale":
+        loss_line = "worker-list FAILED (exit 1)"
+    check_screen(lines, width, collected_for(case, n_rows), total, loss_line)
+
+
+@pytest.mark.parametrize("width", WIDTHS)
+def test_uneven_fixture_variant_renders_at_its_own_cell(fake_clock, width):
+    view = fixture_view("uneven", fake_clock)
+    lines = screen_lines(view, policy_for(width, height=30))
+    # 26 of the 80 sessions are historical: the footer total is 54 and the screen names the 26
+    check_screen(
+        lines, width, "collected 80 / reported 80", 54, "26 historical hidden (h)"
+    )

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
