c0b10cda32d4a65adf3548e5fa61fa4e5b98e182
Review one task for spec compliance.

Task brief: 
## Task 6: A new run whose transport cannot be built ends with a failed result, a final state and a completion file

Depends on: Task 5

In `run_cmd`, the `except (TransportEnvError, ModelPoolTooSmallError)` block (`src/superclaude/cli/swarm/commands.py`, lines 2037 to 2048): keep the message, then, instead of exiting with nothing written, end the run through a new helper and exit with `EXIT_INVALID` (1). Source: section D4, design decision item 6; sub-issue item 6; finding C-0464.

The helper (one function in `commands.py`, used again by Task 7) takes plain values: the number of requested workers, merge mode, status rule, output folder, job id, lens, lens source, caller, target, caller metadata, the completion switch, the list of files of this run to name in the result, and an optional mapping of extra top-level keys for the result file. It does this:

- It builds one `WorkerResult` per requested worker with `status="proxy_error"`, `attempts=0` and `index` set to the worker's number, from 0 to the count minus 1 (finding M3; the field defaults to 0, `src/superclaude/cli/swarm/models.py` line 1117).
- It calls `reduce_wave3` (`src/superclaude/cli/swarm/reduce.py` line 536) with those records, the other arguments of the normal call (lines 2326 to 2341 of `commands.py`), an empty next-command template, and the `artifacts` argument built from the file list it was given (finding M5). Without that argument the result builder names every job record, state file and log file that exists in the folder (`reduce.py` lines 646 to 660), an older job's files included.
- It writes the extra keys, when given, into the result file with the existing atomic writer.
- It calls `_finish_run`.

For this task the caller passes the count from `preflight_result.manifest.preflight.workers_requested` and, as the file list, the job record and the state file, which this run has written by then (the first state write is at line 1992), and no log file.

Finding B1: the job object that holds the merge mode, the status rule and the completion switch is built after the transport today, by `inline_job = _from_dict(JobSpec, spec_dict)` (line 2068), and `_from_dict` is imported inside `run_cmd` directly above it (line 2066) and nowhere at the top of the file (lines 54 to 61). Both lines, the import and the assignment, move together above the transport build (line 2023). The assignment only reads the job the first checks accepted.

No worker file is written and `dispatch_wave1` is not called. The resume form stays a refusal that writes nothing (source, design decision item 10): `_run_resume_branch`, the `except` block at lines 2917 to 2929, is not changed.

Write the tests first.

- `tests/swarm/test_done_sentinel.py`, builder replaced by one that raises `TransportEnvError`: `return-contract.yaml`, the state file with `terminal` and `done.json` exist; the result says `failed`; it holds one `proxy_error` record with 0 attempts per requested worker, the records are numbered 0 to the count minus 1, and its counts match; the suggested next command is an empty string; `dispatch_wave1` was not called. With `runtime.on_completion.write_done_sentinel` false, the result file and the state exist and `done.json` does not.
- Same file, first-run form with the real builder: a job for `openai_compat` that names real models in `workers.models` (so the first checks, which do not read the proxy variables, accept it), run with the proxy variables unset (`T2ProxyUrl`, `T2ProxyKey` removed from the environment). The error text holds `cannot construct` (the refusal comes from the transport builder, not from the first checks); the same three files exist; `swarm status` on the folder prints `terminal_status=failed`; `done.json` points to a result file that exists. Fails today (no file is written). This test also proves finding B1: it runs the real `run_cmd` through the moved lines.
- Same file, reused folder (finding M5): the folder already holds an older job's `execution-log.jsonl` and `execution-log.md` with a marker text; after the failed start the new result file does not name either log file.
- `tests/swarm/test_resume_crash_recovery.py`, resume form with the real builder: the record comes from a first run for `openai_compat` with real model names, dummy proxy variables and a replaced send step; one worker's files are removed so the resume must build the transport; the proxy variables are then unset. The resume is refused with exit 1, the error text holds `cannot construct`, and every earlier file is byte for byte unchanged. The source says this passes today; it is its own test, is named as passing in the fail log and must keep passing.

