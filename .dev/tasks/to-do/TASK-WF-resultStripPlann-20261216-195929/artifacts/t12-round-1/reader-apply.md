# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
Status: complete
## Findings
none
## Checked
I read all 12 lines of refs/apply.md and compared each sentence with the code and data below.

- Paragraph 1, "Only `apply --approved` writes to GitHub, only rows of apply-plan.tsv, never over a set value": scripts/lib/apply.py (decide, Applier._execute, _write, _build) and scripts/lib/writeplan.py (piece, story_rows, move_rows). The only writes are `Applier._build`/`_write` and `ghmod.set_approved`, and every one reads a plan row. `apply links` writes plan files only. The three exceptions are in writeplan: the `move` ruling's Iteration row, the `assignee-remove` removal rows, and Status `writable=("", "Backlog")`.
- "`Approved` written only by the guarded function, only from the writer's account, last for its story": scripts/lib/gh.py set_approved and approved_refusals (the login must equal the writer login and the writer must be the approver; gh.py:558 refuses any other Approved write). writeplan ORDER gives approved=8, the highest, so it sorts last per story.
- Step 1: apply.py check_approved (live.stale_reason, qa.plan_stale, and `read_at > approval time`, all raising E-ITER-LIVE-STALE, exit 4); qa.plan_stale requires the newest live read to be among the files plan-writes read, so the order live then plan-writes is right. error-codes.json E-ITER-LIVE-STALE agrees.
- Step 2: apply.dry_run writes only apply-dry.md and reads GitHub with read calls. iterplan.py `_apply` returns exit 0, and the journal is not touched.
- Step 3: check_approved order is approval row, plan hash, live, review.refuse_while_blocking, intake.read_writer, blocked-by kinds. Then approved_run calls project_of (the Project) and runs the rows in plan order. Applier.note writes `intent` before a write, and the write is read back and then journaled. `filtered` drops `without` kinds and config-off kinds ("not run", listed in apply-log.md).
- Step 4: scripts/lib/readycheck.py check reads only, through ReadOnly, and writes ready-check.md with the "Would be skipped by the watcher" and "Start left to a person" sections. It judges only stories whose approved row's last journal state is `verified`.
- State list: data/tsv-schemas.json apply-journal.tsv state enum (intent, verified, already-correct, skipped-closed, restricted, drift, failed, left-alone) and scripts/lib/journal.py. The meanings match apply.py decide, `_execute`, and `_write`/`_build` (restricted comes from the plan flag or a GitHub 403/404; skipped-closed from is_closed).
- Exit codes: apply.verdict returns exit 0 when nothing is failed, intent or drift and the count rule holds; closed, restricted and left-alone rows do not fail it. Exit 1 gives E-ITER-WRITE-FAILED or E-ITER-WRITE-DRIFT. iterplan.py `_ready_check` gives E-ITER-WATCH-NOT-READY with exit 1. error-codes.json says "outcome partial" for all three, and closeout.outcome_of/write_items agree (failed, intent, drift, restricted and watcher-skipped rows are escalations, so the outcome is partial).
- Repeat run: check_approved needs live.stale_reason, qa.plan_stale and read_at > approval time. apply writes none of the inputs those checks hash (map, rulings, live files, apply-plan.tsv), so a repeat needs no new `live`.
- Flags: `--run` is on every verb (iterplan.py:248) and `--approved ID` is in `_apply_args`. All verbs named (live, plan-writes, apply, ready-check) are registered at wave 10 or 11.

I found no other sentence in the file that disagrees. Code files read: scripts/iterplan.py (verbs, the apply and ready-check sections, the live and plan-writes sections, ruling approve), and under scripts/lib: apply.py, readycheck.py, journal.py, writeplan.py, gh.py (approved_refusals, set_approved), live.py (stale_reason, reads_in_order, _digest), qa.py (plan_stale), closeout.py (write_items, outcome_of), and state.py (plan_inputs). Data files read: data/error-codes.json (the codes named above) and data/tsv-schemas.json (apply-journal.tsv).

Side observation, not a finding in this file: data/error-codes.json (E-ITER-WRITE-DRIFT) says "`refs/apply.md` also lists the drift cases of a repeat run and of a watcher piece after this run approved its story", but refs/apply.md has no such list. That sentence is in the data file, not in my assigned file.
## Counts
blocking=0 medium=0 note=0
