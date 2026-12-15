# Wave 10: Live check and approval

This version reads GitHub, plans the writes and, after a yes, writes them with `apply --approved` (wave 11). An approval is the person's go: without it nothing is written to any board.

Order, each verb with `--run <run dir>`:

1. `live`: one fresh read-only look at GitHub. It refuses (exit 1) until the plan is built: it needs the snapshot (`keys.tsv`) and the manifest, selection, assignment and themes files. It keeps the projection `live/plan-facts.tsv` (rewritten only when its bytes change) and the full read `live/<stamp>.json` and `.tsv`. A difference is `E-ITER-LIVE-DRIFT` (exit 1): the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`. The first `live` compares with the wave 1 snapshot and each later one with the projection the previous `live` kept, and each `live` keeps the rows it read as the new projection, so a changed value is reported once. An issue opened since the snapshot also counts as a difference and is listed on every `live` until the snapshot is rebuilt. Rebuild from the wave the drift touches. `live --require-fresh` reads nothing and refuses with `E-ITER-LIVE-STALE` (exit 4) when no live read exists, or when the map or the rulings changed after the last one.
2. `plan-writes`: writes `apply-plan.tsv`, one row per piece the release would set, from the newest live read. It refuses with exit 1 when there is no map or when the newest live read lacks a planned story, and with `E-ITER-LIVE-STALE` (exit 4) when there is no live read or the map or rulings changed after the last one. It rewrites `apply-plan.tsv` only when its bytes change; because that file is in the plan hash, a changed rewrite after an approval makes the approval stale. A row is a write (the observed value is one the release may write over, see below), a re-read (already at the planned value) or a left-alone row (set to another value; it is never planned over and the brief lists it). Result: rows, writes, re-reads, left-alone, approved rows, deferred stories, and the number of start-left lines (one for each reason a story is left to a person).
3. The plan review: `refs/review.md`, target `plan`.
4. `brief --root <checkout>`: builds `approval-brief.md` whole from the run files. It refuses with exit 1 when there is no map. It refuses a stale live read or a stale write plan first (`E-ITER-LIVE-STALE`, exit 4: no successful `plan-writes` receipt, an input changed since it, a newer live read than the one it used, or an `apply-plan.tsv` edited by hand). An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP` (exit 5, a wait that can never be accepted at the cap); a row counts as unresolved in any status but `resolved`. The plan review must be PASS, accepted at the cap, or at its cap with at least one open Decision row; otherwise it is `E-ITER-REVIEW-STALE` (exit 4). After those checks it refuses an `apply-plan.tsv` that differs from what a fresh plan gives (`E-ITER-LIVE-STALE`, exit 4). When its own check finds a missing part, `brief` exits 1 and writes no brief. A built brief is the approval wait: exit 5 with one `DECISION NEEDED:` line that carries the exact approval line.
5. `ruling approve --message "<the line>" --at <ISO time> --by <approver id> --channel chat|relay [--relayed-by <name>]`: records the line in `approvals.tsv` bound to the plan hash. A later live read or a changed map or ruling after the last live read gives `E-ITER-LIVE-STALE` (exit 4): run `live` and `plan-writes` again, then `brief` (a changed map also changes the plan code, so a line written for the old code gets `E-ITER-APPROVAL-STALE` first). A later ruling other than a `config-change` ruling also changes the plan code, so the old line gets `E-ITER-APPROVAL-STALE`, which is checked first.

The brief opens with the plan code, the models used and the reviewer-model choice. The first sentence of its "What yes writes" section says what a yes does: it lets `apply --approved` write the rows listed below to GitHub, in the order shown, with `approved` last for each story the watcher may start and only from the writer account. It lists what a yes would write by kind, the left-alone rows, each story's launch route (for a manual story: claim it by hand) and, when at least one story is on the watcher route, one watcher paragraph for the plan with a Pipeline line for each watcher story. It also holds the restricted rows, the decisions, the open findings at the cap, the features and tasks, and the answer line.

## The write plan

`plan-writes` reads the newest live read and the map and plans the pieces each story needs. It writes nothing to GitHub. A story's rows are in this order: board add, Iteration, removal of a ruled assignee, add of the owner, trigger label, Pipeline, Status, approved. A kind switched off in the config is not planned (when `iteration` is switched off, a story with a `move` ruling gets no row at all). A switched-off Pipeline or Status still keeps the approved row out when the issue holds another value for it, and a switched-off assignee add keeps it out when the issue is not assigned to its owner alone.

