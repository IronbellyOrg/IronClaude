sha256 of the file the reader was given: 37ea8290124afb2a40e415be57a84291d0585958b3e3fd0435ffdcf3cf6b83ba (SKILL.md); 34b0a64d046624ba3bfea4b13ed50ee544291b5c0593018d5bde0d1bc05b8d27 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-4.md

**Result: no disagreement of kind A or O found in the 19 rows or their JSON entries. Three wording notes and some items I could not verify are below.**

## A and O disagreements

None. I checked every sentence of each row against the raise site and every part of the function around it. The rows that read as complete rules held up when I looked for conditions the text leaves out.

## Notes (N, wording only, no condition a reader would act on changes)

1. **`E-ITER-LIVE-STALE`, the words "(also in `prepare qa --target plan`, wave 9)".**
   - The parenthesis follows the "newer live read" clause. In code, `prepare qa --target plan` applies all of `qa.plan_stale`: no ok `plan-writes` receipt or no `apply-plan.tsv`, a changed recorded input, a newer live read, and a hand-edited plan file (`qa.py:62-81`, called at `iterplan.py:1902-1910`).
   - `prepare qa` does not call `live.stale_reason`. A changed map or ruling file still stops it through the recorded input hashes.
   - The result is the same; only the scope of the parenthesis is unclear.
2. **`E-ITER-APPROVAL-REFUSED`, "an `--at` that is not ISO 8601".**
   - The code accepts whatever `datetime.fromisoformat` accepts after replacing a trailing `Z` with `+00:00` (`iterplan.py:2262`).
   - That is the only test, so "ISO 8601" is the code's own reading of the format.
3. **`E-ITER-WORKER-STALLED`, "no `HOME` is set when a worker is started".**
   - `prepare`, `prepare merge`, `pairs` and `prepare qa` also hit this stop in `workers.preflight` (`iterplan.py:938`, `1126`, `1275`, `1912`) before any worker exists.
   - The wave column "2-4, 9" already covers those verbs.

## What held (compared and found equal)

- **JSON against table:** all 19 rows match `data/error-codes.json` word for word in the code, wave, when, effect and exit fields.
- **`E-ITER-WORKER-STALLED`:**
  - The raise sites are the replaced stub (`workers.py:593-596`, called from `iterplan.py:854`) and the `check qa` test of two worker ids (`iterplan.py:2055-2060`).
  - They also cover starting a worker on a stub already replaced once (`workers.py:371-374`) and `end_check` with no start record, with no wave-number check (`workers.py:478-481`).
  - The remaining sites are preflight refusal (`workers.py:250-252`, plus the four verbs above) and `HOME` unset (`workers.py:51-57`).
  - `HOME` unset is reached on start via preflight, on end-check via `pointer_dir` (`workers.py:508`, `530`, `585`), on take-over via `abandon_started` (`workers.py:604`), and on `brief` via `models_text` (`brief.py:114`). Exit is 4 throughout.
- **`E-ITER-CYCLE`:**
  - Raised in `themes.py:300-304`, with edge kinds hard, partial, completion and planned-order (`themes.py:34-39`).
  - Conditional edges and after-state edges are not followed. After-state edges have `to` set to None.
  - The verb exits 1 in wave 3 (`iterplan.py:1190-1199`).
- **`E-ITER-THEME-TOO-LARGE`:**
  - The test is `len(rows) > THEME_SIZE_LIMIT` per theme block (`themes.py:224-227`), and a part of a theme is its own block.
  - The limit is `link_slice_size`, 24 in `thresholds.json` (`themes.py:26`).
- **`E-ITER-REVIEW-CAP`:**
  - The `prepare qa` test is `len(rounds) >= cap_reviews` (default 3) or `decision == ESCALATE` (`qa.py:120-139`).
  - `refuse_while_blocking` covers `brief`, `ruling approve` and `apply --approved` (`iterplan.py:2144`, `2294`; `apply.py:85`; `review.py:399-411`).
  - The blocked categories are safety, data-loss, missing-requirement and unreadable, with any status other than resolved. Exit 5 and the wait text agree.
- **`E-ITER-NO-OWNER`:** wave 6, a story whose candidate list is empty (`assignment.py:205-207`, `iterplan.py:1549-1560`), exit 1.
- **`E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED`:** no raise site for any of the three in `src/superclaude` (grep, case-insensitive, `*.py`). "No code raises it in this version" is true.
- **`E-ITER-LIVE-DRIFT`:**
  - It compares projection columns against the previous `plan-facts.tsv` (the snapshot projection when that file is missing).
  - It also flags a key missing from the earlier read unless an effective `move` ruling names it (`live.py:125-145`), and an in-scope key opened since the snapshot (`live.py:255-263`).
  - The verb exits 1 (`iterplan.py:1772-1779`).
- **`E-ITER-LIVE-STALE`:**
  - Each clause matches `live.stale_reason`, `qa.plan_stale`, `brief`'s row comparison (`iterplan.py:2167-2175`) and the wave 11 newest-read-versus-approval test (`apply.py:73-84`).
  - The rebuild-with-same-bytes rule is a hash comparison, and no ok receipt gives stale.
  - `apply` with no `apply-plan.tsv` returns exit 1 with no code (`iterplan.py:2372-2378`), for both the dry run and `--approved`.
  - Exit 4 everywhere it is raised.
