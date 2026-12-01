b6c0fd970d6f9898d3e0a6c7c16318f5ebd4f03a
Review one task for spec compliance.

Task brief: ## Task 8: Add the citation rule to the plan template and the gate line, with plugin mirrors

In `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` and, identically, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, in the HTML comment after the line "Every source requirement maps to at least one task; no requirement is silently dropped.", add: "When the Source holds an `sc:issue:criteria` block, put the IDs a task delivers on one `Covers:` line in that task's body, for example `Covers: REQ-899001, REQ-899003`: one full ID per token, no ranges or shortened forms. Name every block ID on at least one task's `Covers:` line. Write a block ID nowhere else (not in Goal, Constraints or a deferral note; a deferral names the item's text). Restate the criterion's key words in the task's `Acceptance criteria:` bullets." In `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`, add to the schema-min list after the no-checkbox line: "when `source.md` holds an `sc:issue:criteria` block with `items` above 0, every `REQ-` ID that block defines appears on a `Covers:` line inside a `## Task N:` body, and no block ID appears on any other plan line". Then copy the edited skill ref template and `quality-gates.md` to `plugins/superclaude/skills/sc-workflow-protocol/refs/` so those mirrors stay byte-identical. Do not edit `src/superclaude/skills/sc-workflow-protocol/SKILL.md`.

Acceptance criteria:
- The template rule is in the skill ref and in `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and the schema-min line is in `quality-gates.md`; `cmp` shows no difference between the three template copies or between `quality-gates.md` and its plugin mirror.
- A `Covers:` line is neither a checkbox nor a numbered line, so the existing no-checkbox rule still accepts it.
- `tests/commands/test_workflow_command.py`, `tests/cli/reflect/test_remediation_source_template.py`, `tests/skills/test_task_workspace_lifecycle.py` and `tests/unit/test_cli_install.py` still pass.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: b6c0fd970d6f9898d3e0a6c7c16318f5ebd4f03a
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
index 74bc703a4..4a038bf24 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
@@ -11,6 +11,7 @@ Keep task IDs stable, order dependent tasks, and add phases only when they help
 Each Task heading is one implementable change; acceptance criteria describe observable outcomes, not just "tests pass".
 Use plain bullets, not checkboxes or numbered steps: /sc:implement treats those as separate tasks.
 Every source requirement maps to at least one task; no requirement is silently dropped.
+When the Source holds an `sc:issue:criteria` block, put the IDs a task delivers on one `Covers:` line in that task's body, for example `Covers: REQ-899001, REQ-899003`: one full ID per token, no ranges or shortened forms. Name every block ID on at least one task's `Covers:` line. Write a block ID nowhere else (not in Goal, Constraints or a deferral note; a deferral names the item's text). Restate the criterion's key words in the task's `Acceptance criteria:` bullets.
 DO NOT invent requirements, paths, or APIs not found in the Source or the repo.
 Each Task must stand alone (its reviewer sees only that task and the Constraints): name every file and source section it needs.
 No task that only reads/loads context; fold reading into the task that uses it.
diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
index 754f0d512..a0461d7dd 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
@@ -27,6 +27,7 @@ Delivery files named by tasks are repo-relative and canonical (`src/…`, `tests
 - template comment and template 00 `[...]` placeholders removed
 - ≥1 `## Task N:`; every Task has `Acceptance criteria:` with ≥1 bullet
 - no checkbox (`- [ ]`, `- [x]`, `* [ ]`) or numbered (`1.`, `1)`) lines anywhere, fenced code included — `/sc:implement` enumerates them as tasks
+- when `source.md` holds an `sc:issue:criteria` block with `items` above 0, every `REQ-` ID that block defines appears on a `Covers:` line inside a `## Task N:` body, and no block ID appears on any other plan line
 
 ## Full (standard/deep)
 
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md b/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
index 74bc703a4..4a038bf24 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
@@ -11,6 +11,7 @@ Keep task IDs stable, order dependent tasks, and add phases only when they help
 Each Task heading is one implementable change; acceptance criteria describe observable outcomes, not just "tests pass".
 Use plain bullets, not checkboxes or numbered steps: /sc:implement treats those as separate tasks.
 Every source requirement maps to at least one task; no requirement is silently dropped.
+When the Source holds an `sc:issue:criteria` block, put the IDs a task delivers on one `Covers:` line in that task's body, for example `Covers: REQ-899001, REQ-899003`: one full ID per token, no ranges or shortened forms. Name every block ID on at least one task's `Covers:` line. Write a block ID nowhere else (not in Goal, Constraints or a deferral note; a deferral names the item's text). Restate the criterion's key words in the task's `Acceptance criteria:` bullets.
 DO NOT invent requirements, paths, or APIs not found in the Source or the repo.
 Each Task must stand alone (its reviewer sees only that task and the Constraints): name every file and source section it needs.
 No task that only reads/loads context; fold reading into the task that uses it.
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md b/src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
index 754f0d512..a0461d7dd 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
@@ -27,6 +27,7 @@ Delivery files named by tasks are repo-relative and canonical (`src/…`, `tests
 - template comment and template 00 `[...]` placeholders removed
 - ≥1 `## Task N:`; every Task has `Acceptance criteria:` with ≥1 bullet
 - no checkbox (`- [ ]`, `- [x]`, `* [ ]`) or numbered (`1.`, `1)`) lines anywhere, fenced code included — `/sc:implement` enumerates them as tasks
+- when `source.md` holds an `sc:issue:criteria` block with `items` above 0, every `REQ-` ID that block defines appears on a `Covers:` line inside a `## Task N:` body, and no block ID appears on any other plan line
 
 ## Full (standard/deep)
 
diff --git a/src/superclaude/templates/workflow/00_mdtm_template_simple_task.md b/src/superclaude/templates/workflow/00_mdtm_template_simple_task.md
index 74bc703a4..4a038bf24 100644
--- a/src/superclaude/templates/workflow/00_mdtm_template_simple_task.md
+++ b/src/superclaude/templates/workflow/00_mdtm_template_simple_task.md
@@ -11,6 +11,7 @@ Keep task IDs stable, order dependent tasks, and add phases only when they help
 Each Task heading is one implementable change; acceptance criteria describe observable outcomes, not just "tests pass".
 Use plain bullets, not checkboxes or numbered steps: /sc:implement treats those as separate tasks.
 Every source requirement maps to at least one task; no requirement is silently dropped.
+When the Source holds an `sc:issue:criteria` block, put the IDs a task delivers on one `Covers:` line in that task's body, for example `Covers: REQ-899001, REQ-899003`: one full ID per token, no ranges or shortened forms. Name every block ID on at least one task's `Covers:` line. Write a block ID nowhere else (not in Goal, Constraints or a deferral note; a deferral names the item's text). Restate the criterion's key words in the task's `Acceptance criteria:` bullets.
 DO NOT invent requirements, paths, or APIs not found in the Source or the repo.
 Each Task must stand alone (its reviewer sees only that task and the Constraints): name every file and source section it needs.
 No task that only reads/loads context; fold reading into the task that uses it.

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: dependents named in the task (test_workflow_command, test_remediation_source_template, test_task_workspace_lifecycle, test_cli_install) were run and pass; cmp of the three template copies and of both plugin mirrors printed no difference.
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
