---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-093417
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Implementation workflow: one shared completion-criteria and Priority layout for the eight issue templates

Source: ./source.md
Goal: All eight issue-body templates (the four `/sc:issue --create` templates and the four general `ISSUE-*.md` templates) share one documented layout for completion criteria and Priority, a new comparison test keeps them aligned and fails on the old layout, and the reader that extracts criteria from filed issues keeps handling both the old and the new headings without a code change.

## Constraints

- Preconditions: implementation starts only after the owner has answered the three open decisions named in section 9 of `./source.md` (Priority leaving the top of the Standard and Full templates; relative order versus adjacency; approval of the ten-file scope). The defaults are option (a) of each. If the owner chose differently, stop and revise this plan instead of continuing.
- Source of truth is `src/superclaude/`. Never stage anything under `.claude/`; run `make sync-dev` only as a gate. The coordinator stages `.dev/tasks`.
- Layout contract (section 3 of `./source.md`): each of the eight bodies has exactly one whole-line heading `## Acceptance Criteria` and exactly one whole-line heading `## Priority`; Acceptance Criteria comes first; the first non-empty line after `## Priority` contains `Exactly one of Urgent, High, Medium or Low`; no line starts with `**Priority.**`; after `## Priority` only the template's closing level-2 (`##`) headings follow, in order; `###` headings and full-line bold labels are not counted (F1) (create templates `Fix approach`, `Test plan`; `ISSUE-HANDOFF.md` `Who it is for`; `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md` `Pick-up note`; wrapper headings containing `[HUMAN]`, `[/HUMAN]`, `[AGENT]` or `[/AGENT]` are ignored); any route-specific heading may sit above Priority; the two bug create templates may also carry `Expected Behavior` as a criteria source. Counts and positions always use whole lines, never substring search, because line 1 of each create template is a comment that quotes `## Priority, ## Fix approach and ## Test plan`.
- Out of scope and byte-identical to `origin/integration`: the four create templates under `src/superclaude/skills/sc-issue-protocol/templates/`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/core/CLAUDE.md`, `tests/skills/test_issue_protocol.py` and `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`. No front matter, metadata block or new field is added to any template (issue 971 owns that).
- Scope is exactly ten files: the four core templates, `src/superclaude/core/ISSUE-TIERS.md`, `src/superclaude/cli/sweep/ask_format.py` (one comment line), `docs/testing/release/G01-routing-help.md`, `tests/cli/test_issue_body_templates.py`, `tests/skills/test_issue_criteria.py` (new `SHAPES` rows only) and the new `tests/skills/test_issue_template_consistency.py`, plus files under this package's `./artifacts/`.
- Every template edit is located by its quoted whole-line text; line numbers in this plan are hints. If the quoted text is not found exactly once, stop and re-read the file.
- No existing assertion is deleted or loosened. All Python commands use `uv run`.
- The new test is committed red before any template edit and stays red until Tasks 5 to 9 land; push nothing and open no pull request before every task is done.
- Evidence rule (issue 1591): keep only the summary line and the `FAILED` or `ERROR` lines of a test run as evidence under `./artifacts/`, never a whole verbose log. Run one full test run alone, in the background, and wait on that process or bound the wait; a wait on a marker line must also stop when the test process is gone. If a gate is red, first fix the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts git records as 755). A failure that remains must be shown to fail the same way on a clean copy of `origin/integration` and be named in the notes.
- Size: the issue limits the whole diff to 300 changed lines. After Task 3, estimate the remaining diff; if it is likely to exceed 300 lines, stop and tell the owner (a two-pull-request split is offered, not assumed).

## Phase 1: Comparison test and red baseline

## Task 1: Create the layout checker in the new test module

Create `tests/skills/test_issue_template_consistency.py` (new; standard library and pytest only) with the data and the checker, following section 4 of `./source.md`. Define the repository-relative constants for the create templates folder `src/superclaude/skills/sc-issue-protocol/templates`, the core folder `src/superclaude/core` and the reader `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`; the constants `CRITERIA = "Acceptance Criteria"`, `PRIORITY = "Priority"`, `PRIORITY_PHRASE = "Exactly one of Urgent, High, Medium or Low"`, `WRAPPER_TOKENS` and `FULL_BODY_END = "<!-- issue-template: full -->"`; a frozen dataclass `Row(path, closing, extra_criteria=())`; and `ROWS`, the eight rows with the closing sets of the Constraints (`extra_criteria=("Expected Behavior",)` on `issue-bug-simple.md` and `issue-bug-complex.md`). Load the reader with `importlib.util.spec_from_file_location` under a module name that differs from `issue_criteria_under_test` used in `tests/skills/test_issue_criteria.py`. Add three helpers: `_cut_body(text, row)` (for `ISSUE-FULL.md` only, text up to and including the line `<!-- issue-template: full -->`, found by string match and never by line number), `_visible_lines(body)` (lines outside fenced code, both backtick and tilde fences, and outside HTML comments, single-line and multi-line; `<details>` blocks stay visible; this is test-local on purpose because the reader's own visibility rules hide `<details>`), and `layout_problems(text, row) -> list[str]`. `layout_problems` classifies each visible line with the reader's `_classify` and `_starts_section` (decision D-1 of `./source.md`; the fallback if `_classify` is judged too private is to copy the reader's two regexes with a comment pointing at `issue_criteria.py` lines 74 to 76) and returns one message per broken rule using exactly these texts: `## Acceptance Criteria appears {n} times, expected 1`; `criteria sources are {found}, expected {expected}` (the set of normalised names for which `_starts_section` is true must equal `{"acceptance criteria"}` plus the casefolded `row.extra_criteria`); `## Priority appears {n} times, expected 1`; `Priority value line lacks the level phrase`; `old bold Priority line present`; `Acceptance Criteria is not before Priority`; `headings after Priority are {found}, expected {row.closing}` (F1: `found` holds the non-wrapper level-2 `##` headings after Priority only; `###` headings and full-line bold labels are not counted, while bold labels stay in the criteria-source detection).

