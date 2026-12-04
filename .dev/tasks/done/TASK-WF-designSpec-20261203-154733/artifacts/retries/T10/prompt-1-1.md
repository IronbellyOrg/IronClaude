64dafe7a1367c1553e3d097e430fa6b00d106d0e
Review one task for spec compliance.

Task brief: ## Task 10: Add the ambiguous-join case to the scale grid

Depends on: Task 5

Gate: same as Task 5.

Extend `tests/observe/test_scale_grid.py` (stage 1) with the ambiguous-join case: sweep rows whose dispatch id appears twice in the sweep file, at the nine size cells (5, 8 and 10 Runs against 50, 80 and 100 sessions), at 160, 116 and 80 columns, NO_COLOR and ASCII. The stage 1 grid builds its cells with `LiveSource`, `FakeRunner` and `make_rows`, and the shared fixture sweep folder holds one file that every fixture variant reads, so this task does not add files to that folder: each cell gets its own per-test sweep folder (a temporary directory holding a sweep JSON written by the test under the name `latest.json`, the only name the reader reads since Task 2) passed as `sweep_dir=` to the `Collector` (the grid's `case_view` builds `Collector(LiveSource(...), clock)` with no sweep folder and calls `build_view(result, Session(), clock)`, so it must also pass a limit and `show_sweep` True as `build_view(result, session, clock, limit, True)`; the pattern is `tests/observe/test_sweep_labels.py` near lines 215 to 224); no live sweep or Orca call. The join outcomes and "sweep rows N" appear only in the inspector group, not in the list screen, so each cell also renders the inspector for a joined row, an ambiguous row and an unmatched row and asserts those lines and their width. A repeated `row_id` is dropped for both copies by the reader, so the expected outcome is "unknown (no sweep row)" for those rows, and "sweep rows N" counts the valid rows minus both copies of each repeated id; the test states those numbers. "No row dropped silently" applies to the observer's rows, as in stage 1. Synthetic counts are never described as real capacity.

Acceptance criteria:
- T10.AC1: A named test covers the ambiguous-join case at each of the nine size cells, and each asserts every line fits the width, the "collected N / reported N" line, the joined and unjoined outcomes, the exact "sweep rows N" count stated above and that no observer row is dropped silently.
- T10.AC2: `uv run pytest tests/observe -q` passes and no test calls synthetic Run counts real orchestrator capacity.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: 64dafe7a1367c1553e3d097e430fa6b00d106d0e
Diff against the start snapshot: diff --git a/tests/observe/test_scale_grid.py b/tests/observe/test_scale_grid.py
index abcd4a4b9..44411cceb 100644
--- a/tests/observe/test_scale_grid.py
+++ b/tests/observe/test_scale_grid.py
@@ -224,3 +224,76 @@ def test_uneven_fixture_variant_renders_at_its_own_cell(fake_clock, width):
     check_screen(
         lines, width, "collected 80 / reported 80", 54, "26 historical hidden (h)"
     )
+
+
+# -- the ambiguous-join case (issue 706, stage 2, task 10) -----------------------------------------------
+# A dispatch id that appears twice in the sweep file: the reader drops both copies, so the row reads
+# "unknown (no sweep row)", and "sweep rows N" counts the valid rows minus both copies. The session and
+# Run counts are synthetic test inputs, nothing more; each cell gets its own sweep folder, written by
+# the test under the one name the reader opens.
+
+
+import superclaude.cli.observe.view as view_module  # noqa: E402
+from tests.observe.test_sweepfile import doc, orca_row, person_row  # noqa: E402
+
+SWEPT = 20  # the first 20 sessions have a sweep row; w-002 appears twice in the file
+MODES = (("no-color", dict(no_color=True)), ("ascii", dict(ascii=True)))
+
+
+def join_view(clock, tmp_path, n_rows, n_runs, selected=None):
+    """The view of the cell with the join, and the count of sweep rows the file holds."""
+    rows = [orca_row(i, row_id=f"orca:w-{i:03d}") for i in range(1, SWEPT + 1)]
+    rows.append(orca_row(2, row_id="orca:w-002", evidence="the second copy"))
+    rows.append(
+        person_row(99)
+    )  # a transcript row counts in "sweep rows N" and never joins
+    runs = [f"run-{i}" for i in range(n_runs)]
+    sweep = doc(rows=rows, scope={"runs": runs, "root": "/repo", "worktrees": 1})
+    (tmp_path / "latest.json").write_text(json.dumps(sweep), encoding="utf-8")
+    envelope = make_envelope(make_rows(n_rows, n_runs), total=n_rows)
+    runner = FakeRunner([], [(0, json.dumps(envelope))])
+    collector = Collector(
+        LiveSource(runner, FakeDiscover([])), clock, sweep_dir=tmp_path
+    )
+    result = collector.run_once()
+    session = Session()
+    if selected is not None:
+        first = build_view(result, session, clock, 1200.0, True)
+        identity = next(r.identity for r in first.all_rows if r.dispatch_id == selected)
+        session = Session(focus="inspector", selected=identity)
+    return build_view(result, session, clock, 1200.0, True), result.sweep
+
+
+@pytest.mark.parametrize("mode, flags", MODES)
+@pytest.mark.parametrize("width", WIDTHS)
+@pytest.mark.parametrize("n_rows,n_runs", CELLS)
+def test_ambiguous_join_at_every_size_cell(
+    fake_clock, tmp_path, monkeypatch, n_rows, n_runs, width, mode, flags
+):
+    monkeypatch.setattr(view_module, "JOIN_ENABLED", True)
+    # 22 entries in the file: 20 distinct orca ids, one repeated id (an extra copy) and one
+    # transcript row. Both copies of the repeated id are dropped: 22 - 2 = 20 valid rows.
+    expected_rows = SWEPT + 1 + 1 - 2
+    # the list screen: fits the width, exact counts line, no observer row dropped silently
+    view, read = join_view(fake_clock, tmp_path, n_rows, n_runs)
+    assert read.state == "OK" and read.sweep_rows == expected_rows
+    assert read.bad_rows == 0 and "w-002" not in read.rows and "w-001" in read.rows
+    lines = screen_lines(view, policy_for(width, height=30, **flags))
+    check_screen(lines, width, f"collected {n_rows} / reported {n_rows}", n_rows)
+    assert len(view.all_rows) == n_rows  # every observer row is still there
+    # the inspector of a joined row, an ambiguous row and an unmatched row (in scope, no row)
+    wide = policy_for(width, height=150, **flags)
+    outcomes = {"w-001": "join: matched", "w-002": "join: unknown (no sweep row)"}
+    outcomes[f"w-{SWEPT + 20:03d}"] = "join: unknown (no sweep row)"
+    for dispatch, outcome in outcomes.items():
+        view, _ = join_view(fake_clock, tmp_path, n_rows, n_runs, selected=dispatch)
+        shown = screen_lines(view, wide)
+        assert all(cell_len(ln) <= width for ln in shown)
+        text = " ".join(" ".join(ln.split()) for ln in shown)
+        assert outcome in text, (dispatch, outcome)
+        assert (
+            f"sweep rows {expected_rows}, observer rows {n_rows}, sweep cut: no" in text
+        )
+        if mode == "ascii":
+            assert "\n".join(shown).isascii()
+    assert "the second copy" not in text  # a dropped copy shows nowhere

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This task adds one test (tests/observe/test_scale_grid.py, appended); no source file changed, so there are no changed symbols and no dependents. It reuses `orca_row`, `person_row` and `doc` of tests/observe/test_sweepfile.py and the grid helpers of the same file. The per-cell sweep folder is the test's own pytest temporary folder; it writes the file under the name `latest.json`, the only name the reader opens, and does not add files to src/superclaude/cli/observe/fixtures/sweeps/.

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
