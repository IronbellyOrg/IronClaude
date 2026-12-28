# S5: apply

Read when the person gives an approval line. `apply` is the only verb that writes to ClickUp.

## The approval line

The preview ends with the exact lines the approver may send, each `approved <plan code> <word>...`. A word is `create` (make the new items), `settle` (do every comment and close of the old items the preview lists) or the id of one hand-made action (`h-01`). The line must match one of those forms exactly, with the plan code of the current preview; the session never builds a line for the approver and never approves in the person's place.

Run: `apply --run <run folder> --approved "<the approver's line, word for word>" --by <approver person id>`.

- A line that is not exact, or `--by` that is not the team file's approver: `E-CLK-APPROVAL-REFUSED`. A code from an older preview: `E-CLK-APPROVAL-STALE`. Nothing is written in either case.
- `--dry-run` goes through the same checks, then lists every write it would make (screen and `dry-run.txt`; the reads that check the result are not listed) and sends none.

## What it does

1. Creates each new feature item, then its task items with the feature as parent, one assignee and the iteration's due date. Before each create it writes `creating` to `record.jsonl`, after it `created`; then it reads the task back and lists anything that differs from the plan.
2. A create whose answer is lost is recorded `unknown` and the run stops. On the next run it looks in the list for a task of that name and parent with the planned text (bullet markers, backslash escapes, spacing and blank lines are ignored): found, it is adopted; not found, it stops with `E-CLK-UNCERTAIN` and sends nothing, and a same-name task with other text has to be renamed or removed first. Only `--resend <item key>` (the key as printed in the record, a JSON list) sends that item again.
3. Settles the old items the line approves, tasks before their parents: it posts the comment (unless a comment with the same `Sync record:` line is already there), then sets the closed status for a `close`, then reads both back.
4. Prints the result block (`complete`, or `partial` with the findings) and writes `result.md`. A `partial` apply prints `ITERCLICK apply stop` and exits 1.

A rerun with the same line finishes what is left and creates nothing twice. A second `apply` while one runs on the same run folder stops with `E-CLK-BUSY` (a lock the system drops when the process ends, so a crash leaves nothing to clear); the record protects a rerun, the lock protects two calls at once.
