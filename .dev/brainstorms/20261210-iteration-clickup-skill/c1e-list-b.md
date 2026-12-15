# C-1e list (b): told sentences checked against the code

Independent reader. Built from the code of src/superclaude/skills/sc-iteration-clickup-protocol/ (SKILL).

## Part 1 table of the 32 told sentences

Paths: SKILL = src/superclaude/skills/sc-iteration-clickup-protocol. `iterclick.py:N` = SKILL/scripts/iterclick.py. Libraries are `lib/<name>.py:N` under SKILL/scripts.
refs/errors.md was compared with data/error-codes.json cell by cell (code, exit, kind, steps, told) by a script: 32 rows each, 0 differences.
How `next` is built (read from the code): `_next` (iterclick.py:884-887) gives `--resume <run id>` when the code is in RESUMABLE (:652-660: RATE-LIMITED, READ, WORKER-STALLED, TEXT-CHECK, AMBIGUOUS) and a run id is known, else `_command` (:858-874) = the start command, or None when the start flags are not known. At `intake` the start flags are always known (they are the flags), so `next` is never None there. At `resume`/`status` before the run folder is attached (RUN-NOT-FOUND, RUN-LOCKED, any config error from `_find_run`) the flags are not known: `next` is None. At a `--run` verb they come from the run's facts.json (None if it is unreadable or absent). Overrides: ITERATION-KEY (:915-927), blocked run (:826-834, :2578-2584), `finish` (:3672) and `status` (:3199).
What a stop always writes (so "wrote nothing" can only mean ClickUp or the journal, never files): a line in record.md, the step's entry in state.json (ended false) and its `stop`, result.md, and, on a plan-run start whose planning folder exists, clickup/return-contract.yaml (`_conclude` :966-1013, `_write_contract` :934-951). Only a stop before the run folder exists (intake before `new_run`; every resume/status stop before attach) writes no run file; the contract is still written for intake.

Last column: OK = no disagreement found; D-n = see Part 3.

