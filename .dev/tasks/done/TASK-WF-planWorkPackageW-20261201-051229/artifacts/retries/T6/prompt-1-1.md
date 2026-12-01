aae5865a6c63629e4516bd62a5eef97f9ace67de
Review one task for spec compliance.

Task brief: 
## Task 6: Test coexistence with an Orca-shaped user Stop hook

Depends on: Task 3

In `tests/cli/test_install_hooks.py`, after `test_launch_level_guard_real_install_registers_both_events_and_is_idempotent` (line 1145 to 1203), add `test_worker_stop_guard_coexists_with_orca_shaped_user_stop_hook`, parametrized over `force` false and true. The isolated home (never the real `~/.claude`, as the neighbouring tests assert) starts with one user `Stop` registration shaped like the Orca one at `~/.claude/settings.json` lines 99 to 105: a single `command` hook whose command text is a long `sh` snippet that contains `.orca/agent-hooks/claude-hook.sh`, timeout 10. Run `install_hooks` for the real source file: the `Stop` list is the user entry first and the framework entry second, the user entry is byte for byte unchanged, and a second install and a third install with `force` true leave the settings file byte for byte equal. Add a second test, `test_worker_stop_guard_installs_alone_when_no_user_stop_hook`: with no prior `Stop` key the list holds exactly the framework registration. Both tests also assert that `<home>/.claude/hooks/worker-stop-guard.sh` has the same bytes as the source script and is executable.

Acceptance criteria (ids added by the orchestrator):
T6.AC1: `uv run pytest tests/cli/test_install_hooks.py -k worker_stop_guard` selects the two new tests (three runs with the parameter) and all pass.
T6.AC2: No existing test of the file is renamed or edited by this task; the line 217 and line 1184 assertions still pass.
T6.AC3: `uv run ruff check tests/cli/test_install_hooks.py` and `uv run ruff format --check tests/cli/test_install_hooks.py` report nothing.

