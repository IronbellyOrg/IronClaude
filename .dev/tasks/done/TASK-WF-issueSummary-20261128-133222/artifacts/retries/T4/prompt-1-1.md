402be14b5bd92ffae7ae25838e908584ab51cad3
Review one task for spec compliance.

Task brief: ## Task 4: Apply the ruled tail-evidence policy in classification

Depends on: Task 2

Per `./artifacts/decision-tail-evidence.md`, change `_join_path_b` and `classify_all` in `src/superclaude/cli/sweep/classify.py` and the finished-rule branch that `_force_unknown` currently overrides. If the ruling keeps the override, make no source change and instead add tests pinning that decision. If the ruling downgrades it, a row matched by the finished rule on independent evidence keeps its class and gains an informational note; rows with conflicting, unreadable or ambiguous evidence, an ambiguous join (`NOTE_SEVERAL_ROWS`), or no independent proof stay unknown. Revise `test_path_b_incomplete_tail_has_no_session_start` and the multiple-dispatch tail tests in `tests/sweep/test_classify.py` deliberately rather than adding contradicting tests. Check how `src/superclaude/cli/sweep/report.py` prints the new note.

Acceptance criteria:
- Test with two workers sharing one transcript pane: the independently proven finished worker follows the ruling, and the unproven worker stays unknown.
- Test with contradictory evidence (settled Orca status but an open contract, or the reverse) stays unknown under either ruling.
- `report.py` output and the JSON classification agree for the changed rows (`tests/sweep/test_report.py` passes).
- `uv run pytest tests/sweep/test_classify.py tests/sweep/test_report.py` passes.

AC ids (source order):
T4.AC1: Test with two workers sharing one transcript pane: the independently proven finished worker follows the ruling, and the unproven worker stays unknown.
T4.AC2: Test with contradictory evidence (settled Orca status but an open contract, or the reverse) stays unknown under either ruling.
T4.AC3: `report.py` output and the JSON classification agree for the changed rows (`tests/sweep/test_report.py` passes).
T4.AC4: `uv run pytest tests/sweep/test_classify.py tests/sweep/test_report.py` passes.
Global constraints: - Keep all changes inside `src/superclaude/cli/sweep/` and `tests/sweep/`. Sweep collection stays read-only; permitted-root checks, the outside-root rejection in `_read_contracts` and the ambiguous-contract protections stay as they are.
- Two decisions belonged to the owner; both were ruled on 2026-11-28 in chat and are recorded by Tasks 2 and 3: (A) incomplete transcript-tail evidence may not override a worker proven finished by independent evidence (the answer was Yes to allowing the finished worker to keep its class), and (B) option A of the paging question: add one narrowly validated read-only worker-list cursor form to `ALLOWED_ORCA`, which waives the source's "keep exactly ten templates" line for that one call only.
- Preserve explicit-Run and bound-Run precedence, the saved Run-ledger fallback, the report source header and the separate ledger writer in `src/superclaude/cli/sweep/ledger.py`. Do not replace the collector with the ledger runner.
- Dated figures in the source (99 of 100 unknown, 35 bad paths, 61 overridden matches, 4.6x speed-up) are historical evidence, not a current baseline.
Start sha: 402be14b5bd92ffae7ae25838e908584ab51cad3
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/classify.py b/src/superclaude/cli/sweep/classify.py
index 9163b60ba..47df1a9f3 100644
--- a/src/superclaude/cli/sweep/classify.py
+++ b/src/superclaude/cli/sweep/classify.py
@@ -957,7 +957,13 @@ def classify_all(inp: SweepInput, ctx: SweepContext) -> SweepResult:
             cls = replace(cls, notes=_unique(cls.notes + info))
         if cls.rule in ("idle", "person_active"):
             cls = replace(cls, evidence=f"{cls.evidence}; last_activity from {source}")
