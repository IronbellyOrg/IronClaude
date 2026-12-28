---
name: sc:iteration-plan-protocol
description: "Behavioral protocol for /sc:iteration-plan: plans the next iteration of a team from its GitHub issues. The driver script does every mechanical step, fixed-prompt workers write judgment cards, and a fresh reviewer checks the plan against live GitHub. It writes to GitHub only after the approver's exact line is recorded."
allowed-tools: Read, Write, Edit, Bash, Task, Skill
---

<!-- Extended metadata (for documentation, not parsed):
category: workflow
complexity: advanced
mcp-servers: []
-->

# /sc:iteration-plan protocol

This skill plans the next iteration of a team from its GitHub issues. Four actors take part: this session, which runs the driver, starts the workers and talks to the person; the driver (`scripts/iterplan.py`), which does every mechanical step and every check; the `iterplan-worker` agents, each of which fills one stub file with a judgment; and the approver, whose exact line lets the board write happen. A run leaves a run folder behind: `record.md`, `state.json`, the plan files, `approval-brief.md`, `apply-log.tsv` and `result.md`.

The command (`~/.claude/commands/sc/iteration-plan.md`; the project `.claude/commands/sc/iteration-plan.md` copy serves a dev checkout) loads this skill first. This file holds what the session needs at every wave; each wave's ref is read only when the wave starts. When a ref and the driver disagree, the driver is right. `<skill base>` is the folder of this file (`~/.claude/skills/sc-iteration-plan-protocol/`, else the project `.claude/skills/` copy). Every step is `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> ...`.

## Inputs

| Command form | First driver call |
|---|---|
| `[--config <path>] [--iteration "<title>"]` | `intake [--config <path>] [--iteration "<title>"]`, which makes the run folder (`dir=` is `<run dir>`, `run=` is `<run-id>`) |
| `--resume <run-id>` | `status --run <run dir>`: its `resume` value is the first wave not ended; start there |
| `--resume <run-id> --refresh` | `pull --refresh --run <run dir>`, then rerun from `prepare` (`refs/refresh.md`) |
| `--status <run-id>` | `status --run <run dir>` |

## Waves

Run them in order. A wave has ended when its checker verb says so; the session never decides that.

| Wave | Verbs | Ref |
|---|---|---|
| 0 Intake | `intake` | `refs/intake.md` |
| 1 Snapshot | `pull`, `carryover`, `ongoing` | `refs/snapshot.md` |
| 2 Cards | `prepare`, workers, `check cards` | `refs/cards.md` |
| 3 Themes | `prepare merge` (`prepare place` after a refresh), worker, `check buckets` | `refs/themes.md` |
| 4 Links | `pairs`, workers, `check links`, `apply links` | `refs/links.md` |
| 5 Selection | `select` | `refs/select.md` |
| 6 Assignment | `assign` | `refs/assign.md` |
| 7 Work map | `build map`, `check map` | `refs/map.md` |
| 8 Handoffs | `build handoffs`, `check handoffs` | `refs/handoffs.md` |
| 9 Review | `live`, `plan-writes`, `prepare qa --target plan`, one worker, `check qa --target plan`; one re-check with `--recheck` | `refs/review.md` |
| 10 Approval | `brief --root <checkout>`, then `ruling approve` with the approver's exact line | `refs/approve.md` |
| 11 Apply | `apply` (dry run), then `apply --approved <approval id>` | `refs/apply.md` |
| 13 Close | `status --final`, then the ClickUp call below | `refs/return-contract.md` |

There is no wave 12 (no publish wave). `live` and `plan-writes` belong to wave 10 but run before the review, because the reviewed plan includes the write plan.

## Rules

