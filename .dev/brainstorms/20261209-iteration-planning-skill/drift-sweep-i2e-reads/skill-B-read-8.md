sha256 of the file the reader was given: 888d781b0cb490627beb0ddb278caf128277c91c491fd59058103f041305e204 (SKILL.md); c06c5ee31690ad9cf7a573e83ae9b1a0080b94adf603840cc61878122e3e82c3 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-8.md

I found no disagreement of type A or O in the 19 rows or their JSON entries. Every condition I checked against the code held. The only items are two wording notes and a short "not verified" list. Everything below is from reading the code.

## Disagreements (A and O)

None found.

## Notes (N)

1. `E-ITER-LIVE-DRIFT`: "differs from the previous live read (the snapshot on the first read)". The comparison base is the `live/plan-facts.tsv` projection, not a full live read (`iterplan.py:1758-1764`, `live.py:397-399`). That file keeps the last row of keys a later read no longer covers (`live.py:384-388`). A reader would act the same either way.
2. `E-ITER-CYCLE` and `E-ITER-THEME-TOO-LARGE`: when `check buckets` finds both, the result line carries only the first code, `codes[0]` (`iterplan.py:1195-1198`). The text does not say otherwise.

## What I compared and found equal

**Worker rows and waves**
- `E-ITER-WORKER-STALLED`, "a replacement worker also failed (`worker --end-check` finds a `replaced` row ...)". `failed_jobs_stall` checks for a `replaced` row on the failed stub (`workers.py:589-596`, called from `iterplan.py:854`).
- Same row, "`check qa` finds two or more worker ids that ever held the round stub". `worker_ids_for(...) >= 2`, only when the report has problems (`iterplan.py:2055-2060`).
- Same row, "a worker is started on a stub already replaced once". `register_worker` (`workers.py:371-374`).
- Same row, "`worker --end-check` finds no start record ... checks no wave number". `end_check` (`workers.py:479-481`) has no `WORKER_WAVES` test, unlike `start_wave` (`workers.py:244`).
- Same row, "the guard preflight refused". Raised at `workers.py:252`, `iterplan.py:940`, `1128`, `1277` and `1914`.
- Same row, "no `HOME` is set when a worker is started, end-checked or taken over, or when `brief` reads the model list". `home_dir` (`workers.py:51-57`) is reached through `pointer_dir` and `preflight`. For `brief` it is reached through `models_text` calling `workers.preflight(root)` (`brief.py:114`).
- Same row, wave column "2-4, 9, 10 (`brief`), any wave for `worker --take-over`". `WORKER_WAVES` is (2,3,4,9), and `abandon_started` calls `pointer_dir` (`workers.py:604`).
- Same row, exit 4. `stalled()` uses exit 4 (`workers.py:47-48`).

**Buckets rows**
- `E-ITER-CYCLE`, kinds "hard, partial, completion or planned-order (conditional and after-state edges are not followed)". `ORDER_KINDS` and `find_cycle` follow only edges with a `to` (`themes.py:34-39`, `174-201`). The row's wave 3 and exit 1 also match.
- `E-ITER-THEME-TOO-LARGE`, "more issues than `link_slice_size`". `len(t["rows"]) > THEME_SIZE_LIMIT`, and `thresholds.json:5` gives 24 (`themes.py:224-227`). Each `<name>/<n>` block is judged on its own, which matches "(or a part of one)".

**`E-ITER-REVIEW-CAP`**
- "cap of rounds (3 unless the ledger was made with another cap) or ended ESCALATE (`prepare qa`)". `check_cap` reads `cap_reviews`, else `CAP=3`, and tests `last.decision == "ESCALATE"` (`qa.py:120-139`).
- "safety, data-loss, missing-requirement or unreadable row is unresolved (`brief`, `ruling approve`, `apply --approved`)". `refuse_while_blocking` uses `STRICTNESS`, which includes `unreadable` (`review.py:24-30`, `399-411`). It is called only at `iterplan.py:2144`, `2294` and `apply.py:85`. `publish-prep` is unbuilt.
- Exit 5 and the wait effect.

**`E-ITER-NO-OWNER`**
- It fires on "a story has no candidate", at wave 6, with exit 1 (`assignment.py:205-207`, `iterplan.py:1549-1560`).

**Rows nothing raises**
- `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT` and `E-ITER-HAND-EDIT-UNVERIFIED`: "no code raises it in this version". The three names occur only in `SKILL.md`, `error-codes.json` and `refs/map.md`, with no raise site in any `.py` file.

**`E-ITER-LIVE-DRIFT`**
- Compared columns, the "not in the earlier read" case, the `move` ruling exemption, the "assigned to a person who has left" key source, and "in-scope issue opened since the snapshot" (`live.py:39-57`, `125-145`, `255-263`; `iterplan.py:1759-1778`). Exit 1 and "inside apply a changed value is a drift row" also match.

