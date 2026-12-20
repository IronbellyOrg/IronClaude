be79145aaec1b8ed1b1a51bcc18da50c0aa3062c
Review one task for spec compliance.

Task brief: ## Task 2: Rewrite the installer comments for the two project-registered scripts (id T2). Covers: REQ-1552004. In `src/superclaude/cli/install_hooks.py`, rewrite the two comment blocks inside `_FRESHNESS_SCRIPTS`: the block above `"reject-workspace-writes.sh"` (lines 54-65) and the block above `"sc-recommend-phase0.sh"` (lines 69-78). For the guard: it is registered only by this repository's project `.claude/settings.json`, which runs the installed copy at `$HOME/.claude/hooks/reject-workspace-writes.sh`, so a checkout needs `superclaude install` and not `make sync-dev`; it stays in the list because `make verify-sync` (`Makefile` lines 344-363) requires every script under `src/superclaude/hooks/scripts/` to be listed. For the recommend script: it is registered for every project by `src/superclaude/hooks/hooks.json` (PreToolUse, matcher `Skill`), like the other hooks, and is fail-open and advisory. Change comments only: the list entries (lines 65 and 78) and all code stay as they are.
Acceptance criteria:
- T2.AC1: `grep -n 'CLAUDE_PROJECT_DIR' src/superclaude/cli/install_hooks.py` prints nothing.
- T2.AC2: `reject-workspace-writes.sh` and `sc-recommend-phase0.sh` each still appear exactly once as list entries in `_FRESHNESS_SCRIPTS`, and `git diff` for this file shows only comment lines changed.
- T2.AC3: The guard comment names `$HOME/.claude/hooks/reject-workspace-writes.sh` and `superclaude install`; the recommend comment says the source `hooks.json` registers it (PreToolUse, matcher `Skill`).
- T2.AC4: `make lint` passes for the file.
- T2.AC5: Start state: none, launch path unchanged: src/superclaude/cli/install_hooks.py:187
Global constraints: - Only four files may change: `.claude/settings.json`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`. Stop and ask before leaving them. Assumption from the source: fewer than 100 changed lines.
- Out of scope: `plugins/superclaude/hooks/hooks.json`, everything under `src/superclaude/hooks/scripts/`, the `Makefile`, and the documentation passages the source lists as a follow-up for the owner.
- Under `.claude/` only `.claude/settings.json` may be changed or staged; never stage the generated copies under `.claude/hooks/`, `.claude/skills/`, `.claude/agents/`, `.claude/commands/` or `.claude/templates/`.
- Keep tests lean: exactly two new tests, no others.
- Final regression commands (run by the executor after the last task, in this order): `make sync-dev`, `uv run pytest tests/cli/test_install_hooks.py tests/hooks tests/commands/test_routing_plugin_parity.py -q`, `uv run pytest`, `make lint`, `make verify-sync`.
Start sha: be79145aaec1b8ed1b1a51bcc18da50c0aa3062c
Diff against the start snapshot: diff --git a/src/superclaude/cli/install_hooks.py b/src/superclaude/cli/install_hooks.py
index 1586ff574..3bb9492f7 100644
--- a/src/superclaude/cli/install_hooks.py
+++ b/src/superclaude/cli/install_hooks.py
@@ -51,30 +51,26 @@ _FRESHNESS_SCRIPTS = [
     # Not strictly a "freshness" hook by lineage, but lives in the same hooks/scripts/
     # directory and shares the install pipeline; kept here to avoid a second list.
     "auggie-flag-clear.sh",
-    # Project-local workspace-write guard. Registered in the IronClaude
-    # project's `<project>/.claude/settings.json` PreToolUse with command
-    # `$CLAUDE_PROJECT_DIR/.claude/hooks/reject-workspace-writes.sh` — i.e.,
-    # Claude Code resolves it relative to the project directory, NOT
-    # `~/.claude/hooks/`. End-user installs that touch unrelated projects
-    # therefore have no registration pointing at this script and it sits
-    # dormant in their `~/.claude/hooks/` (harmless). It is listed here
-    # because (a) the project ships a `.claude/hooks/reject-workspace-writes.sh`
-    # mirror via `make sync-dev` and (b) the `=== Installer Registration ===`
-    # check in `make verify-sync` requires every entry of
-    # `src/superclaude/hooks/scripts/*.sh` to be a member of this list.
+    # Project-only workspace-write guard. Registered only by this repository's
+    # `.claude/settings.json` PreToolUse, which runs the installed copy
+    # `$HOME/.claude/hooks/reject-workspace-writes.sh`, so a checkout needs
+    # `superclaude install` (not `make sync-dev`). hooks.json does not register
+    # it, so installs that touch unrelated projects leave it dormant in
+    # `~/.claude/hooks/` (harmless). It is listed here because the
+    # `=== Installer Registration ===` check in `make verify-sync` requires
+    # every entry of `src/superclaude/hooks/scripts/*.sh` to be a member of
+    # this list.
     "reject-workspace-writes.sh",
     # Pragmatic output style for subagents: injects
     # ~/.claude/output-styles/pragmatic-helper.md at SubagentStart (needs node).
     "pragmatic-subagent.js",
-    # Project-local PreToolUse hook for /sc:recommend Phase 0. When the Skill
-    # tool invokes `sc-recommend`, injects a context block reminding the model
-    # that live surface enumeration + mandatory auggie semantic ranking +
-    # per-candidate Read-based verification are required before any
-    # recommendation is emitted. Fail-open (exit 0); never blocks. Registered
-    # in this project's `.claude/settings.json` PreToolUse with the
-    # project-relative `$CLAUDE_PROJECT_DIR/.claude/hooks/sc-recommend-phase0.sh`
-    # command — same pattern as `reject-workspace-writes.sh`, harmless when
-    # unregistered in unrelated projects.
+    # PreToolUse hook for /sc:recommend Phase 0. When the Skill tool invokes
+    # `sc-recommend`, injects a context block reminding the model that live
+    # surface enumeration + mandatory auggie semantic ranking + per-candidate
+    # Read-based verification are required before any recommendation is
+    # emitted. Fail-open (exit 0); never blocks. Registered for every project
+    # by the source `hooks.json` (PreToolUse, matcher `Skill`), like the other
+    # hooks.
     "sc-recommend-phase0.sh",
     # SessionStart (startup) hook: starts one detached `codegraph init --yes` in a
     # git checkout that has no .codegraph/codegraph.db. Fail-open, silent, exit 0.

Codegraph context
index_state: fresh; checked_at: 2026-12-19T23:37:09Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1552; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1552
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (Q2b, Grep/Read floor): the change is comment-only; `_FRESHNESS_SCRIPTS` entries are unchanged, and the `=== Installer Registration ===` check in the Makefile (lines 344-363) reads the list.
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