- **`E-ITER-REVIEW-STALE`:**
  - The states `stale`, `none`, `revise` and `escalate` with no open Decision row give this code in `brief` (`iterplan.py:2148-2164`).
  - `ruling approve` adds the test that the line names every open Decision row (`iterplan.py:2296-2308`).
  - The `blocked` state in `brief`'s message table is unreachable because `refuse_while_blocking` raises first. The text does not mention it, so nothing in the text is wrong.
- **`E-ITER-NOT-APPROVER`:** `--by` compared with the approver's id, checked first (`iterplan.py:2245-2248`), exit 4.
- **`E-ITER-APPROVAL-REFUSED`:** every listed trigger matches `brief.parse_line` (`brief.py:454-520`) and `_approve` (`iterplan.py:2249-2293`).
  - It also matches the `acceptance_problems` text for tokens that are not open Decision rows at the cap (`review.py:365-386`).
- **`E-ITER-APPROVAL-STALE`:**
  - The three triggers are the plan hash (`apply.py:63-68`), the old plan code (`iterplan.py:2275-2280`) and the `approval-brief.md` first-line test (`iterplan.py:2309-2319`).
  - Waves 10 and 11 are right.
- **`E-ITER-NOT-APPROVED`:**
  - Raised in `apply.approval_row` (`apply.py:45-57`). A hash mismatch gives `E-ITER-APPROVAL-STALE` first.
  - The guard lines (`gh.py:673-678`) cannot fire in a row, because the Applier is handed the already-checked row.
- **`E-ITER-KIND-NOT-APPROVED`:**
  - `check_approved` tests for `blocked-by` and `blocked-by-remove` plan rows (`apply.py:35`, `88-94`).
  - The plan builder's `ORDER` and `write_order_per_story` hold no such kind, so no row can trip it.
  - The guard test on `without` containing `approved` (`gh.py:679-681`) is unreachable in a row, because `filtered` drops those rows first (`apply.py:103-114`).
- **`E-ITER-WRITE-FAILED` and `E-ITER-WRITE-DRIFT`:**
  - They match `verdict` (`apply.py:1037-1056`): failed or intent states and count-rule problems give FAILED, which wins; otherwise any drift gives DRIFT.
  - Each clause matches its journal source: `requires` (`apply.py:384-393`), the label, board item, iteration and option failures (`apply.py:739-798`), the guard refusal (`apply.py:509-513`), and the already-approved and unreadable-approval drift (`apply.py:489-499`, `702-719`).
  - The read-back drift cases (`apply.py:844-851`) and the `count_rule` exclusions (`apply.py:1009-1016`) also match.
- **`E-ITER-WATCH-NOT-READY`:**
  - It matches `readycheck.judge` and `check` (`readycheck.py:146-194`, `321-387`) and the exit 1 in `iterplan.py:2431-2442`.
  - Effect "partial" follows from `closeout.skipped_by_the_watcher` and `outcome_of`.

## Not verified

- **`refs/apply.md` (cited in the `E-ITER-WRITE-DRIFT` row):** a document outside the code list, so the "drift cases of a repeat run and of a watcher piece" were not read there. The code does produce both cases (`apply.py:436-458`, `477-488`).
- **`E-ITER-WRITE-FAILED`, effect "outcome partial":**
  - The code makes the count rule alone enough for exit 1 and `E-ITER-WRITE-FAILED` (`apply.py:1042-1049`).
  - Outcome "partial" comes only from `closeout.write_items` (`closeout.py:155-219`, `260-261`), which lists failed, intent, drift and restricted rows, the watcher skips, and nonzero closed, restricted or mismatch counts.
  - A count-rule failure with no failed, drift or restricted row would therefore give outcome "complete" with exit 1.
  - I could not establish a reachable case for that, so I do not report it as a disagreement.
- **`E-ITER-WORKER-STALLED`, no start record on starting a worker (`workers.py:328-330`):** the verb always calls `start_wave` first, which records a snapshot, so I take the branch as unreachable through any verb. I did not run it.

## Not read

- `.dev/`, `tests/` and every design or planning document, as instructed.
- The unlisted modules `state.py` (beyond lines 120-220, 330-375, 640-735), `intake.py`, `snapshot.py`, `rulings.py`, `selection.py`, `workmap.py` and `mapcheck.py`, except where a raise site grep pointed to them. None of the 19 codes has a raise site in them.
- `cli/review/ledger.py` beyond the `cap_reviews` and `_decision` lines (95-125), which confirm that a non-PASS round at or past the cap gives ESCALATE.

Files read, all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/`:
- `skills/sc-iteration-plan-protocol/SKILL.md`
- `skills/sc-iteration-plan-protocol/data/error-codes.json`
- `skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `skills/sc-iteration-plan-protocol/scripts/lib/` (the files named in the findings above): `apply.py`, `brief.py`, `closeout.py`, `gh.py`, `live.py`, `qa.py`, `readycheck.py`, `review.py`, `state.py`, `themes.py`, `workers.py`
- `cli/review/ledger.py`
