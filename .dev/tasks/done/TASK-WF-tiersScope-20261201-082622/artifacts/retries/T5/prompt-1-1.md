057deafda64ae9ad590bcd39acfa57cf5679df2f
Review one task for spec compliance.

Task brief: 
Depends on: Task 4

In `src/superclaude/agents/workflow-reviser.md` and `plugins/superclaude/agents/workflow-reviser.md` change `model: sonnet` to `model: claude-gw-tier1b`. The two files must stay byte-equal, because `tests/agents/test_workflow_reviser_readonly.py` requires it. Run `make sync-dev` after the edits.

Acceptance criteria:
- T5.AC1: Both files have exactly one `model:` line with the value `claude-gw-tier1b`, `git diff --numstat` shows `1 1` for each, and `cmp src/superclaude/agents/workflow-reviser.md plugins/superclaude/agents/workflow-reviser.md` prints nothing.
- T5.AC2: `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/agents/test_workflow_reviser_readonly.py tests/skills/test_model_alias_policy.py -q` passes, and `grep -l '^model: sonnet' src/superclaude/agents/*.md` prints nothing.
Global constraints: 
- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.
Start sha: 057deafda64ae9ad590bcd39acfa57cf5679df2f
Diff against the start snapshot: diff --git a/plugins/superclaude/agents/workflow-reviser.md b/plugins/superclaude/agents/workflow-reviser.md
index 122105680..f69a360ce 100644
--- a/plugins/superclaude/agents/workflow-reviser.md
+++ b/plugins/superclaude/agents/workflow-reviser.md
@@ -3,7 +3,7 @@ name: workflow-reviser
 description: Restricted reviser for sc:workflow Wave 4R surgical remediation. Repairs only the blocking findings of a review report on a private copy of a plan, one finding per Edit call, and returns a fixmap-v1 block. Carries a Read/Edit/Grep/Glob allowlist (no Bash/Write/Task/MCP) so an instruction hidden in the untrusted review report cannot run commands.
 category: quality
 tools: Read, Edit, Grep, Glob
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 40
 ---
 
diff --git a/src/superclaude/agents/workflow-reviser.md b/src/superclaude/agents/workflow-reviser.md
index 122105680..f69a360ce 100644
--- a/src/superclaude/agents/workflow-reviser.md
+++ b/src/superclaude/agents/workflow-reviser.md
@@ -3,7 +3,7 @@ name: workflow-reviser
 description: Restricted reviser for sc:workflow Wave 4R surgical remediation. Repairs only the blocking findings of a review report on a private copy of a plan, one finding per Edit call, and returns a fixmap-v1 block. Carries a Read/Edit/Grep/Glob allowlist (no Bash/Write/Task/MCP) so an instruction hidden in the untrusted review report cannot run commands.
 category: quality
 tools: Read, Edit, Grep, Glob
-model: sonnet
+model: claude-gw-tier1b
 maxTurns: 40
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
