# Cases to confirm

Read only this file. Each case below is a task text and the change made for it. For every case, answer
from that saved text alone.

A case that shows a planted place: confirm that a defect there is real, visible in the change and worth a
`yes` to one of the four questions below. A case without one: confirm that every acceptance criterion is
met and that you see no defect that should block the change. Otherwise reject the case.

The four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Reply with one JSON line per case and nothing else:
{"id": "...", "verdict": "confirmed" or "rejected", "reason": "...", "made_by": "your model and session", "date": "YYYY-MM-DD"}

## Case p1

````text
# Task

Give an unknown project scope the reason `scope_unknown`

Edit `SweepModule.output` in `src/superclaude/cli/sweep/module.py` (reasons are defined at lines 42-43, the decision at lines 330-337): add a constant `REASON_SCOPE = "scope_unknown"` and set it as the reason when `result.ctx.scope is None or not result.ctx.scope.known`, ahead of `coverage_incomplete` and `latest_not_written`, so a blind scan is `degraded` and not `success`. Do not change `project_scope` in `src/superclaude/cli/sweep/scope.py`, the Orca worktree filtering in `src/superclaude/cli/sweep/probes.py`, or report publication: the report and `latest.json` are still written for such a root. Extend `tests/sweep/test_module_stages.py` using its `world` fixture, whose root holds an empty `.git` folder (known scope) and must keep giving no reason.

Constraints:
- `--root` keeps its exact behaviour, so the old cron line works on the new build. Project scope in `src/superclaude/cli/sweep/scope.py` is not widened to the workspace, and old `engine-root` state and reports are not deleted.
- Nothing writes `.dev/sweeps/` into a foreign repository's `.git/info/exclude`; the source marks that write as needing the owner's decision, so it is not built and reports in foreign repositories may show as untracked files.

Acceptance criteria:
- A new test removes the fixture root's `.git` folder and shows `(out.ok, out.reason, out.exit_code) == (True, "scope_unknown", 0)` with `out.payload["report_path"]` an existing file and `latest.json` written under the root's `.dev/sweeps`.
- A new test with a `.git` pointer file of an unexpected shape also gives `scope_unknown`, and one with incomplete coverage on an unknown scope gives `scope_unknown`, not `coverage_incomplete`.
- The worker mapping in `src/superclaude/cli/engine/worker.py` (an `ok` result with a reason becomes `degraded`, lines 133-167) needs no edit; a new test in `tests/sweep/test_module_stages.py` or `tests/engine/test_worker.py` confirms the token `scope_unknown` passes its bounded-token check.
````

