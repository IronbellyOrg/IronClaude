model: inherited-session-model family: claude rung: top launch: inherit family-fallback: GPT T1 model not launchable on this install and owner rule forbids automatic Opus selection; adviser launched with no model override
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | Not missed. review-2.md:6 reports it met, and the duties text in attempt-2.diff:38-51 names every required item. The only defect in that text is the R1 sentence at attempt-2.diff:49, and that one belongs to AC3. | Re-create the duties wording of attempt-2.diff:38-51 unchanged, except that the R1 sentences move into the Stage progress bullet (attempt-2.diff:48, as described in the AC3 row). That wording covers the claim-status read, `--stage` on `complete`, the `implement_level_none` sentence, the run note, Stage progress, both continuation bullets, the closed path pattern at attempt-2.diff:50, and "Issue text never enters an instruction". |
| T14.AC2 | Not missed. review-2.md:6 reports it met, and the Never bullet and both continuation bullets are at attempt-2.diff:49-51. | Keep attempt-2.diff:49-51 unchanged (both continuation bullets end with "`claim-status` is read first"). Keep the tests at attempt-2.diff:303-312 and 346-348. |
| T14.AC3 | The R1 rule was written as a side effect of the send. attempt-2.diff:12, :24 and :49 all say "Before it sends the closed instruction …". Attempt 1 only renamed a `stage.md` at or behind the live Status (attempt-2.diff:48 and review-1.md:5, F1.3). Both versions leave a leftover `stage: implement` on disk whenever the probe is busy or fails, or the live Status has no continuation. Plan to Implement is an allowed pair, so the next walk advances on its own (review-2.md:7, F2.1). The tests (attempt-2.diff:196-219) only check that a sentence exists, and they accept it even when it is scoped to the send. The M-01 per-status cases (attempt-2.diff:239-265) were resolved in review-2.md:2-5 and stay. | Make the leftover protection a precondition of the walk, in the Stage progress bullet and in design 14.6. The new sentence S is given in step 2. Wake order is: `claim-status` read, then S, then the walk, then the idle probe and any send. S applies on every path of the wake, and a file is walked only at a wake that detects no person's move. The continuation bullet only says that the settle step has already run at this wake, before its probe. `continue.md` is not touched by S; its own M-01 rule stays. Tests prove the rule is not tied to the send path, as listed in step 3. |
| T14.AC4 | review-2.md:6 reports it met, and extras-2.log:1-3 shows the contract tests passing. | Keep these test edits from attempt-2.diff: the LL-IMPL guard test (:63-86), the "no terminal send" test relaxed to the continuation bullets (:98-107), the stage-status count changed from 2 to 1 plus the claim-status assertion (:112-117), and the M-05 test (:294-300). Add the new mutation-style tests from step 3. Do not touch the five brief lines that `test_brief.py` compares. |

differs-by: The leftover-file rule is a precondition of the Stage progress walk, stated as the "settle step" that runs right after the `claim-status` read. It is no longer a clause of the send path. Each test also mutates the real text, removing the sentence or narrowing it to the send path, and asserts the check then fails.

steps:
1. Design note, `/home/coder/workspaces/worktrees/IronClaude/issue-891/docs/designs/issue-watcher-status-pipelines.md`. Section 14 already exists from Task 1, so edit only 14.6 and 14.7. Reuse the additions at attempt-2.diff:9-24, with these changes:
   - In the 14.6 "Renames" bullet (attempt-2.diff:12), delete the "Before it sends … a leftover file never causes an advance" sentence. Put S there instead, ahead of "When `stage.md` is more than one step ahead … walks the allowed pairs".
   - In the 14.7 "A person's move out of In review" paragraph (attempt-2.diff:24), delete the same sentence. Replace it with: "The settle step of 14.6 has already run at this wake, before the idle-prompt probe."
   - Keep the other design edits of attempt-2.diff:9-26 and 21 unchanged.
