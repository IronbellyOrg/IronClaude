4eb92557cf69eead0ac9463db96d8e03f0d272f3
Review one task for spec compliance.

Task brief: ## Task 1: Register the recommend hook in the installer's hooks file (id T1). Covers: REQ-1552003. In `src/superclaude/hooks/hooks.json`, add one registration to the `PreToolUse` list: matcher `Skill`, a single command hook with command `~/.claude/hooks/sc-recommend-phase0.sh`, type `command`, timeout 3, and no `description` key (no neighbouring entry has one). Insert it after the ask-format-check entry (the entry whose command is `~/.claude/hooks/ask-format-check.sh pre-tool`, lines 115-124) and before the launch-level-guard entry that follows it (starts at line 125). The launch-job-identity entry must stay last and the launch-level-guard entry must stay second to last, because `tests/hooks/test_launch_level_guard_registration.py` (lines 112-118) and `tests/cli/test_install_hooks.py` (lines 957 and 1335) pin that tail order. The installer's merge (`_merge_settings` in `src/superclaude/cli/install_hooks.py`, ownership by exact command string) needs no code change: a new source entry is inserted before the first registration owned by a later source entry.
Acceptance criteria:
- T1.AC1: `jq . src/superclaude/hooks/hooks.json` exits 0, and `jq '[.hooks.PreToolUse[] | select(.matcher == "Skill")] | length' src/superclaude/hooks/hooks.json` prints 1.
- T1.AC2: That entry's only hook has command `~/.claude/hooks/sc-recommend-phase0.sh` and timeout 3, the entry has no `description` key, and it sits between the ask-format-check entry and the launch-level-guard entry in the `PreToolUse` array.
- T1.AC3: The launch-job-identity registration is still the last `PreToolUse` entry and the launch-level-guard registration is still second to last.
- T1.AC4: `uv run pytest tests/hooks/test_launch_level_guard_registration.py tests/cli/test_install_hooks.py tests/cli/eval/test_hook_adapter.py tests/unit/test_cli_install.py -q` passes with the entry in place (no existing test needs editing).
- T1.AC5: Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/sc-recommend-phase0.sh:23
Global constraints: - Only four files may change: `.claude/settings.json`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`. Stop and ask before leaving them. Assumption from the source: fewer than 100 changed lines.
- Out of scope: `plugins/superclaude/hooks/hooks.json`, everything under `src/superclaude/hooks/scripts/`, the `Makefile`, and the documentation passages the source lists as a follow-up for the owner.
- Under `.claude/` only `.claude/settings.json` may be changed or staged; never stage the generated copies under `.claude/hooks/`, `.claude/skills/`, `.claude/agents/`, `.claude/commands/` or `.claude/templates/`.
- Keep tests lean: exactly two new tests, no others.
- Final regression commands (run by the executor after the last task, in this order): `make sync-dev`, `uv run pytest tests/cli/test_install_hooks.py tests/hooks tests/commands/test_routing_plugin_parity.py -q`, `uv run pytest`, `make lint`, `make verify-sync`.
Start sha: 4eb92557cf69eead0ac9463db96d8e03f0d272f3
Diff against the start snapshot: diff --git a/src/superclaude/hooks/hooks.json b/src/superclaude/hooks/hooks.json
index 5588574a0..e14494f79 100644
--- a/src/superclaude/hooks/hooks.json
+++ b/src/superclaude/hooks/hooks.json
@@ -122,6 +122,16 @@
           }
         ]
       },
+      {
+        "matcher": "Skill",
+        "hooks": [
+          {
+            "type": "command",
+            "command": "~/.claude/hooks/sc-recommend-phase0.sh",
+            "timeout": 3
+          }
+        ]
+      },
       {
         "matcher": "^(Bash|Skill|Agent|Task|Edit|Write|NotebookEdit|Monitor|Workflow|RemoteTrigger|SendMessage|Cron[A-Za-z]*|Schedule[A-Za-z]*)$|^mcp__.*(merge|push|commit|pull_request|create_or_update_file|delete_file|update_ref|create_ref|create_branch)",
         "hooks": [

Codegraph context
index_state: fresh; checked_at: 2026-12-19T23:37:09Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1552; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1552
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b, Grep/Read floor): src/superclaude/cli/install_hooks.py (reads this file and merges it into the user settings), tests/hooks/test_launch_level_guard_registration.py and tests/cli/test_install_hooks.py (pin the tail order of PreToolUse).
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
