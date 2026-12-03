---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-121502
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Coordinator C18: hand-back rounds, fresh branch and named stops (issue 799)

Source: ./source.md
Goal: The Not-done duty in the worker contract tells the same idle agent to start round n on a fresh branch `issue-<N>-r<n>`, refuses a worktree with tracked changes, and names both stops with exact `HANDBACK STOPPED` lines; one contract test pins them.

## Constraints

- Edit only the `**Not-done result.**` bullet of `src/superclaude/core/WORKER-CONTRACT.md` and add one test to `tests/skills/test_worker_contract.py`; the contract has no mirror under `src/` or `plugins/`.
- Keep the same idle agent, no new Task and no new worker, and never `continue.md` (the owner ruling of 2026-12-01 stays in the bullet).
- Each named stop is one line in the coordinator's run note plus a chat message to the person: no work report entry and no GitHub write.
- Keep every phrase pinned by `_PM_PHRASES["not_done"]` and `_PM_PHRASES["exception_limits"]` in the test file as one contiguous string. Also keep `test_post_merge_finish_has_no_terminal_send_text_and_adds_no_task` passing: `continue.md` appears exactly once in the post-merge block and the words "terminal send" never appear, so the new sentences must not repeat either.

## Phase 1: Worktree check and its named stop

## Task 1: Refuse tracked changes and name the failed worktree check `worktree_unusable`

Edit the `**Not-done result.**` bullet in `src/superclaude/core/WORKER-CONTRACT.md` (inside `### Issue pipeline duties`). The worktree check also refuses when `git status --porcelain --untracked-files=no`, run in the issue's worktree, shows tracked changes; untracked files alone do not refuse. When the worktree is missing or has tracked changes, the coordinator keeps the existing words "it tells the person and sends nothing" and also writes this exact line in its run note and sends it to the person in chat: `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=worktree_unusable: the issue's worktree is missing or not clean; no worker started`. No entry line and no GitHub write. A busy agent (not idle on the idle-prompt probe) keeps today's behavior, "tells the person and sends nothing", and gets no stop line, because the fixed line says the worktree is missing or not clean.

Acceptance criteria:
- The bullet holds the exact `worktree_unusable` line, the name `worktree_unusable`, and the `git status --porcelain --untracked-files=no` check with the note that untracked files alone do not refuse.
- The phrases "still exists in `orca worktree list`", "idle-prompt probe" and "when either check fails it tells the person and sends nothing" are still found verbatim in the bullet.

## Phase 2: Fresh branch for round n

## Task 2: Tell the same agent to start round n on branch `issue-<N>-r<n>`

Depends on: Task 1

In the same bullet, extend the closed instruction sent to the agent. Before the existing words "run `/sc:workflow` for the unmet criteria, then run `/sc:implement` on the plan it writes without stopping for a separate plan approval", the instruction tells the agent to start round n on a new branch `issue-<N>-r<n>` from the current base, in the same worktree, leaving the merged branch untouched. Here n is the round number, where round 1 is the first attempt and each hand-back starts the next round (as in `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`): n is the number of hand-back instructions already recorded in the run note for that issue, plus two, so the first hand-back is round 2 and its branch is `issue-<N>-r2`. The same n goes into `round=<n>` of the `worktree_unusable` line (the round that was about to start); Task 3 sets n for the `replan_failed` line. The bullet still says the instruction names the file and never carries issue text or the criteria, and that no Task and no worker is created.

Acceptance criteria:
- The bullet holds the branch name `issue-<N>-r<n>`, the words "from the current base", "same worktree" and "leaving the merged branch untouched".
- The run-workflow-then-implement sentence is still found as one contiguous string, and "It creates no Task and starts no worker, and it never uses `continue.md`" is unchanged.

## Phase 3: Failed re-plan and its named stop

## Task 3: Name the agent's failed or blocked re-plan `replan_failed`

Depends on: Task 2

In the same bullet, add the rule for a failed round. The agent's launch prompt already makes it write `.dev/issues/<N>/result.md`, so the failure is reported there: any result file of a hand-back round (the round that the recorded "remaining sent" instruction started) with outcome `failed` or `blocked` is the `replan_failed` stop, because result.md says nothing about which step failed and the issue names the agent's failed or blocked result after its own `/sc:workflow` as `replan_failed`. For that result the coordinator runs no `superclaude issue-pipeline complete` (the Completion duty would post a GitHub comment; this carve-out is stated in the Not-done bullet only, and the Completion bullet is not edited), then writes this exact line in its run note and sends it to the person in chat, and renames that `result.md` to `result.done` so the next wake does not write the line again. Here n in `round=<n>` is the round of the instruction that this result answers (the round already recorded in the run note), not a new round: `HANDBACK STOPPED issue=<N> pr=<PR> round=<n> why=replan_failed: /sc:workflow --plan --remaining failed; no worker started`. The coordinator runs no re-plan itself, starts no worker, creates no entry line and makes no GitHub write.

Acceptance criteria:
- The bullet holds the exact `replan_failed` line and the name `replan_failed`, names `result.md` as where the failure is read, says any failed or blocked result of a hand-back round is this stop, says no `complete` verb runs for that result, says the file is renamed to `result.done` after the line is written, and says n is the round of the instruction the result answers.
- The `**Never:**` bullet of the same section is unchanged, and the pinned phrases of `_PM_PHRASES["exception_limits"]` ("is itself the plan approval for this one instruction", "once per closeout result", "it never covers another plan, another issue, a frozen plan, or any push, merge or pull request") are still found verbatim.

## Phase 4: Contract test

## Task 4: Add one contract test that pins both stop lines and the branch clause

Depends on: Task 3

Add one test function to `tests/skills/test_worker_contract.py` after `test_post_merge_finish_has_no_terminal_send_text_and_adds_no_task`. It takes the line of `_duties()` that contains `**Not-done result.**` (the bullet is indented, so `_bullet("- **")` does not find it; assert exactly one line matches) and asserts that it holds the exact `worktree_unusable` line, the exact `replan_failed` line, the clause `issue-<N>-r<n>` and `--untracked-files=no`. It also asserts that each of the three pinned strings (both stop lines and the branch clause) fails the same containment check when removed from the line, in the style of `test_post_merge_phrase_deletion_is_detected`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -v` passes with the new test included and no existing test changed or removed.
- Deleting either stop line or the `issue-<N>-r<n>` clause from the contract text makes the new test fail.
- `uv run ruff check tests/skills/test_worker_contract.py` reports no new findings.