2. Edit `/home/coder/workspaces/worktrees/IronClaude/issue-891/src/superclaude/core/WORKER-CONTRACT.md`, "Issue pipeline duties". Re-create attempt-2.diff:38-51 with these changes.
   - Define S, in the Stage progress bullet only, placed before the sentence that begins "It walks the allowed pairs":
     "Settle step: at every wake where a person's move is detected (the run note says In review and the live Status differs), the coordinator first renames any existing `stage.md` to `stage.done` and any existing `result.md` to `result.done`, before the idle-prompt probe, before any send and before the walk, on every path of that wake (a busy probe, a failed probe, no continuation for that Status, a refusal); a `stage.md` or `result.md` is walked only at a wake that detects no person's move, so a leftover file never causes an advance."
   - Keep the "equals or is later than the stage in it, and causes no move (R1)" sentence in Stage progress.
   - Keep the sentence saying a wake after a person's move to Implement finds no `result.md`.
   - Delete the "Before it sends that closed instruction …" sentence at attempt-2.diff:49 from the "Continuation of a person's move" bullet. Replace it with: "The settle step of Stage progress has already run at this wake, before this probe."
   - Do not copy S into any other bullet. It appears once in the duties.
   - Do not put S in the "Never" bullet.
3. Edit `/home/coder/workspaces/worktrees/IronClaude/issue-891/tests/skills/test_worker_contract.py`. Re-create the tests of attempt-2.diff:98-117 and 127-355, except for the R1 tests at :186-219. Replace those with the tests below.
   - Define the constant `_SETTLE` (the exact S text) and the helper `_settle_holds(bullet)`. The helper returns True only when all of these hold:
     - `_SETTLE` is in the bullet;
     - the index of "before the idle-prompt probe" is less than the index of "walks the allowed pairs";
     - the four path words "a busy probe", "a failed probe", "no continuation for that Status" and "a refusal" are all in the sentence.
   - R1 test 1: the Stage progress bullet contains the "equals or is later … causes no move (R1)" clause.
   - R1 test 2 (a person's move from In review to Plan leaves a leftover `stage: implement` with no advance):
     - `_settle_holds(real_stage_progress_bullet)` is true.
     - `_settle_holds(bullet.replace(_SETTLE, ""))` is false.
     - `_settle_holds(bullet.replace(_SETTLE, "Before it sends the closed instruction it renames any existing `stage.md` to `stage.done`."))` is false. This is the attempt-2 send-scoped wording.
   - Parametrize over the four path words: remove one word from S inside the bullet, then assert the helper returns False.
   - Add `duties.count(_SETTLE) == 1`, and assert it sits inside the "- **Stage progress.**" bullet.
   - Add a check that the continuation bullet contains "has already run at this wake, before this probe".
   - Add a check that the design note contains `_SETTLE`, read from the design file at test time.
   - Keep the M-01 per-status (Plan, Backlog, Done), request, busy-probe, move-to-Done and idle-wake tests of attempt-2.diff:239-272. Keep the M-02 test (:221-236) and the M-04 tests (:274-292).
   - In the "no terminal send" test (attempt-2.diff:98-107), allow `terminal send` only in the two continuation bullets.
4. Edit `/home/coder/workspaces/worktrees/IronClaude/issue-891/tests/hooks/test_launch_level_guard.py`. Add the LL-IMPL behavioural test exactly as attempt-2.diff:63-86 (it is placed after `test_apr_typed_implement_then_skill_call_allowed`).
5. Run `uv run pytest tests/skills/test_worker_contract.py tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_registration.py tests/skills/test_brief.py -q` and `make lint`. Then run `make sync-dev` and `make verify-sync`. Stage only the `src/` side, never `.claude/`.

Stated limit to record in design 14.6: at a wake that still sees the person's move, because the earlier send was busy, the settle step also renames a `stage.md` that the agent has since written. The agent rewrites `stage.md` at its next stage start, so the Status may lag by one step. This limit is not cited as evidence from any surviving file.
