Evidence for the close of #1057 (gathered 2026-12-03)

Checked against origin/integration at commit 36b2f9e068009793966e433c735665c9ebf93c34 (fetched 2026-12-03). Every line number below was read from that commit.

## Merged work

| PR | What it delivered | Merge commit | Checks on the head commit (e7adca660) |
|---|---|---|---|
| #1066, "feat(issue-watch): claim a Ready issue with no --stage (issue 1057)", merged 2026-12-02 16:40 UTC into integration | Ready as an acting Status (predicates.py), the no-stage prompt and its own closed pattern (launch.py), the Ready gate and the Ready to In progress start move (cycle.py, issue_pipeline claim_status, complete, cli), the new audit reason `ready_level_none` (audit.py), the claim protocol text and next-steps template, the design and setup docs, and the tests | 5eed1bd337d119516ddc8ab59f6eb67580ff9e94 | All six SUCCESS: Test on Python 3.10, Swarm imm acceptance lane, Swarm inv acceptance lane, Lint Plugin Sync and Dependency Checks, SuperClaude Doctor Check, Test Summary |

A search of all pull requests and of the integration history for "1057" found no other pull request for this issue. PR #1066 consists of two work commits (83eaa6b7b, e7adca660) plus the merge. Earlier pull requests #944 and #946 (issue 891) are the Implement precedent the issue body names; they are not delivery of this work.

## Criteria

Each Done-when item of the issue, in order.

1. Ready issue is eligible for the normal claim checks; missing prerequisites do not launch.
   - `src/superclaude/cli/issue_watch/predicates.py` lines 321 to 330: `ALLOWED_STATUSES` has six entries, with "Ready" last (line 327). `project_check` (line 333) passes an item whose Status is in that tuple and returns `project_mismatch` otherwise.
   - Test: `tests/issue_watch/test_predicates.py::test_fr007_one_live_item_in_an_allowed_status_passes` (parametrized, includes Ready, line 489).
   - Test: `tests/issue_watch/test_cycle.py::test_a_ready_item_launches_the_claim_without_a_stage__i1057` (line 6187) shows a Ready item that has the normal prerequisites reaching "launched". The label, approval, assignment and Project-item checks are the existing ones and are not changed by Ready (Ready is only added to the Status list); the per-gate tests for them are the pre-existing tests in `tests/issue_watch/test_cycle.py`. That the existing gate tests were not edited by PR #1066 is UNVERIFIED.

2. Ready with Pipeline Full builds `/sc:issue --claim <N> --pipeline full` with no `--stage`; Full Submit adds `--submit`; validation accepts exactly those forms and rejects malformed or injected text.
   - `src/superclaude/cli/issue_watch/launch.py` lines 40 to 45: `NO_STAGE_PROMPT_PATTERN` is `^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:worktree|full(?: --submit)?)$`. Lines 48 to 52: `prompt_allowed` accepts a string only when the stage pattern (line 33) or the no-stage pattern matches the whole text. Line 64: `READY_STATUS`. Lines 202 to 207: for Ready, `build_claim_prompt` returns the prompt without `--stage`, and raises `ValueError` at Pipeline None or empty. `launch_argv` (line 220) refuses any prompt that `prompt_allowed` rejects.
   - Tests in `tests/issue_watch/test_launch.py`: `test_1057_a_ready_claim_has_no_stage_and_needs_a_pipeline` (line 136, Worktree, Full and Full Submit give `worktree`, `full`, `full --submit`), `test_1057_the_no_stage_pattern_is_exact` (line 159), `test_1057_the_no_stage_pattern_refuses_a_stage_form_that_the_stage_pattern_takes` (line 174), `test_1057_prompt_allowed_takes_only_strings` (line 184), plus the existing `test_r23_prompt_rejects_an_unknown_status_or_pipeline` (line 103) and `test_r23_the_pattern_refuses_extra_text_and_a_submit_without_full` (line 122).
   - `tests/issue_watch/test_security_invariants.py` (lines 83, 122, 552) pins the three no-stage prompts as the only extra accepted forms and that a Ready claim never carries a level of none.
   - `tests/issue_watch/test_cycle.py::test_a_ready_item_launches_the_claim_without_a_stage__i1057` asserts the launched prompts are `/sc:issue --claim 9 --pipeline worktree`, `... full` and `... full --submit`.
   - `tests/issue_watch/test_cli.py::test_status_retry_command_is_valid_for_a_ready_claim_without_a_stage__i1057` (line 1032) covers the retry command for a kept no-stage prompt.

