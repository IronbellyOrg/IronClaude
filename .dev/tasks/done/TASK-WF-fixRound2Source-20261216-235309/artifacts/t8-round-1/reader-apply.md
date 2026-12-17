# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
Status: complete
## Findings
none
## Checked
Read refs/apply.md in full (13 lines, 8 checkable sentences/items) and compared each against the code and data below.

- Line 3 (apply writes approved rows and reads each back; ready-check judges stories whose `approved` row last ended `verified`; after a repeat apply the row reads `already-correct` and the story is left to a person): scripts/lib/apply.py `Applier._write` (write then `reader.current(fresh=True)` read-back), `Applier._approve` (prior `verified` and value equals option gives `already-correct`), scripts/lib/readycheck.py `check` (only `final == "verified"` is judged, any other state goes to `left`), data/error-codes.json E-ITER-WATCH-NOT-READY (same statement).
- Line 5 (`--run <run dir>` on each verb): scripts/iterplan.py `build_parser` (global `--run`); verbs `live`, `plan-writes`, `apply`, `ready-check` are in the verb list (iterplan.py:97-102) and registered (waves 10, 10, 11, 11).
- Line 7 (E-ITER-LIVE-STALE when newest live read is not later than the approval or `apply-plan.tsv` is not current): apply.py `check_approved` (`live.stale_reason`, `qa.plan_stale`, and the `read_at > approval time` test, all E-ITER-LIVE-STALE, exit 4); qa.py `plan_stale`; live.py `stale_reason`; error-codes.json E-ITER-LIVE-STALE (wave 9-11).
- Line 8 (`apply` with no flag is the dry run): iterplan.py `_apply` / `_apply_args` (`--approved` default empty gives `applymod.dry_run`, writes `apply-dry.md`).
- Line 9 (writes in plan order, reads each back; an unresolved strict review row raises the review cap wait): apply.py `approved_run` (loop over `keep` in apply-plan.tsv order), `check_approved` calls `review.refuse_while_blocking`, which raises E-ITER-REVIEW-CAP with exit 5 and a DECISION NEEDED line (review.py:399-411; error-codes.json E-ITER-REVIEW-CAP lists `apply --approved`). refs/review.md exists and speaks of a strict row at the cap.
- Line 10 (`ready-check` reads only; lists stories the watcher would skip and stories left to a person): iterplan.py `_ready_check` and readycheck.py `check` (reads through `ReadOnly`; writes only local `ready-check.md` with the two sections "Would be skipped by the watcher" and "Start left to a person").
- Line 12 (seven end states and their meanings; "needs no new live" on a repeat): data/tsv-schemas.json `apply-journal.tsv` closed state list (`intent` plus the seven named); apply.py `decide` (`left-alone` when `blocks approved` is set, `already-correct`, `write`, `drift`), `_execute` (`skipped-closed` for a closed issue, `restricted` from the plan or a 403/404, `failed`), writeplan.py header (left-alone row meaning). A repeat run: apply does not change the map, rulings, `apply-plan.tsv`, or live reads, so `stale_reason`, `plan_stale`, the plan hash and the read-versus-approval time test all give the same answer as on the first run; no new `live` is needed.

Other code read: scripts/lib/journal.py, scripts/lib/state.py (`plan_inputs`, `plan_hash`), data/error-codes.json (E-ITER-LIVE-STALE, E-ITER-REVIEW-CAP, E-ITER-WRITE-FAILED, E-ITER-WRITE-DRIFT, E-ITER-NOT-APPROVED, E-ITER-WATCH-NOT-READY). No sentence names a file, ref, verb, flag, code or exit that does not exist, and none states a rule the code contradicts.

## Counts
blocking=0 medium=0 note=0
