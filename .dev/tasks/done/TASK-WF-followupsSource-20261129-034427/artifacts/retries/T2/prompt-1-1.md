9c4de8eb91267749e4000b67f47a0854bb5a840c
Review one task for spec compliance.

Task brief: ## Task 2: Add the short allowed-environment helper to tests/unit/test_ccsession_tag.py and replace its 17 literal environment copies

Depends on: Task 1

Add this helper to `tests/unit/test_ccsession_tag.py` directly after the autouse fixture `_offline_model_data` and before `_profile_result` (that is, before the first of the sites):

```python
def _allowed_env(**extra: str) -> dict[str, str]:
    """A short allowed environment for a script under test: PATH and the names `_offline_model_data` sets."""
    env = {k: os.environ[k] for k in ("PATH", "CCSESSION_MODELS_REFRESH", "XDG_CACHE_HOME", "CCSESSION_MANAGED_SETTINGS_DIR", "AIDEV_AI_DEFAULTS_PATH") if k in os.environ}
    env.update(extra)
    return env
```

Reason for the four extra names (K1): the autouse fixture sets them on `os.environ` to test-owned values, they are the only way a launching site stays offline and out of the tester's real cache, and an unset name is skipped, so no credential or tester value is ever copied.

Then replace each of the 17 statements `env = os.environ.copy()` by `env = _allowed_env()`, leaving the rest of every site (its `env.update(...)`, `env["HOME"] = ...`, `env['PATH']` references and overrides) exactly as it is. The 17 sites, by their line numbers before this task's edits, are 135 (`_profile_result`), 222, 381, 537, 577, 690, 746 (`test_renamed_profiles_are_rejected`), 831, 923, 955, 981, 1131, 1192, 1319 (inside `_models`), 1396, 1430 and 1466. Find each by the text `os.environ.copy()`, since the inserted helper moves every line down.

Acceptance criteria (ids):
T2.AC1: `grep -c 'os\.environ\.copy()' tests/unit/test_ccsession_tag.py` prints 0, and `_allowed_env` is used at exactly those 17 places and defined once.
T2.AC2: `uv run pytest tests/unit/test_ccsession_tag.py -q --tb=line -p no:cacheprovider --deselect tests/unit/test_ccsession_tag.py::test_ccsession_tests_never_copy_the_whole_environment` passes in full (the deselected guard still fails until Task 4, because the other sites remain); the one-line summary is saved to `./artifacts/t2-tag.log`, with a credential count of 0.
T2.AC3: Any site that needed a named variable is recorded in `./artifacts/t-widening.md` with the test name and the reader of the variable; if none did, the file is not created.
T2.AC4: `uv run ruff check tests/unit/test_ccsession_tag.py` reports no new finding and `uvx --offline ruff@0.15.20 format tests/unit/test_ccsession_tag.py` has been run.
T2.AC5: (K1) In this file `_allowed_env` lists exactly `PATH`, `CCSESSION_MODELS_REFRESH`, `XDG_CACHE_HOME`, `CCSESSION_MANAGED_SETTINGS_DIR` and `AIDEV_AI_DEFAULTS_PATH`, read from the helper's tuple, and each name is one that the autouse fixture `_offline_model_data` (top of the file) sets; no name containing TOKEN, KEY, SECRET or PASSWORD is in the tuple.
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
Start sha: 9c4de8eb91267749e4000b67f47a0854bb5a840c
Diff against the start snapshot: --- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -105,6 +105,23 @@
         monkeypatch.delenv(name, raising=False)
 
 
+def _allowed_env(**extra: str) -> dict[str, str]:
+    """A short allowed environment for a script under test: PATH and the names `_offline_model_data` sets."""
+    env = {
+        k: os.environ[k]
+        for k in (
+            "PATH",
+            "CCSESSION_MODELS_REFRESH",
+            "XDG_CACHE_HOME",
+            "CCSESSION_MANAGED_SETTINGS_DIR",
+            "AIDEV_AI_DEFAULTS_PATH",
+        )
+        if k in os.environ
+    }
+    env.update(extra)
+    return env
+
+
 def _profile_result(tmp_path: Path, profile: str, shim: bool = True) -> dict[str, str]:
     home = tmp_path / profile
     home.mkdir()
