ccd0c3f5dd6c8a67b15141941502f1a203043479
Review one task for spec compliance.

Task brief: ## Task 5: Generalise _check_launch and add the profile-lookup tests to tests/unit/test_ccsession_tag.py, and observe the failure rows fail on the old launcher

Depends on: Task 4

In `tests/unit/test_ccsession_tag.py` change `_check_launch` (line numbers shift after Tasks 1 to 4; find it by name) in three places, keeping the defaults so its three existing callers (`test_a_failed_upstream_check_is_not_a_refusal`, `test_a_crashing_upstream_check_is_not_a_refusal`, `test_a_genuine_refusal_is_still_a_refusal`) work unchanged: add the keyword parameters `subcommand="shim-upstream-check"` and `args=("--shim",)` after `port=None`; in the written `python3` wrapper replace the literal word `shim-upstream-check` in the line `if [ "$2" = shim-upstream-check ]; then ...` by `{subcommand}` (the line is an f-string already); and run the launcher as `[str(SKILL_DIR / "ccsession"), *args]` instead of `[str(SKILL_DIR / "ccsession"), "--shim"]`. Do not build a second wrapper. Then add, directly after `test_a_genuine_refusal_is_still_a_refusal`:

```python
@pytest.mark.parametrize(
    ("rc", "out"), [(1, ""), (2, ""), (2, "boom\n"), (127, "")]
)
def test_a_failed_profile_lookup_is_not_an_unknown_profile(tmp_path, rc, out):
    done, marker = _check_launch(
        tmp_path,
        helper=(rc, out),
        subcommand="resolve",
        args=("--profile", "gpt"),
    )
    assert "profile lookup failed" in done.stderr, done.stderr
    assert f"helper exit {rc}" in done.stderr
    assert done.returncode == 1, done.stderr
    assert "unknown profile" not in done.stderr
    assert "Valid profiles" not in done.stderr
    assert "launched" not in done.stdout
    assert not marker.exists()
    if out.strip():
        assert f"output: {out.strip()}" in done.stderr


def test_an_unknown_profile_exit_three_is_still_an_unknown_profile(tmp_path):
    done, marker = _check_launch(
        tmp_path, helper=(3, ""), subcommand="resolve", args=("--profile", "gpt")
    )
    assert done.returncode == 2, done.stderr
    assert "unknown profile 'gpt'" in done.stderr
    assert "profile lookup failed" not in done.stderr
    assert "launched" not in done.stdout
    assert not marker.exists()
```

`gpt` is a built-in profile (it has an entry in the expected-profile table at about line 158 and is launched with `--profile gpt` by the tests at about lines 958 and 992, line numbers before this work's edits); the launcher reaches `apply_profile`, and so the helper call `resolve`, before any shim or Claude start.

Acceptance criteria (ids):
T5.AC1: `_check_launch` takes `subcommand` and `args`, `uv run pytest tests/unit/test_ccsession_tag.py -k "upstream_check_is_not_a_refusal or genuine_refusal or refuses_a_shim_address" -q --tb=line -p no:cacheprovider` still passes for every existing row, and no second wrapper exists.
T5.AC2: Before Task 6, `uv run pytest tests/unit/test_ccsession_tag.py -k "failed_profile_lookup or exit_three" -q --tb=line -p no:cacheprovider` shows the 4 failure rows FAILING because the text `profile lookup failed` is missing from stderr (the old launcher prints `unknown profile` and exits 2), while the control row `test_an_unknown_profile_exit_three_is_still_an_unknown_profile` PASSES; the output is saved to `./artifacts/t5-red.log` (credential count 0).
T5.AC3: If a failure row fails for another reason (for example the launcher stops before `apply_profile` under the minimal environment), fix the test environment in `_check_launch` (not the launcher) and record in `./artifacts/t5-red.log` what stopped it and what was changed.
T5.AC4: `uv run ruff check tests/unit/test_ccsession_tag.py` reports no new finding and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tag.py` has been run; the guard test of Task 1 still passes (the new code holds no whole-environment copy).
Global constraints: - Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under the `.claude/` folder.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py`, the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, the `ccsession` port loop), `tests/unit/test_install_ccsession.py` or any other test file. Do not change `_real_launch` in `tests/unit/test_ccsession_tiers.py` (already fixed by pull request 934). Do not define a second function named `_launch_env` (one exists at `tests/unit/test_ccsession_tiers.py` line 398). Do not touch the other `|| exit 2` calls in `apply_tier_selection` of `ccsession`. The `user:password` echo of a crashed `urlsplit` in `models.py` and the sibling copies in `tests/unit/test_install_ccsession.py` are separate follow-ups that the owner decides on: not in this plan.
- Put every statement of new Python test code on its own line (no `a; b`): the repo's ruff selects E, F, I, N, W and TID. After editing a test file run `uvx --offline ruff@0.15.20 format <that file by name>` (ruff 0.15.20 is the version CI pins; `uv run ruff` resolves to 0.17.3 here; never `format src/ tests/`). Use `uv run` for all Python; never `python -m`, `pip install` or a bare `python` or `python3` command.
- Credential safety (a lesson of pull request 934): the environment of the person or runner holds real tokens. A saved log or any output must never contain an environment value. Run pytest with `-q --tb=line -p no:cacheprovider`, never save the full output of a failing run, and before saving or staging any log count (never print) its lines that contain a value of an environment variable whose name contains TOKEN, KEY, SECRET or PASSWORD (values of 12 characters or more) and require 0. The counting command is the block below. Every new test asserts on names or `file:line` pairs only.
- The widening rule: the new helper `_allowed_env` carries only PATH and the names the file's autouse fixture sets (K1). If a site's test goes red because it needs one more inherited variable, add only that variable, at that site, by name, and record the test name and the file and line of the code that reads the variable in `./artifacts/t-widening.md`. Never add `LANG`, `LC_*`, `TMPDIR`, `TERM`, `USER` or similar speculatively.
- The file `.dev/tasks/done/TASK-WF-remediationSourc-20261129-003342/artifacts/t6-repeat-ci-runs.md` is the 30-run record of the first pull request, left staged after that pull request merged. Leave it staged; it goes into this work's commit and the pull request body says so. The folders under `.dev/issues/`, `.dev/reflect/` and `.dev/troubleshoot/` stay unstaged. The 30 repeat CI runs of pull request 934 are not repeated here.

