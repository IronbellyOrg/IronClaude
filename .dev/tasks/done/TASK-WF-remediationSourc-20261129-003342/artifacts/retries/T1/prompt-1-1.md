1b85b70382469a05731ce548b488e95c8bf81c4d
Review one task for spec compliance.

Task brief: ## Task 1: Add the launcher failure tests to tests/unit/test_ccsession_tag.py and observe them fail on the old launcher

Insert the code below in `tests/unit/test_ccsession_tag.py`, directly after the function `test_launch_refuses_a_shim_address_as_upstream` (which ends before `test_nested_launch_forwards_to_the_gateway_not_the_parent_shim`). The module already imports `os`, `sys`, `subprocess`, `pytest` and `Path`, defines `SKILL_DIR` and defines `_free_local_port()` (returns an int) above the refusal test. The helper runs the real `ccsession --shim` with a minimal explicit environment and, when a stub is given, puts a PATH `python3` wrapper first that answers only the `shim-upstream-check` subcommand and runs the real interpreter for every other call (every `python3` call in the launcher is a bare name resolved through PATH).

```python
def _check_launch(tmp_path, *, helper=None, base_url="http://gateway.example:4000/cli", port=None):
    if port is None:
        port = str(_free_local_port())
    home = tmp_path / "home"
    home.mkdir()
    (tmp_path / "ccsession.env").write_text("")
    claude = tmp_path / "claude"
    claude.write_text("#!/bin/sh\necho launched\n")
    claude.chmod(0o700)
    marker = tmp_path / "shim-started"
    shim = tmp_path / "shim.py"
    shim.write_text(f"open({str(marker)!r}, 'w').close()\n")
    path = os.environ["PATH"]
    if helper is not None:
        rc, out = helper
        (tmp_path / "helper-out").write_text(out)
        py = tmp_path / "bin" / "python3"
        py.parent.mkdir()
        py.write_text('#!/bin/sh\n'
            f'if [ "$2" = shim-upstream-check ]; then cat "{tmp_path / "helper-out"}"; exit {rc}; fi\n'
            f'exec "{sys.executable}" "$@"\n')
        py.chmod(0o755)
        path = f"{py.parent}:{path}"
    env = {"PATH": path, "HOME": str(home), "CLAUDE_BIN": str(claude),
        "ANTHROPIC_BASE_URL": base_url, "CC_SHIM_PORT": port, "CC_SHIM_SCRIPT": str(shim),
        "CCSESSION_ENV_FILE": str(tmp_path / "ccsession.env"), "CCSESSION_MODELS_REFRESH": "0",
        "AIDEV_AI_DEFAULTS_PATH": "/nonexistent/ccsession-test/defaults.sh"}
    done = subprocess.run([str(SKILL_DIR / "ccsession"), "--shim"], env=env, cwd=tmp_path,
        text=True, capture_output=True, timeout=60, stdin=subprocess.DEVNULL)
    return done, marker


def _assert_check_failed(done, marker, rc):
    assert done.returncode == 1, done.stderr
    assert "shim upstream check failed" in done.stderr and f"helper exit {rc}" in done.stderr
    assert "refusing to start a shim that forwards" not in done.stderr
    assert "Starting model-alias shim" not in done.stderr
    assert "launched" not in done.stdout and not marker.exists()


@pytest.mark.parametrize(("rc", "out"), [(1, ""), (2, ""), (2, "boom\n"), (127, "")])
def test_a_failed_upstream_check_is_not_a_refusal(tmp_path, rc, out):
    url = "http://gateway.example:4000/cli"
    done, marker = _check_launch(tmp_path, helper=(rc, out), base_url=url)
    _assert_check_failed(done, marker, rc)
    if out.strip():
        assert out.strip() in done.stderr
    for line in done.stderr.splitlines():
        if "check failed" in line or "Check ANTHROPIC_BASE_URL" in line:
            assert url not in line


@pytest.mark.parametrize("overrides", [{"port": "abc"}, {"base_url": "http://[::1/cli"}],
                         ids=["port-abc", "unbalanced-ipv6-url"])
def test_a_crashing_upstream_check_is_not_a_refusal(tmp_path, overrides):
    done, marker = _check_launch(tmp_path, **overrides)
    _assert_check_failed(done, marker, 1)
    assert "ValueError" in done.stderr


@pytest.mark.parametrize("reason", [
    "http://x:4013 is a ccsession shim address ...",
    "http://x:4013 $(touch REFUSAL_PWNED) `touch REFUSAL_PWNED` \"dq\" 'sq' %s * \\n is a ccsession shim address ...",
])
def test_a_genuine_refusal_is_still_a_refusal(tmp_path, reason):
    done, marker = _check_launch(tmp_path, helper=(1, reason + "\n"))
    assert done.returncode == 1, done.stderr
    assert f"ERROR: {reason}; refusing to start a shim that forwards to another shim" in done.stderr
    assert "shim upstream check failed" not in done.stderr
    assert not marker.exists()
    assert list(tmp_path.glob("REFUSAL_PWNED*")) == []
```