Covers: REQ-1301003

Acceptance criteria:
- `tests/skills/test_issue_template_consistency.py` exists and `uv run pytest tests/skills/test_issue_template_consistency.py --collect-only -q` imports it without error.
- `layout_problems` returns an empty list for an in-memory create-shaped body and for an in-memory core-shaped body that follows the layout contract, and every message above is produced by a body that breaks exactly that rule; the T-mut items of Task 3 show all of them except `Priority value line lacks the level phrase`, which is shown once by an in-memory call on a body without its Priority value line, outside the 28 items (F5).
- Heading counts and positions use whole-line equality: a body whose only `## Priority` text sits inside an HTML comment or a fenced block counts zero.
- The tests that compare the template layouts reach the reader only through its own `_classify` and `_starts_section`; no copy of the reader's heading regexes exists in the file unless the fallback is used and commented.

## Task 2: Add the template-driven test groups

Depends on: Task 1

In `tests/skills/test_issue_template_consistency.py` add the groups that read the real templates, one pytest item per case and never one looping test (section 4 of `./source.md`). T-real: `test_every_template_follows_the_shared_layout[row]`, parametrized over `ROWS` with the file name as id, asserting `layout_problems(path.read_text(encoding="utf-8"), row) == []` (eight items). T-count: `test_rows_cover_exactly_the_eight_templates`, asserting that the set of `ROWS` paths equals the files matching `issue-*-*.md` in the create templates folder plus `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md` in the core folder (the file `issue-summary.md` has one hyphen and is not matched), so that a new create template without a row fails (one item). T-leak: `test_live_templates_never_yield_a_priority_level_as_a_criterion[row]`, parametrized over `ROWS`, calling the reader's `extract_items(body)` on each body (FULL cut with `_cut_body`) and asserting that kept items plus the texts of dropped items are not empty and that none starts with `Urgent:`, `High:`, `Medium:` or `Low:` (eight items). T-base: two items, one create-shaped and one core-wrapper-shaped in-memory body, each asserting `layout_problems(body, row) == []` against a matching create row and core row; these bodies are the starting points of the mutation tests of Task 3.

Covers: REQ-1301003

Acceptance criteria:
- Collection shows 19 items for these groups (8 T-real, 1 T-count, 8 T-leak, 2 T-base), each parametrized case its own item with the template file name as id.
- On the current files T-count, T-leak and T-base pass and the four T-real cases for the core templates fail with messages that name `## Acceptance Criteria` or `## Priority`; the four create-template T-real cases pass (inferred from static reading; the run of Task 3 confirms it).
- No test in the file writes a file or needs `tmp_path`.

