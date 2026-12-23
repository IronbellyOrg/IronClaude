pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 10: Add `report` and `verify`

Acceptance criteria:
- A test builds a report from made-up results and finds each listed section, the separate projected table and the Jev blocker sentence when Jev has no records.
- A test shows the report never states that the found count is a count of correct rulings.
- A test shows `verify` fails on an edited number, a planted secret-like string and a planted issue body sentence, and passes on the clean set with network and `claude` unavailable.
- Start state: none, reads no runtime id at start: ./source.md:17

The four bullets are T10.AC1 to T10.AC4, in order.

Steps:
1. **`score.py`, rows.** In `measured_row` add three counts:
   - `recorded`: records that exist.
   - `answered`: records with status `ok`.
   - `judged`: 0 for a screen-only row, else `answered`.

   Make `found` and every value of `target_kinds` None when `judged` is 0. Keep `finished` as `ok` plus `invalid`.

2. **`score.py`, pairs with a shared target.** In `retention`, store each lost entry as `{"new", "target"}`. In `pair_row`, add `kept`, taken from that pair's own `union` value and None when absent.

3. **`score.py`, one summary per arm.** Add a top-level `standing` key over `s0`, `holdout` and `s1k`. Leave `totals`, `verdicts` and `ranking` unchanged.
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

4. **`run.py`, tables.** Rebuild `render_report(results, conf)` as a pure function with the sections of attempt 2 (attempt-2.diff in retries/T10/). Print figures through two helpers only: `_num(value)`, and `_of(count, base)`, which returns "not measured" when the base is 0 or the count is None. Do not use `or 0`, `.get(..., 0)` or `sum(` on result figures. Fix these too:
   - Ruling kinds: no zeros for arms that never judged.
   - Tokens and time: check `recorded` first, then `calls`, before "no model call".
   - Word lists per pair: an unknown `kept` is not "lost by both lists".
   - Retention table: no "0 of 0" or "none" lost with nothing measured.
   - Misses, retries and failed attempts: "not measured" when `judged` (misses) or `recorded` (the other two) is 0.
   - Verdict cell: when the scorer says "fail" and records are unfinished, "cannot pass, records not finished".
   - Failed-attempt tokens: label the column "fresh input tokens".
   - Panel seats: when there are no seat results, one sentence saying so.

   Keep the neutral background wording ("were to be compared"), the separate projected table and all the limitations.

5. **`run.py`, one sentence per arm.** `arm_sentence(results, arm)` from `standing`, used wherever the recommendation describes an arm:
   - Blocked: "not measured, its probe failed".
   - `recorded` is 0: "not measured, it did not run".
   - Otherwise: "found F of A answered pairs", or "no pair answered" when A is 0.
   - Add "N replies still invalid after the retry" when `finished - answered` is above 0.
   - Add "N of P records not finished" only when `pairs - finished` is above 0.
   - Give input tokens when `finished` is above 0. Add the percentage of the current check only when both arms have every record finished; otherwise "over the N finished records".

6. **`run.py`, blockers and recommendation.**
   - Blockers: name an arm that is blocked, "did not run", "ran but finished no record", or has missing or unfinished records on named sets. Invalid replies are not a blocker.
   - Every recommendation: a lead sentence, `arm_sentence` for all four arms, then the next experiment, and "Deploy nothing".
   - Winner: name it, with its found count, tokens and time against the current check.
   - No winner: the closest arm only among candidates with `finished == pairs` and a found count above 0, by most found, then fewest tokens. State that basis, and tell the reader to look at pairs it missed or answered invalidly. If none qualifies, say no arm can be named as closest, then recommend finishing the blocked or unfinished arms, or trying a different screen if there are none.
   - No verdict: give the reason per set from the baseline row. An invalid reply is not asked again by a rerun and needs a new freeze; a set where the baseline found no target cannot judge anything.

7. **`run.py`, commands.** `cmd_report` and `cmd_verify`, registered without arguments. `verify` reads files only:
   - Check the freeze with `installed=False`.
   - Rescore and compare with `results.json`, then re-render and compare with `report.md`.
   - Fail on missing records and on unfinished ones, for every arm that is not blocked. Count invalid as finished.
   - Fail if measured and projected rows are mixed.
   - Scan every file outside `data/` and `__pycache__`, code included, for secret-like text and for 10 words in a row from an issue body. Print file names only.

   Keep the exemption for issue 1104's own body, with its one-line reason.

8. **Tests for the record states.** Base: the current check complete, word ranking and the panel each miss one target. Parametrize Jev and check its recommendation sentence, the blockers and the closest arm:

   | Jev state | Must say | Must not say |
   |---|---|---|
   | no records | not measured, did not run | "found 0", or Jev as closest |
   | blocked | not measured, probe failed | "found 0" |
   | all unavailable | no record finished | "did not run", "found 0" |
   | one record missing | 1 of 29 records not finished | a percentage |
   | one invalid reply | 28 answered pairs, 1 invalid, its input tokens | "not finished" |
   | all invalid | no pair answered, its input tokens | "found 0", "not finished" |

   Three more tests:
   - No candidate has any record, so no arm is named as closest.
   - One invalid baseline reply does not tell the reader to finish the runs.
   - With no Jev records, every table line starting with "Jev screen" in the measured part has no digit outside its "0 of N" finished cell and its "missing N" status cell.

9. **Tests carried over from attempt 2**, adjusted to the new wording: all sections present and projected figures kept apart; partly run arms named as blockers; #600 and #601 (target #263) keeping their own word-list outcome; the found count never called correct; `verify` passing with model calls, HTTP, subprocess and `PATH` disabled; `verify` failing on each planted fault, including an unfinished record and body text in a code file. In the edited-number case, first assert that the edit changed the file.

10. **Run the checks.** `uv run pytest tests/skills/test_issue_research_runner.py -v`, then `uv run ruff check` and `uv run ruff format --check` on the three changed files. Then call `body_copies` once on the real local `data/pools` (offline, file names only). Do not write a real `report.md` or `results.json`.

differs-by: The scorer, not the report, decides what was measured. It gives every row and every arm explicit evidence counts, and leaves a figure empty when its count is zero. The report does no sums and no "missing means 0" defaults.
