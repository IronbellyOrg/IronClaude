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

This skill plans the next iteration of a team from its GitHub issues. Five actors take part in one run: this session, which runs the driver, starts the workers and talks to the person; the driver (`scripts/iterplan.py`), which does every mechanical step and every check; the `iterplan-worker` agents, each of which fills one stub file with a judgment (a card, a theme grouping, a link report or a review report); one fresh reviewer on the shared review engine (`superclaude review`); and the approver, whose exact line lets the board write happen. A run leaves a run folder behind (the record, the plan files, the review ledgers, `approval-brief.md`, the apply journal and the result block) and, after the approver's line, the approved rows on the board and the issues.

The command (`~/.claude/commands/sc/iteration-plan.md`; the project `.claude/commands/sc/iteration-plan.md` copy serves a dev checkout) loads this skill first. This file holds what the session must know at every wave; the rest is in a ref, read only when its wave starts. The driver and `data/` decide every rule: when a ref and the driver disagree, the driver is right.

`<skill base>` is the directory that holds this file (`~/.claude/skills/sc-iteration-plan-protocol/`, or the project `.claude/skills/sc-iteration-plan-protocol/` copy). Read from the installed copy first.

## Inputs

A driver call is always `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> ...`.

| Command form | First driver call | Detail |
|---|---|---|
| `/sc:iteration-plan [--config <path>] [--iteration "<title>"]` | `intake [--config <path>] [--iteration "<title>"]`, which makes the run folder | `refs/intake.md` |
| `--resume <run-id>` | find the run folder, then `status --run <run dir>`; the status report it writes says where the run resumes | `refs/intake.md` |
| `--resume <run-id> --take-over` | `worker --take-over --run <run dir>`, which also abandons every worker still started and puts its stub back to what the driver wrote | `refs/cards.md` |
| `--resume <run-id> --amend-config` | `intake --run <run dir> --amend` | `refs/intake.md` |
| `--status <run-id>` | `status --run <run dir>` | `refs/return-contract.md` |

| Term | Meaning |
|---|---|
| `<run dir>` | The absolute path of the run folder, `~` already expanded (the worker guard refuses a path that starts with `~`). A verb that has opened a run prints it as `dir=`. |
| `<run-id>` | The name of the run folder, the `run=` value of a verb's line. |
| `<checkout>` | The git checkout this session works in; `--root <checkout>` is where the driver looks for the worker agent copy. It defaults to the current folder. |
| `--session <id>` | The id of this session; it names the holder of the run lock. |

## Rules