## Task 3: Add mutation tests and the contract-text test, and record the red run

Depends on: Task 2

In `tests/skills/test_issue_template_consistency.py` add T-mut, eight items, each applying one defect to a T-base body that was first checked to return an empty list, and asserting that the named message is in the returned list (not that the list equals it): rename `## Acceptance Criteria` to `## Done when` (the criteria-sources message; the count message also fires); move the Priority block above the criteria (the order message); add an extra `##` heading after Priority (the closing-set message; F4); add an old bold `**Priority.**` line (the bold-line message); put `Expected Behavior` on a feature row (the criteria-sources message); use the wrong case `## Acceptance criteria` (the count message, the uniform-wrong-name control); use `### Priority` instead of `## Priority` (the Priority count message); keep a shared heading only inside an HTML comment (the count message of that heading). Add T6 (one item), `test_tiers_doc_names_the_contract_strings`: `src/superclaude/core/ISSUE-TIERS.md` must contain the heading line `## Shared layout of issue bodies`, and the text from that heading to the end of the file must contain the code span form of every name in `{Acceptance Criteria, Priority}` plus every row's closing set (six names: `Acceptance Criteria`, `Priority`, `Fix approach`, `Test plan`, `Who it is for`, `Pick-up note`), the list derived from `ROWS` and not from a second hand-written list. Then run the file alone (`uv run pytest tests/skills/test_issue_template_consistency.py -q`) before any template edit and save only its summary line and its `FAILED` lines to `./artifacts/t3-red-run.txt`.

Covers: REQ-1301003

Acceptance criteria:
- The test file holds 28 items in six groups (T-real 8, T-count 1, T-leak 8, T-base 2, T-mut 8, T6 1), and automated tests compare the template layouts and fail on the current inconsistent layout before the fix.
- `./artifacts/t3-red-run.txt` records exit status 1, 28 items collected, exactly 5 failed (the four core-template T-real cases and T6) and 23 passed, and names the five failing ids. If the count or the failing set differs, stop before editing any template and re-read the test and section 4 of `./source.md`.
- `./artifacts/t3-red-run.txt` holds only the summary line and the `FAILED` lines, never the full output.
- The size estimate of the Constraints is made and recorded in one line at the end of `./artifacts/t3-red-run.txt`: `git diff --shortstat origin/integration` plus the line count of the new test file, and the expected total for the remaining edits.

## Phase 2: Reader regression coverage

## Task 4: Add regression rows for old and new layouts to the reader's test

Add rows to the `SHAPES` mapping of `tests/skills/test_issue_criteria.py` (format `name: (body, expected items)`, run by the existing `test_shape_gives_expected_items_and_ids`); change or remove no existing entry and add no template path. Three layout rows. Key `core_layout_priority_after_criteria`: body with a TL;DR line, a `## What was tried` section, a `## Acceptance Criteria` section holding one item `it works`, then a `## Priority` section (`High: blocked` with level bullets `Urgent: data loss` and `High: a gate fails`) and a `## Who it is for` section; expected items `["it works"]`. Key `core_layout_old_bold_priority_and_done_when`: the old shape with a bold `**Priority.** High: blocked` line and a `- Urgent: data loss` bullet at the top and then `## Done when` with the item `it works`; expected `["it works"]`. Key `create_bug_layout_expected_and_acceptance`: `## Expected Behavior` with the sentence `It exits 0.`, `## Acceptance Criteria` with the item `exit 0`, `## Steps to Reproduce`, then `## Priority` with `High: a gate fails`; expected `["It exits 0.", "exit 0"]`. Five edge rows: `empty_criteria_then_filled_priority` (an empty criteria section directly followed by a filled `## Priority` with level bullets; zero items); `full_style_nested_criteria` (a `###` part with items, a `<details>` block with hidden bullets, a second `###` part, `### Out of scope`, then `## Priority` with level bullets; exactly the items of the visible `###` parts); `both_old_names_acceptance_first` (`## Acceptance Criteria` with item `Same work`, then `## Done when` with items `same   WORK` and `Other work`; expected `Same work` and `Other work`, one duplicate dropped); `both_old_names_done_when_first` (the same two sections reversed; expected the first-seen `Done when` spelling of the shared item, then `Other work`, one duplicate dropped); `priority_hidden_between_items` (`## Priority` only inside an HTML comment or a fenced block between two visible criteria items; both items kept). Compare extracted items and ids only, never output bytes, because the reader hashes the raw body. Write the expected item texts from the reader's rules (`issue_criteria.py` functions `_visible_lines`, `_sections` and `extract_items`) before the first run and correct them only by re-reading the reader, never by copying the run's output.

