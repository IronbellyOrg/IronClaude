---
name: sc:iteration-plan-protocol
description: "Behavioral protocol for /sc:iteration-plan: plans the next iteration of a team from its GitHub issues. The driver script does every mechanical step, fixed-prompt workers write judgment cards, and a fresh reviewer checks the plan against live GitHub. This version runs waves 0 to 7, the plan review, the live check, the approval brief, the board write (`apply --approved`, then `ready-check`) and the close; it writes to GitHub only after the approver's exact line is recorded."
allowed-tools: Read, Write, Edit, Bash, Task, Skill
---

<!-- Extended metadata (for documentation, not parsed):
category: workflow
complexity: advanced
mcp-servers: []
-->

# /sc:iteration-plan protocol

The command (`~/.claude/commands/sc/iteration-plan.md`; the project `.claude/commands/sc/iteration-plan.md` copy serves a dev checkout) loads this skill first. This file is a router: it holds the rules, the wave table, the waits, the error code names and the result block. Everything else is in a ref, read only when its wave starts. The list of every file is in `refs/files.md`.

`<skill base>` is the directory that holds this file (`~/.claude/skills/sc-iteration-plan-protocol/`, or the project `.claude/skills/sc-iteration-plan-protocol/` copy). Read from the installed copy first.

## Rules

- A person runs this skill, or a coordinator on the person's recorded authorization. Started as a worker it stops with `E-ITER-NOT-A-PERSON-SESSION` and prints no block. There is no `--unattended` mode.
- Run every step as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> --session <id>`. A verb prints one line `ITERPLAN <verb> <status> key=value ...` and exits 0 (done), 1 (a check failed: fix the input, rerun), 2 (usage or config), 3 (a GitHub read failed), 4 (refused by a guard) or 5 (needs a person).
- Scripts decide; workers only judge. `Task` starts the `iterplan-worker` agent and nothing else. Each worker fills the stub file the driver wrote with `Edit`; the next stage reads only that file, never the worker's reply.
- Every run file the session writes starts as a stub (first line `Status: incomplete`); only a checker verb flips it to `Status: complete`.
- A ruling is appended with `ruling add` (never edited), and each rule that needs the approver carries the approver's own words. Approval is `ruling approve` with the exact approval line.
- This version writes the run folder and, only in wave 11 (`apply --approved`), the approved board and issue rows; a value already set is never overwritten, except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names, and `Approved` is written only by the guarded function and only from the approver's account.
- The skill makes no Orca call, names no person, repository, organization or branch, and fixes no other skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`.
- Resume with `--resume <run-id>`: every wave records input and output hashes, and the run continues at the first unfinished or stale wave.

## Waves

Run the waves in order. Read each ref only when the session reaches that wave.

| Wave | Name | Ref | Ends when | Gate |
|---|---|---|---|---|
| 0 | Intake | `refs/intake.md` | config valid, auth passed, repositories read, roles resolved, record stub made, review engine present | G1 |
| 1 | Snapshot and state of work | `refs/snapshot.md` | snapshot equals a second live count; carry-over, ongoing and keys files complete | none |
| 2 | Cards | `refs/cards.md` | every card passes `check cards` and is quiet | G2 |
| 3 | Themes and dependencies | `refs/themes.md`, `refs/dependencies.md` | every issue in one theme, every theme in one feature, no cycle | G3 |
| 4 | Cross-issue analysis | `refs/links.md` | `no-pairs`, or every slice passes and the links ledger holds PASS | G4, G5 |
| 5 | Selection | `refs/select.md` | in plus out equals all issues, no closed issue is in | G6 |
| 6 | Assignment | `refs/assign.md` | one owner with access per story | G7 |
| 7 | Work map and self-check | `refs/map.md` | lanes and tasks built, `check map` passes | G8 |
| 8 | Handoffs | `refs/handoffs.md` | not built in this version | G9 |
| 9 | Independent review | `refs/review.md` | the plan ledger holds PASS with no deferred row, or the cap wait is answered | G10 |
| 10 | Live check and approval | `refs/approve.md` | an approval line carries the current plan hash | G11, G12 |
| 11 | Apply to the board | `refs/apply.md` | every row journaled and read back, the counts add up, `ready-check` lists no story the watcher would skip | G13 |
| 12 | Publish brief and messages | `refs/publish.md` | not built in this version | G14 |
| 13 | Close and return | `refs/return-contract.md` | record says `Status: complete` and the result block is printed | none |
| R | Refresh | `refs/refresh.md` | not built in this version | none |

