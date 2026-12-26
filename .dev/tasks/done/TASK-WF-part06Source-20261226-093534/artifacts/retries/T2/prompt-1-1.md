df8a5c4b796b06bef6c482198f1e0ac02f44b120
Review one task for spec compliance.

Task brief: 
## Task 2: Let `swarm kill` run inside tmux

Depends on: Task 1

In `src/superclaude/cli/swarm/commands.py`. Source: Section 1, "In `kill_cmd` ... the \"tmux available\" check is deleted; a missing tmux is still reported with exit 2. Launch and attach keep the check", the acceptance check "`swarm kill` works with the `TMUX` variable set", the risk "`swarm kill` typed inside the job's own tmux session can end itself before it writes the final state (a known limit, stated in the help text)" and "Test that pins the old behaviour and must change"; Section 2, "Job control", second to fifth bullets.

- In `kill_cmd` (line 4454) delete the block on lines 4488 to 4495 (`if not swarm_tmux.is_tmux_available(): ...`). Killing a session does not nest sessions, so being inside tmux is no reason to refuse. A missing tmux program is still reported: `swarm_tmux.kill` raises `TmuxUnavailableError("tmux is not installed; cannot kill swarm session")` (`tmux.py` line 209) and the handler on lines 4497 to 4502 turns it into exit 2 with that text.
- The comment on line 4500 ("Race: tmux disappeared between is_tmux_available() and kill()") is replaced by one that says tmux is not installed.
- The docstring of `kill_cmd`: the exit-code entry for 2 (lines 4469 to 4472) no longer names "already nested inside a tmux session". The docstring is the help text of the command, and it gains the known limit in plain words: typed inside the job's own tmux session, the command can be ended together with that session before it writes the final state with `--output`; run it from another terminal. It also says in plain words that the command looks only in the terminal multiplexer server it is typed in, and that this rule was not tried: typed inside a server on another socket it does not find the job, so run it from outside that server (review finding F2).
- The comment block above the command: line 4345 no longer says "nested tmux session".
- `attach_cmd` (check on line 4280) and `_launch_detached_run` (check on line 1469) are not touched.

Write the tests first, in `tests/swarm/test_kill_cmd.py`.

- Kill inside tmux: with `TMUX` set in the environment, `shutil.which` patched to return a path and `swarm_tmux.kill` patched to record its call and return True, `swarm kill job-in` exits 0, the recorded call is `["job-in"]`, and `is_tmux_available` is not patched. Fails today (exit 2).
- The test that pins the old behaviour, `test_kill_tmux_unavailable_exits_usage` (lines 104 to 110): it no longer patches `is_tmux_available`; it patches `shutil.which` to return `None` and expects exit 2 and "tmux is not installed" on the error output. Fails today (the message is "tmux is not available").
- Help text: `swarm kill --help` exits 0 and its output, with runs of white space joined to one space, names the known limit (the words "own tmux session") and no longer holds "nested". Fails today.
- The four patches of `is_tmux_available` that no longer have any effect are removed: lines 121, 139, 155 (in the helper `_patch_tmux_killed`) and 305; the docstring of `test_kill_handles_tmux_unavailable_race` (line 304), which names the availability check, is reworded to match. No assertion of those tests changes.

Acceptance criteria:
- [T2.AC1] The new and changed tests fail before the change (`./artifacts/t2-fail.md`) and pass after it (`./artifacts/t2-pass.md`).
- [T2.AC2] After the change these files pass: `tests/swarm/test_kill_cmd.py`, `tests/swarm/test_attach_cmd.py` (attach still refuses inside tmux: `test_attach_tmux_unavailable_exits_usage` and the attach-inside-tmux case of Task 1), `tests/swarm/test_tmux_detached.py` and `tests/swarm/test_tmux_fallback.py` (launch keeps its check).
- [T2.AC3] `kill_cmd` holds no call of `is_tmux_available`; `commands.py` still calls it on the launch path and the attach path (two calls remain).
- [T2.AC4] With no tmux program, `swarm kill` exits 2 and prints "tmux is not installed; cannot kill swarm session".
- [T2.AC5] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:4454

Global constraints: 
## Constraints

