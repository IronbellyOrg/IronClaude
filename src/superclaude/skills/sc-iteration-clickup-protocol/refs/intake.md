# S0: intake

Read when the person starts a run. `intake` takes the start flags and never `--run`. A usage error prints usage and writes nothing.

`intake --plan-run <absolute planning run dir> --iteration <id> [--previous <absolute dir>|none] [--config <path>]`

## Team file

- Found by `--config`, else `~/.config/superclaude/iteration-clickup.json`. That file may be a pointer (schema `iteration-clickup-pointer/1` and the key `config_path`, an absolute path or one starting `~/`) to the real team file. One pointer level; the run keeps a copy of the real file.

## The iteration-key ruling

When the block's `stop` is `E-CLK-ITERATION-KEY`, the approver answers with the ruling line in `escalations`. Run the same start command again with that line and the person's words:

`intake ... --ruling "iteration-key <iteration id> <key>" --source "<the person's quoted words>" --by <approver person id> --channel chat|relay --at <time>`

- For a relay add `--relayed-by <coordinator name>`. Without `--ruling` these flags are a usage error; with it `--source`, `--by`, `--channel` and `--at` are required.
- `--by` must be the team file's `approver`: else `E-CLK-APPROVAL-REFUSED`.
- For an iteration with no key yet, the ruling is recorded in the team's iteration index with its quoted words and binds the iteration to that key. A relay without `--relayed-by`, or a key no iteration has, is `E-CLK-APPROVAL-REFUSED` and nothing is recorded. An iteration that already has a key keeps it and records nothing.
- No other ruling is built in this version. When the clash comes from an iteration named in `receipt_imports`, no ruling is taken: the person corrects that entry in the team file and starts again.

## The run folder path

The `ok` line prints `run=` and `key=` and no path. Build the folder by the protocol file's rule: `<state root>/<key>/runs/<run id>`. When `resume` prints `next=intake`, S0 did not finish in that run: start again with `--plan-run`.
