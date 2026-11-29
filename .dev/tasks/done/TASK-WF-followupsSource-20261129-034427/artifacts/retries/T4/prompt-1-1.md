ef892b8b30e472d86430abffa9f6870f520b609e
Review one task for spec compliance.

Task brief: ## Task 4: Add the short allowed-environment helper to tests/unit/test_ccsession_tiers.py and replace its 6 environment copies

Depends on: Task 3

Add the same helper (the text of Task 2 with the tuple `("PATH", "CCSESSION_MODELS_REFRESH", "XDG_CACHE_HOME", "AIDEV_AI_DEFAULTS_PATH")`, the names the autouse fixture `_isolated` of this file sets (K1), and that fixture named in the docstring; a second copy: the two test files do not import from each other) to `tests/unit/test_ccsession_tiers.py` directly after the function `_defaults` (line 150) and before the `# --- tier settings` comment. Replace each of the 6 statements `env = os.environ.copy()` by `env = _allowed_env()`. The sites, by their line numbers before this task's edits, are 438 (inside `_launch_env`), 897 (inside the nested function `start` of the stand-in gateway test), 1618, 2279, 2636 and 2768. Two loops remove names from such a copy and become dead once the copy holds only the allowed names; remove them together with the copy: the `for inherited in ("CLAUDE_CODE_MAX_CONTEXT_TOKENS", "CLAUDE_CODE_AUTO_COMPACT_WINDOW"): env.pop(...)` loop in `_launch_env` (line 439 onward, with its comment) and the `for k in ("CC_SHIM_PORT",): env.pop(k, None)` loop at line 1619. Keep every `env.update(...)` and every other line of these sites.

Acceptance criteria (ids):
T4.AC1: `grep -cE 'os\.environ\.copy\(\)|\*\*os\.environ|os\.environ\.items\(\)' tests/unit/test_ccsession_tiers.py` prints 0, `_allowed_env` is defined once and used at exactly 6 places, and the two dead `pop` loops are gone.
T4.AC2: `uv run pytest tests/unit/test_ccsession_tag.py -k never_copy_the_whole_environment -q --tb=line -p no:cacheprovider` now PASSES (saved to `./artifacts/t4-guard.log`, credential count 0).
T4.AC3: The callers of `_launch_env`, the stand-in gateway tests that use `start`, `test_a_busy_shim_is_never_stopped_by_a_new_launch`, `test_forced_in_window_shim_port_is_skipped`, `test_tiers_off_launch_never_takes_over_a_tier_shim`, `test_every_shim_launch_gets_the_port_for_its_settings` and `test_upgraded_code_starts_a_new_shim_and_keeps_the_old` still pass: `uv run pytest tests/unit/test_ccsession_tiers.py -q --tb=line -p no:cacheprovider` passes in full and the one-line summary is saved to `./artifacts/t4-tiers.log` (credential count 0); any variable a site needed is added by name and recorded in `./artifacts/t-widening.md`.
T4.AC4: The shim port window code is unchanged: `git diff` shows no hunk inside the definitions of `_ephemeral_low`, `_window_binds`, `_free_port` and `_free_port_clear_of` (lines 825 to 886 before this work's edits). `uv run ruff check tests/unit/test_ccsession_tiers.py` reports no new finding and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tiers.py` has been run.
T4.AC5: (K1) In this file `_allowed_env` lists exactly `PATH`, `CCSESSION_MODELS_REFRESH`, `XDG_CACHE_HOME` and `AIDEV_AI_DEFAULTS_PATH`, read from the helper's tuple, and each name is one that the autouse fixture `_isolated` sets; no name containing TOKEN, KEY, SECRET or PASSWORD is in the tuple.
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
Start sha: ef892b8b30e472d86430abffa9f6870f520b609e
Diff against the start snapshot: --- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -154,6 +154,22 @@
     return path
 
 
+def _allowed_env(**extra: str) -> dict[str, str]:
+    """A short allowed environment for a script under test: PATH and the names `_isolated` sets."""
+    env = {
+        k: os.environ[k]
+        for k in (
+            "PATH",
+            "CCSESSION_MODELS_REFRESH",
+            "XDG_CACHE_HOME",
+            "AIDEV_AI_DEFAULTS_PATH",
+        )
+        if k in os.environ
+    }
+    env.update(extra)
+    return env
+
+
 # --- tier settings (models.py) -------------------------------------------------
 
 
@@ -435,14 +451,7 @@
     )
     for f in (fake_claude, fake_lsof, fake_curl):
         f.chmod(f.stat().st_mode | stat.S_IXUSR)
