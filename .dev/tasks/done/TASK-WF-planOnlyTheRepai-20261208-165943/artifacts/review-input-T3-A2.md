start=9406790b0e6e0862ed105c5f6d0d4daf008e1efa tree=cf6356e126680301d4a6c2683945ca6a293a02a2
Review one task for spec compliance.

Task brief: Task 3:  Add CLI availability and confinement edge cases

Depends on: Task 2

Add parameterized boundary cases alongside the fixtures in tests/swarm/test_e2e_user_guide.py and tests/swarm/test_resume_context.py. Drive actual run_cmd fresh and _run_resume_branch resume paths, retaining real reduction and emit_contract. Cover absolute and relative output roots, both retained logs, each log missing separately, both logs missing, and each manifest/state candidate independently unavailable at reference-capture time. For manifest/state cases, use a narrow existing pytest monkeypatch seam after their required reads/writes but before bundle assembly, calling the real dispatch/normalization work before removing only the selected temporary fixture file. Do not delete an input before preflight/resume validation and mistake rejection for an availability assertion. Include reduction-only completed/repeated resume and a partial redispatch with inert workers; use the existing context fixture pattern, not a live model.


T3.AC1: At actual saved-contract emission in fresh and resume cases, independently unavailable manifest, state, JSONL log and Markdown log fields are empty, while every other available field retains its own correct absolute path. A directory at a candidate filename is not reported as a file. Restore no missing fixture file merely to make a reference nonempty.
T3.AC2: Each log-absence case proves resume does not create the missing log and retains any existing other log. If the state writer recreates .swarm-state.json after reduction, inspect the real emission boundary as well as final YAML: the reference reflects availability when captured, not a file recreated later. Original fixture artifacts are outside the historical diagnosis directories.
T3.AC3: Relative-root cases use monkeypatch.chdir or the existing CliRunner isolation, pass a relative --output, and assert exact equality to the files under that resolved root for fresh and resumed execution. No helper-only, synthetic serialization or adjacent passthrough test counts as CLI proof.
T3.AC4: Escaping case, resume only (B1): candidate is the JSONL execution log, in a partial-redispatch resume with inert workers and write_done_sentinel enabled. In the existing monkeypatch seam, after the accepted-resume marker retirement, the dispatching state write and real dispatch/normalization, and immediately before bundle assembly, replace that log with a symlink to a file in a separate temporary directory outside the root; never write through it. The run must fail: exit_code is nonzero and result.exception is state.OutputConfinementError (uncaught, not an empty field). No new contract is published: result contract absent or byte-identical to its pre-invocation bytes. State stays dispatching, not terminal, and done.json is absent. A paired case where that log is merely missing succeeds with an empty log field, so catch-and-empty, success, or a changed terminal state or marker each fail this check; retain the pre-existing confinement tests unchanged. A valid in-root file remains accepted. Do not alter confine_path semantics or accepted-resume validation rules.
T3.AC5: Keep caller/target/checksum/next-command context and manifest identity assertions in test_resume_context.py, preserve successful worker slots and original indexes on partial redispatch, and keep completed resume free of redispatch. Save commands, results, boundary observations and the per-field availability matrix in ./artifacts/reference-availability.log with retained output snapshots under ./artifacts/reference-availability/.
Global constraints: 
- This generation is plan only. No task below has run and no product repair is proven. Execution, tests and shipping need separate authorization; generating or reviewing this package is not plan approval. Staging of .dev/tasks is deferred to the coordinator for this unattended run; no commits, push or PR is authorized.
- Requirements come from ./source.md and .dev/issues/1162/issue-summary.md, with claim details in .dev/issues/1162/accuracy-check.md. The independent .dev/issues/1162/reassess-20261208-1542/assessment.md supports the omission/default diagnosis; its historical FAIL concerned the then-absent separate planning grant, not absence of cause evidence. The new owner-requested plan is separate ordinary planning, not the automatic success-only troubleshooting handoff.
- Keep .dev/troubleshoot/bug-completed-swarm-result-contracts-leave-20261207204004/REPORT.md and output-contract.yaml byte-for-byte unchanged. Their overall blocked result, runtime-proof FAIL (HC1), hardening blocked and waiver_status=latched remain historical facts. The retained assessment and old process proposal remain untouched; the latter is unapproved history, not an implementation plan.
- Saved tier1-observation.md captures show empty references beside files, but the existing passing smoke tests did not assert the reference values. Original temporary YAMLs are gone. These saved captures are not live reruns, a failing new reference regression, or fix-applied success. Future tasks must capture the negative/positive pair at actual CLI persistence. Later proof is new evidence and never resets the historical latch or yields a clean historical signoff.
- Change product wiring only in src/superclaude/cli/swarm/commands.py, plus focused tests named below. Reuse models.Artifacts, reduce_wave3(artifacts=...), state.confine_path and existing filename constants; do not change reducer/model defaults, schemas, preflight failure envelopes, the separate reflect ensemble caller, framework process rules, installed/project .claude mirrors or old task packages.
- Four ordinary references only: manifest_path, state_path, event_log_jsonl and event_log_md. Preserve done_sentinel, the fifth bundle field, at its existing empty default; do not add marker references or create files to make a reference nonempty. Keep actual execution-log.jsonl and execution-log.md names, not older event-log examples.
- Preserve no-output/no-emission behavior, accepted-resume validation and marker retirement, result then terminal-state then optional marker publication, status policy, caller/target context, manifest rehydration, worker indexes and existing raw-file retention/inventory. Resume uses logger=None for redispatch; it must not invent or recreate logs.
- Use inert local transports only for later authorized proof, through existing CLI fixtures and real reducer/emitter. No provider, network, tmux or paid model run is needed for these focused regressions. No implementation, tests, dependency setup or installation occurs during plan generation. Python operations use UV; if the provisioned environment is unavailable, record the limitation rather than installing anything.
- Task-owned future evidence goes under ./artifacts/ with the actual commands, exit codes, saved contract spans and file inventory. Final whole-plan independent review and archiving belong to the executor, not an additional verification-only task. Issue gates remain future work: uv run pytest, make lint and make verify-sync; do not manufacture a pass or run install/sync to satisfy them.

