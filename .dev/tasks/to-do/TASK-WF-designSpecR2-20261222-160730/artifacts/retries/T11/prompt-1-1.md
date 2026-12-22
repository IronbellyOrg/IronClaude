32e0cd355a7a912cfd3e9ade950e5cd0ff38efc4
Review one task for spec compliance.

Task brief: ## Task 11: Put Priority first and rename the criteria heading in the full template

Depends on: Task 3

Edit `src/superclaude/core/ISSUE-FULL.md` (Part 1 is the text up to the line `<!-- issue-template: full -->`; Part 2, the decision cards from the heading that starts `## 🗳️ Decision cards`, is not changed), each edit located by its quoted text. First, in the guide comment at the top change `Priority, the plan and Done when are never N/A` to `Priority, the plan and Acceptance Criteria are never N/A`. Second, in the next rule of that comment change both mentions of `"Done when"` to `"Acceptance Criteria"` and keep the sentence about the first 20,000 characters of the body unchanged otherwise. Third, in the `**Read order.**` line change `this quick reference, the "Done when" part that applies,` to `the Priority section at the top of this body, this quick reference, the "Acceptance Criteria" part that applies,`, so the required reading order names Priority first. Fourth, in `### Quick reference (REQUIRED)` delete the `**Priority.** {{REQUIRED. ...}}` line, its four level bullets and the blank line after them; the `**Metadata.**` line and the goals table stay. Fifth, rename `## Done when` to `## Acceptance Criteria`. Sixth, insert after the comment line `<!-- PART 1 of 2: the issue body. It runs from the next line to the marker line that ends it. -->` and its blank line, directly before the `<!-- [HUMAN] START. ...` comment, the heading `## Priority`, a blank line, the placeholder line in its brace form (`{{REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:}}`), the four level bullets unchanged and a blank line. Keep both markers (`<!-- issue-template: full -->` and `<!-- issue-template: decision-cards -->`) and the Metadata line.

Covers: REQ-1301001, REQ-1301002

Acceptance criteria:
- T11.AC1: The new test's T-real case for `ISSUE-FULL.md` passes (the check cuts at the body marker, so the Part 2 cards are not scanned): `## Priority` is the first level-2 heading outside comments, and `Pick-up note` is the last non-wrapper level-2 heading (`###` headings and bold labels are not counted).
- T11.AC2: The line `**Metadata.**` is unchanged, the first 20,000 characters rule still appears in the guide comment, and the heading line `## Acceptance Criteria` sits before character 20,000 of the file (`text.index("\n## Acceptance Criteria\n") < 20000`).
- T11.AC3: The `### Quick reference` section no longer holds a Priority line, the Part 2 decision cards and both markers are byte-identical to before, and no line starts with `**Priority.**`.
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
Start sha: 32e0cd355a7a912cfd3e9ade950e5cd0ff38efc4
Diff against the start snapshot: diff --git a/src/superclaude/core/ISSUE-FULL.md b/src/superclaude/core/ISSUE-FULL.md
index d5d7f3a20..95d21ac69 100644
--- a/src/superclaude/core/ISSUE-FULL.md
+++ b/src/superclaude/core/ISSUE-FULL.md
@@ -3,17 +3,25 @@
 Use this template for an issue whose highest-scoring decision reaches the Full tier (see ~/.claude/ISSUE-TIERS.md). It has two parts. Part 1 is the issue body. Part 2 is the decision-cards comment, which you post as the FIRST comment on the issue. Copy this file to a temporary file, fill every {{placeholder}} in the copy, keep every heading, tag, table column and marker, and never edit the installed file.
 
 Rules:
-- Each placeholder says REQUIRED or OPTIONAL. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess and never delete a part. Priority, the plan and Done when are never N/A.
+- Each placeholder says REQUIRED or OPTIONAL. Write "N/A: not known: <what was searched>" for a part you could not find out, and "N/A: <reason>" for a part with nothing to say; never guess and never delete a part. Priority, the plan and Acceptance Criteria are never N/A.
 - Tag every claim VERIFIED, INFERRED or UNVERIFIED. Plain English, no em dashes.
 - Nothing is posted, pushed or merged without the owner's typed go in chat.
 - Name repositories only as <owner/repo> placeholders, and name paths relative to the repository root.
-- Keep "Done when" inside the first 20,000 characters of the body when the case is large: the closeout step reads only that much of an issue body. Put long evidence (the timeline, long file tables) after "Done when", or shorten it.
+- Keep "Acceptance Criteria" inside the first 20,000 characters of the body when the case is large: the closeout step reads only that much of an issue body. Put long evidence (the timeline, long file tables) after "Acceptance Criteria", or shorten it.
 - Part 1 ends with a hidden marker line whose text is issue-template: full, and Part 2 ends with a hidden marker line whose text is issue-template: decision-cards. Keep each as the last non-empty line of its text.
 - Delete this guide and the PART 2 note below before you post either part.
 -->
 
 <!-- PART 1 of 2: the issue body. It runs from the next line to the marker line that ends it. -->
 
+## Priority
+
+{{REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:}}
+- Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
+- High: a documented command or gate fails, or other work is blocked.
+- Medium: degraded behaviour with a workaround, or a planned feature.
+- Low: cosmetic, wording or docs only.
+
 <!-- [HUMAN] START. Summary for a person coming in cold. If it disagrees with the [AGENT] record below, the [AGENT] record wins, except: about a decision (options, labels, class, state) the card in the first comment wins; about the value of a fact (F1 to F{{last fact number}}) the fact register wins. -->
 
 ---
