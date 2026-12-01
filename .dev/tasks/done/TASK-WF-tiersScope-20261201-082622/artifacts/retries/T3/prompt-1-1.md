213b048530b5597bcb197846bea8522d32e28290
Review one task for spec compliance.

Task brief: 
Depends on: Task 2

In `src/superclaude/agents/audit-analyzer.md`, `audit-comparator.md`, `audit-consolidator.md`, `audit-scanner.md` and `audit-validator.md` (all under `src/superclaude/agents/`) change `model: sonnet` to `model: claude-gw-tier1b`. In `tests/skills/test_model_alias_policy.py` change the assertion in `test_cleanup_audit_docs_match_the_audit_scanner_pin` (line 325, `== "sonnet"`) to expect `claude-gw-tier1b`; update its docstring to say `audit-scanner` names tier 1b so the cleanup-audit docs do not say Haiku, and keep the function name. Run `make sync-dev` after the edits.

Acceptance criteria:
- T3.AC1: Each of the five files has exactly one `model:` line with the value `claude-gw-tier1b`, `git diff --numstat` shows `1 1` for each, and the only test line changed is the audit-scanner assertion and its docstring.
- T3.AC2: `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py tests/audit tests/agents -q` passes.
Global constraints: 
- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
Start sha: 213b048530b5597bcb197846bea8522d32e28290
Diff against the start snapshot: diff --git a/src/superclaude/agents/audit-analyzer.md b/src/superclaude/agents/audit-analyzer.md
index d8fa95f3b..53e29e75b 100644
--- a/src/superclaude/agents/audit-analyzer.md
+++ b/src/superclaude/agents/audit-analyzer.md
@@ -2,7 +2,7 @@
 name: audit-analyzer
 description: "Deep structural auditor for repository audit Pass 2. Produces mandatory 8-field per-file profiles with evidence."
 tools: Read, Grep, Glob
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 60
 permissionMode: plan
 ---
diff --git a/src/superclaude/agents/audit-comparator.md b/src/superclaude/agents/audit-comparator.md
index 9c0382b1f..fbea95fda 100644
--- a/src/superclaude/agents/audit-comparator.md
+++ b/src/superclaude/agents/audit-comparator.md
@@ -2,7 +2,7 @@
 name: audit-comparator
 description: "Cross-cutting comparator for repository audit Pass 3. Detects duplication, sprawl, and consolidation opportunities."
 tools: Read, Grep, Glob
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 60
 permissionMode: plan
 omitClaudeMd: true
diff --git a/src/superclaude/agents/audit-consolidator.md b/src/superclaude/agents/audit-consolidator.md
index 4e946fffa..c4f6590b1 100644
--- a/src/superclaude/agents/audit-consolidator.md
+++ b/src/superclaude/agents/audit-consolidator.md
@@ -2,7 +2,7 @@
 name: audit-consolidator
 description: "Consolidates audit batch reports into pass summaries and final reports with deduplication."
 tools: Read, Grep, Glob, Write
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 60
 permissionMode: plan
 ---
diff --git a/src/superclaude/agents/audit-scanner.md b/src/superclaude/agents/audit-scanner.md
index 459581fa1..4b832a14d 100644
--- a/src/superclaude/agents/audit-scanner.md
+++ b/src/superclaude/agents/audit-scanner.md
@@ -2,7 +2,7 @@
 name: audit-scanner
 description: "Fast read-only surface scanner for repository audit Pass 1. Classifies files as DELETE/REVIEW/KEEP with grep evidence."
 tools: Read, Grep, Glob
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 60
 permissionMode: plan
 ---
diff --git a/src/superclaude/agents/audit-validator.md b/src/superclaude/agents/audit-validator.md
index 0e3ef6ee5..29f1c7798 100644
--- a/src/superclaude/agents/audit-validator.md
+++ b/src/superclaude/agents/audit-validator.md
@@ -2,7 +2,7 @@
 name: audit-validator
 description: "Spot-check validator verifying audit finding accuracy by re-testing claims independently."
 tools: Read, Grep, Glob
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 60
 permissionMode: plan
 omitClaudeMd: true
diff --git a/tests/skills/test_model_alias_policy.py b/tests/skills/test_model_alias_policy.py
index 3198f732b..4dd4a03fe 100644
--- a/tests/skills/test_model_alias_policy.py
+++ b/tests/skills/test_model_alias_policy.py
@@ -321,8 +321,8 @@ def test_issue_chains_use_the_default_brainstorm_models() -> None:
 
 
 def test_cleanup_audit_docs_match_the_audit_scanner_pin() -> None:
-    """audit-scanner pins sonnet, so the cleanup-audit docs do not say Haiku."""
-    assert _frontmatter_model(SRC / "agents/audit-scanner.md") == "sonnet"
+    """audit-scanner names tier 1b, so the cleanup-audit docs do not say Haiku."""
+    assert _frontmatter_model(SRC / "agents/audit-scanner.md") == "claude-gw-tier1b"
     files = [
         *sorted((SRC / "skills/sc-cleanup-audit-protocol").rglob("*.md")),
         SRC / "commands/cleanup-audit.md",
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
