2084c3ab240a63d5443c1ad47fe5b662e7b91e4f
Review one task for spec compliance.

Task brief: 
Depends on: Task 25

Create `SB/refs/intake.md`, `SB/refs/import.md`, `SB/refs/read.md`, `SB/refs/derive.md`, `SB/refs/rollover.md`, `SB/refs/handmade.md`, `SB/refs/texts.md`, `SB/refs/preview.md`, `SB/refs/approve.md`, `SB/refs/apply.md` and `SB/refs/return-contract.md`, from DESIGN section 4 (the table "One ref per step group") and the section named there for each. Each is read only when its step starts. Write each from the built verb (read the verb and its test first): the checks of `intake` and the S0 order; how a receipt is imported; the search scope, paging, the closed rule and the direct reads; the wanted items, the reconcile read side and the unmapped-match finding; the outcome rules, the action table and the closing order (as report text only, no write is built); the hand-made detection and the two offered actions; the prompt, the stub, the call to the planning skill's `worker` verb through the team file's `planning_scripts`, starting the worker, `texts --check` and one replacement; the parts of `preview.md` and the codes; the result block, the contract file and its outcome table. `refs/approve.md` and `refs/apply.md` are scaffolding for steps S5 to S8 and each says in its first line that it is not built in this version (at most 25 lines each, as I-1 did for its unbuilt refs) and names the increment that builds it. Every ref is at most 60 lines.

Acceptance criteria:
T26.AC1: Each of the eleven files exists, is at most 60 lines (the two scaffolds at most 25) and names no person, list id, workspace id or iteration title, no `src/superclaude` path, no `orca ` command start, no em dash or en dash and none of the words `gh api` or `gh pr`.
T26.AC2: No ref tells the session to Read `preview.md`, `rollover.md` or `handmade.md`.
T26.AC3: Each ref's statements about codes name only codes in `SB/data/error-codes.json`; a code named in a ref of a step that is not built is marked as such.
T26.AC4: `E0 uv run pytest tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes with the refs present.
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: 2084c3ab240a63d5443c1ad47fe5b662e7b91e4f
Diff against the start snapshot: # diff against the start snapshot 2084c3ab240a63d5443c1ad47fe5b662e7b91e4f (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
```
# S6 to S8: apply (not built in this version)

Increment C-2 builds S6 (create the approved items). Increment C-3 builds S7 (the approved rollover changes) and S8 (the named hand-made actions).

What the session does now:

- The driver has no `apply` verb. After `preview` a run goes to `finish` (`refs/return-contract.md`).
- A message that asks to create, close, comment on or change anything in ClickUp is answered with "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." and no verb is run for it.

Codes of these steps, not built in this version: `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED` and `E-CLK-DRIFT`. `E-CLK-UNMAPPED-MATCH` is a finding of S2 in this version (`refs/derive.md`); the data file lists S6 for it too.
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/approve.md
```
# S5: approve (not built in this version)

Increment C-2 builds the push approval line and the `adopt` and `recreate` rulings. Increment C-3 builds the rollover and hand-made approval lines and the `handled`, `decided`, `keep` and `reassign` rulings.

What the session does now:

- An approval line, or a ruling other than the iteration-key ruling, in a message is answered with this sentence: "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." The session runs no verb for it.
- The iteration-key ruling is answered by running `intake` again (`refs/intake.md`).
- The codes in the approval-lines blocks of the preview files say "not usable yet". Pass none of them to any verb.
- No verb of this version takes an approval line.

Code of this step, not built in this version: `E-CLK-APPROVAL-REFUSED`. In this version `intake` raises it for a refused iteration-key ruling (`refs/intake.md`).
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
```
# S2: derive

Read when `derive` is next. `derive --run <run folder>`. It needs a complete read generation (`refs/read.md`), else `E-CLK-STATE-INVALID`.

## The wanted items

- The plan's shape is checked first (`E-CLK-PLAN-SHAPE`), before `desired.json` is written: the feature items are the features that hold a story; there is one task item for each feature and person pair; the issues of the task items equal the plan's stories; each issue is on one task. A person who has a task and no `people` entry in the team file is `E-CLK-CONFIG-INVALID` naming that key path.
- Each item carries its name, status, priority, tags, department, due date and assignee, its stories and its recovery line (the "Sync reference" line). The item key is `["feature", <feature id>]` or `["task", <feature id>, <person id>]`.
- An item whose kind of write (create or update) the team file's `writes` switches off is not planned.
- `derive` does not decide create against unchanged. `preview` does, after the text exists (`refs/preview.md`).

## The reconcile, read side

`derive` looks at each item of every iteration under the state root whose last event shows a create that was sent and not settled, against the snapshot of `refs/read.md`. A held `writer.lock` is `E-CLK-RUN-LOCKED`.

- Exactly one task carries the item's recovery line: it is adopted and read back by id.
- Two or more carry it: `E-CLK-AMBIGUOUS` (below).
- None carries it: the item stays `unknown`. Part 4 of the preview says so.

The reconcile can append events to an iteration's journal and rebuild its mapping.

## The unmapped-match finding

A listed task is an unmapped match when its id is in no journal or mapping, no item's `duplicates` and no imported receipt, and it either carries a recovery line with this team's slug or has the exact planned name of a create row under its planned parent. It is a finding in part 4 of the preview (`E-CLK-UNMAPPED-MATCH`, a finding here), never a stop of `derive`. While any finding is open, `no_push` is `true` and the preview gives no push code. The person settles a match by adding the receipt that made it to `receipt_imports` and starting a new run; the `adopt` answer cannot be recorded in this version.

## E-CLK-AMBIGUOUS

- In a `--plan-run` start it is a finding in part 4 of the preview, with no push code.
- In a run that continues with `--resume` it is a wait: `derive` stops with `ITERCLICK derive wait code=E-CLK-AMBIGUOUS items=<n>` and the block's `escalations` name the tasks that carry one recovery line. Those sentences say to answer with `adopt`. This version cannot record that answer. The person settles the tasks in ClickUp by hand, and the session sends the block's `next`. Say that, and do not send an `adopt` line.

## Other stops

- `E-CLK-STATE-INVALID`: an iteration's journal or mapping cannot be read.
- `E-CLK-PREVIOUS-MISSING`: the previous iteration has no `mapping.json`.
- `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`: a read-back by id fails other than as not found or refused.

## What derive writes

`desired.json` (the items, the reconcile results, the findings and `no_push`), `rollover.json` (`refs/rollover.md`) and `handmade.json` (`refs/handmade.md`). `refs/return-contract.md` says what a verb leaves besides its own files.

`ITERCLICK derive ok features=<n> tasks=<n> issues=<n> findings=<n> no_push=<true|false> stories=<n> old_items=<n> handmade=<n>`

`issues` is the number of the plan's stories.
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/handmade.md
```
# Hand-made tasks (report text only)

Read at S2 when `derive` has run. `derive` lists the hand-made tasks into `handmade.json`; `preview` writes the person's run file `handmade.md` and adds the full comment of each offer to `handmade.json`. Never Read the run's `handmade.md` or `handmade.json`: give the person the path of the run's `handmade.md`, and the counts of the `preview` and `derive` lines.

## Which tasks are hand-made

A task of the search scope (`refs/read.md`) is hand-made when all of these hold:

- its id is in no mapping or journal of any iteration under the state root (the id of a task made twice counts as mapped);
- its id is in no imported receipt;
- it carries no recovery line of this team. A task that carries one is an unmapped match (`E-CLK-UNMAPPED-MATCH`, `refs/derive.md`), not a hand-made task.

## Which ones relate to the iteration

The first reason that fits, in this order:

1. `parent`: it sits under a mapped id, at any depth the listing shows.
2. `link`: its description, or a custom field value, links a story of either plan (the issue address not followed by a digit). Its name is not read.
3. `assignee`: it is open (the closed rule of `refs/read.md`) and an assignee is a person of the team file or an assignee read live on an old item of the previous iteration.

Every other hand-made task is listed by name and link under "other tasks in these lists, left alone". None is reduced to a count.

## What the run keeps

A hand-made task's row keeps the SHA-256 of its description, not the text. `handmade.md` is headed with the name of the ClickUp user whose view the run has, and the preview states that the run sees only what that user can see: a private task, or one in another list, is in no check.

## The two offered actions

Only a related task has offers: `close` and `comment`, each with an id `h-<nn>`. No other action is offered for a hand-made task.

The comment of each offer is built by `preview` and shown in full in `handmade.md`. It holds one line per story the task links that has an outcome line (`refs/rollover.md`); when none has, one fixed sentence (for `close`: the task is closed as part of the review of the previous iteration; for `comment`: it was reviewed and nothing was changed on it); then "Time logged on this task stays here."; then the line `Sync record: <iteration key> <close|comment> <task id>`.

## What this version does with them

The offers are a report: the approval-lines block of the run's `handmade.md` says approvals are not built in this version (`refs/return-contract.md` says what a verb leaves). A hand-made task that is open under an old parent keeps that parent at `leave` in the rollover review. S8 (`refs/apply.md`) would apply the offers and is not built in this version.
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
```
# S0: import receipts

Read when the team file's `receipt_imports` lists a receipt that is not imported yet. `intake` runs this step itself (its step 10), so in a normal start the session never calls it.

`import --run <run folder>` repeats the step. It reads the run's own team file copy (`config.lock.json`), so an entry added to the team file after the start is imported by a new `--plan-run` start, not by this verb. It prints `ITERCLICK import ok imported=<n> skipped=<n> unmatched=0`.

## What a receipt is

A push receipt made by hand: a JSON file with a `created` list. Each entry of `receipt_imports` gives `path`, `iteration_id`, `title`, `start`, `end`, `handoff` (the published handoff folder of that iteration) and, optionally, `default_repo` (`<owner>/<name>`) for bare issue numbers.

## How it is imported

- An id that already has an `imported` event of the receipt's file hash is skipped, so a repeat, or a run that stopped half way, writes no event twice. The import counts as recorded only when every listed id has its event.
- When an entry still has work to import, each of its tasks is read once; the live name and description digests are kept in the event.
- The journal gets one `imported` event per item and the mapping is rebuilt with origin `imported`.
- A task that reads not found or refused is journaled `missing` or `inaccessible` after its `imported` event. The import goes on.
- Items are joined by ClickUp id and issue set, never by name. A person is matched from the receipt's assignee names through the planning names and the team file's `aliases`, then checked against the live assignee ids.

## This run's own iteration

An entry whose `iteration_id` is this run's must match the wanted items: each receipt subtask holds exactly the issue set of one wanted task, with the same person; each receipt parent is the parent of such tasks that all belong to one wanted feature. Otherwise no event is written and the stop is `E-CLK-IMPORT-UNMATCHED`.

## An earlier iteration

Its items become `legacy-parent` (receipt type story) and `legacy-task` (subtask), keyed `["legacy", <ClickUp id>]`. A person no one matches stays null in the event. The iteration joins the team's index; its key can meet the wait `E-CLK-ITERATION-KEY` (`refs/intake.md`).

## Bare issue numbers

A bare number gets a repository from `default_repo` only when the entry's handoff folder holds a story file of that number with no repository prefix. The `imported` event then records `repo_sources`, a map from each such issue (`Owner/Repo#N`) to the word `default-repo`; a number that could not be resolved is listed in the event's `unresolved_issues`.

## Stops

