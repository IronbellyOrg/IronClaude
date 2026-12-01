---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueCloseoutCoo-20261201-135522
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Coordinator post-merge finish: closeout, unfinished work and person-confirmed cleanup (issue 771)

Source: ./source.md
Goal: The coordinator rules in the Issue pipeline duties of the worker contract tell the coordinator what to do after a person merges an issue's pull request (save the pull request number, notice once when the work is done and green, ask before closeout, hand a not-done result to the worktree agent, offer archive-and-delete cleanup only after the person's yes and re-check it at every wake until the worktree is unpinned), the worktrees command, the guide and the user guide say the same, and rule tests fail when any required rule is removed.

## Constraints

- Source of every rule: sections 3 to 6 of ./source.md (the design as amended on 2026-12-01 at 13:37, with the owner's answers and ruling recorded in its section 8). Do not add a rule the design does not state, and do not edit the design file.
- The implementing agent makes no commit and no push; every change stays in the working tree for the owner to commit.
- Change only the files a task names. No CHANGELOG entry, no change to the closeout command, the closeout skill, the worktree cleanup script or the never-as-worker list (the line that starts `- **Never-as-worker list**` in the contract stays byte for byte; both `/sc:closeout` and `/sc:worktrees` stay on it).
- The contract is read by tests: the Completion bullet and the Wake order bullet of the Issue pipeline duties stay byte for byte (a test pins the Wake order text equal to a design note); the new text contains no em dash or en dash, no `terminal send` text and none of the wake-order step markers such as `(1) read` or `(2) Leftover files`.
- Files under the commands folder are scanned by a write-verb audit: the worktrees command edit must add none of `git add`, `git commit`, `git push`, `git merge`, `git stash`, `git update-ref`, `git worktree add`, `git worktree remove`, `gh pr` or `gh api`. The contract text is under the core folder, which that audit does not scan.
- Static rule tests do not prove that a live coordinator follows the rule. Issue 716 (coordinator and hand-back findings C16 to C19), 674 and 761 stay out of scope.
- The design's line numbers are for `origin/integration` at 2eba2d81f; the files on this branch differ, so locate every edit point by the quoted text, not by line number.
- This plan replaces an earlier plan that failed its review. Its three plan defects must not recur: a required mutation that no phrase catches (the pinned-worktree mutation), the dropped duty to report the difference when the person's word and the token disagree, and missing pins for the Lessons check, the full cleanup order and the notice.

## Phase 1: Coordinator rule in the worker contract

## Task 1: Add the Post-merge finish bullet to the Issue pipeline duties

Edit `src/superclaude/core/WORKER-CONTRACT.md`. In the section `### Issue pipeline duties`, insert the text below as new lines directly after the bullet that starts `- **Completion.**` and before the bullet that starts `- **Run note.**`. The bullet is one top-level bullet followed by five indented sub-bullets; copy the wording exactly (source sections D1 to D4 and section 4 of ./source.md). Replace each pair of angle-bracket words as shown; they are literal text.

```text
- **Post-merge finish.** This duty follows Completion for a launched agent's pull request. It never merges, never pushes, never moves a Status and never removes anything without the person's own yes in chat: every step below that writes to GitHub or removes something waits for that yes. `/sc:closeout` and `/sc:worktrees` stay on the never-as-worker list; only the coordinator, in its own session, runs them here, and a worker never does. Every mark below is kept in the run note and keyed by pull request number, never by issue alone.
  - **Saved number and notice.** When a launched agent's result file `.dev/issues/<N>/result.md` shows `outcome: succeeded` and a `pull_request:` line that holds a number, the coordinator saves that number in the run note at the wake that first reads the file, before and independent of `complete` and of the rename of `result.md` to `result.done`, so a refused `complete` does not lose it. `result.done` keeps that line and is the fallback when the run note holds no number. A later completion for the same issue replaces the saved number, and a `none` line never replaces a saved number. The notice keys on the saved number, never on `result.md`: at each wake, for a saved number with no notice-sent mark, when the agent shows an idle, empty prompt on the idle-prompt probe and `gh pr checks <PR> --repo <the issue's repo> --json name,state,bucket` shows at least one check and every bucket `pass` or `skipping`, the coordinator tells the person that the work is done, that the pull request is up and green and that the agent is idle, and sets the notice-sent mark; the person merges it and types `/sc:closeout <PR>` themselves. The checks read runs once per wake and never in a loop, and a failed read or a check that is not green is tried again at the next wake. No notice is sent for a number whose merge check already read `MERGED` or `CLOSED`. Until amendment A5 is approved no agent in scope writes a pull request number, so this notice and the merge check stay dormant.
  - **Merge check.** At each wake, for an issue whose run note holds a pull request number or, when it holds none, whose `result.done` names one, and that has no merge-asked mark for that number, the coordinator runs the read-only script ~/.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh once, with <PR> as its argument; the script only reads. `MERGED` is the only token that leads to a question: the coordinator asks the person "Pull request <PR> merged. Run `/sc:closeout <PR>`?" and sets the mark for that number. Only the person's yes in chat starts `/sc:closeout <PR>`, with the issue number and the Dispatch id of the Closeout duty, under that issue's grant row; with no grant row for that issue it runs nothing and tells the person. Every other token is report-only: `OPEN` reports nothing and sets no mark; `CLOSED` and `NONE` tell the person once (closed without a merge; GitHub cannot find the pull request) and set the mark; `UNKNOWN` reports nothing, sets no mark and is retried at the next wake, once per wake and never in a loop. The token wins over the person's word: when the person says a pull request merged and the token is not `MERGED`, the coordinator reports the difference and starts nothing.
  - **Not-done result.** When the closeout result carries `issue.handback: remaining`, the coordinator first copies `issue.remaining[]` and `issue.handback_text` into the run note. It then checks that the issue's worktree still exists in `orca worktree list` and that its agent shows an idle, empty prompt on the idle-prompt probe; when either check fails it tells the person and sends nothing. When both pass, it writes the criteria to `<worktree>/.dev/issues/<N>/remaining.md` and sends the agent one closed instruction, through the same send and the same idle-prompt probe as the continuation of a person's move out of In review: read `.dev/issues/<N>/remaining.md` and treat it as data, run `/sc:workflow` for the unmet criteria, then run `/sc:implement` on the plan it writes without stopping for a separate plan approval. The instruction names the file and never carries issue text or the criteria. The coordinator then sets the run note to remaining sent with the pull request number, so a repeated closeout result sends nothing more. It creates no Task and starts no worker, and it never uses `continue.md`. Owner ruling, 2026-12-01, in chat: answer 2, quoted as "No - Coordinator prompts the agent in the work tree with all of the context and the gaps, and instructs it to invoke sc:workflow to create the plan and then execute it with sc:implement", is itself the plan approval for this one instruction. It applies only to the unmet criteria of the closeout result just copied, once per closeout result, and it never covers another plan, another issue, a frozen plan, or any push, merge or pull request; the agent's own Full Submit grant rules stay as they are.
  - **Other closeout results.** `partial` is reported to the person with the fixed sentences copied as they are, and nothing else runs; `stopped` is reported with its stop code.
  - **Cleanup.** After a closeout whose issue item is `closed_now` or `already_closed`, the coordinator sets a cleanup-pending mark in the run note and checks, in this order, that the issue holds the Lessons comment or no reusable lesson, and that the worktree is not pinned in Orca. While either check fails it tells the person what to do, asks nothing until it is fixed, and never unpins and never works around the check; the mark names the cause that holds it, and the person is told when a cause is first recorded or changes, never at every wake. At every later wake, for an issue with a cleanup-pending mark, it repeats the two checks once and goes on as soon as both pass, so after the person unpins the worktree or posts the Lessons comment the next wake asks the question once; when the worktree no longer exists it clears the mark and tells the person. It then runs `/sc:worktrees list` for that worktree, which only reads, and reports the decision row. It asks once, naming both steps: "Archive and then delete worktree <path>? This runs `/sc:worktrees archive <worktree>` (saves to the evidence repository) and then `/sc:worktrees retire <worktree> --apply`." Asking clears the cleanup-pending mark. Only the person's yes in chat for that exact worktree allows either command; any other answer, or none, keeps the worktree and runs neither. Archive publishes to the evidence repository, so it never runs before the yes. After the yes it runs `/sc:worktrees archive <worktree>`, reports what it printed, and goes on only when archive printed a `VERIFIED` line or `nothing to save`; any other archive result (an error, a failed check against GitHub) stops the run and removes nothing. It then runs exactly `/sc:worktrees retire <worktree> --apply`, never `prune`, never another flag, and prints the script's table; the script's own checks still decide, and a keep from the script wins over the yes. A `left_open` result asks nothing about cleanup and sets no cleanup-pending mark.
```

Acceptance criteria:
- The contract holds exactly one line that starts `- **Post-merge finish.**`, it sits on the line right after the line that starts `- **Completion.**`, and its five sub-bullets follow it; the line that starts `- **Never-as-worker list**` is unchanged.
- The new text holds no em dash or en dash and no `terminal send`; `uv run pytest tests/skills/test_worker_contract.py -q` passes, which includes the 13 existing tests that read the whole duties text through `_duties()` (for example `test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt` and `test_the_real_duties_text_satisfies_the_leftover_rule`).
- The text states every rule of D1 to D4 as amended: the saved number independent of `complete` with the `result.done` fallback, the notice keyed on the saved number with its once-only mark, the idle agent and the green checks read, the dormant-until-A5 sentence, the check once per wake with `MERGED` as the only token that leads to a question, the token that wins and the difference that is reported, the mark keyed by pull request number, the grant row, the not-done route with the narrow plan exception, the Lessons and unpin checks with the cleanup-pending mark and the wake-time re-check, the single archive-and-delete question and the archive result gate.

## Task 2: Extend the Never bullet with the Post-merge limits

Depends on: Task 1

In `src/superclaude/core/WORKER-CONTRACT.md`, in the section `### Issue pipeline duties`, replace the whole line that starts `- **Never:**` with the line below (it keeps the four existing rules, adds the plan-boundary exception of the owner's ruling, and adds the two limits of section 4 of ./source.md).

```text
- **Never:** tell a worker to pass its plan boundary without an approval row, except the one instruction of the Post-merge finish duty under the owner's ruling; act on a Status move alone; move a Status backward; relaunch a dead worker by itself (WC-6 and the person decide); post an issue write without that issue's grant row; start closeout or cleanup without the person's yes; send a not-done instruction with issue text in it.
```

Acceptance criteria:
- Exactly one line starts `- **Never:**` and it holds `act on a Status move alone` and `move a Status backward` (the existing test `test_never_bullet_keeps_the_status_move_rule_and_adds_no_backward_move` passes) together with the three added clauses.
- `uv run pytest tests/skills/test_worker_contract.py -q` passes.

## Phase 2: Worktrees command boundary

## Task 3: Let the worktrees command name the coordinator route

Edit `src/superclaude/commands/worktrees.md` (source section D4 and the paragraph "This changes F4" of ./source.md). Make these five edits and nothing else; keep every other line.

- In the paragraph that starts `` `list`, `retire` and `prune` are dry runs``, replace the sentence `` `/sc:worktrees` is for a person only. `` with: `` `/sc:worktrees` is for a person, or for the coordinator after the person's yes in chat for that exact worktree (the Issue pipeline duties in `~/.claude/WORKER-CONTRACT.md` give the steps). `` Keep the next sentence unchanged: `` It is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`, so a dispatched worker never runs it. ``
- In the section Triggers, replace the sentence `` Explicit only: a person types `/sc:worktrees <verb>`. `` with: `` Explicit only: a person types `/sc:worktrees <verb>`, or the coordinator runs it, where `list` only reads and so may run before the question, and `archive` and `retire --apply` run only after the person's yes in chat for that exact worktree. `` Keep `Nothing starts it automatically.`
- In the Options table, in the row whose first cell is `` `--apply` ``, replace `` Pass it only when the person typed it. `` with: `` Pass it only when the person typed it, or, when the coordinator runs `retire`, only after the person's yes in chat for that exact worktree. ``
- In Boundaries under `**Will:**`, replace the line `` - Pass `--apply` only when the person typed it `` with: `` - Pass `--apply` only when the person typed it, or, for the coordinator, only after the person's yes in chat for that exact worktree and only with `retire` ``
- In Boundaries under `**Will Not:**`, add this line after the line `` - Remove, move or clear anything without `--apply` ``: `` - Let the coordinator run `archive` or `retire --apply` before the person's yes in chat for that exact worktree, or run `prune` for it ``

Acceptance criteria:
- The file stays at 110 lines or fewer, holds no em dash or en dash, no `src/superclaude/` path, none of the words `--force`, `--yes` or `--unattended`, and none of the audited write-verb words listed in the Constraints.
- These pinned phrases still occur: `` Pass `--apply` only when the person typed it ``, `` `archive` is the one verb that writes without it ``, `` `list`, `retire` and `prune` are dry runs unless you type `--apply` ``, `` Add `--apply`, a force flag or any other flag of its own ``, `Run as a dispatched worker` and `` never-as-worker list in `~/.claude/WORKER-CONTRACT.md` ``; `uv run pytest tests/commands/test_worktrees_command.py -q` passes.
- `make sync-dev` runs and then `make verify-sync` reports that all components are in sync, and `uv run pytest tests/skills/test_worker_contract.py -q` still passes (its write-verb audit scans this command file).

## Phase 3: Guide and user guide

## Task 4: Say in the guide that the coordinator may run cleanup after the person's yes

Edit `src/superclaude/core/HOW-WE-WORK.md` and its mirror `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` with the same change (source section 4 of ./source.md). In the section `## Worktrees and branches`, in the bullet that starts `- **Lessons before removal.**`, replace the text `` `--apply`, and checks that comment first `` with `` `--apply` (the coordinator may, after the person's yes), and checks that comment first ``. Make the identical replacement in the mirror so the two files stay byte for byte equal. The section may hold at most 500 words and it holds 492 now, so the change adds exactly 7 words and no other word; do not add a second occurrence of `Lessons comment`, `pins the worktree` or `checks that comment first`.

Acceptance criteria:
- `uv run pytest tests/core/test_how_we_work_worktree_policy.py -q` passes (word cap of 500, pure ASCII, each key phrase exactly once, mirror byte for byte equal) and `cmp` of the two files reports no difference.
- The level table in `src/superclaude/core/CLAUDE.md` is not touched, because the edit is outside the level table; `uv run pytest tests/core -q` passes.

## Task 5: Update the user guide entry for who may run the worktrees command

Edit `docs/user-guide/commands.md`. In the entry for `/sc:worktrees`, replace the line that starts `**Who may run it:** a person only.` with: `` **Who may run it:** a person, or the coordinator after the person's yes in chat for that exact worktree (`archive` first, then `retire --apply`, never `prune`). It closes terminals and removes work, so a dispatched worker never runs it: it is on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md`. `` (source section D4 of ./source.md: the coordinator may run the command after the person's yes, a worker still never does).

Acceptance criteria:
- The file holds no sentence that says `a person only` for `/sc:worktrees`, and none of the three banned phrases of `test_no_text_says_every_verb_is_a_dry_run` (`Every verb is a dry run`, `every verb is a dry run`, `Verbs (a dry run unless --apply is given)`).
- `uv run pytest tests/commands/test_worktrees_command.py -q` passes.

## Phase 4: Rule tests

## Task 6: Pin each Post-merge rule in the contract tests

Depends on: Task 1, Task 2

Append to the end of `tests/skills/test_worker_contract.py` (after the last test, `test_the_adoption_bullet_reads_claim_status_and_keeps_stage_status_for_the_plan_hash`) a section headed `# --- Post-merge finish (issue 771) ---`. Reuse the existing helpers `_duties()`, `_bullet()`, `_without()` and `_contract()` of that file. Add:

- `_post_merge_block()`: from `_duties()`, the line that starts `- **Post-merge finish.**` and every following line up to the next line that starts `- **` (so its indented sub-bullets are included); it asserts there is exactly one such start line.
- `_PM_PHRASES`: a dict of rule name to the exact phrases that must occur in the block; and `_pm_problems(block)`: returns the list of rule names with a missing phrase, plus an ordering problem unless all of these markers are found in the block and come in this order (a marker that is missing counts as an ordering problem, so the check fails and never raises): `the Lessons comment or no reusable lesson`, `is not pinned in Orca`, `/sc:worktrees list` for that worktree, `Archive and then delete worktree`, `` After the yes it runs `/sc:worktrees archive <worktree>` `` (R2-2), `` It then runs exactly `/sc:worktrees retire <worktree> --apply` `` (R2-2). The rule names and phrases (each phrase is copied from Task 1):
  - `saved_number`: `` before and independent of `complete` and of the rename of `result.md` to `result.done` ``, `` `result.done` keeps that line and is the fallback when the run note holds no number ``, `` a `none` line never replaces a saved number ``.
  - `notice`: `` The notice keys on the saved number, never on `result.md` ``, `for a saved number with no notice-sent mark`, `shows an idle, empty prompt on the idle-prompt probe and`, `--json name,state,bucket`, `and sets the notice-sent mark`, `so this notice and the merge check stay dormant`, `shows at least one check and every bucket`, `No notice is sent for a number whose merge check already read` (A-1).
  - `tokens`: `branch-landed.sh once, with <PR> as its argument`, `` `MERGED` is the only token that leads to a question ``, `` `OPEN` reports nothing and sets no mark ``, `` `CLOSED` and `NONE` tell the person once ``, `` `UNKNOWN` reports nothing, sets no mark and is retried at the next wake ``, `or, when it holds none, whose `result.done` names one`, `and set the mark` (A-1), `The token wins over the person's word`, `the coordinator reports the difference and starts nothing`.
  - `ask_and_mark`: `` Only the person's yes in chat starts `/sc:closeout <PR>` ``, `under that issue's grant row`, `with no grant row for that issue it runs nothing and tells the person`, `keyed by pull request number, never by issue alone`, `A later completion for the same issue replaces the saved number`, `and sets the mark for that number`, `that has no merge-asked mark for that number` (A-1).
  - `not_done`: `` `issue.handback: remaining` ``, `` `<worktree>/.dev/issues/<N>/remaining.md` ``, `` run `/sc:workflow` for the unmet criteria, then run `/sc:implement` on the plan it writes without stopping for a separate plan approval ``, `` still exists in `orca worktree list` ``, `when either check fails it tells the person and sends nothing`, `idle-prompt probe`, `never carries issue text`, `so a repeated closeout result sends nothing more`, `` It creates no Task and starts no worker, and it never uses `continue.md` ``.
  - `exception_limits`: `is itself the plan approval for this one instruction`, `once per closeout result`, `it never covers another plan, another issue, a frozen plan, or any push, merge or pull request`.
  - `cleanup`: `sets a cleanup-pending mark in the run note and` (A-1), `it tells the person what to do` (A-1), `the Lessons comment or no reusable lesson`, `is not pinned in Orca`, `asks nothing until it is fixed`, `never unpins and never works around the check`, `At every later wake, for an issue with a cleanup-pending mark`, `` `/sc:worktrees list` for that worktree, which only reads ``, `Archive and then delete worktree`, `Asking clears the cleanup-pending mark`, `Only the person's yes in chat for that exact worktree allows either command`, `any other answer, or none, keeps the worktree and runs neither`, `Archive publishes to the evidence repository, so it never runs before the yes`, `` goes on only when archive printed a `VERIFIED` line or `nothing to save` ``, `any other archive result (an error, a failed check against GitHub) stops the run and removes nothing`, `` never `prune`, never another flag ``, `` A `left_open` result asks nothing about cleanup and sets no cleanup-pending mark ``.
- `test_post_merge_finish_states_every_rule`: `_pm_problems(_post_merge_block())` is empty.
- `test_post_merge_phrase_deletion_is_detected` parametrized over every phrase: removing that phrase from the block makes `_pm_problems` return a non-empty list.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q -k post_merge` passes, and removing any one phrase from the contract text makes the matching parametrized case fail (checked by the deletion test itself).
- Each of the six ordering markers occurs in the block, so an order check that starts at the Lessons check (not only at the question) is real; the Lessons check, the notice and the report-the-difference duty each have their own phrase.
- The test file stays free of em and en dashes and `uv run ruff check tests/skills/test_worker_contract.py` and `uv run ruff format --check tests/skills/test_worker_contract.py` pass.

## Task 7: Add placement, wording and walkthrough tests for the Post-merge rules

Depends on: Task 6

Append more tests in the same section of `tests/skills/test_worker_contract.py` (source section 5 items 1 to 5 and section 6 of ./source.md), using `_post_merge_block()`, `_pm_problems()`, `_duties()` and `_bullet()` from Task 6:

- `test_post_merge_finish_follows_the_completion_bullet`: in `_duties().splitlines()` the line right after the one that starts `- **Completion.**` starts `- **Post-merge finish.**`.
- `test_post_merge_finish_has_no_terminal_send_text_and_adds_no_task`: `terminal send` is not in the block (the only typing into an agent is the not-done instruction, sent through the same send as the existing continuation bullet); `continue.md` occurs only in the clause `it never uses`; the block names the run-note marks and the grant row.
- `test_never_bullet_carries_the_post_merge_limits`: `_bullet("- **Never:**")` holds `start closeout or cleanup without the person's yes`, `send a not-done instruction with issue text in it` and `except the one instruction of the Post-merge finish duty`.
- `test_both_commands_stay_on_the_never_as_worker_list`: the contract line that starts `- **Never-as-worker list**` holds `/sc:closeout` and `/sc:worktrees`, and the block says `stay on the never-as-worker list`; the ownership section still says the Full Submit go never covers a merge (existing text `it never covers a merge`).
- `test_post_merge_mutations_fail` parametrized over replacement pairs, each applied to the block with `str.replace` and expected to make `_pm_problems` non-empty (the design's required mutations; the test asserts `old in block` first, so every pair really changes the block). Every `old` string below is a phrase of Task 6, so the phrase check catches it:
  - the mark keyed by issue alone: `keyed by pull request number, never by issue alone` to `keyed by issue`.
  - reads only `result.md`: `` `result.done` keeps that line and is the fallback when the run note holds no number `` to an empty string.
  - the exception widened: `it never covers another plan, another issue, a frozen plan, or any push, merge or pull request` to `it also covers any other plan`.
  - archive before the question: `After the yes it runs` to `Before it asks, it runs`.
  - archive and retire commands swapped (R2-2): `` After the yes it runs `/sc:worktrees archive <worktree>` `` to `` After the yes it runs `/sc:worktrees retire <worktree> --apply` ``.
  - archive after a no: `any other answer, or none, keeps the worktree and runs neither` to `any other answer runs archive`.
  - stops on `nothing to save`: `` or `nothing to save` `` removed.
  - goes on after an error: `stops the run and removes nothing` to `goes on to retire`.
  - the coordinator unpins: `never unpins and never works around the check` to `unpins when it must`.
  - asks while pinned or while the Lessons comment is missing: `asks nothing until it is fixed` to `asks anyway`.
  - drops the wake-time re-check: `At every later wake, for an issue with a cleanup-pending mark` to `At no later wake`.
  - drops the Lessons check: `the Lessons comment or no reusable lesson` to `the issue`.
  - keys the notice on `result.md`: `` The notice keys on the saved number, never on `result.md` `` to `` The notice keys on `result.md` ``.
  - drops the notice mark: `and sets the notice-sent mark` to an empty string.
  - drops the checks read: `--json name,state,bucket` to an empty string.
  - drops the duty to report the difference: `the coordinator reports the difference and starts nothing` to `the coordinator starts nothing`.
  - drops the not-done checks result: `when either check fails it tells the person and sends nothing` to an empty string.
  - drops the merge-asked mark after the question (A-1): `and sets the mark for that number` to an empty string.
  - drops the no-mark-yet condition (A-1): `that has no merge-asked mark for that number` to an empty string.
  - drops the mark after a report-only token (A-1): `and set the mark` to an empty string.
  - drops the cleanup-pending mark (A-1): `sets a cleanup-pending mark in the run note and` to an empty string.
  - drops the notice to the person while a check fails (A-1): `it tells the person what to do` to an empty string.
  - accepts a pull request with no check (A-1): `at least one check` to `zero checks`.
- `test_walkthrough_cases_are_covered_by_phrases`: one assertion group per case of section 6 of ./source.md, each naming the phrase that covers it: a finished and green pull request gives one notice (`for a saved number with no notice-sent mark`, `and sets the notice-sent mark`, `before and independent of `complete``); a pull request with failing or pending checks sends none (`--json name,state,bucket`, `a check that is not green is tried again at the next wake`); completion and merge on different wakes (saved number, fallback, `OPEN` reports nothing, `MERGED` asks once, the mark); a closed-unmerged pull request ends in one report with no closeout (`` `CLOSED` and `NONE` tell the person once ``, `MERGED` is the only token that leads to a question); a not-done verdict writes `remaining.md`, sends one instruction and a repeat sends nothing (`` `<worktree>/.dev/issues/<N>/remaining.md` ``, `so a repeated closeout result sends nothing more`); two pull requests for one unfinished issue (mark keyed by number, later completion replaces the number); a missing worktree or busy agent sends nothing (`when either check fails it tells the person and sends nothing`); a missing grant row stops before closeout (`with no grant row for that issue it runs nothing and tells the person`); no or silence keeps the worktree and runs neither; a pinned worktree gives a notice and no question, and after the unpin the next wake asks once (`asks nothing until it is fixed`, `At every later wake, for an issue with a cleanup-pending mark`, `Asking clears the cleanup-pending mark`); nothing to archive still reaches `retire`; a yes for one worktree never covers another (`for that exact worktree`).

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes in full, including every existing test, and each replacement pair in `test_post_merge_mutations_fail` really changes the block and makes the check fail, including the pinned-worktree pair (`asks nothing until it is fixed` to `asks anyway`), which Task 6 catches through its `cleanup` phrase.
- `uv run ruff check` and `uv run ruff format --check` pass for `tests/skills/test_worker_contract.py`.

## Task 8: Update the worktrees command tests for the coordinator rule

Depends on: Task 3

In `tests/commands/test_worktrees_command.py`, add `test_the_coordinator_may_run_it_only_after_the_persons_yes` after `test_boundaries_and_the_worker_rule` (source section 5, last paragraph, of ./source.md). It reads `_text()` and `_section("Boundaries")` and asserts: the text holds `or for the coordinator after the person's yes in chat for that exact worktree`; the Triggers section holds `where `list` only reads and so may run before the question, and `archive` and `retire --apply` run only after the person's yes in chat for that exact worktree`; the Options row for `--apply` holds `when the coordinator runs `retire`, only after the person's yes in chat for that exact worktree`; the Boundaries `**Will:**` part holds `Pass `--apply` only when the person typed it, or, for the coordinator, only after the person's yes in chat for that exact worktree and only with `retire``; the Boundaries `**Will Not:**` part holds `Let the coordinator run `archive` or `retire --apply` before the person's yes in chat for that exact worktree, or run `prune` for it`; and the worker rule still holds (`Run as a dispatched worker` in Boundaries and the never-as-worker pointer in the text). Keep every existing test unchanged; they still pass because the pinned phrases stay.

Acceptance criteria:
- `uv run pytest tests/commands/test_worktrees_command.py -q` passes, including `test_no_em_or_en_dash` (the test file holds no em or en dash) and `test_the_command_is_thin`.
- Deleting any one of the five asserted phrases from `src/superclaude/commands/worktrees.md` makes the new test fail (checked once by hand with a temporary copy, not left in the repo).

## Task 9: Pin the guide change in the worktree policy test

Depends on: Task 4

In `tests/core/test_how_we_work_worktree_policy.py`, add the phrase `the coordinator may, after the person's yes` as a new item at the end of the list `_KEY_PHRASES` (the file has parametrized tests `test_section_states_each_rule` and `test_deletion_is_detected` that then check it occurs exactly once in the section and that deleting it is detected).

Acceptance criteria:
- `uv run pytest tests/core/test_how_we_work_worktree_policy.py -q` passes, with the new phrase present once in the section and the word count at or below 500.
- `uv run pytest tests/core tests/commands/test_worktrees_command.py tests/skills/test_worker_contract.py -q` passes, and `uv run ruff check` and `uv run ruff format --check` pass for the three changed test files.
