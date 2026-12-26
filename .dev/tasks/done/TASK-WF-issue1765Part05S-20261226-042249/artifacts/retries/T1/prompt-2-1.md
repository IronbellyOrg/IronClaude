94bf5022511326d7e0dda1e536bdfcc1da2d6fda
Review one task for spec compliance.

Task brief: 
## Task 1: Add the status-to-code table and use it for new runs

In `src/superclaude/cli/swarm/commands.py`. Source: Reference 1 items 1 and 2; Reference 2 section D5, design decision items 1 to 3; finding C-0467; the failing-first rows for `test_commands_run.py` (reused folder) and `test_done_sentinel.py` (order) (review finding F1).

- Next to `EXIT_OK`, `EXIT_INVALID`, `EXIT_USAGE` (lines 222 to 224) add `EXIT_PARTIAL: int = 3` and one table `RUN_STATUS_EXIT_CODES` with exactly one entry per value of `ResultStatus` (`src/superclaude/cli/swarm/models.py` line 68): `success` gives `EXIT_OK`, `partial` gives `EXIT_PARTIAL`, `failed` gives `EXIT_INVALID`.
- Add one helper, `_exit_run(contract, output_dir)`. With a result it looks the code up in the table; for a code other than 0 it prints on the error output exactly `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`, where M is `contract.workers_succeeded`, N is `contract.workers_requested` and the path is `(output_dir / RESULT_CONTRACT_FILENAME).resolve()`; then it raises `click.exceptions.Exit(code)`. With no result (`contract is None`) it prints nothing and exits with `EXIT_OK`, as today: that case is not reachable for an accepted run since part 04 (line 2467) and the helper never names a result file that was not written.
- The new run uses the helper in place of `raise click.exceptions.Exit(EXIT_OK)` at line 2594, with `result_contract` and `state_output_dir`. The line on the standard output (`swarm run: dispatched job (...)`, lines 2589 to 2593) stays as it is and is still printed for every status.

Write the tests first, in `tests/swarm/test_commands_run.py`, with a patched `dispatch_wave1` that returns three workers of chosen statuses (the way `test_completion_uses_reduced_status_and_order`, line 1000, builds them).

- Default status rule, three requested workers: 3 succeeded gives exit 0 and no `status=` line on the error output; 2 succeeded gives exit 3; 1 succeeded and 0 succeeded give exit 1. For 3 and 1 the error output holds the exact line with the right status, M, N and the path of `return-contract.yaml` in the run's folder; that file exists and its `job_id` is the job of this run. The standard output line is present in every case. The 3-of-3 case passes today and is its own case; the others fail today (exit 0, no line).
- The table: its keys equal `typing.get_args(ResultStatus)`, its values are 0, 3 and 1, and `EXIT_PARTIAL == 3`. Fails today (the names do not exist).
- A custom status rule: a job whose `status_policy` has `floor` 1 and `partial_threshold` 1 (`determine_status`, `src/superclaude/cli/swarm/reduce.py` line 157, uses the larger of the two at line 212), with 1 of 3 workers succeeded, exits 3 and its result file says `partial`; the same workers under the default rule exit 1. Fails today (exit 0).
- `tests/swarm/test_commands_run.py`, reused folder: the folder already holds a result file and a `done.json` of an older job (another `job_id`, status `success`). A new run there that ends success, partial or failed exits 0, 3 or 1; for 3 and 1 the error line names the result file in that folder and that file's `job_id` is the new job; for 0 there is no `status=` line; `done.json` afterwards holds the new run's status. The partial and failed cases fail today (exit 0); the success case passes today and is its own case. (review finding F1)
- `tests/swarm/test_commands_run.py`, refused new run: in a folder that holds an older result file, a new run refused with its own message (exit 1 or 2; not a failed start of Task 3) prints no `status=` text on the error output. Passes today and is its own case. (review finding F7)
- `tests/swarm/test_done_sentinel.py`, order: for a partial run and a failed run (patched dispatch), the result file is written first, then the `terminal` state, then `done.json`, and the exit code is 3 or 1. The order is recorded by wrapping `emit_contract`, `_write_swarm_state` and `emit_done_sentinel`. The order part holds today; the test fails today on the exit code. (review finding F1)

Existing tests that pin exit 0 for a new run that did not succeed, each changed here (rule R4):