-    env = os.environ.copy()
-    for inherited in (
-        "CLAUDE_CODE_MAX_CONTEXT_TOKENS",
-        "CLAUDE_CODE_AUTO_COMPACT_WINDOW",
-    ):
-        env.pop(
-            inherited, None
-        )  # set when the test runner itself runs inside Claude Code
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),
@@ -894,7 +903,7 @@
     procs = []
 
     def start(defaults: str = TIER_BLOCK, **extra: str):
-        env = os.environ.copy()
+        env = _allowed_env()
         env.update(
             {
                 "GW_PROXY_UPSTREAM": gateway.url,
@@ -1615,9 +1624,7 @@
     path = _defaults(tmp_path)
     shim_copy = tmp_path / "shim-under-test.py"
     shim_copy.write_text((SKILL_DIR / "local-gateway-alias-proxy.py").read_text())
-    env = os.environ.copy()
-    for k in ("CC_SHIM_PORT",):
-        env.pop(k, None)
+    env = _allowed_env()
     env.update(
         HOME=str(home),
         CLAUDE_BIN=str(fake_claude),
@@ -2276,7 +2283,7 @@
     gateway = StandInGateway()
     try:
         port = _free_port_clear_of(gateway.url)
-        env = os.environ.copy()
+        env = _allowed_env()
         env.update(
             HOME=str(tmp_path / "home"),
             CLAUDE_BIN=str(fake),
@@ -2633,7 +2640,7 @@
             (d / "defaults.sh").write_text(
                 TIER_BLOCK.replace("T2Model01=muse-spark-1.3", f"T2Model01={first}")
             )
-            env = os.environ.copy()
+            env = _allowed_env()
             env.update(
                 HOME=str(tmp_path / "home"),
                 CLAUDE_BIN=str(tmp_path / "bin" / "claude"),
@@ -2765,7 +2772,7 @@
     fake.parent.mkdir(exist_ok=True)
     fake.write_text('#!/bin/sh\necho "$ANTHROPIC_BASE_URL" > "$SEEN_FILE"\n')
     fake.chmod(0o755)
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         HOME=str(tmp_path / "home"),
         CLAUDE_BIN=str(fake),
@@ -3644,16 +3651,17 @@
     assert _seen_aliases(seen) == ("", "", "claude-gw-tier2[1m]")
 
 
-def test_limited_owner_keeps_inherited_alias_values(
-    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
-) -> None:
+def test_limited_owner_keeps_inherited_alias_values(tmp_path: Path) -> None:
     # A variable for a tier the owner may not use stays exactly as inherited;
     # the one for a tier the owner may use is set.
-    monkeypatch.setenv("ANTHROPIC_DEFAULT_OPUS_MODEL", "inherited-opus")
-    monkeypatch.setenv("ANTHROPIC_DEFAULT_SONNET_MODEL", "inherited-sonnet")
-    monkeypatch.setenv("ANTHROPIC_DEFAULT_HAIKU_MODEL", "inherited-haiku")
     rc, out, err, seen = _launch(
-        tmp_path, "work", defaults=ACCESS_BLOCK, CODER_WORKSPACE_OWNER_NAME="bob"
+        tmp_path,
+        "work",
+        defaults=ACCESS_BLOCK,
+        CODER_WORKSPACE_OWNER_NAME="bob",
+        ANTHROPIC_DEFAULT_OPUS_MODEL="inherited-opus",
+        ANTHROPIC_DEFAULT_SONNET_MODEL="inherited-sonnet",
+        ANTHROPIC_DEFAULT_HAIKU_MODEL="inherited-haiku",
     )
     assert rc == 0, err
     assert _seen_aliases(seen) == (
@@ -3689,11 +3697,14 @@
     assert _seen_aliases(seen) == ("", "", "claude-gw-tier2[1m]")
 
     # ... and inherited values already set.
-    monkeypatch.setenv("ANTHROPIC_DEFAULT_OPUS_MODEL", "inherited-opus")
-    monkeypatch.setenv("ANTHROPIC_DEFAULT_SONNET_MODEL", "inherited-sonnet")
     set_dir = tmp_path / "set"
     set_dir.mkdir()
-    rc, out, err, seen = _launch(set_dir, "work")
+    rc, out, err, seen = _launch(
+        set_dir,
+        "work",
+        ANTHROPIC_DEFAULT_OPUS_MODEL="inherited-opus",
+        ANTHROPIC_DEFAULT_SONNET_MODEL="inherited-sonnet",
+    )
     assert rc == 0, err
     assert _seen_aliases(seen) == (
         "inherited-opus",
@@ -4095,12 +4106,9 @@
     assert _ask(base, "claude-gw-tier2")[0] == 200
 
 
-def test_logs_redact_credentials_echoed_in_gateway_errors(
-    shim, monkeypatch, tmp_path
-) -> None:
+def test_logs_redact_credentials_echoed_in_gateway_errors(shim, tmp_path) -> None:
     gateway, start, log = shim
     credential = os.urandom(24).hex()
-    monkeypatch.setenv("ANTHROPIC_AUTH_TOKEN", credential)
     gateway.script["muse-spark-1.3"] = [
         (
             500,
@@ -4115,7 +4123,9 @@
             ).encode(),
         )
     ]
-    base = start(GW_PROXY_LOGFILE=str(tmp_path / "audit.log"))
+    base = start(
+        GW_PROXY_LOGFILE=str(tmp_path / "audit.log"), ANTHROPIC_AUTH_TOKEN=credential
+    )
     _ask(base, "claude-gw-tier2")
     for path in (log, tmp_path / "audit.log"):
         text = path.read_text()

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t4-tiers.log
(new file, full contents)
======================= 227 passed in 188.99s (0:03:08) ========================

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t4-guard.log
(new file, full contents)
====================== 1 passed, 495 deselected in 0.65s =======================

--- a/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t-widening.md
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t-widening.md
@@ -6,3 +6,15 @@
 | `test_model_list_update_note_goes_to_stderr_at_launch` | `_addon_launch` in `tests/unit/test_ccsession_tag.py` | `CCSESSION_MODELS_URL`, only when the test itself set it | `src/superclaude/skills/ccsession-tag/models.py:303` | Same: the update note appears only when the local server answers. |
 
 The name is copied only when it is present in the test process (the two tests set it; no other test does), so no tester value is added to the other launches. It is not a TOKEN, KEY, SECRET or PASSWORD name.
+
+## Tier file (Task 4)
+
+Three tests of `tests/unit/test_ccsession_tiers.py` set a variable with `monkeypatch.setenv` and relied on the whole-environment copy to hand it to the launched script. None of them needed the helper widened: each now passes its own value to the launch by name, so no value of the tester's reaches the script.
+
+| Test | What changed | Name passed | Reader of the name |
+|---|---|---|---|
+| `test_limited_owner_keeps_inherited_alias_values` | the three `monkeypatch.setenv` lines became keyword values of `_launch(...)` (extra of `_launch_env`) | `ANTHROPIC_DEFAULT_OPUS_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL`, `ANTHROPIC_DEFAULT_HAIKU_MODEL` | `src/superclaude/skills/ccsession-tag/ccsession:1115-1117` (tier export of the alias variables; a tier the owner may not use keeps the inherited value) and `tests/unit/test_ccsession_tiers.py` `_launch_env` fake claude (`seen.json`) |
+| `test_workspace_without_tier1a_and_tier1b_exports_only_its_tiers` | the two `monkeypatch.setenv` lines for the second launch became keyword values of `_launch(...)` | `ANTHROPIC_DEFAULT_OPUS_MODEL`, `ANTHROPIC_DEFAULT_SONNET_MODEL` | same |
+| `test_logs_redact_credentials_echoed_in_gateway_errors` | the `monkeypatch.setenv("ANTHROPIC_AUTH_TOKEN", credential)` line was removed and the test's own random `credential` is passed to `start(...)` | `ANTHROPIC_AUTH_TOKEN` (the test's own value, never `os.environ`) | `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:154` (the shim redacts values it finds in its own environment) |
+
+Rule applied (review finding K2): a name containing TOKEN, KEY, SECRET or PASSWORD is never copied from `os.environ`; the test passes its own value.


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
