49e40656e7679325aecc6b1aeec91f597992c7d1
Review one task for spec compliance.

Task brief: ## Task 25: Register the hook and add it to the installer list

Depends on: Task 24

Add three entries to `src/superclaude/hooks/hooks.json`, appended to the existing lists: on `PreToolUse` a new entry with matcher `^(Bash|AskUserQuestion|Write|Edit)$` running `~/.claude/hooks/ask-format-check.sh pre-tool` with timeout 5; on `SubagentStop` an entry running `~/.claude/hooks/ask-format-check.sh subagent-stop` with timeout 5 and `"async": true` (it only logs, like the existing freshness entry); on `Stop` an entry running `~/.claude/hooks/ask-format-check.sh stop` with timeout 5 (the Stop list today holds only `worker-stop-guard.sh`). Add `ask-format-check.sh` to `_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py` (list at lines 42-105) with a comment line in the style of its neighbours, because `make verify-sync` fails when a script in `src/superclaude/hooks/scripts/` is missing from that list. Do not edit `plugins/superclaude/hooks/hooks.json`. Create `tests/hooks/test_ask_format_check_registration.py` on the pattern of `tests/hooks/test_worker_stop_guard_registration.py`: the three entries exist with the matcher and timeouts above, the script is in `_FRESHNESS_SCRIPTS`, the file mode is 755, and no plugin assertion is made. Run `tests/cli/test_install_hooks.py` and the other registration tests under `tests/hooks/`.

Acceptance criteria:
- `uv run pytest tests/hooks/ tests/cli/test_install_hooks.py -v` passes.
- The `Hooks Cross-Consistency` and `Installer Registration` sections of `make verify-sync` report no drift for the new script (checked in Task 29).
- `git diff --name-only` shows no change under `plugins/superclaude/hooks/`.

AC ids (source order):
T25.AC1: `uv run pytest tests/hooks/ tests/cli/test_install_hooks.py -v` passes.
T25.AC2: The `Hooks Cross-Consistency` and `Installer Registration` sections of `make verify-sync` report no drift for the new script (checked in Task 29).
T25.AC3: `git diff --name-only` shows no change under `plugins/superclaude/hooks/`.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 49e40656e7679325aecc6b1aeec91f597992c7d1
Diff against the start snapshot: diff --git a/src/superclaude/cli/install_hooks.py b/src/superclaude/cli/install_hooks.py
index 4a74f02d3..1586ff574 100644
--- a/src/superclaude/cli/install_hooks.py
+++ b/src/superclaude/cli/install_hooks.py
@@ -102,6 +102,9 @@ _FRESHNESS_SCRIPTS = [
     "estimate-agent-guard.sh",
     # Stop hook of issues 950 and 1305: logs by default, blocks only in enforce, always exit 0.
     "worker-stop-guard.sh",
+    # PreToolUse + Stop + SubagentStop ask format check (issue 1298): warns by default, logs, blocks
+    # only in enforce (owner switch); every failure to check is `unavailable`, always exit 0.
+    "ask-format-check.sh",
 ]
 _LEGACY_SCRIPTS = ["session-init.sh"]
 
diff --git a/src/superclaude/hooks/hooks.json b/src/superclaude/hooks/hooks.json
index 5178d3c5d..5588574a0 100644
--- a/src/superclaude/hooks/hooks.json
+++ b/src/superclaude/hooks/hooks.json
@@ -112,6 +112,16 @@
           }
         ]
       },
+      {
+        "matcher": "^(Bash|AskUserQuestion|Write|Edit)$",
+        "hooks": [
+          {
+            "type": "command",
+            "command": "~/.claude/hooks/ask-format-check.sh pre-tool",
+            "timeout": 5
+          }
+        ]
+      },
       {
         "matcher": "^(Bash|Skill|Agent|Task|Edit|Write|NotebookEdit|Monitor|Workflow|RemoteTrigger|SendMessage|Cron[A-Za-z]*|Schedule[A-Za-z]*)$|^mcp__.*(merge|push|commit|pull_request|create_or_update_file|delete_file|update_ref|create_ref|create_branch)",
         "hooks": [
@@ -186,6 +196,16 @@
             "async": true
           }
         ]
