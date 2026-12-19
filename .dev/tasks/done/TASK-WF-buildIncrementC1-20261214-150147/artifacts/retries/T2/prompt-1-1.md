b77095873f2f517b903f017c68759ff6e45084cf
Review one task for spec compliance.

Task brief: 
Depends on: Task 1

Create `SB/data/vocabulary.json`, `SB/data/error-codes.json` and `SB/data/jargon.json` from DESIGN sections 4 ("Data files"), 11.1, 11.3 and 15, and `TD/test_data_files.py`. `vocabulary.json` holds every closed list: story outcomes (`done`, `cancelled`, `rolled-over-unchanged`, `rolled-over-reassigned`, `newly-planned`, `dropped`, `handled-elsewhere`) and unresolved states (`unclear`, `unknown`); the `how` words (`duplicate`, `replaced`, `merged-into`, `split-into`, `moved`); old-item actions (`close`, `comment`, `reassign`, `leave`, `close-duplicate`); journal events including `deleted-probe`; item states including `deleted-probe`; item kinds including `probe`; `op` words including `delete`; approval kinds (`push`, `rollover`, `handmade`, `probe-delete`); ruling kinds; channels (`chat`, `relay`; `dashboard` listed as not yet allowed); `outcome` and `waits` values; the write kinds of the team file's `writes`; and `priority_words` as an object keyed `1` to `4` whose entries hold the word and a status (`2` is `high` and verified, the others UNVERIFIED). `error-codes.json` holds exactly the 32 codes of DESIGN 11.3, each with `code`, `exit` (null for `E-CLK-NOT-A-PERSON-SESSION`), `kind`, `steps`, `meaning` and `told` (the plain sentence the person is told). The `kind` field takes `stop`, `wait`, `finding` or `stop-no-block` and is exactly: `wait` for `E-CLK-ITERATION-KEY` and `E-CLK-AMBIGUOUS` (the only two waits, DESIGN 11.1); `finding` for `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT` and `E-CLK-DUPLICATE-FOUND`; `stop-no-block` for `E-CLK-NOT-A-PERSON-SESSION`; `stop` for every other code. Four codes carry a second field for the step where their kind differs: `E-CLK-AMBIGUOUS` has `kind_in_plan_run: finding` (a wait under `--resume`, a finding in a `--plan-run` start), `E-CLK-UNMAPPED-MATCH` has `kind_in_derive: finding` (a stop at S6, a finding at S2), and `E-CLK-PAGE-CAP`, `E-CLK-RATE-LIMITED` and `E-CLK-READ` have `note_in_s9: true` (a note only in S9); `E-CLK-CONFIG-MISSING` and `E-CLK-NO-TOKEN` carry `contract_status: skipped`. `jargon.json` holds the closed word list (the five internal words "epic", "wave", "stub", "ruling" and "lane", and the internal phrases), the code shapes, the characters (backtick, em dash and en dash, stored as JSON unicode escapes, a backslash then `u2014` for the em dash and a backslash then `u2013` for the en dash, so no source file holds a literal dash), the path shapes and the link shapes of DESIGN 15, each entry with a `sample` string that must fail the check.

Acceptance criteria:
T2.AC1: `SB/data/error-codes.json` has exactly 32 unique codes, each starting `E-CLK-`, with exit values only null or 0 to 5 as DESIGN 11.3 lists them, exactly two codes of kind `wait`, exactly three of kind `finding`, one of kind `stop-no-block`, 26 of kind `stop`, and the four second fields above on exactly the codes named.
T2.AC2: `TD/test_data_files.py` holds an expected table that names every one of the 32 codes literally with its exit and kind (the protocol test of task 29 requires each code to be named in at least one test file under `TD`); a code missing from the table or from the data file fails.
T2.AC3: `SB/data/vocabulary.json` lists are non-empty and duplicate-free, include the `deleted-probe` and `probe` words, and `priority_words["2"]` is verified `high` while the other three carry status `UNVERIFIED`; `SB/data/jargon.json` has a `sample` for every entry and no literal em or en dash character.
T2.AC4: Paired negatives in the test: a copy with a duplicate code, a 33rd code, an out-of-range exit, a third wait, a duplicate vocabulary word, and a jargon entry without a sample each fails the same check function.
T2.AC5: Under E0 `uv run pytest TD/test_data_files.py -q` and pinned ruff pass.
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
Start sha: b77095873f2f517b903f017c68759ff6e45084cf
Diff against the start snapshot: # diff against the start snapshot b77095873f2f517b903f017c68759ff6e45084cf (tracked changes)

