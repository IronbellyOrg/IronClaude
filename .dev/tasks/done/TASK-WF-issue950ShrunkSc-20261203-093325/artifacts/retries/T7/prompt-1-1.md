365a9da4bb8b3a25508a31478e117fda072a49ae
Review one task for spec compliance.

Task brief: ## Task 7: Update the three W1 tests that the new row and version change

Depends on: Task 5

Edit `tests/hooks/test_worker_stop_guard.py`, exactly these three tests, after reading each: the version test (about line 103) asserts `# worker-stop-guard-version: 2`; the text test (about lines 107 to 110) keeps the `launch-level` check, drops the check that forbids the string `orca orchestration`, and instead asserts that every `orca orchestration <verb>` in the script text uses only the verb `worker-list` and that none of `send`, `ask`, `check`, `task-list`, `dispatch-show`, `heartbeat` or `status` follows `orca orchestration`, and that the text holds no `transcript_path`; the row-schema test (the `FIELDS` set and `test_row_has_every_field_and_decision_allow_with_unknown_signals`, about lines 233 to 263) adds `identity_reason` to the expected key set and asserts its value is `tool_missing` for that test's PATH (which has no `timeout` or `head`). Leave `test_orca_on_path_yes_and_no_without_running_orca` and every other W1 test unedited: with no `timeout` on that `PATH` the resolver makes no call, which that test continues to prove. A W1 test that fails for any other reason is a defect in Task 4 or Task 5 to fix there, never a test to loosen.

Acceptance criteria:
- T7.AC1: `uv run pytest tests/hooks tests/skills/test_worker_contract.py -q` passes, and `git diff` of `tests/hooks/test_worker_stop_guard.py` touches only the three named tests.
- T7.AC2: `uv run pytest tests/cli/test_install_hooks.py tests/cli/test_verify_sync_hooks.py -q` (no xdist) and `make lint` pass, and `git diff --stat origin/integration` lists only files named in the Constraints.
Global constraints: 
- Scope is exactly requirements R-1 to R-6 of `./source.md`. Files this plan may create or edit: `src/superclaude/hooks/scripts/worker-stop-guard.sh`; `src/superclaude/core/WORKER-CONTRACT.md`; `tests/skills/test_worker_contract.py`; `tests/hooks/test_worker_stop_guard.py` (three named tests only, Task 7); the new `tests/hooks/test_worker_stop_guard_identity.py`; the new folder `tests/hooks/fixtures/worker_stop/`; this package's `./artifacts/`. Nothing else is edited. `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/sweep/`, `plugins/superclaude/` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` stay byte for byte unchanged (that reference restates the ack timeline, so it will drift by one timing; the pull request note names this as a follow-up, R-6). Nothing under `.claude/` is staged: `make sync-dev` writes there and git ignores it.
- The hook stays log-only (R-4). In every mode, `enforce` included, it prints nothing on stdout, exits 0 on every path, and the `decision` of every row stays `allow`. It never sends, asks, checks, heartbeats or reads a screen through Orca. Its only Orca call is the read-only `orca orchestration worker-list` (R-1). It reads no transcript and does not read `transcript_path` (R-3): the script text must hold no `transcript_path` and no preamble pattern.
- Allow on anything uncertain (R-2): no row, a row that is not open, a missing tool, an Orca error, a timeout or unparsable output all give identity `unknown` with an `identity_reason` code and an allow. The log row's existing `reason_code` chain of W1 (`payload_malformed`, `mode_invalid`, `ok`) is never changed by the resolver; the resolver writes only `signals.identity`, `task_id`, `dispatch_id`, `orca_exit` and the one new key `identity_reason`.
- Out of scope (R-6): blocking, the enforce flip, the cap row, the StopFailure hook, the live matrix, any transcript or preamble reading, the sweep change for an idle worker with an unacknowledged answer, and every W3, W4, W8, E9 and W10 item. No live `claude -p` run is part of this plan. Never merge; this plan does not open or merge a pull request (the owner's later steps do).
- "Open dispatch" is defined once, in Task 3, from the real status values Orca reports, and used by name afterwards. The newest row for the handle decides: `worker-list` is newest first, so the first row whose `agentTerminalHandle` equals the handle is the only one examined.
- Run Python through `uv run`. Never run `tests/cli/test_verify_sync_hooks.py` under xdist. The executor does not stage `.dev/tasks`; the coordinator does.
Start sha: 365a9da4bb8b3a25508a31478e117fda072a49ae
Diff against the start snapshot: Codegraph context: index_state=fresh checked_at=2026-12-03T09:38:20Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-950-wp. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (the index holds no bash or markdown symbols). Diff follows.

diff --git a/tests/hooks/test_worker_stop_guard.py b/tests/hooks/test_worker_stop_guard.py
index ccdb5dfc8..ef8a52f81 100644
--- a/tests/hooks/test_worker_stop_guard.py
+++ b/tests/hooks/test_worker_stop_guard.py
@@ -8,6 +8,7 @@ from __future__ import annotations
 
 import json
 import os
+import re
 import shutil
 import subprocess
 from pathlib import Path
@@ -100,14 +101,26 @@ def test_script_is_executable_with_version_line_and_passes_bash_n():
     assert os.access(HOOK, os.X_OK)
     lines = HOOK.read_text().splitlines()
     assert lines[0] == "#!/bin/bash"
-    assert "# worker-stop-guard-version: 1" in lines[:10]
+    assert "# worker-stop-guard-version: 2" in lines[:10]
     assert subprocess.run([BASH, "-n", str(HOOK)]).returncode == 0
 
 
-def test_script_text_never_names_launch_level_or_orca_orchestration():
+def test_script_text_names_only_the_worker_list_verb_and_no_transcript():
     text = HOOK.read_text()
     assert "launch-level" not in text
-    assert "orca orchestration" not in text
+    assert "transcript_path" not in text
+    verbs = set(re.findall(r"orca orchestration ([a-z-]+)", text))
+    assert verbs <= {"worker-list"}
+    for verb in (
+        "send",
+        "ask",
+        "check",
+        "task-list",
+        "dispatch-show",
+        "heartbeat",
+        "status",
+    ):
+        assert f"orca orchestration {verb}" not in text
 
 
 # --- filters: nothing is written ---------------------------------------------
@@ -244,6 +257,7 @@ FIELDS = {
     "decision",
     "reason_code",
     "blocks",
+    "identity_reason",
     "elapsed_ms",
     "orca_exit",
     "ask_message_id",
@@ -262,6 +276,7 @@ def test_row_has_every_field_and_decision_allow_with_unknown_signals(tmp_path):
     assert set(row) == FIELDS
     assert row["version"] == 1
     assert row["decision"] == "allow"
+    assert row["identity_reason"] == "tool_missing"
     assert row["session_id"] == "sess-1"
     assert row["hook_event_name"] == "Stop"
     assert row["signals"] == dict.fromkeys(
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
