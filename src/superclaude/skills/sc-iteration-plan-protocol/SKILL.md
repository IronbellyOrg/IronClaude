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

This skill plans the next iteration of a team from its GitHub issues. Five actors take part in one run: this session, which runs the driver, starts the workers and talks to the person; the driver (`scripts/iterplan.py`), which does every mechanical step and every check; the `iterplan-worker` agents, each of which fills one stub file with a judgment (a card, a theme grouping, a link report or a review report); one fresh reviewer on the shared review engine (`superclaude review`); and the approver, whose exact line lets the board write happen. A run leaves a run folder behind (the record, the plan files, the review ledgers, `approval-brief.md`, the apply journal and the result block) and, after the approver's line, the approved rows on the board and the issues. A person runs it, or a coordinator on the person's recorded authorization. It never starts as a worker, never writes to GitHub outside wave 11, never writes over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names), never approves for the person, and never writes to ClickUp or any other board.

The command (`~/.claude/commands/sc/iteration-plan.md`; the project `.claude/commands/sc/iteration-plan.md` copy serves a dev checkout) loads this skill first. This file holds what the session must know at every wave; the rest is in a ref, read only when its wave starts.

`<skill base>` is the directory that holds this file (`~/.claude/skills/sc-iteration-plan-protocol/`, or the project `.claude/skills/sc-iteration-plan-protocol/` copy). Read from the installed copy first.

## Inputs

The command forms and the first driver call of each. A driver call is always `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> ...`.

| Command form | First driver call | Detail |
|---|---|---|
| `/sc:iteration-plan [--config <path>] [--iteration "<title>"]` | `intake [--config <path>] [--iteration "<title>"]`: it makes the run folder | `refs/intake.md` |
| `--resume <run-id>` | find the run folder (`<run root>/<run-id>`, the default run root `~/.local/state/superclaude/iteration-plan/runs` when the team file names none; `--config` is refused with `--resume`), then `status --run <run dir>`: it prints where the run resumes | `refs/intake.md`, then the ref of that wave |
| `--resume <run-id> --take-over` | `worker --take-over --run <run dir>`: puts the unfinished jobs back to their stubs and moves the run lock to this session | `refs/cards.md` |
| `--resume <run-id> --amend-config` | `intake --run <run dir> --amend`: takes in an edited team file | `refs/intake.md` |
| `--status <run-id>` | `status --run <run dir>` (the run folder is found as for `--resume`) | `refs/return-contract.md` |
| `--resume <run-id> --refresh` | not built in this version | `refs/refresh.md` |

| Term | Meaning |
|---|---|
| `<run dir>` | The absolute path of the run folder, with `~` already expanded: the worker guard refuses any path that starts with `~`, so a worker prompt that names one has every worker refused. The folder is `<run root>/<run-id>`, where the run root is the `run_root` of the team file the run was started with, or the default run root `~/.local/state/superclaude/iteration-plan/runs` (`DEFAULT_RUN_ROOT` of the config loader) when the file names none. Every built verb that has a run prints this folder as `dir=<absolute path>`; a verb that is not built in this version prints only a `message=` value (a path with a space, a quote or an equals sign is printed in double quotes), so a worker prompt never has to build the path. This skill states no way to find, from a run id alone, a run that was started with a team file whose `run_root` differs from the default team file's. |
| `<run-id>` | The name of the run folder: the `run=` value of a built verb's line (the `apply --approved` line uses `run=` for a count of rows; the name is also the last part of `dir=`). The command takes it after `--resume` and `--status`; the driver takes the folder in `--run`. |
| `--session <id>` | The id of this session: the value given, else the environment variable `ITERPLAN_SESSION`, else the word `session`. It names the holder of the run lock; it is not the run id. |
| `<checkout>` | The git checkout this session works in. `--root <checkout>` tells the driver where to look for the project copy of the agent (in a checkout of this project also the shipped copy); a project copy is used only if it is byte-identical to the user-level copy or to the shipped copy, and any other project copy stops the wave with `E-ITER-WORKER-STALLED`; the guard is always the one in the user's own hooks folder. It defaults to the current folder. |

