# The rollover review (report text only)

Read at S2 when `derive` has run, and again at S4. The review is a pure function of the files `derive` read: no model judges an outcome. `derive` writes `rollover.json`; `preview` writes the run's own `rollover.md` and `changes.json`. Never Read the run's `rollover.md` or `rollover.json`: give the person the path of the run's `rollover.md`.

## Which stories are reviewed

The union of: every issue of every item in the previous iteration's mapping; every story of the previous handoff's `stories.json`; every story file in its `stories/` folder that `stories.json` omits (with a warning); every story of the new plan. Each gets one outcome, or `unclear` or `unknown`, and the rule that fired.

## Evidence

An approver ruling (`handled`, `decided`; this version records none), live GitHub (state, state reason, the repository it is returned under), the new plan and the old mapping.

## Outcome rules (the first that fits wins)

1. A `handled` ruling names it: `handled-elsewhere`, with its how.
2. A `decided` ruling and GitHub shows it closed with no usable reason: `done` or `cancelled` as decided.
3. The GitHub read failed, or a bare number has no repository: `unknown`.
4. GitHub returns it under another repository: `handled-elsewhere`, how `moved`.
5. Closed as a duplicate: `handled-elsewhere`, how `duplicate`.
6. Closed as completed: `done`. 7. Closed as not planned: `cancelled`.
8. Closed with no reason or another one: `unclear`, until a `decided` ruling.
9. Open, in both plans, same person: `rolled-over-unchanged`. 10. Open, in both plans, another person: `rolled-over-reassigned`.
11. Open, only in the new plan: `newly-planned`. 12. Open, only in the previous plan: `dropped`.

UNVERIFIED: whether GitHub reports a transfer (rule 4) or a duplicate close (rule 5) in the form these rules read; the tests of the GitHub helper use a fake runner.

A planned story that GitHub shows closed gets its outcome from GitHub, and part 1 of the preview notes that the plan is stale for it: the person refreshes the planning run before anything is pushed.

## Action for each old item

| Old item | Action | Report text |
|---|---|---|
| every story has an outcome, none `unclear` or `unknown` | `close` | one comment line per story that has an outcome line, then "Time logged on this task stays here.", then the line `Sync record: <iteration key> close <task id>` |
| any story `unclear` or `unknown`, or a `keep` ruling | `leave` | the review names the story and what would settle it |
| already closed live | `comment` | the same comment with the line `Sync record: <iteration key> comment <task id>`, and no status line |
| a parent (feature or legacy parent) | `close`, after its tasks, when the read snapshot shows at least one subtask under it (listed or read by id) and each is closed or being closed by this review; else `leave`, also when it shows none. | its comment gives the count and the new tasks that carry the work |
| a task a mapping lists as made twice and not yet closed | `close-duplicate` | a comment that names the task that tracks the work, then the closed status |

`reassign` is not offered in this version: a `reassign` ruling is not applied and the item is left.

## The order of the changes

`changes.json` lists the changes in the order a later version would work them: updates to items of this iteration, old tasks, tasks made twice, then parents. A comment that names a new task's link depends on that task's create row. Nothing in this version sends them: `changes.json` rows are a report.