# untracked, non-ignored files created since the start (full contents)
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
```
{
  "schema": "iteration-clickup-error-codes/1",
  "about": "The 32 error codes of the skill, one object each. exit is null only for the code that prints no block. kind is stop, wait, finding or stop-no-block. A second field names the step where the kind differs: kind_in_plan_run, kind_in_derive, note_in_s9 (a note only in S9), contract_status (skipped in a plan-run contract).",
  "codes": [
    {
      "code": "E-CLK-NOT-A-PERSON-SESSION",
      "exit": null,
      "kind": "stop-no-block",
      "steps": ["before S0"],
      "meaning": "The session holds an Orca dispatch preamble with a Task and Dispatch ID, so it is a worker run; this skill is never a worker.",
      "told": "This skill only runs in a session a person started, so it did not run."
    },
    {
      "code": "E-CLK-RUN-NOT-FOUND",
      "exit": 2,
      "kind": "stop",
      "steps": ["before S0"],
      "meaning": "A resume or status names a run id with no run folder under the state root of the team file.",
      "told": "No run with that id exists in the team state folder; check the run id and the state folder."
    },
    {
      "code": "E-CLK-RUN-LOCKED",
      "exit": 4,
      "kind": "stop",
      "steps": ["any writing step"],
      "meaning": "A run lock or the writer lock is held; a lock is never removed for its age, only a take-over moves it.",
      "told": "Another run holds the lock; wait for it to end, or take it over by name if you are sure it is dead."
    },
    {
      "code": "E-CLK-CONFIG-MISSING",
      "exit": 2,
      "kind": "stop",
      "contract_status": "skipped",
      "steps": ["S0"],
      "meaning": "No team file at the default path or the config path, or the target of a pointer is missing.",
      "told": "The team file was not found; create it or pass the path with the config flag."
    },
    {
      "code": "E-CLK-CONFIG-INVALID",
      "exit": 2,
      "kind": "stop",
      "steps": ["S0"],
      "meaning": "A rule of the team file is broken; the message names the key path and never repeats a value.",
      "told": "The team file breaks a rule at the key path shown; fix that key and start again."
    },
    {
      "code": "E-CLK-NO-TOKEN",
      "exit": 2,
      "kind": "stop",
      "contract_status": "skipped",
      "steps": ["S0"],
      "meaning": "The ClickUp token variable is unset or empty.",
      "told": "The ClickUp token is not set; set it in the shell that runs Claude Code. It is never asked for in chat."
    },
    {
      "code": "E-CLK-PLAN-NOT-READY",
      "exit": 4,
      "kind": "stop",
      "steps": ["S0", "every resume"],
      "meaning": "The intake test failed, naming the first condition, or the plan hash of the planning run changed since S0.",
      "told": "The planning run is not ready or has changed since this run began; finish or approve the plan, then start a new ClickUp run."
    },
    {
      "code": "E-CLK-PLAN-SHAPE",
      "exit": 2,
      "kind": "stop",
      "steps": ["S0", "S2"],
      "meaning": "A planning run file has a shape the read contract does not know, or one story is on two wanted tasks.",
      "told": "A planning file has a shape this skill does not know, or one story sits on two tasks; fix the plan and start again."
    },
    {
      "code": "E-CLK-NEEDS-PLAN-SKILL",
      "exit": 2,
      "kind": "stop",
      "steps": ["S0"],
      "meaning": "The agent file that the text worker setting names, or the planning driver that the planning scripts setting names, is in neither place.",
      "told": "The planning skill is not installed; install it, or correct the text worker or planning scripts setting, and start again."
    },
    {
      "code": "E-CLK-AUTH",
      "exit": 4,
      "kind": "stop",
      "steps": ["any step with a ClickUp call"],
      "meaning": "ClickUp answered with HTTP 401 or 403.",
      "told": "The token's account cannot read or write the list; check the token's user and its access to the workspace."
    },
    {
      "code": "E-CLK-LIST",
      "exit": 2,
      "kind": "stop",
      "steps": ["S0"],
      "meaning": "The target list cannot be read, or it sits in another folder than the folder id.",
      "told": "The target list cannot be read or is in another folder than the one the team file names; check the list id and folder id."
    },
    {
      "code": "E-CLK-NO-DUE-DATE",
      "exit": 2,
      "kind": "stop",
      "steps": ["S0"],
      "meaning": "The planning run records no end date for the iteration.",
      "told": "The plan has no end date for this iteration, so no due date can be set; add the end date to the plan."
    },
    {
      "code": "E-CLK-WRITER",
      "exit": 4,
      "kind": "stop",
      "steps": ["S0"],
      "meaning": "The ClickUp user of the token is not the writer named in the team file.",
      "told": "The token's account and the writer in the team file must be the same person."
    },
    {
      "code": "E-CLK-STATE-INVALID",
      "exit": 4,
      "kind": "stop",
      "steps": ["S0 to S9"],
      "meaning": "The state root is unusable, or one iteration's journal or mapping is unreadable or contradicts itself; the stop applies to that iteration.",
      "told": "The state folder or one iteration's records cannot be trusted at the path shown; nothing was written for that iteration."
    },
    {
      "code": "E-CLK-ITERATION-KEY",
      "exit": 5,
      "kind": "wait",
      "steps": ["S0 of a plan-run start"],
      "meaning": "The iteration key is bound to another iteration id, or another id has the same dates.",
      "told": "This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the same command again."
    },
    {
      "code": "E-CLK-PREVIOUS-MISSING",
      "exit": 2,
      "kind": "stop",
      "steps": ["S0"],
      "meaning": "The previous iteration named or found has no mapping and no receipt import.",
      "told": "The previous iteration cannot be read; add its receipt to the receipt imports, correct the state root, or pass previous none."
    },
    {
      "code": "E-CLK-IMPORT-UNMATCHED",
      "exit": 4,
      "kind": "stop",
      "steps": ["S0", "S2"],
      "meaning": "A receipt item of this run's iteration matches no wanted item, so a push could create its twin.",
      "told": "A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan."
    },
    {
      "code": "E-CLK-PAGE-CAP",
      "exit": 3,
      "kind": "stop",
      "note_in_s9": true,
      "steps": ["S1", "S2", "S6", "S9"],
      "meaning": "A listing reached the page limit before ClickUp's last page flag or an empty page.",
      "told": "A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again."
    },
    {
      "code": "E-CLK-RATE-LIMITED",
      "exit": 3,
      "kind": "stop",
      "note_in_s9": true,
      "steps": ["S0", "S1", "S6 to S9"],
      "meaning": "HTTP 429 that the helper's rule does not absorb.",
      "told": "ClickUp asked us to slow down; run resume after the time shown. The same approval still holds."
    },
    {
      "code": "E-CLK-READ",
      "exit": 3,
      "kind": "stop",
      "note_in_s9": true,
      "steps": ["S0", "S1", "S6 to S9"],
      "meaning": "A read failed after its retries; in S9 the duplicate scan is marked incomplete instead.",
      "told": "A ClickUp read failed after its retries, so nothing more was written; run resume when ClickUp answers again."
    },
    {
      "code": "E-CLK-AMBIGUOUS",
      "exit": 5,
      "kind": "wait",
      "kind_in_plan_run": "finding",
      "steps": ["S2", "S6"],
      "meaning": "Two or more live tasks carry one item's recovery line.",
      "told": "Two or more ClickUp tasks look like the same item; say which one to keep with an adopt answer."
    },
    {
      "code": "E-CLK-WORKER-STALLED",
      "exit": 4,
      "kind": "stop",
      "steps": ["S3"],
      "meaning": "The text worker failed twice, or the planning skill's worker verb refused (its guard preflight, or its end check).",
      "told": "The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume."
    },
    {
      "code": "E-CLK-TEXT-CHECK",
      "exit": 4,
      "kind": "stop",
      "steps": ["S3"],
      "meaning": "The worker's text failed a check of the texts check twice, naming the item and the rule.",
      "told": "The written text for the item shown failed the rule shown twice; run resume to try that step again."
    },
    {
      "code": "E-CLK-APPROVAL-REFUSED",
      "exit": 4,
      "kind": "stop",
      "steps": ["S5", "C-0 probe write half", "C-0 probe-delete line"],
      "meaning": "A line or a yes that is not exact, not for this run and code, not from the approver, or not by an allowed channel.",
      "told": "That line was not accepted: it must be exact, for this run, from the approver, and sent by chat or a coordinator's relay."
    },
    {
      "code": "E-CLK-APPROVAL-STALE",
      "exit": 4,
      "kind": "stop",
      "steps": ["S6 to S8", "probe --cleanup"],
      "meaning": "The digest of the line's files today differs from the recorded one.",
      "told": "The files you approved have changed since, so nothing was written; read the new preview and approve again."
    },
    {
      "code": "E-CLK-NOT-APPROVED",
      "exit": 4,
      "kind": "stop",
      "steps": ["S6 to S8", "probe --cleanup"],
      "meaning": "An apply step, or the probe's cleanup, has no recorded line for its part.",
      "told": "That part has no recorded approval, so nothing was written; send the approval line first."
    },
    {
      "code": "E-CLK-DELETE-REFUSED",
      "exit": 4,
      "kind": "stop",
      "steps": ["C-0 probe", "probe --cleanup"],
      "meaning": "A delete that the one exception for the probe's scratch task does not allow; one of its six conditions fails. Nothing is sent.",
      "told": "The scratch task was not deleted, for the condition shown; nothing was sent, so remove it by hand."
    },
    {
      "code": "E-CLK-UNMAPPED-MATCH",
      "exit": 4,
      "kind": "stop",
      "kind_in_derive": "finding",
      "steps": ["S2", "S6"],
      "meaning": "A task that looks like this skill's item is in no mapping and no receipt import.",
      "told": "A ClickUp task looks like one of our items but is in no record; import its receipt or give an adopt answer."
    },
    {
      "code": "E-CLK-WRITE-UNKNOWN",
      "exit": 1,
      "kind": "stop",
      "steps": ["S6 to S8", "C-0 probe"],
      "meaning": "No answer came after a create was sent; it is never resent automatically.",
      "told": "ClickUp did not answer after a create was sent; run resume, which checks first. Nothing is sent twice."
    },
    {
      "code": "E-CLK-WRITE-FAILED",
      "exit": 1,
      "kind": "finding",
      "steps": ["S6 to S8"],
      "meaning": "ClickUp refused one call with a 4xx other than 401, 403 or 429.",
      "told": "ClickUp refused one change, for the item and call shown; the other changes went on."
    },
    {
      "code": "E-CLK-DRIFT",
      "exit": 1,
      "kind": "finding",
      "steps": ["S6 to S8"],
      "meaning": "An item's live value is neither the one seen at preview nor the wanted one.",
      "told": "Someone changed this item since the preview, so it was left alone; a new run shows a new preview."
    },
    {
      "code": "E-CLK-DUPLICATE-FOUND",
      "exit": 1,
      "kind": "finding",
      "steps": ["S9"],
      "meaning": "An item of this iteration exists twice in the search scope.",
      "told": "An item exists twice in ClickUp; say which one to keep with an adopt answer. Nothing is deleted."
    }
  ]
}
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
```
{
  "schema": "iteration-clickup-jargon/1",
  "about": "The closed list that the texts check refuses in the worker's text (design section 15). kind word and phrase match whole and in any case; kind regex is searched as written; kind char is a single character. Every entry has a sample that must fail the check. The em dash and en dash are held as JSON escapes so no source file holds the literal character.",
  "words": [
    {"kind": "word", "text": "epic", "sample": "This epic covers the work."},
    {"kind": "word", "text": "wave", "sample": "It ships in the first wave."},
    {"kind": "word", "text": "stub", "sample": "Fill in the stub."},
    {"kind": "word", "text": "ruling", "sample": "Wait for the ruling."},
    {"kind": "word", "text": "lane", "sample": "Each person has a lane."}
  ],
  "phrases": [
    {"kind": "phrase", "text": "plan hash", "sample": "Check the plan hash first."},
    {"kind": "phrase", "text": "run folder", "sample": "Look in the run folder."},
    {"kind": "phrase", "text": "run id", "sample": "Pass the run id."},
    {"kind": "phrase", "text": "item key", "sample": "Use the item key."},
    {"kind": "phrase", "text": "recovery line", "sample": "Add the recovery line."},
    {"kind": "phrase", "text": "sync reference", "sample": "Keep the sync reference."},
    {"kind": "phrase", "text": "sync record", "sample": "Write a sync record."},
    {"kind": "phrase", "text": "iteration key", "sample": "Bind the iteration key."},
    {"kind": "phrase", "text": "state root", "sample": "Set the state root."},
    {"kind": "phrase", "text": "fill marker", "sample": "Replace the fill marker."},
    {"kind": "phrase", "text": "pointer file", "sample": "Write the pointer file."},
    {"kind": "phrase", "text": "mapping file", "sample": "Read the mapping file."}
  ],
  "code_shapes": [
    {"kind": "regex", "name": "error code", "pattern": "E-[A-Z]", "sample": "It stops with E-CLK-AUTH."},
    {"kind": "regex", "name": "map code", "pattern": "MAP-[0-9]", "sample": "See MAP-3 for this."},
    {"kind": "regex", "name": "handmade code", "pattern": "HND-[0-9]", "sample": "See HND-2 for this."},
    {"kind": "regex", "name": "story id", "pattern": "E[0-9]+-F[0-9]+-S[0-9]+", "sample": "Story E1-F2-S1 is done."},
    {"kind": "regex", "name": "invariant code", "pattern": "INV-[0-9]", "sample": "It holds INV-1."},
    {"kind": "regex", "name": "worker contract code", "pattern": "WC-[0-9]", "sample": "It follows WC-3."}
  ],
  "characters": [
    {"kind": "char", "name": "backtick", "char": "`", "sample": "Run `this` now."},
    {"kind": "char", "name": "em dash", "char": "\u2014", "sample": "One \u2014 two."},
    {"kind": "char", "name": "en dash", "char": "\u2013", "sample": "One \u2013 two."}
  ],
  "path_shapes": [
    {"kind": "regex", "name": "slash inside a word", "pattern": "[A-Za-z0-9_]/[A-Za-z0-9_]", "sample": "Edit src/lib now."},
    {"kind": "regex", "name": "home folder", "pattern": "~/", "sample": "Look in ~/notes."},
    {"kind": "regex", "name": "markdown ending", "pattern": "\\.md\\b", "sample": "Open preview.md first."},
    {"kind": "regex", "name": "json ending", "pattern": "\\.json\\b", "sample": "Open state.json first."},
    {"kind": "regex", "name": "python ending", "pattern": "\\.py\\b", "sample": "Run driver.py first."},
    {"kind": "regex", "name": "yaml ending", "pattern": "\\.yaml\\b", "sample": "Open config.yaml first."},
    {"kind": "regex", "name": "tsv ending", "pattern": "\\.tsv\\b", "sample": "Open rows.tsv first."}
  ],
  "link_shapes": [
    {"kind": "regex", "name": "http link", "pattern": "http://", "sample": "See http://example.test for it."},
    {"kind": "regex", "name": "https link", "pattern": "https://", "sample": "See https://example.test for it."},
    {"kind": "regex", "name": "issue number", "pattern": "#[0-9]", "sample": "It fixes #12."}
  ]
}
```
## FILE src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
```
{
  "schema": "iteration-clickup-vocabulary/1",
  "about": "Every closed word list of the skill. Scripts and tests both read this file; a word outside its list is refused. Each list is non-empty and holds no word twice.",
  "story_outcomes": [
    "done",
    "cancelled",
    "rolled-over-unchanged",
    "rolled-over-reassigned",
    "newly-planned",
    "dropped",
    "handled-elsewhere"
  ],
  "unresolved_states": ["unclear", "unknown"],
  "how_words": ["duplicate", "replaced", "merged-into", "split-into", "moved"],
  "old_item_actions": ["close", "comment", "reassign", "leave", "close-duplicate"],
  "journal_events": [
    "intent",
    "created",
    "verified",
    "already-correct",
    "drift",
    "failed",
    "unknown",
    "missing",
    "inaccessible",
    "adopted",
    "imported",
    "released",
    "duplicate",
    "deleted-probe"
  ],
  "item_states": [
    "intent",
    "created",
    "verified",
    "unknown",
    "missing",
    "inaccessible",
    "closed",
    "deleted-probe"
  ],
  "item_kinds": ["feature", "task", "legacy-parent", "legacy-task", "probe"],
  "op_words": ["create", "close", "comment", "reassign", "update-text", "delete"],
  "approval_kinds": ["push", "rollover", "handmade", "probe-delete"],
  "ruling_kinds": ["adopt", "handled", "decided", "recreate", "reassign"],
  "channels": ["chat", "relay"],
  "channels_not_yet_allowed": ["dashboard"],
  "outcomes": ["awaiting-approval", "complete", "partial", "skipped", "stopped"],
  "waits": [
    "preview approval",
    "push approval",
    "rollover approval",
    "hand-made approval",
    "iteration-key ruling"
  ],
  "write_kinds": ["create", "update", "reassign", "close", "comment", "move"],
  "priority_words": {
    "1": {"word": "urgent", "status": "UNVERIFIED"},
    "2": {
      "word": "high",
      "status": "verified",
      "evidence": "design section 15: the Iteration 4 items as pushed carry priority high"
    },
    "3": {"word": "normal", "status": "UNVERIFIED"},
    "4": {"word": "low", "status": "UNVERIFIED"}
  }
}
```
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## FILE tests/skills/iteration_clickup/test_data_files.py
```
"""The three closed data files: ``vocabulary.json``, ``error-codes.json`` and ``jargon.json``.

Each file has one check function that returns a list of problems. The real file must give
an empty list; a paired negative breaks one thing in a copy and the same function must
report it. ``EXPECTED_CODES`` names all 32 codes literally with their exit and kind, so a
code missing from the data file, or missing from this table, fails.
"""

