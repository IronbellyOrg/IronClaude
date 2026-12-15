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

This skill plans the next iteration of a team from its GitHub issues. Five actors take part in one run: this session, which runs the driver, starts the workers and talks to the person; the driver (`scripts/iterplan.py`), which does every mechanical step and every check; the `iterplan-worker` agents, each of which fills one stub file with a judgment (a card, a theme grouping, a link report or a review report); one fresh reviewer on the shared review engine (`superclaude review`); and the approver, whose exact line lets the board write happen. A run leaves a run folder behind (the record, the plan files, the review ledgers, `approval-brief.md`, the apply journal and the result block) and, after the approver's line, the approved rows on the board and the issues. A person runs it, or a coordinator on the person's recorded authorization. It never starts as a worker, never writes to GitHub outside wave 11, never writes over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names; a Status of `Backlog` counts as not set), never approves for the person, and never writes to ClickUp or any other board.

The command (`~/.claude/commands/sc/iteration-plan.md`; the project `.claude/commands/sc/iteration-plan.md` copy serves a dev checkout) loads this skill first. This file holds what the session must know at every wave; the rest is in a ref, read only when its wave starts.

`<skill base>` is the directory that holds this file (`~/.claude/skills/sc-iteration-plan-protocol/`, or the project `.claude/skills/sc-iteration-plan-protocol/` copy). Read from the installed copy first.

## Inputs

The command forms and the first driver call of each. A driver call is always `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> ...`.

| Command form | First driver call | Detail |
|---|---|---|
| `/sc:iteration-plan [--config <path>] [--iteration "<title>"]` | `intake [--config <path>] [--iteration "<title>"]`: it makes the run folder | `refs/intake.md` |
| `--resume <run-id>` | find the run folder (`<run root>/<run-id>`, the default run root `~/.local/state/superclaude/iteration-plan/runs` when the team file names none; `--config` is refused with `--resume`), then `status --run <run dir>`: its result line carries `wave=` and `next=`, and the status report `status/<stamp>.md` it writes says where the run resumes | `refs/intake.md`, then the ref of that wave |
| `--resume <run-id> --take-over` | `worker --take-over --run <run dir>`: moves the run lock to this session and puts the unfinished jobs back to their stubs when the wave backup holds them (with no `HOME` set the call stops with `E-ITER-WORKER-STALLED` after moving the lock) | `refs/cards.md` |
| `--resume <run-id> --amend-config` | `intake --run <run dir> --amend`: takes in an edited team file | `refs/intake.md` |
| `--status <run-id>` | `status --run <run dir>` (the run folder is found as for `--resume`) | `refs/return-contract.md` |
| `--resume <run-id> --refresh` | not built in this version | `refs/refresh.md` |

| Term | Meaning |
|---|---|
| `<run dir>` | The absolute path of the run folder, with `~` already expanded: the worker guard refuses any path that starts with `~`, so a worker prompt that names one has every worker refused. The folder is `<run root>/<run-id>`, where the run root is the `run_root` of the team file the run was started with, or the default run root `~/.local/state/superclaude/iteration-plan/runs` (`DEFAULT_RUN_ROOT` of the config loader) when the file names none. Every built verb that has a run prints this folder as `dir=<absolute path>`; a verb that is not built in this version and has no handler (`prepare place`, `build handoffs`, `check handoffs`, `publish-prep`, `prs`) prints only a `message=` value (a path with a space, a quote or an equals sign is printed in double quotes), and the not-built forms of built verbs (`pull --refresh`, `pairs --new`, and `--target handoffs` or `--target refresh` of `prepare qa` and `check qa`) print `run=` and `dir=` after it, so a worker prompt never has to build the path. This skill states no way to find, from a run id alone, a run that was started with a team file whose `run_root` differs from the default team file's. |
| `<run-id>` | The name of the run folder: the `run=` value of a built verb's line (the `apply --approved` line uses `run=` for a count of rows; the name is also the last part of `dir=`). The command takes it after `--resume` and `--status`; the driver takes the folder in `--run`. |
| `--session <id>` | The id of this session: the value given, else the environment variable `ITERPLAN_SESSION`, else the word `session`. It names the holder of the run lock; it is not the run id. |
| `<checkout>` | The git checkout this session works in. `--root <checkout>` tells the driver where to look for the project copy of the agent (in a checkout of this project also the shipped copy); a project copy is used only if it is byte-identical to the user-level copy or to the shipped copy, and any other project copy stops the wave with `E-ITER-WORKER-STALLED` (`refs/cards.md` lists every cause of that stop); the guard is always the one in the user's own hooks folder. It defaults to the current folder. |