@@ -93,7 +101,7 @@ Each premise carries one authority label. **Only these may be reported as "decid
 
 ## 🤖 [AGENT]
 
-**Read order.** 🔴 REQUIRED: {{REQUIRED. list the sections an agent must read, in order: this quick reference, the "Done when" part that applies, the Pick-up note (Forbidden), the settled table in the `[HUMAN]` block, and the decision cards D1 to D{{N}} in the first comment, headed "🗳️ Decision cards D1 to D{{N}}"}}. 🟡 OPTIONAL, read only for evidence: {{OPTIONAL. which "What was tried" sections and "Relevant files" parts are evidence only}}. {{OPTIONAL. Which part is a follow-up and where it is collapsed; if none: N/A: no follow-up part}}.
+**Read order.** 🔴 REQUIRED: {{REQUIRED. list the sections an agent must read, in order: the Priority section at the top of this body, this quick reference, the "Acceptance Criteria" part that applies, the Pick-up note (Forbidden), the settled table in the `[HUMAN]` block, and the decision cards D1 to D{{N}} in the first comment, headed "🗳️ Decision cards D1 to D{{N}}"}}. 🟡 OPTIONAL, read only for evidence: {{OPTIONAL. which "What was tried" sections and "Relevant files" parts are evidence only}}. {{OPTIONAL. Which part is a follow-up and where it is collapsed; if none: N/A: no follow-up part}}.
 
 **Tags.** **VERIFIED** (someone read the source line or ran the read-only command named next to it, {{date and time window, UTC}}), **INFERRED** (reasoned from verified facts), **UNVERIFIED** (not checked; never build on it). "Judge-checked" means the judge re-ran it after the drafting agents disagreed. Fact IDs F1 to F{{last fact number}} below are stable: cite them in your answer. Decision IDs D1 to D{{N}} are the {{N}} open decisions in the Pick-up note.
 
@@ -101,12 +109,6 @@ Each premise carries one authority label. **Only these may be reported as "decid
 
 **Metadata.** Component: {{component or command affected}}. Projects affected: {{list, or N/A: one project}}. Base branch: {{branch, or open (D<n>) when a card decides it}}. Effort in hours: {{OPTIONAL. hours of active work, or N/A: not known: <what was searched>}}. Written {{date}} by {{authors}}.
 
-**Priority.** {{REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:}}
-- Urgent: data loss, a security exposure, or a broken release or gate with no workaround.
-- High: a documented command or gate fails, or other work is blocked.
-- Medium: degraded behaviour with a workaround, or a planned feature.
-- Low: cosmetic, wording or docs only.
-
 | | Goals | Non-goals (do not do here) |
 |---|---|---|
 | {{repeat for each row, 1 upward}} | G{{n}}: {{goal, one line}} | N{{n}}: {{non-goal, one line}} |
@@ -219,7 +221,7 @@ Issue links are `https://github.com/{{owner/repo}}/issues/<n>`; {{other-repo iss
 
 {{OPTIONAL. repeat for each implication: a number, a bold short title with a tag (INFERRED or VERIFIED), then one to four sentences. If none: N/A: none found}}
 
-## Done when
+## Acceptance Criteria
 
 **Step 0 (a decision, no code).** The owner records in chat which applies (card D{{n}}): {{REQUIRED. the choices, each with its letter, for example (A) ..., (A+B) ..., (drop) ...}}. The picking agent's first deliverable is a short recommendation with the evidence from "What was tried" and {{what the recommendation must contain}}, not a diff. An agent that edits files before the owner answers has overstepped.
 


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): dependents of src/superclaude/core/ISSUE-FULL.md outside the touched set: tests/cli/test_issue_body_templates.py (pins the Full guide text, the heading tuple and the 20,000-character check; brought green by Task 13) and tests/cli/test_ask_format.py. The diff touches only Part 1 (lines before the marker line issue-template: full) and the guide comment; the context lines in the diff that name decision-cards are unchanged. Orchestrator run of tests/cli/test_issue_body_templates.py and tests/cli/test_ask_format.py:
FAILED tests/cli/test_issue_body_templates.py::test_body_file_has_exactly_its_four_headings[ISSUE-BACKLOG.md]
FAILED tests/cli/test_issue_body_templates.py::test_body_file_has_exactly_its_four_headings[ISSUE-HANDOFF.md]
FAILED tests/cli/test_issue_body_templates.py::test_lite_stub_carries_priority_levels_and_the_bridge_phrase[ISSUE-BACKLOG.md]
FAILED tests/cli/test_issue_body_templates.py::test_lite_stub_carries_priority_levels_and_the_bridge_phrase[ISSUE-HANDOFF.md]
FAILED tests/cli/test_issue_body_templates.py::test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file[ISSUE-FULL.md]
FAILED tests/cli/test_issue_body_templates.py::test_new_tier_file_names_priority_levels_bridge_phrase_and_tiers_file[ISSUE-STANDARD.md]
FAILED tests/cli/test_issue_body_templates.py::test_standard_file_has_a_proposal_steps_item_and_a_failing_test_check
FAILED tests/cli/test_issue_body_templates.py::test_full_file_guide_and_judge_changes
=================== 8 failed, 74 passed, 1 warning in 0.95s ====================
The new test: -k ISSUE-FULL gives 2 passed. Position of the heading line: '\n## Acceptance Criteria\n' is at character 15698 of the file (below 20000).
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