- `E-CLK-STATE-INVALID`: a receipt that cannot be read as JSON, lists no item, or has an item shape this skill does not know.
- `E-CLK-RUN-LOCKED`: a held lock (`refs/return-contract.md`).
- `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`: a ClickUp read that fails other than as not found or refused. It stops the verb before any event of that receipt is written.
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
```
# S0: intake

Read when the person starts a run. `intake` takes the start flags and never `--run`. A usage error prints usage and writes nothing.

`intake --plan-run <absolute planning run dir> --iteration <id> [--previous <absolute dir>|none] [--config <path>]`

## Team file

- Found by `--config`, else `~/.config/superclaude/iteration-clickup.json`. That file may be a pointer (schema `iteration-clickup-pointer/1` and the key `config_path`, an absolute path or one starting `~/`) to the real team file. One pointer level; the run keeps a copy of the real file.
- No file, or a pointer whose target is missing: `E-CLK-CONFIG-MISSING`. A rule broken: `E-CLK-CONFIG-INVALID`, naming the key path and never the value.

## The iteration-key ruling

When the block's `stop` is `E-CLK-ITERATION-KEY`, the approver answers with the ruling line in `escalations`. Run the same start command again with that line and the person's words:

`intake ... --ruling "iteration-key <iteration id> <key>" --source "<the person's quoted words>" --by <approver person id> --channel chat|relay --at <time>`

- For a relay add `--relayed-by <coordinator name>`. Without `--ruling` these flags are a usage error; with it `--source`, `--by`, `--channel` and `--at` are required.
- `--by` must be the team file's `approver`: else `E-CLK-APPROVAL-REFUSED`.
- For an iteration with no key yet, the ruling is recorded in the team's iteration index with its quoted words and binds the iteration to that key. A relay without `--relayed-by`, or a key no iteration has, is `E-CLK-APPROVAL-REFUSED` and nothing is recorded. An iteration that already has a key keeps it and records nothing.
- No other ruling is built in this version.

## The run folder path

The `ok` line prints `run=` and `key=` and no path. Build the folder by the router's rule: `<state root>/<key>/runs/<run id>`. When `resume` prints `next=intake`, S0 did not finish in that run: start again with `--plan-run`.

## Order of S0

Before step 6 there is no run folder, so no run file is written there; `refs/return-contract.md` says what a stop leaves.

1. The team file loads and validates.
2. The ClickUp token is set (its value is not read): else `E-CLK-NO-TOKEN`.
3. The agent file `text_worker` names exists (project `.claude/agents/` first, then `~/.claude/agents/`) and so does the planning driver `planning_scripts` names (`~/.claude/skills/` first, then the project `.claude/skills/`): else `E-CLK-NEEDS-PLAN-SKILL`.
4. The planning run passes the intake test: waves 0 to 12 ended (a record line `wave <n> not built in this version` counts), its plan approval row holds the plan hash it has now, and `facts.json` holds this iteration's id, title and start date. The first condition that fails is named in `E-CLK-PLAN-NOT-READY`; an unknown file shape is `E-CLK-PLAN-SHAPE`; no end date is `E-CLK-NO-DUE-DATE`.
5. The state root exists, is writable and sits in no git checkout (else `E-CLK-STATE-INVALID`). The iteration key is looked up or assigned (a ruling given with the start applies here; a held `writer.lock` is `E-CLK-RUN-LOCKED`). A key or dates that belong to another iteration are the wait `E-CLK-ITERATION-KEY`, and no run folder is made.
6. The run folder and its first files are made: `state.json`, the `record.md` stub, `run.lock`, `config.lock.json` (the verbs with `--run` read this copy of the team file) and `facts.json`.
7. The token's ClickUp user must be the team file's `writer`: else `E-CLK-WRITER` (`E-CLK-AUTH` when ClickUp refuses the token).
8. The target list reads, sits in `folder_id` and holds the `status_open` and `status_closed` words (`E-CLK-LIST`; a missing word is `E-CLK-CONFIG-INVALID` naming the key). The workspace roster reads; the approver is the plan's approver and each person with a task has a `people` entry on the roster (`E-CLK-CONFIG-INVALID` naming the key path). A due time that the time zone skips or repeats on the end date is `E-CLK-CONFIG-INVALID` naming `due_local_time`. Another failed read is `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`.
9. `inputs/plan-projection.json` is written.
10. Each receipt of `receipt_imports` not yet imported is imported (`refs/import.md`).
11. The previous iteration is resolved: the `--previous` folder, else the index entry with the latest end date before this start; `--previous none` records none. A named folder no record names, or a previous iteration with no `mapping.json` or no handoff folder on record, is `E-CLK-PREVIOUS-MISSING`. With no flag and no earlier entry the line says `previous=not-named` and part 4 of the preview holds the sentence that gives both commands to start again.
12. `inputs/previous-projection.json` is written.

`ITERCLICK intake ok run=<run id> key=<key> imported=<n> skipped=<n> unmatched=0 previous=<flag|index|none|not-named>`
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
```
# S4: preview

Read when `preview` is next. `preview --run <run folder>` makes no request to ClickUp or GitHub. Never Read the run's `preview.md`, `rollover.md` or `handmade.md`: the person reads them, and the session only relays their paths. Build each path from the run folder.

It reads `desired.json`, `rollover.json`, `handmade.json`, the read snapshot `desired.json` names and a `texts.md` whose first line is `Status: complete`. A missing or unreadable input, or a `texts.md` that is not complete, is `E-CLK-STATE-INVALID`, and no file below is written.

## What it writes

- `preview.md`: the plain-English report, with five parts (below) and one approval-lines block.
- `rollover.md`: the review of the stories, the old items with the action and full comment of each, the changes to items of this iteration and the tasks made twice; one approval-lines block (`refs/rollover.md`).
- `handmade.md`: the related hand-made tasks with their offers, then the others (`refs/handmade.md`); one approval-lines block.
- `preview.json`: one create row `p-<nn>` for each item to create, with the whole body that a later version would send. A task row requires its feature row.
- `changes.json`: one row `r-<nn>` for each `update-text`, `close`, `comment` and `close-duplicate` change, with what was seen on the task and the comment.
- `handmade.json`: derive's file, with the full comment added to each offer.

## The parts of preview.md

- Part 0: what the run assumes: the target list and whether it is the previous iteration's list, the dates, the state folder, whose view of ClickUp the run has, and what the "Sync reference" line is for.
- Part 1: the items to create, each with its full text; those already in ClickUp and unchanged; planned issues already closed on GitHub (the plan is stale for them); a note when no push code is offered.
- Part 2: the rollover counts and one line per change.
- Part 3: the related hand-made tasks and the offered ids.
- Part 4: the findings (for example an unmapped match, an ambiguous or lost create, a mapped item that reads missing or refused, a text edited by hand, unsettled stories, a previous iteration that is not named), then the reads still UNVERIFIED in this version. Each such read is a ClickUp read that has not been checked against live ClickUp.

## The codes

Each of the three files ends with its approval-lines block. A code is 12 lower-case hex characters, and a code appears only inside that block. The block says approvals are not built in this version. Its lines read `push: <code> (not usable yet)`, `push: no code, because a finding in part 4 is open`, or `<part>: nothing to approve`. `preview.md` holds the push, rollover and hand-made lines; `rollover.md` holds the rollover line; `handmade.md` the hand-made line. The codes are also kept in `state.json`, where the result block reads them. A code is a digest of the files it binds, so a change to one of them gives a new code.

`ITERCLICK preview ok items=<n> creates=<n> unchanged=<n> updates=<n> changes=<n> handmade=<n> findings=<n> no_push=<true|false> pending_reads=<n>`

## After preview

A `texts --check` run now would read the files of S4 as foreign changes, so a stale S3 restarts at `texts --prepare` (`refs/texts.md`), and `resume` sends it there. The next verb is `finish`.
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
```
# S1: read

Read when `read` is next. `read --run <run folder>`. It writes `live/github-<n>.json` and `live/clickup-<n>.json`.

## The search scope

The target list, then every list that a mapping under the state root names (for an iteration whose mapping is not rebuilt yet, the lists of its journal events). It comes from the records and is not typed.

## The listing

- Pages are read from the first, with subtasks, markdown descriptions and closed tasks. A listing ends at a page whose `last_page` flag is true or, for a page with no flag, at an empty page. A short page with no flag is not the end. A task listed twice counts once.
- Reaching the team file's `max_pages` first is `E-CLK-PAGE-CAP`: no `live/` file is written, and nothing may be planned from a listing that did not end. Raise `max_pages` in the team file and start a new `--plan-run`: a resume needs the team file the run started with.

## When a task counts as closed

Its `status.type` is `closed` or `done`, or its `date_closed` is set. The status word does not decide, and neither does the listing a task came in.

## Direct reads

Each ClickUp id that a mapping or journal under the state root holds and the listing did not show is read by id. Not found is recorded as `missing`, refused as `inaccessible`. Neither stops the verb.

A row keeps the SHA-256 of a task's description and the GitHub issue links found in it, not the description text.

## GitHub

Every story of the new plan and of the previous iteration that has a repository (`Owner/Repo#N`) is read once, through the GitHub read helper (`lib/gh_read.py`; three tries, one and two seconds apart). A story that is a bare number with no repository is not read. A failed read is recorded as `failed` for that story and is not a stop: `derive` then gives the story the outcome `unknown`.

## Files and generations

`live/github-<n>.json` and then `live/clickup-<n>.json` are written whole, `<n>` being the next free number. An earlier generation stays. `derive` reads the highest generation that has both files, so a half-written one is passed over. When S0 has finished, `resume --refresh` marks S1 and the later steps unfinished, so `read` runs again and writes a new generation.

## Stops

- `E-CLK-AUTH`: ClickUp refused the token.
- `E-CLK-RATE-LIMITED`: ClickUp answered 429 and the helper's wait and one retry did not get past it. The line carries `retry_after`. Continue with the block's `next`.
- `E-CLK-READ`: another failed ClickUp read (a network failure, an HTTP error or an answer that is not JSON). Continue with the block's `next`.
- `E-CLK-STATE-INVALID`: a run file or the state root that `read` needs is missing or unreadable.

When a read stops the verb, no `live/` file is written (`refs/return-contract.md` says what a stop leaves).

