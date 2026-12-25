9fff9d831de093e3020e6eda209a909fe19cbeca
Review one task for spec compliance.

Task brief: 
## Task 4: Check the staged job in the parent before anything is written or launched

Depends on: Task 3

In `_launch_detached_run` (`src/superclaude/cli/swarm/commands.py` line 1274): after the four refusals that exist today (tmux missing, job id, session name, missing output folder value; lines 1283 to 1322) and before the output folder is created (line 1326), run the same first checks the background job would run, and write nothing. Source: section D2, design decision item 5; sub-issue item 4.

- Run `run_preflight` (`src/superclaude/cli/swarm/preflight.py` line 1656) with `auto_inject_guard=auto_inject_guard` and without an `output_dir` argument, so no job record is written. This one call holds the schema check (line 1729) and the first checks.
- Run it on a deep copy of the job dict, never on the dict that is staged, because `run_preflight` fills the prompt fields of the dict it is given from `custom_prompt_dir` (line 1725).
- In that copy set `output.dir` to the empty string. `emit_env_missing_contract` (`src/superclaude/cli/swarm/preflight.py` line 1000) writes `return-contract.yaml` into `job.output.dir` when no model is configured, and with an empty value it writes nothing. The schema accepts an empty `output.dir` (`src/superclaude/cli/swarm/schema.py` line 362).
- On `PreflightError`, print the refusals the way the normal path does (`_emit_preflight_failures`, as at lines 1885 to 1890) and exit with `EXIT_INVALID`. Nothing is created and `launch_detached` is not called.

Write the tests first, in `tests/swarm/test_tmux_detached.py`, with the tmux functions patched as in Task 1. Each refused case uses an output folder that does not exist yet and compares the list of every file and folder under `tmp_path` before and after the call.

- A job whose target has fewer than 50 non-whitespace bytes (rule `imm4.target_too_small`): exit 1, the rule name is printed, the launch function is not called, and the file list is unchanged.
- A job the schema refuses (an unknown top-level key): exit 1, not launched, file list unchanged.
- A job with `transport.kind` `openai_compat` and an empty `workers.models` list: exit 1, rule `inv007.env_missing` is printed, not launched, file list unchanged, and no `return-contract.yaml` anywhere under `tmp_path`. Missing server settings (the `T2*` variables) are still caught only by the background job (F1).
- A `custom` lens job that passes, whose prompt fields are empty or differ from the prompt folder's text (F5): the staged file's `prompt.system` and `prompt.user_template` equal the job file's values (the check did not write into the staged job).
- A passing `openai_compat` job with `T2ProxyKey` set to a marker string, `T2ProxyUrl` set and three model variables set: the staged file's text does not hold the marker string.

Acceptance criteria:
- [T4.AC1] `./artifacts/t4-fail.log` holds the run of the new tests before the change: the three refused cases fail because the parent exits 0, launches and writes the staged file; the two passing-job cases may already pass and the log says so.
- [T4.AC2] `./artifacts/t4-pass.log` holds the run of `uv run pytest tests/swarm/test_tmux_detached.py tests/swarm/test_tmux_fallback.py tests/swarm/test_auto_inject_guard.py tests/swarm/test_non_claude_caller.py tests/swarm/test_run_tui_integration.py` after the change, with every test passing or skipped for a missing tmux.
- [T4.AC3] Dependents keep working unchanged: `test_run_cmd_detached_exits_usage_when_tmux_missing` (`tests/swarm/test_tmux_fallback.py` line 166) still gets exit 2, because the tmux refusal stays first; `test_detached_parent_defers_completion_to_actual_child` (`tests/swarm/test_tmux_detached.py` line 453) still passes for every parameter set, and its staged file still equals what the parent resolved.
- [T4.AC4] A job refused by the parent leaves no file and no folder behind, including the output folder.
- [T4.AC5] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1274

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

Start sha: 9fff9d831de093e3020e6eda209a909fe19cbeca
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index de281c26a..3905ddaf9 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -31,6 +31,7 @@ Currently implemented:
 
 from __future__ import annotations
 
+import copy
 import json
 import re
 import sys
@@ -1326,6 +1327,25 @@ def _launch_detached_run(
         )
         raise click.exceptions.Exit(EXIT_USAGE)
 
