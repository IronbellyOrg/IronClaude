sha256 of the file the reader was given: 37af83200a67c8246a69aea0ebfbd4a0ca041773a944ce09dbff8f8be1697c32 (SKILL.md); 863613fb1feab8ebd99d457e4e18c3fbb6a9db5f750fb1956f0b862d046f455e (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-B-read-5.md

# Read of 19 error-table rows (SKILL.md rows 20-38) against the code

SKILL.md lines 148-166 and the 19 matching entries in `error-codes.json` are word-for-word identical, including each code, wave and exit value. Wording that was read and found equal is listed further down.

Absolute paths below drop the prefix `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`. I call that prefix SKILL.

## Disagreements (A and O)

**1. O, Medium (consumer-unknown), COMPLETE-CLAIMING. The `E-ITER-WRITE-FAILED` and `E-ITER-WRITE-DRIFT` rows read as a full list but leave out how the exit code is decided.**
- Text, WRITE-FAILED (SKILL.md:164): "...a row it requires failed, ended in drift or never ran, an action is left unsettled (its last state is `intent`), or the guard refused `approved`...".
- Text, WRITE-DRIFT (SKILL.md:165): "...and nothing failed or is unsettled and the count rule holds...".
- Code: `verdict()` at SKILL/scripts/lib/apply.py:1037-1056 reads `journal.last_states(run)`. Those are the last states of every action id ever journaled for the run (journal.py:46-68). It is not limited to the rows this call ran.
- Code: it exits 1 with WRITE-FAILED if any such action's last state is `failed` or `intent`. Otherwise it exits 1 with WRITE-DRIFT if any is `drift`.
- Code: `approved_run` (apply.py:1059-1094) takes out the rows the approval dropped or the config switched off, but `verdict` still counts their old journal states.
- What is wrong: a `failed` or `drift` row left by an earlier call, or one whose kind this approval dropped, keeps the verb at exit 1. The WRITE-FAILED row names only `intent` for this "last state of an earlier action" case. The WRITE-DRIFT row says nothing about it.

**2. O, low (partly covered by other rows). The WRITE-FAILED row does not name a refused gh call inside a row.**
- Text: SKILL.md:164, the same list as above.
- Code: `Applier.execute` (apply.py:395-402) catches any `GhError` or `SnapshotError` and journals the row `failed`. That includes `E-ITER-REPO-REFUSED` raised when `g.write` validates a call (gh.py:561, 577, 610).
- Where it is covered: the REPO-REFUSED, WRITER and GH-READ rows say "journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`". The WRITE-FAILED row itself is silent.

## Notes (N)

- WORKER-STALLED says "`check qa` finds two worker ids". The test is at least two: `len(...) >= 2` (iterplan.py:2056).
- KIND-NOT-APPROVED says "(a blocked-by kind)". The check covers two kinds, `blocked-by` and `blocked-by-remove` (apply.py:35, 88).
- LIVE-DRIFT says "the previous live read". The baseline is the file `live/plan-facts.tsv` (iterplan.py:1758, live.py:397-399). It is rewritten on every `live` call, including a call that reports drift (live.write at live.py:358-394). A second `live` therefore compares against the first, and only the "opened since the snapshot" drift persists. The row's "(the snapshot on the first read)" is correct.
- WATCH-NOT-READY says "a story this run approved". The test is that the journal's last state of the `approved` row is `verified` (readycheck.py:350). That journal can hold rows from earlier `apply` calls on the same run folder.
- REVIEW-STALE: `brief` has a message for the review state `blocked` (iterplan.py:2157). That state cannot reach the REVIEW-STALE branch, because `refuse_while_blocking` raises REVIEW-CAP first (iterplan.py:2144, 2294; review.py:399-411). The row correctly omits it.
- LIVE-STALE: the parenthetical "(also in `prepare qa --target plan`, wave 9)" is true only for the `qa.plan_stale` conditions (iterplan.py:1903; qa.py:62-81). `prepare qa` does not call `live.stale_reason`.

## What held (compared and equal)

- **WORKER-STALLED** (workers.py, iterplan.py, brief.py):
  - A replacement worker that also failed, found by `worker --end-check`: `failed_jobs_stall` finds a `replaced` row for the failed stub (workers.py:589-596; iterplan.py:852-854).
  - `check qa` with a failing report and two or more worker ids on the round stub (iterplan.py:2054-2060).
  - A worker started on a stub already replaced once (workers.py:371-374).
  - `--end-check` with no start record for its wave, with no wave-number check (workers.py:478-481).
  - Guard preflight refused, at `prepare`, `prepare merge`, `pairs` and `prepare qa` (iterplan.py:938-940, 1126-1128, 1275-1277, 1912-1914) and in `start_wave` (workers.py:250-252).
  - `HOME` unset (workers.py:51-57), reached when a worker is started, at the end of `end_check` (workers.py:508, 530, 585), in `abandon_started` for `--take-over` (workers.py:604), and in `brief` via `models_text` (brief.py:108-125, not caught by `except OSError`).
  - Exit 4. The wave list matches the verbs.
  - There are no other raise sites.
- **CYCLE:** `ORDER_KINDS` is hard, partial, completion and planned-order. Conditional edges and after-state edges, which have `to=None`, are not followed (themes.py:34-39, 174-201, 300-304). It is wave 3 and exit 1 (iterplan.py:1190-1220).
- **THEME-TOO-LARGE:** the per-theme-block `len(rows) > THEME_SIZE_LIMIT`. The limit is `link_slice_size`, 24, from `data/thresholds.json` (themes.py:26, 224-227).
- **REVIEW-CAP:**
  - Cap and ESCALATE test: `len(rounds) >= cap_reviews`, default 3, or last decision ESCALATE (qa.py:120-139; ledger.py:63-64, 122).
  - Strict categories: `refuse_while_blocking` covers safety, data-loss, missing-requirement and unreadable rows that are not `resolved` (review.py:19-30, 390-411).
  - Callers: `brief`, `ruling approve` and `apply --approved` (iterplan.py:2144, 2294; apply.py:85).
  - Exit 5, as a wait.
- **NO-OWNER:** raised at iterplan.py:1554 when a story has no candidate (assignment.py:203-207). Wave 6, exit 1.
- **ROUTE-MISSING, HAND-EDIT, HAND-EDIT-UNVERIFIED:** "no code raises it in this version" is true. The three code names appear nowhere in `src/superclaude` outside `error-codes.json`.
- **LIVE-DRIFT:** differing values, a planned key missing from the earlier read unless an effective `move` ruling names it, and an in-scope issue opened since the snapshot (live.py:125-145, 236-263; iterplan.py:1757-1780). Exit 1.
- **LIVE-STALE:**
  - No live read, and a changed map or rulings file (live.py:416-428).
  - Missing, hand-edited or no-longer-matching `apply-plan.tsv`: no ok `plan-writes` receipt, a changed input hash, the newest live read missing from the receipt's inputs, or a changed output hash (qa.py:62-81).
  - `brief` rows differing from the file (iterplan.py:2167-2175).
  - At wave 11, a live read not later than the approval (apply.py:73-84).
  - `apply` with no `apply-plan.tsv` stops with exit 1 and no code (iterplan.py:2372-2378).
  - Exit 4, wave 9-11.
- **REVIEW-STALE:**
  - `brief` (iterplan.py:2147-2164) refuses for the states none, revise, stale and escalate without an open Decision row.
  - `ruling approve` (iterplan.py:2295-2308) also refuses when the open Decision rows are not all named.
  - The state machine is at review.py:294-320.
- **NOT-APPROVER:** `a.by != approver["id"]` (iterplan.py:2244-2248).
- **APPROVAL-REFUSED:** `--relayed-by` rules, `--at` format, other run, bad `without` and `accept-findings` lists, extra words (iterplan.py:2249-2273; brief.py:454-520). The `accept-findings` check is `acceptance_problems` (review.py:365-386).
- **APPROVAL-STALE:** a plan-hash mismatch (apply.py:63-68), an old plan code (iterplan.py:2274-2280) and a missing or wrong-code `approval-brief.md` (iterplan.py:2309-2319).
- **NOT-APPROVED:** the missing row is refused first (apply.py:45-57). A plan-hash mismatch then gives APPROVAL-STALE (apply.py:63-68). The guard's own NOT-APPROVED branches (gh.py:673-678) are therefore not reached inside a row.
- **KIND-NOT-APPROVED:**
  - `check_approved` refuses a `blocked-by` kind (apply.py:88-94), and `writeplan.py` builds no such row.
  - The guard's drop-`approved` branch is gh.py:679-682.
  - `filtered()` removes dropped kinds before any row runs (apply.py:103-114, 1065).
- **WRITE-FAILED and WRITE-DRIFT:**
  - The causes that are named, the precedence of FAILED over DRIFT, the exit 1 and the parenthetical about a drifted `iteration` row (apply.py:404-558, 800-895, 972-1056).
  - `requires()` at apply.py:384-393.
  - The four "does not exist" `failed` cases are at apply.py:732-736, 761-763, 768-794. The drift cases are at apply.py:208-216, 477-499, 702-719.
  - The count rule, with its exclusions for a `skipped-closed` row, a `restricted` or `left-alone` iteration row, or a dropped or switched-off kind (apply.py:1005-1016).
  - `refs/apply.md` lines 10 and 19 do list the repeat-run and watcher-piece drift cases.
- **WATCH-NOT-READY:** `judge()` skip words plus the `blocked` word for an open blocker or an unreadable blocker list (readycheck.py:146-194). Exit 1 (iterplan.py:2431-2442).
- **Exit codes:** the `error-codes.json` exit values for all 19 codes match the raise sites.

## Not verified

- The wave and exit values for ROUTE-MISSING, HAND-EDIT and HAND-EDIT-UNVERIFIED. No code raises them, so there is nothing to check against.
- I did not read these files in full: `config.py`, `intake.py`, `branches.py`, `rulings.py`, `snapshot.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `cards.py`, `links.py`, `render.py`, `tables.py`, `keys.py`, `planrecord.py`, `assignment.py`, and the rest of `state.py`, `gh.py`, `qa.py` and `closeout.py`.
- For those files I relied on greps for the 19 codes. I found no raise sites there beyond the ones cited.
- I also did not read `iterplan.py` lines 520-780, 1080-1186, 1226-1530 and 1590-1690.
- Which codes mark the run as stopped. That list sits in `state.py` around lines 690-720, and I did not trace it.
- I did not verify that `state.plan_hash` stays constant while an `apply` row runs. The NOT-APPROVED "cannot be raised inside a row" claim depends on it.