`ITERCLICK read ok generation=<n> tasks=<listed> direct=<n> missing=<n> inaccessible=<n> stories=<n> github_failed=<n>`
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
```
# S9 and the result block

Read at S9, and at every stop of a `--plan-run` start. This ref says what a verb leaves behind besides its own named files; the other refs point here for it.

## What a verb leaves behind

- A step record (a line in `record.md` and the step's entry in `state.json`): once a run folder is attached and the verb is not `status`, which is read only. A verb that cannot take `run.lock` (a held lock is `E-CLK-RUN-LOCKED`) is not attached and writes nothing in that run. `intake` makes its run folder at step 6, so a stop before it records nothing in a run folder.
- `result.md`: at a stop or wait, and when `finish` ends ok, only with a run folder attached and never for `status`.
- The contract file (below): on a `--plan-run` start, at a stop or wait and at `finish`, also before the run folder exists. It is skipped when the planning folder is missing or cannot be written. `resume` and `status` take forms that never write it.
- `run.lock` is released at a stop and after `finish` or `status`. `writer.lock` is held for one step and released after it, also after a failure. A lock that exists is `E-CLK-RUN-LOCKED`.
- The ClickUp client of the run verbs has no write entry, so it can only read.

## finish

`finish --run <run folder>` ends a run. It takes one fresh listing of the search scope (a listing that stops at the page cap is a note in `result.md`, not a stop), writes `receipt.json`, sets the first line of `record.md` (`Status: complete` for the outcome `complete`, else `Status: incomplete`) and runs the planning driver's cleanup form once.

- A task made twice is `E-CLK-DUPLICATE-FOUND`, a finding: the outcome is `partial`. The person closes the extra task by hand with a comment and does not delete it.
- `result.md` and the record line name the path of `receipt.json`; the person copies it beside the published handoff.
- `ITERCLICK finish <ok|wait> outcome=<word> created=<n> closed=<n> changed=<n> duplicates=<n> unknown=<n> scan=<complete|incomplete>`

## resume and status

`resume --run-id <run id>` finds the run under the state root (the team file must be the run's own, else `E-CLK-CONFIG-INVALID`; no run is `E-CLK-RUN-NOT-FOUND`), takes `run.lock` (a held lock is `E-CLK-RUN-LOCKED`; `--take-over` with the person's quoted words moves it) and refuses a changed planning plan with `E-CLK-PLAN-NOT-READY` (start a new `--plan-run`). It marks the first unfinished or stale step and the later recorded ones unfinished, and makes no request: `ITERCLICK resume ok run=<id> next=<verb|none> stale=<steps|none> refresh=<true|false>`, plus `mode=prepare` when `next=texts`. Run the verb `next` names with `--run <run folder>` (with `--prepare` for `next=texts`), then the later verbs in table order, ending with `finish`.

`status --run-id <run id>` reads live ClickUp again, writes one new `status/<stamp>.md` and prints the block. It makes no GitHub call and records no step; besides `run.lock` it writes no other file.

## The result block

A verb that stops or waits, and `finish` and `status` when they end well, print one block last (a usage error prints none). Root key `iteration_clickup_return`, ten keys:

`run`; `step` (the last step recorded as ended, or null); `outcome`; `preview` (absolute path of `preview.md`, or null); `codes` (`push`, `rollover`, `handmade`: 12 hex characters or null); `counts` (nine counts: `create`, `unchanged`, `update`, `close`, `comment`, `reassign`, `leave`, `handmade`, `unknown`; `reassign` and `leave` stay 0 in this version); `waits`; `escalations` (plain sentences for the person); `stop` (a code or null); `next`.

`outcome` is `awaiting-approval`, `complete`, `partial`, `skipped` (`E-CLK-NO-TOKEN` and `E-CLK-CONFIG-MISSING`) or `stopped` (every other stop). `finish` picks it: `partial` when a task is made twice, an item is `unknown`, or a step before S9 is unfinished or has a changed input (exit 1); else `awaiting-approval` when `waits` is not empty (line `wait`, exit 5); else `complete` (exit 0). `status` picks by its own rule (below). `next` of `finish` is null for `complete`, else `/sc:iteration-clickup --resume <run id>` (with `--config <path>` when the run started with one), then `(read <preview path> first)` when `preview.md` exists. A stop a person fixes and resumes (`E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK`, `E-CLK-AMBIGUOUS`) gives the same resume command; any other stop gives the `--plan-run` start command, and `E-CLK-ITERATION-KEY` adds the ruling line to send.

## Which verb prints which waits

- `finish` on a `--plan-run` start: `["preview approval"]` when any of the three codes is held or `desired.json` holds an `E-CLK-AMBIGUOUS` or `E-CLK-UNMAPPED-MATCH` finding; else empty.
- `finish` on a `--resume` start: one entry for each code held, in the order `push approval`, `rollover approval`, `hand-made approval`; with no code but such a finding, `["preview approval"]`; else empty.
- `status`, on an ok line: `complete` and empty when no step is unfinished; `awaiting-approval` with `["preview approval"]` when S9 is the first unfinished step and a code is held; else `partial` and empty.
- `intake` stopped by `E-CLK-ITERATION-KEY`: `["iteration-key ruling"]`.
- Any other stop or wait, `E-CLK-AMBIGUOUS` included, has no `waits` entry of its own: the wait is the `stop` code.

In this version a non-empty `waits` of `finish` or `status` comes with the escalation "Approvals are not built in this version, so this preview is a report only" (first, in `finish`). The codes are "not usable yet". The iteration-key wait carries the ruling line to send instead.

## The contract file

`<planning run dir>/clickup/return-contract.yaml` is written whole (temporary file, then rename). Keys: `worker_contract_version` (`"1"`), `worker_status`, `command` (the start command), `report_path` (absolute `preview.md`, else `result.md`, else null; null for the iteration-key stop), `artifacts` (an empty list), `blocked_question` (null), `reason`, then the block above.

| outcome | stop | `worker_status` | `reason` |
|---|---|---|---|
| `complete` | none | `succeeded` | null |
| `awaiting-approval` or `partial` | none | `partial` | null |
| `skipped` | `E-CLK-NO-TOKEN` | `failed` | `no_token` |
| `skipped` | `E-CLK-CONFIG-MISSING` | `failed` | `config_missing` |
| `stopped` | `E-CLK-ITERATION-KEY` | `partial` | null |
| `stopped` | any other code | `failed` | the code |
| `stopped` | none (an unexpected end) | `failed` | `unexpected` |

`worker_status` is `succeeded`, `partial` or `failed`.
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md
```
# The rollover review (report text only)

Read at S2 when `derive` has run, and again at S4. The review is a pure function of the files `derive` read: no model judges an outcome. `derive` writes `rollover.json`; `preview` writes the run's own `rollover.md` and `changes.json`. Never Read the run's `rollover.md` or `rollover.json`: give the person the path of the run's `rollover.md`.

## Which stories are reviewed

The union of: every issue of every item in the previous iteration's mapping; every story of the previous handoff's `stories.json`; every story file in its `stories/` folder that `stories.json` omits (with a warning); every story of the new plan. Each gets one outcome, or `unclear` or `unknown`, and the rule that fired.

## Evidence

An approver ruling (`handled`, `decided`; this version records none), live GitHub (state, state reason, the repository it is returned under), the new plan and the old mapping.

## Outcome rules (the first that fits wins)

1. A `handled` ruling names it: `handled-elsewhere`, with its how.
2. A `decided` ruling and GitHub shows it closed with no usable reason: `done` or `cancelled` as decided.
3. The GitHub read failed, or a bare number has no repository: `unknown`.
4. GitHub returns it under another repository: `handled-elsewhere`, how `moved`.
5. Closed as a duplicate: `handled-elsewhere`, how `duplicate`.
6. Closed as completed: `done`. 7. Closed as not planned: `cancelled`.
8. Closed with no reason or another one: `unclear`, until a `decided` ruling.
9. Open, in both plans, same person: `rolled-over-unchanged`. 10. Open, in both plans, another person: `rolled-over-reassigned`.
11. Open, only in the new plan: `newly-planned`. 12. Open, only in the previous plan: `dropped`.

UNVERIFIED: whether GitHub reports a transfer (rule 4) or a duplicate close (rule 5) in the form these rules read; the tests of the GitHub helper use a fake runner.

A planned story that GitHub shows closed gets its outcome from GitHub, and part 1 of the preview notes that the plan is stale for it: the person refreshes the planning run before anything is pushed.

## Action for each old item

| Old item | Action | Report text |
|---|---|---|
| every story has an outcome, none `unclear` or `unknown` | `close` | one comment line per story that has an outcome line, then "Time logged on this task stays here.", then the line `Sync record: <iteration key> close <task id>` |
| any story `unclear` or `unknown`, or a `keep` ruling | `leave` | the review names the story and what would settle it |
| already closed live | `comment` | the same comment with the line `Sync record: <iteration key> comment <task id>`, and no status line |
| a parent (feature or legacy parent) | `close`, after its tasks | only when every subtask read by id is closed or is being closed by this review; else `leave` (also when its subtasks were not read); its comment gives the count and the new tasks that carry the work |
| a task a mapping lists as made twice and not yet closed | `close-duplicate` | a comment that names the task that tracks the work, then the closed status |

`reassign` is not offered in this version: a `reassign` ruling is not applied and the item is left.

## The order of the changes

