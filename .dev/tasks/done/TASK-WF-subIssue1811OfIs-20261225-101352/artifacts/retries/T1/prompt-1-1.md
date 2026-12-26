17d9d4da6ace1e8d85eb31a853fb96b7d6b57d8c
Review one task for spec compliance.

Task brief: 
## Task 1: Move the background branch below the option blocks in `run_cmd`

In `src/superclaude/cli/swarm/commands.py`, function `run_cmd` (definition at line 1616): move the `if detached:` branch (lines 1765 to 1783) to just below the label block (lines 1866 to 1870) and above the comment that starts "Acquire before preflight" (line 1872). Delete the branch's own copies of the job-is-an-object check and of the target, output and transport overrides (lines 1766 to 1778), because the normal path's copies (lines 1790 to 1801) now run first. The moved branch keeps the `runtime.mode = "detached"` stamp, the call `_launch_detached_run(spec_dict=spec_dict, input_mode=mode)` and the `return`. The refusal of `--tui` with `--detached` (lines 1751 to 1757) stays where it is. The parent still does not claim the output folder (`_claim_active_output`, line 1878, stays below the branch). Update the comment above the branch and the comment at lines 1748 to 1750 so they describe the new place. Source: section D2, design decision item 1; sub-issue item 1.

The option blocks for reviewers (1821 to 1834), line cap (1844 to 1847), timeout (1855 to 1856) and label (1866 to 1870) then apply to background runs, and the reviewers range refusal (exit 2) fires before any launch.

Write the tests first, in `tests/swarm/test_tmux_detached.py`, with `swarm_tmux.is_tmux_available` and `swarm_tmux.launch_detached` patched as `test_detached_parent_defers_completion_to_actual_child` (line 453) does, and `HOME` set from `_child_env` (line 279).

- Lens mode, `--lens bare-review --detached --transport stub --target <file> --output <dir> --reviewers 4 --target-line-cap 100 --timeout-sec 30 --label L`: the staged job file `.swarm-detached-spec.json` holds `workers.count == 4`, 4 entries in `workers.models`, `target.truncation.line_cap == 100`, `workers.timeout_sec == 30`, `caller.invocation_label == "L"` and `normalization.recipe_args.caller_label == "L"`. Then run the recorded argument list unchanged with `subprocess.run` from the recorded folder with `_child_env`: exit 0 and `manifest.json` has `preflight.workers_requested == 4`.
- Job-file mode (job from `_completion_spec`, line 263) with `--detached` and none of the four options: the staged file's count, models, line cap, timeout and label equal the job file's values.
- `--lens bare-review --detached --reviewers 9 ...`: exit 2, the patched launch function is not called and no staged file exists.

Acceptance criteria:
- [T1.AC1] `./artifacts/t1-fail.log` holds the run of the three new tests before the move: the four-option test fails because the staged file holds 3 workers and the job file's other values; the `--reviewers 9` test fails because the parent exits 0 and launches; the no-option test may already pass and the log says so.
- [T1.AC2] `./artifacts/t1-move-swarm.log` holds one run of `uv run pytest tests/swarm` made after the move and before Task 2 starts, with no failure (rule R8).
- [T1.AC3] `./artifacts/t1-pass.log` holds the run of `uv run pytest tests/swarm/test_tmux_detached.py tests/swarm/test_tmux_fallback.py tests/swarm/test_run_tui_integration.py tests/swarm/test_swarm_run_inputs.py tests/swarm/test_commands_run.py` after the move, with every test passing.
- [T1.AC4] A normal run produces the same job as before: `tests/swarm/test_swarm_run_inputs.py` and `tests/swarm/test_commands_run.py` pass unchanged.
- [T1.AC5] Dependents keep working unchanged: `test_detached_parent_defers_completion_to_actual_child` (`tests/swarm/test_tmux_detached.py` line 453), `test_run_cmd_detached_exits_usage_when_tmux_missing` (`tests/swarm/test_tmux_fallback.py` line 166, still exit 2) and `test_fr3_tui_detached_rejected` (`tests/swarm/test_run_tui_integration.py` line 88, still exit 2).
- [T1.AC6] `run_cmd` holds one copy of the target, output and transport overrides.
- [T1.AC7] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1616

Global constraints: 
## Constraints