import copy
import json
import re

import pytest

from . import idrules
from .loader import DATA

# Characters are written as escapes so that no source file holds a literal dash.
EM_DASH = "\u2014"
EN_DASH = "\u2013"

# code: (exit, kind). The exits are those of design section 11.3.
EXPECTED_CODES = {
    "E-CLK-NOT-A-PERSON-SESSION": (None, "stop-no-block"),
    "E-CLK-RUN-NOT-FOUND": (2, "stop"),
    "E-CLK-RUN-LOCKED": (4, "stop"),
    "E-CLK-CONFIG-MISSING": (2, "stop"),
    "E-CLK-CONFIG-INVALID": (2, "stop"),
    "E-CLK-NO-TOKEN": (2, "stop"),
    "E-CLK-PLAN-NOT-READY": (4, "stop"),
    "E-CLK-PLAN-SHAPE": (2, "stop"),
    "E-CLK-NEEDS-PLAN-SKILL": (2, "stop"),
    "E-CLK-AUTH": (4, "stop"),
    "E-CLK-LIST": (2, "stop"),
    "E-CLK-NO-DUE-DATE": (2, "stop"),
    "E-CLK-WRITER": (4, "stop"),
    "E-CLK-STATE-INVALID": (4, "stop"),
    "E-CLK-ITERATION-KEY": (5, "wait"),
    "E-CLK-PREVIOUS-MISSING": (2, "stop"),
    "E-CLK-IMPORT-UNMATCHED": (4, "stop"),
    "E-CLK-PAGE-CAP": (3, "stop"),
    "E-CLK-RATE-LIMITED": (3, "stop"),
    "E-CLK-READ": (3, "stop"),
    "E-CLK-AMBIGUOUS": (5, "wait"),
    "E-CLK-WORKER-STALLED": (4, "stop"),
    "E-CLK-TEXT-CHECK": (4, "stop"),
    "E-CLK-APPROVAL-REFUSED": (4, "stop"),
    "E-CLK-APPROVAL-STALE": (4, "stop"),
    "E-CLK-NOT-APPROVED": (4, "stop"),
    "E-CLK-DELETE-REFUSED": (4, "stop"),
    "E-CLK-UNMAPPED-MATCH": (4, "stop"),
    "E-CLK-WRITE-UNKNOWN": (1, "stop"),
    "E-CLK-WRITE-FAILED": (1, "finding"),
    "E-CLK-DRIFT": (1, "finding"),
    "E-CLK-DUPLICATE-FOUND": (1, "finding"),
}
KINDS = {"stop", "wait", "finding", "stop-no-block"}
CODE_KEYS = {"code", "exit", "kind", "steps", "meaning", "told"}
# the second fields, on exactly these codes
SECOND_FIELDS = {
    "E-CLK-AMBIGUOUS": ("kind_in_plan_run", "finding"),
    "E-CLK-UNMAPPED-MATCH": ("kind_in_derive", "finding"),
    "E-CLK-PAGE-CAP": ("note_in_s9", True),
    "E-CLK-RATE-LIMITED": ("note_in_s9", True),
    "E-CLK-READ": ("note_in_s9", True),
    "E-CLK-CONFIG-MISSING": ("contract_status", "skipped"),
    "E-CLK-NO-TOKEN": ("contract_status", "skipped"),
}
KIND_COUNTS = {"wait": 2, "finding": 3, "stop-no-block": 1, "stop": 26}

