sha256 of the file the reader was given: SKILL.md d5e4ae54015db66f93eb6db36d30b694547e0cb6a65f6d25de9119d266d81c33; error-codes.json 0e4a7dc99e676334f76295aac4a818ac89e9bc89071cde20142dad5167d537ab
reader prompt: ./artifacts/reader-prompts/final-skill-B-read-5.md

| Status | Result |
|---|---|
| DONE | Read the 19 rows (lines 148-166 of SKILL.md) and the matching 19 entries of error-codes.json against the code. Found no A or O disagreements. |
| NEXT | None. |

**Disagreements (A and O)**

None. For every sentence I checked, I found the raise site or the condition in the code and it matched. The checks I made that could have failed are in the "held" list.

**Notes (N, wording only)**

- N1. `E-ITER-NO-OWNER`, "a story has no candidate". The code tests only the selected stories (`assignment.py:200-207`, `iterplan.py:1549`). The row's wave and verb context already say this, so no reader would act differently.
- N2. `E-ITER-REVIEW-CAP`, effect "wait for the approver". The wait line for a blocking row says to fix it with rulings and a rebuild, then run a new round (`review.py:410`). The row's own parenthetical says the same, so the two do not conflict.

**What held (compared and found equal)**

- Table versus JSON. The text of the 19 rows equals the 19 JSON entries in code, wave, when, effect and exit. I confirmed seven long phrases appear in both files, and I read all 19 rows in both.
- `E-ITER-WORKER-STALLED`:
  - Raised only through `workers.stalled` (`workers.py:47`, exit 4). Sites: `home_dir` (`workers.py:51`), no start record in `end_check` (`:481`), `failed_jobs_stall` (`:589`), "already replaced once" in `register_worker` (`:371`), and the preflight refusals (`iterplan.py:940, 1128, 1277, 1914`, and `start_wave` at `workers.py:252`).
  - `check qa` raises it when the report fails and `worker_ids_for` finds 2 or more ids (`iterplan.py:2055-2060`).
  - `brief` reaches it through `brief.Read`, `models_text`, `preflight`, then `home_dir` (`brief.py:99,114`).
  - `worker --take-over` raises it after moving the lock, because `abandon_started` calls `pointer_dir` (`workers.py:604`).
  - `end_check` has no wave-number check (`workers.py:479-481`).
- `E-ITER-CYCLE` and `E-ITER-THEME-TOO-LARGE`:
  - Raised only from `themes.check_text` and surfaced by `check buckets` as exit 1 (`themes.py:224-226, 300-304`; `iterplan.py:1190-1199`).
  - Order kinds are exactly hard, partial, completion and planned-order (`themes.py:34-39, 174-201`).
  - The limit is `link_slice_size`, 24 (`thresholds.json:5`), counted per theme block, so a part is counted on its own.
- `E-ITER-REVIEW-CAP`:
  - The cap comes from `cap_reviews`, default 3, and the refusal fires on `len(rounds) >= cap` or a last decision of ESCALATE (`qa.py:120-139`).
  - ESCALATE means a FAIL verdict at round n where n is at least the cap (`cli/review/ledger.py:119-122`).
  - A strict row (safety, data-loss, missing-requirement, unreadable) that is not `resolved` blocks, including a deferred one (`review.py:305-309, 390-411`).
  - Callers are `brief` (`iterplan.py:2144`), `ruling approve` (`:2294`) and `check_approved` (`apply.py:85`), all exit 5 and shown as a wait.
- `E-ITER-NO-OWNER`: raised at `iterplan.py:1549-1560`, exit 1.
- `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT` and `E-ITER-HAND-EDIT-UNVERIFIED`: the "no code raises it" claim is true. A search of all `.py` files in the skill found no raise site or constructed code string for any of them.
- `E-ITER-LIVE-DRIFT`:
  - The baseline is `plan-facts.tsv` if it exists, otherwise the snapshot projection (`iterplan.py:1758-1764`).
  - A key with no earlier row is drift unless a `move` ruling names it (`live.py:125-145`).
  - Planned keys are the map stories (or the selection), the moved keys and the open issues assigned to a person who has left (`live.py:39-58`).
  - A key that left the plan keeps its last row (`live.py:384-391`).
  - New in-scope issues are drift (`live.py:255-263`).
  - `live` exits 1 on drift (`iterplan.py:1772-1779`).