- `tests/swarm/test_commands_run.py` line 333 (`test_run_cmd_spec_file_mode_invokes_preflight_and_dispatch`) and line 430 (`test_run_cmd_target_override_propagates_to_preflight`): the fake dispatch returns one successful worker per requested worker; the assertion on exit 0 stays.
- `tests/swarm/test_commands_run.py` line 579 (`test_refactor_find_partial_handoff`): the expected code follows the case's status (1 for the two failed cases, 3 for the partial case).
- `tests/swarm/test_commands_run.py` line 1000 (`test_completion_uses_reduced_status_and_order`): 3 for `2-partial`, 1 for `0-failed`.
- `tests/swarm/test_swarm_run_inputs.py`: the fake dispatch at line 185, and the one at lines 411 to 420 (review finding F3), each return one successful worker per requested worker (tests at lines 275, 303, 352 and 428 keep their assertion).
- `tests/swarm/test_tmux_fallback.py`: the fake dispatch at line 228 returns one successful worker per requested worker (test at line 237 keeps its assertion).
- `tests/swarm/test_raw_retention.py` line 91: the expected code follows the case's worker status (1 for the three `parse-error` cases, whose one worker fails), and the guard at lines 89 to 90 lets `SystemExit` through (review finding F2).
- `tests/swarm/test_parse_error_salvage.py` line 403 (helper `_run_job_with_one_parse_error`): with the salvage switched off the run is partial and exits 3; with it switched on the run exits 0.
- `tests/swarm/test_bare_review_parity.py` line 272 (helper `_run_cli`): the scenario `partial-with-timeout` exits 3; every other scenario exits 0.

Acceptance criteria:
- [T1.AC1] The new tests fail before the change (`./artifacts/t1-fail.md`, which names the 3-of-3 case, the reused-folder success case (review finding F1) and the refused-new-run case (review finding F7) as passing) and pass after it (`./artifacts/t1-pass.md`).
- [T1.AC2] After the change these files pass: `tests/swarm/test_commands_run.py`, `tests/swarm/test_swarm_run_inputs.py`, `tests/swarm/test_tmux_fallback.py`, `tests/swarm/test_raw_retention.py`, `tests/swarm/test_parse_error_salvage.py`, `tests/swarm/test_bare_review_parity.py`, `tests/swarm/test_done_sentinel.py` (review finding F1).
- [T1.AC3] `RUN_STATUS_EXIT_CODES` is the only place in `commands.py` that maps a run status to an exit code for `swarm run`; `swarm status` (lines 3513 to 3514) is unchanged.
- [T1.AC4] A refusal before any model is called still exits 1 or 2 with its own message and prints no `status=` line (`tests/swarm/test_preflight.py` and `tests/swarm/test_e2e_user_guide.py` pass unchanged).
- [T1.AC5] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1768

Global constraints: 
## Constraints

