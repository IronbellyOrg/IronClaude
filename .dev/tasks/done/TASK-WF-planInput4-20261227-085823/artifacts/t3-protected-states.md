# Task 3: where each protected state of P6 comes from

Line numbers are those of the changed files. `report.py`, `classify.py` and `probes.py` are in `src/superclaude/cli/sweep/`.

Row kinds the sweep publishes: `worker` (built from an Orca assignment) and `unknown` (built from a session log). The sweep cannot tell a coordinator from data it already has, so there is no `coordinator` value.

An `unknown` row may still be a worker's log that could not be tied to its attempt, so its `detail.request_loop.replaced` is false only when the attempt list is whole, no join was declined for the log and no attempt with a skipped detail read sits at its terminal (`classify.py:1440`); null otherwise.

| State | `worker` rows | `unknown` rows |
|---|---|---|
| Waits on a person | `rows[].waiting_kind` (`report.py:1354`), from `classify.py:395` and `classify.py:420` | same field, from `classify.py:420` |
| Permission prompt | `waiting_kind` from the Orca wait signal (`classify.py:395`) | no source; excluded by P5: a permission dialog shows no busy status line (`tests/asks/fixtures/decide_screen/permission-prompt.json`) |
| Open ask | no mark is set when the row holds one (`classify.py:731`); unknown ask coverage is in `ask_coverage.unknown_rows` (`report.py:1216`), excluded by Task 4 | same |
| Settled attempt | `detail.dimensions.lifecycle` (`report.py:1054`, `classify.py:1176`); a candidate must read `running` | no lifecycle; `replaced` false only means no listed attempt is seen behind the log (`classify.py:1313`, `classify.py:1440`), with the gaps named below the table |
| Replaced attempt | `detail.request_loop.replaced` (`classify.py:1329`), from the Task id of the worker list row, the retry link and the start times (`probes.py:757`); null when the list is not whole, or an attempt of the same Task has no detail read | the same field, under the rule above |
| Declared wait or sleep | no field; a tool call writes an `assistant` record, which ends the request run (`_RequestRunTracker.feed` in `probes.py`), so P4 excludes it | same |

Can a replaced attempt still read `running`? Yes: lifecycle comes only from the attempt's own outcome (`classify.py:1176`), so a lost attempt with no outcome report reads `running` after a later one started. That is why the field `replaced` was added.

A skipped detail read of an unrelated finished attempt does not blank the field: the sweep skips such reads on almost every scan on this machine.

Not seen by that field, so it can read false although the session is superseded:

- A worker session resumed in another terminal pane. It is no longer linked to its old attempt. Nothing in this task or in the planned proof excludes it: the session can be busy and can show the loop. This is an open limit.
- A retry made as a new Task with no link to the old one (the contract's normal retry). The contract allows the new Task only after the old attempt reported or was lost; a lost or ended session shows no busy status line, so P5 stops the sender on the old session.
- An attempt the sweep dropped before classifying because its worktree is gone or outside the project.

## Candidates by kind

- `worker`: can be a candidate only with `lifecycle` `running` and `replaced` false.
- `unknown`: can be a candidate only with `replaced` false and exactly one recorded terminal.
- Pull request and inbox rows carry no `request_loop` and are never candidates.

`terminals` is published empty when the terminal records were only partly read.
