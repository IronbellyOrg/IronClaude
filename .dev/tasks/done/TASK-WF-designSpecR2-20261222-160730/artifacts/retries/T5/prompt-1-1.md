2b8b90edf1c6020bd37943bd468c6565b42428e4
Review one task for spec compliance.

Task brief: ## Task 5: Move the Priority section to the top of the two feature create templates

Depends on: Task 3

Edit `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md` and `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md`, two edits each, each located by quoted text. First, delete the Priority block that sits before `## Fix approach`: the heading line `## Priority`, the blank line, the paragraph that starts `<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>`, and the blank line after it (in `issue-feature-simple.md` this is the block after the `## Related Issues/PRs` section; in `issue-feature-complex.md` it is the block after `## Effort Estimate (hours) and Complexity`). Second, insert the same four lines, byte-identical in both files and identical to the block that was deleted, after the guide comment on line 1 and its blank line, directly before `## Feature Summary`. Change nothing else, including the related-link placeholder under `## Related Issues/PRs`, the guide comment itself, `## Fix approach`, `## Test plan` and the closing marker `<!-- sc:issue:create template=issue-feature-simple -->` (or `-complex`).

Covers: REQ-1301001, REQ-1301002

Acceptance criteria:
- T5.AC1: The level-2 headings of `issue-feature-simple.md` start with `Priority` followed by `Feature Summary` and end with `Fix approach`, `Test plan`; the same holds for `issue-feature-complex.md` with its own section list in between, so both create templates use a consistent layout with Priority first and completion criteria named `Acceptance Criteria`.
- T5.AC2: The new test's T-real cases for both files pass (`uv run pytest tests/skills/test_issue_template_consistency.py -q -k "issue-feature"`).
- T5.AC3: The deleted and the inserted Priority block are the same text in both files (`git diff origin/integration` for each file shows the same four lines removed and the same four lines added), and the closing marker is still the last non-empty line.
- T5.AC4: The ordered-heading tests of `tests/skills/test_issue_protocol.py` for the four create templates fail until Task 7 and that is expected; no other test changes outcome.
Global constraints: ## Constraints

- Preconditions: the owner has answered decisions 1 to 3 (section 10 of `./source.md`): Priority stays at the top and nothing comes before it; decision 3 is yes, so the four extra files are in scope. The coordinator's approval of this plan is the yes to the readings R-1 to R-6 of that section: R-1, Priority is the first heading, above the TL;DR line; R-2, the four create templates move too; R-3, labels are checked and not written; R-4, the files outside the issue's own list for the field work are accepted; R-5, the size gate with a two-part split; R-6, the `## In plain words` section sits right after `## Priority`. If the approval carries a different answer, stop and revise this plan instead of continuing.
- Source of truth is `src/superclaude/`. Never stage anything under `.claude/`. This change edits skill files, so `make sync-dev` copies real files this time; run it as a gate, never edit `.claude/` by hand. `.dev/tasks` is staged by the submit step, not by a task.
- Layout contract (section 3 of `./source.md`): each of the eight bodies (the file `ISSUE-FULL.md` is cut at the line `<!-- issue-template: full -->`) has exactly one whole-line heading `## Acceptance Criteria` and exactly one whole-line heading `## Priority`; `## Priority` is the first level-2 heading of the body, so only the leading guide comment may precede it (no wrapper heading, no TL;DR line, no route section); `## Acceptance Criteria` comes after it and before the closing headings; the first non-empty line after `## Priority` contains `Exactly one of Urgent, High, Medium or Low`; no line starts with `**Priority.**`; the last non-wrapper level-2 headings equal the template's closing set, in order (create templates `Fix approach`, `Test plan`; `ISSUE-HANDOFF.md` `Who it is for`; `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md` `Pick-up note`; wrapper headings containing `[HUMAN]`, `[/HUMAN]`, `[AGENT]` or `[/AGENT]` are ignored); route sections are free between Priority and the closing set; the two bug create templates may also carry `Expected Behavior` as a criteria source. Counts and positions use whole lines, never substring search, because line 1 of each create template is a comment that quotes `## Priority, ## Fix approach and ## Test plan`.
- Scope is the files named in section 1 of `./source.md` and nothing else: the eight templates; `tests/skills/test_issue_template_consistency.py` (new); `tests/skills/test_issue_criteria.py` (new `SHAPES` rows only); `tests/skills/test_issue_protocol.py`; `tests/skills/test_issue_prepare.py`; `tests/commands/test_issue_command.py`; `tests/skills/test_worker_contract.py` (the classification keys of its write-verb audit only, no assertion deleted or loosened; F3); `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`; `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `refs/labels.md` and `refs/prepare.md`; `src/superclaude/skills/sc-issue-protocol/SKILL.md`; `src/superclaude/commands/issue.md`; and the four extra files `tests/cli/test_issue_body_templates.py`, `src/superclaude/core/ISSUE-TIERS.md`, `src/superclaude/cli/sweep/ask_format.py` (one comment line) and `docs/testing/release/G01-routing-help.md`; plus files under this package's `./artifacts/`. Everything from `issue_prepare.py` to `commands/issue.md` and the four extra files lies outside the issue's own allowed-file list by the owner's direction (decisions 2a and 3). `tests/skills/test_worker_contract.py` lies outside it too, and the coordinator's approval of this plan is the yes for it (F3).
- Byte-identical to `origin/integration`: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, `src/superclaude/core/CLAUDE.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, the three worker agent files `src/superclaude/agents/issue-worker-t1.md`, `issue-worker-t2.md` and `issue-worker-t3.md`, `tests/skills/test_issue_worker_agents.py`, and the sentence of `refs/create.md` that starts `At every depth (quick, standard and deep) the worker fills` (pinned by `PLAN_SECTIONS_SENTENCE` in `tests/skills/test_issue_protocol.py` with the comment "it must not change"). No front matter, metadata block or new template field is added (issue 971 owns that). The release-testing templates `sc-release-testing-protocol/templates/parent-body.md` and `test-body.md` are not touched.
- Every template and text edit is located by its quoted whole-line text; line numbers in this plan are hints. If the quoted text is not found exactly once, stop and re-read the file. No existing assertion is deleted or loosened; the only changes to existing tests are the insertion-only edit of expected output lists that Task 17 names (F1) and the pin changes that Tasks 7, 13 and 19 name. All Python commands use `uv run`.
- Red first: the new test is run red before any template edit (Task 3) and is green only after Tasks 5 to 12; between those tasks the template tests that read the moved text fail, and the task bodies say which. Push nothing and open no pull request before every task is done.
- Priority write path rules: the helper `issue_prepare.py` stays standard library only; it never creates a label, a Project field, an issue field or an option; it never writes `Approved`; with `--priority` it writes only the Priority issue field and the Project Priority field; labels are checked and never written or removed; a missing Project, item, field or option is a `not set` line and never stops the run; the helper's budget of 30 GitHub calls and its read-only-by-default safety scan (`check_argv` and `check_mutations` in `tests/skills/test_issue_prepare.py`) stay in force.
- Evidence rule (issue 1591): keep only the summary line and the `FAILED` or `ERROR` lines of a test run as evidence under `./artifacts/`, never a whole verbose log. Run one full test run alone, in the background, and wait on that process or bound the wait; a wait on a marker line must also stop when the test process is gone. If a gate is red, first fix the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts git records as 755). A failure that remains must be shown to fail the same way on a clean copy of `origin/integration` and be named in the notes.
- Size gate: the issue limits the whole diff to 300 changed lines and this scope is expected to exceed it. After Task 3, estimate the remaining diff; if it is likely to exceed 300 lines, stop and report to the coordinator, offering the two-part split (Part A, Tasks 1 to 15, layout and the four extra files; Part B, Tasks 16 to 21, the Priority write path) without assuming it.
Start sha: 2b8b90edf1c6020bd37943bd468c6565b42428e4
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
index 9b8ec4bea..b34216791 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
@@ -1,5 +1,9 @@
 <!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->
 