+      },
+      {
+        "hooks": [
+          {
+            "type": "command",
+            "command": "~/.claude/hooks/ask-format-check.sh subagent-stop",
+            "timeout": 5,
+            "async": true
+          }
+        ]
       }
     ],
     "Stop": [
@@ -197,6 +217,15 @@
             "timeout": 5
           }
         ]
+      },
+      {
+        "hooks": [
+          {
+            "type": "command",
+            "command": "~/.claude/hooks/ask-format-check.sh stop",
+            "timeout": 5
+          }
+        ]
       }
     ]
   }
diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 2e033854a..df550bef8 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -107,6 +107,7 @@ def fake_source_hooks(tmp_path, monkeypatch):
         "run-ledger-record.sh",
         "estimate-agent-guard.sh",
         "worker-stop-guard.sh",
+        "ask-format-check.sh",
     ]:
         (scripts_pkg / name).write_text("#!/usr/bin/env bash\nexit 0\n")
     (legacy_scripts_pkg / "session-init.sh").write_text("#!/usr/bin/env bash\nexit 0\n")
@@ -1030,7 +1031,8 @@ def test_launch_identity_real_install_preserves_policies_and_is_idempotent(
             )
             == 1
         )
-        assert len(stop_list) == 2
+        assert len(stop_list) == 3
+        assert stop_list[-1] == _ASK_FORMAT_STOP_REG
         registrations = settings["hooks"]["PreToolUse"]
         assert all(reg in registrations for reg in prior_policy + [user_bash])
         identity = [
@@ -1241,6 +1243,16 @@ _WORKER_STOP_COMMAND = "~/.claude/hooks/worker-stop-guard.sh"
 _WORKER_STOP_REG = {
     "hooks": [{"type": "command", "command": _WORKER_STOP_COMMAND, "timeout": 5}]
 }
+# The ask format check (issue 1298) is registered on Stop after the worker guard.
+_ASK_FORMAT_STOP_REG = {
+    "hooks": [
+        {
+            "type": "command",
+            "command": "~/.claude/hooks/ask-format-check.sh stop",
+            "timeout": 5,
+        }
+    ]
+}
 
 
 def _assert_worker_stop_script_installed(target):
@@ -1274,7 +1286,7 @@ def test_worker_stop_guard_coexists_with_orca_shaped_user_stop_hook(tmp_path, fo
     assert ok, message
     first_bytes = target.read_bytes()
     stop_list = json.loads(first_bytes)["hooks"]["Stop"]
-    assert stop_list == [orca_stop, _WORKER_STOP_REG]
+    assert stop_list == [orca_stop, _WORKER_STOP_REG, _ASK_FORMAT_STOP_REG]
 
     for second_force in (False, True):
         ok, message = install_hooks(target_path=target, force=second_force)
@@ -1291,7 +1303,10 @@ def test_worker_stop_guard_installs_alone_when_no_user_stop_hook(tmp_path):
 
     ok, message = install_hooks(target_path=target, force=False)
     assert ok, message
-    assert json.loads(target.read_text())["hooks"]["Stop"] == [_WORKER_STOP_REG]
+    assert json.loads(target.read_text())["hooks"]["Stop"] == [
+        _WORKER_STOP_REG,
+        _ASK_FORMAT_STOP_REG,
+    ]
     _assert_worker_stop_script_installed(target)
 
 
diff --git a/tests/hooks/test_ask_format_check_registration.py b/tests/hooks/test_ask_format_check_registration.py
new file mode 100644
index 000000000..378635f4b
--- /dev/null
+++ b/tests/hooks/test_ask_format_check_registration.py
@@ -0,0 +1,81 @@
+"""Registration of the ask format check in the source hooks.json (issue 1298, Task 25).
+
+Three entries, each appended to an existing list: `PreToolUse` (matcher for Bash, AskUserQuestion, Write
+and Edit), `SubagentStop` (async: it only logs) and `Stop`, all with timeout 5. The plugins mirror is
+deliberately not read: it is left as it is.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import stat
+from pathlib import Path
+
+from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS
+
+ROOT = Path(__file__).resolve().parents[2]
+HOOKS_JSON = ROOT / "src/superclaude/hooks/hooks.json"
+SCRIPT = ROOT / "src/superclaude/hooks/scripts/ask-format-check.sh"
+COMMAND = "~/.claude/hooks/ask-format-check.sh"
+MATCHER = "^(Bash|AskUserQuestion|Write|Edit)$"
+
+
+def _hooks() -> dict:
+    return json.loads(HOOKS_JSON.read_text(encoding="utf-8"))["hooks"]
+
+
+def _entries(event: str) -> list[tuple[dict, dict]]:
+    """``(registration, hook)`` pairs of the event whose command is this script."""
+    return [
+        (registration, hook)
+        for registration in _hooks()[event]
+        for hook in registration["hooks"]
+        if hook["command"].split(" ")[0] == COMMAND
+    ]
+
+
+def test_pre_tool_use_has_one_entry_with_the_matcher_and_timeout_5():
+    ((registration, hook),) = _entries("PreToolUse")
+    assert registration["matcher"] == MATCHER
+    assert hook == {"type": "command", "command": f"{COMMAND} pre-tool", "timeout": 5}
+
+
+def test_subagent_stop_has_one_async_entry_with_timeout_5():
+    ((registration, hook),) = _entries("SubagentStop")
+    assert "matcher" not in registration
+    assert hook == {
+        "type": "command",
+        "command": f"{COMMAND} subagent-stop",
+        "timeout": 5,
+        "async": True,
+    }
+
+
+def test_stop_has_one_entry_with_timeout_5_and_it_is_not_async():
+    ((registration, hook),) = _entries("Stop")
+    assert "matcher" not in registration
+    assert hook == {"type": "command", "command": f"{COMMAND} stop", "timeout": 5}
+
+
+def test_the_script_is_registered_on_no_other_event():
+    for event in _hooks():
+        if event not in ("PreToolUse", "SubagentStop", "Stop"):
+            assert not _entries(event), event
+
+
+def test_the_existing_stop_and_subagent_stop_entries_are_kept():
+    stop = [h["command"] for r in _hooks()["Stop"] for h in r["hooks"]]
+    assert "~/.claude/hooks/worker-stop-guard.sh" in stop
+    sub = [h["command"] for r in _hooks()["SubagentStop"] for h in r["hooks"]]
+    assert "~/.claude/hooks/freshness-subagent-stop.sh" in sub
+
+
+def test_the_script_is_in_freshness_scripts_once():
+    assert _FRESHNESS_SCRIPTS.count("ask-format-check.sh") == 1
+
+
+def test_the_script_is_a_file_with_mode_755():
+    assert SCRIPT.is_file()
+    assert stat.S_IMODE(SCRIPT.stat().st_mode) == 0o755
+    assert os.access(SCRIPT, os.X_OK)


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This is the re-review after the one fix pass for F1.1. The fix edits the installer test file `tests/cli/test_install_hooks.py` only: the three tests that hard-coded the framework Stop list now expect the new Stop registration (`len(stop_list) == 3` and the last entry equals `_ASK_FORMAT_STOP_REG`; `[orca_stop, _WORKER_STOP_REG, _ASK_FORMAT_STOP_REG]`; `[_WORKER_STOP_REG, _ASK_FORMAT_STOP_REG]`), a constant `_ASK_FORMAT_STOP_REG` is added next to `_WORKER_STOP_REG`, and the fixed script list of the fake source folder (`test_case_1_missing_target_creates` and its siblings, lines 89-110) gains `ask-format-check.sh`. Nothing else in that file changes; the registration file, the installer module and the new tests are unchanged by the fix. `uv run pytest tests/cli -q` gives 2713 passed and 5 failed; the five are not Stop-list assertions: three tests of `tests/cli/test_verify_sync_hooks.py` (V1, V2, V7) run the sync check, which finds the whole `.claude/skills` mirror missing in this worktree until `make sync-dev` runs in Task 29, and two tests of `tests/cli/eval/test_claude_process_adapter.py` need a `ruff` module in the venv (`No module named ruff`); neither group reads the Stop registration (the failure text of the first group is a list of `MISSING in .claude/skills/` lines, of the second `No module named ruff`). The path `tests/cli/test_install_hooks.py` is not in the allowed list of Task 29; it is recorded in `artifacts/allowed-list-differences.md` with the reason (the task's own acceptance criterion names that test file as one that must pass, and the only other way to keep it green is not to register the Stop entry that the task requires).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 2e033854a..df550bef8 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -107,6 +107,7 @@ def fake_source_hooks(tmp_path, monkeypatch):
         "run-ledger-record.sh",
         "estimate-agent-guard.sh",
         "worker-stop-guard.sh",
+        "ask-format-check.sh",
     ]:
         (scripts_pkg / name).write_text("#!/usr/bin/env bash\nexit 0\n")
     (legacy_scripts_pkg / "session-init.sh").write_text("#!/usr/bin/env bash\nexit 0\n")
@@ -1030,7 +1031,8 @@ def test_launch_identity_real_install_preserves_policies_and_is_idempotent(
             )
             == 1
         )
-        assert len(stop_list) == 2
+        assert len(stop_list) == 3
+        assert stop_list[-1] == _ASK_FORMAT_STOP_REG
         registrations = settings["hooks"]["PreToolUse"]
         assert all(reg in registrations for reg in prior_policy + [user_bash])
         identity = [
@@ -1241,6 +1243,16 @@ _WORKER_STOP_COMMAND = "~/.claude/hooks/worker-stop-guard.sh"
 _WORKER_STOP_REG = {
     "hooks": [{"type": "command", "command": _WORKER_STOP_COMMAND, "timeout": 5}]
 }
+# The ask format check (issue 1298) is registered on Stop after the worker guard.
+_ASK_FORMAT_STOP_REG = {
+    "hooks": [
+        {
+            "type": "command",
+            "command": "~/.claude/hooks/ask-format-check.sh stop",
+            "timeout": 5,
+        }
+    ]
+}
 
 
 def _assert_worker_stop_script_installed(target):
@@ -1274,7 +1286,7 @@ def test_worker_stop_guard_coexists_with_orca_shaped_user_stop_hook(tmp_path, fo
     assert ok, message
     first_bytes = target.read_bytes()
     stop_list = json.loads(first_bytes)["hooks"]["Stop"]
-    assert stop_list == [orca_stop, _WORKER_STOP_REG]
+    assert stop_list == [orca_stop, _WORKER_STOP_REG, _ASK_FORMAT_STOP_REG]
 
     for second_force in (False, True):
         ok, message = install_hooks(target_path=target, force=second_force)
@@ -1291,7 +1303,10 @@ def test_worker_stop_guard_installs_alone_when_no_user_stop_hook(tmp_path):
 
     ok, message = install_hooks(target_path=target, force=False)
     assert ok, message
-    assert json.loads(target.read_text())["hooks"]["Stop"] == [_WORKER_STOP_REG]
+    assert json.loads(target.read_text())["hooks"]["Stop"] == [
+        _WORKER_STOP_REG,
+        _ASK_FORMAT_STOP_REG,
+    ]
     _assert_worker_stop_script_installed(target)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T25.AC1 at=tests/cli/test_install_hooks.py:1033 anchor="`uv run pytest tests/hooks/ tests/cli/test_install_hooks.py -v` passes." chk=y,n,n,n family=install-hooks-stop-list-assertions fix=update the three tests to expect the extra `~/.claude/hooks/ask-format-check.sh stop` Stop registration: change the `len(stop_list) == 2` check at line 1033 to 3, and add the ask-format-check Stop registration to the lists at lines 1277 and 1294; then run the file covers="`uv run pytest tests/hooks/ tests/cli/test_install_hooks.py -v` passes." first=start origin=new: adding a second `Stop` entry to src/superclaude/hooks/hooks.json breaks three installer tests (five cases) that assume `worker-stop-guard.sh` is the only framework Stop entry: line 1033 `assert len(stop_list) == 2`, line 1277 `assert stop_list == [orca_stop, _WORKER_STOP_REG]`, line 1294 `assert ... ["Stop"] == [_WORKER_STOP_REG]`.
Saved-probe re-check hit locations (may be empty): family install-hooks-stop-list-assertions (Grep pattern stop_list|_WORKER_STOP_REG|_ASK_FORMAT_STOP_REG over tests/cli/test_install_hooks.py), hit locations: 1024 1025 1029 1034 1035 1243 1247 1288 1289 1307 1308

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