## Rules

- A person runs this skill, or a coordinator on the person's recorded authorization. The command file tells the session to stop with `E-ITER-NOT-A-PERSON-SESSION` and print no block when it is started as a worker; the driver does not check this. There is no `--unattended` mode.
- Run every step as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> --session <id>`. A verb prints one line `ITERPLAN <verb> <status> key=value ...` (a wait adds its `DECISION NEEDED:` line, and `status` adds the result block) and exits 0 (done), 1 (a check failed or a write did not read back: fix the input, rerun), 2 (usage, config or run-folder error, or a verb or flag that is not built in this version), 3 (a GitHub read failed), 4 (refused by a guard) or 5 (needs a person).
- Scripts decide; workers only judge. `Task` starts the `iterplan-worker` agent and nothing else. Each worker fills the stub file the driver wrote with `Edit`; the next stage reads only that file, never the worker's reply.
- Start a worker with the `Task` tool: `subagent_type: iterplan-worker`, no `model` parameter, and the one-line prompt `Read <run dir>/prompts/<worker id>.md` (`<run dir>` as the absolute path). Start all the workers of a wave together. Never fill a stub yourself and never use a worker's reply as its result.
- A job the end check of the wave rejects gets one replacement worker; a second failure of the same stub stops the run with `E-ITER-WORKER-STALLED`.
- Every run file the session writes starts as a stub (first line `Status: incomplete`); only a checker verb flips it to `Status: complete` (and `status --final` flips `record.md`).
- A ruling is appended with `ruling add` (never edited), and each rule that needs the approver carries the approver's own words. Approval is `ruling approve` with the exact approval line, `--at`, `--by` and `--channel` (and `--relayed-by` for a relay); it refuses a plan that a later live read or ruling made stale, a missing or old brief, and a plan review that has not passed (`refs/approve.md`).
- This version writes the run folder and, only in wave 11 (`apply --approved`), the approved board and issue rows; a value already set is never overwritten, except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names, and `Approved` is written only by the guarded function and only from the approver's account.
- The skill makes no Orca call, names no person, repository, organization or branch, and fixes no other skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`.
- Resume with `--resume <run-id>`: waves 0 to 7, 10 and 11 record input and output hashes in receipts (waves 8 and 12 end by their record line, wave 9 by the review ledger, wave 13 by `record.md` and `result.md`), and the run continues at the first unfinished or stale wave. `status --final` releases the run lock, and the verbs that work on the plan need it (`status` does not), so a run closed with `--final` is not resumed.

## Files of this skill

Every file of the first build, grouped, with what uses it. A test compares this table with the folder in both directions: a file on disk that is not named here, or named here and missing, fails it. Paths are relative to `<skill base>`.