# the lists whose members the task names exactly
EXACT_LISTS = {
    "story_outcomes": [
        "done",
        "cancelled",
        "rolled-over-unchanged",
        "rolled-over-reassigned",
        "newly-planned",
        "dropped",
        "handled-elsewhere",
    ],
    "unresolved_states": ["unclear", "unknown"],
    "how_words": ["duplicate", "replaced", "merged-into", "split-into", "moved"],
    "old_item_actions": ["close", "comment", "reassign", "leave", "close-duplicate"],
    "approval_kinds": ["push", "rollover", "handmade", "probe-delete"],
    "channels": ["chat", "relay"],
    "channels_not_yet_allowed": ["dashboard"],
}
# the lists that must also hold these words (and may hold more)
MUST_HOLD = {
    "journal_events": ["deleted-probe"],
    "item_states": ["deleted-probe"],
    "item_kinds": ["probe"],
    "op_words": ["delete"],
}
OTHER_LISTS = {
    "ruling_kinds",
    "outcomes",
    "waits",
    "write_kinds",
}
LIST_NAMES = set(EXACT_LISTS) | set(MUST_HOLD) | OTHER_LISTS

JARGON_SECTIONS = {
    "words": "word",
    "phrases": "phrase",
    "code_shapes": "regex",
    "characters": "char",
    "path_shapes": "regex",
    "link_shapes": "regex",
}
JARGON_WORDS = ["epic", "wave", "stub", "ruling", "lane"]


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def raw(name):
    return (DATA / name).read_text(encoding="utf-8")


