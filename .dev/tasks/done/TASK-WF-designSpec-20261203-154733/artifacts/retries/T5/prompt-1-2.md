b0b94f296a40dd9820c6758ee3f4993719c551b8
Review one task for spec compliance.

Task brief: ## Task 5: Join sweep rows to observer rows and show the sweep group in the row detail

Depends on: Task 4

Gate: the recorded answers of Q1, Q5 and Q7 must be readable in `./artifacts/owner-answers.md` (Q7: read-only, stable ids only); if the record says anything else, stop and report.

In `src/superclaude/cli/observe/view.py`, join the observer row's `dispatch_id` to the sweep row keyed by the same text (an empty, absent or UNKNOWN dispatch id never joins; `_sort_key` turns a missing id into an empty string). Outcomes shown: matched; "unknown (no sweep row)"; "unknown (outside sweep scope)" when the row's Run is not in the file's `scope_runs`; "sweep data unavailable"; "not configured". Last-good rule (design-spec.md sections 5.4 and 6, test-table row for a failed read after a good read): when the current read is not OK, a limit is set and `_last_good_usable` (`view.py` near lines 514 to 532, which already gates the one-line text) is true for `SweepRead.last_good`, the join uses the rows of `last_good` and every sweep line of the group is labelled "stale (last good, read <age> ago)"; otherwise the outcome is "sweep data unavailable" (the last-good facts are never shown past the expiry or for another folder or Run set). Add a "sweep" group to `_inspector` before the unavailable-facts lines, in which every field's label is exactly `"sweep"` (as the stage 1 line is; the existing `orca_part` filter `f[0] != "sweep"` in `tests/observe/test_sweep_labels.py` then keeps passing, and the group name is carried in the text of the line), in this order: the sweep file line of stage 1; class and rule; evidence; policy; safe-to-close reason; summary; the lifecycle word with a text label that reads under NO_COLOR and ASCII; the issue as "#N (from branch name)" with its URL when set; pull request "unknown (no source)"; branch; worktree path as copyable text; dispatch id; the duplicate note when present. Task 6 then adds the two collapsible items and the open-session line, and the counts line below is the last line of the group, after them (Task 6 places its lines before it). Add one counts line "sweep rows N, observer rows M, sweep cut: yes or no" where N counts every valid sweep row including `transcript:` rows. Gating: the group and its lines appear only with `show_sweep` on and a sweep read other than "not configured"; with `show_sweep` off, or with no read, the inspector is exactly what stage 1 produced (the existing tests at `tests/observe/test_sweep_labels.py` near lines 92 to 95 expect nothing added without a read). Precedence of the outcomes, first match wins: (0) a read with no usable rows (the current read is not OK and the last-good rule does not apply, including an ABSENT read) wins over everything below: every row shows "sweep data unavailable" (the stage 1 sweep file line keeps its own wording, "none found" for an absent file); (1) an empty, absent or UNKNOWN dispatch id: "unknown (no sweep row)"; (2) the dispatch id is a key of the usable rows: matched, whatever the row's Run; (3) no such key and the row's Run is empty, UNKNOWN or not in `scope_runs` (and `scope_runs` is not empty: with no recorded scope the outcome is "unknown (no sweep row)", since an unknown scope is not asserted): "unknown (outside sweep scope)"; (4) otherwise "unknown (no sweep row)". A skewed read (state OK, `collected_end` beyond `SKEW_TOLERANCE_S` in the future) is not step (0): its rows join normally under steps (1) to (4) and the sweep file line says "clock skew"; the last-good rule never uses a skewed read. `JOIN_ENABLED` False skips steps (2) and (3): with it False a readable file gives "unknown (no sweep row)" for every row (steps (0) and (1) still apply, and the rest of the group shows). The sweep file line of stage 1 moves from after the unavailable-facts lines to the start of the group on purpose (the stage 1 test near line 271 of `test_sweep_labels.py` asserts only that the line is in the inspector; for a "not configured" read no group is shown and the stage 1 line stays where it was). In the counts line, "observer rows M" is the number of rows the observer collected (`len(rows)`, the same value as `len(all_rows)` and unaffected by a filter) and N comes from the read the group is built from (the last-good read under the last-good rule); when there is no usable read (step (0)) the line reads "sweep rows unknown, observer rows M, sweep cut: unknown" and never prints a count or a "no" taken from an empty read. The `LINKED SESSION` pane is drawn in `src/superclaude/cli/observe/render.py` (`_desk_evidence_pane` and `_desk_rows`, near lines 809 to 879), which builds a dict of labels and returns only a fixed set of rows, so a field added to `session_fields` in `view.py` `_desk` (near lines 974 to 1034, which receives no sweep read today) is never drawn and several fields with one label would collapse. So this task: gives `_desk` the sweep read through `build_view`; appends, under the same gate as the inspector group (`show_sweep` on and a read other than "not configured"), desk fields with their own distinct labels (a new constant `DESK_SWEEP_LABELS`, not the label "sweep") for the sweep file line, class and rule, summary and the lifecycle word (with the outcome text of the precedence above, "unknown (no sweep row)", "unknown (outside sweep scope)" or "sweep data unavailable" when there are no facts, and the "stale (last good, read <age> ago)" label under the last-good rule, as in the inspector); changes `_desk_rows` in `render.py` to draw them; and leaves out the two collapsible items and the open-session line, because the desk shows in list focus where the keys `r`, `w` and `x` do nothing. `tests/observe/test_view.py` near lines 1232 and 1389 pin `session_fields` to `DESK_LABELS` and a length of 9; they use the default `show_sweep` False and stay unchanged. The desk's height rule is `plan()` in `render.py` (near lines 1328 to 1371), which measures the built evidence pane and lets the desk give way to its existing notice (`DESK_HIDDEN`, `view.py` near line 116, is only that notice text) when it does not fit; the real command always shows the sweep, so extra desk rows can hide the desk on shorter terminals than before. The task result states the smallest terminal height at which the desk still shows with the sweep rows against the stage 1 height, and a test pins both at 160, 116 and 80 columns; the desk may give way to its notice below the new height. No new list column. Check `inspector_line_bound` (it sums over any number of fields; change it only if the check shows it is wrong). The join sits behind one constant `JOIN_ENABLED`. Before setting it, read both sides and record in `./artifacts/v8-code-check.md` whether either transforms the dispatch id: the sweep builds `orca:<dispatch>` from the `dispatchId` of the Orca `worker-list` row, falling back to the `dispatch.id` of the `worker-show` reply when the list row has none (`src/superclaude/cli/sweep/probes.py` near line 569, `_first(_get(list_row, "dispatchId"), _get(show, "dispatch", "id"))`; the V-8 file records this fallback as a second source of the sweep key that the observer, which maps only `dispatchId`, cannot match; plain ids are unaffected) (`src/superclaude/cli/sweep/probes.py` near line 569 and `src/superclaude/cli/sweep/classify.py` near line 1002) and the observer maps the same `dispatchId` key (`src/superclaude/cli/observe/parse.py` near line 59). The test is the equality of the two final keys, not the absence of any transformation: the observer sanitizes every string field of a row (`parse.py` near line 306) and the reader sanitizes the key it stores (`sweepfile.py` near line 262), so a shared sanitization step that leaves an ordinary dispatch id unchanged does not count against the join. The sweep side has its own text cleaning too: `to_json` writes `row_id` through the report's `sanitize` (`src/superclaude/cli/sweep/report.py` near lines 783 and 917), which also neutralises backslashes, `|`, HTML tags and Markdown links, and the observer's `sanitize` (`src/superclaude/cli/observe/sanitize.py`) does not, so the two sanitizers differ and the file records that. Build one `worker-list` row (from a fixture), run it through the observer's row parser and through the sweep side as the file is really written (the row builder's `orca:<dispatch>` passed through `to_json`, so the report's `sanitize` is included) and the reader's key extraction, and show the two final keys are equal for representative ids (a plain id, an id with a hyphen and digits, an id with a character a sanitizer strips, and an id with a `|` or `\` where the two sanitizers differ; only the plain ids decide `JOIN_ENABLED`, the others are recorded); write the ids, the lines read and the outcome in `./artifacts/v8-code-check.md`. If the final keys are equal for the plain ids, set `JOIN_ENABLED` True and write "verified in code; runtime check by a person with Orca access still advised" in that file; if they differ for plain ids, leave it False and say so in the task result. No Orca command is run.