Start sha: 9406790b0e6e0862ed105c5f6d0d4daf008e1efa
Diff against the start snapshot: diff --git a/tests/swarm/test_e2e_user_guide.py b/tests/swarm/test_e2e_user_guide.py
index ff83ee4b0..1de8fccfa 100644
--- a/tests/swarm/test_e2e_user_guide.py
+++ b/tests/swarm/test_e2e_user_guide.py
@@ -131,6 +131,75 @@ def test_quickstart_lens_bare_review_emits_observability_artifacts(
         assert saved.is_relative_to(out.resolve())
 
 
+@pytest.mark.parametrize("relative", [False, True])
+@pytest.mark.parametrize(
+    "unavailable",
+    ["none", "manifest_path", "state_path", "event_log_jsonl", "event_log_md", "both-logs", "log-directory"],
+)
+def test_fresh_saved_reference_availability(runner, target, tmp_path, monkeypatch, relative, unavailable):
+    """Read real saved YAML and observe availability at real contract emission."""
+    import yaml
+
+    from superclaude.cli.swarm import normalize, reduce
+
+    monkeypatch.chdir(tmp_path)
+    out = tmp_path / "out"
+    paths = {
+        "manifest_path": out / MANIFEST_FILENAME,
+        "state_path": out / SWARM_STATE_FILENAME,
+        "event_log_jsonl": out / EXECUTION_LOG_JSONL_FILENAME,
+        "event_log_md": out / EXECUTION_LOG_MD_FILENAME,
+    }
+    missing = {unavailable} if unavailable in paths else set()
+    if unavailable == "both-logs":
+        missing = {"event_log_jsonl", "event_log_md"}
+    if unavailable == "log-directory":
+        missing = {"event_log_jsonl"}
+    real_normalize, real_emit = normalize.normalize_wave2, reduce.emit_contract
+
+    def normalize_then_remove(*args, **kwargs):
+        workers = real_normalize(*args, **kwargs)
+        for field in missing:
+            paths[field].unlink()
+        if unavailable == "log-directory":
+            paths["event_log_jsonl"].mkdir()
+        return workers
+
+    observations = []
+
+    def observe_emit(contract, directory):
+        available = {field: path.is_file() for field, path in paths.items()}
+        assert available == {field: field not in missing for field in paths}
+        expected = {field: str(path.resolve()) if available[field] else "" for field, path in paths.items()}
+        result = real_emit(contract, directory)
+        saved = yaml.safe_load(result.read_text())["artifacts"]
+        assert {field: saved[field] for field in paths} == expected
+        assert saved["done_sentinel"] == ""
+        observations.append({"available": available, "artifacts": saved})
+        (tmp_path / "reference-boundary.json").write_text(json.dumps(observations, indent=2))
+        return result
+
+    monkeypatch.setattr(normalize, "normalize_wave2", normalize_then_remove)
+    monkeypatch.setattr(reduce, "emit_contract", observe_emit)
+    result = _run(runner, "run", "--lens", "bare-review", "--target", str(target), "--output", "out" if relative else str(out), "--transport", "stub")
+    assert result.exit_code == EXIT_OK, (result.output, result.exception)
+    assert len(observations) == 1
+    saved = yaml.safe_load((out / RESULT_CONTRACT_FILENAME).read_text())["artifacts"]
+    assert saved == observations[0]["artifacts"]
+    for field, path in paths.items():
+        if field not in missing:
+            reference = Path(saved[field])
+            assert reference == path.resolve()
+            assert reference.is_absolute() and reference.is_file()
+            assert reference.is_relative_to(out.resolve())
+    # Terminal persistence may recreate state, but must not rewrite its captured reference.
+    assert json.loads(paths["state_path"].read_text())["state"] == "terminal"
+    if "manifest_path" in missing:
+        assert not paths["manifest_path"].exists()
+    for field in ("event_log_jsonl", "event_log_md"):
+        assert paths[field].is_file() is (field not in missing)
+
+
 def test_quickstart_emits_done_sentinel(runner, target, tmp_path):
     """A completed default run publishes the marker after its result and state."""
     out = tmp_path / "out"
diff --git a/tests/swarm/test_resume_context.py b/tests/swarm/test_resume_context.py
index e7faf9b41..2fa16cbca 100644
--- a/tests/swarm/test_resume_context.py
+++ b/tests/swarm/test_resume_context.py
@@ -728,3 +728,177 @@ def test_partial_resume_keeps_accepted_normalization_provenance(
     assert resumed["target"] == fresh["target"]
     assert {name: (output / name).read_bytes() for name in preserved} == preserved
     assert (output / "manifest.json").read_bytes() == manifest_before
+
+
+@pytest.mark.parametrize("mode", ["completed", "repeated", "partial"])
+@pytest.mark.parametrize("relative", [False, True])
+@pytest.mark.parametrize(
+    "unavailable",
+    ["none", "manifest_path", "state_path", "event_log_jsonl", "event_log_md", "both-logs", "log-directory"],
+)
+def test_resume_saved_reference_availability(tmp_path, monkeypatch, mode, relative, unavailable):
+    from superclaude.cli.swarm import commands, dispatch, normalize, reduce
+
+    output, _, fresh = _fresh(tmp_path, monkeypatch)
+    if mode == "repeated":
+        _resume(output, monkeypatch)
+    manifest_before = (output / "manifest.json").read_bytes()
+    paths = {
+        "manifest_path": output / "manifest.json",
+        "state_path": output / ".swarm-state.json",
+        "event_log_jsonl": output / "execution-log.jsonl",
+        "event_log_md": output / "execution-log.md",
+    }
+    missing = {unavailable} if unavailable in paths else set()
+    if unavailable == "both-logs":
+        missing = {"event_log_jsonl", "event_log_md"}
+    if unavailable == "log-directory":
+        missing = {"event_log_jsonl"}
+    logs_before = {field: paths[field].read_bytes() for field in ("event_log_jsonl", "event_log_md")}
+    if mode == "partial":
+        meta = next(p for p in output.glob("*.meta.json") if "-01-" in p.name)
+        payload = json.loads(meta.read_text())
+        payload["status"] = "timeout"
+        meta.write_text(json.dumps(payload))
+    preserved = {
+        p.name: p.read_bytes()
+        for p in output.iterdir()
+        if p.name.endswith((".raw.md", ".final.md", ".meta.json"))
+        and "-01-" not in p.name
+    }
+    real_state, real_dispatch = commands._write_swarm_state, dispatch.dispatch_wave1
+    real_normalize, real_emit = normalize.normalize_wave2, reduce.emit_contract
+    calls, observations = [], []
+
+    def unavailable_now():
+        assert not (output / "done.json").exists()
+        assert json.loads(paths["state_path"].read_text())["state"] == "dispatching"
+        for field in missing:
+            paths[field].unlink()
+        if unavailable == "log-directory":
+            paths["event_log_jsonl"].mkdir()
+
+    def state(root, value, job_id):
+        real_state(root, value, job_id)
+        if value == "dispatching" and mode != "partial":
+            unavailable_now()
+
+    def workers(*args, **kwargs):
+        assert mode == "partial", "completed resume must not redispatch"
+        assert kwargs["logger"] is None
+        calls.append(True)
+        return real_dispatch(*args, **kwargs)
+
+    def normalized(*args, **kwargs):
+        workers = real_normalize(*args, **kwargs)
+        unavailable_now()
+        return workers
+
+    def observe_emit(contract, directory):
+        available = {field: path.is_file() for field, path in paths.items()}
+        assert available == {field: field not in missing for field in paths}
+        expected = {field: str(path.resolve()) if available[field] else "" for field, path in paths.items()}
+        result = real_emit(contract, directory)
+        saved = yaml.safe_load(result.read_text())["artifacts"]
+        assert {field: saved[field] for field in paths} == expected
+        assert saved["done_sentinel"] == ""
+        observations.append({"available": available, "artifacts": saved})
+        (tmp_path / "reference-boundary.json").write_text(json.dumps(observations, indent=2))
+        return result
+
+    def forbidden(*args, **kwargs):
+        pytest.fail("resume must not consult live lens state")
+
+    monkeypatch.setattr(preflight_mod, "resolve_lens", forbidden)
+    monkeypatch.setattr(commands, "_write_swarm_state", state)
+    monkeypatch.setattr(dispatch, "dispatch_wave1", workers)
+    monkeypatch.setattr(normalize, "normalize_wave2", normalized)
+    monkeypatch.setattr(reduce, "emit_contract", observe_emit)
+    monkeypatch.chdir(tmp_path)
+    result = CliRunner().invoke(run_cmd, ["--resume", "stored-context", "--output", "out" if relative else str(output)])
+    assert result.exit_code == 0, (result.output, result.exception)
+    assert len(observations) == 1
+    assert len(calls) == (1 if mode == "partial" else 0)
+    saved = yaml.safe_load((output / "return-contract.yaml").read_text())
+    assert saved["artifacts"] == observations[0]["artifacts"]
+    assert {field: saved[field] for field in CONTEXT_FIELDS} == {field: fresh[field] for field in CONTEXT_FIELDS}
+    assert [worker["index"] for worker in saved["output_files"]] == [0, 1, 2]
+    assert {name: (output / name).read_bytes() for name in preserved} == preserved
+    if "manifest_path" not in missing:
+        assert paths["manifest_path"].read_bytes() == manifest_before
+    else:
+        assert not paths["manifest_path"].exists()
+    assert json.loads(paths["state_path"].read_text())["state"] == "terminal"
+    for field, path in paths.items():
+        if field not in missing:
+            reference = Path(saved["artifacts"][field])
+            assert reference == path.resolve()
+            assert reference.is_absolute() and reference.is_file()
+            assert reference.is_relative_to(output.resolve())
+    for field, body in logs_before.items():
+        if field not in missing:
+            assert paths[field].read_bytes() == body
+        else:
+            assert not paths[field].is_file()
+            assert paths[field].is_dir() is (unavailable == "log-directory")
+
+
+@pytest.mark.parametrize("log_case", ["missing", "escape", "in-root"])
+def test_partial_resume_log_confinement_at_capture(tmp_path, monkeypatch, log_case):
+    from superclaude.cli.swarm import dispatch, normalize
+    from superclaude.cli.swarm.state import OutputConfinementError
+
+    output, _, _ = _fresh(tmp_path, monkeypatch)
+    meta = next(p for p in output.glob("*.meta.json") if "-01-" in p.name)
+    data = json.loads(meta.read_text())
+    data["status"] = "timeout"
+    meta.write_text(json.dumps(data))
+    prior_contract = (output / "return-contract.yaml").read_bytes()
+    completed = {p.name: p.read_bytes() for p in output.iterdir() if p.name.endswith((".raw.md", ".meta.json", ".final.md")) and "-01-" not in p.name}
+    outside = tmp_path / "outside"
+    outside.mkdir()
+    outside_file = outside / "inert.jsonl"
+    outside_file.write_text("inert outside file\n")
+    real_dispatch, real_normalize = dispatch.dispatch_wave1, normalize.normalize_wave2
+    calls = []
+
+    def workers(*args, **kwargs):
+        assert kwargs["logger"] is None
+        calls.append(True)
+        return real_dispatch(*args, **kwargs)
+
+    def normalized(*args, **kwargs):
+        workers = real_normalize(*args, **kwargs)
+        assert not (output / "done.json").exists()
+        assert json.loads((output / ".swarm-state.json").read_text())["state"] == "dispatching"
+        log = output / "execution-log.jsonl"
+        if log_case != "in-root":
+            log.unlink()
+        if log_case == "escape":
+            log.symlink_to(outside_file)
+        return workers
+
+    monkeypatch.setattr(dispatch, "dispatch_wave1", workers)
+    monkeypatch.setattr(normalize, "normalize_wave2", normalized)
+    result = CliRunner().invoke(run_cmd, ["--resume", "stored-context", "--output", str(output)])
+    state = json.loads((output / ".swarm-state.json").read_text())["state"]
+    (tmp_path / "confinement-boundary.json").write_text(json.dumps({"log_case": log_case, "exit_code": result.exit_code, "exception": type(result.exception).__name__, "state": state, "marker": (output / "done.json").exists(), "contract_unchanged": (output / "return-contract.yaml").read_bytes() == prior_contract}, indent=2))
+    assert calls == [True]
+    assert outside_file.read_text() == "inert outside file\n"
+    assert {name: (output / name).read_bytes() for name in completed} == completed
+    if log_case == "escape":
+        assert result.exit_code != 0
+        assert isinstance(result.exception, OutputConfinementError)
+        assert (output / "return-contract.yaml").read_bytes() == prior_contract
+        assert state == "dispatching"
+        assert not (output / "done.json").exists()
+    else:
+        assert result.exit_code == 0, (result.output, result.exception)
+        saved = yaml.safe_load((output / "return-contract.yaml").read_text())
+        expected = "" if log_case == "missing" else str((output / "execution-log.jsonl").resolve())
+        assert saved["artifacts"]["event_log_jsonl"] == expected
+        assert saved["artifacts"]["done_sentinel"] == ""
+        assert state == "terminal"
+        assert (output / "done.json").is_file()
+        if log_case == "missing":
+            assert not (output / "execution-log.jsonl").exists()

New file .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:
# Task 3: per-field availability and confinement at real CLI emission
# Structure: commands, exit codes, boundary observations and matrix (plan Task 3).
# Fixtures use real dispatch/normalization/reduction/emission with inert transports. All removals and symlinks are confined to fresh pytest directories, never historical evidence.

Command: uv run --offline --no-project --no-managed-python --python /opt/uv/tools/superclaude/bin/python /opt/uv/tools/superclaude/bin/pytest tests/swarm/test_e2e_user_guide.py::test_fresh_saved_reference_availability tests/swarm/test_resume_context.py::test_resume_saved_reference_availability tests/swarm/test_resume_context.py::test_partial_resume_log_confinement_at_capture -o pythonpath=src -o addopts= -q --tb=short --basetemp /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability
...........................................................                                                      [100%]
59 passed in 4.46s
Exit code: 0

Resource restoration: sha256sum --quiet -c artifacts/resource-before.sha256 exited 0; all tracked source/resource bytes unchanged by these serial fixtures. Focused ruff check exited 0.

Import/resource check: PYTHONPATH="$PWD/src" uv run --offline --no-project --no-managed-python --python /opt/uv/tools/superclaude/bin/python python -c <commands/lenses path checks> exited 0. commands.py, lenses/bare_review.py and templates/bare-review-output.md all resolved inside this checkout src/. No dependency resync, install or Python download occurred.

Formatting extra: uv run --offline --no-project --no-managed-python --python /opt/uv/tools/superclaude/bin/python ruff format --check tests/swarm/test_e2e_user_guide.py tests/swarm/test_resume_context.py exited 1 (two files would be reformatted). This was read-only; no formatter or broad format target was applied. Ruff check itself passed.

Per-case availability matrix and boundary observations (generated from retained snapshots):
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava0/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava1/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava10/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava10/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava10/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava11/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava11/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava11/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava12/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava13/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava2/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava3/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava4/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava5/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava6/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava7/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava8/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava9/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av0/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av1/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av10/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av11/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av12/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av13/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av14/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av15/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av16/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av17/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av18/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av19/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av2/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av20/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av21/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av22/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av23/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av24/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av25/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av26/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av27/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av28/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av29/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av3/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av30/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av30/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av30/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av31/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av31/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av31/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av32/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av32/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av32/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av33/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av33/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av33/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av34/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av34/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av34/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av35/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av35/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av35/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av36/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av37/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av38/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av39/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av4/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av40/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av41/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av5/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av6/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av7/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av8/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_resume_saved_reference_av9/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/execution-log.md","done_sentinel":""}}]}
{"observation":"artifacts/reference-availability/test_partial_resume_log_confin0/confinement-boundary.json","boundary":{"log_case":"missing","exit_code":0,"exception":"NoneType","state":"terminal","marker":true,"contract_unchanged":false}}
{"observation":"artifacts/reference-availability/test_partial_resume_log_confin1/confinement-boundary.json","boundary":{"log_case":"escape","exit_code":1,"exception":"OutputConfinementError","state":"dispatching","marker":false,"contract_unchanged":true}}
{"observation":"artifacts/reference-availability/test_partial_resume_log_confin2/confinement-boundary.json","boundary":{"log_case":"in-root","exit_code":0,"exception":"NoneType","state":"terminal","marker":true,"contract_unchanged":false}}

New file .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:
[
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava0/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava1/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava10/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava10/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava10/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava11/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava11/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava11/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava12/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava13/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava2/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": false,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava3/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": false,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava4/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": false,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/manifest.json",
          "state_path": "",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava5/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": false,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/manifest.json",
          "state_path": "",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava6/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava7/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava8/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/execution-log.jsonl",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava9/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/execution-log.jsonl",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av0/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av1/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av10/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": false,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av11/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": false,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av12/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": false,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/manifest.json",
          "state_path": "",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av13/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": false,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/manifest.json",
          "state_path": "",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av14/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": false,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/manifest.json",
          "state_path": "",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av15/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": false,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/manifest.json",
          "state_path": "",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av16/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": false,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/manifest.json",
          "state_path": "",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av17/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": false,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/manifest.json",
          "state_path": "",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av18/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av19/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av2/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av20/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av21/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av22/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av23/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av24/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/execution-log.jsonl",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av25/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/execution-log.jsonl",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av26/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/execution-log.jsonl",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av27/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/execution-log.jsonl",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av28/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/execution-log.jsonl",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av29/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/execution-log.jsonl",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av3/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av30/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av30/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av30/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av31/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av31/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av31/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av32/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av32/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av32/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av33/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av33/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av33/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av34/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av34/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av34/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av35/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": false
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av35/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av35/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av36/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av37/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av38/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av39/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av4/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av40/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av41/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": false,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/.swarm-state.json",
          "event_log_jsonl": "",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av5/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": true,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/manifest.json",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av6/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": false,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av7/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": false,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av8/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": false,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_resume_saved_reference_av9/reference-boundary.json",
    "boundary": [
      {
        "available": {
          "manifest_path": false,
          "state_path": true,
          "event_log_jsonl": true,
          "event_log_md": true
        },
        "artifacts": {
          "manifest_path": "",
          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/.swarm-state.json",
          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/execution-log.jsonl",
          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/execution-log.md",
          "done_sentinel": ""
        }
      }
    ]
  },
  {
    "observation": "artifacts/reference-availability/test_partial_resume_log_confin0/confinement-boundary.json",
    "boundary": {
      "log_case": "missing",
      "exit_code": 0,
      "exception": "NoneType",
      "state": "terminal",
      "marker": true,
      "contract_unchanged": false
    }
  },
  {
    "observation": "artifacts/reference-availability/test_partial_resume_log_confin1/confinement-boundary.json",
    "boundary": {
      "log_case": "escape",
      "exit_code": 1,
      "exception": "OutputConfinementError",
      "state": "dispatching",
      "marker": false,
      "contract_unchanged": true
    }
  },
  {
    "observation": "artifacts/reference-availability/test_partial_resume_log_confin2/confinement-boundary.json",
    "boundary": {
      "log_case": "in-root",
      "exit_code": 0,
      "exception": "NoneType",
      "state": "terminal",
      "marker": true,
      "contract_unchanged": false
    }
  }
]

New file .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-inventory.json:
[
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava0/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava1/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava10/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava11/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava12/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava13/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava2/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava3/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava4/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava5/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava6/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava7/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava8/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava9/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_partial_resume_log_confin0/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_partial_resume_log_confin1/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_partial_resume_log_confin2/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av0/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av1/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av10/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av11/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av12/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av13/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av14/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av15/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av16/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av17/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av18/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av19/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av2/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av20/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av21/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av22/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av23/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av24/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av25/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av26/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av27/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av28/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av29/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av3/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av30/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av31/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av32/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av33/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av34/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av35/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av36/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av37/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av38/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av39/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av4/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av40/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av41/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av5/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "manifest.json",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av6/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av7/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av8/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "merged.md",
      "return-contract.yaml"
    ]
  },
  {
    "contract": "artifacts/reference-availability/test_resume_saved_reference_av9/out/return-contract.yaml",
    "siblings": [
      ".swarm-state.json",
      "bare-review-00-lens-default-model-0.final.md",
      "bare-review-00-lens-default-model-0.meta.json",
      "bare-review-00-lens-default-model-0.raw.md",
      "bare-review-01-lens-default-model-0.final.md",
      "bare-review-01-lens-default-model-0.meta.json",
      "bare-review-01-lens-default-model-0.raw.md",
      "bare-review-02-lens-default-model-0.final.md",
      "bare-review-02-lens-default-model-0.meta.json",
      "bare-review-02-lens-default-model-0.raw.md",
      "done.json",
      "execution-log.jsonl",
      "execution-log.md",
      "merged.md",
      "return-contract.yaml"
    ]
  }
]