## Rules

- A person runs this skill, or a coordinator on the person's recorded authorization. The command file tells the session to stop with `E-ITER-NOT-A-PERSON-SESSION` and print no block when it is started as a worker; the driver does not check this. There is no `--unattended` mode.
- Run every step as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> --session <id>`. A verb prints one line `ITERPLAN <verb> <status> key=value ...` (a wait adds its `DECISION NEEDED:` line, `status` adds the result block, and `ruling list` prints one row per ruling before it) and exits 0 (done), 1 (a check failed or a write did not read back: fix the input, rerun), 2 (usage, config or run-folder error, or a verb or flag that is not built in this version), 3 (a GitHub read failed), 4 (refused by a guard) or 5 (needs a person).
- Scripts decide; workers only judge. `Task` starts the `iterplan-worker` agent and nothing else. Each worker fills the stub file the driver wrote with `Edit`; the next stage reads only that file, never the worker's reply.
- Start a worker with the `Task` tool: `subagent_type: iterplan-worker`, no `model` parameter, and the one-line prompt `Read <run dir>/prompts/<worker id>.md` (`<run dir>` as the absolute path). Start all the workers of a wave together. Never fill a stub yourself and never use a worker's reply as its result.
- A job the end check of the wave rejects gets one replacement worker; a second failure of the same stub stops the run with `E-ITER-WORKER-STALLED`.
- Every run file that a worker or the session fills in place starts as a stub (first line `Status: incomplete`); only a checker verb flips it to `Status: complete` (and `status --final` flips `record.md`). The files the driver builds whole (the plan record, overviews, `approval-brief.md`, `result.md`, the status reports, the apply files) carry no such line.
- A ruling is appended with `ruling add` (never edited), and each rule that needs the approver carries the approver's own words. Approval is `ruling approve` with the exact approval line, `--at`, `--by` and `--channel` (and `--relayed-by` for a relay); it refuses a person who is not the approver (`E-ITER-NOT-APPROVER`), a relay without a coordinator's name, `--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time that Python's `datetime.fromisoformat` reads (a trailing `Z` counts as UTC; a time with no UTC offset passes this check, but `apply --approved` then compares it with a time that has one and ends with an uncaught error and no `ITERPLAN` line, so give the offset), a line that is not the exact line, names another run or carries an `accept-findings` token that is not an open Decision row at its cap (`E-ITER-APPROVAL-REFUSED`), a line for an old plan code or a missing or old brief (`E-ITER-APPROVAL-STALE`), a plan that a later live read or ruling made stale (`E-ITER-LIVE-STALE`), an unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row (`E-ITER-REVIEW-CAP`) and a plan review that has not passed (`E-ITER-REVIEW-STALE`) (`refs/approve.md`).
- This version writes the run folder (and the run root folder when it is missing, and, during a worker wave, pointer files under `~/.local/state/superclaude/iteration-plan/pointers`) and, only in wave 11 (`apply --approved`), the approved board and issue rows; a value already set is never overwritten, except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names (a Status of `Backlog` counts as not set), and `Approved` is written only by the guarded function and only from the approver's account.
- The skill makes no Orca call, names no person, repository, organization or branch, and fixes no other skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill` (the config loader gives each field a default when it is absent).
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
| `scripts/lib/__init__.py` `scripts/lib/config.py` `scripts/lib/keys.py` `scripts/lib/gh.py` `scripts/lib/state.py` `scripts/lib/tables.py` | config loader, keys, the `gh` wrapper (reads, and the closed list of writes that `apply` and the `Approved` guard make), the run folder and its state, TSV files |
| `scripts/lib/rulings.py` `scripts/lib/branches.py` `scripts/lib/render.py` `scripts/lib/workers.py` | rulings, branch roles, owner-facing text, worker preflight and wave-end check |
| `scripts/lib/intake.py` `scripts/lib/snapshot.py` `scripts/lib/cards.py` `scripts/lib/themes.py` `scripts/lib/links.py` | waves 0 to 4 |
| `scripts/lib/selection.py` `scripts/lib/assignment.py` `scripts/lib/workmap.py` `scripts/lib/mapcheck.py` `scripts/lib/planrecord.py` | waves 5 to 7 |
| `scripts/lib/qa.py` `scripts/lib/review.py` | the review rounds and the ledger gate of waves 4 and 9 |
| `scripts/lib/live.py` `scripts/lib/writeplan.py` `scripts/lib/brief.py` `scripts/lib/closeout.py` | wave 10 and wave 13 |
| `scripts/lib/journal.py` `scripts/lib/apply.py` `scripts/lib/readycheck.py` | wave 11: the action journal (the only writer of `apply-journal.tsv`), `apply` with its checks and rows, and `ready-check`, which reads GitHub only |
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
| 0 | Intake | `refs/intake.md` | config valid, auth passed, the gh login is the configured writer, repositories read (owner, name and fork parent checked), the Project and its Iteration field resolved, an Iteration picked, roles resolved, record stub made, review engine present | G1 |
| 1 | Snapshot and state of work | `refs/snapshot.md` | `pull` ended ok with the snapshot equal to a second live count and the board items read equal to the Project's own total, and the keys, carry-over and ongoing files exist | none |
| 2 | Cards | `refs/cards.md` | every card passes `check cards` and is quiet | G2 |
| 3 | Themes and dependencies | `refs/themes.md`, `refs/dependencies.md` | every issue in one theme, every theme in one feature and within `link_slice_size` of `data/thresholds.json`, every dependency edge with its evidence (a `partial` edge with its scope, a `conditional` edge with its condition), no cycle, and the buckets file quiet and flipped to `Status: complete` | G3 |
| 4 | Cross-issue analysis | `refs/links.md` | `no-pairs` with no slices file, or `check links` and `apply links` ended ok, `apply links --dry-run` changes no file, and the links review ledger passes | G4, G5 |
| 5 | Selection | `refs/select.md` | `select` ended ok (its accounting held) and `plan/selection.tsv` exists | G6 |
| 6 | Assignment | `refs/assign.md` | `assign` ended ok (one owner per story; an owner whose access cannot be verified still passes) and `plan/assignment.tsv` exists | G7 |
| 7 | Work map and self-check | `refs/map.md` | lanes and tasks built, `check map` passes | G8 |
| 8 | Handoffs | `refs/handoffs.md` | not built in this version | G9 |
| 9 | Independent review | `refs/review.md` | the plan ledger's last verdict is PASS, no `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved, and the plan is unchanged since that round (deferred Decision rows count as accepted at the cap); the ledger is the one of the current loop, named by a hash of the config slice, `live/plan-facts.tsv` and `keys.tsv`, so a change to any of them hides an earlier PASS and the last verdict reads as none | G10 |
| 10 | Live check and approval | `refs/approve.md` | `approvals.tsv` holds a row with the current plan hash | G11, G12 |
| 11 | Apply to the board | `refs/apply.md` | the newest `apply --approved` that recorded an approval (a later refused attempt does not count) ended ok for an approval of the current plan hash, every row not dropped by `without` or switched off in the config has a journal state and none ends in `intent`, `failed` or `drift`, `ready-check` ended ok and its file is newer than the journal (that test applies only when a journal exists; with none, the approval or the config must have taken every row out of the run), and the write plan is not stale | G13 |
| 12 | Publish brief and messages | `refs/publish.md` | not built in this version | G14 |
| 13 | Close and return | `refs/return-contract.md` | `record.md` starts with `Status: complete` and `result.md` exists | none |
| R | Refresh | `refs/refresh.md` | not built in this version | none |

