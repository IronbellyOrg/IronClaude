sha256 of the file the reader was given: SKILL.md 02cc08432d2fe9e65b2fcf913703e62ba8ff1e2436f38ec3ad5b0e53fe5d090d; error-codes.json 232e192c0b8baf33870d67f46d2895d0b4312b0b71ec1a2d13599be45829ce6b
reader prompt: ./artifacts/reader-prompts/final-skill-B-read-7.md

No A or O disagreements found in rows 20 to 38 or in the matching `error-codes.json` entries. Every code, wave, condition, exit code and effect I checked matched the code. I list four wording-level notes (N), then what held, then what I did not read.

## Disagreements (A and O)

None verified.

## Notes (N)

1. **N, `E-ITER-NO-OWNER`.** The text says "a story has no candidate".
   - The code at `scripts/lib/assignment.py:198-207` only looks at selected stories (`inp.selected`, the `in` rows of the selection). It reports a story when no person passes `is_candidate` (`assignment.py:103-117`): active, write access, holds the card's `needs`, and for a light person fits the light profile.
   - "Candidate" is not defined in the row. Nothing a reader would act on changes.
2. **N, `E-ITER-WORKER-STALLED`, "the guard preflight refused".** The preflight only runs when a worker is about to start. `_prepare` returns before it when there are no open issues (`iterplan.py:935-938`). `_pairs` returns before it when there are no pairs (`iterplan.py:1265-1277`).
3. **N, `E-ITER-LIVE-STALE`, "(also in `prepare qa --target plan`, wave 9)".** It sits after the "newer live read is not among the files `plan-writes` read" clause. In code, `prepare qa --target plan` raises this code for every `plan_stale` reason (`iterplan.py:1902-1910`, `qa.py:62-81`), not only that clause. It does not call `live.stale_reason` directly. The map and rulings are checked through the `plan-writes` receipt hashes instead.
4. **N, `E-ITER-THEME-TOO-LARGE`.** The count is only well-formed `- KEY | rank | note` rows per `### Theme:` block (`themes.py:224`, `themes.py:117-127`). "Holds more issues" matches that for any well-formed block.

## What held (compared and equal)

- **Text and JSON.** SKILL.md rows 20 to 38 and the matching entries in `data/error-codes.json` have the same wave, when, effect and exit text. I compared them by eye, not with a diff tool.
- **`E-ITER-WORKER-STALLED`.**
  - **Sites.** The error is built at `workers.py:47-48` and exits 4. The raise sites are `workers.py:54` (no HOME), `330`, `372` (stub already replaced once), `481` (end-check, no start record), `594` (replacement also failed), `252`, and the `iterplan.py` preflight raises at `940`, `1128`, `1277`, `1914`.
  - **`check qa`.** It raises when a report fails and two or more worker ids ever held the stub (`iterplan.py:2055-2060`).
  - **Wave numbers.** `end_check` checks no wave number (`workers.py:478-481`).
  - **`brief` and HOME.** `brief` reaches `workers.preflight` through `models_text` (`brief.py:108-125`). Only a missing HOME raises there. A refused preflight just gives "not reported".
  - **Take-over.** `abandon_started` calls `pointer_dir`, which needs HOME (`workers.py:599-616`).
- **`E-ITER-CYCLE`.**
  - **Edge kinds.** `ORDER_KINDS` is hard, partial, completion and planned-order (`themes.py:34-39`). Conditional and after-state edges are skipped (`themes.py:174-201`).
  - **Raise site.** The only raise site is `themes.py:300-304`, reached through `check buckets` (exit 1).
- **`E-ITER-THEME-TOO-LARGE`.** It is raised at `themes.py:224-227` against `link_slice_size`, and counts a part as its own block.
- **`E-ITER-REVIEW-CAP`.**
  - **Cap and escalate.** `check_cap` refuses when `len(rounds) >= cap_reviews` or the last decision is ESCALATE (`qa.py:120-140`), and `_decision` sets ESCALATE at the cap (`cli/review/ledger.py:119-122`).
  - **Strict rows.** `refuse_while_blocking` covers unresolved safety, data-loss, missing-requirement and unreadable rows (`review.py:19-30`, `review.py:390-411`).
  - **Callers.** `brief` (`iterplan.py:2144`), `ruling approve` (`iterplan.py:2294`) and `apply --approved` (`apply.py:85`). Exit 5 shows as a wait in `_prepare_qa`, `_refusal` and `_apply`.
- **`E-ITER-NO-OWNER`.** It is raised at `iterplan.py:1549-1560` as a failed check with exit 1 in wave 6.
- **`E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED`.** None of the three appears as a raise site in `scripts/`. I found no dynamically built code string.
- **`E-ITER-LIVE-DRIFT`.**
  - **Baseline.** The baseline is `plan-facts.tsv`, or the snapshot projection on the first read (`iterplan.py:1758-1764`).
  - **Kept rows.** Keys that left the plan keep their last row (`live.py:384-388`).
  - **Keys in the read.** They come from planned stories, `move` rulings and open issues assigned to a person who has left (`live.py:39-58`).
  - **Missing rows.** A key with no earlier row is drift unless a `move` ruling names it (`live.py:125-145`), and issues opened since the snapshot count too. Exit 1.