`changes.json` lists the changes in the order a later version would work them: updates to items of this iteration, old tasks, tasks made twice, then parents. A comment that names a new task's link depends on that task's create row. Nothing in this version sends them: `changes.json` rows are a report.
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
```
# S3: the item text

Read when `texts` is next. One guarded worker writes two fields for each item into one stub file; scripts do the rest. Neither `texts` verb makes a ClickUp request, and neither starts the worker: the session does. Never Read the run's `texts.md` or the prompt file.

UNVERIFIED: the real worker verb of the planning skill takes a wave number and works only inside a planning run (module docstring of `lib/texts.py`), so it does not take the arguments below. They are this skill's request to the planning side, and the call is tested only against a stand-in driver that records its arguments. The check against the real planning driver has not been made, so a real run can stop here with `E-CLK-WORKER-STALLED`.

## 1. texts --prepare

`texts --run <run folder> --prepare` needs `desired.json`. Among its files:

- `prompts/clickup-text.md`: the worker's prompt, filled from the prompt template. It holds the stub path, the input files, the rules (from `data/jargon.json`) and every issue title inside a marked data block. A filled prompt with an `@@` left stops with cause `prompt-marker` and starts no worker.
- `texts.md` (the stub): first line `Status: incomplete`, then one block per item with the item key, a comment line with its name and two fill markers. `texts-stub.md` is its byte copy.

It then runs the planning skill's driver, found through the team file's `planning_scripts` (`~/.claude/skills/` first, then the project `.claude/skills/`), as a child process: `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeated) --root <dir> --caller-run <run folder> --caller-base <skill base> --caller-config <team file copy>`. The inputs are `desired.json` and the planning run's `handoff/features/<feature id>.md` files that exist. The driver must print one line, `ok` or a short cause word. A cause word, any other answer, a missing or failing driver or a timeout stops with `E-CLK-WORKER-STALLED` and a `cause=`.

On success: `ITERCLICK texts ok agent=<name>`. The step has not ended.

## 2. Start the worker

Start one worker with `Task` or `Agent`, using exactly the `agent=` name. The spawn prompt only names the file to Read first: `<run folder>/prompts/clickup-text.md` (`prompts/clickup-text-r2.md` for the replacement job). Wait for it to return, then run the check.

## 3. texts --check

`texts --run <run folder> --check`. It runs the planning driver's end check (`worker --step S3 --end-check --caller-run <run folder>`) and compares the run folder (outside `guard/` and the verbs' own bookkeeping files) and the iteration's records with what `--prepare` saw. A change is `E-CLK-WORKER-STALLED` with cause `foreign-change`, and the files are named in `record.md`. Cause `install-changed` blocks the run: every later verb of that run refuses it, so start a new run. Then each block is judged by six rules: `stub-changed`, `form`, `jargon`, `links`, `counts` and `names`.

- Pass: `ITERCLICK texts ok result=pass items=<n>`. The first line of `texts.md` becomes `Status: complete` and S3 ends.
- First failure: `ITERCLICK texts ok result=retry failing=<n>` (with `cause=no-output` or `cause=guard-not-run` when that was the reason). Go to step 4.
- Failure of the replacement job: `E-CLK-TEXT-CHECK` naming the item and the rule, or `E-CLK-WORKER-STALLED` with the cause. Both continue with the block's `next`.

## 4. One replacement

`texts --run <run folder> --prepare --retry` writes `prompts/clickup-text-r2.md` (it lists each failing block and its rule), puts the fill markers back in the failing blocks (in every block after `guard-not-run`), and runs the driver for worker id `clickup-text-2`. Start one replacement worker as in step 2, then run `texts --check` once more.

A run that is resumed at S3 starts again at `texts --prepare`, not at `--check`. The same holds after `preview`: its files (`preview.md`, `preview.json`, `changes.json`, `rollover.md`, `handmade.md`) are new in the run folder, so `texts --check` would read them as foreign changes. A stale S3 restarts at `texts --prepare` (`refs/preview.md`).
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/parent-close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/preview.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/receipt.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/rollover.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/status.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/prompts/prompt-clickup-text.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/record.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/texts.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/finish_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-feature.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/301.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/302.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/303.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/304.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/305.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/306.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/307.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/308.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/309.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/310.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/311.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/321.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/322.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/611.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/701.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/702.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-3.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-5.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/1.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/129.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/17.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/35.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration3-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/awaiting_approval.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/complete.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/partial.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/skipped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/stopped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun_replay.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/preview_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/replay_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/runs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_derive.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_drift.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_driver.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_finish.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_verb.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_intake.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_no_write_calls.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview_iteration4.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_real_planning_run.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_resume_status.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_worked_example.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts_verbs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_token_never_leaks.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/verbs.py
## CHANGED-SINCE-START tests/skills/test_iteration_clickup_return_contract.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
index b06cba6e1..49bae3c46 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
@@ -4,12 +4,7 @@ Increment C-2 builds S6 (create the approved items). Increment C-3 builds S7 (th
 
 What the session does now:
 
-- The driver has no `apply` verb and sends no write to ClickUp at any step. After `preview` a run goes to `finish` (`refs/return-contract.md`).
-- A message that asks to create, close, comment on or change anything in ClickUp is answered with "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." and nothing is sent.
+- The driver has no `apply` verb. After `preview` a run goes to `finish` (`refs/return-contract.md`).
+- A message that asks to create, close, comment on or change anything in ClickUp is answered with "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." and no verb is run for it.
 
-Planned, design only and not built:
-
-- Each step would need the recorded line for its part (`E-CLK-NOT-APPROVED` without one), recompute its digest (`E-CLK-APPROVAL-STALE` on a difference), read each task before each write, write once and read back.
-- S6 creates feature items first, then task items under a verified parent, and refuses while an unmapped match exists.
-- S7 posts and verifies a comment before the status write, and closes parents last. S8 applies only the named hand-made actions.
-- Codes of these steps, not raised by any step in this version: `E-CLK-NOT-APPROVED`, `E-CLK-APPROVAL-STALE`, `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT`. `E-CLK-UNMAPPED-MATCH` is today a finding of S2 only (`refs/derive.md`).
+Codes of these steps, not built in this version: `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED` and `E-CLK-DRIFT`. `E-CLK-UNMAPPED-MATCH` is a finding of S2 in this version (`refs/derive.md`); the data file lists S6 for it too.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/approve.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/approve.md
index 051b62c1b..cb97ae564 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/approve.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/approve.md
@@ -4,13 +4,9 @@ Increment C-2 builds the push approval line and the `adopt` and `recreate` rulin
 
 What the session does now:
 
-- An approval line, or any ruling but the iteration key, in a message is answered with this sentence and nothing else: "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." Nothing is recorded and nothing is written.
-- The iteration-key ruling is the one answer this version records (`refs/intake.md`).
-- The codes printed in the approval-lines blocks of the preview files say "not usable yet". Pass none of them to any verb.
-- The driver has no verb that records an approval or a ruling.
+- An approval line, or a ruling other than the iteration-key ruling, in a message is answered with this sentence: "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." The session runs no verb for it.
+- The iteration-key ruling is answered by running `intake` again (`refs/intake.md`).
+- The codes in the approval-lines blocks of the preview files say "not usable yet". Pass none of them to any verb.
+- No verb of this version takes an approval line.
 
-Planned, design only and not built:
-
-- Three run lines: `approved ap-<run id>-push-<code>`, `approved ap-<run id>-rollover-<code>` and `approved ap-<run id>-handmade-<code> h-<nn>[,h-<nn>]`.
-- Only the approver's own chat message, or a coordinator's relay that quotes those words, would count.
-- A line that is not exact, not for this run and code, or not from the approver would be `E-CLK-APPROVAL-REFUSED`; one whose files changed since the preview would be `E-CLK-APPROVAL-STALE`. Neither is raised by an approval step in this version: today `E-CLK-APPROVAL-REFUSED` is raised only for a wrong iteration-key ruling in `intake`.
+Code of this step, not built in this version: `E-CLK-APPROVAL-REFUSED`. In this version `intake` raises it for a refused iteration-key ruling (`refs/intake.md`).
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
index 5bd3c06c9..07ea943ad 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
@@ -1,39 +1,43 @@
 # S2: derive
 
-Read when `derive` is next. `derive --run <run folder>`. Its only ClickUp request is a GET of one task by id. It needs a complete read generation (`refs/read.md`), else `E-CLK-STATE-INVALID`.
+Read when `derive` is next. `derive --run <run folder>`. It needs a complete read generation (`refs/read.md`), else `E-CLK-STATE-INVALID`.
 
 ## The wanted items
 
-- The plan's shape is checked first (`E-CLK-PLAN-SHAPE`, no file of this step is written): a feature item for each feature that holds a story; one task item for each feature and person pair; the issues of the task items equal the plan's stories; every issue is on exactly one task. A person who has a task and no `people` entry in the team file is `E-CLK-CONFIG-INVALID` naming that key path.
-- Each item holds its name, status, priority, tags, department, due date, assignee, its stories and its recovery line (the "Sync reference" line, built only by the skill and never edited). The item key is `["feature", <feature id>]` or `["task", <feature id>, <person id>]`.
-- A kind of write that the team file's `writes` switches off plans no item of that kind.
+- The plan's shape is checked first (`E-CLK-PLAN-SHAPE`), before `desired.json` is written: the feature items are the features that hold a story; there is one task item for each feature and person pair; the issues of the task items equal the plan's stories; each issue is on one task. A person who has a task and no `people` entry in the team file is `E-CLK-CONFIG-INVALID` naming that key path.
+- Each item carries its name, status, priority, tags, department, due date and assignee, its stories and its recovery line (the "Sync reference" line). The item key is `["feature", <feature id>]` or `["task", <feature id>, <person id>]`.
+- An item whose kind of write (create or update) the team file's `writes` switches off is not planned.
 - `derive` does not decide create against unchanged. `preview` does, after the text exists (`refs/preview.md`).
 
 ## The reconcile, read side
 
-Under the writer lock (`E-CLK-RUN-LOCKED` when held), `derive` looks at each item of every iteration under the state root whose last event shows a create that was sent and not settled, against the snapshot of `refs/read.md`:
+`derive` looks at each item of every iteration under the state root whose last event shows a create that was sent and not settled, against the snapshot of `refs/read.md`. A held `writer.lock` is `E-CLK-RUN-LOCKED`.
 
-- exactly one task carries the item's recovery line: it is adopted and read back, and the journal gets the events;
-- two or more carry it: `E-CLK-AMBIGUOUS` (below);
-- none carries it: the item stays `unknown` and is never sent again by this skill. Part 4 of the preview says so.
+- Exactly one task carries the item's recovery line: it is adopted and read back by id.
+- Two or more carry it: `E-CLK-AMBIGUOUS` (below).
+- None carries it: the item stays `unknown`. Part 4 of the preview says so.
+
+The reconcile can append events to an iteration's journal and rebuild its mapping.
 
 ## The unmapped-match finding
 
-A listed task is an unmapped match when its id is in no mapping or journal, no item's duplicates, and no imported receipt, and it either carries a recovery line with this team's slug or has the exact planned name of a create row under its planned parent. It is a finding in part 4 of the preview (`E-CLK-UNMAPPED-MATCH`, kind finding here), never a stop of `derive`. While any finding is open, `no_push` is `true` and the preview prints no push line. The person settles a match by adding the receipt that made it to `receipt_imports` and starting a new run; the `adopt` answer cannot be recorded in this version.
+A listed task is an unmapped match when its id is in no journal or mapping, no item's `duplicates` and no imported receipt, and it either carries a recovery line with this team's slug or has the exact planned name of a create row under its planned parent. It is a finding in part 4 of the preview (`E-CLK-UNMAPPED-MATCH`, a finding here), never a stop of `derive`. While any finding is open, `no_push` is `true` and the preview gives no push code. The person settles a match by adding the receipt that made it to `receipt_imports` and starting a new run; the `adopt` answer cannot be recorded in this version.
 
 ## E-CLK-AMBIGUOUS
 
-- In a `--plan-run` start it is a finding in part 4 of the preview, with no push line.
+- In a `--plan-run` start it is a finding in part 4 of the preview, with no push code.
 - In a run that continues with `--resume` it is a wait: `derive` stops with `ITERCLICK derive wait code=E-CLK-AMBIGUOUS items=<n>` and the block's `escalations` name the tasks that carry one recovery line. Those sentences say to answer with `adopt`. This version cannot record that answer. The person settles the tasks in ClickUp by hand, and the session sends the block's `next`. Say that, and do not send an `adopt` line.
 
 ## Other stops
 
-`E-CLK-STATE-INVALID` when one iteration's journal or mapping cannot be read. `E-CLK-PREVIOUS-MISSING` when the previous iteration has no `mapping.json`.
+- `E-CLK-STATE-INVALID`: an iteration's journal or mapping cannot be read.
+- `E-CLK-PREVIOUS-MISSING`: the previous iteration has no `mapping.json`.
+- `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`: a read-back by id fails other than as not found or refused.
 
 ## What derive writes
 
-`desired.json` (the items, the reconcile results, the findings and `no_push`), `rollover.json` (`refs/rollover.md`) and `handmade.json` (`refs/handmade.md`). The other writes are reconcile events in the iteration journal, the rebuilt mapping, and the step record in the run's `state.json` and `record.md`.
+`desired.json` (the items, the reconcile results, the findings and `no_push`), `rollover.json` (`refs/rollover.md`) and `handmade.json` (`refs/handmade.md`). `refs/return-contract.md` says what a verb leaves besides its own files.
 
 `ITERCLICK derive ok features=<n> tasks=<n> issues=<n> findings=<n> no_push=<true|false> stories=<n> old_items=<n> handmade=<n>`
 
-The counts that must add up are checked before anything is written: `issues` equals the plan's stories, and each is on one task.
+`issues` is the number of the plan's stories.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/handmade.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/handmade.md
index 1145db716..9884a43a1 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/handmade.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/handmade.md
@@ -8,7 +8,7 @@ A task of the search scope (`refs/read.md`) is hand-made when all of these hold:
 
 - its id is in no mapping or journal of any iteration under the state root (the id of a task made twice counts as mapped);
 - its id is in no imported receipt;
-- it carries no recovery line of this team. A task that carries one is an unmapped match (`E-CLK-UNMAPPED-MATCH`, `refs/derive.md`), never a hand-made task.
+- it carries no recovery line of this team. A task that carries one is an unmapped match (`E-CLK-UNMAPPED-MATCH`, `refs/derive.md`), not a hand-made task.
 
 ## Which ones relate to the iteration
 
@@ -22,19 +22,14 @@ Every other hand-made task is listed by name and link under "other tasks in thes
 
 ## What the run keeps
 
-A description is never copied into a file: the run keeps its SHA-256 and the GitHub links found in it, and no log line holds its text. `handmade.md` is headed with the name of the ClickUp user whose view the run has. The run sees only what that user can see: a private task, or one in another list, is in no check.
+A hand-made task's row keeps the SHA-256 of its description, not the text. `handmade.md` is headed with the name of the ClickUp user whose view the run has, and the preview states that the run sees only what that user can see: a private task, or one in another list, is in no check.
 
 ## The two offered actions
 
-Only a related task has offers, each with an id `h-<nn>`:
+Only a related task has offers: `close` and `comment`, each with an id `h-<nn>`. No other action is offered for a hand-made task.
 
-- `close`: a comment, then the closed status.
-- `comment`: a comment only.
-
-No other action is ever offered for a hand-made task: no reassign, rename, text edit, move, tag change or delete.
-
-The comment of each offer is built by `preview` and shown in full in `handmade.md`. It holds one line per story the task links (that story's outcome line, `refs/rollover.md`); when it links no story, one fixed sentence (for `close`: the task is closed as part of the review of the previous iteration; for `comment`: it was reviewed and nothing was changed on it); then "Time logged on this task stays here."; then the line `Sync record: <iteration key> <close|comment> <task id>`.
+The comment of each offer is built by `preview` and shown in full in `handmade.md`. It holds one line per story the task links that has an outcome line (`refs/rollover.md`); when none has, one fixed sentence (for `close`: the task is closed as part of the review of the previous iteration; for `comment`: it was reviewed and nothing was changed on it); then "Time logged on this task stays here."; then the line `Sync record: <iteration key> <close|comment> <task id>`.
 
 ## What this version does with them
 
-Nothing is sent. The offers are a report, and the approval-lines block of the run's `handmade.md` says approvals are not built in this version. A hand-made task that is open under a mapped parent keeps that parent at `leave` in the rollover review. A later version, with a named approval that lists every action id it approves, would apply them (`refs/apply.md`, step S8).
+The offers are a report: the approval-lines block of the run's `handmade.md` says approvals are not built in this version (`refs/return-contract.md` says what a verb leaves). A hand-made task that is open under an old parent keeps that parent at `leave` in the rollover review. S8 (`refs/apply.md`) would apply the offers and is not built in this version.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
index a0670e9f5..dadc3a06a 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
@@ -10,25 +10,26 @@ A push receipt made by hand: a JSON file with a `created` list. Each entry of `r
 
 ## How it is imported
 
