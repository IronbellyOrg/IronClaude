---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-remediationSourc-20261218-082959
version: "1"
priority: Medium
created_date: "2026-12-18"
---

# Keep release prep from repeating the pull request tool's ready command (issue 1448)

Source: ./source.md
Goal: When pr-submit leaves the prep pull request a held draft, release prep says so in plain words with the reason and names no command, flag or snippet that pr-submit printed; the skill and the command both carry that boundary, and text tests pin it.

## Constraints

- Change only src/superclaude/skills/sc-release-prep-protocol/SKILL.md, src/superclaude/commands/release-prep.md and tests/skills/test_release_prep_ends_at_open_pr.py; do not change pr-submit, scripts/release_prep.py or any docs page.
- Add text only. These sentences stay word for word because tests pin them: the Wave 3 stop sentence (it starts "Prep ends when its one pull request is open, green and clean" and sits on the Wave 3 line of SKILL.md), the Will Not bullet that ends "(for the docs or for anything after the merge)" in both SKILL.md and release-prep.md, and the PREP_PR_OPEN row of the Error handling table.
- The skill text must not contain the strings gh pr, gh api, integration or master, any em dash or en dash, or a new backticked slash command in its Waves section. The skill's Will Not Do bullets and the command's Will Not bullets must stay equal and in the same order.
- Take the inserted wording from ./source.md ("Exact text to add") without rewording it.

## Phase 1: Pin the boundary with tests that fail on today's text

## Task 1: Add four text-test cases for the held-draft boundary to tests/skills/test_release_prep_ends_at_open_pr.py

Add a new section after the last test of the section "release prep: no run after the merge" (the test named test_the_prep_command_says_prep_is_not_run_after_the_merge) and before the section comment "release testing: the moved check". Use the module's existing constants PREP_SKILL and PREP_COMMAND and its existing helper _flat, and add small local helpers that cut a file's text between two markers and collapse whitespace (the same idea as _flat). Check short phrases only, with plain ASCII apostrophes, and check each location on its own.

The first case cuts the skill text from the line that holds "**Wave 3, pull request.**" up to the heading "## Return contract" (the phrase "Read back only" also appears in the Wave 2 line about the docs update, so the cut must start at Wave 3). It asserts the cut holds: Read back only `status`, `merge_guard` and `merge_guard_live`; no command, flag or snippet it printed is repeated, copied or rebuilt; The pull request is still a draft that pr-submit holds; and The pull request may still be a draft.

The second case cuts the skill from "## Return contract" up to "## Error handling" and asserts it holds: takes its words from this skill, the script's last line and the three fields Wave 3 names, never from the rest of the pr-submit report; a held draft; and the pull request sentence is the one Wave 3 gives, and no command, flag or snippet is written.

The third case checks the skill's "## Will Not Do" section and the command's "**Will Not:**" block (up to "## Activation"), each on its own, for the bullet text "Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does." It also asserts that the command's "## Outputs" section (up to "## Boundaries") holds "No sentence repeats a command that pr-submit printed; a held draft is said in words."

The fourth case is a regression pin, named and commented as such: neither the skill nor the command contains the strings pr ready, --merge-guard or --resume. Before adding it, search both files for each string; if one is present today, leave that string out of the case and say so in the case's comment.

Reword the sentence "Every case failed on the text before the change." in the module docstring (lines 5 and 6) so that it no longer claims that for the regression pin, for example by saying every case except the pin named in the issue 1448 section failed before the change.

Acceptance criteria:
- The four cases exist in tests/skills/test_release_prep_ends_at_open_pr.py with the phrases above, and the module docstring no longer says that every case failed before the change.
- Run on the unchanged skill and command text with uv run pytest tests/skills/test_release_prep_ends_at_open_pr.py -v, cases one to three fail, case four passes and every older case in the file passes; the output is saved to ./artifacts/t1-red.log.
- uv run ruff check and uv run ruff format --check pass for tests/skills/test_release_prep_ends_at_open_pr.py.
- Only tests/skills/test_release_prep_ends_at_open_pr.py changes in this task.

## Phase 2: Add the boundary text to the skill and the command

## Task 2: Add the Wave 3 read-back sub-bullet to src/superclaude/skills/sc-release-prep-protocol/SKILL.md

Depends on: Task 1

Insert one sub-bullet after the Wave 3 line (the line that starts "4. **Wave 3, pull request.**") and before its "Exit:" bullet, indented like the Exit bullet and starting with a dash and a space. Its text, word for word from ./source.md: Read back only `status`, `merge_guard` and `merge_guard_live` from the pr-submit result, and nothing else of its report: no command, flag or snippet it printed is repeated, copied or rebuilt, whatever its report tells a reader to do. With `merge_guard` `held`, the sentence about the pull request is: "The pull request is still a draft that pr-submit holds (<why, from `status`, in a few plain words>); the owner decides when to make it ready for review and merges it by hand." With any other value except `released`, or none, it is: "The pull request may still be a draft (<why, or that its draft state was not reported>); the owner checks it in GitHub before the hand merge." When `merge_guard_live` disagrees with `merge_guard`, it says what `merge_guard_live` says.

