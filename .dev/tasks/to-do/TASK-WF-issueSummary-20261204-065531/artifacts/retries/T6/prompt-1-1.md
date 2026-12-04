b80349452eb9ba9cbf2eac6796b2346fd8d0c3be
Review one task for spec compliance.

Task brief: ## Task 6: Check that `kept_at` falls in the dispatch window

Depends on: Task 5

This task needs a value that neither the source nor the repository gives: the slack between Orca's `dispatch_ended` and a copy's `kept_at`. `keep` runs at admit, after the worker's own report, so `kept_at` is later than `dispatch_ended` by however long the coordinator took to admit. The only times in `tests/sweep/fixtures` are a worker report time within 1 ms of `dispatch.completedAt` (`captured-task-list.json` lines 38 and 40, `captured-worker-show-3.json` line 27); that is not an admit time, and a slack taken from it would refuse every real copy. So the slack is measured only from a recorded coordinator admit time, or stated by the owner. If `./artifacts/kept-at-slack.md` does not exist and hold the duration with its evidence, stop this task as blocked and ask the owner one question: "how long after `dispatch_ended` may a coordinator admit and keep a contract?" Do not derive the value from fixtures.

With that value as the module constant `KEPT_AT_SLACK` (a `timedelta`, with a one-line comment naming the evidence file), add the window check to the kept-copy reader of Task 5, after the receipt checks. Rules: when `obs.dispatch_ended` is absent, skip the check, accept the copy if every other check holds, and set the row's coverage text to `read (kept copy; window check skipped: dispatch_ended absent)` (still no `unscanned` text); when both `obs.dispatch_started` and `obs.dispatch_ended` are present, require `obs.dispatch_started <= kept_at <= obs.dispatch_ended + KEPT_AT_SLACK`; when `obs.dispatch_ended` is present and `obs.dispatch_started` is absent, require `kept_at <= obs.dispatch_ended + KEPT_AT_SLACK` and use the coverage text `read (kept copy; window start unknown)`. A copy outside the window is refused with the reason "kept_at outside the dispatch window". This task also updates the Task 5 and Task 8 tests that build an Orca row with no `dispatch_ended`, so that each either gives the row dispatch times inside the window or expects the Task 6 skip text (B1).

Extend `tests/sweep/test_probes_allowlist.py` with: a copy inside the window is accepted; a copy before `dispatch_started` is refused; a copy after `dispatch_ended + KEPT_AT_SLACK` is refused; a row with no `dispatch_ended` is accepted with the exact skip text; a row with `dispatch_ended` and no `dispatch_started` is accepted when `kept_at <= dispatch_ended + KEPT_AT_SLACK`, refused after it, and never carries the text "dispatch_ended absent".

Acceptance criteria:
T6.AC1: `./artifacts/kept-at-slack.md` names the slack value and its evidence (an admit time or the owner's statement); without it the task stops blocked with the question above.
T6.AC2: The five window cases pass, and each skip or unknown-start case carries its exact coverage text.
T6.AC3: `uv run pytest tests/sweep/test_probes_allowlist.py -q` passes.
Global constraints: - Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).
Start sha: b80349452eb9ba9cbf2eac6796b2346fd8d0c3be
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index b737c8de7..6a5e009bb 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -2034,6 +2034,12 @@ def _outside_reason(candidate: Path, obs: OrcaObservation) -> str:
 
 KEPT_REFUSED = "kept copy refused: "
 KEPT_COVERAGE = "read (kept copy)"
+KEPT_COVERAGE_NO_END = "read (kept copy; window check skipped: dispatch_ended absent)"
+KEPT_COVERAGE_NO_START = "read (kept copy; window start unknown)"
+# How long after Orca's ``dispatch_ended`` a coordinator may still keep a copy. The owner stated
+# 24 hours on 2026-12-04; the evidence is ./artifacts/kept-at-slack.md of the plan package
+# (not derived from fixtures: their times are worker report times, never coordinator admit times).
+KEPT_AT_SLACK = timedelta(hours=24)
 
 
 class _KeptRefused(Exception):
@@ -2088,10 +2094,24 @@ def _kept_receipt(raw: bytes) -> dict[str, object]:
     return data
 
 
+def _window_coverage(obs: OrcaObservation, kept_at: datetime) -> str:
+    """The coverage text of an accepted copy, or ``_KeptRefused`` when ``kept_at`` is outside the window.
+
+    Only an absent ``dispatch_ended`` skips the check. With the end known and the start missing,
+    the upper bound is still enforced.
+    """
+    ended, started = obs.dispatch_ended, obs.dispatch_started
+    if ended is None:
+        return KEPT_COVERAGE_NO_END
+    if kept_at > ended + KEPT_AT_SLACK or (started is not None and kept_at < started):
+        raise _KeptRefused("kept_at outside the dispatch window")
+    return KEPT_COVERAGE if started is not None else KEPT_COVERAGE_NO_START
+
+
 def _read_kept(
     obs: OrcaObservation, root: Path, budget: Budget | None = None
-) -> ContractRecord:
-    """The kept copy of one dispatch as a ``ContractRecord``, or ``_KeptRefused``.
+) -> tuple[ContractRecord, str]:
+    """The kept copy of one dispatch as a ``ContractRecord`` plus its coverage text, or ``_KeptRefused``.
 
     Read-only. The dispatch id and the Run id come from Orca (``obs``); nothing inside the
     copy is an id. Every check below must hold, so a wrong, forged or stale copy never counts.
