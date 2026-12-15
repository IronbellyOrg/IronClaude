---
name: sc:iteration-clickup-protocol
description: "Behavioral protocol for /sc:iteration-clickup: turns one approved iteration plan into a plain-English ClickUp preview, a return contract and a result block, read only in this version (steps S0 to S4 and S9, and --status)."
allowed-tools: Read, Bash(uv run --no-project python *), Task, Agent
---

# /sc:iteration-clickup protocol

The command (`~/.claude/commands/sc/iteration-clickup.md`; the project `.claude/commands/sc/iteration-clickup.md` copy serves a dev checkout) loads this skill first. This file is the protocol. It holds the table of the skill's files, the rules, the step table, the waits, the result block, the error handling table and the boundaries. What only one step needs is in a ref, read only when that step starts.

The skill takes one approved iteration plan from the planning skill and the previous iteration's records, reads live ClickUp and GitHub, works out the items to create and the old items to settle, has one guarded worker write the item text, and ends at a plain-English preview, a return contract and a result block.

`<skill base>` is the directory that holds this file: the installed copy `~/.claude/skills/sc-iteration-clickup-protocol/` first, the project `.claude/skills/sc-iteration-clickup-protocol/` copy second.

## Files of this skill

Every file of the skill folder except this one. The step, or the rule, in the second column says when a session reads or runs it. The files a run and its state folder hold are in `refs/files.md`.

| Path | Loaded or used |
|---|---|
| `refs/intake.md` | S0 |
| `refs/import.md` | S0, only when a receipt is waiting |
| `refs/read.md` | S1 |
| `refs/derive.md` | S2 |
| `refs/rollover.md` | S2 and S4 |
| `refs/handmade.md` | S2 |
| `refs/texts.md` | S3 |
| `refs/preview.md` | S4 |
| `refs/approve.md` | S5, not built in this version |
| `refs/apply.md` | S6 to S8, not built in this version |
| `refs/return-contract.md` | S9, and every stop of a `--plan-run` start |
| `refs/errors.md` | any stop |
| `refs/files.md` | S0 and `--status` |
| `scripts/iterclick.py` | the one driver, run for every verb |
| `scripts/lib/__init__.py`, `scripts/lib/config.py`, `scripts/lib/state.py`, `scripts/lib/inputs.py`, `scripts/lib/journal.py` | imported by the driver: package marker, team file loader, run folder and locks, planning run reader, journal and mapping |
| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/rollover.py`, `scripts/lib/texts.py`, `scripts/lib/preview.py`, `scripts/lib/approvals.py` | imported by the driver: the one ClickUp client, the reader that reads GitHub, the rollover rules, item text and its checks, the preview rows and owner file text, the approval digest |
| `templates/record.md`, `templates/texts.md` | class A stubs: `templates/texts.md` is filled in place by the verbs; `templates/record.md` is not read by any script in this version (the run record is made by the driver from its own text) |
| `templates/prompts/prompt-clickup-text.md` | S3: the worker prompt, filled by `texts --prepare` |
| `templates/build/item-parent.md`, `templates/build/item-subtask.md` | S2 and S4: a feature item and a task item |
| `templates/build/preview.md`, `templates/build/rollover.md`, `templates/build/handmade.md` | S4: the three owner files |
| `templates/build/close-comment.md`, `templates/build/parent-close-comment.md` | S4: the close comments |
| `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | the receipt (S9), the result block (every stop and wait, S9 and `--status`), the status report (`--status`) |
| `templates/build/probe-results.md` | not used in this version: scaffold for the C-0 write half |
| `data/api-surface.json`, `data/error-codes.json`, `data/jargon.json`, `data/vocabulary.json` | read by the scripts and the tests: the ClickUp calls with their evidence, the 32 codes, the refused words, the closed word lists |

## Rules

