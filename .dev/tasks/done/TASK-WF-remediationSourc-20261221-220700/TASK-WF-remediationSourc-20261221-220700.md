---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261221-220700
version: "1"
priority: Medium
created_date: "2026-12-21"
---

# Correct the billing wording and the failing-case tests of the private-repo protection decision record (issue 1367)

Source: ./source.md
Goal: The record `docs/developer-guide/private-repo-protection-decision.md` no longer reads as if using the owner's account checked billing, `tests/docs/test_private_repo_protection_decision.py` holds a named failing case for each of the nine rules its plan claims fail when broken, and the two review notes that are not defects are written down with their reasons.

## Constraints

- The accepted decision (option C: no branch protection, nothing bought, moved or applied) stays unchanged. The record keeps its not-authorized sentence (record line 136) and its staleness line (record line 138) byte for byte, because the test pins them.
- Name no private or sibling repository in any file. Keep every `ASSUMPTION` and `UNVERIFIED` marker. Do not edit `.markdownlint.json`.
- Change only the two files named in Tasks 1 to 3 and the one evidence file named in Task 4. Do not touch `.claude/`.
- The new test cases are predictions from hand-tracing. If one fails on its first run, correct the case (its input or its `match=` text), never weaken the rule it tests.

## Phase 1: Reword the billing paragraph

## Task 1: Replace the billing-check paragraph in both revisions of the record

