687dd8290bf61970e784c2461b5ece8cc5a809ba
Review one task for spec compliance.

Task brief: ## Task 3: Rewrite the two bug templates from comments 6 and 7 with the five bug gaps

Replace the body of `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md` with the code block of comment 6 (3,493 characters) and of `issue-bug-complex.md` with the code block of comment 7 (4,343 characters), then apply the five gaps of comment 11 to both, as the summary specifies:

- Fix approach starts with `/sc:troubleshoot`: the "Commands, in order" example becomes `/sc:troubleshoot "<symptom>" --scope <path>`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Check `src/superclaude/commands/troubleshoot.md` first and use only flags that exist there (`--scope` must be one of them; if not, drop it).
- Test plan for a bug: under "Tests to add or change" the first item is a test that fails on today's code for the reason in Current Behavior, written first; the manual check is allowed only when no automated test fits.
- Root Cause: both bug templates carry `## Root Cause (from /sc:analyze)` in the part they share (one line with `path:line` and a tag, or "Not known yet"); remove the complex-only "For Development Team (Root Cause Analysis)" heading, so the complex template only adds a block on top of the simple one.
- Both bug templates get `## Acceptance Criteria` with one checkbox placeholder, placed after Expected Behavior.
- The Environment version line reads: Version: <package or tool version of the repo this bug is in, branch or commit, and the date you read it, or "Not known yet">.

