c76b2f89cf5eb66658efee9168c0b660f5b9735a
# family probe for review r1-1

## family run-folder-rule and wait-scope (F1.1, F1.3)
defect form: a statement of the router about how the run folder is found or which outcomes wait on the person is narrower than what the built driver prints.
command: grep -n -E 'run=|key=|--run|runs/|wait|awaiting' src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
before-output:
  9:The command (`~/.claude/commands/sc/iteration-clickup.md`; the project `.claude/commands/sc/iteration-clickup.md` copy serves a dev checko
  18:- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCL
  19:- A verb with `--run` takes the run folder `<state root>/<key>/runs/<run id>`: `run=` and `key=` come from the `intake` line, the state r
  33:Start forms, one per call. Run the verbs in table order, each with `--run <run folder>`, until one prints `wait` or `stop` or `finish` en
  36:- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the ve
  37:- `--status <run id> [--config <path>]`: `status --run-id <run id>`; it reads live state again, writes one status file and prints the blo
  52:## The three waits
  54:A wait prints the result block. In a person's or a coordinator's session the message then ends with one line that starts exactly `DECISIO
  56:- Preview approval (`finish` ends `awaiting-approval`, exit 5): approvals are not built in this version, so the preview is a report only.
  60:A call from the planning skill's wave 13 prints the block and returns with no `DECISION NEEDED:` line: the wait travels in the contract f
  77:Every stop and wait, and `finish` and `status`, print one block last, once: the root key `iteration_clickup_return` with ten keys (`run`,
coupled sites: SKILL.md lines 19, 33, 36, 54, 56 to 60 and every later ref that repeats the rule (none exist yet: tasks 26 and 27 must repeat the corrected rule).
after:
after:   9:The command (`~/.claude/commands/sc/iteration-clickup.md`; the project `.claude/commands/sc/iteration-clickup.md` copy serves a dev checko
after:   18:- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCL
after:   19:- A verb with `--run` takes the run folder `<state root>/<key>/runs/<run id>`; the state root is the `state_root` of the team file (`refs
after:   33:Start forms, one per call. Run the verbs in table order until one prints `wait` or `stop` or `finish` ends. Each takes `--run <run folder
after:   36:- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the ve
after:   37:- `--status <run id> [--config <path>]`: `status --run-id <run id>`; it reads live state again, writes one status file and prints the blo
after:   52:## The three waits
after:   54:A wait is a printed result block whose `waits` list is not empty, or a stop with exit 5. In a person's or a coordinator's session the mes
after:   56:- Preview approval (`waits` holds `preview approval`: a `finish` that ends `awaiting-approval` with exit 5 or `partial`, or an ok `status
after:   60:A call from the planning skill's wave 13 prints the block and returns with no `DECISION NEEDED:` line: the wait travels in the contract f
after:   77:Every stop and wait, and `finish` and `status`, print one block last, once: the root key `iteration_clickup_return` with ten keys (`run`,