- First check whether this session is a worker run: its prompt carries an Orca dispatch preamble with a Task ID and a Dispatch ID. If it does, stop at once with `E-CLK-NOT-A-PERSON-SESSION`, run nothing and print no block.
- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb> <ok|wait|stop> key=value ...` (a stop carries `code=`, or `reason=unexpected`; a line with no stop holds only the verb's own fields, so the result block decides), their counts and paths, and the result block. A usage error prints usage and no block.
- A verb with `--run` takes the folder `<state root>/<key>/runs/<run id>`; the state root is the `state_root` of the team file (`refs/intake.md`). After `intake`, `run=` and `key=` of its line give the run id and the key. After `resume`, or for any later verb, take the run id from `run=` of the first line that prints it (or the one the person gave); `<key>` is that run id without its leading `icu-` and its trailing `-<yyyymmdd>-<hhmm>` and optional `-<n>`, and may itself hold hyphens.
- Read a ref only when its step starts, and `refs/errors.md` at any stop.
- Never Read `preview.md`, `rollover.md`, `handmade.md`, `texts.md` or the prompt file; relay their paths to the person.
- Never print, store or pass the ClickUp token. It is never asked for in chat.
- Start the text worker with `Task` or `Agent` (the name the installed Claude Code accepts) only after `texts --prepare` printed `ok`, with the agent name that line prints (`agent=`) and a spawn prompt that only names the prompt file to Read first. Nothing else starts a worker.
- Every class A file (`record.md`, `texts.md`) is a stub before any content; only a verb flips its first line.
- A person runs this skill, or a coordinator on the person's recorded authorization. There is no unattended mode.

The files of the skill folder are in the table `## Files of this skill`; the files a run and its state folder hold are in `refs/files.md`.

## Steps

This version is read only: it builds S0 to S4, S9 and `--status`, and it sends no write to ClickUp. S5 to S8 are not built in this version: an approval line, or any ruling but the iteration key, in a message is answered with that sentence and nothing is recorded or written.

Start forms, one per call. Run the verbs in table order until one prints `wait` or `stop` or `finish` ends. Each takes `--run <run folder>`, except `intake` (the start flags) and `resume` and `status` (`--run-id`):

- `--plan-run <absolute planning run dir> --iteration <id> [--previous <absolute dir>|none] [--config <path>]`: `intake`, then S1 to S4 and `finish`. The planning skill's wave 13 uses this form only.
- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the verbs after it, with the arguments that verb's ref gives. A take-over needs the person's quoted words (`--source`, `--by`, `--channel`, `--at`, and `--relayed-by` for `--channel relay`).
- `--status <run id> [--config <path>]`: `status --run-id <run id>`; it reads live state again, writes one status file and prints the block.

| Step | Verb | Ref | What it does |
|---|---|---|---|
| S0 | `intake`, `import` | `refs/intake.md`, `refs/import.md` | checks the team file, token, planning run, state folder and live list; makes the run folder; imports receipts |
| S1 | `read` | `refs/read.md` | lists every task of the search scope and reads GitHub |
| S2 | `derive` | `refs/derive.md`, `refs/rollover.md`, `refs/handmade.md` | builds the wanted items, the rollover review and the hand-made list |
| S3 | `texts --prepare`, worker, `texts --check` | `refs/texts.md` | one guarded worker writes two fields per item; scripts check them; one replacement |
| S4 | `preview` | `refs/preview.md`, `refs/rollover.md` | writes `preview.md`, `rollover.md`, `handmade.md` and the three codes |
| S5 | none | `refs/approve.md` | records an approval line: not built in this version |
| S6 | none | `refs/apply.md` | creates the approved items: not built in this version |
| S7 | none | `refs/apply.md` | writes the approved rollover changes: not built in this version |
| S8 | none | `refs/apply.md` | applies the named hand-made actions: not built in this version |
| S9 | `finish` | `refs/return-contract.md` | scans for duplicates, writes the receipt and the result block, and on a `--plan-run` start the contract |

## The three waits

A wait is a printed block whose `waits` list is not empty or whose `stop` is a code of kind `wait` in `data/error-codes.json`. The message then ends with one line that starts exactly `DECISION NEEDED:`, then the question, the file or sentence to read, and the block's `next` unchanged. `refs/return-contract.md` says which verb prints which `waits` values under which start form.

