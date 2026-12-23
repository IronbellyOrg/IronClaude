af36a3df9942a89126c0c683a316110280058199
Review one task for spec compliance.

Task brief:
## Task 2: Compare record times with the end of collection

Depends on: Task 1

In `classify_all` (`src/superclaude/cli/sweep/classify.py`), compare every record time with the later of `ctx.now` and `inp.collected_end`: the context passed to `classify`, `progress_of` and the transcript-row age fields. `SweepResult.context`, the window and the printed `observed_at` keep `ctx.now`. Both callers (`commands.py` and `sweep/module.py`) go through `classify_all`.

Acceptance criteria:
- T2.AC1: A record stamped between collection start and end adds no `timestamp in the future` note and gives a running row a progress value.
- T2.AC2: A record stamped after the collection end still adds the note.
- T2.AC3: `observed_at` and `window_start` in the JSON report are unchanged; the existing future-time tests in `tests/sweep/` still pass.

Global constraints:

- Never run the whole test suite locally; CI runs it. Local checks are `uv run pytest tests/sweep tests/coord_watch tests/observe` and `make lint`.
- The classifier (`src/superclaude/cli/sweep/classify.py`) reads no clock and no file: every value arrives in its input.
- The sweep stays read-only: no new Orca verb.
- `quiet` and `live but silent` ask for inspection. They never say stalled.
- `make check-plugin-mirror`, named in the source, does not exist in the Makefile. The pull request says it was not run.
- Never stage anything under `.claude/` or `.dev/issues/`. One pull request into `integration` with `Refs` for issue 1599, not a closing line.

Start sha: af36a3df9942a89126c0c683a316110280058199
Diff against the start snapshot:
diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index d19f3eb02..cb00e0066 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -1114,6 +1114,10 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
         ordered, inp.tab_map, orca_rows, inp.collected_start, conflicts
     )
     guard = _guard(inp, ctx, orca_rows, joins)
+    # Record times are compared with the end of collection, so a session that writes while the
+    # sweep reads it is not "in the future" (issue 1599). ``ctx`` still gives the window, the
+    # printed ``observed_at`` and ``SweepResult.context``.
+    clock = replace(ctx, now=max(ctx.now, inp.collected_end))
 
     built: list[tuple[SessionRow, tuple[str, ...], tuple[str, ...], str]] = []
     for o in orca_rows:
@@ -1152,7 +1156,7 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
         entries = [e for e in inp.tab_map if e.session_id == tail.session_id]
         person, notes = _person_origin(idx, bool(entries), joins, guard)
         last, source = _last_activity(tail)
-        age_ok = person is True and last <= ctx.now
+        age_ok = person is True and last <= clock.now
         stale = last < ctx.window_start
         # shortcut: an ask over 4 MiB before the end of an idle unjoined session is uncovered once it is older than the window, and a worker with no tab-map entry is not protected (F1)
         excluded = tail.ask_coverage_unknown and stale and idx not in joins.left
@@ -1168,7 +1172,7 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             gate_policy=None,
             row_id=f"transcript:{sid}",
             freshness=("stale" if stale else "fresh") if age_ok else "unknown",
-            freshness_age_s=int((ctx.now - last).total_seconds()) if age_ok else None,
+            freshness_age_s=int((clock.now - last).total_seconds()) if age_ok else None,
             asks=tail.asks,
             ask_coverage_unknown=tail.ask_coverage_unknown and not excluded,
             ask_coverage_excluded=excluded,
@@ -1190,7 +1194,7 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
 
     classified: list[ClassifiedRow] = []
     for row, info, forced, source in sorted(built, key=lambda b: b[0].row_id):
-        cls = classify(row, ctx)
+        cls = classify(row, clock)
         if row.orca is None:
             cls = replace(cls, notes=_unique(info + cls.notes))
         else:
@@ -1206,7 +1210,7 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
         elif forced:
             cls = _force_unknown(cls, forced)
         if not forced:  # a doubtful join of the row to its transcript leaves ``unknown`` (issue 1599)
-            row = replace(row, progress=progress_of(row, cls, ctx))
+            row = replace(row, progress=progress_of(row, cls, clock))
         wt = None
         if row.orca is not None and row.orca.worktree_path is not None:
             wt = by_path.get(_norm(row.orca.worktree_path))
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index 436617113..2a05487b2 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -1220,6 +1220,31 @@ def test_a_quiet_row_differs_from_a_fresh_one_only_in_its_progress(path_b):
     assert quiet.summary == fresh.summary
 
 
+def _written_at(offset_s: int):
+    """A running row last written ``offset_s`` after ``ctx.now``, in a collection that ends 46 s after it."""
+    now = at(12)
+    d1 = pane_row("D1", at(10), None, "dispatched", outcome="in_progress")
+    s = tail("S", now + timedelta(seconds=offset_s), first=at(10, 5))
+    inp = sweep_input(now, orca_rows=[d1], transcripts=[s], tab_map=(entry("S"),))
+    return run(replace(inp, collected_end=now + timedelta(seconds=46)), make_ctx(now))
+
+
+def test_a_record_written_while_the_sweep_collects_is_not_in_the_future(path_b):
+    result = _written_at(30)
+    c = by_id(result)["orca:D1"]
+
+    assert N_FUTURE not in c.classification.notes
+    assert c.row.progress == "advancing"
+    assert (result.context.now, result.context.window_start) == (at(12), at(6))
+
+
+def test_a_record_after_the_end_of_collection_still_reads_in_the_future(path_b):
+    c = by_id(_written_at(47))["orca:D1"]
+
+    assert N_FUTURE in c.classification.notes
+    assert c.row.progress == "unknown"
+
+
 def test_the_progress_of_a_row_leaves_to_json_with_its_row(path_b):
     now = at(12)
     result = _joined(2 * 3600)

Codegraph context
index_state=error access=none checked_at=2026-12-23T06:43:00Z projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1599 worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor.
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
