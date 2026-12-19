# T26 claim table (attempt 3)

One row per sentence of the eleven refs that holds a universal or limit word, a count, a list, or a file or field name. Columns: `ref:line` (the ref as it is now), `claim`, `proving driver line` (a line I read in this attempt), `verdict`.

Verdicts: `keep` (the sentence ships as written, resting on the cited line), `reword` (the first attempt-2 wording was changed to what the line proves), `pointer` (the fact is stated once in `refs/return-contract.md` and this ref only points to it), `drop` (no proving line, removed). Sentences that were reworded, pointed or dropped are named in the section "Changes against attempt 2" at the end.

Legend. `IC` = `scripts/iterclick.py`; `ST` = `scripts/lib/state.py`; `CA` = `scripts/lib/clickup_api.py`; `CF` = `scripts/lib/config.py`; `IN` = `scripts/lib/inputs.py`; `JO` = `scripts/lib/journal.py`; `RO` = `scripts/lib/rollover.py`; `PV` = `scripts/lib/preview.py`; `TX` = `scripts/lib/texts.py`; `GH` = `scripts/lib/gh_read.py`; `AP` = `scripts/lib/approvals.py`; `DS` = the design spec section 18 (`design-spec.md` lines 1338 and 1339); `EC` = `data/error-codes.json`.

