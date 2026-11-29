edbdf4ae7d11fb21d2ca1e85800edf373db630af
Review one task for spec compliance.

Task brief: ## Task 4: Build the _real_launch environment from an allowed list and clear the five tuning variables in the fixtures of tests/unit/test_ccsession_tiers.py and tests/unit/test_ccsession_tag.py (M-2)

Depends on: Task 3

In `tests/unit/test_ccsession_tiers.py`, function `_real_launch` (around lines 1951-1995), replace `env = os.environ.copy()` and the following `env.update(...)` and `env.pop("CC_SHIM_PORT", None)` with the inline construction below. Keep the existing `HOME`, `CLAUDE_BIN`, `ANTHROPIC_BASE_URL=upstream`, `CC_SHIM_SCRIPT`, `SEEN_FILE` and `AIDEV_AI_DEFAULTS_PATH` assignments exactly as they are today (they are written out in full below, and the block below replaces lines 1963 to 1975, up to and including `env.update(extra)`, as one piece), add `CCSESSION_MODELS_REFRESH="0"`, delete the `env.pop("CC_SHIM_PORT", None)` line, and keep `env.update(extra)` last so every caller keeps its overrides (`CCSESSION_SHOW_ALL_MODELS`, `CCSESSION_COOLDOWN_SECONDS`, `CCSESSION_TIERS`):

```python
# A short allowed list, not the tester's whole environment (no token, CODER_*, ORCA_*).
env = {k: os.environ[k] for k in ("PATH",) if k in os.environ}
env.update(
    HOME=str(tmp_path / "home"),
    CLAUDE_BIN=str(fake),
    ANTHROPIC_BASE_URL=upstream,
    CC_SHIM_SCRIPT=str(tmp_path / "shim-under-test.py"),
    SEEN_FILE=str(tmp_path / "seen"),
    AIDEV_AI_DEFAULTS_PATH=str(_defaults(tmp_path)),
    CCSESSION_MODELS_REFRESH="0",
)
if port is not None:
    env["CC_SHIM_PORT"] = str(port)
env.update(extra)
```

Do not add `LANG`, `LC_*`, `TMPDIR` or `XDG_CACHE_HOME` (`XDG_CACHE_HOME` is read at `models.py` line 135, `local-gateway-alias-proxy.py` line 91 and `ccsession` line 694, but every reader falls back to `$HOME/.cache` and `HOME` is a temporary directory; `mktemp` templates carry a directory, `models.py` line 290 passes `dir=`, and the launcher sets its own locale). In the same file, append these five names to the delete tuple of the autouse fixture `_isolated` (lines 121-137), in the tuple's existing style, because `_settings_key` in `models.py` (lines 761-770) reads them and `test_every_shim_launch_gets_the_port_for_its_settings` computes `expected = models.shim_port(4010)` in the parent process (line 2514):

```python
"CCSESSION_COOLDOWN_SECONDS",
"CCSESSION_FIRST_BYTE_TIMEOUT",
"CCSESSION_FAILS_BEFORE_SWITCH",
"CCSESSION_PARK_SECONDS",
"CCSESSION_PARK_MAX_SECONDS",
```

In `tests/unit/test_ccsession_tag.py`, append the same five names to the delete tuple at lines 86-97 (the second `for name in (...)` tuple of its autouse fixture) (M-2), because it does not clear them and four tests there fail when they are exported.

