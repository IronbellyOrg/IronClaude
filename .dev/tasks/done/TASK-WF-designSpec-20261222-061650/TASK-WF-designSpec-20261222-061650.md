---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-designSpec-20261222-061650
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# pr-submit monitor reports a merge it sees, and the coordinator learns of every merge

Source: ./source.md
Goal: A pull request that merges inside the pr-submit monitor's existing watch is reported as a merge (one exit line and one sentence in the launched agent's completion message), and the coordinator's Post-merge finish keeps every pull request number it learns and checks each one at every start, wake and wait timeout, so a merge is not lost to a renamed or deleted result file; the monitor never runs closeout or cleanup and the coordinator still asks before closeout.

## Constraints

- Limited form decided by the owner on 2026-12-22: no longer wait, no new watcher, cron job, sweep step or message type, `pr_gone` stays dropped, `result.md` keeps exactly its three lines, and the coordinator still asks the owner before closeout.
- The wording of every changed rule is the "text of record" in `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md` (requirements MON-1 to MON-7 and RCV-1 to RCV-9) as corrected by `./source.md` (the design spec, sections 3 and 5). Where the two differ, `./source.md` wins.
- Defaults taken by the design so the plan builds without the owner's answers: the branch read (RCV-8) is not built and its fall-back limit sentence goes into the coverage sentence; reopened pull requests stay a named limit; the run note has no code reader, so the restart limit is named.
- Edit only `src/superclaude/` sources and `tests/`; the copies that `make sync-dev` makes under `.claude/` are not part of the change. Edit the three test pins named in each task in the same step as their text, red first, then green.
- Every `branch-landed.sh` call in a test is a stub of the whole script, including its `git fetch`; no test merges, closes, releases or removes anything.
- Size: about 35 product lines and about 400 test lines, inside the 500-line plan budget.

## Phase 1: Merged-read predicate and its scenario tests

## Task 1: Add the merged_read predicate and export it

Add `merged_read(read: GuardRead) -> bool` to `src/superclaude/pr_submit/merge_guard.py` next to `_open_gate` (about line 574), true only for `read.ok is True and read.state == "MERGED"`: exact string, no strip, no case fold, no I/O, no new import. Add it to `__all__` of `merge_guard.py` (alphabetical, between `held_cycle_published` and `next_cycle_number`), to the import list of `src/superclaude/pr_submit/__init__.py` (same position, list about lines 74-103) and to that file's `__all__` merge-guard group (about lines 190-216). Do not change any decision row, `GuardAction`, reason, `GuardDecision` field or run-log event. In `tests/pr_submit/test_merge_guard.py` write the tests first: `merged_read` over `(ok, state)` rows and a regression test that `engage_decision`, `checkpoint_decision`, `final_release_decision` and `post_ready_decision(outcome="clean")` still answer `HALT_PR_NOT_OPEN` with reason `pr_not_open` and no notes for `MERGED` and for `CLOSED`; add `"merged_read"` to `NEW_EXPORTS` (about line 2161). The rationale line in the docstring says the exact comparison matches the guard's own `read.state != "OPEN"` tests (about lines 515 and 578) and that `pr_open_ok` in `src/superclaude/pr_submit/fsm.py` strips the state word (about line 707) on purpose.

Covers: REQ-1593002, REQ-1593003

Acceptance criteria:
- `merged_read` returns True for a successful read whose state is exactly `MERGED` (a verified merge) and False for `OPEN`, `CLOSED`, `None`, `"merged"`, `" MERGED"` and for `ok=False` with state `MERGED`, so a not-open stop alone, an unreadable read and a missing branch are never treated as a merge; the test fails with an `AttributeError` before the function exists.
- `test_new_names_are_exported_from_the_module_and_the_package` passes for `merged_read`: it is in `merge_guard.__all__`, in `superclaude.pr_submit.__all__`, and both name the same object.
- The not-open regression test passes before and after the change, and `_read_gate` and `post_ready_decision` (the two callers of `_open_gate`) are unchanged.
- `uv run pytest tests/pr_submit/test_merge_guard.py -q` passes.