| # | Code | Exit / kind / steps (json) | Told sentence (verbatim) | Instructions the sentence gives | Factual claims it makes | Raised in this version? | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | E-CLK-NOT-A-PERSON-SESSION | none / stop-no-block / before S0 | This skill only runs in a session a person started, so it did not run. | none | "did not run" | No. The driver never raises it; it is the session rule of SKILL.md:48 and the command file. `next` can never be anything (no block is printed). | OK |
| 2 | E-CLK-RUN-NOT-FOUND | 2 / stop / before S0 | No run with that id exists in the team state folder; check the run id and the state folder. | check the run id and the state folder | no run with that id exists | Yes: iterclick.py:814 (`--run` verb whose folder has no state.json), :2931 (run id not of the run-id shape), :2939 (no folder under `<state root>/*/runs/`) | D-22 (wording only) |
| 3 | E-CLK-RUN-LOCKED | 4 / stop / any writing step | Another run holds the lock; wait for it to end, or take it over by name if you are sure it is dead. | wait; take it over by name | another run holds the lock | Yes: state.py:228-250 (`lock`: run.lock or writer.lock exists), state.py:337-342 (`new_run`: run folder exists). Sites: `_lock_run` (:2957-2958), intake writer.lock (:1430, :1492), import (:1210), derive (:2206) | D-17 |
| 4 | E-CLK-CONFIG-MISSING | 2 / stop / S0 (contract skipped) | The team file was not found; create it or pass the path with the config flag. | create it; pass the path with the config flag | the team file was not found | Yes: lib/config.py:123 (no file at the path; a pointer's target missing); intake :1416, resume/status :2929, every `--run` verb loads `<run>/config.lock.json` (:1636, :2180, :2436, :2778, :3139, :3583), probe :261 | D-6 |
| 5 | E-CLK-CONFIG-INVALID | 2 / stop / S0 | The team file breaks a rule at the key path shown; fix that key and start again. | fix that key; start again | a team-file key is broken; a key path is shown | Yes: many sites (Part 2) | D-7 (key `config`) |
| 6 | E-CLK-NO-TOKEN | 2 / stop / S0 (contract skipped) | The ClickUp token is not set; set it in the shell that runs Claude Code. It is never asked for in chat. | set the token in the shell | the token is not set | Yes: intake :1418-1419 and probe :606-607 only. Any other verb with no token gets E-CLK-AUTH (clickup_api.py:164-166). | OK where raised (see D-15 for the other verbs) |
| 7 | E-CLK-PLAN-NOT-READY | 4 / stop / S0, every resume | The planning run is not ready or has changed since this run began; finish the plan and get it approved, then start a new ClickUp run. | finish the plan; get it approved; start a new run | the plan is not ready, or changed | Yes: lib/inputs.py:180, :490 (four conditions); resume :3013-3014 and `inputs.plan_hash` :336 | D-4 |
| 8 | E-CLK-PLAN-SHAPE | 2 / stop / S0, S2 | A planning file has a shape this skill does not know, or one story sits on two tasks; fix the plan and start again. | fix the plan; start again | a planning file has an unknown shape, or a story is on two tasks | Yes (Part 2) | D-16 |
| 9 | E-CLK-NEEDS-PLAN-SKILL | 2 / stop / S0 | The planning skill is not installed; install it, or correct the text worker or planning scripts setting, and start again. | install; correct the setting; start again | the planning skill is not installed | Yes: iterclick.py:1274 (agent file), :1276 (planning driver) | OK |
| 10 | E-CLK-AUTH | 4 / stop / any step with a ClickUp call | The token's account cannot read or write the list; check the token's user and its access to the workspace. | check the token's user and its access | the account cannot read or write the list | Yes (Part 2) | D-15 |
| 11 | E-CLK-LIST | 2 / stop / S0 | The target list cannot be read or is in another folder than the one the team file names; check the list id and folder id. | check the list id and folder id | list unreadable, or in another folder | Yes: iterclick.py:1317, :1322 | OK |
| 12 | E-CLK-NO-DUE-DATE | 2 / stop / S0 | The plan has no end date for this iteration, so no due date can be set; add the end date to the plan. | add the end date to the plan | no end date | Yes: iterclick.py:1424-1425 | OK |
| 13 | E-CLK-WRITER | 4 / stop / S0 | The token's account and the writer in the team file must be the same person. | none (a rule) | the two accounts differ | Yes: iterclick.py:1465-1466 | OK |
| 14 | E-CLK-STATE-INVALID | 4 / stop / S0 to S9 | The state folder or one iteration's records cannot be trusted at the path shown. | none | a path is shown | Yes (Part 2) | D-5 |
| 15 | E-CLK-ITERATION-KEY | 5 / wait / S0 of a plan-run start | This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the same command again. | give the answer shown; send the same command again | the key is bound to another iteration | Yes: state.py:641-652 via iterclick.py:1431 (the run's own iteration) and :1167 (each receipt_imports iteration) | D-8 |
| 16 | E-CLK-PREVIOUS-MISSING | 2 / stop / S0 | The previous iteration cannot be read; add its receipt to the receipt imports, correct the state root, or pass previous none. | add receipt; correct state root; pass previous none | the previous iteration cannot be read | Yes (Part 2) | OK |
| 17 | E-CLK-IMPORT-UNMATCHED | 4 / stop / S0, S2 | A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan. | fix the receipt or the plan | a receipt item matches nothing | Yes, at S0 only: lib/journal.py:1248 via iterclick.py:1175 (intake and the import verb). Nothing at S2 raises it. | OK |
| 18 | E-CLK-PAGE-CAP | 3 / stop / S1, S2, S6, S9 (note in S9) | A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again. | raise the page limit; run again | the listing is longer than the limit | Yes: iterclick.py:1577 (`read`; and `status` through `_read_listing` :3144). Not at S2. At S9 it is only a note (:3688). | D-18 |
| 19 | E-CLK-RATE-LIMITED | 3 / stop / S0, S1, S6 to S9 | ClickUp asked us to slow down; run resume after the time shown. | run resume after the time shown | rate limit; a time is shown | Yes (Part 2) | D-2 |
| 20 | E-CLK-READ | 3 / stop / S0, S1, S6 to S9 | A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again. | run resume when ClickUp answers again | a read failed; the run stopped there | Yes (Part 2) | D-2 |
| 21 | E-CLK-AMBIGUOUS | 5 / wait (finding in a plan-run) / S2, S6 | Two or more ClickUp tasks look like the same item; settle them in ClickUp. | settle them in ClickUp | two or more tasks look alike | Yes: a wait only in `derive` after a `resume` (iterclick.py:2220-2221); a finding (not a stop) in a plan-run start (desired.json `findings`) | D-3 |
| 22 | E-CLK-WORKER-STALLED | 4 / stop / S3 | The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume. | fix the cause; run resume | job not finished, for the cause shown; no other writer is used | Yes (Part 2) | D-1 |
| 23 | E-CLK-TEXT-CHECK | 4 / stop / S3 | The written text for the item shown failed the rule shown twice; run resume to try that step again. | run resume | the text for the item shown failed the rule shown, twice | Yes: iterclick.py:2554-2559 | D-21 (note) |
| 24 | E-CLK-APPROVAL-REFUSED | 4 / stop / S5, C-0 probe write half, C-0 probe-delete line | That line was not accepted: it must be exact, for this run, from the approver, and sent by chat or a coordinator's relay. | send a corrected line | the line was not accepted | Yes, but at a step the json does not list: intake :1283-1284 and state.py:551-575 (iteration-key ruling). S5 and the probe write half are not built. | D-9 |
| 25 | E-CLK-APPROVAL-STALE | 4 / stop / S6 to S8, probe --cleanup | The files you approved have changed since, so this step wrote nothing; read the new preview and approve again. | read the new preview; approve again | files changed since approval; the step wrote nothing | Reachable only at `preview`, through approvals.py:59/125 (D-10); S6 to S8 and probe cleanup not built | D-10 |
| 26 | E-CLK-NOT-APPROVED | 4 / stop / S6 to S8, probe --cleanup | That part has no recorded approval, so this step wrote nothing; send the approval line first. | send the approval line first | no recorded approval; the step wrote nothing | Not raised (no `apply` verb, no approvals). Design 11.1 (line 497, 800). | D-11 |
| 27 | E-CLK-DELETE-REFUSED | 4 / stop / C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; no delete was sent, so remove it by hand. | remove it by hand | not deleted; no delete sent | Not raised (probe write half not built). Design line 838. | D-13 |
| 28 | E-CLK-UNMAPPED-MATCH | 4 / stop (finding in derive) / S2, S6 | A ClickUp task looks like one of our items but is in no record; import its receipt. | import its receipt | the task looks like ours and is in no record | Yes, as a finding of S2 (desired.json `findings`, preview part 4, finish's escalation); the S6 stop is not built | D-19 |
| 29 | E-CLK-WRITE-UNKNOWN | 1 / stop / S6 to S8, C-0 probe | ClickUp did not answer after a create was sent; run resume, which checks first. Nothing is sent twice. | run resume | no answer after a create; nothing is sent twice | Not raised: the helper raises `unknown` only for a write (clickup_api.py:195, :202, :223) and no verb sends one. | D-12 |
| 30 | E-CLK-WRITE-FAILED | 1 / finding / S6 to S8 | ClickUp refused one change, for the item and call shown; the other changes went on. | none | one change refused; the other changes went on | Not raised. Design line 816. | D-14 |
| 31 | E-CLK-DRIFT | 1 / finding / S6 to S8 | Someone changed this item since the preview, so it was left alone; a new run shows a new preview. | start a new run | the item changed; it was left alone | Not raised. Design lines 822-823. | OK |
| 32 | E-CLK-DUPLICATE-FOUND | 1 / finding / S9 | An item exists twice in ClickUp; close the extra task by hand with a comment. Nothing is deleted. | close the extra task by hand with a comment | an item exists twice; nothing is deleted | Yes: iterclick.py:3328-3403, :3556-3559 (a finding; outcome partial, exit 1) | OK for the sentence; D-20 for `next` |

## Part 2 per-cause checks

One row per cause the code can give in this version. Columns: id | raise site | verb, step | words printed on the ITERCLICK line (`key=`/`detail=`/`reason=`/`cause=`) | does each instruction of the told sentence work for this cause | claims true? | `next` the block gives | verdict (OK or the D-n).
"Printed" = what `_conclude` (iterclick.py:972) puts on the line: `code` and `stop.fields` only. `_Stop.detail` and `.message` of a StateError are held, never printed (docstring :230-231, `_as_stop` :790-794).
Verbs: intake (S0), import (S0), read (S1), derive (S2), texts (S3), preview (S4), finish (S9), resume, status (no step; read-only), probe (C-0 read half, no run, no block, no `next`).

### E-CLK-NOT-A-PERSON-SESSION
- C1.1 Not raised by the driver. Judged against design 11.1 and SKILL.md:48: the sentence says what happened and gives no instruction; no block, so `next` is nothing. OK.

### E-CLK-RUN-NOT-FOUND (told: check the run id and the state folder)
- C2.1 `_prepare` :813-814, a `--run <folder>` verb whose folder has no state.json. Printed: nothing. Instruction works only in part: the verb takes a folder path, not an id. `next` None (run_dir not attached, flags unknown). D-22.
- C2.2 `_find_run` :2930-2931, `--run-id` not of the shape `icu-<key>-<yyyymmdd>-<hhmm>[-n]`. Works (check the id). `next` None. OK.
- C2.3 `_find_run` :2938-2939, no folder `<state root>/*/runs/<id>` (also a folder whose iteration name starts with `_`). Works: check id, check the state folder (the team file's `state_root`). `next` None. OK.

### E-CLK-RUN-LOCKED (told: wait, or take it over by name)
- C3.1 `_lock_run` :2957-2958 -> `ctx.take_lock` -> state.py:240-248: `run.lock` exists, at resume or status. resume has `--take-over` (:504), status has none (:507-508). Wait works. Take over works through `resume --take-over` (not through status; the sentence does not say which verb). Nothing is attached, nothing written in the run (docstring :2953-2954). `next` None. OK.
- C3.2 intake's first `writer.lock` hold (:1430, `writer_lock(state_root, None, "intake")`, run id null) held by another session. Wait works. Take over does NOT: `state.take_over` moves a writer.lock only when its `run` equals the run being taken over (state.py:298-299), and a run being resumed cannot have run id null; no verb moves it. `next` = start command (`_command`, flags known). Run not created, contract written (planning folder exists). D-17.
- C3.3 `writer.lock` held by another run's intake second hold (:1492), import (:1210) or derive (:2206). Wait works. Take over works only by `resume --take-over` of THAT run (state.py:298-299). `next`: start command (intake) or the run's start command (import/derive, from facts.json). OK (the sentence says "by name": the person names the run being taken over).
- C3.4 `new_run` state.py:337-342, run folder already exists (two starts in one minute with the same id collide only if `make_run_id` raced). Wait works; nothing to take over (no lock). Rare; `next` start command. OK.
- C3.5 `--run` verbs when run.lock is already held: NOT refused (`_prepare` :815-821 reuses the held lock). Noted so nobody expects RUN-LOCKED there.

### E-CLK-CONFIG-MISSING (told: create it or pass the path with the config flag)
- C4.1 intake, default team-file path absent (lib/config.py:122-123 via :1416). Works (`--config` exists on intake). Printed: `key=config`. `next` start command. OK. Contract written `skipped`/`config_missing` (state.py:829-832).
- C4.2 intake, `--config` names a missing path. Works. Same. OK.
- C4.3 intake, pointer file whose target is missing (config.py:155-156, label `config_path`). Works: "create it" (the target). OK.
- C4.4 resume or status, `--config` absent and the default path missing, or the path given is wrong (:2929). Works (`--config` exists on both). `next` None. OK.
- C4.5 any `--run` verb (import, read, derive, texts, preview, finish) when `<run>/config.lock.json` is missing (:1197, :1636, :2180, :2436, :2778, :3139, :3583). RUN IT: I ran `derive --run <folder with state.json only>`: `ITERCLICK derive stop code=E-CLK-CONFIG-MISSING key=config`, outcome `skipped`, `stop: E-CLK-CONFIG-MISSING`, `next: null`. The instruction "pass the path with the config flag" cannot be followed: these verbs have no `--config`. The thing missing is the run's own copy, not the team file. D-6.

### E-CLK-CONFIG-INVALID (told: fix that key and start again)
Key path printed as `key=`; a token-shaped key shows as `?`.
- C5.1 intake, any rule of lib/config.py `validate` (every key of 13.6), reached through :1416 `load`. Works; `next` start command (flags known). OK.
- C5.2 intake `_team_copy` :1263, key `config`: the file changed between the two reads of the start. "fix that key" has nothing to fix; starting again works. Marginal, merged into D-7.
- C5.3 intake `_check_list` :1330, key `status_open` or `status_closed`: the list has no status of that name. "Fix that key" works (or change the list). `next` start. OK.
- C5.4 intake :1345 key `approver` (not an approver of the plan); :1349 key `people.<id>` (a person with a task has no people entry); :1351 key `people.<id>.clickup_user_id` (not on the workspace roster). Works. OK.
- C5.5 intake :1470, key `workspace_id`: the roster read answered no members. Works. OK.
- C5.6 `due_ms` :1239, key `due_local_time`: a clock change skips or doubles that time on the end date. Works. OK.
- C5.7 derive `_check_plan` :1797, key `people.<id>`: not reachable after intake's :1349 unless the run's config.lock.json copy was edited. OK.
- C5.8 any `--run` verb loading the run's copy of the team file that now fails validation (copy edited), key = the failing key of the COPY. "Fix that key and start again": editing the team file does not change the copy; starting again (new run) is what works; resume would refuse. `next` the run's start command. OK.
- C5.9 `_find_run` :2945-2946, resume or status: the team file given is not the run's own (its SHA-256 differs from config.lock.json), key `config`. There is no key `config` to fix; the thing to do is put the run's team file back (then resume or status again) or start a new run. `next` None (flags unknown). D-7.
- C5.10 resume or status: the new `--config` file fails validation (key path of it). Works (fix, then run resume/status again, or start again). `next` None. OK.
- C5.11 probe :263-297 and :564-577 (keys `$`, `workspace_id`, `list_id`, `department.*`, `status_closed`, and FLAG names `--parent-task`, `--closed-subtask`, `--archived-subtask`, `--missing-task`, `--hidden-task`, `--gh-issue`, `--out`): the key is not a team-file key for the flags, and probe has no "start again". Developer verb; wording is loose. Noted, not a D (probe has no told-sentence consumer in the skill text).

### E-CLK-NO-TOKEN (told: set the token in the shell that runs Claude Code)
- C6.1 intake :1418-1419 (after config, before anything else; no run folder yet). Works. `next` start command. Contract `skipped`/`no_token`. OK.
- C6.2 probe :606-607. Works. No block.
- Not raised by any other verb: with the token unset, read/derive/status/finish/import get E-CLK-AUTH (C10.2).

### E-CLK-PLAN-NOT-READY (told: finish the plan and get it approved, then start a new run)
Printed: intake `detail=<condition>` (InputError path, :797-798); resume `condition=plan_hash_changed`.
- C7.1 intake, condition `planning run folder` (inputs.py:180: `--plan-run` is not a folder). "Finish the plan and get it approved" does not apply; the fix is the path. `next` start command. D-4.
- C7.2 intake, condition `waves 0 to 12 ended` (inputs.py:443-444). Works (finish the plan, start again). OK.
- C7.3 intake, condition `plan approved` (inputs.py:445-446). Works. OK.
- C7.4 intake, condition `iteration agrees` (inputs.py:447-448: facts.json absent, no title/start, or its iteration id differs from `--iteration`). "Finish the plan and get it approved" does not apply when the cause is a wrong `--iteration`. D-4.
- C7.5 resume :3013-3014, plan hash differs from the one S0 recorded. Works as written (start a new run); `next` start command (flags from facts.json). OK. (`resume` stops here; SKILL.md:109 agrees.)
- C7.6 resume, `inputs.plan_hash` -> `_run` :180 `planning run folder` (planning folder gone or moved). Same as C7.1 for the person: D-4.
- `state.write_contract` also raises PLAN_NOT_READY when it cannot write the contract (state.py:777-790); `_write_contract` swallows it (iterclick.py:950-951): never shown.

### E-CLK-PLAN-SHAPE (told: a planning file has an unknown shape, or one story on two tasks; fix the plan and start again)
Printed: `detail=<file: what>` for an InputError; nothing for a StateError.
- C8.1 intake, planning-run files (inputs.py:192-250, :371, :470-553: plan/map.json, config.lock.json, keys.tsv, facts.json, record.md first line). Works. OK.
- C8.2 intake, one story on two tasks (inputs.py:527, :536) or `_check_plan` at derive (:1804). Works. OK.
- C8.3 intake `due_ms` :1226-1233: the end date or the planning config's `time_zone` is not usable. The plan's own config; works. OK.
- C8.4 intake `state.iteration_key` (state.py:594, :596, :633): iteration has no id/title, bad dates, or a title with no letters or digits. In the plan. Works. OK.
- C8.5 intake `previous_iteration` state.py:681 (start date not valid) in the plan. OK.
- C8.6 intake `_previous` -> `inputs.previous_projection` (:1405, and :1153-1157 for a receipt with bare numbers): `stories.json` of the PREVIOUS published handoff is missing, not JSON, or has a bad row (inputs.py:746-771). It is not "the plan". The fix is that handoff folder (or `--previous none`). D-16.
- C8.7 texts --prepare :2441-2442: an item name holds a line break, `-->` or `{{` (names come from the team file `item_prefix` and the plan). "Fix the plan" is incomplete (also the team file prefix; editing the team file means a new run). `next` start command. D-16.
- `desired.json` shape faults at derive/texts/preview raise STATE-INVALID, not PLAN-SHAPE.

### E-CLK-NEEDS-PLAN-SKILL
- C9.1 :1274 `missing=worker-agent`: no `<text_worker>.md` under `<project>/.claude/agents/` or `<home>/.claude/agents/`. Works. OK.
- C9.2 :1276 `missing=planning-driver`: `find_driver` finds no `<planning_scripts>` under `<home>/.claude/skills/` or `<project>/.claude/skills/` (texts.py:586-590). Works. OK.
- Claims: nothing written but the contract; both checks come before the plan is read (:1420), so no run folder. True.

### E-CLK-AUTH (told: the token's account cannot read or write the list; check the token's user and its access)
Printed: `step=<verb or call>` only. Not resumable (RESUMABLE), so `next` is the start command.
- C10.1 any GET answered 401 or 403 (clickup_api.py:214-215): intake /user, /team, /list; import/derive `get_task` (a task 403 is first tested with /user, :316-322); read/status/finish listings. Works: check the account and workspace access. "cannot read or write the list" is loose for /user at S0 but accepted. `next` start command (new run) although resume would also work after the fix. OK.
- C10.2 the token variable is unset or empty on any verb but intake and probe (clickup_api.py:164-166 raises `auth` before any request). The sentence blames the account and the access; the cause is the shell. `meaning` ("HTTP 401 or 403") omits this cause. D-15.
- C10.3 `get_task` got a 403, then the check call GET /user failed for ANY reason (rate limit, network): reported as auth (:319-322). The sentence misleads; rare. D-15 (sub-point).

### E-CLK-LIST
- C11.1 `_check_list` :1314-1317: GET /list answered not_found, bad_response or an `http_4xx` other than 401/403/429. Works. OK. (A 5xx or a lost connection is E-CLK-READ; a 401/403 is E-CLK-AUTH; a 429 is E-CLK-RATE-LIMITED, :1318 re-raises.)
- C11.2 :1321-1322: the list sits in another folder than `folder_id`. Works. OK.

### E-CLK-NO-DUE-DATE
- C12.1 :1424-1425: facts.json of the plan has no `iteration.end`. "Add the end date to the plan" works only through the planning skill (plan hash changes; a new start is needed; `next` start command). OK.

### E-CLK-WRITER
- C13.1 :1465-1466. A rule; no instruction. `next` start command. OK. (When the token has no user id: E-CLK-READ `bad_response`, :1463-1464.)

### E-CLK-STATE-INVALID (told: cannot be trusted at the path shown)
Printed: `iteration=<key>` when the error names an iteration (:790-791), `detail=<file: what>` for an InputError (a hand-made receipt, inputs.py:573). For every other cause nothing is printed: NO PATH is ever shown (verified by reading `_as_stop` and `_conclude`; record.md gets only `code=...`, result.md only the block). `next` is the start command (not resumable) or None (facts.json unreadable).
- C14.1 state root: relative, missing, not a folder, not writable, or inside a git checkout (state.py:184-204; called :1426, :1203, :1644, :2191, :2515, :2807, :3142, :3606). Instruction n/a. The path is not shown. D-5.
- C14.2 `iterations.jsonl` unreadable (state.py:505, :517), a mapping.json that is not this skill's (state.py:668, journal.py:537), a journal.jsonl that cannot be read or disagrees (journal.py:321-339, :360-377, :791), `mapping.json` cannot be rebuilt (:553-558). Matches the sentence ("one iteration's records"); `iteration=` is printed, the path is not. D-5.
- C14.3 a lock file cannot be made (state.py:249-250) or the run folder cannot be made (:344-346). D-5.
- C14.4 a hand-made receipt cannot be read or has an unknown shape, names an id twice, or lists no item (inputs.py:573-661, iterclick.py:1101-1103). Not "state": the cause is a file named in `receipt_imports`; `detail=` shows file name and reason. The sentence's "state folder or iteration's records ... path shown" is wrong for it. D-5.
- C14.5 the previous iteration's mapping.json is unreadable (:1399-1403); an import that left items without an `imported` event (:1121-1124); the index gives another key (:1170-1173). `iteration=` shown. D-5.
- C14.6 run files unreadable or unknown shape: `_run_file` (:1079: facts.json, inputs/*.json, desired.json, rollover.json, handmade.json, live/*.json), `facts.json` without iteration (:1202, :2186), a live generation of unknown shape (:1730), `texts.md` / `texts-stub.md` / `config.lock.json` unreadable (:2641, :2648, :2788), resume with no plan hash (:3010-3012). The run's own files, not the state folder. Path not shown. D-5.
- C14.7 SEQUENCE faults, nothing is corrupt: `derive` with no complete live generation (:1711-1714, "run read first"); `texts --check` before `--prepare` (:2418-2420); `--retry` with no first check to give back (:2454-2457); `desired.json` with no items (:2324). "Cannot be trusted" is wrong; the fix is to run the earlier verb, and `next` (start command) points to a new run instead. D-5.
- C14.8 preview: `check_machine` / `check_codes_only_in_block` refuse a machine file that holds a code field or an approval line outside its block (approvals.py:82, :88, :95, :104). A stop of S4 that "writes none of its files": it has already written preview.json etc? Order in `_preview` :2845-2852: the machine files and the three .md ARE written before the codes check at :2871, so SKILL.md:107 ("a preview that stops while it builds its parts writes none of its files") is true only for the failures inside `previews.build`, not for this. Noted under D-5 (not a told-sentence matter).

### E-CLK-ITERATION-KEY (a wait; told: give the answer shown and send the same command again)
Printed: `code=`; the block's `escalations` holds "said. To bind this iteration to that key, send the line: <ruling>"; `next` = `<start command> with the line "<ruling>"` (:915-927). Exit 5, outcome `stopped` with `waits ["iteration-key ruling"]`.
- C15.1 intake :1431, the key computed from the plan's iteration title belongs to another iteration id, or another id has the same dates (state.py:638-652). No run folder, no index line. The answer shown (a ruling for THIS iteration) given with the start (`--ruling`, `--source`, `--by`, `--channel`, `--at`) works (state.py:619-630). "Same command": the person must add the ruling flags; `next` says so. OK for this cause (wording gap only).
- C15.2 intake import step :1167 (and standalone import): the key computed for an iteration named in `receipt_imports` collides (same call, NO ruling passed, state.py:579). The escalation offers a ruling for the RECEIPT's iteration id, but `--ruling` is applied to the run's own iteration only (:1429-1431): the line fails `_parse_ruling` (state.py:553) with E-CLK-APPROVAL-REFUSED, or, if the own iteration is already in the index, is ignored (state.py:600-601) and the receipt collides again. The instruction cannot work; the run folder already exists at that point (take_lock :1439), unlike C15.1. D-8.

### E-CLK-PREVIOUS-MISSING
- C16.1 `previous_iteration` state.py:691-694: `--previous <folder>` names a handoff no index entry or receipt import has. Works. OK.
- C16.2 state.py:662-664: the found iteration has no mapping.json. Works (add its receipt). OK.
- C16.3 `_previous` :1389-1393: the index entry has no handoff on record. Works. OK.
- C16.4 inputs.py:740-742: the handoff folder named does not exist. Works. OK.
- C16.5 derive `_previous_items` :2036-2040: the previous iteration has no mapping.json at S2. Works (run is stale; start again). `next` start command. OK.
- `next` always the start command. The sentence's "pass previous none" means `--previous none` on that start. OK.

### E-CLK-IMPORT-UNMATCHED
- C17.1 journal.py:1246-1253 (intake step 10, import verb): a receipt item of the run's own iteration matches no wanted item. Works. Nothing in the journal is written for this receipt, but the index line for the receipt iteration (state.py:654) and every run file already exist. `next` start command. OK.

### E-CLK-PAGE-CAP (told: raise the page limit and run again)
- C18.1 `read` :1577: the listing reaches `max_pages`. No live file written. "Raise the page limit" = the team file; "run again": `read --run` loads the run's COPY (:1636), so it would stop again; only a new start picks the new value. `next` = start command (works). SKILL.md:111 says "starts a new --plan-run". D-18.
- C18.2 `status` :3144: same stop. After the team file is edited, `status`/`resume` refuse it (`_find_run` :2941-2946, E-CLK-CONFIG-INVALID key `config`), so "run again" (status) cannot work; `next` = start command (new run) works. D-18.
- Not raised at S2 (`derive` lists nothing) and not at S9 (`_duplicate_scan` :3337-3403 takes the incomplete scan as a note).

### E-CLK-RATE-LIMITED (told: run resume after the time shown) and E-CLK-READ (told: run resume when ClickUp answers again)
Printed: `step=<verb or call>`, `retry_after=<UTC time>` for a rate limit when the helper gave a retry time (always for verbs: clickup_api.py:219, :253; `_as_stop` :801-802); probe prints no time. `next` = `--resume <run id>` for both (RESUMABLE) when a run id is known.
RATE-LIMITED causes:
- C19.1 a GET answered 429 twice, or with a wait over 60 seconds (clickup_api.py:216-219). C19.2 the pause path: an earlier answer had `X-RateLimit-Remaining: 0` and the wait is over 60 seconds (:246-253); raised before the next request is sent.
  Verbs and what `resume` does for each:
  - read (S1), derive (S2, via `get_task` read-back :1941-1945), finish (S9, :3337): `resume` marks the stopped step unfinished (it is: state.record gave it `ended false`) and prints `next=<that verb>`. Works. Time shown. OK.
  - intake and import (S0), after the run folder exists (take_lock :1439): `resume` accepts the run (config.lock.json was written :1440) and prints `next=intake`; refs/intake.md:25 says that means "start again with --plan-run". So "run resume" does not continue anything; the person ends by starting again. `next` of the block says `--resume <id>`. D-2.
  - status: nothing is recorded (READ_ONLY :650, :974); the block's `next` is `--resume <id>` (RESUMABLE, `ctx.run_id` set :2956). `resume` retries nothing and sends no request; the person must run status again. D-2.
  - probe: no run, no block; "run resume" has no meaning. D-2.
READ causes (`reason=`): C20.1 `http_4xx` (400, 404, 422 ... on a GET; get_task maps 404 to `not_found` only inside get_task); C20.2 `http_5xx` (GET); C20.3 `network` (connection, timeout); C20.4 `bad_response` (body not JSON or not an object, clickup_api.py:109-111, :202; intake :1463-1464 for a /user answer with no id); C20.5 `not_found` or `inaccessible` for an uncaught get_task (probe :370 only); C20.6 probe `unsafe_output` (:593: the scrubbed output would hold `pk_` or the token) and `unexpected` (:619). Not raised: `unknown` (a GET never gives it), `page_cap` (only `get_comments`), `not_allowed` (becomes the no-code unexpected stop, :799).
  - C20.1 to C20.4 at read, derive, finish: `resume` works, `next` resume. "The run stopped there" true. OK. "When ClickUp answers again": for http_4xx and bad_response the cause may not clear by waiting (the answer is a refusal or a bad body); the stop is still resumable. Note only.
  - C20.1 to C20.4 at intake/import (S0): as C19 at S0: D-2. At status: D-2.
  - C20.5, C20.6 probe: no run, no resume; `unsafe_output` is not a ClickUp failure at all. D-2.

### E-CLK-AMBIGUOUS (a wait in a resumed run; told: settle them in ClickUp)
- C21.1 derive :2219-2221, the run's lock form is not `plan-run`. After a `resume` the lock is kept with form `resume` (:2973, `_prepare` :819-821), so every verb after a resume is a "resumed" run: two or more live tasks carry one item's recovery line -> wait, exit 5, `waits` empty, `stop` E-CLK-AMBIGUOUS, escalations hold "Tasks a, b all carry the recovery line of K. To keep one, say: adopt K <task id>." (:2165-2169; this version cannot record `adopt`, SKILL.md:89). `next` = `--resume <id>` (RESUMABLE). The person settles the tasks in ClickUp, then runs `next`: `resume` without `--refresh` makes no request and marks no S1 stale (:3016-3017 only with `--refresh`); `derive` then reads the SAME highest live generation (:1715) and finds the same two tasks: the same wait again, forever. `resume --refresh` is what works, and `next` does not carry it. D-3.
- C21.2 plan-run start: not a stop. A finding in desired.json and preview part 4 ("rulings are not built in this version", preview.py:792); finish's escalation (:3566-3568) and `outcome` `awaiting-approval`/`partial`. The sentence is not shown at a stop here (SKILL.md:91).

### E-CLK-WORKER-STALLED (told: the text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume)
Printed: `cause=<word>` (and `files=<n>` for foreign-change). Always S3.
- C22.1 prompt-marker (:2479-2482, texts --prepare, before any worker): an `@@` in the prompt text: from an item name, issue title, input path, or the run folder path. Nothing is written but the usual stop files. `next` = `--resume`. "Fix the cause and run resume": the sources are the plan (a story title or feature name; plan hash changes -> resume stops E-CLK-PLAN-NOT-READY :3013), the team file (`item_prefix`; resume stops E-CLK-CONFIG-INVALID key `config` :2945), or a path (start flags and the run folder cannot change). Resume can never succeed after a real fix. D-1.
- C22.2 driver-missing (texts.py:681-682): the planning driver is gone since S0. Fix = install it; `resume` works. `next` resume. OK.
- C22.3 driver-failed / driver-timeout (texts.py:645, :696-699): `uv` or the driver cannot run, or ran over 120 seconds. Works. OK.
- C22.4 bad-answer (texts.py:647, :651, :654): the verb printed anything but `ok` or one cause word. RAN IT against the planning driver in this tree: `iterplan.py worker --cleanup --caller-run <path>` exits 2 and prints `ITERPLAN worker error code=E-ITER-USAGE message="unrecognized arguments: --cleanup --caller-run ..."` (the planning `worker` verb has `--wave`/`--stub`, not `--step`/`--caller-run`/`--end-check`/`--cleanup` for a caller; iterplan.py:787-896). So against the real planning skill every `texts --prepare` stops with cause `bad-answer`, and `finish`'s cleanup ends with note `cause bad-answer`. The person cannot fix it (the planning skill must gain the verb; design section 15 "What the planning design must expose", C-1 starts only after that merge). "Fix the cause and run resume" repeats the same stop. D-1.
- C22.5 words the planning verb answers (`[a-z][a-z0-9-]{0,63}`, texts.py:652-653): its preflight causes at `--prepare` (:2514), `no-output`/`guard-not-run` at an end check (see C22.7, C22.8), `install-changed`. Per cause below.
- C22.6 install-changed (end mode, :2628-2629 `_block_run`): `state.json.blocked = {code, cause}` (:2578-2584); `next` = START command (override :2583); every later verb of the run (`resume` :3006, `status` :3138, `finish` :3582, every `--run` verb via `_prepare` :823) refuses with the same stop and the start command. "Run resume" is refused: `resume` stops with the same code. "Fix the cause" = reinstall (SKILL.md:112), then start a NEW run. The sentence tells the wrong command and `next` says the opposite. D-1 (known).
- C22.7 foreign-change (:2630-2639): a file of the run folder (not texts.md, guard/) or the iteration's journal/mapping/rulings or `iterations.jsonl` changed since `--prepare`; the names go to record.md only (`files=<n>` shown), files "left as found". `next` = resume; `resume` -> S3 -> `texts --prepare`, which takes a NEW snapshot (:2531): the foreign change becomes the baseline. Works (but "fix the cause" is not required). The person is not told which files from the line; they are in record.md. OK / Note.
- C22.8 no-output and guard-not-run on the SECOND job (:2548-2552 `_give_back` with job 2): on the first job they are given back once (a `result=retry` ok line, not a stop). `resume` restarts at `--prepare` (a fresh first job): works. "Twice" holds. OK.
- C22.9 any other cause the verb's end mode answers (:2642-2643). Works as C22.5. OK.
Claims: "no other writer is used": true (no fallback in the code). "could not finish its job" is false for C22.1 (no job started) and C22.4 (no job started); D-1.

### E-CLK-TEXT-CHECK (told: run resume)
- C23.1 `_give_back` job 2, cause `check` (:2553-2559): `item=<key joined by />`, `rule=<word>`, `failures=<n>`. `next` = resume; `resume` -> `texts --prepare` (fresh job 1; the two-tries budget starts again). Works. The rule shown is the first failure of the SECOND job and may differ from the first job's; "twice" is loose. OK / Note.
- C23.2 same, but the first failure has key None (`stub-changed`, or the stub-versus-desired `counts` fault, texts.py:446, :450): `item=none`, so "the item shown" shows nothing. D-21.

### E-CLK-APPROVAL-REFUSED (told: that line was not accepted: exact, for this run, from the approver, by chat or a coordinator's relay)
- C24.1 intake `_ruling` :1283-1284: `--by` is not the team file's `approver` person id. Nothing written but the contract (no run folder). `next` start command. The instruction implied (send a corrected line) works. "for this run": the ruling is for an iteration. D-9.
- C24.2 state.py:551-575 (inside intake's writer lock, before any index line): the line is not `iteration-key <iteration id> <key>` for this iteration, the key is not a key any iteration has, the channel is not `chat`/`relay`, no quoted words or no person, a relay with no coordinator's name. Works. D-9 (wording "for this run"; `steps`).
- S5 and the probe write half: not built.

### E-CLK-APPROVAL-STALE
- C25.1 preview: `approvals.digest` (called :2856-2862) raises it when an owner file cannot be read or does not hold exactly one approval-lines block (approvals.py:59, :125). By then preview.json, changes.json, handmade.json, preview.md, rollover.md, handmade.md exist (:2845-2852). Nothing was approved (approvals are not built). "The files you approved have changed" and "this step wrote nothing" are false; "approve again" cannot be done. `next` start command. D-10.
- S6 to S8, probe cleanup: not built.

### E-CLK-NOT-APPROVED, E-CLK-DELETE-REFUSED, E-CLK-WRITE-UNKNOWN, E-CLK-WRITE-FAILED, E-CLK-DRIFT
- Not raised in this version; judged against design 11.2 (see Part 1 rows 26, 27, 29, 30, 31 and D-11 to D-14). `next` can never be a resume for NOT-APPROVED or WRITE-UNKNOWN as RESUMABLE stands; for the probe causes there is no block and no `next`.

### E-CLK-UNMAPPED-MATCH (a finding at S2)
- C28.1 derive (journal.unmapped_matches, :2209-2215): a listed task carries this team's recovery line, or the exact planned name under the planned parent, and is in no mapping and no receipt import. Not a stop. Told "import its receipt": adding it to `receipt_imports` is a team-file edit, which `resume` refuses (:2945), so it takes a new run. finish prints "needs a ruling before anything can be pushed" (:3566-3568), and `next` (finish, :3672) is `--resume <id> (read <preview> first)`. D-19.

### E-CLK-DUPLICATE-FOUND (a finding at S9)
- C32.1 finish `_duplicate_scan`: an item of this iteration exists twice. Not a stop; outcome `partial`, exit 1. Told "close the extra task by hand with a comment. Nothing is deleted": true (finish sends no write). `next` = `--resume <id> (read <preview> first)` (:3672): `resume` finds S9 ended (state.record ok, :997-998) and nothing stale, prints `next=None`: it does not scan again; the person needs `resume --refresh` or a new run to see the duplicate gone. D-20 (about `next`).

## Part 3 disagreements

Grade used: B = Blocking by the owner's bar (the sentence tells the person to do something that does not work for a cause the code can give, misstates what was written or shown, or disagrees with `next`; a `meaning` or `steps` that omits a cause counts with it). N = note (wording or a `next` defect, no sentence is false). "latent" = the code is not raised in this version; judged against the design page.
Files that change together for every D: data/error-codes.json (`told`, and `meaning`/`steps` where named) and refs/errors.md (the same cells; a test compares them), plus the places named. Line numbers: data/error-codes.json (JSON), refs/errors.md (ERR), both in SKILL.

### D-1 E-CLK-WORKER-STALLED (B; includes the known one)
- Sentence: JSON line 183, ERR line 28: "Fix the cause and run resume."
- What the code does: (a) cause `install-changed`: `_block_run` (iterclick.py:2578-2584) writes `blocked` to state.json and sets `next` to the START command; `resume` (:3006), `status` (:3138), `finish` (:3582) and every `--run` verb (`_prepare` :823) refuse with the same code (`refuse_if_blocked` :826-834). "Run resume" is refused; SKILL.md:112 itself says start a new run. (b) cause `prompt-marker` (:2479-2482): the `@@` comes from the plan (a story title or name: plan hash changes, resume stops E-CLK-PLAN-NOT-READY :3013-3014), the team file (`item_prefix`: resume stops E-CLK-CONFIG-INVALID key `config` :2945-2946) or a path (cannot change); resume can never pass after the fix, yet `next` is `--resume` (RESUMABLE :652-660). (c) `meaning` omits the causes prompt-marker, foreign-change, no-output (this skill's own) and driver-missing/driver-failed/driver-timeout/bad-answer (`texts.py` :565-568). (d) Observed: against the planning driver in this tree the call returns `ITERPLAN worker error code=E-ITER-USAGE ...` (iterplan.py:787-896 has no `--step`, `--caller-run`, `--end-check` for a caller), so every `texts --prepare` gives `cause=bad-answer` today; the fix is a planning-skill change, not something the person fixes (design section 15, "C-1 starts only after the planning increment ... is merged"). Not a wording defect, but the person is told to "fix the cause".
- Smallest true wording: "The text writer could not finish its job, for the cause shown; no other writer is used. For the causes install-changed and prompt-marker, fix the cause and start a new run; for any other cause, fix it and run resume."
- Also change: `meaning` (name the causes above); iterclick.py:2482 (give prompt-marker the start command as `next`: `ctx.values["next"] = _command(ctx)` before the raise); SKILL.md:112 (already says install-changed only; add prompt-marker); refs/texts.md.

### D-2 E-CLK-RATE-LIMITED and E-CLK-READ (B)
- Sentences: RATE-LIMITED JSON 158 / ERR 25 "run resume after the time shown"; READ JSON 166 / ERR 26 "run resume when ClickUp answers again".
- What the code does: `_next` (iterclick.py:885-886) gives `--resume <run id>` for both, whatever the verb. (a) At S0 (intake or import, after `take_lock` :1439, so a run id exists): `resume` accepts the run, marks S0 unfinished and prints `next=intake` (:2919, :3029); refs/intake.md:25: "When resume prints next=intake, S0 did not finish in that run: start again with --plan-run". So resume continues nothing; the person starts again; the block's `next` is the wrong command. (b) At `status`: nothing is recorded (READ_ONLY :650, :974), the block's `next` is still `--resume`, and `resume` neither retries the read nor changes anything; the person must run status again. (c) At probe: no run, no block, no `next`; READ reasons `unsafe_output` (:593) and `unexpected` (:619) are not a ClickUp failure; "run resume" has no meaning. At read, derive and finish the sentences are right.
- Smallest true wording: RATE-LIMITED: "ClickUp asked us to slow down; after the time shown run resume (at the first step, start again; in status, run status again)." READ: "A ClickUp read failed, so the run stopped there; when ClickUp answers again run resume (at the first step, start again; in status, run status again)."
- Also change: iterclick.py:884-887 (`_next`: return the start command for a stop at intake/import, the status command for a stop at status); `meaning` of both (say probe prints only its line and no `next`); SKILL.md:111 row if it lists `next`.

### D-3 E-CLK-AMBIGUOUS (B)
- Sentence: JSON 175, ERR 27: "settle them in ClickUp."
- What the code does: the wait is raised only by `derive` in a resumed run (iterclick.py:2220-2221; after a resume the held lock has form `resume`, :2973, :819-821). `next` is `--resume <id>` (RESUMABLE :658). `resume` without `--refresh` sends no request and marks no S1 unfinished (:3016-3017); `derive` then reads the same highest live generation (:1701-1734) and finds the same tasks: the same wait, however the tasks were settled. Only `--resume <id> --refresh` re-reads ClickUp. `_resume_command` (:877-881) never adds `--refresh`. Also the escalation (:2165-2169) says "To keep one, say: adopt ..." which this version cannot record (SKILL.md:89, preview.py:792).
- Smallest true wording: "Two or more ClickUp tasks look like the same item; settle them in ClickUp, then run resume with the refresh flag."
- Also change: `next` for this code must be `--resume <id> --refresh` (iterclick.py:877-887); SKILL.md:89 and refs/derive.md:29 (they relay `next`; add that the person settles first, then the refresh form); the escalation text :2165-2169 (drop the adopt sentence).

### D-4 E-CLK-PLAN-NOT-READY (B)
- Sentence: JSON 61, ERR 13: "finish the plan and get it approved, then start a new ClickUp run."
- What the code does: four intake conditions (lib/inputs.py:180, :443-448): `planning run folder` (the `--plan-run` path is not a folder), `waves 0 to 12 ended`, `plan approved`, `iteration agrees` (facts.json missing, no title or start, or its iteration id is not `--iteration`); at resume `plan_hash_changed` and, through `inputs.plan_hash` :336, `planning run folder`. For `planning run folder` and `iteration agrees` the plan may be finished and approved; the fix is the path or the id. The condition is printed (`detail=`, :797-798; `condition=` at resume).
- Smallest true wording: "The planning run is not ready, is not the iteration named, or has changed since this run began; fix what the condition shown says (finish and approve the plan, or correct the path or the iteration id), then start a new ClickUp run."
- Also change: `meaning` (names the conditions already; add the iteration id and path).

### D-5 E-CLK-STATE-INVALID (B)
- Sentence: JSON 117, ERR 20: "cannot be trusted at the path shown."
- What the code does: no path is shown for any cause. `_as_stop` (:790-794) keeps only `iteration`; `message` and `detail` are held and "never printed" (:230-231); `_conclude` prints `code` plus `stop.fields` (:972); record.md gets `code=...`; result.md only the block. Only an InputError cause (a hand-made receipt) prints `detail=<file name: reason>` (:797-798). Causes that are not "records cannot be trusted": sequence faults, nothing corrupt: derive before read (:1711-1714), `texts --check` before `--prepare` (:2418-2420), `--retry` without a first check (:2454-2457); `next` is the start command (not RESUMABLE) where the right step is the earlier verb. Design 11.2 says "with the path"; the code does not do it.
- Smallest true wording (code as it is): "The state folder, a record of the run or of one iteration, or a receipt cannot be read or does not agree; the iteration or detail shown, when there is one, says which."
- Alternative: print the message as `path=`/`detail=` for a StateError (then the old sentence is true except for the sequence faults).
- Also change: `meaning`; for the sequence faults `next` should name the missing verb. Side note: SKILL.md:107 says "a `preview` that stops while it builds its parts writes none of its files"; the machine files and the three .md are written (:2845-2852) before `check_codes_only_in_block` (:2871) can stop it.

### D-6 E-CLK-CONFIG-MISSING (B)
- Sentence: JSON 36, ERR 10: "create it or pass the path with the config flag."
- What the code does: every `--run` verb loads `<run>/config.lock.json` (iterclick.py:1197, :1636, :2180, :2436, :2778, :3139, :3583); when it is missing, lib/config.py:123 raises this code. Run here: `derive --run <folder with state.json only>` printed `ITERCLICK derive stop code=E-CLK-CONFIG-MISSING key=config`, outcome `skipped`, `next: null`. These verbs have no `--config` flag; the missing file is the run's own copy. `meaning` ("No team file at the default path or the config path, or the target of a pointer is missing") omits it.
- Smallest true wording: "The team file was not found; create it or pass the path with the config flag. When a run's own copy of it is missing, start a new run."
- Also change: `meaning`.

### D-7 E-CLK-CONFIG-INVALID, key `config` (B)
- Sentence: JSON 44, ERR 11: "fix that key and start again."
- What the code does: key `config` is raised by `_find_run` (iterclick.py:2945-2946: at resume or status the team file given differs from the run's `config.lock.json`) and by `_team_copy` (:1263: the file changed during the start). `config` is not a key of the file; there is nothing to fix. After resume/status the working steps are: put the run's own team file back and run resume or status again, or start a new run. `next` is None there (flags unknown, `_command` :858-861).
- Smallest true wording: "The team file breaks a rule at the key path shown; fix that key and start again. For the key config, the file is not the one the run started with: put that file back, or start a new run."
- Also change: refs/return-contract.md:20 already states the rule; `meaning`.

### D-8 E-CLK-ITERATION-KEY (B)
- Sentence: JSON 125, ERR 21: "give the iteration-key answer shown and send the same command again."
- What the code does: for a collision found while importing an iteration named in `receipt_imports` (iterclick.py:1167, called with no ruling; also the `import` verb), `_values` (:915-927) still shows a ruling for the receipt's iteration id and `next` = `<start command> with the line "<ruling>"`. The ruling flag is applied only to the run's own iteration (:1429-1431; state.py:553 `match.group(1) != iteration_id` -> E-CLK-APPROVAL-REFUSED, or ignored when the own iteration is already indexed, state.py:600-601), so the answer can never settle it. For the run's own iteration the answer works, but the "same command" must carry `--ruling --source --by --channel --at`; `next` says "with the line".
- Smallest true wording: "This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the start command again with that answer. For an iteration named in the receipt imports no answer is taken: correct that entry."
- Also change: `meaning`; iterclick.py:915-927 (no ruling/`next` offer for the receipt cause); SKILL.md:88; refs/intake.md.

### D-9 E-CLK-APPROVAL-REFUSED (B)
- Sentence: JSON 199, ERR 30: "it must be exact, for this run, from the approver ..."; `steps` JSON 197, ERR 30 "S5, C-0 probe write half, C-0 probe-delete line".
- What the code does: it is raised in this version at S0, by `intake` (iterclick.py:1283-1284: `--by` is not the team file's `approver`) and by state.py:551-575 (the ruling is not `iteration-key <iteration id> <key>` for this iteration, names a key no iteration has, wrong channel, no quoted words or person, a relay with no coordinator's name). `steps` has no S0. The ruling is for an iteration, not a run (state.py:553-557). `meaning` ("A line or a yes ...") omits the iteration-key ruling.
- Smallest true wording: "That line was not accepted: it must be exact, for this run (for an iteration-key answer, this iteration), from the approver, and sent by chat or a coordinator's relay." `steps`: add "S0".
- Also change: `meaning`; SKILL.md:108 (already says intake raises it).

### D-10 E-CLK-APPROVAL-STALE (B; includes the known `steps` fault)
- Sentence: JSON 207, ERR 31: "The files you approved have changed since, so this step wrote nothing; read the new preview and approve again."; `steps` "S6 to S8, probe --cleanup".
- What the code does: `preview` calls `approvals.digest` (iterclick.py:2856-2862), which raises this code when an owner file cannot be read or does not hold exactly one approval-lines block (approvals.py:59, :125); `ApprovalError` is a StateError, so `_as_stop` turns it into the stop. Nothing was approved (approvals are not built), the step had already written preview.json, changes.json, handmade.json and the three .md (:2845-2852), and "approve again" cannot be done. `steps` lacks `preview`/S4. For `probe --cleanup` (design 755) there is no preview, the digest covers the probe journal and results.md. `next` = start command.
- Smallest true wording: "The files you approved have changed since (or cannot be read), so nothing was written to ClickUp; read the new preview, or the probe results, and approve again." `steps`: add "S4".
- Also change: `meaning`.

### D-11 E-CLK-NOT-APPROVED (B, latent)
- Sentence: JSON 215, ERR 32: "this step wrote nothing; send the approval line first."
- Design 497 and 800: approval lines arrive in a `--resume` message; RESUMABLE (iterclick.py:652-660) lacks this code, so `_next` would give the START command: told and `next` disagree when the step is built. A stop always writes record.md, state.json, result.md (`_conclude`), so "wrote nothing" is true of ClickUp only.
- Smallest true wording: "That part has no recorded approval, so nothing was written to ClickUp; send the approval line first." Add the code (and E-CLK-APPROVAL-STALE, E-CLK-APPROVAL-REFUSED for S5) to RESUMABLE when S5 is built.

### D-12 E-CLK-WRITE-UNKNOWN (B, latent)
- Sentence: JSON 240, ERR 35: "run resume, which checks first."
- RESUMABLE lacks the code, so `next` would be the start command while the sentence says resume (design 11.2 line 820: "run --resume"). For the probe cause there is no run to resume: design line 839 says look in the scratch list and remove any task of that name by hand.
- Smallest true wording: "ClickUp did not answer after a create was sent; run resume, which checks first (after a probe, look in the scratch list for the task and remove it by hand). Nothing is sent twice." Add the code to RESUMABLE.

### D-13 E-CLK-DELETE-REFUSED (B, latent)
- Sentence: JSON 223, ERR 33: "The scratch task was not deleted, for the condition shown; no delete was sent, so remove it by hand."
- Design line 838: two of the six conditions are checked before the probe creates anything (no POST sent); then no scratch task exists and "remove it by hand" has no object.
- Smallest true wording: "The scratch task was not deleted, for the condition shown; no delete was sent. If the probe made a scratch task, remove it by hand."

### D-14 E-CLK-WRITE-FAILED (B, latent)
- Sentence: JSON 248, ERR 36: "the other changes went on."
- Design line 816: a row that requires the failed one is not attempted and is journaled `failed`; "the other changes" did not all go on.
- Smallest true wording: "ClickUp refused one change, for the item and call shown; the changes that do not depend on it went on."

### D-15 E-CLK-AUTH (B)
- Sentence: JSON 85, ERR 16: "The token's account cannot read or write the list; check the token's user and its access to the workspace."; `meaning` "ClickUp answered with HTTP 401 or 403."
- What the code does: the helper raises `auth` before any request when the token variable is unset or empty (clickup_api.py:164-166); intake and probe check the token first (E-CLK-NO-TOKEN), every other verb (read, derive, status, finish, import) gets E-CLK-AUTH, e.g. a resumed run in a shell without the variable. Also a task 403 whose check call GET /user then fails for any reason is reported as auth (clickup_api.py:316-322). `next` = start command.
- Smallest true wording: "ClickUp refused the token, or no token is set in this shell; check that the token variable is set, the token's user, and its access to the workspace."
- Also change: `meaning` (add the unset-variable cause).

### D-16 E-CLK-PLAN-SHAPE (B)
- Sentence: JSON 69, ERR 14: "fix the plan and start again."
- What the code does: the same code is raised for the previous published handoff's `stories.json` (inputs.py:746-771; iterclick.py:1405, :1153-1157), where the fix is that folder or `--previous none`, and for an item name that holds a line break, `-->` or `{{` (iterclick.py:2441-2442), which can come from the team file's `item_prefix`. `detail=<file: what>` is printed for an InputError.
- Smallest true wording: "A planning file or the previous published handoff has a shape this skill does not know, or one story sits on two tasks; fix the file shown and start again."
- Also change: `meaning` ("A planning run file ...").

### D-17 E-CLK-RUN-LOCKED (B)
- Sentence: JSON 27, ERR 9: "or take it over by name if you are sure it is dead."
- What the code does: the only take-over is `resume --take-over` (iterclick.py:504, :2957-2978); `state.take_over` moves `run.lock` and a `writer.lock` only when its `run` equals the run being taken over (state.py:298-299). intake's first writer.lock hold has run null (iterclick.py:1430): left by a killed intake it is moved by no verb (every later start gets this code, `next` = the start command). `status` has no take-over flag (:507-508), though `resume --take-over` works for its run.lock.
- Smallest true wording: "Another run holds the lock; wait for it to end, or take it over with resume if you are sure it is dead (a lock with no run named cannot be taken over: ask the owner)." Alternative: let `take_over` move a writer.lock whose `run` is null.

### D-18 E-CLK-PAGE-CAP (B)
- Sentence: JSON 150, ERR 24: "raise the page limit and run again."
- What the code does: the verbs after `intake` read `max_pages` from the run's own copy (iterclick.py:1636, :1577), so running `read` again stops again; `status`/`resume` refuse a changed team file (:2945-2946). Only a new start works, which is what `next` (start command) and SKILL.md:111 say.
- Smallest true wording: "A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit in the team file and start a new run."

### D-19 E-CLK-UNMAPPED-MATCH (B)
- Sentence: JSON 232, ERR 34: "import its receipt."
- What the code does: a finding at S2; at S9 finish says "E-CLK-UNMAPPED-MATCH: ... needs a ruling before anything can be pushed" (iterclick.py:3566-3568) and sets `next` to `--resume <id> (read <preview> first)` (:3672); preview.py:798 offers "or give the ruling `adopt ...`", which this version cannot record. Importing a receipt means editing `receipt_imports` in the team file; `resume` refuses a changed file (:2945), so it needs a new run (SKILL.md:108).
- Smallest true wording: "A ClickUp task looks like one of our items but is in no record; add its receipt to the receipt imports and start a new run." Make finish's sentence and `next` say the same (iterclick.py:3566-3568, :3672) and drop the adopt offer (preview.py:798).

### D-20 E-CLK-DUPLICATE-FOUND, `next` (N)
- Sentence fine. `finish` gives `next` = `--resume <id> (read <preview> first)` (iterclick.py:3672); S9 ended ok (`_conclude` :997-998), so `resume` finds nothing stale and prints `next=None`; it does not scan again. A new scan needs `--resume --refresh` or a new run.

### D-21 E-CLK-TEXT-CHECK (N)
- Sentence: JSON 191, ERR 29: "for the item shown ... the rule shown twice".
- `item=none` is printed when the first failure has no item (stub-changed, counts: texts.py:446, :450; iterclick.py:2556); the rule shown is the first failure of the second job and may differ from the first job's.
- Smallest true wording: "The written text failed the rule shown twice (for the item shown, or the whole file when none is shown); run resume to try that step again."

### D-22 E-CLK-RUN-NOT-FOUND (N)
- Sentence: JSON 19, ERR 8: "No run with that id exists ...; check the run id".
- For the `--run <folder>` verbs the cause is a folder without state.json (iterclick.py:813-814); there is no id.
- Smallest true wording: "No run with that id or folder exists in the team state folder; check the run id or folder and the state folder."

### D-23 Texts the code prints that contradict the told sentences (N)
- iterclick.py:2165-2169 (AMBIGUOUS wait escalation: "To keep one, say: adopt ...") and preview.py:798 (UNMAPPED: "or give the ruling `adopt ...`") offer a ruling no verb of this version records (SKILL.md:62, :89).

### Codes with no disagreement found
E-CLK-NOT-A-PERSON-SESSION, E-CLK-NO-TOKEN (where raised), E-CLK-NEEDS-PLAN-SKILL, E-CLK-LIST, E-CLK-NO-DUE-DATE, E-CLK-WRITER, E-CLK-PREVIOUS-MISSING, E-CLK-IMPORT-UNMATCHED, E-CLK-DRIFT. refs/errors.md equals data/error-codes.json cell for cell.
`next` check, summarised: WORKER-STALLED/install-changed and prompt-marker, RATE-LIMITED/READ at S0 and status, AMBIGUOUS, ITERATION-KEY (receipt cause), UNMAPPED-MATCH at finish, and (latent) WRITE-UNKNOWN, NOT-APPROVED are the cases where the told sentence and `next` do not agree.
