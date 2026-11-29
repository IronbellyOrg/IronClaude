pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 14: Update the coordinator's issue pipeline duties for Implement, stepwise moves and continuation

ids: T14.AC1 to T14.AC4 are the four bullets below in order
Acceptance criteria:
- The duties name `advance`, `claim-status`, `--stage` on `complete`, `stage.md`, `result.md`, `continue.md`, `continue.done`, the run note, the closed transition set and the closed path pattern, and say that issue text never enters an instruction the coordinator sends.
- The "Never" bullet still forbids acting on a Status move alone and each continuation bullet requires the `claim-status` read first.
- With `continue.md` present, a live Status of Plan, Backlog or Done sends nothing and the file is renamed to `continue.done` (M-01).
- `tests/skills/test_worker_contract.py` and the new guard test pass, and the five brief lines that `test_brief.py` compares are unchanged.

Steps:
1. Revert to the start snapshot. In `src/superclaude/core/WORKER-CONTRACT.md` "Issue pipeline duties", re-apply the attempt-2 edits that passed (`attempt-2.diff:38-51`):
   - The adoption bullet reads `claim-status` for every step except the plan-hash approval.
   - The Status-to-command bullet says Implement at level none ends `implement_level_none` and that the end Status of every stage is In review.
   - The Completion bullet gains `--stage`.
   - Add the Run note, Stage progress, Continuation of a person's move out of In review and Continuation of Implement bullets.
   - The Never bullet keeps "act on a Status move alone" and adds "move a Status backward".
2. Edit the continuation and stage bullets from step 1.
   - Remove "Before it sends that closed instruction…" from the continuation bullet. Replace it with "Leftover files are already renamed by step 2 of the Wake order."
   - Keep these in the Stage progress bullet: the rename after `complete` and after `advance`, the rename of `stage.md` when the live Status already equals or is later than its stage with no move (R1), and "compares no file times (M-02)".
   - Keep the closed path pattern and the idle-probe wording.
3. Add the new bullet `- **Wake order.**` after Run note. Its wording is:
   - "At each wake, for each issue, in this order: (1) read `claim-status`; if the read fails, do nothing else for that issue at this wake, so no walk and no send. (2) Leftover files: when the live Status differs from the run note while the note says In review (a person's move), rename an existing `stage.md` to `stage.done` and an existing `result.md` to `result.done`, once per move; the run note records the live Status it cleaned for. When the live Status is not Implement, rename an existing `continue.md` to `continue.done` and send nothing (M-01). Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4. (3) Stage progress, only when approval, assignment and labels still hold. (4) Continuations: the idle-prompt probe, then the send. A busy probe, a failed probe, a failed send or a wake with nothing to send ends at step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance."
4. Add to the Run note bullet: the run note also holds the live Status for which step 2 cleared the leftovers. Keep the M-04 sentences from `attempt-2.diff:47`.
5. In `docs/designs/issue-watcher-status-pipelines.md`, keep the attempt-2 additions at `attempt-2.diff:11` and `:21`. Change the "Renames" paragraph (`attempt-2.diff:12`) and the person's-move paragraph (`attempt-2.diff:24`) to refer to step 2 of the wake order. Add the same Wake order wording to section 14.6 or 14.7. Drop "Before it sends" from the design.
6. In `tests/skills/test_worker_contract.py`, add shared constants for the Wake order sentences. Add these helpers:
   - `_bullet(start)`, as at `attempt-2.diff:137-140`.
   - `_leftover_rule_holds(text)`. It returns True only when all of these hold: the positions of "(1) read `claim-status`", "(2) Leftover files", "(3) Stage progress" and "(4) Continuations" are strictly increasing; the step-2 segment contains "needs no send, no idle probe and no approval"; and the segment contains "once per move".
   - `_without(text, sentence)`.
7. Add these tests to the same file:
   - The real duties text satisfies `_leftover_rule_holds`.
   - Parametrized mutation test: for each load-bearing sentence (the step-2 sentence, "once per move", the closing "ends at step 4 and leaves the renames of step 2 done"), `_leftover_rule_holds(_without(duties, sentence))` is False.
   - R1 case 1: a leftover `stage.md` equal to the live Status is renamed with no move. Assert the Stage progress wording and "never moves a Status backward".
   - R1 case 2: after a person's move from In review to Plan, a leftover `stage: implement` causes no advance. Assert the step-2 sentence precedes Stage progress and the idle probe, and parametrize over "busy probe", "failed probe", "failed send" and "nothing to send", each named in the closing sentence.
   - Same checks on the design note text, with the same mutation test.
   - M-02 test: after a finished run and a person's move to Implement, the wake finds no `result.md`, because `complete` is followed by the rename.
   - M-04 tests: after a successful send, and after a blocked result, the second wake sends nothing. Assert the run-note and `continue.done` sentences.
   - M-01 tests: parametrize `continue.md` at live Plan, Backlog or Done and assert the step-2 rename and "sends nothing". Add a request, a busy probe, a person's move to Done and an idle wake, each sending nothing.
   - M-05 test: a Worktree Plan run writes `result.md` before any wait line, against the launch prompt text.
   - Contract-text test for every closed wording: run note, the renames to `result.done`, `stage.done` and `continue.done`, the idle probe, the closed path pattern, no backward move.
   - The closed-path regex test, as at `attempt-2.diff:333-343`.
8. Edit `test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt` as at `attempt-2.diff:98-107`. "terminal send" may appear only in the continuation bullets. It must stay out of Route B, Plan approval and Wake order. Change the `stage-status` count test to 1, and assert `claim-status --repo <the issue's repo> <N>` is present.
9. In `tests/hooks/test_launch_level_guard.py`, add the LL-IMPL test from `attempt-2.diff:63-86`. A bound worktree-level session refuses its own `/sc:implement`, a subagent prompt does not release it, and the coordinator's first-line `/sc:implement <path>` prompt releases it.
10. Run these: `uv run pytest tests/skills/test_worker_contract.py tests/hooks/test_launch_level_guard.py tests/skills/test_brief.py -q`, then `uv run ruff check`. Confirm the five brief lines compared by `test_brief.py` are unchanged. Do not touch `.claude/` mirrors.

differs-by: The leftover-file rule is a numbered wake-order step with no condition on a send, not a clause of the continuation bullet. It is tested as an ordering of the wake's steps. A mutation test also runs the same checker on a copy of the text with each load-bearing sentence removed, and the checker must fail. No earlier attempt stated the rule at wake level or tested that deleting it breaks the tests.
