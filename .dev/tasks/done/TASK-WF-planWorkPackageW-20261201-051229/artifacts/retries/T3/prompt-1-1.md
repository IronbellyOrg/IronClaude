8a683e08ce17a850236c801f8fbb681d4c2dd05d
Review one task for spec compliance.

Task brief: 
## Task 3: Register the Stop event, list the script and keep the existing Stop test green

Depends on: Task 2

Three edits. In `src/superclaude/hooks/hooks.json` add a top-level event `Stop` after `SubagentStop` (which ends at line 190) holding one registration with no matcher: type `command`, command `~/.claude/hooks/worker-stop-guard.sh`, timeout 5, with no `async` and no `onFailure` key. In `src/superclaude/cli/install_hooks.py` append `"worker-stop-guard.sh"` to `_FRESHNESS_SCRIPTS` after `"run-ledger-record.sh"` (line 98, the list ends at line 99), with a comment that it is the issue 950 `Stop` hook, log-only, silent and exit 0. `_merge_settings` (line 303) and `_copy_scripts` (line 256) need no change: the merge loops over every event key of the source file (line 386) and treats a registration as framework-owned by its command string only (lines 128 to 134).

In `tests/cli/test_install_hooks.py`, function `test_launch_identity_real_install_preserves_policies_and_is_idempotent` (line 961): the assertion at line 999, `settings["hooks"]["Stop"] == [user_stop]`, fails once `Stop` is registered. Replace it with three assertions: the first entry of `settings["hooks"]["Stop"]` equals `user_stop`; exactly one registration of that list has the command `~/.claude/hooks/worker-stop-guard.sh`; the list has length 2. The loop already runs twice for `force` false and true and compares the second settings with the first, so idempotence stays pinned. (B1) The fixture `fake_source_hooks` (lines 89 to 108) writes 18 stub scripts and has none for the new script, so `_copy_scripts` would report "source missing" and `install_hooks` would return False for the 16 tests that take it: add `"worker-stop-guard.sh"` to its list of stub names right after `"run-ledger-record.sh"`. This fixture edit and the line 999 assertion are the only edits to existing test code in the file.

Acceptance criteria (ids added by the orchestrator):
T3.AC1: `hooks.json` parses; its `Stop` list holds exactly the one registration above; every other event key of the parsed file equals the same key at `HEAD`.
T3.AC2: `_FRESHNESS_SCRIPTS` contains `worker-stop-guard.sh` once, and the file `src/superclaude/hooks/scripts/worker-stop-guard.sh` exists, so `_copy_scripts` reports no missing source.
T3.AC3: `uv run pytest tests/cli/test_install_hooks.py` passes with the rewritten assertion for both `force` values.
T3.AC4: The tests that touch `Stop`, iterate real source events or use `fake_source_hooks` keep passing with their bodies unedited (B1: the fixture list gains the one name): `test_case_3_unrelated_events_preserved` (line 188; asserts only index 0 of the user entry against the fake source), `test_launch_level_guard_real_install_registers_both_events_and_is_idempotent` (line 1145; asserts `hooks["Stop"][0] == user_stop` at line 1184 and `reg in hooks[event]` for every real event at line 1189), and `tests/cli/eval/test_hook_adapter.py`, whose SHA256 test at line 129 compares the deployed `hooks.json` with the source file.
T3.AC5: `uv run ruff check src/superclaude/cli/install_hooks.py tests/cli/test_install_hooks.py` reports nothing.

