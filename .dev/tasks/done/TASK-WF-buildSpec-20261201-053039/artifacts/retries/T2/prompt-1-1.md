ff770945e643517f8d5ef0f60694b9721e4e6608
Review one task for spec compliance.

Task brief: ## Task 2: Add the issue-criteria note to reflect's coverage-mapping reference

Depends on: Task 1

In `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md`, insert one paragraph after the capture-group list of `ID_REGEX` (the bullet list ending with the `T-\d+` entry, before the paragraph that starts "IDs are extracted from headings"). Its text: "Specs made from a GitHub issue can carry one `sc:issue:criteria` block written by `/sc:issue`. Its `REQ-<issue><ddd>` bullets are ordinary parsed IDs under this regex; no rule in this file changes for them, and the block's marker line holds no ID-shaped token." Change nothing else in the file.

Acceptance criteria:
- `git diff` of `coverage-mapping.md` shows only the inserted paragraph and its blank line; `ID_REGEX`, Pass 1 and Pass 2 text are untouched.
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `refs/report-template.md` and `src/superclaude/cli/reflect/panel_lint.py` are unchanged, and `tests/skills/test_reflect_coverage_parsing.py` now passes.
- The dependents `tests/unit/test_cli_install.py` and `src/superclaude/commands/reflect.md` still match the file.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: ff770945e643517f8d5ef0f60694b9721e4e6608
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md b/src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md
index 6c3fba0d0..13fa28346 100644
--- a/src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md
+++ b/src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md
@@ -218,6 +218,8 @@ Capture groups:
 - `SPEC-\d+` — alternate spec form (e.g., `SPEC-12`)
 - `T-\d+` — tasklist task identifier (e.g., `T-100`)
 
+Specs made from a GitHub issue can carry one `sc:issue:criteria` block written by `/sc:issue`. Its `REQ-<issue><ddd>` bullets are ordinary parsed IDs under this regex; no rule in this file changes for them, and the block's marker line holds no ID-shaped token.
+
 IDs are extracted from headings, list items, and inline prose. Code
 blocks (fenced ` ``` ` regions) are skipped to avoid false positives
 from example snippets.

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: Markdown/new-file task; dependents were looked up with Grep and Read (see the package's codegraph-grounding.md for the planned dependents).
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
