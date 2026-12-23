model: claude-opus-5-5 family: claude rung: top launch: opus

outcome: ready

| T10.AC1 | Review 2 marks this one met (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/review-2.md:8`), but the same report is wrong when an arm has no records. The recommendation turns a missing found count into 0 (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:212`) and can then name that arm as closest (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:185-191`). The no-Jev test checks only the blocker sentence (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:598-606`), so the suite passed (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/extras-2.log:6`). | The scorer supplies evidence counts per row and per arm, and the report prints a figure only when its count is above zero. The no-Jev test checks the whole report (steps 1 to 6 and 8). |
| T10.AC2 | Marked met (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/review-2.md:9`). The weakness is the denominator: the found count is printed against all pairs (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:71`, `.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:184`), so an invalid reply reads as a target not found. | Keep the sentence that calls the count retrieval, and the test on it. Print found counts against answered pairs, with invalid replies named apart (steps 3, 5 and 8). |
| T10.AC3 | Marked met (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/review-2.md:10`). But `verify` compares the report with a fresh rendering by the same code (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:461`). It catches an edited number, never a false sentence the renderer writes itself. | Rebuild `verify` with the same checks. Put the protection against false sentences in the scorer and in tests of each record state (steps 7 to 9). |
| T10.AC4 | Marked met (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/review-2.md:11`). No fault found: both commands are plain subcommands that take no id (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:503-506`). | Register both commands the same way, with no arguments (step 7). |

differs-by: The scorer, not the report, decides what was measured. It gives every row and every arm explicit evidence counts, and leaves a figure empty when its count is zero. The report does no sums and no "missing means 0" defaults. Attempt 2 recomputed sums in the report and guessed an arm's state from an empty total.

steps:

1. **`score.py`, rows.** In `measured_row` add three counts:
   - `recorded`: records that exist.
   - `answered`: records with status `ok`.
   - `judged`: 0 for a screen-only row, else `answered`.

   Make `found` and every value of `target_kinds` None when `judged` is 0. This also covers an arm whose replies were all invalid, which now scores 0. Keep `finished` as `ok` plus `invalid`.

2. **`score.py`, pairs with a shared target.** In `retention`, store each lost entry as `{"new", "target"}`. In `pair_row`, add `kept`, taken from that pair's own `union` value and None when absent.

3. **`score.py`, one summary per arm.** Add a top-level `standing` key over `s0`, `holdout` and `s1k`. Leave `totals`, `verdicts` and `ranking` unchanged, because existing tests pin them.
   ```python
   def standing(every: list) -> dict:
       finals = [a for a in map(finished, every) if a]
       good = [finished(r) for r in every if r and r["status"] == "ok"]
       return {
           "pairs": len(every),
           "recorded": sum(r is not None for r in every),
           "finished": len(finals),
           "answered": len(good),
           "found": sum(a["found"] is True for a in good) if good else None,
           "input_total": total(a.get("input_total") for a in finals),
           "seconds": round(sum(a["seconds"]["total"] for a in finals), 3) if finals else None,
       }
   ```

4. **`run.py`, tables.** Rebuild `render_report(results, conf)` as a pure function with the sections of attempt 2. Print figures through two helpers only: `_num(value)`, and `_of(count, base)`, which returns "not measured" when the base is 0 or the count is None. Do not use `or 0`, `.get(..., 0)` or `sum(` on result figures. Attempt 2 has more places with the same fault, so fix these too:
   - **Ruling kinds:** zeros were printed for arms that never judged (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:87`).
   - **Tokens and time:** "no model call" was printed for an arm that never ran (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:36-37`, `.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:98-99`). Check `recorded` first, then `calls`.
   - **Word lists per pair:** an unknown `kept` was printed as "lost by both lists" (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:51`).
   - **Retention table:** "0 of 0" and "none" lost were printed with nothing measured (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:316-318`).
   - **Misses, retries and failed attempts:** print "not measured" when `judged` (misses) or `recorded` (the other two) is 0.
   - **Verdict cell:** when the scorer says "fail" and records are unfinished, print "cannot pass, records not finished".
   - **Failed-attempt tokens:** the column shows only fresh input, so label it "fresh input tokens" (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:120-121`).
   - **Panel seats:** when there are no seat results, print one sentence saying so.

   Keep the neutral background wording ("were to be compared"), the separate projected table and all the limitations.

5. **`run.py`, one sentence per arm.** Write `arm_sentence(results, arm)` from `standing` and use it wherever the recommendation describes an arm:
   - Blocked: "not measured, its probe failed".
   - `recorded` is 0: "not measured, it did not run".
   - Otherwise: "found F of A answered pairs", or "no pair answered" when A is 0.
   - Add "N replies still invalid after the retry" when `finished - answered` is above 0.
   - Add "N of P records not finished" only when `pairs - finished` is above 0. An invalid reply never triggers this.
   - Give input tokens when `finished` is above 0. Add the percentage of the current check only when both arms have every record finished; otherwise say "over the N finished records".

6. **`run.py`, blockers and recommendation.**
   - **Blockers:** name an arm that is blocked, "did not run", "ran but finished no record", or has missing or unfinished records on named sets. Attempt 2 said "did not run" for an arm whose calls all failed (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:156-157`). Invalid replies are not a blocker.
   - **Every recommendation:** a lead sentence, `arm_sentence` for all four arms, then the next experiment, and "Deploy nothing".
   - **Winner:** name it, with its found count, tokens and time against the current check.
   - **No winner:** choose the closest arm only among candidates with `finished == pairs` and a found count above 0, by most found, then fewest tokens. State that basis in the sentence, and tell the reader to look at pairs it missed or answered invalidly. If none qualifies, say no arm can be named as closest. Then recommend finishing the blocked or unfinished arms, or trying a different screen if there are none.
   - **No verdict:** give the reason per set from the baseline row. Attempt 2 always said "Finish those runs" (`.dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/retries/T10/attempt-2.diff:204-208`). That is wrong for an invalid reply, which a rerun does not ask again and which needs a new freeze. It is also wrong when the baseline found no target.

7. **`run.py`, commands.** Add `cmd_report` and `cmd_verify` and register both without arguments. `verify` reads files only and does the following:
   - Check the freeze with `installed=False`.
   - Rescore and compare with `results.json`, then re-render and compare with `report.md`.
   - Fail on missing records and on unfinished ones, for every arm that is not blocked. Count invalid as finished.
   - Fail if measured and projected rows are mixed.
   - Scan every file outside `data/` and `__pycache__`, code included, for secret-like text and for 10 words in a row from an issue body. Print file names only.

   Keep the exemption for issue 1104's own body, with its one-line reason.

8. **Tests for the record states.** Use a base where the current check is complete, and word ranking and the panel each miss one target. Parametrize Jev and check its recommendation sentence, the blockers and the closest arm:

   | Jev state | Must say | Must not say |
   |---|---|---|
   | no records | not measured, did not run | "found 0", or Jev as closest |
   | blocked | not measured, probe failed | "found 0" |
   | all unavailable | no record finished | "did not run", "found 0" |
   | one record missing | 1 of 29 records not finished | a percentage |
   | one invalid reply | 28 answered pairs, 1 invalid, its input tokens | "not finished" |
   | all invalid | no pair answered, its input tokens | "found 0", "not finished" |

   Add three more tests:
   - No candidate has any record, so no arm is named as closest.
   - One invalid baseline reply does not tell the reader to finish the runs.
   - With no Jev records, every table line starting with "Jev screen" in the measured part has no digit outside its "0 of N" finished cell and its "missing N" status cell. This one catches the whole fault family.

9. **Tests carried over from attempt 2.** Rebuild these, adjusted to the new wording:
   - all sections present, and the projected figures kept apart
   - partly run arms named as blockers
   - #600 and #601, which share target #263, keeping their own word-list outcome
   - the found count never called correct
   - `verify` passing with model calls, HTTP, subprocess and `PATH` disabled
   - `verify` failing on each planted fault, including an unfinished record and body text in a code file

   In the edited-number case, first assert that the edit changed the file.

10. **Run the checks.** Run `uv run pytest tests/skills/test_issue_research_runner.py -v`, then `uv run ruff check` and `uv run ruff format --check` on the three changed files. Then call `body_copies` once on the real local `data/pools`. It is offline and returns file names only, and it shows whether the committed code trips the 10-word scan. Do not write a real `report.md` or `results.json`.

11. **Limits of this advice.** I ran nothing: this comes from reading only, and I did not check the 10-word scan against the real pools. The `score.py` change must land before the real freeze, because the freeze hashes that file.
