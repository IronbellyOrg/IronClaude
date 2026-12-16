sha256 of the file the reader was given: 3aff3b585ed95959d3d081899d13220c4c0a7ed6101083111202399aa9d86100 (SKILL.md); c8c048ada511dddf806399ad9d670654705bac755e46214ee76ca6419d056099 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-11.md

Round 11, SKILL.md region B (error rows 20 to 38 and the matching error-codes.json entries): 0 A, 1 O, 3 N. Everything else held.

I compared the 19 rows and their JSON entries against the code. The JSON text for these 19 codes is the same as the table rows (compared by eye, not by a script).

DISAGREEMENTS

O1 (omission, reads as the whole rule). Row E-ITER-WATCH-NOT-READY, When cell: "ready-check lists a story this run approved that the watcher would skip, or that has an open blocker or a blocker list that could not be read". The same words are in the JSON entry.
- Code: readycheck.py:344-357. A story is judged only when the last journal state of its `approved` action is exactly `verified` (readycheck.py:350). Any other state, including `already-correct`, puts the story in the "Start left to a person" list with "its approved row is already-correct, so this run did not approve it" (readycheck.py:351-357). Stories in that list are never skipped or failed.
- Why it matters: a repeat `apply --approved` finds the earlier `verified` approved row, reads the value as the configured option, and writes a new journal row `already-correct` (apply.py:477-481, journal.note at apply.py:360-374, last state at journal.py:66-68). After that repeat call, a story approved by an earlier call is no longer judged by ready-check.
- The text does not say "approved" means "last journal state is `verified`", so a reader would expect an earlier call's approvals to be checked.

NOTES (wording only)

N1. E-ITER-LIVE-STALE, "a newer live read is not among the files `plan-writes` read (also in `prepare qa --target plan`, wave 9)". The parenthetical sits on that one clause only. In the code, `prepare qa --target plan` runs all of `qa.plan_stale` (qa.py:62-81, called at iterplan.py:1902-1910). That covers the missing plan file, a hand edit, no ok receipt and a changed input hash too. The unattributed list before it reads as general, so I count this as wording. Also, neither the row nor the JSON names `ruling approve` (iterplan.py:2281-2286), `plan-writes` (iterplan.py:1796-1803) or `live --require-fresh` (iterplan.py:1720-1728) as raisers. The row never claims a complete list of verbs.

N2. E-ITER-WORKER-STALLED, "no `HOME` is set". The code tests `os.environ.get("HOME")` for falsy (workers.py:51-57), so an empty HOME also counts.

N3. E-ITER-NOT-APPROVER, "the person recording the approval is not the approver". The code compares the `--by` person id with the id of the person whose role is approver (iterplan.py:2244-2248, rulings._approver at rulings.py:69-70). It does not look at who is actually recording.

WHAT HELD (compared and equal)

- E-ITER-WORKER-STALLED:
  - All raise sites are in the row: workers.py:54 (HOME), 252 (preflight refused), 330, 372-374 (stub already replaced), 481 (no start record), 594 (replacement also failed). iterplan.py:940, 1128, 1277 and 1914 re-raise the preflight cause. Line 2058 is the `check qa` case.
  - Waves: 2 (`prepare`), 3 (`prepare merge`), 4 (`pairs` and `prepare qa` links), 9 (`prepare qa` plan). The `check qa` rule is `worker_ids_for(...) >= 2` (iterplan.py:2054-2060).
  - brief: `models_text` → `workers.preflight` → `home_dir` raises it and nothing catches it (brief.py:108-125, iterplan.py:2166).
  - take-over: `abandon_started` calls `pointer_dir` unconditionally (workers.py:604).
  - end-check with HOME unset reaches `pointer_dir` at workers.py:585. Exit 4.
  - The "any wave number with no start record" claim holds (workers.py:479-481). `register_worker` at line 330 cannot be hit through the verb, because `start_wave` always records first.
- E-ITER-CYCLE: themes.py:300-304. Only `check buckets` calls `find_cycle`. ORDER_KINDS are hard, partial, completion and planned-order. Conditional and after-state edges, and edges with no `to`, are skipped (themes.py:34-39, 174-201). Exit 1.
- E-ITER-THEME-TOO-LARGE: themes.py:224-227. It is a strict `>` against `link_slice_size`, which is 24 (thresholds.json:5, themes.py:26). Each `name/N` part counts as its own theme. Exit 1.
- E-ITER-REVIEW-CAP:
  - `qa.check_cap` (qa.py:120-140) fires on rounds >= `cap_reviews` (default 3, ledger.py:63) or last decision ESCALATE (ledger.py:119-122). Exit 5.
  - `review.refuse_while_blocking` (review.py:399-411) fires on safety, data-loss, missing-requirement and unreadable rows that are not `resolved`.
  - Callers: `brief` (iterplan.py:2144), `ruling approve` (2294), `apply --approved` (apply.py:85).
  - Both raisers are turned into exit 5 waits (iterplan.py:1884-1893, 2109-2120, 2392).
