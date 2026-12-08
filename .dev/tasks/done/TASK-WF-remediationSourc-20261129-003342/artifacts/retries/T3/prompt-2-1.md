5c9b0be5ef7e9621d3882a924ea62607c00d3dc5
Review one task for spec compliance.

Task brief: ## Task 3: Add the environment test to tests/unit/test_ccsession_tiers.py and observe it fail on the current _real_launch

Depends on: Task 2

Insert the test below in `tests/unit/test_ccsession_tiers.py` directly after the function `_real_launch` (before `test_free_port_clear_of_skips_a_port_in_the_shim_window`). The module already imports `os`, `subprocess` and `pytest`. The test captures the `env=` that `_real_launch` hands to `subprocess.run` (the one call at line 1977-1984), so it fails if `os.environ.copy()` comes back anywhere inside `_real_launch`. The allowed set is a literal in the test on purpose (it is not imported from production code).

```python
def test_real_launch_gives_the_script_only_an_allowed_environment(tmp_path, monkeypatch):
    leaks = {n: f"sentinel-{n.lower()}" for n in (
        "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_API_KEY", "LITELLM_API_KEY", "GITHUB_TOKEN",
        "CODER_WORKSPACE_OWNER_NAME", "ORCA_TERMINAL_HANDLE", "CCSESSION_COOLDOWN_SECONDS",
        "CC_SHIM_PORT", "SENTINEL_UNRELATED")}
    for name, value in leaks.items():
        monkeypatch.setenv(name, value)
    seen = {}

    def fake_run(cmd, **kwargs):
        seen["env"] = kwargs["env"]
        (tmp_path / "seen").write_text("http://127.0.0.1:1\n")
        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

    monkeypatch.setattr(subprocess, "run", fake_run)
    _real_launch(tmp_path, None, "--shim", upstream="http://127.0.0.1:1", CCSESSION_TIERS="0")
    env = seen["env"]
    assert not set(leaks) & set(env)
    assert not [v for v in leaks.values() if any(v in x for x in env.values())]
    assert env["PATH"] == os.environ["PATH"] and env["CCSESSION_TIERS"] == "0"
    assert env["CCSESSION_MODELS_REFRESH"] == "0"
    assert set(env) <= {"PATH", "HOME", "CLAUDE_BIN", "ANTHROPIC_BASE_URL", "CC_SHIM_SCRIPT",
                        "SEEN_FILE", "AIDEV_AI_DEFAULTS_PATH", "CCSESSION_MODELS_REFRESH",
                        "CCSESSION_TIERS"}
```

Before writing it, confirm in `tests/unit/test_ccsession_tiers.py` that `_real_launch` calls `subprocess.run` exactly once, that `upstream` is popped from `extra` (every caller passes it as a keyword), and that `subprocess` is imported at module level; the test depends on all three.

Acceptance criteria:
- T3.AC1: `test_real_launch_gives_the_script_only_an_allowed_environment` exists in `tests/unit/test_ccsession_tiers.py`, `uv run ruff check tests/unit/test_ccsession_tiers.py` reports no new finding, `uvx ruff@0.15.20 format tests/unit/test_ccsession_tiers.py` was run before the red run (M-3), and no second function named `_launch_env` is added (`grep -c "^def _launch_env" tests/unit/test_ccsession_tiers.py` prints 1).
- T3.AC2: Before Task 4, `uv run pytest tests/unit/test_ccsession_tiers.py -k allowed_environment -v` FAILS on the unmodified `_real_launch` because the sentinel names are present in the captured environment; the output is saved to `./artifacts/t3-red.log`.

(AC ids: T3.AC1 to T3.AC2)
Global constraints: ## Constraints

- Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py` and do not touch the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, `ccsession` port loop).
- Do not define a second function named `_launch_env`: one already exists at `tests/unit/test_ccsession_tiers.py` line 391 with five callers. The sibling `os.environ.copy()` uses elsewhere in the test files are out of scope (a follow-up issue is filed by the owner).
- Put every statement of new Python test code on its own line (no `a; b`), because the repo's ruff selects E, F, I, N, W and TID and rejects semicolon-joined statements.
- The allowed list for `_real_launch` starts with PATH only (plus the explicit settings the helper already sets and `CCSESSION_MODELS_REFRESH`); widen it only by a named variable when a named test goes red, citing the test and the variable's reader.
- Keep the refusal text, its two stderr lines and its `exit 1` unchanged; keep the helper's stderr visible (no redirect at the `shim-upstream-check` call). A reason counts as non-empty by the plain `-n` test on the helper's output, so a whitespace-only reason is a reason (M-6); record that decision in the pull request body.
- The 30 repeat runs of the tier test file named in the issue are the owner step at the end of this plan (M-1), run in CI once a pull request is open. It is not a task, because `/sc:implement` cannot finish a task that needs a pull request while none exists; the owner records its result in the issue. If the fix for issue 352 (pull request 908) already explains the earlier failures, the owner says so in the pull request and keeps the run count at one batch.
- The pipeline-hardening closure stays recorded as blocked: the positive witness in Task 2 and an off-path review (`/sc:reflect --mode post`, which must include dirty and staged work) are the proofs still owed.
Start sha: 5c9b0be5ef7e9621d3882a924ea62607c00d3dc5
Diff against the start snapshot: diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index bebaa0a65..c2e48db6d 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -1995,6 +1995,63 @@ def _real_launch(tmp_path: Path, port: int | None, *args: str, **extra: str):
     return proc.stderr, (tmp_path / "seen").read_text().strip()
 
 
+def test_real_launch_gives_the_script_only_an_allowed_environment(
+    tmp_path, monkeypatch
+):
+    leaks = {
+        n: f"sentinel-{n.lower()}"
+        for n in (
+            "ANTHROPIC_AUTH_TOKEN",
+            "ANTHROPIC_API_KEY",
+            "LITELLM_API_KEY",
+            "GITHUB_TOKEN",
+            "CODER_WORKSPACE_OWNER_NAME",
+            "ORCA_TERMINAL_HANDLE",
+            "CCSESSION_COOLDOWN_SECONDS",
+            "CC_SHIM_PORT",
+            "SENTINEL_UNRELATED",
+        )
+    }
+    for name, value in leaks.items():
+        monkeypatch.setenv(name, value)
+    seen = {}
+
+    def fake_run(cmd, **kwargs):
+        seen["env"] = kwargs["env"]
+        (tmp_path / "seen").write_text("http://127.0.0.1:1\n")
+        return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
+
+    monkeypatch.setattr(subprocess, "run", fake_run)
+    _real_launch(
+        tmp_path, None, "--shim", upstream="http://127.0.0.1:1", CCSESSION_TIERS="0"
+    )
+    env = seen["env"]
+    # Every assertion below names variables only: a failing run must never print
+    # the environment's values, which can hold real credentials.
+    leaked_names = sorted(set(leaks) & set(env))
+    assert not leaked_names, f"names that reached the script: {leaked_names}"
+    leaked_values = sorted(
+        n for n, v in leaks.items() if any(v in x for x in env.values())
+    )
+    assert not leaked_values, f"values that reached the script: {leaked_values}"
+    assert env["PATH"] == os.environ["PATH"]
+    assert env["CCSESSION_TIERS"] == "0"
+    assert env["CCSESSION_MODELS_REFRESH"] == "0"
+    allowed = {
+        "PATH",
+        "HOME",
+        "CLAUDE_BIN",
+        "ANTHROPIC_BASE_URL",
+        "CC_SHIM_SCRIPT",
+        "SEEN_FILE",
+        "AIDEV_AI_DEFAULTS_PATH",
+        "CCSESSION_MODELS_REFRESH",
+        "CCSESSION_TIERS",
+    }
+    extra = sorted(set(env) - allowed)
+    assert not extra, f"names outside the allowed list: {extra}"
+
+
 def test_free_port_clear_of_skips_a_port_in_the_shim_window(monkeypatch) -> None:
     url = "http://127.0.0.1:33361"
     ports = iter([33356, 45000])

Codegraph context
index_state=fresh checked_at=2026-11-29T00:40:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-879 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-879
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task only adds one new test function; no existing definition, signature or behaviour changed, so no dependent lies outside the touched file. The helper it calls, _real_launch (tests/unit/test_ccsession_tiers.py:1951), is not changed by this task.
Note for this review: ./artifacts/t3-red.log was re-saved after the fix; it is pytest output with --tb=short, and its failure text now lists variable names only.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index 6f3f4c1e0..c2e48db6d 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -2026,11 +2026,18 @@ def test_real_launch_gives_the_script_only_an_allowed_environment(
         tmp_path, None, "--shim", upstream="http://127.0.0.1:1", CCSESSION_TIERS="0"
     )
     env = seen["env"]
-    assert not set(leaks) & set(env)
-    assert not [v for v in leaks.values() if any(v in x for x in env.values())]
-    assert env["PATH"] == os.environ["PATH"] and env["CCSESSION_TIERS"] == "0"
+    # Every assertion below names variables only: a failing run must never print
+    # the environment's values, which can hold real credentials.
+    leaked_names = sorted(set(leaks) & set(env))
+    assert not leaked_names, f"names that reached the script: {leaked_names}"
+    leaked_values = sorted(
+        n for n, v in leaks.items() if any(v in x for x in env.values())
+    )
+    assert not leaked_values, f"values that reached the script: {leaked_values}"
+    assert env["PATH"] == os.environ["PATH"]
+    assert env["CCSESSION_TIERS"] == "0"
     assert env["CCSESSION_MODELS_REFRESH"] == "0"
-    assert set(env) <= {
+    allowed = {
         "PATH",
         "HOME",
         "CLAUDE_BIN",
@@ -2041,6 +2048,8 @@ def test_real_launch_gives_the_script_only_an_allowed_environment(
         "CCSESSION_MODELS_REFRESH",
         "CCSESSION_TIERS",
     }
+    extra = sorted(set(env) - allowed)
+    assert not extra, f"names outside the allowed list: {extra}"
 
 
 def test_free_port_clear_of_skips_a_port_in_the_shim_window(monkeypatch) -> None:

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B3 ac=scope at=./artifacts/t3-red.log:21 anchor=a line of t3-red.log showing a real credential value from the captured environment (value not repeated here) chk=amiss:n,false:n,harm:y,constraint:n family=secret-exposure-in-evidence-log fix=make the test print only variable names when it fails, and re-save the red log first=start origin=new: pytest printed the whole captured environment, real secrets included, when the new test failed, and the log is saved under .dev/tasks, which is always staged.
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
