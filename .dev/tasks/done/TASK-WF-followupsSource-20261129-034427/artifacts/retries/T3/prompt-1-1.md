d68ce588e7716845a37608d6b5432a9d2600257e
Review one task for spec compliance.

Task brief: ## Task 3: Replace the 11 other whole-environment constructions in tests/unit/test_ccsession_tag.py

Depends on: Task 2

In `tests/unit/test_ccsession_tag.py` replace these 11 constructions (line numbers before this task's edits, which are the numbers of Task 2's result; find each by its text):

- Comprehensions over `os.environ.items()` with a drop list: line 608 inside `_key_env` (drops `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `LITELLM_API_KEY`), line 1515 inside `_run_ccsession` and line 1726 (both drop `CC_CLAUDE_FLAGS` and `CCSESSION_PERMISSIONS`), line 1956 inside `_orca_env` (drops the three token names and more), line 3212 (drops `ORCA_PANE_KEY` and `CLAUDE_CODE_DISABLE_TERMINAL_TITLE`) and line 3653 inside `_git_env` (drops every `GIT_*` name and more). Each whole `env = { k: v for ... }` statement becomes `env = _allowed_env()`, and the drop list disappears with it (those names can no longer be present); a test that later sets one of those names itself, for example `env["CCSESSION_PERMISSIONS"] = shell_value`, keeps doing so.
- `{**os.environ, ...}` dictionaries: line 1548 (`env = {**os.environ, "HOME": str(home)}`), line 1842, line 5080 (inside the `env=` argument of a `subprocess.run` call), line 5251 and line 5276. Each `**os.environ` becomes `**_allowed_env()`; the other keys stay as they are.

Acceptance criteria (ids):
T3.AC1: `grep -cE 'os\.environ\.copy\(\)|\*\*os\.environ|os\.environ\.items\(\)' tests/unit/test_ccsession_tag.py` prints 0.
T3.AC2: `uv run pytest tests/unit/test_ccsession_tag.py -q --tb=line -p no:cacheprovider --deselect tests/unit/test_ccsession_tag.py::test_ccsession_tests_never_copy_the_whole_environment` passes in full (the guard still fails only because 6 sites remain in the tier file); the one-line summary is saved to `./artifacts/t3-tag.log`, with a credential count of 0.
T3.AC3: The install and retention sites (lines 5080, 5251 and 5276 run `install.sh` or the retention script) pass with the short allowed environment, or each needed variable is added by name at its site and recorded in `./artifacts/t-widening.md`.
T3.AC4: `uv run ruff check tests/unit/test_ccsession_tag.py` reports no new finding and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tag.py` has been run.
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
Start sha: d68ce588e7716845a37608d6b5432a9d2600257e
Diff against the start snapshot: --- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -624,11 +624,7 @@
 """
     )
     fake.chmod(0o700)
-    env = {
-        k: v
-        for k, v in os.environ.items()
-        if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "LITELLM_API_KEY")
-    }
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(tmp_path),
@@ -1531,11 +1527,7 @@
     fake = tmp_path / "fake-claude"
     fake.write_text(f'#!/bin/sh\ntouch "{tmp_path / "claude-ran"}"\n')
     fake.chmod(0o700)
-    env = {
-        k: v
-        for k, v in os.environ.items()
-        if k not in ("CC_CLAUDE_FLAGS", "CCSESSION_PERMISSIONS")
-    }
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),
@@ -1566,7 +1558,7 @@
     )
     topics.mkdir(parents=True)
     (topics / "-old.txt").write_text("abc12345-0000-0000-0000-000000000000\n")
-    env = {**os.environ, "HOME": str(home)}
+    env = {**_allowed_env(), "HOME": str(home)}
     result = subprocess.run(
         [str(SKILL_DIR / "ccsession"), "--rm", "-old"],
         env=env,
@@ -1742,11 +1734,7 @@
     fake.chmod(0o700)
     env_file = tmp_path / "ccsession.env"
     env_file.write_text("export CCSESSION_PERMISSIONS=bogus\n")
-    env = {
-        k: v
-        for k, v in os.environ.items()
-        if k not in ("CC_CLAUDE_FLAGS", "CCSESSION_PERMISSIONS")
-    }
+    env = _allowed_env()
     env.update(HOME=str(home), CLAUDE_BIN=str(fake), CCSESSION_ENV_FILE=str(env_file))
     if shell_value is not None:
         env["CCSESSION_PERMISSIONS"] = shell_value
@@ -1860,7 +1848,7 @@
     # launch notice it stays on standard output.
     server = _DataServer(_bundled())
     env = {
-        **os.environ,
+        **_allowed_env(),
         "HOME": str(tmp_path),
         "XDG_CACHE_HOME": str(tmp_path),
         "CCSESSION_MODELS_URL": server.url,
@@ -1972,23 +1960,7 @@
     fake.chmod(0o700)
     (tools / "lsof").write_text("#!/bin/sh\nprintf '4242\\n'\n")
     (tools / "lsof").chmod(0o700)
-    env = {
-        k: v
-        for k, v in os.environ.items()
-        if k
-        not in (
-            "ANTHROPIC_API_KEY",
-            "ANTHROPIC_AUTH_TOKEN",
-            "LITELLM_API_KEY",
-            "CC_CLAUDE_FLAGS",
-            "CCSESSION_PERMISSIONS",
-            "CCSESSION_AUTOSTART",
-            "CCSESSION_ASK_TIMEOUT",
-            "CCSESSION_NAME",
-            "CCSESSION_ORIGIN",
-            "CLAUDE_TOPIC",
-        )
-    }
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(tmp_path / "home"),
@@ -3228,11 +3200,7 @@
 """
     )
     fake.chmod(0o700)