Why each row: exit 1 with empty output is the crash case, exit 2 and 127 are the other-nonzero cases, exit 2 with output `boom` proves the helper output is shown, the real rows `CC_SHIM_PORT=abc` (`int("abc")` at `models.py` line 1056) and `ANTHROPIC_BASE_URL=http://[::1/cli` (`urlsplit` at `models.py` line 835, outside its `try`) are the two observed real crash triggers, and the control proves a refusal with a reason stays a refusal (it passes on both the old and the new launcher).

Acceptance criteria:
- T1.AC1: The helpers `_check_launch` and `_assert_check_failed` and the tests `test_a_failed_upstream_check_is_not_a_refusal`, `test_a_crashing_upstream_check_is_not_a_refusal` and `test_a_genuine_refusal_is_still_a_refusal` exist in `tests/unit/test_ccsession_tag.py`, and `uv run ruff check tests/unit/test_ccsession_tag.py` reports no E702 or other new finding. Before the red run below, run `uvx ruff@0.15.20 format tests/unit/test_ccsession_tag.py` (M-3: the ruff version that CI pins in `pyproject.toml`, ruff==0.15.20; `uv run ruff` resolves to 0.17.3 in this worktree; never as `format src/ tests/`).
- T1.AC2: Before the production edit of Task 2, `uv run pytest tests/unit/test_ccsession_tag.py -k "upstream_check_is_not_a_refusal or genuine_refusal or refuses_a_shim_address" -v` shows the six failure rows (exit 1 empty, exit 2 empty, exit 2 with output, exit 127, `port-abc`, `unbalanced-ipv6-url`) FAILING because the text `shim upstream check failed` is missing from stderr, while both `test_a_genuine_refusal_is_still_a_refusal` rows and both `test_launch_refuses_a_shim_address_as_upstream` rows PASS; the output is saved to `./artifacts/t1-red.log`.
- T1.AC3: If a failure row fails for another reason (for example the launcher stops before `setup_shim` under the minimal environment), fix the test environment in `_check_launch` (not the launcher), and record in `./artifacts/t1-red.log` what stopped it and what was changed.

(AC ids: T1.AC1 to T1.AC3)
Global constraints: ## Constraints

- Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py` and do not touch the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, `ccsession` port loop).
- Do not define a second function named `_launch_env`: one already exists at `tests/unit/test_ccsession_tiers.py` line 391 with five callers. The sibling `os.environ.copy()` uses elsewhere in the test files are out of scope (a follow-up issue is filed by the owner).
- Put every statement of new Python test code on its own line (no `a; b`), because the repo's ruff selects E, F, I, N, W and TID and rejects semicolon-joined statements.
- The allowed list for `_real_launch` starts with PATH only (plus the explicit settings the helper already sets and `CCSESSION_MODELS_REFRESH`); widen it only by a named variable when a named test goes red, citing the test and the variable's reader.
- Keep the refusal text, its two stderr lines and its `exit 1` unchanged; keep the helper's stderr visible (no redirect at the `shim-upstream-check` call). A reason counts as non-empty by the plain `-n` test on the helper's output, so a whitespace-only reason is a reason (M-6); record that decision in the pull request body.
- The 30 repeat runs of the tier test file named in the issue are the owner step at the end of this plan (M-1), run in CI once a pull request is open. It is not a task, because `/sc:implement` cannot finish a task that needs a pull request while none exists; the owner records its result in the issue. If the fix for issue 352 (pull request 908) already explains the earlier failures, the owner says so in the pull request and keeps the run count at one batch.
- The pipeline-hardening closure stays recorded as blocked: the positive witness in Task 2 and an off-path review (`/sc:reflect --mode post`, which must include dirty and staged work) are the proofs still owed.
Start sha: 1b85b70382469a05731ce548b488e95c8bf81c4d
Diff against the start snapshot: diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index ec7de02ee..bcc1d8cb1 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -403,6 +403,109 @@ def test_launch_refuses_a_shim_address_as_upstream(tmp_path: Path, source: str)
         subprocess.run(["pkill", "-f", str(shim_copy)], check=False)
 
 
+def _check_launch(
+    tmp_path, *, helper=None, base_url="http://gateway.example:4000/cli", port=None
+):
+    if port is None:
+        port = str(_free_local_port())
+    home = tmp_path / "home"
+    home.mkdir()
+    (tmp_path / "ccsession.env").write_text("")
+    claude = tmp_path / "claude"
+    claude.write_text("#!/bin/sh\necho launched\n")
+    claude.chmod(0o700)
+    marker = tmp_path / "shim-started"
+    shim = tmp_path / "shim.py"
+    shim.write_text(f"open({str(marker)!r}, 'w').close()\n")
+    path = os.environ["PATH"]
+    if helper is not None:
+        rc, out = helper
+        (tmp_path / "helper-out").write_text(out)
+        py = tmp_path / "bin" / "python3"
+        py.parent.mkdir()
+        py.write_text(
+            "#!/bin/sh\n"
+            f'if [ "$2" = shim-upstream-check ]; then cat "{tmp_path / "helper-out"}"; exit {rc}; fi\n'
+            f'exec "{sys.executable}" "$@"\n'
+        )
+        py.chmod(0o755)
+        path = f"{py.parent}:{path}"
+    env = {
+        "PATH": path,
+        "HOME": str(home),
+        "CLAUDE_BIN": str(claude),
+        "ANTHROPIC_BASE_URL": base_url,
+        "CC_SHIM_PORT": port,
+        "CC_SHIM_SCRIPT": str(shim),
+        "CCSESSION_ENV_FILE": str(tmp_path / "ccsession.env"),
+        "CCSESSION_MODELS_REFRESH": "0",
+        "AIDEV_AI_DEFAULTS_PATH": "/nonexistent/ccsession-test/defaults.sh",
+    }
+    done = subprocess.run(
+        [str(SKILL_DIR / "ccsession"), "--shim"],
+        env=env,
+        cwd=tmp_path,
+        text=True,
+        capture_output=True,
+        timeout=60,
+        stdin=subprocess.DEVNULL,
+    )
+    return done, marker
+
+
+def _assert_check_failed(done, marker, rc):
+    assert done.returncode == 1, done.stderr
+    assert (
+        "shim upstream check failed" in done.stderr
+        and f"helper exit {rc}" in done.stderr
+    )
+    assert "refusing to start a shim that forwards" not in done.stderr
+    assert "Starting model-alias shim" not in done.stderr
+    assert "launched" not in done.stdout and not marker.exists()
+
+
+@pytest.mark.parametrize(("rc", "out"), [(1, ""), (2, ""), (2, "boom\n"), (127, "")])
+def test_a_failed_upstream_check_is_not_a_refusal(tmp_path, rc, out):
+    url = "http://gateway.example:4000/cli"
+    done, marker = _check_launch(tmp_path, helper=(rc, out), base_url=url)
+    _assert_check_failed(done, marker, rc)
+    if out.strip():
+        assert out.strip() in done.stderr
+    for line in done.stderr.splitlines():
+        if "check failed" in line or "Check ANTHROPIC_BASE_URL" in line:
+            assert url not in line
+
+
+@pytest.mark.parametrize(
+    "overrides",
+    [{"port": "abc"}, {"base_url": "http://[::1/cli"}],
+    ids=["port-abc", "unbalanced-ipv6-url"],
+)
+def test_a_crashing_upstream_check_is_not_a_refusal(tmp_path, overrides):
+    done, marker = _check_launch(tmp_path, **overrides)
+    _assert_check_failed(done, marker, 1)
+    assert "ValueError" in done.stderr
+
+
+@pytest.mark.parametrize(
+    "reason",
+    [
+        "http://x:4013 is a ccsession shim address ...",
+        "http://x:4013 $(touch REFUSAL_PWNED) `touch REFUSAL_PWNED` \"dq\" 'sq' %s * \\n is a ccsession shim address ...",
+    ],
+)
+def test_a_genuine_refusal_is_still_a_refusal(tmp_path, reason):
+    done, marker = _check_launch(tmp_path, helper=(1, reason + "\n"))
+    assert done.returncode == 1, done.stderr
+    assert (
+        f"ERROR: {reason}; refusing to start a shim that forwards to another shim"
+        in done.stderr
+    )
+    assert "shim upstream check failed" not in done.stderr
+    assert not marker.exists()
+    assert list(tmp_path.glob("REFUSAL_PWNED*")) == []
+
+
 def test_nested_launch_forwards_to_the_gateway_not_the_parent_shim(
     tmp_path: Path,
 ) -> None:

Codegraph context
index_state=fresh checked_at=2026-11-29T00:40:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-879 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-879
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task only adds new test functions and helpers; no existing definition, signature or behaviour changed, so there are no dependents outside the touched file. (The launcher script is bash and is not indexed.)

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
