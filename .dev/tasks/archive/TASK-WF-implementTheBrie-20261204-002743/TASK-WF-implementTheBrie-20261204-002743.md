---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementTheBrie-20261204-002743
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Add the open-questions rule to the Pragmatic output style

Source: ./source.md
Goal: Every top-level session ends every reply with a complete "open questions" block, backed by a live list in `.dev/open-asks.md` that is never committed, through the shipped style `src/superclaude/output-styles/pragmatic.md`, with the sweep reply, the response templates, the tests, the sweep skill, the user guide and the changelog all agreeing.

## Constraints

- Edit only the source copies named in the tasks. Never edit the installed `~/.claude/output-styles/pragmatic.md`, and never stage anything under `.claude/` (it is gitignored sync output of `src/`).
- `src/superclaude/hooks/scripts/pragmatic-subagent.js` is not edited: it strips the frontmatter and injects the whole style body, so the subagent rule written in the style reaches subagents as is.
- The style rule "EVERY response includes a DONE / NEXT table." stays exactly one primary bullet followed by exactly four sub-bullets, and every phrase pinned in `tests/commands/test_sweep_command.py` stays in place. The counts that file pins stay true: "non-exempt example" four times, "| Status | Result |" four times, "| NEXT | None. |" twice.
- No em dash and no en dash anywhere in the style text. The sweep skill must not contain the words stop, retry, release, merge or removal (a test bans them).
- Chosen form for an empty list: the block is always printed and reads "None." (the brief lets the author pick; this plan picks "always present").
- Chosen rule for the file: `.dev/open-asks.md` is never committed. It is kept out of git by adding one line to the file that `git rev-parse --git-path info/exclude` prints, not by editing `.gitignore`. `.dev/tasks/` stays staged as the owner rule says; this file is a different path.
- This plan does not commit, push or open the pull request. The session does that after the plan is implemented.

## Phase 1: Style text in pragmatic.md

## Task 1: Add the "Open questions at the end of every reply" section to pragmatic.md

Edit `src/superclaude/output-styles/pragmatic.md`. Covers the brief rules 1 to 7 and 9 (every reply ends with the block; each question complete on its own; never point elsewhere; the list kept on disk in `.dev/open-asks.md`; only own work; ask in plain chat; fits the existing one-question and no-table rules; subagents and workers return questions to their parent).

Insert a new level-4 section between the end of "#### Status and wrap-ups" (its last bullet starts "Report state as verified facts from disk") and the line "#### Response templates". Heading: "#### Open questions at the end of every reply". Write short rules in the style's own plain voice, as bullets, in this order (adjust wording only to keep each rule short):

