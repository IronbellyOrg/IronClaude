model: inherited-session-model family: claude rung: top launch: inherit family-fallback: owner rule forbids automatic Opus selection; adviser launched with no model override
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | Reviewed as met at `review-2.md:6`. All the named words are in the attempt-2 duties text (`attempt-2.diff:38-51`). The leftover-file rule sits only inside the person's-move continuation bullet (`attempt-2.diff:49`). It was never stated for the whole wake, so it did not cover the Stage progress bullet (`attempt-2.diff:48`). | Keep the attempt-2 bullets (`attempt-2.diff:38-51`). Add one wake-level bullet, "Wake order", that gives the order of the checks at a wake. Add it to design 14.6 as well. |
| T14.AC2 | Met per `review-2.md:6`. The Never bullet at `attempt-2.diff:51` and "claim-status is read first" at `attempt-2.diff:49-50` were fine. | Keep them. Make "read `claim-status`" step 1 of the wake order, so every later step comes after it. |
| T14.AC3 | `review-2.md:7` (F2.1) and `review-2.md:4` (F1.3 open). The rename of `stage.md` and `result.md` is worded "Before it sends that closed instruction" (`attempt-2.diff:12`, `:24`, `:49`). A busy or failed probe, or no send, therefore leaves a leftover `stage: implement`. The Stage progress bullet (`attempt-2.diff:48`) would walk it, because Plan to Implement is an allowed pair. The `continue.md` rename (`attempt-2.diff:50`) is also written inside the send bullet, with no stated place in the wake. The tests (`attempt-2.diff:196-219`) assert only that sentence, and they have no check that its absence is caught. | Make the leftover renames a wake step that runs before the stage walk and before the idle probe. They run whether or not anything is sent. The step covers `stage.md`, `result.md` and, when the live Status is not Implement, `continue.md`. A wake-order check, plus a check that fails when the sentence is cut from a copy of the text, makes removal of the sentence fail the tests. |
| T14.AC4 | Met (`review-2.md:6`; `extras-2.log:3` shows 715 passed). The LL-IMPL guard test at `attempt-2.diff:63-86` passed. The five brief lines were untouched. | Reuse the LL-IMPL test unchanged. Reuse the attempt-2 typing-test edit (`attempt-2.diff:98-107`). Replace the per-wording R1 tests (`attempt-2.diff:186-219`) with the order tests in the steps below. |

differs-by: The leftover-file rule is a numbered wake-order step with no condition on a send, not a clause of the continuation bullet. It is tested as an ordering of the wake's steps. A mutation test also runs the same checker on a copy of the text with each load-bearing sentence removed, and the checker must fail. No earlier attempt stated the rule at wake level or tested that deleting it breaks the tests.

steps:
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
