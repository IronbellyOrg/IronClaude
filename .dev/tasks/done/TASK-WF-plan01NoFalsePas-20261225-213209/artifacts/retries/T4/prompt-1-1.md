7cdd4cfd67a9dd3eb1cd1f0c2f953ed2bb232ee2
Review one task for spec compliance.

Task brief: 
## Task 4: Print the warning of `eval run` on stderr with and without `--json`

Depends on: Task 2, Task 3

Source item 3. In `eval_run` in `src/superclaude/cli/eval/commands.py` the warning `eval run: WARNING: _NullLifecycleExecutor active — non-production executor selected; run results MUST NOT be treated as authoritative.` is printed with `click.echo(..., err=True)` only when the factory carries the tag and `--json` is not given. The comment block above the condition says that `--json` must suppress it because the test runner mixes stderr into standard output. That is no longer the reason to hide it: the warning goes to stderr, standard output stays valid JSON, and tests read `result.stdout`.

First add the test `test_json_run_prints_the_warning_on_stderr(clean_claude_home, allowlisted_output_dir)` to `tests/cli/eval/test_eval_run.py`: it runs `eval run --suite eval_smoke --output-dir <dir> --json` in process and asserts that `NullLifecycleExecutor` is in `result.stderr` and that `json.loads(result.stdout)` succeeds. Run the file and save the output (the test must fail). Then change the condition to `if no_executor:` (the value Task 3 reads once), keep the warning text unchanged, and rewrite the comment block above it: the warning is printed once per run on stderr, with and without `--json`; the tag is read from the factory without building an executor; a factory without the tag prints no warning.

Acceptance criteria:
- `./artifacts/t4-red.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` taken after adding the test and before the change: `test_json_run_prints_the_warning_on_stderr` fails and every other test of the file passes.
- `./artifacts/t4-green.log` holds the output of the same command after the change: all tests pass, among them `test_run_emits_warning_when_null_lifecycle_executor_active` (the warning without `--json`), `test_run_json_emits_summary_to_stdout` (standard output is still JSON) and `test_injected_executor_still_reports_pass` (no warning for an untagged factory).
- The warning text in `src/superclaude/cli/eval/commands.py` is unchanged, character for character; the condition no longer mentions `as_json`; the comment above it no longer says that `--json` suppresses the warning.
- `./artifacts/t4-no-pty.log` holds the output of `uv run pytest tests/cli/eval/test_no_pty_exclusion.py -q` after the change: all tests pass (the file parses `result.stdout` since Task 2).
- Start state: none, reads no runtime id at start: src/superclaude/cli/eval/commands.py:1681

AC ids (in source order):
T4.AC1: `./artifacts/t4-red.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` taken after adding the test and before the change: `test_json_run_prints_the_warning_on_stderr` fails and every other test of the file passes.
T4.AC2: `./artifacts/t4-green.log` holds the output of the same command after the change: all tests pass, among them `test_run_emits_warning_when_null_lifecycle_executor_active` (the warning without `--json`), `test_run_json_emits_summary_to_stdout` (standard output is still JSON) and `test_injected_executor_still_reports_pass` (no warning for an untagged factory).
T4.AC3: The warning text in `src/superclaude/cli/eval/commands.py` is unchanged, character for character; the condition no longer mentions `as_json`; the comment above it no longer says that `--json` suppresses the warning.
T4.AC4: `./artifacts/t4-no-pty.log` holds the output of `uv run pytest tests/cli/eval/test_no_pty_exclusion.py -q` after the change: all tests pass (the file parses `result.stdout` since Task 2).
T4.AC5: Start state: none, reads no runtime id at start: src/superclaude/cli/eval/commands.py:1681

Global constraints: 
## Constraints

- Owner answer on how a not-run evaluation is reported, given in chat to the coordinator on 2026-12-25 at 20:41 UTC and relayed by the coordinator (message msg_ffa639bb0bef). The question put to the owner was: until the evaluation tool can really run evaluations, should `superclaude eval run` report each evaluation as skipped or as errored. The owner's own words, verbatim: "eval tool reports as skipped". So the shipped value of `_NOT_RUN` is the SKIPPED one. The ERRORED value is never shipped; it appears only as the second value in the test `test_not_run_status_is_one_switch`.
- Only these files change: `src/superclaude/cli/eval/commands.py`, `tests/cli/eval/conftest.py`, `tests/cli/eval/test_eval_run.py`, `tests/cli/eval/test_no_pty_exclusion.py`, `docs/eval/runtime.md`, `docs/eval/validation-commands.md`. Evidence goes under `./artifacts/`.
- Issue 924 also plans edits to `src/superclaude/cli/eval/commands.py`. The changes there stay small: one constant, one value read once, one branch in `run_one`, the warning condition, and the comments and docstrings that describe them.
- Not changed: the rule in `src/superclaude/cli/eval/runner.py` that an empty list of checks is PASS; `src/superclaude/cli/eval/coverage.py`; `src/superclaude/cli/eval/models.py`; the summary schema; `src/superclaude/cli/eval/pty/CHECKLIST.md`, `src/superclaude/cli/eval/pty/PROVENANCE.md`, `NOTICE`. No new field is added to any JSON output. The class `_NullLifecycleExecutor`, the function `_resolve_executor_factory` and its tag `produces_null_executor` stay.
- Not built: a real executor; connecting the checks of a suite file; `--no-mcp`.
- No real evaluation run and no model call. A run without an executor starts no model and is allowed.
- Texts outside the allowed files that describe the warning (`docs/user-guide/eval-pipeline.md`, `src/superclaude/agents/eval-run-reporter.md`, the files of `src/superclaude/skills/sc-cli-eval-protocol/`) are not changed here; the pull request names them as a follow-up.
- The pull request text is written at the pull request step, not by a task: one line for audit finding C-0379 (fixed, with the commit), the `summary.json` saved by Task 5, "Refs" with sub-issue 1828 and with issue 1763, and no closing word.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run twice: before the first edit as the baseline (Task 1, R2:M4) and in Task 5 before the commit.
- Use `uv` for every Python command.
- (R2:M3) Scheduling: this part may be built beside parts 2, 3, 4 and 7 of issue 1763, must not be built beside parts 5 and 6 (they need it), and merges first.

