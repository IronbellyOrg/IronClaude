c76b2f89cf5eb66658efee9168c0b660f5b9735a
# family probe for review r3-1 (entries since the latest revert)

## family run-folder-lookup (F3.1)
defect form: the router names a way to find the run folder that the session cannot carry out with its tools (a wildcard lookup), or that does not work for a start form.
command: grep -n -E 'runs/|run id|state root|<key>|key=|--run' src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
before-output:
  18:- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb>
  19:- A verb with `--run` takes the one folder `<state root>/*/runs/<run id>` that holds `state.json`. The state root is the `state_root` of the team f
  33:Start forms, one per call. Run the verbs in table order until one prints `wait` or `stop` or `finish` ends. Each takes `--run <run folder>`, except
  36:- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the verbs after 
  37:- `--status <run id> [--config <path>]`: `status --run-id <run id>`; it reads live state again, writes one status file and prints the block.
coupled sites: SKILL.md lines that repeat the folder rule: the start-forms list and the step table rows that name --run.

## family line-shape (F3.2)
defect form: the router describes the one-line ITERCLICK output with a rule the driver does not follow for every verb and outcome (the wait line of finish and status carries no code).
command: grep -n -E 'code=|reason=|ITERCLICK|ok.wait.stop' src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
before-output:
  18:- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb>
coupled sites: every other SKILL.md line that says what a printed line or block contains.

## after (attempt 3 repair)
after: 18:- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb> <ok|wait|stop> key=value ...` (a stop carries `code=`, or `reason=unexpected`; a line with no stop holds only the verb's own fields, so the result block decides), their counts and paths, and the result block. A usage error prints usage and no block.
after: 19:- A verb with `--run` takes the folder `<state root>/<key>/runs/<run id>`; the state root is the `state_root` of the team file (`refs/intake.md`). After `intake`, `run=` and `key=` of its line give the run id and the key. After `resume`, or for any later verb, take the run id from `run=` of the first line that prints it (or the one the person gave); `<key>` is that run id without its leading `icu-` and its trailing `-<yyyymmdd>-<hhmm>` and optional `-<n>`, and may itself hold hyphens.
after: 33:Start forms, one per call. Run the verbs in table order until one prints `wait` or `stop` or `finish` ends. Each takes `--run <run folder>`, except `intake` (the start flags) and `resume` and `status` (`--run-id`):
after: 36:- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the verbs after it, with the arguments that verb's ref gives. A take-over needs the person's quoted words (`--source`, `--by`, `--channel`, `--at`, and `--relayed-by` for `--channel relay`).
after: 37:- `--status <run id> [--config <path>]`: `status --run-id <run id>`; it reads live state again, writes one status file and prints the block.
after: 18:- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb> <ok|wait|stop> key=value ...` (a stop carries `code=`, or `reason=unexpected`; a line with no stop holds only the verb's own fields, so the result block decides), their counts and paths, and the result block. A usage error prints usage and no block.
