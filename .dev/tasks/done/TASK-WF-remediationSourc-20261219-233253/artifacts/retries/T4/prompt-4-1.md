9febdc52978fc1e1ce71dbbc5e4fccb5f283480a
Review one task for spec compliance.

Task brief: ## Task 4: Add the project-settings test (id T4). Depends on: Task 3. Covers: REQ-1552002, REQ-1552004. In `tests/cli/test_install_hooks.py`, add `test_project_settings_hooks_use_installed_copies` near line 729 (after the existing real-`hooks.json` tests, using the same `Path(__file__).resolve().parents[2]` repo-root pattern as the test at line 693). It reads the tracked `.claude/settings.json`, collects every hook command from every event, and asserts four things: the command `$HOME/.claude/hooks/reject-workspace-writes.sh` is present (so deleting the guard cannot make the test pass); no command contains `.claude/hooks/` unless it starts with `$HOME/.claude/hooks/`; the basename of every `$HOME/.claude/hooks/<name>` command is a member of `_FRESHNESS_SCRIPTS` (import it from `superclaude.cli.install_hooks`, as the test at line 13 of `tests/hooks/test_worker_stop_guard_registration.py` does); and no command names `sc-recommend-phase0`.
Acceptance criteria:
- T4.AC1: `uv run pytest tests/cli/test_install_hooks.py -k project_settings_hooks_use_installed_copies -q` passes after Task 3.
- T4.AC2: Reverting only line 10 of `.claude/settings.json` to `$CLAUDE_PROJECT_DIR/.claude/hooks/reject-workspace-writes.sh` in a scratch copy of the repo makes this test fail on the presence assertion and on the prefix assertion; the test never reads `.claude/hooks/` (it needs no `make sync-dev`).
- T4.AC3: The test adds no new import beyond `_FRESHNESS_SCRIPTS` and no fixture.
Global constraints: - Only four files may change: `.claude/settings.json`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`. Stop and ask before leaving them. Assumption from the source: fewer than 100 changed lines.
- Out of scope: `plugins/superclaude/hooks/hooks.json`, everything under `src/superclaude/hooks/scripts/`, the `Makefile`, and the documentation passages the source lists as a follow-up for the owner.
- Under `.claude/` only `.claude/settings.json` may be changed or staged; never stage the generated copies under `.claude/hooks/`, `.claude/skills/`, `.claude/agents/`, `.claude/commands/` or `.claude/templates/`.
- Keep tests lean: exactly two new tests, no others.
- Final regression commands (run by the executor after the last task, in this order): `make sync-dev`, `uv run pytest tests/cli/test_install_hooks.py tests/hooks tests/commands/test_routing_plugin_parity.py -q`, `uv run pytest`, `make lint`, `make verify-sync`.
Start sha: 9febdc52978fc1e1ce71dbbc5e4fccb5f283480a
Diff against the start snapshot: diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index df550bef8..5e0986f97 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -738,6 +738,27 @@ def test_codegraph_hook_script_is_packaged_listed_and_mirrored():
     assert source.read_text().startswith("#!/bin/sh\n")
 
 
+def test_project_settings_hooks_use_installed_copies():
+    """The tracked project settings run installed hook copies, not .claude/hooks/."""
+    from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS
+
+    settings = Path(__file__).resolve().parents[2] / ".claude/settings.json"
+    commands = [
+        h["command"]
+        for registrations in json.loads(settings.read_text())["hooks"].values()
+        for reg in registrations
+        for h in reg["hooks"]
+    ]
+    prefix = "$HOME/.claude/hooks/"
+    assert prefix + "reject-workspace-writes.sh" in commands
+    for command in commands:
+        if ".claude/hooks/" in command:
+            assert command.startswith(prefix), command
+            assert Path(command).name in _FRESHNESS_SCRIPTS, command
+        # The installer registers this one for every project (hooks.json).
+        assert "sc-recommend-phase0" not in command, command
+
+
 def test_real_hooks_json_gates_write_in_pre_tool_use():
     """Pin the matcher tools list so the gated set doesn't drift silently."""
     real_hooks = (

Codegraph context
index_state: fresh; checked_at: 2026-12-19T23:37:09Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1552; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1552
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b, Grep/Read floor): the test reads `.claude/settings.json` (changed by T3) and imports `_FRESHNESS_SCRIPTS` from `src/superclaude/cli/install_hooks.py`; no other file calls it.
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