- Scope is deliverable D5 of the source only (findings C-0466, C-0467). No change for any other deliverable, no new command option, no new field in the job record or the result file. `swarm status` keeps its own exit rule (`src/superclaude/cli/swarm/commands.py` lines 3513 to 3514). The background launcher keeps exit 0 for "launched" (line 1544), and the interrupted exit 130 (line 2443) is not touched.
- Line numbers in this plan were read at commit `8188dc558`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only; Reference 3 holds the current ones.
- The exit codes and the two skill texts land in the same commit and the same pull request (source: "never separated").
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, or a patched `dispatch_wave1` (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-issue1765Part05S-20261226-031152 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing cases (review finding F6). Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares.
- Only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `make lint`, `make sync-dev` and `make verify-sync` (a skill file changes) and the full test run are the executor's gate before the single commit (rule R3). Only the `src/` side of a skill is staged; nothing under `.claude/` is staged.
- An existing test that pins exit 0 for a run that did not succeed is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4). Reference 3 of the source lists the 38 measured tests; a fake dispatch that returns no workers is changed to return successful workers, and its assertion is not weakened.
- Old job records (rule R5): nothing is added to `manifest.json`; `contract_version` stays `"1.0"`; resume never rewrites the job record.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6): under `docs/swarm` only the passages the source lists are corrected, each at its current line number and only when the code change makes it wrong (Task 6). A passage outside that list is never edited; Task 7 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` (approver `COORD-IronClaude, 2026-12-26`) and the raised counts in `tests/ci_support/test_selection_check.py` line 1697, in the same commit. This plan adds no test to such a module (Task 7 checks it).
- A generated record of more than 1000 lines is not committed; Task 7 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. The pull request text says "Refs #1765 (part 05)" and uses no closing word.

Start sha: 94bf5022511326d7e0dda1e536bdfcc1da2d6fda
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 6c78d2e60..685e56c7c 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -222,6 +222,16 @@ to the reader (same parameter name, no rename hazard).
 EXIT_OK: int = 0
 EXIT_INVALID: int = 1
 EXIT_USAGE: int = 2
+# Issue 1765, part 05 -- ``swarm run`` only: enough workers succeeded, not all.
+EXIT_PARTIAL: int = 3
+
+# The one table that maps the status of a ``swarm run`` result to an exit
+# code (read by ``_exit_run``); one entry per ``ResultStatus`` value.
+RUN_STATUS_EXIT_CODES: dict[str, int] = {
+    "success": EXIT_OK,
+    "partial": EXIT_PARTIAL,
+    "failed": EXIT_INVALID,
+}
 
 # INV-012 / FR-1 / FR-4 -- ``swarm run --tui`` render poll-loop tunables.
 #
@@ -877,6 +887,27 @@ def _finish_run(
         )
 
 
+def _exit_run(contract: Any, output_dir: Path) -> None:
+    """Exit ``swarm run`` with the code of its status (issue 1765, part 05).
+
+    For a code other than 0, one line on the error output first names the
+    status, the counts and the result file this run wrote. With no result
+    nothing is printed and the exit is 0, as before: an accepted run always
+    has a result, and no file that was not written is ever named.
+    """
+    if contract is None:
+        raise click.exceptions.Exit(EXIT_OK)
+    code = RUN_STATUS_EXIT_CODES[contract.status]
+    if code != EXIT_OK:
+        click.echo(
+            f"swarm run: status={contract.status} "
+            f"succeeded={contract.workers_succeeded}/{contract.workers_requested}; "
+            f"see {(output_dir / RESULT_CONTRACT_FILENAME).resolve()}",
+            err=True,
+        )
+    raise click.exceptions.Exit(code)
+
+
 def _finish_failed_start(
     *,
     workers_requested: int,
@@ -2591,7 +2622,7 @@ def run_cmd(
         f"workers={preflight_result.manifest.preflight.workers_requested}, "
         f"results={len(worker_results)})"
     )
-    raise click.exceptions.Exit(EXIT_OK)
+    _exit_run(result_contract, state_output_dir)
 
 
 # ---------------------------------------------------------------------------
diff --git a/tests/swarm/test_bare_review_parity.py b/tests/swarm/test_bare_review_parity.py
index f126c6c8c..3c1ff1151 100644
--- a/tests/swarm/test_bare_review_parity.py
+++ b/tests/swarm/test_bare_review_parity.py
@@ -269,7 +269,8 @@ def _run_cli(
             "stub",
         ],
     )
-    assert result.exit_code == 0, (
+    # Issue 1765, part 05: a partial run exits 3.
+    assert result.exit_code == (3 if scenario_id == "partial-with-timeout" else 0), (
         f"scenario {scenario_id}: CLI exited {result.exit_code}\n{result.output}"
     )
 
diff --git a/tests/swarm/test_commands_run.py b/tests/swarm/test_commands_run.py
index 09cf7c516..6e26c6a76 100644
--- a/tests/swarm/test_commands_run.py
+++ b/tests/swarm/test_commands_run.py
@@ -177,6 +177,23 @@ def _runnable_spec(tmp_path: Path) -> dict[str, Any]:
     return spec
 
 
+def _successful_workers(preflight_result: Any) -> list[Any]:
+    """One successful worker per requested worker, for a fake dispatch.
+
+    Issue 1765, part 05: a run exits 0 only when its status is ``success``,
+    so a fake dispatch that returned no workers would now end the run as
+    ``failed``.
+    """
+    from superclaude.cli.swarm.models import WorkerResult
+
+    workers = []
+    for index in range(preflight_result.manifest.preflight.workers_requested):
+        worker = WorkerResult(index=index, model_id=f"model-{index}", status="success")
+        worker.body = "## Verdict\nNo findings.\n"
+        workers.append(worker)
+    return workers
+
+
 # ---------------------------------------------------------------------------
 # Registration -- run_cmd resolves on swarm_group
 # ---------------------------------------------------------------------------
@@ -319,7 +336,7 @@ def test_run_cmd_spec_file_mode_invokes_preflight_and_dispatch(
         captured["preflight_result"] = preflight_result
         captured["transport"] = transport
         captured["transport_for_slot"] = transport_for_slot
-        return []
+        return _successful_workers(preflight_result)
 
     # The run_cmd body does a lazy import; patch the source module so
     # the lazy import inside the function picks up the fake.
@@ -416,7 +433,7 @@ def test_run_cmd_target_override_propagates_to_preflight(
         preflight_result: Any, transport: Any = None, **kwargs: Any
     ) -> list[Any]:
         captured["ok"] = True
-        return []
+        return _successful_workers(preflight_result)
 
     import superclaude.cli.swarm.dispatch as dispatch_mod
 
@@ -576,7 +593,10 @@ def test_refactor_find_partial_handoff(
             str(output),
         ],
     )
-    assert result.exit_code == EXIT_OK, result.output
+    # Issue 1765, part 05: the exit code follows the run's status.
+    assert result.exit_code == {"failed": 1, "partial": 3}[expected_status], (
+        result.output
+    )
     contract = yaml.safe_load((output / "return-contract.yaml").read_text())
     assert contract["status"] == expected_status
     assert contract["workers_succeeded"] == len(successful_slots)
@@ -997,7 +1017,10 @@ def test_completion_uses_reduced_status_and_order(
     result = CliRunner().invoke(
         swarm_group, ["run", str(_write_spec(tmp_path, spec)), "--output", str(out)]
     )
-    assert result.exit_code == EXIT_OK, result.output
+    # Issue 1765, part 05: the exit code follows the run's status.
+    assert result.exit_code == {"success": 0, "partial": 3, "failed": 1}[expected], (
+        result.output
+    )
     assert json.loads((out / "done.json").read_text())["terminal_status"] == expected
     assert events == ["terminal", "marker"]
 
@@ -1076,3 +1099,154 @@ def test_completion_not_fabricated_without_terminal_reduction(
         assert Path(marker["contract_path"]).is_file()
     else:
         assert not (out / "done.json").exists()
+
+
+# ---------------------------------------------------------------------------
+# Issue 1765, part 05 -- the exit code reports the run's status
+# ---------------------------------------------------------------------------
+
+
+def _run_with_successes(
+    tmp_path: Path,
+    monkeypatch: pytest.MonkeyPatch,
+    successes: int,
+    *,
+    policy: dict[str, Any] | None = None,
+    older: bool = False,
+):
+    """Run the three-worker stub job; the first ``successes`` workers succeed.
+
+    ``older`` first leaves the result file and ``done.json`` of another,
+    successful job in the output folder.
+    """
+    import superclaude.cli.swarm.dispatch as dispatch
+
+    spec = _runnable_spec(tmp_path)
+    spec["job_id"] = "exit-code-job"
+    spec["amalgamation_mode"] = "normalize"
+    spec["status_policy"].update(policy or {})
+    out = tmp_path / "out"
+    if older:
+        out.mkdir()
+        (out / "return-contract.yaml").write_text(
+            "job_id: older-job\nstatus: success\n"
+        )
+        (out / "done.json").write_text(
+            json.dumps(
+                {
+                    "atomic_write": True,
+                    "terminal_status": "success",
+                    "contract_path": str(out / "return-contract.yaml"),
+                }
+            )
+        )
+    real_dispatch = dispatch.dispatch_wave1
+
+    def workers(*args: Any, **kwargs: Any) -> list[Any]:
+        results = real_dispatch(*args, **kwargs)
+        for worker in results[successes:]:
+            worker.status = "timeout"
+        return results
+
+    monkeypatch.setattr(dispatch, "dispatch_wave1", workers)
+    result = CliRunner().invoke(
+        swarm_group, ["run", str(_write_spec(tmp_path, spec)), "--output", str(out)]
+    )
+    return result, out
+
+
+def _assert_status_line(result: Any, out: Path, status: str, succeeded: int) -> None:
+    """The one error-output line, and the result file it names is this run's."""
+    contract_path = (out / "return-contract.yaml").resolve()
+    line = f"swarm run: status={status} succeeded={succeeded}/3; see {contract_path}"
+    assert line in result.stderr.splitlines(), result.stderr
+    contract = yaml.safe_load(contract_path.read_text())
+    assert contract["job_id"] == "exit-code-job"
+    assert contract["status"] == status
+
+
+def test_run_with_every_worker_succeeded_exits_0_without_a_status_line(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    result, out = _run_with_successes(tmp_path, monkeypatch, 3)
+    assert result.exit_code == 0, result.output
+    assert "status=" not in result.stderr
+    assert "swarm run: dispatched job (" in result.stdout
+    assert yaml.safe_load((out / "return-contract.yaml").read_text())["status"] == (
+        "success"
+    )
+
+
+@pytest.mark.parametrize(
+    "successes,status,code", [(2, "partial", 3), (1, "failed", 1), (0, "failed", 1)]
+)
+def test_run_that_did_not_succeed_exits_non_zero_with_one_status_line(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, successes, status, code
+) -> None:
+    result, out = _run_with_successes(tmp_path, monkeypatch, successes)
+    assert result.exit_code == code, result.output
+    _assert_status_line(result, out, status, successes)
+    assert "swarm run: dispatched job (" in result.stdout
+
+
+def test_run_status_exit_code_table_has_one_code_per_status() -> None:
+    import typing
+
+    import superclaude.cli.swarm.commands as commands
+    from superclaude.cli.swarm.models import ResultStatus
+
+    assert commands.EXIT_PARTIAL == 3
+    assert set(commands.RUN_STATUS_EXIT_CODES) == set(typing.get_args(ResultStatus))
+    assert commands.RUN_STATUS_EXIT_CODES == {"success": 0, "partial": 3, "failed": 1}
+
+
+def test_run_exit_code_follows_the_jobs_own_status_rule(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    """One of three succeeded: partial under a floor of 1, failed by default."""
+    result, out = _run_with_successes(
+        tmp_path, monkeypatch, 1, policy={"floor": 1, "partial_threshold": 1}
+    )
+    assert result.exit_code == 3, result.output
+    _assert_status_line(result, out, "partial", 1)
+
+
+def test_new_run_in_a_reused_folder_that_succeeds_exits_0_without_a_status_line(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    result, out = _run_with_successes(tmp_path, monkeypatch, 3, older=True)
+    assert result.exit_code == 0, result.output
+    assert "status=" not in result.stderr
+    contract = yaml.safe_load((out / "return-contract.yaml").read_text())
+    assert contract["job_id"] == "exit-code-job"
+    assert json.loads((out / "done.json").read_text())["terminal_status"] == "success"
+
+
+@pytest.mark.parametrize("successes,status,code", [(2, "partial", 3), (0, "failed", 1)])
+def test_new_run_in_a_reused_folder_reports_its_own_status(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, successes, status, code
+) -> None:
+    """The line names the result file of this run, not the older job's."""
+    result, out = _run_with_successes(tmp_path, monkeypatch, successes, older=True)
+    assert result.exit_code == code, result.output
+    _assert_status_line(result, out, status, successes)
+    assert json.loads((out / "done.json").read_text())["terminal_status"] == status
+
+
+def test_refused_new_run_in_a_reused_folder_prints_no_status_line(
+    tmp_path: Path,
+) -> None:
+    """A refusal has its own message; the older result file is not reported."""
+    spec = _runnable_spec(tmp_path)
+    Path(spec["target"]["path"]).write_text("tiny")  # too small: refused
+    out = tmp_path / "out"
+    out.mkdir()
+    older = out / "return-contract.yaml"
+    older.write_text("job_id: older-job\nstatus: success\n")
+    result = CliRunner().invoke(
+        swarm_group, ["run", str(_write_spec(tmp_path, spec)), "--output", str(out)]
+    )
+    assert result.exit_code in (EXIT_INVALID, EXIT_USAGE), result.output
+    assert "preflight FAILED" in result.stderr
+    assert "status=" not in result.stderr
+    assert older.read_text() == "job_id: older-job\nstatus: success\n"
diff --git a/tests/swarm/test_done_sentinel.py b/tests/swarm/test_done_sentinel.py
index 194b53070..3bb22bab7 100644
--- a/tests/swarm/test_done_sentinel.py
+++ b/tests/swarm/test_done_sentinel.py
@@ -501,3 +501,52 @@ def test_older_completion_file_that_is_a_folder_refuses_before_any_write(
         assert (out / name).read_bytes() == content, name
     assert (out / DONE_SENTINEL_FILENAME).is_dir()
     assert not (out / ".swarm-state.json").exists()
+
+
+# Issue 1765, part 05 -- a run that did not succeed still writes its three
+# files in order, and only then exits with the code of its status.
+
+
+@pytest.mark.parametrize("successes,code", [(2, 3), (0, 1)])
+def test_partial_or_failed_run_writes_result_state_done_in_order_then_exits(
+    tmp_path: Path, monkeypatch, successes: int, code: int
+) -> None:
+    import superclaude.cli.swarm.commands as commands
+    import superclaude.cli.swarm.dispatch as dispatch
+    import superclaude.cli.swarm.reduce as reducer
+
+    spec, out = _start_job(tmp_path, monkeypatch)
+    real_dispatch = dispatch.dispatch_wave1
+
+    def workers(*args, **kwargs):
+        results = real_dispatch(*args, **kwargs)
+        for worker in results[successes:]:
+            worker.status = "timeout"
+        return results
+
+    monkeypatch.setattr(dispatch, "dispatch_wave1", workers)
+    events: list = []
+    real_result = reducer.emit_contract
+    real_state = commands._write_swarm_state
+    real_done = reducer.emit_done_sentinel
+
+    def result_file(*args, **kwargs):
+        events.append("result")
+        return real_result(*args, **kwargs)
+
+    def state(root, value, job_id):
+        if value == "terminal":
+            events.append("terminal")
+        return real_state(root, value, job_id)
+
+    def done(*args, **kwargs):
+        events.append("done")
+        return real_done(*args, **kwargs)
+
+    monkeypatch.setattr(reducer, "emit_contract", result_file)
+    monkeypatch.setattr(commands, "_write_swarm_state", state)
+    monkeypatch.setattr(reducer, "emit_done_sentinel", done)
+    result = _start(tmp_path, spec)
+
+    assert events == ["result", "terminal", "done"]
+    assert result.exit_code == code, result.output
diff --git a/tests/swarm/test_parse_error_salvage.py b/tests/swarm/test_parse_error_salvage.py
index 965fd7aef..d03b0852e 100644
--- a/tests/swarm/test_parse_error_salvage.py
+++ b/tests/swarm/test_parse_error_salvage.py
@@ -400,7 +400,9 @@ def _run_job_with_one_parse_error(tmp_path, monkeypatch, install_recipe, *, salv
     path = tmp_path / "spec.json"
     path.write_text(json.dumps(spec))
     result = CliRunner().invoke(run_cmd, [str(path), "--output", str(output)])
-    assert result.exit_code == 0, result.output
+    # Issue 1765, part 05: with the salvage off slot 0 stays failed, so the
+    # run is partial and exits 3.
+    assert result.exit_code == (0 if salvage else 3), result.output
     return output
 
 
diff --git a/tests/swarm/test_raw_retention.py b/tests/swarm/test_raw_retention.py
index 3976c281d..26a7ab25a 100644
--- a/tests/swarm/test_raw_retention.py
+++ b/tests/swarm/test_raw_retention.py
@@ -86,9 +86,11 @@ def test_fresh_run_raw_retention_at_contract_emission(
     result = CliRunner().invoke(
         run_cmd, ["--stdin", "--output", str(output)], input=json.dumps(spec)
     )
-    if result.exception is not None:
+    if result.exception is not None and not isinstance(result.exception, SystemExit):
         raise result.exception
-    assert result.exit_code == 0, result.output
+    # Issue 1765, part 05: the one worker of a parse-error case fails, so the
+    # run is ``failed`` and exits 1.
+    assert result.exit_code == (1 if status == "parse_error" else 0), result.output
     assert len(observed) == 1
 
 
diff --git a/tests/swarm/test_swarm_run_inputs.py b/tests/swarm/test_swarm_run_inputs.py
index 493d225cf..66f5fdd35 100644
--- a/tests/swarm/test_swarm_run_inputs.py
+++ b/tests/swarm/test_swarm_run_inputs.py
@@ -53,6 +53,8 @@ from superclaude.cli.swarm.schema import (
     validate,
 )
 
+from .test_commands_run import _successful_workers
+
 # ---------------------------------------------------------------------------
 # Fixtures -- minimal preflight-valid spec + on-disk target/output helpers
 # ---------------------------------------------------------------------------
@@ -185,7 +187,7 @@ def fake_dispatch(monkeypatch: pytest.MonkeyPatch) -> dict[str, Any]:
     def _fake(preflight_result: Any, transport: Any = None, **_: Any) -> list[Any]:
         captured["preflight_result"] = preflight_result
         captured["transport"] = transport
-        return []
+        return _successful_workers(preflight_result)
 
     import superclaude.cli.swarm.dispatch as dispatch_mod
 
@@ -412,7 +414,7 @@ def test_three_modes_resolve_to_equivalent_jobspec(
         preflight_result: Any, transport: Any = None, **_: Any
     ) -> list[Any]:
         captures.append(preflight_result)
-        return []
+        return _successful_workers(preflight_result)
 
     import superclaude.cli.swarm.dispatch as dispatch_mod
 
diff --git a/tests/swarm/test_tmux_fallback.py b/tests/swarm/test_tmux_fallback.py
index edf857de9..e99d34aa6 100644
--- a/tests/swarm/test_tmux_fallback.py
+++ b/tests/swarm/test_tmux_fallback.py
@@ -33,6 +33,8 @@ from click.testing import CliRunner
 from superclaude.cli.swarm import tmux as swarm_tmux
 from superclaude.cli.swarm.commands import EXIT_OK, EXIT_USAGE, run_cmd
 
+from .test_commands_run import _successful_workers
+
 # ---------------------------------------------------------------------------
 # Shared minimal spec -- mirrors test_commands_run._minimal_valid_spec but
 # kept local so the fallback contract test is self-contained.
@@ -225,7 +227,7 @@ def test_run_cmd_inline_default_succeeds_without_tmux(
         preflight_result: Any, transport: Any = None, **kwargs: Any
     ) -> list[Any]:
         captured["preflight_result"] = preflight_result
-        return []
+        return _successful_workers(preflight_result)
 
     import superclaude.cli.swarm.dispatch as dispatch_mod
 

Codegraph context
index_state: fresh
checked_at: 2026-12-26T04:32:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 3b5de1b47..685e56c7c 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -225,8 +225,8 @@ EXIT_USAGE: int = 2
 # Issue 1765, part 05 -- ``swarm run`` only: enough workers succeeded, not all.
 EXIT_PARTIAL: int = 3
 
-# The one place that maps the status of a finished ``swarm run`` (new or
-# resumed) to its exit code; one entry per ``ResultStatus`` value.
+# The one table that maps the status of a ``swarm run`` result to an exit
+# code (read by ``_exit_run``); one entry per ``ResultStatus`` value.
 RUN_STATUS_EXIT_CODES: dict[str, int] = {
     "success": EXIT_OK,
     "partial": EXIT_PARTIAL,

Earlier blocking findings of this start (empty on the first review): 
F1.1 ac=T1.AC3 at=src/superclaude/cli/swarm/commands.py:228 anchor=src/superclaude/cli/swarm/commands.py:3390 chk=n,y,n,n family=comment-ahead-of-code fix=change "(new or resumed)" to "(new)" now and let Task 2 widen it when resumed runs use the table (a comment edit only): The new comment says the table maps the status of a finished `swarm run`, "new or resumed", to its exit code, but a resumed run still exits 0 whatever its status. Task 2, in the same planned commit, makes the sentence true, so it is false only in the tree reviewed here.
F1.1 sev=blocking trigger=B2 ac=T1.AC3 at=src/superclaude/cli/swarm/commands.py:228 anchor=src/superclaude/cli/swarm/commands.py:3390 chk=n,y,n,n family=comment-ahead-of-code fix=change "(new or resumed)" to "(new)" now and let Task 2 widen it when resumed runs use the table (a comment edit only) first=A1 origin=new: The new comment says the table maps the status of a finished `swarm run`, "new or resumed", to its exit code, but a resumed run still exits 0 whatever its status. Task 2, in the same planned commit, makes the sentence true, so it is false only in the tree reviewed here.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the fix (locations to re-check, not evidence that a criterion is met):
family comment-ahead-of-code: src/superclaude/cli/swarm/commands.py lines 228 to 230, 890 to 900, 2625; tests/swarm/test_commands_run.py lines 1199, 1200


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