```bash
T=$(mktemp -d)
env | grep -E '^[A-Za-z0-9_]*(TOKEN|KEY|SECRET|PASSWORD)[A-Za-z0-9_]*=' | grep -vE '^(GIT_CONFIG_KEY_|STARSHIP_SESSION_KEY)' | sed -E 's/^[^=]*=//' | awk 'length >= 12' > "$T/values"
grep -cF -f "$T/values" <the log file>
```
Start sha: ccd0c3f5dd6c8a67b15141941502f1a203043479
Diff against the start snapshot: --- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -432,7 +432,13 @@
 
 
 def _check_launch(
-    tmp_path, *, helper=None, base_url="http://gateway.example:4000/cli", port=None
+    tmp_path,
+    *,
+    helper=None,
+    base_url="http://gateway.example:4000/cli",
+    port=None,
+    subcommand="shim-upstream-check",
+    args=("--shim",),
 ):
     if port is None:
         port = str(_free_local_port())
@@ -453,7 +459,7 @@
         py.parent.mkdir()
         py.write_text(
             "#!/bin/sh\n"
-            f'if [ "$2" = shim-upstream-check ]; then cat "{tmp_path / "helper-out"}"; exit {rc}; fi\n'
+            f'if [ "$2" = {subcommand} ]; then cat "{tmp_path / "helper-out"}"; exit {rc}; fi\n'
             f'exec "{sys.executable}" "$@"\n'
         )
         py.chmod(0o755)
@@ -470,7 +476,7 @@
         "AIDEV_AI_DEFAULTS_PATH": "/nonexistent/ccsession-test/defaults.sh",
     }
     done = subprocess.run(
-        [str(SKILL_DIR / "ccsession"), "--shim"],
+        [str(SKILL_DIR / "ccsession"), *args],
         env=env,
         cwd=tmp_path,
         text=True,
@@ -534,6 +540,36 @@
     assert list(tmp_path.glob("REFUSAL_PWNED*")) == []
 
 
+@pytest.mark.parametrize(("rc", "out"), [(1, ""), (2, ""), (2, "boom\n"), (127, "")])
+def test_a_failed_profile_lookup_is_not_an_unknown_profile(tmp_path, rc, out):
+    done, marker = _check_launch(
+        tmp_path,
+        helper=(rc, out),
+        subcommand="resolve",
+        args=("--profile", "gpt"),
+    )
+    assert "profile lookup failed" in done.stderr, done.stderr
+    assert f"helper exit {rc}" in done.stderr
+    assert done.returncode == 1, done.stderr
+    assert "unknown profile" not in done.stderr
+    assert "Valid profiles" not in done.stderr
+    assert "launched" not in done.stdout
+    assert not marker.exists()
+    if out.strip():
+        assert f"output: {out.strip()}" in done.stderr
+
+
+def test_an_unknown_profile_exit_three_is_still_an_unknown_profile(tmp_path):
+    done, marker = _check_launch(
+        tmp_path, helper=(3, ""), subcommand="resolve", args=("--profile", "gpt")
+    )
+    assert done.returncode == 2, done.stderr
+    assert "unknown profile 'gpt'" in done.stderr
+    assert "profile lookup failed" not in done.stderr
+    assert "launched" not in done.stdout
+    assert not marker.exists()
+
+
 def test_nested_launch_forwards_to_the_gateway_not_the_parent_shim(
     tmp_path: Path,
 ) -> None:

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t5-red.log
(new file, full contents)
Red run on the unmodified launcher (rows written first; launcher not yet changed).
Stated reason of each failing row: the text 'profile lookup failed' is missing from stderr; the old launcher prints "ccsession: unknown profile 'gpt'" and the Valid profiles line and exits 2.
FAILED tests/unit/test_ccsession_tag.py::test_a_failed_profile_lookup_is_not_an_unknown_profile[1-]
FAILED tests/unit/test_ccsession_tag.py::test_a_failed_profile_lookup_is_not_an_unknown_profile[2-]
FAILED tests/unit/test_ccsession_tag.py::test_a_failed_profile_lookup_is_not_an_unknown_profile[2-boom\n]
FAILED tests/unit/test_ccsession_tag.py::test_a_failed_profile_lookup_is_not_an_unknown_profile[127-]
PASSED tests/unit/test_ccsession_tag.py::test_an_unknown_profile_exit_three_is_still_an_unknown_profile
================= 4 failed, 1 passed, 496 deselected in 1.65s ==================


Codegraph context
index_state: fresh
checked_at: 2026-11-29T03:51:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-879
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-879
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol whose definition, signature or behaviour changed has a dependent outside the touched set.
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
