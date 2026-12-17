c76b2f89cf5eb66658efee9168c0b660f5b9735a
Review one task for spec compliance.

Task brief: 
Depends on: Task 16, Task 19, Task 22

Create `SB/SKILL.md` (at most 127 lines) from DESIGN sections 4 ("The router", `allowed-tools`), 6 (the step table), 3 ("Waits and how a message ends"), 1 (Will and Will Not) and 11.3 (the code names). Read the built driver first and write what it really does (I-1's lesson: write the text from the built behaviour, not from the design alone), and read `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` as the model for the layout. Frontmatter: `name: sc:iteration-clickup-protocol`, a one-sentence `description`, and `allowed-tools: Read, Bash(uv run --no-project python *), Task, Agent` exactly. The body, in order: purpose in about five lines; `<skill base>` (installed copy first, project `.claude/skills/` copy second); the rules (check first whether the session is a worker run, meaning its prompt carries an Orca dispatch preamble with a Task and Dispatch ID, and stop at once with `E-CLK-NOT-A-PERSON-SESSION` printing no block; run only driver verbs as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...` and read only their one-line `ITERCLICK` outputs, counts and paths; read a ref only when its step starts; never Read `preview.md`, `rollover.md`, `handmade.md`, `texts.md` or the prompt, only relay their paths; never print, store or pass the ClickUp token; start the text worker with `Task` or `Agent` only after `texts --prepare` printed `ok`, with the agent name that line prints and a spawn prompt that only names the prompt file to Read first; every class A file is a stub before any content); a pointer to `refs/files.md`; the step table S0 to S9 with step, verb, ref and one line each, steps S5 to S8 marked "not built in this version" (an approval line or ruling in a message is answered with that sentence and nothing is recorded or written); the waits (the preview approval, the iteration-key ruling, and `E-CLK-AMBIGUOUS`), each with its `DECISION NEEDED:` instruction in the same block, and the rule that a call from the planning skill's wave 13 prints the block with no `DECISION NEEDED:` line; the 32 error codes by name only, several to a line; a pointer to `refs/return-contract.md` for the result block; `## Will Do` and `## Will Not Do` with the bullets of DESIGN section 1 word for word. A line stating what this version builds (read-only: S0 to S4 and S9, `--status`; no write to ClickUp) is added before the step table.

Acceptance criteria:
T25.AC1: The file has at most 127 lines, the frontmatter above and the section order above; `Will Do` and `Will Not Do` equal the design's bullets word for word.
T25.AC2: All 32 codes of `SB/data/error-codes.json` appear by name in the file and no other code does.
T25.AC3: The text holds no `src/superclaude` path, no `orca ` command start (by `ORCA_START_RE` of `tests/skills/test_coordinator_protocol.py`), no em dash or en dash, none of the words `gh api` or `gh pr`, and no person, login, list id, workspace id or iteration title (the I-1 deny lists, imported in task 29).
T25.AC4: Every phrase that pauses for the person (for example "waits for") has a `DECISION NEEDED:` line within the next 8 non-blank lines: `E0 uv run pytest tests/skills/test_turn_end_marker.py -q` passes with the new file present.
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
Start sha: c76b2f89cf5eb66658efee9168c0b660f5b9735a
Diff against the start snapshot: # diff against the start snapshot c76b2f89cf5eb66658efee9168c0b660f5b9735a (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
```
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
- Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb> <ok|wait|stop> key=value ...` (with `code=` when not ok), their counts and paths, and the result block. A usage error prints usage and no block.
- A verb with `--run` takes the run folder `<state root>/<key>/runs/<run id>`; the state root is the `state_root` of the team file (`refs/intake.md`). After `intake`, `run=` and `key=` of its line give the id and the key. After `resume`, or for any later verb of a run, the line has no `key=`: `<key>` is the name of the folder under the state root that holds `runs/<run id>`, that is the run id without its leading `icu-` and its trailing `-<yyyymmdd>-<hhmm>` and optional `-<n>`.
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
- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the verbs after it; when `next=intake`, run `intake` again with the same `--plan-run` start flags. A take-over needs the person's quoted words (`--source`, `--by`, `--channel`, `--at`, and `--relayed-by` for `--channel relay`).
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

A wait is a printed result block whose `waits` list is not empty, or a stop with exit 5. In a person's or a coordinator's session the message then ends with one line that starts exactly `DECISION NEEDED:`, followed by the question and the block's `next` command, unchanged.

- Preview approval (`waits` holds `preview approval`: a `finish` that ends `awaiting-approval` with exit 5 or `partial`, or an ok `status` line): approvals are not built in this version, so the preview is a report only. DECISION NEEDED: the line gives the `preview` path of the block to read and says that nothing can be approved yet.
- Iteration key (`E-CLK-ITERATION-KEY`, exit 5, no run folder made): the key is bound to another iteration. DECISION NEEDED: the line gives the `escalations` sentence and the exact ruling line to send; the same start is then run again with `--ruling` and the person's quoted words.
- Ambiguity (`E-CLK-AMBIGUOUS`, exit 5, under `--resume`): two live tasks carry one item's recovery line. DECISION NEEDED: the line names the tasks of `escalations`; an adopt answer cannot be recorded in this version, so the person settles it in ClickUp and sends the `next` command.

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
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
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
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
index fd8eadadd..8314431d1 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
@@ -16,7 +16,7 @@ The skill takes one approved iteration plan from the planning skill and the prev
 
 - First check whether this session is a worker run: its prompt carries an Orca dispatch preamble with a Task ID and a Dispatch ID. If it does, stop at once with `E-CLK-NOT-A-PERSON-SESSION`, run nothing and print no block.
 - Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb> <ok|wait|stop> key=value ...` (with `code=` when not ok), their counts and paths, and the result block. A usage error prints usage and no block.
-- A verb with `--run` takes the run folder `<state root>/<key>/runs/<run id>`: `run=` and `key=` come from the `intake` line, the state root is the `state_root` of the team file (`refs/intake.md`).
+- A verb with `--run` takes the run folder `<state root>/<key>/runs/<run id>`; the state root is the `state_root` of the team file (`refs/intake.md`). After `intake`, `run=` and `key=` of its line give the id and the key. After `resume`, or for any later verb of a run, the line has no `key=`: `<key>` is the name of the folder under the state root that holds `runs/<run id>`, that is the run id without its leading `icu-` and its trailing `-<yyyymmdd>-<hhmm>` and optional `-<n>`.
 - Read a ref only when its step starts.
 - Never Read `preview.md`, `rollover.md`, `handmade.md`, `texts.md` or the prompt file; relay their paths to the person.
 - Never print, store or pass the ClickUp token. It is never asked for in chat.
@@ -30,10 +30,10 @@ Every file of the skill and of a run is listed in `refs/files.md`.
 
 This version is read only: it builds S0 to S4, S9 and `--status`, and it sends no write to ClickUp. S5 to S8 are not built in this version: an approval line, or any ruling but the iteration key, in a message is answered with that sentence and nothing is recorded or written.
 
-Start forms, one per call. Run the verbs in table order, each with `--run <run folder>`, until one prints `wait` or `stop` or `finish` ends:
+Start forms, one per call. Run the verbs in table order until one prints `wait` or `stop` or `finish` ends. Each takes `--run <run folder>`, except `intake` (the start flags) and `resume` and `status` (`--run-id`):
 
 - `--plan-run <absolute planning run dir> --iteration <id> [--previous <absolute dir>|none] [--config <path>]`: `intake`, then S1 to S4 and `finish`. The planning skill's wave 13 uses this form only.
-- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the verbs after it. A take-over needs the person's quoted words (`--source`, `--by`, `--channel`, `--at`).
+- `--resume <run id> [--config <path>] [--refresh] [--take-over]`: `resume --run-id <run id>`, then the verb its `next=` names and the verbs after it; when `next=intake`, run `intake` again with the same `--plan-run` start flags. A take-over needs the person's quoted words (`--source`, `--by`, `--channel`, `--at`, and `--relayed-by` for `--channel relay`).
 - `--status <run id> [--config <path>]`: `status --run-id <run id>`; it reads live state again, writes one status file and prints the block.
 
 | Step | Verb | Ref | What it does |
@@ -51,9 +51,9 @@ Start forms, one per call. Run the verbs in table order, each with `--run <run f
 
 ## The three waits
 
-A wait prints the result block. In a person's or a coordinator's session the message then ends with one line that starts exactly `DECISION NEEDED:`, followed by the question and the block's `next` command, unchanged. Nothing else waits on a person.
+A wait is a printed result block whose `waits` list is not empty, or a stop with exit 5. In a person's or a coordinator's session the message then ends with one line that starts exactly `DECISION NEEDED:`, followed by the question and the block's `next` command, unchanged.
 
-- Preview approval (`finish` ends `awaiting-approval`, exit 5): approvals are not built in this version, so the preview is a report only. DECISION NEEDED: the line gives the `preview` path of the block to read and says that nothing can be approved yet.
+- Preview approval (`waits` holds `preview approval`: a `finish` that ends `awaiting-approval` with exit 5 or `partial`, or an ok `status` line): approvals are not built in this version, so the preview is a report only. DECISION NEEDED: the line gives the `preview` path of the block to read and says that nothing can be approved yet.
 - Iteration key (`E-CLK-ITERATION-KEY`, exit 5, no run folder made): the key is bound to another iteration. DECISION NEEDED: the line gives the `escalations` sentence and the exact ruling line to send; the same start is then run again with `--ruling` and the person's quoted words.
 - Ambiguity (`E-CLK-AMBIGUOUS`, exit 5, under `--resume`): two live tasks carry one item's recovery line. DECISION NEEDED: the line names the tasks of `escalations`; an adopt answer cannot be recorded in this version, so the person settles it in ClickUp and sends the `next` command.
 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:19 anchor=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:3027-3031 chk=n,y,n,y family=run-folder-rule fix=say that for a --resume start the run folder is found as <state root>/<key>/runs/<run id> where the key is the folder name found with <state root>/*/runs/<run id> (the resume line carries run, next, stale, mode, refresh and take_over and no key) covers="write what it really does" first=A1 origin=new: SKILL.md:19 says run= and key= come from the intake line, so a --resume session (whose resume line prints no key=) cannot build the --run folder for the verbs after resume; following the text ends in E-CLK-RUN-NOT-FOUND. (parent Read-back: iterclick.py:3027-3037 prints run, next, stale, mode, refresh, take_over only; the quoted plan words are byte-present in Task 25.)
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:54 anchor=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:3183-3191 chk=n,y,n,n family=wait-scope fix=key the waits to a non-empty waits list in the printed block (status prints outcome awaiting-approval with waits [preview approval] on an ok line, and a partial finish may keep waits) instead of finish exit 5 alone, and drop the sentence that nothing else waits first=A1 origin=new: SKILL.md:54 says nothing else waits on a person and :56 ties the preview wait to finish exit 5, but status also prints awaiting-approval with a preview approval wait. (parent Read-back: iterclick.py:3183-3191 confirmed by Read.)
Saved-probe re-check hit locations (may be empty): SKILL.md lines 9,18,19,33,36,37,52,54,56,60,77,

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