- Scope is part 06 of the source only (findings C-0470, C-0638, C-0468, C-1152): three separate parts, each with its own tests. One passing part does not stand in for another. No new command option, no new field in any file a run writes.
- Line numbers in this plan were read at commit `14e7011bc`. Line numbers inside Section 1 of `./source.md` are older and are leads only; Section 2 of the source holds the current ones.
- Not changed: `src/superclaude/cli/swarm/merge.py` (it has a written limit on its content and length, enforced by tests); `session_name` in `src/superclaude/cli/swarm/tmux.py` (it names new sessions and appears in messages); the "tmux available" check of launch (`src/superclaude/cli/swarm/commands.py` line 1469) and of attach (line 4280); `list_swarm_sessions`. No old file in an output folder is deleted.
- No model call and no real swarm run. The job-control test that uses a real tmux server starts only `sleep`, uses a private socket folder (the `TMUX_TMPDIR` variable) with the `TMUX` variable removed, ends its own server when done, and is skipped when the tmux program is missing. The readiness tests give the script a made-up key value and never a real one. Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first: each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-part06Source-20261226-084437 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing and the skipped cases. Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares. A skipped tmux test is not proof: when the real-tmux test of Task 1 is skipped, `./artifacts/pr-notes.md` says so.
- Only the test files a task names are run while building. `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev`, `make verify-sync` and one full test run are the executor's gate before the single commit.
- No existing test is loosened. The one test that pins the old behaviour (`test_kill_tmux_unavailable_exits_usage`, `tests/swarm/test_kill_cmd.py` line 104) is changed in Task 2 and named in `./artifacts/pr-notes.md` with the reason.
- Documents: under `docs/swarm` only the passages Task 5 lists are corrected, each read at its current line number and edited only when this plan's code change makes it wrong. A passage outside that list is never edited; Task 6 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` and raised counts in `tests/ci_support/test_selection_check.py` (the line that holds `len(keep) == 219`), in the same commit. This plan adds tests only to four unmarked modules (Task 6 checks it).
- A generated record of more than 1000 lines is not committed; Task 6 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. One commit and one pull request, whose text says "Refs IronbellyOrg/IronClaude#1765 (part 06)" and uses no closing word; the text also includes from `./artifacts/pr-notes.md` the three limits that Section 2 of the source, "Standing limits for this part", names (review finding F3). No GitHub issue is created.

Start sha: df8a5c4b796b06bef6c482198f1e0ac02f44b120
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 489c4dd7f..6997d29f6 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -4342,7 +4342,7 @@ def attach_cmd(job_id: str) -> None:
 #
 #     * 0 -- session terminated cleanly OR no session was present
 #       (idempotent no-op per the AC "Idempotent (kill twice no-op)").
-#     * 2 -- usage error: tmux not installed / nested tmux session,
+#     * 2 -- usage error: tmux not installed,
 #       JOB_ID carries tmux-illegal characters, or ``--output`` points
 #       at an existing non-directory.
 #
@@ -4466,10 +4466,18 @@ def kill_cmd(job_id: str, output_dir: Optional[Path]) -> None:
         * 0 -- session terminated cleanly OR no live session was
           present (the AC "Idempotent (kill twice no-op)" branch --
           calling kill on an already-terminated job is a clean no-op).
-        * 2 -- usage error: tmux is not installed, the caller is
-          already nested inside a tmux session, ``JOB_ID`` carries
+        * 2 -- usage error: tmux is not installed, ``JOB_ID`` carries
           tmux-illegal characters, or ``--output`` points at a
           non-directory.