**`E-ITER-LIVE-STALE`**
- "no live read", and "map or rulings changed after the newest live read" (`live.py:416-428`).
- `apply-plan.tsv` "missing, edited by hand, no longer matches the last ok `plan-writes`", "no ok receipt means stale", and "a newer live read is not among the files `plan-writes` read" (`qa.py:62-81`).
- "also in `prepare qa --target plan`, wave 9" (`iterplan.py:1902-1910`).
- "`brief` builds plan rows that differ from the file" (`iterplan.py:2167-2175`).
- "at wave 11 the newest live read is not later than the approval" (`apply.py:79-84`).
- "`apply` called with no `apply-plan.tsv` stops ... exit 1 and no error code" (`iterplan.py:2372-2378`).
- Exit 4, and the wave column 9-11.

**`E-ITER-REVIEW-STALE`**
- Brief states: none ("not run"), revise ("not passed"), stale, and escalate with no open Decision row (`iterplan.py:2147-2164`, `review.py:294-320`).
- `ruling approve` also needs every open Decision row named (`iterplan.py:2295-2308`).

**Approval rows**
- `E-ITER-NOT-APPROVER`: `a.by != approver["id"]` (`iterplan.py:2245`).
- `E-ITER-APPROVAL-REFUSED`:
  - bad `without` or `accept-findings` list, and extra words (`brief.py:454-520`);
  - another run's line, a relay with no name, `--relayed-by` on chat, and a non-ISO `--at` (`iterplan.py:2249-2273`);
  - an `accept-findings` token that is not an open Decision row at its cap (`review.py:365-386`, `iterplan.py:2287-2293`).
- `E-ITER-APPROVAL-STALE`: plan hash mismatch (`apply.py:63-68`), old plan code (`iterplan.py:2275-2280`), and `approval-brief.md` missing or built for another plan code (`iterplan.py:2309-2319`). Waves 10 and 11.

**`E-ITER-NOT-APPROVED` and `E-ITER-KIND-NOT-APPROVED`**
- `E-ITER-NOT-APPROVED`: no approval row for the id (`apply.py:45-57`). The guard has the same refusal for a missing approval and for another plan hash (`gh.py:673-678`). `check_approved` has already refused both, the second as `E-ITER-APPROVAL-STALE` (`apply.py:62-68`), and the approval passed to the applier is the checked row.
- `E-ITER-KIND-NOT-APPROVED`: `apply --approved` checks for `blocked-by` and `blocked-by-remove` (`apply.py:35`, `88-94`), and `writeplan.py` builds only the eight other kinds (`writeplan.py:28-36`, calls at 232-471).
- The guard also refuses a dropped `approved` kind (`gh.py:679-682`), but `filtered()` removes those rows before any row runs (`apply.py:103-114`, `1065`). The row also states exit 4.

**`E-ITER-WRITE-FAILED` and `E-ITER-WRITE-DRIFT`**
- Failed conditions:
  - a missing trigger label, board item, target iteration or Project option (`apply.py:762-794`);
  - a required row that failed, drifted or never ran (`apply.py:384-393`);
  - a gh refusal or failed read inside a row (`apply.py:395-402`);
  - the guard refusing `approved` (`apply.py:510-513`, `519-524`);
  - a left-over `intent`, and the count rule (`apply.py:972-1034`, `1037-1049`).
- It wins over drift, and the verdict uses the last journal state of every action, including rows from earlier calls and rows of dropped kinds (`apply.py:1039-1056`, `journal.py:46-68`). Exit 1.
- Drift conditions:
  - a changed value, an already approved issue or an unreadable approval (`apply.py:208-217`, `473-499`, `702-719`);
  - a read-back value that is neither the planned nor the old one (`apply.py:844-851`);
  - the drift-only gate in `verdict`, and the drifted `iteration` row ending as `E-ITER-WRITE-FAILED` through the count rule.

**`E-ITER-WATCH-NOT-READY`**
- It covers a skip word or the `blocked` word, for stories whose `approved` row is `verified` (`readycheck.py:146-194`, `342-365`; `iterplan.py:2431-2442`). Wave 11 and exit 1.

**Row text and JSON**
- Wave, effect and exit values of each of the 19 rows are the same in `SKILL.md` and `error-codes.json` (`error-codes.json:136-268`).

**"Outcome partial"**
- Journal states `failed`, `intent` and `drift`, plus the watcher-skipped section, all add escalation items, so the outcome is `partial` (`closeout.py:155-219`, `260-261`).

## Not verified

- Wave and exit values for `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT` and `E-ITER-HAND-EDIT-UNVERIFIED`. No code raises them, so there is nothing to compare against.
- Character-level identity of the two texts. I compared the `SKILL.md` rows and JSON entries by eye, not by diff.
- `refs/apply.md`, which the `E-ITER-WRITE-DRIFT` row cites. It is outside the code I was asked to read against.
- `selection.py`, `workmap.py`, `mapcheck.py`, `snapshot.py`, `intake.py` and `cards.py` were not read in full. I confirmed by grep that they raise none of these 19 codes.
- My first grep returned only `iterplan.py` hits. I re-ran the search with a wider pattern and used that result for the raise sites.

Files read:
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` (lines 120-167)
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/`: `workers.py`, `themes.py`, `qa.py`, `review.py`, `apply.py`, `brief.py`, `live.py`, `readycheck.py`, `gh.py` (lines 610-775), `closeout.py`, `state.py`, `journal.py`, `assignment.py`, `rulings.py`, `writeplan.py`