Acceptance criteria:
- T4.AC1: `uv run pytest tests/unit/test_ccsession_tiers.py -k allowed_environment -v` passes; as a temporary experiment, restoring `env = os.environ.copy()` inside `_real_launch` makes it fail again (output in `./artifacts/t4-revert-check.log`), and the file is returned to the allowed-list version afterwards.
- T4.AC2: The five names appear in the `_isolated` delete tuple, and `CCSESSION_COOLDOWN_SECONDS=60 CCSESSION_FIRST_BYTE_TIMEOUT=30 CCSESSION_FAILS_BEFORE_SWITCH=5 CCSESSION_PARK_SECONDS=7 CCSESSION_PARK_MAX_SECONDS=90 uv run pytest tests/unit/test_ccsession_tiers.py -k every_shim_launch_gets_the_port` passes.
- T4.AC3: With the five tuning variables exported, `test_profiles_launch_expected_models_and_windows`, `test_profile_warms_complete_gateway_cache_before_claude_starts`, `test_profile_keeps_same_shim_cache_when_warmup_fails` and `test_shim_uses_custom_port_and_requests_uncompressed_models` pass in `tests/unit/test_ccsession_tag.py` (M-2); the list of tests that failed before the tuple edit (taken by running those four tests with the five exported, before the edit) is saved in `./artifacts/t4-tag-before.log`.
- T4.AC4: The callers `test_a_busy_shim_is_never_stopped_by_a_new_launch`, `test_forced_in_window_shim_port_is_skipped`, `test_tiers_off_launch_never_takes_over_a_tier_shim`, `test_every_shim_launch_gets_the_port_for_its_settings` and `test_upgraded_code_starts_a_new_shim_and_keeps_the_old` pass with the PATH-only list; if one goes red, add only the one variable it needs to the tuple and record the test name and the variable's reader in `./artifacts/t4-widening.md`.
- T4.AC5: `uv run ruff check tests/unit/test_ccsession_tiers.py` reports no new finding, `uvx ruff@0.15.20 format` has been run once more, by file name, on both test files after the edits of this task, the tag-fixture edit included (M-3), and the shim port window code (`_free_port`, `_free_port_clear_of`) is unchanged (`git diff` shows no edit in lines 825-880 of the file).

(AC ids: T4.AC1 to T4.AC5)
Global constraints: ## Constraints

- Edit under `src/` only, then `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`.
- Do not edit `src/superclaude/skills/ccsession-tag/models.py` and do not touch the shim port window logic (`_free_port`, `_free_port_clear_of`, `SHIM_PORT_ATTEMPTS`, `SHIM_PORT_STEP`, `ccsession` port loop).
- Do not define a second function named `_launch_env`: one already exists at `tests/unit/test_ccsession_tiers.py` line 391 with five callers. The sibling `os.environ.copy()` uses elsewhere in the test files are out of scope (a follow-up issue is filed by the owner).
- Put every statement of new Python test code on its own line (no `a; b`), because the repo's ruff selects E, F, I, N, W and TID and rejects semicolon-joined statements.
- The allowed list for `_real_launch` starts with PATH only (plus the explicit settings the helper already sets and `CCSESSION_MODELS_REFRESH`); widen it only by a named variable when a named test goes red, citing the test and the variable's reader.
- Keep the refusal text, its two stderr lines and its `exit 1` unchanged; keep the helper's stderr visible (no redirect at the `shim-upstream-check` call). A reason counts as non-empty by the plain `-n` test on the helper's output, so a whitespace-only reason is a reason (M-6); record that decision in the pull request body.
- The 30 repeat runs of the tier test file named in the issue are the owner step at the end of this plan (M-1), run in CI once a pull request is open. It is not a task, because `/sc:implement` cannot finish a task that needs a pull request while none exists; the owner records its result in the issue. If the fix for issue 352 (pull request 908) already explains the earlier failures, the owner says so in the pull request and keeps the run count at one batch.
- The pipeline-hardening closure stays recorded as blocked: the positive witness in Task 2 and an off-path review (`/sc:reflect --mode post`, which must include dirty and staged work) are the proofs still owed.
Start sha: edbdf4ae7d11fb21d2ca1e85800edf373db630af
Diff against the start snapshot: diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index bcc1d8cb1..ee29fb2a9 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -93,6 +93,13 @@ def _offline_model_data(monkeypatch, tmp_path_factory):
         # The workspace owner is part of the shim settings fingerprint.
         "CODER_WORKSPACE_OWNER_NAME",
         "CODER_WORKSPACE_OWNER_ROLES",