Global constraints: 
- Scope is work package W1 of `.dev/issues/950/worker-design/design-report.md` (row W1, line 247; components K1, K2, K3 and K10; installer and test changes of section 7.1). Seven files change: the new `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, and the new `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_registration.py`. No other file is edited, staged, committed or pushed. Nothing under `.claude/` is staged: `make sync-dev` writes there, and that folder is ignored by git.
- Out of scope, named by the owner: W0 (fixtures), W2 (identity, K4 and K5), W3 (delivery, K6 and exceptions E5 to E7), W4 (state store, cap, block causes, emitter, K8, K9, K11, and the `cap_reached` row writer), W8 (the sweep read), W10 (direct send), the StopFailure retry hook, and the allow row E9 of owner answer 5. Also out of scope: `plugins/superclaude/hooks/`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/hooks/scripts/launch-level-guard.sh`, which stay byte for byte unchanged.
- Log-only means: the script writes nothing to stdout, exits 0 on every path, makes no Orca call and sends no Orca message (it may only test whether `orca` is on `PATH` with `command -v`, never run it), and never blocks, even when the resolved mode is `enforce`. The mode is resolved and logged only. A mode file holding `off` beats an environment value `enforce` (owner answer 6; `merged-requirements.md:394`). Only the owner flips to `enforce` (answer 1).
- The only writes the script makes are under `~/.claude/state/worker-stop/`: `decisions.jsonl` and one rotated prior file. It never writes the mode file and never touches `~/.claude/state/launch-level/`. A Stop with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true, with an `agent_id`, or with mode `off` writes nothing, and the state folder is not created.
- The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, with one exception (B3): the validated value of `CLAUDE_CODE_SESSION_ID` in `env_session_id`; and no transcript text, token or report content (requirements line 243).
- Differences from the design report, stated so the owner can reject them. First, the coordinator's brief says the hook "logs would-block decisions"; W1 has no identity or delivery resolver (K4 to K8 belong to W2, W3 and W4), so it cannot decide a would-block: every W1 row has decision `allow` and the five signals `unknown`, and the `would-block` value of the `decision` field first appears with W4. Second, there is no dispatch ID in W1, so the per-event-key rule of design section 5 is not built: one row is written per handled Stop. Third, the closed reason codes of design section 4.2 have no code for a missing `jq`; W1 adds `jq_missing`. Fourth, the design names no file for the rotated prior log; W1 uses `decisions.jsonl.1`. Fifth, the handle test runs before the mode test and the mode test before the payload test (the design lists the payload tests first); the observable result is the same, and the common non-worker Stop spends no process start.
- Open points for the owner, not decided here: whether the new hook belongs in the checked-in subset mirror `plugins/superclaude/hooks/` (the design's file list does not name it; which check, if any, requires it is UNVERIFIED); and whether a per-eval HOME can inherit `ORCA_TERMINAL_HANDLE`: `deploy_hooks_to` installs the hook into every eval HOME and `src/superclaude/cli/eval` has no `ORCA_` reference, so an eval started from an Orca terminal would log into its own eval HOME (design report line 210 says eval HOMEs are unaffected; UNVERIFIED).
- Run Python through `uv run`. Do not run the verify-sync tests under xdist (`tests/cli/test_verify_sync_hooks.py:1-30`). The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: aae5865a6c63629e4516bd62a5eef97f9ace67de
Diff against the start snapshot: 
diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index d56721dbb..2fa8e3a4d 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -1214,6 +1214,64 @@ def test_launch_level_guard_real_install_registers_both_events_and_is_idempotent
     assert os.access(installed, os.X_OK)
 
 
+_WORKER_STOP_COMMAND = "~/.claude/hooks/worker-stop-guard.sh"
+_WORKER_STOP_REG = {
+    "hooks": [{"type": "command", "command": _WORKER_STOP_COMMAND, "timeout": 5}]
+}
+
+
+def _assert_worker_stop_script_installed(target):
+    root = Path(__file__).resolve().parents[2]
+    installed = target.parent / "hooks/worker-stop-guard.sh"
+    source = root / "src/superclaude/hooks/scripts/worker-stop-guard.sh"
+    assert installed.read_bytes() == source.read_bytes()
+    assert os.access(installed, os.X_OK)
+
+
+@pytest.mark.parametrize("force", [False, True])
+def test_worker_stop_guard_coexists_with_orca_shaped_user_stop_hook(tmp_path, force):
+    target = tmp_path / "isolated-home/.claude/settings.json"
+    assert target.resolve() != (Path.home() / ".claude/settings.json").resolve()
+    target.parent.mkdir(parents=True)
+    orca_stop = {
+        "hooks": [
+            {
+                "type": "command",
+                "command": (
+                    'if [ -x "$HOME/.orca/agent-hooks/claude-hook.sh" ]; then '
+                    '"$HOME/.orca/agent-hooks/claude-hook.sh"; fi'
+                ),
+                "timeout": 10,
+            }
+        ]
+    }
+    target.write_text(json.dumps({"hooks": {"Stop": [orca_stop]}}))
+
+    ok, message = install_hooks(target_path=target, force=force)
+    assert ok, message
+    first_bytes = target.read_bytes()
+    stop_list = json.loads(first_bytes)["hooks"]["Stop"]
+    assert stop_list == [orca_stop, _WORKER_STOP_REG]
+
+    for second_force in (False, True):
+        ok, message = install_hooks(target_path=target, force=second_force)
+        assert ok, message
+        assert target.read_bytes() == first_bytes
+    _assert_worker_stop_script_installed(target)
+
+
+def test_worker_stop_guard_installs_alone_when_no_user_stop_hook(tmp_path):
+    target = tmp_path / "isolated-home/.claude/settings.json"
+    assert target.resolve() != (Path.home() / ".claude/settings.json").resolve()
+    target.parent.mkdir(parents=True)
+    target.write_text(json.dumps({"hooks": {}}))
+
+    ok, message = install_hooks(target_path=target, force=False)
+    assert ok, message
+    assert json.loads(target.read_text())["hooks"]["Stop"] == [_WORKER_STOP_REG]
+    _assert_worker_stop_script_installed(target)
+
+
 @pytest.mark.parametrize("force", [False, True])
 def test_launch_level_guard_upgrade_lands_before_launch_identity(tmp_path, force):
     """An install that predates the guard gains it in source order."""

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:18:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Dependents not in the diff: none (the change only adds tests and two module-level helpers in tests/cli/test_install_hooks.py). Run evidence is in .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-051229/artifacts/t6-run.log (the reviewer may read it). Line 217 and the neighbouring assertion that the existing Stop entry stays first are existing tests, unedited by this task.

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