-- Under the writer lock, every entry whose file hash does not yet have an `imported` event for every listed ClickUp id is imported once. An id that already has an event of that hash is skipped, so a repeat, or a run that crashed half way, writes no event twice. The import counts as recorded only when every listed id has its event.
-- Each listed task is read once with a ClickUp GET. Its live name and description digests are kept as the base for spotting a hand edit. The journal gets one `imported` event per item and the mapping is rebuilt with origin `imported`.
+- An id that already has an `imported` event of the receipt's file hash is skipped, so a repeat, or a run that stopped half way, writes no event twice. The import counts as recorded only when every listed id has its event.
+- When an entry still has work to import, each of its tasks is read once; the live name and description digests are kept in the event.
+- The journal gets one `imported` event per item and the mapping is rebuilt with origin `imported`.
 - A task that reads not found or refused is journaled `missing` or `inaccessible` after its `imported` event. The import goes on.
 - Items are joined by ClickUp id and issue set, never by name. A person is matched from the receipt's assignee names through the planning names and the team file's `aliases`, then checked against the live assignee ids.
 
 ## This run's own iteration
 
-An entry whose `iteration_id` is this run's must match the wanted items: each receipt subtask holds exactly the issue set of one wanted task, with the same person; each receipt parent is the parent of such tasks that all belong to one wanted feature. Otherwise no event is written and the stop is `E-CLK-IMPORT-UNMATCHED`, which names each problem; an unmatched item would let a later push create its twin. A person who has left the team fails only this case.
+An entry whose `iteration_id` is this run's must match the wanted items: each receipt subtask holds exactly the issue set of one wanted task, with the same person; each receipt parent is the parent of such tasks that all belong to one wanted feature. Otherwise no event is written and the stop is `E-CLK-IMPORT-UNMATCHED`.
 
 ## An earlier iteration
 
-Its items become `legacy-parent` (receipt type story) and `legacy-task` (subtask), keyed `["legacy", <ClickUp id>]`. A person no one matches stays null and the name stays in the event. The iteration joins the team's index; its key can meet the wait `E-CLK-ITERATION-KEY` (`refs/intake.md`).
+Its items become `legacy-parent` (receipt type story) and `legacy-task` (subtask), keyed `["legacy", <ClickUp id>]`. A person no one matches stays null in the event. The iteration joins the team's index; its key can meet the wait `E-CLK-ITERATION-KEY` (`refs/intake.md`).
 
 ## Bare issue numbers
 
-A bare number gets a repository from `default_repo` only when the entry's handoff folder holds a story file of that number with no repository prefix; the `imported` event records `repo_sources`, a map from each such issue (`Owner/Repo#N`) to the word `default-repo`. Otherwise the number is listed in the event's `unresolved_issues` and the story stays `unknown` in the rollover review. A number never matches another repository's issue.
+A bare number gets a repository from `default_repo` only when the entry's handoff folder holds a story file of that number with no repository prefix. The `imported` event then records `repo_sources`, a map from each such issue (`Owner/Repo#N`) to the word `default-repo`; a number that could not be resolved is listed in the event's `unresolved_issues`.
 
 ## Stops
 
