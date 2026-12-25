b2d9f910bc8dba9134b2a87b16e7322a8ce73e4b
Review one task for spec compliance.

Task brief: 
## Task 3: Make a relative target and prompt folder absolute before the job file is written

Depends on: Task 2

In the moved background branch of `run_cmd` (`src/superclaude/cli/swarm/commands.py`), before `_launch_detached_run` is called: when `target.path` is a non-empty string that is not an absolute path, replace it with the absolute path based on the caller's current folder; do the same for the top-level `custom_prompt_dir`. Absolute values, empty values and missing keys are left as they are. Only the background branch does this; a normal run keeps the path as given. The child still starts in the output folder. Source: section D2, design decision items 3 and 4; sub-issue item 3.

Write the tests first, with the tmux functions patched as in Task 1 and the caller's folder set with `monkeypatch.chdir(tmp_path)`.

- In `tests/swarm/test_tmux_detached.py`: a job from `_completion_spec` (line 263) started with `--detached --target "target with spaces.txt"` (the relative name of the file that helper writes) and an output folder. The staged file's `target.path` is the absolute path. Running the recorded argument list unchanged from the recorded folder with `_child_env` gives exit 0, `return-contract.yaml` says `status: success`, and `manifest.json` records the absolute target path.
- Same file: the same start with the absolute target path leaves `target.path` in the staged file equal to the given string.
- In `tests/swarm/test_auto_inject_guard.py`: the job of Task 2 with a relative `custom_prompt_dir` whose `system.txt` lacks the guard sentence, started with `--detached --auto-inject-guard`. The staged file's `custom_prompt_dir` is absolute, and running the recorded argument list from the recorded folder gives exit 0.