- A person runs this skill, or a coordinator on the person's recorded authorization. A worker never does. There is no unattended mode.
- A verb prints one line `ITERPLAN <verb> <status> key=value ...` and exits 0 when done, 1 when a check failed, 5 when it needs a person (a wait: one last line starting `DECISION NEEDED:`, passed on unchanged). Exit codes per error are in `data/error-codes.json`.
- Scripts decide; workers only judge. `Task` starts `iterplan-worker` and nothing else: `subagent_type: iterplan-worker`, no `model`, the prompt `Read <run dir>/prompts/<name>.md`, all workers of a wave together. A worker fills its stub with `Edit`; the checker verb reads only that file, never the worker's reply, and checks it once.
- Stub-first: a file a worker fills starts as a stub (first line `Status: incomplete`). Only a checker verb makes it `Status: complete`. Never fill or edit a stub yourself; a rejected stub gets a new worker or a rebuild.
- A checker verb marks its wave ended and every later wave not ended. A rebuild of an earlier wave therefore sends the run forward again; `status` prints the first wave not ended.
- Rulings are appended with `ruling add` and never edited; a rule that needs the approver carries the approver's own words.
- The approval line is exactly `approved ap-<run id>-plan-<plan code>` (optional `without <kind>` suffix), from the approver's own chat message or a coordinator's recorded relay of it. Nothing is written to GitHub before it is recorded.
- Close: after `apply --approved` ends wave 11, run `status --final`. The `next` of its result block names the call `/sc:<clickup skill> --plan-run <run dir> --iteration <iteration id>`. The session runs that call and relays its result block in `escalations` and `next`. This skill makes no ClickUp write.

## Return contract

`status` prints one block last, under `iteration_plan_return`, with nine keys (`run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`). `outcome` is `complete`, `partial` or `stopped`. A usage stop and a wait print no block. Form and the run files the ClickUp skill reads: `refs/return-contract.md`.

## Errors

Each code has its wave, cause, effect and exit in `data/error-codes.json`.

| Code | Behavior |
|---|---|
| `E-ITER-USAGE` | Bad verb, flag or value, or a missing or existing run folder: stop, no block |
| `E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID` | Team file missing, or not valid (not JSON, schema, placeholder, token, bad login): stop |
| `E-ITER-GH-AUTH`, `E-ITER-WRITER` | `gh` not signed in, or not the configured writer: stop |
| `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE` | A call the wrapper refuses, or a repository that cannot be read: stop |
| `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION` | The Project, its Iteration field or the iteration does not resolve: stop |
| `E-ITER-INTERNAL` | An unexpected error in a verb: stop; the line names its class only |
| `E-ITER-GH-READ` | A read failed after its retries, or an answer is not JSON: stop; some reads are recorded `unknown` |
| `E-ITER-RULING-INVALID` | A ruling breaks its rule: stop |
| `E-ITER-SNAPSHOT-COUNT` | Snapshot count mismatch or no snapshot: run `pull` again |
| `E-ITER-CYCLE`, `E-ITER-THEME-TOO-LARGE`, `E-ITER-NO-OWNER` | Fix the input (dependency lines, theme size, card needs or people) and rerun |
| `E-ITER-LIVE-DRIFT` | Live differs from the snapshot (`live-drift.md`): rebuild from the wave it touches, run `live` again |
| `E-ITER-LIVE-STALE`, `E-ITER-REVIEW-STALE` | No fresh live read or write plan, or no passed review of this plan: stop; rerun `live`, `plan-writes`, the review |
| `E-ITER-REVIEW-BLOCKING` | A blocking review finding is open after the one re-check: wait for the approver |
| `E-ITER-NOT-APPROVER`, `E-ITER-APPROVAL-REFUSED`, `E-ITER-APPROVAL-STALE` | Wrong person, not the exact line, or a changed plan: stop; read the brief again |
| `E-ITER-NOT-APPROVED` | No approval row for the id given to `apply --approved`: stop |
| `E-ITER-WRITE-FAILED` | A write, read-back or count failed, or a value changed since planning: not a stop; the outcome is `partial` |

## Will Do

- Read the team file and live GitHub, and record every fact in the run folder.
- Start one `iterplan-worker` per job and read only the stub it filled.
- Let the checker verbs decide whether a wave ended, and end each wait with one `DECISION NEEDED:` line.
- Build the approval brief from run files and show it with the plan code.
- After the approver's recorded line, write the approved rows with `apply --approved` and read each back.
- Print the result block last on every stop except a usage stop and a wait.

## Will Not Do

- Write to GitHub outside `apply --approved`, write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names; a Status of `Backlog` counts as not set), or write to ClickUp or any other board.
- Run an Orca command, a git write or a pull request command.
- Edit a worker's stub, a script or the team file.
- Approve a plan or answer a wait in the person's place, or set `Approved` other than through `apply --approved`.
- Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill: the ClickUp skill comes from the config field `clickup_skill`.
- Run as a worker.