Acceptance criteria:
- T3.AC1: Both bug templates contain `/sc:troubleshoot` in Fix approach, `## Root Cause (from /sc:analyze)`, `## Acceptance Criteria` directly after Expected Behavior, the new Version line, and no "Root Cause Analysis" heading (`grep -n "Root Cause Analysis" src/superclaude/skills/sc-issue-protocol/templates/issue-bug-*.md` prints nothing).
- T3.AC2: `extract_items(body)` in `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:288` returns the items of a filled bug body's Acceptance Criteria section (call it from `uv run python -c` with the script's directory on the path, and record the result in `./artifacts/t3-criteria.log`); the script itself is not edited.
- T3.AC3: The plan block (Priority to Test plan) is byte-identical across all four templates (checked by Task 4's test).
- T3.AC4: A fresh subagent fills the bug-simple template for a sample bug into `./artifacts/t3-blind-fill-bug.md` without running `gh`, keeps every heading and fills the plan block.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- The "Decided for this work" section of `./source.md` is the agreed spec; nothing in it waits for an owner answer. Where the summary says Recommendation, follow it.
- The final texts of the four `/sc:issue` templates and the base texts of the new family live in comments of GitHub issue 921, not on disk. Read them with `gh issue view 921 --repo IronbellyOrg/IronClaude --json comments --jq '.comments[<n minus 1>].body'` (comment n of the thread is array index n minus 1): comments 1 to 4 are Full part 1, Full part 2, Standard and Lite (each inside a four-backtick markdown fence); comments 6 to 9 are bug simple, bug complex, feature simple and feature complex; comment 10 is the judge review (section 7 lists the changes to apply to the new family); comment 11 is the five bug gaps; comment 12 is the tier rule. This is a read-only GitHub call. Never post, edit or label anything on GitHub.
- Edit only under `src/superclaude/`, `tests/`, `docs/` and `CHANGELOG.md`. Never edit `~/.claude/`, never hand-edit or stage anything under `.claude/` (git-ignored; `make sync-dev` regenerates it), and add no plugin copy of any issue file (`tests/cli/test_issue_body_templates.py` forbids one).
- Leave untouched: the sentence at `src/superclaude/skills/sc-issue-protocol/refs/create.md:82` (pinned byte for byte by `tests/skills/test_issue_worker_agents.py:34-40` and `tests/skills/test_issue_protocol.py:837`), the template table rows of `src/superclaude/skills/sc-issue-protocol/SKILL.md`, the three `src/superclaude/agents/issue-worker-t{1,2,3}.md` files, the Priority rule set table in `refs/create.md`, and `scripts/estimate_filter.py`.
- Out of scope: any scoring script or code that reads the complexity framework (issue 923 and its consumers), unifying the two unknown-value phrases (`Not known yet` in the `/sc:issue` templates, `N/A: <reason>` in the new family), and editing worker agents.
- No new core file may name the upstream repo, the fork repo, `clickup`, or contain `<!-- sc:issue:` in any form. Repo names in the templates are placeholders such as `<owner/repo>`.
- Find lines by text, not by number: PRs 966, 967, 968 and 1017 moved lines in `SKILL.md`, `commands/issue.md`, `refs/create.md` and `docs/designs/sc-issue-command.md`.
- Run Python through `uv run` only.
Start sha: 687dd8290bf61970e784c2461b5ece8cc5a809ba
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
index dd4d153be..2c5e40a03 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
@@ -1,4 +1,4 @@
-<!-- /sc:issue bug template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->
+<!-- /sc:issue bug template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->
 
 ## Bug Summary
 
@@ -7,20 +7,26 @@
 ## Environment (OS, version)
 
 - OS: <operating system and version, or "Not known yet">
-- Version: <SuperClaude / package version, branch or commit, or "Not known yet">
+- Version: <package or tool version of the repo this bug is in, branch or commit, and the date you read it, or "Not known yet">
 
 ## Current Behavior
 
-<What happens now, as observed. Write "Not known yet" when nothing is known.>
+<What happens now, as observed, with a tag. Write "Not known yet" when nothing is known.>
 
 ## Expected Behavior
 
 <What should happen instead. Write "Not known yet" when nothing is known.>
 
+## Acceptance Criteria
+
+- [ ] <An observable condition that shows the bug is fixed, then the command that shows it in backticks when one exists, or "Not known yet">
+
 ## Steps to Reproduce
 
 1. <First step, or "Not known yet">
 
+Re-check: <the command that shows the bug and the output that proves it (say so if it changes anything), or "Not known yet">
+
 ## Impact Assessment (Severity, Blast Radius)
 
 - Severity: <low | medium | high | critical, with a one-line reason, or "Not known yet">
@@ -34,11 +40,15 @@
 
 ## Codebase Context (from `/sc:analyze`)
 
-<Files, symbols and behaviour the codebase pass found, each with a path:line, or "Not known yet">
+<Files, symbols and behaviour the codebase pass found, each with a path:line and a tag, or "Not known yet">
+
+## Root Cause (from /sc:analyze)
+
+<The mechanism that causes the bug, in one line with a path:line and a tag, or "Not known yet">
 
 ## Related Issues
 
-<Related or possibly duplicate issues as #number links, or "Not known yet">
+<Related or possibly duplicate issues as #number links, each with its state (OPEN, CLOSED or MERGED) and how it overlaps (same file, constrains this work, parent, or context only), or "Not known yet">
 
 ## Priority
 
@@ -48,17 +58,23 @@
 
 Repo: <owner/repo>. Base branch: <branch>.
 
-Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
+Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
+
+Commands, in order: /sc:troubleshoot "<symptom>" --scope <path>, then /sc:implement, then /sc:pr-submit --monitor 3.
 
 Steps, in order:
 
 - Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
 - Step 2: <the next step, with the files or components it touches>
 
+Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how to undo it>.
+
 ## Test plan
 
-- Tests to add or change: <test files and test names, or the manual check when no automated test fits>
-- Regression gate: <the full test suite, lint and sync checks that must pass>
-- How a reviewer verifies: <the commands to run and what a pass looks like>
+- Tests to add or change: <first, a test that fails on today's code for the reason in Current Behavior, written before the fix; then any other test files and test names; a manual check only when no automated test fits>
+- Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
+- How a reviewer verifies:
+  - [ ] <the command that proves the work is done, and what a pass looks like>
+  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>
 
 <!-- sc:issue:create template=issue-bug-simple -->

diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
index 76f2808ac..8bab8fdf3 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
@@ -1,4 +1,4 @@
-<!-- /sc:issue bug template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->
+<!-- /sc:issue bug template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->
 
 ## Bug Summary
 
@@ -7,20 +7,26 @@
 ## Environment (OS, version)
 
 - OS: <operating system and version, or "Not known yet">
-- Version: <SuperClaude / package version, branch or commit, or "Not known yet">
+- Version: <package or tool version of the repo this bug is in, branch or commit, and the date you read it, or "Not known yet">
 
 ## Current Behavior
 
-<What happens now, as observed. Write "Not known yet" when nothing is known.>
+<What happens now, as observed, with a tag. Write "Not known yet" when nothing is known.>
 
 ## Expected Behavior
 
 <What should happen instead. Write "Not known yet" when nothing is known.>
 
+## Acceptance Criteria
+
+- [ ] <An observable condition that shows the bug is fixed, then the command that shows it in backticks when one exists, or "Not known yet">
+
 ## Steps to Reproduce
 
 1. <First step, or "Not known yet">
 
+Re-check: <the command that shows the bug and the output that proves it (say so if it changes anything), or "Not known yet">
+
 ## Impact Assessment (Severity, Blast Radius)
 
 - Severity: <low | medium | high | critical, with a one-line reason, or "Not known yet">
@@ -34,11 +40,15 @@
 
 ## Codebase Context (from `/sc:analyze`)
 
-<Files, symbols and behaviour the codebase pass found, each with a path:line, or "Not known yet">
+<Files, symbols and behaviour the codebase pass found, each with a path:line and a tag, or "Not known yet">
+
+## Root Cause (from /sc:analyze)
+
+<The mechanism that causes the bug, in one line with a path:line and a tag, or "Not known yet">
 
 ## Related Issues
 
-<Related or possibly duplicate issues as #number links, or "Not known yet">
+<Related or possibly duplicate issues as #number links, each with its state (OPEN, CLOSED or MERGED) and how it overlaps (same file, constrains this work, parent, or context only), or "Not known yet">
 
 ## Frequency
 
@@ -64,16 +74,12 @@
 
 ## Attempted Solutions
 
-<What was already tried and what happened, or "Not known yet">
+<What was already tried and what happened, each with a tag; for an idea ruled out, one checkable reason; or "Not known yet">
 
 ## Proposed Solution
 
 <The suggested fix, or "Not known yet">
 
-## For Development Team (Root Cause Analysis)
-
-- Root Cause Analysis: <the mechanism that causes the bug, with path:line evidence, or "Not known yet">
-
 ## Priority
 
 <Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>
@@ -82,17 +88,23 @@
 
 Repo: <owner/repo>. Base branch: <branch>.
 
-Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
+Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
+
+Commands, in order: /sc:troubleshoot "<symptom>" --scope <path>, then /sc:implement, then /sc:pr-submit --monitor 3.
 
 Steps, in order:
 
 - Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
 - Step 2: <the next step, with the files or components it touches>
 
+Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how to undo it>.
+
 ## Test plan
 
-- Tests to add or change: <test files and test names, or the manual check when no automated test fits>
-- Regression gate: <the full test suite, lint and sync checks that must pass>
-- How a reviewer verifies: <the commands to run and what a pass looks like>
+- Tests to add or change: <first, a test that fails on today's code for the reason in Current Behavior, written before the fix; then any other test files and test names; a manual check only when no automated test fits>
+- Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
+- How a reviewer verifies:
+  - [ ] <the command that proves the work is done, and what a pass looks like>
+  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>
 
 <!-- sc:issue:create template=issue-bug-complex -->


Codegraph context: index_state: fresh; checked_at: 2026-12-01T20:41:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the two files are Markdown templates; the tests that pin their headings (tests/skills/test_issue_protocol.py:48-73) are updated by Task 4, so test_issue_template_headings_in_order is expected to fail for the two bug templates until then (plan Task 4, not a Task 3 criterion). Orchestrator note on a plan inconsistency, for you to judge and not to accept on trust: Task 3's body requires the bug templates' Commands line and first Tests bullet to differ from the feature templates, while T3.AC3 says the plan block is byte-identical across all four; the orchestrator read T3.AC3 as identical across the two bug templates and across all four except those two required bug lines. The blind-fill artifacts are ./artifacts/t3-blind-fill-bug.md and ./artifacts/t3-criteria.log.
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