+    # Run the schema check and first checks the background job would run,
+    # before anything is created, so a job it would refuse is refused here
+    # and leaves no file, no folder and no session. The check works on a
+    # copy (run_preflight fills prompt fields from custom_prompt_dir) with
+    # an empty output.dir (so no env-missing contract is written). Missing
+    # server settings are still seen only by the background job.
+    from superclaude.cli.swarm.preflight import PreflightError, run_preflight
+
+    check_copy = copy.deepcopy(spec_dict)
+    check_copy["output"]["dir"] = ""
+    try:
+        run_preflight(check_copy, auto_inject_guard=auto_inject_guard)
+    except PreflightError as err:
+        _emit_preflight_failures(
+            list(err.failures),
+            env_missing_contract_path=err.env_missing_contract_path,
+        )
+        raise click.exceptions.Exit(EXIT_INVALID)
+
     output_path = Path(output_dir_value)
     try:
         output_path.mkdir(parents=True, exist_ok=True)
diff --git a/tests/swarm/test_tmux_detached.py b/tests/swarm/test_tmux_detached.py
index deb61f277..b326f62db 100644
--- a/tests/swarm/test_tmux_detached.py
+++ b/tests/swarm/test_tmux_detached.py
@@ -666,6 +666,100 @@ def test_detached_absolute_target_is_staged_as_given(tmp_path, monkeypatch):
     assert staged["target"]["path"] == given
 
 
