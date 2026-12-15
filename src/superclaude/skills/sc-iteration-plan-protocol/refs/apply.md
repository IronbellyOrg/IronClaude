# Wave 11: Apply to the board

Built. `apply` writes the approved rows of `apply-plan.tsv` to GitHub and reads each one back; `ready-check` then asks whether the watcher would start every story this run approved.

## Constraints

- Only `apply --approved <approval id>` writes to GitHub, only rows of `apply-plan.tsv`, and only the eight kinds this build runs: `board-add`, `iteration`, `assignee-remove`, `assignee-add`, `trigger-label`, `pipeline`, `status`, `approved`. A plan with a blocked-by kind is refused (`E-ITER-KIND-NOT-APPROVED`).
- `apply` does not run `live` itself. The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current. Each row is read again just before its write, so an issue that closed or changed since is `skipped-closed` or `drift`. A repeat of `apply --approved` needs no new `live`.
- A row is never written over a value that is already set. A write row is written only when the issue still holds the value seen when the plan was made (empty; for the Status, empty or `Backlog`; for an `assignee-remove` row, the login to remove); any other value that is not the planned one is `drift`. Two rulings are the only exceptions to "not set": a `move` ruling (its `iteration` row) and an `assignee-remove` ruling (one login).
- `approved` is written only by the guarded function, only from the writer's account, last for its story, and only when every earlier row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing (a row that was not run, including one the approval dropped, stops it). The guard also refuses unless the writer's person is the approver; the approval is current and does not drop `approved`; at least one whole second has passed since the trigger label was added; the issue is not already approved and its approval can be read; the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker or open hard prerequisite and the blocker read worked; and the assignees are exactly the owner.
- Text from GitHub reaches the apply log, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`. The machine columns of the journal (the observed and desired values) keep their real text and hold no tab or line break.

## Order

1. `live`, then `plan-writes`: the newest live read must be later than the approval, and `apply-plan.tsv` unchanged since that read (`E-ITER-LIVE-STALE`, exit 4).
2. `apply` with no flag is the dry run: it reads every row's value, writes `apply-dry.md` and writes nothing to GitHub or the journal.
3. `apply --approved <id>` checks, in order: the approval row exists (`E-ITER-NOT-APPROVED`) and holds the current plan hash (`E-ITER-APPROVAL-STALE`), the live read, no unresolved blocking review row (`E-ITER-REVIEW-CAP`, exit 5), the account is the writer (`E-ITER-WRITER`), the plan holds no blocked-by kind (`E-ITER-KIND-NOT-APPROVED`), and the Project is the one intake recorded (`E-ITER-REPO-REFUSED`). A refusal writes nothing.
4. Rows the approval line dropped (`without <kind>`) or the config switched off are listed and not run. Each other row runs in plan order: read the value, journal `intent`, make one write, read it back, journal the result. A row whose required row ended `restricted` or `skipped-closed` gets that same state; a row whose required row ended `failed` or `drift`, or never ran (a kind dropped by `without`, for one), is not written and is journaled `failed`, so dropping a kind that other rows require fails those rows and `apply` exits 1 when a row ends `failed`. Two checks come before this one: a closed issue gives `skipped-closed`, and an issue approved since planning gives `drift` for a watcher piece and for the `approved` row.
5. `ready-check` reads only: it lists each approved story the watcher would skip and the stories left to a person, in `ready-check.md`.
6. Wave 11 counts as ended only after a clean `apply`, a clean `ready-check` whose file is newer than the journal and an unchanged plan. `status --final` does not require it: it closes the run and reports anything unfinished as an escalation with outcome `partial`.

## Journal states

`apply-journal.tsv` is append only and written by one module. Each row ends in one state: `verified` (read back as planned), `already-correct` (the re-read row found the planned value, no call), `left-alone` (set to another value; never written), `drift` (a third value, or a value that changed since planning), `restricted` (the writer lacks the permission; its dependent rows are `restricted` too), `skipped-closed` (the issue is closed; so are its later rows), `failed`. A last row of `intent` is an interrupted write: the next run reads the value: the planned value settles it as `verified`, a third value as `drift`, and the plan-time value leaves it open to be attempted again in its place, since the first call did not land.

## Counts and exit codes

- The read-back count rule runs per target iteration: the stories whose board Iteration equals their target must be the planned stories minus those with a `skipped-closed` row, a `restricted` or `left-alone` iteration row, or no iteration row, or an `iteration` kind that the approval dropped or the config switched off. Each subtraction is listed in `apply-log.md`.
- Exit 0: every row ended well and the counts add up (closed and restricted rows are escalations, not failures). Exit 1: `E-ITER-WRITE-FAILED` (a failed or unsettled row, or the count rule) or `E-ITER-WRITE-DRIFT`. `ready-check` exits 1 with `E-ITER-WATCH-NOT-READY` for a story this run approved that the watcher would skip.
- `restricted-writes.md` lists each restricted row with the permission it needs, the refusal seen and who can make the write; `apply` writes it on every approved run.

## Not built

Wave 8 (handoffs), wave 12 (publication and messages), the refresh and the two blocked-by write kinds. An approval has no effect on them.