Acceptance criteria:
- T5.AC1: `tests/observe/test_view.py` (or a new `tests/observe/test_sweep_join.py`) covers an empty id, an unknown id, no sweep row, outside scope, matched and a duplicate row id, and each shows the stated text with no merge by guess, following the precedence in the task text (the duplicate row id, which the reader drops for both copies, shows "unknown (no sweep row)" for an in-scope Run and follows step (3) otherwise; a skewed read joins normally; an empty or unknown dispatch id shows "unknown (no sweep row)" even when its Run is out of scope; a row with no key match and an out-of-scope or UNKNOWN Run shows "unknown (outside sweep scope)" when the file records a scope and "unknown (no sweep row)" when `scope_runs` is empty; a row whose key matches is matched whatever its Run; with no usable read every row shows "sweep data unavailable" and the counts line reads "sweep rows unknown, observer rows M, sweep cut: unknown"; with `JOIN_ENABLED` False every row of a readable file, including one with an out-of-scope Run, shows "unknown (no sweep row)").
- T5.AC2: A test shows a matched row displays the verbatim class, rule, evidence, policy and safe-to-close reason from the file, and the lifecycle word; a `transcript:` row counts in "sweep rows N" and never joins.
- T5.AC3: A test sets `JOIN_ENABLED` to each of its two values: False gives "unknown (no sweep row)" for every row of a readable file, whatever its dispatch id and Run (steps (2) and (3) of the precedence are skipped), while the rest of the group still shows; True gives the matched facts. Every test in Tasks 5, 6, 7, 9 and 10 that needs a matched row sets `JOIN_ENABLED` True itself (patching the constant), so those tests pass whichever value the V-8 outcome left in the code.
- T5.AC4: A test shows the last-good rule: a good read followed by a failed read with a limit set and inside the usable window shows the last good facts labelled "stale (last good, read <age> ago)"; past the window, with another Run set or folder, or with no limit set, it shows "sweep data unavailable" and no facts.
- T5.AC5: A test shows the observer's final dispatch key and the reader's final key are equal for the representative ids of the V-8 check, using the same fixture row on both sides.
- T5.AC6: `./artifacts/v8-code-check.md` exists, names the ids, the lines read on each side and states the outcome; `JOIN_ENABLED` matches that outcome.
- T5.AC7: A test on the rendered `LINKED SESSION` pane (the output of `render.py`, not only `session_fields`) shows the sweep file line, class and rule, summary and the lifecycle word for a matched row, an unmatched row and a last-good read at 160, 116 and 80 columns at the pinned heights above, and shows the pane identical to stage 1 with `show_sweep` off; the desk never shows the collapsible items or the open-session line; every new test that writes a sweep file writes it as `latest.json` (the name the reader reads since Task 2; the existing tests were migrated in Task 2).
- T5.AC8: `tests/observe/test_inspector_scroll.py`, the render tests and the recorded release-1 golden tests pass unchanged, and the Orca-derived lines of the screen are identical with and without a sweep file (the record and the snapshot are covered by Task 7).
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, no new write path in the observer (the only new writes of this plan are the sweep's own, in Task 1: `latest.json` and the removal of its own old reports, both only directly in the default folder `<root>/.dev/sweeps`, never in a folder given by `--output` below it), and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Stable ids only: nothing is shown as a live handle to act on. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep field is never presented as an Orca field; every fact names its source.
- Fixture mode never reads the real sweep folder. The recorded release-1 screens, records and snapshots stay byte-identical unless a task names the change; the sweep line and group show only when `show_sweep` is on, as in stage 1.
- Every owner answer a task relies on is the recorded copy in `./artifacts/owner-answers.md` (Q1 = a, Q2 = yes, Q3 = yes; Q4 a scheduled job every 10 minutes with a 20-minute stale limit; Q5 the view cannot open sessions; Q6 and Q7 recommendation text and watcher state, read-only, collapsed by default; third answer: the sweep writes a fixed `latest.json` by atomic rename, the observer reads it directly without scanning the folder, and the sweep keeps one hour of timestamped history behind one constant). A task stops and reports when that record says something else.
- The code stage 1 built is on the branch this plan starts from: `src/superclaude/cli/observe/sweepfile.py`, the `sweep` field of `CycleResult`, `build_view(result, session, clock, sweep_max_age, show_sweep)` and `View.sweep_text` in `src/superclaude/cli/observe/view.py`, and the `detail` object in `src/superclaude/cli/sweep/report.py`. Read them before changing them.
- The two readings the planner made, which the owner can redirect: recommendation text is the sweep's own next-inspection sentence per rule; watcher state is the ask relay's last complete scan and its overdue flag from the sweep file.
- Release note, outside this plan: the join is checked in code (Task 5) but its runtime check, that the observer's dispatch id and the sweep's `<dispatch>` have the same text, still needs a person with Orca access; no task here runs an Orca command.
Start sha: b0b94f296a40dd9820c6758ee3f4993719c551b8
Diff against the start snapshot: diff --git a/src/superclaude/cli/observe/render.py b/src/superclaude/cli/observe/render.py
index 791d26cc6..7143c6192 100644
--- a/src/superclaude/cli/observe/render.py
+++ b/src/superclaude/cli/observe/render.py
@@ -33,6 +33,7 @@ from superclaude.cli.observe.view import (
     DESK_EVIDENCE_TITLE,
     DESK_HIDDEN,
     DESK_SELECTED_HIDDEN,
+    DESK_SWEEP_LABELS,
     DESK_TEXT_LINES,
     DESK_TITLE,
     DESK_WORKTREE_NOTE,
@@ -876,6 +877,8 @@ def _desk_rows(fields: tuple[tuple[str, str], ...]) -> list[tuple[str, str, str]
         rows.append(("worktree", "unknown", "muted"))
     else:
         rows.append(("worktree", f"{worktree}  (this session only)", "body"))
+    # The sweep fields (only present with the sweep shown): plain text, one row each.
+    rows += [(name, got[name], "body") for name in DESK_SWEEP_LABELS if name in got]
     return rows
 
 
diff --git a/src/superclaude/cli/observe/view.py b/src/superclaude/cli/observe/view.py
index 6d206a530..83e27d6e1 100644
--- a/src/superclaude/cli/observe/view.py
+++ b/src/superclaude/cli/observe/view.py
@@ -140,6 +140,20 @@ NO_MATCH_TEXT = "no rows match the filter or the historical setting"
 SOURCE_COUNT_KEYS = ("active", "reclaimable", "retained", "released")
 UNAVAILABLE_FACTS = ("report status", "acceptance", "tests", "approval")
 
+# Issue 706, stage 2: the join of the sweep file's rows to the observer's rows, by dispatch id.
+# True after the V-8 code check (./artifacts/v8-code-check.md of the plan package): the
+# observer's dispatch id and the sweep's ``orca:<dispatch>`` key have the same text for ordinary
+# ids. False makes every row read "unknown (no sweep row)" while the rest of the group shows.
+JOIN_ENABLED = True
+SWEEP_NO_ROW = "unknown (no sweep row)"
+SWEEP_OUTSIDE_SCOPE = "unknown (outside sweep scope)"
+SWEEP_UNAVAILABLE = "sweep data unavailable"
+SWEEP_PR_UNKNOWN = "unknown (no source)"
+# The desk shows these sweep fields (labels apart from the inspector's "sweep" label, which
+# would collapse into one key); the collapsible items and the open-session line stay in the
+# inspector, where the keys that open them work.
+DESK_SWEEP_LABELS = ("sweep file", "sweep class", "sweep summary", "sweep lifecycle")
+
 
 @dataclass(frozen=True)
 class Key:
@@ -569,8 +583,151 @@ def _sweep_text(
     return f"{base}; age unknown"
 
 
+@dataclass(frozen=True)
+class _SweepContext:
+    """What the sweep group of every row is built from, once per ``build_view``."""
+
+    read: Any  # the read whose rows are joined; None when there is no usable read
+    label: (
+        str | None
+    )  # "stale (last good, read <age> ago)" when ``read`` is the last good one
+    file_line: str  # the stage 1 sweep file line
+    observer_rows: int  # the rows the observer collected
+
+
+def _sweep_context(
+    read: Any,
+    sweep_text: str | None,
+    now: float,
+    max_age: float | None,
+    rows: tuple[Row, ...],
+) -> _SweepContext | None:
+    """None when no group is shown: no read, or a folder that is not configured."""
+    if read is None or sweep_text is None or read.state == "NOT_CONFIGURED":
+        return None
+    if (
+        read.state == "OK"
+    ):  # a stale or skewed read still joins; only its file line says so
+        return _SweepContext(read, None, sweep_text, len(rows))
+    if _last_good_usable(read, now, max_age, rows):
+        last = read.last_good
+        label = f"stale (last good, read {_sweep_age(last, now)} ago)"
+        return _SweepContext(last, label, sweep_text, len(rows))
+    return _SweepContext(None, None, sweep_text, len(rows))  # no usable rows
+
+
+def _sweep_outcome(row: Row, read: Any) -> tuple[str, Any]:
+    """(outcome text, facts or None) of one observer row against the usable rows of the file.
+
+    First match wins: (1) an empty, absent or UNKNOWN dispatch id never joins; (2) a key of the
+    sweep rows is matched whatever the row's Run; (3) no key, and the row's Run is empty,
+    UNKNOWN or not in the file's ``scope_runs`` (a recorded scope only): outside the scope;
+    (4) otherwise no sweep row. ``JOIN_ENABLED`` False skips (2) and (3). Nothing is merged by
+    guess: a repeated sweep row id was already dropped by the reader.
+    """
+    key = row.dispatch_id
+    if not isinstance(key, str) or not key or "dispatch_id" in row.absent_fields:
+        return SWEEP_NO_ROW, None
+    if not JOIN_ENABLED:
+        return SWEEP_NO_ROW, None
+    facts = read.rows.get(key)
+    if facts is not None:
+        return "matched", facts
+    run = row.run_id
+    if read.scope_runs and not (
+        isinstance(run, str) and run and run in read.scope_runs
+    ):
+        return SWEEP_OUTSIDE_SCOPE, None
+    return SWEEP_NO_ROW, None
+
+
+def _known(value: Any) -> str:
+    return "unknown" if value is None else str(value)
+
+
+def _sweep_group_lines(
+    row: Row, ctx: _SweepContext, items: tuple[tuple[str, str], ...] = ()
+) -> tuple[tuple[str, str], ...]:
+    """The "sweep" group of the inspector: every field is labelled exactly ``sweep`` and the
+    line names its own subject. ``items`` (the collapsible items and the open-session line) go
+    before the counts line, which is the last line of the group."""
+    suffix = f" ({ctx.label})" if ctx.label else ""
+    lines: list[tuple[str, str]] = [("sweep", ctx.file_line)]
+    read = ctx.read
+    if read is None:
+        lines.append(("sweep", SWEEP_UNAVAILABLE))
+        counts = (
+            f"sweep rows unknown, observer rows {ctx.observer_rows}, sweep cut: unknown"
+        )
+    else:
+        outcome, facts = _sweep_outcome(row, read)
+        lines.append(("sweep", f"join: {outcome}{suffix}"))
+        if facts is not None:
+            issue = (
+                "unknown"
+                if facts.issue_number is None
+                else f"#{facts.issue_number} (from branch name)"
+                + (f" {facts.issue_url}" if facts.issue_url else "")
+            )
+            lines += [
+                (
+                    "sweep",
+                    f"class and rule: {_known(facts.cls)} / {_known(facts.rule)}{suffix}",
+                ),
+                ("sweep", f"evidence: {_known(facts.evidence)}{suffix}"),
+                ("sweep", f"policy: {_known(facts.policy)}{suffix}"),
+                (
+                    "sweep",
+                    f"safe to close reason: {_known(facts.safe_to_close_reason)}{suffix}",
+                ),
+                ("sweep", f"summary: {_known(facts.summary)}{suffix}"),
+                ("sweep", f"lifecycle: {_known(facts.lifecycle)}{suffix}"),
+                ("sweep", f"issue: {issue}{suffix}"),
+                ("sweep", f"pull request: {SWEEP_PR_UNKNOWN}{suffix}"),
+                ("sweep", f"branch: {_known(facts.branch)}{suffix}"),
+                ("sweep", f"worktree path: {_known(facts.worktree_path)}{suffix}"),
+            ]
+        lines.append(("sweep", f"dispatch id: {_field(row, 'dispatch_id')}{suffix}"))
+        if facts is not None and facts.duplicate_note:
+            lines.append(("sweep", f"note: {facts.duplicate_note}{suffix}"))
+        counts = (
+            f"sweep rows {read.sweep_rows}, observer rows {ctx.observer_rows}, "
+            f"sweep cut: {'yes' if read.cut else 'no'}"
+        )
+    lines.extend(items)
+    lines.append(("sweep", counts + suffix))
+    return tuple(lines)
+
+
+def _desk_sweep_fields(row: Row, ctx: _SweepContext) -> tuple[tuple[str, str], ...]:
+    """The four sweep fields of the desk (``DESK_SWEEP_LABELS``): the sweep file line, class and
+    rule, the summary and the lifecycle word, or the outcome text when there are no facts."""
+    suffix = f" ({ctx.label})" if ctx.label else ""
+    if ctx.read is None:
+        outcome, facts = SWEEP_UNAVAILABLE, None
+    else:
+        outcome, facts = _sweep_outcome(row, ctx.read)
+    if facts is None:
+        return (
+            (DESK_SWEEP_LABELS[0], ctx.file_line),
+            (DESK_SWEEP_LABELS[1], outcome + suffix),
+            (DESK_SWEEP_LABELS[2], "unknown"),
+            (DESK_SWEEP_LABELS[3], "unknown"),
+        )
+    return (
+        (DESK_SWEEP_LABELS[0], ctx.file_line),
+        (DESK_SWEEP_LABELS[1], f"{_known(facts.cls)} / {_known(facts.rule)}{suffix}"),
+        (DESK_SWEEP_LABELS[2], _known(facts.summary) + suffix),
+        (DESK_SWEEP_LABELS[3], _known(facts.lifecycle) + suffix),
+    )
+
+
 def _inspector(
-    row: Row, result: Any, snapshot: Any, sweep_text: str | None = None
+    row: Row,
+    result: Any,
+    snapshot: Any,
+    sweep_text: str | None = None,
+    sweep_group: tuple[tuple[str, str], ...] | None = None,
 ) -> tuple[tuple[str, str], ...]:
     lines: list[tuple[str, str]] = [
         ("dispatchId", _field(row, "dispatch_id")),
@@ -612,8 +769,10 @@ def _inspector(
     )
     if snapshot is not None:
         lines.append(("runs seen", aggregate(len(runs), unknown_runs)))
+    if sweep_group is not None:  # the group starts with the sweep file line
+        lines.extend(sweep_group)
     lines.extend((fact, UNAVAILABLE) for fact in UNAVAILABLE_FACTS)
-    if sweep_text is not None:
+    if sweep_text is not None and sweep_group is None:
         lines.append(("sweep", sweep_text))
     if snapshot is not None:
         lines.extend(("source warning", warning) for warning in snapshot.warnings)
@@ -640,6 +799,7 @@ def _row_view(
     mode: str,
     force_not_reobserved: bool = False,
     sweep_text: str | None = None,
+    sweep_ctx: _SweepContext | None = None,
 ) -> RowView:
     stamp = parse_timestamp(row.evidence_last_observed_at)
     age = "unknown" if stamp is None else format_age(clock.wall() - stamp)
@@ -665,7 +825,13 @@ def _row_view(
         frozen=frozen,
         historical=is_historical(row),
         selected=selected,
-        inspector=_inspector(row, result, snapshot, sweep_text),
+        inspector=_inspector(
+            row,
+            result,
+            snapshot,
+            sweep_text,
+            None if sweep_ctx is None else _sweep_group_lines(row, sweep_ctx),
+        ),
         raw=row,
     )
 
@@ -980,6 +1146,7 @@ def _desk(
     partial: bool,
     worker_state: str,
     as_of: str,
+    sweep_ctx: _SweepContext | None = None,
 ) -> DeskView | None:
     """The Decision Desk, or None unless the link is on and a question is selected (R3).
 
@@ -1011,6 +1178,8 @@ def _desk(
                 ("evidence age", row.evidence_age),
                 ("resource.worktreeId", _field(row.raw, "worktree_id")),
             )
+            if sweep_ctx is not None:  # only with the sweep shown (a stage 2 addition)
+                fields += _desk_sweep_fields(row.raw, sweep_ctx)
             notes.append(DESK_WORKTREE_NOTE)
             if not row.raw.reobserved:
                 notes.append(DESK_NOT_REOBSERVED)
@@ -1106,8 +1275,14 @@ def build_view(
     if result.code == "overrun":
         cells.append(f"cycle overran ({int(result.duration)}s)")
     header2 = "  ".join(cells)
+    sweep_read = getattr(result, "sweep", None)
     sweep_text = (
-        _sweep_text(getattr(result, "sweep", None), clock.wall(), sweep_max_age, rows)
+        _sweep_text(sweep_read, clock.wall(), sweep_max_age, rows)
+        if show_sweep
+        else None
+    )
+    sweep_ctx = (
+        _sweep_context(sweep_read, sweep_text, clock.wall(), sweep_max_age, rows)
         if show_sweep
         else None
     )
@@ -1161,6 +1336,7 @@ def build_view(
             changed=row.identity in flagged,
             mode=mode,
             sweep_text=sweep_text,
+            sweep_ctx=sweep_ctx,
             **extra,
         )
 
@@ -1256,6 +1432,7 @@ def build_view(
             partial=bool(partial),
             worker_state=state,
             as_of=as_of,
+            sweep_ctx=sweep_ctx,
         ),
     )
 
diff --git a/tests/observe/test_sweep_join.py b/tests/observe/test_sweep_join.py
new file mode 100644
index 000000000..ace41bb56
--- /dev/null
+++ b/tests/observe/test_sweep_join.py
@@ -0,0 +1,539 @@
+"""The join of sweep rows to observer rows and the sweep group (issue 706, stage 2, task 5)."""
+
+from __future__ import annotations
+
+import dataclasses
+import json
+
+import pytest
+from rich.cells import cell_len
+
+import superclaude.cli.observe.view as view_module
+from superclaude.cli.observe.adapter import LiveSource
+from superclaude.cli.observe.collector import Collector
+from superclaude.cli.observe.parse import UNKNOWN, parse_page
+from superclaude.cli.observe.sweepfile import (
+    LATEST_NAME,
+    SweepRead,
+    SweepRowFacts,
+    read_sweep,
+)
+from superclaude.cli.observe.view import (
+    DESK_EVIDENCE_TITLE,
+    SWEEP_NO_ROW,
+    SWEEP_OUTSIDE_SCOPE,
+    SWEEP_UNAVAILABLE,
+    Session,
+    build_view,
+)
+from superclaude.cli.sweep import report as sweep_report
+from superclaude.cli.sweep.probes import parse_worker_show
+from tests.observe.conftest import (
+    QRUN,
+    FakeDiscover,
+    FakeRunner,
+    make_envelope,
+    make_rows,
+    routed_runner_responses,
+)
+from tests.observe.test_render import (
+    ok_message,
+    policy_for,
+    r3_rows,
+    screen_lines,
+)
+
+FOLDER = "/repo/.dev/sweeps"
+LIMIT = 600.0
+RECOMMENDATION = "read the worker's last transcript lines to confirm it is active"
+JOIN_AT_IMPORT = view_module.JOIN_ENABLED  # before the autouse fixture patches it
+
+
+@pytest.fixture(autouse=True)
+def join_on(monkeypatch):
+    """Every test here that needs a matched row sets JOIN_ENABLED True itself."""
+    monkeypatch.setattr(view_module, "JOIN_ENABLED", True)
+
+
+# -- V-8: the dispatch id has the same final text on both sides -------------------------------
+
+
+def _observer_key(dispatch: str) -> str:
+    row = make_rows(1, 1)[0]
+    row["dispatchId"] = dispatch
+    return parse_page(make_envelope([row]), "ns", 1).rows[0].dispatch_id
+
+
+def _sweep_key(dispatch: str, tmp_path) -> str:
+    """The key the observer's reader holds for ``dispatch``: the sweep builds ``orca:<dispatch>``
+    from the ``dispatchId`` of the list row (probes.parse_worker_show, classify ``row_id``),
+    ``to_json`` writes ``row_id`` through the report's ``sanitize``, and the reader keys the
+    text after ``orca:`` through the observer's own ``sanitize``."""
+    observation = parse_worker_show("run-0", {"dispatchId": dispatch}, None)
+    row_id = sweep_report.sanitize(f"orca:{observation.dispatch}")
+    doc = {
+        "schema_version": 1,
+        "observed_at": "2026-11-08T11:59:31Z",
+        "collected": {"end": "2026-11-08T11:59:30Z"},
+        "scope": {"runs": ["run-0"]},
+        "rows": [{"row_id": row_id, "class": "working"}],
+    }
+    (tmp_path / LATEST_NAME).write_text(json.dumps(doc), encoding="utf-8")
+    (key,) = read_sweep(tmp_path).rows
+    return key
+
+
+@pytest.mark.parametrize(
+    "dispatch",
+    [
+        "ctx_4e3237d227c3",  # the form of the captured Orca dispatch ids
+        "disp_0001",
+        "disp-0a1b2c-3",
+        "d7b1e9f0-1234-4abc-9def-0123456789ab",
+        "disp\x1b[31m_x\x07",  # both sides strip escape sequences and control characters
+    ],
+)
+def test_the_observer_key_and_the_reader_key_are_equal_for_ordinary_ids(
+    dispatch, tmp_path
+):
+    assert _observer_key(dispatch) == _sweep_key(dispatch, tmp_path)
+
+
+@pytest.mark.parametrize("dispatch", ["disp|x", "disp\\x", "disp<b>x", "disp[x](y)"])
+def test_the_two_sanitizers_differ_for_markdown_characters_and_that_is_recorded(
+    dispatch, tmp_path
+):
+    # Only plain ids decide JOIN_ENABLED. The report's sanitize escapes these characters and the
+    # observer's does not, so such an id does not join (it reads "unknown (no sweep row)").
+    assert _observer_key(dispatch) != _sweep_key(dispatch, tmp_path)
+
+
+def test_join_enabled_matches_the_v8_outcome_of_the_plan_package():
+    # the V-8 file records equal final keys for the plain ids, so the join is on
+    assert JOIN_AT_IMPORT is True
+
+
+# -- helpers ----------------------------------------------------------------------------------
+
+
+def _facts(i: int, **over) -> SweepRowFacts:
+    data = dict(
+        cls="working",
+        rule="R3",
+        evidence=f"worker {i} active",
+        policy="leave-running",
+        safe_to_close_reason="the worker is still running",
+        lifecycle="running",
+        health="ok",
+        result="none",
+        summary=f"working: worker {i} active",
+        recommendation=RECOMMENDATION,
+        worktree_path=f"/wt/issue-{i}",
+        branch=f"login/issue-{i}-words",
+        issue_number=i,
+        issue_url=f"https://github.com/IronbellyOrg/IronClaude/issues/{i}",
+    )
+    data.update(over)
+    return SweepRowFacts(**data)
+
+
+def _read(clock, rows, *, runs=("run-0",), age=30, cut=False, **over) -> SweepRead:
+    data = dict(
+        state="OK",
+        file_name="latest.json",
+        collected_end=clock.wall() - age,
+        scope_runs=runs,
+        rows=rows,
+        sweep_rows=len(rows),
+        cut=cut,
+        folder=FOLDER,
+    )
+    data.update(over)
+    return SweepRead(**data)
+
+
+def _result(clock, dispatches, run_of=None, missing=()):
+    rows = make_rows(len(dispatches), 1)
+    for row, dispatch in zip(rows, dispatches):
+        row["dispatchId"] = dispatch
+        if dispatch in (run_of or {}):
+            row["runId"] = run_of[dispatch]
+        if dispatch in missing:
+            del row["dispatchId"]
+    runner = FakeRunner([], [(0, json.dumps(make_envelope(rows, total=len(rows))))])
+    return Collector(LiveSource(runner, FakeDiscover([])), clock).run_once()
+
+
+def _view(clock, read, dispatches=("w-001", "w-002"), limit=None, show=True, **kw):
+    result = dataclasses.replace(_result(clock, dispatches, **kw), sweep=read)
+    return build_view(result, Session(), clock, limit, show)
+
+
+def _row(view, dispatch):
+    return next(rv for rv in view.all_rows if rv.dispatch_id == dispatch)
+
+
+def _group(view, dispatch):
+    return [text for label, text in _row(view, dispatch).inspector if label == "sweep"]
+
+
+# -- the outcomes -----------------------------------------------------------------------------
+
+
+def test_every_outcome_shows_its_stated_text_with_no_merge_by_guess(fake_clock):
+    dispatches = ("w-001", "w-002", "w-003", "w-004", "w-005")
+    rows = {
+        "w-001": _facts(1),
+        "w-003": _facts(3),  # the row of w-003 has Run run-9, but its key matches
+        # w-005 is a repeated row id in the file: the reader dropped both copies
+    }
+    read = _read(fake_clock, rows, sweep_rows=3)
+    view = _view(
+        fake_clock,
+        read,
+        dispatches,
+        run_of={"w-003": "run-9", "w-004": "run-9"},
+        missing=("w-005",),
+    )
+    assert "join: matched" in _group(view, "w-001")
+    assert "join: " + SWEEP_NO_ROW in _group(view, "w-002")  # in scope, no row
+    assert "join: matched" in _group(view, "w-003")  # a key match wins over the Run
+    assert "join: " + SWEEP_OUTSIDE_SCOPE in _group(
+        view, "w-004"
+    )  # no key, Run not in scope
+    missing = next(rv for rv in view.all_rows if rv.raw.dispatch_id is UNKNOWN)
+    mine = [t for label, t in missing.inspector if label == "sweep"]
+    assert "join: " + SWEEP_NO_ROW in mine  # no dispatch id never joins
+
+
+def _outcome(view, dispatch=None):
+    rv = (
+        next(r for r in view.all_rows if r.raw.dispatch_id is UNKNOWN)
+        if dispatch is None
+        else _row(view, dispatch)
+    )
+    return next(
+        t for label, t in rv.inspector if label == "sweep" and t.startswith("join:")
+    )
+
+
+def test_a_missing_dispatch_id_never_joins_even_with_an_out_of_scope_run(fake_clock):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    view = _view(fake_clock, read, run_of={"w-002": "run-9"}, missing=("w-002",))
+    assert _outcome(view) == "join: " + SWEEP_NO_ROW  # precedence step 1 beats step 3
+
+
+@pytest.mark.parametrize("run", ["", "run-9"])
+def test_no_key_and_an_empty_or_foreign_run_with_a_recorded_scope_is_outside_scope(
+    fake_clock, run
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    view = _view(fake_clock, read, run_of={"w-002": run})
+    assert _outcome(view, "w-002") == "join: " + SWEEP_OUTSIDE_SCOPE
+
+
+def test_a_duplicate_row_id_is_dropped_by_the_reader_and_follows_step_three_or_four(
+    fake_clock, tmp_path
+):
+    def doc(rid):
+        return {
+            "schema_version": 1,
+            "observed_at": "2026-11-08T11:59:31Z",
+            "collected": {"end": "2026-11-08T11:59:30Z"},
+            "scope": {"runs": ["run-0"]},
+            "rows": [
+                {"row_id": f"orca:{rid}", "class": "working"},
+                {"row_id": f"orca:{rid}", "class": "idle"},
+                {"row_id": "orca:w-001", "class": "working"},
+            ],
+        }
+
+    (tmp_path / LATEST_NAME).write_text(json.dumps(doc("w-002")), encoding="utf-8")
+    read = dataclasses.replace(read_sweep(tmp_path), folder=FOLDER)
+    assert "w-002" not in read.rows and "w-001" in read.rows  # both copies dropped
+    in_scope = _view(fake_clock, read)
+    assert _outcome(in_scope, "w-002") == "join: " + SWEEP_NO_ROW
+    foreign = _view(fake_clock, read, run_of={"w-002": "run-9"})
+    assert _outcome(foreign, "w-002") == "join: " + SWEEP_OUTSIDE_SCOPE
+
+
+def test_an_empty_scope_never_asserts_outside_scope(fake_clock):
+    read = _read(fake_clock, {"w-001": _facts(1)}, runs=())
+    view = _view(fake_clock, read)
+    assert "join: " + SWEEP_NO_ROW in _group(view, "w-002")
+
+
+def test_a_matched_row_shows_the_verbatim_facts_in_order(fake_clock):
+    row = _facts(1, evidence="ev | verbatim", policy="frozen")
+    read = _read(fake_clock, {"w-001": row})
+    lines = _group(_view(fake_clock, read, limit=LIMIT), "w-001")
+    assert lines[0] == "sweep file: age 30s"  # the stage 1 line starts the group
+    assert lines[1:] == [
+        "join: matched",
+        "class and rule: working / R3",
+        "evidence: ev | verbatim",
+        "policy: frozen",
+        "safe to close reason: the worker is still running",
+        "summary: working: worker 1 active",
+        "lifecycle: running",
+        "issue: #1 (from branch name) https://github.com/IronbellyOrg/IronClaude/issues/1",
+        "pull request: unknown (no source)",
+        "branch: login/issue-1-words",
+        "worktree path: /wt/issue-1",
+        "dispatch id: w-001",
+        "sweep rows 1, observer rows 2, sweep cut: no",
+    ]
+
+
+def test_the_duplicate_note_and_unknown_values_are_shown_as_unknown(fake_clock):
+    facts = _facts(
+        1,
+        duplicate_note="conflict: duplicate Dispatch rows disagree",
+        lifecycle=None,
+        issue_number=None,
+        issue_url=None,
+        branch=None,
+    )
+    lines = _group(_view(fake_clock, _read(fake_clock, {"w-001": facts})), "w-001")
+    assert "lifecycle: unknown" in lines and "issue: unknown" in lines
+    assert "branch: unknown" in lines
+    assert "note: conflict: duplicate Dispatch rows disagree" in lines
+    assert lines.index("dispatch id: w-001") < lines.index(
+        "note: conflict: duplicate Dispatch rows disagree"
+    )
+
+
+def test_a_transcript_row_counts_in_sweep_rows_and_never_joins(fake_clock):
+    # the reader holds only orca rows in the map; sweep_rows counts every valid row
+    read = _read(fake_clock, {"w-001": _facts(1)}, sweep_rows=2, cut=True)
+    lines = _group(_view(fake_clock, read), "w-002")
+    assert lines[-1] == "sweep rows 2, observer rows 2, sweep cut: yes"
+    assert "join: " + SWEEP_NO_ROW in lines
+    assert not any(t.startswith("class and rule") for t in lines)
+
+
+def test_join_disabled_gives_no_sweep_row_for_every_row_and_the_rest_still_shows(
+    fake_clock, monkeypatch
+):
+    monkeypatch.setattr(view_module, "JOIN_ENABLED", False)
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    view = _view(fake_clock, read, run_of={"w-002": "run-9"})
+    for dispatch in ("w-001", "w-002"):
+        lines = _group(view, dispatch)
+        assert "join: " + SWEEP_NO_ROW in lines  # an out-of-scope Run too
+        assert not any(t.startswith("class and rule") for t in lines)
+        assert lines[0].startswith("sweep file: ")
+        assert f"dispatch id: {dispatch}" in lines
+        assert lines[-1] == "sweep rows 1, observer rows 2, sweep cut: no"
+
+
+def test_a_skewed_read_joins_normally(fake_clock):
+    read = _read(fake_clock, {"w-001": _facts(1)}, age=-3600)
+    lines = _group(_view(fake_clock, read), "w-001")
+    assert lines[0] == "sweep file: clock skew" and "join: matched" in lines
+
+
+# -- no usable read, last good, not configured, off -------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "state, reason", [("UNAVAILABLE", "parse"), ("ABSENT", "no-file")]
+)
+def test_a_read_with_no_usable_rows_wins_over_every_step(fake_clock, state, reason):
+    read = SweepRead(state=state, reason=reason, folder=FOLDER)
+    view = _view(fake_clock, read, missing=("w-002",))
+    for rv in view.all_rows:
+        lines = [t for label, t in rv.inspector if label == "sweep"]
+        assert SWEEP_UNAVAILABLE in lines
+        assert not any(t.startswith("join:") for t in lines)
+        assert lines[-1] == "sweep rows unknown, observer rows 2, sweep cut: unknown"
+
+
+def _failed_after(good, **over):
+    data = dict(state="UNAVAILABLE", reason="parse", folder=FOLDER, last_good=good)
+    data.update(over)
+    return SweepRead(**data)
+
+
+def test_last_good_shows_its_facts_labelled_stale_with_a_limit_inside_the_window(
+    fake_clock,
+):
+    good = _read(fake_clock, {"w-001": _facts(1)}, age=60)
+    view = _view(fake_clock, _failed_after(good), limit=LIMIT)
+    lines = _group(view, "w-001")
+    label = "stale (last good, read 1m ago)"
+    assert all(label in t for t in lines[1:]), lines  # every line after the file line
+    assert f"join: matched ({label})" in lines
+    assert any(t.startswith("class and rule: working / R3") for t in lines)
+    assert lines[-1].startswith("sweep rows 1, observer rows 2, sweep cut: no")
+
+
+@pytest.mark.parametrize(
+    "case",
+    ["no-limit", "past-window", "other-folder", "other-runs"],
+)
+def test_last_good_is_never_shown_outside_its_rules(fake_clock, case):
+    good = _read(fake_clock, {"w-001": _facts(1)}, age=60)
+    limit = LIMIT
+    if case == "no-limit":
+        limit = None
+    elif case == "past-window":
+        good = _read(fake_clock, {"w-001": _facts(1)}, age=4 * LIMIT)
+    elif case == "other-folder":
+        good = dataclasses.replace(good, folder="/elsewhere/.dev/sweeps")
+    elif case == "other-runs":
+        good = dataclasses.replace(good, scope_runs=("run-0", "run-9"))
+    view = _view(fake_clock, _failed_after(good), limit=limit)
+    lines = _group(view, "w-001")
+    assert SWEEP_UNAVAILABLE in lines
+    assert not any(t.startswith("class and rule") for t in lines)
+    assert lines[-1] == "sweep rows unknown, observer rows 2, sweep cut: unknown"
+
+
+def test_not_configured_and_show_sweep_off_leave_the_inspector_as_before(fake_clock):
+    off = _view(fake_clock, _read(fake_clock, {"w-001": _facts(1)}), show=False)
+    assert _group(off, "w-001") == []
+    nowhere = _view(fake_clock, SweepRead(state="NOT_CONFIGURED"))
+    assert _group(nowhere, "w-001") == ["sweep file: not configured"]
+    labels = [label for label, _ in _row(nowhere, "w-001").inspector]
+    assert labels.index("sweep") > labels.index(
+        "approval"
+    )  # after the unavailable facts
+
+
+def test_the_group_sits_before_the_unavailable_facts(fake_clock):
+    view = _view(fake_clock, _read(fake_clock, {"w-001": _facts(1)}))
+    labels = [label for label, _ in _row(view, "w-001").inspector]
+    assert labels.index("sweep") < labels.index("report status")
+    assert (
+        labels.count("sweep") == 14
+    )  # file line, join, 10 fact lines, dispatch id, counts
+
+
+# -- the desk (LINKED SESSION) ----------------------------------------------------------------
+
+
+def _desk(clock, read, width=160, height=40, limit=None, show=True, **kw):
+    rows = r3_rows([("w-001", "first?"), ("w-002", "second?")])
+    worker = (0, json.dumps(make_envelope(make_rows(3, 1), total=3)))
+    runner = FakeRunner([], [routed_runner_responses(worker, ok_message(rows))])
+    result = Collector(
+        LiveSource(runner, FakeDiscover([])),
+        clock,
+        run_id=QRUN,
+        questions=True,
+        link=True,
+    ).run_once()
+    result = dataclasses.replace(result, sweep=read)
+    session = Session(selected_question=(QRUN, f"msg_{kw.get('selected', 0):012x}"))
+    view = build_view(result, session, clock, limit, show)
+    policy = policy_for(
+        width, height=height, **{k: v for k, v in kw.items() if k != "selected"}
+    )
+    return screen_lines(view, policy), view
+
+
+@pytest.mark.parametrize("width", (160, 116, 80))
+def test_the_desk_pane_shows_the_sweep_fields_for_a_matched_row(fake_clock, width):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    lines, view = _desk(fake_clock, read, width=width, height=DESK_MIN_HEIGHT[width][1])
+    flat = "\n".join(lines)
+    assert DESK_EVIDENCE_TITLE in flat
+    assert "sweep file" in flat and "working / R3" in flat and "running" in flat
+    assert "worker 1 active" in flat
+    assert all(cell_len(ln) <= width for ln in lines)
+    fields = dict(view.desk.session_fields)
+    assert fields["sweep class"] == "working / R3"
+    assert "sweep" not in "".join(label for label, _ in view.desk.session_fields[:9])
+
+
+@pytest.mark.parametrize("width", (160, 116, 80))
+def test_the_desk_pane_for_an_unmatched_row_and_a_last_good_read(fake_clock, width):
+    read = _read(fake_clock, {"w-002": _facts(2)})
+    lines, view = _desk(  # w-001 has no sweep row
+        fake_clock, read, width=width, height=DESK_MIN_HEIGHT[width][1]
+    )
+    fields = dict(view.desk.session_fields)
+    assert fields["sweep class"] == SWEEP_NO_ROW
+    assert fields["sweep summary"] == "unknown" == fields["sweep lifecycle"]
+    assert all(cell_len(ln) <= width for ln in lines)
+    good = _read(fake_clock, {"w-001": _facts(1)}, age=60)
+    lines, view = _desk(
+        fake_clock,
+        _failed_after(good),
+        width=width,
+        height=LAST_GOOD_HEIGHT[width],
+        limit=LIMIT,
+    )
+    fields = dict(view.desk.session_fields)
+    assert fields["sweep class"].endswith("(stale (last good, read 1m ago))")
+    assert "sweep file" in "\n".join(lines)
+    assert all(cell_len(ln) <= width for ln in lines)
+
+
+def test_the_desk_is_the_same_as_before_with_the_sweep_off_or_not_configured(
+    fake_clock,
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    _, plain = _desk(fake_clock, read, show=False)
+    _, none = _desk(fake_clock, SweepRead(state="NOT_CONFIGURED"))
+    for view in (plain, none):
+        assert len(view.desk.session_fields) == 9
+        assert not any(
+            label.startswith("sweep") for label, _ in view.desk.session_fields
+        )
+
+
+@pytest.mark.parametrize("width", (160, 116, 80))
+def test_the_rendered_desk_pane_is_identical_to_stage_1_with_the_sweep_off(
+    fake_clock, width
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    height = DESK_MIN_HEIGHT[width][0]
+
+    def pane(read, show):
+        lines, _ = _desk(fake_clock, read, width=width, height=height, show=show)
+        return [
+            ln for ln in lines if "sweep" not in ln
+        ]  # the header cell is the sweep's
+
+    baseline = pane(None, False)  # a result with no sweep read: stage 1
+    assert DESK_EVIDENCE_TITLE in "\n".join(baseline)
+    assert pane(read, False) == baseline  # the whole screen, byte for byte
+
+
+def test_the_desk_never_shows_the_collapsible_items_or_the_open_session_line(
+    fake_clock,
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    lines, view = _desk(fake_clock, read)
+    flat = "\n".join(lines)
+    assert "recommendation" not in flat and "watcher state" not in flat
+    assert "open session" not in flat
+
+
+def _desk_min_height(clock, width, show) -> int:
+    read = _read(clock, {"w-001": _facts(1)})
+    for height in range(10, 80):
+        lines, _ = _desk(clock, read, width=width, height=height, show=show)
+        if DESK_EVIDENCE_TITLE in "\n".join(lines):
+            return height
+    raise AssertionError("the desk never showed")
+
+
+# Measured: the smallest terminal height at which the LINKED SESSION pane still shows, without
+# the sweep fields (stage 1) and with them. Below the new height the desk gives way to its
+# existing notice, as it does at every height below the stage 1 one.
+DESK_MIN_HEIGHT = {160: (25, 25), 116: (31, 31), 80: (34, 38)}
+# The same for a last-good read, whose lines carry the longer "stale (last good, read <age>
+# ago)" label.
+LAST_GOOD_HEIGHT = {160: 25, 116: 32, 80: 41}
+
+
+@pytest.mark.parametrize("width", (160, 116, 80))
+def test_the_desk_with_the_sweep_rows_needs_at_most_the_pinned_extra_height(
+    fake_clock, width
+):
+    before = _desk_min_height(fake_clock, width, show=False)
+    after = _desk_min_height(fake_clock, width, show=True)
+    assert (before, after) == DESK_MIN_HEIGHT[width]

Codegraph context
index_state: unlisted (the codegraph MCP server was disconnected) | checked_at: 2026-12-03T21:55:47Z | worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706 | projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-706
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents of the changed symbols not in the touched set: `_inspector`, `_row_view`, `_desk` and `build_view` are called only inside src/superclaude/cli/observe/view.py; `build_view` is called by commands.py, export tests and render tests (its signature is unchanged); `_desk_rows` is called only by `_desk_evidence_pane` in render.py (in the diff); `export.py` does not read `RowView.inspector` or `DeskView.session_fields` (a search finds no reference), so the group cannot reach the record or snapshot; tests/observe/test_view.py near lines 1232 and 1389 pin `DeskView.session_fields` to nine fields and use the default `show_sweep` False, so they stay unchanged.
The V-8 record asked for by the task is the package file /home/coder/workspaces/worktrees/IronClaude/issue-706/.dev/tasks/to-do/TASK-WF-designSpec-20261203-154733/artifacts/v8-code-check.md (a package artifact, not a retry folder; it is not part of the diff). The task also fixes the precedence of outcomes in its text (steps 0 to 4, `JOIN_ENABLED` skipping steps 2 and 3) and says Task 6 (a later task) adds the two collapsible items and the open-session line before the counts line; this task builds the group without them.
The heights measured for the desk are in the test `test_the_desk_with_the_sweep_rows_needs_at_most_the_pinned_extra_height` (stage 1 height against the new one at 160, 116 and 80 columns).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/observe/test_sweep_join.py b/tests/observe/test_sweep_join.py
index 5bbcf8c3d..ace41bb56 100644
--- a/tests/observe/test_sweep_join.py
+++ b/tests/observe/test_sweep_join.py
@@ -206,6 +206,57 @@ def test_every_outcome_shows_its_stated_text_with_no_merge_by_guess(fake_clock):
     assert "join: " + SWEEP_NO_ROW in mine  # no dispatch id never joins
 
 
+def _outcome(view, dispatch=None):
+    rv = (
+        next(r for r in view.all_rows if r.raw.dispatch_id is UNKNOWN)
+        if dispatch is None
+        else _row(view, dispatch)
+    )
+    return next(
+        t for label, t in rv.inspector if label == "sweep" and t.startswith("join:")
+    )
+
+
+def test_a_missing_dispatch_id_never_joins_even_with_an_out_of_scope_run(fake_clock):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    view = _view(fake_clock, read, run_of={"w-002": "run-9"}, missing=("w-002",))
+    assert _outcome(view) == "join: " + SWEEP_NO_ROW  # precedence step 1 beats step 3
+
+
+@pytest.mark.parametrize("run", ["", "run-9"])
+def test_no_key_and_an_empty_or_foreign_run_with_a_recorded_scope_is_outside_scope(
+    fake_clock, run
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    view = _view(fake_clock, read, run_of={"w-002": run})
+    assert _outcome(view, "w-002") == "join: " + SWEEP_OUTSIDE_SCOPE
+
+
+def test_a_duplicate_row_id_is_dropped_by_the_reader_and_follows_step_three_or_four(
+    fake_clock, tmp_path
+):
+    def doc(rid):
+        return {
+            "schema_version": 1,
+            "observed_at": "2026-11-08T11:59:31Z",
+            "collected": {"end": "2026-11-08T11:59:30Z"},
+            "scope": {"runs": ["run-0"]},
+            "rows": [
+                {"row_id": f"orca:{rid}", "class": "working"},
+                {"row_id": f"orca:{rid}", "class": "idle"},
+                {"row_id": "orca:w-001", "class": "working"},
+            ],
+        }
+
+    (tmp_path / LATEST_NAME).write_text(json.dumps(doc("w-002")), encoding="utf-8")
+    read = dataclasses.replace(read_sweep(tmp_path), folder=FOLDER)
+    assert "w-002" not in read.rows and "w-001" in read.rows  # both copies dropped
+    in_scope = _view(fake_clock, read)
+    assert _outcome(in_scope, "w-002") == "join: " + SWEEP_NO_ROW
+    foreign = _view(fake_clock, read, run_of={"w-002": "run-9"})
+    assert _outcome(foreign, "w-002") == "join: " + SWEEP_OUTSIDE_SCOPE
+
+
 def test_an_empty_scope_never_asserts_outside_scope(fake_clock):
     read = _read(fake_clock, {"w-001": _facts(1)}, runs=())
     view = _view(fake_clock, read)
@@ -385,7 +436,7 @@ def _desk(clock, read, width=160, height=40, limit=None, show=True, **kw):
 @pytest.mark.parametrize("width", (160, 116, 80))
 def test_the_desk_pane_shows_the_sweep_fields_for_a_matched_row(fake_clock, width):
     read = _read(fake_clock, {"w-001": _facts(1)})
-    lines, view = _desk(fake_clock, read, width=width)
+    lines, view = _desk(fake_clock, read, width=width, height=DESK_MIN_HEIGHT[width][1])
     flat = "\n".join(lines)
     assert DESK_EVIDENCE_TITLE in flat
     assert "sweep file" in flat and "working / R3" in flat and "running" in flat
@@ -399,14 +450,20 @@ def test_the_desk_pane_shows_the_sweep_fields_for_a_matched_row(fake_clock, widt
 @pytest.mark.parametrize("width", (160, 116, 80))
 def test_the_desk_pane_for_an_unmatched_row_and_a_last_good_read(fake_clock, width):
     read = _read(fake_clock, {"w-002": _facts(2)})
-    lines, view = _desk(fake_clock, read, width=width)  # w-001 has no sweep row
+    lines, view = _desk(  # w-001 has no sweep row
+        fake_clock, read, width=width, height=DESK_MIN_HEIGHT[width][1]
+    )
     fields = dict(view.desk.session_fields)
     assert fields["sweep class"] == SWEEP_NO_ROW
     assert fields["sweep summary"] == "unknown" == fields["sweep lifecycle"]
     assert all(cell_len(ln) <= width for ln in lines)
     good = _read(fake_clock, {"w-001": _facts(1)}, age=60)
     lines, view = _desk(
-        fake_clock, _failed_after(good), width=width, height=60, limit=LIMIT
+        fake_clock,
+        _failed_after(good),
+        width=width,
+        height=LAST_GOOD_HEIGHT[width],
+        limit=LIMIT,
     )
     fields = dict(view.desk.session_fields)
     assert fields["sweep class"].endswith("(stale (last good, read 1m ago))")
@@ -427,6 +484,24 @@ def test_the_desk_is_the_same_as_before_with_the_sweep_off_or_not_configured(
         )
 
 
+@pytest.mark.parametrize("width", (160, 116, 80))
+def test_the_rendered_desk_pane_is_identical_to_stage_1_with_the_sweep_off(
+    fake_clock, width
+):
+    read = _read(fake_clock, {"w-001": _facts(1)})
+    height = DESK_MIN_HEIGHT[width][0]
+
+    def pane(read, show):
+        lines, _ = _desk(fake_clock, read, width=width, height=height, show=show)
+        return [
+            ln for ln in lines if "sweep" not in ln
+        ]  # the header cell is the sweep's
+
+    baseline = pane(None, False)  # a result with no sweep read: stage 1
+    assert DESK_EVIDENCE_TITLE in "\n".join(baseline)
+    assert pane(read, False) == baseline  # the whole screen, byte for byte
+
+
 def test_the_desk_never_shows_the_collapsible_items_or_the_open_session_line(
     fake_clock,
 ):
@@ -450,6 +525,9 @@ def _desk_min_height(clock, width, show) -> int:
 # the sweep fields (stage 1) and with them. Below the new height the desk gives way to its
 # existing notice, as it does at every height below the stage 1 one.
 DESK_MIN_HEIGHT = {160: (25, 25), 116: (31, 31), 80: (34, 38)}
+# The same for a last-good read, whose lines carry the longer "stale (last good, read <age>
+# ago)" label.
+LAST_GOOD_HEIGHT = {160: 25, 116: 32, 80: 41}
 
 
 @pytest.mark.parametrize("width", (160, 116, 80))

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=tests/observe/test_sweep_join.py:183 anchor="covers an empty id, an unknown id, no sweep row, outside scope, matched and a duplicate row id" chk=amiss:y,false:n,harm:n,constraint:n family=t5-ac1-case-coverage fix=add the missing cases first=start origin=new: join cases not pinned
F1.2 sev=blocking trigger=B1 ac=T5.AC7 at=tests/observe/test_sweep_join.py:417 anchor="shows the pane identical to stage 1 with `show_sweep` off" chk=amiss:y,false:n,harm:n,constraint:n family=t5-ac7-rendered-pane fix=compare rendered desk, pinned heights first=start origin=new: rendered pane not compared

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
