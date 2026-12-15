# S0: intake

Read when the person starts a run. `intake` takes the start flags and never `--run`. A usage error prints usage and writes nothing.

`intake --plan-run <absolute planning run dir> --iteration <id> [--previous <absolute dir>|none] [--config <path>]`

## Team file

- Found by `--config`, else `~/.config/superclaude/iteration-clickup.json`. That file may be a pointer (schema `iteration-clickup-pointer/1` and the key `config_path`, an absolute path or one starting `~/`) to the real team file. One pointer level; the run keeps a copy of the real file.
- No file, or a pointer whose target is missing: `E-CLK-CONFIG-MISSING`. A rule broken: `E-CLK-CONFIG-INVALID`, naming the key path and never the value.

## The iteration-key ruling

When the block's `stop` is `E-CLK-ITERATION-KEY` at step 5 of the order below, the approver answers with the ruling line in `escalations`. Run the same start command again with that line and the person's words:

`intake ... --ruling "iteration-key <iteration id> <key>" --source "<the person's quoted words>" --by <approver person id> --channel chat|relay --at <time>`

- For a relay add `--relayed-by <coordinator name>`. Without `--ruling` these flags are a usage error; with it `--source`, `--by`, `--channel` and `--at` are required.
- `--by` must be the team file's `approver`: else `E-CLK-APPROVAL-REFUSED`.
- For an iteration with no key yet, the ruling is recorded in the team's iteration index with its quoted words and binds the iteration to that key. A relay without `--relayed-by`, or a key no iteration has, is `E-CLK-APPROVAL-REFUSED` and nothing is recorded. An iteration that already has a key keeps it and records nothing.
- No other ruling is built in this version. A wait with this code raised at step 10 is not settled by this ruling: step 10 gives no ruling to the key lookup.

## The run folder path

The `ok` line prints `run=` and `key=` and no path. Build the folder by the protocol file's rule: `<state root>/<key>/runs/<run id>`. When `resume` prints `next=intake`, S0 did not finish in that run: start again with `--plan-run`.

## Order of S0

Before step 6 there is no run folder, so no run file is written there.

1. The team file loads and validates.
2. The ClickUp token is set (its value is not read): else `E-CLK-NO-TOKEN`.
3. The agent file `text_worker` names exists (project `.claude/agents/` first, then `~/.claude/agents/`) and so does the planning driver `planning_scripts` names (`~/.claude/skills/` first, then the project `.claude/skills/`): else `E-CLK-NEEDS-PLAN-SKILL`.
4. The planning run passes the intake test: waves 0 to 12 ended (a record line `wave <n> not built in this version` counts), its plan approval row holds the plan hash it has now (the approval line must name the same plan code), and `facts.json` holds this iteration's id, title and start date. The first condition that fails is named in `E-CLK-PLAN-NOT-READY`, the first being that the planning run folder is a folder; an unknown file shape is `E-CLK-PLAN-SHAPE`; no end date is `E-CLK-NO-DUE-DATE`.
5. The state root exists, is writable and sits in no git checkout (else `E-CLK-STATE-INVALID`). The iteration key is looked up or assigned (a ruling given with the start applies here; a held `writer.lock` is `E-CLK-RUN-LOCKED`). A key or dates that belong to another iteration are the wait `E-CLK-ITERATION-KEY`, and at this step no run folder is made.
6. The run folder and its first files are made: `state.json`, the `record.md` stub, `run.lock`, `config.lock.json` (the verbs with `--run` read this copy of the team file) and `facts.json`.
7. The token's ClickUp user must be the team file's `writer`: else `E-CLK-WRITER` (a failed read here is `E-CLK-AUTH` when ClickUp refuses the token, `E-CLK-RATE-LIMITED`, or `E-CLK-READ`, which is also what an answer with no user gives).
8. The target list reads, sits in `folder_id` and holds the `status_open` and `status_closed` words (`E-CLK-LIST`: an answer of 404 or another 4xx other than 401, 403 and 429, an answer that is not a JSON object, or a list in another folder; a 5xx or a lost connection on that read is `E-CLK-READ`; a missing word is `E-CLK-CONFIG-INVALID` naming the key). The workspace roster reads; the approver is the plan's approver and each person with a task has a `people` entry on the roster (`E-CLK-CONFIG-INVALID` naming the key path; an empty roster names `workspace_id`). A due time that the time zone skips or repeats on the end date is `E-CLK-CONFIG-INVALID` naming `due_local_time`. Another failed read is `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`.
9. `inputs/plan-projection.json` is written.
10. Each receipt of `receipt_imports` not yet imported is imported (`refs/import.md`).
11. The previous iteration is resolved: the `--previous` folder, else the index entry with the latest end date before this start; `--previous none` records none. A named folder no record names, or a previous iteration with no `mapping.json` or no handoff folder on record, or whose handoff folder no longer exists, is `E-CLK-PREVIOUS-MISSING`. With no flag and no earlier entry the line says `previous=not-named` and part 4 of the preview holds the sentence that gives both commands to start again.
12. `inputs/previous-projection.json` is written.

`ITERCLICK intake ok run=<run id> key=<key> imported=<n> skipped=<n> unmatched=0 previous=<flag|index|none|not-named>`