Each row is one of three things:

- a write: the current value is one the release may write over (empty; for the Status, empty or Backlog); the removal of a ruled assignee is always a write (its current value is the login, and its planned value says that login is gone);
- a re-read: the current value already is the planned one, so `apply` reads it again and writes nothing;
- a left-alone row: the current value is another one. It is never written over, the brief lists it, and for the assignee, the Pipeline and the Status it keeps the story's approved row out. A set Iteration is also left alone and does not keep it out.

Which pieces a story gets:

- A closed issue gets no row. A story whose latest include, exclude or move ruling is a `move` to an iteration title (not to a person) is out of the plan: it gets only a board-add row (a re-read when it is already on the board) and the Iteration row the ruling names, on the `manual` route, and never an approved row. This is the one place a set Iteration is written over.
- The assignee rows: a login named by an `assignee-remove` ruling is removed first; the owner's login is added when nobody else remains. When another login stays beside the owner or instead of the owner, the add row is left alone and keeps approved out; when the owner alone remains, the add row is a re-read.
- The route is `watcher` or `manual`. It is `manual` when the repository is not watched or not ready for the watcher, when the release settings are absent, or when a launch ruling says so; otherwise it is the owner's own setting or the launch ruling. Each owner can have a limited number of open trigger-labelled issues (the limit is `trigger_label_warn_per_login` of `data/thresholds.json`), so the stories that still need the label and fall past the limit, in plan order, become `manual` for the run.
- Only a `watcher` story gets the trigger label, the Pipeline, the Status and approved rows. An issue that is already approved, or whose approval cannot be read, gets none of the four and is listed as left to a person.
- The Pipeline level is the one a `pipeline` ruling names; without a ruling the first matching reason below decides. `Full Submit` comes only from a ruling, and `None` is never planned.
- The Status is the word the config names (a `release-status` ruling overrides it), written as the Status option in the table below.

| Pipeline reason | Level |
|---|---|
| a `pipeline` ruling | the level the ruling names |
| the card has a gate or an architecture change (needs plan approval) | `Worktree` |
| the card has no kind or size, or the Complexity cannot be read (facts unreadable) | `Worktree` |
| the card's kind is bug-fix (bug) | `Full` |
| the Complexity is Complex or the size is L or XL (complex or large feature) | `Worktree` |
| none of the above (feature) | `Full` |

| Status word | Status option |
|---|---|
| backlog | `Backlog` |
| research | `Research` |
| spec | `Spec` |
| plan | `Plan` |
| debug | `Debug` |
| ready | `Ready` |

The approved row is planned only when nothing keeps it out. These conditions keep it out, and each is listed as "start left to a person" with its cause: a left-alone assignee, Pipeline or Status row; a planned Status of backlog; an open blocker, or a blocker check that could not run; an open hard prerequisite; an owner who is the writer account (it cannot approve its own story); a repository whose approver rule is not yes; and an assignee write that is switched off while the issue is not assigned to its owner alone. A story that has none of these gets the approved row last, after every other row of the story.

## The approval line

`approved ap-<run id>-plan-<plan code>`, optionally followed by, in this order, `without <kind>[,<kind>]` (each a write kind), then `no-publish`, then `accept-findings <links|plan>:L<n>[,...]`; any other word or order is `E-ITER-APPROVAL-REFUSED`. It counts only from the approver's own chat message, their dashboard answer, or a coordinator's recorded relay that quotes it exactly (`--channel relay` with `--relayed-by`; a relayed line may be quoted). Another person: `E-ITER-NOT-APPROVER`. A line for another run, a missing `approved`, a relay without a name, `--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time, or an `accept-findings` token that is not an open Decision row of a review at its cap: `E-ITER-APPROVAL-REFUSED`. A line for an old plan code, or an `approval-brief.md` that is missing or was built for another plan code: `E-ITER-APPROVAL-STALE`; read the brief again. A plan review that has not passed is `E-ITER-REVIEW-STALE` (exit 4) unless the line names every open Decision row in `accept-findings`; an unresolved blocking row is `E-ITER-REVIEW-CAP` (exit 5).

## Ends when

`approvals.tsv` holds a row whose plan hash is the current one, or the changes the approver asked for are recorded as rulings and the waves they feed run again (gates G11 live check and G12 approval).
