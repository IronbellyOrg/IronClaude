sha256 of the file the reader was given: b165b494626b3f556a7d76efec6653070cc21d3c644caf2f2fc3c597f0051795 (SKILL.md); c06c5ee31690ad9cf7a573e83ae9b1a0080b94adf603840cc61878122e3e82c3 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-10.md

I found no disagreement that changes a decision, behaviour or acceptance check. I found one omission (O1) and three wording notes (N1 to N3). Nothing here is Blocking, and I ran nothing. All 19 rows (`E-ITER-WORKER-STALLED` to `E-ITER-WATCH-NOT-READY`) are word for word the same in SKILL.md (lines 148-166) and in `data/error-codes.json` (lines 136-268). That covers wave, when, effect and exit.

## Disagreements (A and O)

**O1. Medium. `E-ITER-LIVE-DRIFT` compares against more than "the previous live read".**
- Text (SKILL.md line 156): "`live` finds a value that differs from the previous live read (the snapshot on the first read), a key of the read ... that is not in the earlier read".
- Code: the baseline is `live.previous_projection(run)`, which reads `live/plan-facts.tsv` (`iterplan.py:1758-1764`, `live.py:397-399`).
- That file is not the last read. `live.write` merges each new read with the old rows of every key the new read does not cover (`live.py:384-394`). Its own comment says a key that left the plan keeps its last row.
- So a key that was in an older read, missed the immediately previous read, and comes back is compared by value with its old row. It is not reported as "not in the earlier read" (`live.py:125-145`).
- The text reads as the whole rule, so it is COMPLETE-CLAIMING. The effect is limited to keys that left the plan and later returned.

## Notes (N)

- **N1. `E-ITER-LIVE-DRIFT` row, line 156.** "a key of the read (a planned story, a key an effective `move` ruling names, or an open issue assigned to a person who has left) that is not in the earlier read (unless an effective `move` ruling names it ...)". A move key is listed as a drift trigger and then exempted in the same sentence. The code treats move keys as exempt only when they are missing from the earlier read (`live.py:136`, `ok_new`). The list only says what the read's key set holds (`live.py:39-58`).
- **N2. `E-ITER-LIVE-DRIFT` row, same line.** "inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT)". A drift row ends as `E-ITER-WRITE-FAILED` when anything failed, or when a drifted `iteration` row breaks the count rule (`apply.py:1037-1056`, `count_rule` at 972-1034). The `E-ITER-WRITE-DRIFT` row states both cases, so only this parenthetical reads as the whole mapping.
- **N3. `E-ITER-NO-OWNER` row, line 152.** "a story has no candidate". The code's meaning of candidate is: person `active`, effective write access, every needed capability held, and the light-load fit (`assignment.py:103-117`, test at 205-207). The row leaves the term undefined. It is not wrong. The code also words the rerun as "rerun from wave 5" (`iterplan.py:1557`).

## What held

Every other cause, wave and exit code of the 19 rows matched the code: WORKER-STALLED (`workers.py:48, 51-57, 371-374, 481, 589-596`; `iterplan.py:854, 2055-2060`), CYCLE (`themes.py:34-39, 174-201, 300-304`), THEME-TOO-LARGE (`themes.py:224-227`, limit 24), REVIEW-CAP (`qa.py:120-140`; `review.py:399-411`), NO-OWNER (`iterplan.py:1549-1560`), the three unraised codes (no raise site anywhere), LIVE-STALE (`live.py:349-355, 416-428`; `qa.py:62-81`; `apply.py:69-84`), REVIEW-STALE, NOT-APPROVER, APPROVAL-REFUSED, APPROVAL-STALE, NOT-APPROVED and KIND-NOT-APPROVED (unreachable inside an apply row: `apply.py:88-94, 103-114`; `gh.py:673-682`), WRITE-FAILED (`apply.py:384-402, 509-513, 1037-1056`), WRITE-DRIFT (`apply.py:208-216, 489-499, 702-719, 844-851`), WATCH-NOT-READY (`iterplan.py:2431-2442`; `readycheck.py:146-194`).

## Not read, or not verified

- I did not open `refs/apply.md`, which the `E-ITER-WRITE-DRIFT` row cites for repeat-run drift cases.
- I did not check whether a count-rule failure can occur with no failed or drift journal row. The "outcome partial" effect for that edge case is therefore unverified.
- `config.py`, `intake.py`, `snapshot.py`, `branches.py`, `tables.py`, `keys.py`, `cards.py`, `links.py`, `rulings.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `planrecord.py` and `render.py` I only searched for the code names.

(The reader's full per-row "what held" list is condensed in this saved copy; the disagreements and notes above are verbatim.)