Codegraph context
index_state: fresh
checked_at: 2026-12-08T17:23:36Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1162
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1162
call codegraph only when index_state: fresh, never to widen scope
Q2b: source call sites were traced directly. The new helper has two callers, both inside commands.py. Reducer signature/defaults remain unchanged; reflect/ensemble.py is an out-of-scope existing caller. Changed-file graph rows are leads only.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-inventory.json b/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-inventory.json
deleted file mode 100644
index 5cb711df2..000000000
--- a/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-inventory.json
+++ /dev/null
@@ -1,1191 +0,0 @@
-[
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava0/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava1/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava10/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava11/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava12/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava13/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava2/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava3/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava4/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava5/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava6/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava7/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava8/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_fresh_saved_reference_ava9/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_partial_resume_log_confin0/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_partial_resume_log_confin1/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_partial_resume_log_confin2/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av0/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av1/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av10/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av11/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av12/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av13/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av14/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av15/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av16/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av17/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av18/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av19/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av2/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av20/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av21/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av22/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av23/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av24/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av25/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av26/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av27/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av28/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av29/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av3/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av30/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av31/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av32/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av33/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av34/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av35/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av36/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av37/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av38/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av39/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av4/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av40/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av41/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av5/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "manifest.json",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av6/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av7/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av8/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  },
-  {
-    "contract": "artifacts/reference-availability/test_resume_saved_reference_av9/out/return-contract.yaml",
-    "siblings": [
-      ".swarm-state.json",
-      "bare-review-00-lens-default-model-0.final.md",
-      "bare-review-00-lens-default-model-0.meta.json",
-      "bare-review-00-lens-default-model-0.raw.md",
-      "bare-review-01-lens-default-model-0.final.md",
-      "bare-review-01-lens-default-model-0.meta.json",
-      "bare-review-01-lens-default-model-0.raw.md",
-      "bare-review-02-lens-default-model-0.final.md",
-      "bare-review-02-lens-default-model-0.meta.json",
-      "bare-review-02-lens-default-model-0.raw.md",
-      "done.json",
-      "execution-log.jsonl",
-      "execution-log.md",
-      "merged.md",
-      "return-contract.yaml"
-    ]
-  }
-]
diff --git a/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json b/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json
deleted file mode 100644
index 00485cad7..000000000
--- a/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json
+++ /dev/null
@@ -1,1155 +0,0 @@
-[
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava0/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava1/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava10/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava10/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava10/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava11/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava11/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava11/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava12/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava13/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava2/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": false,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava3/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": false,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava4/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": false,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/manifest.json",
-          "state_path": "",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava5/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": false,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/manifest.json",
-          "state_path": "",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava6/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava7/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava8/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/execution-log.jsonl",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava9/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/execution-log.jsonl",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av0/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av1/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av10/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": false,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av11/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": false,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av12/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": false,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/manifest.json",
-          "state_path": "",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av13/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": false,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/manifest.json",
-          "state_path": "",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av14/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": false,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/manifest.json",
-          "state_path": "",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av15/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": false,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/manifest.json",
-          "state_path": "",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av16/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": false,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/manifest.json",
-          "state_path": "",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av17/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": false,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/manifest.json",
-          "state_path": "",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av18/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av19/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av2/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av20/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av21/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av22/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av23/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av24/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/execution-log.jsonl",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av25/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/execution-log.jsonl",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av26/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/execution-log.jsonl",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av27/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/execution-log.jsonl",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av28/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/execution-log.jsonl",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av29/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/execution-log.jsonl",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av3/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av30/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av30/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av30/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av31/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av31/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av31/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av32/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av32/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av32/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av33/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av33/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av33/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av34/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av34/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av34/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av35/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": false
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av35/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av35/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av36/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av37/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av38/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av39/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av4/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av40/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av41/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": false,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/.swarm-state.json",
-          "event_log_jsonl": "",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av5/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": true,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/manifest.json",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av6/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": false,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av7/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": false,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av8/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": false,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_resume_saved_reference_av9/reference-boundary.json",
-    "boundary": [
-      {
-        "available": {
-          "manifest_path": false,
-          "state_path": true,
-          "event_log_jsonl": true,
-          "event_log_md": true
-        },
-        "artifacts": {
-          "manifest_path": "",
-          "state_path": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/.swarm-state.json",
-          "event_log_jsonl": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/execution-log.jsonl",
-          "event_log_md": "/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/execution-log.md",
-          "done_sentinel": ""
-        }
-      }
-    ]
-  },
-  {
-    "observation": "artifacts/reference-availability/test_partial_resume_log_confin0/confinement-boundary.json",
-    "boundary": {
-      "log_case": "missing",
-      "exit_code": 0,
-      "exception": "NoneType",
-      "state": "terminal",
-      "marker": true,
-      "contract_unchanged": false
-    }
-  },
-  {
-    "observation": "artifacts/reference-availability/test_partial_resume_log_confin1/confinement-boundary.json",
-    "boundary": {
-      "log_case": "escape",
-      "exit_code": 1,
-      "exception": "OutputConfinementError",
-      "state": "dispatching",
-      "marker": false,
-      "contract_unchanged": true
-    }
-  },
-  {
-    "observation": "artifacts/reference-availability/test_partial_resume_log_confin2/confinement-boundary.json",
-    "boundary": {
-      "log_case": "in-root",
-      "exit_code": 0,
-      "exception": "NoneType",
-      "state": "terminal",
-      "marker": true,
-      "contract_unchanged": false
-    }
-  }
-]
diff --git a/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log b/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log
deleted file mode 100644
index 01f2b88b8..000000000
--- a/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log
+++ /dev/null
@@ -1,10 +0,0 @@
-# Task 3: per-field availability and confinement at real CLI emission
-# Structure: commands, exit codes, boundary observations and matrix (plan Task 3).
-# Fixtures use real dispatch/normalization/reduction/emission with inert transports. All removals and symlinks are confined to fresh pytest directories, never historical evidence.
-
-Command: uv run --offline --no-project --no-managed-python --python /opt/uv/tools/superclaude/bin/python /opt/uv/tools/superclaude/bin/pytest tests/swarm/test_e2e_user_guide.py::test_fresh_saved_reference_availability tests/swarm/test_resume_context.py::test_resume_saved_reference_availability tests/swarm/test_resume_context.py::test_partial_resume_log_confinement_at_capture -o pythonpath=src -o addopts= -q --tb=short --basetemp /home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability
-...........................................................                                                      [100%]
-59 passed in 4.46s
-Exit code: 0
-
-Resource restoration: sha256sum --quiet -c artifacts/resource-before.sha256 exited 0; all tracked source/resource bytes unchanged by these serial fixtures. Focused ruff check exited 0.