Covers: REQ-1301004

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_criteria.py` passes, including the three layout ids and the five edge ids, and criteria extraction still handles existing `Acceptance Criteria` and `Done when` issue bodies, with regression tests for both.
- `git diff origin/integration -- tests/skills/test_issue_criteria.py` shows only added lines inside `SHAPES` (no existing entry changed or removed) and no path of any template file.
- `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` is byte-identical to `origin/integration` (`git diff origin/integration -- src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` is empty), and `_SECTION_EQUALS` still holds `"done when"`.

## Phase 3: Lite core templates

## Task 5: Move Priority behind the criteria in the handoff template

Depends on: Task 3

Edit `src/superclaude/core/ISSUE-HANDOFF.md`, each edit located by its quoted text. First, in the comment on line 1, change `Priority, the plan and Done when are never N/A` to `Priority, the plan and Acceptance Criteria are never N/A`. Second, delete the bold Priority paragraph: the `**Priority.** <REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, ...:>` line, its four level bullet lines (`- Urgent: ...`, `- High: ...`, `- Medium: ...`, `- Low: ...`) and the blank line after them, keeping the `**TL;DR.**` line and the decision table. Third, rename the heading `## Done when` to `## Acceptance Criteria`. Fourth, after the criteria item (`- [ ] <the condition that means this work is finished, and the command that proves it>`) and one blank line, insert the heading `## Priority`, directly below it the line `<REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>` (no blank line between the heading and this line, because `tests/cli/test_issue_body_templates.py` requires a non-empty line directly under each Lite heading), then the same four level bullet lines unchanged, then a blank line, all before `## Who it is for`. Keep the marker `<!-- issue-template: lite -->` as the last line.

Covers: REQ-1301001, REQ-1301002

Acceptance criteria:
- The headings of `src/superclaude/core/ISSUE-HANDOFF.md` are exactly `What was tried`, `Relevant files and links`, `Acceptance Criteria`, `Priority`, `Who it is for`, in that order, with a consistent layout for completion criteria and Priority.
- The new test's T-real case for `ISSUE-HANDOFF.md` passes (`uv run pytest tests/skills/test_issue_template_consistency.py -q -k ISSUE-HANDOFF`), the four level bullets are unchanged, and no line starts with `**Priority.**`.
- The TL;DR line, the decision table, the three route sections and the marker line are unchanged.

## Task 6: Apply the same edits to the backlog template

Depends on: Task 5

Edit `src/superclaude/core/ISSUE-BACKLOG.md` with the same four edits as Task 5 (comment phrase on line 1, deletion of the bold Priority paragraph and its trailing blank line, heading rename, insertion of the `## Priority` block with the placeholder line directly under the heading before the last heading), where the last heading is `## Pick-up note`. After the edit the text before the last section must be byte-identical to the corresponding text of `src/superclaude/core/ISSUE-HANDOFF.md`, which `tests/cli/test_issue_body_templates.py` (function `test_the_two_lite_stubs_differ_only_in_their_last_section`) requires. Keep the marker `<!-- issue-template: lite -->`.

Covers: REQ-1301001, REQ-1301002

Acceptance criteria:
- The headings of `src/superclaude/core/ISSUE-BACKLOG.md` are exactly `What was tried`, `Relevant files and links`, `Acceptance Criteria`, `Priority`, `Pick-up note`, in that order.
- The new test's T-real case for `ISSUE-BACKLOG.md` passes, and a diff of the two Lite files shows differences only in their last section.
- The four level bullets, the decision table and the marker line are unchanged, and no line starts with `**Priority.**`.

## Phase 4: Standard and Full core templates

## Task 7: Move Priority behind the criteria in the standard template

Depends on: Task 3