Start sha: 7cdd4cfd67a9dd3eb1cd1f0c2f953ed2bb232ee2
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/eval/commands.py b/src/superclaude/cli/eval/commands.py
index c0c234c96..bb3702b4c 100644
--- a/src/superclaude/cli/eval/commands.py
+++ b/src/superclaude/cli/eval/commands.py
@@ -1914,26 +1914,16 @@ def eval_run(
     executor_factory = _resolve_executor_factory()
     no_executor = getattr(executor_factory, "produces_null_executor", False)
 
-    # M2: emit a one-shot stderr WARNING when the resolved factory returns
-    # ``_NullLifecycleExecutor`` so operators cannot mistake null-runner
-    # results for authoritative ones. Sampling once at orchestrator startup
-    # (NOT inside ``_run_one_spec``) means the WARNING fires even when every
-    # eval is SKIPPED via ``--no-pty``-and-``no_pty:skip`` short-circuit, and
-    # a future test that monkeypatches ``_resolve_executor_factory`` to inject
-    # a real executor will correctly NOT see the WARNING. The ``--json``
-    # guard keeps machine-readable stdout clean — CliRunner mixes stderr
-    # into stdout by default and downstream tools parsing the JSON payload
-    # cannot tolerate the WARNING prefix.
-    # We classify by inspecting the ``produces_null_executor`` attribute the
-    # factory carries (set in ``_resolve_executor_factory``) rather than by
-    # calling ``executor_factory()`` and discarding the result. When M5 / M6
-    # lands ``ClaudeProcessAdapter + PtyDriver`` the real executor's
-    # constructor will allocate PTY descriptors / helper threads / scratch
-    # dirs; instantiating-and-discarding here would leak those resources
-    # before per-spec orchestration even starts. Test monkeypatches that
-    # inject real executors simply won't set the attribute, so the WARNING
-    # correctly suppresses.
-    if getattr(executor_factory, "produces_null_executor", False) and not as_json:
+    # M2: print the WARNING once per run, on stderr, with and without
+    # ``--json`` (stdout stays pure JSON), so nobody mistakes the results of
+    # a run without an executor for authoritative ones. It is printed here,
+    # not per spec, so it also appears when ``--no-pty`` skips every eval.
+    # ``no_executor`` is the ``produces_null_executor`` tag read from the
+    # factory above, without building an executor (a real executor's
+    # constructor will allocate PTY descriptors, threads and scratch dirs).
+    # A factory without the tag, such as one a test injects, prints no
+    # WARNING.
+    if no_executor:
         click.echo(
             "eval run: WARNING: _NullLifecycleExecutor active — "
             "non-production executor selected; run results MUST NOT be "
diff --git a/tests/cli/eval/test_eval_run.py b/tests/cli/eval/test_eval_run.py
index 6fe9aae7b..2cb685ae6 100644
--- a/tests/cli/eval/test_eval_run.py
+++ b/tests/cli/eval/test_eval_run.py
@@ -956,3 +956,14 @@ def test_not_run_status_is_one_switch(
         for row in payload["evals"]:
             assert row["error_class"] == "builtins.NotImplementedError"
             assert row["skip_reason"] is None
+
+
+def test_json_run_prints_the_warning_on_stderr(
+    clean_claude_home: Path,
+    allowlisted_output_dir: Path,
+) -> None:
+    """``--json`` keeps stdout pure JSON and still warns on stderr."""
+    result = _run_smoke_json(allowlisted_output_dir / "json-warning")
+
+    assert "NullLifecycleExecutor" in (result.stderr or "")
+    json.loads(result.stdout)

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t4-red.log ---
=================================== FAILURES ===================================
__________________ test_json_run_prints_the_warning_on_stderr __________________
tests/cli/eval/test_eval_run.py:968: in test_json_run_prints_the_warning_on_stderr
    assert "NullLifecycleExecutor" in (result.stderr or "")
E   AssertionError: assert 'NullLifecycleExecutor' in (('' or ''))
E    +  where '' = <Result okay>.stderr
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/cli/eval/test_eval_run.py::test_json_run_prints_the_warning_on_stderr
1 failed, 25 passed, 1 warning in 3.22s

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t4-green.log ---
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
26 passed, 1 warning in 2.23s

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-plan01NoFalsePas-20261225-213209/artifacts/t4-no-pty.log ---
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1763/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1763
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
14 passed, 1 warning in 1.13s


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
