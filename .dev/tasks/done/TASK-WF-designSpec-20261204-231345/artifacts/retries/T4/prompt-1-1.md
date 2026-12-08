337ca558cd474c1b80ea87263974d715ed46d00b
Review one task for spec compliance.

Task brief: ## Task 4: Add paid_test_title and use it in Suite._terminal

Source section 5.1 (U1-R10, DD-10). In `tests/paid/harness.py` add the pure function `paid_test_title(run_id: str | None, name: str) -> str` returning `paid-test:<run id>:<name>`, or `paid-test:pending:<name>` when the Run does not exist yet, and have `Suite._terminal(title)` pass that value to `terminal create --title`. The harness does not import product sweep code. Callers of `_terminal` (`setup`, `_claude`, the C4 test) pass a name only and need no change.

Acceptance criteria:
T4.AC1: A free test in `tests/paid/test_harness.py` checks both forms of `paid_test_title` (with a Run id and with `None` or empty giving `pending`) and checks through a stub that `Suite._terminal` passes the built title to `terminal create --title`.
T4.AC2: The coordinator terminal, created before `run-create`, gets the `pending` form (accepted risk INV-002).
T4.AC3: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: 337ca558cd474c1b80ea87263974d715ed46d00b
Diff against the start snapshot: 
diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index a7d0463bf..8ed055a23 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -178,6 +178,13 @@ def env_prefix(
     return " ".join(f"{k}={shlex.quote(v)}" for k, v in pairs.items())
 
 
+def paid_test_title(run_id: str | None, name: str) -> str:
+    """The terminal title of a paid-suite session: ``paid-test:<run id>:<name>``.
+
+    The coordinator's terminal is created before ``run-create``, so it gets ``pending``."""
+    return f"paid-test:{run_id or 'pending'}:{name}"
+
+
 def claude_command(prefix: str, model: str, session_id: str, prompt: str) -> str:
     """One shell line that starts an interactive Claude session with its first prompt."""
     one_line = " ".join(prompt.split())
@@ -321,9 +328,11 @@ class Suite:
                                         coordinator_terminal)  # fmt: skip
         threading.Thread(target=self._ticker, daemon=True).start()
 
-    def _terminal(self, title: str) -> str:
+    def _terminal(self, name: str) -> str:
+        """Create a terminal titled ``paid-test:<run id>:<name>`` (``pending`` before the Run)."""
         res = self.orca.call(
-            "terminal", "create", "--worktree", f"path:{self.worktree}", "--title", title
+            "terminal", "create", "--worktree", f"path:{self.worktree}",
+            "--title", paid_test_title(self.run_id, name),
         )  # fmt: skip
         handle = find_key(res, "handle")
         if not isinstance(handle, str):
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 695ef6336..2b7b3ddef 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1174,3 +1174,44 @@ def test_net_command_holds_exactly_one_ledger_assignment(tmp_path):
     for verb in ("check", "send"):
         assert suite.net_command(verb).count(f"{LEDGER_ENV}=") == 1
     assert f"{LEDGER_ENV}={tmp_path / 'asks.json'}" in suite.net_command("check")
+
+
+# --- the terminal title names the paid suite and its Run (issue 1142, Task 4) --------------------
+
+
+def test_paid_test_title_has_a_run_form_and_a_pending_form():
+    assert harness.paid_test_title("run_0123456789ab", "c4-worker") == (
+        "paid-test:run_0123456789ab:c4-worker"
+    )
+    for no_run in (None, ""):
+        assert harness.paid_test_title(no_run, "coordinator") == (
+            "paid-test:pending:coordinator"
+        )
+
+
+def test_suite_terminal_passes_the_built_title_and_the_coordinator_is_pending(tmp_path):
+    calls = []
+
+    def runner(args):
+        calls.append(args)
+        return 0, json.dumps({"ok": True, "result": {"handle": "term_1"}})
+
+    suite = harness.Suite(
+        repo=Path("/r"), work=tmp_path, evidence=tmp_path / "ev", orca=Orca(runner)
+    )
+    assert (
+        suite._terminal("coordinator") == "term_1"
+    )  # no Run yet: setup's first terminal
+    suite.run_id = "run_0123456789ab"
+    suite._terminal("c4-worker")
+    titles = [
+        a[a.index("--title") + 1] for a in calls if a[:2] == ["terminal", "create"]
+    ]
+    assert titles == [
+        "paid-test:pending:coordinator",
+        "paid-test:run_0123456789ab:c4-worker",
+    ]
+    setup = inspect.getsource(harness.Suite.setup)
+    # the coordinator terminal is created before `run-create`, the relay terminal after it
+    assert setup.index('_terminal("coordinator")') < setup.index("run-create")
+    assert setup.index("run-create") < setup.index('_terminal("relay")')


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): Callers of Suite._terminal: Suite.setup (coordinator, relay), Suite._claude (name), tests/paid/test_terminal_asks_real.py:295 (suite._terminal('c4-worker')); all pass a name only and keep working; the parameter was renamed title -> name (all callers positional).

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
