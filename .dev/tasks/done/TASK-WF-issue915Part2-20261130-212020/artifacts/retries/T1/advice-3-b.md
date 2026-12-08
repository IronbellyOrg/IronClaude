model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified spawn path for a GPT model on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | The reviewer marked it met: the files exist and `gold.json` has 18 values (review-2.md:2). The open blockers are tagged `ac=scope`, not AC1 (review-2.md:3, review-2.md:4). Nothing outside the package changed (attempt-2.diff:2). | No change. Leave `cardA.md`, `cardB.md`, `questions.md`, `gold.json` and `child-prompt.md` as they are. Edit only `score.py`. |
| T1.AC2 | The self-check passed all 13 cases (extras-2.log:2-14), but none of them catches the two regressions. "FORMAT-INVALID score is 0" (extras-2.log:12) only tests a call that was attributed. "INVALID attribution stays visible" (extras-2.log:13) checks the outcome and never the score, so a score of 0 on an INVALID row got through (review-2.md:3). No case covers the per-model totals, so a FORMAT-INVALID row turning a total into None also got through (review-2.md:4). Both bugs come from one cause: the attempt stored the answer-format result in the same `outcome` string as attribution. Score and totals then had to work backwards from that string's prefix (review-2.md:3-4). | Keep attribution and answer format as two separate fields. Work out the score from both in one place. Work out totals from the score, not from the outcome text. Add self-check cases for each regression. |
| T1.AC3 | The reviewer marked it met: the cards differ in 8 questions (review-2.md:2). | No change to `gold.json`. |

differs-by: The answer-format result goes in its own field and never replaces the attribution outcome. The score is defined once: None when attribution is INVALID, 0 when the answer shape is bad, otherwise the number of matches. Totals add any row whose score is not None, so no code tests the outcome text with `startswith("VALID")` to decide scoring.

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py`, rewrite `grade()` so it computes `attribution` first (the existing `attribute()` result). Then, unless the card is `receipt`, it computes `fmt`: `"OK"` when `parse_answers` succeeds, `"FORMAT-INVALID"` when it fails. Give the score one rule:
   - attribution is `INVALID`, or the card is `receipt`: `score = None`
   - otherwise, `fmt == "FORMAT-INVALID"`: `score = 0`
   - otherwise: the count of answers that match gold
   
   Attribution always wins: a call that cannot be attributed has no score, whatever its answer looks like.
2. In the row, keep `attribution` and `format` as separate keys. Derive the displayed `outcome` from them in one expression: the attribution value when it is INVALID, `FORMAT-INVALID` when attribution is VALID or VALID-WEAK and the format is bad, otherwise the attribution value. Use the format reason only when the outcome shown is FORMAT-INVALID. The table keeps the columns the plan lists; the outcome cell is just this derived value.
3. Move the totals loop out of `main()` into a small function `totals(rows)` and have `main()` call it. For each model, take its two non-receipt rows. The total is the sum of their scores when there are exactly 2 rows and neither score is None, and None otherwise. A FORMAT-INVALID row (score 0) is added in, and an attribution-INVALID row (score None) blocks the total. Change the results.md footer text from "(both cards VALID)" to "(both cards attributed)" so it says what the code does.
4. Leave `main()`'s exit code as it is: nonzero unless every outcome starts with VALID. A FORMAT-INVALID row should still fail the run, because Task 2 treats it as a cause to fix and rerun.
5. Update the `grade()` docstring to state the precedence in one line: attribution INVALID means no score; for an attributed call, a bad answer shape is FORMAT-INVALID with score 0.
6. Add these self-check cases, each printing one `ok` line:
   - "INVALID attribution with bad answer has no score": `grade(sol, "cardA", "bad", gold, t(2), t(6), good[1:])["score"]` is `None`.
   - "FORMAT-INVALID row counts 0 in total": `totals()` on two sol rows, one scoring 9 and one FORMAT-INVALID, gives `9` for sol.
   - "INVALID row blocks the total": `totals()` on one valid row and one attribution-INVALID row gives `None`.
   
   This needs a cardB entry in the self-check's `gold`, or reuse cardA for both rows. Keep all 13 existing cases.
7. Before handing back, read F1.2 in the earlier review (review-1.md in the same retries folder; I was not given it). It is still open (review-2.md:6), so confirm this change either closes it or is unrelated to it.
8. In the pilot directory, run `uv run python score.py --selftest` and `ruff check score.py mkprompt.py`. Expect 16 `ok` lines and exit code 0.

Files to touch: only `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py`.

Not checked: what F1.2 says, because review-1.md was not among the files I was given. Step 7 covers it.