## Task 2: Test a merge seen at the exit, closed, unreadable and resumed runs

Depends on: Task 1

In `tests/pr_submit/test_merge_guard_scenarios.py` extend the `Guarded` driver (its `read` and `live_read` helpers, about lines 132-149) with an exit-report helper that applies `merged_read` to the one live read every exit makes and keeps the first successful merged read for the report of that one run. Write scenario tests: a pull request merged inside the post-ready window halts once with `terminal_halted` reason `pr_not_open`, writes no push event and no ready call after it, and `merged_read` is true on the exit read; a `CLOSED` pull request, a failed live read and an `OPEN` pull request whose branch is gone (`open_check()` false) all give false (extend `test_a_merged_pr_with_a_deleted_branch_halts_before_the_push`, about line 2829, with the merged assertion); a resume over a log that already holds the merged halt reports again, writes no push event and no draft or ready call; a successful `MERGED` read followed by a failed final read still reports the merge and the last-read failure with zero pushes; an `OPEN` read followed by a `MERGED` read gives false then true. In `tests/pr_submit/test_pr_open_check.py` add a fence test that `pr_open_ok("MERGED", ...)` and `pr_open_ok("OPEN", branch, "")` stay False.

Covers: REQ-1593003, REQ-1593004, REQ-1593006, REQ-1593009

Acceptance criteria:
- A merged pull request ends the run with exactly one `terminal_halted` record with reason `pr_not_open` and no push after it, so remediation pushes still stop once the pull request is not open and the local fix commit stays named in the halt report (existing tests `test_guard_closed_merged_or_moved_head_forbids_mutation` and `test_a_merged_pr_with_a_deleted_branch_halts_before_the_push` still pass).
- Open, closed-without-merge, unreadable and missing-branch cases give a false merged result and send no merge alert; the first merged read of a run survives a failed last read; a resume repeats only the report line (repeated polls and resume do not duplicate an alert).
- The scenario tests use the existing `fake_gh` fixture and make no real merge, close, release or removal (a replay with stubbed external calls).
- `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py tests/pr_submit/test_pr_open_check.py -q` passes.

## Phase 2: Monitor report text

## Task 3: Split the exit row, add the merge_seen line and the no-wait sentences

Depends on: Task 1