Do not touch the Wave 3 line itself: the test test_the_prep_skill_ends_at_the_open_clean_pull_request_and_prints_no_command reads that line and the next one and needs the stop sentence on the Wave 3 line.

Acceptance criteria:
- The sub-bullet is in src/superclaude/skills/sc-release-prep-protocol/SKILL.md between the Wave 3 line and its Exit bullet with the exact text above, and the Wave 3 line is unchanged.
- Case one of the new tests in tests/skills/test_release_prep_ends_at_open_pr.py passes, and test_the_prep_skill_ends_at_the_open_clean_pull_request_and_prints_no_command still passes.
- tests/skills/test_release_prep_protocol.py still passes (no gh pr, integration or master, no dash, no new backticked slash command in the Waves section).
- Start state: none, launch path unchanged: src/superclaude/commands/release-prep.md:74

## Task 3: Add the Return contract paragraph to src/superclaude/skills/sc-release-prep-protocol/SKILL.md

Depends on: Task 2

Add one new paragraph directly after the existing Return contract paragraph (the one that starts "One line, printed last") and before the heading "## Error handling", separated by blank lines. Its text, word for word from ./source.md: Every sentence about the pull request takes its words from this skill, the script's last line and the three fields Wave 3 names, never from the rest of the pr-submit report. When pr-submit left the pull request a held draft, or did not release it, the pull request sentence is the one Wave 3 gives, and no command, flag or snippet is written. The limit of three sentences and the unchanged result line stay as they are.

The paragraph must name no E- code and hold no backticked RELEASE_PREP STOPPED template, because tests/skills/test_release_prep_recovery.py reads the Return contract section: its first STOPPED template must stay in the existing paragraph, the section names either no E- code or every code of the table, and it keeps the word "table".

Acceptance criteria:
- The paragraph is in the Return contract section of src/superclaude/skills/sc-release-prep-protocol/SKILL.md after the existing paragraph and before "## Error handling", with the exact text above, and the existing Return contract paragraph is unchanged.
- Case two of the new tests in tests/skills/test_release_prep_ends_at_open_pr.py passes.
- tests/skills/test_release_prep_recovery.py still passes, including test_the_stopped_line_of_the_skill_matches_the_script_shape_for_every_code.
- Start state: none, launch path unchanged: src/superclaude/commands/release-prep.md:74

## Task 4: Add the Will Not bullet to the skill and the command and the Outputs sentence to src/superclaude/commands/release-prep.md

Depends on: Task 3

Add the same bullet as the last bullet of the "## Will Not Do" section of src/superclaude/skills/sc-release-prep-protocol/SKILL.md and as the last bullet of the "**Will Not:**" list in the Boundaries section of src/superclaude/commands/release-prep.md, identical in both files and in the same position, because tests/commands/test_release_prep_command.py compares the two bullet lists in order. The bullet text, word for word from ./source.md: Repeat, in any sentence or in the `next:` field, a command, flag or snippet that pr-submit or another skill printed, or build one from its text; say in words what the owner does. Do not reword the existing bullet that ends "(for the docs or for anything after the merge)" and do not use the word post-release in the new bullet.

In src/superclaude/commands/release-prep.md also append this sentence to the end of the "Outputs" paragraph that ends with the three-sentence limit (the paragraph that begins "One line, printed last and also after a stop"): No sentence repeats a command that pr-submit printed; a held draft is said in words.

Acceptance criteria:
- The bullet is the last bullet of the Will Not Do section in SKILL.md and of the Will Not list in release-prep.md, with the exact text above in both files, and the older Will Not bullets are unchanged; the Outputs sentence ends the Outputs paragraph in release-prep.md.
- Case three of the new tests in tests/skills/test_release_prep_ends_at_open_pr.py passes, and all four new cases and every older case in that file pass.
- These files pass together: tests/skills/test_release_prep_protocol.py, tests/skills/test_release_prep_ends_at_open_pr.py, tests/skills/test_release_prep_runs_post_release.py, tests/skills/test_release_prep_recovery.py, tests/commands/test_release_prep_command.py, tests/docs/test_release_procedure.py, tests/release_prep/test_parity.py and tests/skills/test_worker_contract.py.
- make sync-dev and make verify-sync pass and make lint passes; no file under .claude/ is staged.
- git diff shows changes only in src/superclaude/skills/sc-release-prep-protocol/SKILL.md, src/superclaude/commands/release-prep.md and tests/skills/test_release_prep_ends_at_open_pr.py (plus the task package files).
- Start state: none, launch path unchanged: src/superclaude/commands/release-prep.md:74