| Path (skill-relative) | Loaded or used |
|---|---|
| `SKILL.md` | this file, loaded first |
| `refs/intake.md` `refs/snapshot.md` `refs/cards.md` `refs/themes.md` `refs/dependencies.md` `refs/links.md` `refs/select.md` `refs/assign.md` `refs/map.md` | waves 0 to 7, each read only when its wave starts |
| `refs/review.md` `refs/approve.md` `refs/return-contract.md` | the review loop of waves 4 and 9, wave 10, wave 13 |
| `refs/apply.md` | wave 11, built: the board write, the journal states, the count rule and the ready check |
| `refs/handoffs.md` `refs/publish.md` `refs/refresh.md` | waves 8, 12 and R: scaffolding, not built in this version |
| `scripts/iterplan.py` | the one driver, a verb per mechanical step |
| `scripts/lib/__init__.py` `scripts/lib/config.py` `scripts/lib/keys.py` `scripts/lib/gh.py` `scripts/lib/state.py` `scripts/lib/tables.py` | config loader, keys, the read-only `gh` wrapper, the run folder and its state, TSV files |
| `scripts/lib/rulings.py` `scripts/lib/branches.py` `scripts/lib/render.py` `scripts/lib/workers.py` | rulings, branch roles, owner-facing text, worker preflight and wave-end check |
| `scripts/lib/intake.py` `scripts/lib/snapshot.py` `scripts/lib/cards.py` `scripts/lib/themes.py` `scripts/lib/links.py` | waves 0 to 4 |
| `scripts/lib/selection.py` `scripts/lib/assignment.py` `scripts/lib/workmap.py` `scripts/lib/mapcheck.py` `scripts/lib/planrecord.py` | waves 5 to 7 |
| `scripts/lib/qa.py` `scripts/lib/review.py` | the review rounds and the ledger gate of waves 4 and 9 |
| `scripts/lib/live.py` `scripts/lib/writeplan.py` `scripts/lib/brief.py` `scripts/lib/closeout.py` | wave 10 and wave 13 |
| `scripts/lib/journal.py` `scripts/lib/apply.py` `scripts/lib/readycheck.py` | wave 11: the action journal (the only writer of `apply-journal.tsv`), `apply` with its checks and rows, and the read-only `ready-check` |
| `data/vocabulary.json` `data/thresholds.json` `data/tsv-schemas.json` `data/qa-reads.json` `data/release-pieces.json` | the closed lists, numbers, table columns, live reads per review target and release vocabularies the scripts read |
| `data/error-codes.json` | the 38 error codes |
| `templates/record.md` `templates/card-file.md` `templates/buckets.md` `templates/links-report.md` `templates/qa-report.md` | class A: stub-first run files that a worker or the session fills in place (wave 0, 2, 3, 4, 4 and 9) |
| `templates/prompts/prompt-card.md` `templates/prompts/prompt-merge.md` `templates/prompts/prompt-links.md` `templates/prompts/prompt-qa.md` | class P: worker prompts the driver fills first (`@@NAME@@`) |
| `templates/prompts/qa-checks/links.txt` `templates/prompts/qa-checks/plan.txt` | the check lists of the two review targets, one check per line |
| `templates/build/plan-record.md` `templates/build/overview.md` `templates/build/fixmap.md` | class B, built whole: the plan record and overviews (wave 7), the fix map (waves 4 and 9) |
| `templates/build/approval-brief.md` `templates/build/result.md` `templates/build/status.md` | class B: the brief (wave 10), the result block and the status report (wave 13) |
| `templates/team.example.json` | the shipped example team file; refused as it stands |

Run files of wave 11 (in the run folder, not in this skill), each with its one writer verb: `apply-dry.md` (`apply` without `--approved`), `apply-journal.tsv` (`apply --approved`, through `scripts/lib/journal.py` only), `apply-log.md` and `restricted-writes.md` (`apply --approved`), `ready-check.md` (`ready-check`).

## Waves

Run the waves in order. Read each ref only when the session reaches that wave.

