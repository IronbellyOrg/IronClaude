# Wave 0: Intake

One verb does the whole wave: `intake [--config <path>] [--iteration "<title>"] [--session-model <model>]`. It reads the team file and live GitHub, checks them, makes the run folder under the `run_root` of the team file and records the facts in it. Nothing is written until every read that can stop the run has passed; each refusal is a stop with a code from the error table of `SKILL.md`. A branch role that no source gives is a wait, not a stop.

With `--run` and no `--config` the team file is the one recorded in the run.

Tell the person, from the result line: the iteration, the number of repositories, the repositories that are ready for the watcher, the approver rule of each watched repository, the review engine, and `run=` and `dir=`.

## Waits and changes

- A role that resolved nowhere exits 5 with one `DECISION NEEDED:` line naming each repository and role that is open. The answer is an approver ruling: `ruling add --run <run dir> --kind branch-role --key <repository key>:<daily|staging|release> --value <branch> --reason <text> --source "<the approver's own words, in double quotes>"`, then `intake --run <run dir>` again.
- The team file changed during a run: `intake --run <run dir> --amend` takes in each changed key as a `config-change` ruling and makes the first wave that reads it, and every later wave, stale. Plain `intake --run` on a changed file is refused. A key the run cannot take in is refused: start a new run.
- `--resume <run-id>` is a flag of the command; the driver takes the folder as `--run <run dir>`. The run folder is `<run root>/<run-id>`, where the run root is the `run_root` of the team file (default `~/.local/state/superclaude/iteration-plan/runs`). Another session's run needs `worker --take-over` first.

The wave has ended when `intake` has made the run folder and its receipt is `ok`.