Edit `src/superclaude/core/ISSUE-STANDARD.md`, each edit located by its quoted text. First, in the line 1 comment change `Priority, the plan and Done when are never N/A` to `Priority, the plan and Acceptance Criteria are never N/A`. Second, inside the `## [HUMAN]` block delete the bold Priority paragraph (the `**Priority.** <REQUIRED. ...>` line, its four level bullets and the blank line after them), keeping the `**TL;DR.**` line and the sentence that starts `**Decisions: <n> open.**` with its table; that sentence contains the words `Only Owner answer` and moves up to follow the TL;DR. Third, rename `## Done when` to `## Acceptance Criteria`. Fourth, after the last checkbox of that section (`- [ ] The pull request goes through ...`) and one blank line, insert `## Priority`, a blank line, the placeholder line `<REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:>`, the four level bullets unchanged, and a blank line, all before `## Pick-up note`. Standard keeps its blank line after each heading. Keep the `[HUMAN]` and `[AGENT]` wrapper headings, the facts table and the marker `<!-- issue-template: standard -->`.

Covers: REQ-1301001, REQ-1301002

Acceptance criteria:
- The new test's T-real case for `ISSUE-STANDARD.md` passes: one `## Acceptance Criteria` before one `## Priority`, and `Pick-up note` as the only non-wrapper level-2 heading after Priority (F1).
- The sentence containing `Only Owner answer` is still present exactly once, so that `tests/cli/test_ask_format.py` (which finds it by content) still passes: `uv run pytest tests/cli/test_ask_format.py` exits 0.
- The four checkbox items of the criteria section, the facts table, the `[HUMAN]` and `[AGENT]` wrappers and the marker line are unchanged.

## Task 8: Move Priority behind the criteria in the full template

Depends on: Task 3

Edit `src/superclaude/core/ISSUE-FULL.md` (Part 1 is the text up to the line `<!-- issue-template: full -->`; Part 2, the decision cards from the heading that starts `## 🗳️ Decision cards`, is not changed), each edit located by its quoted text. First, in the guide comment at the top change `Priority, the plan and Done when are never N/A` to `Priority, the plan and Acceptance Criteria are never N/A`. Second, in the next rule of that comment change both mentions of `"Done when"` to `"Acceptance Criteria"` and keep the sentence about the first 20,000 characters of the body unchanged otherwise. Third, in the `**Read order.**` line change `the "Done when" part that applies` to `the "Acceptance Criteria" part that applies, the Priority section`, so the required reading order still names Priority after it leaves the quick reference. Fourth, in `### Quick reference (REQUIRED)` delete the `**Priority.** {{REQUIRED. ...}}` line, its four level bullets and the blank line after them; the `**Metadata.**` line and the goals table stay. Fifth, rename `## Done when` to `## Acceptance Criteria`. Sixth, after the `### Out of scope (file separately, do not fold in)` paragraph and one blank line, insert `## Priority`, a blank line, the placeholder line in its brace form (`{{REQUIRED. Exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger. Choose the highest level whose trigger the work meets:}}`), the four level bullets unchanged and a blank line, all before `## Pick-up note`. Keep both markers (`<!-- issue-template: full -->` and `<!-- issue-template: decision-cards -->`) and the Metadata line.

Covers: REQ-1301001, REQ-1301002

Acceptance criteria:
- The new test's T-real case for `ISSUE-FULL.md` passes (the check cuts at the body marker, so the Part 2 cards are not scanned), and `Pick-up note` is the only non-wrapper level-2 heading after `## Priority` (F1; its `###` headings and bold labels are not counted).
- The line `**Metadata.**` is unchanged, the first 20,000 characters rule still appears in the guide comment, and the heading `## Acceptance Criteria` sits before character 20,000 of the file.
- The `### Quick reference` section no longer holds a Priority line, the Part 2 decision cards and both markers are byte-identical to before, and no line starts with `**Priority.**`.

## Phase 5: Contract prose and pinned tests

## Task 9: Document the layout contract in the tiers guide

Depends on: Task 8

