sha256 of the file the reader was given: SKILL.md be1c1a23370f9a85f204e59232a381fa2b5ebc89a3c826425e0c4df017b7f2f3; error-codes.json 47eb637b00897c2b2cbf67c526629d87cd03de77394a8158a78211c8bc591b87
reader prompt: ./artifacts/reader-prompts/final-skill-B-read-2.md

**Disagreements (A and O): 1, an omission.**

O-1, E-ITER-LIVE-STALE, "when" cell. Grade: Medium, consumer-unknown (no consumer found that depends on it).
- The words are: "there is no live read, the map or the rulings changed after the newest live read, `apply-plan.tsv` is missing, ... or at wave 11 the newest live read is not later than the approval; `apply` called with no `apply-plan.tsv` stops before any of these checks, with exit 1 and no error code". The row never says which `apply` calls make "these checks".
- The code: `_apply` (iterplan.py:2368-2389) runs `applymod.dry_run` when `--approved` is empty. `dry_run` (apply.py:231-271) makes no stale check of any kind. Only `check_approved` (apply.py:60-95, reached from iterplan.py:2390) calls `live.stale_reason`, `qa.plan_stale` and the "newest live read is not later than approval" check. So a plain `apply` on a stale plan gives no E-ITER-LIVE-STALE, and the sentence "`apply` ... stops before any of these checks" suggests it would. The cell reads as the whole rule for `apply` and omits that only `apply --approved` makes them.
- The same sentence is in `error-codes.json`.

**Notes (N)**

- N-1, E-ITER-CYCLE and E-ITER-THEME-TOO-LARGE. `check buckets` prints only the first coded problem as `code=` (iterplan.py:1195-1198). If both a too-large theme and a cycle exist, one code is shown, though both are in `errors`. This changes nothing a reader would act on.
- N-2, E-ITER-WORKER-STALLED, "no `HOME` is set". The code tests `if not home` (workers.py:52), so an empty HOME also raises. Wording only.
- N-3, E-ITER-WORKER-STALLED, "two or more worker ids that ever held the round stub". `worker_ids_for` counts every id in `workers.tsv` for that stub, including ids left by `reset_wave` after a `--rebuild` (workers.py:619-642). The words "ever held" are accurate. The cell's lead-in, "a replacement worker also failed", suggests only replacements count.

**What held**

I compared each of these against the code and found them equal.
- **JSON copy.** The 19 entries in `error-codes.json` match the SKILL.md rows in all five cells (the same 38-row table, rows 20-38 at lines 148-166). Exit values match for all 19.
- **E-ITER-WORKER-STALLED.**
  - Raise sites: workers.py:48, 54, 330, 372, 481, 594, plus iterplan.py:940, 1128, 1277, 1914 and 2058. Exit 4.
  - The waves hold: `prepare` is wave 2, `prepare merge` 3, `pairs` and `prepare qa --target links` 4, `prepare qa --target plan` 9, and `brief` reads the model list at brief.py:114. `worker --take-over` reaches the HOME check through `abandon_started` and `pointer_dir`, so any wave. `worker --end-check` checks no wave number (workers.py:479-481).
  - The `replaced`-row rule (workers.py:589-596), the `check qa` two-or-more-ids rule (iterplan.py:2055-2060), and "a worker started on a stub already replaced once" (workers.py:371-374) all match.
- **E-ITER-CYCLE.** Edge kinds hard, partial, completion and planned-order are followed; conditional and after-state are not (themes.py:34-39, 174-201, 300-304). Wave 3, exit 1.
- **E-ITER-THEME-TOO-LARGE.** The limit is `link_slice_size` (24 in `thresholds.json`), a strict `>`, counted per block, so a part counts on its own (themes.py:224-227).
- **E-ITER-NO-OWNER.** Raised at assignment.py:205 and iterplan.py:1549-1560; wave 6, exit 1, "failed" and not a stop.
- **E-ITER-ROUTE-MISSING, E-ITER-HAND-EDIT, E-ITER-HAND-EDIT-UNVERIFIED.** There is no raise site in any non-markdown file under `src/superclaude`, so "no code raises it in this version" is true.
- **E-ITER-REVIEW-CAP.**
  - A cap of 3 unless the ledger says otherwise, or a last decision of ESCALATE (qa.py:120-140; ledger.py:63-64, 119-122).
  - Strict rows are those whose strictest member is safety, data-loss, missing-requirement or unreadable and whose status is not `resolved` (review.py:259-264, 390-411).
  - The helper is called by `brief` (iterplan.py:2144), `ruling approve` (2294) and `apply --approved` (apply.py:85). All return a wait with exit 5.
  - "Never accepted" matches `acceptance_problems` (review.py:380-381).
