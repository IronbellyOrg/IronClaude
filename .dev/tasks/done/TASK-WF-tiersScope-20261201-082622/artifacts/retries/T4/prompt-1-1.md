50ee459423b613c757429af84782a628c3d801e0
Review one task for spec compliance.

Task brief: 
Depends on: Task 3

In `src/superclaude/agents/confidence-calibrator.md`, `evidence-validator.md`, `reflect-reviewer.md` and `reuse-auditor.md` (all under `src/superclaude/agents/`) change `model: sonnet` to `model: claude-gw-tier1b`. Run `make sync-dev` after the edits.

Acceptance criteria:
- T4.AC1: Each of the four files has exactly one `model:` line with the value `claude-gw-tier1b`, and `git diff --numstat` shows `1 1` for each.
- T4.AC2: `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py tests/cli/reflect tests/troubleshoot tests/pr_submit tests/agents tests/skills/test_review_severity_rule.py tests/skills/test_codegraph_adoption.py tests/skills/test_worker_contract.py -q` passes.
Global constraints: 
- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
Start sha: 50ee459423b613c757429af84782a628c3d801e0
Diff against the start snapshot: diff --git a/src/superclaude/agents/confidence-calibrator.md b/src/superclaude/agents/confidence-calibrator.md
index 5fcee4440..8f7d3dad5 100644
--- a/src/superclaude/agents/confidence-calibrator.md
+++ b/src/superclaude/agents/confidence-calibrator.md
@@ -3,7 +3,7 @@ name: confidence-calibrator
 description: Independently re-grades a hypothesis card against a 6-dimension rubric and returns calibrated confidence plus an escalation recommendation. Used by sc:troubleshoot-protocol in Wave 1 (Tier 1 calibration) and Wave 3 (per-card Tier 2 calibration). Designed to reduce — not eliminate — the anchoring bias of in-context self-grading by stripping the formation context.
 category: analysis
 tools: Read
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 25
 permissionMode: plan
 ---
diff --git a/src/superclaude/agents/evidence-validator.md b/src/superclaude/agents/evidence-validator.md
index b3d64111c..1ff6c7677 100644
--- a/src/superclaude/agents/evidence-validator.md
+++ b/src/superclaude/agents/evidence-validator.md
@@ -3,7 +3,7 @@ name: evidence-validator
 description: Independent last-gate validator that re-Reads every file:line citation in a draft report, drops unfounded items, and returns the verified evidence set. Used by sc:troubleshoot-protocol in Wave 5 before REPORT.md is finalized; designed to be reusable by any skill that produces an evidence-cited report.
 category: quality
 tools: Read, Grep, Glob
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 50
 permissionMode: plan
 omitClaudeMd: true
diff --git a/src/superclaude/agents/reflect-reviewer.md b/src/superclaude/agents/reflect-reviewer.md
index 74a146411..e1b262033 100644
--- a/src/superclaude/agents/reflect-reviewer.md
+++ b/src/superclaude/agents/reflect-reviewer.md
@@ -3,7 +3,7 @@ name: reflect-reviewer
 description: Restricted read-only deviation-audit agent for sc:reflect Wave-3. Audits completed work against its driving spec/tasklist and classifies every divergence under the 4-category deviation taxonomy (Authorized expansion / Necessary deviation / Drift / Regression). Spawned as one of N heterogeneous Tier-2 reviewers; carries a read-only tool allowlist (no Bash/Edit/Write/Task) so a reviewer can never mutate the repository it is auditing. Returns structured deviation findings; the orchestrator persists them.
 category: quality
 tools: Read, Grep, Glob, mcp__litellm__augment_code-augment_code_search, mcp__auggie__codebase-retrieval, mcp__codegraph__codegraph_search, mcp__codegraph__codegraph_node, mcp__codegraph__codegraph_callers, mcp__codegraph__codegraph_impact
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 50
 permissionMode: plan
 ---
diff --git a/src/superclaude/agents/reuse-auditor.md b/src/superclaude/agents/reuse-auditor.md
index adfcd4079..52667909c 100644
--- a/src/superclaude/agents/reuse-auditor.md
+++ b/src/superclaude/agents/reuse-auditor.md
@@ -3,7 +3,7 @@ name: reuse-auditor
 description: Independent reuse/consolidation auditor. For each new or proposed component, fingerprints its behaviour, searches the repo for prior art (name-agnostic), scores a composite similarity signal, and returns reuse findings with a verdict (reuse-by-import | mirror-shape | extract-shared | distinct) + consolidation recommendation. Detection only — never classifies deviations or gates. Reusable by any skill (sc:reflect, cleanup-audit, analyze, code-review).
 category: analysis
 tools: Read, Grep, Glob, mcp__litellm__augment_code-augment_code_search, mcp__auggie__codebase-retrieval, mcp__codegraph__codegraph_search, mcp__codegraph__codegraph_node, mcp__codegraph__codegraph_callers
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 50
 permissionMode: plan
 ---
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
