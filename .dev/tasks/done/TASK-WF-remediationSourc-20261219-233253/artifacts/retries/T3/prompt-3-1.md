3dc5434a194f4413bb7c591327a1d4bda798c364
Review one task for spec compliance.

Task brief: ## Task 3: Point the project guard at the installed copy and drop the project recommend entry (id T3). Depends on: Task 1. Covers: REQ-1552001, REQ-1552002, REQ-1552003. In `.claude/settings.json`, change the command on line 10 from `$CLAUDE_PROJECT_DIR/.claude/hooks/reject-workspace-writes.sh` to `$HOME/.claude/hooks/reject-workspace-writes.sh`, keeping matcher `Write|Edit`, timeout 3 and the existing `description`. Delete the whole second `PreToolUse` registration (matcher `Skill`, lines 15-25, command `$CLAUDE_PROJECT_DIR/.claude/hooks/sc-recommend-phase0.sh`) so the recommend hook runs once, from the user settings the installer writes. This task depends on Task 1 so the installer registration exists before the project registration goes away. `.claude/settings.json` is the only tracked file under `.claude/`; no other `.claude/` path changes.
Acceptance criteria:
- T3.AC1: `jq . .claude/settings.json` exits 0, `PreToolUse` holds exactly one registration with matcher `Write|Edit` and command `$HOME/.claude/hooks/reject-workspace-writes.sh`, timeout 3, and the file has no registration with matcher `Skill`.
- T3.AC2: `grep -c 'CLAUDE_PROJECT_DIR' .claude/settings.json` prints 0, and the only `.claude/hooks/` substring left in the file is the one preceded by `$HOME/`.
- T3.AC3: Running the file's own guard command from a worktree that has no `.claude/hooks/` folder rejects a matching path: extract it with `jq -r '.hooks.PreToolUse[0].hooks[0].command' .claude/settings.json`, then pipe `{"tool_input":{"file_path":"/tmp/x/.claude/skills/demo-workspace/a.md"}}` into `bash -c` of that string; the exit code is 2 and stderr names `.dev/eval-workspaces/demo/a.md`.
- T3.AC4: `git status --porcelain` (which covers staged, unstaged and untracked paths) lists `.claude/settings.json`, and `git status --porcelain | grep -v -E '^.. (\.dev/|\.claude/settings\.json$|src/superclaude/hooks/hooks\.json$|src/superclaude/cli/install_hooks\.py$|tests/cli/test_install_hooks\.py$)'` prints nothing.
- T3.AC5: Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/reject-workspace-writes.sh:20
Global constraints: - Only four files may change: `.claude/settings.json`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`. Stop and ask before leaving them. Assumption from the source: fewer than 100 changed lines.
- Out of scope: `plugins/superclaude/hooks/hooks.json`, everything under `src/superclaude/hooks/scripts/`, the `Makefile`, and the documentation passages the source lists as a follow-up for the owner.
- Under `.claude/` only `.claude/settings.json` may be changed or staged; never stage the generated copies under `.claude/hooks/`, `.claude/skills/`, `.claude/agents/`, `.claude/commands/` or `.claude/templates/`.
- Keep tests lean: exactly two new tests, no others.
- Final regression commands (run by the executor after the last task, in this order): `make sync-dev`, `uv run pytest tests/cli/test_install_hooks.py tests/hooks tests/commands/test_routing_plugin_parity.py -q`, `uv run pytest`, `make lint`, `make verify-sync`.
Start sha: 3dc5434a194f4413bb7c591327a1d4bda798c364
Diff against the start snapshot: diff --git a/.claude/settings.json b/.claude/settings.json
index 696fe3c69..22e77e911 100644
--- a/.claude/settings.json
+++ b/.claude/settings.json
@@ -7,18 +7,7 @@
         "hooks": [
           {
             "type": "command",
-            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/reject-workspace-writes.sh",
-            "timeout": 3
-          }
-        ]
-      },
-      {
-        "matcher": "Skill",
-        "description": "Phase-0 gate for sc:recommend. When the Skill tool invokes `sc-recommend` (or legacy `sc-recommend-protocol`), inject a context block reminding the model that live surface enumeration + mandatory auggie semantic ranking + per-candidate Read-based verification are required before any recommendation is emitted. Fail-open (exit 0); the hook does not block the Skill tool, it makes the Phase 0 contract unmissable at the moment of invocation. Source: src/superclaude/skills/sc-recommend/SKILL.md Phase 0.",
-        "hooks": [
-          {
-            "type": "command",
-            "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/sc-recommend-phase0.sh",
+            "command": "$HOME/.claude/hooks/reject-workspace-writes.sh",
             "timeout": 3
           }
         ]

Codegraph context
index_state: fresh; checked_at: 2026-12-19T23:37:09Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1552; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1552
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b, Grep/Read floor): `src/superclaude/hooks/hooks.json` (the installer registration of `sc-recommend-phase0.sh` that replaces the removed project entry); no test reads this file yet.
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