## intake.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| intake.md:3 | `intake` takes the start flags and never `--run` | IC:491-499 (the `intake` parser has `--plan-run`, `--iteration`, `--previous`, `--config`, `--ruling` and the who flags, no `--run`); `--run` is added only to the six verbs at IC:509-518 | keep |
| intake.md:3 | a usage error prints usage and writes nothing | IC:3723-3725 (docstring), IC:3770-3775 (a `SystemExit` returns before `Context` is made at IC:3778) | keep |
| intake.md:5 | the start flags and their shape (absolute paths, `none`) | IC:491-497, IC:3726-3731 | keep |
| intake.md:9 | default path `~/.config/superclaude/iteration-clickup.json`; pointer schema `iteration-clickup-pointer/1`, the key `config_path`, an absolute path or one starting `~/`; one pointer level | CF:21-22, CF:147-159 (`set(obj) != {"schema","config_path"}`, `startswith("/")` or `"~/"`, a second pointer is refused) | keep |
| intake.md:9 | the run keeps a copy of the real file | IC:1254-1264 (`_team_copy` returns the target's bytes), IC:1440 (`config.lock.json`) | keep |
| intake.md:10 | no file or a pointer whose target is missing is `E-CLK-CONFIG-MISSING`; a broken rule is `E-CLK-CONFIG-INVALID` naming the key path, never the value | CF:1-10 (docstring), CF:119-138 (`_read`) | keep |
| intake.md:14 | the `escalations` of the `E-CLK-ITERATION-KEY` block hold the ruling line to send | IC:915-927 (`ruling` from `stop.detail`, the sentence ends "send the line: {ruling}"), ST:647-651 (`detail.ruling`) | keep |
| intake.md:16 | the ruling flags `--ruling`, `--source`, `--by`, `--channel chat\|relay`, `--at` | IC:498-499, IC:470-474 | keep |
| intake.md:18 | `--relayed-by` for a relay; without `--ruling` these flags are a usage error; with it `--source`, `--by`, `--channel` and `--at` are required | IC:3736-3751 (the four are required with `--ruling`; the five flags are refused without it) | keep |
| intake.md:19 | `--by` must be the team file's `approver`, else `E-CLK-APPROVAL-REFUSED` | IC:1279-1284 | keep |
| intake.md:20 | for an iteration with no key yet the ruling is recorded in the index with its quoted words and binds the key; a relay without `--relayed-by` or a key no iteration has is `E-CLK-APPROVAL-REFUSED` and nothing is recorded; an iteration that has a key keeps it and records nothing | ST:600-601 (a known id returns its key, nothing appended), ST:619-630 (`iteration-key` entry with `quoted`, `channel`, `relayed_by`, `by`, appended after the parse), ST:558-559, ST:572-575 (refusals before the append) | keep |
| intake.md:21 | no other ruling is built in this version | IC:491-526 (the nine run verbs and `probe`; none takes a ruling but `intake --ruling`), ST:84 (`RE_RULING` is the iteration-key form only), AP:5-6 (`parse` and `record` not built) | keep |
| intake.md:25 | the `ok` line prints `run=` and `key=` and no path | IC:1499 | keep |
| intake.md:25 | the folder is `<state root>/<key>/runs/<run id>` | ST:334 (`new_run`) | keep |
| intake.md:25 | `resume` printing `next=intake` means S0 did not finish | IC:2919 (S0 maps to `intake`), ST:457-486 (a required step with no entry, or an entry not ended, is the first unfinished; S0 holds no input hash because `_intake` adds no `ctx.inputs`, IC:1409-1499) | keep |
| intake.md:29 | before step 6 there is no run folder, so no run file is written | IC:1430-1439 (the folder is made at IC:1432), IC:974 (a step record needs `ctx.run_dir`) | keep |
| intake.md:31 | step 1 team file loads and validates | IC:1416 | keep |
| intake.md:32 | step 2 token set, value not read, else `E-CLK-NO-TOKEN` | IC:1418-1419, CA:55-57 | keep |
| intake.md:33 | step 3 agent file looked up in the project `.claude/agents/` first, then `~/.claude/agents/`; planning driver in `~/.claude/skills/` first, then the project `.claude/skills/`; else `E-CLK-NEEDS-PLAN-SKILL` | IC:1267-1276 (roots `(ctx.project_root, ctx.home)`), TX:573-590 (`roots` home first, then project) | keep |
| intake.md:34 | step 4 intake test: waves 0 to 12 ended (a `wave <n> not built in this version` line counts), approval row with the current plan hash, `facts.json` with this iteration's id, title and start | IN:37, IN:44-47, IN:433-449, IN:392-399, IN:411-430 | keep |
| intake.md:34 | the first failing condition is named in `E-CLK-PLAN-NOT-READY`; an unknown shape is `E-CLK-PLAN-SHAPE`; no end date is `E-CLK-NO-DUE-DATE` | IN:483-490, IC:1424-1425 | keep |
| intake.md:35 | step 5 state root exists, is writable, sits in no git checkout, else `E-CLK-STATE-INVALID` | ST:184-205 | keep |
| intake.md:35 | the key is looked up or assigned; a ruling given with the start applies here; a held `writer.lock` is `E-CLK-RUN-LOCKED` | IC:1429-1431, ST:228-248 | keep |
| intake.md:35 | a key or dates of another iteration are the wait `E-CLK-ITERATION-KEY` and no run folder is made | ST:638-652 (raised inside `iteration_key`), IC:1430-1432 (before `new_run`) | keep |
| intake.md:36 | step 6 makes `state.json`, the `record.md` stub, `run.lock`, `config.lock.json` and `facts.json` | ST:324-366 (`state.json`, `record.md`), IC:1439 and IC:740-751 (`run.lock`), IC:1440, IC:1458 | keep |
| intake.md:36 | the verbs with `--run` read the copy of the team file | IC:1197, 1636, 2180, 2436, 2778, 3583 (each `team_config.load(run_dir / "config.lock.json")`) | keep |
| intake.md:37 | step 7 the token's user must be the `writer`, else `E-CLK-WRITER`; `E-CLK-AUTH` when ClickUp refuses the token | IC:1462-1466, IC:331-333 | keep |
| intake.md:38 | step 8 the list reads, sits in `folder_id`, holds the `status_open` and `status_closed` words (`E-CLK-LIST`; a missing word `E-CLK-CONFIG-INVALID` naming the key) | IC:1309-1337 | keep |
| intake.md:38 | the roster reads; the approver is the plan's approver and each person with a task has a `people` entry on the roster, else `E-CLK-CONFIG-INVALID` naming the key path | IC:1340-1351, IC:1468-1471 | keep |
| intake.md:38 | a due time the zone skips or repeats is `E-CLK-CONFIG-INVALID` naming `due_local_time` | IC:1217-1240 | keep |
| intake.md:38 | another failed read is `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ` | IC:331-336, IC:799-803 | keep |
| intake.md:39 | step 9 `inputs/plan-projection.json` | IC:1488 | keep |
| intake.md:40 | step 10 each receipt not yet imported is imported | IC:1492-1493 | keep |
| intake.md:41 | step 11 the `--previous` folder, else the index entry with the latest end date before this start; `none` records none | ST:672-711 | keep |
| intake.md:41 | a named folder no record names, or a previous iteration with no `mapping.json` or no handoff folder on record, is `E-CLK-PREVIOUS-MISSING` | ST:690-694, ST:658-664, IC:1387-1393 | keep |
| intake.md:41 | with no flag and no earlier entry the line says `previous=not-named` and part 4 holds the sentence with both commands | IC:1368-1383, IC:1499, PV:784-785 | keep |
| intake.md:42 | step 12 `inputs/previous-projection.json` | IC:1497 | keep |
| intake.md:44 | the `ok` line fields and the values of `previous` | IC:1499, ST:679, ST:695, ST:702, IC:1377-1379 | keep |

## import.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| import.md:3 | `intake` runs this step itself, as its step 10 | IC:1492-1493 | keep |
| import.md:5 | `import` reads the run's `config.lock.json`, so a later team file entry is imported by a new start | IC:1196-1198 | keep |
| import.md:5 | the `ok` line fields `imported`, `skipped`, `unmatched=0` | IC:1189, IC:1211 | keep |
| import.md:9 | a receipt is a JSON file with a `created` list | IN:650-658 | keep |
| import.md:9 | an entry gives `path`, `iteration_id`, `title`, `start`, `end`, `handoff` and optionally `default_repo` | CF:278-301 | keep |
| import.md:13 | an id with an `imported` event of the file hash is skipped, so a repeat or a half-done run writes no event twice | JO:1192-1194, JO:1203-1228, JO:1256-1260 | keep |
| import.md:13 | the import counts as recorded only when every listed id has its event | IC:1108-1125 | keep |
| import.md:14 | the tasks of an entry with work left are read once; the live name and description digests are kept in the event | JO:1230, JO:1107-1117, JO:1152-1153 | keep |
| import.md:15 | one `imported` event per item; the mapping is rebuilt with origin `imported` | JO:1256-1273, JO:1284, JO:487-521 | keep |
| import.md:16 | a task read as not found or refused is journaled `missing` or `inaccessible` after its event; the import goes on | JO:1193-1194, JO:1275-1283, IC:1141-1147 | keep |
| import.md:17 | items are joined by ClickUp id and issue set, never by name; a person is matched through planning names and `aliases`, then checked against live assignee ids | JO:1026-1030 (docstring "Names are never compared"), JO:986-1001, IC:1083-1092 | keep |
| import.md:21 | own iteration: each receipt subtask holds exactly the issue set of one wanted task with the same person; each receipt parent is the parent of such tasks of one wanted feature; otherwise no event is written and the stop is `E-CLK-IMPORT-UNMATCHED` | JO:1026-1086, JO:1243-1253 (raised before the append at JO:1260) | keep |
| import.md:25 | earlier iteration: `legacy-parent` (type story) and `legacy-task` (subtask), keyed `["legacy", <id>]`; an unmatched person stays null | JO:1089-1104, JO:1188-1189 | keep |
| import.md:25 | the iteration joins the index and its key can meet `E-CLK-ITERATION-KEY` | IC:1167, ST:603-629, ST:638-652 | keep |
| import.md:29 | a bare number gets a repository from `default_repo` only when the handoff folder holds an unprefixed story file of that number | JO:1004-1023 | keep |
| import.md:29 | the event records `repo_sources` (issue to `default-repo`) and `unresolved_issues` | JO:1160-1163, JO:1021-1022, JO:1016-1017 | keep |
| import.md:33 | `E-CLK-STATE-INVALID` for a receipt that cannot be read as JSON, lists no item, or has an unknown item shape | IN:572-573, IN:650-661, IC:1100-1103 | keep |
| import.md:34 | a held lock is `E-CLK-RUN-LOCKED` | ST:228-248, IC:1210 | pointer |
| import.md:35 | a read that fails other than as not found or refused stops the verb before any event of that receipt is written | IC:1141-1147 (re-raised), JO:1230 (reads) before JO:1260 (first append) | keep |

## read.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| read.md:3 | `read` writes `live/github-<n>.json` and `live/clickup-<n>.json` | IC:1654-1670 | keep |
| read.md:7 | the scope is the target list then every list a mapping names (the journal's lists when the mapping is not rebuilt); it comes from the records and is not typed | IC:1511-1523, IC:509-518 (`read` takes only `--run`) | keep |
| read.md:11 | pages from the first, with subtasks, markdown descriptions and closed tasks; the listing ends at `last_page` true or an empty page when the flag is absent; a short page without the flag is not the end; a task listed twice counts once | CA:285-307, IC:1578-1582 (`rows.setdefault`) | keep |
| read.md:12 | reaching `max_pages` first is `E-CLK-PAGE-CAP` and no `live/` file is written | IC:1576-1577, IC:1647 (listing) before IC:1654-1670 (first write) | keep |
| read.md:12 | nothing is planned from a listing that did not end | IC:1701-1715 (`derive` needs a generation with both files) | keep |
| read.md:12 | a resume needs the team file the run started with | IC:2940-2946 | keep |
| read.md:16 | a task is closed by `status.type` `closed` or `done`, or `date_closed`; the status word and the listing do not decide | RO:76-88, RO:31 | keep |
| read.md:20 | each id a mapping or journal holds that the listing did not show is read by id; not found is `missing`, refused is `inaccessible`; neither stops the verb | IC:1585-1599, JO:629-636 | keep |
| read.md:22 | a row keeps the SHA-256 of the description and the issue links, not the text | IC:1551-1568 (no description field in the row) | keep |
| read.md:26 | each story with a repository of the plan and the previous iteration is read once; the helper tries three times, one and two seconds apart; a bare number is not read; a failed read is `failed`, not a stop | IC:1602-1620, IC:1650-1652, GH:10-11, GH:23-24 | keep |
| read.md:26 | `derive` then gives the story `unknown` | RO:204-211 (a github answer with no `state` gives rule 3), IC:1620 | keep |
| read.md:30 | files are written whole, `<n>` the next free number, an earlier generation stays; `derive` reads the highest generation that has both files | IC:1623-1626, IC:1654-1669, IC:1701-1715 | keep |
| read.md:30 | when S0 has finished `resume --refresh` marks S1 and the later steps unfinished so `read` runs again and writes a new generation | IC:3015-3026 | keep |
| read.md:34 | `E-CLK-AUTH`: ClickUp refused the token | CA:214-215, CA:316-322, IC:331-333 | keep |
| read.md:35 | `E-CLK-RATE-LIMITED`: 429, the helper's wait and one retry did not get past it; the line carries `retry_after` | CA:216-221, CA:253, IC:334-335, IC:801-802 | keep |
| read.md:36 | `E-CLK-READ`: a network failure, an HTTP error or an answer that is not JSON | CA:195, CA:202, CA:222-224, IC:336 | keep |
| read.md:37 | `E-CLK-STATE-INVALID`: a run file or the state root `read` needs is missing or unreadable | IC:1072-1080, IC:1637-1638, IC:1644 | keep |
| read.md:39 | on a stop no `live/` file is written; the rest is in the owner ref | IC:1647-1670 | pointer |
| read.md:41 | the `ok` line fields | IC:1672-1680 | keep |

## derive.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| derive.md:3 | `derive` needs a complete read generation, else `E-CLK-STATE-INVALID` | IC:1701-1715, IC:2190 | keep |
| derive.md:7 | the plan's shape is checked first, before `desired.json` is written | IC:2193 (`_check_plan`) before IC:2246 (`_put_json`) | keep |
| derive.md:7 | the feature items are the features that hold a story; one task item per feature and person pair; the task items' issues equal the plan's stories; each issue is on one task | IC:1773-1806 (docstring IC:1774-1777; checks IC:1781-1785, IC:1798-1806) | keep |
| derive.md:7 | a person with a task and no `people` entry is `E-CLK-CONFIG-INVALID` naming the key path | IC:1791-1797 | keep |
| derive.md:8 | an item carries name, status, priority, tags, department, due date, assignee, stories and the recovery line | IC:1846-1865 (`name`, `fields.status`, `priority`, `tags`, `department`, `due_ms`, `assignees`, `issues`, `fixed.recovery_line`), IC:1885, 1901 (`stories`) | keep |
| derive.md:8 | the item key is `["feature", id]` or `["task", feature id, person id]` | IC:1876, IC:1893 | keep |
| derive.md:9 | an item whose kind of write (create or update) `writes` switches off is not planned | IC:1993-2002 | keep |
| derive.md:10 | `derive` does not decide create against unchanged; `preview` does | IC:2176-2178, IC:1996-1998 | keep |
| derive.md:14 | the reconcile looks at each item of every iteration under the state root whose last event shows a create sent and not settled | JO:902-954, JO:717-739 | keep |
| derive.md:14 | a held `writer.lock` is `E-CLK-RUN-LOCKED` | IC:2206, ST:228-248 | pointer |
| derive.md:16 | exactly one task with the recovery line: adopted and read back by id | JO:910-912 | keep |
| derive.md:17 | two or more: `E-CLK-AMBIGUOUS` | JO:912-913, IC:2044-2056 | keep |
| derive.md:18 | none: the item stays `unknown`; part 4 says so | JO:913-914, PV:835-844 | keep |
| derive.md:20 | the reconcile can append events and rebuild a mapping | JO:910-916, JO:955-956 | keep |
| derive.md:24 | an unmapped match: id in no journal or mapping, no item's `duplicates`, no imported receipt; carries a recovery line with the team slug or has the exact planned name under its planned parent | JO:675-709 | keep |
| derive.md:24 | a finding in part 4, never a stop of `derive` | IC:2044-2082 (`_findings`), IC:1695, 2076, 3642 (the only uses of the name; none raises it), PV:794-799 | keep |
| derive.md:24 | while any finding is open `no_push` is true and the preview gives no push code | IC:2228, PV:561, PV:1064-1076 | keep |
| derive.md:24 | the person adds the receipt to `receipt_imports` and starts a new run; an `adopt` answer cannot be recorded | PV:797-799 (the finding's text), IC:491-526 (no verb takes it), ST:714 (rulings: read side only), AP:5-6 | keep |
| derive.md:28 | in a `--plan-run` start `E-CLK-AMBIGUOUS` is a finding in part 4 with no push code | IC:2220-2221 (the wait only when `ctx.form != "plan-run"`), IC:2228, PV:789-793 | keep |
| derive.md:29 | under `--resume` it is a wait: `ITERCLICK derive wait code=E-CLK-AMBIGUOUS items=<n>`; the escalations name the tasks and say to answer with `adopt`; the session sends the block's `next` | IC:2163-2170, IC:972 (`code=`), IC:652-660 and IC:884-887 (`next` is the resume command) | keep |
| derive.md:29 | this version cannot record the `adopt` answer | IC:491-526, ST:714 | keep |
| derive.md:33 | `E-CLK-STATE-INVALID` when an iteration's journal or mapping cannot be read | JO:345-360, JO:527-538 | keep |
| derive.md:34 | `E-CLK-PREVIOUS-MISSING` when the previous iteration has no `mapping.json` | IC:2029-2041 | keep |
| derive.md:35 | a read-back by id that fails other than as not found or refused is `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ` | IC:1939-1945, IC:331-336 | keep |
| derive.md:39 | `derive` writes `desired.json` (items, reconcile results, findings, `no_push`), `rollover.json` and `handmade.json` | IC:2229-2249 | keep |
| derive.md:39 | what a verb leaves besides its own files is in the owner ref | IC:974, IC:1008-1011 | pointer |
| derive.md:41 | the `ok` line fields | IC:2250-2259 | keep |
| derive.md:43 | `issues` is the number of the plan's stories | IC:2240, IC:2253 | keep |

## texts.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| texts.md:3 | one worker writes two fields for each item into one stub | TX:213-234 (two fill markers per item, one stub) | keep |
| texts.md:3 | neither `texts` verb makes a ClickUp request, and neither starts the worker | IC:2685-2689 (docstring); no `ctx.client()` in IC:2273-2689 (the only calls are IC:1139, 1461, 1646, 1937, 3143, 3337); TX:668-677 ("starts no worker") | keep |
| texts.md:5 | UNVERIFIED: the real worker verb takes a wave number and works only inside a planning run, so it does not take the listed arguments; tested against a stand-in | TX:13-17 | keep |
| texts.md:9 | `--prepare` needs `desired.json` | IC:2438, IC:2311-2325 | keep |
| texts.md:11 | the prompt `prompts/clickup-text.md` holds the stub path, the input files, the rules (from `data/jargon.json`) and every issue title inside a data block | IC:2466-2477, IC:2428-2431, TX:509-522 (`rules_text` from `data/jargon.json`), TX:530-539 (`data_block`: every issue title inside one delimited block) | keep |
| texts.md:11 | an `@@` left in the filled prompt stops with cause `prompt-marker` and starts no worker | IC:2479-2482 | keep |
| texts.md:12 | the stub: first line `Status: incomplete`, one block per item with its key, a comment line with its name and two fill markers; `texts-stub.md` is its byte copy | templates/texts.md:1, TX:213-234, IC:2484 | keep |
| texts.md:14 | the planning driver is found through `planning_scripts` in `~/.claude/skills/` first, then the project `.claude/skills/` | TX:573-590 | keep |
| texts.md:14 | the child process argument list | TX:555-562, TX:600-639, TX:683 | keep |
| texts.md:14 | the inputs are `desired.json` and the `handoff/features/<feature id>.md` files that exist | IC:2328-2347, IC:2464-2465 | keep |
| texts.md:14 | the driver prints `ok` or a short cause word; a cause word, any other answer, a missing or failing driver or a timeout stops with `E-CLK-WORKER-STALLED` and a `cause=` | TX:565-570, TX:642-654, TX:680-699, IC:2513-2514 | keep |
| texts.md:16 | `ITERCLICK texts ok agent=<name>`; the step has not ended | IC:2495, IC:2535 | keep |
| texts.md:20 | one worker, exactly the `agent=` name; the spawn prompt names the first file `prompts/clickup-text.md` (`-r2` for the replacement) | IC:2277, IC:2466, IC:2535; the rule is SKILL.md:23 | keep |
| texts.md:24 | `--check` runs the driver's end check `worker --step S3 --end-check --caller-run <run folder>` | TX:608-609 | keep |
| texts.md:24 | it compares the run folder (outside `guard/` and the bookkeeping files) and the iteration's records with what `--prepare` saw; a change is `E-CLK-WORKER-STALLED` cause `foreign-change`; the files are named in `record.md` | IC:2279-2282, IC:2362-2380, IC:2630-2639 | keep |
| texts.md:24 | cause `install-changed` blocks the run; every later verb of that run refuses it; start a new run | IC:2628-2629, IC:2578-2584, IC:823, IC:3006, IC:3138, IC:3582 (`refuse_if_blocked`), IC:826-834 | keep |
| texts.md:24 | six rules: `stub-changed`, `form`, `jargon`, `links`, `counts`, `names` | TX:263-270 | keep |
| texts.md:26 | pass line; the first line becomes `Status: complete`; S3 ends | IC:2677-2682 | keep |
| texts.md:27 | first failure: `result=retry failing=<n>`, with `cause=no-output` or `cause=guard-not-run` when that was the reason | IC:2573-2575, IC:2660-2674, IC:2284-2288 | keep |
| texts.md:28 | the replacement job fails with `E-CLK-TEXT-CHECK` (item and rule) or `E-CLK-WORKER-STALLED` (cause); both continue with the block's `next` | IC:2550-2559, IC:652-660, IC:884-887 | keep |
| texts.md:32 | `--prepare --retry` writes `prompts/clickup-text-r2.md` listing each failing block and rule, puts the fill markers back in the failing blocks (in every block after `guard-not-run`), runs the driver for worker id `clickup-text-2` | IC:2444-2463, IC:2466, IC:2496, TX:542-548, IC:2666, IC:2674, IC:2277-2278 | keep |
| texts.md:34 | a run resumed at S3 starts again at `texts --prepare` | IC:3032-3033 | keep |
| texts.md:34 | after `preview` the files `preview.md`, `preview.json`, `changes.json`, `rollover.md`, `handmade.md` are new in the run folder and `texts --check` would read them as foreign changes | IC:2279-2282, IC:2362-2380, IC:2608-2639, IC:2840-2872 | keep |

## rollover.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| rollover.md:3 | the review is a pure function of the files `derive` read; no model judges an outcome | RO:1-6 (docstring), IC:2204 (the rulings file is one of `derive`'s inputs) | keep |
| rollover.md:3 | `derive` writes `rollover.json`; `preview` writes `rollover.md` and `changes.json` | IC:2247, IC:2840-2872 | keep |
| rollover.md:7 | the union: every issue of every item of the previous mapping, every story of `stories.json`, every story file in `stories/` that `stories.json` omits (with a warning), every story of the new plan | RO:423-429, IN:722-819 (rows IN:755-785, omitted files IN:786-796, warnings IN:812) | keep |
| rollover.md:7 | each story gets one outcome, `unclear` or `unknown`, and the rule that fired | RO:397-401, RO:471-480, RO:511-513 | keep |
| rollover.md:11 | evidence: a ruling, live GitHub (state, state reason, repository), the new plan, the old mapping; this version records no ruling | RO:192-233, GH:96-116, ST:714-725 and a search of `scripts/` for writes of `rulings.tsv` (none; reads only at IC:2204, IC:2377, ST:726, JO:906) | keep |
| rollover.md:15 | rule 1: a `handled` ruling names it | RO:200-201 | keep |
| rollover.md:16 | rule 2: a `decided` ruling and GitHub closed with no usable reason | RO:207-208, RO:38 | keep |
| rollover.md:17 | rule 3: the read failed or a bare number has no repository: `unknown` | RO:209-211 | keep |
| rollover.md:18 | rule 4: returned under another repository: `handled-elsewhere`, how `moved` | RO:212-214, RO:484-485 | keep |
| rollover.md:19 | rule 5: closed as a duplicate | RO:216-217, RO:486-487 | keep |
| rollover.md:20 | rules 6 and 7: completed is `done`, not planned is `cancelled` | RO:218-221 | keep |
| rollover.md:21 | rule 8: closed with no reason or another one is `unclear`, until a `decided` ruling | RO:222, RO:207-208 | keep |
| rollover.md:22 | rules 9 and 10: open in both plans, same person `rolled-over-unchanged`, another person `rolled-over-reassigned` | RO:223-228 | keep |
| rollover.md:23 | rules 11 and 12: open only in the new plan `newly-planned`, only in the previous plan `dropped` | RO:229-232 | keep |
| rollover.md:13 | the first rule that fits wins | RO:192-193 (docstring), RO:200-233 (returns in order) | keep |
| rollover.md:25 | UNVERIFIED: whether GitHub reports a transfer or a duplicate close in the form the rules read; the helper's tests use a fake runner | GH:12-13, RO:212-217 | keep |
| rollover.md:27 | a planned story GitHub shows closed gets its outcome from GitHub, and part 1 notes the plan is stale for it | RO:215-222 (closed rules come before the plan rules), RO:565-570 (`closed_planned`), PV:695-702 | keep |
| rollover.md:33 | all stories have an outcome: `close`; the comment has one line per story that has an outcome line, then "Time logged on this task stays here.", then `Sync record: <iteration key> close <task id>` | RO:327-345, PV:175-200, PV:210-217, templates/build/close-comment.md | keep |
| rollover.md:34 | any story `unclear` or `unknown`, or a `keep` ruling: `leave` | RO:323-324, RO:330-332 | keep |
| rollover.md:35 | already closed live: `comment`, with the line `Sync record: <iteration key> comment <task id>` and no status line | RO:281-287, RO:333-334, PV:444-467 (`new` is empty for a `comment` row) | keep |
| rollover.md:36 | a parent closes after its tasks only when every subtask read by id is closed or being closed by the review; else `leave` (also when its subtasks were not read); its comment gives the count and the new tasks | RO:290-308, RO:550-551, PV:498-536, PV:220-237 | keep |
| rollover.md:37 | a task a mapping lists as made twice and not yet closed: `close-duplicate`, a comment naming the task that tracks the work, then the closed status | PV:473-497, IC:2830-2835 | keep |
| rollover.md:39 | `reassign` is not offered in this version; a `reassign` ruling is not applied and the item is left | IC:2129 (`reassign_allowed=False`), RO:335-340 | keep |
| rollover.md:43 | `changes.json` lists updates, old tasks, tasks made twice, then parents; a comment naming a new task's link depends on that task's create row | PV:406, PV:411-536, PV:537-551 | keep |
| rollover.md:43 | nothing in this version sends the changes (the rows are a report) | IC:727-732 and CA:161-163 (the owner row in `return-contract.md`) | pointer |

## handmade.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| handmade.md:3 | `derive` lists the hand-made tasks into `handmade.json`; `preview` writes `handmade.md` and adds each offer's comment to `handmade.json` | IC:2248, IC:2840-2847, PV:599-634 | keep |
| handmade.md:7 | a task of the search scope is hand-made when all three conditions hold | RO:714-768 (scope filter RO:755-758) | keep |
| handmade.md:9 | its id is in no mapping or journal of any iteration (a task made twice counts as mapped) | RO:734, RO:755, JO:629-636 (`_mapped_ids` includes a duplicate's id) | keep |
| handmade.md:10 | its id is in no imported receipt | RO:734, IC:2195, IC:2226 | keep |
| handmade.md:11 | a task with a recovery line of this team is an unmapped match, not hand-made | RO:759-768, RO:622-627 | keep |
| handmade.md:15 | the first reason that fits, in the order `parent`, `link`, `assignee` | RO:583, RO:771-778 | keep |
| handmade.md:17 | `parent`: under a mapped id at any depth the listing shows | RO:675-684 | keep |
| handmade.md:18 | `link`: the description or a custom field value links a story of either plan, the address not followed by a digit; the name is not read | RO:654-672, IC:2140-2144 | keep |
| handmade.md:19 | `assignee`: open (the closed rule) and an assignee is a person of the team file or read live on an old item of the previous iteration | RO:775-776, RO:741-750, IC:2136-2139 | keep |
| handmade.md:21 | every other hand-made task is listed by name and link, none reduced to a count | RO:802-810, PV:1036, templates/build/handmade.md | keep |
| handmade.md:25 | a row keeps the SHA-256 of the description, not the text | RO:789-791, IC:2158-2159 | keep |
| handmade.md:25 | `handmade.md` is headed with the name of the ClickUp user whose view the run has; the preview states the run sees only what that user can see | PV:1041, templates/build/handmade.md:1, PV:660 | keep |
| handmade.md:29 | only a related task has offers `close` and `comment`, each with an id `h-<nn>`; no other action is offered | RO:579-582, RO:795-800 | keep |
| handmade.md:31 | the comment: one line per linked story with an outcome line; else one fixed sentence (`close` or `comment`); then "Time logged on this task stays here."; then `Sync record: <iteration key> <close\|comment> <task id>` | PV:610-628, PV:210-217, PV:175-200, templates/build/close-comment.md | keep |
| handmade.md:35 | the offers are a report; approvals are not built; an open hand-made task under an old parent keeps that parent at `leave` | templates/build/handmade.md (approval-lines text), IC:2107-2112, RO:297-307 | keep |
| handmade.md:35 | S8 is not built in this version | IC:2920 (`_NOT_BUILT`), IC:2919 | keep |

## preview.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| preview.md:3 | `preview` makes no request to ClickUp or GitHub | IC:2774-2894 (no `ctx.client()` and no `runner`; docstring IC:2776), IC:2692-2694 | keep |
| preview.md:5 | it reads `desired.json`, `rollover.json`, `handmade.json`, the snapshot `desired.json` names and a `texts.md` whose first line is `Status: complete` | IC:2777-2788, IC:2789-2798, PV:112-125 | keep |
| preview.md:5 | a missing or unreadable input, or an incomplete `texts.md`, is `E-CLK-STATE-INVALID`, and no file below is written | IC:1072-1080, PV:77-78, PV:117-125 (all before the first write at IC:2847) | keep |
| preview.md:9 | `preview.md` has five parts and one approval-lines block | templates/build/preview.md (Part 0 to Part 4, one block), PV:880-896 | keep |
| preview.md:10 | `rollover.md` holds the review of the stories, the old items with action and comment, the changes to items of this iteration, the tasks made twice and one block | templates/build/rollover.md, PV:982-995 | keep |
| preview.md:11 | `handmade.md` holds the related tasks with offers, then the others, and one block | PV:998-1049, templates/build/handmade.md | keep |
| preview.md:12 | `preview.json`: one create row `p-<nn>` for each item to create, with the whole body; a task row requires its feature row | PV:376-396 (rows `p-%02d`, `requires`), PV:146-161 | keep |
| preview.md:13 | `changes.json`: one row `r-<nn>` for each `update-text`, `close`, `comment` and `close-duplicate` change, with `seen` and the comment | PV:419-431, PV:456-471, PV:485-496, PV:537-538, PV:552-555 | keep |
| preview.md:14 | `handmade.json`: derive's file with the full comment added to each offer | IC:2840-2847, PV:599-634 | keep |
| preview.md:18 | part 0: target list, whether it is the previous iteration's list, dates, state folder, whose view, what the "Sync reference" line is for | PV:638-663 | keep |
| preview.md:19 | part 1: items to create with text; those unchanged; planned issues already closed on GitHub; a note when no push code is offered | PV:685-724 | keep |
| preview.md:20 | part 2: rollover counts and one line per change | PV:727-750 | keep |
| preview.md:21 | part 3: the related hand-made tasks and offered ids | PV:762-776 | keep |
| preview.md:22 | part 4: findings (for example the kinds listed), then the reads still UNVERIFIED, not yet checked against live ClickUp | PV:779-877, PV:861-865, IC:2735-2752 | keep |
| preview.md:26 | each of the three files ends with its block | IC:2714-2718, IC:2867-2872 | keep |
| preview.md:26 | a code is 12 lower-case hex characters and appears only inside the block | IC:2865 (`[:12]` of a SHA-256 hex digest), ST:835, IC:2871 (`check_codes_only_in_block`) | keep |
| preview.md:26 | the block lines `push: <code> (not usable yet)`, `push: no code, because a finding in part 4 is open`, `<part>: nothing to approve` | PV:1064-1076 | keep |
| preview.md:26 | `preview.md` holds the push, rollover and hand-made lines; `rollover.md` the rollover line; `handmade.md` the hand-made line | IC:2714-2718 | keep |
| preview.md:26 | the codes are also kept in `state.json`, where the result block reads them | IC:2873-2878, IC:896-899 | keep |
| preview.md:26 | a code is a digest of the files it binds, so a change to one gives a new code | AP:8-14, AP:27-33, IC:2854-2865 | keep |
| preview.md:28 | the `ok` line fields | IC:2884-2894 | keep |
| preview.md:32 | a `texts --check` now would read S4's files as foreign changes; a stale S3 restarts at `texts --prepare`; the next verb is `finish` | IC:2280-2282, IC:2362-2380, IC:3001-3002, IC:3029, IC:2919 | keep |

## approve.md and apply.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| approve.md:1 | the step is not built in this version | IC:2920 (`_NOT_BUILT`), IC:674-683 and the nine `@register` lines (no approve verb) | keep |
| approve.md:3 | C-2 builds the push approval line and the `adopt` and `recreate` rulings; C-3 builds the rollover and hand-made approval lines and the `handled`, `decided`, `keep` and `reassign` rulings | DS (design-spec.md:1338-1339) | keep |
| approve.md:7 | an approval line or a ruling other than the iteration-key one is answered with the one sentence; no verb is run for it | the sentence is the router's (SKILL.md:31); IC:491-526 (no verb takes it) | keep |
| approve.md:8 | the iteration-key ruling is answered by running `intake` again | IC:1429-1431, IC:3736-3751 | keep |
| approve.md:9 | the codes in the preview blocks say "not usable yet" | PV:1071 | keep |
| approve.md:10 | no verb of this version takes an approval line | IC:491-526, IC:3723-3753 | keep |
| approve.md:12 | code `E-CLK-APPROVAL-REFUSED` belongs to S5 (not built); `intake` raises it for a refused iteration-key ruling | EC (steps `S5`, `C-0 probe write half`, `C-0 probe-delete line`), IC:1284, ST:551-575 | keep |
| apply.md:1 | S6 to S8 are not built in this version | IC:2920, IC:674-683 | keep |
| apply.md:3 | C-2 builds S6; C-3 builds S7 and S8 | DS (design-spec.md:1338-1339) | keep |
| apply.md:7 | the driver has no `apply` verb; after `preview` a run goes to `finish` | IC:491-526 (parser), the nine `@register` lines, IC:2918-2919, IC:3001-3002 | keep |
| apply.md:8 | a request to change ClickUp is answered with the one sentence; no verb is run for it | the sentence is the router's (SKILL.md:31); IC:727-732 and CA:161-163 (the owner row) | pointer |
| apply.md:10 | `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT` are codes of S6 to S8; `E-CLK-UNMAPPED-MATCH` is a finding of S2 here and the data file lists S6 for it too | EC (steps `S6 to S8`; `S2`, `S6`), IC:2044-2082 | keep |

## return-contract.md

| ref:line | claim | proving driver line | verdict |
|---|---|---|---|
| return-contract.md:3 | what a verb leaves behind besides its own named files is said here; the other refs point here | structure of the refs (derive.md:39, import.md:34, read.md:39, intake.md:29, handmade.md:35, rollover.md:43 point here) | keep |
| return-contract.md:7 | a step record (a `record.md` line and the `state.json` entry) once a run folder is attached and the verb is not `status`, which is read only | IC:974-1000, IC:650 | keep |
| return-contract.md:7 | a verb that cannot take `run.lock` is not attached and writes nothing in that run; a held lock is `E-CLK-RUN-LOCKED` | IC:748-749, IC:2956-2958, ST:228-248 | keep |
| return-contract.md:7 | `intake` makes its run folder at step 6, so an earlier stop records nothing in a run folder | IC:1430-1439, IC:974 | keep |
| return-contract.md:8 | `result.md` at a stop or wait and when `finish` ends ok, only with a run folder attached, never for `status` | IC:1003, IC:1008-1009 (`ctx.run_dir is not None and ctx.verb not in READ_ONLY`), IC:646, IC:650 | keep |
| return-contract.md:9 | the contract file on a `--plan-run` start, at a stop or wait and at `finish`, also before the run folder exists | IC:1010-1011 (`ctx.form == "plan-run" and (status != "ok" or ctx.verb == "finish")`), IC:709 (`intake` has form `plan-run` from the start), IC:934-947 | keep |
| return-contract.md:9 | skipped when the planning folder is missing or cannot be written | IC:936-938, IC:948-951, ST:771-791 | keep |
| return-contract.md:9 | `resume` and `status` take forms that never write it | IC:2902-2904, IC:2958 (`take_lock(run_dir, ctx.verb)`), IC:2973 | keep |
| return-contract.md:10 | `run.lock` is released at a stop and after `finish` or `status` | IC:954-963, IC:646-648 | keep |
| return-contract.md:10 | `writer.lock` is held for one step and released after it, also after a failure; a lock that exists is `E-CLK-RUN-LOCKED` | ST:265-273, ST:228-248 | keep |
| return-contract.md:11 | the ClickUp client of the run verbs has no write entry, so it can only read | IC:727-732 (`Context.client` builds `Client` and never calls `allow`), CA:131, CA:161-163 (a write must be in `_allowed`); every call goes through `ctx.client()` at IC:1139, 1461, 1646, 1937, 3143, 3337; no `.allow(` call anywhere in `scripts/` | keep |
| return-contract.md:15 | `finish` takes one fresh listing; a listing stopped by the page cap is a note in `result.md`, not a stop | IC:3328-3339, IC:3335, IC:3683-3691, IC:3009 | keep |
| return-contract.md:15 | it writes `receipt.json`, sets the first line of `record.md`, runs the planning driver's cleanup form once | IC:3635, IC:3538-3547, IC:3681, IC:3269-3285, IC:3707-3710 | keep |
| return-contract.md:17 | a task made twice is `E-CLK-DUPLICATE-FOUND`, a finding; the outcome is `partial`; the person closes it by hand with a comment and does not delete it | IC:3250, IC:3658-3659, IC:3555-3558 | keep |
| return-contract.md:18 | `result.md` and the record line name the path of `receipt.json` | IC:3704-3706, IC:3711 | keep |
| return-contract.md:19 | the `finish` line fields and `ok` or `wait` | IC:3712-3720, IC:3659-3663 | keep |
| return-contract.md:23 | `resume` finds the run under the state root; the team file must be the run's own; `E-CLK-CONFIG-INVALID`, `E-CLK-RUN-NOT-FOUND` | IC:2926-2947 | keep |
| return-contract.md:23 | a held lock is `E-CLK-RUN-LOCKED`; `--take-over` with the person's quoted words moves it | IC:2950-2978, IC:3739-3744 | keep |
| return-contract.md:23 | a changed planning plan is `E-CLK-PLAN-NOT-READY` | IC:3008-3014 | keep |
| return-contract.md:23 | it marks the first unfinished or stale step and the later recorded ones unfinished, and makes no request | IC:3015-3026 (marks), IC:2993-3037 (no `ctx.client()`) | keep |
| return-contract.md:23 | the `resume` line fields; `mode=prepare` when `next=texts` | IC:3027-3037 | keep |
| return-contract.md:25 | `status` writes one new `status/<stamp>.md` and prints the block; no GitHub call; records no step; besides `run.lock` writes no other file | IC:3131-3236 (reads via `ctx.client()` IC:3143; one `_put` IC:3230), IC:974, IC:1008, IC:1010 (`READ_ONLY`; form `status`) | keep |
| return-contract.md:29 | a stop or wait, and `finish` and `status` when they end well, print one block last; a usage error prints none | IC:1003-1005, IC:646, IC:3770-3775 | keep |
| return-contract.md:29 | the root key and the ten keys | templates/build/result.md, ST:816-827 (`MARKERS`), IC:662-671 | keep |
| return-contract.md:31 | `step` is the last step recorded as ended; `preview` is the absolute path of `preview.md` or null; `codes` are 12 hex or null | IC:893-904, ST:880-884, ST:894-896 | keep |
| return-contract.md:31 | nine counts; `reassign` and `leave` stay 0 | ST:804-814, ST:882-885, IC:3087-3107, IC:3667-3668 | keep |
| return-contract.md:33 | `outcome` words; `skipped` for `E-CLK-NO-TOKEN` and `E-CLK-CONFIG-MISSING`; `stopped` for every other stop | ST:796, ST:829-832, IC:913 | keep |
| return-contract.md:33 | `finish` picks `partial` (task twice, `unknown` item, unfinished or changed step; exit 1), else `awaiting-approval` (`wait`, exit 5), else `complete` (exit 0) | IC:3650-3663 | keep |
| return-contract.md:33 | `next` of `finish` is null for `complete`, else the resume command with `--config` when the run started with one, then `(read <preview path> first)` | IC:3669-3672, IC:877-881 | keep |
| return-contract.md:33 | the five resumable codes give the resume command; any other stop gives the `--plan-run` command; `E-CLK-ITERATION-KEY` adds the ruling line | IC:652-660, IC:884-887, IC:915-927 | keep |
| return-contract.md:37 | `finish` on a `--plan-run` start: `["preview approval"]` when a code is held or a finding exists, else empty | IC:3638-3653 | keep |
| return-contract.md:38 | `finish` on a `--resume` start: one entry per held code in the order push, rollover, hand-made; else `["preview approval"]` for a finding; else empty | IC:3253-3257, IC:3654-3657, ST:815 | keep |
| return-contract.md:39 | `status`: `complete`, `awaiting-approval` with `["preview approval"]`, else `partial` | IC:3184-3193 | keep |
| return-contract.md:40 | `intake` stopped by `E-CLK-ITERATION-KEY`: `["iteration-key ruling"]` | IC:915-920 | keep |
| return-contract.md:41 | any other stop or wait has no `waits` entry of its own | IC:907 and the grep of `waits` in `iterclick.py` (set only at IC:920, IC:3196, IC:3676) | keep |
| return-contract.md:43 | a non-empty `waits` of `finish` or `status` comes with the escalation (first, in `finish`); the codes are not usable yet; the iteration-key wait carries the ruling line instead | IC:2921-2923, IC:3190, IC:3665-3666, PV:1071, IC:921-925 | keep |
| return-contract.md:47 | the contract file path, written whole by temporary file and rename | ST:771-791, ST:146-158 | keep |
| return-contract.md:47 | the keys `worker_contract_version` (`"1"`), `worker_status`, `command`, `report_path`, `artifacts` (empty), `blocked_question` (null), `reason`, then the block | ST:833, ST:947-972 | keep |
| return-contract.md:47 | `report_path` is `preview.md`, else `result.md`, else null; null for the iteration-key stop | IC:939-944, IC:945-947 | keep |
| return-contract.md:49-57 | the outcome table | ST:929-944 | keep |
| return-contract.md:59 | `worker_status` is `succeeded`, `partial` or `failed` | ST:957-958 | keep |

## Changes against attempt 2

Sentences of the attempt-2 text (`attempt-2.diff`, by its line) that this attempt reworded, pointed or dropped, and why.

| attempt-2 line | what it said | verdict now | why |
|---|---|---|---|
| diff:274 (read.md:3) | "sends ClickUp GET requests and read-only GitHub calls ... under `live/`, and records the step ... like every verb" | reword, pointer | now only the command and the two `live/` files it writes (IC:1654-1670); the step record and the read-only client are in the owner ref (`return-contract.md:7`, `:11`) |
| diff:310 (read.md) | "the stop is still recorded in `state.json` and `record.md`" | pointer | the condition for a step record is in the owner ref (`return-contract.md:7`); `read.md:39` only points to it |
| diff:84 (derive.md) | the step record in `state.json` and `record.md` among derive's writes | pointer | `derive.md:39` names derive's own three files and points to the owner ref |
| diff:259 (preview.md) | "The codes are also stored in `state.json`" | keep | found its line: IC:2873-2878 and IC:896-899 (`preview.md:26`) |
| diff:210 (intake.md) | "Nothing is written before step 5. Every request to ClickUp is a read." | reword, pointer | now "before step 6 there is no run folder, so no run file is written" (IC:1430-1439); the read-only client is in the owner ref |
| diff:56 and diff:88 (derive.md) | "no file of this step is written" and "before anything is written" | reword, drop | now "before `desired.json` is written" (IC:2193 against IC:2246); the second sentence is dropped |
| diff:63, 153, 216 | "Under the writer lock" | drop | the phrase is removed; the code `E-CLK-RUN-LOCKED` stays in each stop list (`derive.md:14`, `import.md:34`, `intake.md:35`) |
| diff:370-373 (return-contract.md) | "What the skill reads of a planning run" | drop | not asked for by the task |
| diff:339 (return-contract.md) | "A verb that prints it, `status` excepted, also writes it to `result.md`" | reword | now "only with a run folder attached and never for `status`" (IC:1008-1009; `return-contract.md:8`) |
| diff:7 (apply.md), diff:325 (finish), diff:433 (texts.md) | "sends no write to ClickUp at any step"; "It sends no write and deletes nothing"; "Neither `texts` verb sends a request to ClickUp" | pointer, reword, drop | the no-write fact rests on IC:727-732 in the owner section (`return-contract.md:11`); `apply.md:8` and `rollover.md:43` point to it; `finish` no longer says "sends no write and deletes nothing" (the planning cleanup form is another program); `texts.md:3` says "makes a ClickUp request" and rests on the grep of `ctx.client()` |
| diff:335 | `status` "changes no other file" | reword | "besides `run.lock` it writes no other file" (IC:740-751, IC:3131-3236) |
| diff:357 | "the only file this skill writes in a planning run folder" | drop | the contract file is described by when it is written (`return-contract.md:9`, `:47`); the "only" is gone |
| intake.md:19-20 | "Any miss is `E-CLK-APPROVAL-REFUSED`" | reword | the relay and key checks run only for an iteration with no key yet (ST:600-601, ST:619-630); `--by` is checked always (IC:1283-1284) |
| read.md:30 | `resume --refresh` "marks S1 and every later step stale" | reword | now conditional on S0 having finished (IC:3015-3017) |
| read.md:34-37 | `E-CLK-AUTH` "401 or 403"; `E-CLK-READ` "any other failed read" | reword | a 403 on one task is `inaccessible` unless `GET /user` also fails (CA:316-322); `not_allowed` is not a stop (IC:799) |
| preview.md:5 | "Anything else is `E-CLK-STATE-INVALID`" | reword | only a missing or unreadable input and an incomplete `texts.md` (PV:117-125, IC:1072-1080) |
| preview.md:22 | the part 4 list as complete | reword | "for example" (PV:779-858 holds more kinds) |
| import.md (several) | "an unmatched item would let a later push create its twin"; "which names each problem"; "A person who has left the team fails only this case"; "A number never matches another repository's issue"; "An import proves the items exist. This version changes none of them." | drop | no proving line (the message of `E-CLK-IMPORT-UNMATCHED` is not printed; the others are design reasons or universals) |
| derive.md | "The other writes are reconcile events ..., the rebuilt mapping, and the step record" | reword, pointer | now "the reconcile can append events ... and rebuild its mapping" (JO:910-916, JO:955-956) and a pointer to the owner ref |
| rollover.md | "A story with no old item changes nothing in ClickUp"; "Never done to an old item: delete it, move or delete its time, reopen it, re-parent it"; the closing order of a later version | drop, reword | no driver line; the order of `changes.json` rows is kept (PV:406, PV:411-551) |
| texts.md | "No other worker is ever started"; "left as found"; "only this check does it" | drop | no driver line (the first is the router's rule, SKILL.md:23) |
| return-contract.md | "`receipt.json` holds ids, links, names and issue keys only"; "the skill writes inside no checkout"; "The planning skill is meant to read only ..." | drop | no proving line |
| approve.md and apply.md | "The driver has no verb that records an approval or a ruling"; the "Planned, design only" bullets | reword, drop | `intake` records the iteration-key ruling, so the sentence is now "No verb of this version takes an approval line" (IC:491-526); the design bullets have no driver line |
| handmade.md | "A description is never copied into a file ... no log line holds its text" | reword | now "a hand-made task's row keeps the SHA-256 of its description, not the text" (RO:789-791, IC:2158-2159) |
