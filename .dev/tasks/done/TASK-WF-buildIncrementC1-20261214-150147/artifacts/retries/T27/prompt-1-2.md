3d33e1ca2aa962c372536bfc8db5159bef42ee9f
Review one task for spec compliance.

Task brief: 
Depends on: Task 26

Create `SB/refs/errors.md` (the table of the 32 codes, generated from `SB/data/error-codes.json` and equal to it cell by cell; at most 60 lines, so keep each row to one short line and put the long sentences only in the data file), `SB/refs/files.md` (the skill folder's file table, compared with the folder in both directions by the protocol test: every file on disk is named and every file named exists; it also holds the run and state file table of DESIGN section 5.2 in a short form, and its template rows are the fourteen templates of DESIGN section 4: two class A (`record.md`, `texts.md`), one class P (`prompts/prompt-clickup-text.md`) and eleven class B (`item-parent.md`, `item-subtask.md`, `preview.md`, `rollover.md`, `handmade.md`, `close-comment.md`, `parent-close-comment.md`, `receipt.json`, `result.md`, `status.md`, `probe-results.md`)) and the class B template `SB/templates/build/probe-results.md` (markers only and no Status line: the facts recorded, the scratch task's id, link and list, the approval-lines block for the `probe-delete` line as DESIGN 10.5 prints it). `probe-results.md` is filled only by the C-0 write half, which is not built; `refs/files.md` marks that row "scaffold for the C-0 write half, not built in this version", and `./artifacts/deviations.md` records that DESIGN section 16 requires the fourteen templates to be present at C-1.

Acceptance criteria:
T27.AC1: `SB/refs/errors.md` has exactly 32 rows equal to the data file by code, exit, kind and steps; `refs/files.md` names every file under `SB` (run `git ls-files` plus untracked, excluding `__pycache__`) and no file that is missing.
T27.AC2: The class B templates all have only `{{NAME}}` markers and no Status line; the two class A templates pass the stub-first helper (the `texts.md` three-header exception aside); the one class P template has no `@@` left after filling.
T27.AC3: Neither file holds an em dash, en dash, `src/superclaude` path or the words `gh api` or `gh pr`.
T27.AC4: `ls SB/templates SB/templates/build SB/templates/prompts` lists exactly the fourteen templates named above and nothing else.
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
Start sha: 3d33e1ca2aa962c372536bfc8db5159bef42ee9f
Diff against the start snapshot: # diff against the start snapshot 3d33e1ca2aa962c372536bfc8db5159bef42ee9f (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/approve.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
```
# Error codes

The 32 codes. The long sentences (meaning, what the person is told, the plan-run and S9 variants) are in `data/error-codes.json`. Exit "none" means no block is printed.

| Code | Exit | Kind | Steps |
|---|---|---|---|
| `E-CLK-NOT-A-PERSON-SESSION` | none | stop-no-block | before S0 |
| `E-CLK-RUN-NOT-FOUND` | 2 | stop | before S0 |
| `E-CLK-RUN-LOCKED` | 4 | stop | any writing step |
| `E-CLK-CONFIG-MISSING` | 2 | stop | S0 |
| `E-CLK-CONFIG-INVALID` | 2 | stop | S0 |
| `E-CLK-NO-TOKEN` | 2 | stop | S0 |
| `E-CLK-PLAN-NOT-READY` | 4 | stop | S0, every resume |
| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2 |
| `E-CLK-NEEDS-PLAN-SKILL` | 2 | stop | S0 |
| `E-CLK-AUTH` | 4 | stop | any step with a ClickUp call |
| `E-CLK-LIST` | 2 | stop | S0 |
| `E-CLK-NO-DUE-DATE` | 2 | stop | S0 |
| `E-CLK-WRITER` | 4 | stop | S0 |
| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 |
| `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a plan-run start |
| `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0 |
| `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 |
| `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 |
| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 |
| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 |
| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 |
| `E-CLK-WORKER-STALLED` | 4 | stop | S3 |
| `E-CLK-TEXT-CHECK` | 4 | stop | S3 |
| `E-CLK-APPROVAL-REFUSED` | 4 | stop | S5, C-0 probe write half, C-0 probe-delete line |
| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup |
| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup |
| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup |
| `E-CLK-UNMAPPED-MATCH` | 4 | stop | S2, S6 |
| `E-CLK-WRITE-UNKNOWN` | 1 | stop | S6 to S8, C-0 probe |
| `E-CLK-WRITE-FAILED` | 1 | finding | S6 to S8 |
| `E-CLK-DRIFT` | 1 | finding | S6 to S8 |
| `E-CLK-DUPLICATE-FOUND` | 1 | finding | S9 |
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md
```
# Files

