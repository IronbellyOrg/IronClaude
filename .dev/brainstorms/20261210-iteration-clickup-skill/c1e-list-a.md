# c1e list A: exit codes and steps (independent reader)

Built from the code in src/superclaude/skills/sc-iteration-clickup-protocol/ (SKILL). Documents are judged against Part 1.

## Part 1 facts from the code

Paths: DRV = scripts/iterclick.py, CA = scripts/lib/clickup_api.py, ST = lib/state.py, IN = lib/inputs.py, JR = lib/journal.py, AP = lib/approvals.py, CF = lib/config.py, TX = lib/texts.py, PV = lib/preview.py.

### How the exit value is chosen (read first)

- `_execute` (DRV:837-855) runs `_prepare` and the handler. Any exception goes to `_as_stop` (DRV:785-804). `_as_stop` maps: `_Stop` as is; `state.StateError` (also `approvals.ApprovalError`, a subclass, AP:45); `config.ConfigError`; `inputs.InputError`; `clickup_api.ClickUpError` unless reason is `not_allowed` (via `_stop_for`, DRV:331-336: reason `auth` gives E-CLK-AUTH, `rate_limited` gives E-CLK-RATE-LIMITED, EVERY other reason gives E-CLK-READ with `reason=` the word). Anything else (ValueError, KeyError, OSError, `texts.TextError`, ClickUpError `not_allowed`, ...) is the unexpected stop: code None. A code not in `_CODES` is also unexpected.
- The status of the printed line is `wait` only when the code's `kind` in error-codes.json is `wait` (E-CLK-ITERATION-KEY, E-CLK-AMBIGUOUS), else `stop` (DRV:854-855). `kind` finding/stop-no-block play no part: a finding code is never raised as a stop in this version (see rows).
- `_conclude` (DRV:966-1013): for a stop, exit = `_CODES[code]["exit"] or 2` (DRV:973); unexpected stop (code None) = 1. For a handler that returned, exit = `ctx.exit_code` (default 0, DRV:715), line status = `ctx.line_status` (default `ok`). Only `finish` sets them (DRV:3659-3663).
- If `_conclude` itself raises (record write, result.md write, token found in output, bad result values), `run_verb` calls `_unexpected` (DRV:1061-1062, 1016-1047): prints `ITERCLICK <verb> stop reason=unexpected`, tries to print an unexpected block, exit 1. This replaces the exit the verb would have had (also a verb that had succeeded, and a stop that had exit 2/3/4/5).
- The probe has its own table `EXIT` (DRV:85-92: CONFIG-MISSING 2, CONFIG-INVALID 2, NO-TOKEN 2, AUTH 4, RATE-LIMITED 3, READ 3; any other code 2, DRV:615), unexpected exception prints E-CLK-READ reason=unexpected and returns 3 (DRV:616-620), success 0.
- main (DRV:3756-3789): argparse errors and `_check_usage` failures call `parser.error` = SystemExit(2); `main` returns `int(exit_.code or 0)` (DRV:3774-3775), so usage = 2 and `--help` = 0. No line, no block, nothing written.
- `run_verb` (DRV:1050-1055): a verb not in `VERBS` prints one `stop reason=unexpected` line and returns 1. All nine verbs (intake, import, read, derive, texts, preview, resume, status, finish) are registered in this build and the parser offers no other (plus probe, handled before `Context`), so this path cannot be reached from the command line.
- The status verb ends `ok` with exit 0 whatever outcome it computes (complete, partial, awaiting-approval; DRV:3184-3193, handler returns a dict, `ctx.exit_code` stays 0). `resume` also ends `ok`, exit 0.

### A1: one row per code

Columns: code | exit as `_conclude` returns it | driver treats as | every raise site (file:line), verb and step | causes (words the line prints).