@@ -2117,10 +2137,13 @@ def _read_kept(
         raise _KeptRefused("copy has no usable worker_status")
     if status != receipt["admitted_status"]:
         raise _KeptRefused("status differs from admitted status")
+    kept_at = parse_time(receipt["kept_at"])  # a time: _kept_receipt checked it
+    assert kept_at is not None
+    coverage = _window_coverage(obs, kept_at)
     record = _contract_from_text(
         copy_path, text, _kept_time(int(str(receipt["source_mtime_ns"])))
     )
-    return replace(record, kept_dispatch=obs.dispatch)
+    return replace(record, kept_dispatch=obs.dispatch), coverage
 
 
 def _read_contracts(
@@ -2201,7 +2224,7 @@ def _kept_outcome(
     if not os.path.lexists(root / RUN_CONTRACTS_DIR / obs.dispatch):
         return None  # nothing was kept: the worktree-gone row stands, as it always did
     try:
-        record = _read_kept(obs, root, budget)
+        record, coverage = _read_kept(obs, root, budget)
     except _KeptRefused as refused:
         return None, SourceCoverage(
             name, "unscanned", None, KEPT_REFUSED + refused.reason
@@ -2211,7 +2234,7 @@ def _kept_outcome(
             name, "unscanned", None, KEPT_REFUSED + "not readable"
         )
     assert record.mtime is not None
-    return record, SourceCoverage(name, KEPT_COVERAGE, _age(now, record.mtime), None)
+    return record, SourceCoverage(name, coverage, _age(now, record.mtime), None)
 
 
 def _read_transcripts(
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 83a91d4f3..ff303243d 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -3562,10 +3562,22 @@ def _write_kept(
     return folder
 
 
+# Task 6: a dispatch window that holds the receipt's ``kept_at`` of ``_write_kept``
+# (2026-10-31T00:00:00Z), so an accepted copy carries the plain ``read (kept copy)`` text.
+WINDOW = {
+    "dispatch_started": datetime(2026, 10, 30, tzinfo=timezone.utc),
+    "dispatch_ended": datetime(2026, 10, 30, 23, tzinfo=timezone.utc),
+}
+
+
 def _read_kept_rows(sweep_root, text, worktree, rows=None):
     obs = rows or [
         probes.OrcaObservation(
-            run=RUN1, dispatch=did(1), worktree_path=str(worktree), task_spec_text=text
+            run=RUN1,
+            dispatch=did(1),
+            worktree_path=str(worktree),
+            task_spec_text=text,
+            **WINDOW,
         )
     ]
     sources: list = []
@@ -3831,7 +3843,11 @@ def test_two_runs_sharing_one_worktree_path_look_up_only_their_own_dispatch(
     run2 = "run_000000000002"
     rows = [
         probes.OrcaObservation(
-            run=RUN1, dispatch=did(1), worktree_path=str(gone), task_spec_text=text
+            run=RUN1,
+            dispatch=did(1),
+            worktree_path=str(gone),
+            task_spec_text=text,
+            **WINDOW,
         ),
         probes.OrcaObservation(
             run=run2, dispatch=did(2), worktree_path=str(gone), task_spec_text=text
@@ -3895,7 +3911,139 @@ def test_keep_then_read_round_trip_with_the_real_writer(sweep_root, tmp_path):
     assert result.exit_code == 0, result.output
     shutil.rmtree(gone)  # the worktree is removed
 
-    records, sources = _read_kept_rows(sweep_root, text, gone)
+    # The writer stamps the real clock, so this row carries no dispatch times: the window check is
+    # skipped and the row says so (Task 6). A fixed window could never hold a real-clock kept_at.
+    rows = [
+        probes.OrcaObservation(
+            run=RUN1, dispatch=did(1), worktree_path=str(gone), task_spec_text=text
+        )
+    ]
+    records, sources = _read_kept_rows(sweep_root, text, gone, rows)
 
     assert [r.kept_dispatch for r in records] == [did(1)]
-    assert [(s.coverage, s.unscanned) for s in sources] == [("read (kept copy)", None)]
+    assert [(s.coverage, s.unscanned) for s in sources] == [
+        ("read (kept copy; window check skipped: dispatch_ended absent)", None)
+    ]
+
+
+# --- Issue 954, Task 6: ``kept_at`` must fall in the dispatch window -----------------------------------
+
+KEPT_AT = datetime(
+    2026, 10, 31, tzinfo=timezone.utc
+)  # the receipt's kept_at in _write_kept
+
+
+def _window_read(sweep_root, tmp_path, **times):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    shutil.rmtree(sweep_root.root / ".dev" / "run-contracts", ignore_errors=True)
+    _write_kept(sweep_root, original)
+    rows = [
+        probes.OrcaObservation(
+            run=RUN1,
+            dispatch=did(1),
+            worktree_path=str(gone),
+            task_spec_text=text,
+            **times,
+        )
+    ]
+    return _read_kept_rows(sweep_root, text, gone, rows)
+
+
+def _shown(sources):
+    return [(s.coverage, s.unscanned) for s in sources]
+
+
+def test_the_slack_is_the_owner_stated_24_hours():
+    assert probes.KEPT_AT_SLACK == timedelta(hours=24)
+
+
+def test_a_copy_inside_the_window_is_accepted_with_the_plain_label(
+    sweep_root, tmp_path
+):
+    records, sources = _window_read(sweep_root, tmp_path, **WINDOW)
+
+    assert len(records) == 1
+    assert _shown(sources) == [("read (kept copy)", None)]
+
+
+def test_a_copy_before_dispatch_started_is_refused(sweep_root, tmp_path):
+    records, sources = _window_read(
+        sweep_root,
+        tmp_path,
+        dispatch_started=KEPT_AT + timedelta(seconds=1),
+        dispatch_ended=KEPT_AT + timedelta(hours=1),
+    )
+
+    assert records == ()
+    assert _shown(sources) == [
+        ("unscanned", "kept copy refused: kept_at outside the dispatch window")
+    ]
+
+
+def test_a_copy_after_dispatch_ended_plus_the_slack_is_refused_and_the_edge_is_inclusive(
+    sweep_root, tmp_path
+):
+    ended = KEPT_AT - probes.KEPT_AT_SLACK  # kept_at is exactly ended + slack
+    started = ended - timedelta(hours=1)
+    records, sources = _window_read(
+        sweep_root, tmp_path, dispatch_started=started, dispatch_ended=ended
+    )
+    assert len(records) == 1
+    assert _shown(sources) == [("read (kept copy)", None)]
+
+    one_second_later = ended - timedelta(seconds=1)
+    records, sources = _window_read(
+        sweep_root,
+        tmp_path / "again",
+        dispatch_started=started,
+        dispatch_ended=one_second_later,
+    )
+    assert records == ()
+    assert _shown(sources) == [
+        ("unscanned", "kept copy refused: kept_at outside the dispatch window")
+    ]
+
+
+def test_a_row_with_no_dispatch_ended_is_accepted_with_the_exact_skip_text(
+    sweep_root, tmp_path
+):
+    records, sources = _window_read(sweep_root, tmp_path)
+
+    assert len(records) == 1
+    assert _shown(sources) == [
+        ("read (kept copy; window check skipped: dispatch_ended absent)", None)
+    ]
+
+
+def test_only_an_absent_end_skips_the_check_a_present_start_alone_does_not_refuse(
+    sweep_root, tmp_path
+):
+    # The start is after kept_at, but with no end the whole check is skipped (the issue's rule).
+    records, sources = _window_read(
+        sweep_root, tmp_path, dispatch_started=KEPT_AT + timedelta(days=5)
+    )
+
+    assert len(records) == 1
+    assert _shown(sources) == [
+        ("read (kept copy; window check skipped: dispatch_ended absent)", None)
+    ]
+
+
+def test_a_row_with_an_end_and_no_start_checks_the_upper_bound_and_says_start_unknown(
+    sweep_root, tmp_path
+):
+    inside = KEPT_AT - timedelta(hours=1)  # kept_at is before ended + slack
+    records, sources = _window_read(sweep_root, tmp_path, dispatch_ended=inside)
+    assert len(records) == 1
+    assert _shown(sources) == [("read (kept copy; window start unknown)", None)]
+    assert "dispatch_ended absent" not in sources[0].coverage
+
+    too_early = KEPT_AT - probes.KEPT_AT_SLACK - timedelta(seconds=1)
+    records, sources = _window_read(
+        sweep_root, tmp_path / "again", dispatch_ended=too_early
+    )
+    assert records == ()
+    assert _shown(sources) == [
+        ("unscanned", "kept copy refused: kept_at outside the dispatch window")
+    ]
+    assert "dispatch_ended absent" not in str(sources)

--- .dev/tasks/to-do/TASK-WF-issueSummary-20261204-065531/artifacts/kept-at-slack.md: diff against the start snapshot (untracked file) ---


Codegraph context
index_state: fresh
checked_at: 2026-12-04T07:32:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: _read_kept now returns a (record, coverage text) pair; its only caller is _kept_outcome in the same file. OrcaObservation.dispatch_started and dispatch_ended exist (src/superclaude/cli/sweep/models.py) and are filled by parse_worker_show. The coverage text reaches classify.py and report.py only as SourceCoverage.coverage; rendering it in the report is Task 8, classification is Task 7. The full tests/sweep and tests/cli/test_contract_keep.py run passes (artifact t6-tests.log). The owner's 24-hour value was stated in chat to the coordinator on 2026-12-04 and recorded in ./artifacts/kept-at-slack.md.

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
