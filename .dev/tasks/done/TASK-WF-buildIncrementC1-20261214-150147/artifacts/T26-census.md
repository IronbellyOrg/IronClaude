# T26 census (attempt 5)

Paths are under `src/superclaude/skills/sc-iteration-clickup-protocol/`. `I` is `scripts/iterclick.py`, `S` is `scripts/lib/state.py`, `R` is `scripts/lib/rollover.py`. Every grep was run on this tree; a docstring, comment or reason string was used as a lead only, never as proof.

## Path every verb takes to the printed block

`run_verb` (I:1050) calls `_execute` (I:837). `_execute` calls `_prepare` (I:807), then `VERBS[verb]` (I:841); any exception goes to `_as_stop` (I:785) and comes back as `("wait"|"stop", stop, {})` (I:855). `run_verb` then calls `_conclude` (I:966). `_conclude` builds the block with `_values` (I:890) and `state.result_block` (S:913) whenever `status != "ok"` (I:1003-1005), and prints it (I:1064-1065). A failure of that ending goes to `_unexpected` (I:1016), which prints a block whose `next` is null (I:1026, S:907-908).

## Sentence 1: return-contract.md, "After each verb", second bullet

New text: "On a stop or wait, relay the block's `stop`, `escalations` and `next` to the person unchanged. Never Read a file that `next` names."

Grep: `grep -n '"next"\|\["next"\]\|next=' scripts/iterclick.py scripts/lib/state.py`. Every line that sets, overrides or prints the value of `next` in the block:

- I:670 `BLOCK_KEYS` lists `next`, so a handler may set it in `ctx.values`; I:928 copies it over the default.
- I:910 default `None`; I:914 for any `status != "ok"` sets it to `_next(ctx, code)` (I:884: the resume command for a code in `RESUMABLE` (I:652-659) when there is a run id, else the start command).
- I:927 for `E-CLK-ITERATION-KEY` replaces it with the start command plus the ruling line.
- I:832 (`refuse_if_blocked`) and I:2583 (`_block_run`) set it to the start command.
- I:3199 (`status`) sets the resume command; I:3678 (`finish`) sets `follow` (I:3670-3672): the resume command, plus `" (read <preview.md> first)"` when `preview.md` exists, for an outcome other than `complete`.
- I:3029 is the `next` field of the `resume` line, not of the block.
- S:907-909 prints the value; `stop` is S:906 and `escalations` S:905.

Every one of these values is printed in the block, so "relay ... unchanged" holds for each and needs no exception. Only I:3672 names a file (`preview.md`); that is why the bullet bans reading a file `next` names. The sentence says nothing about running or sending `next`. The earlier clause "send `next` as printed, except for the iteration-key stop" is removed.

## Sentence 2: read.md, the `E-CLK-RATE-LIMITED` and `E-CLK-READ` bullets

New text for both: "Relay the block's `next` to the person." (was "Continue with the block's `next`.")

Grep: `grep -n 'RATE-LIMITED\|E-CLK-READ' scripts/iterclick.py`. Both codes are in `RESUMABLE` (I:654-655), so I:914 gives them the resume command, and the block prints it (S:907-909). Same lines as sentence 1; a stop of `read` goes through `_execute` (I:855) and `_conclude` (I:1003). Nothing else sets `next` for them.

## Sentence 3: texts.md, "Both relay the block's `next` to the person."

Grep: `grep -n 'E-CLK-TEXT-CHECK\|WORKER-STALLED' scripts/iterclick.py`. `E-CLK-TEXT-CHECK` and `E-CLK-WORKER-STALLED` are in `RESUMABLE` (I:656-657), so I:914 sets the resume command; I:2583 (`_block_run`) overrides it with the start command when the run is blocked, and `refuse_if_blocked` (I:832) does the same for a later verb. Both values are printed by the block (S:907-909). The sentence relays whichever value is printed.

## Sentence 4: derive.md, "the session relays the block's `next`" (`E-CLK-AMBIGUOUS` wait)

Grep: `grep -n '_wait_for_ruling\|_AMBIGUOUS' scripts/iterclick.py`. The wait is raised only at I:2170 (called at I:2221, guarded by `ctx.form != "plan-run"`, I:2220). `_wait_for_ruling` sets `ctx.values["escalations"]` (I:2165) and raises `_Stop` (I:2170); the code is a wait (`error-codes.json`, `"kind": "wait"`) and is in `RESUMABLE` (I:658), so I:914 sets `next` to the resume command and the block prints `stop`, `escalations` and `next` (S:905-909). Nothing in `derive` sets `next` itself. The sentence says only that the session relays it; it no longer says the session sends it.

## Sentence 5: handmade.md, the `link` reason (item 2)

New text: "`link`: its description links a story of either plan (the issue address not followed by a digit). Its name is not read. Custom field values are not in the rows of the read snapshot, so they are not read in this version."

