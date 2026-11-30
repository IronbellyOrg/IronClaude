model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T1.AC1 | This criterion was not missed. The reviewer marked it met, with all files present and `gold.json` holding its values (review-2.md:2). The attempt still failed on the two scorer findings, F2.1 and F2.2 (review-2.md:3, review-2.md:4). | Leave `cardA.md`, `cardB.md`, `questions.md`, `gold.json` and `child-prompt.md` as they are. Change only `score.py`. |
| T1.AC2 | The self-check passed, with ruff clean and 13 cases printed as `ok` (extras-2.log:1-14). But it never asserted the two behaviours that broke. The case "INVALID attribution stays visible" checks only the outcome, not that the score is None (extras-2.log:13), so the score of 0 set before the attribution check went through (review-2.md:3). No case covers the per-model total, so a FORMAT-INVALID row turning the total into None went through (review-2.md:4). F1.2 is still open (review-2.md:6) and belongs to the same format-invalid family as both new findings. | Settle the score from the row's final outcome. Move the total into a function that the self-check can call, and add cases that check the score and total values, not just outcome labels. The self-check must still exit 0 and print one line per case. |
| T1.AC3 | This criterion was not missed. The reviewer counted 8 questions where the two cards' gold answers differ (review-2.md:2). | No change. Do not touch `gold.json`. |

differs-by: The score is no longer set inside the answer-parse branch, and the total no longer checks the outcome with `startswith("VALID")`. Instead, one shared set of scored outcomes, `{"VALID", "VALID-WEAK", "FORMAT-INVALID"}`, decides both the row score (after the outcome is final) and whether a model's total counts. A2 set the score while parsing the answer (review-2.md:3) and used a prefix test in the total (review-2.md:4).

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/issue-915/.dev/tasks/to-do/TASK-WF-issue915Part2-20261130-212020/artifacts/pilot/score.py`, add one module-level constant: `SCORED = {"VALID", "VALID-WEAK", "FORMAT-INVALID"}`.
2. Rewrite the body of `grade()` so it runs in this order:
   - (a) Get `outcome` from `attribute()`.
   - (b) If `card != "receipt"`, parse the answers. If parsing returns None and the outcome is `VALID` or `VALID-WEAK`, set the outcome to `FORMAT-INVALID` with the current reason text. An `INVALID` outcome stays `INVALID` unchanged.
   - (c) Only after that, set the score: None for a receipt row or any outcome not in `SCORED`, 0 for `FORMAT-INVALID`, otherwise the count of matches to gold. Nothing may assign the score before the outcome is settled.
3. Move the totals loop out of `main()` into `totals_of_18(rows)`, with `main()` calling it:
   - Take a model's non-receipt rows. If there are exactly 2 and every outcome is in `SCORED`, the total is the sum of their scores. Otherwise the total is None.
   - Keep the `startswith("VALID")` exit-code check in `main()` as it is, so a FORMAT-INVALID row still makes the run exit 1 and Task 2 knows to rerun.
4. Make the self-check's assertions check values, and add these cases:
   - "INVALID attribution with bad answer has no score": `grade(sol, "cardA", "bad", gold, t(2), t(6), good[1:])["score"]` is None.
   - "INVALID attribution with good answer has no score": the same call with `nine`, and the score is None.
   - "FORMAT-INVALID counts 0 in total": rows with one VALID score of 9 and one FORMAT-INVALID score of 0 for the same type give a total of 9, not None.
   - "INVALID row blocks the total": the total is None.
   - "one card missing blocks the total": the total is None.
   Keep all 13 existing cases. Add a `cardB` entry to the self-check's gold if a case needs it.
5. Leave `attribute()`, `parse_answers()`, `MODELS` and the regexes alone. Neither finding touches them, and the reviewer counted the attribution cases as met (review-2.md:2).
6. In the pilot directory, run `uv run python score.py --selftest` and check that it exits 0 with one `ok` line per case. Then run `ruff check score.py mkprompt.py`.

I could not see the text of F1.2 (review-2.md:6 only says it is open). I am assuming it is the FORMAT-INVALID score-0 rule that A2's change tried to fix, and steps 2 and 3 are meant to close it. If F1.2 turns out to be about something else, this brief does not cover it.