Acceptance criteria:
- [T3.AC1] `./artifacts/t3-fail.log` holds the run of the new tests before the change: the relative target test and the relative prompt folder test fail because the staged file holds the relative path and the replayed child cannot find it from the output folder; the absolute path test may already pass and the log says so.
- [T3.AC2] `./artifacts/t3-pass.log` holds the run of `uv run pytest tests/swarm/test_tmux_detached.py tests/swarm/test_auto_inject_guard.py tests/swarm/test_swarm_run_inputs.py` after the change, with every test passing.
- [T3.AC3] A normal run (no `--detached`) with a relative target still records the path as given: `tests/swarm/test_swarm_run_inputs.py` passes unchanged.
- [T3.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1616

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

Start sha: b2d9f910bc8dba9134b2a87b16e7322a8ce73e4b
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 0e61d3590..de281c26a 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -1863,6 +1863,18 @@ def run_cmd(
         # Stamp runtime.mode so the staged snapshot, manifest, and any
         # downstream consumer agree on the detached lifecycle.
         spec_dict.setdefault("runtime", {})["mode"] = "detached"
+        # The child starts in the output folder, so a relative target or
+        # prompt folder is made absolute here, against the caller's folder.
+        # A missing, empty, absolute or non-string value is left as it is
+        # (the schema check reports a malformed one).
+        for holder, key in (
+            (spec_dict.get("target"), "path"),
+            (spec_dict, "custom_prompt_dir"),
+        ):
+            if isinstance(holder, dict):
+                value = holder.get(key)
+                if isinstance(value, str) and value and not Path(value).is_absolute():
+                    holder[key] = str(Path.cwd() / value)
         _launch_detached_run(
             spec_dict=spec_dict,
             input_mode=mode,
diff --git a/tests/swarm/test_auto_inject_guard.py b/tests/swarm/test_auto_inject_guard.py
index 91155acb1..915d4db49 100644
--- a/tests/swarm/test_auto_inject_guard.py
+++ b/tests/swarm/test_auto_inject_guard.py
@@ -461,3 +461,43 @@ def test_detached_without_the_option_passes_no_flag(
     argv, _ = requests[0]
     assert "--auto-inject-guard" not in argv
     assert argv[-1] == str((out / ".swarm-detached-spec.json").resolve())
+
+
+def test_detached_relative_prompt_dir_is_staged_absolute_and_found(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    import json
+    import os
+    import subprocess
+
+    from superclaude.cli.swarm.commands import run_cmd
+
+    requests = _record_detached_launch(monkeypatch)
+    prompt_dir = tmp_path / "prompts"
+    prompt_dir.mkdir()
+    _write_three_files(prompt_dir)
+    job = _detached_custom_job(tmp_path, "prompts")
+    out = tmp_path / "out"
+    monkeypatch.chdir(tmp_path)
+
+    result = CliRunner().invoke(
+        run_cmd, [str(job), "--detached", "--auto-inject-guard", "--output", str(out)]
+    )
+
+    assert result.exit_code == 0, result.output
+    staged = json.loads((out / ".swarm-detached-spec.json").read_text())
+    assert staged["custom_prompt_dir"] == str(prompt_dir)
+    argv, cwd = requests[0]
+    home = tmp_path / "child home"
+    home.mkdir()
+    env = {
+        "HOME": str(home),
+        "PATH": os.environ.get("PATH", os.defpath),
+        "PYTHONPATH": str(Path(__file__).resolve().parents[2] / "src"),
+        "PYTHONDONTWRITEBYTECODE": "1",
+    }
+    # The child starts in the output folder, where "prompts" does not exist.
+    child = subprocess.run(
+        argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=30
+    )
+    assert child.returncode == 0, child.stdout + child.stderr
diff --git a/tests/swarm/test_tmux_detached.py b/tests/swarm/test_tmux_detached.py
index ca1b5154d..deb61f277 100644
--- a/tests/swarm/test_tmux_detached.py
+++ b/tests/swarm/test_tmux_detached.py
@@ -626,6 +626,46 @@ def test_detached_reviewers_out_of_range_is_refused_before_launch(
     assert not (out / ".swarm-detached-spec.json").exists()
 
 
+def test_detached_relative_target_is_staged_absolute_and_found(tmp_path, monkeypatch):
+    env, requests = _patch_launch(monkeypatch, tmp_path)
+    spec, path = _completion_spec(tmp_path)
+    out = tmp_path / "out"
+    monkeypatch.chdir(tmp_path)
+    parent = _invoke_run(
+        [str(path), "--detached", "--target", "target with spaces.txt"]
+        + ["--output", str(out)]
+    )
+    assert parent.exit_code == 0, parent.output
+    absolute = str(tmp_path / "target with spaces.txt")
+    staged = json.loads((out / ".swarm-detached-spec.json").read_text())
+    assert staged["target"]["path"] == absolute
+    argv, cwd = requests[0]
+    # The child starts in the output folder, where the relative name is absent.
+    child = subprocess.run(
+        argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=30
+    )
+    assert child.returncode == 0, child.stdout + child.stderr
+    contract = yaml.safe_load((out / "return-contract.yaml").read_text())
+    assert contract["status"] == "success"
+    manifest = json.loads((out / "manifest.json").read_text())
+    assert manifest["target"]["path"] == absolute
+
+
+def test_detached_absolute_target_is_staged_as_given(tmp_path, monkeypatch):
+    _, requests = _patch_launch(monkeypatch, tmp_path)
+    spec, path = _completion_spec(tmp_path)
+    out = tmp_path / "out"
+    monkeypatch.chdir(tmp_path)
+    given = str(tmp_path / "target with spaces.txt")
+    parent = _invoke_run(
+        [str(path), "--detached", "--target", given, "--output", str(out)]
+    )
+    assert parent.exit_code == 0, parent.output
+    assert len(requests) == 1
+    staged = json.loads((out / ".swarm-detached-spec.json").read_text())
+    assert staged["target"]["path"] == given
+
+
 @requires_tmux
 @pytest.mark.skipif(
     not NOT_NESTED, reason="nested tmux does not support detached launch"

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t3-fail.log (81 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t3-fail.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
... (middle left out; read the file for all of it) ...
E     swarm run: preflight FAILED (1 rule(s))
E       - target.path.unreadable @ target.path: target.path is not readable: No such file or directory.
E     
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1765/.venv/bin/python', '-m', 'superclaude.c...ILED (1 rule(s))\n  - target.path.unreadable @ target.path: target.path is not readable: No such file or directory.\n").returncode
________ test_detached_relative_prompt_dir_is_staged_absolute_and_found ________
/home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/swarm/tmp_t3_probe_b.py:502: in test_detached_relative_prompt_dir_is_staged_absolute_and_found
    assert child.returncode == 0, child.stdout + child.stderr
E   AssertionError: <frozen runpy>:128: RuntimeWarning: 'superclaude.cli.main' found in sys.modules after import of package 'superclaude.cli', but prior to execution of 'superclaude.cli.main'; this may result in unpredictable behaviour
E     swarm run: preflight FAILED (1 rule(s))
E       - custom_prompt_dir.missing @ custom_prompt_dir: custom_prompt_dir does not exist: 'prompts'. FR-021 requires a directory containing system.txt, user.txt, and meta.yaml.
E     
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['/home/coder/workspaces/worktrees/IronClaude/issue-1765/.venv/bin/python', '-m', 'superclaude.c...m_prompt_dir does not exist: 'prompts'. FR-021 requires a directory containing system.txt, user.txt, and meta.yaml.\n").returncode
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/tmp_t3_probe_a.py::test_detached_relative_target_is_staged_absolute_and_found
FAILED tests/swarm/tmp_t3_probe_b.py::test_detached_relative_prompt_dir_is_staged_absolute_and_found
================= 2 failed, 52 deselected, 1 warning in 1.76s ==================
rc=1

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t3-pass.log (20 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t3-pass.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 70 items

tests/swarm/test_tmux_detached.py ...........ss.....................     [ 48%]
tests/swarm/test_auto_inject_guard.py ....................               [ 77%]
tests/swarm/test_swarm_run_inputs.py ................                    [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================== 68 passed, 2 skipped, 1 warning in 10.43s ===================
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
