## 10. Approvals

Nothing reaches ClickUp without one of three exact lines from the approver. Each line names this run and a short code, and the code is the first 12 hex characters of a digest of exactly what the owner read (10.2), as the planning skill's plan code is the first 12 hex characters of its plan hash (PLAN-DESIGN section 10, line 581). The push line covers creates only; the rollover line covers every change to an item that already exists; the hand-made line covers only the actions it names. The run id is in every line, so no line carries over to another run, and neither the push nor the rollover line ever covers a hand-made task. This is how the design meets the four preconditions of PLAN-DESIGN Q21 (line 1065): (a) a preview the owner approves (10.5); (b) a push line of its own, never the planning skill's plan line; (c) a receipt after the push (`receipt.json`, section 5); (d) no item created twice (section 7).

### 10.1 The three lines and the rulings

| Kind | The exact line | Binds (10.2) | What the owner reads first | Optional words |
|---|---|---|---|---|
| Push | `approved ap-<run id>-push-<code>` | `preview.json` (every create body: list id, parent key, name, markdown description, status, priority, tags, due, assignee ids, Department) and `preview.md` | `preview.md` part 1: the target list (name, id, folder), the counts, the fields in words (status to do, priority high, tags, Department AI, due date as a date), every item with its name, assignee and full text; part 0 (the premises, the state root, whether the list id equals the previous iteration's); the findings of parts 1 and 4 | `confirmed-with <person id>`: recorded, never required; it names who else agreed and grants nothing |
| Rollover | `approved ap-<run id>-rollover-<code>` | `changes.json` (per action id: task id, action, the status, assignees, name and description hash seen at preview, the new value, the comment text) with `preview.md` and `rollover.md` | `preview.md` part 2 and `rollover.md`: every previous story with its outcome and the rule that fired; every old item with its action and the full comment it would get; every item left, with why; every task made twice with its `close-duplicate` row and full comment (section 7); every change to an item of this iteration (DV-C4); for each task a line would change, its assignees and, once readable, its creator | `keep <clickup id>[,<clickup id>]` drops the actions of the named old items, which stay open; `confirmed-with <person id>` as above |
| Hand-made | `approved ap-<run id>-handmade-<code> h-<nn>[,h-<nn>]` | `handmade.json` with `preview.md` and `handmade.md` | `preview.md` part 3 and `handmade.md` (section 9) | the action ids are required, not optional: the line must name every action it approves, and there is no "all" word; `confirmed-with <person id>` as above |

The line's form is fixed: `<run id>` is the run's id (`icu-<iteration key>-<yyyymmdd-hhmm>`, section 5), `<code>` is 12 lower-case hex characters, the optional words follow in the order shown with single spaces, and nothing else is on that line of the message. A line is printed only when its part holds at least one row, so its code in `state.json` and in the contract is null otherwise. The push line is never printed while an unmapped match or an `E-CLK-AMBIGUOUS` finding is open (section 7); the preview then offers the `adopt` ruling instead. `keep` may name only an old item that has a row in `changes.json`, and `h-<nn>` only an action id of `handmade.json`; anything else refuses the line (`E-CLK-APPROVAL-REFUSED`). A `keep` on a subtask also keeps its parent open, because a parent closes only after its own subtasks read closed by id (section 8).

**Rulings** use the same channels (10.3) and are recorded with the approver's quoted words by `iterclick ruling add --kind <kind> ... --source "<quoted words>"` into the iteration's `rulings.tsv` (append-only, under `writer.lock`, through `lib/state.py`, in the pattern of PLAN-DESIGN's `lib/rulings.py`). The preview prints each ruling it offers as a ready-to-copy line.

| Ruling | Answers | Effect |
|---|---|---|
| `adopt <item key> <task id>` | `E-CLK-AMBIGUOUS`, `E-CLK-UNMAPPED-MATCH`, `E-CLK-DUPLICATE-FOUND` (section 7) | the named task becomes the item; every other task carrying its recovery line is journaled `duplicate` and offered as a `close-duplicate` row |
| `handled <Owner/Repo#N> <how> [<Owner/Repo#M>]` | a story settled some other way (section 8, rule 1) | outcome `handled-elsewhere` with its `how` |
| `decided <Owner/Repo#N> done` or `... cancelled` | an `unclear` story (section 8, rules 2 and 8) | outcome `done` or `cancelled` |
| `recreate <item key>` | an `unknown` create after a complete zero search, or a `missing` item (sections 7 and 11) | one new `intent` with `attempt: 2` at the next approved push; never for an `inaccessible` item |
| `reassign <clickup id>` | an old item whose open stories all go to one new person (section 8) | the item's row becomes `reassign`; its stories leave the new person's task |
| `iteration-key <iteration id> <key>` | `E-CLK-ITERATION-KEY` (section 5) | given with a `--plan-run` start and recorded by S0 in `iterations.jsonl`, not by `ruling add` |

A ruling changes the desired items, `rollover.json` or the reconcile, so the preview is rebuilt and the codes of any changed file change with it.

### 10.2 The digest, over a projection that leaves the codes out

The code cannot be inside what it hashes, so each digest is taken over a canonical projection that excludes every code field:

1. The machine file of the line (`preview.json`, `changes.json` or `handmade.json`) is parsed and kept as a value. Machine files hold no code by construction; `test_approvals.py` fails if one does.
2. Each owner file the line binds (`preview.md` for every kind, plus `rollover.md` for the rollover line or `handmade.md` for the hand-made line) is read as bytes, and its one approval-lines block is cut out: everything from the line `<!-- approval-lines -->` through the line `<!-- /approval-lines -->`, both included. That block is the only place a code or an exact line appears; a file with no block or with two blocks cannot be hashed and is treated as changed (`E-CLK-APPROVAL-STALE` at apply). The SHA-256 of the remaining bytes is kept, with no newline or whitespace change.
3. The projection is the object `{"kind": <push, rollover or handmade>, "run": <run id>, "machine": <the parsed machine file>, "owner_files": {<file name>: <its SHA-256>}}`.
4. It is written as canonical JSON (keys sorted, no spaces, UTF-8: the form `json.dumps(sort_keys=True, separators=(",", ":"), ensure_ascii=False)` gives) and hashed with SHA-256.
5. The full 64-hex digest is stored in `state.json` and later in the `approvals.tsv` row; the line shows its first 12 characters. `state.json`, which holds the digests, is never part of a projection, and neither is `journal.jsonl`, so recorded progress never voids an approval.

A test pins each step: a code found outside the block fails; re-rendering only the block keeps the digest; a changed machine file, or an owner file changed outside its block, changes it.

### 10.3 Who may approve, and by which channel

Only the approver: the person with `role: approver` in the planning run's `config.lock.json` (PLAN-DESIGN section 6), and the team file's `approver` must name the same person id (section 13). A line counts only when it arrives by a channel of `~/.claude/WORKER-CONTRACT.md` WC-3, "A person's confirmation" (line 60, read): (a) chat, the approver's own chat message in the current conversation; (c) relay, a coordinator's relay of the approver's own words from the coordinator's own chat session, quoting the exact line and recorded with the channel `relay`, the coordinator's name, the quoted words and the time. Channel (b), a dashboard answer, counts only once the dashboard answer path is released (line 63), and is added then as a change with its own test; until then `--channel dashboard` is refused. Never counted (line 62): another agent's message, a coordinator's own words, inference or summary, a paraphrase, a bare "approved" or "go ahead", a line for another run or another code, any file, silence. This is the rule of PLAN-DESIGN DV1 (line 60).

`iterclick ruling approve --message M --at T --by <person id> --channel chat|relay [--relayed-by NAME]` records one line. The session passes each line of the person's message that starts with `approved ` as its own `--message`, whole. The verb refuses (`E-CLK-APPROVAL-REFUSED`, exit 4) a message that is not exactly one of the three lines for this run and its current code, a `--by` that is not the approver, a relay without `--relayed-by` or without the quoted line, and any channel but `chat` or `relay`. All lines of one message are checked before any is recorded: one refused line records none of them, and the resume stops before any apply step. `confirmed-with` must name a person id of the planning config; it is recorded and never stands in for the approver's line.

### 10.4 Timing, and what a changed file does to an earlier approval

- A line is accepted only by `--resume <run id>`, in the same message, and S5 records it before S6, S7 or S8 runs (section 6). A `--plan-run` start accepts no approval line; its one accepted ruling is `iteration-key`.
- Every `apply` verb recomputes the digest of its line from the files as they are now and refuses on any difference (`E-CLK-APPROVAL-STALE`, exit 4) before its first call. Nothing after the preview rewrites a bound file: the live re-read inside `apply` never edits `preview.json` or `changes.json`, it only decides per row whether to write (`already-present`, `already-correct`, `drift`). So a resume under one approval writes at most what the owner read.
- The same approval covers every later resume while its digest holds; it has no time limit. It stops counting when a bound file changes (a ruling, a `--refresh`, a changed config, a new run all rebuild the preview) or when the planning run's plan hash differs from the one S0 recorded, which refuses every resume with `E-CLK-PLAN-NOT-READY` until a new ClickUp run is started (section 12).
- A rebuilt preview whose bound files differ gets new codes. A rebuild that produces byte-identical bound files gives the same digest and the same code, and an approval of it still holds, because it binds exactly what the owner read (DV-C3).
- A row whose live value changed since the preview is never written under the old approval: it is `drift` (section 11), and only a new preview and a new line can change it.

### 10.5 The preview in plain English, and the line the owner answers

The owner reads `preview.md`, in plain English and in parts: part 0, what the run assumes and targets (the state root, the list id, name and folder, whether the list id equals the previous iteration's, the due date in words, which ClickUp user the run sees as, and the premises of section 9: that a private task or one in another list is in no check, and that no automation is assumed); part 1, every item to create with its full text and findings; part 2, the rollover and the changes to existing items; part 3, the hand-made list; part 4, the findings (unmapped matches, unknown creates, missing or inaccessible items, the API facts still UNVERIFIED that the run relies on). `rollover.md` and `handmade.md` give one line per story, per old item and per hand-made task. Each file ends with its approval-lines block, and that block alone holds codes and lines. The block of `preview.md` reads, for a run with all three parts:

```text
<!-- approval-lines -->
To approve, send one of these lines exactly, with /sc:iteration-clickup --resume <run id>:

approved ap-<run id>-push-<code>
  Creates the <N> items above in list <list name> (<list id>); <K> of them list an issue that is already closed on GitHub (part 1); nothing else changes.
approved ap-<run id>-rollover-<code>   (you may add: keep <ClickUp id>[,<ClickUp id>])
  Comments on and closes, reassigns or updates the existing items above as listed, and comments on and closes each task made twice; nothing is deleted and logged time stays.
approved ap-<run id>-handmade-<code> h-<nn>[,h-<nn>]
  Makes only the named actions on hand-made tasks.
No answer: nothing is written to ClickUp.
<!-- /approval-lines -->
```

`record.md` records "waiting for approval" with the codes, and the result block's `codes` key shows them. In a session where the person typed `/sc:iteration-clickup`, the message then ends with one line that starts `DECISION NEEDED:` (WC-20, `~/.claude/WORKER-CONTRACT.md` line 73) naming the path of `preview.md` and the command `/sc:iteration-clickup --resume <run id>` to send with the chosen line; the session relays the path and never reads the file's body, because it holds issue titles written by other people. When the planning skill made the call, the contract carries the wait instead and the session adds no `DECISION NEEDED:` line (section 12). For Iteration 4, which was pushed by hand, a run with both receipts imported has nothing to create, so its preview would print no push line, only the rollover line (the Iteration 3 items, section 8) and, if hand-made tasks relate, the hand-made line.

### 10.6 What each line lets the run write

| Line | Step | Writes, and only these | Never |
|---|---|---|---|
| Push | S6, `apply --push` | `POST /list/{list_id}/task` for each create row of `preview.json`: feature items first, each read back, then task items under a `verified` parent; journal events and `mapping.json` | a change to any existing task |
| Rollover | S7, `apply --rollover` | per `changes.json` row not dropped by `keep`: a comment (verified by its marker) and then the closed status for `close` and `close-duplicate`; the comment only for `comment`; the exact assignee set for `reassign`; the name or description for `update-text` (DV-C4); each read back | a hand-made task; a delete; a time entry; a re-parent |
| Hand-made | S8, `apply --handmade` | only the named `h-<nn>` actions: `close` (a comment, then the closed status) or `comment` | any action not named in the line |

After each recorded line: one row in `approvals.tsv` (time, kind, exact line, full digest, channel, relayed by, quoted words, person id, `confirmed-with` when given), one line in `record.md`, then the matching `apply` step. An `apply` step that finds no recorded line for its part refuses with `E-CLK-NOT-APPROVED` (exit 4) before any call, so a session that skipped S5 still cannot write. Each `apply` builds its write allow-list from the approved file and the line (section 14), and the transport refuses any other method, list or task id before it opens a socket.

## 11. Failures and error codes

Every stop, wait and failed row ends as one of 31 codes, a line in `record.md` (and in `apply-log.md` for a write step) and the result block. The codes live in three places, compared both ways by `test_iteration_clickup_protocol.py` (PLAN-DESIGN rule R20): by name only in `SKILL.md`, as the full table below in `refs/errors.md`, and as data in `data/error-codes.json` (one object per code: `code`, `exit`, `kind`, `steps`, `meaning`, `told`). A bad flag is a usage stop, not a code: it prints usage, writes nothing and prints no block (section 3). Per-item states that are not failures of the run (`missing`, `inaccessible`, `unknown`, `already-correct`) are reported by their state word, not by a code (DV-C6).

### 11.1 Stop, wait and finding

- **Stop.** The step ends and nothing more is written in this run. The result block is printed last with `outcome: stopped` and `stop: <code>`, except after a usage stop and `E-CLK-NOT-A-PERSON-SESSION`, which print none. A `--plan-run` start also writes its contract (section 12). After the cause is fixed, `--resume <run id>` continues at the first unfinished or stale step; a stop before the run folder existed is started again with the same command.
- **Wait.** Exit 5: the run needs a person's ruling. The block's `escalations` holds the ruling to give and `next` the command to send it with; in a session the person started, the message ends with one `DECISION NEEDED:` line. Two codes are waits: `E-CLK-ITERATION-KEY` and, under `--resume`, `E-CLK-AMBIGUOUS`. The preview's own approval wait carries no code, as PLAN-DESIGN's approval wait carries none (line 730): it is `outcome: awaiting-approval`.
- **Finding.** Not a stop: the run goes on, the item or row is listed in `apply-log.md` and in the next preview, the outcome is `partial` and `escalations` gets one sentence. The findings are `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT`, `E-CLK-DUPLICATE-FOUND`, and, inside a `--plan-run` start, `E-CLK-AMBIGUOUS` and `E-CLK-UNMAPPED-MATCH` (part 4 of the preview, and no push line while one is open).

### 11.2 What can go wrong, and what happens

| Failure | Detection | Recorded | The run does | The person is told |
|---|---|---|---|---|
| A refused call (HTTP 4xx other than 401, 403, 429) | the helper's `http_<code>` | `failed` event with the reason | that row is not done; a row that needs it (a task item under a parent that failed) is not attempted and is journaled `failed` with `requires <action id>`; other rows go on | `E-CLK-WRITE-FAILED`: which item, which call, the code |
| Rate limit (HTTP 429) | the helper | a create or comment: `unknown`, or `failed` with `rate_limited` once the API-facts gate (C-0, section 18) has recorded that a 429 there has no effect; a `PUT`: nothing; a second 429 on a read, or a `Retry-After` over 60 seconds: the stop and the earliest retry time in `state.json` | a read waits `Retry-After` once and retries once; a `PUT` is not retried (the resume reads first); the helper never retries a write; writes are paced `min_interval_seconds` apart | `E-CLK-RATE-LIMITED`: run `--resume <run id>` after the time shown; the same approval still holds |
| Authentication (HTTP 401 or 403) | the helper's `auth` | the stop | makes no further call; at S0 this is before any preview | `E-CLK-AUTH`: the token's account cannot read or write the list; check the token's user and its access to the workspace |
| Page cap | a listing ends without an empty page (`max_pages`, default 20 as `clickup_claim.py` line 74; its page-cap stop, lines 203 to 206) | the stop | creates and plans nothing, because "no duplicate exists" cannot be proven; in S9 the duplicate scan is marked incomplete instead | `E-CLK-PAGE-CAP`: raise `max_pages`; a complete listing holds at most `(max_pages - 1) x 100` tasks, because the last page read must be empty |
| No answer after a POST was sent (timeout, connection loss, 5xx, unreadable body) | the helper's `network`, `http_5xx` or `bad_response` on a POST | `unknown` event | stops the write step; on resume the reconcile settles it by the recovery line, or it stays `unknown` until a `recreate` ruling (section 7) | `E-CLK-WRITE-UNKNOWN`: run `--resume`; nothing is sent twice |
| A read failure (GET) | the helper | the stop | no write follows a failed read | `E-CLK-READ` |
| An item changed by hand since the preview | the GET before each change: status, assignees, name, parent or description hash differ from the value seen at preview; an assignee added by `/sc:issue --claim` (`clickup_claim.py` line 236) counts like any other | `drift` event with both values | that change is not written; a row that requires it is not attempted; an assignee another tool added is never removed | `E-CLK-DRIFT`: a new run shows a new preview from the live state |
| A text of this skill's item edited by hand | the live description hash differs from `live_desc_sha256` | `drift`, reason `hand-edited` | the `update-text` row is never sent; the text stays as the person left it (DV-C5) | `E-CLK-DRIFT`; the next preview says "edited by hand; left as it is" |
| A mapped item not found, or not readable | a direct read of a mapped id returns not found (`missing`; the helper maps 404 and ClickUp's task-not-found answer to it, the exact answer UNVERIFIED until C-0), or is refused, or the id is outside what the token's user sees (`inaccessible`) | a `missing` or `inaccessible` event; the mapping keeps the item as a tombstone | neither is proof of deletion. An old item: no action. A current item: no create row by itself; a replacement is planned only after `recreate <item key>`, which counts for a `missing` item and never for an `inaccessible` one, and the row says that time logged on the old item cannot be brought back by the skill | listed in part 4 with the id and what the read returned |
| A rollover applied in part | the journal holds some `verified` actions | nothing new | `--resume` reads each task again; a verified comment or status reads `already-correct`; an item commented but not closed gets its status write, never a second comment | the counts of done and left |
| No token | `CLICKUP_API_TOKEN` unset or empty, checked by S0 before any call | the stop | stops before any read; a `--plan-run` start writes the contract with `worker_status: failed`, `reason: no_token`, `outcome: skipped` (the `skipped` status of `clickup_claim.py` lines 164 to 166) | `E-CLK-NO-TOKEN`: set the variable in the shell that runs Claude Code; it is never asked for in chat |
| A wrong list | `GET /list/{id}` fails other than by 401 or 403, or the list's folder differs from `folder_id` | the stop | stops at S0, before any listing | `E-CLK-LIST`: the list id, and the folder it really sits in when that read; whether the list id equals the previous iteration's is a fact in part 0, not a stop |
| Two or more live tasks carry one item's recovery line | the reconcile | the wait | no create; waits for one `adopt` ruling | `E-CLK-AMBIGUOUS`, one line per task with id, link and creation time |
| The text worker fails, or the guard preflight refuses | a missing or still-stub `texts.md`; the mirrored preflight (section 15) | the stop | the worker is replaced once; a refused preflight never falls back to an unguarded writer | `E-CLK-WORKER-STALLED` with the cause |
| The `iterplan-worker` agent is not installed | S0 looks for the project `.claude/agents/iterplan-worker.md`, then `~/.claude/agents/iterplan-worker.md` | the stop | stops at S0, before any read | `E-CLK-NEEDS-PLAN-SKILL`: install the planning skill's agent (`superclaude install`) and start again |
| The previous iteration cannot be read | `--previous` names a folder no index entry or receipt import names, or its `mapping.json` is missing | the stop | stops at S0, before any listing | `E-CLK-PREVIOUS-MISSING`: add the receipt to `receipt_imports`, correct `state_root`, or pass `--previous none` |
| A second key for one iteration | S0: the computed key belongs to another iteration id, or another id has the same start and end dates | the wait | makes no run folder and no index line | `E-CLK-ITERATION-KEY`: the entry found, the ruling `iteration-key <iteration id> <key>` and the same `--plan-run` command to send it with |
| The state folder or one iteration's records cannot be trusted | `state_root` missing, not writable or inside a git checkout; an unreadable `mapping.json` or `journal.jsonl`; two journal events with one action id that disagree | the stop for that iteration | no write for that iteration; when only another iteration's records fail, the run's own iteration goes on and that part is listed as not built | `E-CLK-STATE-INVALID` with the path |
| A task looks like this skill's item but no mapping holds it | the pre-create search (section 7): this team's recovery line, or the exact planned name under the planned parent, on a task absent from every mapping and receipt import | S2: a finding in part 4; S6: the stop, before the first POST | creates nothing; no push line while one exists | `E-CLK-UNMAPPED-MATCH`, one line per task: import its receipt or give `adopt <item key> <task id>` |
| The token belongs to someone other than the writer | S0: the id from `GET /user` (the call `clickup_claim.py` makes, line 176) differs from the `writer`'s `clickup_user_id` | the stop | stops at S0, before any listing | `E-CLK-WRITER`: the token's account and the team file's `writer` must be the same person |
| An item made twice | S9's scan: an item of this iteration found twice, or two live tasks carrying one recovery line, leaving out tasks already in an item's `duplicates` | a `duplicates` section in `receipt.json` and `result.md` | deletes nothing; lists both with id, link and creation time | `E-CLK-DUPLICATE-FOUND`: give `adopt <item key> <task id>` naming the one to keep; the next rollover line offers the other's `close-duplicate` row, or a person closes it by hand; never delete it, it may hold logged time |
| An exception that no rule names | the verb's outer catch, as `clickup_claim.py` lines 241 and 242 | the stop, `reason=unexpected`, no traceback | stops the step, exit 1; an `intent` with no later event is settled by the reconcile on resume, so nothing is sent twice | the step and `unexpected`; the contract's `stop` is null and its `reason` is `unexpected` |

### 11.3 All 31 codes

Exit codes are shared by every verb (PLAN-DESIGN line 718): 0 done; 1 a check failed (fix the source, run again); 2 usage or config; 3 a read failed after its retries; 4 refused by a guard; 5 needs a person.

| Code | Exit | Kind | Steps | Meaning |
|---|---|---|---|---|
| `E-CLK-NOT-A-PERSON-SESSION` | none | stop, no block | before S0 | the session holds an Orca dispatch preamble with a Task and Dispatch ID (a worker run, `~/.claude/WORKER-CONTRACT.md` line 11); this skill is never a worker |
| `E-CLK-RUN-NOT-FOUND` | 2 | stop | before S0 | `--resume` or `--status` names a run id with no run folder under the team file's `state_root` |
| `E-CLK-RUN-LOCKED` | 4 | stop | any writing step | a held `run.lock` or `writer.lock`; never removed for its age; only `--take-over` moves it |
| `E-CLK-CONFIG-MISSING` | 2 | stop (`skipped` in a `--plan-run` contract) | S0 | no team file at the default path or the `--config` path, or a pointer's target is missing |
| `E-CLK-CONFIG-INVALID` | 2 | stop | S0 | a team file rule of section 13 broken; the message names the key path and never echoes a value |
| `E-CLK-NO-TOKEN` | 2 | stop (`skipped` in a `--plan-run` contract) | S0 | `CLICKUP_API_TOKEN` unset or empty |
| `E-CLK-PLAN-NOT-READY` | 4 | stop | S0, every `--resume` | the intake test failed, naming the first condition (section 6), or the planning plan hash changed since S0 |
| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2 | a planning-run file has a shape the read contract does not know, or one story is on two desired tasks |
| `E-CLK-NEEDS-PLAN-SKILL` | 2 | stop | S0 | the `iterplan-worker` agent file is in neither place |
| `E-CLK-AUTH` | 4 | stop | any step with a ClickUp call | HTTP 401 or 403 |
| `E-CLK-LIST` | 2 | stop | S0 | the target list cannot be read, or sits in another folder than `folder_id` |
| `E-CLK-NO-DUE-DATE` | 2 | stop | S0 | the planning run records no end date for the iteration |
| `E-CLK-WRITER` | 4 | stop | S0 | the token's ClickUp user is not the team file's `writer` |
| `E-CLK-STATE-INVALID` | 4 | stop for one iteration | S0 to S9 | `state_root` unusable, or one iteration's journal or mapping unreadable or self-contradicting |
| `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a `--plan-run` start | the iteration key is bound to another iteration id, or another id has the same dates |
| `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0 | the previous iteration named or found has no mapping and no receipt import |
| `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 | a receipt item of the run's iteration matches no desired item, so the push could create its twin |
| `E-CLK-PAGE-CAP` | 3 | stop (in S9 a note only) | S1, S2, S6, S9 | a listing reached `max_pages` before an empty page |
| `E-CLK-RATE-LIMITED` | 3 | stop (in S9 a note only) | S0, S1, S6 to S9 | HTTP 429 that the helper's rule does not absorb |
| `E-CLK-READ` | 3 | stop (in S9 a note only) | S0, S1, S6 to S9 | a GET failed after its retries; in S9 the duplicate scan is marked incomplete instead |
| `E-CLK-AMBIGUOUS` | 5 | wait under `--resume`; finding in a `--plan-run` start | S2, S6 | two or more live tasks carry one item's recovery line |
| `E-CLK-WORKER-STALLED` | 4 | stop | S3 | the text worker failed twice, or the guard preflight refused |
| `E-CLK-TEXT-CHECK` | 4 | stop | S3 | the worker's text failed a check of `texts --check` twice, naming the item and the rule |
| `E-CLK-APPROVAL-REFUSED` | 4 | stop | S5 | a line that is not exact, not for this run and code, not from the approver, or not by an allowed channel |
| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8 | the digest of the line's files today differs from the recorded one |
| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8 | an `apply` step with no recorded line for its part |
| `E-CLK-UNMAPPED-MATCH` | 4 | stop in S6; finding in S2 | S2, S6 | a task that looks like this skill's item is in no mapping and no receipt import |
| `E-CLK-WRITE-UNKNOWN` | 1 | stop | S6 to S8 | no answer after a POST was sent; never resent automatically |
| `E-CLK-WRITE-FAILED` | 1 | finding | S6 to S8 | ClickUp refused one call with a 4xx other than 401, 403, 429 |
| `E-CLK-DRIFT` | 1 | finding | S6 to S8 | an item's live value is neither the one seen at preview nor the wanted one |
| `E-CLK-DUPLICATE-FOUND` | 1 | finding | S9 | an item of this iteration exists twice in the search scope |

Of the 31, 18 come from REQ section 8's failure table and 13 from its list of other codes, which REQ calls "each a usage or guard stop" without numbers; this design gives each of those 13 exit 2 (usage or config) or 4 (refused by a guard), and `E-CLK-NOT-A-PERSON-SESSION` none, because the driver never runs. REQ also gave no number for `E-CLK-NO-TOKEN`, `E-CLK-LIST`, `E-CLK-NEEDS-PLAN-SKILL` (2 here: the fix is in the environment, the team file or the install), `E-CLK-WRITE-FAILED` and `E-CLK-DRIFT` (1 here, not a stop, as PLAN-DESIGN's `E-ITER-WRITE-FAILED` and `E-ITER-WRITE-DRIFT`, line 727); every other exit above is REQ's.

## 12. How the planning skill calls it

### 12.1 The parameter, its default and the call

- **Parameter.** The planning team file's `clickup_skill` (PLAN-DESIGN section 6, line 225): a string, default `iteration-clickup`, either `none` or `^[a-z][a-z0-9-]{0,63}$`. The planning skill reads it from its run's `config.lock.json`, so a resumed planning run keeps it, and a change made with `--amend-config` marks only wave 13 stale (line 233). The planning skill's steps never name this skill; only the config value does.
- **When.** Wave 13 (line 157), once every end check up to wave 12 holds and before `status --final` flips the planning record to `Status: complete`; the record's first line still flips last (line 751). The intake test (section 6) is built for that order: it needs waves 0 to 12 ended and the plan approved, never the record's `Status: complete`.
- **How.** Unless the value is `none`, the planning session checks that `~/.claude/commands/sc/<value>.md` exists, else `.claude/commands/sc/<value>.md`, and calls `/sc:<value>` with the `Skill` tool (line 752), the one call its `allowed-tools` entry `Skill` exists for (line 93, rule R11 at line 778). It passes exactly two arguments:

```text
/sc:<clickup_skill> --plan-run <absolute planning run dir> --iteration <iteration id from facts.json>
```

It passes no title, token, list id, person fact or output folder: the ClickUp team file is found at its own default path (section 13), the planning skill knows no ClickUp id, and this skill fixes the contract's path (12.3).
- **Not a worker run.** A command invoked by another command through the Skill tool is never checked by the brief guard (`~/.claude/WORKER-CONTRACT.md` line 22), and the planning skill is itself never a worker and has no `--unattended` mode (PLAN-DESIGN line 99). So this skill is never started with `--unattended`, and the WC-4 fields it writes (12.3) are read by the planning session, not by an Orca coordinator.

### 12.2 What the call does, and what it never does

It is a `--plan-run` start like any other (section 3): S0 to S4, then `finish`. It reads live ClickUp and GitHub, runs the text worker, writes the preview and the contract, and returns. It never writes to ClickUp, never resumes an earlier ClickUp run (even one holding valid approvals), never stops the planning run and adds no wait inside it: the planning skill keeps exactly its four waits (PLAN-DESIGN D3, line 35). In this start an `E-CLK-AMBIGUOUS` or `E-CLK-UNMAPPED-MATCH` is a finding in part 4 of the preview, with no push line while it lasts (section 11). A repeated call, when a planning resume runs wave 13 again, makes a new ClickUp run with new codes; both runs share the iteration's journal, so nothing is created twice, and the earlier run stays resumable only by its own `--resume <run id>`.

The session knows which case it is in: it called the `Skill` tool itself at wave 13 of a planning run, or the person's message started with `/sc:iteration-clickup`. When called at wave 13, it prints this skill's result block and goes straight back to the planning wave, with no `DECISION NEEDED:` line, because the planning session still has to flip its record and print its own block; the wait travels in the contract. When the person started it, the message ends with the `DECISION NEEDED:` line of section 10.5.

### 12.3 The contract file

`<planning run dir>/clickup/return-contract.yaml` is the only file this skill writes in the planning run folder. It makes the folder `clickup/` when absent and writes the file whole, through a temporary file and a rename, on every outcome of a `--plan-run` start whose flags parse, a stop included, except `E-CLK-NOT-A-PERSON-SESSION` (nothing runs). When the folder that `--plan-run` names does not exist, nothing can be written and the caller sees no contract. A `--resume` never writes it and prints the same keys in its result block. A later `--plan-run` start for the same planning run replaces it whole.

```yaml
worker_contract_version: "1"
worker_status: partial            # succeeded | partial | failed; WC-4's blocked is never written (below)
command: "/sc:iteration-clickup --plan-run <dir> --iteration <id>"
report_path: <absolute preview.md, or result.md when there is no preview, or null when no run folder exists>
artifacts: []                     # the run folder is outside the repository, so WC-4 leaves its paths out
blocked_question: null            # always null
reason: null                      # when failed: the stop code, no_token, config_missing or unexpected
iteration_clickup_return:
  run: <run id or null>
  step: <last step whose end check held, S0 to S9, or null>
  outcome: awaiting-approval      # awaiting-approval | complete | partial | skipped | stopped
  preview: <absolute preview.md or null>
  codes: {push: <12 hex or null>, rollover: <12 hex or null>, handmade: <12 hex or null>}
  counts: {create: 0, unchanged: 0, update: 0, close: 0, comment: 0, reassign: 0, leave: 0, handmade: 0, unknown: 0}
  waits: ["preview approval"]     # closed list: preview approval | push approval | rollover approval | hand-made approval | iteration-key ruling
  escalations: ["<one sentence per item that waits on a person>"]
  stop: <E-CLK code or null>
  next: "/sc:iteration-clickup --resume <run id> (read <preview path> first)"
```

The worker fields are those of `~/.claude/WORKER-CONTRACT.md` WC-4 (line 34); `artifacts` is empty because WC-4 leaves out paths outside the repository (line 35). `blocked` is never written: under the nested rule a caller stops at a step whose nested contract says `blocked` (line 26), and this skill must never stop the planning run. `next` adds `--config <path>` when the run started with a team file other than the default. `counts.update` counts `update-text` rows (DV-C4). The same block without the worker fields is the result block every run prints last (`templates/build/result.md`, pinned by `tests/skills/test_iteration_clickup_return_contract.py`).

| `outcome` | When | `worker_status` | `waits` |
|---|---|---|---|
| `complete` | nothing to create or change, and no ruling to give | `succeeded` | none |
| `awaiting-approval` | the preview holds at least one approval line or ruling line to give (an `adopt` line for an unmapped match counts) | `partial` | `preview approval` after a `--plan-run` start; after a `--resume` that applied one part, the part still waiting (`push approval`, `rollover approval` or `hand-made approval`) |
| `partial` | a resume applied part of what was approved and some rows wait (drift, a refused row, an unknown create) | `partial` | as above, when any |
| `skipped` | no token, or no ClickUp team file | `failed`, `reason` `no_token` or `config_missing` | none |
| `stopped`, by `E-CLK-ITERATION-KEY` | S0 of a `--plan-run` start found the key bound to another iteration (DV-C1) | `partial`, `reason` null, `report_path` null | `iteration-key ruling`; `escalations` names the entry found and the ruling; `next` is the same `--plan-run` command to send with the line `iteration-key <iteration id> <key>` |
| `stopped`, by any other code | any other stop, or an exception no rule names | `failed`, `reason` the code or `unexpected` | none |

The `worker_status` column applies to the contract of a `--plan-run` start. After a `--resume` only `outcome` and `waits` apply, in the printed block, and a wait for a ruling (`E-CLK-AMBIGUOUS`) prints the ruling in `escalations` and the resume command in `next`.

### 12.4 What the planning skill does with it

It reads `worker_status`, `report_path`, `waits` and `next` only (PLAN-DESIGN lines 753 to 755). Its record gets one line, "ClickUp: <worker_status>, report <report_path, or none>". When `waits` is not empty, its result block gets one `escalations` entry, "ClickUp <wait> waits for the owner", where `<wait>` is the first `waits` entry without its last word (`preview approval` gives "ClickUp preview waits for the owner", the wording of line 754; `iteration-key ruling` gives "ClickUp iteration-key waits for the owner"), with `next` as the command, and its own `next` names that command, so the planning outcome is `partial` (the owner accepted this). When `clickup_skill` is `none`, the command is not installed, the call fails, or the contract is missing, unreadable or says `failed`, the record gets one line "ClickUp: not called (<reason>)", the reason being `none`, `not installed`, `call failed`, `no contract`, `contract unreadable` or the contract's own `reason`, and nothing else in the planning run changes: not its nine-key block, its outcome, its plan hash, its board writes or its handoffs. The planning skill never writes ClickUp (PLAN-DESIGN D20, line 52).

### 12.5 How the person resumes

- **The preview waits** (`awaiting-approval`): from any session, `/sc:iteration-clickup --resume <run id>`, adding `--config <path>` when the run started with a team file other than the default, with the chosen approval line in the same message (recorded by S5 before S6 runs), or a coordinator relays the approver's line by WC-3 clause (c) (section 10.3).
- **The iteration key waits** (`E-CLK-ITERATION-KEY`): `/sc:iteration-clickup --plan-run <planning run dir> --iteration <id>` again, with `iteration-key <iteration id> <key>` in the same message.
- **Skipped, stopped or not called:** fix the cause, then `/sc:iteration-clickup --plan-run <planning run dir> --iteration <id>` starts fresh.
- **The plan changed:** a planning run resumed or refreshed later that produces a new plan hash makes this run's plan input stale; every resume compares the hash S0 recorded with the planning run's current one and refuses with `E-CLK-PLAN-NOT-READY` until a new ClickUp run is started.
- **Before the call exists:** until the planning skill's increment I-3 builds the call (PLAN-DESIGN line 867), or while this skill is not installed, the planning skill records "ClickUp: not called" and a person runs the `--plan-run` form after a planning run.

### 12.6 What the planning design still needs

Checked against PLAN-DESIGN as it stands: the field `clickup_skill` (line 225) and its validation (line 233), `Skill` in `allowed-tools` (line 93) and rule R11 (line 778), wave 13 (line 157), the subsection "Wave 13 and the ClickUp skill" (lines 749 to 758) and the return-contract test with a fake called skill (line 809) are already there. Still missing: the contract's path (line 753 says "where that skill writes it is its own design", but wave 13 must know it); a test that fails on any other `Skill` call (the owner accepted `Skill` with such a test; lines 778 and 806 do not list one); the run folder's one exception (line 591 says each run file has one writer verb, and line 723 stops with `E-ITER-OVERWRITE-REFUSED` on a run file changed outside its one writer, while `clickup/` is written by this skill); the escalation wording for the `iteration-key ruling` wait (DV-C1); the read contract; and the shared pointer-file fields. The read contract waits on the owner's answer to its open question (section 19); the rest is needed in any case. The paragraph to add at the end of PLAN-DESIGN section 12's subsection "Wave 13 and the ClickUp skill", replacing the words "where that skill writes it is its own design" of line 753 with "`clickup/return-contract.yaml`, below" (DV-C2 corrects REQ's version of it):

> **What wave 13 reads, and what the run folder shares with the ClickUp skill.** The called skill writes exactly one file in this run folder, `<run dir>/clickup/return-contract.yaml`, in the folder `clickup/` that it makes; `refs/return-contract.md` names that path, and wave 13 reads only its `worker_status`, `report_path`, `waits` and `next`. `clickup/` is the one folder of the run folder that this skill does not write: the rule that each run file has one writer verb (section 11) and the check that stops on a run file changed outside its one writer (`E-ITER-OVERWRITE-REFUSED`, section 12) leave it out, and this skill deletes nothing in it. The record line is "ClickUp: <worker_status>, report <report_path, or none>". When `waits` is not empty, the one `escalations` entry reads "ClickUp <wait> waits for the owner", where `<wait>` is the first `waits` entry without its last word (`preview approval` gives "preview"; `iteration-key ruling`, the called skill's wait for a ruling on its iteration key, gives "iteration-key"), with `next` as the command. The planning-run files the called skill reads form a versioned read contract, `iteration-plan-read/1`, stated in `refs/return-contract.md` and pinned by a test that fails when a listed key is removed or renamed: `plan/map.json` gains a top-level `schema` key and the iteration's id, title, start and end dates; `facts.json` keeps the iteration id, title and dates; `state.json` keeps, for each wave, whether its `ends_<wave>()` held and on which input hashes, and the current plan hash; `approvals.tsv` keeps the plan hash of each approval row; `config.lock.json` keeps people's ids and names, the approver, `time_zone` and `clickup_skill`; the feature files keep the path `handoff/features/<feature id>.md`. The worker guard's pointer-file fields (section 8, "Pointer files and bindings") are a contract the ClickUp skill also writes, and `tests/hooks/test_iterplan_worker_guard.py` gains a case with a pointer that skill wrote. `tests/skills/test_iteration_plan_protocol.py` fails when the skill text makes any `Skill` call other than wave 13's call through `clickup_skill`, and `tests/skills/test_iteration_plan_return_contract.py` gains a fake called skill that returns the `iteration-key ruling` wait. Nothing else changes: the `Skill` tool (section 3), the `clickup_skill` field (section 6), wave 13 (section 5), the skip path and the nine-key result block stay as they are, and the record's first line still flips last.

## 13. Config and environment

### 13.1 Where the team file lives

ClickUp settings live in a team file owned by this skill, not in a field group of the planning team file: that file has closed keys (any other key is `E-ITER-CONFIG-INVALID`, PLAN-DESIGN line 175), and the planning skill never reads a ClickUp fact. The path is `--config <path>`, else `~/.config/superclaude/iteration-clickup.json`. Either may instead be a pointer file, `{"schema": "iteration-clickup-pointer/1", "config_path": "<absolute or ~/ path>"}`, followed one level only, as PLAN-DESIGN DV8 allows for the planning file (line 231), so the team can keep the team file in a repository it controls, where a workspace rebuild cannot lose it and a change is reviewed; everyone who can read that repository can read the team's ClickUp user ids. Every session that runs this skill for the team should reach the same team file, best through the pointer, because the team file names the shared `state_root`; two team files naming two state folders is the case the pre-create search guards (section 7).

`lib/config.py` is pure (no network, no clock) and does the file checks of 13.6. S0 copies the team file, never the pointer, to the run's `config.lock.json` and records both paths and the team file's SHA-256 in `facts.json`; every later verb uses only `config.lock.json`, and its values reach an approval only through the bound machine files (section 10.2). `--resume` and `--status` read the team file only for `state_root`, to find the run folder, so `--config` there must name the team file the run started with when that was not the default; a `state_root` that holds no run folder of that id gives `E-CLK-RUN-NOT-FOUND`. People are keyed by the planning person id, so the two team files join on one key, never on a login or a name.

### 13.2 Fields

All keys are closed: a key not in this table, at any level, is refused. Each field is required unless a default is shown.

| Field | Type and rule | IronClaude value for Iteration 4 (source) |
|---|---|---|
| `schema` | exactly `iteration-clickup/1` | |
| `team_slug` | `^[a-z][a-z0-9-]{0,31}$`; the first part of every iteration key and recovery line (sections 5 and 7), so it stays fixed for the team's life | `ironclaude` (invented: no file holds a slug) |
| `item_prefix` | one line, 1 to 40 characters. Feature item name `<item_prefix> <iteration>: <feature name>`; task item name `<person name>: <iteration>, <feature name> (<k> issue[s])`; `<iteration>` is the iteration title from `facts.json` with its first letter in lower case, and `<person name>` the planning config's `name` (DV-C7) | `IronClaude` (`/tmp/it4-clickup-build.py` lines 145 and 151) |
| `workspace_id` | string of digits | `14226392` (`ironclaude-iteration-4-20261210-preview.json` line 6) |
| `folder_id` | string of digits; the list must sit in it, checked live at S0 | `90174360968` (same file, line 7) |
| `list_id` | string of digits; the target list | `901715162567`, "Sprint 4 (7/13 - 7/31)" (same file, lines 9 and 10; the Iteration 3 receipt used the same list) |
| `department` | `{field_id, option_id, name}`: two UUID-shaped strings and a one-line name; sent as `custom_fields: [{"id": field_id, "value": option_id}]` (`/tmp/it4-clickup-push.py` line 19) | `43bdc469-92f0-47b0-b4e0-b6f436734609`, `38f311fa-5331-415d-9839-e8028198f19b`, `AI` (preview file lines 20 and 21) |
| `priority` | integer 1 to 4 | `2`, high (push script line 17) |
| `status_open` | string, the status a new item gets; checked live at S0 against the target list's statuses | `to do` (push script line 17) |
| `status_closed` | string, the status a closed item gets; checked live at S0 against the target list's statuses, and at preview against those of every list that holds an item in `changes.json` (section 8) | not in any file read: UNVERIFIED (open question in section 19) |
| `tags` | `{common: [<tag>, ...], feature: <tag>, task: <tag>}`; never created by the skill; checked live at S0 once C-0 has recorded the read of the space's tags (section 18) | `ai`, `internal`; `story`; `subtask` (build script lines 133 and 134) |
| `due_local_time` | `HH:MM`, 24-hour; the time of day of every due date (13.3) | `10:00` with the time zone `UTC`, or `04:00` with `America/Chicago` (13.3) |
| `approver` | a planning person id; must equal the person with `role: approver` in the planning run's `config.lock.json` | the approver's person id (not in any file yet) |
| `writer` | a planning person id and a key of `people`; that person's `clickup_user_id` must equal the token's user id, checked at S0 | usually the approver |
| `people` | object: planning person id (`^[a-z][a-z0-9-]{0,23}$`, as PLAN-DESIGN `people[].id`) to `{clickup_user_id, aliases}`; `clickup_user_id` a positive integer, unique; `aliases` a list of strings, each naming one person only. Every person with a task needs an entry. Aliases only tell which person a previous handoff's `owner` value or a hand-made receipt's name means (section 8); ClickUp people are compared only by user id. A key the planning config no longer lists (a person who left) is allowed and only joins old items | Ryan Wiancko 10716339, Clay Merritt 89277286, William Surmak 95355439 (build script lines 8 to 12); aliases such as `swill-ib` and `William Surmak` |
| `state_root` | required absolute path, no default; outside every checkout; reached by every session that writes for the team (section 5) | the team's choice, for example a folder on a durable shared disk |
| `receipt_imports` | list, default empty, of `{path, iteration_id, title, start, end, handoff, default_repo}`; `path` and `handoff` absolute; `start` and `end` as `YYYY-MM-DD`, start not after end; `default_repo` optional, `<owner>/<name>`; each path listed once; each imported once by content SHA-256 (section 7) | the Iteration 3 receipt with `default_repo` `IronbellyOrg/IronClaude` and the Iteration 4 receipt, both in `/home/coder/workspaces/IronFlow/.dev/onboarding-doc-20260831/clickup/`; handoffs `.dev/iterations/iteration-3/` and `.dev/iterations/iteration-4/` of an IronClaude checkout; end dates `2026-12-06` and `2026-12-20` if they equal the receipts' `due` (UNVERIFIED); iteration ids and start dates UNVERIFIED (read them from the board) |
| `max_pages` | positive integer, default 20 (`clickup_claim.py` line 74); a complete listing holds at most `(max_pages - 1) x 100` tasks, 1900 at the default | default |
| `min_interval_seconds` | positive number, default 1.0: the least time between two writes | default |
| `writes` | `{create, update, reassign, close, comment, move}`, each boolean; `move` defaults to `false` and `true` is refused (no verb writes it, section 8); the rest default to `true`; a kind switched off is never planned, and `reassign` is offered only once C-0 has recorded that `assignees.rem` works | defaults |

### 13.3 The due date

Every item gets one due date: the iteration's last day from the planning run's `facts.json`, at `due_local_time` in the planning config's `time_zone` (an IANA zone, PLAN-DESIGN line 183, read from the planning run's `config.lock.json`), sent in milliseconds since 1970 UTC. No flag types a date, so the date always equals the board's. When the planning run records no end date, S0 stops with `E-CLK-NO-DUE-DATE`. A `due_local_time` that does not exist on the end date, or occurs twice (a daylight-saving change), is refused by S0 with `E-CLK-CONFIG-INVALID` naming `due_local_time`; the pure loader cannot make this check because it needs the end date. Iteration 4's due date was `1797760800000` ms (push script line 8), which is 2026-12-20 10:00 UTC and 04:00 US Central (both checked with `date` on 11 December 2026), so `10:00` reproduces it when `time_zone` is `UTC` and `04:00` when it is `America/Chicago`; the team's real `time_zone` is UNVERIFIED until its planning team file exists. The preview shows the date in words.

### 13.4 Looked up live, stored, and never stored

- **Looked up live at every run and recorded in `facts.json`, never trusted from an earlier run:** the token's user id (`GET /user`, the call `clickup_claim.py` makes, line 176); the target list's name, folder and statuses (`GET /list/{id}`, response shape UNVERIFIED); whether the Department field is on the list (call UNVERIFIED); the tasks of every scanned list; the statuses of every list that holds an item in `changes.json`; and, once C-0 has recorded each read, the workspace roster and the space's tags.
- **Stored:** the ids in the team file and in the mapping files under `state_root`.
- **Never stored or written anywhere:** the token. The skill text names no person, login, workspace, list, field id or iteration title; the team file holds them (the no-literal rule of PLAN-DESIGN line 265, enforced by the no-literal case of `test_iteration_clickup_protocol.py`).

### 13.5 Environment

- `CLICKUP_API_TOKEN`: required for every live step. S0 checks only that it is set and not empty; only `lib/clickup_api.py` reads its value, at the moment of a request, and sends it only in the `Authorization` header (as `clickup_claim.py` line 109 does). It is never printed, stored, logged, put in a prompt or asked for in chat.
- `CLICKUP_WORKSPACE_ID`, `CLICKUP_LIST_IDS` and `CLICKUP_MAX_PAGES` belong to `/sc:issue --claim`'s script (`clickup_claim.py` lines 12 to 15). This skill does not use them: when one is set and differs from the team file, part 0 of the preview says so and the team file wins.
- No other variable is read; the home folder is used only to expand `~`.
- Per run: `--plan-run`, `--iteration`, `--previous` and `--config` are recorded in `facts.json` and reach the approvals only through the bound machine files they shape.

### 13.6 Every refusal

| Refusal | Code | Checked by |
|---|---|---|
| no team file at the `--config` path or the default path; a pointer whose target is missing | `E-CLK-CONFIG-MISSING` | loader |
| a key not in 13.2 at any level; a required key missing; a wrong type or pattern; a file over 64 KB (the cap of `cli/issue_watch/defaults.py` line 48) or not a regular file; text that is not JSON | `E-CLK-CONFIG-INVALID`, naming the key path | loader |
| a token-shaped value anywhere (a string starting `pk_`, the form of a ClickUp personal token, `clickup_claim.py` line 9), never echoed | `E-CLK-CONFIG-INVALID` | loader |
| a pointer to a pointer, a pointer with another key, a relative `config_path` | `E-CLK-CONFIG-INVALID` | loader |
| `state_root` missing or relative | `E-CLK-CONFIG-INVALID` | loader |
| `writer` not a key of `people`; one `clickup_user_id` or one alias on two people; `due_local_time` not `HH:MM`; `priority` outside 1 to 4; a `max_pages` or `min_interval_seconds` that is not positive; `writes.move` set to `true`; a `receipt_imports` entry with a relative path, a `default_repo` not `<owner>/<name>`, a start after its end, or a path listed twice | `E-CLK-CONFIG-INVALID` | loader |
| `approver` not the planning config's approver; a person with a task and no `people` entry; a `due_local_time` that does not exist or occurs twice on the end date; `status_open` or `status_closed` not among the list's statuses; a listed receipt that cannot be read; once C-0 has recorded the read, a Department field not on the list, a tag the space lacks, or a user id not on the roster | `E-CLK-CONFIG-INVALID`, naming the key path | S0 |
| `state_root` does not exist, cannot be written, or sits inside a git checkout (a `.git` entry in it or in a folder above it) | `E-CLK-STATE-INVALID` | S0 |
| `CLICKUP_API_TOKEN` unset or empty | `E-CLK-NO-TOKEN` | S0 |
| the list cannot be read or sits in another folder | `E-CLK-LIST` | S0 |
| the token's user is not the `writer` | `E-CLK-WRITER` | S0 |
| the planning run records no end date | `E-CLK-NO-DUE-DATE` | S0 |

### 13.7 Example

Invented values for the user guide and the fixtures of `test_config.py`; the people match the example of PLAN-DESIGN section 6 (lines 247 to 250), so the two files join on `kim` and `lou`.

```json
{"schema": "iteration-clickup/1", "team_slug": "sample", "item_prefix": "Sample",
 "workspace_id": "1000001", "folder_id": "2000002", "list_id": "3000003",
 "department": {"field_id": "0b6c1d2e-3f40-4a51-8b62-7c83d94ea5f6",
                "option_id": "1c7d2e3f-4051-4b62-9c73-8d94ea5fb607", "name": "Engineering"},
 "priority": 2, "status_open": "to do", "status_closed": "complete",
 "tags": {"common": ["internal"], "feature": "story", "task": "subtask"},
 "due_local_time": "17:00", "approver": "kim", "writer": "kim",
 "people": {"kim": {"clickup_user_id": 1100001, "aliases": ["kim-sample", "Kim Sample"]},
            "lou": {"clickup_user_id": 1100002, "aliases": ["lou-sample"]}},
 "state_root": "/srv/team-share/clickup-state/sample",
 "receipt_imports": [{"path": "/srv/team-share/receipts/sample-iteration-7-receipt.json",
   "iteration_id": "8f3c2a1d", "title": "Iteration 7", "start": "2027-01-04", "end": "2027-01-15",
   "handoff": "/srv/team-share/handoffs/iteration-7", "default_repo": "sample-org/web"}],
 "max_pages": 20, "min_interval_seconds": 1.0,
 "writes": {"create": true, "update": true, "reassign": false, "close": true, "comment": true, "move": false}}
```

With the planning example's `time_zone` `Europe/Lisbon`, every item of an iteration ending on 15 January 2027 is due at 17:00 Lisbon time that day.

### Names added by this part

- `iteration-key ruling`: a value of the contract's closed `waits` list, the wait for the `iteration-key` ruling (DV-C1).
- `update`: a key of the contract's `counts`, the number of `update-text` rows (DV-C4).
- `unexpected`: the printed reason and the contract `reason` for an exception that no rule names (11.2).
- `dashboard`: the WC-3 channel (b) word, refused by `ruling approve --channel` until the dashboard answer path is released (10.3).
- `<iteration>`: the part of an item name that holds the iteration title with its first letter in lower case (DV-C7).
- `time_zone`: the planning team file's time zone key (PLAN-DESIGN line 183), read for the due date (13.3).
- `kind`, `run`, `machine`, `owner_files`: the keys of the digest projection (10.2).
- `code`, `exit`, `kind`, `steps`, `meaning`, `told`: the keys of each object of `data/error-codes.json`, and `stop`, `wait`, `finding` the values of its `kind` (11).
- `not installed`, `call failed`, `no contract`, `contract unreadable`: the reasons of the planning record's line "ClickUp: not called (<reason>)" (12.4).
- `E-ITER-OVERWRITE-REFUSED`: the planning skill's code for a run file changed outside its one writer (PLAN-DESIGN line 723), named in the change paragraph of 12.6.
- `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/hooks/test_iterplan_worker_guard.py`: the planning skill's tests (PLAN-DESIGN lines 806, 809 and 129) that the change paragraph of 12.6 extends.

### Departures from the requirements found in this part

- **DV-C1. The iteration-key wait reaches the planning skill as a wait.** REQ 9 (the outcome table, row `stopped`) says `E-CLK-ITERATION-KEY` in a `--plan-run` start writes `worker_status: failed` with that reason and no `waits`; this design writes `worker_status: partial`, `waits: ["iteration-key ruling"]`, `report_path` null, the ruling in `escalations` and the `--plan-run` command in `next` (12.3); why: the code is a wait (exit 5) that needs the approver's ruling, and as `failed` the planning skill would record "ClickUp: not called" and keep its outcome `complete`, which PLAN-DESIGN defines as "nothing waits on a person" (line 747), against the owner-accepted rule that a ClickUp wait is one `escalations` entry and makes the planning outcome `partial` (line 754).
- **DV-C2. The change paragraph for the planning design names the right rules.** REQ 9 says "The run folder's file registry (`refs/files.md`) lists one folder written by another skill, `clickup/`"; this design says the planning run folder's one-writer rule (PLAN-DESIGN line 591) and its overwrite stop `E-ITER-OVERWRITE-REFUSED` (line 723) leave `clickup/` out, and adds the contract's path to line 753 and a test that fails on any other `Skill` call (12.6); why: in PLAN-DESIGN `refs/files.md` is the skill package's file table, compared with the skill folder (line 132: "router, 18 refs, 9 scripts, 30 template files"), and the planning requirements say the same (their line 908), so it is no run-folder registry; line 753 leaves the path to this design; and the owner-accepted test against another `Skill` call is in neither line 778 nor line 806.
- **DV-C3. A byte-identical rebuild keeps its code.** REQ 7 says "A new preview (a ruling, a new planning run, a changed config) always gets new codes"; this design says a rebuild gets new codes when a bound file differs and the same code when the bound files are byte-identical, and an approval of them still holds (10.4); why: the digest recipe of REQ 7 (kind, run id, machine file, owner-file hashes) holds nothing that changes on its own, so a `--refresh` that finds nothing new rebuilds the same files and the same code, and that approval binds exactly what the owner read.
- **DV-C4. Changes to this iteration's own items go under the rollover line.** REQ 4 ("A re-run for the same iteration") says each update, reassign or close row of this iteration's items "is in the new preview and needs the new approval" without naming the line, while REQ 7 binds `preview.json` to "the exact create bodies" and has the push answer say "nothing else changes"; this design puts those rows in `changes.json` (actions `update-text`, `reassign`, `close`) under the rollover line, applied by `apply --rollover`, and adds `update` to the contract's `counts` (10.1, 10.6, 12.3); why: `changes.json` already holds the value seen at preview and the new value such a row needs, `apply --rollover` already reads before it writes, REQ 10's write allow-list already gives the rollover step `PUT` on the task ids of `changes.json`, and the push line stays creates only.
- **DV-C5. A text edited by hand is never changed by the skill.** REQ 8 (row "A text edited by hand inside one iteration") says "only a hand-made-style named action (`h-<nn>`) in a later preview could change it"; this design says nothing changes it: the text stays as the person left it and the next preview lists it (11.2); why: REQ 6 offers only `close` and `comment` as `h-<nn>` actions and never a text edit, so no named action can change a text.
- **DV-C6. Per-item states carry no code.** REQ 8 opens with "Every failure ends as a code", but its own row for a mapped item not found or not readable names none; this design says only stops, waits and failed rows end as codes, and per-item states (`missing`, `inaccessible`, `unknown`, `already-correct`) are reported by their state word in the journal, `apply-log.md` and the preview (11); why: the 31 codes are fixed, and the state word already says what happened to the item.
- **DV-C7. Item names take the iteration title, not a number.** REQ 11 (row `item_prefix`) writes the names as `<item_prefix> iteration <n>: <feature name>` and `<person name>: iteration <n>, <feature name> (<k> issue[s])` without saying where `<n>` comes from; this design writes `<iteration>`, the iteration title from `facts.json` with its first letter in lower case (13.2); why: the planning run's `facts.json` holds the iteration's id, title, start and end dates and no number (REQ 2, the intake row), and for a board title "Iteration 4" (UNVERIFIED until the planning skill reads the board) the result equals the names pushed by hand (`/tmp/it4-clickup-build.py` lines 145 and 151).
