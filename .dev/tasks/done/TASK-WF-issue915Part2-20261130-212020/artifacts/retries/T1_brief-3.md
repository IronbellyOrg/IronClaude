pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
Task 1: Author the pilot fixture, child prompt and scorer

Acceptance criteria:
T1.AC1: All six files plus `gold.json` exist under `./artifacts/pilot/`, `gold.json` has 18 PASS/FAIL values, and `cardA.md`/`cardB.md` contain no private data, no real names and no repository secrets.
T1.AC2: `uv run python score.py --selftest`, run inside `./artifacts/pilot/`, exits 0 and prints one line per case.
T1.AC3: The gold answers differ between the two cards in at least five questions, so a model that answers PASS to everything cannot score full marks on both.

Steps:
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

differs-by: The score is no longer set inside the answer-parse branch, and the total no longer checks the outcome with `startswith("VALID")`. Instead, one shared set of scored outcomes, `{"VALID", "VALID-WEAK", "FORMAT-INVALID"}`, decides both the row score (after the outcome is final) and whether a model's total counts. A2 set the score while parsing the answer (review-2.md:3) and used a prefix test in the total (review-2.md:4).