- E-ITER-NO-OWNER: iterplan.py:1549-1560, assignment.py:205-207. Wave 6, exit 1.
- E-ITER-ROUTE-MISSING, E-ITER-HAND-EDIT, E-ITER-HAND-EDIT-UNVERIFIED: no raise site anywhere under src (only the JSON and docs). "no code raises it in this version" is true.
- E-ITER-LIVE-DRIFT: iterplan.py:1759-1780 and live.py:125-145. The baseline is `plan-facts.tsv`, or the snapshot on the first read. The `move` exemption is `ok_new`. Planned keys come from `planned_keys` (live.py:39-58): the map stories (selection when no map), effective `move` keys, and open issues assigned to a `left` person. New issues are in-scope keys not in `keys.tsv` (live.py:255-263). Exit 1.
- E-ITER-LIVE-STALE:
  - `live.stale_reason` (live.py:416-428) covers no live read and a changed map or rulings.
  - `qa.plan_stale` (qa.py:62-81) covers a missing `apply-plan.tsv`, a hand edit, no ok receipt, a newest read not among the receipt inputs, and a changed input. A same-bytes rebuild is not stale.
  - `brief` raises it when its rebuilt rows differ (iterplan.py:2167-2175).
  - `apply --approved` raises it on a read not later than the approval (apply.py:79-84), strict `>`.
  - `apply` with no `apply-plan.tsv` returns exit 1 with no code (iterplan.py:2372-2378). Exit 4 elsewhere.
- E-ITER-REVIEW-STALE: iterplan.py:2147-2164 (`brief`; the five state messages) and 2295-2308 (`ruling approve`, with the "every open Decision row" rule). Exit 4.
- E-ITER-NOT-APPROVER: iterplan.py:2245-2248. Exit 4.
- E-ITER-APPROVAL-REFUSED: brief.py:454-520 (not the exact line, `without` and `accept-findings` lists, extra words) and iterplan.py:2249-2293. The latter covers relay without a name, `--relayed-by` on chat, a bad `--at`, another run, and `acceptance_problems` (review.py:365-386). Exit 4.
- E-ITER-APPROVAL-STALE: apply.py:63-68 (plan hash), iterplan.py:2274-2280 (old plan code), 2309-2319 (brief missing or another code). Exit 4.
- E-ITER-NOT-APPROVED: apply.py:45-57. The guard case (gh.py:673-678) cannot be reached in a row: the approval row is always passed in (apply.py:1080) and the hash was already checked (apply.py:63).
- E-ITER-KIND-NOT-APPROVED: apply.py:88-94 (`BLOCKED_BY_KINDS`, applied regardless of `without`). `writeplan` builds no blocked-by row. The guard case at gh.py:679-682 is unreachable because dropped kinds are filtered first (apply.py:103-114, 1065, 1080).
- E-ITER-WRITE-FAILED:
  - `verdict` (apply.py:1037-1056) is failed on any journal state `failed` or `intent`, or any count-rule problem. It uses the last state of every action in the journal (journal.py:46-68).
  - Failed-row causes: gh wrapper refusal and read failure (apply.py:395-402), label missing (761-763), no board item (768-772), iteration or option missing (778-794), guard refusal (509-513), `requires` failed, drift or not run (384-393). The "unsettled `intent`" case holds.
  - Count rule: apply.py:972-1034.
  - It wins over DRIFT (apply.py:1042-1056). Exit 1.
- E-ITER-WRITE-DRIFT: apply.py:208-216 (`decide`), 702-719, 489-499, 840-851 (`_landed`), 1050-1055. Fires only when nothing failed and the count rule holds. Exit 1.
- "outcome partial" for WRITE-FAILED, WRITE-DRIFT and WATCH-NOT-READY: outcome is partial whenever there are escalation items and no stop (closeout.py:260-261, 155-219). I did not check every combination.
- E-ITER-WATCH-NOT-READY (apart from O1): iterplan.py:2431-2442. `judge` returns a skip word, or the blocker word for an open blocker or an unreadable blocker list (readycheck.py:146-194). Exit 1.

NOT VERIFIED

- Whether `refs/apply.md` really lists the "repeat run" and "watcher piece after approval" drift cases (the E-ITER-WRITE-DRIFT cell points at it). I was told not to open refs. The code does have both cases (apply.py:441-458, 477-488).
- `outcome partial` for a count-rule-only failure with no failed or drifted journal row. The wave-11 "not ended" item probably keeps it partial, but I did not trace `state.ENDS` for wave 11.
- Wave attributions of `E-ITER-LIVE-STALE` "9-11" depend on how verbs are registered. I took them from the `register(...)` calls (iterplan.py:1783, 1850, 1999, 2208, 2355, 2451).

NOT READ (no bearing on these 19 rows, or only skimmed)

I did not read cards.py, links.py, selection.py, workmap.py, mapcheck.py, writeplan.py (apart from the kind list), render.py, tables.py, keys.py, planrecord.py, themes.py outside lines 20-330, assignment.py outside its no-owner lines, intake.py, config.py (apart from `WRITE_KINDS`), branches.py, and most of state.py and closeout.py. I also did not read gh.py before line 560 or after 775, snapshot.py outside `pull`, or the cli/review/ledger.py lines that do not touch the cap.
