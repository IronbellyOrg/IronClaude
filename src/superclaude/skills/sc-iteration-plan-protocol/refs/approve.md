# Wave 10: Live check and approval

This version reads GitHub, plans the writes and, after a yes, writes them with `apply --approved` (wave 11). An approval is the person's go: without it nothing is written to any board.

Order, each verb with `--run <run dir>`:

1. `live`: one fresh read-only look at GitHub. It keeps the projection `live/plan-facts.tsv` (rewritten only when its bytes change) and the full read `live/<stamp>.json` and `.tsv`. A difference from what the plan stands on is `E-ITER-LIVE-DRIFT` (exit 1): the message lists each difference. Rebuild from the wave the drift touches. `live --require-fresh` reads nothing and refuses with `E-ITER-LIVE-STALE` (exit 4) when the map or the rulings changed after the last live read.
2. `plan-writes`: writes `apply-plan.tsv`, one row per piece the release would set, from the newest live read. A row is a write (the observed value is empty, or for the Status `Backlog`), a re-read (already at the planned value) or a left-alone row (set to another value; it is never planned over and the brief lists it). Result: rows, writes, re-reads, left-alone, approved rows, deferred stories.
3. The plan review: `refs/review.md`, target `plan`.
4. `brief --root <checkout>`: builds `approval-brief.md` whole from the run files. It refuses a stale live read or write plan (`E-ITER-LIVE-STALE`), an open blocking ledger row, or a plan review that has not passed (`E-ITER-REVIEW-STALE`, exit 4). A built brief is the approval wait: exit 5 with one `DECISION NEEDED:` line that carries the exact approval line.
5. `ruling approve --message "<the line>" --at <ISO time> --by <approver id> --channel chat|relay [--relayed-by <name>]`: records the line in `approvals.tsv` bound to the plan hash. It refuses a plan that a later live read or ruling made stale (`E-ITER-LIVE-STALE`, exit 4): run `live` and `plan-writes` again, then `brief`.

The brief opens with the plan code, the models used and the reviewer-model choice. Its first sentence says what a yes does: it lets `apply --approved` write the rows listed below to GitHub, in the order shown, with `approved` last for each story the watcher may start and only from the writer account. It lists what a yes would write by kind, the left-alone rows, each story's launch route (for a manual story: claim it by hand) and, for each watcher story, the watcher paragraph.

## The write plan

`plan-writes` reads the newest live read and the map and plans the pieces each story needs. It writes nothing to GitHub. A story's rows are in this order: board add, Iteration, removal of a ruled assignee, add of the owner, trigger label, Pipeline, Status, approved. A kind switched off in the config is not planned. A switched-off Pipeline or Status still keeps the approved row out when the issue holds another value for it, and a switched-off assignee add keeps it out when the issue is not assigned to its owner alone.

Each row is one of three things:

- a write: the current value is empty (for the Status, empty or Backlog), so the release may write it; the removal of a ruled assignee is always a write (its current value is the login, and its planned value says that login is gone);
- a re-read: the current value already is the planned one, so `apply` reads it again and writes nothing;
- a left-alone row: the current value is another one. It is never written over, the brief lists it, and for the assignee, the Pipeline and the Status it keeps the story's approved row out. A set Iteration is also left alone and does not keep it out.

Which pieces a story gets:

- A closed issue gets no row. A story with a `move` ruling is out of the plan: it gets only a board-add row (a re-read when it is already on the board) and the Iteration row the ruling names, on the `manual` route, and never an approved row. This is the one place a set Iteration is written over.
- The assignee rows: a login named by an `assignee-remove` ruling is removed first; the owner's login is added when nobody else remains. When another login stays beside the owner, the add row is left alone and keeps approved out.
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

`approved ap-<run id>-plan-<plan code>`, optionally followed by `without <kind>[,<kind>]`, `no-publish` and `accept-findings <target>:<ledger id>[,<target>:<ledger id>]`. It counts only from the approver's own chat message, their dashboard answer, or a coordinator's recorded relay that quotes it exactly (`--channel relay` with `--relayed-by`). Another person: `E-ITER-NOT-APPROVER`. A line for another run, a missing `approved`, or a relay without a name: `E-ITER-APPROVAL-REFUSED`. A line for an old plan code: `E-ITER-APPROVAL-STALE`; read the brief again.

## Ends when

`approvals.tsv` holds a row whose plan hash is the current one, or the changes the approver asked for are recorded as rulings and the waves they feed run again (gates G11 live check and G12 approval).
