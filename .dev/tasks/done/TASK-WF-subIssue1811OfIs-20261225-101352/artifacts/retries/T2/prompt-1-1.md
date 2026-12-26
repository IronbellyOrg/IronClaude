e5df8d1ac1e146e824fc37807cef06ede5a1bcc8
Review one task for spec compliance.

Task brief: 
## Task 2: Pass `--auto-inject-guard` to the background job as a flag

Depends on: Task 1

In `src/superclaude/cli/swarm/commands.py`: give `_launch_detached_run` (line 1274) a keyword argument `auto_inject_guard: bool = False`, and pass `auto_inject_guard=auto_inject_guard` from the moved branch in `run_cmd`. When it is true, the child's argument list (lines 1353 to 1362) gains the literal `--auto-inject-guard` after the output folder value and before the staged job file path, so the output argument stays at positions 5 and 6 and the job file stays last. The flag is not written into the job file, because the job schema refuses unknown fields. Source: section D2, design decision item 2; sub-issue item 2.

Write the test first, in `tests/swarm/test_auto_inject_guard.py`, with the tmux functions patched as in Task 1: a job file with `lens` `custom` and an absolute `custom_prompt_dir` built with `_write_three_files` (line 63; the job dict as in the custom prompt case of `_recorded_run_prompt`, `tests/swarm/test_injection_guard_all_paths.py` lines 640 to 652; give it a `job_id` without a dot, F3), started with `--detached --auto-inject-guard --output <dir>`. The recorded argument list holds `--auto-inject-guard` exactly once, at the place just before the last argument, `argv[5:7]` is still the output argument and `argv[-1]` is the staged file. The same start without the option, with a `system.txt` that holds the guard sentence (F4), gives an argument list without the flag. The staged job file holds no key named `auto_inject_guard`.

