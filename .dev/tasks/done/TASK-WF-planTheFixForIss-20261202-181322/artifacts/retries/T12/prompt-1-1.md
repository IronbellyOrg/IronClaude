b588f51a10c464de55b46c60fab311d339fd34cd
Review one task for spec compliance.

Task brief: Task 12: Add the paid-run gate (depends on Task 8). Add the gate named in the design: the `paid_real` marker to the `markers` list in `pyproject.toml` (the list sits under `[tool.pytest.ini_options]`, which uses `--strict-markers`), a `--paid-run` option and the skip logic in `tests/conftest.py` (module skipped unless both the environment variable `IRONCLAUDE_PAID_RUN=1` and the option are set), and a small cost and call counter helper in `tests/paid/__init__.py` and `tests/paid/budget.py` that stops the run at the cap of 25 USD or 600 calls and aborts when any transcript model id contains "opus". Read `tests/skills/test_api_error_recovery_run.py` (gate at line 388 is only `shutil.which("claude")`) and `src/superclaude/cli/eval/suites/real.yaml` first and reuse their harness approach where it fits; do not copy them.
Acceptance criteria:
- T12.AC1: `uv run pytest tests/paid -q` collects and skips every `paid_real` test with a message naming the two switches (the budget unit test still runs); with only one switch set the `paid_real` tests still skip.
- T12.AC2: A unit test in `tests/paid/test_budget.py` shows the counter stops at the cap and rejects an opus model id.
- T12.AC3: `uv run pytest` over the whole suite still passes with `--strict-markers`.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): the only paid_real test so far is a zero-cost canary, `tests/paid/test_gate_canary.py` (Task 13 adds the real ones). Untracked files in the touched set (read them in full): `tests/paid/__init__.py`, `budget.py`, `test_budget.py`, `test_gate_canary.py`. Evidence logs in `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/`: `t12-gate.log` (the suite under no switch, the option only, the variable only, both), `t12-full-suite.log` (the whole suite after `make sync-dev`: 30763 passed, 61 skipped, 3 failed) and `t12-rerun.log`. The 3 failures are environmental and unrelated to this task: two tests in tests/cli/eval/test_claude_process_adapter.py failed with "No module named ruff" in the project venv (fixed by `uv pip install ruff` in the venv, an environment step, not a repo change; they pass in `t12-rerun.log`), and tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message made zero requests to its scripted gateway (it was written for Claude Code 2.1.332 and 2.1.334 is installed; it uses neither this task's files nor any file changed by this plan). The first full run stopped at 1 failure because `.claude/` was not yet synced in this worktree; `make sync-dev` (gitignored output, nothing staged) fixed that.
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: b588f51a10c464de55b46c60fab311d339fd34cd
Diff against the start snapshot: Diff against the start snapshot (tracked files this task changed):
```diff
diff --git a/pyproject.toml b/pyproject.toml
index 718226f99..4a038a7bc 100644
--- a/pyproject.toml
+++ b/pyproject.toml
@@ -146,6 +146,7 @@ markers = [
     "p0: P0 priority acceptance tests",
     "regression: Mandatory regression-gate tests (e.g. TM-0 per-phase turn-budget starvation guard)",
     "observe_real_process: observer test that may start a real child process (lifts the subprocess guard)",
+    "paid_real: real model sessions that cost money (issue 980); skipped unless BOTH the --paid-run option and IRONCLAUDE_PAID_RUN=1 are set",
 ]
 
 [tool.coverage.run]
diff --git a/tests/conftest.py b/tests/conftest.py
index 094d0f28e..8c6f91139 100644
--- a/tests/conftest.py
+++ b/tests/conftest.py
@@ -5,10 +5,13 @@ This file is automatically loaded by pytest and provides
 shared fixtures available to all test modules.
 """
 
+import os
 from pathlib import Path
 
 import pytest
 
+from tests.paid.budget import SKIP_REASON, switches_on
+
 # Exclude tests that require optional dependencies not in the project's declared deps.
 collect_ignore = [
     "sprint/test_property_based.py",  # requires 'hypothesis' (not a declared dependency)
@@ -25,6 +28,27 @@ _FU002_MISTAKES_DIR = _FU002_REPO_ROOT / "docs" / "mistakes"
 _FU002_SOLUTIONS_FILE = _FU002_REPO_ROOT / "docs" / "memory" / "solutions_learned.jsonl"
 
 
+def pytest_addoption(parser):
+    """The first of the two switches of the paid suite (issue 980); the second is the env var."""
+    parser.addoption(
+        "--paid-run",
+        action="store_true",
+        default=False,
+        help="Allow tests marked paid_real (real model sessions that cost money). "
+        "They also need IRONCLAUDE_PAID_RUN=1.",
+    )
+
+
+def pytest_collection_modifyitems(config, items):
+    """Skip every ``paid_real`` test unless BOTH switches are set; one switch alone skips."""
+    if switches_on(config.getoption("--paid-run"), os.environ):
+        return
+    skip = pytest.mark.skip(reason=SKIP_REASON)
+    for item in items:
+        if "paid_real" in item.keywords:
+            item.add_marker(skip)
+
+
 @pytest.fixture(scope="session", autouse=True)
 def _pollution_snapshot():
     """
```
Untracked files in the touched set (read their full current contents): tests/paid/__init__.py, tests/paid/budget.py, tests/paid/test_budget.py, tests/paid/test_gate_canary.py.
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: tests/conftest.py now imports tests.paid.budget (new); pyproject markers are read by pytest only.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