An unbuilt wave ends when `record.md` holds its one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial`.

## The four waits

A wait prints no result block. A verb that needs a person exits 5 and prints one line that starts exactly `DECISION NEEDED:` followed by the question; end the message with that line unchanged. Nothing else waits on a person.

- Branch role (wave 0): a repository and role that resolved nowhere. DECISION NEEDED: the line names the repository and the role.
- Review cap (waves 4 and 9): ledger rows still block after three rounds. DECISION NEEDED: the line names the rows and the choices.
- Approval (wave 10): the brief is shown. DECISION NEEDED: the line gives the exact approval line to send.
- Publication hand-off (wave 12): not built in this version; once built it ends with its own `DECISION NEEDED:` line.

## Error codes

Names only; the table (wave, when, effect, exit) is in `refs/errors.md` and `data/error-codes.json`.

E-ITER-NOT-A-PERSON-SESSION E-ITER-RUN-NOT-FOUND E-ITER-CONFIG-MISSING E-ITER-CONFIG-INVALID E-ITER-GH-AUTH E-ITER-WRITER
E-ITER-REPO-REFUSED E-ITER-REPO-UNREADABLE E-ITER-REPO-RENAMED E-ITER-PROJECT-FIELD E-ITER-NO-ITERATION E-ITER-ROLE-UNRESOLVED
E-ITER-NO-REVIEW-ENGINE E-ITER-RUN-LOCKED E-ITER-GH-READ E-ITER-RULING-INVALID E-ITER-SNAPSHOT-COUNT E-ITER-OVERWRITE-REFUSED
E-ITER-WORKER-STALLED E-ITER-CYCLE E-ITER-THEME-TOO-LARGE E-ITER-REVIEW-CAP E-ITER-NO-OWNER E-ITER-ROUTE-MISSING
E-ITER-HAND-EDIT E-ITER-HAND-EDIT-UNVERIFIED E-ITER-LIVE-DRIFT E-ITER-LIVE-STALE E-ITER-REVIEW-STALE E-ITER-NOT-APPROVER
E-ITER-APPROVAL-REFUSED E-ITER-APPROVAL-STALE E-ITER-NOT-APPROVED E-ITER-KIND-NOT-APPROVED E-ITER-WRITE-FAILED E-ITER-WRITE-DRIFT
E-ITER-WATCH-NOT-READY

## Result block

Every stop, and `status --final`, prints one block last, once: the root key `iteration_plan_return` with nine keys (`run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`). `outcome` is `complete`, `partial` or `stopped`. The form and the rules are in `refs/return-contract.md`. A usage stop and `E-ITER-NOT-A-PERSON-SESSION` print none.

## Will Do

- Read the team file and live GitHub, and record every fact in the run folder.
- Start one `iterplan-worker` per job and read only the stub it filled.
- Let the checker verbs, not the session, decide whether a wave ended.
- Record every person's ruling as an appended row with their own words.
- Build the approval brief from run files and show it with the plan code.
- After a yes, write the approved rows with `apply --approved`, read each back, and run `ready-check` to see that the watcher would start every approved story.
- End each wait with one `DECISION NEEDED:` line.
- Print the result block last on every stop.

## Will Not Do

- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names), or write to ClickUp or any other board.
- Run an Orca command, a git write or a pull request command.
- Edit a worker's stub, a script, a hook or the team file.
- Approve a plan, set `Approved` or answer a wait in the person's place.
- Start a worker for a wave whose preflight refused.
- Name a person, repository, organization or branch in any file of the skill.
- Run as a worker or read another session's run.
