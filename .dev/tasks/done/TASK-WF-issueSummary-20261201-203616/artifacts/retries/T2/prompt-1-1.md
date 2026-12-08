b47ea62423bb6d35e9a2c7d6efe9473b53c8852c
Review one task for spec compliance.

Task brief: ## Task 2: Rewrite the two feature templates from comments 8 and 9

Replace the body of `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` with the code block of comment 8 (3,330 characters) and of `issue-feature-complex.md` with the code block of comment 9 (4,510 characters), copied exactly. Keep every heading, marker and "Not known yet" intake rule those texts carry, and keep the plan block (Priority, Fix approach, Test plan) as the last three headings, in that order. The plan block text must be the same in the two feature templates and in the two bug templates of Task 3 (Task 4 pins that with a test).

Acceptance criteria:
- T2.AC1: The two files match the code blocks of comments 8 and 9 character for character (compare with `diff` against a copy of the comment text saved under `./artifacts/t2-comment8.md` and `./artifacts/t2-comment9.md`).
- T2.AC2: Each file still ends with its pinned last-line marker and the last three headings are Priority, Fix approach, Test plan, as `tests/skills/test_issue_protocol.py:746-845` expects.
- T2.AC3: A fresh subagent given only the quick-depth rules of `refs/create.md` and the feature-simple template fills it for a sample feature into `./artifacts/t2-blind-fill-feature.md` without running `gh`, keeps every heading, and fills the plan block with no "Not known yet" in Priority, Fix approach or Test plan. If it cannot, fall back to the judge's cut of the summary (keep only the plan block's three changes) and say so in the ledger.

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
Start sha: b47ea62423bb6d35e9a2c7d6efe9473b53c8852c
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
index d684c402b..c96422681 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
@@ -1,8 +1,8 @@
-<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->
+<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->
 
 ## Feature Summary
 
-<One or two sentences: what the feature adds. Write "Not known yet" when nothing is known.>
+<One to three plain sentences: what the feature adds, who needs it, and what the reader is asked to do. Write "Not known yet" when nothing is known.>
 
 ## Problem Statement
 
@@ -18,19 +18,19 @@ As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when
 
 ## Acceptance Criteria
 
-- [ ] <An observable condition that proves the feature works, or "Not known yet">
+- [ ] <An observable condition that proves the feature works, then the command that shows it in backticks when one exists, or "Not known yet">
 
 ## Out of Scope
 
-<What this feature deliberately does not cover, or "Not known yet">
+<What this feature deliberately does not cover, one line each, plus any file, command or session an agent must not touch, or "Not known yet">
 
 ## Components Affected (from `/sc:analyze`)
 
-<Files, commands, skills or modules the codebase pass found, each with a path, or "Not known yet">
+<Files, commands, skills or modules the codebase pass found, each with a path and a tag, or "Not known yet">
 
 ## Related Issues/PRs
 
-<Related or possibly duplicate issues and pull requests as #number links, or "Not known yet">
+<Related or possibly duplicate issues and pull requests as #number links, each with its state (OPEN, CLOSED or MERGED) and how it overlaps (same file, constrains this work, parent, or context only), or "Not known yet">
 
 ## Priority
 
@@ -40,6 +40,8 @@ As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when
 
 Repo: <owner/repo>. Base branch: <branch>.
 
+Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
+
 Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
 
 Steps, in order:
@@ -47,10 +49,15 @@ Steps, in order:
 - Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
 - Step 2: <the next step, with the files or components it touches>
 
+Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how to undo it>.
+
 ## Test plan
 
-- Tests to add or change: <test files and test names, or the manual check when no automated test fits>
-- Regression gate: <the full test suite, lint and sync checks that must pass>
-- How a reviewer verifies: <the commands to run and what a pass looks like>
+- Tests to add or change: <test files and test names, including one that fails without the change, or the manual check when no automated test fits>
+- Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
+- How a reviewer verifies:
+  - [ ] <the command that proves the work is done, and what a pass looks like>
+  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>
 
 <!-- sc:issue:create template=issue-feature-simple -->
+

diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
index b0e2a9808..4a5da9968 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
@@ -1,8 +1,8 @@
-<!-- /sc:issue feature template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->
+<!-- /sc:issue feature template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->
 
 ## Feature Summary
 
-<One or two sentences: what the feature adds. Write "Not known yet" when nothing is known.>
+<One to three plain sentences: what the feature adds, who needs it, and what the reader is asked to do. Write "Not known yet" when nothing is known.>
 
 ## Problem Statement
 
@@ -18,23 +18,23 @@ As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when
 
 ## Acceptance Criteria
 
-- [ ] <An observable condition that proves the feature works, or "Not known yet">
+- [ ] <An observable condition that proves the feature works, then the command that shows it in backticks when one exists, or "Not known yet">
 
 ## Out of Scope
 
-<What this feature deliberately does not cover, or "Not known yet">
+<What this feature deliberately does not cover, one line each, plus any file, command or session an agent must not touch, or "Not known yet">
 
 ## Components Affected (from `/sc:analyze`)
 
-<Files, commands, skills or modules the codebase pass found, each with a path, or "Not known yet">
+<Files, commands, skills or modules the codebase pass found, each with a path and a tag, or "Not known yet">
 
 ## Related Issues/PRs
 
-<Related or possibly duplicate issues and pull requests as #number links, or "Not known yet">
+<Related or possibly duplicate issues and pull requests as #number links, each with its state (OPEN, CLOSED or MERGED) and how it overlaps (same file, constrains this work, parent, or context only), or "Not known yet">
 
 ## Success Metrics
 
-<How success is measured after release, or "Not known yet">
+<How success is measured after release, each with the command or query that reads it, or "Not known yet">
 
 ## Architecture Impact
 
@@ -42,20 +42,20 @@ As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when
 
 ## Dependencies
 
-<Other work, tools or decisions this feature needs first, or "Not known yet">
+<Other work, tools or decisions this feature needs first, each with its state and the date you read it, or "Not known yet">
 
 ## Documentation Needs
 
-<User and developer documents to add or update, or "Not known yet">
+<User and developer documents to add or update, each with its path, or "Not known yet">
 
 ## Alternatives Considered
 
-<Other approaches and why they were not chosen, or "Not known yet">
+<Other approaches, each with one reason for and one against; say which you recommend and that the pick is a suggestion, not a decision, or "Not known yet">
 
 ## Impact Analysis (Blast Radius, Integration Impact)
 
 - Blast Radius: <who or what the change can affect, or "Not known yet">
-- Integration Impact: <commands, skills, agents or pipelines that must change with it, or "Not known yet">
+- Integration Impact: <commands, skills, agents, pipelines or tests that must change with it, or "Not known yet">
 
 ## Risks & Mitigation
 
@@ -74,6 +74,8 @@ As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when
 
 Repo: <owner/repo>. Base branch: <branch>.
 
+Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
+
 Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
 
 Steps, in order:
@@ -81,10 +83,15 @@ Steps, in order:
 - Step 1: <what to do, and the files or components it touches (from /sc:analyze)>
 - Step 2: <the next step, with the files or components it touches>
 
+Drawback: <one sentence: what the change costs or leaves open>. Rollback: <how to undo it>.
+
 ## Test plan
 
-- Tests to add or change: <test files and test names, or the manual check when no automated test fits>
-- Regression gate: <the full test suite, lint and sync checks that must pass>
-- How a reviewer verifies: <the commands to run and what a pass looks like>
+- Tests to add or change: <test files and test names, including one that fails without the change, or the manual check when no automated test fits>
+- Regression gate: <the full test suite, lint and sync checks that must pass, each as a command>
+- How a reviewer verifies:
+  - [ ] <the command that proves the work is done, and what a pass looks like>
+  - [ ] <tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files>
 
 <!-- sc:issue:create template=issue-feature-complex -->
+


Codegraph context: index_state: fresh; checked_at: 2026-12-01T20:41:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the two files are Markdown templates; their dependents are the tests that pin headings (tests/skills/test_issue_protocol.py) and docs/designs/sc-issue-command.md, which later tasks update. The blind-fill artifact of T2.AC3 is ./artifacts/t2-blind-fill-feature.md.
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