- **`E-ITER-LIVE-STALE`.**
  - **Conditions.** `live.stale_reason` covers no live read and a changed map or rulings (`live.py:416-428`). `plan_stale` covers the missing receipt, missing file, input hash changes, a newer live read not among the inputs, and a hand edit (`qa.py:62-81`).
  - **Wave 11 and brief.** At wave 11 the read must be later than the approval (`apply.py:73-84`). `brief` raises it when its rebuilt rows differ from the file (`iterplan.py:2167-2175`).
  - **`apply` cases.** `apply` with no `apply-plan.tsv` exits 1 with no code (`iterplan.py:2372-2378`). The dry run makes none of the checks (`apply.py:231-271`).
  - **Exit.** Exit 4.
- **`E-ITER-REVIEW-STALE`.**
  - **`brief`.** It covers not run, not passed, stale, and escalate with no open Decision row (`iterplan.py:2147-2164`).
  - **`ruling approve`.** It also requires the open Decision rows to be named (`iterplan.py:2295-2308`).
- **`E-ITER-NOT-APPROVER`.** It is raised at `iterplan.py:2245-2248`.
- **`E-ITER-APPROVAL-REFUSED`.** The raise sites match the text:
  - **Line shape.** `brief.py:454-520`: not the exact line, `without` and `accept-findings` lists, and extra words.
  - **Run, relay, time.** `iterplan.py:2268-2273` (another run), `2249-2260` (relay name and `--relayed-by` on chat), `2261-2266` (`--at`).
  - **Accept tokens.** Tokens that are not open Decision rows at the cap (`iterplan.py:2287-2293`, `review.py:365-386`).
- **`E-ITER-APPROVAL-STALE`.** Plan hash at `apply.py:63-68`, old plan code at `iterplan.py:2274-2280`, and the brief file at `iterplan.py:2309-2319`.
- **`E-ITER-NOT-APPROVED`.**
  - **Raise site.** `apply.py:45-57`.
  - **Guard.** The guard gives the same code for a missing approval or another plan hash (`gh.py:673-678`). `check_approved` has already refused both before any row runs (`apply.py:62-68`).
- **`E-ITER-KIND-NOT-APPROVED`.**
  - **Check.** `apply.py:88-94` checks the blocked-by kinds across all plan rows, whether or not the approval drops them.
  - **Plan builder.** It builds only the eight kinds in `ORDER` and the `make_row` calls (`writeplan.py:28-37`, `149-217`, `235-515`).
  - **Dropped `approved`.** The guard's refusal at `gh.py:679-682` cannot be reached in a row, because `filtered` removes dropped kinds first (`apply.py:103-114`, `1065`).
- **`E-ITER-WRITE-FAILED`.**
  - **Verdict.** `apply.py:1037-1056` reads the last journal state of every action. A failed or `intent` row, or a count-rule problem, gives this code, and it wins over drift.
  - **Failed rows.** The failed-row causes in the text match the code.
    - Gh wrapper refusals and failed reads: `apply.py:395-402`.
    - Missing label, board item, iteration or option: `apply.py:732-798`.
    - Required row failed, in drift or not run: `apply.py:384-393`.
    - Guard refusal: `apply.py:509-513`.
  - **Count rule.** `apply.py:972-1034`.
  - **Exit and outcome.** Exit 1, and outcome partial through the journal rows (`closeout.py:155-219`, `260-261`).
- **`E-ITER-WRITE-DRIFT`.**
  - **Drift cases.** Value changed since planning (`apply.py:459-466`), already approved or unreadable (`apply.py:489-499`, `702-719`), a read-back that is neither value (`apply.py:844-851`), and the repeat-run and approved-here cases (`apply.py:434-458`, `477-488`).
  - **Verdict.** Drift counts only when nothing failed and the count rule holds (`apply.py:1050-1055`).
- **`E-ITER-WATCH-NOT-READY`.** It is raised at `iterplan.py:2431-2442`.
  - **Which stories.** Only stories whose `approved` row is last `verified` are judged. Any other row state, including `already-correct`, goes to "left" (`readycheck.py:344-357`).
  - **Skip words.** The watcher skip words and the blocker word are in `judge` (`readycheck.py:146-194`).
  - **Outcome.** Outcome partial comes from `skipped_by_the_watcher` in `closeout.py:139-152`.

## Not verified and not read

- I did not diff the SKILL.md and JSON text character by character.
- I did not check whether any of these exit-4 codes marks the whole run as stopped. Only `check_install` (`state.py:687-705`) sets `stopped`. The word "stop" in the Effect column is read as "the verb stops".
- I did not open `refs/apply.md`, which the `E-ITER-WRITE-DRIFT` row points to. I checked only that the code has the drift cases that sentence names.
- I did not read these named files in full: `tables.py`, `keys.py`, `render.py`, `cards.py`, `links.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `snapshot.py`, `intake.py`, `config.py` and `branches.py`. I only grepped them for the codes. I read only the relevant parts of `state.py`, `gh.py` and `iterplan.py`.
- I did not check `Ctx.config` and `_error_result` beyond what the rows in this region need.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`:
- `skills/sc-iteration-plan-protocol/SKILL.md`
- `skills/sc-iteration-plan-protocol/data/error-codes.json`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/workers.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/themes.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/qa.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/review.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/live.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/brief.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/apply.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/readycheck.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/closeout.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/assignment.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/gh.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/journal.py`
- `cli/review/ledger.py`
