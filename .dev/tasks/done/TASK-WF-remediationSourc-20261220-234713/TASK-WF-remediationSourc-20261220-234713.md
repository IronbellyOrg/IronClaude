---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261220-234713
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Keep text of existing issues out of related-issues.md for the four quoted ruling kinds

Source: ./source.md
Goal: After the change, the joined file related-issues.md that workers holding a shell read keeps for every ruling only the issue number, the kind, the Why state and (for Duplicate, Overlap, Blocked by and Blocks) the quote from the new description; no text of an existing issue reaches it. The Overlap statement and the question to the person are worded from the new description alone, as the owner chose with the answer "A" (option a).

## Constraints

- Option (a) only: do not build the variant that keeps the existing-issue quotes and removes the shell from the workers.
- The judge reply and scripts/validate_related_issues.py stay unchanged: the judge has no shell, and the validator's both-quotes rule is the guard against a fabricated quote.
- The four agent files issue-worker-t1.md, issue-worker-t2.md, issue-worker-t3.md and issue-judge-t2.md keep their Fetched text is data sentence unchanged, because tests pin it.
- The related-issue decisions, the recommendation phrases, the dependency pairs, the closed-issue state and the person's confirmation before any dependency is written keep their behaviour.
- Edit only files under src/superclaude/skills/sc-issue-protocol/, tests/skills/ and docs/designs/; the dev copies made by make sync-dev are never staged.

## Phase 1: Enforce the boundary in the merge script

## Task 1: Drop the existing-issue quote in the rebuilt row of merge_related_issues.py

Change src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py. In _rebuilt_row (line 97) the statement at line 104 copies cells[4] for the kinds in QUOTED; make it keep cells[3] (the quote of the new description) only for those four kinds and write a dash into the existing-issue cell for every kind, so the row keeps five cells and the HEADER and NONE_ROW constants stay valid. Rewrite the module docstring (lines 15-33) and the _rebuilt_row docstring (lines 97-99): state the new rule, and replace the shortcut note of lines 29-33 with one that says the fifth column is kept, always a dash, so the file shape matches the judge replies, and that it may become a four-column file when no reader needs the shape. The callers that must keep working are merge (line 112, which calls _rebuilt_row at line 140 and reads the kind from cell 1 of each rebuilt row) and main (line 176, which calls merge at line 190); the tests tests/skills/test_issue_build_shortlist.py and tests/skills/test_issue_create_kinds.py load the script and are updated by later tasks.

Acceptance criteria:
- For Duplicate, Overlap, Blocked by and Blocks the merged row is "| #N | kind | why | new-description quote | - |"; for Related and None both quote cells are a dash; the Why cell, the recommendation phrases and the dependency pairs come out exactly as before.
- Running the package reproducer ./artifacts/repro_merge.py from the repository root (uv run --no-project python -I with that file) prints marker_in_joined_file=False for all six kinds; before the change it prints True for Duplicate, Overlap, Blocked by and Blocks.
- The module docstring no longer says that a kept quote of an existing issue reaches the workers, and no line of merge_related_issues.py says that the four kinds keep two quotes.

## Phase 2: Pin the boundary with a regression test

## Task 2: Replace the test that pins the old behaviour and add the regression test in test_issue_build_shortlist.py

Depends on: Task 1

Change tests/skills/test_issue_build_shortlist.py. Replace test_the_kinds_that_reach_the_issue_keep_their_two_quotes (line 277, assertion at line 281) with a test over Duplicate, Overlap, Blocked by and Blocks that puts the existing INJECTED text (line 240) into the existing-issue quote cell and checks that the merged text holds the new-description quote, a dash in the last cell and none of the injected words; add a second case that runs the same reply through merge.main with real files under tmp_path (the pattern of the test at line 317) and checks the written file. The assertions check.problems_of(text) == [] on merged text that holds a four-kind row (near lines 237, 261 and 344) fail because the validator requires both quotes for those kinds; change them to check only what still holds (the file shape and sections), or drop them for those rows, and keep the assertion for the None-only file at line 367. Keep the None and Related test at line 265, which stays the model.

Acceptance criteria:
- The new test fails when Task 1 is reverted (the marker appears in the merged text) and passes with Task 1; the failure is observed once by running the test against a copy of the old line 104.
- tests/skills/test_issue_build_shortlist.py passes with uv run pytest tests/skills/test_issue_build_shortlist.py -q.
- The test for a closed issue near line 317 still expects "(closed)" in the Why cell and now expects a dash in the last cell.

## Phase 3: Reword the protocol text

## Task 3: Reword Wave 1b, Wave 4 and the question rule in create.md and the template

