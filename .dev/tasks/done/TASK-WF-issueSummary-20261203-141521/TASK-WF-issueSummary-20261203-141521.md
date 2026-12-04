---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-141521
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Fix the three stale amendment A5 sentences left by PR 1125 (issue 1144)

Source: ./source.md
Goal: The manual-launch explanation in claim.md, the worker prohibition in WORKER-CONTRACT.md and the evidence row F12 in the closeout route design all agree with the approved amendment A5 behavior, and the text tests pin the corrected sentences.

## Constraints

- Text only. `src/superclaude/cli/issue_pipeline/handoff.py` (`SUBMIT_AUTHORIZED = True`) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` keep their behavior; no code change.
- The corrected text must not widen approval: the Full Submit go stays limited to a governed work agent at level `full-submit` running `/sc:pr-submit --monitor 3` in its own top-level session; every other worker and the coordinator stay barred, and a merge, a force push and a push to the default or a protected branch stay uncovered.
- Edit `src/superclaude/` sources only; never stage or edit anything under `.claude/` (run `make sync-dev` only if a later step needs the dev copy).
- Find each sentence by its content, because the line numbers in the issue have moved.

## Phase 1: Narrow the worker prohibition in the worker contract

## Task 1: Limit the "never types the run line" sentence to match the full-submit exception

In `src/superclaude/core/WORKER-CONTRACT.md`, section "Git and GitHub ownership", the long push paragraph (line 301 at origin/integration `27e91dc2d`) ends one clause with "A worker or the coordinator never types the run line." and the bullet above it (line 300) already grants the governed work agent at level `full-submit` the one exception. Replace the blanket sentence with one that keeps the coordinator barred and bars every worker except that governed agent, for example "Only the governed work agent at level `full-submit` types the run line, in its own top-level session; no other worker and never the coordinator does." Keep every other sentence of the paragraph unchanged, including "It covers only that issue's first push ...", "The coordinator never pushes worker commits on that basis" and "The go ends when that run ends ...".

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` no longer contains the exact sentence "A worker or the coordinator never types the run line."; the paragraph states that the coordinator never types the run line and that the only worker who does is the governed work agent at level `full-submit`.
- The wording of line 300 ("A governed work agent at level `full-submit` is the one exception (Full Submit go).") and the pinned exception phrases in `tests/skills/test_worker_contract.py` lines 93-116 still appear unchanged in the file.
- `grep -rn "never types the run line" src tests docs` finds the old sentence nowhere except the test line that Task 2 updates.

## Task 2: Update the test that pins the push paragraph

Depends on: Task 1

In `tests/skills/test_worker_contract.py`, `test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_the_pipeline` (lines 4418-4460 and following) asserts the sentence "That go is given before the commits exist. ... A worker or the coordinator never types the run line." as one string (lines 4437-4444). Change that assertion to the corrected sentence of Task 1, and add one assertion that the coordinator is still barred (the corrected sentence contains "never the coordinator") so a mutation that drops the coordinator from the prohibition fails. The pins `full-submit-exception-governed-agent`, `-never-as-worker`, `-wc9` and `-pr-top-level` (lines 93-116) and the notice sentence at line 5016 stay as they are.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes with the corrected contract text.
- Restoring the old sentence "A worker or the coordinator never types the run line." in `src/superclaude/core/WORKER-CONTRACT.md` makes `test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_the_pipeline` fail, and removing "never the coordinator" from the new sentence also makes it fail.

## Phase 2: State the real reason for the manual submit ban in the claim output