@@ -133,7 +150,7 @@
     )
     fake_curl.chmod(fake_curl.stat().st_mode | stat.S_IXUSR)
 
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),
@@ -220,7 +237,10 @@
 """
     )
     fake_bin.chmod(0o700)
-    env = os.environ.copy()
+    env = _allowed_env()
+    # Two tests point the model-data download at a local server by setenv.
+    if "CCSESSION_MODELS_URL" in os.environ:
+        env["CCSESSION_MODELS_URL"] = os.environ["CCSESSION_MODELS_URL"]
     env.update(
         {
             "HOME": str(home),
@@ -379,7 +399,7 @@
     fake.chmod(0o700)
     shim_copy = tmp_path / "refused-shim.py"
     shim_copy.write_text((SKILL_DIR / "local-gateway-alias-proxy.py").read_text())
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),
@@ -535,7 +555,7 @@
     fake.chmod(0o700)
     shim_copy = tmp_path / "nested-shim.py"
     shim_copy.write_text((SKILL_DIR / "local-gateway-alias-proxy.py").read_text())
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),
@@ -575,7 +595,7 @@
 
 def test_shim_refuses_its_own_address_as_upstream(tmp_path: Path) -> None:
     port = _free_local_port()
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "GW_PROXY_UPSTREAM": f"http://127.0.0.1:{port}/cli",
@@ -688,7 +708,7 @@
     shim_copy.write_text((SKILL_DIR / "local-gateway-alias-proxy.py").read_text())
     home = tmp_path / "home"
     home.mkdir()
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),
@@ -744,7 +764,7 @@
 
 
 def test_renamed_profiles_are_rejected(tmp_path: Path) -> None:
-    env = os.environ.copy()
+    env = _allowed_env()
     env["HOME"] = str(tmp_path)
     for profile in (
         "gpt1",
@@ -829,7 +849,7 @@
     )
     fake_claude.chmod(fake_claude.stat().st_mode | stat.S_IXUSR)
 
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),
@@ -921,7 +941,7 @@
     )
     fake_claude.chmod(fake_claude.stat().st_mode | stat.S_IXUSR)
 
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),
@@ -953,7 +973,7 @@
 def test_gateway_profile_requires_shim(tmp_path: Path) -> None:
     home = tmp_path / "home"
     home.mkdir()
-    env = os.environ.copy()
+    env = _allowed_env()
     env["HOME"] = str(home)
     result = subprocess.run(
         [str(SKILL_DIR / "ccsession"), "--profile", "gpt"],
@@ -979,7 +999,7 @@
     (tools / "lsof").symlink_to(fake_lsof)
     (tools / "curl").symlink_to(fake_curl)
 
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),
@@ -1129,7 +1149,7 @@
         reservation.bind(("127.0.0.1", 0))
         proxy_port = reservation.getsockname()[1]
 
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "GW_PROXY_UPSTREAM": f"http://127.0.0.1:{upstream.server_port}",
@@ -1190,7 +1210,7 @@
 ) -> None:
     home = tmp_path / "home"
     home.mkdir()
-    env = os.environ.copy()
+    env = _allowed_env()
     env["HOME"] = str(home)
     stale_plan = (
         home / ".claude" / "skills" / "ccsession-tag" / "PLAN-context-save-load.md"
@@ -1317,7 +1337,7 @@
 
 
 def _models(tmp_path: Path, url: str, *args: str) -> subprocess.CompletedProcess:
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update({"CCSESSION_MODELS_URL": url, "XDG_CACHE_HOME": str(tmp_path)})
     return subprocess.run(
         [sys.executable, str(MODELS), *args],
@@ -1394,7 +1414,7 @@
     link_dir = tmp_path / "bin"
     link_dir.mkdir()
     (link_dir / "ccsession").symlink_to(SKILL_DIR / "ccsession")
-    env = os.environ.copy()
+    env = _allowed_env()
     env["PATH"] = f"{fake_bin}{os.pathsep}{env['PATH']}"
     help_text = subprocess.run(
         [str(link_dir / "ccsession"), "--help"],
@@ -1428,7 +1448,7 @@
         flag = " --shim" if profile["requires_shim"] else ""
         assert f"--profile {name}{flag}\n" in help_text
         assert profile["label"] in help_text
-    env = os.environ.copy()
+    env = _allowed_env()
     env["HOME"] = str(tmp_path)
     result = subprocess.run(
         [str(SKILL_DIR / "ccsession"), "--profile", "nope"],
@@ -1464,7 +1484,7 @@
         other = projects / "-some-project"
         other.mkdir()
         (other / "abc12345-0000-0000-0000-000000000000.jsonl").write_text("{}\n")
-    env = os.environ.copy()
+    env = _allowed_env()
     env.update(
         {
             "HOME": str(home),

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t2-tag.log
(new file, full contents)
================ 495 passed, 1 deselected in 208.11s (0:03:28) =================

--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupsSource-20261129-034427/artifacts/t-widening.md
(new file, full contents)
# Widening record (tests where the short allowed environment needed one more name)

| Test | Site | Name added | Reader of the name | Why |
|---|---|---|---|---|
| `test_private_addon_profiles_never_download_model_data` | `_addon_launch` in `tests/unit/test_ccsession_tag.py` | `CCSESSION_MODELS_URL`, only when the test itself set it | `src/superclaude/skills/ccsession-tag/models.py:303` | The test sets it with `monkeypatch.setenv` to a local `_DataServer`; without it the launcher downloads from the default address and the test sees no request. |
| `test_model_list_update_note_goes_to_stderr_at_launch` | `_addon_launch` in `tests/unit/test_ccsession_tag.py` | `CCSESSION_MODELS_URL`, only when the test itself set it | `src/superclaude/skills/ccsession-tag/models.py:303` | Same: the update note appears only when the local server answers. |

The name is copied only when it is present in the test process (the two tests set it; no other test does), so no tester value is added to the other launches. It is not a TOKEN, KEY, SECRET or PASSWORD name.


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