+def _tree(root):
+    return sorted(str(p) for p in root.rglob("*"))
+
+
+def _refused_before_launch(tmp_path, monkeypatch, change):
+    """Run a changed job with --detached; return the result after the no-trace checks."""
+    _, requests = _patch_launch(monkeypatch, tmp_path)
+    spec, path = _completion_spec(tmp_path)
+    change(spec)
+    path.write_text(json.dumps(spec))
+    assert not Path(spec["output"]["dir"]).exists()
+    before = _tree(tmp_path)
+    parent = _invoke_run([str(path), "--detached"])
+    assert parent.exit_code == 1, parent.output
+    assert requests == []
+    assert _tree(tmp_path) == before
+    return parent
+
+
+def test_detached_parent_refuses_a_too_small_target(tmp_path, monkeypatch):
+    def change(spec):
+        Path(spec["target"]["path"]).write_text("tiny\n")
+
+    parent = _refused_before_launch(tmp_path, monkeypatch, change)
+    assert "imm4.target_too_small" in parent.output
+
+
+def test_detached_parent_refuses_a_job_the_schema_refuses(tmp_path, monkeypatch):
+    def change(spec):
+        spec["not_a_job_field"] = 1
+
+    _refused_before_launch(tmp_path, monkeypatch, change)
+
+
+def test_detached_parent_refuses_an_empty_model_list(tmp_path, monkeypatch):
+    def change(spec):
+        spec["transport"]["kind"] = "openai_compat"
+        spec["workers"]["models"] = []
+
+    parent = _refused_before_launch(tmp_path, monkeypatch, change)
+    assert "inv007.env_missing" in parent.output
+    assert list(tmp_path.rglob("return-contract.yaml")) == []
+
+
+def test_detached_parent_check_does_not_write_into_the_staged_job(
+    tmp_path, monkeypatch
+):
+    from superclaude.cli.swarm.schema import CANONICAL_INJECTION_GUARD_SENTENCE
+
+    _, requests = _patch_launch(monkeypatch, tmp_path)
+    spec, path = _completion_spec(tmp_path)
+    prompts = tmp_path / "prompts"
+    prompts.mkdir()
+    (prompts / "system.txt").write_text(
+        "Reviewer. " + CANONICAL_INJECTION_GUARD_SENTENCE
+    )
+    (prompts / "user.txt").write_text("Review: {{target}}")
+    (prompts / "meta.yaml").write_text("variables: {}\n")
+    spec["lens"] = "custom"
+    spec["custom_prompt_dir"] = str(prompts)
+    spec["prompt"]["system"] = ""
+    spec["prompt"]["user_template"] = ""
+    path.write_text(json.dumps(spec))
+    parent = _invoke_run([str(path), "--detached"])
+    assert parent.exit_code == 0, parent.output
+    assert len(requests) == 1
+    staged = json.loads(
+        (Path(spec["output"]["dir"]) / ".swarm-detached-spec.json").read_text()
+    )
+    # The folder's text differs from the job's empty fields, so a check that
+    # wrote into the staged job would show here.
+    assert staged["prompt"]["system"] == ""
+    assert staged["prompt"]["user_template"] == ""
+
+
+def test_detached_staged_job_never_holds_the_server_key(tmp_path, monkeypatch):
+    _, requests = _patch_launch(monkeypatch, tmp_path)
+    marker = "marker-value-that-must-not-be-staged"
+    monkeypatch.setenv("T2ProxyKey", marker)
+    monkeypatch.setenv("T2ProxyUrl", "http://127.0.0.1:9")
+    for index in (1, 2, 3):
+        monkeypatch.setenv(f"T2Model0{index}", f"practice-model-{index}")
+    spec, path = _completion_spec(tmp_path)
+    spec["transport"]["kind"] = "openai_compat"
+    path.write_text(json.dumps(spec))
+    parent = _invoke_run([str(path), "--detached"])
+    assert parent.exit_code == 0, parent.output
+    assert len(requests) == 1
+    staged_text = (
+        Path(spec["output"]["dir"]) / ".swarm-detached-spec.json"
+    ).read_text()
+    assert marker not in staged_text
+
+
 @requires_tmux
 @pytest.mark.skipif(
     not NOT_NESTED, reason="nested tmux does not support detached launch"

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t4-fail.log (53 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t4-fail.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 39 items / 34 deselected / 5 selected

tests/swarm/test_tmux_detached.py FFF..                                  [100%]

=================================== FAILURES ===================================
_______________ test_detached_parent_refuses_a_too_small_target ________________
tests/swarm/test_tmux_detached.py:692: in test_detached_parent_refuses_a_too_small_target
    parent = _refused_before_launch(tmp_path, monkeypatch, change)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_tmux_detached.py:682: in _refused_before_launch
    assert parent.exit_code == 1, parent.output
E   AssertionError: swarm run: detached job_id=completion-0652c2118cf5 session=swarm-completion-0652c2118cf5 mode=spec-file
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
____________ test_detached_parent_refuses_a_job_the_schema_refuses _____________
tests/swarm/test_tmux_detached.py:700: in test_detached_parent_refuses_a_job_the_schema_refuses
    _refused_before_launch(tmp_path, monkeypatch, change)
tests/swarm/test_tmux_detached.py:682: in _refused_before_launch
    assert parent.exit_code == 1, parent.output
E   AssertionError: swarm run: detached job_id=completion-443b41354adf session=swarm-completion-443b41354adf mode=spec-file
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
_______________ test_detached_parent_refuses_an_empty_model_list _______________
tests/swarm/test_tmux_detached.py:708: in test_detached_parent_refuses_an_empty_model_list
    parent = _refused_before_launch(tmp_path, monkeypatch, change)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_tmux_detached.py:682: in _refused_before_launch
    assert parent.exit_code == 1, parent.output
E   AssertionError: swarm run: detached job_id=completion-e6dbb9b98d7a session=swarm-completion-e6dbb9b98d7a mode=spec-file
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_a_too_small_target
FAILED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_a_job_the_schema_refuses
FAILED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_an_empty_model_list
============ 3 failed, 2 passed, 34 deselected, 1 warning in 0.80s =============
rc=1
note: test_detached_parent_check_does_not_write_into_the_staged_job and test_detached_staged_job_never_holds_the_server_key already pass before the change (allowed by the task).

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t4-pass.log (23 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t4-pass.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 84 items

tests/swarm/test_tmux_detached.py ...........ss......................... [ 45%]
.                                                                        [ 46%]
tests/swarm/test_tmux_fallback.py ....                                   [ 51%]
tests/swarm/test_auto_inject_guard.py ....................               [ 75%]
tests/swarm/test_non_claude_caller.py .......                            [ 83%]
tests/swarm/test_run_tui_integration.py ..............                   [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================== 82 passed, 2 skipped, 1 warning in 22.43s ===================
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