-A receipt that cannot be read as JSON, lists no item, or has an item shape this skill does not know is `E-CLK-STATE-INVALID`. A held writer lock is `E-CLK-RUN-LOCKED`. A failed ClickUp read is `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`; a failed read stops the verb before any event of that receipt is written.
-
-An import proves the items exist. This version changes none of them.
+- `E-CLK-STATE-INVALID`: a receipt that cannot be read as JSON, lists no item, or has an item shape this skill does not know.
+- `E-CLK-RUN-LOCKED`: a held lock (`refs/return-contract.md`).
+- `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`: a ClickUp read that fails other than as not found or refused. It stops the verb before any event of that receipt is written.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
index b0656a65e..8dad25b2f 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
@@ -6,40 +6,39 @@ Read when the person starts a run. `intake` takes the start flags and never `--r
 
 ## Team file
 
-- Found by `--config`, else the default path `~/.config/superclaude/iteration-clickup.json`. That file may be a pointer (schema `iteration-clickup-pointer/1`, one key `config_path`, an absolute path or one starting `~/`) to the real team file. One pointer level only; the run keeps a copy of the target.
-- No file: `E-CLK-CONFIG-MISSING`. A rule broken: `E-CLK-CONFIG-INVALID`, naming the key path and never the value.
+- Found by `--config`, else `~/.config/superclaude/iteration-clickup.json`. That file may be a pointer (schema `iteration-clickup-pointer/1` and the key `config_path`, an absolute path or one starting `~/`) to the real team file. One pointer level; the run keeps a copy of the real file.
+- No file, or a pointer whose target is missing: `E-CLK-CONFIG-MISSING`. A rule broken: `E-CLK-CONFIG-INVALID`, naming the key path and never the value.
 
 ## The iteration-key ruling
 
-When the block's `stop` is `E-CLK-ITERATION-KEY`, the approver answers with the ruling line of `escalations`. Run the same start command again with the line and the person's words:
+When the block's `stop` is `E-CLK-ITERATION-KEY`, the approver answers with the ruling line in `escalations`. Run the same start command again with that line and the person's words:
 
 `intake ... --ruling "iteration-key <iteration id> <key>" --source "<the person's quoted words>" --by <approver person id> --channel chat|relay --at <time>`
 
-- For a relay add `--relayed-by <coordinator name>`. Without `--ruling`, any of these flags is a usage error; with it, `--source`, `--by`, `--channel` and `--at` are all required.
-- `--by` must be the team file's `approver`, a relay needs `--relayed-by`, and the key must be one an iteration already has. Any miss is `E-CLK-APPROVAL-REFUSED` and nothing is recorded.
-- For an iteration that has no key yet, the ruling is recorded in the team's iteration index with its quoted words and binds the iteration to that key; one that already has a key keeps it and records nothing. No other ruling is built in this version.
+- For a relay add `--relayed-by <coordinator name>`. Without `--ruling` these flags are a usage error; with it `--source`, `--by`, `--channel` and `--at` are required.
+- `--by` must be the team file's `approver`: else `E-CLK-APPROVAL-REFUSED`.
+- For an iteration with no key yet, the ruling is recorded in the team's iteration index with its quoted words and binds the iteration to that key. A relay without `--relayed-by`, or a key no iteration has, is `E-CLK-APPROVAL-REFUSED` and nothing is recorded. An iteration that already has a key keeps it and records nothing.
+- No other ruling is built in this version.
 
 ## The run folder path
 
-The `ok` line prints `run=` and `key=` and no path. Build the folder by the router's rule: `<state root>/<key>/runs/<run id>`.
-
-`intake` is never run with `--run`. When `resume` prints `next=intake`, S0 never finished in that run: start again with `--plan-run`.
+The `ok` line prints `run=` and `key=` and no path. Build the folder by the router's rule: `<state root>/<key>/runs/<run id>`. When `resume` prints `next=intake`, S0 did not finish in that run: start again with `--plan-run`.
 
 ## Order of S0
 
-Nothing is written before step 5. Every request to ClickUp is a read.
+Before step 6 there is no run folder, so no run file is written there; `refs/return-contract.md` says what a stop leaves.
 
 1. The team file loads and validates.
-2. The ClickUp token variable is set (its value is not read): else `E-CLK-NO-TOKEN`.
+2. The ClickUp token is set (its value is not read): else `E-CLK-NO-TOKEN`.
 3. The agent file `text_worker` names exists (project `.claude/agents/` first, then `~/.claude/agents/`) and so does the planning driver `planning_scripts` names (`~/.claude/skills/` first, then the project `.claude/skills/`): else `E-CLK-NEEDS-PLAN-SKILL`.
 4. The planning run passes the intake test: waves 0 to 12 ended (a record line `wave <n> not built in this version` counts), its plan approval row holds the plan hash it has now, and `facts.json` holds this iteration's id, title and start date. The first condition that fails is named in `E-CLK-PLAN-NOT-READY`; an unknown file shape is `E-CLK-PLAN-SHAPE`; no end date is `E-CLK-NO-DUE-DATE`.
-5. The state root exists and is writable (else `E-CLK-STATE-INVALID`). Under the writer lock (held: `E-CLK-RUN-LOCKED`) the iteration key is looked up or assigned (a ruling given with the start applies here). A key or dates that belong to another iteration are the wait `E-CLK-ITERATION-KEY`, and no run folder is made.
-6. The run folder, `run.lock`, the `record.md` stub, `config.lock.json` (every later verb reads this copy) and `facts.json` are made.
+5. The state root exists, is writable and sits in no git checkout (else `E-CLK-STATE-INVALID`). The iteration key is looked up or assigned (a ruling given with the start applies here; a held `writer.lock` is `E-CLK-RUN-LOCKED`). A key or dates that belong to another iteration are the wait `E-CLK-ITERATION-KEY`, and no run folder is made.
+6. The run folder and its first files are made: `state.json`, the `record.md` stub, `run.lock`, `config.lock.json` (the verbs with `--run` read this copy of the team file) and `facts.json`.
 7. The token's ClickUp user must be the team file's `writer`: else `E-CLK-WRITER` (`E-CLK-AUTH` when ClickUp refuses the token).
-8. The target list reads, sits in `folder_id` and holds the `status_open` and `status_closed` words (`E-CLK-LIST`; a missing word is `E-CLK-CONFIG-INVALID` naming the key). The workspace roster reads; the approver is the plan's approver and each person with a task has a `people` entry on the roster (`E-CLK-CONFIG-INVALID` naming the key path). A due time the time zone skips or repeats on the end date is `E-CLK-CONFIG-INVALID` naming `due_local_time`. A failed read is `E-CLK-READ` or `E-CLK-RATE-LIMITED`.
+8. The target list reads, sits in `folder_id` and holds the `status_open` and `status_closed` words (`E-CLK-LIST`; a missing word is `E-CLK-CONFIG-INVALID` naming the key). The workspace roster reads; the approver is the plan's approver and each person with a task has a `people` entry on the roster (`E-CLK-CONFIG-INVALID` naming the key path). A due time that the time zone skips or repeats on the end date is `E-CLK-CONFIG-INVALID` naming `due_local_time`. Another failed read is `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`.
 9. `inputs/plan-projection.json` is written.
 10. Each receipt of `receipt_imports` not yet imported is imported (`refs/import.md`).
-11. The previous iteration is resolved: the `--previous` folder, else the index entry with the latest end date before this start; `--previous none` records none. A named folder no record names, or a previous iteration with no `mapping.json`, is `E-CLK-PREVIOUS-MISSING`. With no flag and no earlier entry the line says `previous=not-named` and part 4 of the preview holds the sentence that gives both commands to start again.
+11. The previous iteration is resolved: the `--previous` folder, else the index entry with the latest end date before this start; `--previous none` records none. A named folder no record names, or a previous iteration with no `mapping.json` or no handoff folder on record, is `E-CLK-PREVIOUS-MISSING`. With no flag and no earlier entry the line says `previous=not-named` and part 4 of the preview holds the sentence that gives both commands to start again.
 12. `inputs/previous-projection.json` is written.
 
 `ITERCLICK intake ok run=<run id> key=<key> imported=<n> skipped=<n> unmatched=0 previous=<flag|index|none|not-named>`
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
index 20a501e8f..5bc38266f 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
@@ -2,33 +2,31 @@
 
 Read when `preview` is next. `preview --run <run folder>` makes no request to ClickUp or GitHub. Never Read the run's `preview.md`, `rollover.md` or `handmade.md`: the person reads them, and the session only relays their paths. Build each path from the run folder.
 
-It needs `desired.json`, `rollover.json`, `handmade.json`, the read snapshot `desired.json` names and a `texts.md` whose first line is `Status: complete`. Anything else is `E-CLK-STATE-INVALID` and none of the files below is written.
+It reads `desired.json`, `rollover.json`, `handmade.json`, the read snapshot `desired.json` names and a `texts.md` whose first line is `Status: complete`. A missing or unreadable input, or a `texts.md` that is not complete, is `E-CLK-STATE-INVALID`, and no file below is written.
 
 ## What it writes
 
 - `preview.md`: the plain-English report, with five parts (below) and one approval-lines block.
-- `rollover.md`: every story with its outcome and rule, every old item with its action and full comment, the changes to items of this iteration, the tasks made twice; one approval-lines block (`refs/rollover.md`).
+- `rollover.md`: the review of the stories, the old items with the action and full comment of each, the changes to items of this iteration and the tasks made twice; one approval-lines block (`refs/rollover.md`).
 - `handmade.md`: the related hand-made tasks with their offers, then the others (`refs/handmade.md`); one approval-lines block.
 - `preview.json`: one create row `p-<nn>` for each item to create, with the whole body that a later version would send. A task row requires its feature row.
-- `changes.json`: one row `r-<nn>` for each `update-text`, `close`, `comment` and `close-duplicate` change, with the value seen now and the comment.
+- `changes.json`: one row `r-<nn>` for each `update-text`, `close`, `comment` and `close-duplicate` change, with what was seen on the task and the comment.
 - `handmade.json`: derive's file, with the full comment added to each offer.
 
-Every item's text is the rendering of the item template, byte for byte, with the worker's two fields in it. Rebuilding with nothing new gives identical files.
-
 ## The parts of preview.md
 
-- Part 0: the premises: the target list, whether it is the previous iteration's list, the iteration dates and the due date, the state folder, the writer's view of ClickUp, and what the "Sync reference" line of every item is for.
-- Part 1: the items to create, each with its full text; those already in ClickUp and unchanged; planned issues already closed on GitHub (the plan is stale for them); a note when no push line is offered.
+- Part 0: what the run assumes: the target list and whether it is the previous iteration's list, the dates, the state folder, whose view of ClickUp the run has, and what the "Sync reference" line is for.
+- Part 1: the items to create, each with its full text; those already in ClickUp and unchanged; planned issues already closed on GitHub (the plan is stale for them); a note when no push code is offered.
 - Part 2: the rollover counts and one line per change.
 - Part 3: the related hand-made tasks and the offered ids.
-- Part 4: the findings (an unmapped match, an ambiguous or lost create, a mapped item that reads missing or refused, a text edited by hand, unsettled stories, a missing previous iteration), then the reads still UNVERIFIED in this version. Each such read is a ClickUp read that has not been checked against live ClickUp.
+- Part 4: the findings (for example an unmapped match, an ambiguous or lost create, a mapped item that reads missing or refused, a text edited by hand, unsettled stories, a previous iteration that is not named), then the reads still UNVERIFIED in this version. Each such read is a ClickUp read that has not been checked against live ClickUp.
 
 ## The codes
 
-Each file ends with its approval-lines block. A code is 12 lower-case hex characters, and a code appears only inside that block. The block says approvals are not built in this version. Its lines read `push: <code> (not usable yet)`, `push: no code, because a finding in part 4 is open`, or `<part>: nothing to approve`. `preview.md` holds the push, rollover and hand-made lines; `rollover.md` holds the rollover line; `handmade.md` the hand-made line. The codes are also stored in `state.json`. A code is a digest of its files, so any change to a bound file gives a new code.
+Each of the three files ends with its approval-lines block. A code is 12 lower-case hex characters, and a code appears only inside that block. The block says approvals are not built in this version. Its lines read `push: <code> (not usable yet)`, `push: no code, because a finding in part 4 is open`, or `<part>: nothing to approve`. `preview.md` holds the push, rollover and hand-made lines; `rollover.md` holds the rollover line; `handmade.md` the hand-made line. The codes are also kept in `state.json`, where the result block reads them. A code is a digest of the files it binds, so a change to one of them gives a new code.
 
 `ITERCLICK preview ok items=<n> creates=<n> unchanged=<n> updates=<n> changes=<n> handmade=<n> findings=<n> no_push=<true|false> pending_reads=<n>`
 
 ## After preview
 
-The new files of S4 are in the run folder, so `texts --check` run now would read them as foreign changes. A stale S3 restarts at `texts --prepare` (`refs/texts.md`), and `resume` sends it there. The next verb is `finish`.
+A `texts --check` run now would read the files of S4 as foreign changes, so a stale S3 restarts at `texts --prepare` (`refs/texts.md`), and `resume` sends it there. The next verb is `finish`.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
index 4a5796f37..bb43501af 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
@@ -1,10 +1,10 @@
 # S1: read
 
-Read when `read` is next. `read --run <run folder>`. It sends ClickUp GET requests and read-only GitHub calls. It writes its data under `live/`, and records the step in the run's `state.json` and `record.md` like every verb.
+Read when `read` is next. `read --run <run folder>`. It writes `live/github-<n>.json` and `live/clickup-<n>.json`.
 
 ## The search scope
 
-The target list, then every list that a mapping under the state root names (for an iteration whose mapping is not rebuilt yet, the lists of its journal events). It comes from the records and is never typed.
+The target list, then every list that a mapping under the state root names (for an iteration whose mapping is not rebuilt yet, the lists of its journal events). It comes from the records and is not typed.
 
 ## The listing
 
@@ -13,29 +13,29 @@ The target list, then every list that a mapping under the state root names (for
 
 ## When a task counts as closed
 
-Its `status.type` is `closed` or `done`, or its `date_closed` is set. The status word never decides, and neither does the listing a task came in.
+Its `status.type` is `closed` or `done`, or its `date_closed` is set. The status word does not decide, and neither does the listing a task came in.
 
 ## Direct reads
 
-Each ClickUp id that a mapping or journal under the state root holds and the listing did not show is read by id. Not found is recorded as `missing`, refused as `inaccessible`. Neither stops the verb, and neither is taken as a deletion.
+Each ClickUp id that a mapping or journal under the state root holds and the listing did not show is read by id. Not found is recorded as `missing`, refused as `inaccessible`. Neither stops the verb.
 
-A task row holds its name, parent, list, status word and type, closed flag, assignee ids, tags, link, creator id, the SHA-256 of its description, the GitHub issue links found in it and its recovery line. A description's text is never stored.
+A row keeps the SHA-256 of a task's description and the GitHub issue links found in it, not the description text.
 
 ## GitHub
 
-Every story of the new plan and of the previous iteration that has a repository (`Owner/Repo#N`) is read once, through the read-only GitHub helper (three tries, one and two seconds apart). A story that is a bare number with no repository is not read. A failed read is recorded as `failed` for that story and is not a stop: `derive` then gives the story the outcome `unknown`.
+Every story of the new plan and of the previous iteration that has a repository (`Owner/Repo#N`) is read once, through the GitHub read helper (`lib/gh_read.py`; three tries, one and two seconds apart). A story that is a bare number with no repository is not read. A failed read is recorded as `failed` for that story and is not a stop: `derive` then gives the story the outcome `unknown`.
 
 ## Files and generations
 
-`live/github-<n>.json` and then `live/clickup-<n>.json` are written whole, `<n>` being the next free number. An earlier generation stays. `derive` reads the highest generation that has both files, so a half-written one is passed over. `resume --refresh` marks S1 and every later step stale so that the next `read` writes a new generation.
+`live/github-<n>.json` and then `live/clickup-<n>.json` are written whole, `<n>` being the next free number. An earlier generation stays. `derive` reads the highest generation that has both files, so a half-written one is passed over. When S0 has finished, `resume --refresh` marks S1 and the later steps unfinished, so `read` runs again and writes a new generation.
 
 ## Stops
 
-- `E-CLK-AUTH`: ClickUp answered 401 or 403.
-- `E-CLK-RATE-LIMITED`: ClickUp answered 429 and the helper's one wait did not clear it. The line carries `retry_after`. Continue with the block's `next`.
-- `E-CLK-READ`: any other failed ClickUp read, or an answer that is not JSON. Continue with the block's `next`.
-- `E-CLK-STATE-INVALID`: a file of the run folder that `read` needs is missing or unreadable.
+- `E-CLK-AUTH`: ClickUp refused the token.
+- `E-CLK-RATE-LIMITED`: ClickUp answered 429 and the helper's wait and one retry did not get past it. The line carries `retry_after`. Continue with the block's `next`.
+- `E-CLK-READ`: another failed ClickUp read (a network failure, an HTTP error or an answer that is not JSON). Continue with the block's `next`.
+- `E-CLK-STATE-INVALID`: a run file or the state root that `read` needs is missing or unreadable.
 
-When a read stops the verb, no `live/` file is written; the stop is still recorded in `state.json` and `record.md`.
+When a read stops the verb, no `live/` file is written (`refs/return-contract.md` says what a stop leaves).
 
 `ITERCLICK read ok generation=<n> tasks=<listed> direct=<n> missing=<n> inaccessible=<n> stories=<n> github_failed=<n>`
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
index 30fc37701..54641011d 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
@@ -1,28 +1,36 @@
 # S9 and the result block
 