Acceptance criteria:
- [T2.AC1] `./artifacts/t2-fail.log` holds the run of the new test before the change: it fails because the recorded argument list has no `--auto-inject-guard`.
- [T2.AC2] `./artifacts/t2-pass.log` holds the run of `uv run pytest tests/swarm/test_auto_inject_guard.py tests/swarm/test_tmux_detached.py` after the change, with every test passing.
- [T2.AC3] `_launch_detached_run` still has one caller, `run_cmd`, and that call passes the option's value.
- [T2.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1274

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

Start sha: e5df8d1ac1e146e824fc37807cef06ede5a1bcc8
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 990a8dd42..0e61d3590 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -1271,7 +1271,12 @@ def _resolve_input_mode(
 DETACHED_SPEC_SNAPSHOT_FILENAME: str = ".swarm-detached-spec.json"
 
 
-def _launch_detached_run(*, spec_dict: dict[str, Any], input_mode: str) -> None:
+def _launch_detached_run(
+    *,
+    spec_dict: dict[str, Any],
+    input_mode: str,
+    auto_inject_guard: bool = False,
+) -> None:
     """T07.11 -- stage a snapshot and launch ``swarm run`` inside tmux.
 
     See the module-level T07.11 block above for the staged contract.
@@ -1358,6 +1363,9 @@ def _launch_detached_run(*, spec_dict: dict[str, Any], input_mode: str) -> None:
         "run",
         "--output",
         str(output_path.resolve()),
+        # The job schema refuses unknown fields, so this option travels as a
+        # flag: after the output value, with the staged job file still last.
+        *(["--auto-inject-guard"] if auto_inject_guard else []),
         str(snapshot_path.resolve()),
     ]
 
@@ -1855,7 +1863,11 @@ def run_cmd(
         # Stamp runtime.mode so the staged snapshot, manifest, and any
         # downstream consumer agree on the detached lifecycle.
         spec_dict.setdefault("runtime", {})["mode"] = "detached"
-        _launch_detached_run(spec_dict=spec_dict, input_mode=mode)
+        _launch_detached_run(
+            spec_dict=spec_dict,
+            input_mode=mode,
+            auto_inject_guard=auto_inject_guard,
+        )
         return  # _launch_detached_run raises click.exceptions.Exit.
 
     # Acquire before preflight can create a manifest or failure contract. Click's
diff --git a/tests/swarm/test_auto_inject_guard.py b/tests/swarm/test_auto_inject_guard.py
index 27b2df5bd..91155acb1 100644
--- a/tests/swarm/test_auto_inject_guard.py
+++ b/tests/swarm/test_auto_inject_guard.py
@@ -371,3 +371,93 @@ def test_auto_inject_guard_option_help_documents_migration() -> None:
     assert "FR-024" in result.output
     # Documents the §11.5 anchor.
     assert "§11.5" in result.output
+
+
+# ---------------------------------------------------------------------------
+# ``--detached`` passes the flag on to the background job (issue 1811)
+# ---------------------------------------------------------------------------
+
+
+def _detached_custom_job(tmp_path: Path, prompt_dir: str) -> Path:
+    """Write a ``custom`` lens job file; its job_id has no dot (tmux refuses one)."""
+    import json
+
+    from superclaude.cli.swarm.commands import _build_spec_from_lens
+
+    spec = _build_spec_from_lens("bare-review")
+    spec["job_id"] = "guard-detached-job"
+    spec["lens"] = "custom"
+    spec["custom_prompt_dir"] = prompt_dir
+    spec["prompt"]["system"] = ""
+    spec["prompt"]["user_template"] = ""
+    target = tmp_path / "target.txt"
+    target.write_text("Review this isolated guard flag target.\n" * 10)
+    spec["target"]["path"] = str(target)
+    spec["transport"]["kind"] = "stub"
+    path = tmp_path / "job.json"
+    path.write_text(json.dumps(spec), encoding="utf-8")
+    return path
+
+
+def _record_detached_launch(monkeypatch: pytest.MonkeyPatch) -> list:
+    from superclaude.cli.swarm import tmux as swarm_tmux
+
+    requests: list = []
+    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: True)
+
+    def launch(job_id, argv, **kwargs):
+        requests.append((argv, kwargs["cwd"]))
+        return swarm_tmux.session_name(job_id)
+
+    monkeypatch.setattr(swarm_tmux, "launch_detached", launch)
+    return requests
+
+
+def test_detached_passes_auto_inject_guard_to_the_child(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    import json
+
+    from superclaude.cli.swarm.commands import run_cmd
+
+    requests = _record_detached_launch(monkeypatch)
+    prompt_dir = tmp_path / "prompts"
+    prompt_dir.mkdir()
+    _write_three_files(prompt_dir)
+    job = _detached_custom_job(tmp_path, str(prompt_dir))
+    out = tmp_path / "out"
+
+    result = CliRunner().invoke(
+        run_cmd, [str(job), "--detached", "--auto-inject-guard", "--output", str(out)]
+    )
+
+    assert result.exit_code == 0, result.output
+    argv, _ = requests[0]
+    assert argv.count("--auto-inject-guard") == 1
+    assert argv[-2] == "--auto-inject-guard"
+    assert argv[5:7] == ["--output", str(out.resolve())]
+    assert argv[-1] == str((out / ".swarm-detached-spec.json").resolve())
+    staged = json.loads((out / ".swarm-detached-spec.json").read_text())
+    assert "auto_inject_guard" not in staged
+
+
+def test_detached_without_the_option_passes_no_flag(
+    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
+) -> None:
+    from superclaude.cli.swarm.commands import run_cmd
+
+    requests = _record_detached_launch(monkeypatch)
+    prompt_dir = tmp_path / "prompts"
+    prompt_dir.mkdir()
+    _write_three_files(
+        prompt_dir, system="Reviewer. " + CANONICAL_INJECTION_GUARD_SENTENCE
+    )
+    job = _detached_custom_job(tmp_path, str(prompt_dir))
+    out = tmp_path / "out"
+
+    result = CliRunner().invoke(run_cmd, [str(job), "--detached", "--output", str(out)])
+
+    assert result.exit_code == 0, result.output
+    argv, _ = requests[0]
+    assert "--auto-inject-guard" not in argv
+    assert argv[-1] == str((out / ".swarm-detached-spec.json").resolve())

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t2-fail.log (28 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t2-fail.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 19 items / 17 deselected / 2 selected

tests/swarm/test_auto_inject_guard.py F.                                 [100%]

=================================== FAILURES ===================================
_____________ test_detached_passes_auto_inject_guard_to_the_child ______________
tests/swarm/test_auto_inject_guard.py:436: in test_detached_passes_auto_inject_guard_to_the_child
    assert argv.count("--auto-inject-guard") == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = <built-in method count of list object at 0x72097379d340>('--auto-inject-guard')
E    +    where <built-in method count of list object at 0x72097379d340> = ['/home/coder/workspaces/worktrees/IronClaude/issue-1765/.venv/bin/python', '-m', 'superclaude.cli.main', 'swarm', 'run', '--output', ...].count
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/swarm/test_auto_inject_guard.py::test_detached_passes_auto_inject_guard_to_the_child
============ 1 failed, 1 passed, 17 deselected, 1 warning in 0.75s =============
rc=1
note: test_detached_without_the_option_passes_no_flag already passes before the change; it guards the no-flag case.

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t2-pass.log (19 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t2-pass.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 51 items

tests/swarm/test_auto_inject_guard.py ...................                [ 37%]
tests/swarm/test_tmux_detached.py ...........ss...................       [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=================== 49 passed, 2 skipped, 1 warning in 9.54s ===================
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