| Wave | Name | Ref | Ends when | Gate |
|---|---|---|---|---|
| 0 | Intake | `refs/intake.md` | config valid, auth passed, repositories read, roles resolved, record stub made, review engine present | G1 |
| 1 | Snapshot and state of work | `refs/snapshot.md` | `pull` ended ok with the snapshot equal to a second live count, and the keys, carry-over and ongoing files exist | none |
| 2 | Cards | `refs/cards.md` | every card passes `check cards` and is quiet | G2 |
| 3 | Themes and dependencies | `refs/themes.md`, `refs/dependencies.md` | every issue in one theme, every theme in one feature, no cycle | G3 |
| 4 | Cross-issue analysis | `refs/links.md` | `no-pairs` with no slices file, or `check links` and `apply links` ended ok, `apply links --dry-run` changes no file, and the links review ledger passes | G4, G5 |
| 5 | Selection | `refs/select.md` | `select` ended ok (its accounting held) and `plan/selection.tsv` exists | G6 |
| 6 | Assignment | `refs/assign.md` | `assign` ended ok (one owner per story; an owner whose access cannot be verified still passes) and `plan/assignment.tsv` exists | G7 |
| 7 | Work map and self-check | `refs/map.md` | lanes and tasks built, `check map` passes | G8 |
| 8 | Handoffs | `refs/handoffs.md` | not built in this version | G9 |
| 9 | Independent review | `refs/review.md` | the plan ledger's last verdict is PASS, no `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved, and the plan is unchanged since that round (deferred Decision rows count as accepted at the cap) | G10 |
| 10 | Live check and approval | `refs/approve.md` | `approvals.tsv` holds a row with the current plan hash | G11, G12 |
| 11 | Apply to the board | `refs/apply.md` | the newest `apply --approved` ended ok for an approval of the current plan hash, every row not dropped by `without` or switched off in the config has a journal state and none ends in `intent`, `failed` or `drift`, `ready-check` ended ok and its file is newer than the journal, and the write plan is not stale | G13 |
| 12 | Publish brief and messages | `refs/publish.md` | not built in this version | G14 |
| 13 | Close and return | `refs/return-contract.md` | `record.md` starts with `Status: complete` and `result.md` exists | none |
| R | Refresh | `refs/refresh.md` | not built in this version | none |

An unbuilt wave ends when `record.md` holds its one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial`.

## The four waits

A wait prints no result block. A verb that needs a person exits 5 and prints one line that starts exactly `DECISION NEEDED:` followed by the question; end the message with that line unchanged. Nothing else waits on a person.

- Branch role (wave 0): a repository and role that resolved nowhere. DECISION NEEDED: the line names the repository and the role.
- Review cap: `prepare qa` (waves 4 and 9) raises it when the ledger holds three rounds or its last decision is ESCALATE; `brief` and `ruling approve` raise it while a `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved. DECISION NEEDED: the line names the blocking rows still open, or says none is open; a row of those four kinds is fixed, never accepted.
- Approval (wave 10): the brief is shown. DECISION NEEDED: the line gives the exact approval line to send.
- Publication hand-off (wave 12): not built in this version; once built it ends with its own `DECISION NEEDED:` line.

## Return contract