- Every reply ends with the open questions block, as its last part, after the DONE / NEXT table. This holds for a one-line answer, a status report, a reply about something else and an item the user discussed minutes ago. The block does not count toward the response-length limits.
- The block has the heading "**Open questions waiting on you:**". When nothing is waiting it is still printed and reads "None." so a missing block shows the list was not checked.
- List every open question as its own numbered item, never in a table. Each item stands alone: what the thing is in plain words (the plain name first, then the issue or pull request number, never the number alone), the background in a line or two, the options, your recommendation, and one line per possible answer saying what that answer does ("Yes: ..." and "No: ...").
- Never point elsewhere: no "see my earlier message", no "waiting on you", no "your answers to the five questions", and never ask the user to read a terminal, a log or a file to find what is needed. Quote it.
- Keep the list on disk in `.dev/open-asks.md` at the repository root (the folder `git rev-parse --show-toplevel` prints), so it survives a crash or a context summary. Create the file when you ask the first question and write the entry when you first ask it. Read the file before every reply. Remove an entry only when the user answers it or says it has been handed to someone else, and then drop it for good.
- The file is never committed, because it is live working state. When you create it, add the line `.dev/open-asks.md` to the file that `git rev-parse --git-path info/exclude` prints (git's local ignore list, shared by every worktree of the repository and never committed). Do not stage it and do not edit `.gitignore` for it.
- List only questions about work this session started or was assigned. Never list another session's items.
- Ask in plain chat. Never use a question tool.
- A new question is still asked one at a time: it is the one new item of the block and the body of the reply does not repeat it. The block re-lists the questions already asked, each as its own numbered item.
- This section binds the top-level session that talks to the user. A subagent or worker never keeps `.dev/open-asks.md` and does not end its reply with the block. It returns its questions to its parent, each written to stand alone, and the parent lists them while the parent owns that work.

Also in the same file, in the response-length bullet that starts "A simple answer must be 1-3 sentences.", keep the sentence "The required DONE / NEXT table does not count toward this limit." unchanged and add directly after it: "The open questions block does not count toward this limit either."

Acceptance criteria:
- `pragmatic.md` contains the heading "#### Open questions at the end of every reply" exactly once, after "#### Status and wrap-ups" and before "#### Response templates", and the section holds every rule above, including the literal strings `.dev/open-asks.md`, `git rev-parse --git-path info/exclude`, "None." and "Never use a question tool".
- The response-length bullet still contains "The required DONE / NEXT table does not count toward this limit." and now also says the open questions block does not count.
- `grep -nP '[\x{2013}\x{2014}]' src/superclaude/output-styles/pragmatic.md` prints nothing (no em or en dash).
- `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_sweep_command.py -q` still passes after this task (the new section sits outside the lines those tests slice, except that "#### Decision requests" must still end at "#### Status and wrap-ups").

## Task 2: Show the open questions block in the response templates and their four examples

Depends on: Task 1

Edit `src/superclaude/output-styles/pragmatic.md`, section "#### Response templates". Covers the brief rule 10 and the "None" form of rule 1.

- In the introduction paragraph, keep the existing text up to and including "The templates and examples below are for non-exempt replies." unchanged, and add after it: "Every template, and the exempt sweep reply, also ends with the open questions block after the table; an empty block reads "None."."
- Add the block to each of the four example blockquotes, after the table and after the last body line, using the heading "**Open questions waiting on you:**". Simple answer, Normal answer and Multi-point reply examples show the form "None." (keep their existing tables unchanged, so the counts of "| Status | Result |" and "| NEXT | None. |" do not change).
- Wrap-up example: keep the table and the five headings unchanged, but change the "**My recommendation:**" line to "Merge it, because all six checks pass and the reviewers' comments are closed." and put the real question in the block as one numbered item: the plain name first ("Merge the session-list fix (pull request 570)?"), a line of background (ccsession, the tool that names and resumes Claude sessions, now heads each list with the repo name; the pull request is open and all six checks pass), the recommendation (merge), then "Yes: I merge it." and "No: it stays open and nothing changes." as two lines.
- In the Wrap-up paragraph, keep every pinned prefix ("**Wrap-up** (completed work; non-exempt example): governed solely by the `#### Status and wrap-ups` section above. Except for the sweep chat-summary exception above, the DONE / NEXT table LEADS the response;") and replace only its final sentence "My recommendation ends with one line per possible answer saying what that answer would do." with "My recommendation names the one action and why; when that action needs the user's answer, the question is written in full, with its answer lines, in the open questions block and is not repeated here."

Acceptance criteria:
- All four example blockquotes ("Simple answer", "Normal answer", "Wrap-up", "Multi-point reply") contain "**Open questions waiting on you:**" after their table, and the Wrap-up example's block holds the numbered merge question with "Yes:" and "No:" lines.
- The text "non-exempt example" appears four times, "| Status | Result |" four times and "| NEXT | None. |" twice in `pragmatic.md`.
- `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_sweep_command.py -q` passes (the wrap-up heading order test and the six qualified-site tests still hold).

## Task 3: Allow and require the open questions block in the sweep chat-summary exception of the style

Depends on: Task 1

Edit `src/superclaude/output-styles/pragmatic.md`, the sub-bullet that starts "  - Sweep chat-summary exception. ". Covers the brief rule 8. Keep the whole sub-bullet on one line and keep every existing sentence, including the final "nothing else about those rules changes.". Append one sentence at the end of that same sub-bullet: "The open questions block of the section "Open questions at the end of every reply" is still required at the end of that reply, after the counts and the report path, and the recommendations and answer lines inside it are not the advice this exception leaves out."

Do not add, remove or reorder any sub-bullet: the rule stays one primary bullet plus four sub-bullets (the exception, "What establishes the assignment.", "What stays ordinary." and "Scope."). Do not change the other three sub-bullets.

Acceptance criteria:
- The sweep exception sub-bullet ends with the new sentence and still contains "it contains the summary counts and the report path, without a DONE / NEXT table, without the WHAT / WHY / RECOMMENDED ACTION wrapper, without any recommendation or action advice, and without the plain-English gloss of ordinary labels".
- `tests/commands/test_sweep_command.py` tests `test_style_rule_is_one_bullet_with_four_sub_bullets` and `test_style_carries_common_rule_clause` all pass.

## Phase 2: Sweep skill and user guide

## Task 4: Mirror the open questions sentence in the sweep skill and the user guide

Depends on: Task 3

Edit `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, section "## Final reply", in the "**Exempt reply.**" paragraph group (the text before "**What establishes the assignment.**"). After the sentence that ends "...not a gloss of a label and not advice." add a new sentence: "The open questions block that the output style requires at the end of every reply is still printed after the counts and the report path. It is the session's own list of questions waiting on the person, not advice from this skill, and it changes nothing else in this reply." The new text must not contain the words stop, retry, release, merge or removal (any case).

Edit `docs/user-guide/commands.md`, the bullet at line 618 that starts "A chat reply that prints the session counts and the report path." Add at its end: " The open questions block that every reply ends with is still printed after it."

Acceptance criteria:
- The skill's "Exempt reply" part contains the new sentence; `uv run pytest tests/commands/test_sweep_command.py -q` passes, including `test_sweep_skill_has_no_stop_retry_release_merge_removal_advice` and every common-clause test for the "exception" part.
- `docs/user-guide/commands.md` line 618 mentions the open questions block.
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md` contains no `src/superclaude/` path (a test bans it).

## Phase 3: Tests

## Task 5: Add tests/commands/test_pragmatic_open_asks.py

Depends on: Task 2, Task 3, Task 4

Create `tests/commands/test_pragmatic_open_asks.py` in the shape of `tests/commands/test_pragmatic_plain_english.py`: a module docstring, a `_STYLE` path to `src/superclaude/output-styles/pragmatic.md`, plus paths to `src/superclaude/skills/sc-sweep-protocol/SKILL.md` and `src/superclaude/hooks/scripts/pragmatic-subagent.js`, and pure file-content assertions with no HOME file, network or subprocess. Tests to include:

- The section heading exists once and sits between "#### Status and wrap-ups" and "#### Response templates".
- The section contains each required rule by a short stable phrase: the block comes last after the DONE / NEXT table; the heading "Open questions waiting on you"; "None."; numbered items and never a table; plain name first then the number; "Quote it."; `.dev/open-asks.md`; "Read the file before every reply."; "never committed"; `git rev-parse --git-path info/exclude`; only questions about work this session started or was assigned; "Never use a question tool."; the new-question-one-at-a-time sentence; and the subagent sentence that says a subagent or worker never keeps `.dev/open-asks.md` and returns its questions to its parent.
- The response-length bullet says the block does not count toward the limit.
- Each of the four response-template examples (split the "Response templates" section at the bold template names) contains the block heading after its table (compare the index of "| NEXT |" with the index of "**Open questions waiting on you:**"); the Wrap-up example's block contains "Yes:" and "No:".
- The sweep exception sub-bullet of the style and the "Exempt reply" part of the skill both carry the block sentence (phrases "is still required at the end of that reply" and "is still printed after the counts and the report path").
- The new section and the whole style file contain no em dash and no en dash (use the characters through `chr(0x2014)` and `chr(0x2013)` so the test file itself stays free of them).
- `pragmatic-subagent.js` strips only the frontmatter and injects the whole body: its source contains `source.replace(/^---[\s\S]*?---\s*/, '')` and `additionalContext`, and contains no `slice(` or `split(` call, so the new section reaches subagents without a JS change.

Acceptance criteria:
- `uv run pytest tests/commands/test_pragmatic_open_asks.py -q` passes, and fails if the section heading, the `.dev/open-asks.md` rule, the sweep sentence in the style or the skill, or one of the four template blocks is removed (confirm at least one of these by a temporary local edit that is reverted before finishing).
- `uv run ruff check tests/commands/test_pragmatic_open_asks.py` and `uv run ruff format --check tests/commands/test_pragmatic_open_asks.py` report nothing to fix.

## Task 6: Pin the sweep sentence in tests/commands/test_sweep_command.py

Depends on: Task 3, Task 4

Edit `tests/commands/test_sweep_command.py`. In the `_COMMON_PINS` list, add one entry in the existing tuple form (id, part, style phrase, skill phrase): id "open-questions-block-still-printed-in-the-exempt-reply", part "exception", style phrase "is still required at the end of that reply, after the counts and the report path", skill phrase "is still printed after the counts and the report path". Add it after the "exempt-reply-precedence-for-that-one-reply" entry. Change nothing else in the file: the counts it pins and the six qualified sites stay as they are.

Acceptance criteria:
- `uv run pytest tests/commands/test_sweep_command.py -q` passes with the new pin in both `test_style_carries_common_rule_clause` and `test_skill_carries_common_rule_clause`, and the pin fails if either new sentence is removed.

## Phase 4: Changelog and full verification

## Task 7: Add the CHANGELOG entry and run the full set of checks

Depends on: Task 5, Task 6

Edit `CHANGELOG.md`: add one subsection at the top of "## [Unreleased]" (above the first existing "###" entry), titled "### Pragmatic output style: every reply ends with the open questions block". Write two or three short bullets in plain English: what the rule does (every top-level reply ends with every question still waiting, each complete on its own, "None." when empty); where it is kept (`.dev/open-asks.md` at the repository root, never committed, kept out of git through `git rev-parse --git-path info/exclude`); the sweep exception change (the block is still required in the coordinator's `/sc:sweep` reply) and that subagents and workers return their questions to their parent. Mention the new test file `tests/commands/test_pragmatic_open_asks.py`. Add that the installed copy under `~/.claude/output-styles/` is refreshed by a new install, not by `make sync-dev`.

Acceptance criteria:
- The `[Unreleased]` section starts with the new subsection and it names `src/superclaude/output-styles/pragmatic.md`.
- `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_pragmatic_open_asks.py tests/commands/test_sweep_command.py tests/skills tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py -q` passes with no new failure compared with `origin/integration` (a failure that also fails on a clean `origin/integration` checkout is reported, not fixed).
- `make sync-dev` then `make verify-sync` both exit 0, and `make lint` reports no issue in the files this plan touched.
- `git status --short` lists only these paths: `src/superclaude/output-styles/pragmatic.md`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/commands/test_pragmatic_open_asks.py`, `tests/commands/test_sweep_command.py` and the `.dev/tasks/` package of this plan (no path under `.claude/` is staged or listed as tracked).