At the end of `src/superclaude/core/ISSUE-TIERS.md`, after the last section `## How to use the template`, add a new section headed `## Shared layout of issue bodies` of at most 12 lines of prose and no table (a table row starting `| Breadth |` or `| Coupling |` would break `tests/cli/test_issue_body_templates.py`). Its content, in this order: every issue body uses `## Acceptance Criteria` and then `## Priority`, with the Priority value written as `<Level>: <reason>`; after `## Priority` only the route's closing headings follow, named in code spans (`## Fix approach` and `## Test plan` for the create templates, `## Who it is for` for the Lite handoff template, `## Pick-up note` for the Lite backlog, Standard and Full templates); route-specific sections may sit above Priority; the create templates are installed at `~/.claude/skills/sc-issue-protocol/templates/issue-<type>-<size>.md`; the last sentence says that issues already filed with `## Done when` or a bold `**Priority.**` line stay valid because the reader accepts both. Guards from `tests/cli/test_issue_body_templates.py`: no forbidden text (including the start of the create templates' end marker, `<!-- sc:issue:`), no `src/superclaude/`, `/home/` or `<!-- issue-template:` text, exactly two `gh issue ... --body-file` code spans remain in the file (add none), and the sentence about areas is not quoted.

Covers: REQ-1301002

Acceptance criteria:
- `src/superclaude/core/ISSUE-TIERS.md` ends with the section `## Shared layout of issue bodies`, and the contract is documented as a consistent layout for shared issue information while route-specific content stays allowed.
- The new test's T6 passes: all six names (`Acceptance Criteria`, `Priority`, `Fix approach`, `Test plan`, `Who it is for`, `Pick-up note`) appear as `## <name>` code spans in that section, and `uv run pytest tests/skills/test_issue_template_consistency.py -q` now reports all 28 items passed.
- `uv run pytest tests/cli/test_issue_body_templates.py -k "tiers or TIERS"` passes for the tiers-file tests (the whole file is brought green by Task 10).

## Task 10: Update the pinned wording in the core-template test

Depends on: Task 9

Edit `tests/cli/test_issue_body_templates.py`, each spot located by its quoted text, each with the stated reason, and delete or loosen no assertion. Change `_COMMON = ["What was tried", "Relevant files and links", "Done when"]` to end with `"Acceptance Criteria", "Priority"` in place of `"Done when"`, because the Lite templates now carry five headings (the exact-equality check stays). Rename `test_body_file_has_exactly_its_four_headings` to `test_body_file_has_exactly_its_five_headings`; its body stays. In the two assertions `"Priority, the plan and Done when are never N/A"` (the Lite test and the Standard and Full test) use `"Priority, the plan and Acceptance Criteria are never N/A"`. In the Standard test replace the tuple `("## [HUMAN]", "## [AGENT]", "## Done when", "## Pick-up note")` by `("## [HUMAN]", "## [AGENT]", "## Acceptance Criteria", "## Priority", "## Pick-up note")`. In the Full guide test replace the comment and the line `assert text.index("## Done when") < 20_000` by `assert text.index("\n## Acceptance Criteria\n") < 20_000`, a whole-line match so that guide text quoting the heading cannot satisfy the check, with the comment renamed to match.

Covers: REQ-1301002

Acceptance criteria:
- `uv run pytest tests/cli/test_issue_body_templates.py -v` passes in full against the edited templates of Tasks 5 to 8.
- `git diff origin/integration -- tests/cli/test_issue_body_templates.py` shows only the lines above, and the number of lines containing `assert` does not drop.
- `uv run pytest tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py` still passes.

## Phase 6: Satellite files that name the old layout

## Task 11: Correct the stale line reference in the ask-format comment

Depends on: Task 7

In `src/superclaude/cli/sweep/ask_format.py` replace the comment line `# The seven labels of src/superclaude/core/ISSUE-STANDARD.md line 13, in that order.` by `# The seven labels of the sentence in src/superclaude/core/ISSUE-STANDARD.md that contains "Only Owner answer", in that order.` This is a comment-only change: the sentence moved from line 13 to an earlier line when Task 7 deleted the Priority block, and `tests/cli/test_ask_format.py` finds it by content (the text `Only Owner answer`), so no test is affected. Leave the `AUTHORITY_LABELS` tuple and every line of code unchanged.

Acceptance criteria:
- `git diff origin/integration -- src/superclaude/cli/sweep/ask_format.py` shows exactly one changed comment line and no code line.
- `uv run pytest tests/cli/test_ask_format.py` passes.
- The new comment names the sentence that contains `Only Owner answer` and no longer names a line number.

## Task 12: Update the live release test procedure for the Lite headings

Depends on: Task 6

