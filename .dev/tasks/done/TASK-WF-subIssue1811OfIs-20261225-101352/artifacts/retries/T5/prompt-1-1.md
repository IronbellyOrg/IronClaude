350b4e754f59c4a40ad82ab84b0d788b220bda41
Review one task for spec compliance.

Task brief: 
## Task 5: Add the test that classifies every option of `run_cmd`, and the pull request notes

Depends on: Task 4

In `tests/swarm/test_swarm_run_inputs.py`, add three written sets of parameter names and a small helper that returns the parameter names of a command that are in none of the sets or in more than one. Source: section D2, last row of the failing-first table; sub-issue last test row.

- Carried in the job file: `spec_path`, `stdin_mode`, `lens`, `target_path`, `output_dir`, `transport_kind`, `reviewers`, `target_line_cap`, `timeout_sec`, `label`. The child's `--output` argument is derived from the job's output folder, so `output_dir` is counted here and not as a child flag.
- Passed as a child flag: `auto_inject_guard`.
- Used by the parent only: `resume_job_id`, `force_relens`, `detached`, `tui`.

The test reads the names from `run_cmd.params` (`src/superclaude/cli/swarm/commands.py`, options declared at lines 1437 to 1615) and asserts that the helper returns nothing and that no written name is missing from `run_cmd.params`. A second test builds a throwaway Click command with one extra option and asserts that the helper names it, which shows that a new unclassified option fails the first test.

Also write `./artifacts/pr-notes.md` with the three sentences the pull request must carry: `--detached --reviewers 9` (out of range) is now refused before launch, where it was accepted and ignored; the job record of a background run now holds the absolute target path; a background job that is refused for a reason only it can see leaves no state file (stated limit of the source). Add one line that names the saved failing and passing logs under `./artifacts/` (F7).

Acceptance criteria:
- [T5.AC1] `./artifacts/t5-pass.log` holds the run of `uv run pytest tests/swarm/test_swarm_run_inputs.py` with every test passing. There is no failing-first log for the classification test, because it describes the options as they are after Tasks 1 and 2; the second test is the proof that an unclassified option is caught.
- [T5.AC2] Every parameter of `run_cmd` is in exactly one of the three sets, and the sets name no parameter that does not exist.
- [T5.AC3] `./artifacts/pr-notes.md` exists and holds the three sentences.
- [T5.AC4] No file under `src/` changes in this task.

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

Start sha: 350b4e754f59c4a40ad82ab84b0d788b220bda41
Diff against the start snapshot: 
diff --git a/tests/swarm/test_swarm_run_inputs.py b/tests/swarm/test_swarm_run_inputs.py
index 214ab5cfb..b82b2e40b 100644
--- a/tests/swarm/test_swarm_run_inputs.py
+++ b/tests/swarm/test_swarm_run_inputs.py
@@ -516,3 +516,55 @@ def test_help_documents_all_three_input_modes() -> None:
     # operators learn it's a full-spec shortcut rather than a parsing
     # hint for spec files.
     assert "FR-020" in result.output or "Expands lens defaults" in result.output
+
+
+# ---------------------------------------------------------------------------
+# Every ``swarm run`` option says how it reaches a ``--detached`` job
+# (issue 1811). A new option that is in none of the three sets fails here,
+# so it cannot be dropped from background runs unnoticed.
+# ---------------------------------------------------------------------------
+
+# Written into the staged job file. ``output_dir`` is here because the
+# child's ``--output`` argument is derived from the job's output folder.
+_CARRIED_IN_JOB_FILE = {
+    "spec_path",
+    "stdin_mode",
+    "lens",
+    "target_path",
+    "output_dir",
+    "transport_kind",
+    "reviewers",
+    "target_line_cap",
+    "timeout_sec",
+    "label",
+}
+_PASSED_AS_CHILD_FLAG = {"auto_inject_guard"}
+_USED_BY_PARENT_ONLY = {"resume_job_id", "force_relens", "detached", "tui"}
+_OPTION_SETS = (_CARRIED_IN_JOB_FILE, _PASSED_AS_CHILD_FLAG, _USED_BY_PARENT_ONLY)
+
+
+def _misclassified_params(command: Any) -> list[str]:
+    """Parameter names of ``command`` in none of the sets, or in more than one."""
+    return sorted(
+        param.name
+        for param in command.params
+        if sum(param.name in names for names in _OPTION_SETS) != 1
+    )
+
+
+def test_every_run_option_is_classified_for_detached_runs() -> None:
+    assert _misclassified_params(run_cmd) == []
+    written = set().union(*_OPTION_SETS)
+    assert written - {param.name for param in run_cmd.params} == set()
+
+
+def test_an_unclassified_option_is_named() -> None:
+    import click
+
+    @click.command()
+    @click.option("--lens")
+    @click.option("--brand-new-option")
+    def throwaway(lens: str, brand_new_option: str) -> None:
+        """Stand-in command with one option no set names."""
+
+    assert _misclassified_params(throwaway) == ["brand_new_option"]

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/pr-notes.md (9 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/pr-notes.md):
# Pull request notes for sub-issue 1811 (background swarm runs keep their options)

The pull request must carry these three sentences:

1. `--detached --reviewers 9` (out of range) is now refused before launch, where it was accepted and ignored.
2. The job record of a background run now holds the absolute target path.
3. A background job that is refused for a reason only it can see leaves no state file (stated limit of the source).

Saved failing and passing logs under `./artifacts/`: `t1-fail.log`, `t1-move-swarm.log`, `t1-pass.log`, `t2-fail.log`, `t2-pass.log`, `t3-fail.log`, `t3-pass.log`, `t4-fail.log`, `t4-pass.log`, `t5-pass.log`.

New file .dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t5-pass.log (18 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352/artifacts/t5-pass.log):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1765
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collected 18 items

tests/swarm/test_swarm_run_inputs.py ..................                  [100%]

=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1765/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 18 passed, 1 warning in 0.71s =========================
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