## Task 3: Replace the stale reason in the manual-launch output of claim.md

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, "Final output", item 3, bullet `written` (line 191 at origin/integration `27e91dc2d`), the text "never pass `--submit` by hand: the coordinator starts level `full-submit` through the handoff duty" gives only a mechanism. Read `src/superclaude/core/WORKER-CONTRACT.md` (Git and GitHub ownership, line 301) and `src/superclaude/cli/issue_pipeline/handoff.py` (lines 528 and 623) first, then state the real rule in one clause: the Full Submit go is the owner's Pipeline value plus an approval in the `Approved` field for that issue, only a governed agent started from that handoff carries it, and a hand launch carries no go, so a manual launch never passes `--submit`. Keep the rest of the bullet (the `launch --number <N> --source <D> --level <L>` form for level `worktree` or `full`, the open-handoff warning and the `Level:` line instruction) and the `--submit` sentence for level `full` ("It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges.") unchanged.

Acceptance criteria:
- The `written` bullet of `src/superclaude/skills/sc-issue-protocol/refs/claim.md` explains the ban by the missing go (Pipeline value plus an `Approved` approval, carried only by the handoff-started governed agent) and no longer rests on "the coordinator starts level `full-submit` through the handoff duty" alone.
- `tests/skills/test_issue_protocol.py::test_the_full_sentence_and_the_manual_versus_watcher_sentence_are_in_five_files` and `test_the_plan_stage_final_output_text_is_the_same_in_three_places` still pass, and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 1085 (the retired manual path note) does not contradict the new wording.

## Task 4: Pin the corrected manual-launch sentence

Depends on: Task 3

Add one test to `tests/skills/test_issue_protocol.py`, next to `test_st9_final_output_lists_the_launch_results_and_every_launch_code` (line 592), that reads `refs/claim.md` through the existing `_text(REFS / "claim.md")` helper and asserts the new clause of Task 3 (the phrase naming the Pipeline value plus the `Approved` approval, and "never pass `--submit` by hand"). Use a mutation inside the test: the text with that clause removed must not satisfy the assertion.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -q` passes with the new test.
- Reverting the Task 3 clause to the old reason makes the new test fail.

## Phase 3: Make the design's evidence references agree with its baseline

## Task 5: Label row F12 and the opening baseline line consistently

Depends on: Task 1

In `docs/designs/issue-closeout-coordinator-route.md`, the opening paragraph (line 3) declares the baseline `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237` and says "every line number below is a line of that commit's file". Row F12 of the facts table (line 26) cites `handoff.py:525-528,623` as "lines on this branch, after the A5 change" and marks `WORKER-CONTRACT.md:300` and `launch-prompt.md:46-53,80-86` as "(this branch)". Make the two agree: state in line 3 that F12 is the one row that cites files after PR 1125, at `origin/integration` commit `27e91dc2d3e70d3da4e1c62e165f54983313793e` (name the commit in F12 in place of "this branch"), and re-read `src/superclaude/cli/issue_pipeline/handoff.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` so every line number F12 quotes is correct for that commit. Do not change any other row, decision or section of the design.

Acceptance criteria:
- `grep -n "this branch" docs/designs/issue-closeout-coordinator-route.md` finds no match in row F12 or line 3, and the file names commit `27e91dc2d3e70d3da4e1c62e165f54983313793e` as the source of F12's line numbers.
- Each line number cited in F12 was read in the named file at that commit and points at the text F12 claims (SUBMIT_AUTHORIZED, the A5 sentence of WORKER-CONTRACT.md, the `submit` and `result` blocks of launch-prompt.md).

## Phase 4: Pin the design baseline wording

## Task 6: Add a text test for the design's F12 row and baseline declaration

Depends on: Task 5

In `tests/skills/test_worker_contract.py`, beside `test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_the_pipeline`, add one test that reads `docs/designs/issue-closeout-coordinator-route.md` and asserts: line 3 names the exception for F12, the F12 row names commit `27e91dc2d3e70d3da4e1c62e165f54983313793e`, and the text "(this branch)" no longer appears in the F12 row. Add a mutation inside the test (the row with the commit name replaced by "this branch") that must fail the assertion.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_issue_protocol.py -q` passes.
- Putting "(this branch)" back into the F12 row makes the new test fail.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_issue_protocol.py -q` ends with no failure (B1).
