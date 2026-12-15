---
name: sc:iteration-clickup-protocol
description: "Behavioral protocol for /sc:iteration-clickup: turns one approved iteration plan into a plain-English ClickUp preview, a return contract and a result block, read only in this version (steps S0 to S4 and S9, and --status)."
allowed-tools: Read, Bash(uv run --no-project python *), Task, Agent
---

# /sc:iteration-clickup protocol

The command (`~/.claude/commands/sc/iteration-clickup.md`; the project `.claude/commands/sc/iteration-clickup.md` copy serves a dev checkout) loads this skill first. This file is a router: it holds the rules, the step table, the waits, the error code names and the result block pointer. Everything else is in a ref, read only when its step starts.

The skill takes one approved iteration plan from the planning skill and the previous iteration's records, reads live ClickUp and GitHub, works out the items to create and the old items to settle, has one guarded worker write the item text, and ends at a plain-English preview, a return contract and a result block.

`<skill base>` is the directory that holds this file: the installed copy `~/.claude/skills/sc-iteration-clickup-protocol/` first, the project `.claude/skills/sc-iteration-clickup-protocol/` copy second.

## Rules

- First check whether this session is a worker run: its prompt carries an Orca dispatch preamble with a Task ID and a Dispatch ID. If it does, stop at once with `E-CLK-NOT-A-PERSON-SESSION`, run nothing and print no block.
- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb> <ok|wait|stop> key=value ...` (a stop carries `code=`, or `reason=unexpected`; a line with no stop holds only the verb's own fields, so the result block decides), their counts and paths, and the result block. A usage error prints usage and no block.
- A verb with `--run` takes the folder `<state root>/<key>/runs/<run id>`; the state root is the `state_root` of the team file (`refs/intake.md`). After `intake`, `run=` and `key=` of its line give the run id and the key. After `resume`, or for any later verb, take the run id from `run=` of the first line that prints it (or the one the person gave); `<key>` is that run id without its leading `icu-` and its trailing `-<yyyymmdd>-<hhmm>` and optional `-<n>`, and may itself hold hyphens.
- Read a ref only when its step starts.
- Never Read `preview.md`, `rollover.md`, `handmade.md`, `texts.md` or the prompt file; relay their paths to the person.
- Never print, store or pass the ClickUp token. It is never asked for in chat.
- Start the text worker with `Task` or `Agent` (the name the installed Claude Code accepts) only after `texts --prepare` printed `ok`, with the agent name that line prints (`agent=`) and a spawn prompt that only names the prompt file to Read first. Nothing else starts a worker.
- Every class A file (`record.md`, `texts.md`) is a stub before any content; only a verb flips its first line.
- A person runs this skill, or a coordinator on the person's recorded authorization. There is no unattended mode.

Every file of the skill and of a run is listed in `refs/files.md`.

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
| S4 | `preview` | `refs/preview.md` | writes `preview.md`, `rollover.md`, `handmade.md` and the three codes |
| S5 | none | `refs/approve.md` | records an approval line: not built in this version |
| S6 | none | `refs/apply.md` | creates the approved items: not built in this version |
| S7 | none | `refs/apply.md` | writes the approved rollover changes: not built in this version |
| S8 | none | `refs/apply.md` | applies the named hand-made actions: not built in this version |
| S9 | `finish` | `refs/return-contract.md` | scans for duplicates, writes the receipt and the result block, and on a `--plan-run` start the contract |

## The three waits

A wait is a printed block whose `waits` list is not empty or whose `stop` is a code of kind `wait` in `data/error-codes.json`. The message then ends with one line that starts exactly `DECISION NEEDED:`, then the question, the file or sentence to read, and the block's `next` unchanged. `refs/return-contract.md` says which verb prints which `waits` values under which start form.

- `stop` empty and `waits` not empty: relay the `preview` path and the `escalations` sentences, which already say approvals are not built in this version. DECISION NEEDED: the line gives the path to read, those sentences and `next`.
- `stop` is `E-CLK-ITERATION-KEY`: relay the `escalations` ruling line. DECISION NEEDED: the line asks whether to bind this iteration to that key, gives the ruling line to send and `next`.
- `stop` is `E-CLK-AMBIGUOUS`: relay the tasks named in `escalations`. DECISION NEEDED: the line names those tasks, says an adopt answer cannot be recorded in this version, so the person settles them in ClickUp, and gives `next`.

A call from the planning skill's wave 13 prints the block and returns with no `DECISION NEEDED:` line: the wait travels in the contract file. A `--plan-run` start meets `E-CLK-AMBIGUOUS` as a finding in part 4 of the preview, not a wait.

## Error codes

Names only; the table (step, exit, kind, what the person is told) is in `refs/errors.md` and `data/error-codes.json`.

E-CLK-NOT-A-PERSON-SESSION E-CLK-RUN-NOT-FOUND E-CLK-RUN-LOCKED E-CLK-CONFIG-MISSING
E-CLK-CONFIG-INVALID E-CLK-NO-TOKEN E-CLK-PLAN-NOT-READY E-CLK-PLAN-SHAPE
E-CLK-NEEDS-PLAN-SKILL E-CLK-AUTH E-CLK-LIST E-CLK-NO-DUE-DATE
E-CLK-WRITER E-CLK-STATE-INVALID E-CLK-ITERATION-KEY E-CLK-PREVIOUS-MISSING
E-CLK-IMPORT-UNMATCHED E-CLK-PAGE-CAP E-CLK-RATE-LIMITED E-CLK-READ
E-CLK-AMBIGUOUS E-CLK-WORKER-STALLED E-CLK-TEXT-CHECK E-CLK-APPROVAL-REFUSED
E-CLK-APPROVAL-STALE E-CLK-NOT-APPROVED E-CLK-DELETE-REFUSED E-CLK-UNMAPPED-MATCH
E-CLK-WRITE-UNKNOWN E-CLK-WRITE-FAILED E-CLK-DRIFT E-CLK-DUPLICATE-FOUND

## Result block

Every stop and wait, and `finish` and `status`, print one block last, once: the root key `iteration_clickup_return` with ten keys (`run`, `step`, `outcome`, `preview`, `codes`, `counts`, `waits`, `escalations`, `stop`, `next`). `outcome` is `awaiting-approval`, `complete`, `partial`, `skipped` or `stopped`. On a `--plan-run` start the verbs also write the contract file in the planning run folder; the session never writes it. The form and the rules are in `refs/return-contract.md`. A usage stop and `E-CLK-NOT-A-PERSON-SESSION` print none.

## Will Do

- Read one approved planning run, the previous iteration's records and live ClickUp and GitHub, and write a plain-English preview of every item to create, every old item to close, comment on or reassign, and every hand-made task it can see.
- Write to ClickUp only under `--resume`, only what the approver's exact line for that part approved, and read every write back.
- Record each write in the iteration's journal under the team's shared `state_root` before sending it, so a half-finished push resumes without creating anything twice.
- Refuse every create while a task in ClickUp looks like one of its items but no mapping or imported receipt holds it.
- Close an old item only by a verified comment that states each story's outcome, then the closed status.
- Write one return contract in the planning run folder on every `--plan-run` start, and print one result block at the end of every run.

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