-Read at S9, and at every stop of a `--plan-run` start.
+Read at S9, and at every stop of a `--plan-run` start. This ref says what a verb leaves behind besides its own named files; the other refs point here for it.
+
+## What a verb leaves behind
+
+- A step record (a line in `record.md` and the step's entry in `state.json`): once a run folder is attached and the verb is not `status`, which is read only. A verb that cannot take `run.lock` (a held lock is `E-CLK-RUN-LOCKED`) is not attached and writes nothing in that run. `intake` makes its run folder at step 6, so a stop before it records nothing in a run folder.
+- `result.md`: at a stop or wait, and when `finish` ends ok, only with a run folder attached and never for `status`.
+- The contract file (below): on a `--plan-run` start, at a stop or wait and at `finish`, also before the run folder exists. It is skipped when the planning folder is missing or cannot be written. `resume` and `status` take forms that never write it.
+- `run.lock` is released at a stop and after `finish` or `status`. `writer.lock` is held for one step and released after it, also after a failure. A lock that exists is `E-CLK-RUN-LOCKED`.
+- The ClickUp client of the run verbs has no write entry, so it can only read.
 
 ## finish
 
-`finish --run <run folder>` ends a run. It takes one fresh listing of the search scope (GET only; a listing stopped by the page cap is a note in `result.md`, not a stop), rebuilds `receipt.json` from the iteration's mapping and the journal events of this run, writes `result.md`, sets the first line of `record.md` (`Status: complete` only for the outcome `complete`, else `Status: incomplete`) and runs the planning driver's cleanup form once. It sends no write and deletes nothing.
+`finish --run <run folder>` ends a run. It takes one fresh listing of the search scope (a listing that stops at the page cap is a note in `result.md`, not a stop), writes `receipt.json`, sets the first line of `record.md` (`Status: complete` for the outcome `complete`, else `Status: incomplete`) and runs the planning driver's cleanup form once.
 
-- A task made twice is `E-CLK-DUPLICATE-FOUND`, a finding: the outcome is `partial`. The person closes the extra task by hand with a comment and never deletes it.
-- `receipt.json` holds ids, links, names and issue keys only. `result.md` and the record name its path; the person copies it beside the published handoff, because the skill writes inside no checkout.
+- A task made twice is `E-CLK-DUPLICATE-FOUND`, a finding: the outcome is `partial`. The person closes the extra task by hand with a comment and does not delete it.
+- `result.md` and the record line name the path of `receipt.json`; the person copies it beside the published handoff.
 - `ITERCLICK finish <ok|wait> outcome=<word> created=<n> closed=<n> changed=<n> duplicates=<n> unknown=<n> scan=<complete|incomplete>`
 
 ## resume and status
 
-`resume --run-id <run id>` finds the run under the state root (the team file must be the run's own, else `E-CLK-CONFIG-INVALID`; no run is `E-CLK-RUN-NOT-FOUND`), takes `run.lock` (held is `E-CLK-RUN-LOCKED`; only `--take-over` with the person's quoted words moves it) and refuses a changed planning plan with `E-CLK-PLAN-NOT-READY` (start a new `--plan-run`). It marks the first unfinished or stale step and every later one unfinished, and sends no request: `ITERCLICK resume ok run=<id> next=<verb|none> stale=<steps|none> refresh=<true|false>`, plus `mode=prepare` when `next=texts`. Run the verb `next` names with `--run <run folder>` (with `--prepare` for `next=texts`), then the later verbs in table order, ending with `finish`. `--refresh` makes the next `read` write a new generation.
+`resume --run-id <run id>` finds the run under the state root (the team file must be the run's own, else `E-CLK-CONFIG-INVALID`; no run is `E-CLK-RUN-NOT-FOUND`), takes `run.lock` (a held lock is `E-CLK-RUN-LOCKED`; `--take-over` with the person's quoted words moves it) and refuses a changed planning plan with `E-CLK-PLAN-NOT-READY` (start a new `--plan-run`). It marks the first unfinished or stale step and the later recorded ones unfinished, and makes no request: `ITERCLICK resume ok run=<id> next=<verb|none> stale=<steps|none> refresh=<true|false>`, plus `mode=prepare` when `next=texts`. Run the verb `next` names with `--run <run folder>` (with `--prepare` for `next=texts`), then the later verbs in table order, ending with `finish`.
 
-`status --run-id <run id>` makes ClickUp GET requests only, writes one new `status/<stamp>.md` and prints the block. It sends no GitHub call and changes no other file.
+`status --run-id <run id>` reads live ClickUp again, writes one new `status/<stamp>.md` and prints the block. It makes no GitHub call and records no step; besides `run.lock` it writes no other file.
 
 ## The result block
 
-Every stop and wait, and `finish` and `status` when they end well, print one block last, once. A verb that prints it, `status` excepted, also writes it to `result.md`. Root key `iteration_clickup_return`, ten keys:
+A verb that stops or waits, and `finish` and `status` when they end well, print one block last (a usage error prints none). Root key `iteration_clickup_return`, ten keys:
 
-`run`; `step` (the last step whose end check held, or null); `outcome`; `preview` (absolute path of `preview.md`, or null); `codes` (`push`, `rollover`, `handmade`: 12 hex characters or null); `counts` (nine counts: `create`, `unchanged`, `update`, `close`, `comment`, `reassign`, `leave`, `handmade`, `unknown`; `reassign` and `leave` stay 0 in this version); `waits`; `escalations` (one sentence for each item that waits on a person); `stop` (a code or null); `next`.
+`run`; `step` (the last step recorded as ended, or null); `outcome`; `preview` (absolute path of `preview.md`, or null); `codes` (`push`, `rollover`, `handmade`: 12 hex characters or null); `counts` (nine counts: `create`, `unchanged`, `update`, `close`, `comment`, `reassign`, `leave`, `handmade`, `unknown`; `reassign` and `leave` stay 0 in this version); `waits`; `escalations` (plain sentences for the person); `stop` (a code or null); `next`.
 
-`outcome` is `awaiting-approval`, `complete`, `partial`, `skipped` (only `E-CLK-NO-TOKEN` and `E-CLK-CONFIG-MISSING`) or `stopped` (every other stop). `finish` picks it (a stop sets `stopped` or `skipped`, and `status` picks by its own rule): `partial` when a task is made twice, an item is `unknown`, or a step before S9 is unfinished or has a changed input (exit 1); else `awaiting-approval` when `waits` is not empty (line `wait`, exit 5); else `complete` (exit 0). `next` of `finish` is null for `complete`, else `/sc:iteration-clickup --resume <run id>` (with `--config <path>` when the run started with one) followed by `(read <preview path> first)` when `preview.md` exists. A stop that a person fixes and resumes (`E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK`, `E-CLK-AMBIGUOUS`) gives the same resume command; any other stop gives the `--plan-run` start command, and `E-CLK-ITERATION-KEY` adds the ruling line to send.
+`outcome` is `awaiting-approval`, `complete`, `partial`, `skipped` (`E-CLK-NO-TOKEN` and `E-CLK-CONFIG-MISSING`) or `stopped` (every other stop). `finish` picks it: `partial` when a task is made twice, an item is `unknown`, or a step before S9 is unfinished or has a changed input (exit 1); else `awaiting-approval` when `waits` is not empty (line `wait`, exit 5); else `complete` (exit 0). `status` picks by its own rule (below). `next` of `finish` is null for `complete`, else `/sc:iteration-clickup --resume <run id>` (with `--config <path>` when the run started with one), then `(read <preview path> first)` when `preview.md` exists. A stop a person fixes and resumes (`E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK`, `E-CLK-AMBIGUOUS`) gives the same resume command; any other stop gives the `--plan-run` start command, and `E-CLK-ITERATION-KEY` adds the ruling line to send.
 
 ## Which verb prints which waits
 
@@ -30,13 +38,13 @@ Every stop and wait, and `finish` and `status` when they end well, print one blo
 - `finish` on a `--resume` start: one entry for each code held, in the order `push approval`, `rollover approval`, `hand-made approval`; with no code but such a finding, `["preview approval"]`; else empty.
 - `status`, on an ok line: `complete` and empty when no step is unfinished; `awaiting-approval` with `["preview approval"]` when S9 is the first unfinished step and a code is held; else `partial` and empty.
 - `intake` stopped by `E-CLK-ITERATION-KEY`: `["iteration-key ruling"]`.
-- Every other stop or wait, `E-CLK-AMBIGUOUS` included: `waits` is empty and the wait is the `stop` code.
+- Any other stop or wait, `E-CLK-AMBIGUOUS` included, has no `waits` entry of its own: the wait is the `stop` code.
 
 In this version a non-empty `waits` of `finish` or `status` comes with the escalation "Approvals are not built in this version, so this preview is a report only" (first, in `finish`). The codes are "not usable yet". The iteration-key wait carries the ruling line to send instead.
 
 ## The contract file
 
-`<planning run dir>/clickup/return-contract.yaml` is the only file this skill writes in a planning run folder. On a `--plan-run` start, each verb that stops, and `finish`, write it whole (temporary file, then rename); nothing is written when that folder does not exist. `--resume` and `--status` never write it, and the session never does. Keys: `worker_contract_version` (`"1"`), `worker_status`, `command` (the start command), `report_path` (absolute `preview.md`, else `result.md`, else null; null for the iteration-key stop), `artifacts` (always empty), `blocked_question` (always null), `reason`, then the block above.
+`<planning run dir>/clickup/return-contract.yaml` is written whole (temporary file, then rename). Keys: `worker_contract_version` (`"1"`), `worker_status`, `command` (the start command), `report_path` (absolute `preview.md`, else `result.md`, else null; null for the iteration-key stop), `artifacts` (an empty list), `blocked_question` (null), `reason`, then the block above.
 
 | outcome | stop | `worker_status` | `reason` |
 |---|---|---|---|
@@ -48,8 +56,4 @@ In this version a non-empty `waits` of `finish` or `status` comes with the escal
 | `stopped` | any other code | `failed` | the code |
 | `stopped` | none (an unexpected end) | `failed` | `unexpected` |
 
-`blocked` is never written. The planning skill is meant to read only `worker_status`, `report_path`, `waits` and `next`; its own call is not built yet.
-
-## What the skill reads of a planning run
-
-The files and keys are listed in `READ_CONTRACT` of `scripts/lib/inputs.py` (`iteration-plan-read/1`). The built planning run lacks some keys of that contract, so they are UNVERIFIED against a real run and are not read: `waves.<n>.ended` and `plan_hash` in `state.json`, the iteration id and dates in `plan/map.json`, and the `handoff/features/` files (a missing one is recorded as omitted). The plan hash is recomputed here.
+`worker_status` is `succeeded`, `partial` or `failed`.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md
index 9f820206f..7d84dec60 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md
@@ -1,14 +1,14 @@
 # The rollover review (report text only)
 
-Read at S2 when `derive` has run, and again at S4. The review is a pure function of the files `derive` read: no model judges an outcome. In this version it only reports: `derive` writes `rollover.json`, `preview` writes the run's own `rollover.md` and `changes.json`, and nothing is sent to ClickUp. Never Read the run's `rollover.md` or `rollover.json`: give the person the path of the run's `rollover.md`.
+Read at S2 when `derive` has run, and again at S4. The review is a pure function of the files `derive` read: no model judges an outcome. `derive` writes `rollover.json`; `preview` writes the run's own `rollover.md` and `changes.json`. Never Read the run's `rollover.md` or `rollover.json`: give the person the path of the run's `rollover.md`.
 
 ## Which stories are reviewed
 
-The union of: every issue of every item in the previous iteration's mapping (or imported receipt); every story of the previous handoff's `stories.json`; every story file in its `stories/` folder that `stories.json` omits (with a warning); every story of the new plan. Each gets one outcome, or `unclear` or `unknown`, and the rule that fired. A story with no old item changes nothing in ClickUp.
+The union of: every issue of every item in the previous iteration's mapping; every story of the previous handoff's `stories.json`; every story file in its `stories/` folder that `stories.json` omits (with a warning); every story of the new plan. Each gets one outcome, or `unclear` or `unknown`, and the rule that fired.
 
-## Evidence, strongest first
+## Evidence
 
-An approver ruling (`handled`, `decided`; this version records none); live GitHub (state, state reason, the repository it is returned under); the new plan; the old mapping or receipt; the old item's live ClickUp state, which only says whether a write is still needed.
+An approver ruling (`handled`, `decided`; this version records none), live GitHub (state, state reason, the repository it is returned under), the new plan and the old mapping.
 
 ## Outcome rules (the first that fits wins)
 
@@ -22,24 +22,22 @@ An approver ruling (`handled`, `decided`; this version records none); live GitHu
 9. Open, in both plans, same person: `rolled-over-unchanged`. 10. Open, in both plans, another person: `rolled-over-reassigned`.
 11. Open, only in the new plan: `newly-planned`. 12. Open, only in the previous plan: `dropped`.
 
-UNVERIFIED: whether GitHub reports a transfer (rule 4) or a duplicate close (rule 5) in the form these rules read.
+UNVERIFIED: whether GitHub reports a transfer (rule 4) or a duplicate close (rule 5) in the form these rules read; the tests of the GitHub helper use a fake runner.
 
-A planned story that GitHub shows closed gets its outcome from GitHub and is a finding in part 1 of the preview: the plan is stale for it, and the person refreshes the planning run before anything is pushed.
+A planned story that GitHub shows closed gets its outcome from GitHub, and part 1 of the preview notes that the plan is stale for it: the person refreshes the planning run before anything is pushed.
 
 ## Action for each old item
 
 | Old item | Action | Report text |
 |---|---|---|
-| every story has an outcome, none `unclear` or `unknown` | `close` | one comment line per story, then "Time logged on this task stays here.", then the line `Sync record: <iteration key> close <task id>` |
+| every story has an outcome, none `unclear` or `unknown` | `close` | one comment line per story that has an outcome line, then "Time logged on this task stays here.", then the line `Sync record: <iteration key> close <task id>` |
 | any story `unclear` or `unknown`, or a `keep` ruling | `leave` | the review names the story and what would settle it |
-| already closed live | `comment` | the same comment, with no status line |
-| a parent (feature or legacy parent) | `close` last | only when every subtask read by id is closed or is being closed by this review; else `leave` (also when its subtasks were not read); its comment gives the count and the new tasks that carry the work |
-| a task made twice | `close-duplicate` | a comment that names the task that tracks the work |
+| already closed live | `comment` | the same comment with the line `Sync record: <iteration key> comment <task id>`, and no status line |
+| a parent (feature or legacy parent) | `close`, after its tasks | only when every subtask read by id is closed or is being closed by this review; else `leave` (also when its subtasks were not read); its comment gives the count and the new tasks that carry the work |
+| a task a mapping lists as made twice and not yet closed | `close-duplicate` | a comment that names the task that tracks the work, then the closed status |
 
-`reassign` is never offered in this version: a ruling for it is not applied and the item is left.
+`reassign` is not offered in this version: a `reassign` ruling is not applied and the item is left.
 
-## The closing order (what a later version would do)
+## The order of the changes
 
-Task items first, then tasks made twice, then parents. For each: post the comment and verify it by its marker line; only then write the status word `status_closed` of the team file; read it back. A comment never says the task is closed, so it stays true if the status write is refused. An old item whose comment names a new task that does not exist yet is not attempted. Nothing of this is built here: `changes.json` rows are a report.
-
-Never done to an old item: delete it, move or delete its time, reopen it, re-parent it.
+`changes.json` lists the changes in the order a later version would work them: updates to items of this iteration, old tasks, tasks made twice, then parents. A comment that names a new task's link depends on that task's create row. Nothing in this version sends them: `changes.json` rows are a report.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
index 99d6cab08..6f0f48428 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
@@ -1,34 +1,34 @@
 # S3: the item text
 
-Read when `texts` is next. One guarded worker writes two fields for each item into one stub file; scripts do everything else. Neither `texts` verb sends a request to ClickUp, and neither starts the worker: the session does. Never Read the run's `texts.md` or the prompt file.
+Read when `texts` is next. One guarded worker writes two fields for each item into one stub file; scripts do the rest. Neither `texts` verb makes a ClickUp request, and neither starts the worker: the session does. Never Read the run's `texts.md` or the prompt file.
 
-UNVERIFIED: the real worker verb of the planning skill takes a wave number and works only inside a planning run, so it does not take the arguments below. They are this skill's request to the planning side, and the call is tested only against a stand-in that records its arguments. The check against the real planning driver has not been made, so a real run can stop here with `E-CLK-WORKER-STALLED`.
+UNVERIFIED: the real worker verb of the planning skill takes a wave number and works only inside a planning run (module docstring of `lib/texts.py`), so it does not take the arguments below. They are this skill's request to the planning side, and the call is tested only against a stand-in driver that records its arguments. The check against the real planning driver has not been made, so a real run can stop here with `E-CLK-WORKER-STALLED`.
 
 ## 1. texts --prepare
 
-`texts --run <run folder> --prepare` needs `desired.json`. It writes, in the run folder:
+`texts --run <run folder> --prepare` needs `desired.json`. Among its files:
 
-- `prompts/clickup-text.md`: the worker's prompt, filled from the prompt template. It holds the stub path, the input files, the rules (the closed list of `data/jargon.json`) and every issue title inside a marked data block. A filled prompt with an `@@` left stops with cause `prompt-marker` and starts no worker.
+- `prompts/clickup-text.md`: the worker's prompt, filled from the prompt template. It holds the stub path, the input files, the rules (from `data/jargon.json`) and every issue title inside a marked data block. A filled prompt with an `@@` left stops with cause `prompt-marker` and starts no worker.
 - `texts.md` (the stub): first line `Status: incomplete`, then one block per item with the item key, a comment line with its name and two fill markers. `texts-stub.md` is its byte copy.
 
-It then runs the planning skill's driver, found through the team file's `planning_scripts` (`~/.claude/skills/` first, then the project `.claude/skills/`), as a child process: `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeated) --root <dir> --caller-run <run folder> --caller-base <skill base> --caller-config <team file copy>`. The inputs are `desired.json` and the planning run's `handoff/features/<feature id>.md` files that exist. The driver must print one line, `ok` or a one-word cause. Any other answer, a missing or failing driver or a timeout stops with `E-CLK-WORKER-STALLED` and a `cause=`.
+It then runs the planning skill's driver, found through the team file's `planning_scripts` (`~/.claude/skills/` first, then the project `.claude/skills/`), as a child process: `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeated) --root <dir> --caller-run <run folder> --caller-base <skill base> --caller-config <team file copy>`. The inputs are `desired.json` and the planning run's `handoff/features/<feature id>.md` files that exist. The driver must print one line, `ok` or a short cause word. A cause word, any other answer, a missing or failing driver or a timeout stops with `E-CLK-WORKER-STALLED` and a `cause=`.
 
 On success: `ITERCLICK texts ok agent=<name>`. The step has not ended.
 
 ## 2. Start the worker
 
-Start one worker with `Task` or `Agent`, using exactly the `agent=` name. The spawn prompt only names the file to Read first: `<run folder>/prompts/clickup-text.md` (`prompts/clickup-text-r2.md` for the replacement job). It adds nothing else. Wait for it to return, then run the check. No other worker is ever started.
+Start one worker with `Task` or `Agent`, using exactly the `agent=` name. The spawn prompt only names the file to Read first: `<run folder>/prompts/clickup-text.md` (`prompts/clickup-text-r2.md` for the replacement job). Wait for it to return, then run the check.
 
 ## 3. texts --check
 
-`texts --run <run folder> --check`. It runs the planning driver's end check (`worker --step S3 --end-check --caller-run <run folder>`) and compares every run file but the verbs' own records and `guard/`, plus the iteration's journal, mapping and rulings file and the team index, with what `--prepare` saw. A change is `E-CLK-WORKER-STALLED` with cause `foreign-change`; the files are named in `record.md` and left as found. Cause `install-changed` blocks the run: every later verb refuses it, so start a new run. Then each block is judged by six rules: `stub-changed`, `form`, `jargon`, `links`, `counts` and `names`.
+`texts --run <run folder> --check`. It runs the planning driver's end check (`worker --step S3 --end-check --caller-run <run folder>`) and compares the run folder (outside `guard/` and the verbs' own bookkeeping files) and the iteration's records with what `--prepare` saw. A change is `E-CLK-WORKER-STALLED` with cause `foreign-change`, and the files are named in `record.md`. Cause `install-changed` blocks the run: every later verb of that run refuses it, so start a new run. Then each block is judged by six rules: `stub-changed`, `form`, `jargon`, `links`, `counts` and `names`.
 