Grep: `grep -n 'custom_field' -r scripts/`. Every hit, and what it does:

- I:113 is a table of the probe's scrub (`_KIND_BY_PARENT`), unrelated to any run row.
- I:390 reads the parent's `custom_fields` in `run_reads` (I:339), the probe verb, not in a run verb.
- I:2698 is a comment on the create body of `preview`.
- `scripts/lib/preview.py:158` writes `custom_fields` into the create body that `preview` prints; it reads nothing.
- R:661-663 (`_linked`) reads `task.get("custom_fields")` and R:717 documents it. This is the library rule, and it can read more than the built verb passes in.

Which tasks reach `_linked`: the one caller of `rollover.handmade` is I:2145 (`grep -n 'rollover.handmade\|\.handmade(' scripts/`), called by `_handmade` (I:2133) from `derive` (I:2225). Its listing argument is `_listing(rows)` (I:2146), which calls `_live_task(row)` for each snapshot row (I:1764-1766). `_live_task` (I:1747-1761) builds a task with `id`, `name`, `parent`, `url`, `list`, `status`, `date_closed`, `assignees`, `creator`, `recovery_line` and a `markdown_description` that is only the issue links of the row (I:1758-1760); it has no `custom_fields` key. Each row is made by `_task_row` (`grep -n '_task_row(' scripts/iterclick.py`: callers I:1581, I:1599 and I:3345; I:3345 is the `finish` scan, not `derive`'s snapshot). `_task_row` (I:1531-1568) keeps `issue_links` taken from the description text only (I:1537-1541, I:1565) and has no custom field key. So `task.get("custom_fields")` is `None` at R:661 for every task of `derive`, and a custom field value is never read in this version. The ref says "not in the rows of the read snapshot", which is I:1551-1568. The ref does not cite R:661 for what the verb reads. "Its name is not read" and "the issue address not followed by a digit" are unchanged from attempt 4 (R:669 for the digit rule; `_linked` never reads `name`).

## Sentence 6: import.md, "An earlier iteration"

Cut: the clause "its key can meet the wait `E-CLK-ITERATION-KEY` (`refs/intake.md`)" and, after the lead's note, the whole sentence "The iteration joins the team's index." The paragraph now ends after "A person no one matches stays null in the event."

Grep: `grep -n 'iteration_key(' scripts/iterclick.py scripts/lib/state.py`: callers I:1167 (the `import` call, no ruling argument) and I:1431 (`intake`, the run's own iteration with the ruling from `_ruling`, I:1429). The ref no longer says how that wait is answered, so nothing here can send the person into a loop.

Why the second sentence is cut and not softened: `iteration_key` (S:579) raises `E-CLK-ITERATION-KEY` at S:642-652 for a new id whose key or dates belong to another id, and the `import` call at I:1167 passes no ruling, so the iteration does not join the index on that path. The sentence held only for the writers at S:600-601 and S:653-654, so it was not proved for every writer and is removed.

## Not changed

Every other line of the eleven files is the attempt-4 text (attempt-4.diff added lines, without the leading plus), so none of it is a changed or added sentence for this census. The `resume` line (return-contract.md, "resume and status") is kept as it was, as the brief says.

## Attempt 5 repair of F6.1 (intake.md and approve.md)

Grep: `grep -nE 'iteration_key\(|import_receipts\(|_ruling\(args' scripts/iterclick.py scripts/lib/state.py` gives I:1167 (`import_receipts` calls `state.iteration_key` with three arguments, no ruling), I:1429-1431 (`intake` builds the ruling and passes it, for the run's own iteration only), I:1493 (step 10 calls `import_receipts`, after `new_run` at step 6), S:600-601 (a known iteration id returns its key before any raise), S:641-651 (the raise of `E-CLK-ITERATION-KEY` for an unknown id whose key or dates belong to another id).

- intake.md:14, "at step 5 of the order below": the ruling reaches `iteration_key` only at I:1431, which is step 5 (I:1429-1431 sit before the step 6 `new_run`). At I:1167 no ruling is passed, so a step 10 wait is not answered by the same start command.
- intake.md:21, "A wait with this code raised at step 10 is not settled by this ruling: step 10 gives no ruling to the key lookup": I:1493 reaches I:1167, which passes none; the retry's own-iteration lookup returns at S:600-601 and the receipt entry's lookup raises again at S:641-651.
- intake.md:35, "at this step no run folder is made": the step 5 raise (S:641-651 reached from I:1431) happens before `new_run` at step 6, so no folder exists yet; later steps (6 to 12) do make one, which is why the words are limited to this step.
- approve.md:8, "given for the step 5 wait of `intake`": the same I:1431 fact; a step 10 wait is not answered by running `intake` again with a ruling (I:1167 passes none).