The `status` verb prints one block last, once, for `status --final` and for `status --stop <code>`; a verb that stops prints only its `ITERPLAN` line. The block has the root key `iteration_plan_return` with nine keys (`run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`). `outcome` is `complete`, `partial` or `stopped`. The form and the rules are in `refs/return-contract.md`. `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and the two waits (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) print no block.

## Error handling

Exit codes, shared by every verb: 0 done, 1 a check failed (fix the input and rerun), 2 usage or config error, 3 a GitHub read failed, 4 refused by a guard, 5 needs a person (a wait). In the table, "none" means the command stops and prints no result block. The same rows are in `data/error-codes.json`, and a test compares the two in both directions.

| Code | Wave | When | Effect | Exit |
|---|---|---|---|---|
| `E-ITER-NOT-A-PERSON-SESSION` | before 0 | the command is started as a worker | the command stops; no result block | none |
| `E-ITER-RUN-NOT-FOUND` | before 0 | a run id names no run folder | usage stop | 2 |
| `E-ITER-USAGE` | any | a usage error: an unknown verb, a missing or unknown flag, or a bad flag value | usage stop; no result block | 2 |
| `E-ITER-CONFIG-MISSING` | 0 | the team file or a pointer target does not exist | stop | 2 |
| `E-ITER-CONFIG-INVALID` | 0 | the team file breaks a rule; the key path is named | stop | 2 |
| `E-ITER-GH-AUTH` | 0 | gh is not signed in or lacks a scope | stop | 4 |
| `E-ITER-WRITER` | 0, 11 | the gh login is not the configured writer | stop | 4 |
| `E-ITER-REPO-REFUSED` | 0, 11 | a repository is not one the config names, or at wave 11 the configured Project is not the one intake recorded | stop | 4 |
| `E-ITER-REPO-UNREADABLE` | 0 | a configured repository cannot be read | stop | 3 |
| `E-ITER-REPO-RENAMED` | 0, 10, 11 | a repository's node id no longer matches its name | stop | 4 |
| `E-ITER-PROJECT-FIELD` | 0 | a Project field or option the config names is missing | stop | 2 |
| `E-ITER-NO-ITERATION` | 0 | no Iteration can be picked | stop | 2 |
| `E-ITER-ROLE-UNRESOLVED` | 0 | a branch role has no identity file entry and no ruling | wait for the approver (branch-role ruling) | 5 |
| `E-ITER-NO-REVIEW-ENGINE` | 0 | superclaude review merge, ledger or fixcheck is not available | stop before any worker starts | 2 |
| `E-ITER-RUN-LOCKED` | any | another session holds the run lock | stop | 4 |
| `E-ITER-GH-READ` | any | a GitHub read failed three times | stop | 3 |
| `E-ITER-RULING-INVALID` | any | a ruling breaks its rule; 4 when the approver quote is missing | stop | 2 |
| `E-ITER-SNAPSHOT-COUNT` | 1 | the second live count does not match the snapshot | check failed | 1 |
| `E-ITER-OVERWRITE-REFUSED` | 1-4, 9, R | a run file was changed outside its one writer, or an installed file hash changed | stop | 4 |
| `E-ITER-WORKER-STALLED` | 2-4, 9, R | a replacement worker also failed, or the guard preflight refused | stop | 4 |
| `E-ITER-CYCLE` | 3 | the dependency graph has a cycle | not a stop; fix the input and rerun | 1 |
| `E-ITER-THEME-TOO-LARGE` | 3 | a theme exceeds the size limit | not a stop; fix the input and rerun | 1 |
| `E-ITER-REVIEW-CAP` | 4, 9, R, 10-12 | the ledger holds 3 rounds or ended ESCALATE (`prepare qa`), or a safety, data-loss, missing-requirement or unreadable row is unresolved (`brief`, `ruling approve`, `apply --approved`) | wait for the approver | 5 |
| `E-ITER-NO-OWNER` | 6 | a story has no candidate | not a stop; fix the input and rerun | 1 |
| `E-ITER-ROUTE-MISSING` | 7, 8 | a handoff needs a route and has none | not a stop; fix the input and rerun | 1 |
| `E-ITER-HAND-EDIT` | 8 | a hand edit inside a fenced body | stop | 4 |
| `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | a published copy could not be read to verify hand edits | stop | 3 |
| `E-ITER-LIVE-DRIFT` | 10, 11 | a live value differs from the plan | not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT) | 1 |
| `E-ITER-LIVE-STALE` | 10, 11 | the live read or apply-plan.tsv is older than the last build or ruling, or at wave 11 the newest live read is not later than the approval | stop | 4 |
| `E-ITER-REVIEW-STALE` | 10 | the review hashes differ from the current plan hash | stop | 4 |
| `E-ITER-NOT-APPROVER` | 10 | the person recording the approval is not the approver | stop | 4 |
| `E-ITER-APPROVAL-REFUSED` | 10 | the approval line is not the exact line | stop | 4 |
| `E-ITER-APPROVAL-STALE` | 10-12 | the approval no longer matches the plan hash | stop | 4 |
| `E-ITER-NOT-APPROVED` | 11 | no approval row is recorded under the id given to `apply --approved` | stop | 4 |
| `E-ITER-KIND-NOT-APPROVED` | 11 | the plan holds a write kind this version does not run (a blocked-by kind) | stop | 4 |
| `E-ITER-WRITE-FAILED` | 11 | a write, a read-back or the count rule failed, or the guard refused `approved` | not a stop; outcome partial | 1 |
| `E-ITER-WRITE-DRIFT` | 11 | a value changed since planning, or the read-back shows another value | not a stop; outcome partial | 1 |
| `E-ITER-WATCH-NOT-READY` | 11 | ready-check lists a story this run approved that the watcher would skip | not a stop; outcome partial | 1 |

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
