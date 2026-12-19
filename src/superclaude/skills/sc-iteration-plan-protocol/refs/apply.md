# Wave 11: Apply to the board

`apply` writes the approved rows of `apply-plan.tsv` to GitHub and reads each one back.

Order, each verb with `--run <run dir>`:

1. `live`, then `plan-writes`: the newest live read must be later than the approval and `apply-plan.tsv` current, else `E-ITER-LIVE-STALE`.
2. `apply` with no flag is the dry run (`apply-dry.md`).
3. `apply --approved <approval id>`: writes the approved rows in plan order and reads each back. A value someone set is never written over. `Approved` is the last row of a story, and only when every other row of the story ended well.

Each row of `apply-log.tsv` ends in one of these outcomes: `written` (read back as planned), `already-correct` (already the planned value, no call), `left-alone` (the plan marked it as set to another value), `skipped-closed` (the issue is closed), `restricted` (the writer lacks the permission) or `failed` (a write that did not read back, or a value that changed since planning and was left as it is). The last line of each row is its outcome. `apply-notes.md` lists what did not end well and what the person needs. Tell the person which rows did not end well.

A repeat of `apply --approved` needs no new `live`: it skips the rows already `written` or `already-correct` and tries the others again.
