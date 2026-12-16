---
name: sc:iteration-clickup-protocol
description: "Behavioral protocol for /sc:iteration-clickup: turns one approved iteration plan into a plain-English ClickUp preview, a return contract and a result block, read only in this version (steps S0 to S4 and S9, and --status)."
allowed-tools: Read, Bash(uv run --no-project python *), Task, Agent
---

# /sc:iteration-clickup protocol

The command (`~/.claude/commands/sc/iteration-clickup.md`; the project `.claude/commands/sc/iteration-clickup.md` copy serves a dev checkout) loads this skill first. This file is the protocol: the files of the skill, the rules, the steps, the waits, the result block, the error handling table and the boundaries. What only one step needs is in a ref, read only when that step starts.

The skill takes one approved iteration plan from the planning skill and the previous iteration's records, reads live ClickUp and GitHub, works out the items to create and the old items to settle, has one guarded worker write the item text, and ends at a plain-English preview, a return contract and a result block. The driver script decides every mechanical step; the session runs its verbs and tells the person what they printed.

`<skill base>` is the directory that holds this file: the installed copy `~/.claude/skills/sc-iteration-clickup-protocol/` first, the project `.claude/skills/sc-iteration-clickup-protocol/` copy second.

## Files of this skill

Every file of the skill folder except this one.

| Path | Loaded or used |
|---|---|
| `refs/intake.md` | S0 |
| `refs/texts.md` | S3 |
| `refs/preview.md` | S4 |
| `refs/return-contract.md` | S9, and every stop of a `--plan-run` start |
| `scripts/iterclick.py` | the one driver, run for every verb |
| `scripts/lib/__init__.py`, `scripts/lib/config.py`, `scripts/lib/state.py`, `scripts/lib/inputs.py`, `scripts/lib/journal.py` | imported by the driver |
| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/rollover.py`, `scripts/lib/texts.py`, `scripts/lib/preview.py`, `scripts/lib/approvals.py` | imported by the driver |
| `templates/record.md` | a stub shape the protocol test pins; the driver writes the record's first lines itself |
| `templates/texts.md` | S3: the stub that `texts --prepare` fills with one block per item |
| `templates/prompts/prompt-clickup-text.md` | S3: the worker prompt, filled by `texts --prepare` |
| `templates/build/item-parent.md`, `templates/build/item-subtask.md` | S2 and S4: a feature item and a task item |
| `templates/build/preview.md`, `templates/build/rollover.md`, `templates/build/handmade.md` | S4: the three owner files |
| `templates/build/close-comment.md`, `templates/build/parent-close-comment.md` | S4: the close comments |
| `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | S9 and `--status`: the receipt, the status report, and the result block (printed at every stop and wait too) |
| `templates/build/probe-results.md` | not used in this version |
| `data/api-surface.json`, `data/error-codes.json`, `data/jargon.json`, `data/vocabulary.json` | read by the driver and the tests; `error-codes.json` also holds the sentence to print at a stop (see the error handling table below) |

## Rules