`live` and `plan-writes` of wave 10 run before the wave 9 plan review, because the reviewed candidate includes `apply-plan.tsv` (`refs/review.md`, `refs/approve.md`). An unbuilt wave ends when `record.md` holds its one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial`.

## The four waits

A wait prints no result block. A verb that needs a person exits 5 and prints one line that starts exactly `DECISION NEEDED:` followed by the question (the branch role wait first prints one explanation line for each unresolved role); end the message with that line unchanged. Nothing else waits on a person.

- Branch role (wave 0): a repository and role that resolved nowhere. DECISION NEEDED: the line names the repository and the role.
- Review cap: `prepare qa` (waves 4 and 9) raises it when the ledger holds three rounds or its last decision is ESCALATE; `brief`, `ruling approve` and `apply --approved` raise it while a `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved. DECISION NEEDED: the line names the blocking rows still open, or says none is open; a row of those four kinds is fixed, never accepted.
- Approval (wave 10): the brief is shown. DECISION NEEDED: the line gives the exact approval line to send.
- Publication hand-off (wave 12): not built in this version; once built it ends with its own `DECISION NEEDED:` line.

## Return contract

The `status` verb prints one block last, once, for `status --final`, for `status --stop <code>` and for a plain `status --run`; a verb that stops prints only its `ITERPLAN` line. The block has the root key `iteration_plan_return` with nine keys (`run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`). `outcome` is `complete`, `partial` or `stopped`. The form and the rules are in `refs/return-contract.md`. `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and the two waits (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) print no block.

## Error handling

Exit codes, shared by every verb: 0 done, 1 a check failed (fix the input and rerun), 2 usage or config error, 3 a GitHub read failed, 4 refused by a guard, 5 needs a person (a wait). In the table, "none" means the command stops and prints no result block. The same rows are in `data/error-codes.json`, and a test compares the two in both directions.

| Code | Wave | When | Effect | Exit |
|---|---|---|---|---|
| `E-ITER-NOT-A-PERSON-SESSION` | before 0 | the command is started as a worker | the command stops; no result block | none |
| `E-ITER-RUN-NOT-FOUND` | any | a run id or a `--run` folder names no run, the run has no `facts.json` or no readable `config.lock.json` (`status` does not raise it for those two: it writes its report without them), or a worker or `quiet` call is refused for its arguments (not a worker wave, a bad or reused id, no `--stub`, a missing stub or one written after the wave started or whose first line is not exactly `Status: incomplete`, a reused prompt file name, a path outside the run folder, or a `quiet` path that is not an existing file) | usage stop; a `status --stop` call that leaves out `--run`, or names an existing run, still prints the result block for it | 2 |
| `E-ITER-USAGE` | any | a usage error: no verb or a first word that starts with a dash, an unknown verb, a missing or unknown flag, or a bad flag value; a key or table refusal prints this code too, with exit 1 | usage stop; no result block | 2 |
| `E-ITER-CONFIG-MISSING` | 0 | the team file or a pointer target does not exist | stop | 2 |
| `E-ITER-CONFIG-INVALID` | any | the team file breaks a rule (the message states the rule broken), the team file changed since the run was made and `intake --run` is called without `--amend`, an amend changes a key the run cannot take in, a `branches` map sits beside an identity file or an identity file is malformed (both only for a repository that is in scope), or the run's saved copy of the team file (`config.lock.json`) no longer passes the rules when any verb after intake reads it | stop | 2 |
| `E-ITER-GH-AUTH` | 0 | `gh auth status` fails: gh is not signed in, is missing or timed out (no token scope is checked) | stop | 4 |
| `E-ITER-WRITER` | 0, 11 | the gh login is not the configured writer, or, at the `Approved` write, the writer's person is not the approver (inside an `apply` row either is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`; the approver case is only ever journaled that way, never a verb stop) | stop | 4 |
| `E-ITER-REPO-REFUSED` | any | the gh wrapper refuses a call (a repository the config does not name, a command or a write this skill does not use; inside an `apply` row it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`), a repository is not owned by the configured organization (compared without regard to letter case) or is the fork parent of another, or at wave 11 the configured Project is not the one intake recorded | stop | 4 |
| `E-ITER-REPO-UNREADABLE` | 0 | a configured repository cannot be read | stop | 3 |
| `E-ITER-REPO-RENAMED` | 0 | a repository's live full name differs from the configured one (compared without regard to letter case), or its node id differs from the one the run recorded | stop | 4 |
| `E-ITER-PROJECT-FIELD` | 0, 11 | the configured Project does not resolve, or its Iteration field is missing or is not an iteration field (a missing Status, Pipeline or Approved name only makes a repository not watcher-ready) | stop | 2 |
| `E-ITER-NO-ITERATION` | 0 | no Iteration can be picked | stop | 2 |
| `E-ITER-ROLE-UNRESOLVED` | 0 | a branch role the plan needs (`daily` for each in-scope repository, and the handoff roles for the handoff-home repository) has no identity file entry, no team file `branches` entry (counted only when the repository has no identity file) and no ruling | wait for the approver (branch-role ruling) | 5 |
| `E-ITER-NO-REVIEW-ENGINE` | 0 | `superclaude --version` does not run, or superclaude review merge, ledger or fixcheck is not available | stop before any worker starts | 2 |
| `E-ITER-RUN-LOCKED` | any | another session holds the run lock, the run has no lock, or a new run folder name already exists (`status` takes no lock; `status --final` is refused only while another session holds it and the run is not stopped) | stop | 4 |
| `E-ITER-GH-READ` | any | a GitHub read failed three times (the reads of people access, approver list files, the blocked-by list and the trigger label time are recorded as `unknown` instead and do not stop the run), though a failed listing of the approver folder does stop it, unless the caller changes it: a wave 0 read of a repository itself is `E-ITER-REPO-UNREADABLE`, `status` writes any read failure into its report and exits 0, and inside an `apply` row it is journaled `failed`; a read answer has no Date header (only inside an `apply` row at wave 11, where it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`); or the field values of a board item spill onto a second page (`pull` and `live` then print this code with exit 1) | stop | 3 |
| `E-ITER-RULING-INVALID` | any | a ruling breaks its rule; 4 when the approver quote is missing | stop | 2 |
| `E-ITER-SNAPSHOT-COUNT` | 1, 2, 10 (`status`, any wave) | the second live count does not match the snapshot, or the board items read differ from the Project's own total (both after one re-pull; `status` writes this into its report and exits 0), a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none, `carryover` finds the board read incomplete, or `ongoing` writes a row count that differs from the open in-scope issues | check failed | 1 |
| `E-ITER-OVERWRITE-REFUSED` | any | a run file was changed, or a new file appeared, outside its one writer during a worker wave, a stub a worker started would be overwritten without `--rebuild`, or an installed file hash changed (this last stop marks the run stopped, and a later verb that holds the lock of a stopped run gets this code too; `status` does not) | stop | 4 |
| `E-ITER-WORKER-STALLED` | 2-4, 9, 10 (`brief`), and any wave for `worker --take-over` | a replacement worker also failed, a stub was already replaced once, an end check finds no start record for its wave, the guard preflight refused, or no `HOME` is set when a worker is started, end-checked or taken over, or when `brief` reads the model list | stop | 4 |
| `E-ITER-CYCLE` | 3 | `check buckets` finds a cycle among the Dependencies edges of kind hard, partial, completion or planned-order (conditional and after-state edges are not followed) | not a stop; fix the input and rerun | 1 |
| `E-ITER-THEME-TOO-LARGE` | 3 | `check buckets` finds a theme (or a part of one) that holds more issues than `link_slice_size` of `data/thresholds.json` | not a stop; fix the input and rerun | 1 |
| `E-ITER-REVIEW-CAP` | 4, 9, 10, 11 | the ledger holds 3 rounds or ended ESCALATE (`prepare qa`), or a safety, data-loss, missing-requirement or unreadable row is unresolved (`brief`, `ruling approve`, `apply --approved`) | wait for the approver (an unresolved strict row is fixed by a new round, or by a new loop once the ledger is at its cap, never accepted) | 5 |
| `E-ITER-NO-OWNER` | 6 | a story has no candidate | not a stop; fix the input and rerun | 1 |
| `E-ITER-ROUTE-MISSING` | 7, 8 | a handoff needs a route and has none (no code raises it in this version) | not a stop; fix the input and rerun | 1 |
| `E-ITER-HAND-EDIT` | 8 | a hand edit inside a fenced body (no code raises it in this version) | stop | 4 |
| `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | a published copy could not be read to verify hand edits (no code raises it in this version) | stop | 3 |
| `E-ITER-LIVE-DRIFT` | 10 | `live` finds a value that differs from the previous live read (the snapshot on the first read), a planned key that is not in the earlier read (unless a `move` ruling just added it), or an in-scope issue opened since the snapshot | not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT) | 1 |
| `E-ITER-LIVE-STALE` | 9-11 | there is no live read, the map or the rulings changed after the newest live read, `apply-plan.tsv` is missing, was edited by hand or no longer matches what the last ok `plan-writes` read (a rebuild that leaves the same bytes is not stale; with no ok `plan-writes` receipt it is stale), a newer live read is not among the files `plan-writes` read (also in `prepare qa --target plan`, wave 9), `brief` builds plan rows that differ from the file, or at wave 11 the newest live read is not later than the approval | stop | 4 |
| `E-ITER-REVIEW-STALE` | 10 | `brief` or `ruling approve` finds the plan review has not run, has not passed, or went stale after a PASS, or ended at its cap with no open Decision row to accept; `ruling approve` also refuses when the approval line does not name every open Decision row of a plan review at its cap | stop | 4 |
| `E-ITER-NOT-APPROVER` | 10 | the person recording the approval is not the approver | stop | 4 |
| `E-ITER-APPROVAL-REFUSED` | 10 | the approval line is not the exact line (a `without` or `accept-findings` part with a bad list, or extra words after the allowed parts), names another run, comes through a relay without a name or with `--relayed-by` on the chat channel, has an `--at` that is not ISO 8601, or names an `accept-findings` token that is not an open Decision row at its cap | stop | 4 |
| `E-ITER-APPROVAL-STALE` | 10, 11 | the approval no longer matches the plan hash, `ruling approve` is given a line with an old plan code, or `approval-brief.md` is missing or was built for another plan code | stop | 4 |
| `E-ITER-NOT-APPROVED` | 11 | no approval row is recorded under the id given to `apply --approved` (inside an `apply` row the guard can also give it, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`) | stop | 4 |
| `E-ITER-KIND-NOT-APPROVED` | 11 | the plan holds a write kind this version does not run (a blocked-by kind) (inside an `apply` row the guard can also give it when the approval line drops `approved`, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`) | stop | 4 |
| `E-ITER-WRITE-FAILED` | 11 | a write, a read-back or the count rule failed, a read failed inside a row, the trigger label, board item, target iteration or Project option a row needs does not exist, a row it requires failed, ended in drift or never ran, an action is left unsettled (its last state is `intent`), or the guard refused `approved`; it wins over `E-ITER-WRITE-DRIFT` when both hold | not a stop; outcome partial | 1 |
| `E-ITER-WRITE-DRIFT` | 11 | a value changed since planning, the issue is already approved or its approval cannot be read, or the read-back shows a value that is neither the planned one nor the old one, and nothing failed or is unsettled | not a stop; outcome partial | 1 |
| `E-ITER-WATCH-NOT-READY` | 11 | ready-check lists a story this run approved that the watcher would skip, or that has an open blocker or a blocker list that could not be read | not a stop; outcome partial | 1 |

## Will Do

- Read the team file and live GitHub, and record every fact in the run folder.
- Start one `iterplan-worker` per job and read only the stub it filled.
- Let the checker verbs, not the session, decide whether a wave ended.
- Record every ruling as an appended row, with the approver's own words where the rule needs the approver.
- Build the approval brief from run files and show it with the plan code.
- After a yes, and a `live` read later than the approval (which `apply --approved` requires, with a current write plan), write the approved rows with `apply --approved` (it also refuses an approval id with no row in `approvals.tsv`, a plan that holds a blocked-by write kind, a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded), read each back, and run `ready-check`, which judges the stories this run approved against what it can read of the watcher's rules (the watcher's own settings on each owner's machine are not read).
- End each wait with one `DECISION NEEDED:` line.
- Print the result block last on every stop, except a usage stop, a start as a worker and a wait.

## Will Not Do

- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names; a Status of `Backlog` counts as not set), or write to ClickUp or any other board.
- Run an Orca command, a git write or a pull request command.
- Edit a worker's stub, a script, a hook or the team file.
- Approve a plan or answer a wait in the person's place, or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval).
- Start a worker for a wave whose preflight refused.
- Name a person, repository, organization or branch in any file of the skill.
- Run as a worker, or work on another session's run without `--take-over` (`--status` alone needs no run lock; sessions are told apart by the `--session` value, else `ITERPLAN_SESSION`, else the word `session`, so two sessions that give no id share one lock).
