---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue771ApplyOwn-20261203-084224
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

## Phase 1: Open the switch and its code tests

## Task 1: Switch SUBMIT_AUTHORIZED to True in handoff.py

In `src/superclaude/cli/issue_pipeline/handoff.py` (line 525-527) set `SUBMIT_AUTHORIZED = True` and replace the comment above it so it says the owner approved amendment A5 on 2026-12-03 (issue 771) and that setting the value back to False restores the refusal. Leave the check in `mark` (line 622-623) and the `submit-not-authorized` entry (line 57) unchanged. The only production caller of `mark` is `action` in `src/superclaude/cli/issue_pipeline/cli.py` (verb `handoff-mark`); it needs no change.

Acceptance criteria:
- `handoff.mark` on a `full-submit` record at revision 1 with `reserve_sets()` returns status `written`, state `start-reserved` and creates the start-intent file.
- The comment at `handoff.py:525-526` no longer says the approval is outstanding.
- `uv run pytest tests/issue_pipeline -q` passes after Tasks 2 and 3.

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

In `src/superclaude/core/WORKER-CONTRACT.md` change three places, each saying the owner approved A5 on 2026-12-03 (issue 771):
- Line 300 (Git and GitHub ownership, last sentences): replace "The go for level `full-submit` is not given ... so a `full-submit` start is refused until then." with a sentence that the go for level `full-submit` is given as the Full Submit rules above describe, and that the launched agent records its own pull request number on the `pull_request:` line of its result file.
- Line 402 (H3 Eligibility): keep the words "Level `full-submit` is checked here, before `adopt-create`", say `handoff-mark` refuses it with `blocked:submit-not-authorized` only while the `SUBMIT_AUTHORIZED` switch of the handoff module is false, that the switch has been true since the owner approved amendment A5, that a refusal leaves no adoption row, and drop "it stays refused until the owner approves amendment A5". Name no `src/superclaude/` path.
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

## Task 6: Update the H3 pins in test_issue_handoff_agreement.py

Depends on: Task 4

In `tests/skills/test_issue_handoff_agreement.py` change the H3 check (lines 105-110) so its regex matches the new "`full-submit` is checked here, before `adopt-create`" wording, and change `_move_full_submit` (lines 167-178) so its `sentence` is the exact new H3 sentence of Task 4 (including the `blocked:submit-not-authorized` clause). The mutation `full-submit-after-adopt-create` must still fail when the sentence moves after `adopt-create`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_handoff_agreement.py -q` passes, including the `full-submit-after-adopt-create` mutation case.
- The test no longer quotes "stays refused until the owner approves amendment A5".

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