Edit `docs/developer-guide/private-repo-protection-decision.md`. The paragraph that starts "The values of F1, F2, F3, F6 and F10 were read on 2026-12-11" occurs twice, in revision 1 at line 51 and in revision 2 at line 186 (revision 2 continues with two more sentences that stay). Replace the exact old text with the exact new text given under "Files to change", item 1, of `./source.md` (replace both occurrences with one replace-all, since the old text is identical). This addresses note 2: the new wording keeps three things apart (access through the owner's account, a billing check, approval to change a setting) and states that only the filled-seat count of F3 was read.

Acceptance criteria:
- The phrase "This is how REQ-20" no longer occurs in the record, and the new sentence "Using that account is access, not a billing check and not an approval to change any setting" occurs exactly twice (a search of the page shows both).
- Revision 2's trailing sentences "Option C needs neither of those two facts. No fact was refreshed for revision 2, so every label below is as of 2026-12-11." are still present on the same physical line, immediately after the new text (record line 186); the line is not split.
- A `git diff` of the record shows only those two paragraph lines changed; record lines 136 and 138, every `ASSUMPTION` marker (lines 43, 44, 172, 173), every `UNVERIFIED` marker, option C and the two markdownlint comments (lines 132 and 263) are untouched.
- `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` still passes, including `test_every_figure_carries_a_label`, `test_every_id_is_defined_by_a_table_row` and `test_no_owner_is_an_assumed_agent`, which read this paragraph.
- `npx markdownlint-cli@0.38.0 docs/developer-guide/private-repo-protection-decision.md` exits 0 (the version pinned at `.pre-commit-config.yaml` lines 87 to 91).

## Phase 2: Give the staleness rule a message

## Task 2: Add a message to the staleness assertion in the test

Edit `tests/docs/test_private_repo_protection_decision.py`, function `check_staleness` (line 108, assertion at line 110). Add the message `"the staleness line does not follow the sentence"` to the second assertion, exactly as given under "Files to change", item 2(a), of `./source.md`. Callers of `check_staleness` are `_run_rules` (line 231), `test_staleness_line_follows_the_sentence` (line 181) and, through `_run_rules`, `test_rules_on_strings` (line 253); none of them changes behaviour, because only the failure text is added.

Acceptance criteria:
- `check_staleness` has two assertions, the second carrying the message "the staleness line does not follow the sentence", and no other line of the function changes.
- `test_staleness_line_follows_the_sentence`, `test_rules_on_strings` and the other existing tests still pass: `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` reports 24 passed at this point.

## Phase 3: Add the failing-case tests

## Task 3: Add one parametrized failing-case test covering the nine rules

Depends on: Task 2

Edit `tests/docs/test_private_repo_protection_decision.py`: insert the code block given under "Files to change", item 2(b), of `./source.md` after `test_rules_on_strings` (which ends at line 258) and before `_FIGURE` (line 261). It defines the helpers `_on_block`, `_without` and `_headings`, the constants `_DEP`, `_BODY`, `_NO_SENTENCE`, `_KEYS`, the table `_BROKEN` with 26 cases and the test `test_each_rule_fails_when_its_input_is_broken`. It uses the existing `_record`, `_latest_block`, `_SENTENCE`, `_STALENESS`, `_SECTIONS`, `_CONFIRMED_LINES` and the nine rule functions `check_paired`, `check_sentence`, `check_staleness`, `check_status`, `check_decision`, `check_confirmed_lines`, `check_open_route`, `check_dependencies`, `check_section_order`. The case ids start with the rule name: paired (5 cases), sentence (2), staleness (2), status (3), decision (2), confirmed-lines (5), open-route (1), dependencies (4), section-order (2). After inserting, run `uv run ruff format tests/docs/test_private_repo_protection_decision.py` (this one file only) and keep the cases' meaning unchanged. This addresses note 4.

Acceptance criteria:
- `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` passes, with 50 tests (the 24 existing plus 26 new ids); a listing with `-k test_each_rule_fails_when_its_input_is_broken --collect-only -q` shows 26 ids covering the nine rules, with the per-rule counts 5, 2, 2, 3, 2, 5, 1, 4, 2 (paired, sentence, staleness, status, decision, confirmed-lines, open-route, dependencies, section-order).
- Each new case passes because its rule raises `AssertionError` with the case's `match=` text on the broken input: `check_paired` is called on the raw text and the other eight rules on `_latest_block(text)`.
- `uv run ruff check tests/docs/test_private_repo_protection_decision.py` passes and `uv run ruff format --check tests/docs/test_private_repo_protection_decision.py` reports the file already formatted.
- A `git diff` of the test file shows the Task 2 message and the inserted block only; the existing tests and constants are unchanged, and the inserted block names no repository (the pinned sentence already in the test file is left as it is).

## Phase 4: Write down the two notes that are not defects

## Task 4: Write the not-a-defect findings for notes 1 and 3

Create `./artifacts/notes-1-and-3-not-defects.md` in this package. It states, for each of the two notes, the verdict "not a defect", the reason and the evidence, taken from the "Summary" section of `./source.md` and from the troubleshoot evidence it cites: note 1 (assumption markers): the first draft (commit 29619e1b3) had none, commit 49f944d2e (pull request 1343, merged 2026-12-14, before issue 1367 opened) added `ASSUMPTION:` to rows A and B of both revisions (record lines 43, 44, 172, 173), and row C needs none because each of its cells is labelled inference, cites F8 or F11, or is a paraphrase; note 3 (markdownlint and a second revision block): the pinned linter v0.38.0 passes the current page, the same page without its two MD024 comments fails with MD024 on the repeated headings, an unbracketed third block fails, and the same block between the disable and enable comments passes, so the page's local bracket is what makes it work and `.markdownlint.json` stays. Add a short "For the pull request body" paragraph of two to four sentences that a pull request description can reuse, and one line noting that CI does not run the Markdown linter (only the local pre-commit hook does), as a follow-up and not a change here. The ledger line for Task 4 (the package's `progress.md`) cites the lines of `./artifacts/notes-1-and-3-not-defects.md` that hold the verdict and reason of each note, and the "For the pull request body" paragraph of that file is the text the submit step puts in the pull request description (R1:M3).

Acceptance criteria:
- `./artifacts/notes-1-and-3-not-defects.md` exists, has one section per note with the headings "Note 1" and "Note 3", and each section holds a verdict, a reason and at least two pieces of evidence (a commit id, a record line number, or a linter result).
- The file names no repository other than the three the record itself names, and does not use the words fix, fixes, fixed, close, closes, closed, resolve, resolves or resolved in connection with issue 1367.
- The file contains the "For the pull request body" paragraph and the CI follow-up line, and that paragraph says both hand-offs: the ledger line cites the file's verdict and reason lines, and the paragraph is the pull request description text (R1:M3).
