268ba0ced520a1adc8a8e3e4b8e1ad6cca46cb1f
Review one task for spec compliance.

Task brief: ## Task 10: Put Priority first and rename the criteria heading in the standard template

Depends on: Task 3

Edit `src/superclaude/core/ISSUE-STANDARD.md`, each edit located by its quoted text. First, in the line 1 comment change `Priority, the plan and Done when are never N/A` to `Priority, the plan and Acceptance Criteria are never N/A`. Second, inside the `## [HUMAN]` block delete the bold Priority paragraph (the `**Priority.** <REQUIRED. ...>` line, its four level bullets and the blank line after them), keeping the `**TL;DR.**` line and the sentence that starts `**Decisions: <n> open.**` with its table; that sentence contains the words `Only Owner answer` and moves up to follow the TL;DR. Third, rename `## Done when` to `## Acceptance Criteria`. Fourth, insert after the line 1 comment and its blank line, directly before `## [HUMAN]`, the heading `## Priority`, a blank line (Standard keeps its blank line after each heading), the placeholder line `<REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>`, the four level bullets unchanged, and a blank line. Keep the `[HUMAN]` and `[AGENT]` wrapper headings, the facts table, `## Pick-up note` and the marker `<!-- issue-template: standard -->`.

Covers: REQ-1301001, REQ-1301002

Acceptance criteria:
- T10.AC1: The new test's T-real case for `ISSUE-STANDARD.md` passes: `## Priority` is the first level-2 heading (before `## [HUMAN]`), one `## Acceptance Criteria` follows, and `Pick-up note` is the last non-wrapper level-2 heading.
- T10.AC2: The sentence containing `Only Owner answer` is still present exactly once, so that `tests/cli/test_ask_format.py` (which finds it by content) still passes: `uv run pytest tests/cli/test_ask_format.py` exits 0.
- T10.AC3: The four checkbox items of the criteria section, the facts table, the `[HUMAN]` and `[AGENT]` wrappers and the marker line are unchanged.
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
Start sha: 268ba0ced520a1adc8a8e3e4b8e1ad6cca46cb1f
Diff against the start snapshot: diff --git a/src/superclaude/core/ISSUE-STANDARD.md b/src/superclaude/core/ISSUE-STANDARD.md
index 57e72c038..838c036a6 100644
--- a/src/superclaude/core/ISSUE-STANDARD.md
+++ b/src/superclaude/core/ISSUE-STANDARD.md
@@ -1,15 +1,17 @@
-<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess and never delete a part. Priority, the plan and Done when are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). Never write the literal markers sc:issue:claim or sc:issue:accuracy-check in a comment. -->
+<!-- Standard issue template (a handoff or backlog task with a few decisions). Copy to a temporary file and fill every placeholder in place. Keep every heading, tag, table column and the final marker. Each placeholder says REQUIRED or OPTIONAL. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess and never delete a part. Priority, the plan and Acceptance Criteria are never N/A. Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes. Nothing is posted, pushed or merged without the owner's typed go in chat. Choose the tier by complexity and scope, not by the number of decisions (the factors and the tier table are in ~/.claude/ISSUE-TIERS.md). Never write the literal markers sc:issue:claim or sc:issue:accuracy-check in a comment. -->
 
-## [HUMAN]
-
-**TL;DR.** <REQUIRED. Three sentences in plain English: what is wrong or needed and who needs it, **what the reader is asked to do** (bold it), and what is built so far or what is not changing.>
+## Priority
 
-**Priority.** <REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>
+<REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>
 - Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
 - High: a documented command or gate fails, or other work is blocked.
 - Medium: degraded behaviour with a workaround, or a planned feature.
 - Low: cosmetic, wording or docs only.
 
+## [HUMAN]
+
+**TL;DR.** <REQUIRED. Three sentences in plain English: what is wrong or needed and who needs it, **what the reader is asked to do** (bold it), and what is built so far or what is not changing.>
+
 **Decisions: <n> open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do. Write "N/A: no open decision" instead of the table when there is none.
 
 | ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
@@ -48,7 +50,7 @@
 - <path or link>: <OPTIONAL, repeat. What it is for here, and what must not be edited.>
 - Related issues and pull requests: <#number with its state and how it overlaps, or "N/A: none">.
 
-## Done when
+## Acceptance Criteria
 
 - [ ] <REQUIRED. A checkable condition with the command that proves it: `<command>`.>
 - [ ] <REQUIRED. Name a test that fails without the change and passes with it: `<command>`, or "N/A: no automated test fits, and the manual check is: <what to run and what a pass looks like>".>


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): dependents of src/superclaude/core/ISSUE-STANDARD.md outside the touched set: tests/cli/test_ask_format.py (finds the sentence containing 'Only Owner answer' by content; run alone: passes), src/superclaude/cli/sweep/ask_format.py (a comment names the old line 13; Task 14), tests/cli/test_issue_body_templates.py (pins the Standard headings and comment phrases; brought green by Task 13), docs/testing/release/G01-routing-help.md (Lite headings only, Task 15). The sentence containing 'Only Owner answer' occurs once in the file. Orchestrator run of tests/cli/test_issue_body_templates.py and tests/cli/test_ask_format.py:
FAILED tests/cli/test_issue_body_templates.py::test_body_file_has_exactly_its_four_headings[ISSUE-BACKLOG.md]
FAILED tests/cli/test_issue_body_templates.py::test_body_file_has_exactly_its_four_headings[ISSUE-HANDOFF.md]
FAILED tests/cli/test_issue_body_templates.py::test_lite_stub_carries_priority_levels_and_the_bridge_phrase[ISSUE-BACKLOG.md]
FAILED tests/cli/test_issue_body_templates.py::test_lite_stub_carries_priority_levels_and_the_bridge_phrase[ISSUE-HANDOFF.md]
FAILED tests/cli/test_issue_body_templates.py::test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file[ISSUE-STANDARD.md]
FAILED tests/cli/test_issue_body_templates.py::test_standard_file_has_a_proposal_steps_item_and_a_failing_test_check
=================== 6 failed, 76 passed, 1 warning in 1.36s ====================
The new test: -k ISSUE-STANDARD gives 2 passed.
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