- First check whether this session is a worker run: its prompt carries an Orca dispatch preamble with a Task ID and a Dispatch ID. If it does, stop at once with `E-CLK-NOT-A-PERSON-SESSION`, run nothing and print no block.
- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb> <ok|wait|stop> key=value ...`, their counts and paths, and the result block. A usage error prints usage and no block.
- A verb with `--run` takes the folder `<state root>/<key>/runs/<run id>`; the state root is the `state_root` of the team file. After `intake`, `run=` and `key=` of its line give the run id and the key. For any later verb take the run id from `run=` of the first line that prints it (or the one the person gave); `<key>` is that run id without its leading `icu-` and its trailing `-<yyyymmdd>-<hhmm>` and optional `-<n>`.
- Read a ref only when its step starts.
- Never Read the run's `preview.md`, `rollover.md`, `handmade.md`, `texts.md` or the prompt file; relay their paths to the person.
- Never print, store or pass the ClickUp token. It is never asked for in chat.
- Start the text worker with `Task` or `Agent` only after `texts --prepare` printed `ok`, with the agent name that line prints (`agent=`) and a spawn prompt that only names the prompt file to Read first. Nothing else starts a worker.
- A person runs this skill, or a coordinator on the person's recorded authorization. There is no unattended mode.

## Steps

This version is read only: it builds S0 to S4, S9 and `--status`, and sends no write to ClickUp. S5 to S8 are not built: an approval line, or any ruling but the iteration key, in a message is answered with "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." and no verb runs. The iteration-key ruling is answered by running `intake` again (`refs/intake.md`).

Start forms, one per call. Run the verbs in table order until one prints `wait` or `stop`, or `finish` ends:

- `--plan-run <absolute planning run dir> --iteration <id> [--previous <absolute dir>|none] [--config <path>]`: `intake`, then S1 to S4 and `finish`. The planning skill's wave 13 uses this form only.
- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the verbs after it (`next=intake` means S0 did not end: start again with `--plan-run`). A take-over needs the person's quoted words (`--source`, `--by`, `--channel`, `--at`, and `--relayed-by` for `--channel relay`).
- `--status <run id> [--config <path>]`: `status --run-id <run id>`; it reads live state again, writes one status file and prints the block.

| Step | Verb | Ref | What it does |
|---|---|---|---|
| S0 | `intake` | `refs/intake.md` | checks the setup, makes the run folder |
| S1 | `read --run <run folder>` | none | reads ClickUp and GitHub |
| S2 | `derive --run <run folder>` | none | works out the items, the rollover review and the hand-made list |
| S3 | `texts --run <run folder> --prepare`, worker, `texts --run <run folder> --check` | `refs/texts.md` | one guarded worker writes the item text; the driver checks it |
| S4 | `preview --run <run folder>` | `refs/preview.md` | writes the three owner files |
| S9 | `finish --run <run folder>` | `refs/return-contract.md` | scans for duplicates, writes the receipt and the result block |

## The three waits

A wait is a block whose `waits` list is not empty or whose `stop` is a code of kind `wait` in `data/error-codes.json`. The message then ends with one line that starts exactly `DECISION NEEDED:`, then the question, the file or sentence to read, and the block's `next` unchanged.

- `stop` empty and `waits` not empty: relay the `preview` path and the `escalations` sentences. DECISION NEEDED: the line gives the path to read, those sentences and `next`.
- `stop` is `E-CLK-ITERATION-KEY`: relay the `escalations` ruling line. DECISION NEEDED: the line asks whether to bind this iteration to that key, gives the ruling line to send and `next`. When the clash comes from an iteration named in `receipt_imports`, do not offer the ruling line and do not relay the block's `next`; the `DECISION NEEDED:` line then offers no ruling line and carries no `next`, and tells the person to correct that entry in the team file and start again (`refs/intake.md`).
- `stop` is `E-CLK-AMBIGUOUS`: relay only the task ids named in `escalations` and drop its sentence "To keep one, say: adopt ...". DECISION NEEDED: the line names those tasks, says an adopt answer cannot be recorded in this version, so the person settles them in ClickUp, and gives `next` with `--refresh` added.

A call from the planning skill's wave 13 prints the block and returns with no `DECISION NEEDED:` line: the wait travels in the contract file. When `stop` is null (the line says `reason=unexpected`), say that the run ended unexpectedly and relay the block.

## Result block

Every stop and wait, and `finish` and `status`, print one block last, once, with the root key `iteration_clickup_return`; its keys, the outcome words and the contract file written on a `--plan-run` start are in `refs/return-contract.md`. A usage stop and `E-CLK-NOT-A-PERSON-SESSION` print none.

## Error handling

When a block's `stop` is a code of kind `stop` in `data/error-codes.json` and its `waits` list is empty, Read that file, print the code's `told` sentence as one line, add the detail the `ITERCLICK` line gave for it (`detail=`, `iteration=`, or the key path, path, time, cause, item, rule, condition or call that the sentence calls "shown"), then relay the block unchanged and last. When `waits` is not empty, `## The three waits` applies instead. A code of kind `finding` does not stop the run.