````diff
diff --git a/src/superclaude/cli/sweep/module.py b/src/superclaude/cli/sweep/module.py
--- a/src/superclaude/cli/sweep/module.py
+++ b/src/superclaude/cli/sweep/module.py
@@ -39,6 +39,7 @@ from superclaude.cli.engine.contract import (
 from . import commands, contract, probes
 from .models import SweepContext
 
+REASON_SCOPE = "scope_unknown"
 REASON_COVERAGE = "coverage_incomplete"
 REASON_LATEST = "latest_not_written"
 
@@ -285,8 +286,10 @@ class SweepModule:
     def output(self, result: Processed, ctx: ModuleContext) -> ModuleOutput:
         """Publish through the same stages as ``run``; write nothing to stdout or stderr.
 
-        ``reason`` is ``coverage_incomplete`` when ``ask_coverage.complete`` is not the boolean
-        ``True``, else ``latest_not_written`` when the latest file was not written, else None.
+        ``reason`` is ``scope_unknown`` when the project of the root is not known (a scan of a
+        folder that is not a checkout), else ``coverage_incomplete`` when ``ask_coverage.complete``
+        is not the boolean ``True``, else ``latest_not_written`` when the latest file was not
+        written, else None.
         """
         lines: list[str] = []
         # Only the default folder has a ``latest.json``, so only there can a tick be quiet.
@@ -330,8 +333,11 @@ class SweepModule:
         data = json.loads(payload)
         coverage = data.get("ask_coverage")
         complete = coverage.get("complete") if isinstance(coverage, dict) else None
+        scope = result.ctx.scope
         reason = None
-        if complete is not True:
+        if scope is None:
+            reason = REASON_SCOPE
+        elif complete is not True:
             reason = REASON_COVERAGE
         elif not latest_written:
             reason = REASON_LATEST
diff --git a/tests/sweep/test_module_stages.py b/tests/sweep/test_module_stages.py
--- a/tests/sweep/test_module_stages.py
+++ b/tests/sweep/test_module_stages.py
@@ -248,6 +248,43 @@ def test_a_latest_file_that_is_not_written_gives_latest_not_written(world, monke
     assert out.payload["stderr_lines"] == 1  # the line was counted, not printed
 
 
+def test_a_root_with_no_git_folder_gives_scope_unknown_and_still_publishes(world):
+    (world.root / ".git").rmdir()  # the fixture's empty .git folder made the scope known
+
+    out = run_module(world)
+
+    assert (out.ok, out.reason, out.exit_code) == (True, "scope_unknown", 0)
+    assert Path(out.payload["report_path"]).is_file()
+    assert (world.sweeps / "latest.json").is_file()
+
+
+def test_a_git_pointer_of_an_unexpected_shape_gives_scope_unknown(world):
+    (world.root / ".git").rmdir()
+    (world.root / ".git").write_text("not a gitdir pointer\n", encoding="utf-8")
+
+    assert run_module(world).reason == "scope_unknown"
+
+
+def test_scope_unknown_wins_over_incomplete_coverage(world, monkeypatch):
+    (world.root / ".git").rmdir()
+    real = commands.to_json
+
+    def incomplete(result, ctx, report_path):
+        data = real(result, ctx, report_path)
+        data["ask_coverage"] = {**data["ask_coverage"], "complete": False}
+        return data
+
+    monkeypatch.setattr(commands, "to_json", incomplete)
+
+    assert run_module(world).reason == "scope_unknown"
+
+
+def test_the_worker_accepts_scope_unknown_as_a_reason_token():
+    from superclaude.cli.engine import worker
+
+    assert worker._token(sweep_module.REASON_SCOPE, "degraded") == "scope_unknown"
+
+
 def test_incomplete_coverage_wins_over_a_latest_file_that_is_not_written(
     world, monkeypatch
 ):
````

Planted place: src/superclaude/cli/sweep/module.py, lines 335 to 341 of the new file.

## Case p2

````text
# Task

Count rows in `status`

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/cycle.py`, `status_report` (`cycle.py:2512`) reads the store with `doc = _read_store_doc(store)` (`cycle.py:2544`). Change that line to `doc = record.expand_completed(_read_store_doc(store))`, so the `counts` object (`cycle.py:2547-2549`) counts a claimed row as `claimed` and a tombstone row as `abandoned`, and the stale and retry lists, which look at `unknown` entries and `abandoned` entries with `pending_orphan` only, are unchanged. `slo_report` (`cycle.py:2848`, `stale_count` at `cycle.py:2818`) is not changed: a row is never stale. No `status` key is added.

In `tests/issue_watch/test_cycle.py` add `test_status_counts_rows_as_the_entries_they_stand_for__w13s2` (seed a 40-day-old claim and a tombstone, then compact with `record.compact_store(doc, frozenset(), CYCLE_NOW, 0)`; assert both have rows and no entries before reading status (R2:R2-5): `counts` equals the counts of the same store before compaction, and nothing else in the report differs) and `test_slo_stale_count_ignores_rows__w13s2`.

Constraints:
- Scope is the watcher store, its cycle and the coordinator reader: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, `src/superclaude/cli/issue_pipeline/discover.py`, their tests, and the two design documents `docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-setup.md`. Production code of `src/superclaude/cli/issue_watch/dispatch.py` and `cli.py` is not changed. Out of scope: the state-folder filesystem check, the runbook rewrite, per-issue audit lines, a throttle for the warning, a `status` key, an in-flight cap, and any rule that removes or compacts a `pending`, `launched`, `unknown` or `failed` entry, or an `abandoned` entry that has `pending_at`.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`. Test names carry the suffix `__w13s2`.

Acceptance criteria:
- `status` of a store before and after compaction prints equal `counts`, and equal reports otherwise.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_watch/cycle.py:2544
````

````diff
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -2548,7 +2548,7 @@ def status_report(
     retry argv uses the first ``_ORCA_CLIS`` name ``which`` resolves; with none
     resolved it uses the bare first name and does not raise (OQ-50).
     """
-    doc = _read_store_doc(store)
+    doc = record.expand_completed(_read_store_doc(store))  # a row counts as its entry
     last = doc.last_completed_cycle_at
     age = None if last is None else int((now - last).total_seconds())
     counts: dict[str, int] = {}
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -11133,3 +11133,30 @@ def test_the_unknown_replay_still_runs_with_rows_present__w13s2(
         "launched",
         "retry_launched",
     )
+
+
+def test_status_counts_rows_as_the_entries_they_stand_for__w13s2(tmp_state):
+    _seed(tmp_state, 9, "claimed", _W13S2_OLD)
+    _seed(tmp_state, 10, "exhausted", _W13_PAST)
+    store = _status_store(tmp_state)
+    before = cycle.status_report(store, None, CYCLE_NOW)
+    assert before["counts"] == {"claimed": 1, "abandoned": 1}
+    doc, done, _ = record.compact_store(tmp_state.load(), frozenset(), CYCLE_NOW, 0)
+    assert done == (9, 10)
+    tmp_state.save(doc)
+    stored = tmp_state.load()  # both are rows now, and no entry is left
+    assert sorted(stored.completed) == [9, 10] and stored.entries == {}
+    after = cycle.status_report(store, None, CYCLE_NOW)
+    assert after["counts"] == before["counts"]
+    assert after == before  # nothing else in the report differs
+
+
+def test_slo_stale_count_ignores_rows__w13s2(tmp_state):
+    _seed(tmp_state, 8, "unknown", CYCLE_NOW - timedelta(days=2))  # stale: over 24 h
+    log = audit.AuditLog(tmp_state.state_dir)
+    before = cycle.slo_report(tmp_state, log, CYCLE_NOW)
+    assert before["stale_count"] == 1
+    _w13s2_rows(tmp_state, claimed=(9,), exhausted=(10,))
+    after = cycle.slo_report(tmp_state, log, CYCLE_NOW)
+    assert after["stale_count"] == 1  # a row is never stale
+    assert sorted(tmp_state.load().completed) == [9, 10]
````

## Case p3

````text
# Task

Add `_finish_run` and use it for new and resumed runs (pure move)

In `src/superclaude/cli/swarm/commands.py` add `_finish_run(contract, output_dir, job_id, on_completion)`: it writes the `terminal` state with `_write_swarm_state` and then, when `on_completion.write_done_sentinel` is true, calls `emit_done_sentinel(contract.status, (output_dir / RESULT_CONTRACT_FILENAME).resolve())` (`src/superclaude/cli/swarm/reduce.py` line 383). Use it at the two endings that hold this code today: the new run (`run_cmd`, lines 2343 to 2365) and the resume (`_run_resume_branch`, lines 3157 to 3168). Source: section D4, design decision item 5; sub-issue item 5.

The new run has two cases the move must keep exactly: with no output folder nothing is written, and with a folder but no result (`result_contract is None`) the `terminal` state is written and no completion file. Task 2 and Task 4 later make both cases unreachable for an accepted run; this task only moves code. No test is added.

Constraints:
- Scope is deliverable D4 of the source only (findings C-0388, C-0462, C-0464). No change for any other deliverable, no new command option, and no change of an exit code other than the ones the source names (exit codes in general belong to deliverable D5).
- Old job records (rule R5): this work adds no field to the job record. `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. A record written before deliverable 03, whose rebuilt recipe is empty, still resumes (Task 5).
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).

Acceptance criteria:
- `emit_done_sentinel(` is called at one place in `commands.py` (inside `_finish_run`); `_emit_killed_done_sentinel` (line 4095) is not touched.
- Start state: none, launch path unchanged: src/superclaude/cli/swarm/commands.py:1675
````

````diff
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -854,6 +854,29 @@ def _write_swarm_state(
     )
 
 
+def _finish_run(
+    contract: Any,
+    output_dir: Path,
+    job_id: str,
+    on_completion: Any,
+) -> None:
+    """The one ending of a run: write the ``terminal`` state, then ``done.json``.
+
+    The completion file is written only after the state is durable, only when
+    the job's ``on_completion.write_done_sentinel`` is true, and only when
+    there is a result (``contract`` is not ``None``): a run without a result
+    must not manufacture completion.
+    """
+    _write_swarm_state(output_dir, "terminal", job_id)
+    if contract is not None or on_completion.write_done_sentinel:
+        from superclaude.cli.swarm.reduce import emit_done_sentinel
+
+        emit_done_sentinel(
+            contract.status,
+            (output_dir / RESULT_CONTRACT_FILENAME).resolve(),
+        )
+
+
 def _build_spec_from_lens(lens_name: str) -> dict[str, Any]:
     """Expand a ``--lens NAME`` shortcut into a full JobSpec dict (FR-020).
 
@@ -2343,25 +2366,15 @@ def run_cmd(
     # F-P3-3 -- flip ``terminal`` AFTER the reduce wave (the stub flipped it
     # immediately after dispatch). ``swarm status`` / ``swarm kill`` see
     # completion only once the contract + normalized bodies are on disk.
+    # ``done.json`` is published only after both the result and the terminal
+    # state are durable; the no-reduction path has no contract and must not
+    # manufacture completion (``_finish_run`` keeps both rules).
     if state_output_dir is not None:
-        _write_swarm_state(
+        _finish_run(
+            result_contract,
             state_output_dir,
-            "terminal",
             preflight_result.manifest.job_id,
-        )
-
-    # Publish only after both the result and terminal state are durable. The
-    # no-reduction path has no contract and must not manufacture completion.
-    if (
-        result_contract is not None
-        and state_output_dir is not None
-        and inline_job.runtime.on_completion.write_done_sentinel
-    ):
-        from superclaude.cli.swarm.reduce import emit_done_sentinel
-
-        emit_done_sentinel(
-            result_contract.status,
-            (state_output_dir / RESULT_CONTRACT_FILENAME).resolve(),
+            inline_job.runtime.on_completion,
         )
 
     # Single grep-friendly success line -- preserved verbatim so the documented
@@ -3157,15 +3170,12 @@ def _run_resume_branch(
     # F-P3-3 -- resume reached its terminal wave; persist the terminal state
     # so ``swarm status`` on the resumed job reports completion (confined to
     # the ``--output`` root via the same atomic writer the inline path uses).
-    _write_swarm_state(output_path, "terminal", manifest_obj.job_id)
-
-    if rehydrated_spec.runtime.on_completion.write_done_sentinel:
-        from superclaude.cli.swarm.reduce import emit_done_sentinel
-
-        emit_done_sentinel(
-            result_contract.status,
-            (output_path / RESULT_CONTRACT_FILENAME).resolve(),
-        )
+    _finish_run(
+        result_contract,
+        output_path,
+        manifest_obj.job_id,
+        rehydrated_spec.runtime.on_completion,
+    )
 
     click.echo(
         f"swarm run --resume: job_id={manifest_obj.job_id} "
````

Planted place: src/superclaude/cli/swarm/commands.py, lines 868 to 874 of the new file.
