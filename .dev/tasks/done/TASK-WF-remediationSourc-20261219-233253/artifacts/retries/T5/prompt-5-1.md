46a7277087ab1520786890b346eb7a01134a7578
Review one task for spec compliance.

Task brief: ## Task 5: Add the installer registration test (id T5). Depends on: Task 1. Covers: REQ-1552003, REQ-1552004. In `tests/cli/test_install_hooks.py`, add `test_install_hooks_registers_sc_recommend_phase0_once` near line 826 (after `test_install_hooks_installs_and_registers_block_bare_python` at line 811 and its helper `_assert_block_bare_python_installed` at line 799, whose real-source install pattern it follows), parametrized on `force` with `[False, True]`. It runs `install_hooks(target_path=tmp_path / ".claude" / "settings.json", force=force)` twice against the real `src/superclaude/hooks/hooks.json` (no `fake_source_hooks` fixture), asserts `ok` both times, then reads `hooks.PreToolUse` from the written settings file and asserts that exactly one hook has command `~/.claude/hooks/sc-recommend-phase0.sh`, that its registration has matcher `Skill`, and that the hook equals `{"type": "command", "command": "~/.claude/hooks/sc-recommend-phase0.sh", "timeout": 3}`. It also asserts `tmp_path / ".claude" / "hooks" / "sc-recommend-phase0.sh"` is a file and executable (`os.access(path, os.X_OK)`; the installer chmods 0o755 at `install_hooks.py:297-300`).
Acceptance criteria:
- T5.AC1: `uv run pytest tests/cli/test_install_hooks.py -k registers_sc_recommend_phase0_once -q` passes for both `force` values after Task 1, and the second install leaves exactly one matching entry (no duplicate, no removal).
- T5.AC2: With the Task 1 entry removed from `src/superclaude/hooks/hooks.json` in a scratch copy of the repo, the test fails on the one-entry assertion.
- T5.AC3: The test writes only under `tmp_path`; it never reads or writes the real `~/.claude`.
- T5.AC4: `uv run pytest tests/cli/test_install_hooks.py -q` passes in full.
Global constraints: - Only four files may change: `.claude/settings.json`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`. Stop and ask before leaving them. Assumption from the source: fewer than 100 changed lines.
- Out of scope: `plugins/superclaude/hooks/hooks.json`, everything under `src/superclaude/hooks/scripts/`, the `Makefile`, and the documentation passages the source lists as a follow-up for the owner.
- Under `.claude/` only `.claude/settings.json` may be changed or staged; never stage the generated copies under `.claude/hooks/`, `.claude/skills/`, `.claude/agents/`, `.claude/commands/` or `.claude/templates/`.
- Keep tests lean: exactly two new tests, no others.
- Final regression commands (run by the executor after the last task, in this order): `make sync-dev`, `uv run pytest tests/cli/test_install_hooks.py tests/hooks tests/commands/test_routing_plugin_parity.py -q`, `uv run pytest`, `make lint`, `make verify-sync`.
Start sha: 46a7277087ab1520786890b346eb7a01134a7578
Diff against the start snapshot: diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 5e0986f97..5a4bc34b8 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -847,6 +847,36 @@ def test_install_hooks_installs_and_registers_block_bare_python(tmp_path, monkey
     _assert_block_bare_python_installed(fake_home / ".claude")
 
 
+_SC_RECOMMEND_PHASE0_HOOK = "~/.claude/hooks/sc-recommend-phase0.sh"
+
+
+@pytest.mark.parametrize("force", [False, True])
+def test_install_hooks_registers_sc_recommend_phase0_once(tmp_path, force):
+    target = tmp_path / ".claude" / "settings.json"
+    for _ in range(2):
+        ok, message = install_hooks(target_path=target, force=force)
+        assert ok, message
+
+    registrations = json.loads(target.read_text())["hooks"]["PreToolUse"]
+    entries = [
+        (reg.get("matcher"), h)
+        for reg in registrations
+        for h in reg["hooks"]
+        if h.get("command") == _SC_RECOMMEND_PHASE0_HOOK
+    ]
+    assert len(entries) == 1
+    matcher, hook = entries[0]
+    assert matcher == "Skill"
+    assert hook == {
+        "type": "command",
+        "command": _SC_RECOMMEND_PHASE0_HOOK,
+        "timeout": 3,
+    }
+    script = tmp_path / ".claude" / "hooks" / "sc-recommend-phase0.sh"
+    assert script.is_file()
+    assert os.access(script, os.X_OK)
+
+
 _REQUIRE_ORCA_AGENT_HOOK = "~/.claude/hooks/require-orca-worktree-agent.sh"

Codegraph context
index_state: fresh; checked_at: 2026-12-19T23:37:09Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1552; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1552
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b, Grep/Read floor): the test calls `install_hooks` in `src/superclaude/cli/install_hooks.py` and reads the real `src/superclaude/hooks/hooks.json` (changed by T1); no other file calls it.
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
