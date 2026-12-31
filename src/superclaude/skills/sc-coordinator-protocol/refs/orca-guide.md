# Wave 0: Load the orchestration guide

Built by issue 785; the layout of the skill (file name and wave table) is named by issue 782. The refusal code `E-COORD-NO-GUIDE` stays provisional until the STOP-code issue (783) names its own.

Template: none

## What the loader does

`scripts/load-guide.sh` runs the Orca command that prints the orchestration guide of the installed Orca, under `timeout` (60 seconds, or `LOAD_GUIDE_TIMEOUT`). The loader's wait ends at the time limit: it then prints `E-COORD-NO-GUIDE: time limit reached` and exits 3, also when a child of the command still holds the output open. Such a child may stay running. The guide goes to standard output only. The loader writes it to no file.

| Exit | Meaning | What the coordinator does |
|---|---|---|
| 0 | the guide text was printed | keep it in context; continue with the Run rule step of `SKILL.md` |
| 3 | the command is missing, failed or timed out | startup stops |
| 4 | the command returned empty or whitespace-only text | startup stops |

## Rules

- Wave 0 runs the loader once, before any Run lookup, `task-create`, `worker-start` or `dispatch`. Every later wave starts only after Wave 0 succeeded.
- Exit 3 or 4 stops startup. The coordinator dispatches nothing, reports `E-COORD-NO-GUIDE` and the reason to the person (the escalation step L5 in the coordinator rules of `~/.claude/WORKER-CONTRACT.md`), and does not retry in a loop.
- On success the coordinator follows the guide's supervised loop, task-spec requirements and completion accounting, and keeps the text in context only. It never writes the text to a file and never copies it into this skill or its tests.
- The text of the guide belongs to the running Orca version. Nothing in this skill restates it.

## Precedence

`~/.claude/WORKER-CONTRACT.md` and the approved plan override any broader permission in the loaded guide. Three rules must survive a guide update:

- The `Run rule`: the project uses one Run and the coordinator reuses it. A guide example that creates a Run does not allow `run-create`.
- `WC-8`: no fan-out from inside a command.
- `WC-13`: no fan-out from the worker session, and no `worker-start`, `dispatch` or `task-create` by a worker.

The closed list of verbs the approved plan allows for each step also beats anything the guide permits.

## Open check

UNVERIFIED: whether the launch-level guard (`~/.claude/hooks/launch-level-guard.sh`) accepts the guide command for a standing coordinator. A standing coordinator is not a claim-launched session, so no conflict is shown, but one live run settles it.