-        if forced:
+        if forced == (NOTE_TAIL_ONLY,) and cls.rule == "finished":
+            # Owner ruling 2026-11-28 (issue 766): an incomplete transcript tail alone does
+            # not undo a finished outcome the Orca row and the contract prove on their own.
+            # Any other forced note (several rows, moved pane, unobservable window, source
+            # flags, a conflict) still ends in could not determine.
+            cls = replace(cls, notes=_unique(cls.notes + forced))
+        elif forced:
             cls = _force_unknown(cls, forced)
         wt = None
         if row.orca is not None and row.orca.worktree_path is not None:
diff --git a/tests/sweep/test_classify.py b/tests/sweep/test_classify.py
index cf8ab5a70..471421584 100644
--- a/tests/sweep/test_classify.py
+++ b/tests/sweep/test_classify.py
@@ -1412,6 +1412,97 @@ def test_path_b_incomplete_tail_has_no_session_start(path_b):
     assert N_TAIL in c.classification.notes
 
 
+def _proven_row(dispatch, start, end, report="d1", **kw):
+    """A pane row whose Orca outcome and parsed contract both say it finished."""
+    return pane_row(
+        dispatch,
+        start,
+        end,
+        "completed",
+        outcome="succeeded",
+        task_spec_text=f"--report-dir /sweep-root/.dev/reports/{report}",
+        **kw,
+    )
+
+
+def _report(report="d1", status="succeeded"):
+    return contract(
+        status, path=f"/sweep-root/.dev/reports/{report}/return-contract.yaml"
+    )
+
+
+def _tail_result(rows, contracts, **tail_kw):
+    inp = sweep_input(
+        at(12),
+        orca_rows=rows,
+        transcripts=(tail("S", **S_TAIL, first=at(10, 40), **tail_kw),),
+        tab_map=(entry("S"),),
+        contracts=contracts,
+    )
+    return run(inp, make_ctx(at(12)))
+
+
+def test_incomplete_tail_keeps_a_row_proven_finished_by_orca_and_contract(path_b):
+    # Issue 766, owner ruling 2026-11-28: the tail alone no longer overrides a finished row.
+    result = _tail_result(
+        [_proven_row("D1", at(10, 30), at(11))], [_report()], complete=False
+    )
+    c = by_id(result)["orca:D1"]
+    assert c.classification.class_name == "finished"
+    assert c.classification.rule == "finished"
+    assert N_TAIL in c.classification.notes  # kept as an informational note
+    assert "Orca outcome succeeded" in c.classification.evidence
+    assert c.row.person_started is None  # the transcript was still not joined
+
+
+def test_two_rows_sharing_one_incomplete_tail_split_by_independent_proof(path_b):
+    proven = _proven_row("D1", at(9), at(10))
+    unproven = pane_row("D2", at(10, 30), None, "dispatched")
+    for order in ((proven, unproven), (unproven, proven)):
+        result = _tail_result(list(order), [_report()], complete=False)
+        one = by_id(result)["orca:D1"]
+        assert one.classification.class_name == "finished"
+        assert N_TAIL in one.classification.notes
+        assert_unknown(by_id(result)["orca:D2"], N_TAIL)
+        assert by_id(result)["transcript:S"].row.person_started is None
+
+
+@pytest.mark.parametrize(
+    "row_kw, status",
+    [
+        pytest.param(dict(outcome="succeeded"), None, id="orca-settled-contract-open"),
+        pytest.param(
+            dict(outcome="succeeded"), "in_progress", id="contract-not-settled"
+        ),
+        pytest.param(dict(outcome=None), "succeeded", id="contract-settled-orca-open"),
+    ],
+)
+def test_incomplete_tail_keeps_contradictory_evidence_unknown(path_b, row_kw, status):
+    row_ = pane_row(
+        "D1",
+        at(10, 30),
+        at(11),
+        "completed",
+        task_spec_text="--report-dir /sweep-root/.dev/reports/d1",
+        **row_kw,
+    )
+    result = _tail_result([row_], [_report(status=status)], complete=False)
+    assert_unknown(by_id(result)["orca:D1"], N_TAIL)
+
+
+def test_the_tail_ruling_does_not_cover_other_unknown_causes(path_b):
+    # A finished row still ends unknown when the window is not observable, even with an
+    # incomplete tail: the owner ruled only on tail completeness.
+    blind = _proven_row("D1", None, None)
+    result = _tail_result([blind], [_report()], complete=False)
+    assert_unknown(by_id(result)["orca:D1"], N_WINDOW)
+    # A complete tail that starts after the window (pane moved) is a different cause.
+    moved = _proven_row("D1", at(9), at(10))
+    result = _tail_result([moved], [_report()])
+    assert_unknown(by_id(result)["orca:D1"], N_MOVED)
+    assert by_id(result)["orca:D1"].classification.rule != "finished"
+
+
 # ===========================================================================================
 # R3-B2 several-rows fixtures (path B, 12:00 now and collected_start, window 6 h)
 # ===========================================================================================
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index d89aabd55..06ba69960 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -1018,6 +1018,67 @@ def test_source_loss_gives_could_not_determine_with_the_unscanned_reason(ctx):
     assert "not frozen" not in text.lower()
 
 
