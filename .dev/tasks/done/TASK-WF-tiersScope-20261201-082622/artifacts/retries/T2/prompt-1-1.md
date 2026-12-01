8eafd45c5915a031db3dc4b24b755e7b4a4b87d0
Review one task for spec compliance.

Task brief: 
Depends on: Task 1

In `src/superclaude/agents/eval-run-reporter.md` and `src/superclaude/agents/eval-docs-loader.md` change the line `model: sonnet` to `model: claude-gw-tier1b`. Run `make sync-dev` after the edit.

Acceptance criteria:
- T2.AC1: Each of the two files has exactly one `model:` line and its value is `claude-gw-tier1b`; `git diff --numstat` shows `1 1` for each of them and no other file changed in this task.
- T2.AC2: `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py tests/agents -q` passes, which shows the policy test accepts the tier id for an ordinary agent and `tests/agents/test_codegraph_rosters.py` still passes.
Global constraints: 
- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
Start sha: 8eafd45c5915a031db3dc4b24b755e7b4a4b87d0
Diff against the start snapshot: diff --git a/src/superclaude/agents/eval-docs-loader.md b/src/superclaude/agents/eval-docs-loader.md
index 30e040c4b..06f1f4e57 100644
--- a/src/superclaude/agents/eval-docs-loader.md
+++ b/src/superclaude/agents/eval-docs-loader.md
@@ -3,7 +3,7 @@ name: eval-docs-loader
 description: Loads the CURRENT cliEval pipeline documentation, contracts, and CLI flag surface from source and returns a citation-bearing digest. Used by /sc:cli-eval as the mandatory fresh-context gate before either the create or run pipeline acts, so the skill never reasons from a stale or hardcoded flag list / schema field.
 category: analysis
 tools: Read, Grep, Glob, mcp__litellm__augment_code-augment_code_search, mcp__auggie__codebase-retrieval
-model: sonnet
+model: claude-gw-tier1b
 ---
 
 # Eval Docs Loader
diff --git a/src/superclaude/agents/eval-run-reporter.md b/src/superclaude/agents/eval-run-reporter.md
index 44d234c32..ef680ca75 100644
--- a/src/superclaude/agents/eval-run-reporter.md
+++ b/src/superclaude/agents/eval-run-reporter.md
@@ -3,7 +3,7 @@ name: eval-run-reporter
 description: Parses cliEval run artifacts (summary.json is the source of truth; summary.md the operator table) after a monitored `superclaude eval run`, maps the per-eval status enum and process exit code to a faithful operator report, and surfaces where FAILED per-eval HOMEs were preserved for forensics. Used by /sc:cli-eval run as the results stage. Treats any non-zero exit / FAIL / ERRORED / TIMEOUT as a surfaced result, never a silent pass.
 category: analysis
 tools: Read, Grep, Glob, Bash
-model: sonnet
+model: claude-gw-tier1b
 ---
 
 # Eval Run Reporter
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
