292e961f207a038950416eff84cadb2399870c66
Review one task for spec compliance.

Task brief: 
## Task 7: Pin the registration and the verify-sync coverage, then check the whole package

Depends on: Task 6

Create `tests/hooks/test_worker_stop_guard_registration.py`, modeled on `tests/hooks/test_launch_level_guard_registration.py` but reading only `src/superclaude/hooks/hooks.json`: `test_stop_registered_once_with_timeout_5_and_no_matcher` (exactly one registration under `Stop` with command `~/.claude/hooks/worker-stop-guard.sh`, timeout 5, no `matcher`, no `async`), `test_worker_stop_guard_is_registered_on_no_other_event`, `test_no_on_failure_key_anywhere` for the file, and `test_script_is_listed_in_freshness_scripts` (imports `_FRESHNESS_SCRIPTS`). In `tests/cli/test_verify_sync_hooks.py` add one case in the style of `test_V3_missing_from_freshness_scripts` (line 155) that removes `worker-stop-guard.sh` from the list with `_temporarily_mutate_freshness_list(remove=("worker-stop-guard.sh",))` and asserts a non-zero exit and the text `MISSING from _FRESHNESS_SCRIPTS` with the script name.

Acceptance criteria (ids added by the orchestrator):
T7.AC1: `uv run pytest tests/hooks/test_worker_stop_guard_registration.py` and the new case of `tests/cli/test_verify_sync_hooks.py` pass.
T7.AC2: After `make sync-dev`, `make verify-sync` exits 0 and its "Installer Registration" section reports that `_FRESHNESS_SCRIPTS` matches the source scripts. `make sync-dev` is run first because `.claude/hooks/` does not exist in a fresh worktree; nothing under `.claude/` is staged.
T7.AC3: `uv run pytest tests/cli tests/hooks` passes (without xdist); the same folders passed before the change, except the one rewritten assertion of Task 3.
T7.AC4: `uv run ruff check` and `uv run ruff format --check` report nothing for `src/superclaude/cli/install_hooks.py` and the four test files this plan creates or edits.
T7.AC5: A listing of changed and new files (`git status --short`, ignoring `.dev/`) names exactly the seven files of Constraints bullet 1; `src/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/core/WORKER-CONTRACT.md` and everything under `plugins/` are absent from it.
T7.AC6: A Stop with no handle writes nothing: shown by `test_no_handle_writes_nothing`, which the full `tests/hooks` run includes.