Earlier blocking findings of this start (empty on the first review): F3.1 sev=blocking trigger=B1 ac=T3.AC5 at=artifacts/reference-availability.log:2 anchor="Save commands, results, boundary observations and the per-field availability matrix in ./artifacts/reference-availability.log" chk=y,n,n,n family=required-evidence-location fix=Append the retained boundary observations and per-field availability matrix to reference-availability.log, keeping the existing snapshots and separate JSON evidence intact. first=A1 origin=new: The entire log contains only its heading, the test command, aggregate results and a restoration/lint note. Boundary observations and the availability matrix are saved separately, not in the AC's expressly named log; the log does not even identify those separate evidence files. This is an evidence-packaging omission, not a failure of the covered CLI behavior.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:17:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava0/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava0/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:18:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava1/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava1/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:19:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava10/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava10/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava10/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:20:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava11/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava11/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava11/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:21:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava12/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava12/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:22:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava13/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava13/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:23:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava2/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava2/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:24:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava3/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava3/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:25:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava4/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava4/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:26:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava5/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava5/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:27:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava6/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava6/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:28:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava7/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava7/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:29:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava8/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava8/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:30:{"observation":"artifacts/reference-availability/test_fresh_saved_reference_ava9/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_fresh_saved_reference_ava9/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:31:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av0/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av0/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:32:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av1/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av1/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:33:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av10/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av10/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:34:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av11/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av11/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:35:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av12/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av12/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:36:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av13/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av13/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:37:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av14/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av14/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:38:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av15/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av15/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:39:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av16/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av16/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:40:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av17/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":false,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/manifest.json","state_path":"","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av17/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:41:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av18/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av18/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:42:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av19/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av19/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:43:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av2/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av2/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:44:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av20/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av20/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:45:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av21/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av21/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:46:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av22/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av22/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:47:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av23/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av23/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:48:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av24/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av24/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:49:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av25/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av25/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:50:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av26/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av26/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:51:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av27/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av27/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:52:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av28/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av28/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:53:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av29/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av29/out/execution-log.jsonl","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:54:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av3/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av3/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:55:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av30/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av30/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av30/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:56:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av31/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av31/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av31/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:57:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av32/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av32/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av32/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:58:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av33/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av33/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av33/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:59:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av34/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av34/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av34/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:60:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av35/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":false},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av35/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av35/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:61:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av36/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av36/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:62:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av37/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av37/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:63:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av38/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av38/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:64:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av39/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av39/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:65:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av4/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av4/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:66:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av40/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av40/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:67:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av41/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":false,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/.swarm-state.json","event_log_jsonl":"","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av41/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:68:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av5/reference-boundary.json","boundary":[{"available":{"manifest_path":true,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/manifest.json","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av5/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:69:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av6/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av6/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:70:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av7/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av7/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:71:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av8/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av8/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:72:{"observation":"artifacts/reference-availability/test_resume_saved_reference_av9/reference-boundary.json","boundary":[{"available":{"manifest_path":false,"state_path":true,"event_log_jsonl":true,"event_log_md":true},"artifacts":{"manifest_path":"","state_path":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/.swarm-state.json","event_log_jsonl":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/execution-log.jsonl","event_log_md":"/home/coder/workspaces/worktrees/IronClaude/issue-1162/.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability/test_resume_saved_reference_av9/out/execution-log.md","done_sentinel":""}}]}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:73:{"observation":"artifacts/reference-availability/test_partial_resume_log_confin0/confinement-boundary.json","boundary":{"log_case":"missing","exit_code":0,"exception":"NoneType","state":"terminal","marker":true,"contract_unchanged":false}}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:74:{"observation":"artifacts/reference-availability/test_partial_resume_log_confin1/confinement-boundary.json","boundary":{"log_case":"escape","exit_code":1,"exception":"OutputConfinementError","state":"dispatching","marker":false,"contract_unchanged":true}}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability.log:75:{"observation":"artifacts/reference-availability/test_partial_resume_log_confin2/confinement-boundary.json","boundary":{"log_case":"in-root","exit_code":0,"exception":"NoneType","state":"terminal","marker":true,"contract_unchanged":false}}
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:3:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava0/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:23:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava1/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:43:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava10/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:63:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava11/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:83:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava12/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:103:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava13/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:123:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava2/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:143:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava3/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:163:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava4/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:183:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava5/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:203:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava6/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:223:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava7/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:243:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava8/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:263:    "observation": "artifacts/reference-availability/test_fresh_saved_reference_ava9/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:283:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av0/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:303:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av1/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:323:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av10/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:343:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av11/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:363:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av12/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:383:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av13/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:403:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av14/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:423:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av15/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:443:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av16/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:463:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av17/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:483:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av18/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:503:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av19/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:523:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av2/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:543:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av20/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:563:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av21/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:583:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av22/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:603:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av23/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:623:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av24/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:643:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av25/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:663:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av26/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:683:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av27/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:703:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av28/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:723:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av29/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:743:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av3/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:763:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av30/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:783:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av31/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:803:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av32/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:823:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av33/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:843:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av34/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:863:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av35/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:883:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av36/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:903:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av37/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:923:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av38/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:943:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av39/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:963:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av4/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:983:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av40/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:1003:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av41/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:1023:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av5/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:1043:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av6/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:1063:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av7/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:1083:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av8/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:1103:    "observation": "artifacts/reference-availability/test_resume_saved_reference_av9/reference-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:1123:    "observation": "artifacts/reference-availability/test_partial_resume_log_confin0/confinement-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:1134:    "observation": "artifacts/reference-availability/test_partial_resume_log_confin1/confinement-boundary.json",
.dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-availability-matrix.json:1145:    "observation": "artifacts/reference-availability/test_partial_resume_log_confin2/confinement-boundary.json",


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