Two tables. The first names every file of this skill folder once. The second is the run and state files a run writes, in short form.

## The skill folder

| Files | What they are |
|---|---|
| `SKILL.md` | The router: steps S0 to S9 and the rules. |
| `data/api-surface.json`, `data/error-codes.json`, `data/jargon.json`, `data/vocabulary.json` | Data: the ClickUp calls with their evidence, the 32 codes, the refused words, the closed word lists. |
| `refs/intake.md`, `refs/import.md`, `refs/read.md`, `refs/derive.md`, `refs/texts.md`, `refs/preview.md` | Steps S0 to S4 (intake and import are S0). |
| `refs/rollover.md`, `refs/handmade.md` | The rollover review and hand-made task report text. |
| `refs/approve.md`, `refs/apply.md` | S5 and S6 to S8, not built in this version. |
| `refs/return-contract.md`, `refs/errors.md`, `refs/files.md` | S9 and the result block; the 32 codes as a table; this file. |
| `scripts/iterclick.py` | The one driver, one verb per mechanical step. |
| `scripts/lib/__init__.py`, `scripts/lib/config.py`, `scripts/lib/state.py`, `scripts/lib/inputs.py`, `scripts/lib/journal.py` | Package marker; team file loader; run folder, locks and contract file; planning run reader; journal and mapping. |
| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/rollover.py`, `scripts/lib/texts.py`, `scripts/lib/preview.py`, `scripts/lib/approvals.py` | The one ClickUp client; the read-only GitHub reader; the rollover rules; item text and its checks; the preview rows and owner file text; the approval digest. |
| `templates/record.md`, `templates/texts.md` | Class A (2): stubs filled in place. |
| `templates/prompts/prompt-clickup-text.md` | Class P (1): the worker prompt. |
| `templates/build/item-parent.md`, `templates/build/item-subtask.md` | Class B: a feature item and a task item. |
| `templates/build/preview.md`, `templates/build/rollover.md`, `templates/build/handmade.md` | Class B: the three owner files. |
| `templates/build/close-comment.md`, `templates/build/parent-close-comment.md` | Class B: the close comments. |
| `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | Class B: the receipt, the result block, the status report. |
| `templates/build/probe-results.md` | Class B: scaffold for the C-0 write half, not built in this version. |

Class B is eleven templates: ten above and the probe one. Fourteen templates in all.

## Run and state files

`<state>` is the state root, `<run>` is the run folder. One writer verb each, except the record and the state file.

| File | Writer | What it holds |
|---|---|---|
| `<state>/writer.lock`, `<run>/run.lock` | each writing verb | The two locks. |
| `<state>/iterations.jsonl` | `intake` | The iteration keys. |
| `<state>/<key>/journal.jsonl`, `<state>/<key>/mapping.json` | the journal only | Append-only events; the mapping rebuilt from them. |
| `<state>/<key>/rulings.tsv` | `ruling add` | The person's rulings. |
| `<run>/state.json` | every verb | Hashes and step ends. |
| `<run>/record.md` | `intake`, then every verb | Class A record; first line `Status: incomplete` until the end. |
| `<run>/config.lock.json`, `<run>/facts.json`, `<run>/inputs/` | `intake` | The team file copy, the run facts, the plan projections. |
| `<run>/live/` | `read` | The ClickUp and GitHub reads, numbered. |
| `<run>/desired.json`, `<run>/rollover.json`, `<run>/handmade.json` | `derive` | Items, story rows, hand-made offers. |
| `<run>/prompts/clickup-text.md`, `<run>/texts.md` | `texts` | The worker prompt and the filled stub. |
| `<run>/preview.md`, `<run>/rollover.md`, `<run>/handmade.md` | `preview` | The owner files, each with its approval-lines block. |
| `<run>/preview.json`, `<run>/changes.json` | `preview` | The bound machine files. |
| `<run>/approvals.tsv`, `<run>/apply-log.md` | `ruling approve`, `apply` | Not built in this version. |
| `<run>/receipt.json`, `<run>/result.md` | `finish` | The receipt and the result block. |
| `<run>/status/` | `status` | One report per call. |
| `<plan run>/clickup/return-contract.yaml` | `finish` | The one file written in a planning run folder. |
| `<state>/_probe/` | `probe` | The C-0 probe files, not built in this version. |
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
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
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/probe-results.md
```
# Probe results for run {{PROBE_RUN}}

This file is filled only by the write half of the C-0 probe. It reports what the probe recorded. Nothing here changes ClickUp.

## What the probe recorded

{{FACTS}}

## The scratch task

Id: {{TASK_ID}}
Link: {{TASK_LINK}}
List: {{LIST_NAME}} ({{LIST_ID}})

## What deleting it removes

The one scratch task and any time logged on it for the probe. Nothing else is deleted, now or later.
No read shows a subtask that another person made private. That is why the scratch list must be one only you can open.

<!-- approval-lines -->
When you have read the results above and want the scratch task removed, send this line exactly:

{{CODE_LINES}}
  Deletes the one scratch task {{TASK_ID}} ({{TASK_LINK}}) in list {{LIST_NAME}} ({{LIST_ID}}), with any time logged on it for the probe; nothing else is deleted, now or later.
  It is deleted only if, read just before, it has no subtask, open, closed or archived, sits in no other list, and still has the name and the Sync reference line the probe gave it, and only once a recorded C-0 read has shown that this read lists closed and archived subtasks; otherwise nothing is sent and you remove it by hand.
  A subtask that another person made private cannot be seen by any read; that is why the scratch list must be one only you can open.
No answer: the scratch task stays as it is, closed.
<!-- /approval-lines -->
```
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
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md
index 4662fbcaa..a715cc8d7 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md
@@ -4,53 +4,27 @@ Two tables. The first names every file of this skill folder once. The second is
 
 ## The skill folder
 