| # | Code | Exit | Treated as | Raise sites, verb/step | Causes |
|---|---|---|---|---|---|
| 1 | E-CLK-NOT-A-PERSON-SESSION | JSON exit null; would be `null or 2` = 2 at DRV:973 but cannot be reached | not raised by any script (grep of scripts/ finds no raise) | NOT RAISED IN THIS VERSION by the driver. The session itself applies it (SKILL.md:48); the driver never runs | n/a |
| 2 | E-CLK-RUN-NOT-FOUND | 2 | stop | DRV:814 `_prepare` (verbs import, read, derive, texts, preview, finish: `<run>/state.json` is not a file); DRV:2931 `_find_run` (resume and status: run id does not match `RE_RUN_ID`); DRV:2939 `_find_run` (no `<state root>/*/runs/<id>/state.json`, folders starting `_` skipped). Never at intake. `_find_run` first loads the team file (config errors first) and checks the state root | no detail printed |
| 3 | E-CLK-RUN-LOCKED | 4 | stop | ST:243-248 `lock` (file exists, any age): `writer.lock` taken by `state.writer_lock` at intake DRV:1430 and :1492, import DRV:1210, derive DRV:2206; `run.lock` taken by `take_lock` in resume (DRV:2958, :2971) and status (via `_lock_run` DRV:3137), and by `_prepare` DRV:817 only if the lock is absent when looked at (race). ST:338-342 `new_run` (run folder exists). NOTE `_prepare` (DRV:815-821) ADOPTS an existing run.lock for a `--run` verb instead of raising. So read, texts, preview, finish never raise it in practice; intake, import, derive, resume, status do | `detail.held` is not printed; line has only `code=` |
| 4 | E-CLK-CONFIG-MISSING | 2 (outcome `skipped`, DRV:913, ST:829-832) | stop | CF:123 `_read` (no file at path, or pointer target missing) via `team_config.load`/`resolve`: intake DRV:1416, :1256 (via `_team_copy`); import DRV:1197; read DRV:1636; derive DRV:2180; texts DRV:2436 and later reads; preview DRV:2778; finish DRV:3583; resume and status DRV:2929 (`_find_run`, the `--config` or default team file) and status DRV:3139 (run's `config.lock.json`). Probe: DRV:261 (own reader) | `key=` of the label; every verb loads a team file, so any step S0 to S9 plus resume and status can raise it (after S0 only when a copy or the team file has vanished) |
| 5 | E-CLK-CONFIG-INVALID | 2 | stop | CF:92 `_bad` (rules of the team file; every verb that loads a team file as above); DRV:1263 (intake `_team_copy`: file changed between two reads, key=config); DRV:1239 (`due_ms`: due_local_time skipped or doubled by a clock change, key=due_local_time; intake); DRV:1330 (intake: status_open/status_closed not a status of the list); DRV:1345, 1349, 1351 (intake `_check_people`: approver, people.<id>, people.<id>.clickup_user_id); DRV:1470 (intake: roster empty, key=workspace_id); DRV:1797 (derive `_check_plan`: task person not in team file people, S2); DRV:2946 (resume and status: team file differs from the run's copy, key=config). Probe: DRV:262-297, 564-577 | key path |
| 6 | E-CLK-NO-TOKEN | 2 (outcome `skipped`) | stop | DRV:1419 (intake step 2: `token_present()` false). Probe DRV:607. NO OTHER VERB CHECKS: read, import, derive, status, finish with an unset token send no request and fail at CA:164-166 with reason `auth` = E-CLK-AUTH (exit 4) | none |
| 7 | E-CLK-PLAN-NOT-READY | 4 | stop | IN:180 (`_run`: planning run is not a folder, detail "planning run folder"); IN:490 (intake test, first failed of "waves 0 to 12 ended", "plan approved", "iteration agrees") via `plan_projection` at intake DRV:1421; DRV:3014 (resume: `inputs.plan_hash` differs from the hash S0 recorded, field `condition=plan_hash_changed`; and IN:180 again at resume if the planning folder is gone). ST:778, 788 (`write_contract`) are swallowed at DRV:950-951 | `detail=` (intake, resume folder) or `condition=` (resume hash). Only intake and resume. Not import, read, derive, texts, preview, finish, status |
| 8 | E-CLK-PLAN-SHAPE | 2 | stop | IN `_shape` (IN:192-250, 371, 406, 470-553, 746-771: any planning file or `stories.json` with a shape the read contract does not know, a story on two tasks, two keys for one issue): intake DRV:1421 (S0), intake step 11/`import` `previous_projection` (DRV:1154, :1405); DRV:1226-1233 `due_ms` (end date or time zone unreadable, S0); ST:594, 597, 633, 681 (iteration has no id/title/valid dates, title with no letters; S0, `state.iteration_key`, `previous_iteration`); DRV:1782-1806 `_check_plan` (derive, S2); DRV:2442 (texts --prepare: `texts.make_stub` TextError, S3); IN:192 via `plan_hash` at resume (DRV:3013) | `detail=` text |
| 9 | E-CLK-NEEDS-PLAN-SKILL | 2 | stop | DRV:1274 (agent file `<text_worker>.md` in neither `<project root>/.claude/agents` nor `<home>/.claude/agents`, `missing=worker-agent`); DRV:1276 (`texts.find_driver` None, `missing=planning-driver`). Intake only (S0, step 3). At S3 a missing driver is E-CLK-WORKER-STALLED cause driver-missing (TX:681) | `missing=` |
| 10 | E-CLK-AUTH | 4 | stop | any ClickUpError reason `auth` via `_stop_for` DRV:332 (probe: DRV:333 via `run_reads`, exit 4). CA reasons `auth`: HTTP 401 or 403 (CA:214-215); token variable unset or blank at request time (CA:164-166, before any transport call); `get_task` (CA:315-322): a 401/403 on a task read is re-checked with `GET /user`; if that call raises ANY ClickUpError (auth, rate_limited, network, bad_response, http_*) the result is `auth`; if it succeeds the result is `inaccessible` (not a stop where the caller catches it). Verbs that send requests: intake (DRV:1462, 1312, 1468, import step), import, read, derive (read-back), status, finish, probe | none |
| 11 | E-CLK-LIST | 2 | stop | DRV:1317 (intake `_check_list`: `GET /list/{id}` raised reason `not_found`, `bad_response` or `http_4xx`; `client.get_list` never maps 404 to not_found, so a 404 is `http_404`); DRV:1322 (list has no folder or folder id differs from team file). Intake S0 step 8 only. Other get_list failures: 401/403 gives AUTH, 429 gives RATE-LIMITED, 5xx/network/other gives E-CLK-READ (re-raised DRV:1318). Probe never raises LIST (its list read failures are READ) | none |
| 12 | E-CLK-NO-DUE-DATE | 2 | stop | DRV:1425 (intake: `plan["end"]` is None) | none |
| 13 | E-CLK-WRITER | 4 | stop | DRV:1466 (intake: `GET /user` id is not `people[writer].clickup_user_id`) | none |
| 14 | E-CLK-STATE-INVALID | 4 | stop | ST (`check_state_root` 191-203, `lock` OSError 250, `new_run` 333/344, `_read_state` 372, `_read_json` 174, `read_index` 505-527, `_check_mapping` 667, `read_rulings` 733-760); IN:573 `_bad_receipt` (a receipt file with a bad form; InputError with STATE_INVALID); JR `_invalid` (JR:80 and callers: journal/mapping unreadable or contradictory, JR:268, 321-377, 535-558, 595, 791); AP:82-104 (preview: machine file holds a code field or cannot be read; text holds an approval line outside the block); DRV:1079 `_run_file`, 1101, 1121, 1170, 1202, 1205, 1399, 1711, 1730, 2186, 2324, 2418, 2454, 2641, 2648, 2788, 3010. Verbs: intake, import, read, derive, texts, preview, finish, resume, status | `iteration=` when the error names one |
| 15 | E-CLK-ITERATION-KEY | 5 | WAIT (line status `wait`) | ST:642 `iteration_key` (key `<slug>-<title slug>` already belongs to another id, or another id has the same start and end dates): intake DRV:1431 (S0), AND for every receipt entry's iteration in `import_receipts` DRV:1167, i.e. intake step 10 and the `import` verb (DRV:1211). A `--ruling` (intake only) binds the key | `ruling` text in the block escalations |
| 16 | E-CLK-PREVIOUS-MISSING | 2 | stop | ST:662 (previous iteration has no mapping.json), ST:691 (`--previous` handoff folder is on no index line), IN:740 (handoff folder missing); DRV:1389 (index line has no handoff); DRV:2036 (derive `_previous_items`: the previous iteration's mapping.json is missing, S2). So S0 (intake step 11, `import`) AND S2 (derive) | `iteration=` |
| 17 | E-CLK-IMPORT-UNMATCHED | 4 | stop | JR:1248 in `import_receipt` when `plan` is given (receipt of this run's own iteration): called from intake DRV:1493 (S0 step 10) and the `import` verb DRV:1211 (S0). NOTHING AT S2 raises it (derive's reconcile and unmapped_matches never do) | `detail.problems` not printed |
| 18 | E-CLK-PAGE-CAP | 3 | stop | DRV:1577 `_read_listing` (list_tasks reached max_pages without `last_page: true` or an empty page). Called by `read` (DRV:1647, S1) and `status` (DRV:3144). NOT raised by derive (S2, no listing), NOT by finish: `_duplicate_scan` DRV:3337 calls `list_tasks` itself and only records `scan incomplete` as a note (DRV:3688), outcome unchanged. CA:355 `get_comments` page_cap is never called in this build (would map to E-CLK-READ) | `max_pages=` |
| 19 | E-CLK-RATE-LIMITED | 3 | stop | CA:219 (HTTP 429 on a GET whose wait (`X-RateLimit-Reset`+1-now, else `Retry-After`, else 1 s) exceeds MAX_WAIT_SECONDS 60, or a second 429 on the one retry; a write 429 is not applicable, no write is sent); CA:253 `_honor_pause` (a previous answer carried `X-RateLimit-Remaining: 0` and the pause until the reset time is above 60 s: raised BEFORE the next request is sent, for any GET). Both carry `retry_at`; `_as_stop` adds `retry_after=` only in the verb path (DRV:801-802), not in the probe. Verbs: every one that sends a request (intake, import, read, derive read-back, status, finish, probe) | `step=<verb>`, `retry_after=` |
| 20 | E-CLK-READ | 3 | stop | `_stop_for` DRV:336 for every ClickUpError reason except auth, rate_limited, not_allowed: `http_<code>` (4xx other than 401/403/429, and 5xx for a GET, CA:222-224), `network` (URLError, timeout, OSError, http.client error, header ValueError; CA:186-195), `bad_response` (invalid JSON, non-object body; CA:109-112, 199-202), plus `not_found`/`inaccessible`/`page_cap` where a caller does not catch them (none in this build). DRV:1464 (intake: `/user` answer holds no user id, reason=bad_response). Probe DRV:593 (`reason=unsafe_output`) and probe DRV:619 (`reason=unexpected`). `get_task` 404 becomes `not_found` and is an answer (not a stop) in import read_task DRV:1145, `_read_mapped` DRV:1592, derive read_back DRV:1943. Verbs: intake (S0), import (S0), read (S1), derive (S2, only for the read-back after an adoption), status, finish (S9), probe | `step=`, `reason=` |
| 21 | E-CLK-AMBIGUOUS | 5 | WAIT under resume; FINDING in a plan-run | DRV:2170 `_wait_for_ruling`, only when `ctx.form != "plan-run"` (DRV:2220), i.e. derive in a run started by `resume` (lock form `resume`). Under a `--plan-run` start (form `plan-run`) derive returns ok exit 0 and writes it as a finding in desired.json (DRV:2047-2056, 2250). Finish counts such findings in `waits` (DRV:3639-3657). Step S2 only (S6 not built) | `items=` |
| 22 | E-CLK-WORKER-STALLED | 4 | stop | DRV:2482 (texts --prepare: prompt holds `@@`, cause prompt-marker); DRV:2514 (--prepare: planning worker verb not ok; causes include driver-missing, driver-failed, driver-timeout, bad-answer, or the verb's own words, TX:565-654); DRV:2552 (--check after the replacement job, cause no-output or guard-not-run); DRV:2584 `_block_run` (cause install-changed: writes `blocked` in state.json); DRV:2639 (foreign-change); DRV:2643 (end check not ok, other cause); DRV:834 `refuse_if_blocked` (EVERY later verb of a blocked run: resume DRV:3006, status DRV:3138, and via `_prepare` DRV:823 for import/read/derive/texts/preview; finish DRV:3582). Stops on the FIRST failure of the worker verb; only no-output, guard-not-run and a failed check get one replacement job | `cause=`, `files=` |
| 23 | E-CLK-TEXT-CHECK | 4 | stop | DRV:2554 `_give_back`: second job (replacement) failed the texts check. `texts --check` after `texts --prepare --retry` only (S3) | `item=`, `rule=`, `failures=` |
| 24 | E-CLK-APPROVAL-REFUSED | 4 | stop | DRV:1284 (intake `_ruling`: `--ruling` given and `--by` is not the team file approver); ST:551-574 `_parse_ruling` via `state.iteration_key` DRV:1431 (ruling is not `iteration-key <this iteration id> <key>`, names a key no iteration has, channel not allowed, no quoted words or person, relay without relayed_by). Step S0 intake only. NOT raised at S5 (not built) | none |
| 25 | E-CLK-APPROVAL-STALE | 4 | stop | AP:59-62 (an owner file does not hold exactly one approval-lines block), AP:125 (an owner file cannot be read), raised as `ApprovalError` (a StateError, so `_as_stop` turns it into the stop) by `approvals.digest` DRV:2856 and `check_codes_only_in_block` DRV:2871 in the `preview` verb (S4). RAISED IN THIS VERSION, at S4, although the JSON says S6 to S8 | none |
| 26 | E-CLK-NOT-APPROVED | 4 | not raised | NOT RAISED IN THIS VERSION | n/a |
| 27 | E-CLK-DELETE-REFUSED | 4 | not raised | NOT RAISED IN THIS VERSION (probe in DRV has no delete half) | n/a |
| 28 | E-CLK-UNMAPPED-MATCH | 4 in JSON | FINDING only, never a stop | DRV:2071-2081 `_findings` in derive (S2) puts it in desired.json `findings` and sets `no_push`; derive ends ok exit 0 under both start forms. Finish (DRV:3639-3657) counts it as a ruling: `waits` non-empty, exit 5 awaiting-approval, sentence DRV:3567 names the code. Exit 4 is never produced for it | none |
| 29 | E-CLK-WRITE-UNKNOWN | 1 | not raised | NOT RAISED IN THIS VERSION. Finish reports an item whose mapping state is `unknown` as outcome partial, exit 1, sentence without the code (DRV:3650, 3559-3563, 3658) | n/a |
| 30 | E-CLK-WRITE-FAILED | 1 | not raised | NOT RAISED IN THIS VERSION | n/a |
| 31 | E-CLK-DRIFT | 1 | not raised | NOT RAISED IN THIS VERSION (`status` lists assignee drift in its file, DRV:3166-3172, with no code and exit 0) | n/a |
| 32 | E-CLK-DUPLICATE-FOUND | 1 | finding, not a stop | finish DRV:3611 `_duplicate_scan`, DRV:3658-3659: outcome `partial`, line status `ok`, exit 1; sentence DRV:3556 starts with the code; `stop` field of the block stays null | none |
| 33 | unexpected stop (code None) | 1 | stop with `reason=unexpected`, block `outcome: stopped`, `stop: null` | DRV:852-853 (any exception `_as_stop` does not map: ValueError, KeyError, TypeError, OSError, `texts.TextError`, ClickUpError `not_allowed`, ValueError from clickup_api for a bad method or a time-entry path CA:151-156, ...); DRV:1061-1062 `_unexpected` (anything raised inside `_conclude`); DRV:1052-1055 (verb not in VERBS, unreachable); probe DRV:616-620 (E-CLK-READ reason=unexpected, exit 3). Every verb | `reason=unexpected` |
| 34 | usage stop | 2 | argparse / `_check_usage` | DRV:3723-3753 `_check_usage` (`--plan-run`/`--previous` not absolute (`--previous none` ok); `--iteration`, `--run-id`, `--run`, `--ruling` empty; `--ruling`/`--take-over` without `--source --by --channel --at`; relay without `--relayed-by`; `--source/--by/--channel/--relayed-by/--at` without `--ruling` or `--take-over`; `--retry` without `--prepare`), argparse (missing required, unknown flag, unknown verb, no verb); `main` DRV:3774-3775. No line, no block, nothing written. `--help` returns 0 | usage text |

### A2: ways a process ends with each exit value (this version)

| Exit | Complete list |
|---|---|
| 0 | (a) any verb whose handler returns normally with the default `ctx.exit_code` 0: intake, import, read, derive (also with findings, also `no_push`), texts --prepare, texts --check (a pass, a first give-back `result=retry`, a repeated pass), preview, resume, status (whatever its computed outcome: complete, partial or awaiting-approval), finish with outcome `complete`; (b) probe done; (c) `--help`. A line with status `ok`. |
| 1 | (a) finish outcome `partial` (any of: a duplicate found, an item whose mapping state is `unknown`, a step other than S9 unfinished or stale per `state.stale(every=True)`), line status `ok` (DRV:3658-3659); partial wins over a wait; (b) the unexpected stop (row 33), including a failure inside `_conclude` that replaces any other exit; (c) a verb not in VERBS (unreachable). No code is raised for (a). |
| 2 | usage; E-CLK-RUN-NOT-FOUND; E-CLK-CONFIG-MISSING; E-CLK-CONFIG-INVALID; E-CLK-NO-TOKEN; E-CLK-PLAN-SHAPE; E-CLK-NEEDS-PLAN-SKILL; E-CLK-LIST; E-CLK-NO-DUE-DATE; E-CLK-PREVIOUS-MISSING; probe: CONFIG-MISSING, CONFIG-INVALID, NO-TOKEN (and any other code the probe raises that is not in `EXIT`, none exists). (NOT-A-PERSON-SESSION would be 2 by `or 2` but is never raised by the driver.) |
| 3 | E-CLK-PAGE-CAP (read, status); E-CLK-RATE-LIMITED; E-CLK-READ (every request-sending verb; probe incl. unsafe_output and unexpected) |
| 4 | E-CLK-RUN-LOCKED; E-CLK-PLAN-NOT-READY (intake, resume); E-CLK-AUTH (including a token that is unset at any verb but intake, and a failed `GET /user` re-check of a 401/403 task read); E-CLK-WRITER; E-CLK-STATE-INVALID; E-CLK-IMPORT-UNMATCHED; E-CLK-WORKER-STALLED; E-CLK-TEXT-CHECK; E-CLK-APPROVAL-REFUSED (intake ruling); E-CLK-APPROVAL-STALE (preview). Never produced: NOT-APPROVED, DELETE-REFUSED, UNMAPPED-MATCH (finding only). |
| 5 | (a) wait E-CLK-ITERATION-KEY (intake, and the import step and `import` verb for a receipt's iteration); (b) wait E-CLK-AMBIGUOUS (derive in a run that `resume` started); (c) finish outcome `awaiting-approval`, line status `wait`, no code (waits non-empty: any of the three preview codes recorded in state.json, or an AMBIGUOUS/UNMAPPED-MATCH finding in desired.json) and no duplicate, no unknown item, no unfinished step (DRV:3660-3661). A normal full plan-run with anything to create ends here, exit 5, not 0. |

### ClickUp requests per verb (this version)

- Every request is a GET. `Context.client()` (DRV:727-732) never calls `allow()`, so POST/PUT raise `not_allowed` before the transport (CA:161-163), which `_as_stop` leaves as the unexpected stop (DRV:799).
- intake: `GET /user` (DRV:1462), `GET /list/{id}` (DRV:1312), `GET /team` (get_members, DRV:1468), `GET /task/{id}` (receipt import `read_task`, DRV:1141-1147) and, on a 401/403 task read, `GET /user` (CA:319). import: `GET /task/{id}` only. read: `GET /team/{ws}/task?page=..` (`list_tasks`, up to max_pages pages) and `GET /task/{id}` for mapped tasks the listing lacks (DRV:1585-1599). derive: `GET /task/{id}` only (read-back inside the reconcile, JR:762-764, only when an open create is adopted). status: list_tasks and `GET /task/{id}`. finish: list_tasks only (`_duplicate_scan`). texts, preview, resume: no request. probe: `GET /user`, `GET /list/{id}`, `GET /task/{id}` (and a `gh api` read for each `--gh-issue`).
- Reasons a request can raise (CA): `auth` (401/403; unset token), `rate_limited` (429 on a GET: wait once then retry once if the wait is at most 60 s and this is the first attempt, else raise; `_honor_pause` raises when a pause set by `X-RateLimit-Remaining: 0` is above 60 s, else sleeps), `http_<code>` (any other 4xx; 5xx for a GET), `network`, `bad_response`, plus (from `get_task` only) `not_found` (404) and `inaccessible` (401/403 with `/user` still working). `unknown`/`not_allowed`/`page_cap`/ValueError do not occur on a GET in this build except `not_allowed`/ValueError by programming error.
- So which stop can end which step: E-CLK-AUTH: S0 intake/import, S1, S2 (read-back), S9, status. E-CLK-RATE-LIMITED: same set. E-CLK-READ: same set. E-CLK-PAGE-CAP: S1 and status only (S9: a note). S3, S4 and resume send no request, so none of the four can stop them.

## Part 2 sentence inventory

Verdict key: TRUE = agrees with Part 1; FALSE = misstates what the code does; OMITS = true as far as it goes but leaves out a case the code does. D-n points to Part 3. Line numbers of the design page are those of `docs/designs/sc-iteration-clickup.md`; the tracked copy `design-spec.md` has the same text with a shift of +2 lines after line 17 (checked with a diff: the copy differs only in names and ids, never on an exit or step sentence). errors.md rows and JSON objects hold the same exit, kind and steps (checked cell by cell), so one verdict covers both; the design code table (lines 847-878) repeats them with the same cells except the Kind and Meaning columns.

### 2.1 refs/errors.md (rows 7-38), data/error-codes.json (objects at the lines given), design code table (847-878)

Columns: Exit / Steps / Meaning verdicts. errors.md:3 'Exit "none" means no block is printed' TRUE (NOT-A-PERSON never reaches the driver). JSON `about` (:3) 'exit is null only for the code that prints no block' TRUE; 'kind is stop, wait, finding or stop-no-block' TRUE; 'note_in_s9 (a note only in S9)' TRUE (DRV:3688); 'contract_status (skipped in a plan-run contract)' TRUE (ST:829-832).

| # | Code | errors.md | JSON | design | Exit | Steps | Meaning |
|---|---|---|---|---|---|---|---|
| 1 | NOT-A-PERSON-SESSION | 7 | 6 | 847 | TRUE (none/null; never reaches `_conclude`) | TRUE "before S0" | TRUE |
| 2 | RUN-NOT-FOUND | 8 | 14 | 848 | TRUE 2 | OMITS "before S0": also the `--run` verbs of S0 (import) to S4 and S9 (DRV:814) D-26 | OMITS only "resume or status" D-26 |
| 3 | RUN-LOCKED | 9 | 22 | 849 | TRUE 4 | FALSE "any writing step": read, texts, preview, finish adopt a held run.lock and take no writer.lock (DRV:815-821) D-25 | TRUE |
| 4 | CONFIG-MISSING | 10 | 30 | 850 | TRUE 2 | OMITS "S0": every verb that loads a team file or `config.lock.json`, resume, status D-27 | OMITS (the run's own `config.lock.json` missing) D-27 |
| 5 | CONFIG-INVALID | 11 | 39 | 851 | TRUE 2 | OMITS "S0": derive S2 (DRV:1797), resume/status (DRV:2946), every `team_config.load` D-27 | TRUE |
| 6 | NO-TOKEN | 12 | 47 | 852 | TRUE 2 | TRUE "S0" (intake only) | TRUE |
| 7 | PLAN-NOT-READY | 13 | 55 | 853 | TRUE 4 | TRUE "S0, every resume" | TRUE |
| 8 | PLAN-SHAPE | 14 | 63 | 854 | TRUE 2 | OMITS "S0, S2": also S3 `texts --prepare` (DRV:2442) and resume (IN:192 via plan_hash) D-28 | TRUE |
| 9 | NEEDS-PLAN-SKILL | 15 | 71 | 855 | TRUE 2 | TRUE "S0" | TRUE |
| 10 | AUTH | 16 | 79 | 856 | TRUE 4 | TRUE "any step with a ClickUp call" | OMITS (JSON "answered with HTTP 401 or 403"; design "HTTP 401 or 403"): unset or blank token (CA:164-166) and a failed `GET /user` re-check of a 401/403 task read (CA:315-322) D-12 |
| 11 | LIST | 17 | 87 | 857 | TRUE 2 | TRUE "S0" | OMITS "cannot be read": only 404/other 4xx (not 401, 403, 429) or a body that is not a JSON object; 5xx and a lost connection are E-CLK-READ D-13 |
| 12 | NO-DUE-DATE | 18 | 95 | 858 | TRUE 2 | TRUE | TRUE |
| 13 | WRITER | 19 | 103 | 859 | TRUE 4 | TRUE | TRUE |
| 14 | STATE-INVALID | 20 | 111 | 860 | TRUE 4 | TRUE "S0 to S9" (also resume, status) | OMITS: also a receipt file that is unreadable or of unknown shape (IN:573), a run file (`facts.json`, `desired.json`, `texts.md`, `state.json`), `config.lock.json` unreadable (DRV:2641), `texts --retry` with no first check (DRV:2454), a machine file with a code (AP:82-104) D-23 |
| 15 | ITERATION-KEY | 21 | 119 | 861 | TRUE 5 wait | TRUE "S0 of a plan-run start" (intake step 5; also step 10 and the `import` verb) | TRUE |
| 16 | PREVIOUS-MISSING | 22 | 127 | 862 | TRUE 2 | OMITS "S0": also S2 derive (DRV:2036) D-16 | OMITS ("no mapping and no receipt import"): also `--previous` folder named by no index line (ST:691), handoff folder absent (IN:740), index line with no handoff (DRV:1389) D-16 |
| 17 | IMPORT-UNMATCHED | 23 | 135 | 863 | TRUE 4 | FALSE "S0, S2": S2 never raises it (only JR:1248 via intake/import) D-15 | TRUE |
| 18 | PAGE-CAP | 24 | 143 | 864 | TRUE 3 | FALSE "S1, S2, S6, S9": S2 has no listing; S9 is a note not a stop (errors.md has no S9 note; JSON has `note_in_s9`); status verb omitted D-14 | TRUE |
| 19 | RATE-LIMITED | 25 | 152 | 865 | TRUE 3 | OMITS "S0, S1, S6 to S9": also S2 (read-back) and status D-9 | FALSE/OMITS "HTTP 429 that the helper's rule does not absorb": the `X-RateLimit-Remaining: 0` pause above 60 s (CA:246-253) is no 429 D-8 |
| 20 | READ | 26 | 160 | 866 | TRUE 3 | OMITS "S0, S1, S6 to S9": also S2 and status D-9 | TRUE (design "a GET failed; only a 429 is retried" TRUE) |
| 21 | AMBIGUOUS | 27 | 168 | 867 | TRUE 5 (wait under resume); plan-run: finding, no exit | TRUE "S2, S6" | TRUE |
| 22 | WORKER-STALLED | 28 | 176 | 868 | TRUE 4 | OMITS "S3": every later verb of a blocked run (DRV:834, 823, 3006, 3138, 3582) D-21 | OMITS "failed twice, or the worker verb refused": also prompt-marker (DRV:2482), foreign-change (DRV:2639), driver-missing/failed/timeout/bad-answer, a refusal at the first check, an end-check refusal D-21 |
| 23 | TEXT-CHECK | 29 | 184 | 869 | TRUE 4 | TRUE "S3" | TRUE |
| 24 | APPROVAL-REFUSED | 30 | 192 | 870 | TRUE 4 | FALSE/OMITS "S5, probe": raised at S0 by `intake --ruling` (DRV:1284, ST:551-574) D-17 | TRUE |
| 25 | APPROVAL-STALE | 31 | 200 | 871 | TRUE 4 | FALSE/OMITS "S6 to S8, probe --cleanup": raised at S4 by `preview` (AP:59, 125; DRV:2856, 2871) D-18 | OMITS (a file that cannot be hashed counts; stated in AP docstring) |
| 26 | NOT-APPROVED | 32 | 208 | 872 | TRUE 4 | TRUE (not raised in this version) | TRUE |
| 27 | DELETE-REFUSED | 33 | 216 | 873 | TRUE 4 | TRUE (probe has no delete half here) | TRUE |
| 28 | UNMAPPED-MATCH | 34 | 224 | 874 | TRUE 4 (S6, unbuilt); the code never produces an exit in this build (finding; finish gives exit 5) | TRUE "S2, S6" (S2 as finding, JSON `kind_in_derive`) | TRUE |
| 29 | WRITE-UNKNOWN | 35 | 233 | 875 | TRUE 1 (not raised) | TRUE | TRUE |
| 30 | WRITE-FAILED | 36 | 241 | 876 | TRUE 1 finding (not raised) | TRUE | TRUE |
| 31 | DRIFT | 37 | 249 | 877 | TRUE 1 finding (not raised) | TRUE | TRUE |
| 32 | DUPLICATE-FOUND | 38 | 257 | 878 | TRUE 1 (partial) | TRUE "S9" | TRUE |

errors.md `Told` cells and JSON `told` fields (not exit/step statements, listed where they promise what a stop allows): WORKER-STALLED told "Fix the cause and run resume" (errors.md:28, JSON:183) FALSE for cause install-changed (a blocked run refuses `resume`, DRV:3006, 834; SKILL.md:112 says so) D-21; AUTH told "The token's account cannot read or write the list" (errors.md:16, JSON:85) FALSE for an unset token at S1 and later D-12; READ told "run resume when ClickUp answers again" (errors.md:26) at S0 the resume line says `next=intake`, start again (refs/intake.md:25) (adjacent, not graded).

### 2.2 SKILL.md

| # | Line | Quoted words | Verdict |
|---|---|---|---|
| S-1 | 3 | "read only in this version (steps S0 to S4 and S9, and --status)" | TRUE (VERBS DRV:1192-3576) |
| S-2 | 48 | "stop at once with E-CLK-NOT-A-PERSON-SESSION, run nothing and print no block" | TRUE (no script raises it) |
| S-3 | 49 | "A usage error prints usage and no block." | TRUE (DRV:3774-3775) |
| S-4 | 49 | "a stop carries code=, or reason=unexpected; a line with no stop holds only the verb's own fields" | TRUE (DRV:1001, 973) |
| S-5 | 62 | "builds S0 to S4, S9 and --status, and it sends no write to ClickUp. S5 to S8 are not built" | TRUE |
| S-6 | 64 | "Run the verbs in table order until one prints wait or stop or finish ends." | TRUE |
| S-7 | 72-81 | step table: S0 intake/import, S1 read, S2 derive, S3 texts, S4 preview, S9 finish, S5 to S8 none | TRUE |
| S-8 | 85 | "A wait is a printed block whose waits list is not empty or whose stop is a code of kind wait" | TRUE (DRV:3660-3661, 854-855) |
| S-9 | 87 | "stop empty and waits not empty: relay the preview path ..." | TRUE (finish awaiting-approval) |
| S-10 | 88 | "stop is E-CLK-ITERATION-KEY: relay the escalations ruling line" | TRUE (DRV:915-927) |
| S-11 | 89 | "stop is E-CLK-AMBIGUOUS: ... an adopt answer cannot be recorded" | TRUE (DRV:2163-2170) |
| S-12 | 91 | "A --plan-run start meets E-CLK-AMBIGUOUS as a finding in part 4 of the preview, not a wait." | TRUE as to the code (DRV:2220); the run still ends in the `preview approval` wait at finish (DRV:3639-3653), exit 5 |
| S-13 | 95 | "Every stop and wait, and finish and status, print one block last ... A usage stop and E-CLK-NOT-A-PERSON-SESSION print none." | TRUE |
| S-14 | 99 | "When a block's stop is a code of kind stop ... When stop is null (the line says reason=unexpected) ... a code of kind finding does not stop the run." | TRUE |
| S-15 | 101 | "refs/errors.md holds every code with its exit, kind, steps and the sentence" | TRUE |
| S-16 | 105 | worker run row | TRUE |
| S-17 | 106 | "A flag is wrong ... The command prints its usage and stops before any verb runs: nothing is written and no block is printed" | TRUE (exit 2) |
| S-18 | 107 | "The run id has no folder, or the run is locked | RUN-NOT-FOUND, RUN-LOCKED ... moved only by --take-over" | TRUE |
| S-19 | 108 | "Setup is refused at S0 | CONFIG-MISSING, CONFIG-INVALID, NO-TOKEN, NEEDS-PLAN-SKILL, WRITER, LIST, NO-DUE-DATE" | OMITS: CONFIG-MISSING/INVALID also stop S1 to S4, S9, resume, status D-27 |
| S-20 | 108 | "On a --plan-run start E-CLK-CONFIG-MISSING and E-CLK-NO-TOKEN mark the contract skipped" | TRUE (ST:829-832) |
| S-21 | 109 | "A plan that changed after S0 cannot be resumed" | TRUE (DRV:3014) |
| S-22 | 110 | "When read stops, it writes no live/ file, and a preview that stops while it builds its parts writes none of its files" | TRUE for a stop in `previews.build`; STATE-INVALID/APPROVAL-STALE from the digest step come after preview.json, changes.json, handmade.json are written (DRV:2845-2856) D-35 |
| S-23 | 111 | "A read of ClickUp fails or does not end ... At S9 only the page cap is a note ...; a rate limit or a failed read there is a stop" | TRUE |
| S-24 | 112 | "After the cause install-changed every later verb of that run refuses it ...; after any other cause resume starts S3 again at texts --prepare" | TRUE |
| S-25 | 113 | "A decision only a person can make | ITERATION-KEY, AMBIGUOUS ... On a --plan-run start AMBIGUOUS is a finding" | TRUE |
| S-26 | 114 | "Approvals and writes, which this version does not build | ... Two are raised here: intake raises APPROVAL-REFUSED ... For the others, a message that asks for an approval or a write is answered with the fixed sentence" | FALSE/OMITS: E-CLK-APPROVAL-STALE is raised here by `preview` at S4 D-18 |
| S-27 | 115 | "A finding that ends the run as partial | WRITE-FAILED, DRIFT, DUPLICATE-FOUND | Not a stop: the outcome is partial" | TRUE (exit 1, DRV:3658) |

### 2.3 refs/*.md (13 files)

| # | File:line | Quoted words | Verdict |
|---|---|---|---|
| R-1 | return-contract.md:12 | "a listing that stops at the page cap is a note in result.md, not a stop" | TRUE |
| R-2 | return-contract.md:14 | "A task made twice is E-CLK-DUPLICATE-FOUND, a finding: the outcome is partial." | TRUE |
| R-3 | return-contract.md:16 | "ITERCLICK finish <ok|wait> outcome=..." | TRUE (ok for complete and partial, wait for awaiting-approval) |
| R-4 | return-contract.md:20 | resume: "else E-CLK-CONFIG-INVALID; no run is E-CLK-RUN-NOT-FOUND ... held lock is E-CLK-RUN-LOCKED ... refuses a changed planning plan with E-CLK-PLAN-NOT-READY ... makes no request" | TRUE as far as it goes (omits blocked-run WORKER-STALLED and STATE-INVALID; covered by SKILL.md:112) |
| R-5 | return-contract.md:22 | "status ... reads live ClickUp again ... makes no GitHub call and records no step" | TRUE |
| R-6 | return-contract.md:26 | "A verb that stops or waits, and finish and status when they end well, print one block last (a usage error prints none)" | TRUE |
| R-7 | return-contract.md:30, 36-44 | outcome words and the outcome/stop/worker_status/reason table | TRUE (ST:929-944) |
| R-8 | return-contract.md:34 | "report_path (absolute preview.md, else result.md, else null; null for the iteration-key stop)" | TRUE (DRV:940-944) |
| R-9 | return-contract.md:50 | "A run that fails the intake test is E-CLK-PLAN-NOT-READY ...; a file whose shape ... is E-CLK-PLAN-SHAPE" | TRUE |
| R-10 | intake.md:3 | "A usage error prints usage and writes nothing." | TRUE |
| R-11 | intake.md:10 | "No file, or a pointer whose target is missing: E-CLK-CONFIG-MISSING. A rule broken: E-CLK-CONFIG-INVALID" | TRUE |
| R-12 | intake.md:14, 19-21 | ruling: "--by must be the team file's approver: else E-CLK-APPROVAL-REFUSED"; relay without --relayed-by or an unknown key is APPROVAL-REFUSED; "A wait with this code raised at step 10 is not settled by this ruling" | TRUE (DRV:1284, ST:551-574, 1167) |
| R-13 | intake.md:29 | "Before step 6 there is no run folder, so no run file is written there." | TRUE (an `iterations.jsonl` line may be, outside the run folder) |
| R-14 | intake.md:32-42 | order of S0 and each code at each step | TRUE except the step 8 sentence below |
| R-15 | intake.md:38 | "The target list reads, sits in folder_id and holds the status_open and status_closed words (E-CLK-LIST; ...) ... Another failed read is E-CLK-AUTH, E-CLK-RATE-LIMITED or E-CLK-READ." | OMITS: does not say which list-read failures are LIST (a 4xx other than 401/403/429, a non-JSON-object answer) and which are READ (5xx, lost connection); read as written, any failure to read the list is LIST D-13 |
| R-16 | intake.md:44 | `ITERCLICK intake ok ... unmatched=0 previous=...` | TRUE (DRV:1499) |
| R-17 | read.md:12 | "Reaching the team file's max_pages first is E-CLK-PAGE-CAP: no live/ file is written" | TRUE (DRV:1577) |
| R-18 | read.md:20 | "Not found is recorded as missing, refused as inaccessible. Neither stops the verb." | TRUE (DRV:1592-1597) |
| R-19 | read.md:26 | "A failed read is recorded as failed for that story and is not a stop" | TRUE (DRV:1613-1620) |
| R-20 | read.md:34 | "E-CLK-AUTH: ClickUp refused the token." | OMITS: also an unset or blank token (CA:164-166, no request sent) and a failed `GET /user` re-check of a 401/403 task read (CA:315-322) D-12 |
| R-21 | read.md:35 | "E-CLK-RATE-LIMITED: ClickUp answered 429 and the helper did not get past it: the wait ... was over the maximum wait, or the one retry ... was answered 429 too." | OMITS (known): the pause after an answer with `X-RateLimit-Remaining: 0` whose reset is over 60 s away, raised before a request is sent (CA:246-253) D-7 |
| R-22 | read.md:36 | "E-CLK-READ: another failed ClickUp read (a network failure, an HTTP error or an answer that is not JSON)." | TRUE |
| R-23 | read.md:37 | "E-CLK-STATE-INVALID: a run file or the state root that read needs is missing or unreadable." | TRUE; the Stops list as a whole OMITS generic stops D-33 |
| R-24 | read.md:39, 41 | "When a read stops the verb, no live/ file is written." / ok line | TRUE (DRV:1654-1670 after all reads) |
| R-25 | import.md:5 | "It prints ITERCLICK import ok imported=<n> skipped=<n> unmatched=0." | TRUE |
| R-26 | import.md:16 | "journaled missing or inaccessible ... The import goes on." | TRUE |
| R-27 | import.md:21 | "Otherwise no event is written and the stop is E-CLK-IMPORT-UNMATCHED." | TRUE (JR:1243-1253; earlier receipts of the same call may already be written) |
| R-28 | import.md:33-35 | Stops: STATE-INVALID, RUN-LOCKED, AUTH/RATE-LIMITED/READ ("stops the verb before any event of that receipt is written") | OMITS: E-CLK-ITERATION-KEY (a wait, exit 5, DRV:1167) and PREVIOUS-MISSING / PLAN-SHAPE for a bare-number receipt (DRV:1154) D-34 |
| R-29 | derive.md:3, 7, 14 | STATE-INVALID without a read generation; PLAN-SHAPE first; CONFIG-INVALID for a person with no people entry; "A held writer.lock is E-CLK-RUN-LOCKED" | TRUE |
| R-30 | derive.md:24 | "(E-CLK-UNMAPPED-MATCH, a finding here), never a stop of derive" | TRUE (DRV:2071-2081) |
| R-31 | derive.md:28-29 | AMBIGUOUS: finding in a plan-run start; "In a run that continues with --resume it is a wait: derive stops with ITERCLICK derive wait code=E-CLK-AMBIGUOUS items=<n>" | TRUE (DRV:2170, 2220) |
| R-32 | derive.md:33-35 | Other stops: STATE-INVALID; "E-CLK-PREVIOUS-MISSING: the previous iteration has no mapping.json"; AUTH/RATE-LIMITED/READ for a read-back | TRUE (and correct where errors.md/JSON/design are not) |
| R-33 | texts.md:3 | "Neither texts verb makes a ClickUp request" | TRUE |
| R-34 | texts.md:11 | "A filled prompt with an @@ left stops with cause prompt-marker and starts no worker." | TRUE (DRV:2479-2482) |
| R-35 | texts.md:14 | "A cause word, any other answer, a missing or failing driver or a timeout stops with E-CLK-WORKER-STALLED and a cause=." | TRUE (DRV:2513-2514) |
| R-36 | texts.md:24 | "A change is E-CLK-WORKER-STALLED with cause foreign-change ... Cause install-changed blocks the run" | TRUE |
| R-37 | texts.md:24-28 | the end check and first/second failure paragraph | OMITS: an end-check refusal with any cause other than guard-not-run (driver-missing, bad-answer, ...) stops at once at the first `--check` (DRV:2642-2643); only no-output, guard-not-run and a failed check give a retry D-36 |
| R-38 | texts.md:27-28 | "First failure: ITERCLICK texts ok result=retry ... Failure of the replacement job: E-CLK-TEXT-CHECK ... or E-CLK-WORKER-STALLED with the cause" | TRUE (DRV:2548-2575) |
| R-39 | preview.md:3, 5 | "makes no request to ClickUp or GitHub"; "A missing or unreadable input, or a texts.md that is not complete, is E-CLK-STATE-INVALID, and no file below is written." | TRUE for those inputs (DRV:2778-2788, PV:119-125); preview.md has no Stops section and omits APPROVAL-STALE and the digest-step STATE-INVALID D-18 |
| R-40 | preview.md:28 | "ITERCLICK preview ok ..." | TRUE |
| R-41 | rollover.md (all), handmade.md (all), files.md (all) | no statement of an exit, a code or a step on which a code stops; handmade.md:11 "an unmapped match (E-CLK-UNMAPPED-MATCH, refs/derive.md)" | TRUE |
| R-42 | approve.md:7-12 | "answered with this sentence ... the iteration-key ruling ... answered by running intake again ... In this version intake raises it [APPROVAL-REFUSED] for a refused iteration-key ruling" | TRUE (DRV:1284) |
| R-43 | apply.md:7, 10 | "After preview a run goes to finish"; "Codes of these steps, not built in this version: E-CLK-APPROVAL-STALE, E-CLK-NOT-APPROVED, E-CLK-WRITE-UNKNOWN, E-CLK-WRITE-FAILED and E-CLK-DRIFT." | first TRUE; second FALSE for E-CLK-APPROVAL-STALE (raised at S4) D-18 |

### 2.4 command file (src/superclaude/commands/iteration-clickup.md)

| # | Line | Quoted words | Verdict |
|---|---|---|---|
| C-1 | 17 | "builds steps S0 to S4, S9 and --status ... Steps S5 to S8 are not built." | TRUE |
| C-2 | 35 | "The one ruling it accepts is iteration-key <iteration id> <key>" | TRUE (intake only) |
| C-3 | 36 | "--resume ... Writes nothing to ClickUp in this version: an approval line, or any ruling but the iteration key, is answered with 'not built in this version'" | TRUE as to writes; adjacent: it reads as if `--resume` accepts the iteration-key ruling, but only `intake` has `--ruling` (DRV:491-499, 500-505) (not graded) |
| C-4 | 37 | "--status ... Read only toward ClickUp and GitHub: rereads live state, writes status/<stamp>.md, prints the result block" | TRUE (status makes no GitHub call) |
| C-5 | 54 | "One result block is printed last, also after a stop, except after a usage stop and E-CLK-NOT-A-PERSON-SESSION." | TRUE |
| C-6 | 89 | "Started as a worker: stop with E-CLK-NOT-A-PERSON-SESSION, print no block." | TRUE |
| C-7 | 90 | usage list "print the usage block and stop, with no write and no block" | TRUE (driver exit 2 for the flag cases) |
| C-8 | 91 | "A run id with no run folder under the team's state_root: stop with E-CLK-RUN-NOT-FOUND." | TRUE (resume, status) |

### 2.5 design page (docs/designs/sc-iteration-clickup.md)

| # | Line | Quoted words | Verdict |
|---|---|---|---|
| P-1 | 102 | "the code is a wait (exit 5) that needs the approver's ruling" (DV-C1) and the contract it writes | TRUE (DRV:915-927, ST:941) |
| P-2 | 159 | "a team file whose state_root holds no run folder of that id gives E-CLK-RUN-NOT-FOUND" | TRUE for resume/status |
| P-3 | 176 | "(E-CLK-AMBIGUOUS, exit 5, under --resume) ... (E-CLK-ITERATION-KEY, exit 5) ... Every stop prints the result block, except a usage stop and E-CLK-NOT-A-PERSON-SESSION." | TRUE |
| P-4 | 334, 528 | "every write for that iteration stops with E-CLK-STATE-INVALID; other iterations are not affected" / "other iterations go on" | FALSE at S1, S2, S9 and status: another iteration's unreadable mapping or journal stops the verb (`_search_scope` DRV:1516-1521 via JR:535-537 and JR:360; reconcile JR:920-921). S9's `_journals` leaves such an iteration out with a note (DRV:3308-3313), but `_duplicate_scan` then calls `_search_scope` (DRV:3336) and raises the same STATE-INVALID D-24 |
| P-5 | 338, 340, 571 | "A held lock gives E-CLK-RUN-LOCKED" / "A run.lock found at the start of an invocation ... E-CLK-RUN-LOCKED" | TRUE for writer.lock and for resume/status; the `--run` verbs adopt a held run.lock (DRV:815-821) (adjacent, not graded) |
| P-6 | 464, 506, 623, 752, 950 | "every --resume compares it ... refuses with E-CLK-PLAN-NOT-READY" | TRUE (DRV:3014) |
| P-7 | 480 | "Before S0 ... --resume or --status naming a run id with no run folder ... E-CLK-RUN-NOT-FOUND, and a held run.lock with E-CLK-RUN-LOCKED" | TRUE |
| P-8 | 484 | S0 row Stops: CONFIG-MISSING, CONFIG-INVALID, NO-TOKEN, NEEDS-PLAN-SKILL, PLAN-NOT-READY, PLAN-SHAPE, NO-DUE-DATE, STATE-INVALID, RUN-LOCKED, ITERATION-KEY (wait), AUTH, WRITER, LIST, READ, IMPORT-UNMATCHED, PREVIOUS-MISSING | OMITS E-CLK-RATE-LIMITED (DRV:332-336 via intake reads) and E-CLK-APPROVAL-REFUSED (DRV:1284) D-31 |
| P-9 | 485 | S1 row: PAGE-CAP, AUTH, RATE-LIMITED, READ; "a failed GitHub read of one story is not a stop" | TRUE (omits STATE-INVALID, CONFIG-*) D-32 |
| P-10 | 486 | S2 row: PLAN-SHAPE, AMBIGUOUS (wait under --resume; finding in plan-run), RUN-LOCKED, STATE-INVALID "(for that iteration only)"; unmapped match a finding | OMITS AUTH, RATE-LIMITED, READ (read-back, DRV:1940-1945), PREVIOUS-MISSING (DRV:2036), CONFIG-INVALID (DRV:1797); "for that iteration only" FALSE D-10, D-24 |
| P-11 | 487 | S3 row: WORKER-STALLED "(the planning verb refused, or the replacement worker also failed)", TEXT-CHECK "(a second failure of one block)" | OMITS the other WORKER-STALLED causes (D-21) |
| P-12 | 488 | S4 row Stops: "none; findings are written into part 4 of preview.md" | FALSE: preview stops with STATE-INVALID (DRV:2778-2788, PV:119-125, AP:82-104) and APPROVAL-STALE (AP:59, 125), CONFIG-* D-20 |
| P-13 | 493 | S9 row: "AUTH, RATE-LIMITED and READ (a failed ClickUp read of the scan stops the step before receipt.json is rebuilt); DUPLICATE-FOUND is a finding (outcome partial); a page cap during the scan marks the scan incomplete" | TRUE |
| P-14 | 495 | "S0 in order" (1) to (12), e.g. "(5) ... a wait here makes no run folder"; "(11) ... stops with E-CLK-PREVIOUS-MISSING" | TRUE for step 5; step 10 can also end in the same wait with the run folder made D-29 |
| P-15 | 497 | "A --plan-run start runs S0 to S4 and then S9" / "--status ... writes nothing else" | TRUE |
| P-16 | 499 | "Exit codes ... 0 done; 1 ...; 2 ...; 3 ... any other failure ...; 4 ...; 5 needs a person ... preview exits 0; finish exits 0 for complete, 5 for awaiting-approval ..., 1 for partial, and the stop code's own exit code for stopped and skipped" | exit 3 FALSE D-1; exit 2 OMITS D-2; exit 1 OMITS D-3; exit 4 OMITS D-4; 0, 5, preview, finish TRUE (DRV:3658-3663) |
| P-17 | 543 | "a listing stopped by the page cap proves nothing, so the run stops with E-CLK-PAGE-CAP" (reconcile run by derive) | FALSE for derive: the listing is S1's (DRV:1647); derive sends no listing D-14 |
| P-18 | 551 | "In derive each match is a finding in part 4 of the preview (E-CLK-UNMAPPED-MATCH)"; ITERATION-KEY, PREVIOUS-MISSING test cases | TRUE |
| P-19 | 579, 588 | import "with the same E-CLK-ITERATION-KEY wait"; "stops with E-CLK-IMPORT-UNMATCHED" | TRUE |
| P-20 | 804 | "Every stop, wait and failed row ends as one of 32 codes ... and the result block" | FALSE: an unexpected stop has no code (`stop: null`, DRV:852-853, 981) and the preview approval wait has no code; contradicted by :837 and :809 D-38 |
| P-21 | 808 | "Stop. The step ends and nothing more is written in this run ... After the cause is fixed, --resume <run id> continues at the first unfinished or stale step" | adjacent: FALSE for install-changed (blocked), PAGE-CAP and PLAN-NOT-READY (next is the start command, DRV:884-887, 2583) (not graded as exit/step) |
| P-22 | 809 | "Wait. Exit 5 ... Two codes are waits: E-CLK-ITERATION-KEY and, under --resume, E-CLK-AMBIGUOUS. The preview's own approval wait carries no code ... outcome: awaiting-approval." | TRUE |
| P-23 | 810 | "Finding. Not a stop ... the outcome is partial ... and, inside a --plan-run start, E-CLK-AMBIGUOUS and E-CLK-UNMAPPED-MATCH" | FALSE for those two: they give `awaiting-approval`, exit 5, not partial (DRV:3639-3661) D-5 |
| P-24 | 816 | "A refused call (HTTP 4xx other than 401, 403, 429) ... E-CLK-WRITE-FAILED" | OMITS "write": the same answer to a GET is E-CLK-READ (or E-CLK-LIST for the S0 list read) D-37 |
| P-25 | 817 | "Rate limit (HTTP 429) ... a second 429 on a read, or a wait over 60 seconds: the stop" | OMITS the pause after `X-RateLimit-Remaining: 0` (CA:246-253); design rule 4 and the 2xx row of the helper table (:1102, 1109) do state it D-8 |
| P-26 | 818 | "Authentication (HTTP 401 or 403) | the helper's auth ... makes no further call; at S0 this is before any preview" | OMITS the unset-token and /user re-check ways D-12 |
| P-27 | 819 | "Page cap ... creates and plans nothing ...; in S9 the duplicate scan is marked incomplete instead" | TRUE |
| P-28 | 821 | "A read failure (GET) | ... the stop | no write follows a failed read | E-CLK-READ" | TRUE |
| P-29 | 826 | "No token | ... checked by S0 before any call ... outcome skipped" | TRUE (later verbs give AUTH, D-12) |
| P-30 | 827 | "A wrong list | GET /list/{id} fails other than by 401 or 403, or the list's folder differs ... E-CLK-LIST | stops at S0, before any listing" | FALSE: a 429, a 5xx and a lost connection are not LIST (RATE-LIMITED, READ) D-13 |
| P-31 | 828 | "Two or more live tasks carry one item's recovery line | the reconcile | the wait" | TRUE under resume; finding in plan-run (stated elsewhere) |
| P-32 | 829 | "The text worker fails, or the guard preflight refuses | ... | the stop | the worker is replaced once; a refused preflight never falls back" | FALSE for a refused preflight and for most end-check refusals: stop at once, no replacement (DRV:2514, 2643); replacement only after a failed check, no-output or guard-not-run D-22 |
| P-33 | 830 | "The planning skill's agent or driver is not installed ... stops at S0" | TRUE |
| P-34 | 831 | "The previous iteration cannot be read | ... mapping.json is missing | the stop | stops at S0, before any listing" | OMITS S2 (DRV:2036) D-16 |
| P-35 | 832 | "A second key for one iteration | S0 ... | the wait | makes no run folder and no index line" | FALSE at step 10 (receipt import): the run folder exists and index lines may be written D-29 |
| P-36 | 833 | "The state folder or one iteration's records cannot be trusted | ... | the stop for that iteration | ... when only another iteration's records fail, the run's own iteration goes on and that part is listed as not built" | FALSE at every step that reads the state root (S1, S2, S9, status); S9's tolerance is undone by `_search_scope` D-24 |
| P-37 | 834 | "A task looks like this skill's item but no mapping holds it ... S2: a finding in part 4; S6: the stop" | TRUE |
| P-38 | 835, 836 | token belongs to someone else (S0); item made twice (S9, `E-CLK-DUPLICATE-FOUND`) | TRUE |
| P-39 | 837 | "An exception that no rule names ... stops the step, exit 1 ... the contract's stop is null and its reason is unexpected" | TRUE |
| P-40 | 843 | "Exit codes ... 1 a check failed ...; 2 usage or config; 3 ... any other failure ...; 4 refused by a guard; 5 needs a person." | D-1 (3), D-2 (2), D-3 (1), D-4 (4) |
| P-41 | 847-878 | the code table | see 2.1 (verdicts per code) |
| P-42 | 880 | "this design gives each of those 13 exit 2 (usage or config) or 4 (refused by a guard) ... E-CLK-NO-TOKEN, E-CLK-LIST, E-CLK-NEEDS-PLAN-SKILL (2 here ...)" | TRUE as exit values; the label "usage or config" repeats D-2 |
| P-43 | 899 | "In this start an E-CLK-AMBIGUOUS or E-CLK-UNMAPPED-MATCH is a finding in part 4 of the preview" | TRUE |
| P-44 | 905 | contract "on every outcome of a --plan-run start whose flags parse, a stop included, except E-CLK-NOT-A-PERSON-SESSION" | TRUE (DRV:1010-1011, 1039-1043) |
| P-45 | 932-937 | outcome table | `complete` TRUE; `awaiting-approval` TRUE; `partial` "a resume applied part of what was approved and some rows wait" FALSE/OMITS for this version: partial is a duplicate, an unknown item or an unfinished step, in a `--plan-run` start (DRV:3658) D-6; `skipped`, `stopped` rows TRUE |
| P-46 | 939 | "After a --resume only outcome and waits apply ... a wait for a ruling (E-CLK-AMBIGUOUS) prints the ruling in escalations" | TRUE |
| P-47 | 1000 | "When the planning run records no end date, S0 stops with E-CLK-NO-DUE-DATE ... refused by S0 with E-CLK-CONFIG-INVALID naming due_local_time" | TRUE |
| P-48 | 1019-1031 | refusal table "Checked by": loader / S0, e.g. row 1025 | row 1025: "a listed receipt that cannot be read" under E-CLK-CONFIG-INVALID FALSE (it is E-CLK-STATE-INVALID, exit 4, IN:573, 643-654) D-30; "a person with a task and no people entry ... S0" OMITS S2 (DRV:1797) D-27; other rows TRUE |
| P-49 | 1062 | "Rules every verb follows ... Exit codes: 0 done; 1 ... a finding that is not a stop; 2 usage, config or run-folder error; 3 ... any other failure ...; 4 refused by a guard; 5 needs a person" | D-1, D-2, D-3 (1 omits the unexpected stop), D-4 |
| P-50 | 1062 | "It prints exactly one line ITERCLICK <verb> <ok|wait|stop> key=value ... (with code=<E-CLK code> when not ok)" | adjacent: finish `wait` and an unexpected stop carry no `code=` (DRV:1001, 3661) (not graded) |
| P-51 | 1067-1079 | verb table "Stops and waits it can give" | import row OMITS (D-32); resume row OMITS CONFIG-INVALID (DRV:2946), STATE-INVALID, WORKER-STALLED (D-32); read row OMITS STATE-INVALID (D-32); derive row FALSE (IMPORT-UNMATCHED) and OMITS (D-15, D-10); texts row OMITS STATE-INVALID, PLAN-SHAPE (D-32); preview row "none" FALSE (D-20); finish row "none" FALSE (D-19); status row "E-CLK-RUN-NOT-FOUND" only: FALSE/OMITS (D-11); probe read half row OMITS RATE-LIMITED, CONFIG-MISSING, CONFIG-INVALID, NO-TOKEN (DRV:85-92, 607) D-39; intake row "the S0 codes of section 6" see P-8 |
| P-52 | 1102, 1109, 1113 | helper rule 4 and the table rows: 429 wait once, retry once, then rate_limited; "A wait over 60 seconds ... rate_limited at once"; "After any answer whose X-RateLimit-Remaining is 0, the next request first waits ..." | TRUE (CA:205-256) |
| P-53 | 1123 | "The closed reason words are auth, rate_limited, http_<code>, network, bad_response, unknown, not_found, inaccessible, not_allowed and page_cap." | TRUE |
| P-54 | 1229-1245 | worker section: "A refusal writes nothing and stops S3 with E-CLK-WORKER-STALLED and the verb's cause"; table row "nothing foreign changed ... as above, cause foreign-change" | first TRUE; "as above" reads as including "recorded in state.json, every later verb of the run refuses": only install-changed blocks (DRV:2578-2584, 2639) D-22 |
| P-55 | 1263 | test list: "401 and 403 give auth, and on get_task with a working GET /user give inaccessible" | TRUE |
| P-56 | 1267 | "--resume of an unknown run id (E-CLK-RUN-NOT-FOUND); each stops before any listing" | TRUE |
| P-57 | 1284 | "an unreadable mapping gives E-CLK-STATE-INVALID for that iteration only" | see P-4 (D-24) |

### 2.6 Docstrings and comments of iterclick.py that state exit codes or stops

| # | Line | Words | Verdict |
|---|---|---|---|
| X-1 | 7 | "the exit codes" (the framework shares them) | TRUE |
| X-2 | 31-34 | the probe docstring: "Exit codes: 0 done; 2 usage or config; 3 a read failed; 4 refused by a guard (the token was refused)." The verb is the C-0 read probe and the paragraph says so (:11, :31) | TRUE for the probe (DRV:85-92, 600-630; NO-TOKEN is also 2, "config" read loosely) |
| X-3 | 651 | "Stops that a person fixes and then continues with --resume (the rest start a new run)" | TRUE (RESUMABLE DRV:652-660; `_block_run` overrides `next`, DRV:2583) |
| X-4 | 691 | "``line_status`` and ``exit_code`` let an ``ok`` verb end as a wait or exit non-zero." | TRUE |
| X-5 | 1019-1020 | "_unexpected ... Returns exit code 1." | TRUE |
| X-6 | 1195 | "``unmatched`` on an ``ok`` line is always 0" | TRUE |
| X-7 | 2163-2164 | "A wait under ``--resume``: nothing more is written" | TRUE (reconcile events were written before; no further file) |
| X-8 | 2902-2904 | "``resume`` makes no request at all. ``status`` makes GET requests only ... Neither writes the planning run's contract" | TRUE |
| X-9 | 2918-2920 | "S5 to S8 are not built in this version, so a run goes from S4 to ``finish``" | TRUE |
| X-10 | 3241-3248 | finish comment: "reports a duplicate (``E-CLK-DUPLICATE-FOUND``, a finding: outcome ``partial``) ... Exit: 0 ``complete``, 5 ``awaiting-approval``, 1 ``partial``, the stop's own code for a stop." and "A run that ``texts --check`` blocked still gets its cleanup before the block is reported as the stop." | TRUE (DRV:3658-3663, 3582-3597) |
| X-11 | 3724-3725 | "_check_usage: The usage stops that argparse cannot say (design 3): each one prints usage and writes nothing." | TRUE (exit 2) |
| X-12 | 646-650 | `BLOCK_ON_OK`, `TERMINAL`, `READ_ONLY` comments | TRUE |
| X-13 | 419-421 | probe `run_reads` comment: "only the two answer words of the table are answers; any other reason (a 5xx, a lost connection, a rate limit, an auth refusal) is a failed read" | TRUE (each becomes a stop via `_stop_for`; an auth refusal is exit 4, DRV:421-422) |
| X-14 | CA docstring :13 | "A 429 is retried only on a GET: wait once, retry once, then rate_limited." (lib/clickup_api.py, not iterclick.py) | OMITS the immediate stop for a wait above 60 s and the pause rule (CA:218, 246-253); the neighbouring constants and code are correct (adjacent) |

## Part 3 disagreements

Only sentences that are FALSE or OMIT something. Files hit by each D are named; `errors.md` = refs/errors.md, `JSON` = data/error-codes.json (object line given), `design` = docs/designs/sc-iteration-clickup.md (the copy design-spec.md is +2 lines). "Known" = already found by the owner's reviewers. Confidence is stated only when below certain.

### Exit-value definitions (design)

**D-1 [known] Exit 3 definition, design:499, design:843, design:1062.**
Quoted: "3 a ClickUp read did not finish (a 429 whose wait is within the maximum wait is waited for and tried once more; a 429 whose wait is over the maximum, and any other failure, stops at once)".
Code: "any other failure" is not exit 3. HTTP 401/403 is E-CLK-AUTH, exit 4 (CA:214-215, DRV:332, error-codes.json exit 4). At S0 a 404/other 4xx (not 401/403/429) or a non-JSON-object answer on the list read is E-CLK-LIST, exit 2 (DRV:1314-1317). A listing that hits max_pages is E-CLK-PAGE-CAP, exit 3 (a "did not finish" that is not a failure). A second 429 and an `X-RateLimit-Remaining: 0` pause above 60 s also stop (CA:218, 252-253). Only 5xx, a lost connection, an answer that is not JSON (E-CLK-READ) and the 429 cases are "any other failure" at exit 3.
Smallest true wording: "3 a ClickUp read did not finish: a 429 whose wait is within the maximum wait is waited for and tried once more; a second 429, a wait or a rate-limit pause over the maximum, a 5xx, a lost connection, an answer that is not JSON, any other 4xx on a read (except the S0 list read, E-CLK-LIST, exit 2) and a listing that reaches `max_pages` stop at once; a 401 or 403 is E-CLK-AUTH, exit 4; nothing is written to ClickUp after it ...".

**D-2 Exit 2 definition, design:499 ("2 usage, config or run-folder error"), design:843 ("2 usage or config"), design:1062 ("2 usage, config or run-folder error").**
Code: exit 2 is also E-CLK-PLAN-SHAPE, E-CLK-NO-DUE-DATE, E-CLK-LIST, E-CLK-PREVIOUS-MISSING, E-CLK-NEEDS-PLAN-SKILL, E-CLK-NO-TOKEN, E-CLK-RUN-NOT-FOUND (error-codes.json; design table :848-862). "run-folder error" misleads: an unusable state or run folder is E-CLK-STATE-INVALID, exit 4 (error-codes.json:111-118).
Smallest true wording: "2 usage, config, or an input that cannot be used (a planning file or previous handoff the skill does not know, no end date, a list that cannot be read, a missing agent or driver, no token, an unknown run id)".

**D-3 Exit 1 definition, design:499 ("1 a check failed or a write did not read back"), design:843 ("1 a check failed (fix the source, run again)"), design:1062 ("1 a check failed, a write did not read back, or a finding that is not a stop").**
Code: in this version exit 1 is only (a) `finish` ending `partial` (a task made twice, an item whose state is `unknown`, a step left unfinished; DRV:3658-3659) and (b) the unexpected stop (DRV:973, 1047). A failed check is not exit 1: E-CLK-TEXT-CHECK is exit 4. 499 and 843 omit the finding case (E-CLK-DUPLICATE-FOUND is exit 1 in the same page's table :878) and all three omit the exception-no-rule case that :837 names.
Smallest true wording: "1 the run ended `partial` (a finding that is not a stop, or a step left unfinished), a write did not read back, or an exception no rule names".

**D-4 Exit 4 definition, design:499 ("4 refused by a guard (approval, lock, writer, stale hash, unmapped match)"), also :843, :1062 ("4 refused by a guard").**
Code: exit 4 also covers E-CLK-AUTH (the token refused), E-CLK-STATE-INVALID, E-CLK-PLAN-NOT-READY, E-CLK-IMPORT-UNMATCHED, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK (error-codes.json). The 499 list names none of them, and E-CLK-AUTH is what makes D-1 matter.
Smallest true wording: add "the token refused, a state folder or plan that cannot be trusted, a text step that failed" to the list in :499.

### The finding and outcome model (design)

**D-5 design:810 (11.1 "Finding").** Quoted: "Not a stop: the run goes on ... the outcome is `partial` and `escalations` gets one sentence. The findings are ... and, inside a `--plan-run` start, `E-CLK-AMBIGUOUS` and `E-CLK-UNMAPPED-MATCH`".
Code: those two findings (desired.json `findings`) do not make the outcome `partial`. `finish` turns them into waits: `waits = ["preview approval"]`, outcome `awaiting-approval`, line status `wait`, exit 5 (DRV:3639-3661). `partial` is set only by a duplicate, an unknown item or an unfinished step (DRV:3658).
Smallest true wording: "... the outcome is `partial` for E-CLK-WRITE-FAILED, E-CLK-DRIFT and E-CLK-DUPLICATE-FOUND; inside a `--plan-run` start E-CLK-AMBIGUOUS and E-CLK-UNMAPPED-MATCH are findings in part 4 of the preview that make the outcome `awaiting-approval`".

**D-6 design:934 (12.3 outcome table, row `partial`).** Quoted: "a resume applied part of what was approved and some rows wait (drift, a refused row, an unknown create)".
Code: in this version no resume applies anything. `partial` is: a duplicate in the S9 scan, an item whose mapping state is `unknown`, or a step before S9 that is unfinished or stale, in any form including a `--plan-run` start (DRV:3650-3659, 3555-3573). Exit 1.
Smallest true wording: add to the "When" cell: "or a task made twice, an item with no answer to its create, or a step that has not finished (this version)".

### RATE-LIMITED and the other ClickUp-read codes

**D-7 [known] refs/read.md:35.** Quoted: "E-CLK-RATE-LIMITED: ClickUp answered 429 and the helper did not get past it: the wait that the answer asked for was over the maximum wait, or the one retry after a shorter wait was answered 429 too."
Code: a third way. After an answer that carried `X-RateLimit-Remaining: 0`, the next request first checks the pause; if the reset is more than 60 s away it raises `rate_limited` before sending anything, with no 429 involved (CA:241-256, `_honor_pause` CA:253). Applies to every GET of S1.
Smallest true wording: append "or an earlier answer said no calls were left (`X-RateLimit-Remaining` 0) and the reset time is over the maximum wait away, so the next call was not sent".

**D-8 RATE-LIMITED meaning omits the same case: JSON:152-158 ("HTTP 429 that the helper's rule does not absorb"), design:865, design:817 ("a second 429 on a read, or a wait over 60 seconds").** Code as D-7 (CA:246-253). design:1102 and :1109 state the pause correctly, so the page contradicts itself.
Smallest true wording: JSON meaning "HTTP 429 that the helper's rule does not absorb, or a pause set by an earlier answer's `X-RateLimit-Remaining` 0 that is longer than the maximum wait"; design:817 add the same clause.

**D-9 RATE-LIMITED and READ steps omit S2 and the status verb: errors.md:25-26, JSON:156 and :164, design:865-866.** Quoted: "S0, S1, S6 to S9".
Code: derive (S2) reads `GET /task/{id}` for the read-back of an adopted create (DRV:1939-1945, JR:762-764; refs/derive.md:35 lists AUTH, RATE-LIMITED, READ at S2). `status` lists tasks and reads ids (DRV:3144-3147), so it can stop with E-CLK-AUTH, E-CLK-RATE-LIMITED, E-CLK-READ and E-CLK-PAGE-CAP.
Smallest true wording: "S0, S1, S2, S6 to S9, and `--status`" (RATE-LIMITED, READ); add "`--status`" to AUTH.

**D-10 design:486 (S2 row) and design:1070 (`derive` verb row).** Quoted (486): "`E-CLK-PLAN-SHAPE` ..., `E-CLK-AMBIGUOUS` ..., `E-CLK-RUN-LOCKED` ..., `E-CLK-STATE-INVALID` (for that iteration only)"; (1070): "`E-CLK-AMBIGUOUS`, `E-CLK-IMPORT-UNMATCHED`, `E-CLK-RUN-LOCKED`, `E-CLK-PLAN-SHAPE`".
Code: derive can also stop with E-CLK-AUTH, E-CLK-RATE-LIMITED, E-CLK-READ (DRV:1943-1945), E-CLK-PREVIOUS-MISSING (DRV:2036) and E-CLK-CONFIG-INVALID (DRV:1797); it never raises E-CLK-IMPORT-UNMATCHED (see D-15).
Smallest true wording: S2 row: add the four codes; 1070: drop IMPORT-UNMATCHED, add the same four plus STATE-INVALID.

**D-11 design:1077 (`status` verb row).** Quoted: "`E-CLK-RUN-NOT-FOUND`" as the only stop it can give.
Code: `status` can stop with E-CLK-RUN-NOT-FOUND, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID (a team file that is not the run's, DRV:2946), E-CLK-RUN-LOCKED (DRV:2958), E-CLK-WORKER-STALLED (a blocked run, DRV:3138), E-CLK-STATE-INVALID, E-CLK-AUTH, E-CLK-RATE-LIMITED, E-CLK-READ and E-CLK-PAGE-CAP (DRV:3136-3147).
Smallest true wording: list those codes.

**D-12 AUTH meaning: JSON:79-85 ("ClickUp answered with HTTP 401 or 403."; told: "The token's account cannot read or write the list"), errors.md:16, design:856 ("HTTP 401 or 403"), design:818 (detection "HTTP 401 or 403"), refs/read.md:34 ("ClickUp refused the token.").**
Code: E-CLK-AUTH is also raised (1) when the token variable is unset or blank at any verb after S0, before any request (CA:164-166); (2) when a task read answers 401/403 and the follow-up `GET /user` fails for ANY reason, including a lost connection or a 429 (CA:315-322). Only intake checks the token first (E-CLK-NO-TOKEN, DRV:1419), so the same unset token is exit 2 at S0 and exit 4 at S1.
Smallest true wording: "ClickUp answered 401 or 403, or the token variable is unset or empty on a call after S0, or a task read was refused and the check of the token with `GET /user` failed"; told for the unset case: "The ClickUp token is not set or is refused".

**D-13 LIST: design:827 ("`GET /list/{id}` fails other than by 401 or 403"), design:857 and JSON:87-93 and errors.md:17 ("cannot be read"), design:1029, refs/intake.md:38.**
Code: only a `not_found`, a `bad_response` (not a JSON object) or an `http_4xx` answer (so 404 and other 4xx except 401, 403, 429) is E-CLK-LIST, exit 2 (DRV:1314-1317). 429 is E-CLK-RATE-LIMITED; a 5xx or a lost connection is E-CLK-READ, exit 3 (re-raised DRV:1318). intake.md:38 names E-CLK-LIST for "the target list reads" and then "Another failed read is AUTH, RATE-LIMITED or READ", which a reader takes to leave a 5xx on the list as LIST.
Smallest true wording: "`GET /list/{id}` answers 404 or another 4xx other than 401, 403 and 429, or answers something that is not a JSON object, or the list's folder differs from `folder_id`".

**D-14 PAGE-CAP steps: errors.md:24, JSON:143-151, design:864; and design:543.** Quoted: "S1, S2, S6, S9", errors.md kind "stop"; design:543 "a listing stopped by the page cap proves nothing, so the run stops with E-CLK-PAGE-CAP" (said of the reconcile run by derive).
Code: only `_read_listing` raises it (DRV:1577), used by `read` (S1) and `status`. `derive` makes no listing (it reads the S1 snapshot and `GET /task/{id}`), so S2 never raises it. At S9 the cap is a note, outcome unchanged (DRV:3337-3338, 3688-3690); errors.md shows "stop" for S9 without the note (JSON has `note_in_s9: true`).
Smallest true wording: steps "S1, S6, `--status`; a note at S9"; drop S2.

**D-15 IMPORT-UNMATCHED steps: errors.md:23, JSON:135-142, design:863 ("S0, S2"), design:1070.** Code: raised only by `journal.import_receipt` (JR:1248) from intake step 10 and `import` (DRV:1493, 1211). Nothing in derive (S2) raises it (derive's reconcile and `unmapped_matches` have no such raise).
Smallest true wording: steps "S0".

**D-16 PREVIOUS-MISSING: errors.md:22, JSON:127-134, design:862 (steps "S0"), design:831 ("stops at S0, before any listing").** Code: also derive S2, `_previous_items` raises it when the previous iteration's `mapping.json` is missing (DRV:2036; refs/derive.md:34 says so). The JSON meaning "has no mapping and no receipt import" also leaves out the causes `--previous` names a folder no index line has (ST:691), the handoff folder is missing (IN:740) and the index line has no handoff (DRV:1389).
Smallest true wording: steps "S0, S2".

### Approval codes raised in this version

**D-17 APPROVAL-REFUSED steps: errors.md:30, JSON:192-199, design:870 ("S5, C-0 probe write half, C-0 probe-delete line").** Code: raised at S0 by `intake --ruling` when `--by` is not the approver (DRV:1284) or the ruling is not exact (ST:551-574, via DRV:1431), exit 4. refs/intake.md:19-20, refs/approve.md:12 and SKILL.md:114 already say so.
Smallest true wording: add "S0 (the iteration-key ruling of a `--plan-run` start)".

**D-18 APPROVAL-STALE is raised in this version, at S4.** Quoted: errors.md:31 / JSON:200-207 / design:871 steps "S6 to S8 ... probe --cleanup"; SKILL.md:114 "Two are raised here: ... For the others, a message that asks for an approval or a write is answered with the fixed sentence"; refs/apply.md:10 "Codes of these steps, not built in this version: E-CLK-APPROVAL-STALE, ..."; refs/preview.md (no Stops section).
Code: `preview` calls `approvals.digest` (DRV:2856) and `check_codes_only_in_block` (DRV:2871); both raise `ApprovalError` (a `StateError`, AP:45) with E-CLK-APPROVAL-STALE when an owner file does not hold exactly one approval-lines block or cannot be read (AP:59-62, 125), and with E-CLK-STATE-INVALID for a machine file that cannot be read or holds a code (AP:82-107). `_as_stop` turns it into the stop, exit 4. Reachable only when a file is damaged or a text holds a block marker line, but it is raised. Confidence: certain that the raise exists; arguable how likely.
Smallest true wording: errors.md/JSON/design steps "S4, S6 to S8, probe --cleanup"; SKILL.md:114 "Three are raised here: ... E-CLK-APPROVAL-STALE, when `preview` finds an owner file without its one approval-lines block"; apply.md:10 drop E-CLK-APPROVAL-STALE from the list or say "also raised by `preview` at S4".

**D-19 design:1076 (`finish` verb row) "none".** Code: `finish` can stop with E-CLK-AUTH, E-CLK-RATE-LIMITED, E-CLK-READ (the scan, DRV:3337), E-CLK-STATE-INVALID (DRV:3302-3310 for its own iteration, DRV:3336 via `_search_scope`, `_run_file`), E-CLK-CONFIG-* and E-CLK-WORKER-STALLED (a blocked run, DRV:3582). The page's own S9 row (:493) lists three of them.
Smallest true wording: list those codes.

**D-20 design:488 (S4 row Stops) and design:1072 (`preview` row): "none; findings are written into part 4 of preview.md" / "none".** Code: `preview` stops with E-CLK-STATE-INVALID for a missing or unreadable input or a `texts.md` that is not complete (DRV:2778-2788, PV:119, 125), E-CLK-CONFIG-* (DRV:2778), E-CLK-APPROVAL-STALE and E-CLK-STATE-INVALID from the digest (D-18), and E-CLK-WORKER-STALLED for a blocked run. refs/preview.md:5 itself says STATE-INVALID.
Smallest true wording: "`E-CLK-STATE-INVALID`, `E-CLK-APPROVAL-STALE`; findings are written into part 4".

### WORKER-STALLED, STATE-INVALID, locks, run lookups, config

**D-21 WORKER-STALLED: errors.md:28, JSON:176-183, design:868.** Quoted: steps "S3"; meaning "The text worker failed twice, or the planning skill's worker verb refused (its guard preflight, or its end check)"; told "Fix the cause and run resume".
Code: (a) every later verb of a run blocked by cause install-changed refuses with this code (DRV:834, 823, 3006, 3138, 3582), so it stops S0 to S9 verbs and resume and status; (b) raised on the first failure of the worker verb (`--prepare` DRV:2514, an end-check refusal DRV:2643), not after two; (c) causes of the driver, not the worker verb: prompt-marker (DRV:2482), foreign-change (DRV:2639), driver-missing, driver-failed, driver-timeout, bad-answer (TX:565-654); (d) told "run resume" is FALSE for install-changed: the blocked run refuses `resume` (DRV:3006), and SKILL.md:112 says to start a new run.
Smallest true wording: steps "S3; every later verb of a run blocked by `install-changed`"; meaning "the text step could not finish: the worker verb refused or did not answer, the prompt or the run folder was changed, or the replacement job also failed"; told "Fix the cause and run resume (after `install-changed` start a new run)".

**D-22 design:829 and design:1245 (row "nothing foreign changed ... as above").** Quoted: "the worker is replaced once; a refused preflight never falls back" (829); "as above, cause `foreign-change`" (1245, after the install-changed row "recorded in state.json, every later verb of the run refuses with it").
Code: a refused preflight (`--prepare`) and any end-check refusal other than guard-not-run stop at once, with no replacement job (DRV:2514, 2642-2643); `--retry` is allowed only after a first check that gave blocks back (DRV:2447-2457). Replacement happens for a failed text check, no-output and guard-not-run only. foreign-change stops but does not block the run (DRV:2639; only `_block_run`, DRV:2578-2584, blocks).
Smallest true wording: 829 "the failing blocks are given back once, and a worker that left no output or no guard line is replaced once; a refused preflight or end check stops at once"; 1245 "E-CLK-WORKER-STALLED, cause `foreign-change`, at once; the run is not blocked".

**D-23 STATE-INVALID meaning: JSON:111-118, errors.md:20 (steps), design:860.** Quoted: "The state root is unusable, or one iteration's journal or mapping is unreadable or contradicts itself".
Code: also a receipt file of `receipt_imports` that cannot be read as JSON, lists no item or has a shape the skill does not know (IN:573, 643-661, DRV:1101); a run file that is missing or unreadable (`facts.json`, `inputs/*`, `desired.json`, `texts.md`, `state.json`; DRV:1079, 2324, 2788); `config.lock.json` unreadable at S3 (DRV:2641); `texts --retry` with no first check (DRV:2454); a machine file that holds a code (AP:82-104).
Smallest true wording: add "or a receipt or a run file of the run cannot be read or has a shape the skill does not know".

**D-24 "other iterations are not affected": design:334, design:528, design:833, design:486 ("for that iteration only"), design:1284.** Quoted: "every write for that iteration stops with E-CLK-STATE-INVALID; other iterations are not affected" / "when only another iteration's records fail, the run's own iteration goes on and that part is listed as not built".
Code: an unreadable `mapping.json` or `journal.jsonl` of ANY iteration folder under the state root stops the run's S1 (`_search_scope`, DRV:1516-1521 via JR:535-537, 360), S2 (reconcile loads every folder, JR:920-921), status (DRV:3144) and S9 (`_journals` tolerates it, DRV:3308-3313, but `_duplicate_scan` then calls `_search_scope`, DRV:3336, and raises). The stop code carries `iteration=<that key>`, but the run stops.
Smallest true wording: "an unreadable record of any iteration under the state root stops every verb that reads the state root (S1, S2, S9, status), and the stop names that iteration".

**D-25 RUN-LOCKED steps: errors.md:9, JSON:22-27, design:849 ("any writing step").** Code: raised by intake (writer.lock, run folder exists), import and derive (writer.lock), resume and status (run.lock via `take_lock`). `read`, `texts`, `preview` and `finish` never take writer.lock and adopt a held run.lock instead of refusing (DRV:815-821), so they do not raise it (except a race at DRV:817).
Smallest true wording: "S0 (`intake`, `import`), S2 (`derive`), `--resume`, `--status`".

**D-26 RUN-NOT-FOUND: errors.md:8 / JSON:14-19 / design:848 (steps "before S0"; meaning "A resume or status names a run id ...").** Code: also raised at the start of `import`, `read`, `derive`, `texts`, `preview` and `finish` when the run folder given with `--run` has no `state.json` (DRV:814).
Smallest true wording: meaning "a run id with no run folder, or a `--run` folder with no state file"; steps "before S0, and the start of any verb that takes `--run`".

**D-27 CONFIG-MISSING and CONFIG-INVALID steps "S0": errors.md:10-11, JSON:30-45, design:850-851, SKILL.md:108 ("Setup is refused at S0"), design:1025 (a person with a task and no `people` entry, "S0").** Code: every verb loads the run's `config.lock.json` through `team_config.load` and so can stop with either code (DRV:1197, 1636, 2180, 2436, 2778, 3583, 3139); `resume` and `status` load the team file (DRV:2929) and raise CONFIG-INVALID key=config when it is not the run's (DRV:2946); derive S2 raises CONFIG-INVALID `people.<id>` (DRV:1797). The JSON CONFIG-MISSING meaning also omits a missing `config.lock.json`.
Smallest true wording: steps "S0; later only if the run's team file copy or the team file named with --config cannot be used (every verb, resume, status)"; derive row/1025: add S2.

**D-28 PLAN-SHAPE steps: errors.md:14, JSON:63-70, design:854 ("S0, S2").** Code: also S3 (`texts --prepare` turns a stub error into PLAN-SHAPE, DRV:2442) and `resume` (a planning file that cannot be read when the plan hash is recomputed, IN:192 via DRV:3013).
Smallest true wording: "S0, S2, S3, every resume".

### Other design sentences

**D-29 design:832 (matrix row "A second key for one iteration").** Quoted: "S0: the computed key belongs to another iteration id, ... the wait | makes no run folder and no index line".
Code: true at intake step 5 only. The same wait is raised at step 10 for an earlier iteration of a receipt (`import_receipts` DRV:1167, called at DRV:1493 after the run folder exists, DRV:1432-1439) and by the `import` verb; then the run folder, `run.lock` and earlier index lines exist (refs/intake.md:21 already says step 10 is not settled by the ruling).
Smallest true wording: "at step 5 it makes no run folder and no index line; at step 10 (a receipt's iteration) the run folder exists".

**D-30 design:1025 (13.6, row "approver not ...; a listed receipt that cannot be read; ...", code `E-CLK-CONFIG-INVALID`, "S0").** Code: a receipt that cannot be read as JSON, lists no item or has an unknown shape is E-CLK-STATE-INVALID, exit 4 (IN:573, 643-661; DRV:1101; refs/import.md:33), not E-CLK-CONFIG-INVALID, exit 2.
Smallest true wording: move "a listed receipt that cannot be read" to the E-CLK-STATE-INVALID row.

**D-31 design:484 (S0 row, Stops).** Code: the intake reads can stop with E-CLK-RATE-LIMITED (DRV:332-336; errors.md:25 and JSON:156 list S0 for it) and `--ruling` with E-CLK-APPROVAL-REFUSED (DRV:1284). The row lists AUTH and READ but neither.
Smallest true wording: add both codes.

**D-32 design verb table rows 1067-1071.** `import` (1067) lists IMPORT-UNMATCHED, STATE-INVALID, RUN-LOCKED: also E-CLK-AUTH, E-CLK-RATE-LIMITED, E-CLK-READ (task reads, DRV:1141-1147), E-CLK-ITERATION-KEY (wait, DRV:1167), E-CLK-PREVIOUS-MISSING and E-CLK-PLAN-SHAPE (bare numbers, DRV:1154), E-CLK-CONFIG-*. `resume` (1068) lists RUN-NOT-FOUND, RUN-LOCKED, PLAN-NOT-READY: also E-CLK-CONFIG-INVALID, E-CLK-STATE-INVALID, E-CLK-WORKER-STALLED (DRV:2946, 3006, 3010). `read` (1069): also E-CLK-STATE-INVALID. `texts` (1071): also E-CLK-STATE-INVALID, E-CLK-PLAN-SHAPE, E-CLK-CONFIG-*.
Smallest true wording: add those codes to the cells.

**D-33 Stops sections that list only some stops of the verb: refs/read.md:32-39, refs/derive.md:31-35, refs/import.md:31-35, refs/preview.md (none), refs/texts.md.** Every `--run` verb can also stop with E-CLK-RUN-NOT-FOUND (DRV:814), E-CLK-CONFIG-MISSING/INVALID (config.lock.json), and E-CLK-WORKER-STALLED for a blocked run (DRV:823). read.md lists AUTH, RATE-LIMITED, READ, STATE-INVALID (PAGE-CAP above); the three generic ones are in none of the five files and SKILL.md:107-108 and :112 cover them only in part (S0 only for config, D-27). Confidence: arguable whether a per-verb ref must repeat generic stops; SKILL.md:112 states the blocked-run rule.
Smallest true wording: one sentence in each ref, or in SKILL.md `## Error handling`: "Every verb with `--run` can also stop with E-CLK-RUN-NOT-FOUND, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID and, in a blocked run, E-CLK-WORKER-STALLED".

**D-34 refs/import.md:33-35 (Stops).** Quoted list: STATE-INVALID, RUN-LOCKED, AUTH/RATE-LIMITED/READ. Code: `import` can also end in the wait E-CLK-ITERATION-KEY, exit 5, line status `wait` (DRV:1167 via ST:642), and in E-CLK-PREVIOUS-MISSING or E-CLK-PLAN-SHAPE from the handoff folder of a receipt with bare numbers (DRV:1152-1156, IN:740, 746-771). Confidence: ITERATION-KEY from `import` alone is rare (the index already holds the ids after intake); at intake step 10 it is common.
Smallest true wording: add "`E-CLK-ITERATION-KEY` (a wait), `E-CLK-PREVIOUS-MISSING`, `E-CLK-PLAN-SHAPE` (the handoff folder)".

**D-35 SKILL.md:110.** Quoted: "a `preview` that stops while it builds its parts writes none of its files". Code: the STATE-INVALID from the digest step (AP:82-107) is raised after `preview.json`, `changes.json`, `handmade.json` and the three owner files are already written (DRV:2845-2856); only a stop inside `previews.build` (DRV:2811) writes none. Confidence: depends on "builds its parts".
Smallest true wording: "a `preview` that stops before it writes anything (an input is missing or `texts.md` is not complete) writes none of its files".

**D-36 refs/texts.md:24-28 (`--check` paragraph).** Code: the end check of the planning driver stops the first `--check` at once with E-CLK-WORKER-STALLED and its cause for any cause but guard-not-run (DRV:2642-2643), also driver-missing, driver-failed, driver-timeout and bad-answer; the text says only foreign-change and install-changed stop at once and gives "First failure ... retry" without this case.
Smallest true wording: add "An end check that fails for any other cause stops at once with E-CLK-WORKER-STALLED and that cause; only a failed text check, no output and guard-not-run are given back once".

**D-37 design:816 (matrix row "A refused call (HTTP 4xx other than 401, 403, 429)" -> E-CLK-WRITE-FAILED).** Code: the same answer to a GET is E-CLK-READ (exit 3), or E-CLK-LIST (exit 2) for the S0 list read; E-CLK-WRITE-FAILED is for a write only and is never raised in this version. The row does not say "write"; row 821 covers GET failures.
Smallest true wording: "A refused write (HTTP 4xx other than 401, 403, 429)".

**D-38 design:804.** Quoted: "Every stop, wait and failed row ends as one of 32 codes". Code: an unexpected stop ends with `stop: null` and `reason=unexpected` (DRV:852-853, 981; design:837 says so), and the `awaiting-approval` wait carries no code (design:809 says so).
Smallest true wording: "Every stop, wait and failed row ends as one of 32 codes, except an exception no rule names (`reason=unexpected`) and the preview's own approval wait".

**D-39 design:1078 (`probe` read half row, in the verb table).** The built read half (DRV:600-630) ends with E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID, E-CLK-NO-TOKEN (exit 2), E-CLK-AUTH (4), E-CLK-RATE-LIMITED and E-CLK-READ (3) and never E-CLK-RUN-LOCKED. The row lists APPROVAL-REFUSED, AUTH, READ, RUN-LOCKED, WRITE-UNKNOWN, DELETE-REFUSED, which belong to the unbuilt write half and omit RATE-LIMITED, CONFIG-*, NO-TOKEN for the read half. Confidence: arguable (the row covers the whole of C-0).
Smallest true wording: split the cell into read half (the six above) and write half.

### Adjacent findings outside the exit and step scope (not counted; each is a sentence that misstates what a stop allows)

- design:808 (11.1 "Stop") "After the cause is fixed, --resume <run id> continues at the first unfinished or stale step": the next command is the start command, not resume, for install-changed, E-CLK-PAGE-CAP, E-CLK-PLAN-NOT-READY and every code outside RESUMABLE (DRV:652-660, 884-887, 2583); read.md:12 and SKILL.md:111-112 say so.
- design:1062 "(with code=<E-CLK code> when not ok)": the `finish` wait line (status `wait`) and the unexpected stop line carry no `code=` (DRV:1001, 3661).
- command file:36 reads as if `--resume` accepts the iteration-key ruling; only `intake` has `--ruling` (DRV:491-505).
- errors.md:26 / JSON:165 READ told "run resume when ClickUp answers again": at S0 the resume line prints `next=intake`, and refs/intake.md:25 says to start again.