def check_error_codes(data):
    problems = []
    codes = data.get("codes")
    if not isinstance(codes, list):
        return ["codes is not a list"]
    names = [c.get("code") for c in codes]
    for name in {n for n in names if names.count(n) > 1}:
        problems.append(f"{name}: listed twice")
    if len(codes) != 32:
        problems.append(f"{len(codes)} codes, not 32")
    for name in set(EXPECTED_CODES) - set(names):
        problems.append(f"{name}: missing from the data file")
    for name in set(names) - set(EXPECTED_CODES):
        problems.append(f"{name}: not in the expected table")
    counts = {}
    for item in codes:
        name = item.get("code")
        if not isinstance(name, str) or not name.startswith("E-CLK-"):
            problems.append(f"{name!r}: does not start with E-CLK-")
        code_exit = item.get("exit")
        in_range = isinstance(code_exit, int) and not isinstance(code_exit, bool)
        if code_exit is not None and not (in_range and 0 <= code_exit <= 5):
            problems.append(f"{name}: exit {code_exit!r} is not null or 0 to 5")
        kind = item.get("kind")
        if kind not in KINDS:
            problems.append(f"{name}: kind {kind!r} is not one of {sorted(KINDS)}")
        counts[kind] = counts.get(kind, 0) + 1
        if name in EXPECTED_CODES and (code_exit, kind) != EXPECTED_CODES[name]:
            problems.append(
                f"{name}: exit and kind are {(code_exit, kind)}, expected {EXPECTED_CODES[name]}"
            )
        steps = item.get("steps")
        if not (
            isinstance(steps, list)
            and steps
            and all(isinstance(s, str) and s.strip() for s in steps)
        ):
            problems.append(f"{name}: steps is not a non-empty list of words")
        for field in ("meaning", "told"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                problems.append(f"{name}: {field} is empty")
        extras = {k: v for k, v in item.items() if k not in CODE_KEYS}
        wanted = SECOND_FIELDS.get(name)
        if extras != ({wanted[0]: wanted[1]} if wanted else {}):
            problems.append(f"{name}: second fields are {extras}, expected {wanted}")
    for kind, number in KIND_COUNTS.items():
        if counts.get(kind, 0) != number:
            problems.append(f"{counts.get(kind, 0)} codes of kind {kind}, not {number}")
    return problems


def _list_problems(name, value):
    if not isinstance(value, list) or not value:
        return [f"{name}: not a non-empty list"]
    found = []
    if not all(isinstance(w, str) and w.strip() for w in value):
        found.append(f"{name}: holds a word that is not a non-empty string")
    for word in {w for w in value if value.count(w) > 1}:
        found.append(f"{name}: {word!r} is listed twice")
    return found


def check_vocabulary(data):
    problems = []
    for name in sorted(LIST_NAMES):
        if name not in data:
            problems.append(f"{name}: missing")
            continue
        problems += _list_problems(name, data[name])
    for name, words in EXACT_LISTS.items():
        if isinstance(data.get(name), list) and sorted(data[name]) != sorted(words):
            problems.append(f"{name}: is {data[name]}, expected {words}")
    for name, words in MUST_HOLD.items():
        for word in words:
            if isinstance(data.get(name), list) and word not in data[name]:
                problems.append(f"{name}: lacks {word!r}")
    priority = data.get("priority_words")
    if not isinstance(priority, dict) or set(priority) != {"1", "2", "3", "4"}:
        return problems + ["priority_words: keys are not exactly 1 to 4"]
    for key, entry in priority.items():
        if not isinstance(entry.get("word"), str) or not entry["word"].strip():
            problems.append(f"priority_words[{key}]: no word")
        wanted = "verified" if key == "2" else "UNVERIFIED"
        if entry.get("status") != wanted:
            problems.append(f"priority_words[{key}]: status is not {wanted}")
    if priority["2"].get("word") != "high":
        problems.append("priority_words[2]: word is not high")
    return problems


def _entry_label(entry):
    return entry.get("text") or entry.get("name") or entry.get("char")


def _sample_fails(kind, entry):
    """True when the entry's own sample is caught by the entry."""
    sample = entry["sample"]
    if kind in ("word", "phrase"):
        pattern = r"(?<!\w)" + re.escape(entry["text"]) + r"(?!\w)"
        return re.search(pattern, sample, re.IGNORECASE) is not None
    if kind == "regex":
        return re.search(entry["pattern"], sample) is not None
    return entry["char"] in sample


def check_jargon(data, text):
    problems = []
    if EM_DASH in text or EN_DASH in text:
        problems.append("the file holds a literal em or en dash")
    for section, kind in JARGON_SECTIONS.items():
        entries = data.get(section)
        if not isinstance(entries, list) or not entries:
            problems.append(f"{section}: not a non-empty list")
            continue
        for entry in entries:
            label = f"{section}[{_entry_label(entry)}]"
            if entry.get("kind") != kind:
                problems.append(f"{label}: kind is not {kind}")
                continue
            sample = entry.get("sample")
            if not isinstance(sample, str) or not sample.strip():
                problems.append(f"{label}: no sample")
            elif not _sample_fails(kind, entry):
                problems.append(f"{label}: its sample does not fail the entry")
    words = [e.get("text") for e in data.get("words", [])]
    if sorted(words) != sorted(JARGON_WORDS):
        problems.append(f"words are {words}, expected {JARGON_WORDS}")
    names = {e.get("name") for e in data.get("characters", [])}
    if names != {"backtick", "em dash", "en dash"}:
        problems.append(f"characters are {sorted(names)}")
    for escape in ("\\u2014", "\\u2013"):
        if escape not in text:
            problems.append(f"the file lacks the escape {escape}")
    return problems


# --- the real files ---


def test_error_codes_file_is_clean():
    assert check_error_codes(load("error-codes.json")) == []


def test_error_codes_second_fields_sit_on_exactly_the_named_codes():
    by_code = {c["code"]: c for c in load("error-codes.json")["codes"]}
    with_extras = {n for n, c in by_code.items() if set(c) - CODE_KEYS}
    assert with_extras == set(SECOND_FIELDS)
    for name, (field, value) in SECOND_FIELDS.items():
        assert by_code[name][field] == value


def test_vocabulary_file_is_clean():
    assert check_vocabulary(load("vocabulary.json")) == []


def test_vocabulary_priority_two_is_high_and_verified():
    priority = load("vocabulary.json")["priority_words"]
    assert priority["2"]["word"] == "high" and priority["2"]["status"] == "verified"
    assert {priority[k]["status"] for k in "134"} == {"UNVERIFIED"}


def test_jargon_file_is_clean():
    assert check_jargon(load("jargon.json"), raw("jargon.json")) == []


def test_jargon_file_holds_the_dashes_as_escapes_only():
    text = raw("jargon.json")
    assert EM_DASH not in text and EN_DASH not in text
    data = load("jargon.json")
    chars = {e["name"]: e["char"] for e in data["characters"]}
    assert chars["em dash"] == EM_DASH and chars["en dash"] == EN_DASH


@pytest.mark.parametrize("name", ["vocabulary.json", "error-codes.json", "jargon.json"])
def test_data_files_hold_no_id_like_token(name):
    assert idrules.problems(load(name)) == []


# --- paired negatives: each break must be caught by the same check function ---


def _codes(mutate):
    data = copy.deepcopy(load("error-codes.json"))
    mutate(data["codes"])
    return check_error_codes(data)


def _find(codes, name):
    return next(c for c in codes if c["code"] == name)


ERROR_CODE_BREAKS = {
    "duplicate code": lambda codes: codes.__setitem__(1, copy.deepcopy(codes[0])),
    "33rd code": lambda codes: codes.append(
        {**copy.deepcopy(codes[1]), "code": "E-CLK-EXTRA"}
    ),
    "code without the prefix": lambda codes: codes[1].update(code="E-XXX-RUN"),
    "exit out of range": lambda codes: _find(codes, "E-CLK-AUTH").update(exit=6),
    "exit that is not an integer": lambda codes: _find(codes, "E-CLK-AUTH").update(
        exit="4"
    ),
    "third wait": lambda codes: _find(codes, "E-CLK-AUTH").update(kind="wait"),
    "unknown kind": lambda codes: _find(codes, "E-CLK-AUTH").update(kind="halt"),
    "wrong exit": lambda codes: _find(codes, "E-CLK-AUTH").update(exit=3),
    "missing code": lambda codes: codes.pop(),
    "second field missing": lambda codes: _find(codes, "E-CLK-READ").pop("note_in_s9"),
    "second field on another code": lambda codes: _find(codes, "E-CLK-AUTH").update(
        note_in_s9=True
    ),
    "empty told": lambda codes: _find(codes, "E-CLK-AUTH").update(told=""),
}


@pytest.mark.parametrize("name", sorted(ERROR_CODE_BREAKS))
def test_error_code_check_fails_on(name):
    assert _codes(ERROR_CODE_BREAKS[name]) != []


def test_every_expected_code_is_named_once_with_its_exit_and_kind():
    assert len(EXPECTED_CODES) == 32
    kinds = [kind for _, kind in EXPECTED_CODES.values()]
    assert {k: kinds.count(k) for k in KIND_COUNTS} == KIND_COUNTS


def _vocabulary(mutate):
    data = copy.deepcopy(load("vocabulary.json"))
    mutate(data)
    return check_vocabulary(data)


VOCABULARY_BREAKS = {
    "duplicate word": lambda d: d["story_outcomes"].append("done"),
    "empty list": lambda d: d.__setitem__("channels_not_yet_allowed", []),
    "missing list": lambda d: d.pop("waits"),
    "no deleted-probe event": lambda d: d["journal_events"].remove("deleted-probe"),
    "no probe kind": lambda d: d["item_kinds"].remove("probe"),
    "priority two unverified": lambda d: d["priority_words"]["2"].update(
        status="UNVERIFIED"
    ),
    "priority three verified": lambda d: d["priority_words"]["3"].update(
        status="verified"
    ),
    "priority four missing": lambda d: d["priority_words"].pop("4"),
}


@pytest.mark.parametrize("name", sorted(VOCABULARY_BREAKS))
def test_vocabulary_check_fails_on(name):
    assert _vocabulary(VOCABULARY_BREAKS[name]) != []


def _jargon(mutate, text=None):
    data = copy.deepcopy(load("jargon.json"))
    mutate(data)
    return check_jargon(data, raw("jargon.json") if text is None else text)


JARGON_BREAKS = {
    "word without a sample": lambda d: d["words"][0].pop("sample"),
    "phrase with an empty sample": lambda d: d["phrases"][0].update(sample=" "),
    "shape without a sample": lambda d: d["code_shapes"][0].pop("sample"),
    "sample the entry does not catch": lambda d: d["words"][0].update(sample="clear"),
    "regex sample the pattern does not catch": lambda d: d["link_shapes"][0].update(
        sample="plain words"
    ),
    "word dropped": lambda d: d["words"].pop(),
    "empty section": lambda d: d.__setitem__("path_shapes", []),
}


@pytest.mark.parametrize("name", sorted(JARGON_BREAKS))
def test_jargon_check_fails_on(name):
    assert _jargon(JARGON_BREAKS[name]) != []


@pytest.mark.parametrize("dash", [EM_DASH, EN_DASH])
def test_jargon_check_fails_on_a_literal_dash(dash):
    assert _jargon(lambda d: None, raw("jargon.json") + dash) != []
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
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
