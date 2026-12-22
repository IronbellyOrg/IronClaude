a686ece6d0099bc6597f6a7c93ced6d1ed97ffca
Review one task for spec compliance.

Task brief: ## Task 4: Add regression rows for old and new layouts to the reader's test

Depends on: Task 3

Add rows to the `SHAPES` mapping of `tests/skills/test_issue_criteria.py` (format `name: (body, expected items)`, run by the existing `test_shape_gives_expected_items_and_ids`); change or remove no existing entry and add no template path. Three layout rows. Key `core_layout_priority_first`: body with a `## Priority` section first (`High: blocked` with level bullets `Urgent: data loss` and `High: a gate fails`), a TL;DR line, a `## What was tried` section, a `## Acceptance Criteria` section holding one item `it works`, and a `## Who it is for` section; expected items `["it works"]`. Key `core_layout_old_bold_priority_and_done_when`: the old shape with a bold `**Priority.** High: blocked` line and a `- Urgent: data loss` bullet at the top and then `## Done when` with the item `it works`; expected `["it works"]`. Key `create_bug_layout_priority_first_expected_and_acceptance`: `## Priority` first with `High: a gate fails`, then `## Bug Summary`, `## Expected Behavior` with the sentence `It exits 0.`, `## Acceptance Criteria` with the item `exit 0`, `## Steps to Reproduce`, then `## Fix approach` and `## Test plan`; expected `["It exits 0.", "exit 0"]`. Five edge rows: `priority_bullets_before_empty_criteria` (a filled `## Priority` with level bullets first, then an empty `## Acceptance Criteria` directly followed by `## Out of Scope`; zero items); `full_style_nested_criteria` (a `## Priority` with level bullets first, a `###` part with items, a `<details>` block with hidden bullets, a second `###` part and `### Out of scope`; exactly the items of the visible `###` parts); `both_old_names_acceptance_first` (`## Acceptance Criteria` with item `Same work`, then `## Done when` with items `same   WORK` and `Other work`; expected `Same work` and `Other work`, one duplicate dropped); `both_old_names_done_when_first` (the same two sections reversed; expected the first-seen `Done when` spelling of the shared item, then `Other work`, one duplicate dropped); `priority_hidden_between_items` (`## Priority` only inside an HTML comment or a fenced block between two visible criteria items; both items kept). Compare extracted items and ids only, never output bytes, because the reader hashes the raw body. Write the expected item texts from the reader's rules (`issue_criteria.py` functions `_visible_lines`, `_sections` and `extract_items`) before the first run and correct them only by re-reading the reader, never by copying the run's output.

Covers: REQ-1301004

Acceptance criteria:
- T4.AC1: `uv run pytest tests/skills/test_issue_criteria.py` passes, including the three layout ids and the five edge ids, and criteria extraction still handles existing `Acceptance Criteria` and `Done when` issue bodies, with regression tests for both.
- T4.AC2: `git diff origin/integration -- tests/skills/test_issue_criteria.py` shows only added lines inside `SHAPES` (no existing entry changed or removed) and no path of any template file.
- T4.AC3: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` is byte-identical to `origin/integration` (`git diff origin/integration -- src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` is empty), and `_SECTION_EQUALS` still holds `"done when"`.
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
Start sha: a686ece6d0099bc6597f6a7c93ced6d1ed97ffca
Diff against the start snapshot: diff --git a/tests/skills/test_issue_criteria.py b/tests/skills/test_issue_criteria.py
index a5767ed81..a0aeb8ba5 100644
--- a/tests/skills/test_issue_criteria.py
+++ b/tests/skills/test_issue_criteria.py
@@ -170,6 +170,50 @@ SHAPES = {
     ),
     "free_form": ("I think it should work.\n\n## Context\nstuff\n", []),
     "empty_body": ("", []),
+    # Layout rows (issue 1301): Priority first, and the old and the new criteria names.
+    "core_layout_priority_first": (
+        "## Priority\n\nHigh: blocked\n- Urgent: data loss\n- High: a gate fails\n\n"
+        "**TL;DR.** one line\n\n## What was tried\n\nnothing\n\n"
+        "## Acceptance Criteria\n\n- it works\n\n## Who it is for\n\nsomeone\n",
+        ["it works"],
+    ),
+    "core_layout_old_bold_priority_and_done_when": (
+        "**Priority.** High: blocked\n- Urgent: data loss\n- High: a gate fails\n\n"
+        "**TL;DR.** one line\n\n## Done when\n\n- it works\n\n## Who it is for\n\nsomeone\n",
+        ["it works"],
+    ),
+    "create_bug_layout_priority_first_expected_and_acceptance": (
+        "## Priority\n\nHigh: a gate fails\n\n## Bug Summary\n\nIt breaks.\n\n"
+        "## Expected Behavior\n\nIt exits 0.\n\n## Acceptance Criteria\n\n- exit 0\n\n"
+        "## Steps to Reproduce\n\n1. run it\n\n## Fix approach\n\nDo it.\n\n"
+        "## Test plan\n\nRun it.\n",
+        ["It exits 0.", "exit 0"],
+    ),
+    "priority_bullets_before_empty_criteria": (
+        "## Priority\n\nHigh: x\n- Urgent: data loss\n- High: a gate fails\n\n"
+        "## Acceptance Criteria\n\n## Out of Scope\n\n- not this\n",
+        [],
+    ),
+    "full_style_nested_criteria": (
+        "## Priority\n\nHigh: x\n- Urgent: data loss\n\n"
+        "## Acceptance Criteria\n\n### Part A: first\n- a one\n\n"
+        "<details>\n<summary>More</summary>\n\n- hidden item\n</details>\n\n"
+        "### Part B: second\n- b one\n\n### Out of scope\n\n- not this\n",
+        ["a one", "b one"],
+    ),
+    "both_old_names_acceptance_first": (
+        "## Acceptance Criteria\n\n- Same work\n\n## Done when\n\n- same   WORK\n- Other work\n",
+        ["Same work", "Other work"],
+    ),
+    "both_old_names_done_when_first": (
+        "## Done when\n\n- same   WORK\n\n## Acceptance Criteria\n\n- Same work\n- Other work\n",
+        ["same WORK", "Other work"],
+    ),
+    "priority_hidden_between_items": (
+        "## Acceptance Criteria\n- first item\n<!--\n## Priority\nHigh: hidden\n-->\n"
+        "```\n## Priority\nLow: hidden\n```\n- second item\n",
+        ["first item", "second item"],
+    ),
 }
 
 


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the task adds rows to the SHAPES mapping only. Consumers of SHAPES: the one parametrized test test_shape_gives_expected_items_and_ids in tests/skills/test_issue_criteria.py (it reads every key). The reader src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py is unchanged (`git diff origin/integration -- <reader>` is empty; _SECTION_EQUALS still holds "done when"). Orchestrator's run of the file: 61 passed.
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