Global constraints: 
- Scope is work package W1 of `.dev/issues/950/worker-design/design-report.md` (row W1, line 247; components K1, K2, K3 and K10; installer and test changes of section 7.1). Seven files change: the new `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, and the new `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_registration.py`. No other file is edited, staged, committed or pushed. Nothing under `.claude/` is staged: `make sync-dev` writes there, and that folder is ignored by git.
- Out of scope, named by the owner: W0 (fixtures), W2 (identity, K4 and K5), W3 (delivery, K6 and exceptions E5 to E7), W4 (state store, cap, block causes, emitter, K8, K9, K11, and the `cap_reached` row writer), W8 (the sweep read), W10 (direct send), the StopFailure retry hook, and the allow row E9 of owner answer 5. Also out of scope: `plugins/superclaude/hooks/`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/hooks/scripts/launch-level-guard.sh`, which stay byte for byte unchanged.
- Log-only means: the script writes nothing to stdout, exits 0 on every path, makes no Orca call and sends no Orca message (it may only test whether `orca` is on `PATH` with `command -v`, never run it), and never blocks, even when the resolved mode is `enforce`. The mode is resolved and logged only. A mode file holding `off` beats an environment value `enforce` (owner answer 6; `merged-requirements.md:394`). Only the owner flips to `enforce` (answer 1).
- The only writes the script makes are under `~/.claude/state/worker-stop/`: `decisions.jsonl` and one rotated prior file. It never writes the mode file and never touches `~/.claude/state/launch-level/`. A Stop with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true, with an `agent_id`, or with mode `off` writes nothing, and the state folder is not created.
- The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, with one exception (B3): the validated value of `CLAUDE_CODE_SESSION_ID` in `env_session_id`; and no transcript text, token or report content (requirements line 243).
- Differences from the design report, stated so the owner can reject them. First, the coordinator's brief says the hook "logs would-block decisions"; W1 has no identity or delivery resolver (K4 to K8 belong to W2, W3 and W4), so it cannot decide a would-block: every W1 row has decision `allow` and the five signals `unknown`, and the `would-block` value of the `decision` field first appears with W4. Second, there is no dispatch ID in W1, so the per-event-key rule of design section 5 is not built: one row is written per handled Stop. Third, the closed reason codes of design section 4.2 have no code for a missing `jq`; W1 adds `jq_missing`. Fourth, the design names no file for the rotated prior log; W1 uses `decisions.jsonl.1`. Fifth, the handle test runs before the mode test and the mode test before the payload test (the design lists the payload tests first); the observable result is the same, and the common non-worker Stop spends no process start.
- Open points for the owner, not decided here: whether the new hook belongs in the checked-in subset mirror `plugins/superclaude/hooks/` (the design's file list does not name it; which check, if any, requires it is UNVERIFIED); and whether a per-eval HOME can inherit `ORCA_TERMINAL_HANDLE`: `deploy_hooks_to` installs the hook into every eval HOME and `src/superclaude/cli/eval` has no `ORCA_` reference, so an eval started from an Orca terminal would log into its own eval HOME (design report line 210 says eval HOMEs are unaffected; UNVERIFIED).
- Run Python through `uv run`. Do not run the verify-sync tests under xdist (`tests/cli/test_verify_sync_hooks.py:1-30`). The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: 292e961f207a038950416eff84cadb2399870c66
Diff against the start snapshot: 
diff --git a/tests/cli/test_verify_sync_hooks.py b/tests/cli/test_verify_sync_hooks.py
index c88e3af93..19ef91bda 100644
--- a/tests/cli/test_verify_sync_hooks.py
+++ b/tests/cli/test_verify_sync_hooks.py
@@ -161,6 +161,15 @@ def test_V3_missing_from_freshness_scripts():  # noqa: N802 — V1-V7 are releas
     assert "auggie-flag-clear.sh" in result.stdout
 
 
+def test_worker_stop_guard_missing_from_freshness_scripts():
+    """Issue 950: dropping worker-stop-guard.sh from _FRESHNESS_SCRIPTS makes verify-sync fail."""
+    with _temporarily_mutate_freshness_list(remove=("worker-stop-guard.sh",)):
+        result = _run_verify_sync()
+    assert result.returncode != 0
+    assert "MISSING from _FRESHNESS_SCRIPTS" in result.stdout
+    assert "worker-stop-guard.sh" in result.stdout
+
+
 def test_V4_stale_in_freshness_scripts():  # noqa: N802 — V1-V7 are release-spec §9 scenario IDs
     """V4 (release-spec §9): add a fake entry 'ghost-hook.sh' to _FRESHNESS_SCRIPTS → verify-sync reports STALE-installer error."""
     with _temporarily_mutate_freshness_list(add=("ghost-hook.sh",)):
diff --git a/tests/hooks/test_worker_stop_guard_registration.py b/tests/hooks/test_worker_stop_guard_registration.py
new file mode 100644
index 000000000..75aafc64b
--- /dev/null
+++ b/tests/hooks/test_worker_stop_guard_registration.py
@@ -0,0 +1,54 @@
+"""Registration of the worker Stop guard in the source hooks.json (issue 950, W1).
+
+One registration under `Stop`, timeout 5, no matcher, no async, and no onFailure key
+anywhere in the file. The plugins mirror is deliberately not read: whether the hook
+belongs there is an open owner point.
+"""
+
+from __future__ import annotations
+
+import json
+from pathlib import Path
+
+from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS
+
+ROOT = Path(__file__).resolve().parents[2]
+HOOKS_JSON = ROOT / "src/superclaude/hooks/hooks.json"
+GUARD = "~/.claude/hooks/worker-stop-guard.sh"
+
+
+def _hooks() -> dict:
+    return json.loads(HOOKS_JSON.read_text(encoding="utf-8"))["hooks"]
+
+
+def _guard_entries(registrations: list[dict]) -> list[dict]:
+    return [
+        hook
+        for registration in registrations
+        for hook in registration["hooks"]
+        if hook["command"] == GUARD
+    ]
+
+
+def test_stop_registered_once_with_timeout_5_and_no_matcher():
+    registrations = _hooks()["Stop"]
+    (hook,) = _guard_entries(registrations)
+    assert hook == {"type": "command", "command": GUARD, "timeout": 5}
+    for registration in registrations:
+        assert "matcher" not in registration
+    assert "async" not in hook
+
+
+def test_worker_stop_guard_is_registered_on_no_other_event():
+    for event, registrations in _hooks().items():
+        if event != "Stop":
+            assert not _guard_entries(registrations), event
+
+
+def test_no_on_failure_key_anywhere():
+    assert "onFailure" not in HOOKS_JSON.read_text(encoding="utf-8")
+
+
+def test_script_is_listed_in_freshness_scripts():
+    assert _FRESHNESS_SCRIPTS.count("worker-stop-guard.sh") == 1
+    assert (ROOT / "src/superclaude/hooks/scripts/worker-stop-guard.sh").is_file()

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:18:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Dependents not in the diff: none (new registration test file and one added case). Run evidence for every acceptance criterion, including make sync-dev, make verify-sync, the full tests/cli and tests/hooks run, ruff and git status, is in .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-051229/artifacts/t7-run.log (the reviewer may read it). The new test no_handle_writes_nothing is test_no_handle_writes_nothing in tests/hooks/test_worker_stop_guard.py, part of the full tests/hooks run.
Fix pass note: sections 9 and 10 of t7-run.log (the two ruff-based tests pass with ruff available through `uv run --with ruff`, the venv is unchanged; the full run had exactly these 2 failures and 3 lines naming `No module named ruff`). No file in the diff changed since the first review.

Delta diff from the previous reviewed tree (empty on the first review): 


Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=T7.AC3 at=.dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-051229/artifacts/t7-run.log:37 anchor="`uv run pytest tests/cli tests/hooks` passes (without xdist)" chk=amiss:y,false:n,harm:n,constraint:n family=ac3-full-run-failures first=1-1 origin=this-start fix=Run the two tests with ruff available and record a baseline: The run exits 1 with two failures in tests/cli/eval/test_claude_process_adapter.py.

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