-- Pass: `ITERCLICK texts ok result=pass items=<n>`. The first line of `texts.md` becomes `Status: complete` (only this check does it) and S3 ends.
+- Pass: `ITERCLICK texts ok result=pass items=<n>`. The first line of `texts.md` becomes `Status: complete` and S3 ends.
 - First failure: `ITERCLICK texts ok result=retry failing=<n>` (with `cause=no-output` or `cause=guard-not-run` when that was the reason). Go to step 4.
 - Failure of the replacement job: `E-CLK-TEXT-CHECK` naming the item and the rule, or `E-CLK-WORKER-STALLED` with the cause. Both continue with the block's `next`.
 
 ## 4. One replacement
 
-`texts --run <run folder> --prepare --retry` writes `prompts/clickup-text-r2.md` (it lists each failing block and its rule), puts the fill markers back in the failing blocks only (in every block after `guard-not-run`), and runs the driver for worker id `clickup-text-2`. Start one replacement worker as in step 2, then `texts --check` once more.
+`texts --run <run folder> --prepare --retry` writes `prompts/clickup-text-r2.md` (it lists each failing block and its rule), puts the fill markers back in the failing blocks (in every block after `guard-not-run`), and runs the driver for worker id `clickup-text-2`. Start one replacement worker as in step 2, then run `texts --check` once more.
 
-A run that is resumed at S3 starts again at `texts --prepare`, never at `--check`. The same holds after `preview`: its files (`preview.md`, `preview.json`, `changes.json`, `rollover.md`, `handmade.md`) are new in the run folder, so `texts --check` would read them as foreign changes. A stale S3 restarts at `texts --prepare` (`refs/preview.md`).
+A run that is resumed at S3 starts again at `texts --prepare`, not at `--check`. The same holds after `preview`: its files (`preview.md`, `preview.json`, `changes.json`, `rollover.md`, `handmade.md`) are new in the run folder, so `texts --check` would read them as foreign changes. A stale S3 restarts at `texts --prepare` (`refs/preview.md`).
Earlier blocking findings of this start (empty on the first review): F1.4 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md:3 anchor=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:991-1000 chk=n,y,n,n family=narrow-claim fix=say the verb writes its data under live/ and, like every verb that records a step, also state.json and record.md first=A1 origin=new: refs/read.md:3 says read writes only under live/; the driver records the step through state.record (iterclick.py:991-1000), which writes state.json and record.md. (parent Read-back: iterclick.py:988-1002 read; the same sentence form holds in other refs: see the probe.)
F1.6 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md:28 anchor=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py:1160-1161 chk=n,y,n,n family=name-form fix=write repo_sources (a map from issue to the default repository), not repo_source: default-repo first=A1 origin=new: refs/import.md:28 names the event field repo_source: default-repo; the journal writes the key repo_sources (journal.py:1160-1161). (parent Read-back: journal.py:1156-1163 read.)
F1.10 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md:3 anchor=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:650 chk=n,y,n,n family=narrow-claim fix=say like the other run verbs, or name status as the one exception first=A2 origin=fix-induced: read.md:3 (text added by the fix) says the verb records the step in state.json and record.md like every verb; status does not: READ_ONLY = (status,) with the comment no record line, no state.json entry (iterclick.py:649-650); return-contract.md:17 already says so. (parent Read-back: iterclick.py:646-650 read; the sentence first appears in the tree written by the in-place fix.)
Saved-probe re-check hit locations (may be empty): refs/intake.md:3;refs/return-contract.md:7;

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
