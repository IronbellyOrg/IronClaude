---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementTheBrie-20261204-013653
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Add the open-questions rule to the Pragmatic output style

Source: ./source.md
Goal: Every top-level session ends every reply with a complete open questions block, backed by a live list in `.dev/open-asks.md` that is never committed, through the shipped style `src/superclaude/output-styles/pragmatic.md`, with the sweep reply, the response templates, the tests, the sweep skill, the user guide and the changelog all agreeing and every pinned test still passing.

## Constraints

- Edit only the files named in the tasks. Never edit the installed `~/.claude/output-styles/pragmatic.md`, and never stage anything under `.claude/` (gitignored sync output of `src/`).
- `src/superclaude/hooks/scripts/pragmatic-subagent.js` is not edited: it strips the frontmatter and injects the whole style body into every subagent, so the scope sentence written in the style (the rule binds the top-level session only) is what keeps subagents from printing the block.
- The style rule that starts "- EVERY response includes a DONE / NEXT table." stays exactly one primary bullet plus four sub-bullets, and the pinned sentences of that rule stay word for word, including "in any other response it closes the response" (pragmatic.md line 22) and "Non-exempt replies keep the ordinary table and its placement" (pragmatic.md line 25). The block is made to follow them by a precedence sentence in the new section, not by editing them.
- Counted text in the style stays true (tests/commands/test_sweep_command.py lines 552-556, 622-624 and 627-632): "Except for the sweep chat-summary exception above," occurs exactly 6 times and never inside the primary rule (new text must not reuse that phrase), "non-exempt example" occurs exactly 4 times (never write "non-exempt examples"), "| Status | Result |" occurs 4 times and "| NEXT | None. |" twice.
- No em dash and no en dash anywhere in the style text. The sweep skill must not contain the words stop, retry, release, merge or removal (a test bans them) and must not contain the path `src/superclaude/`.
- Chosen form for an empty list: the block is always printed and reads "None.". Chosen heading: "**Open questions for you:**" (the phrase "waiting on you" is banned inside the section, so the heading must not contain it).
- Chosen rule for the file: `.dev/open-asks.md` is never committed. It is kept out of git by adding one line to the file that `git rev-parse --git-path info/exclude` prints, not by editing `.gitignore`. `.dev/tasks/` stays staged as the owner rule says; this file is a different path.
- Steps that belong to the session after this plan is implemented and are not tasks here: commit, push, `/sc:pr-submit --monitor 3`, then writing `.dev/issues/pragmatic-open-asks/result.md` (outcome, pull request link, what changed, anything not done) and telling the coordinator that the pull request is open. They need the pull request link, which this plan is barred from creating.

## Phase 1: Style text in pragmatic.md

## Task 1: Add the "Open questions at the end of every reply" section to pragmatic.md

Edit `src/superclaude/output-styles/pragmatic.md`. Covers brief rules 1 to 7 and 9 (the block, complete questions, never point elsewhere, the list on disk, only own work, plain chat, fit with the one-question rule, subagents and workers).

Insert a new level-4 section between the end of "#### Status and wrap-ups" (its last bullet starts "Report state as verified facts from disk") and the line "#### Response templates". Heading: "#### Open questions at the end of every reply". Write short rules in the style's own plain voice, as bullets, in this order (adjust wording only to keep each rule short, and keep the quoted phrases):

