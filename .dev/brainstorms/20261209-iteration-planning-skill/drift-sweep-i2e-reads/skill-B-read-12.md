sha256 of the file the reader was given: 37654ca58e6ace25b9d66c37d09e31e4f1ac582a6ae86d789e750fb9abf601fb (SKILL.md); 92aa3c375f113afad7eb5e3ca37a92e2416553f1a024a67a310994213f26e42d (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-12.md

No disagreements found in the region. I report no A (text states something wrong) and no O (text omits a condition) findings. The 19 rows and the 19 matching JSON entries agree with the code on every wave, exit code, condition and list I compared.

## Disagreements (A and O)

None.

## Notes (N, wording only)

1. `E-ITER-LIVE-DRIFT`, Effect cell: "inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT)". A drift row is journaled correctly (`apply.py:459-466`). The run's final code is then decided by `verdict()` (`apply.py:1037-1056`). A drifted `iteration` row always ends the run as `E-ITER-WRITE-FAILED` through the count rule (`apply.py:972-1034`). The `E-ITER-WRITE-DRIFT` row itself says this, so the pointer is accurate but easy to over-read.
2. `E-ITER-REVIEW-STALE`: "ended at its cap with no open Decision row to accept". The code tests the loop state `escalate` (`iterplan.py:2148-2158`, `2300-2308`). In the ledger, ESCALATE is only produced when round number >= cap (`cli/review/ledger.py:119-122`). The two are the same condition, so this is wording only.
3. `E-ITER-WATCH-NOT-READY`: the parenthetical names only `already-correct` as the "left to a person" case. The code leaves every story whose `approved` row is not `verified`, or is not run, to a person (`readycheck.py:350-357`). The main clause ("last holds as `verified`") is the full judged set, so nothing a reader would act on changes.

## What held, by row

All 19 rows (WORKER-STALLED, CYCLE, THEME-TOO-LARGE, REVIEW-CAP, NO-OWNER, ROUTE-MISSING, HAND-EDIT, HAND-EDIT-UNVERIFIED, LIVE-DRIFT, LIVE-STALE, REVIEW-STALE, NOT-APPROVER, APPROVAL-REFUSED, APPROVAL-STALE, NOT-APPROVED, KIND-NOT-APPROVED, WRITE-FAILED, WRITE-DRIFT, WATCH-NOT-READY) matched the code in every cause, wave and exit, at the sites listed in the reader's full report (summarised: `workers.py:48-57, 250-252, 371-374, 478-481, 589-596`; `iterplan.py:1758-1779, 2054-2060, 2144-2164, 2244-2319, 2372-2378, 2431-2442`; `themes.py:34-39, 174-201, 224-227, 300-304`; `qa.py:62-81, 120-140`; `review.py:399-411`; `live.py:39-58, 125-145, 255-263, 384-391, 416-428`; `apply.py:45-57, 62-95, 103-114, 208-216, 384-402, 489-499, 509-524, 972-1056`; `readycheck.py:342-365`; `gh.py:673-682`; `ledger.py:63-64, 119-122`). The JSON `wave`, `when`, `effect` and `exit` values of all 19 entries (`error-codes.json:136-268`) match the 19 table cells (`SKILL.md:148-166`) word for word, and the exit numbers match the code.

## Not verified

- `outcome partial` for `E-ITER-WRITE-FAILED` when only the count rule fails and every journal row is clean. `outcome_of` (`closeout.py:260-261`) goes by journal rows, and I could not construct that case from the code.
- How far Python's `datetime.fromisoformat` goes beyond ISO 8601 (`iterplan.py:2262`). The text says "not ISO 8601", and the code accepts whatever Python parses.
- A possible masking edge: with no `HOME` set, a stop for `E-ITER-OVERWRITE-REFUSED` at end-check would surface as `E-ITER-WORKER-STALLED` (`workers.py:506-509`). The row does not claim otherwise.
- A grep over `src/superclaude` for `refuse_while_blocking` did not list `apply.py` or `review.py`. I confirmed `apply.py:85` and `review.py:399` by reading the files directly.

## What I did not read

I did not open `.dev/`, `tests/`, any design document, or `refs/*.md` beyond matched lines. I did not read the full bodies of `intake.py`, `snapshot.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `cards.py`, `links.py`, `tables.py`, `keys.py` or `planrecord.py`. They contain none of the 19 codes, which the reader confirmed with a grep over `scripts/lib` for `E-ITER`.

(The reader's per-row "what held" list is condensed in this saved copy; the disagreements, notes and the not-verified list are verbatim.)