+
+    Known limits. Typed inside the job's own tmux session, this command
+    can be ended together with that session before it writes the final
+    state with ``--output``; run it from another terminal. The command
+    looks only in the tmux server it is typed in. Typed inside a tmux
+    server on another socket it does not find the job: it then reports
+    success (exit 0) and, with ``--output``, records the job as killed
+    although the job still runs, so run it from outside that server.
+    This case has not been tested.
     """
     # Lazy import keeps the module-load surface light for
     # ``validate`` / ``validate-lenses`` callers that never touch the
@@ -4485,19 +4493,10 @@ def kill_cmd(job_id: str, output_dir: Optional[Path]) -> None:
         click.echo(f"swarm kill: invalid job_id: {exc}", err=True)
         raise click.exceptions.Exit(EXIT_USAGE)
 
-    if not swarm_tmux.is_tmux_available():
-        click.echo(
-            "swarm kill: tmux is not available "
-            "(missing on PATH or already nested inside a tmux session); "
-            "detached jobs require tmux",
-            err=True,
-        )
-        raise click.exceptions.Exit(EXIT_USAGE)
-
     try:
         killed = swarm_tmux.kill(job_id)
     except swarm_tmux.TmuxUnavailableError as exc:
-        # Race: tmux disappeared between is_tmux_available() and kill().
+        # tmux is not installed: nothing to kill a session with.
         click.echo(f"swarm kill: {exc}", err=True)
         raise click.exceptions.Exit(EXIT_USAGE)
 
diff --git a/tests/swarm/test_kill_cmd.py b/tests/swarm/test_kill_cmd.py
index 046e534d9..e5e198f38 100644
--- a/tests/swarm/test_kill_cmd.py
+++ b/tests/swarm/test_kill_cmd.py
@@ -105,11 +105,43 @@ def test_kill_rejects_tmux_illegal_job_id() -> None:
 
 def test_kill_tmux_unavailable_exits_usage(monkeypatch) -> None:
     """tmux missing on PATH yields EXIT_USAGE with a clear stderr line."""
-    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: False)
+    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _name: None)
     runner = CliRunner()
     result = runner.invoke(swarm_group, ["kill", "job-x"])
     assert result.exit_code == EXIT_USAGE, result.output
-    assert "tmux is not available" in result.stderr
+    assert "tmux is not installed" in result.stderr
+
+
+def test_kill_runs_inside_tmux(monkeypatch) -> None:
+    """Typed inside tmux (``TMUX`` set), kill still reaches ``tmux.kill``.
+
+    ``is_tmux_available`` is not patched: killing a session nests nothing,
+    so being inside tmux is no reason to refuse.
+    """
+    calls: list[str] = []
+    monkeypatch.setenv("TMUX", "/tmp/tmux-0/default,1,0")
+    monkeypatch.setattr(swarm_tmux.shutil, "which", lambda _name: "/usr/bin/tmux")
+
+    def _fake_kill(job_id: str) -> bool:
+        calls.append(job_id)
+        return True
+
+    monkeypatch.setattr(swarm_tmux, "kill", _fake_kill)
+
+    runner = CliRunner()
+    result = runner.invoke(swarm_group, ["kill", "job-in"])
+    assert result.exit_code == EXIT_OK, result.output
+    assert calls == ["job-in"]
+
+
+def test_kill_help_states_known_limit_and_drops_nested() -> None:
+    """``--help`` names the own-session limit and no longer says "nested"."""
+    runner = CliRunner()
+    result = runner.invoke(swarm_group, ["kill", "--help"])
+    assert result.exit_code == 0, result.output
+    text = " ".join(result.output.split())
+    assert "own tmux session" in text
+    assert "nested" not in text
 
 
 # ---------------------------------------------------------------------------
@@ -120,7 +152,6 @@ def test_kill_tmux_unavailable_exits_usage(monkeypatch) -> None:
 def test_kill_present_session_calls_tmux_kill(monkeypatch) -> None:
     """When session exists, kill delegates to tmux.kill and exits 0."""
     calls: list[str] = []
-    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: True)
 
     def _fake_kill(job_id: str) -> bool:
         calls.append(job_id)
@@ -138,7 +169,6 @@ def test_kill_present_session_calls_tmux_kill(monkeypatch) -> None:
 
 def test_kill_missing_session_is_graceful_no_op(monkeypatch) -> None:
     """No live session => exit 0 with a diagnostic on stderr (idempotent)."""
-    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: True)
     monkeypatch.setattr(swarm_tmux, "kill", lambda _job_id: False)
 
     runner = CliRunner()
@@ -154,7 +184,6 @@ def test_kill_missing_session_is_graceful_no_op(monkeypatch) -> None:
 
 
 def _patch_tmux_killed(monkeypatch, killed: bool = True) -> None:
-    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: True)
     monkeypatch.setattr(swarm_tmux, "kill", lambda _job_id: killed)
 
 
@@ -303,8 +332,7 @@ def test_kill_creates_output_dir_when_missing(tmp_path: Path, monkeypatch) -> No
 
 
 def test_kill_handles_tmux_unavailable_race(monkeypatch) -> None:
-    """If tmux disappears between availability check and kill, EXIT_USAGE."""
-    monkeypatch.setattr(swarm_tmux, "is_tmux_available", lambda: True)
+    """If ``tmux.kill`` reports tmux unavailable, EXIT_USAGE with its message."""
 
     def _raise_unavailable(_job_id: str) -> bool:
         raise swarm_tmux.TmuxUnavailableError("tmux vanished")

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t2-fail.md (30 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t2-fail.md):
argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_kill_cmd.py -k 'unavailable_exits_usage or runs_inside or help_states_known_limit'
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=22 of=29 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t2-fail-20261226T094936Z-9e01199e.log sha256=9e01199e80728811de49d17cf5cdba4c48b383125daffb06245c31749e7b69bd bytes=2582 lines=29 redactions=0
@@ raw 2-18 sha256=47b0d2932db49c6a40a532f96f195aa9fa047670597167b03a54577ca9a606b8
=================================== FAILURES ===================================
____________________ test_kill_tmux_unavailable_exits_usage ____________________
tests/swarm/test_kill_cmd.py:112: in test_kill_tmux_unavailable_exits_usage
    assert "tmux is not installed" in result.stderr
E   AssertionError: assert 'tmux is not installed' in 'swarm kill: tmux is not available (missing on PATH or already nested inside a tmux session); detached jobs require tmux\n'
E    +  where 'swarm kill: tmux is not available (missing on PATH or already nested inside a tmux session); detached jobs require tmux\n' = <Result SystemExit(2)>.stderr
__________________________ test_kill_runs_inside_tmux __________________________
tests/swarm/test_kill_cmd.py:133: in test_kill_runs_inside_tmux
    assert result.exit_code == EXIT_OK, result.output
E   AssertionError: swarm kill: tmux is not available (missing on PATH or already nested inside a tmux session); detached jobs require tmux
E     
E   assert 2 == 0
E    +  where 2 = <Result SystemExit(2)>.exit_code
______________ test_kill_help_states_known_limit_and_drops_nested ______________
tests/swarm/test_kill_cmd.py:143: in test_kill_help_states_known_limit_and_drops_nested
    assert "own tmux session" in text
E   AssertionError: assert 'own tmux session' in 'Usage: swarm kill [OPTIONS] JOB_ID Terminate a detached swarm tmux session (T07.08 / FR-005). Tears down the live ``s...) observe the terminated job. When omitted, only the tmux session is torn down. -h, --help Show this message and exit.'
@@ raw 25-29 sha256=755818ca7dcef399f07e0f8a3f23dcb63fcbdfb08bf64638594aac726ec25f32
=========================== short test summary info ============================
FAILED tests/swarm/test_kill_cmd.py::test_kill_tmux_unavailable_exits_usage
FAILED tests/swarm/test_kill_cmd.py::test_kill_runs_inside_tmux - AssertionEr...
FAILED tests/swarm/test_kill_cmd.py::test_kill_help_states_known_limit_and_drops_nested
3 failed, 17 deselected, 1 warning in 2.00s

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t2-pass.md (91 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t2-pass.md):
argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_kill_cmd.py tests/swarm/test_attach_cmd.py tests/swarm/test_tmux_detached.py tests/swarm/test_tmux_fallback.py
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=84 of=99 truncated=no
... (middle left out; read the file for all of it) ...
PASSED tests/swarm/test_tmux_detached.py::test_detached_lens_run_carries_the_four_job_options
PASSED tests/swarm/test_tmux_detached.py::test_detached_job_file_without_options_keeps_job_values
PASSED tests/swarm/test_tmux_detached.py::test_detached_reviewers_out_of_range_is_refused_before_launch
PASSED tests/swarm/test_tmux_detached.py::test_detached_relative_target_is_staged_absolute_and_found
PASSED tests/swarm/test_tmux_detached.py::test_detached_absolute_target_is_staged_as_given
PASSED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_a_too_small_target
PASSED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_a_job_the_schema_refuses
PASSED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_a_bad_recipe_or_next_command_template[recipe-no-such-recipe-normalization.recipe]
PASSED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_a_bad_recipe_or_next_command_template[recommended_next_command_template-sc:reflect on {job_id-recommended_next_command_template]
PASSED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_an_empty_model_list
PASSED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_a_model_list_with_no_usable_name
PASSED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_a_proxy_variable_name_that_is_not_a_name[base_url_env]
PASSED tests/swarm/test_tmux_detached.py::test_detached_parent_refuses_a_proxy_variable_name_that_is_not_a_name[api_key_env]
PASSED tests/swarm/test_tmux_detached.py::test_detached_parent_check_does_not_write_into_the_staged_job
PASSED tests/swarm/test_tmux_detached.py::test_detached_staged_job_never_holds_the_server_key
PASSED tests/swarm/test_tmux_detached.py::test_detached_missing_server_settings_are_seen_only_by_the_child
PASSED tests/swarm/test_tmux_detached.py::test_detached_live_cli_child_publishes_completion[absolute]
PASSED tests/swarm/test_tmux_detached.py::test_detached_live_cli_child_publishes_completion[relative]
PASSED tests/swarm/test_tmux_fallback.py::test_is_tmux_available_false_when_path_missing
PASSED tests/swarm/test_tmux_fallback.py::test_run_cmd_detached_exits_usage_when_tmux_missing
PASSED tests/swarm/test_tmux_fallback.py::test_run_cmd_inline_default_succeeds_without_tmux
PASSED tests/swarm/test_tmux_fallback.py::test_runbook_documents_tmux_optional_fallback
SKIPPED [1] tests/swarm/test_tmux_detached.py:117: this branch only fires when tmux is absent
SKIPPED [1] tests/swarm/test_tmux_detached.py:130: patched-tmux path covers monkeypatched absence
80 passed, 2 skipped, 1 warning in 17.55s

Codegraph context
index_state: fresh
checked_at: 2026-12-26T09:46:30Z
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