-| File | What it is |
+| Files | What they are |
 |---|---|
 | `SKILL.md` | The router: steps S0 to S9 and the rules. |
-| `data/api-surface.json` | One row per ClickUp call the skill may make, with its evidence. |
-| `data/error-codes.json` | The 32 codes with their long sentences. |
-| `data/jargon.json` | The closed list of words the text check refuses. |
-| `data/vocabulary.json` | Every closed word list. |
-| `refs/apply.md` | S6 to S8, not built in this version. |
-| `refs/approve.md` | S5, not built in this version. |
-| `refs/derive.md` | S2: what each item and row should be. |
-| `refs/errors.md` | The 32 codes as a table. |
-| `refs/files.md` | This file. |
-| `refs/handmade.md` | The hand-made task report text. |
-| `refs/import.md` | S0: importing receipts. |
-| `refs/intake.md` | S0: intake. |
-| `refs/preview.md` | S4: the preview and its parts. |
-| `refs/read.md` | S1: the live reads. |
-| `refs/return-contract.md` | S9 and the result block. |
-| `refs/rollover.md` | The rollover review text. |
-| `refs/texts.md` | S3: the item text. |
+| `data/api-surface.json`, `data/error-codes.json`, `data/jargon.json`, `data/vocabulary.json` | Data: the ClickUp calls with their evidence, the 32 codes, the refused words, the closed word lists. |
+| `refs/intake.md`, `refs/import.md`, `refs/read.md`, `refs/derive.md`, `refs/texts.md`, `refs/preview.md` | Steps S0 to S4 (intake and import are S0). |
+| `refs/rollover.md`, `refs/handmade.md` | The rollover review and hand-made task report text. |
+| `refs/approve.md`, `refs/apply.md` | S5 and S6 to S8, not built in this version. |
+| `refs/return-contract.md`, `refs/errors.md`, `refs/files.md` | S9 and the result block; the 32 codes as a table; this file. |
 | `scripts/iterclick.py` | The one driver, one verb per mechanical step. |