- `E-ITER-LIVE-STALE`:
  - Raised at `iterplan.py:1726, 1801, 1908, 2140, 2173`, in `_approve` (`:2286`) and in `check_approved` (`apply.py:72, 81`), all exit 4.
  - The checks in `live.stale_reason` and `qa.plan_stale` match the row: no live read, map or rulings changed, missing, hand-edited or mismatched `apply-plan.tsv`, the newest read missing from the receipt, and no ok receipt.
  - A rebuild that leaves the same bytes passes, because the comparison is by hash.
  - `brief` builds rows and compares them with the file (`iterplan.py:2167`).
  - At wave 11 the check is `read_at > approval time` (`apply.py:79`).
  - `apply` with no `apply-plan.tsv` returns exit 1 with no code (`iterplan.py:2372-2378`).
  - The dry run (`apply.py:231-271`) makes none of the stale checks.
  - `prepare qa --target plan` runs `plan_stale` (wave 9).
- `E-ITER-REVIEW-STALE`:
  - Raised only at `iterplan.py:2162` and `:2305`.
  - `brief` passes on pass, accepted-at-cap, or escalate with an open Decision row (`:2148-2151`).
  - `ruling approve` also requires every open Decision row to be named (`:2300-2303`).
- `E-ITER-NOT-APPROVER`, `E-ITER-APPROVAL-REFUSED` and `E-ITER-APPROVAL-STALE`:
  - The raise sites are `iterplan.py:2245-2318` and `brief.py:454-519`, all exit 4.
  - Refusal reasons: relay without a name, `--relayed-by` on chat, a bad `--at`, an inexact line, a bad `without` or `accept-findings` list, extra words, another run, and a token that is not an open Decision row at the cap (`review.py:365-386`).
  - Stale reasons: an old plan code (`iterplan.py:2275`), a missing brief or one built for another plan code (`:2310-2319`), and an approval row whose plan hash differs (`apply.py:63`).
- `E-ITER-NOT-APPROVED`:
  - Raised only by `approval_row` (`apply.py:45-57`).
  - The guard has the same two refusals (`gh.py:673-678`), but `check_approved` has already refused both, the second as APPROVAL-STALE, so the guard cannot give this code in a row.
- `E-ITER-KIND-NOT-APPROVED`:
  - `check_approved` checks `blocked-by` and `blocked-by-remove` (`apply.py:35, 88-94`).
  - The plan builder makes only the eight other kinds (`writeplan.py:28-37`, `make_row` calls).
  - The guard case for "approval drops approved" (`gh.py:679-682`) is unreachable in a row, because `filtered` removes dropped kinds first (`apply.py:103-114`).
- `E-ITER-WRITE-FAILED` and `E-ITER-WRITE-DRIFT`:
  - `verdict` reads the last state of every journaled action. FAILED wins over DRIFT, and a failed or intent row from an earlier call counts (`apply.py:1037-1056`).
  - Failure causes: gh wrapper refusals and failed reads in `execute` (`:395-402`), a missing label, board item, iteration or Project option (`:762-795`), a failed requirement (`:384-393`), an unsettled intent, and a guard refusal (`:509-513`).
  - The count rule excludes only the cases listed (`:972-1034`), so a drifted `iteration` row fails the count unless the story is excluded.
  - Drift causes: `decide` (`:208-216`), approved-since-planning (`:702-719`), and a read-back that is neither value (`:844-851`).
- `E-ITER-WATCH-NOT-READY`: only `verified` approved rows are judged, and `already-correct` is left to a person (`readycheck.py:344-365`). Skip words come from `judge`, and open or unreadable blockers give the own word (`:192-193`). The verb exits 1 (`iterplan.py:2431-2442`).
- "Not a stop; outcome partial": `outcome_of` gives "partial" when items remain and only a stop gives "stopped" (`closeout.py:260-261`). Failed, intent, drift and watcher-skipped rows all produce items (`closeout.py:155-219`).

**Not verified**

- The wave cells and exit codes of the three never-raised rows (ROUTE-MISSING, HAND-EDIT, HAND-EDIT-UNVERIFIED). With no raise site, the code gives nothing to compare. They match the JSON only.
- A corner of "outcome partial" for `E-ITER-WRITE-FAILED`. If only the count rule fails and every journal row ended verified or already-correct (a board value changed after the read-back), `write_items` would produce no item. The reported outcome could then be "complete" while the verb exits 1. I did not trace whether another item always covers it, so I am not reporting it as a disagreement.
- I located every code's raise sites by search across all the listed files, but I read in full only `workers.py`, `themes.py`, `qa.py`, `review.py`, `live.py`, `readycheck.py`, `apply.py`, `gh.py` (lines 610-775), `brief.py` (parts), `closeout.py` (lines 1-310) and the verb bodies in `iterplan.py`. For the rest (`cards.py`, `links.py`, `rulings.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `render.py`, `tables.py`, `keys.py`, `journal.py`, `planrecord.py`, `intake.py`, `config.py`, `branches.py`, `snapshot.py`, `assignment.py`, and `cli/review/ledger.py` beyond the cap logic) I relied on the search showing no further raise site for these 19 codes.
- I ran nothing. I did not open `.dev/`, `tests/` or any design document.