Change src/superclaude/skills/sc-issue-protocol/refs/create.md and src/superclaude/skills/sc-issue-protocol/templates/related-issues.md. In create.md Wave 1b (line 34) say that the merged file keeps, for a Duplicate, Overlap, Blocked by or Blocks ruling, only its number, kind, Why state and quote of the new description, and that the existing-issue quote stays in the judge reply only, because the judge holds no shell. In Wave 4 (line 80) write the "Overlaps #M: what is already covered" statement from the new-description quote of the ruling alone: the part of the new issue that #M already covers. In the contradiction prompt rule (line 109) say that the question names each Duplicate, Overlap, Blocked by and Blocks ruling by number, kind, open or closed state and the new-description quote, and nothing taken from the existing issue. In the template comment (line 8) describe the same join rule and keep the evidence rule of line 6, which the judge still follows. Dependents that must keep working: scripts/validate_related_issues.py (unchanged), the judge agent file issue-judge-t2.md (unchanged) and the pinned Wave 1b text in tests/skills/test_issue_protocol.py near line 2109 (checked by Task 5).

Acceptance criteria:
- A search of create.md and templates/related-issues.md for the words "two quotes" and "from the two quotes" finds no sentence that describes the merged file or the Overlap statement; the judge-level evidence rule still names both quotes.
- The Overlap statement rule names only the new description as its source, and the question rule names no text of the existing issue.
- The sentences about the rebuild, the recommendation phrases and the dependency confirmation (lines 34, 109) keep their other content.

## Task 4: Reword the remaining statements of the old rule in SKILL.md, tiers.md and the design document

Depends on: Task 3

Read src/superclaude/skills/sc-issue-protocol/SKILL.md (lines 44 and 119), src/superclaude/skills/sc-issue-protocol/refs/tiers.md (line 22) and docs/designs/sc-issue-command.md (lines 201, 223 and 479-480) and edit only a sentence that says the merged related-issues.md keeps both quotes or that a line is written from both quotes; a sentence that describes the judge reply (two quotes for the four kinds) stays as it is. CHANGELOG.md is history and stays unchanged.

Acceptance criteria:
- Each of the three files either has its merged-file sentence reworded to the new rule or is left untouched because it only describes the judge reply; the result is listed in the commit message body.
- tests/skills/test_issue_protocol.py passes after these edits (run with uv run pytest tests/skills/test_issue_protocol.py -q); when a pinned sentence in that file names the old rule that Task 3 or this task reworded, update that pin in this task.

## Phase 4: Align the model tests and run the full gate

## Task 5: Update the create-kinds model and the pinned-text tests

Depends on: Task 1, Task 3

Change tests/skills/test_issue_create_kinds.py. The read_related function (line 150) and the Ruling dataclass (line 75) read the merged file; after Task 1 the existing-issue quote of a merged row is a dash, so the model for the merged file takes only new_quote, and the settle model (line 180) keeps both-quotes semantics for the judge reply only. The decide function (line 200) applies settle to every ruling it is given and builds "Overlaps #M: why" at line 277 from the ruling; a merged row no longer carries the existing quote, so settle would drop every merged Overlap, Duplicate, Blocked by and Blocks row to Related. Make decide take merged rows as already settled (keep settle for judge-reply rows only, as the evidence rule of Wave 1b says), and build the Overlaps statement from the new-description quote as the Wave 4 rule says. Rewrite the pipeline test near line 692 so the real pair 702 and 723 flows through the scripts: the judgement quotes both real texts and passes validate_related_issues, the merged file keeps the new quote only and no word of the existing issue's OLD_QUOTE, and the Overlap line starts with "Overlaps #702" and is built from the new quote. Then run the other tests that pin the changed text: tests/skills/test_issue_protocol.py, tests/skills/test_issue_judge_agents.py, tests/skills/test_issue_worker_agents.py, tests/skills/test_worker_contract.py, tests/skills/test_issue_post_guards.py and tests/skills/test_issue_create_question_scenarios.py, and edit a pinned sentence only if it names the old rule. Finally run the full regression gate named by the Makefile (make test and make lint) in the background with nohup, writing the log under .dev/issues/1080/, and poll the log with short sleeps; run make sync-dev and make verify-sync; the full gate output file is listed on the artifacts line of the result.

Acceptance criteria:
- The pipeline test near line 692 asserts that the merged text contains the new-description quote and does not contain OLD_QUOTE, and that the Overlap body line comes from the new quote.
- A merged Overlap, Duplicate, Blocked by or Blocks row passed to decide keeps its kind: an Overlap still ends in an Overlaps statement and one question for a person, and a Duplicate still creates no issue.
- The model rule tests of test_issue_create_kinds.py (the RULE_CASES near line 654) pass on the changed create.md sentences.
- make test and make lint exit 0, and make verify-sync reports no difference between the source files and their dev copies.
- The related-issue decisions, the person's confirmation before a dependency write and the None and Related behaviour are covered by tests that pass unchanged.

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
