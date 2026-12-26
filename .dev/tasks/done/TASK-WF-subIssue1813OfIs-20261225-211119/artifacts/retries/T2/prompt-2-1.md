6c9236c7f48b6b64cc6478e0d7ec8d51834ee4c9
Review one task for spec compliance.

Task brief: 
## Task 2: Use the job file's output folder, and refuse a run that has none

Depends on: Task 1

In `run_cmd` (`src/superclaude/cli/swarm/commands.py`, definition at line 1675). Source: section D4, design decision items 1, 2 and 9; sub-issue items 1 and 2; finding C-0388.

- The folder is worked out once: the `--output` value, else `output.dir` of the job (today lines 1938 to 1941, the value `claim_output`). Move this above the background branch (line 1913). The job is already read at that point (`_resolve_input_mode`, line 1802) and the `--output` value is already copied into it (lines 1832 to 1833). A lens run (`--lens`) starts with an empty `output.dir` (line 977), so without `--output` it is refused too.
- One check, after the last option block (the `--label` block, lines 1900 to 1904) and before the background branch: when `output.dir` of the job, into which the `--output` value has already been copied (lines 1832 to 1833, Review 2 finding F10), is missing, not a string, or all blank, print one message that names both `--output` and `output.dir` and exit with `EXIT_USAGE` (2). The value is trimmed only for this test; a valid name keeps its spaces.
- Pass the worked-out folder to `run_preflight` as `output_dir` (line 1946 passes the flag alone today), so a job file with `output.dir` and no `--output` gets its job record, logs, state, result files and completion file.
- Finding M9: `--output` cannot name an existing file (the option refuses it, lines 1546 to 1549), but `output.dir` of a job file can, and the job record writer then fails while creating the folder (`src/superclaude/cli/swarm/preflight.py` line 1529). `run_cmd` catches `OSError` around the `run_preflight` call (lines 1943 to 1948), prints one message that names the folder and the error, and exits with `EXIT_INVALID` (1). No Python error trace reaches the user.
- In `src/superclaude/cli/swarm/preflight.py`, `emit_env_missing_contract` (line 1075): replace the strip of `job.output.dir` by a blank test, so the folder name is used unchanged.
- `_launch_detached_run` (line 1304) keeps its own folder message (lines 1346 to 1357) as a second line of defence; the new check runs first for a background run, so nothing is staged and no session is started.

Write the tests first, in `tests/swarm/test_swarm_run_inputs.py`.

- A job-file run and a stdin run (`--stdin`) that name `output.dir` and pass no `--output`, stub transport: `manifest.json`, the state file, the per-worker files, `return-contract.yaml` and `done.json` are in that folder. Fails today (nothing is written).
- No folder at all, and an all-blank `output.dir` (`"   "`): exit 2, the message names `--output` and `output.dir`, `dispatch_wave1` is not called. Parametrized over `stub` and `openai_compat`, and over a normal run and a background run. The background cases replace the tmux launcher `launch_detached`, the way `_patch_launch` in `tests/swarm/test_tmux_detached.py` (lines 517 to 529) does, and not the command's own `_launch_detached_run` (finding N1); the replaced launcher must not be called. The normal-run cases and the background case with an all-blank folder fail today (the background message at line 1350 tests only for an empty value). The background case with no folder at all passes today (exit 2 from that message): it is its own test case and is named as passing in the fail log.
- A folder name with a space at its start and end, given in `output.dir` with no `--output`: the files are written in the folder of exactly that name. Fails today (nothing is written).
- Finding M9: `output.dir` names an existing file, no `--output`, stub transport: exit 1, the message names that path, the output holds no `Traceback`, `dispatch_wave1` is not called and the file is unchanged. Fails today in a different way (the run dispatches and writes nothing); the fail log says so.

Existing pin that changes (rule R4): the `no-output` case of `test_completion_not_fabricated_without_terminal_reduction` (`tests/swarm/test_commands_run.py` line 1039). Its job file names a folder; the case must also empty `output.dir` and then expects exit 2 and no `done.json`.