- **E-ITER-LIVE-DRIFT.**
  - The baseline is `plan-facts.tsv`, else the snapshot (iterplan.py:1758-1764).
  - A key that left the plan keeps its row (live.py:384-388).
  - Planned keys are the map's stories, move-ruling keys, and open issues assigned to a person who has left (live.py:39-58). A missing key is drift unless a `move` ruling names it (live.py:125-145). An in-scope issue not in `keys.tsv` is drift (live.py:255-263).
  - Exit 1, not a stop (iterplan.py:1772-1779).
- **E-ITER-LIVE-STALE, apart from O-1.**
  - Each listed case has a code site: `live.stale_reason` (live.py:416-428), `qa.plan_stale` (qa.py:62-81), the `brief` row rebuild (iterplan.py:2167-2175), and the later-than-approval check (apply.py:73-84).
  - A plan-writes receipt of any other status is ignored (qa.py:66-70).
  - A rebuild with identical bytes is not stale. A missing `apply-plan.tsv` is exit 1 with no code (iterplan.py:2372-2378).
  - Exit 4.
- **E-ITER-REVIEW-STALE.**
  - The states none, revise, stale and escalate-with-no-open-Decision-row match (iterplan.py:2148-2164; review.py:294-320).
  - The `ruling approve` rule that the line must name every open Decision row matches (iterplan.py:2296-2308).
  - The `blocked` state that `brief` can print is unreachable, because `refuse_while_blocking` runs first.
- **E-ITER-NOT-APPROVER.** Raised at iterplan.py:2245-2248, wave 10, exit 4.
- **E-ITER-APPROVAL-REFUSED.**
  - Grammar: brief.py:448-520 covers a bad `without` or `accept-findings` list and extra words.
  - Other refusals: another run (iterplan.py:2268), relay without a name (2249), `--relayed-by` on chat (2255), a non-ISO `--at` (2261), and an `accept-findings` token that is not an open Decision row at its cap (review.py:365-386).
- **E-ITER-APPROVAL-STALE.** A changed plan hash (apply.py:63), an old plan code (iterplan.py:2275), and `approval-brief.md` missing or built for another plan code (2309-2319).
- **E-ITER-NOT-APPROVED.**
  - `approval_row` raises it (apply.py:45-57).
  - The guard (gh.py:673-678) gives it for a missing approval and for a plan-hash mismatch.
  - `check_approved` refuses both before any row runs, the second as E-ITER-APPROVAL-STALE, so the guard cannot give it inside a row.
- **E-ITER-KIND-NOT-APPROVED.**
  - The blocked-by check is at apply.py:88-94.
  - `write_order_per_story` and `ORDER` have no blocked-by kind, and `writeplan.py` has no such kind.
  - The guard's dropped-`approved` refusal is at gh.py:679-681, and `filtered()` removes dropped-kind rows first (apply.py:103-114).
- **E-ITER-WRITE-FAILED.**
  - Every listed cause matches the code: apply.py:392 and 398-402, 762-798, 510-513, 1037-1049, 1005-1034.
  - The verdict reads the last journal state of every action (journal.py:66-73), so earlier-call and dropped-kind rows count, and it wins over drift.
  - Exit 1.
- **E-ITER-WRITE-DRIFT.** `decide`, `approved_since_planning`, the `_approve` value and read-back checks, and `_landed` match. It applies only when nothing failed and the count rule holds (apply.py:1050-1055).
- **E-ITER-WATCH-NOT-READY.** `check` judges only stories whose `approved` row is `verified` (readycheck.py:344-365). `already-correct` goes to "left" and is not judged. The open-blocker or unreadable-blocker case is the watcher-skip word `blocked` (readycheck.py:192-193). Exit 1 (iterplan.py:2431-2442).

**What I did not read or verify**

- **Unread files.** I did not read these lib files in full. I only grepped them for the codes: `cards`, `links`, `rulings`, `selection`, `workmap`, `mapcheck`, `render`, `tables`, `keys`, `planrecord`, `branches`, `config`, `intake` and `assignment`. For `state.py`, `gh.py`, `snapshot.py` and `writeplan.py` I read only the parts named above.
- **`refs/apply.md`.** The E-ITER-WRITE-DRIFT row cites it for repeat-run drift cases. I did not open it, since it is a document, not code.
- **Waves for the three codes nothing raises.** I could not verify the waves for E-ITER-ROUTE-MISSING (7, 8) or the two HAND-EDIT codes (8), because no code raises them.
- **"Outcome partial".** I verified that the outcome derives from journal and escalation items (closeout.py:260-261), not from the error codes themselves. I did not trace every path into those items.