- `stop` empty and `waits` not empty: relay the `preview` path and the `escalations` sentences, which already say approvals are not built in this version. DECISION NEEDED: the line gives the path to read, those sentences and `next`.
- `stop` is `E-CLK-ITERATION-KEY`: relay the `escalations` ruling line. DECISION NEEDED: the line asks whether to bind this iteration to that key, gives the ruling line to send and `next`. When the clash comes from an iteration named in `receipt_imports`, no ruling is taken: do not offer the line, and tell the person to correct that entry (in that case the block's `next` and ruling line are not relayed).
- `stop` is `E-CLK-AMBIGUOUS`: relay only the task ids named in `escalations` and drop its sentence "To keep one, say: adopt ...". DECISION NEEDED: the line names those tasks, says an adopt answer cannot be recorded in this version, so the person settles them in ClickUp, and gives `next` with `--refresh` added (a resume without it reads the same ClickUp listing and meets the same wait).

A call from the planning skill's wave 13 prints the block and returns with no `DECISION NEEDED:` line: the wait travels in the contract file. A `--plan-run` start meets `E-CLK-AMBIGUOUS` as a finding in part 4 of the preview, not a wait.

## Result block

Every stop and wait, and `finish` and `status`, print one block last, once: the root key `iteration_clickup_return` with ten keys (`run`, `step`, `outcome`, `preview`, `codes`, `counts`, `waits`, `escalations`, `stop`, `next`). `outcome` is `awaiting-approval`, `complete`, `partial`, `skipped` or `stopped`. On a `--plan-run` start the verbs also write the contract file in the planning run folder; the session never writes it. The form and the rules are in `refs/return-contract.md`. A usage stop and `E-CLK-NOT-A-PERSON-SESSION` print none.

## Error handling

When a block's `stop` is a code of kind `stop` in `data/error-codes.json` and its `waits` list is empty, read `refs/errors.md`, print that code's told sentence as one line, add the detail the `ITERCLICK` line gave for it (the key path, path, time, cause, item, rule, condition or call that the sentence calls "shown"), then relay the block unchanged and last. When `waits` is not empty, the rule of `## The three waits` applies instead and the message ends with its `DECISION NEEDED:` line. When `stop` is null (the line says `reason=unexpected`), say that the run ended unexpectedly and relay the block. When `refs/errors.md` cannot be read, say so and relay the block. A usage stop and `E-CLK-NOT-A-PERSON-SESSION` print no block, and a code of kind `finding` does not stop the run.

`refs/errors.md` holds every code with its exit, kind, steps and the sentence the person is told; the meaning of a code and its plan-run and S9 variants are in `data/error-codes.json`.

| Scenario | Codes | What the session does |
|---|---|---|
| The session is a worker run | `E-CLK-NOT-A-PERSON-SESSION` | Stop at once, run nothing and print no block |
| A flag is wrong or missing, a start form is missing or doubled, or a path is relative | none | The command prints its usage and stops before any verb runs: nothing is written and no block is printed |
| The run id has no folder, or the run is locked | `E-CLK-RUN-NOT-FOUND`, `E-CLK-RUN-LOCKED` | Stop and relay the block. A lock held by a session that ended is moved only by `--take-over` with the person's quoted words, and only the run lock and the writer lock of that same run: a writer lock left by a start that never made its run, or a run folder already made, has no take-over (ask the owner of the state folder, or send the start again) |
| Setup is refused at S0 | `E-CLK-CONFIG-MISSING`, `E-CLK-CONFIG-INVALID`, `E-CLK-NO-TOKEN`, `E-CLK-NEEDS-PLAN-SKILL`, `E-CLK-WRITER`, `E-CLK-LIST`, `E-CLK-NO-DUE-DATE` | Stop and relay `stop`, `escalations` and `next` unchanged; the token is never asked for in chat. On a `--plan-run` start `E-CLK-CONFIG-MISSING` and `E-CLK-NO-TOKEN` mark the contract `skipped`. `E-CLK-CONFIG-MISSING` and `E-CLK-CONFIG-INVALID` can also stop `resume`, `status` and any later verb that loads the run's copy of the team file (the key path `config` means the team file given is not the one the run started with, or cannot be read or parsed: in the second case the person fixes that file; when the run's own copy is missing or unreadable, fixing the team file does not help and the person starts a new run) |
| The plan or the previous iteration cannot be used | `E-CLK-PLAN-NOT-READY`, `E-CLK-PLAN-SHAPE`, `E-CLK-PREVIOUS-MISSING`, `E-CLK-IMPORT-UNMATCHED` | Stop and relay. A plan that changed after S0 cannot be resumed: the person starts a new `--plan-run` |
| A run file or the state folder cannot be read | `E-CLK-STATE-INVALID` | Stop and relay. When `read` stops, it writes no `live/` file. A `preview` that stops before its machine-file loop (an input is missing, `texts.md` is not complete, or its parts cannot be built) writes none of its files; one that stops at the check of a machine file has written the machine files before the failing one; one that stops at its digest check (`E-CLK-STATE-INVALID`, or `E-CLK-APPROVAL-STALE` in the approvals row below) has written its machine files and its owner files |
| A read of ClickUp fails or does not end | `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-PAGE-CAP` | Stop and relay; when `read` stops, no `live/` file is written. After `E-CLK-PAGE-CAP` the person raises `max_pages` in the team file and starts a new `--plan-run`. At S9 only the page cap is a note in the result (the duplicate scan is marked incomplete); a rate limit or a failed read there is a stop, and so is a state folder that cannot be read (`E-CLK-STATE-INVALID`). `status` reads ClickUp too, so all four codes can stop it |
| The text step fails | `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK` | Stop and relay. After the cause `install-changed` from `texts --check` every later verb of that run refuses it, and after the cause `prompt-marker` the fix changes the plan or the team file, which `resume` refuses; in both cases the person starts a new run. After any other cause, and after `install-changed` from `texts --prepare`, `resume` starts S3 again at `texts --prepare` |
| A decision only a person can make | `E-CLK-ITERATION-KEY`, `E-CLK-AMBIGUOUS` | A wait: print the block, then end the message with the one `DECISION NEEDED:` line of `## The three waits`. Under the planning skill's call the wait travels in the contract file. On a `--plan-run` start `E-CLK-AMBIGUOUS` is a finding in part 4 of the preview, not a wait |
| Approvals and writes, which this version does not build | `E-CLK-APPROVAL-REFUSED`, `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CLK-DELETE-REFUSED`, `E-CLK-UNMAPPED-MATCH`, `E-CLK-WRITE-UNKNOWN` | Three are raised here: `intake` raises `E-CLK-APPROVAL-REFUSED` for a refused iteration-key ruling; `preview` can raise `E-CLK-APPROVAL-STALE` when an owner file has no single approval-lines block or cannot be read (nothing was approved and the files are already written, so the person starts a new run); and `E-CLK-UNMAPPED-MATCH` is a finding of S2, listed in part 4 of the preview, which the person settles by adding the receipt to `receipt_imports` and starting a new run. For the others, a message that asks for an approval or a write is answered with the fixed sentence of `refs/approve.md` and no verb runs |
| A finding that ends the run as partial | `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT`, `E-CLK-DUPLICATE-FOUND` | Not a stop: the outcome is `partial`. For a duplicate the person closes the extra task by hand with a comment and never deletes it; the other two come only from steps this version does not build |

Every verb that takes `--run` can also stop with `E-CLK-RUN-NOT-FOUND` (the folder has no state file) and, in a run that the cause `install-changed` blocked, `E-CLK-WORKER-STALLED`. `import`, `read`, `derive`, `texts --prepare`, `preview`, `finish` and `status` load the run's copy of the team file, so they can also stop with `E-CLK-CONFIG-MISSING` or `E-CLK-CONFIG-INVALID`; `texts --check` stops with `E-CLK-WORKER-STALLED` (cause `foreign-change`) when the copy is missing or changed, and reports an unchanged copy that cannot be loaded as `E-CLK-STATE-INVALID`. Relay all of these as the rows above say.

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
