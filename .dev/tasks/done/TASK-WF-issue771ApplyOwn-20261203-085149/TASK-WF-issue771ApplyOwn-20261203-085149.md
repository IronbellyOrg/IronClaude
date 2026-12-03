---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue771ApplyOwn-20261203-085149
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue 771: apply owner-approved amendment A5 (SUBMIT_AUTHORIZED True)

Source: ./source.md
Goal: Level `full-submit` can be reserved and started, so a launched agent writes its own pull request number, and no code, test, contract, skill or design text still says A5 is waiting or that `full-submit` is refused.

## Constraints

- The owner approved A5 on 2026-12-03 in chat, recorded at https://github.com/IronbellyOrg/IronClaude/issues/771#issuecomment-7372570791. Cite that record wherever a text says A5 is approved.
- Keep the switch `SUBMIT_AUTHORIZED` and the reason `submit-not-authorized` in `handoff.py`; only the value changes.
- Do not reword R38 text; that belongs to issue 774.
- Edit only `src/` and `tests/` and `docs/`; never edit or stage a path under `.claude/` (run `make sync-dev` for the mirror). Installed texts name no `src/superclaude/...` path.
- No pull request, merge or push to SuperClaude-Org; the pull request goes to `IronbellyOrg/IronClaude` through `/sc:pr-submit --monitor 3`.
- The owner ruled "Yes" on 2026-12-03 (chat, answering the DECISION NEEDED of this plan's review) that this pull request also reconciles the outward-action rules for level `full-submit` only, in Phase 5. Levels `none`, `worktree` and `full` keep every outward action off (B2).

## Phase 1: Open the switch and its code tests

## Task 1: Switch SUBMIT_AUTHORIZED to True in handoff.py

In `src/superclaude/cli/issue_pipeline/handoff.py` (line 525-527) set `SUBMIT_AUTHORIZED = True` and replace the comment above it so it says the owner approved amendment A5 on 2026-12-03 (issue 771) and that setting the value back to False restores the refusal. Leave the check in `mark` (line 622-623) and the `submit-not-authorized` entry (line 57) unchanged. The only production caller of `mark` is `action` in `src/superclaude/cli/issue_pipeline/cli.py` (verb `handoff-mark`); it needs no change.

Acceptance criteria:
- `handoff.mark` on a `full-submit` record at revision 1 with `reserve_sets()` returns status `written`, state `start-reserved` and creates the start-intent file.
- The comment at `handoff.py:525-526` no longer says the approval is outstanding.
- Task 1 is checked by the reservation bullet above; the issue-pipeline suite is run at Task 3 (B1).

## Task 2: Update test_handoff.py for the open switch

Depends on: Task 1

In `tests/issue_pipeline/test_handoff.py` section "full-submit refusal switch" (lines 810-855): change line 816 to `assert ho.SUBMIT_AUTHORIZED is True`; turn `test_full_submit_reservation_is_refused_while_the_switch_is_false` (line 820) into a test that patches the switch to False with `monkeypatch` and still sees `blocked` / `submit-not-authorized`, revision 1, state `handed-off`, no intent file and an unchanged record; turn `test_full_submit_reservation_succeeds_with_the_switch_patched_true` (line 833) into a test of the default, with no patch. Rename the three tests so their names match what they now assert.

Acceptance criteria:
- A default-switch test shows `status == "written"`, `revision == 2` and the intent file for a `full-submit` record.
- A test with the switch patched to False shows the old refusal, so the guard in `mark` stays covered.
- `test_other_levels_are_unaffected_by_the_switch` and `test_brief_build_still_accepts_full_submit` pass unchanged.
- `uv run pytest tests/issue_pipeline/test_handoff.py -q` passes.

## Task 3: Update test_handoff_cli.py for the open switch

Depends on: Task 1

In `tests/issue_pipeline/test_handoff_cli.py` change `test_full_submit_is_created_listed_and_its_reservation_is_refused` (lines 224-240): the `handoff-mark --to start-reserved` call on the `full-submit` record now returns status `written` with `revision` 2 and state `start-reserved`, and the `.start-intent` file exists. Rename the test. Add a second test that patches `superclaude.cli.issue_pipeline.handoff.SUBMIT_AUTHORIZED` to False before the call and keeps the old assertions (blocked, `submit-not-authorized`, revision 1, no intent file).

Acceptance criteria:
- The CLI test shows a `full-submit` reservation going through at the default.
- The patched-False test shows `blocked` / `submit-not-authorized` with no start-intent file and revision 1 in `handoff-show`.
- `uv run pytest tests/issue_pipeline -q` passes.

## Phase 2: Coordinator contract and its pins

## Task 4: Rewrite the three A5 statements in WORKER-CONTRACT.md

Depends on: Task 1

In `src/superclaude/core/WORKER-CONTRACT.md` change three places; the first and the third say the owner approved A5 on 2026-12-03 (issue 771) (B3):
- Line 300 (Git and GitHub ownership, last sentences): replace "The go for level `full-submit` is not given ... so a `full-submit` start is refused until then." with a sentence that the go for level `full-submit` is given as the Full Submit rules above describe, and that the launched agent records its own pull request number on the `pull_request:` line of its result file.
- Line 402 (H3 Eligibility): delete the sentence "Level `full-submit` is refused here, before `adopt-create`, with `blocked:submit-not-authorized`, so a refusal leaves no adoption row; it stays refused until the owner approves amendment A5." and put no replacement sentence at H3; the only code refusal is the `submit-not-authorized` reason of the H7 `handoff-mark --to start-reserved`, which fires only while `SUBMIT_AUTHORIZED` is false, and the H6 and H7 text stay as they are (B3).
- Line 421 (Saved number and notice): replace the last sentence "Until amendment A5 is approved no agent in scope writes a pull request number, so this notice and the merge check stay dormant." with a sentence that, since amendment A5 was approved, a launched agent at level `full-submit` writes its pull request number in `result.md`, so the notice and the merge check run as written.
Every other word of the Post-merge finish bullets (saved number, notice-sent mark, idle probe, checks read, merge check, tokens) stays as it is.

Acceptance criteria:
- `grep -n "stays refused\|until the owner approves\|stay dormant\|Until amendment A5" src/superclaude/core/WORKER-CONTRACT.md` prints nothing.
- Lines 421 and 422 keep every phrase listed in `_PM_PHRASES` of `tests/skills/test_worker_contract.py` except the dormant one replaced by Task 5.
- The text contains no `src/superclaude` path.

## Task 5: Re-pin the notice phrase in test_worker_contract.py

Depends on: Task 4

In `tests/skills/test_worker_contract.py` (the `_PM_PHRASES["notice"]` list, line 4823) replace the phrase "so this notice and the merge check stay dormant" with the new phrase written by Task 4 for line 421, so the test pins that the notice and merge check run once a launched agent writes its number. Check the mutation tests that use `_PM_PHRASES` (search the file for `_PM_PHRASES` and `dormant`) and update any anchor that quoted the old sentence.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes.
- Removing the new sentence from an in-memory copy of the contract makes the pin test fail.
- No test in the file still names "dormant".

## Task 6: Remove the H3 refusal pin from test_issue_handoff_agreement.py

Depends on: Task 4

In `tests/skills/test_issue_handoff_agreement.py` delete the H3 regex assertion at lines 105-107 (the comment and the `re.search` for "`full-submit` is refused here, before `adopt-create`"), delete the helper `_move_full_submit` (lines 167-178) and delete the `MUTATIONS` entry `full-submit-after-adopt-create` (line 224). Keep the assertions that `adopt-create` appears only in H6 and that `full-submit` is not in H6 (lines 108-110) (B3).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_handoff_agreement.py -q` passes.
- The file no longer names `submit-not-authorized`, `amendment A5` or `_move_full_submit`.

## Phase 3: Skill and command text

## Task 7: Update the two statements in sc-issue-protocol refs/claim.md

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: line 125, replace "is recorded the same way but stays refused until the owner approves contract amendment A5" with a statement that it is recorded and started the same way (contract amendment A5 was approved on 2026-12-03). Line 183 has two statements: in the manual-launch sentence replace "never pass `--submit` by hand, because the submit level stays refused until the owner approves contract amendment A5" with "never pass `--submit` by hand: the coordinator starts level `full-submit` through the handoff duty"; in the final-output sentence for `full` with `--submit` replace "The coordinator refuses this level until the owner approves contract amendment A5; once approved it commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges." with "It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges." Check line 155, 161 and 174 for other refusal wording of full-submit and change only a sentence that says it is refused for lack of A5.

Acceptance criteria:
- `grep -n "A5" src/superclaude/skills/sc-issue-protocol/refs/claim.md` prints only a mention that A5 was approved, or nothing.
- `uv run pytest tests/skills -q -k "issue"` passes (the skill text tests that read claim.md).

## Task 8: Update the A5 sentence in the sc:issue command

Depends on: Task 1

In `src/superclaude/commands/issue.md` line 16 replace "Level `full` with `--submit` is built but refused by the coordinator until the owner approves contract amendment A5." with a sentence that level `full` with `--submit` is started by the coordinator like the other governed levels (contract amendment A5 approved on 2026-12-03). Change nothing else on that line.

Acceptance criteria:
- `grep -n "A5" src/superclaude/commands/issue.md` prints nothing or only the approval mention.
- `uv run pytest tests/commands tests/skills -q -k "issue"` passes.

## Phase 4: Design documents

## Task 9: Update the closeout coordinator route design

Depends on: Task 4

In `docs/designs/issue-closeout-coordinator-route.md`: rewrite F12 (line 26) to say that, with amendment A5 approved on 2026-12-03 and `SUBMIT_AUTHORIZED = True`, a launched agent at level `full-submit` writes its pull request number (the `submit` block of `launch-prompt.md` opens it through `/sc:pr-submit --monitor 3` and the `result` block writes `pull_request:`), while level `full` opens no pull request and level `worktree` bans `/sc:pr-submit`; update its source cells (`handoff.py` line numbers, `WORKER-CONTRACT.md` line numbers, `launch-prompt.md` lines) to the current ones; delete the paragraph "Waiting for amendment A5" (line 39) or replace it with one sentence that the notice and merge check run as soon as an agent writes a number; in section 4 (line 79) drop "until amendment A5 is approved no agent in scope writes a number, so the notice and the merge check stay dormant"; in section 5 item 1a (line 92) replace "the dormant-until-A5 sentence" with the new contract phrase; in section 8 item 5 (line 129) add a short line that the A5 wait ended on 2026-12-03 with the owner's approval on issue 771, without changing the quoted 2026-12-01 ruling.

Acceptance criteria:
- `grep -n "dormant\|Waiting for amendment\|waits for A5\|until the owner approves" docs/designs/issue-closeout-coordinator-route.md` prints nothing.
- Every `file:line` cell in F12 points at a line that holds the cited text on this branch.
- The design still says the notice is keyed on the saved number and the merge check runs first at each wake (D1 text is not reworded).

## Task 10: Update the claim pipeline flag design

Depends on: Task 4

In `docs/designs/sc-issue-claim-pipeline-flag.md` line 474 replace "Level `full --submit` is built but refused by the coordinator until the owner approves contract amendment A5." with a statement that level `full --submit` is started by the coordinator (contract amendment A5 approved on 2026-12-03, issue 771). Leave line 443 (an unrelated warning-precedence rule A5) and the other lines of the file untouched.

Acceptance criteria:
- `grep -n "approves contract amendment A5" docs/designs/sc-issue-claim-pipeline-flag.md` prints nothing.
- Line 443 still reads "A5, warning precedence (M-2)".
- `make lint`, `make sync-dev` and `make verify-sync` pass, and `git status --short` lists no path under `.claude/` except through the ignored mirror.

## Phase 5: Reconcile the outward-action rules for level full-submit (B2)

## Task 11: Add the level full-submit exception to the worker contract rules

Depends on: Task 4

In `src/superclaude/core/WORKER-CONTRACT.md` add exception sentences without editing the phrases that tests pin (`keeps every outward action off (WC-9)`, `plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers`, and `No outward action from a worker; local commits only by grant` stay verbatim; add new sentences after them). Line 23 (Governed work agent): add the sentence "At level `full-submit` only, it also commits, pushes its own feature branch and opens its pull request through `/sc:pr-submit --monitor 3`, under the Full Submit go of the Git and GitHub ownership rules (amendment A5, approved 2026-12-03)." Line 24 (Never-as-worker list): add at the end "The one exception is a governed work agent at level `full-submit`, which runs `/sc:pr-submit --monitor 3` in its own session under the Full Submit go; the coordinator and every other worker still never run it." Line 42 (WC-9): add at the end "The one exception is the governed work agent at level `full-submit` (line 23 of the definitions): the Full Submit go lets it commit, push its own feature branch and open its pull request, and nothing else." Line 299 (the sentence that PRs go only through `/sc:pr-submit --monitor 3` ... "never as a worker"; Read the line first and use its exact words): add "A governed work agent at level `full-submit` is the one exception (Full Submit go)." Name no `src/superclaude/` path in the installed text (B2).

Acceptance criteria:
- Lines 23, 24, 42 and 299 each name the level `full-submit` exception and no other level gets one.
- The three pinned phrases above are still present word for word (`tests/skills/test_worker_contract.py` lines 90 and 127).
- `uv run pytest tests/skills/test_worker_contract.py -q` passes.

## Task 12: Give the full-submit brief its own commit and outward-action lines

Depends on: Task 11

In `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` add two one-line sections after `[head]`: `[submit-commit]` holding "Local commit: authorized only for the submit steps of the launch prompt, after its regression gate passes; never on master or main." and `[submit-outward]` holding "Outward actions: only the push of your own feature branch and the pull request through /sc:pr-submit --monitor 3 that the launch prompt names; the coordinator performs every other push, merge, comment, install and paid run." In `src/superclaude/cli/issue_pipeline/brief.py` function `_governed` (lines 88-125) replace, when `level == "full-submit"`, the head line "Local commit: not authorized" with the `[submit-commit]` line and the head line starting "Outward actions: none" with the `[submit-outward]` line, in the same positions; every other level keeps the head as it is. In `src/superclaude/core/WORKER-CONTRACT.md` section 5 (Coordinator brief template), after the code block, add one sentence and the same two lines saying that at level `full-submit` the brief carries them in place of the lines "Local commit: not authorized" and "Outward actions: none ...". Update the header comment of the template (lines 6-7) to say the two replacement lines exist (B2).

Acceptance criteria:
- `brief.build(452, "implement", None, "a" * 32, "full-submit")` contains the two new lines and neither old line.
- The briefs at levels `none`, `worktree` and `full` still contain the old two lines and not the new ones.
- Section 5 of the contract carries the two new lines word for word.

## Task 13: Test the full-submit brief lines and the contract exception

Depends on: Task 12

In `tests/issue_pipeline/test_brief.py` add a golden test for the full-submit head (the two new lines in place of the old ones, every other head line equal to `HEAD`), a test that the `worktree` and `full` briefs keep the old lines, and extend the test that compares the template with section 5 of the contract so it also compares the two full-submit lines. In `tests/skills/test_worker_contract.py` add a pin test beside the `never-as-worker` and `WC-9` entries (around lines 86-138): each exception sentence of Task 11 must be present, with an in-memory mutation that deletes one exception sentence and must fail; keep the existing pins (B2).

Acceptance criteria:
- `uv run pytest tests/issue_pipeline/test_brief.py tests/skills/test_worker_contract.py -q` passes.
- Deleting the line-23 exception sentence from an in-memory copy of the contract makes the new pin test fail.
- `uv run pytest tests/issue_pipeline tests/skills -q -k "brief or worker_contract or handoff"` passes.