- Every reply of the top-level session ends with the open questions block, as its last part, after the DONE / NEXT table and after any other closing line. Where another rule says something ends or closes the reply (the table, RECOMMENDED ACTION, a template's last field), the block still follows it. This holds for a one-line answer, a status report, a reply about something else and an item the user discussed minutes ago. The block does not count toward the response-length limits.
- The block has the heading "**Open questions for you:**". When nothing is open it is still printed and reads "None." so a missing block shows the list was not checked. A block that reads "None." is not padding.
- List every open question as its own numbered item, never in a table. Each item stands alone: what the thing is in plain words (the plain name first, then the issue or pull request number, never the number alone), the background in a line or two, the options, your recommendation, and one line per possible answer saying what that answer does ("Yes: ..." and "No: ...").
- Never point elsewhere: no "see my earlier message", no "waiting on you", no "your answers to the five questions", and never ask the user to read a terminal, a log or a file to find what is needed. Quote it.
- Keep the list on disk in `.dev/open-asks.md` at the repository root (the folder `git rev-parse --show-toplevel` prints), so it survives a crash or a context summary. Create the file when you ask the first question and write the entry when you first ask it. Read the file before every reply. A missing file means no question is open. Remove an entry only when the user answers it or says it has been handed to someone else, and then drop it for good.
- The file is never committed, because it is live working state. When you create it, add the line `.dev/open-asks.md` to the file that `git rev-parse --git-path info/exclude` prints (git's local ignore list, shared by every worktree of the repository and never committed), unless the line is already there. Do not stage it and do not edit `.gitignore` for it.
- List only questions about work this session started or was assigned. Never list another session's items.
- Ask in plain chat. Never use a question tool.
- A new question is still asked one at a time: it is the one new item of the block and the body of the reply does not repeat it. The block re-lists the questions already asked, each as its own numbered item.
- This section binds the top-level session that talks to the user. A subagent or worker never keeps `.dev/open-asks.md` and does not end its reply with the block. It returns its questions to its parent, each written to stand alone (a worker that needs an answer ends its message with the `DECISION NEEDED:` line of the worker contract), and the parent lists them while the parent owns that work.

Also in the same file, in the response-length bullet that starts "A simple answer must be 1-3 sentences.", keep the sentence "The required DONE / NEXT table does not count toward this limit." unchanged and add directly after it: "The open questions block does not count toward this limit either."

Acceptance criteria:
- `pragmatic.md` contains the heading "#### Open questions at the end of every reply" exactly once, after "#### Status and wrap-ups" and before "#### Response templates", and the section holds every rule above, including the literal strings `.dev/open-asks.md`, `git rev-parse --git-path info/exclude`, "**Open questions for you:**", "None.", "Never use a question tool", "A missing file means no question is open" and "DECISION NEEDED:".
- The string "**Open questions waiting on you:**" occurs nowhere in the repository's style file, and the phrase "waiting on you" occurs in the new section only inside the ban in the fourth bullet.
- The response-length bullet still contains "The required DONE / NEXT table does not count toward this limit." and now also says the open questions block does not count.
- `LC_ALL=C.UTF-8 grep -nP '[\x{2013}\x{2014}]' src/superclaude/output-styles/pragmatic.md` prints nothing and exits 1 (no em or en dash).
- `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_sweep_command.py -q` still passes after this task; the pinned sentence "in any other response it closes the response" is untouched.

## Task 2: Show the open questions block in the response templates and their four examples

Depends on: Task 1

Edit `src/superclaude/output-styles/pragmatic.md`, section "#### Response templates". Covers brief rule 10 and the "None" form of rule 1.

- In the introduction paragraph, keep the existing text up to and including "The templates and examples below are for non-exempt replies." unchanged, and add after it: "Every template used by the top-level session, and the exempt sweep reply, also ends with the open questions block, after the table (after the counts and the report path in the exempt reply); an empty block reads "None."." Do not reuse the phrase that starts "Except for the sweep chat-summary exception above," and do not write "non-exempt examples".
- Add the block to each of the four example blockquotes, as the last part of the example, using the heading "**Open questions for you:**": after the table in the Simple answer and Normal answer examples, after the last numbered point in the Multi-point reply example, and after the "**My recommendation:**" paragraph in the Wrap-up example. Simple answer, Normal answer and Multi-point reply show the form "None." (keep their tables unchanged, so the counts of "| Status | Result |" and "| NEXT | None. |" do not change).
- Wrap-up example: keep the table and the five headings unchanged, but change the "**My recommendation:**" line to "Merge it, because all six checks pass and the reviewers' comments are closed." and put the real question in the block as one numbered item: the plain name first ("Merge the session-list fix (pull request 570)?"), a line of background (ccsession, the tool that names and resumes Claude sessions, now heads each list with the repo name; the pull request is open and all six checks pass), the recommendation (merge), then "Yes: I merge it." and "No: it stays open and nothing changes." as two lines. Write that numbered item as plain text, not as a bold heading.
- In the Wrap-up paragraph, keep every pinned prefix ("**Wrap-up** (completed work; non-exempt example): governed solely by the `#### Status and wrap-ups` section above. Except for the sweep chat-summary exception above, the DONE / NEXT table LEADS the response;") and replace only its final sentence "My recommendation ends with one line per possible answer saying what that answer would do." with "My recommendation names the one action and why; when that action needs the user's answer, the question is written in full, with its answer lines, in the open questions block (which the section "Open questions at the end of every reply" governs), and is not repeated here."

Acceptance criteria:
- All four example blockquotes contain "**Open questions for you:**", and in each example everything after that heading belongs to the block: Simple answer, Normal answer and Multi-point reply end with the block reading "None."; in the Wrap-up example only the numbered merge question with its "Yes:" and "No:" lines follows, with no closing sentence. The heading comes after the table (Simple answer, Normal answer), after "**My recommendation:**" (Wrap-up) and after the answer line of the "**2." point (Multi-point reply).
- The text "non-exempt example" appears four times, "| Status | Result |" four times and "| NEXT | None. |" twice in `pragmatic.md`, and "Except for the sweep chat-summary exception above," appears six times.
- `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_sweep_command.py -q` passes (the wrap-up heading order test and the six qualified-site tests still hold).

## Task 3: Allow and require the open questions block in the sweep chat-summary exception of the style

Depends on: Task 1

Edit `src/superclaude/output-styles/pragmatic.md`, the sub-bullet that starts "  - Sweep chat-summary exception. ". Covers brief rule 8. Keep the whole sub-bullet on one line and keep every existing sentence, including the final "nothing else about those rules changes.". Append one sentence at the end of that same sub-bullet: "The open questions block of the section "Open questions at the end of every reply" is still required at the end of that reply, after the counts and the report path, and the recommendations and answer lines inside it are not the advice this exception leaves out."

Do not add, remove or reorder any sub-bullet: the rule stays one primary bullet plus four sub-bullets. Do not change the other three sub-bullets. Do not reuse the phrase that starts "Except for the sweep chat-summary exception above,".

Acceptance criteria:
- The sweep exception sub-bullet ends with the new sentence and still contains "it contains the summary counts and the report path, without a DONE / NEXT table, without the WHAT / WHY / RECOMMENDED ACTION wrapper, without any recommendation or action advice, and without the plain-English gloss of ordinary labels".
- `tests/commands/test_sweep_command.py` tests `test_style_rule_is_one_bullet_with_four_sub_bullets`, `test_style_qualifier_appears_exactly_six_times_and_never_in_the_primary_rule` and every `test_style_carries_common_rule_clause` case pass.

## Phase 2: Sweep skill and user guide

## Task 4: Reword the sweep skill and the user guide so they say the same as the style, and update the two skill pins in tests/commands/test_sweep_command.py

Depends on: Task 3

Edit `src/superclaude/skills/sc-sweep-protocol/SKILL.md`. None of the new text may contain the words stop, retry, release, merge or removal (any case) or the path `src/superclaude/`.

- Step 4 (line 26): replace the clause "the counts and the path alone only for the one exempt reply described below" with "the counts and the path, followed by the open questions block, only for the one exempt reply described below".
- "Exempt reply" paragraph (line 35): replace "and only the summary counts and the report path are printed, when all of these hold:" with "and the summary counts and the report path are printed, followed by the open questions block, when all of these hold:". Both skill pins in `tests/commands/test_sweep_command.py` follow this wording (updated below).
- In the same "Exempt reply" part (the text before "**What establishes the assignment.**"), after the sentence that ends "...not a gloss of a label and not advice.", add: "The open questions block that the output style requires at the end of every reply is still printed after the counts and the report path. It holds the session's own waiting questions, each with its recommendation and answer lines; those are not advice from this skill and not the advice the boundaries of this skill rule out, and the block changes nothing else in this reply."
- Leave the Boundaries line that starts "Recommend anything" unchanged (it is pinned); the new sentence carries the carve-out.

Edit `docs/user-guide/commands.md`: add at the end of the bullet at line 618 (the one that starts "A chat reply that prints the session counts and the report path.") the sentence " The open questions block that every reply ends with is still printed after it.", and change line 626 from "...the coordinator's short chat reply prints the counts and the path alone." to "...the coordinator's short chat reply prints the counts and the path, followed by the open questions block."

Edit `tests/commands/test_sweep_command.py`, the `_COMMON_PINS` list, so the file passes when this task ends:

- In the entry with id "conditions-are-conjunctive" (lines 204-210) change only the skill phrase (the fourth item of the tuple) from "and only the summary counts and the report path are printed, when all of these hold:" to "and the summary counts and the report path are printed, followed by the open questions block, when all of these hold:" (keep the string split across lines as the file does).
- In the entry with id "exempt-reply-is-counts-and-path" (lines 250-255) change only the skill phrase from "only the summary counts and the report path are printed" to "the summary counts and the report path are printed, followed by the open questions block".

Acceptance criteria:
- `grep -n "alone" src/superclaude/skills/sc-sweep-protocol/SKILL.md docs/user-guide/commands.md` shows no line that says the exempt or short chat reply prints the counts and path "alone", and `grep -n "only the summary counts" src/superclaude/skills/sc-sweep-protocol/SKILL.md` prints nothing.
- The skill's "Exempt reply" part contains the new sentence; `uv run pytest tests/commands/test_sweep_command.py -q` passes with the two updated pins, including `test_sweep_skill_has_no_stop_retry_release_merge_removal_advice` and `test_sweep_no_src_superclaude_path`.
- `docs/user-guide/commands.md` lines 618 and 626 both mention the open questions block.

## Phase 3: Tests

## Task 5: Add tests/commands/test_pragmatic_open_asks.py

Depends on: Task 2, Task 3, Task 4

Create `tests/commands/test_pragmatic_open_asks.py` in the shape of `tests/commands/test_pragmatic_plain_english.py`: a module docstring, a `_STYLE` path to `src/superclaude/output-styles/pragmatic.md`, plus paths to `src/superclaude/skills/sc-sweep-protocol/SKILL.md` and `src/superclaude/hooks/scripts/pragmatic-subagent.js`, and pure file-content assertions with no HOME file, network or subprocess. Tests to include:

- The section heading exists once and sits between "#### Status and wrap-ups" and "#### Response templates".
- The section contains each rule by a short stable phrase: the block comes last after the DONE / NEXT table; the heading "Open questions for you"; "None."; "A block that reads"; numbered items and never a table; plain name first then the number; "Quote it."; `.dev/open-asks.md`; "Read the file before every reply."; "A missing file means no question is open."; "Remove an entry only when the user answers it"; "Create the file when you ask the first question"; the parts of a question (background, options, recommendation, "one line per possible answer"); "never committed"; `git rev-parse --git-path info/exclude`; only questions about work this session started or was assigned; "Never use a question tool."; the new-question-one-at-a-time sentence; the precedence phrase "the block still follows it"; and the sentence that a subagent or worker never keeps `.dev/open-asks.md`, returns its questions to its parent and ends with "DECISION NEEDED:".
- The heading does not contain the banned phrase: "**Open questions waiting on you:**" is not in the style, and every occurrence of "waiting on you" in the new section is inside the ban bullet.
- The response-length bullet says the block does not count toward the limit.
- Each of the four response-template examples (cut the "Response templates" section at the four bold template names; the last example ends at the end of its blockquote or at the next "\n## ") contains "**Open questions for you:**", and everything after that heading belongs to the block: in the Simple answer, Normal answer and Multi-point examples the text after the heading is the block reading "None."; in the Wrap-up example only the numbered item with its "Yes:" and "No:" lines follows. The heading comes after the last "| NEXT |" row (Simple answer, Normal answer), after "**My recommendation:**" (Wrap-up) and after the answer line of "**2." (Multi-point). The "Yes:" and "No:" check runs on the text after the block heading.
- The scope sentence in the section binds only the top-level session, and the templates introduction says the block follows the counts and the report path in the exempt reply.
- The sweep exception sub-bullet of the style and the "Exempt reply" part of the skill both carry the block sentence (phrases "is still required at the end of that reply" and "is still printed after the counts and the report path").
- The new section and the whole style file contain no em dash and no en dash (use `chr(0x2014)` and `chr(0x2013)` so the test file itself stays free of them).
- `pragmatic-subagent.js` strips only the frontmatter and injects the whole body: its source contains `source.replace(/^---[\s\S]*?---\s*/, '')` and `additionalContext`, and contains no `slice(` or `split(` call, so the new section reaches subagents without a JS change.

Acceptance criteria:
- `uv run pytest tests/commands/test_pragmatic_open_asks.py -q` passes, and fails if the section heading, the `.dev/open-asks.md` rule, the removal rule, the precedence phrase, the sweep sentence in the style or the skill, or one of the four template blocks is removed or moved above the last body line (confirm at least two of these by a temporary local edit that is reverted before finishing).
- `uv run ruff check tests/commands/test_pragmatic_open_asks.py` and `uv run ruff format --check tests/commands/test_pragmatic_open_asks.py` report nothing to fix.

## Task 6: Update and extend the pins in tests/commands/test_sweep_command.py

Depends on: Task 3, Task 4

Edit `tests/commands/test_sweep_command.py`, the `_COMMON_PINS` list.

- Add one new entry after the "exempt-reply-precedence-for-that-one-reply" entry, in the existing tuple form (id, part, style phrase, skill phrase): id "open-questions-block-still-printed-in-the-exempt-reply", part "exception", style phrase "is still required at the end of that reply, after the counts and the report path", skill phrase "is still printed after the counts and the report path".

Acceptance criteria:
- `uv run pytest tests/commands/test_sweep_command.py -q` passes with the new pin in both `test_style_carries_common_rule_clause` and `test_skill_carries_common_rule_clause`, and the new pin fails if either new sentence is removed.

## Phase 4: Changelog and full verification

## Task 7: Add the CHANGELOG entry and run the full set of checks

Depends on: Task 5, Task 6

Edit `CHANGELOG.md`: add one subsection at the top of "## [Unreleased]" (above the first existing "###" entry), titled "### Pragmatic output style: every reply ends with the open questions block". Write two or three short bullets in plain English: what the rule does (every top-level reply ends with every question still open, each complete on its own, "None." when empty); where it is kept (`.dev/open-asks.md` at the repository root, never committed, kept out of git through `git rev-parse --git-path info/exclude`); the sweep exception change (the block is still required in the coordinator's `/sc:sweep` reply) and that subagents and workers return their questions to their parent. Mention the new test file `tests/commands/test_pragmatic_open_asks.py`. Add that the installed copy under `~/.claude/output-styles/` is refreshed by `superclaude update` or `superclaude install --force`, not by a plain `superclaude install` (which keeps an existing file) and not by `make sync-dev`.

Acceptance criteria:
- The `[Unreleased]` section starts with the new subsection, it names `src/superclaude/output-styles/pragmatic.md`, and it names `superclaude update` or `superclaude install --force` as the way to refresh the installed style.
- `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_pragmatic_open_asks.py tests/commands/test_sweep_command.py tests/skills tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py -q` passes; if any test fails, the failure and its output are reported and a failure unrelated to the six edited files is reported, not fixed.
- `make sync-dev` then `make verify-sync` both exit 0, and `make lint` reports no issue in the files this plan touched.
- `git diff --name-only HEAD` lists only these paths: `src/superclaude/output-styles/pragmatic.md`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/commands/test_sweep_command.py` and paths under `.dev/tasks/` (the plan packages, which are always staged), and `git status --short` shows untracked paths only under `.dev/` plus `tests/commands/test_pragmatic_open_asks.py`; `git diff --name-only HEAD -- .claude` prints nothing and no new `.claude/` path is staged.