3. The claim does its usual assignment, accuracy check, summary, comments, recommendation and next-steps work; worktree creation and setup precede agent execution.
   - `src/superclaude/skills/sc-issue-protocol/refs/claim.md` line 102: a watcher claim of a Ready issue arrives without `--stage` and takes the no-stage path, where the claim invokes the recommendation skill to pick the chain. `SKILL.md` line 105 and `refs/chains.md` line 45 state the same no-stage rule. Line 103 covers the next-steps file and the `Stage:` and `Level:` lines for a no-stage claim.
   - Test: `tests/skills/test_issue_protocol.py::test_a_ready_claim_without_a_stage_and_its_stage_word_are_in_claim_md__i1057` (line 1460).
   - Scope of the proof: this is a text and mock-level check. The unchanged claim flow (assignment, accuracy check, comments) is the same flow the issue itself went through on 2026-12-02 (the claim and accuracy comments on #1057 were produced by a hand-typed claim without `--stage`). A watcher-driven Ready claim was not run (see "Not observed").

4. A Ready Full agent runs the recommended next steps to completed work without commit or push; a Ready Full Submit agent also commits, pushes and submits the PR, without merging.
   - Specified, not observed. The levels are defined in `src/superclaude/commands/issue.md` line 16 (`full` implements without a commit or a push; `full` with `--submit` also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`; nothing ever merges) and in the Ready row of `docs/designs/issue-watcher-status-pipelines.md` line 24 (Full: "the agent runs the whole recommended chain, no commit"; Full Submit: "as full plus push and /sc:pr-submit --monitor 3").
   - The launch guard and the three levels were observed live for ordinary claims on 2026-11-25 (OB-H3 runs W, F and FS, stated in `src/superclaude/commands/issue.md` line 16). Those were not Ready claims. Using them as proof for Ready is an inference, not an observation.
   - This criterion has no live proof for Ready. The owner overrode that requirement at close.

5. Existing Research, Spec, Plan, Implement and Debug mappings unchanged; a changed Status or Pipeline before launch prevents a stale prompt.
   - `launch.py` lines 33 to 37 (`PROMPT_PATTERN`) and 55 to 61 (`STAGE_OF_STATUS`) still hold only the five stage statuses; lines 208 to 211 still build the `--stage` prompt for them.
   - `src/superclaude/cli/issue_watch/cycle.py`: `_revalidate` (line 1240) re-reads the issue and the Project item; the prompt is built from the re-read item at lines 1407 to 1411 (comment: "a Status or Pipeline moved since examine can never launch the old command"), and a `ValueError` ends `prompt_invalid` (line 1413). The Ready gate is `_status_gate` (lines 1041 to 1050): a Ready item at Pipeline None, empty or "None" ends `ready_level_none`.
   - Tests: `tests/issue_watch/test_cycle.py::test_a_status_or_pipeline_moved_between_examine_and_launch_fails__r27` (line 2914), `test_a_status_moved_between_examine_and_launch_ends_revalidation_failed__f04` (line 5941), `test_a_ready_item_at_pipeline_none_starts_nothing__i1057` (line 6199), `test_a_claimed_ready_entry_stays_dispatched_while_the_item_is_at_ready__i1057` (line 6211).
   - Implement was kept intact on purpose: `predicates.py` lines 346 to 348 set `IMPLEMENT_SOURCE_STATUSES` to Backlog and In review (Ready is no longer a source of Implement, an owner decision of 2026-12-02). Tests: `tests/issue_watch/test_predicates.py::test_a_ready_item_moved_to_implement_is_not_an_implement_source` (line 641) and `test_implement_source_check_full_matrix` (line 624).

6. Ready's behavior documented and tested for all Pipeline values; None and Worktree boundaries kept.
   - `docs/designs/issue-watcher-status-pipelines.md`: line 9 (Ready acts, needs a Pipeline), the Ready row at line 24 (one cell per Pipeline value: None starts nothing, Worktree stops at the plan boundary, Full, Full Submit), the prompt table around lines 51 to 59, and section 14.11 starting at line 232 (the four owner decisions of 2026-12-02, design choices D1 to D6 and stated limits a to d).
   - `docs/designs/issue-watcher-setup.md` line 181 (a Ready issue needs a Pipeline of Worktree, Full or Full Submit; at None or empty nothing starts, `ready_level_none`) and line 380 (`ready_level_none` is the 76th audit reason).
   - Tests for all four Pipeline values: `test_1057_a_ready_claim_has_no_stage_and_needs_a_pipeline` (Worktree, Full, Full Submit), `test_a_ready_item_launches_the_claim_without_a_stage__i1057` (the same three) and `test_a_ready_item_at_pipeline_none_starts_nothing__i1057` (None, empty, "None").

## Tests

- Command: `uv run pytest tests/issue_watch tests/skills/test_issue_protocol.py -q`, run in a clean extract of origin/integration (git archive, no worktree, no change to the repository).
- Integration commit: 36b2f9e068009793966e433c735665c9ebf93c34.
- Result: 4104 passed in 46.81 seconds, 0 failed, 0 errors. Exit code 0.
- Deviation from the planned command: the archive has no `uv.lock`, so `uv run --frozen` stopped at once with "Unable to find lockfile". The run used `uv run --extra dev pytest ... -q -p no:cacheprovider` instead (dependencies resolved fresh, not from a lockfile).
- CI on the head commit of PR #1066 was green (six checks, listed above). CI on the merge commit 5eed1bd33 itself was not queried (UNVERIFIED).

## Live record

None found. Searches of GitHub issues in IronbellyOrg/IronClaude for a Ready claim that actually ran (terms: Ready claim live, ready_level_none, Ready Full, no --stage Ready) returned only #1057 itself, and no pull request other than #1066 mentions a Ready watcher run. The closeout comment on #1057 after the merge of #1066 (2026-12-02) says the same: "no live Ready run was observed, so how a Ready Full or Full Submit agent behaves from start to pull request is shown only by mocked tests". The live-test record in `docs/designs/sc-issue-launch-level-hook.md` and `src/superclaude/commands/issue.md` line 16 names runs W, F and FS of 2026-11-25 for ordinary claims; none of them is a Ready claim. A search of the issue tracker is not a search of every Project board or terminal session, so a Ready run that left no issue or pull request record would not appear here (UNVERIFIED).

## Not observed

- A real Ready claim at Pipeline Full run end to end by the watcher and coordinator: the agent works through the recommended steps and makes no commit and no push. Not run.
- A real Ready claim at Pipeline Full Submit: the agent also commits, pushes a feature branch and opens the PR, without merging. Not run.
- The Ready to In progress start move and the move to In review at the end of a Ready run (`--began-at ready`) were tested only with mocks (`tests/issue_pipeline/test_claim_status.py`, `test_complete.py`, `test_complete_cli.py`).
- A Full Submit claim started through the coordinator is refused until contract amendment A5 is approved: `src/superclaude/commands/issue.md` line 16 says "Level `full` with `--submit` is built but refused by the coordinator until the owner approves contract amendment A5." Closing #1057 does not approve A5, and the text of A5 was not found in the repository (UNVERIFIED). So the Full Submit half could only be observed by a by-hand launch or after that separate decision.
- The owner closed #1057 on 2026-12-03 and overrode the live-evidence requirement of its fourth Done-when item. This comment records what the repository proves, and does not claim more.