-    env = {
-        k: v
-        for k, v in os.environ.items()
-        if k not in ("ORCA_PANE_KEY", "CLAUDE_CODE_DISABLE_TERMINAL_TITLE")
-    }
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(tmp_path),
@@ -3669,18 +3637,7 @@
 
 
 def _git_env(home: Path) -> dict[str, str]:
-    env = {
-        k: v
-        for k, v in os.environ.items()
-        if not k.startswith("GIT_")
-        and k
-        not in (
-            "CLAUDE_TOPIC",
-            "CCSESSION_TOPIC_CWD",
-            "CLAUDE_ENV_FILE",
-            "CCSESSION_ORIGIN",
-        )
-    }
+    env = _allowed_env()
     env["HOME"] = str(home)
     return env
 
@@ -5098,7 +5055,7 @@
     return subprocess.run(
         [sys.executable, str(RETENTION), *args],
         env={
-            **os.environ,
+            **_allowed_env(),
             "HOME": str(home),
             "CCSESSION_MANAGED_SETTINGS_DIR": str(folder),
         },
@@ -5269,7 +5226,7 @@
     settings.parent.mkdir(parents=True)
     if before is not None:
         settings.write_text(json.dumps({"cleanupPeriodDays": before, "theme": "dark"}))
-    env = {**os.environ, "HOME": str(home)}
+    env = {**_allowed_env(), "HOME": str(home)}
     for _ in range(2):  # a second run changes nothing more
         run = subprocess.run(
             [str(SKILL_DIR / "install.sh")],
@@ -5294,7 +5251,7 @@
     managed.mkdir()
     (managed / "managed-settings.json").write_text('{"cleanupPeriodDays": 60}')
     env = {
-        **os.environ,
+        **_allowed_env(),
         "HOME": str(home),
         "CCSESSION_MANAGED_SETTINGS_DIR": str(managed),
     }

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t3-tag.log
(new file, full contents)
================ 495 passed, 1 deselected in 203.15s (0:03:23) =================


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
