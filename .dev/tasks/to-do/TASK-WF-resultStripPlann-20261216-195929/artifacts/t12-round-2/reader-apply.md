# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
Status: complete
## Findings
none
## Checked
Read all 12 lines of refs/apply.md and compared every claim with the code and data:
- scripts/iterplan.py lines 2358-2461 (`_apply`, `_apply_args`, `_ready_check`, and the registration of `apply` and `ready-check` at wave 11) and lines 1717-1850 (`live` and `plan-writes` exist at wave 10).
- scripts/lib/apply.py in full:
  - `check_approved` gives E-ITER-LIVE-STALE when the newest live read is not later than the approval, or when the plan is stale.
  - `filtered` takes out kinds dropped by `without` and kinds the config switched off.
  - `dry_run` writes apply-dry.md and writes nothing to GitHub or the journal.
  - `decide` and `_execute` give the states `left-alone`, `already-correct`, `drift`, `restricted`, `skipped-closed` and `failed`.
  - `verdict` gives exit 0 unless a row is failed, unsettled or drifted, or the count rule fails.
  - Rows are attempted in plan-file order.
- scripts/lib/writeplan.py: `piece` and `story_rows` write only over an empty value, and over `Backlog` for the Status. `move_rows` writes the Iteration over a set value for a `move` ruling. `assignee-remove` rulings produce removal rows. `approved` is the last row of a story (ORDER 8).
- scripts/lib/gh.py `approved_refusals` and `set_approved`: the account is read again and must be the writer, and every other row of the story must be verified, already-correct or a non-blocking left-alone.
- scripts/lib/readycheck.py: it reads only, judges stories whose `approved` row is `verified`, and writes ready-check.md with the sections "Would be skipped by the watcher" and "Start left to a person".
- scripts/lib/closeout.py: `outcome_of` gives `partial` when escalation items exist. `write_items` lists failed, drift, restricted and watcher-skipped rows, plus board counts for closed rows.
- scripts/lib/journal.py, scripts/lib/live.py (`stale_reason`, `_digest`) and scripts/lib/qa.py (`plan_stale`, `PLAN_STALE`). A repeat `apply --approved` changes none of the files these checks hash, so it needs no new `live`.
- data/tsv-schemas.json apply-journal state list, data/error-codes.json (E-ITER-LIVE-STALE, E-ITER-WRITE-FAILED, E-ITER-WRITE-DRIFT, E-ITER-WATCH-NOT-READY), data/vocabulary.json (`move` and `assignee-remove` rulings exist).

No sentence disagrees with the code or data. Every verb, flag, file, state name and error code in the file exists, and the exit and outcome statements match.

Side observation, not a finding for this file: data/error-codes.json (E-ITER-WRITE-DRIFT, `when` text) says `refs/apply.md` "also lists the drift cases of a repeat run and of a watcher piece". The current apply.md does not list them. The drift behavior is in apply.py (`_execute`, `_approve`, `approved_since_planning`).
## Counts
blocking=0 medium=0 note=0