+## Priority
+
+<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>
+
 ## Feature Summary
 
 <One to three plain sentences: what the feature adds, who needs it, and what the reader is asked to do. Write "Not known yet" when nothing is known.>
@@ -32,10 +36,6 @@ As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when
 
 <Only the Overlap, Blocked by and Blocks rulings of related-issues.md, as #number links, each with its state (OPEN or CLOSED) and the work it shares or the order it sets; a Related ruling or a context-only link is never listed. Write "None" when there is no such ruling>
 
-## Priority
-
-<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>
-
 ## Fix approach
 
 Status: proposed at filing; not an approved plan.
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
index e233972a4..a6b48348f 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
@@ -1,5 +1,9 @@
 <!-- /sc:issue feature template (complex). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->
 
+## Priority
+
+<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>
+
 ## Feature Summary
 
 <One to three plain sentences: what the feature adds, who needs it, and what the reader is asked to do. Write "Not known yet" when nothing is known.>
@@ -66,10 +70,6 @@ As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when
 - Effort Estimate (hours): <a number of hours, or "Not known yet">
 - Complexity: <simple | medium | complex, with a one-line reason, or "Not known yet">
 
-## Priority
-
-<Exactly one of Urgent, High, Medium or Low, then a colon and a one-line reason that names the trigger of the rule it follows in the Priority rule set of the skill (refs/create.md). Never blank.>
-
 ## Fix approach
 
 Status: proposed at filing; not an approved plan.


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): dependents of the two feature create templates outside the touched set are the tests of tests/skills/test_issue_protocol.py that read the create templates by heading order (test_issue_template_headings_in_order, test_issue_template_has_required_plan_sections, test_plan_section_check_fails_when_a_body_says_not_known_yet, test_plan_block_is_identical_in_each_pair_and_across_all_four). The plan states that these fail until Task 7 and that this is expected (Task 5 acceptance criteria, last bullet). Orchestrator run of tests/skills/test_issue_protocol.py, tests/skills/test_issue_worker_agents.py and tests/commands/test_issue_command.py after the edit: 7 failed, 580 passed; the 7 failures are exactly the feature-template cases of those four tests. The new test: `-k issue-feature` gives 4 passed.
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