| Scenario | Codes | What the session does |
|---|---|---|
| The session is a worker run | `E-CLK-NOT-A-PERSON-SESSION` | Stop at once, run nothing and print no block |
| A flag is wrong or missing, a start form is missing or doubled, or a path is relative | none | The command prints its usage and stops before any verb runs: nothing is written and no block is printed |
| The run id has no folder, or the run is locked | `E-CLK-RUN-NOT-FOUND`, `E-CLK-RUN-LOCKED` | Stop and relay the block |
| Setup is refused at S0 | `E-CLK-CONFIG-MISSING`, `E-CLK-CONFIG-INVALID`, `E-CLK-NO-TOKEN`, `E-CLK-NEEDS-PLAN-SKILL`, `E-CLK-WRITER`, `E-CLK-LIST`, `E-CLK-NO-DUE-DATE` | Stop and relay `stop`, `escalations` and `next`; the token is never asked for in chat |
| The plan or the previous iteration cannot be used | `E-CLK-PLAN-NOT-READY`, `E-CLK-PLAN-SHAPE`, `E-CLK-PREVIOUS-MISSING`, `E-CLK-IMPORT-UNMATCHED` | Stop and relay |
| A run file or the state folder cannot be read | `E-CLK-STATE-INVALID` | Stop and relay |
| A read of ClickUp fails or does not end | `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-PAGE-CAP` | Stop and relay; `status` reads ClickUp too and can stop with these |
| The text step fails | `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK` | Stop and relay |
| A decision only a person can make | `E-CLK-ITERATION-KEY`, `E-CLK-AMBIGUOUS` | A wait: print the block, then end the message with the one `DECISION NEEDED:` line of `## The three waits`; on a `--plan-run` start `E-CLK-AMBIGUOUS` is a finding in part 4 of the preview, not a wait |
| Approvals and writes (not built in this version), and a task that no mapping holds | `E-CLK-APPROVAL-REFUSED`, `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CLK-DELETE-REFUSED`, `E-CLK-UNMAPPED-MATCH`, `E-CLK-WRITE-UNKNOWN` | A message that asks for an approval or a write is answered with the fixed sentence of `## Steps` and no verb runs; a stop with one of these codes is relayed like any other; `E-CLK-UNMAPPED-MATCH` arrives as a finding in the block's `escalations`, so also print its `told` sentence from `data/error-codes.json` |
| A finding that ends the run as partial | `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT`, `E-CLK-DUPLICATE-FOUND` | Not a stop: the outcome is `partial`; for a duplicate the person closes the extra task by hand with a comment and never deletes it; the other two come only from steps this version does not build |

## Will Do

- Read one approved planning run, the previous iteration's records and live ClickUp and GitHub, and write a plain-English preview of every item to create, every old item to close, comment on or change the text of (reassigning an old item is a later increment), and every hand-made task it can see.
- Write to ClickUp only under `--resume`, only what the approver's exact line for that part approved, and read every write back.
- Record each write in the iteration's journal under the team's shared `state_root` before sending it, so a half-finished push resumes without creating anything twice.
- Refuse every create while a task in ClickUp looks like one of its items but no mapping or imported receipt holds it.
- Close an old item only by a verified comment that states each story's outcome, then the closed status.
- Write one return contract in the planning run folder on every `--plan-run` start that gets past usage and finds the planning run folder, and print one result block at the end of every run, except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`.

## Will Not Do

- Delete anything in ClickUp, except the one scratch task of the build's first probe after the owner's own `probe-delete` line, or touch logged time.
- Write to ClickUp during a `--plan-run` start, or before the matching approval line is recorded.
- Change a hand-made task without a named approval, or remove an assignee another tool added.
- Create a ClickUp list, status, tag, custom field or option, or move or re-parent an item.
- Write to GitHub, commit, push, open a pull request or call Orca.
- Print, log, store or put the ClickUp token in a prompt.
- Write inside the planning run folder except its one return contract, or inside any checkout.
- Resend a create whose outcome is unknown, except after the approver's `recreate` ruling.
- Run as a worker.