- A person runs this skill, or a coordinator on the person's recorded authorization. The command stops a session started as a worker. There is no `--unattended` mode.
- Run every step as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> --session <id>`. A verb prints one line `ITERPLAN <verb> <status> key=value ...` and exits 0 when it is done, 1 when a check failed or a file is still waiting out its quiet time (`waiting`: call the verb again later when `why=changing` or a worker flipped the status itself; with `why=deadline` the worker wrote nothing and must be replaced), and 5 when it needs a person (a wait: it adds one line that starts exactly `DECISION NEEDED:`, and the message ends with that line unchanged; the refs of waves 0, 4, 9, 10 and 11 name the waits); the exit code of an error code is in `data/error-codes.json`.
- Scripts decide; workers only judge. `Task` starts the `iterplan-worker` agent and nothing else. Each worker fills the stub file the driver wrote with `Edit`; the next stage reads only that file, never the worker's reply.
- Start a worker with `subagent_type: iterplan-worker`, no `model` parameter, and the one-line prompt `Read <run dir>/prompts/<worker id>.md`. Start all the workers of a wave together. Never fill a stub yourself. A job the wave's end check rejects gets one replacement worker (`refs/cards.md`); a second failure of the same stub ends the call with `E-ITER-WORKER-STALLED`.
- Every run file that a worker fills in place starts as a stub (first line `Status: incomplete`); only a checker verb flips it to `Status: complete`.
- A ruling is appended with `ruling add` and never edited; a rule that needs the approver carries the approver's own words. Approval is `ruling approve` with the approver's exact line (`refs/approve.md`).
- Resume with `--resume <run-id>`: the run continues at the first unfinished or stale wave. `status --final` closes the run, so a closed run is not resumed.

## Files of this skill

Paths are relative to `<skill base>`.

| Path (skill-relative) | Loaded or used |
|---|---|
| `SKILL.md` | this file, loaded first |
| `refs/intake.md` `refs/snapshot.md` `refs/cards.md` `refs/themes.md` `refs/links.md` `refs/select.md` `refs/assign.md` `refs/map.md` | waves 0 to 7, each read only when its wave starts |
| `refs/review.md` `refs/approve.md` `refs/apply.md` `refs/return-contract.md` | the review loop of waves 4 and 9, waves 10, 11 and 13 |
| `scripts/iterplan.py` | the one driver, a verb per mechanical step |
| `scripts/lib/__init__.py` `scripts/lib/config.py` `scripts/lib/keys.py` `scripts/lib/gh.py` `scripts/lib/state.py` `scripts/lib/tables.py` | config loader, keys, the `gh` wrapper, the run folder and its state, TSV files |
| `scripts/lib/rulings.py` `scripts/lib/branches.py` `scripts/lib/render.py` `scripts/lib/workers.py` | rulings, branch roles, owner-facing text, worker preflight and wave-end check |
| `scripts/lib/intake.py` `scripts/lib/snapshot.py` `scripts/lib/cards.py` `scripts/lib/themes.py` `scripts/lib/links.py` | waves 0 to 4 |
| `scripts/lib/selection.py` `scripts/lib/assignment.py` `scripts/lib/workmap.py` `scripts/lib/mapcheck.py` `scripts/lib/planrecord.py` | waves 5 to 7 |
| `scripts/lib/qa.py` `scripts/lib/review.py` | the review rounds and the ledger gate of waves 4 and 9 |
| `scripts/lib/live.py` `scripts/lib/writeplan.py` `scripts/lib/brief.py` `scripts/lib/closeout.py` | waves 10 and 13 |
| `scripts/lib/journal.py` `scripts/lib/apply.py` `scripts/lib/readycheck.py` | wave 11: the action journal, `apply` and `ready-check` |
| `data/vocabulary.json` `data/thresholds.json` `data/tsv-schemas.json` `data/qa-reads.json` `data/release-pieces.json` | the closed lists, numbers, table columns, live reads per review target and release vocabularies the scripts read |
| `data/error-codes.json` | the error codes with their wave, cause, effect and exit, read by the driver |
| `templates/record.md` `templates/card-file.md` `templates/buckets.md` `templates/links-report.md` `templates/qa-report.md` | the run record and the stub-first files a worker fills in place |
| `templates/prompts/prompt-card.md` `templates/prompts/prompt-merge.md` `templates/prompts/prompt-links.md` `templates/prompts/prompt-qa.md` | worker prompts the driver fills first |
| `templates/prompts/qa-checks/links.txt` `templates/prompts/qa-checks/plan.txt` | the check lists of the two review targets |
| `templates/build/plan-record.md` `templates/build/overview.md` `templates/build/fixmap.md` `templates/build/approval-brief.md` `templates/build/result.md` `templates/build/status.md` | files the driver builds whole |
| `templates/team.example.json` | the shipped example team file; refused as it stands |

## Waves

Run the waves in order. Read each ref only when the session reaches that wave. A wave has ended when its checker verb says so; the session never decides that itself.

| Wave | Name | Ref |
|---|---|---|
| 0 | Intake | `refs/intake.md` |
| 1 | Snapshot and state of work | `refs/snapshot.md` |
| 2 | Cards | `refs/cards.md` |
| 3 | Themes and dependencies | `refs/themes.md` |
| 4 | Cross-issue analysis, with its link review | `refs/links.md`, `refs/review.md` |
| 5 | Selection | `refs/select.md` |
| 6 | Assignment | `refs/assign.md` |
| 7 | Work map and self-check | `refs/map.md` |
| 9 | Independent review of the plan | `refs/review.md` |
| 10 | Live check and approval | `refs/approve.md` |
| 11 | Apply to the board | `refs/apply.md` |
| 13 | Close and return | `refs/return-contract.md` |

`live` and `plan-writes` of wave 10 run before the wave 9 plan review, because the reviewed plan includes the write plan (`refs/approve.md`).

## Return contract

The `status` verb prints one block last, once, under the root key `iteration_plan_return` with nine keys (`run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`). `outcome` is `complete`, `partial` or `stopped`. A usage stop, a start as a worker and a wait print no block. The form and what each key means are in `refs/return-contract.md`.

## Error handling

The same codes, with their wave, cause, effect and exit, are in `data/error-codes.json`.

| Code | Scenario | Behavior |
|---|---|---|
| `E-ITER-NOT-A-PERSON-SESSION` | The command is started as a worker | The command stops and prints no block |
| `E-ITER-RUN-NOT-FOUND` | The run folder or a file a verb needs is missing, or a worker call is refused for its arguments | Stop |
| `E-ITER-USAGE` | A bad verb, flag or value (a key or table refusal prints it too) | Stop; no result block |
| `E-ITER-CONFIG-MISSING` | The team file does not exist | Stop |
| `E-ITER-CONFIG-INVALID` | The team file breaks a rule, or changed since the run was made and `intake --run` has no `--amend` | Stop |
| `E-ITER-GH-AUTH` | `gh` is not signed in | Stop |
| `E-ITER-WRITER` | The `gh` account is not the configured writer (a writer who is not the approver fails the `Approved` row of `apply` instead) | Stop |
| `E-ITER-REPO-REFUSED` | The `gh` wrapper refuses a call that is not a read or one of the closed writes, or a repository or Project the config does not name | Stop |
| `E-ITER-REPO-UNREADABLE` | A configured repository cannot be read | Stop |
| `E-ITER-REPO-RENAMED` | A repository's name or node id differs from the configured or recorded one | Stop |
| `E-ITER-PROJECT-FIELD` | The Project or its Iteration field does not resolve | Stop |
| `E-ITER-NO-ITERATION` | No Iteration can be picked | Stop |
| `E-ITER-ROLE-UNRESOLVED` | A branch role resolves nowhere | Wait for the approver (branch-role ruling) |
| `E-ITER-NO-REVIEW-ENGINE` | `superclaude review` is missing | Stop before any worker starts |
| `E-ITER-RUN-LOCKED` | Another session holds the run lock, the run has no lock, or the run folder name already exists | Stop |
| `E-ITER-GH-READ` | A GitHub read still failed after its retries | Stop; some reads are recorded as `unknown` instead |
| `E-ITER-RULING-INVALID` | A ruling breaks its rule | Stop |
| `E-ITER-SNAPSHOT-COUNT` | The snapshot count does not match, or a verb finds no snapshot | Check failed; run `pull` again |
| `E-ITER-OVERWRITE-REFUSED` | A run file changed outside its writer during a worker wave, a stub would be overwritten, or an installed file or the team file changed | Stop; a changed installed file, or a team file edit not taken in with `intake --run --amend`, marks the run stopped for good, so start a new run (reinstall first if a skill file changed) |
| `E-ITER-WORKER-STALLED` | A replacement worker also failed, the worker preflight refused, or no `HOME` is set | Stop |
| `E-ITER-CYCLE` | The dependency lines have a cycle | Not a stop; fix the input and rerun |
| `E-ITER-THEME-TOO-LARGE` | A theme holds more issues than the slice size | Not a stop; split it and rebuild |
| `E-ITER-REVIEW-CAP` | A review is at its cap, or a strict review row is unresolved | Wait for the approver |
| `E-ITER-NO-OWNER` | A story has no candidate owner | Not a stop; fix the input and rerun |
| `E-ITER-ROUTE-MISSING` | A handoff needs a route and has none | Not raised in this version |
| `E-ITER-HAND-EDIT` | A hand edit inside a fenced handoff body | Not raised in this version |
| `E-ITER-HAND-EDIT-UNVERIFIED` | A published copy could not be read to verify hand edits | Not raised in this version |
| `E-ITER-LIVE-DRIFT` | `live` finds a value that differs from the earlier read, or the newest read found drift that nothing has answered: only a rebuild of the map that changes the file (the same bytes do not, and neither does putting GitHub back to the value the plan was built on) or a ruling for a story of the drift answers it | Not a stop; rebuild from the wave the drift touches |
| `E-ITER-LIVE-STALE` | There is no live read, or the map or the rulings changed after it, or the newest read found drift that nothing has answered (a rebuild of the map that changes the file, or a ruling for a story of the drift, answers it), or the write plan is missing or no longer what `plan-writes` made | Stop; answer the drift with a rebuild of the map that changes the file, or a ruling for a story of the drift, then run `live` and `plan-writes` again |
| `E-ITER-REVIEW-STALE` | The plan review has not run, has not passed, or went stale | Stop |
| `E-ITER-NOT-APPROVER` | The person recording the approval is not the approver | Stop |
| `E-ITER-APPROVAL-REFUSED` | The approval line is not the exact line | Stop |
| `E-ITER-APPROVAL-STALE` | The approval or `approval-brief.md` no longer matches the plan | Stop; read the brief again |
| `E-ITER-NOT-APPROVED` | No approval row exists for the id given to `apply --approved` | Stop |
| `E-ITER-KIND-NOT-APPROVED` | The plan holds a write kind this version does not run | Not raised in this version |
| `E-ITER-WRITE-FAILED` | A write, a read-back or the count rule failed | Not a stop; the outcome is `partial` |
| `E-ITER-WRITE-DRIFT` | A value changed since planning | Not a stop; the outcome is `partial` |
| `E-ITER-WATCH-NOT-READY` | `ready-check` lists a story the watcher would skip | Not a stop; the outcome is `partial` |

## Will Do

- Read the team file and live GitHub, and record every fact in the run folder.
- Start one `iterplan-worker` per job and read only the stub it filled.
- Let the checker verbs, not the session, decide whether a wave ended.
- Record every ruling as an appended row, with the approver's own words where the rule needs the approver.
- Build the approval brief from run files and show it with the plan code.
- After the approver's recorded line, write the approved rows with `apply --approved`, read each back, and run `ready-check`.
- End each wait with one `DECISION NEEDED:` line.
- Print the result block last on every stop, except a usage stop, a start as a worker and a wait.

## Will Not Do

- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names; a Status of `Backlog` counts as not set), or write to ClickUp or any other board.
- Run an Orca command, a git write or a pull request command.
- Edit a worker's stub, a script, a hook or the team file.
- Approve a plan or answer a wait in the person's place, or set `Approved` other than through `apply --approved`.
- Start a worker for a wave whose preflight refused.
- Name a person, repository, organization or branch in any file of the skill, or fix the name of another skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill` (the config loader gives each field a default when it is absent).
- Run as a worker, or work on another session's run without `--take-over` (two sessions that give no `--session` share one lock; `--status` alone needs no run lock).