+def test_finished_row_with_an_incomplete_tail_reads_the_same_in_report_and_json(
+    ctx, monkeypatch
+):
+    # Issue 766: a row proven finished keeps its class under an incomplete transcript tail,
+    # and the Markdown report and the JSON say so alike (the note stays visible).
+    from superclaude.cli.sweep import classify as classify_module
+    from superclaude.cli.sweep.models import TabMapEntry
+
+    monkeypatch.setattr(classify_module, "JOIN_PATH", "B")
+    now = ctx.now
+    start = now - timedelta(hours=2)
+    row = obs(
+        "D1",
+        outcome="succeeded",
+        status="completed",
+        worktree_path="/wt/a",
+        session_join="pane-1",
+        dispatch_started=start,
+        dispatch_ended=now - timedelta(hours=1),
+        dispatch_status="completed",
+    )
+    seen = TranscriptTail(
+        path=Path("/home/u/.claude/projects/key/S.jsonl"),
+        session_id="S",
+        readable=True,
+        last_record_ts=now - timedelta(minutes=30),
+        first_record_ts=now - timedelta(hours=1, minutes=30),
+        tail_complete=False,
+        mtime=now - timedelta(minutes=30),
+        project_key="key",
+    )
+    inp = replace(
+        sweep_input(
+            now,
+            orca_rows=(row,),
+            contracts=(
+                ContractRecord(
+                    path=Path("/wt/a/return-contract.yaml"), worker_status="succeeded"
+                ),
+            ),
+        ),
+        transcripts=(seen,),
+        tab_map=(TabMapEntry("pane-1", "S", "/wt/a", "term-1"),),
+    )
+    result = classify_all(inp, ctx)
+    cls = {c.row.row_id: c.classification for c in result.rows}["orca:D1"]
+    assert (cls.class_name, cls.rule) == (FINISHED, "finished")
+    note = "session start not observable: transcript tail only"
+    assert note in cls.notes
+
+    text = report.render(result, ctx)
+    session = {r["ID"]: r for r in sessions_table(text)}["orca:D1"]
+    assert session["Class"] == FINISHED
+    assert note in session["Notes"]
+    assert "orca:D1" not in block(text, "## Could not determine")
+    payload = report.to_json(result, ctx, "/r.md")
+    json_row = next(r for r in payload["rows"] if r["row_id"] == "orca:D1")
+    assert json_row["class"] == FINISHED
+    assert note in json_row["notes"]
+
+
 @pytest.mark.parametrize(
     ("observed", "line"),
     [


Codegraph context
index_state: fresh
checked_at: 2026-11-29T04:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-766
Standing line: call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: `classify_all` (src/superclaude/cli/sweep/classify.py) has 18 callers (production: `run` in src/superclaude/cli/sweep/commands.py; the rest are tests in tests/sweep/ including test_probes_allowlist.py). The changed branch is inside `classify_all`; `_force_unknown`, `_join_path_b` and the report/JSON writers (src/superclaude/cli/sweep/report.py, which print class and notes from the classification) are unchanged. Owner ruling file for this task: .dev/tasks/to-do/TASK-WF-issueSummary-20261128-133222/artifacts/decision-tail-evidence.md (Yes: independently proven finished rows keep their class under an incomplete tail; other causes stay unknown).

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