- Scope is deliverable D2 of the source only. No change for any other deliverable, no new command option, no change under `docs/` (the source lists no document line).
- No model call, no real swarm run and no tmux session. The tmux launch function is patched; a staged job is replayed with the stub transport from the folder the launch recorded (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it may already pass. The failing output and the passing output are saved under `./artifacts/`.
- Move first (rule R8 of the source): Task 1 moves the branch and deletes its copies, runs `uv run pytest tests/swarm` once, and saves that output, before any later task changes behaviour.
- Apart from that one run, run only the test files a task names while building. The full `uv run pytest tests/swarm` and `make lint` are the executor's gate before the single commit (rule R3 of the source).
- The background job keeps starting in the output folder (source, design decision item 4). Do not change the `cwd` passed to `launch_detached`.
- In the child's argument list the output argument stays at positions 5 and 6 and the staged job file stays last; `test_detached_parent_defers_completion_to_actual_child` in `tests/swarm/test_tmux_detached.py` (lines 487 to 490) pins both.
- The order of the refusals inside `_launch_detached_run` that exist today stays: tmux missing, job id, session name and missing output folder value are checked first and keep exit 2.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source). No existing test is loosened (the source found none that pins the old behaviour).
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

Start sha: 17d9d4da6ace1e8d85eb31a853fb96b7d6b57d8c
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 7e2ed6be6..990a8dd42 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -1745,9 +1745,10 @@ def run_cmd(
     # INV-012 / FR-3 -- --tui and --detached are mutually exclusive: the live
     # dashboard requires a foreground process to own the terminal, while
     # --detached returns immediately after launching a background tmux session.
-    # This guard MUST fire BEFORE the ``if detached:`` branch below (which
-    # ``return``s before dispatch), so the combination errors instead of
-    # silently launching detached and ignoring --tui.
+    # This guard MUST fire BEFORE the ``if detached:`` branch (below the
+    # option blocks, where it ``return``s before dispatch), so the
+    # combination errors instead of silently launching detached and
+    # ignoring --tui.
     if tui and detached:
         click.echo(
             "swarm run --tui: --tui is mutually exclusive with "
@@ -1756,32 +1757,6 @@ def run_cmd(
         )
         raise click.exceptions.Exit(EXIT_USAGE)
 
-    # T07.11 / FR-014 -- detached branch. Resolve overrides on the spec
-    # snapshot so the child tmux invocation sees the same effective spec
-    # as inline mode would have, then hand off to the tmux launcher. The
-    # detached path NEVER runs Wave 0 / Wave 1 in the parent process --
-    # the operator gets the job_id immediately and the full pipeline
-    # executes inside the detached tmux session.
-    if detached:
-        if not isinstance(spec_dict, dict):
-            click.echo(
-                "swarm run --detached: resolved spec must be a JSON object, "
-                f"got {type(spec_dict).__name__}",
-                err=True,
-            )
-            raise click.exceptions.Exit(EXIT_USAGE)
-        if target_path is not None:
-            spec_dict.setdefault("target", {})["path"] = str(target_path)
-        if output_dir is not None:
-            spec_dict.setdefault("output", {})["dir"] = str(output_dir)
-        if transport_kind is not None:
-            spec_dict.setdefault("transport", {})["kind"] = transport_kind
-        # Stamp runtime.mode so the staged snapshot, manifest, and any
-        # downstream consumer agree on the detached lifecycle.
-        spec_dict.setdefault("runtime", {})["mode"] = "detached"
-        _launch_detached_run(spec_dict=spec_dict, input_mode=mode)
-        return  # _launch_detached_run raises click.exceptions.Exit.
-
     # Apply CLI overrides on the spec dict so the same internal
     # JobSpec is produced regardless of input mode. ``--target`` /
     # ``--output`` / ``--transport`` are operator ergonomics; the
@@ -1869,6 +1844,20 @@ def run_cmd(
             "caller_label"
         ] = label
 
+    # T07.11 / FR-014 -- detached branch. It sits below the option blocks
+    # above, so the staged snapshot holds the same effective spec as an
+    # inline run (overrides, --reviewers, --target-line-cap, --timeout-sec,
+    # --label) and an out-of-range --reviewers is refused before launch.
+    # The parent does not claim the output folder and runs no Wave 1: the
+    # operator gets the job_id at once and the pipeline executes inside
+    # the detached tmux session.
+    if detached:
+        # Stamp runtime.mode so the staged snapshot, manifest, and any
+        # downstream consumer agree on the detached lifecycle.
+        spec_dict.setdefault("runtime", {})["mode"] = "detached"
+        _launch_detached_run(spec_dict=spec_dict, input_mode=mode)
+        return  # _launch_detached_run raises click.exceptions.Exit.
+
     # Acquire before preflight can create a manifest or failure contract. Click's
     # resource stack releases on every exit, after the TUI worker is joined.
     output_section = spec_dict.get("output", {}) or {}
diff --git a/tests/swarm/test_tmux_detached.py b/tests/swarm/test_tmux_detached.py
index 8fdd0a3a3..ca1b5154d 100644
--- a/tests/swarm/test_tmux_detached.py
+++ b/tests/swarm/test_tmux_detached.py
@@ -514,6 +514,118 @@ def test_detached_parent_defers_completion_to_actual_child(
         _assert_completion_bundle(control_root, out, spec, bundle_root=copied)
 
 
+def _patch_launch(monkeypatch, tmp_path):
+    """Patch tmux so the parent records its launch request and starts nothing."""
+    env = _child_env(tmp_path)
+    monkeypatch.setenv("HOME", env["HOME"])
+    requests = []
+    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: True)
+
+    def launch(job_id, argv, **kwargs):
+        requests.append((argv, kwargs["cwd"]))
+        return swarm_tmux.session_name(job_id)
+
+    monkeypatch.setattr(swarm_tmux, "launch_detached", launch)
+    return env, requests
+
+
+def _invoke_run(args):
+    from click.testing import CliRunner
+
+    from superclaude.cli.swarm.commands import run_cmd
+
+    return CliRunner().invoke(run_cmd, args)
+
+
+def _lens_target(tmp_path):
+    target = tmp_path / "lens-target.txt"
+    target.write_text("Review this isolated detached option target.\n" * 10)
+    return target
+
+
+def test_detached_lens_run_carries_the_four_job_options(tmp_path, monkeypatch):
+    env, requests = _patch_launch(monkeypatch, tmp_path)
+    out = tmp_path / "out"
+    parent = _invoke_run(
+        [
+            "--lens",
+            "bare-review",
+            "--detached",
+            "--transport",
+            "stub",
+            "--target",
+            str(_lens_target(tmp_path)),
+            "--output",
+            str(out),
+            "--reviewers",
+            "4",
+            "--target-line-cap",
+            "100",
+            "--timeout-sec",
+            "30",
+            "--label",
+            "L",
+        ]
+    )
+    assert parent.exit_code == 0, parent.output
+    staged = json.loads((out / ".swarm-detached-spec.json").read_text())
+    assert staged["workers"]["count"] == 4
+    assert len(staged["workers"]["models"]) == 4
+    assert staged["target"]["truncation"]["line_cap"] == 100
+    assert staged["workers"]["timeout_sec"] == 30
+    assert staged["caller"]["invocation_label"] == "L"
+    assert staged["normalization"]["recipe_args"]["caller_label"] == "L"
+    assert len(requests) == 1
+    argv, cwd = requests[0]
+    # Run the recorded request as it is: the child must see the same job.
+    child = subprocess.run(
+        argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=30
+    )
+    assert child.returncode == 0, child.stdout + child.stderr
+    manifest = json.loads((out / "manifest.json").read_text())
+    assert manifest["preflight"]["workers_requested"] == 4
+
+
+def test_detached_job_file_without_options_keeps_job_values(tmp_path, monkeypatch):
+    _, requests = _patch_launch(monkeypatch, tmp_path)
+    spec, path = _completion_spec(tmp_path)
+    parent = _invoke_run([str(path), "--detached"])
+    assert parent.exit_code == 0, parent.output
+    assert len(requests) == 1
+    staged = json.loads(
+        (Path(spec["output"]["dir"]) / ".swarm-detached-spec.json").read_text()
+    )
+    assert staged["workers"] == spec["workers"]
+    assert staged["target"]["truncation"] == spec["target"]["truncation"]
+    assert staged["caller"] == spec["caller"]
+    assert staged["normalization"] == spec["normalization"]
+
+
+def test_detached_reviewers_out_of_range_is_refused_before_launch(
+    tmp_path, monkeypatch
+):
+    _, requests = _patch_launch(monkeypatch, tmp_path)
+    out = tmp_path / "out"
+    parent = _invoke_run(
+        [
+            "--lens",
+            "bare-review",
+            "--detached",
+            "--transport",
+            "stub",
+            "--target",
+            str(_lens_target(tmp_path)),
+            "--output",
+            str(out),
+            "--reviewers",
+            "9",
+        ]
+    )
+    assert parent.exit_code == 2, parent.output
+    assert requests == []
+    assert not (out / ".swarm-detached-spec.json").exists()
+
+
 @requires_tmux
 @pytest.mark.skipif(
     not NOT_NESTED, reason="nested tmux does not support detached launch"

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t1-fail.log (34 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t1-fail.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 32 items / 29 deselected / 3 selected

tests/swarm/test_tmux_detached.py F.F                                    [100%]

=================================== FAILURES ===================================
_____________ test_detached_lens_run_carries_the_four_job_options ______________
tests/swarm/test_tmux_detached.py:572: in test_detached_lens_run_carries_the_four_job_options
    assert staged["workers"]["count"] == 4
E   assert 3 == 4
________ test_detached_reviewers_out_of_range_is_refused_before_launch _________
tests/swarm/test_tmux_detached.py:624: in test_detached_reviewers_out_of_range_is_refused_before_launch
    assert parent.exit_code == 2, parent.output
E   AssertionError: swarm run: detached job_id=lens-bare-review-6cb7215f session=swarm-lens-bare-review-6cb7215f mode=lens
E     
E   assert 0 == 2
E    +  where 0 = <Result okay>.exit_code
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/test_tmux_detached.py::test_detached_lens_run_carries_the_four_job_options
FAILED tests/swarm/test_tmux_detached.py::test_detached_reviewers_out_of_range_is_refused_before_launch
============ 2 failed, 1 passed, 29 deselected, 1 warning in 0.71s =============
rc=1
note: test_detached_job_file_without_options_keeps_job_values already passes before the move (allowed by the task); the other two fail for the reasons the task names (3 workers staged; exit 0 and launch on --reviewers 9).

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t1-pass.log (23 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t1-pass.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 115 items

tests/swarm/test_tmux_detached.py ...........ss...................       [ 27%]
tests/swarm/test_tmux_fallback.py ....                                   [ 31%]
tests/swarm/test_run_tui_integration.py ..............                   [ 43%]
tests/swarm/test_swarm_run_inputs.py ................                    [ 57%]
tests/swarm/test_commands_run.py ....................................... [ 91%]
..........                                                               [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================== 113 passed, 2 skipped, 1 warning in 13.28s ==================
rc=0

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t1-move-swarm.log (165 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t1-move-swarm.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
... (middle left out; read the file for all of it) ...
tests/swarm/test_tail_events.py ...                                      [ 92%]
tests/swarm/test_targetspec.py ..............................            [ 92%]
tests/swarm/test_three_layer_artifacts.py .............                  [ 93%]
tests/swarm/test_tmux_detached.py ...........ss...................       [ 94%]
tests/swarm/test_tmux_fallback.py ....                                   [ 94%]
tests/swarm/test_transport_protocol.py .........                         [ 94%]
tests/swarm/test_transportspec.py ...................                    [ 95%]
tests/swarm/test_tui.py ...............                                  [ 95%]
tests/swarm/test_uv_enforcement.py ...                                   [ 95%]
tests/swarm/test_validate_all_lenses.py ..................               [ 96%]
tests/swarm/test_validate_cmd.py .............                           [ 96%]
tests/swarm/test_validate_lenses_ci.py ............                      [ 97%]
tests/swarm/test_validate_lenses_cmd.py .............                    [ 97%]
tests/swarm/test_worker_state_event.py ................................. [ 98%]
.................................                                        [ 99%]
tests/swarm/test_workerspec.py .....................                     [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 3370 passed, 23 skipped, 1 warning in 53.77s =================
rc=0

Codegraph context
index_state: fresh
checked_at: 2026-12-25T10:19:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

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