-| `scripts/lib/__init__.py` | Marks `lib` as a package. |
-| `scripts/lib/approvals.py` | The approval digest and the block checks. |
-| `scripts/lib/clickup_api.py` | The one ClickUp client. |
-| `scripts/lib/config.py` | The team file loader. |
-| `scripts/lib/gh_read.py` | The read-only GitHub reader. |
-| `scripts/lib/inputs.py` | The planning run as this skill reads it. |
-| `scripts/lib/journal.py` | The journal, the mapping, the recovery line. |
-| `scripts/lib/preview.py` | The create rows, change rows and owner file text. |
-| `scripts/lib/rollover.py` | The rollover rules. |
-| `scripts/lib/state.py` | The run folder, the locks, the result contract file. |
-| `scripts/lib/texts.py` | The item text rendering and the text checks. |
-| `templates/record.md` | Class A stub of the run record. |
-| `templates/texts.md` | Class A stub the worker fills. |
-| `templates/prompts/prompt-clickup-text.md` | Class P worker prompt. |
-| `templates/build/item-parent.md` | Class B: a feature item. |
-| `templates/build/item-subtask.md` | Class B: a task item. |
-| `templates/build/preview.md` | Class B: the preview. |
-| `templates/build/rollover.md` | Class B: the rollover review. |
-| `templates/build/handmade.md` | Class B: the hand-made list. |
-| `templates/build/close-comment.md` | Class B: the close comment. |
-| `templates/build/parent-close-comment.md` | Class B: the parent close comment. |
-| `templates/build/receipt.json` | Class B: the receipt. |
-| `templates/build/result.md` | Class B: the result block. |
-| `templates/build/status.md` | Class B: the status report. |
+| `scripts/lib/__init__.py`, `scripts/lib/config.py`, `scripts/lib/state.py`, `scripts/lib/inputs.py`, `scripts/lib/journal.py` | Package marker; team file loader; run folder, locks and contract file; planning run reader; journal and mapping. |
+| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/rollover.py`, `scripts/lib/texts.py`, `scripts/lib/preview.py`, `scripts/lib/approvals.py` | The one ClickUp client; the read-only GitHub reader; the rollover rules; item text and its checks; the preview rows and owner file text; the approval digest. |
+| `templates/record.md`, `templates/texts.md` | Class A (2): stubs filled in place. |
+| `templates/prompts/prompt-clickup-text.md` | Class P (1): the worker prompt. |
+| `templates/build/item-parent.md`, `templates/build/item-subtask.md` | Class B: a feature item and a task item. |
+| `templates/build/preview.md`, `templates/build/rollover.md`, `templates/build/handmade.md` | Class B: the three owner files. |
+| `templates/build/close-comment.md`, `templates/build/parent-close-comment.md` | Class B: the close comments. |
+| `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | Class B: the receipt, the result block, the status report. |
 | `templates/build/probe-results.md` | Class B: scaffold for the C-0 write half, not built in this version. |
 
+Class B is eleven templates: ten above and the probe one. Fourteen templates in all.
+
 ## Run and state files
 
 `<state>` is the state root, `<run>` is the run folder. One writer verb each, except the record and the state file.
@@ -59,13 +33,11 @@ Two tables. The first names every file of this skill folder once. The second is
 |---|---|---|
 | `<state>/writer.lock`, `<run>/run.lock` | each writing verb | The two locks. |
 | `<state>/iterations.jsonl` | `intake` | The iteration keys. |
-| `<state>/<key>/journal.jsonl` | the journal only | Append-only events. |
-| `<state>/<key>/mapping.json` | the journal only | Rebuilt whole from the journal. |
+| `<state>/<key>/journal.jsonl`, `<state>/<key>/mapping.json` | the journal only | Append-only events; the mapping rebuilt from them. |
 | `<state>/<key>/rulings.tsv` | `ruling add` | The person's rulings. |
 | `<run>/state.json` | every verb | Hashes and step ends. |
 | `<run>/record.md` | `intake`, then every verb | Class A record; first line `Status: incomplete` until the end. |
-| `<run>/config.lock.json`, `<run>/facts.json` | `intake` | The team file copy and the run facts. |
-| `<run>/inputs/` | `intake` | The plan projection and the previous projection. |
+| `<run>/config.lock.json`, `<run>/facts.json`, `<run>/inputs/` | `intake` | The team file copy, the run facts, the plan projections. |
 | `<run>/live/` | `read` | The ClickUp and GitHub reads, numbered. |
 | `<run>/desired.json`, `<run>/rollover.json`, `<run>/handmade.json` | `derive` | Items, story rows, hand-made offers. |
 | `<run>/prompts/clickup-text.md`, `<run>/texts.md` | `texts` | The worker prompt and the filled stub. |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md:1-78 anchor="Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100." chk=n,n,n,y family=ref-size-cap fix=cut files.md to 60 lines or fewer while keeping both tables (group several files in one row: the 13 refs, the 11 lib files, the 11 class B templates and the run-file rows) so the first table still names every file in backticks first=start origin=new: files.md is 78 lines. The task body names the 60-line limit only for errors.md (38 lines, fine), but the plan Constraints cap every ref at 60 lines and the later protocol test (Task 29) checks each ref against it.
Saved-probe re-check hit locations (may be empty): (empty)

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
