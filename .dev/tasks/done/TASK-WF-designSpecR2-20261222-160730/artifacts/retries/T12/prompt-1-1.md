0e242bb9dcec8b6b4ce2102722459d6060d1b7b5
Review one task for spec compliance.

Task brief: ## Task 12: Document the layout contract in the tiers guide

Depends on: Task 11, Task 7

At the end of `src/superclaude/core/ISSUE-TIERS.md`, after the last section `## How to use the template`, add a new section headed `## Shared layout of issue bodies` of at most 12 lines of prose and no table (a table row starting `| Breadth |` or `| Coupling |` would break `tests/cli/test_issue_body_templates.py`). Its content, in this order: every issue body starts with `## Priority`, with the value written as `<Level>: <reason>`, and has one `## Acceptance Criteria`; the Priority field of the issue is the source of an issue's priority, the body line is a copy of it, and nothing reads priority from the body alone; after the criteria only the route's closing headings follow, named in code spans (`## Fix approach` and `## Test plan` for the create templates, `## Who it is for` for the Lite handoff template, `## Pick-up note` for the Lite backlog, Standard and Full templates); route-specific sections may sit between Priority and the closing headings; the create templates are installed at `~/.claude/skills/sc-issue-protocol/templates/issue-<type>-<size>.md`; the last sentence says that issues already filed with `## Done when` or a bold `**Priority.**` line stay valid because the reader accepts both. Guards from `tests/cli/test_issue_body_templates.py`: no forbidden text (including the start of the create templates' end marker, `<!-- sc:issue:`), no `src/superclaude/`, `/home/` or `<!-- issue-template:` text, exactly two `gh issue ... --body-file` code spans remain in the file (add none), and the sentence about areas is not quoted.

Covers: REQ-1301002

Acceptance criteria:
- T12.AC1: `src/superclaude/core/ISSUE-TIERS.md` ends with the section `## Shared layout of issue bodies`, and the contract is documented as a consistent layout for shared issue information while route-specific content stays allowed.
- T12.AC2: The new test's T6 passes: all six names (`Acceptance Criteria`, `Priority`, `Fix approach`, `Test plan`, `Who it is for`, `Pick-up note`) appear as `## <name>` code spans in that section, and `uv run pytest tests/skills/test_issue_template_consistency.py -q` now reports all 28 items passed.
- T12.AC3: `uv run pytest tests/cli/test_issue_body_templates.py -k "tiers or TIERS"` passes for the tiers-file tests (the whole file is brought green by Task 13).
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
Start sha: 0e242bb9dcec8b6b4ce2102722459d6060d1b7b5
Diff against the start snapshot: diff --git a/src/superclaude/core/ISSUE-TIERS.md b/src/superclaude/core/ISSUE-TIERS.md
index 87e29bd7b..b6ed77c81 100644
--- a/src/superclaude/core/ISSUE-TIERS.md
+++ b/src/superclaude/core/ISSUE-TIERS.md
@@ -34,3 +34,13 @@ The cutoffs are provisional: they were fitted on 24 labelled issues and Lite is
 ## How to use the template
 
 Copy the file to a temporary file, fill every section in the copy, and run `gh issue create --title "<title>" --body-file <the copy> --repo <owner/repo>`. Never edit the installed template. For the Full tier the file holds two parts: put Part 1 (the issue body) in the copy you pass to `gh issue create`, put Part 2 (the decision-cards comment) in a second copy, and post that second copy as the first comment on the new issue with `gh issue comment <number> --body-file <the cards copy> --repo <owner/repo>`. Nothing is posted, pushed or merged without the owner's typed go in chat.
+
+## Shared layout of issue bodies
+
+Every issue body starts with `## Priority`, written as `<Level>: <reason>`, and has one `## Acceptance Criteria` section.
+
+The Priority field of the issue is the source of an issue's priority. The line in the body is a copy of it, and nothing reads priority from the body alone.
+
+After the criteria only the closing headings of the route follow: `## Fix approach` and `## Test plan` for the create templates (installed at `~/.claude/skills/sc-issue-protocol/templates/issue-<type>-<size>.md`), `## Who it is for` for the Lite handoff template, and `## Pick-up note` for the Lite backlog, Standard and Full templates. Sections that belong to one route may sit between Priority and the closing headings.
+
+Issues filed earlier with `## Done when` or a bold `**Priority.**` line stay valid, because the reader that extracts the criteria accepts both.


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): dependents of src/superclaude/core/ISSUE-TIERS.md outside the touched set: tests/cli/test_issue_body_templates.py (the tiers-file tests with their quoted guards: no forbidden text, no src/superclaude/ or /home/ text, exactly two issue-create or issue-comment code spans with a body-file option, no table row starting | Breadth | or | Coupling |), the installer list in install_core (the file name is unchanged), and the new test tests/skills/test_issue_template_consistency.py::test_tiers_doc_names_the_contract_strings. Orchestrator run: tests/skills/test_issue_template_consistency.py all 28 passed; tests/cli/test_issue_body_templates.py -k 'tiers or TIERS' passes. Whole file tests/cli/test_issue_body_templates.py (Task 13 brings it green):
FAILED tests/cli/test_issue_body_templates.py::test_body_file_has_exactly_its_four_headings[ISSUE-BACKLOG.md]
FAILED tests/cli/test_issue_body_templates.py::test_body_file_has_exactly_its_four_headings[ISSUE-HANDOFF.md]
FAILED tests/cli/test_issue_body_templates.py::test_lite_stub_carries_priority_levels_and_the_bridge_phrase[ISSUE-BACKLOG.md]
FAILED tests/cli/test_issue_body_templates.py::test_lite_stub_carries_priority_levels_and_the_bridge_phrase[ISSUE-HANDOFF.md]
FAILED tests/cli/test_issue_body_templates.py::test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file[ISSUE-FULL.md]
FAILED tests/cli/test_issue_body_templates.py::test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file[ISSUE-STANDARD.md]
FAILED tests/cli/test_issue_body_templates.py::test_standard_file_has_a_proposal_steps_item_and_a_failing_test_check
FAILED tests/cli/test_issue_body_templates.py::test_full_file_guide_and_judge_changes
=================== 8 failed, 20 passed, 1 warning in 0.63s ====================
Note: the -k 'tiers or TIERS' run selects 8 tests of tests/cli/test_issue_body_templates.py, 6 pass; the 2 that fail are test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file[ISSUE-FULL.md] and [ISSUE-STANDARD.md], which match the keyword only through their parameter ids and assert the old phrase 'Done when are never N/A' in the core templates (Task 13 updates them). Every test that reads ISSUE-TIERS.md passes.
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