Global constraints: 
- Scope is work package W1 of `.dev/issues/950/worker-design/design-report.md` (row W1, line 247; components K1, K2, K3 and K10; installer and test changes of section 7.1). Seven files change: the new `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_verify_sync_hooks.py`, and the new `tests/hooks/test_worker_stop_guard.py` and `tests/hooks/test_worker_stop_guard_registration.py`. No other file is edited, staged, committed or pushed. Nothing under `.claude/` is staged: `make sync-dev` writes there, and that folder is ignored by git.
- Out of scope, named by the owner: W0 (fixtures), W2 (identity, K4 and K5), W3 (delivery, K6 and exceptions E5 to E7), W4 (state store, cap, block causes, emitter, K8, K9, K11, and the `cap_reached` row writer), W8 (the sweep read), W10 (direct send), the StopFailure retry hook, and the allow row E9 of owner answer 5. Also out of scope: `plugins/superclaude/hooks/`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/hooks/scripts/launch-level-guard.sh`, which stay byte for byte unchanged.
- Log-only means: the script writes nothing to stdout, exits 0 on every path, makes no Orca call and sends no Orca message (it may only test whether `orca` is on `PATH` with `command -v`, never run it), and never blocks, even when the resolved mode is `enforce`. The mode is resolved and logged only. A mode file holding `off` beats an environment value `enforce` (owner answer 6; `merged-requirements.md:394`). Only the owner flips to `enforce` (answer 1).
- The only writes the script makes are under `~/.claude/state/worker-stop/`: `decisions.jsonl` and one rotated prior file. It never writes the mode file and never touches `~/.claude/state/launch-level/`. A Stop with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true, with an `agent_id`, or with mode `off` writes nothing, and the state folder is not created.
- The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, with one exception (B3): the validated value of `CLAUDE_CODE_SESSION_ID` in `env_session_id`; and no transcript text, token or report content (requirements line 243).
- Differences from the design report, stated so the owner can reject them. First, the coordinator's brief says the hook "logs would-block decisions"; W1 has no identity or delivery resolver (K4 to K8 belong to W2, W3 and W4), so it cannot decide a would-block: every W1 row has decision `allow` and the five signals `unknown`, and the `would-block` value of the `decision` field first appears with W4. Second, there is no dispatch ID in W1, so the per-event-key rule of design section 5 is not built: one row is written per handled Stop. Third, the closed reason codes of design section 4.2 have no code for a missing `jq`; W1 adds `jq_missing`. Fourth, the design names no file for the rotated prior log; W1 uses `decisions.jsonl.1`. Fifth, the handle test runs before the mode test and the mode test before the payload test (the design lists the payload tests first); the observable result is the same, and the common non-worker Stop spends no process start.
- Open points for the owner, not decided here: whether the new hook belongs in the checked-in subset mirror `plugins/superclaude/hooks/` (the design's file list does not name it; which check, if any, requires it is UNVERIFIED); and whether a per-eval HOME can inherit `ORCA_TERMINAL_HANDLE`: `deploy_hooks_to` installs the hook into every eval HOME and `src/superclaude/cli/eval` has no `ORCA_` reference, so an eval started from an Orca terminal would log into its own eval HOME (design report line 210 says eval HOMEs are unaffected; UNVERIFIED).
- Run Python through `uv run`. Do not run the verify-sync tests under xdist (`tests/cli/test_verify_sync_hooks.py:1-30`). The executor does not stage `.dev/tasks`; the coordinator does.

Start sha: 8a683e08ce17a850236c801f8fbb681d4c2dd05d
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/install_hooks.py b/src/superclaude/cli/install_hooks.py
index f7f90b058..48ec14abf 100644
--- a/src/superclaude/cli/install_hooks.py
+++ b/src/superclaude/cli/install_hooks.py
@@ -96,6 +96,8 @@ _FRESHNESS_SCRIPTS = [
     "launch-level-pre-push.sh",
     # PostToolUse(Bash) Run-ledger appender; not registered in hooks.json, Coder#545 registers it
     "run-ledger-record.sh",
+    # Stop hook of issue 950: log-only, silent, always exit 0.
+    "worker-stop-guard.sh",
 ]
 _LEGACY_SCRIPTS = ["session-init.sh"]
 
diff --git a/src/superclaude/hooks/hooks.json b/src/superclaude/hooks/hooks.json
index da09d9b13..5178d3c5d 100644
--- a/src/superclaude/hooks/hooks.json
+++ b/src/superclaude/hooks/hooks.json
@@ -187,6 +187,17 @@
           }
         ]
       }
+    ],
+    "Stop": [
+      {
+        "hooks": [
+          {
+            "type": "command",
+            "command": "~/.claude/hooks/worker-stop-guard.sh",
+            "timeout": 5
+          }
+        ]
+      }
     ]
   }
 }
diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 862302e42..d56721dbb 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -105,6 +105,7 @@ def fake_source_hooks(tmp_path, monkeypatch):
         "launch-level-guard.sh",
         "launch-level-pre-push.sh",
         "run-ledger-record.sh",
+        "worker-stop-guard.sh",
     ]:
         (scripts_pkg / name).write_text("#!/usr/bin/env bash\nexit 0\n")
     (legacy_scripts_pkg / "session-init.sh").write_text("#!/usr/bin/env bash\nexit 0\n")
@@ -996,7 +997,17 @@ def test_launch_identity_real_install_preserves_policies_and_is_idempotent(
         settings = json.loads(target.read_text())
         assert settings["permissions"] == permissions
         assert settings["customSetting"] == original["customSetting"]
-        assert settings["hooks"]["Stop"] == [user_stop]
+        stop_list = settings["hooks"]["Stop"]
+        assert stop_list[0] == user_stop
+        assert (
+            sum(
+                h.get("command") == "~/.claude/hooks/worker-stop-guard.sh"
+                for reg in stop_list
+                for h in reg["hooks"]
+            )
+            == 1
+        )
+        assert len(stop_list) == 2
         registrations = settings["hooks"]["PreToolUse"]
         assert all(reg in registrations for reg in prior_policy + [user_bash])
         identity = [

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:18:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-950
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-950
Dependents not in the diff: tests/cli/eval/test_hook_adapter.py (SHA256 test compares deployed hooks.json with the source), tests/cli/test_verify_sync_hooks.py and tests/cli/test_install_hooks.py (other tests using the real hooks.json). Run evidence of the acceptance runs is in .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-051229/artifacts/t3-run.log (the reviewer may read it).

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