+        # So are the shim tuning settings; the fake shims below hard-code the
+        # settings digest of an empty key.
+        "CCSESSION_COOLDOWN_SECONDS",
+        "CCSESSION_FIRST_BYTE_TIMEOUT",
+        "CCSESSION_FAILS_BEFORE_SWITCH",
+        "CCSESSION_PARK_SECONDS",
+        "CCSESSION_PARK_MAX_SECONDS",
     ):
         monkeypatch.delenv(name, raising=False)
 
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index c2e48db6d..c7185a3f3 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -128,6 +128,13 @@ def _isolated(monkeypatch, tmp_path_factory):
         "CCSESSION_MODEL_ORDER",
         "CODER_WORKSPACE_OWNER_NAME",
         "CODER_WORKSPACE_OWNER_ROLES",
+        # Shim tuning read by models._settings_key: exported in a shell, they
+        # would change the settings port that a test computes in this process.
+        "CCSESSION_COOLDOWN_SECONDS",
+        "CCSESSION_FIRST_BYTE_TIMEOUT",
+        "CCSESSION_FAILS_BEFORE_SWITCH",
+        "CCSESSION_PARK_SECONDS",
+        "CCSESSION_PARK_MAX_SECONDS",
         # A permission choice or flag override exported in the developer's shell
         # would change the flags the launch tests expect (and a bad value makes
         # ccsession exit 2).
@@ -1960,7 +1967,8 @@ def _real_launch(tmp_path: Path, port: int | None, *args: str, **extra: str):
     fake.write_text('#!/bin/sh\necho "$ANTHROPIC_BASE_URL" > "$SEEN_FILE"\n')
     fake.chmod(0o755)
     upstream = extra.pop("upstream")
-    env = os.environ.copy()
+    # A short allowed list, not the tester's whole environment (no token, CODER_*, ORCA_*).
+    env = {k: os.environ[k] for k in ("PATH",) if k in os.environ}
     env.update(
         HOME=str(tmp_path / "home"),
         CLAUDE_BIN=str(fake),
@@ -1968,8 +1976,8 @@ def _real_launch(tmp_path: Path, port: int | None, *args: str, **extra: str):
         CC_SHIM_SCRIPT=str(tmp_path / "shim-under-test.py"),
         SEEN_FILE=str(tmp_path / "seen"),
         AIDEV_AI_DEFAULTS_PATH=str(_defaults(tmp_path)),
+        CCSESSION_MODELS_REFRESH="0",
     )
-    env.pop("CC_SHIM_PORT", None)
     if port is not None:
         env["CC_SHIM_PORT"] = str(port)
     env.update(extra)

Codegraph context
index_state=fresh checked_at=2026-11-29T00:40:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-879 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-879
call codegraph only when index_state: fresh, never to widen scope
Q2b: symbols changed: _real_launch (environment construction) and the autouse fixtures _isolated (tiers file) and the autouse fixture holding the second delete tuple (tag file). codegraph_callers for _real_launch (7 rows): test_tiers_off_launch_never_takes_over_a_tier_shim, test_a_busy_shim_is_never_stopped_by_a_new_launch, test_upgraded_code_starts_a_new_shim_and_keeps_the_old, test_every_shim_launch_gets_the_port_for_its_settings and the new environment test, all in tests/unit/test_ccsession_tiers.py, plus two rows in a finished task's scratch files under .dev/tasks/done (not part of this change). test_forced_in_window_shim_port_is_skipped reaches it through test_a_busy_shim_is_never_stopped_by_a_new_launch. The five caller tests were run and pass (./artifacts/t4-callers.log). The two autouse fixtures apply to every test in their files; both whole files are run in Task 5.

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
