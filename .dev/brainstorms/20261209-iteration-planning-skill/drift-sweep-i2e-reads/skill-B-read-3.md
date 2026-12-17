sha256 of the file the reader was given: 8fd0527ec11e54db5a6b67b1960c54c2f7d3fee7c5bfbb73f5b59fd56777bca0 (SKILL.md); 2f1630f3c1cd8e5175fcbb1402bc5b47ef118d28dd83118a9eae45a9d013068c (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-3.md

**Disagreements (A and O): none found.** I checked all 19 rows against the code and found no claim that is false or missing in a way a reader would act on. All 19 rows are in the SKILL.md table and in `error-codes.json`, in the same order, with the same text in every cell and the same exit values.

**Notes (N, wording only)**

1. `E-ITER-NO-OWNER`, "a story has no candidate". The row never says what a candidate is or that only selected stories count.
   - Candidate definition: active, write access, the card's needed capabilities, and for a light-load person the light-profile fit (`lib/assignment.py:103-117`).
   - The raise site covers selected stories only (`lib/assignment.py:198-207`).
   - The message text says "a selected story" (`iterplan.py:1554-1557`).
2. `E-ITER-WORKER-STALLED`, "`check qa` finds two worker ids that ever held the round stub". The code tests for two or more (`iterplan.py:2056`). A `prepare qa --rebuild` adds more ids (`iterplan.py:1943`). The direction of the rule is unchanged.
3. `E-ITER-WORKER-STALLED`, "when `brief` reads the model list". The code reads one `model:` line of the worker agent file (`lib/brief.py:108-125`). The HOME failure comes from `workers.preflight` calling `home_dir()` (`lib/workers.py:51-57, 144`).
4. `E-ITER-THEME-TOO-LARGE`. The count is the number of well-formed `- KEY | rank | note` rows in each `### Theme:` block, duplicates included (`lib/themes.py:117-127, 224`). Malformed rows are not counted.
5. `E-ITER-LIVE-DRIFT`, "the previous live read". The baseline is `live/plan-facts.tsv`, which also keeps rows for keys the latest read did not cover (`iterplan.py:1758`, `lib/live.py:386-391`).
6. `E-ITER-APPROVAL-REFUSED`, "not ISO 8601". The test is Python's `datetime.fromisoformat` after replacing `Z` (`iterplan.py:2262`). It accepts whatever that function accepts.
7. `E-ITER-APPROVAL-STALE`, "`approval-brief.md` ... built for another plan code". The code checks only that the first line contains `Plan code <code>` (`iterplan.py:2310-2314`).
8. `E-ITER-REVIEW-CAP`, strict-row clause. The check covers the ledgers of both `links` and `plan` (`lib/review.py:34, 393-396`). The row does not say which targets.
9. `worker --take-over` with no HOME. The lock is moved first (`iterplan.py:840`), and the HOME failure comes after, in `abandon_started` (`lib/workers.py:604`). The row does not claim an order.

**What held (compared and equal)**

- **`E-ITER-WORKER-STALLED`**
  - Exit 4 (`lib/workers.py:47-48`). Raise sites match the row: the preflight refusal in `prepare`, `prepare merge`, `pairs`, `prepare qa` and `start_wave` (`iterplan.py:940, 1128, 1277, 1914`, `lib/workers.py:250-252`), and the other conditions below.
   - A stub already replaced once (`lib/workers.py:371-374`).
   - No start record in `end_check` (`lib/workers.py:481`). It checks no wave number.
   - A replaced row for a failed stub (`lib/workers.py:589-596`).
   - `check qa` and two worker ids (`iterplan.py:2055-2060`).
   - No HOME for start, end-check, take-over and `brief` (`lib/workers.py:51-57, 508, 530, 585, 604`, `lib/brief.py:114`).
  - Waves 2, 3, 4, 9 and 10 (`brief`) match.
  - A non-worker wave given to a start call is `E-ITER-RUN-NOT-FOUND`, as the other row says (`lib/workers.py:244-249`).
- **`E-ITER-CYCLE`**
  - Edge kinds hard, partial, completion and planned-order; conditional and after-state are not followed (`lib/themes.py:34-39, 174-201`).
  - Raised by `check buckets` at wave 3 (`lib/themes.py:300-304`).
  - Exit 1 as a failed check (`iterplan.py:1190-1199`).
- **`E-ITER-THEME-TOO-LARGE`**
  - The limit is `link_slice_size`, which is 24 in `data/thresholds.json`, tested per `### Theme:` block, so a part counts on its own (`lib/themes.py:26, 224-227`).
  - Wave 3, exit 1.
- **`E-ITER-REVIEW-CAP`**
  - `check_cap` refuses at the ledger cap (default 3, `cap_reviews`) or after an ESCALATE decision (`lib/qa.py:120-140`; `cli/review/ledger.py:63-64, 119-122`). Exit 5.
  - `refuse_while_blocking` refuses on any unresolved row whose category is not `other` (safety, data-loss, missing-requirement or unreadable). It is called by `brief` (`iterplan.py:2144`), `ruling approve` (`2294`) and `apply --approved` (`lib/apply.py:85`). Exit 5.
  - The effect wording matches the two wait messages.
- **`E-ITER-NO-OWNER`**
  - Wave 6, exit 1, "failed" status (`iterplan.py:1549-1560`).
- **`E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED`**
  - No raise site in any `.py` under `src/superclaude`, so "no code raises it in this version" holds.
- **`E-ITER-LIVE-DRIFT`**
  - A changed value against the previous projection, with the snapshot used when none exists (`iterplan.py:1758-1764`, `lib/live.py:125-145`).
  - A planned key missing from the earlier read is drift unless an effective `move` ruling names it (`selection.iteration_moves`, `lib/selection.py:80-89`).
  - An in-scope issue not in `keys.tsv` is drift (`lib/live.py:255-263`).
  - The verb exits 1 (`iterplan.py:1772-1779`).
- **`E-ITER-LIVE-STALE`**
  - All eight raise sites are covered by the row: `live --require-fresh` (`iterplan.py:1726`), `plan-writes` (`1801`), `prepare qa --target plan` (`1908`), `brief` (`2140`), the `brief` row mismatch (`2173`), `ruling approve` (`2286`), and the two in `apply --approved` (`lib/apply.py:72, 81`).
  - The `plan_stale` conditions match the row (`lib/qa.py:62-81`): no ok `plan-writes` receipt, a changed input hash, a newest live read not among the inputs, and a changed output hash.
  - A rebuild with the same bytes is not stale.
  - `apply` with no `apply-plan.tsv` returns exit 1 with no code (`iterplan.py:2372-2378`).
  - The wave 11 check is `read_at > approval time`.
- **`E-ITER-REVIEW-STALE`**
  - All of the states are covered: none, revise, stale-after-PASS, and escalate with no open Decision row (`iterplan.py:2148-2164`).
  - The `ruling approve` subset rule (`iterplan.py:2300-2308`).
  - Exit 4, wave 10.
- **`E-ITER-NOT-APPROVER`**
  - `--by` against the approver id (`iterplan.py:2245-2248`).
- **`E-ITER-APPROVAL-REFUSED`**
  - Every raise site is in the row (`iterplan.py:2249-2293`, `lib/brief.py:454-519`): relay with no name, chat with `--relayed-by`, bad `--at`, not the exact line, bad `without` or `accept-findings` list, extra words, another run, and a token that is not an open Decision row at the cap (`lib/review.py:365-386`).
- **`E-ITER-APPROVAL-STALE`**
  - Plan hash mismatch at `apply` (`lib/apply.py:63-68`).
  - Old plan code and missing or foreign brief at `ruling approve` (`iterplan.py:2274-2280, 2309-2319`).
  - Waves 10 and 11.
- **`E-ITER-NOT-APPROVED`**
  - No approval row for the id (`lib/apply.py:45-57`).
  - The guard repeats the missing-approval and other-plan-hash refusals (`lib/gh.py:673-678`).
  - `check_approved` has already refused both first, the second as `E-ITER-APPROVAL-STALE` (`lib/apply.py:62-68`).
  - The approval passed to the guard is that checked row (`lib/apply.py:1080`). The plan hash does not cover any file `apply` writes (`lib/state.py:334-368`).
- **`E-ITER-KIND-NOT-APPROVED`**
  - `apply --approved` refuses a `blocked-by` or `blocked-by-remove` row (`lib/apply.py:35, 88-94`).
  - The plan builder's `ORDER` has no such kind, so it builds no such row (`lib/writeplan.py:28-37, 185`).
  - The guard refuses when `approved` is in `without` (`lib/gh.py:679-682`).
  - Rows of a dropped kind are filtered out before any row runs (`lib/apply.py:103-114, 1065, 1082`).
- **`E-ITER-WRITE-FAILED`**
  - The verdict rule (`lib/apply.py:1037-1056`): any action ending `failed` or `intent`, or a count-rule problem, gives this code, and it wins over drift.
  - The causes in the row: the missing label, board item, iteration or Project option (`lib/apply.py:739-798`), a failed read inside a row (`lib/apply.py:395-402`), a required row failed, drifted or never run (`lib/apply.py:384-393`), and a guard refusal (`lib/apply.py:509-513, 519-524`).
  - The count rule (`lib/apply.py:972-1034`).
- **`E-ITER-WRITE-DRIFT`**
  - The drift states match the row (`lib/apply.py:208-216, 416-466, 477-499, 800-851`).
  - It applies only when nothing failed or is unsettled and the count rule holds.
  - The skipped stories in the count rule (`lib/apply.py:1009-1016`).
  - `refs/apply.md` exists.
- **`E-ITER-WATCH-NOT-READY`**
  - `judge()` returns a skip word or the `blocked` word for an open blocker or an unreadable blocker list (`lib/readycheck.py:146-194`).
  - It applies to stories whose `approved` row this journal holds as `verified` (`readycheck.py:350-365`).
  - Exit 1 (`iterplan.py:2431-2442`).
- **"outcome partial"**
  - `outcome_of` gives "partial" when escalation items exist and the run is not stopped (`lib/closeout.py:155-219, 260-261`).
  - Failed, drift, interrupted and watcher-skipped rows all produce items.

**Not verified**

- **Count-rule-only failure.** Whether it always leaves an escalation item. I did not trace it, so I cannot confirm "outcome partial" for a run whose only problem is a count-rule mismatch, with no failed or drifted journal row.
- **`refs/apply.md`.** I confirmed the file exists but did not read its drift-case list.
- **`E-ITER-HAND-EDIT` family waves.** The wave numbers for the three unbuilt-code rows. There is no raise site to compare.

**Not read in full**

I looked for raise sites by grepping each code name across `scripts/` and `cli/review/ledger.py`, then read those sites in full. I did not read these in full:

- **`iterplan.py` verbs:** intake, pull, carryover, ongoing, status, and the ruling add and list verbs.
- **`lib/` modules** other than those named above (`apply.py`, `brief.py`, `gh.py` around the guard, `live.py`, `qa.py`, `review.py` in part, `themes.py`, `workers.py`, `readycheck.py`, `journal.py`, and parts of `state.py`, `snapshot.py`, `closeout.py`, `assignment.py` and `selection.py`): the rest of `gh.py`, `config.py`, `intake.py`, `cards.py`, `links.py`, `rulings.py`, `workmap.py`, `mapcheck.py`, `writeplan.py` beyond lines 20-220, `render.py`, `tables.py`, `keys.py`, `branches.py` and `planrecord.py`.
- **`cli/review/ledger.py`:** only the cap and decision fields.

No other file contains a raise site for the 19 codes.