In `docs/testing/release/G01-routing-help.md` update the three lines that list or count the Lite headings, each located by its quoted text. The line that says `ISSUE-HANDOFF.md` has the headings `## What was tried`, `## Relevant files and links`, `## Done when`, `## Who it is for` (and the matching backlog sentence ending with `## Pick-up note`) now lists `## What was tried`, `## Relevant files and links`, `## Acceptance Criteria`, `## Priority`, `## Who it is for` (backlog: `## Pick-up note` last). The line that says the four headings `## What was tried`, `## Relevant files and links`, `## Done when`, `## Pick-up note` in that order now says the five headings `## What was tried`, `## Relevant files and links`, `## Acceptance Criteria`, `## Priority`, `## Pick-up note` in that order. The line that says the issue body has the four headings of `ISSUE-BACKLOG.md` says five headings. Leave the plain-words prompt that contains `Done when the export honours the flag` unchanged, and leave the versioned copies under `docs/testing/v5.0.0/`, `docs/testing/v6.4.0/` and `docs/testing/master-51f0c9a1/` untouched (historical records).

Acceptance criteria:
- `docs/testing/release/G01-routing-help.md` no longer lists `## Done when` as a Lite heading and names the five Lite headings of Tasks 5 and 6; `git diff origin/integration -- docs/testing/release/G01-routing-help.md` shows only those three lines.
- The sentence that contains `Done when the export honours the flag` is unchanged.
- `git diff origin/integration --stat -- docs/testing/` lists no file other than `docs/testing/release/G01-routing-help.md`.

## Phase 7: Hand-off notes and scope check

## Task 13: Write the hand-off notes and run the gates

Depends on: Task 12

Write `./artifacts/pr-notes.md` for the pull request description and run the repository gates, keeping only summary and failure lines as evidence. The notes hold: the ten-file scope list with the reason each file is in scope and which four fall outside the issue's allowed list; the owner's recorded answers to decisions 1 to 3 of section 9 of `./source.md`, quoted with date and source (this task does not start without them); the sentence that `## Fix approach` and `## Test plan` stay create-only by decision, so the issue's own re-check command still lists different heading sets for those two names while the shared sections are `## Acceptance Criteria` and `## Priority`; the checklist line `G01 is not selected by path for this change; run it by name in the next release test`; the sentence telling users to run `superclaude update` because installed copies under `~/.claude/` keep the old layout until then; the issue 971 coordination step (whichever pull request merges second rebases on `origin/integration`, reruns `tests/skills/test_issue_template_consistency.py` and the heading, marker, extraction and install tests, and reconciles the Priority rule if a `priority:` key appears); the measured total diff size against the 300-line limit; and a line that the 15-issue template adherence audit is already appended to the issue body (see `.dev/issues/1301/issue-summary.md`, section "What the issue asks for"), so no audit work was done. Then run, in order: `make sync-dev`, `make verify-sync`, the focused tests `uv run pytest tests/skills/test_issue_template_consistency.py tests/skills/test_issue_criteria.py tests/cli/test_issue_body_templates.py tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/cli/test_ask_format.py tests/commands/test_issue_command.py -q`, `make lint`, and one full `make test` run alone in the background; record only the summary line and any `FAILED` or `ERROR` lines of each run in `./artifacts/t13-gates.txt`.

Covers: REQ-1301005

Acceptance criteria:
- `./artifacts/pr-notes.md` exists with every item above, including the statement that the template adherence audit is appended to the issue body and reports a reproducible scoring method and results for the last 15 issues, so no audit work was done.
- `./artifacts/t13-gates.txt` shows exit 0 for `make sync-dev` and `make verify-sync`, a passing summary for the seven focused test files, exit 0 for `make lint`, and the summary line of the full `make test` run; it holds no verbose log. Any remaining failure is shown to fail the same way on a clean copy of `origin/integration` and is named in the notes.
- `git diff --name-only origin/integration` (working tree against the base; F3: the three-dot form compares commits only and is empty while nothing is committed) together with `git status --short` (F3: for untracked files) lists only the ten scope files and paths under `.dev/`, and nothing under `.claude/`; the four create templates, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/core/CLAUDE.md`, `tests/skills/test_issue_protocol.py` and `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` show an empty diff.
- The measured total of changed lines (`git diff --shortstat origin/integration` plus the line count of every untracked file among the ten scope files; F6) is recorded; if it exceeds 300, the notes say so and name the two-pull-request split for the owner to decide.