In `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` section 6 replace the exit-table row `| PR closed or merged | terminal_halted | pr_not_open | The live state |` (about line 352) with two rows ("PR merged (the exit's live read passes merged_read)", and "PR closed without a merge, or its live state unreadable"), both `terminal_halted` with reason `pr_not_open`. After the table add three sentences: `merge_seen: pr=<N> repo=<REPO> state=MERGED observed=<UTC time>` is printed once at exit only when `merged_read` is true (a halt reason, the `pr_state` of a halt record, a missing branch or a failed read never prints it); the run never waits for a merge after its existing windows, never re-reads to look for one, and never runs `/sc:closeout` or `/sc:worktrees`, a merge it reports is finished by the coordinator; within one run the first successful merged read is remembered for the exit report, a later failed live read is reported separately and does not erase it, and a resume assumes nothing survived. Write the words MERGED and CLOSED without backticks anywhere in this ref. In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` add one Output Contract row for `merge_seen` after the `merge_guard_live` row (about line 284). In `tests/pr_submit/test_merge_guard_protocol.py` write the tests first: the two new rows are present and the old row is gone; exactly one table line starts with a `merge_seen` row in `SKILL.md`; the no-wait and no-closeout sentences are present; the ref holds no backticked MERGED or CLOSED; an optional test that every line of `SKILL.md` and `refs/*.md` naming `/sc:closeout` or `/sc:worktrees` also says "never". Do not edit `test_every_action_name_in_the_tables_is_a_guard_action` (about lines 312-317): it treats every backticked upper-case word except OPEN as a guard action.

Covers: REQ-1593002, REQ-1593004, REQ-1593007

Acceptance criteria:
- The exit report names a verified merge on one `merge_seen` line and the halt is unchanged (`terminal_halted`, reason `pr_not_open`, nothing pushed, the local commit that holds unpublished fixes is still named), so the monitor reports the merge and never invokes closeout or worktrees and adds no new monitoring system.
- The protocol tests fail on the old text (old row present, sentences absent) and pass after the edit; `test_every_action_name_in_the_tables_is_a_guard_action` still passes unchanged.
- `uv run pytest tests/pr_submit/test_merge_guard_protocol.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:284

## Phase 3: Launched agent report path

## Task 4: Carry a seen merge in the agent's single completion message

Depends on: Task 3

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` edit block `submit` step 7 (about line 56): when the run of the monitor printed `merge_seen`, the last step's completion message body starts with the sentence `Pull request <number> in <R> merged.` using the number on the `pull_request:` line (`<R>` is the placeholder the template code already fills), and nothing else is run for the merge; (R2:F6) this merge sentence goes on its own line after step 7, which stays a whole unchanged line. Edit block `result` (about line 91): the completion call is sent once; when it fails or its result is unclear it is not sent again and the final message ends with the line `completion send uncertain: exit <code>`, the code printed only when one was observed; (R2:F6) as a new sentence after "when that is the truth." (its period kept) add that a run whose monitor report printed `merge_seen` and had no other failure never writes `failed` or `blocked` for the merge alone, it writes `succeeded` when the acceptance criteria are met or `partial` when criteria remain, and a separate real failure keeps its truthful outcome. The three result lines and the plain-words rule for the body (no tool or command name, no word ending in `.claude`) stay. In `tests/skills/test_launch_prompt_handoff.py` write the tests first: block `submit` holds `merge_seen` and the sentence; block `result` holds `completion send uncertain` and the outcome rule; the result block still lists exactly the three keys (`test_c9_result_block_still_three_lines`, about line 388, still passes); the new sentences hold no word the plain-words rule forbids. (R2:F6) The new text names no "orca", `--monitor`, `/sc:pr-submit`, `git push` or `git commit`, which protects the pins in `tests/skills/test_launch_prompt_handoff.py` (about lines 90-93, 203, 452 and 617-621) and `tests/skills/test_issue_protocol.py` (about line 358). (F3) In the same step move the whole-file sha256 pin of `templates/launch-prompt.md` in `tests/skills/test_issue_protocol.py` (about lines 2609-2623, checked by `test_stage_text_is_unchanged`, about lines 2669-2676) to the sha256 of the edited file, with a comment that names the previous digest and says the card-moving text (the `stage.md` clause at about lines 32 and 68) is unchanged.

Covers: REQ-1593002, REQ-1593006

Acceptance criteria:
- A launched agent whose monitor run printed `merge_seen` sends one completion message that starts `Pull request <number> in <R> merged.`; an unclear send is never repeated and is visible in the final message, so an uncertain delivery is not silently called successful.
- `result.md` keeps exactly three lines and the outcome rule does not turn a real failure into success.
- The new tests fail on the old template and pass after the edit; `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_protocol.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:56

## Task 5: Keep a number-holding result file at a stage start

Depends on: Task 4

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` change the stage-start step at about line 32 ("first delete `.dev/issues/<N>/result.md` if it exists") and the same step in block `planfull` at about line 68 to: at a stage start, if `.dev/issues/<N>/result.md` exists, rename it to `result.done` when its `pull_request:` line holds a number, and delete it otherwise. Move the two pins that read the old phrase in the same step: `tests/skills/test_worker_contract.py` (about line 6150, a `_LAUNCH_PROMPT.read_text()` assertion) and `tests/skills/test_issue_orca_worktree.py` (about line 1399, the assertion on "delete `.dev/issues/302/result.md` if it exists"): both now assert the rename wording, red on the old template. (F3) The third pin moved is the whole-file sha256 of `templates/launch-prompt.md` in `tests/skills/test_issue_protocol.py` (about lines 2609-2623, `test_stage_text_is_unchanged` about lines 2669-2676): move the digest Task 4 recorded to the sha256 of the edited file, with a comment that names that previous digest and says the card-moving text (the `stage.md` clause at about lines 32 and 68) is unchanged.

Covers: REQ-1593005

Acceptance criteria:
- A `result.md` holding `pull_request: 812` at a stage start becomes `result.done` so the number can still be saved by the coordinator when no coordinator ran in between (the repository and pull request identity are kept), and one holding `none` is deleted.
- Both pins fail on the old template text and pass on the new; `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py tests/skills/test_issue_protocol.py -q` shows no new failure from these pins.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:32

## Phase 4: Coordinator Post-merge finish

## Task 6: Add the collector step that saves every pull request number

Edit `src/superclaude/core/WORKER-CONTRACT.md`, sub-bullet "Saved number and notice" (about line 479) and the Merge check (about line 480). Replace "at the wake that first reads the file, before and independent of `complete` and of the rename of `result.md` to `result.done`, so a refused `complete` does not lose it. `result.done` keeps that line and is the fallback when the run note holds no number." with a save step that runs at every start, wake and wait timeout right after the `pending-list` read and before step (1) of any issue, whatever `claim-status` later shows: it reads every `result.md` row that `pending-list` prints and the `.dev/issues/<N>/result.done` in the `worktree_path` of each of the issue's handoff records (about lines 457 and 462; `pending-list` never lists `result.done`), and saves every `pull_request:` number that is not saved and has no merge-asked mark, with that file's `outcome:` word; (R2:F8) at a start and at a wait timeout the coordinator first runs the `pending-list` read once, a sentence written in this Post-merge finish sub-bullet, not in the Wake order bullet, and without copying the files-row parenthetical. In the same sub-bullet replace "shows `outcome: succeeded` and a `pull_request:` line that holds a number" with "shows any outcome word and a `pull_request:` line that holds a number, and records the outcome word with it"; append that the notice is sent only for a number saved from `outcome: succeeded`; replace "A later completion for the same issue replaces the saved number" with "A later completion for the same issue adds its number beside the saved ones, and each number keeps its own marks"; append that saving reads only the file and needs no grant row (an issue with no grant row still has its number saved and checked, only the closeout it would start is refused) and that saving is not acting (a number found in any readable copy is saved, an incomplete scan is reported as incomplete; `complete` and stage progress keep "reported, not acted on" for a row whose `copies` is above 1). In the Merge check delete the clause "or, when it holds none, whose `result.done` names one". Move the pins in `tests/skills/test_worker_contract.py` in the same step: remove the entry for "or, when it holds none, whose `result.done` names one" (about line 6379); (F1) delete the two `saved_number` entries of `_PM_PHRASES` that pin the replaced sentence (about lines 6359 and 6360); replace the `_PM_MUTATIONS` pair whose old side is "`result.done` keeps that line and is the fallback when the run note holds no number" (about line 6660) with a pair on the new text (revert "adds its number beside the saved ones" to the old replace sentence); change the `_PM_WALKTHROUGH` phrases "before and independent of `complete`" (about line 6776) and "`result.done` keeps that line and is the fallback" (about line 6783) to "before step (1) of any issue" and "in the `worktree_path` of each of the issue's handoff records"; replace "A later completion for the same issue replaces the saved number" at both places (about lines 6389 and 6798); add `_PM_PHRASES` entries "shows any outcome word", "The notice is sent only for a number saved from `outcome: succeeded`", "adds its number beside the saved ones", "needs no grant row", "before step (1) of any issue", "in the `worktree_path` of each of the issue's handoff records", "Saving is not acting" and (R2:F8) "first runs the `pending-list` read once", and `_PM_MUTATIONS` pairs that revert each to its old text or delete it; each mutated block must make `_pm_problems` non-empty.

Covers: REQ-1593005, REQ-1593006

Acceptance criteria:
- The contract text saves the number of a `partial`, `failed` or `blocked` result without a grant row and without waiting for `complete`, adds a second pull request's number beside the first instead of replacing it, and reads `result.done` through the handoff record, so two pull requests for one issue stay separate and a merged pull request is not lost to a Status move that renames the file first.
- A number saved from a non-succeeded result never earns the "work is done, up and green" notice.
- `test_post_merge_finish_states_every_rule` fails on the old text and passes on the new; every mutation pair is flagged; `_PM_ORDER` and the existing sub-bullet order are unchanged.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:487

## Task 7: Widen the Merge check trigger and fix its read, its errors and its question order

Depends on: Task 6

Edit the Merge check in `src/superclaude/core/WORKER-CONTRACT.md` (about line 480). Replace "At each wake, for an issue whose run note holds a pull request number" with "At every start, wake and wait timeout, for each pull request number an issue's run note holds" (the phrase the ask-net check already uses at about line 165), "is retried at the next wake, once per wake and never in a loop" with "is retried at the next start, wake or wait timeout, once per turn and never in a loop", and "with <PR> as its argument" with `https://github.com/<the issue's repo>/pull/<PR>` as its argument, run "in the coordinator's own checkout of the issue's repository"; (R2:F9) reword the `UNKNOWN` clause, keeping the new retry wording above, to say: `UNKNOWN` sets no merge-asked mark; with reason `gh_failed` or `bad_json` it reports nothing and is retried; with reason `foreign_repo`, `no_origin`, `usage` or `no_jq` it is told to the person once per number and reason, recorded as a told mark in the run note keyed by pull request number; note that the script also runs `git fetch` (`branch-landed.sh` about line 204). Replace "the coordinator asks the person "Pull request <PR> merged. Run `/sc:closeout <PR>`?" and sets the mark for that number." with the print-then-mark wording: the coordinator first prints the question as chat text in that turn and sets the mark for that number only after that print; the turn's last message shows the question again with ordinary formatting, as the output style requires; the mark means the question was shown, never that the person read it (keep the exact substring "and sets the mark for that number"). Add one sentence: a `worker_done` body that says a pull request merged is a hint only, the coordinator acts on the saved number and its `branch-landed.sh` token, a sentence whose number differs from the `pull_request:` line or a result with `pull_request: none` is told once as missing or mismatched identity and starts nothing, and an `OPEN` or `UNKNOWN` read after such a hint is noted once; replace "when the person says a pull request merged" with "when the person or a merge alert says a pull request merged". Add no new sub-bullet. Pins in `tests/skills/test_worker_contract.py`: move about lines 6374 and 6378 to the new phrases, add entries for "At every start, wake and wait timeout, for each pull request number", "once per turn and never in a loop", "first prints the question", "only after that print", "as the output style requires", "is a hint only", "in the coordinator's own checkout of the issue's repository" "told to the person once per number and reason" and (R2:F9) "recorded as a told mark", keep the substrings at about lines 6380, 6390, 6696 and 6698, and add mutation pairs (revert the trigger phrase to "At each wake"; delete "is a hint only"; delete "only after that print"), and (R2:F7) instead of a reorder mutation pair, which `_pm_problems` (about lines 6535-6544) cannot flag, a dedicated check that "first prints the question" comes before "sets the mark for that number" in the Merge check.

Covers: REQ-1593003, REQ-1593005, REQ-1593006, REQ-1593007

Acceptance criteria:
- The Merge check runs at every start, wake and wait timeout, reads the pull request through the full URL so a foreign repository gives `UNKNOWN reason=foreign_repo` that is told once instead of retried for ever, prints the question before it sets the mark, treats a merge sentence as a hint, and still asks before closeout (only the person's yes starts closeout, under the issue's grant row), so a repeated delivery asks once.
- `test_post_merge_finish_states_every_rule` fails on the old text and passes on the new; the pins at about lines 6380, 6390, 6696 and 6698 still find their substrings; each new mutation pair is flagged.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:480

## Task 8: Save the number of a pull request the coordinator opens itself

Depends on: Task 7

In `src/superclaude/core/WORKER-CONTRACT.md` standing order O3 (about line 330) append: the coordinator saves that pull request's number in the issue's run note, from the `pr_url` its own `/sc:pr-submit` run prints, as the Saved number and notice sub-bullet says, and when that run's exit report prints `merge_seen` it runs the Merge check for that number in the same turn. In `tests/skills/test_worker_contract.py` add a phrase check that the O3 bullet contains "saves that pull request's number in the issue's run note", red on the old text.

Covers: REQ-1593005

Acceptance criteria:
- A pull request opened by the coordinator under O3 is saved at once and checked like any other, and it stays separate from the worker's own pull request for the same issue.
- The new check fails on the old O3 bullet and passes after the edit; `uv run pytest tests/skills/test_worker_contract.py -q` shows no new failure from it.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:330

## Task 9: State the coverage guarantee with its named limits

Depends on: Task 8

In `src/superclaude/core/WORKER-CONTRACT.md` append to the Post-merge finish lead (about line 478): every pull request number the coordinator learns for an issue (a result file of any outcome including `result.done`, or its own O3 run) is saved and read at every start, wake and wait timeout until it holds a merge-asked mark, and a merge made while no coordinator session runs is found at the next start. Add the named limits in the same place: a pull request read `CLOSED` and later reopened is not read again (and in the Merge check "(closed without a merge; GitHub cannot find the pull request)" becomes "(closed without a merge, and not read again if it is reopened; GitHub cannot find the pull request)"); the saved number is the one the agent wrote, a wrong number reads `NONE` (told once) or asks about another pull request, and the person's yes is the guard; the merge and cleanup questions are shown in the turn that raises them and the decision view does not list them afterwards; a pull request named by two issues is asked once per issue; where the run note is stored is not defined in code, so an O3 number that lived only in a lost note is not found again; there is no cap on reads; and the fall-back limit "a pull request whose agent stopped before writing `result.md` is not learned". In `tests/skills/test_worker_contract.py` add phrase entries for "until it holds a merge-asked mark", "found at the next start", "not read again if it is reopened", "the person's yes is the guard", "the decision view does not list them afterwards", "asked once per issue" and "is not learned". Do not change the Not-done result, Terminal settlement, Terminal accounting or Cleanup sub-bullets.

Covers: REQ-1593007, REQ-1593008

Acceptance criteria:
- The contract states which merges are learned and each known gap in plain words, so the guarantee is not overstated, and the existing hand-back, terminal settlement, archive-before-retire and exact-worktree approval rules stay as written (a not-done, partial or stopped closeout still keeps the work and no forced removal is introduced).
- The new phrases fail on the old text and pass on the new; the existing `_PM_ORDER` and `_PM_MUTATIONS` tests stay green.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:478

## Task 10: Replay the finish route over stubbed script answers

Depends on: Task 9

In `tests/skills/test_worker_contract.py` add one test-local replay whose switches are read from the Post-merge finish text (trigger set, collector order, outcomes saved, add-or-replace, print-then-mark) and whose `branch-landed.sh` answers are a stubbed token list (the stub covers the whole script, including its `git fetch`). Rows: a succeeded result merged in the window with zero, one and two `worker_done` deliveries and a coordinator restart starting from a one-number note: exactly one question, one closeout after a stubbed yes and one cleanup question each; a `partial` result with no grant row merged after the monitor stopped and seen at a wait timeout: one question, zero closeouts, the person told; an O3 pull request: one question; two pull requests for one issue, the first merged after the second was saved: two questions, each naming its own number; negatives `OPEN`, `CLOSED`, `NONE`, `UNKNOWN`, a mismatching merge sentence: zero questions and zero closeouts, and a `CLOSED` number later reopened and merged: zero questions (the named limit); a crash between the print and the mark: one repeated question, never zero; a stage start with `partial` and number 812 and no coordinator running, then a start: one question; saved number 700 `OPEN` and a new `result.md` with number 731 renamed by a Status move: one question for 731; two copies holding 812 and 815: one question per merged number; a stubbed `UNKNOWN reason=foreign_repo`: one notice and none at the second wake. Each row must give zero questions on the old text where the plan says so (partial without grant row, O3, stage start, Status move, two copies); (F2) the two-pull-request row gives 1 question on the old text (the second number replaces the first) and 2 on the new text.

Covers: REQ-1593006, REQ-1593008, REQ-1593009

Acceptance criteria:
- On a merged, done and authorized case the replay shows exactly one question, one closeout request and one cleanup request, and repeated polls, deliveries and resume do not duplicate them; (R2:F5) a row with zero `worker_done` deliveries still gives exactly one question, and the send-once rule and the visible uncertain line are Task 4's check.
- (R2:F4) The existing walkthrough cases "a not-done result writes remaining.md and sends once", "partial or stopped keeps with not-releasable" and "an unclear closeout keeps the terminal" in `tests/skills/test_worker_contract.py` (about lines 6792, 6828 and 6832) still pass; no replay row merges, closes, releases or removes anything (stubbed external calls only).
- The replay fails on the old contract text for the rows named above and passes after Tasks 6 to 9; `uv run pytest tests/skills/test_worker_contract.py -q` passes.

## Phase 5: Output style

## Task 11: Add the output-style sentence for Post-merge finish questions

Depends on: Task 10

In `src/superclaude/output-styles/pragmatic.md`, in the decision-view exception bullet (about line 46), insert before its last sentence "This exception covers no other coordinator message": "A turn that raises a question of the coordinator contract's Post-merge finish (the merge question or the cleanup question) also uses ordinary formatting and shows that question in full." The bullet must stay one line and the four hashed sweep sub-bullets stay unchanged. In `tests/commands/test_sweep_command.py` (the test about line 621, `test_style_decision_view_exception_applies_only_to_an_automated_clean_check`, and the one-line check about line 608) assert the new sentence is in the decision bullet and the bullet has no newline; the hashes at about lines 54-59 and 591-595 are not edited. Then run `uv run python src/superclaude/cli/pragmatic_helper.py --check`; the decision bullet is outside the marked helper blocks so no drift is expected, and if the check reports drift run `--write` and include the regenerated `src/superclaude/output-styles/pragmatic-helper.md`.

Covers: REQ-1593006

Acceptance criteria:
- An automatic coordinator turn that raises a merge or cleanup question prints the question instead of only the outstanding-decision list, so the question is not silently left out of the reply while its mark is set.
- The new assertion fails on the old style file and passes on the new; the one-line check and the four sweep hashes still pass; `pragmatic_helper.py --check` exits 0 (after `--write` if it was needed).
- Start state: none, launch path unchanged: src/superclaude/output-styles/pragmatic.md:46

## Phase 6: Follow-up record

## Task 12: Write the follow-up and open-decision record

Depends on: Task 11

Write `./artifacts/follow-ups.md` in this package: for each follow-up one title and one paragraph that a coordinator can paste into an issue, with the exact limit sentence it comes from in `src/superclaude/core/WORKER-CONTRACT.md`: (a) reopened pull requests (a separate "told" mark so `CLOSED` and `NONE` do not consume the merge-asked mark); (b) a head-branch identity check at save time; (c) a durable listing of the merge and cleanup questions on the decision view; (d) the branch read (RCV-8: `gh pr list --head <recorded branch> --state all` at each existing trigger for a claimed issue whose pull request is not learned, saved with outcome `unknown`, new scope that needs the owner's yes); (e) where the run note is stored. Add a section "Open owner decisions" with two entries (the branch read; reopened pull requests), each with what yes does and what no does, and a section "Chain" that lists the paths of the brainstorm output `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/merged-requirements.md`, the design `.dev/brainstorms/20261222-040335-pr-submit-merge-alert/design-spec.md`, this plan and its review report.

Covers: REQ-1593001

Acceptance criteria:
- The file lists the five follow-ups with their limit sentences and the two open owner decisions, and names the brainstorm, design and reviewed plan that precede the implementation (a brainstorm proposes the specification, design and a reviewed workflow plan come before implementation).
- Every limit sentence quoted in the file appears word for word in `src/superclaude/core/WORKER-CONTRACT.md` after Task 9.