Acceptance criteria:
- [T2.AC1] The new tests fail before the change (`./artifacts/t2-fail.log`) and pass after it (`./artifacts/t2-pass.log`), together with `tests/swarm/test_swarm_run_inputs.py`, `tests/swarm/test_commands_run.py` and `tests/swarm/test_tmux_detached.py`.
- [T2.AC2] Every other test that runs `swarm run` without any folder and expected a dispatch is listed in `./artifacts/pr-notes.md` with its change; none is deleted.
- [T2.AC3] The `--resume` path (which requires `--output` already) is unchanged.
- [T2.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1675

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

Start sha: 6c9236c7f48b6b64cc6478e0d7ec8d51834ee4c9
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 84d5ca4a2..282750b8a 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -1926,6 +1926,21 @@ def run_cmd(
             "caller_label"
         ] = label
 
+    # A run needs a place for its results before any model is called: the
+    # --output value (already copied into the job above), else the job's
+    # output.dir. Trimmed only for this test; a valid name keeps its spaces.
+    output_section = spec_dict.get("output")
+    run_output_dir = (
+        output_section.get("dir") if isinstance(output_section, dict) else None
+    )
+    if not isinstance(run_output_dir, str) or not run_output_dir.strip():
+        click.echo(
+            "swarm run: no output folder; pass --output <dir> or set "
+            "output.dir in the job file",
+            err=True,
+        )
+        raise click.exceptions.Exit(EXIT_USAGE)
+
     # T07.11 / FR-014 -- detached branch. It sits below the option blocks
     # above, so the staged snapshot holds the same effective spec as an
     # inline run (overrides, --reviewers, --target-line-cap, --timeout-sec,
@@ -1958,15 +1973,11 @@ def run_cmd(
 
     # Acquire before preflight can create a manifest or failure contract. Click's
     # resource stack releases on every exit, after the TUI worker is joined.
-    output_section = spec_dict.get("output", {}) or {}
-    claim_output = output_dir or (
-        output_section.get("dir") if isinstance(output_section, dict) else None
-    )
-    click.get_current_context().with_resource(_claim_active_output(claim_output))
+    click.get_current_context().with_resource(_claim_active_output(run_output_dir))
     try:
         preflight_result = run_preflight(
             spec_dict,
-            output_dir=output_dir,
+            output_dir=run_output_dir,
             auto_inject_guard=auto_inject_guard,
         )
     except PreflightError as err:
@@ -1975,6 +1986,13 @@ def run_cmd(
             env_missing_contract_path=err.env_missing_contract_path,
         )
         raise click.exceptions.Exit(EXIT_INVALID)
+    except OSError as err:
+        # output.dir of a job file can name an existing file (--output cannot).
+        click.echo(
+            f"swarm run: cannot use output folder {run_output_dir}: {err}",
+            err=True,
+        )
+        raise click.exceptions.Exit(EXIT_INVALID)
 
     # Wave 1 -- dispatch. The transport selector is the resolved
     # JobSpec ``transport.kind``; T03.05 / T03.07 land the concrete
@@ -1989,10 +2007,10 @@ def run_cmd(
     # side-by-side. The two files are siblings of ``manifest.json``
     # inside ``--output``; preflight has already mkdir'd the directory.
     logger: Optional["Logger"] = None
-    # F-P3-3 -- the output root for the durable ``.swarm-state.json``. Set
-    # only when an ``--output`` directory is in play (same gate as the
-    # manifest / logger); ``None`` for the spec-only smoke path that runs
-    # without a materialised output directory.
+    # F-P3-3 -- the output root for the durable ``.swarm-state.json``: the
+    # folder of the job record (``--output``, else the job's ``output.dir``;
+    # same gate as the manifest / logger). A run without a folder is refused
+    # above, so ``None`` is only the value before the job record is read.
     state_output_dir: Optional[Path] = None
     if preflight_result.manifest_path:
         from superclaude.cli.swarm.logging_ import Logger as _Logger
diff --git a/src/superclaude/cli/swarm/preflight.py b/src/superclaude/cli/swarm/preflight.py
index 8dbfc3d15..3030ac0ce 100644
--- a/src/superclaude/cli/swarm/preflight.py
+++ b/src/superclaude/cli/swarm/preflight.py
@@ -1072,8 +1072,8 @@ def emit_env_missing_contract(
         Never raises -- both branches are recovery-shaped so the
         calling :class:`PreflightError` carries the canonical failure.
     """
-    output_dir = (job.output.dir or "").strip()
-    if not output_dir:
+    output_dir = job.output.dir or ""
+    if not output_dir.strip():
         # Bare abort -- no output.dir means we cannot place the contract
         # without inventing a path the caller never asked for.
         return None
diff --git a/tests/swarm/test_commands_run.py b/tests/swarm/test_commands_run.py
index 0bdbb595c..44f4cbc7f 100644
--- a/tests/swarm/test_commands_run.py
+++ b/tests/swarm/test_commands_run.py
@@ -1045,7 +1045,10 @@ def test_completion_not_fabricated_without_terminal_reduction(
     spec = _runnable_spec(tmp_path)
     out = tmp_path / "out"
     args = [] if branch == "no-output" else ["--output", str(out)]
-    if branch == "no-recipe":
+    if branch == "no-output":
+        # Issue 1765, part 04: a run with no folder at all is refused.
+        spec["output"]["dir"] = ""
+    elif branch == "no-recipe":
         spec["normalization"]["recipe"] = ""
     elif branch == "preflight":
         Path(spec["target"]["path"]).write_text("tiny")
@@ -1060,6 +1063,10 @@ def test_completion_not_fabricated_without_terminal_reduction(
         swarm_group, ["run", str(_write_spec(tmp_path, spec)), *args]
     )
     assert result.exit_code == (
-        EXIT_INVALID if branch in {"preflight", "transport"} else EXIT_OK
+        EXIT_INVALID
+        if branch in {"preflight", "transport"}
+        else EXIT_USAGE
+        if branch == "no-output"
+        else EXIT_OK
     ), result.output
     assert not (out / "done.json").exists()
diff --git a/tests/swarm/test_inv007_empty_pool.py b/tests/swarm/test_inv007_empty_pool.py
index c660ff9e0..8c40cbce6 100644
--- a/tests/swarm/test_inv007_empty_pool.py
+++ b/tests/swarm/test_inv007_empty_pool.py
@@ -266,6 +266,20 @@ def test_emit_env_missing_contract_returns_none_when_output_dir_empty(
     assert list(tmp_path.iterdir()) == []
 
 
+def test_emit_env_missing_contract_keeps_spaces_of_the_folder_name(
+    tmp_path: Path,
+) -> None:
+    # Issue 1765, part 04: the name is tested for blank, never trimmed.
+    spaced = tmp_path / " spaced "
+    contract_path = emit_env_missing_contract(
+        _build_jobspec(str(spaced)), failures=check_empty_pool([])
+    )
+    assert contract_path is not None
+    assert Path(contract_path).parent == spaced.resolve()
+    assert not (tmp_path / "spaced").exists()
+    assert emit_env_missing_contract(_build_jobspec("   ")) is None
+
+
 def test_emit_env_missing_contract_returns_none_when_mkdir_fails(
     tmp_path: Path,
 ) -> None:
diff --git a/tests/swarm/test_swarm_run_inputs.py b/tests/swarm/test_swarm_run_inputs.py
index b82b2e40b..bfa0b055f 100644
--- a/tests/swarm/test_swarm_run_inputs.py
+++ b/tests/swarm/test_swarm_run_inputs.py
@@ -568,3 +568,150 @@ def test_an_unclassified_option_is_named() -> None:
         """Stand-in command with one option no set names."""
 
     assert _misclassified_params(throwaway) == ["brand_new_option"]
+
+
+# ---------------------------------------------------------------------------
+# Issue 1765, part 04 -- a place for the results before any model is called
+# ---------------------------------------------------------------------------
+
+
+def _count_dispatches(monkeypatch: pytest.MonkeyPatch) -> list[Any]:
+    """Replace the worker dispatch by a recorder that must stay empty."""
+    import superclaude.cli.swarm.dispatch as dispatch_mod
+
+    calls: list[Any] = []
+
+    def _recorder(*args: Any, **kwargs: Any) -> list[Any]:
+        calls.append(args)
+        return []
+
+    monkeypatch.setattr(dispatch_mod, "dispatch_wave1", _recorder)
+    return calls
+
+
+def _assert_full_result_set(out: Path) -> None:
+    for name in (
+        "manifest.json",
+        ".swarm-state.json",
+        "return-contract.yaml",
+        "done.json",
+    ):
+        assert (out / name).is_file(), f"{name} missing in {out}"
+    # One raw answer and one normalized (``.final.md``) file per worker.
+    assert len(list(out.glob("bare-review-0*.final.md"))) == 3
+    assert len(list(out.glob("bare-review-0*.md"))) == 6
+
+
+@pytest.mark.parametrize("mode", ["spec-file", "stdin"])
+def test_job_output_dir_without_output_flag_holds_every_result(
+    tmp_path: Path, mode: str
+) -> None:
+    spec = _minimal_runnable_spec(tmp_path)
+    out = Path(spec["output"]["dir"])
+    if mode == "stdin":
+        result = CliRunner().invoke(run_cmd, ["--stdin"], input=json.dumps(spec))
+    else:
+        spec_path = tmp_path / "spec.json"
+        spec_path.write_text(json.dumps(spec), encoding="utf-8")
+        result = CliRunner().invoke(run_cmd, [str(spec_path)])
+    assert result.exit_code == EXIT_OK, result.output
+    _assert_full_result_set(out)
+
+
+def _run_without_folder(
+    tmp_path: Path,
+    monkeypatch: pytest.MonkeyPatch,
+    folder: Any,
+    transport: str,
+    background: bool,
+) -> None:
+    from superclaude.cli.swarm import tmux as swarm_tmux
+
+    monkeypatch.chdir(tmp_path)
+    spec = _minimal_runnable_spec(tmp_path)
+    spec["transport"]["kind"] = transport
+    if folder is None:
+        del spec["output"]["dir"]
+    else:
+        spec["output"]["dir"] = folder
+    spec_path = tmp_path / "spec.json"
+    spec_path.write_text(json.dumps(spec), encoding="utf-8")
+    calls = _count_dispatches(monkeypatch)
+    launches: list[Any] = []
+    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: True)
+    monkeypatch.setattr(
+        swarm_tmux, "launch_detached", lambda *a, **k: launches.append(a)
+    )
+    args = [str(spec_path)] + (["--detached"] if background else [])
+    result = CliRunner().invoke(run_cmd, args)
+    assert result.exit_code == EXIT_USAGE, result.output
+    assert "--output" in result.output and "output.dir" in result.output
+    assert calls == [] and launches == []
+
+
+@pytest.mark.parametrize("transport", ["stub", "openai_compat"])
+@pytest.mark.parametrize("folder", [None, "", "   "])
+def test_normal_run_without_a_folder_is_refused(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, folder: Any, transport: str
+) -> None:
+    _run_without_folder(tmp_path, monkeypatch, folder, transport, background=False)
+
+
+@pytest.mark.parametrize("transport", ["stub", "openai_compat"])
+def test_background_run_with_a_blank_folder_is_refused(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, transport: str
+) -> None:
+    _run_without_folder(tmp_path, monkeypatch, "   ", transport, background=True)
+
+
+@pytest.mark.parametrize("transport", ["stub", "openai_compat"])
+def test_background_run_with_no_folder_at_all_is_refused(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, transport: str
+) -> None:
+    # Refused before this change too, by the background launcher's own message.
+    _run_without_folder(tmp_path, monkeypatch, "", transport, background=True)
+
+
+def test_lens_run_without_output_is_refused(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    calls = _count_dispatches(monkeypatch)
+    result = CliRunner().invoke(
+        run_cmd, ["--lens", "bare-review", "--target", str(_write_target(tmp_path))]
+    )
+    assert result.exit_code == EXIT_USAGE, result.output
+    assert "--output" in result.output and "output.dir" in result.output
+    assert calls == []
+
+
+def test_folder_name_keeps_its_spaces(tmp_path: Path) -> None:
+    spec = _minimal_runnable_spec(tmp_path)
+    out = tmp_path / " spaced "
+    spec["output"]["dir"] = str(out)
+    spec_path = tmp_path / "spec.json"
+    spec_path.write_text(json.dumps(spec), encoding="utf-8")
+    result = CliRunner().invoke(run_cmd, [str(spec_path)])
+    assert result.exit_code == EXIT_OK, result.output
+    _assert_full_result_set(out)
+    assert not (tmp_path / "spaced").exists()
+
+
+def test_output_dir_naming_a_file_is_refused_without_a_trace(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    from superclaude.cli.swarm.commands import EXIT_INVALID
+
+    spec = _minimal_runnable_spec(tmp_path)
+    blocker = tmp_path / "taken"
+    blocker.write_text("not a folder", encoding="utf-8")
+    spec["output"]["dir"] = str(blocker)
+    spec_path = tmp_path / "spec.json"
+    spec_path.write_text(json.dumps(spec), encoding="utf-8")
+    calls = _count_dispatches(monkeypatch)
+    result = CliRunner().invoke(run_cmd, [str(spec_path)])
+    assert result.exit_code == EXIT_INVALID, result.output
+    assert isinstance(result.exception, SystemExit)
+    assert str(blocker) in result.output
+    assert "Traceback" not in result.output
+    assert calls == []
+    assert blocker.read_text(encoding="utf-8") == "not a folder"

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log (166 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_swarm_run_inputs.py -k folder or output_dir or lens_run_without -rA
FFFFFFFFFF..FFF                                                          [100%]
=================================== FAILURES ===================================
____ test_job_output_dir_without_output_flag_holds_every_result[spec-file] _____
tests/swarm/test_swarm_run_inputs.py:616: in test_job_output_dir_without_output_flag_holds_every_result
... (middle left out; read the file for all of it) ...
13 failed, 2 passed, 18 deselected, 1 warning in 2.36s
rc=1

Added after review r1-1 (finding F1.1): the failing run of the one new test outside test_swarm_run_inputs.py, made with the two changed lines of emit_env_missing_contract in src/superclaude/cli/swarm/preflight.py put back to their text at the task start for this run only.
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_inv007_empty_pool.py -k keeps_spaces_of_the_folder_name -rA
F                                                                        [100%]
=================================== FAILURES ===================================
________ test_emit_env_missing_contract_keeps_spaces_of_the_folder_name ________
tests/swarm/test_inv007_empty_pool.py:278: in test_emit_env_missing_contract_keeps_spaces_of_the_folder_name
    assert Path(contract_path).parent == spaced.resolve()
E   AssertionError: assert PosixPath('/tmp/pytest-of-coder/pytest-1620/test_emit_env_missing_contract0/ spaced') == PosixPath('/tmp/pytest-of-coder/pytest-1620/test_emit_env_missing_contract0/ spaced ')
E    +  where PosixPath('/tmp/pytest-of-coder/pytest-1620/test_emit_env_missing_contract0/ spaced') = PosixPath('/tmp/pytest-of-coder/pytest-1620/test_emit_env_missing_contract0/ spaced/return-contract.yaml').parent
E    +    where PosixPath('/tmp/pytest-of-coder/pytest-1620/test_emit_env_missing_contract0/ spaced/return-contract.yaml') = Path('/tmp/pytest-of-coder/pytest-1620/test_emit_env_missing_contract0/ spaced/return-contract.yaml')
E    +  and   PosixPath('/tmp/pytest-of-coder/pytest-1620/test_emit_env_missing_contract0/ spaced ') = resolve()
E    +    where resolve = PosixPath('/tmp/pytest-of-coder/pytest-1620/test_emit_env_missing_contract0/ spaced ').resolve
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/test_inv007_empty_pool.py::test_emit_env_missing_contract_keeps_spaces_of_the_folder_name
1 failed, 14 deselected, 1 warning in 164.44s (0:02:44)
rc=1

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-pass.log (11 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-pass.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_swarm_run_inputs.py tests/swarm/test_commands_run.py tests/swarm/test_tmux_detached.py tests/swarm/test_inv007_empty_pool.py
........................................................................ [ 51%]
.....................ss.............................................     [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
138 passed, 2 skipped, 1 warning in 25.15s
rc=0

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-swarm.log (58 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-swarm.log):
command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm
.....................................................s.................. [  2%]
........................................................................ [  4%]
..................................................s..................... [  6%]
........................................................................ [  8%]
........................................................................ [ 10%]
..................................................................ssssss [ 12%]
ssssssss................................................................ [ 14%]
........................................................................ [ 16%]
........................................................................ [ 18%]
........................................................................ [ 20%]
........................................................................ [ 22%]
........................................................................ [ 24%]
........................................................................ [ 26%]
........................................................................ [ 29%]
........................................................................ [ 31%]
........................................................................ [ 33%]
........................................................................ [ 35%]
........................................................................ [ 37%]
........................................................................ [ 39%]
...........................................................s............ [ 41%]
........................................................................ [ 43%]
........................................................................ [ 45%]
........................................................................ [ 47%]
........................................................................ [ 49%]
........................................................................ [ 51%]
........................................................................ [ 53%]
........................................................................ [ 56%]
........................................................................ [ 58%]
........................................................................ [ 60%]
........................................................................ [ 62%]
........................................................................ [ 64%]
........................................................................ [ 66%]
........................................................................ [ 68%]
........................................................................ [ 70%]
........................................................................ [ 72%]
........................................................................ [ 74%]
........................................................................ [ 76%]
........................................................................ [ 78%]
........................................................................ [ 80%]
................ss..ss.................................................. [ 82%]
........................................................................ [ 85%]
........................................................................ [ 87%]
........................................................................ [ 89%]
........................................................................ [ 91%]
........................................................................ [ 93%]
......ss................................................................ [ 95%]
........................................................................ [ 97%]
........................................................................ [ 99%]
...............                                                          [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
3448 passed, 23 skipped, 1 warning in 98.81s (0:01:38)
rc=0

New file .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md (9 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md):
# Notes for the pull request text: issue 1765, part 04

## Existing tests whose expectation changed

### Task 2: a run with no output folder is refused (exit 2)

- `tests/swarm/test_commands_run.py::test_completion_not_fabricated_without_terminal_reduction[no-output]`: the job file named a folder and only `--output` was left out. The case now also empties `output.dir` and expects exit 2 (it was exit 0); it still expects no `done.json`.
- No other test ran `swarm run` without any folder and expected a dispatch: after the change the whole `tests/swarm` folder passes with only the case above edited (`./artifacts/t2-swarm.log`, 3448 passed, 23 skipped). No test was deleted.
- Tests that pass a job file with `output.dir` and no `--output` (for example `tests/swarm/test_swarm_run_inputs.py::test_spec_file_mode_dispatches_end_to_end`) are unchanged; such a run now writes its job record and state into that folder.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:20:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log
deleted file mode 100644
index 62331d567..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log
+++ /dev/null
@@ -1,143 +0,0 @@
-command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_swarm_run_inputs.py -k folder or output_dir or lens_run_without -rA
-FFFFFFFFFF..FFF                                                          [100%]
-=================================== FAILURES ===================================
-____ test_job_output_dir_without_output_flag_holds_every_result[spec-file] _____
-tests/swarm/test_swarm_run_inputs.py:616: in test_job_output_dir_without_output_flag_holds_every_result
-    _assert_full_result_set(out)
-tests/swarm/test_swarm_run_inputs.py:599: in _assert_full_result_set
-    assert (out / name).is_file(), f"{name} missing in {out}"
-E   AssertionError: manifest.json missing in /tmp/pytest-of-coder/pytest-1610/test_job_output_dir_without_ou0/out
-E   assert False
-E    +  where False = is_file()
-E    +    where is_file = (PosixPath('/tmp/pytest-of-coder/pytest-1610/test_job_output_dir_without_ou0/out') / 'manifest.json').is_file
-______ test_job_output_dir_without_output_flag_holds_every_result[stdin] _______
-tests/swarm/test_swarm_run_inputs.py:616: in test_job_output_dir_without_output_flag_holds_every_result
-    _assert_full_result_set(out)
-tests/swarm/test_swarm_run_inputs.py:599: in _assert_full_result_set
-    assert (out / name).is_file(), f"{name} missing in {out}"
-E   AssertionError: manifest.json missing in /tmp/pytest-of-coder/pytest-1610/test_job_output_dir_without_ou1/out
-E   assert False
-E    +  where False = is_file()
-E    +    where is_file = (PosixPath('/tmp/pytest-of-coder/pytest-1610/test_job_output_dir_without_ou1/out') / 'manifest.json').is_file
-____________ test_normal_run_without_a_folder_is_refused[None-stub] ____________
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:655: in test_normal_run_without_a_folder_is_refused
-    _run_without_folder(tmp_path, monkeypatch, folder, transport, background=False)
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:645: in _run_without_folder
-    assert result.exit_code == EXIT_USAGE, result.output
-E   AssertionError: swarm run: preflight FAILED (1 rule(s))
-E       - json_schema @ output: 'dir' is a required property
-E     
-E   assert 1 == 2
-E    +  where 1 = <Result SystemExit(1)>.exit_code
-_______ test_normal_run_without_a_folder_is_refused[None-openai_compat] ________
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:655: in test_normal_run_without_a_folder_is_refused
-    _run_without_folder(tmp_path, monkeypatch, folder, transport, background=False)
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:645: in _run_without_folder
-    assert result.exit_code == EXIT_USAGE, result.output
-E   AssertionError: swarm run: preflight FAILED (1 rule(s))
-E       - json_schema @ output: 'dir' is a required property
-E     
-E   assert 1 == 2
-E    +  where 1 = <Result SystemExit(1)>.exit_code
-______________ test_normal_run_without_a_folder_is_refused[-stub] ______________
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:655: in test_normal_run_without_a_folder_is_refused
-    _run_without_folder(tmp_path, monkeypatch, folder, transport, background=False)
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:645: in _run_without_folder
-    assert result.exit_code == EXIT_USAGE, result.output
-E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=0)
-E     
-E   assert 0 == 2
-E    +  where 0 = <Result okay>.exit_code
-_________ test_normal_run_without_a_folder_is_refused[-openai_compat] __________
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:655: in test_normal_run_without_a_folder_is_refused
-    _run_without_folder(tmp_path, monkeypatch, folder, transport, background=False)
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:645: in _run_without_folder
-    assert result.exit_code == EXIT_USAGE, result.output
-E   AssertionError: swarm run: cannot construct 'openai_compat' transport -- T2 proxy env contract incomplete; missing: T2ProxyKey. Set T2ProxyUrl, T2ProxyKey, and at least one T2Model01..9 slot (GLM slots are not used).
-E     
-E   assert 1 == 2
-E    +  where 1 = <Result SystemExit(1)>.exit_code
-____________ test_normal_run_without_a_folder_is_refused[   -stub] _____________
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:655: in test_normal_run_without_a_folder_is_refused
-    _run_without_folder(tmp_path, monkeypatch, folder, transport, background=False)
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:645: in _run_without_folder
-    assert result.exit_code == EXIT_USAGE, result.output
-E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=0)
-E     
-E   assert 0 == 2
-E    +  where 0 = <Result okay>.exit_code
-________ test_normal_run_without_a_folder_is_refused[   -openai_compat] ________
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:655: in test_normal_run_without_a_folder_is_refused
-    _run_without_folder(tmp_path, monkeypatch, folder, transport, background=False)
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:645: in _run_without_folder
-    assert result.exit_code == EXIT_USAGE, result.output
-E   AssertionError: swarm run: cannot construct 'openai_compat' transport -- T2 proxy env contract incomplete; missing: T2ProxyKey. Set T2ProxyUrl, T2ProxyKey, and at least one T2Model01..9 slot (GLM slots are not used).
-E     
-E   assert 1 == 2
-E    +  where 1 = <Result SystemExit(1)>.exit_code
-___________ test_background_run_with_a_blank_folder_is_refused[stub] ___________
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:662: in test_background_run_with_a_blank_folder_is_refused
-    _run_without_folder(tmp_path, monkeypatch, "   ", transport, background=True)
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:645: in _run_without_folder
-    assert result.exit_code == EXIT_USAGE, result.output
-E   AssertionError: swarm run: detached job_id=job-run-inputs session=None mode=spec-file
-E     
-E   assert 0 == 2
-E    +  where 0 = <Result okay>.exit_code
-______ test_background_run_with_a_blank_folder_is_refused[openai_compat] _______
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:662: in test_background_run_with_a_blank_folder_is_refused
-    _run_without_folder(tmp_path, monkeypatch, "   ", transport, background=True)
-/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/test_swarm_run_inputs.py:645: in _run_without_folder
-    assert result.exit_code == EXIT_USAGE, result.output
-E   AssertionError: swarm run: detached job_id=job-run-inputs session=None mode=spec-file
-E     
-E   assert 0 == 2
-E    +  where 0 = <Result okay>.exit_code
-___________________ test_lens_run_without_output_is_refused ____________________
-tests/swarm/test_swarm_run_inputs.py:680: in test_lens_run_without_output_is_refused
-    assert result.exit_code == EXIT_USAGE, result.output
-E   AssertionError: swarm run: dispatched job (mode=lens, workers=3, results=0)
-E     
-E   assert 0 == 2
-E    +  where 0 = <Result okay>.exit_code
-______________________ test_folder_name_keeps_its_spaces _______________________
-tests/swarm/test_swarm_run_inputs.py:693: in test_folder_name_keeps_its_spaces
-    _assert_full_result_set(out)
-tests/swarm/test_swarm_run_inputs.py:599: in _assert_full_result_set
-    assert (out / name).is_file(), f"{name} missing in {out}"
-E   AssertionError: manifest.json missing in /tmp/pytest-of-coder/pytest-1610/test_folder_name_keeps_its_spa0/ spaced 
-E   assert False
-E    +  where False = is_file()
-E    +    where is_file = (PosixPath('/tmp/pytest-of-coder/pytest-1610/test_folder_name_keeps_its_spa0/ spaced ') / 'manifest.json').is_file
-___________ test_output_dir_naming_a_file_is_refused_without_a_trace ___________
-tests/swarm/test_swarm_run_inputs.py:710: in test_output_dir_naming_a_file_is_refused_without_a_trace
-    assert result.exit_code == EXIT_INVALID, result.output
-E   AssertionError: swarm run: dispatched job (mode=spec-file, workers=3, results=0)
-E     
-E   assert 0 == 1
-E    +  where 0 = <Result okay>.exit_code
-=============================== warnings summary ===============================
-tests/ci_support/lanes.py:134
-  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
-    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-==================================== PASSES ====================================
-=========================== short test summary info ============================
-PASSED tests/swarm/test_swarm_run_inputs.py::test_background_run_with_no_folder_at_all_is_refused[stub]
-PASSED tests/swarm/test_swarm_run_inputs.py::test_background_run_with_no_folder_at_all_is_refused[openai_compat]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_job_output_dir_without_output_flag_holds_every_result[spec-file]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_job_output_dir_without_output_flag_holds_every_result[stdin]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_normal_run_without_a_folder_is_refused[None-stub]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_normal_run_without_a_folder_is_refused[None-openai_compat]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_normal_run_without_a_folder_is_refused[-stub]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_normal_run_without_a_folder_is_refused[-openai_compat]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_normal_run_without_a_folder_is_refused[   -stub]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_normal_run_without_a_folder_is_refused[   -openai_compat]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_background_run_with_a_blank_folder_is_refused[stub]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_background_run_with_a_blank_folder_is_refused[openai_compat]
-FAILED tests/swarm/test_swarm_run_inputs.py::test_lens_run_without_output_is_refused
-FAILED tests/swarm/test_swarm_run_inputs.py::test_folder_name_keeps_its_spaces
-FAILED tests/swarm/test_swarm_run_inputs.py::test_output_dir_naming_a_file_is_refused_without_a_trace
-13 failed, 2 passed, 18 deselected, 1 warning in 2.36s
-rc=1
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-pass.log b/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-pass.log
deleted file mode 100644
index cd8ad8bce..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-pass.log
+++ /dev/null
@@ -1,11 +0,0 @@
-command: env -u T2ProxyKey PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider -q tests/swarm/test_swarm_run_inputs.py tests/swarm/test_commands_run.py tests/swarm/test_tmux_detached.py tests/swarm/test_inv007_empty_pool.py
-........................................................................ [ 51%]
-.....................ss.............................................     [100%]
-=============================== warnings summary ===============================
-tests/ci_support/lanes.py:134
-  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
-    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
-
--- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-138 passed, 2 skipped, 1 warning in 26.86s
-rc=0
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index f3eb56e9d..282750b8a 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -2007,10 +2007,10 @@ def run_cmd(
     # side-by-side. The two files are siblings of ``manifest.json``
     # inside ``--output``; preflight has already mkdir'd the directory.
     logger: Optional["Logger"] = None
-    # F-P3-3 -- the output root for the durable ``.swarm-state.json``. Set
-    # only when an ``--output`` directory is in play (same gate as the
-    # manifest / logger); ``None`` for the spec-only smoke path that runs
-    # without a materialised output directory.
+    # F-P3-3 -- the output root for the durable ``.swarm-state.json``: the
+    # folder of the job record (``--output``, else the job's ``output.dir``;
+    # same gate as the manifest / logger). A run without a folder is refused
+    # above, so ``None`` is only the value before the job record is read.
     state_output_dir: Optional[Path] = None
     if preflight_result.manifest_path:
         from superclaude.cli.swarm.logging_ import Logger as _Logger

Earlier blocking findings of this start (empty on the first review): 
F1.1 ac=T2.AC1 at=tests/swarm/test_inv007_empty_pool.py:269 anchor="The failing output and the passing output are saved under `./artifacts/`." chk=n,n,n,y family=fail-first-evidence fix=run this one test against `preflight.py` from the start sha and append the command and its failing output to `artifacts/t2-fail.log` covers="each new test is run before its code change and must fail for the reason the source gives": the new test `test_emit_env_missing_contract_keeps_spaces_of_the_folder_name` has no saved failing run. From reading the old code it would fail, because trimming removed the space at the end of the folder name, so only the required record is missing.
F1.1 sev=blocking trigger=B4 ac=T2.AC1 at=tests/swarm/test_inv007_empty_pool.py:269 anchor="The failing output and the passing output are saved under `./artifacts/`." chk=n,n,n,y family=fail-first-evidence fix=run this one test against `preflight.py` from the start sha and append the command and its failing output to `artifacts/t2-fail.log` covers="each new test is run before its code change and must fail for the reason the source gives" first=A1 origin=new: the new test `test_emit_env_missing_contract_keeps_spaces_of_the_folder_name` has no saved failing run. From reading the old code it would fail, because trimming removed the space at the end of the folder name, so only the required record is missing.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the fix (locations to re-check, not evidence that a criterion is met):
family fail-first-evidence: .dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-fail.log lines 146, 149, 150, 164; tests/swarm/test_inv007_empty_pool.py line 269
coupled site of that family: src/superclaude/cli/swarm/commands.py lines 2010 to 2013 (comment reworded; the search for its old words has no hit left)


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