Existing pins that change (rule R4), each named in `./artifacts/pr-notes.md`:
- The `transport` case of `test_completion_not_fabricated_without_terminal_reduction` (`tests/swarm/test_commands_run.py` line 1039) now expects exit 1 and a `done.json` that says `failed` and points to an existing result file.
- Finding M2: `tests/swarm/test_tmux_detached.py` lines 789 to 808 run a background child with no proxy settings and assert at line 808 that no `done.json` exists. The child now ends through the helper, so the assertion becomes: `done.json` exists, says `failed` and points to an existing result file.
- `tests/swarm/test_e2e_user_guide.py` line 694 (a proxy run with the proxy variables unset) asserts that no result file exists: it now asserts that the result file exists and says `failed` (Review 2 finding F3).

Acceptance criteria:
- [T6.AC1] `./artifacts/t6-fail.log` and `./artifacts/t6-pass.log` hold the new tests before and after the change; the resume test's output is in `./artifacts/t6-resume-today.log`.
- [T6.AC2] `tests/swarm/test_done_sentinel.py`, `tests/swarm/test_commands_run.py`, `tests/swarm/test_tmux_detached.py`, `tests/swarm/test_resume_crash_recovery.py` and `tests/swarm/test_e2e_user_guide.py` (Review 2 finding F3) pass, and `uv run pytest tests/cli/reflect` passes (the transport builder's callers).
- [T6.AC3] No key value and no proxy address appears in the result file, the state file or `done.json` (one assertion with a marker value in the environment for the `ModelPoolTooSmallError` case).
- [T6.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1675

Global constraints: 
## Constraints

- Scope is deliverable D4 of the source only (findings C-0388, C-0462, C-0464). No change for any other deliverable, no new command option, and no change of an exit code other than the ones the source names (exit codes in general belong to deliverable D5).
- This plan replaces a first plan that failed its review. Reference 3 of the source lists that review's findings; each one is built into the task it belongs to and is named there by its id (B1 to B4, M1 to M10, N1, N2).
- Order: deliverables 01, 02 and 03 are merged, so nothing waits. This work may run beside deliverable 06 only.
- Line numbers in this plan were read at commit `34bcf5b39`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only.
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, a patched `dispatch_wave1`, or the real transport builder with the proxy variables unset or set to dummy values and the send step replaced (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. A case that passes today is its own test. The failing output and the passing output are saved under `./artifacts/`.
- "Pass" for a test file or a test command means no failure and only the skips the test files themselves declare (`tests/swarm/test_tmux_detached.py` and `tests/swarm/test_resume_crash_recovery.py` skip some cases on every machine).
- Moves first (rule R8): Task 1 and the first half of Task 3 are pure moves. After each, one run of `uv run pytest tests/swarm` is saved before behaviour changes.
- Apart from those runs, only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` (the transport call path changes) and `make lint` are the executor's gate before the single commit (rule R3).
- Lesson 1 of the last pull request: the code that builds the model pool has a first-run form (`run_cmd`) and a resume form (`_run_resume_branch`). Task 6 tests both with the real builder `_resolve_run_transport_factory`, not only with a replaced one.
- Lesson 2 of the last pull request: a generated record of more than 1000 lines is not committed. Task 10 lists each such file with its sha256 in `./artifacts/raw-records.md` and the list is checked before the commit.
- Old job records (rule R5): this work adds no field to the job record. `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. A record written before deliverable 03, whose rebuilt recipe is empty, still resumes (Task 5).
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4).
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6), one rule: under `docs/swarm` only the passages the sub-issue lists are corrected, each at its current line number and only when the code change makes it wrong (Task 9). A passage outside that list is never edited, also when the change makes it wrong; Task 10 names each such passage in `./artifacts/pr-notes.md` as a follow-up for the coordinator.
- Left alone on purpose and said so in `./artifacts/pr-notes.md`: after a crash or Ctrl-C the state stays `dispatching` (resume works from it); a resume refused before it starts keeps the earlier files; a failure while writing the result file still produces no completion file.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

Start sha: c0b10cda32d4a65adf3548e5fa61fa4e5b98e182
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 0f299c61b..0f42da40a 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -877,6 +877,76 @@ def _finish_run(
         )
 
 
+def _finish_failed_start(
+    *,
+    workers_requested: int,
+    mode: Any,
+    status_policy: Any,
+    output_dir: Path,
+    job_id: str,
+    lens: str,
+    lens_source: str,
+    caller: Any,
+    target: Any,
+    caller_metadata: Any,
+    on_completion: Any,
+    run_files: list[Path],
+    extra: Optional[Mapping[str, Any]] = None,
+) -> None:
+    """End a run that was accepted but can call no model (issue 1765, part 04).
+
+    Writes a ``failed`` result with one ``proxy_error`` record (0 attempts)
+    per requested worker, then the ``terminal`` state and ``done.json``
+    through :func:`_finish_run`. ``run_files`` are the files of THIS run the
+    result may name (job record, state file, logs); without the list the
+    result builder would name whatever an older job left in the folder.
+    ``extra`` adds top-level keys to the result file before the run is finished.
+    """
+    from superclaude.cli.swarm.models import Artifacts, WorkerResult
+    from superclaude.cli.swarm.reduce import _atomic_write_bytes, reduce_wave3
+
+    fields = {
+        "manifest.json": "manifest_path",
+        SWARM_STATE_FILENAME: "state_path",
+        "execution-log.jsonl": "event_log_jsonl",
+        "execution-log.md": "event_log_md",
+    }
+    contract = reduce_wave3(
+        [
+            WorkerResult(index=index, status="proxy_error", attempts=0)
+            for index in range(workers_requested)
+        ],
+        mode=mode,
+        output_dir=output_dir,
+        workers_requested=workers_requested,
+        status_policy=status_policy,
+        job_id=job_id,
+        lens=lens,
+        lens_source=lens_source,
+        caller=caller,
+        target=target,
+        caller_metadata=caller_metadata,
+        artifacts=Artifacts(
+            **{fields[path.name]: str(path.resolve()) for path in run_files}
+        ),
+        recommended_next_command_template="",
+        resume=False,
+    )
+    if extra:
+        import yaml
+
+        result_file = output_dir / RESULT_CONTRACT_FILENAME
+        payload = yaml.safe_load(result_file.read_text(encoding="utf-8"))
+        payload.update(extra)
+        _atomic_write_bytes(
+            result_file,
+            yaml.safe_dump(payload, sort_keys=False, allow_unicode=True).encode(
+                "utf-8"
+            ),
+        )
+    _finish_run(contract, output_dir, job_id, on_completion)
+
+
 def _build_spec_from_lens(lens_name: str) -> dict[str, Any]:
     """Expand a ``--lens NAME`` shortcut into a full JobSpec dict (FR-020).
 
@@ -2043,8 +2113,13 @@ def run_cmd(
     # ``StubTransport`` for ``stub`` and, for ``openai_compat``, transports
     # bound to the proxy variables the job names and to the job's real model
     # names (the ``T2Model0N`` env slots when the job names none).
+    from superclaude.cli.swarm.models import from_dict as _from_dict
     from superclaude.cli.swarm.transports.openai_compat import TransportEnvError
 
+    # Built before the transport: a start that cannot build its transport
+    # still needs the job's merge mode, status rule and completion switch.
+    inline_job = _from_dict(JobSpec, spec_dict)
+
     resolved_transport_kind = preflight_result.manifest.preflight.transport_kind
     workers_section = (
         spec_dict.get("workers", {}) if isinstance(spec_dict, dict) else {}
@@ -2086,6 +2161,28 @@ def run_cmd(
             f"transport -- {shown}",
             err=True,
         )
+        # Issue 1765, part 04 -- the run was accepted, so it gets an ending:
+        # a failed result, the final state and (when the job allows it) the
+        # completion file. No worker file is written and nothing is sent.
+        if state_output_dir is not None:
+            manifest = preflight_result.manifest
+            _finish_failed_start(
+                workers_requested=manifest.preflight.workers_requested,
+                mode=inline_job.amalgamation_mode,
+                status_policy=inline_job.status_policy,
+                output_dir=state_output_dir,
+                job_id=manifest.job_id,
+                lens=manifest.resolved_lens_entry.name,
+                lens_source=manifest.lens_source or "",
+                caller=manifest.caller,
+                target=manifest.target,
+                caller_metadata=preflight_result.caller_metadata,
+                on_completion=inline_job.runtime.on_completion,
+                run_files=[
+                    Path(preflight_result.manifest_path),
+                    state_output_dir / SWARM_STATE_FILENAME,
+                ],
+            )
         raise click.exceptions.Exit(EXIT_INVALID)
 
     # F-P3-3 -- transition to ``dispatching`` before Wave 1 fans out, so a
@@ -2104,9 +2201,6 @@ def run_cmd(
     # worker_spec=None). For --transport stub the prompt is ignored (canned
     # bodies); for openai_compat it carries the lens system fragment + the
     # truncated target between the <<<TARGET>>> delimiters.
-    from superclaude.cli.swarm.models import from_dict as _from_dict
-
-    inline_job = _from_dict(JobSpec, spec_dict)
     assembled_prompt = _assemble_inline_prompt(
         inline_job, _read_truncated_target(inline_job)
     )
diff --git a/tests/swarm/test_commands_run.py b/tests/swarm/test_commands_run.py
index 410ef8db4..09cf7c516 100644
--- a/tests/swarm/test_commands_run.py
+++ b/tests/swarm/test_commands_run.py
@@ -1068,4 +1068,11 @@ def test_completion_not_fabricated_without_terminal_reduction(
     ), result.output
     if branch == "no-recipe":
         assert "normalization.recipe" in result.output
-    assert not (out / "done.json").exists()
+    if branch == "transport":
+        # Issue 1765, part 04: an accepted run that cannot build its
+        # transport ends with a failed result and says so in done.json.
+        marker = json.loads((out / "done.json").read_text())
+        assert marker["terminal_status"] == "failed"
+        assert Path(marker["contract_path"]).is_file()
+    else:
+        assert not (out / "done.json").exists()
diff --git a/tests/swarm/test_done_sentinel.py b/tests/swarm/test_done_sentinel.py
index 7ee1caab6..3e5127f2f 100644
--- a/tests/swarm/test_done_sentinel.py
+++ b/tests/swarm/test_done_sentinel.py
@@ -222,3 +222,180 @@ def test_emit_done_sentinel_payload_mirrors_dataclass(tmp_path: Path) -> None:
         )
     )
     assert on_disk == expected
+
+
+# ---------------------------------------------------------------------------
+# Issue 1765, part 04 -- a new run whose transport cannot be built ends with
+# a failed result, the final state and the completion file.
+# ---------------------------------------------------------------------------
+
+_PROXY_NAMES = ("T2ProxyUrl", "T2ProxyKey")
+
+
+def _start_job(tmp_path: Path, monkeypatch, *, kind: str = "stub", done: bool = True):
+    """A practice job file and its (not yet created) output folder."""
+    from superclaude.cli.swarm.commands import _build_spec_from_lens
+
+    home = tmp_path / "home"
+    home.mkdir(exist_ok=True)
+    monkeypatch.setenv("HOME", str(home))
+    spec = _build_spec_from_lens("bare-review")
+    spec["job_id"] = "failed-start"
+    target = tmp_path / "target.txt"
+    target.write_text("Review this practice target for a failed start.\n" * 10)
+    spec["target"]["path"] = str(target)
+    out = tmp_path / "out"
+    spec["output"]["dir"] = str(out)
+    spec["transport"]["kind"] = kind
+    if kind == "openai_compat":
+        # Real names, so the first checks do not need the proxy variables.
+        spec["workers"]["models"] = [
+            f"practice-model-{index}" for index in range(spec["workers"]["count"])
+        ]
+    spec["runtime"]["on_completion"]["write_done_sentinel"] = done
+    return spec, out
+
+
+def _start(tmp_path: Path, spec):
+    from click.testing import CliRunner
+
+    from superclaude.cli.swarm import swarm_group
+
+    path = tmp_path / "job.json"
+    path.write_text(json.dumps(spec))
+    result = CliRunner().invoke(swarm_group, ["run", str(path)])
+    if result.exception and not isinstance(result.exception, SystemExit):
+        raise result.exception
+    return result
+
+
+def _no_dispatch(monkeypatch) -> list:
+    called: list = []
+
+    def forbidden(*args, **kwargs):
+        called.append(True)
+        return []
+
+    monkeypatch.setattr("superclaude.cli.swarm.dispatch.dispatch_wave1", forbidden)
+    return called
+
+
+def _result_file(out: Path) -> dict:
+    import yaml
+
+    return yaml.safe_load((out / "return-contract.yaml").read_text())
+
+
+@pytest.mark.parametrize("done", [True, False])
+def test_failed_transport_build_ends_with_a_failed_result(
+    tmp_path: Path, monkeypatch, done: bool
+) -> None:
+    import superclaude.cli.swarm.commands as commands
+    from superclaude.cli.swarm.transports.openai_compat import TransportEnvError
+
+    spec, out = _start_job(tmp_path, monkeypatch, done=done)
+    count = spec["workers"]["count"]
+
+    def fail(*args, **kwargs):
+        raise TransportEnvError(("T2ProxyUrl",))
+
+    monkeypatch.setattr(commands, "_resolve_run_transport_factory", fail)
+    called = _no_dispatch(monkeypatch)
+    result = _start(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert "cannot construct" in result.output
+    assert called == []
+    contract = _result_file(out)
+    assert contract["status"] == "failed"
+    assert contract["workers_requested"] == count
+    assert contract["workers_failed"] == count
+    assert contract["workers_succeeded"] == 0
+    records = contract["output_files"]
+    assert [record["index"] for record in records] == list(range(count))
+    assert {record["status"] for record in records} == {"proxy_error"}
+    assert {record["attempts"] for record in records} == {0}
+    assert contract["recommended_next_command"] == ""
+    assert json.loads((out / ".swarm-state.json").read_text())["state"] == "terminal"
+    assert (out / DONE_SENTINEL_FILENAME).exists() is done
+    if done:
+        marker = json.loads((out / DONE_SENTINEL_FILENAME).read_text())
+        assert marker["terminal_status"] == "failed"
+        assert Path(marker["contract_path"]) == (out / "return-contract.yaml").resolve()
+
+
+def test_missing_proxy_settings_end_a_first_run_with_a_failed_result(
+    tmp_path: Path, monkeypatch
+) -> None:
+    """The real builder refuses; the run still leaves its three files."""
+    from click.testing import CliRunner
+
+    from superclaude.cli.swarm import swarm_group
+
+    spec, out = _start_job(tmp_path, monkeypatch, kind="openai_compat")
+    for name in _PROXY_NAMES:
+        monkeypatch.delenv(name, raising=False)
+    called = _no_dispatch(monkeypatch)
+    result = _start(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert "cannot construct" in result.output
+    assert called == []
+    assert _result_file(out)["status"] == "failed"
+    marker = json.loads((out / DONE_SENTINEL_FILENAME).read_text())
+    assert marker["terminal_status"] == "failed"
+    assert Path(marker["contract_path"]).is_file()
+    status = CliRunner().invoke(swarm_group, ["status", "--output", str(out)])
+    assert "phase=terminal" in status.output, status.output
+    assert "terminal_status=failed" in status.output, status.output
+
+
+def test_failed_start_in_a_reused_folder_names_no_older_log_file(
+    tmp_path: Path, monkeypatch
+) -> None:
+    spec, out = _start_job(tmp_path, monkeypatch, kind="openai_compat")
+    for name in _PROXY_NAMES:
+        monkeypatch.delenv(name, raising=False)
+    out.mkdir()
+    for name in ("execution-log.jsonl", "execution-log.md"):
+        (out / name).write_text("older-job-marker\n")
+    called = _no_dispatch(monkeypatch)
+    result = _start(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert called == []
+    contract = _result_file(out)
+    assert contract["status"] == "failed"
+    assert "execution-log" not in (out / "return-contract.yaml").read_text()
+    assert contract["artifacts"]["manifest_path"] == str(
+        (out / "manifest.json").resolve()
+    )
+    assert contract["artifacts"]["state_path"] == str(
+        (out / ".swarm-state.json").resolve()
+    )
+
+
+def test_failed_start_for_too_few_models_writes_no_key_and_no_address(
+    tmp_path: Path, monkeypatch
+) -> None:
+    """The real builder: the job names no real model and the environment
+    offers one model for several workers."""
+    spec, out = _start_job(tmp_path, monkeypatch)
+    spec["transport"]["kind"] = "openai_compat"
+    monkeypatch.setenv("T2ProxyUrl", "http://marker-address.example.test/v1")
+    monkeypatch.setenv("T2ProxyKey", "marker-key-value")
+    monkeypatch.setenv("T2Model01", "only-one-model")
+    for index in range(2, 10):
+        monkeypatch.delenv(f"T2Model0{index}", raising=False)
+    called = _no_dispatch(monkeypatch)
+    result = _start(tmp_path, spec)
+
+    assert result.exit_code == 1, result.output
+    assert "cannot construct" in result.output
+    assert "model pool has 1 model(s)" in result.output
+    assert called == []
+    assert _result_file(out)["status"] == "failed"
+    for name in ("return-contract.yaml", ".swarm-state.json", DONE_SENTINEL_FILENAME):
+        text = (out / name).read_text()
+        assert "marker-address" not in text, name
+        assert "marker-key-value" not in text, name
diff --git a/tests/swarm/test_e2e_user_guide.py b/tests/swarm/test_e2e_user_guide.py
index 3d848c5d4..1990684e4 100644
--- a/tests/swarm/test_e2e_user_guide.py
+++ b/tests/swarm/test_e2e_user_guide.py
@@ -670,7 +670,7 @@ def test_openai_compat_missing_env_fails_at_transport_construction(
 ):
     """User Guide §6c: openai_compat with the T2 env contract unset fails with a
     'cannot construct transport' diagnostic naming the missing vars, exit 1.
-    manifest + state are written; no return-contract.yaml (run never reaches Wave 1)."""
+    manifest + state are written; the result file says failed (nothing is sent)."""
     for key in _T2_ENV_KEYS:
         monkeypatch.delenv(key, raising=False)
 
@@ -690,8 +690,8 @@ def test_openai_compat_missing_env_fails_at_transport_construction(
     assert result.exit_code == EXIT_INVALID, result.output
     assert "cannot construct 'openai_compat' transport" in result.output
     assert "missing:" in result.output
-    # forensic artifacts written, but no contract (fails before dispatch)
-    assert not (out / RESULT_CONTRACT_FILENAME).exists()
+    # Issue 1765, part 04: the run ends with a failed result (nothing was sent).
+    assert "status: failed" in (out / RESULT_CONTRACT_FILENAME).read_text()
 
 
 # ---------------------------------------------------------------------------
diff --git a/tests/swarm/test_resume_crash_recovery.py b/tests/swarm/test_resume_crash_recovery.py
index 346640a30..b3fb945cd 100644
--- a/tests/swarm/test_resume_crash_recovery.py
+++ b/tests/swarm/test_resume_crash_recovery.py
@@ -1318,3 +1318,56 @@ def test_resume_overlap_preservation_at_each_boundary(
     assert result.exit_code == EXIT_OK, result.output
     assert observed == [mode == "fresh"]
     assert not commands._ACTIVE_OUTPUTS
+
+
+def test_resume_without_proxy_settings_is_refused_and_keeps_every_file(
+    tmp_path, monkeypatch
+):
+    """Issue 1765, part 04: the real builder on the resume path.
+
+    A resume that cannot build its transport stays a refusal that writes
+    nothing; only a new run ends with a failed result.
+    """
+    import superclaude.cli.swarm.commands as commands
+    from superclaude.cli.swarm.transports.openai_compat import OpenAICompatTransport
+
+    home = tmp_path / "home"
+    home.mkdir()
+    monkeypatch.setenv("HOME", str(home))
+    monkeypatch.setenv("T2ProxyUrl", "http://proxy.example.test/v1")
+    monkeypatch.setenv("T2ProxyKey", "test-key")
+    spec = commands._build_spec_from_lens("bare-review")
+    spec["job_id"] = "proxy-record"
+    target = tmp_path / "target.md"
+    target.write_text("A local simulated review target. " * 12)
+    spec["target"]["path"] = str(target)
+    out = tmp_path / "out"
+    spec["output"]["dir"] = str(out)
+    spec["transport"]["kind"] = "openai_compat"
+    spec["workers"]["models"] = [
+        f"practice-model-{index}" for index in range(spec["workers"]["count"])
+    ]
+    job_file = tmp_path / "job.json"
+    job_file.write_text(json.dumps(spec))
+
+    def send(self, prompt, timeout):
+        worker = WorkerResult(model_id=self.model, status="success", attempts=1)
+        worker.body = "## Verdict\nPractice review, no request was made.\n"
+        return worker
+
+    monkeypatch.setattr(OpenAICompatTransport, "send", send)
+    fresh = CliRunner().invoke(run_cmd, [str(job_file)])
+    assert fresh.exit_code == EXIT_OK, fresh.output
+    assert (out / "done.json").is_file()
+
+    _retry_one(out)
+    for name in ("T2ProxyUrl", "T2ProxyKey"):
+        monkeypatch.delenv(name)
+    before = _artifact_bytes(out)
+    result = CliRunner().invoke(
+        run_cmd, ["--resume", "proxy-record", "--output", str(out)]
+    )
+    assert result.exit_code == 1, result.output
+    assert "cannot construct" in result.output
+    assert _artifact_bytes(out) == before
+    assert not commands._ACTIVE_OUTPUTS
diff --git a/tests/swarm/test_tmux_detached.py b/tests/swarm/test_tmux_detached.py
index c7dd3fbd8..af28a4cec 100644
--- a/tests/swarm/test_tmux_detached.py
+++ b/tests/swarm/test_tmux_detached.py
@@ -827,7 +827,10 @@ def test_detached_missing_server_settings_are_seen_only_by_the_child(
     )
     assert child.returncode == 1, child.stdout + child.stderr
     assert "T2 proxy env contract incomplete" in child.stdout + child.stderr
-    assert not (Path(spec["output"]["dir"]) / "done.json").exists()
+    # Issue 1765, part 04: the child ends with a failed result, not with nothing.
+    marker = json.loads((Path(spec["output"]["dir"]) / "done.json").read_text())
+    assert marker["terminal_status"] == "failed"
+    assert Path(marker["contract_path"]).is_file()
 
 
 @requires_tmux

Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:20:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
deleted file mode 100644
index 4f2ea407e..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md
+++ /dev/null
@@ -1,33 +0,0 @@
-# Notes for the pull request text: issue 1765, part 04
-
-## Existing tests whose expectation changed
-
-### Task 2: a run with no output folder is refused (exit 2)
-
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-output]`: the job file named a folder and only `--output` was left out. The case now also empties `output.dir` and expects exit 2 (it was exit 0); it still expects no `done.json`.
-- No other test ran `swarm run` without any folder and expected a dispatch: after the change the whole `tests/swarm` folder passes with only the case above edited (`./artifacts/t2-swarm.log`, 3448 passed, 23 skipped). No test was deleted.
-- Tests that pass a job file with `output.dir` and no `--output` (for example `tests/swarm/test_swarm_run_inputs.py::test_spec_file_mode_dispatches_end_to_end`) are unchanged; such a run now writes its job record and state into that folder.
-
-### Task 3: the file-name template check
-
-- `tests/swarm/test_preflight.py::test_public_surface`: the expected set of public names grows by `RULE_FILENAME_TEMPLATE` (the new rule name). Nothing was taken out of the set and no other existing test was edited for this task.
-
-### Task 4: the recipe and the next-command template are checked before any model call
-
-- `tests/swarm/test_custom_prompt_dir.py`, the lens fixture (line 76) and the job fixture (line 371): both sent the unregistered recipe name `custom-v1` through `run_preflight`. They now use the registered name `passthrough`. The four tests of that file that failed with the new recipe rule pass again; none of them is about the recipe.
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-recipe]`: an empty recipe expected exit 0. It now expects exit 1 and the rule name `normalization.recipe` in the output; it still expects no `done.json`. The expression for the expected exit code was shortened, because no case of this test expects exit 0 any more.
-- `tests/swarm/test_preflight.py::test_public_surface`: the expected set grows by `RULE_RECIPE` and `RULE_NEXT_COMMAND_TEMPLATE`.
-- No other existing test started a job with an empty or unregistered recipe: the first run of the whole `tests/swarm` folder after the change (`./artifacts/t4-swarm-first.log`) failed in exactly the five tests named above (four in `test_custom_prompt_dir.py`, one in `test_commands_run.py`).
-
-### Task 5: the same two checks on resume, before the earlier `done.json` is removed
-
-- `tests/swarm/test_force_relens.py` line 88: the constant `MUTATED_RECIPE` was `verdict-only-v1`, a name that is not registered (the registered name is `verdict_only_v1`). `test_cli_resume_force_relens_uses_live_lens` sends every worker again with that recipe and expects exit 0, so the resume would now be refused. The constant is now `verdict_only_v1`; this is the only edit in that file, and the test's own assertions compare with the constant and are unchanged.
-- No other existing test was edited for this task: the whole `tests/swarm` folder passes (`./artifacts/t5-swarm.log`, 3485 passed, 23 skipped).
-
-### Task 6: a new run whose transport cannot be built ends with a failed result
-
-- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[transport]`: it expected no `done.json`. It now expects a `done.json` that says `failed` and points to a result file that exists. The exit code (1) is unchanged. The other three cases still expect no `done.json`.
-- `tests/swarm/test_tmux_detached.py::test_detached_missing_server_settings_are_seen_only_by_the_child`: the last assertion expected no `done.json` after the background child stopped. It now expects a `done.json` that says `failed` and points to a result file that exists.
-- `tests/swarm/test_e2e_user_guide.py::test_openai_compat_missing_env_fails_at_transport_construction`: the last assertion expected no result file. It now expects the result file with `status: failed`. Its docstring was corrected to match.
-- No other existing test was edited: the whole `tests/swarm` folder passes (`./artifacts/t6-swarm.log`, 3491 passed, 23 skipped) and `tests/cli/reflect` passes (`./artifacts/t6-reflect.log`, 440 passed).
-- A limit of the new tests: the refusal for too few models (`ModelPoolTooSmallError`) is injected through a replaced builder in `tests/swarm/test_done_sentinel.py::test_failed_start_for_too_few_models_writes_no_key_and_no_address`. With the real builder a first run cannot reach it, because the first checks lower the worker count to the number of usable model names before the transport is built. The marker key and address are in the environment during that test.
diff --git a/tests/swarm/test_done_sentinel.py b/tests/swarm/test_done_sentinel.py
index 8813296f6..3e5127f2f 100644
--- a/tests/swarm/test_done_sentinel.py
+++ b/tests/swarm/test_done_sentinel.py
@@ -378,23 +378,21 @@ def test_failed_start_in_a_reused_folder_names_no_older_log_file(
 def test_failed_start_for_too_few_models_writes_no_key_and_no_address(
     tmp_path: Path, monkeypatch
 ) -> None:
-    """The pool refusal is injected: the first checks lower the worker count
-    to the usable names, so the real builder cannot be made to raise it here."""
-    import superclaude.cli.swarm.commands as commands
-
-    spec, out = _start_job(tmp_path, monkeypatch, kind="openai_compat")
+    """The real builder: the job names no real model and the environment
+    offers one model for several workers."""
+    spec, out = _start_job(tmp_path, monkeypatch)
+    spec["transport"]["kind"] = "openai_compat"
     monkeypatch.setenv("T2ProxyUrl", "http://marker-address.example.test/v1")
     monkeypatch.setenv("T2ProxyKey", "marker-key-value")
-
-    def fail(*args, **kwargs):
-        raise commands.ModelPoolTooSmallError(1, spec["workers"]["count"])
-
-    monkeypatch.setattr(commands, "_resolve_run_transport_factory", fail)
+    monkeypatch.setenv("T2Model01", "only-one-model")
+    for index in range(2, 10):
+        monkeypatch.delenv(f"T2Model0{index}", raising=False)
     called = _no_dispatch(monkeypatch)
     result = _start(tmp_path, spec)
 
     assert result.exit_code == 1, result.output
     assert "cannot construct" in result.output
+    assert "model pool has 1 model(s)" in result.output
     assert called == []
     assert _result_file(out)["status"] == "failed"
     for name in ("return-contract.yaml", ".swarm-state.json", DONE_SENTINEL_FILENAME):

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md:33 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:2154 chk=n,y,n,n family=pool-refusal-reachability fix=Say that a job with real model names cannot reach this refusal, but a first run with placeholder names (--lens) and fewer T2Model0N slots than workers does reach it with the real builder; narrow the docstring at tests/swarm/test_done_sentinel.py:381-382 the same way first=A1 origin=new: The note says "With the real builder a first run cannot reach it", which is false. When the list has no real name, the first checks leave the worker count alone and the builder reads the environment slots. /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_model_pool_guard.py:117-151 is a first run that reaches this refusal with the real builder.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the fix (locations to re-check, not evidence that a criterion is met):
family pool-refusal-reachability: the search for "cannot reach it" and "cannot be made to raise" has no hit left; the rewritten sentences are at .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md line 33 and in the docstring of test_failed_start_for_too_few_models_writes_no_key_and_no_address in tests/swarm/test_done_sentinel.py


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
