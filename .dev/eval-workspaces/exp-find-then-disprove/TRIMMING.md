# The trimming rule

This is the rule for cutting the text of a past task down to what a reader of its change can check (SPEC.md FR-04). The case builders of issue 1671, parts 06 to 09, and the second reader apply it. The program part is `ftd/trim.py`; the command is `prepare_cases.py trim`.

## What task.md holds

`task.md` is the task text of one case. It holds, in this order: the line `# Task`; the title of the task; the body of the task (without its `Depends on:` line); under the line `Constraints:` the constraints of the plan that are kept; under the line `Acceptance criteria:` the criteria of the task that are kept.

## The rule

1. A bullet is removed whole or kept whole. No bullet is reworded, shortened or merged, and none is added. A line that is indented under a bullet belongs to it.
2. The program removes by itself a criterion or constraint whose text cites a path under `artifacts/`. That is a saved record of the task's own run, which a reader of the change cannot see.
3. A person removes a criterion or constraint that can only be checked with something the reader does not get: a log, a command run, a saved output, or a file the diff does not show. The person gives the program the label of the bullet (`--drop`) and writes down one line of reason. A bullet that says a test passes or fails, or that a tool runs clean, is such a bullet, also when it says something else too.
4. Everything else is kept: every criterion and constraint that a reader of the task text and the diff can check. When in doubt, keep. A criterion that names a file by its bare name or by a folder is kept when the diff shows that file or a file of that folder.
5. A task with no criterion left is rejected. A case that is still over the size limit of the checker after trimming (130 lines or 24 KB for task text, diff and record line together) is rejected too. A rejected candidate is written at the end of `draw/rejections.jsonl` with its reason, and the draw gives its slot the next spare. That file is append-only: a line is added at the end and never sorted, merged or moved, because the order of the lines decides which spare fills which slot. Reject a candidate when it holds a slot, not ahead of time. The draw still accepts the line of a spare (it lists the spare as rejected and changes no slot), but it refuses the file as soon as a later line empties a slot that this spare would have filled.

6. A clean case is rejected when a criterion that remains after trimming cannot be judged from the shown change. The planter or the second reader decides this before any tested model sees the case. It applies the same way to the case parts of issue 1671 that follow. The candidate is rejected as in rule 5.

Rule 6 is a coordinator decision of 2026-12-28, not an owner ruling. It was added after the second reader had seen the first clean pilot case, which it then rejected, and before any tested model was run.

7. A candidate, planted or clean, is rejected when the shown change breaks a kept criterion or constraint by itself: a planted case would then hold a second defect, and a clean case would not be clean. It is rejected as in rule 5. Rule 7 was added on 2026-12-28 after a code review of the first batch found such a case, before any tested model was run.

## Labels

The command numbers the bullets by their place in the plan, before any removal: `a1`, `a2` and so on for the acceptance criteria of the task, `k1`, `k2` and so on for the constraints of the plan. A label that names no bullet is refused.

## How a removal is recorded

- The case record holds the two counts, `criteria_removed` and `constraints_removed`. Both come from the same run of the command that wrote `task.md`.
- The command prints one line per removal: the label, then the reason (`artifacts`: removed by the program; `person`: removed by a label). After a line with `person`, the person adds a colon and the one-line reason.
- These removal lines are kept with the batch, in its task package, and are listed in the pull request text of the batch.

## Examples

A removed criterion (it needs a saved record):

    - The passing run is saved as `./artifacts/green.md`.

A kept criterion (the diff shows it):

    - The second line of `src/a.py` is upper case.

The record of a removal by the program, as the command prints it, and of a removal by a person, with the reason added:

a2 artifacts
k1 person: needs the output of a command run, which the reader does not get
