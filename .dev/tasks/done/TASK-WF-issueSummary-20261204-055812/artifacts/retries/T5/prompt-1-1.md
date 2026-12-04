68f0f98c8065e4e0e2a91482b38d1cda3805b5a0
Review one task for spec compliance.

Task brief: T5 (Task 5: Update the install listing test)

Depends on: Task 1

In `tests/unit/test_cli_install.py` remove the six names from the `agents` listing of `_PACKAGE_RESOURCES` (lines 57, 60, 63, 64: `business-panel-experts.md`, `frontend-architect.md`, `learning-guide.md`, `rf-analyst.md`, `rf-assembler.md`, `rf-task-researcher.md`) and the three persona names from the `agents` listing of `_PLUGIN_RESOURCES` (lines 354 to 356). Re-wrap the remaining names so each line stays short and the lists remain alphabetical.

Acceptance criteria: (AC ids below are T5.AC1, T5.AC2, ... in order)
- [T5.AC1] `uv run pytest tests/unit/test_cli_install.py -q` passes against the trimmed `src/superclaude/agents/` and `plugins/superclaude/agents/` folders.
- [T5.AC2] `git grep -n -w -e business-panel-experts -e frontend-architect -e learning-guide -e rf-analyst -e rf-assembler -e rf-task-researcher -- tests/unit` prints nothing.
Global constraints: - Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).
Start sha: 68f0f98c8065e4e0e2a91482b38d1cda3805b5a0
Diff against the start snapshot: 
diff --git a/tests/unit/test_cli_install.py b/tests/unit/test_cli_install.py
index 7d36b95a8..204d3e763 100644
--- a/tests/unit/test_cli_install.py
+++ b/tests/unit/test_cli_install.py
@@ -54,14 +54,14 @@ _PACKAGE_RESOURCES = {
         """
 README.md __init__.py audit-analyzer.md audit-comparator.md audit-consolidator.md
 audit-scanner.md audit-validator.md auggie-reviewer.md backend-architect.md
-business-panel-experts.md confidence-calibrator.md debate-orchestrator.md
+confidence-calibrator.md debate-orchestrator.md
 deep-research-agent.md deep-research.md devops-architect.md eval-docs-loader.md
 eval-run-reporter.md eval-suite-author.md evidence-validator.md
-frontend-architect.md implement-retry-adviser.md learning-guide.md merge-executor.md
+implement-retry-adviser.md merge-executor.md
 performance-engineer.md pm-agent.md python-expert.md quality-engineer.md refactoring-expert.md
 reflect-reviewer.md repo-index.md requirements-analyst.md reuse-auditor.md
-rf-analyst.md rf-assembler.md rf-qa-qualitative.md rf-qa.md
-rf-task-researcher.md root-cause-analyst.md
+rf-qa-qualitative.md rf-qa.md
+root-cause-analyst.md
 security-engineer.md self-review.md socratic-mentor.md system-architect.md
 technical-writer.md
 """
@@ -351,9 +351,9 @@ __init__.py
     ),
     "agents": _names(
         """
-__init__.py backend-architect.md business-panel-experts.md deep-research-agent.md
-deep-research.md devops-architect.md frontend-architect.md implement-retry-adviser.md
-learning-guide.md performance-engineer.md pm-agent.md python-expert.md
+__init__.py backend-architect.md deep-research-agent.md
+deep-research.md devops-architect.md implement-retry-adviser.md
+performance-engineer.md pm-agent.md python-expert.md
 quality-engineer.md refactoring-expert.md repo-index.md requirements-analyst.md
 root-cause-analyst.md security-engineer.md self-review.md socratic-mentor.md
 system-architect.md technical-writer.md

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:02:25Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1188
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1188
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents outside the touched files were found.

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
