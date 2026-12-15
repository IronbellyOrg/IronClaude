# Wave 11: Apply to the board

Built. `apply` writes the approved rows of `apply-plan.tsv` to GitHub and reads each one back; `ready-check` then asks whether the watcher would start every story this run approved.

## Constraints

- Only `apply --approved <approval id>` writes to GitHub, only rows of `apply-plan.tsv`, and only the eight kinds this build runs: `board-add`, `iteration`, `assignee-remove`, `assignee-add`, `trigger-label`, `pipeline`, `status`, `approved`. A plan with a blocked-by kind is refused (`E-ITER-KIND-NOT-APPROVED`).
- Departure from REQ 7.8, first: `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current. Each row is read again just before its write, so an issue that closed or changed since is `skipped-closed` or `drift`. A repeat of `apply --approved` needs no new `live`.
- Departure from REQ 7.8, second: a row is never written over a value that is already set. The plan-time value is "not set". Two rulings are the only exceptions: a `move` ruling (its `iteration` row) and an `assignee-remove` ruling (one login).
- `approved` is written only by the guarded function, only from the writer's account, last for its story, and only when every earlier row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing.
- Text from GitHub reaches the apply log, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`. The machine columns of the journal (the observed and desired values) keep their real text and hold no tab or line break.

## Order

1. `live`, then `plan-writes`: the newest live read must be later than the approval, and `apply-plan.tsv` unchanged since that read (`E-ITER-LIVE-STALE`, exit 4).
2. `apply` with no flag is the dry run: it reads every row's value, writes `apply-dry.md` and writes nothing to GitHub or the journal.
3. `apply --approved <id>` checks, in order: the approval row exists (`E-ITER-NOT-APPROVED`) and holds the current plan hash (`E-ITER-APPROVAL-STALE`), the live read, no blocking review row, the account is the writer (`E-ITER-WRITER`), and the Project is the one intake recorded (`E-ITER-REPO-REFUSED`). A refusal writes nothing.
4. Rows the approval line dropped (`without <kind>`) or the config switched off are listed and not run. Each other row runs in plan order: read the value, journal `intent`, make one write, read it back, journal the result. A row whose required row did not end well is not run.
5. `ready-check` reads only: it lists each approved story the watcher would skip and the stories left to a person, in `ready-check.md`.
6. `status --final` ends wave 11 only after a clean `apply`, a clean `ready-check` newer than the journal and an unchanged plan.

## Journal states

`apply-journal.tsv` is append only and written by one module. Each row ends in one state: `verified` (read back as planned), `already-correct` (the re-read row found the planned value, no call), `left-alone` (set to another value; never written), `drift` (a third value, or a value that changed since planning), `restricted` (the writer lacks the permission; its dependent rows are `restricted` too), `skipped-closed` (the issue is closed; so are its later rows), `failed`. A last row of `intent` is an interrupted write: the next run reads the value and settles it, and never writes it twice.

## Counts and exit codes

- The read-back count rule runs per target iteration: the stories whose board Iteration equals their target must be the planned stories minus those with a `skipped-closed` row, a `restricted` or `left-alone` iteration row, or no iteration row. Each subtraction is listed in `apply-log.md`.
- Exit 0: every row ended well and the counts add up (closed and restricted rows are escalations, not failures). Exit 1: `E-ITER-WRITE-FAILED` (a failed or unsettled row, or the count rule) or `E-ITER-WRITE-DRIFT`. `ready-check` exits 1 with `E-ITER-WATCH-NOT-READY` for a story this run approved that the watcher would skip.
- `restricted-writes.md` lists each restricted row with the permission it needs, the refusal seen and who can make the write; `apply` writes it on every approved run.

## Not built

Wave 8 (handoffs), wave 12 (publication and messages), the refresh and the two blocked-by write kinds. An approval has no effect on them.
