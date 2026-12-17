# Design addendum: answer 4 revised (cap-reached row in the hook's state folder, read by `/sc:sweep`)

| Field | Value |
|---|---|
| Date | 2026-11-30 |
| Applies to | `.dev/issues/950/worker-design/design-report.md` (not rewritten; the sections it replaces are listed in section 0) |
| Input | Owner answer 4, revised, in `.dev/issues/950/worker-spec/merged-requirements.md` ("Revision of answer 4", lines 398-400): "go with the lower-risk variant: the hook writes a 'cap reached' row in its own state folder, and the coordinator's sweep reads it" |
| Status | Design only. Nothing is approved, edited, committed or pushed. Contract and sweep edits need the owner's go (section 3) |
| Grounding | Floor reads (Read, Grep) of every `file:line` cited; codegraph (`codegraph_node` symbolsOnly, index fresh at 2026-11-30T20:43:10Z, re-used from the main design run) was used only to locate symbols |

Sections: 0 What this replaces; 1 The cap row (hook side); 2 How `/sc:sweep` reads it; 3 The coordinator rule; 4 The later direct-send step; 5 The StopFailure retry; 6 Tests and acceptance criteria; 7 Work packages; 8 Verification status.

<!-- ADDENDUM-SECTIONS-BELOW -->

## 0. What this addendum replaces in `design-report.md`

`design-report.md` is not rewritten. Where this addendum and the report disagree, the addendum wins for these places only; everything else in the report stands (including section 1 "the hook never sends": the revision keeps it true).

| design-report.md place (verified by Read, 299-line file) | Replaced or extended by |
|---|---|
| 4.2 closed reason codes (line ~93) | Three codes added: `cap_row_written`, `cap_row_exists`, `cap_row_failed` (1.5) |
| 4.5 State store operations (line 115) | One operation added: `mark_cap` (1.4) |
| 5 Data model table (line 127) | One row added: `dispatch/<dispatch_id>/cap_reached.json` (1.2, 1.3) |
| 6.1 allow rule E8 (line 158) | E8 still allows, and now also triggers the row (1.1) |
| 6.2 scenario 10 (line 180) | Replaced by scenario 10 of 1.6; scenarios 15 to 17 added |
| 8 failure row "After the cap the worker stops again" (line 240) | Replaced: the stop is now visible to the sweep (2.6); still ACCEPTED that the hook cannot stop it |
| 9 work package W4 (line 251) | Extended with the row writer; new W8 and W9 (section 7) |
| 9.1 "Sweep flag" row, "Which script computes the report: UNVERIFIED" (line 265) | Now verified: the sweep is the Python package `src/superclaude/cli/sweep/`; `sc-sweep-protocol/SKILL.md` only runs it (2.1) |
| 10 traceability (line 268) | Rows added in 6.3 |
| 11 decision 4 "Cap-reached signal ... No (log only)" (line 287) | Replaced by the owner's revised answer 4 (this addendum) |
| 12 UNVERIFIED item "the sweep report's source file" (line 291) | Removed; new items in section 8 |

Out of this addendum's scope but visible in the same file: decisions 3 and 5 of section 11 were answered "Yes" by the owner (`merged-requirements.md` lines 391 and 393), so their defaults in the report are superseded by those answers.

## 1. The cap row (hook side)

### 1.1 When it is written

At the first Stop event, in `enforce` mode, of a verified dispatch where rule E8 is the rule that lets the stop through: two blocks are already reserved, no earlier allow rule (E1 to E7) matched, and the worker is stopping anyway. This is the moment the hook has nothing left to do, so it is the moment the coordinator should learn about.

Rejected alternative: writing it when the second block is reserved. The worker is then still being steered by the hook and may recover; the row would raise a signal that the next turn often makes false.

In `log` mode no slot is ever reserved (design-report 5, "log mode never reserves"), so E8 cannot match and no row is written; `decisions.jsonl` still records the would-be code.

### 1.2 Where

`~/.claude/state/worker-stop/dispatch/<dispatch_id>/cap_reached.json` (NEW). The dispatch directory already exists in the design (state file, event log, lock directory; permissions 0700 for directories and 0600 for files; symlinks and foreign owners rejected). One file per dispatch, fixed name. A re-engaged worker has a new dispatch ID and so its own directory and its own possible row.

### 1.3 Content (one JSON object, closed keys, no free text)

| Key | Value | Rule |
|---|---|---|
| `version` | `1` | integer |
| `kind` | `"stop_cap"` | the StopFailure hook uses another kind (section 5) |
| `dispatch_id` | `ctx_` plus 12 lowercase hex | same shape as `DISPATCH_ID_RE` (`src/superclaude/cli/sweep/probes.py:52`); equals the directory name |
| `task_id` | `task_` plus 12 lowercase hex | taken from the verified Orca row |
| `time` | UTC `YYYY-MM-DDTHH:MM:SSZ` | when the row was written |
| `blocks` | `2` | integer |
| `reason_codes` | array of 1 to 3 strings | from the closed set `cap_reached`, `B1`, `B2`: `cap_reached` first, then the causes that were blocked |
| `mode` | `"enforce"` | only enforce writes |

Not stored: transcript text, ask message IDs, tokens, report contents, environment values. Expected size under 400 bytes.

### 1.4 How it is written (K9, under the dispatch lock)

New K9 operation `mark_cap(dispatch_id, causes)` returning `written`, `exists`, `contended` or `failed`:

1. Runs inside the same lock that guards `reserve`, after `blocks` is read as 2.
2. If `cap_reached.json` exists: `exists`, no write.
3. Otherwise write a temporary file in the same directory (0600), flush and fsync it, publish it to the final name with a **no-replace** link, remove the temporary file, and fsync the directory where the platform allows. The no-replace publish, not a variable in memory, is what makes the row once per dispatch even with two hook processes.
4. A crash before the publish leaves only a temporary file, which readers never open (a reader looks only at the fixed name) and the 14-day cleanup removes with its directory. The next E8 stop writes the row.
5. Lock contention or any write failure: `contended` or `failed`; the stop is allowed as before; the decision log records `cap_row_failed`. A failed row never changes the allow decision.
6. The row is never overwritten and never deleted by the hook before the 14-day cleanup removes the whole directory.

The hook still makes no Orca call for this and sends no message anywhere: K5 and the "Orca messages: None" row of 4.1 are unchanged.

### 1.5 Closed reason codes added to 4.2

`cap_row_written`, `cap_row_exists`, `cap_row_failed`.

### 1.6 Scenarios (replace 6.2 scenario 10; add 15 to 17)

| # | Scenario | Path | Result |
|---|---|---|---|
| 10 | Worker blocked twice, then stops again (enforce) | E8 | allow; row written once; log `cap_row_written`; later stops log `cap_row_exists` and write nothing |
| 15 | Same worker in `log` mode | no reservation, E8 never matches | no row; the log keeps the would-block rows |
| 16 | Two hook processes reach E8 together | lock plus no-replace publish | one row, one `written` and one `exists` or `contended` |
| 17 | Crash between temporary file and publish | temporary file only | no row; next E8 stop writes it |

## 2. How `/sc:sweep` reads it

### 2.1 Facts about the sweep (verified), including one correction to the task text

- `/sc:sweep` runs the Python package `src/superclaude/cli/sweep/` (`classify.py`, `commands.py`, `ledger.py`, `models.py`, `probes.py`, `report.py`). The skill file only runs it: `src/superclaude/skills/sc-sweep-protocol/SKILL.md:4` allows `Bash(superclaude sweep run:*)`, `Bash(uv run --frozen --no-sync superclaude sweep run:*)` and `Read`.
- The "ALLOWED lists" in `probes.py` are **subprocess argv lists**: `ALLOWED_ORCA` (`probes.py:54`, 12 templates, 7 verbs, pinned by `tests/sweep/test_probes_allowlist.py:387`) and `ALLOWED_GIT` (`:87`). They do not govern file reads. A file read is bounded only by: the module rule "every `open` is a read" (`probes.py:5-8`); `_inside` (`:653`, re-resolves symlinks and demands the path stay under a root); a size cap (`CONTRACT_LIMIT` 1 MiB, `:105`); `_stable` (`:671`, re-reads once when size or mtime changed, else a "conflict" failure); and tests. The only other path list is the `inputs` tuple at `commands.py:260-264`, used by `_check_output` (`:99`) to refuse a report folder that overlaps an input folder.
- The sweep has no owner or mode check on any file today (a search of `probes.py` for `st_uid`, `S_IMODE` and `symlink` found only the comment at `:654`). Every check in 2.3 beyond `_inside`, size and `_stable` is new.
- Precedent for a read outside the checkout root: `_tab_map` (`probes.py:951`) reads `<state>/ccsession/orca-tabs/` with `state = XDG_STATE_HOME or ~/.local/state` (`:1604-1606`) and `collect` records one `SourceCoverage` row for it (`:1608-1615`).

### 2.2 The read that is added, and its allow-list

One new function in `probes.py` (name proposed: `_cap_rows`, NEW), called once from `collect` (`probes.py:1557`) after the tab-map block (`:1607-1615`) and before `SweepInput` is built (`:1618`). It reads **one path pattern and no other**:

`<home>/.claude/state/worker-stop/dispatch/<dispatch_id>/cap_reached.json`

- `<home>` is `Path.home()` (as `probes.py:1605` and `commands.py:255` do), not the XDG state folder: the hook writes under `~/.claude/state/`, next to the launch-level store.
- `<dispatch_id>` is taken only from an Orca row the sweep already read (`orca_rows` from `_orca_reads`, `probes.py:1566`) and must `fullmatch` `DISPATCH_ID_RE` (`:52`). The function never lists a directory, so a row for a dispatch with no Orca row is never opened, and a planted directory name is never followed.
- Only rows whose Orca outcome is not settled are read (`_settled`, `classify.py:114`, is the test); a finished worker needs no cap signal.
- The path constant is the allow-list. A second fixed name for the StopFailure row (`retry_cap_reached.json`, section 5) is the only possible addition.
- No new `ALLOWED_ORCA` or `ALLOWED_GIT` entry, no new subprocess. The 12-template pin (`test_probes_allowlist.py:387`) stays true. The new string constants must not equal a forbidden verb: `tests/sweep/test_probes_allowlist.py:530` scans every string constant of `probes.py` against `FORBIDDEN_VERBS` (`:89-102`: `check`, `ask`, `reply`, `send`, `inbox`, `open`, `worker-start`, `task-create`, `task-update`, `dispatch`, `stop`, `rm`). `"stop_cap"`, `"retry_cap"`, `"cap_reached"`, `"B1"` and `"B2"` are safe.
- The read is bounded by the existing time budget: before each file the function checks `budget.spent()` (`probes.py:259`) and records `time budget reached` as the unscanned reason (`TIME_BUDGET_REASON`, `models.py:84`).
- `commands.py:260-264` gains `home / ".claude" / "state" / "worker-stop"` in the `inputs` tuple, so `--output` cannot overlap it.

### 2.3 Trust checks (in this order; any failure ignores the row and records an unscanned reason, never an exception, never "absent")

| # | Check | Reason text on failure |
|---|---|---|
| 1 | Dispatch ID fullmatches `DISPATCH_ID_RE` and equals an unsettled Orca row's `dispatch` (`models.py:123`) | not read (no row to join) |
| 2 | `~/.claude/state/worker-stop`, its `dispatch` folder and `dispatch/<id>` are directories by `lstat` (a symlink fails), owned by the sweep's effective user, with no group or other permission bits (`mode & 0o077 == 0`) | `cap row folder not trusted` |
| 3 | `cap_reached.json` is, by `lstat`, a regular file (not a symlink, pipe or device), owned by the effective user, with `mode & 0o177 == 0` (0600 or stricter) | `cap row file not trusted` |
| 4 | `st_size` at most 4096 bytes (NEW constant `CAP_ROW_LIMIT`; the 1 MiB `CONTRACT_LIMIT` is far too large for a file of about 400 bytes) | `cap row over 4096 bytes` |
| 5 | Opened without following a link, read once through `_stable` (`probes.py:671`), decoded as strict UTF-8; `_inside(path, <state root>)` re-confirmed (the `_tab_map` pattern, `:964`) | `cap row not readable` or the `_stable` conflict text |
| 6 | Strict parse: a JSON object with exactly the eight keys of 1.3; `version` 1; `kind` in `stop_cap`, `retry_cap`; `blocks` the integer 2 for `stop_cap`; `reason_codes` only from the closed set; `mode` `enforce`; ID patterns as in 1.3 | `cap row malformed` |
| 7 | `dispatch_id` in the file equals the folder name and the Orca row's dispatch | `cap row dispatch mismatch` |
| 8 | `time` parses with `parse_time` (`probes.py:475`), is at most 60 s after `ctx.now` (a later time is a clock fault; the sweep already has a "timestamp in the future" note for transcripts, `classify.py:83`), and is not before the Orca row's `dispatch_started` minus 60 s when that is known | `cap row time not credible` |

`task_id` is shown but not compared: `OrcaObservation` (`models.py:122-150`) carries no task field today, so v1 states that and does not invent a join. (A later change could add `task` from the `worker-list` row's `taskId`, observed on 2026-11-30.)

Every printed field is pattern-checked (no free text) and still goes through `sanitize` and `cell` (`report.py:571`, `:604`; `CELL_MAX` 200 at `:24`).

### 2.4 Model additions (no change for any other row)

- `CapRow` (NEW frozen dataclass in `models.py`): `dispatch`, `task`, `time`, `blocks`, `reason_codes`, `kind`, `mode`.
- `SweepInput` (`models.py:275`) gains `cap_rows: tuple[CapRow, ...] = ()` as its last field; `SessionRow` (`models.py:190`) gains `cap: CapRow | None = None` after its defaulted fields; `classify_all` attaches it where it builds each Orca row (`classify.py:901-914`).
- `JSON_SCHEMA_VERSION` (`models.py:18`) stays 1: rows already carry `rule`, `evidence` and `notes`, and sources carry `name`, `coverage`, `unscanned` (`report.py:635-663`).

### 2.5 The class it feeds: `could not determine`, never `idle`, never `finished`

A new rule `Rule("cap_reached", _rule_cap_reached)` goes into `RULES` (`classify.py:346-356`) **between `waiting_signal` and `working`**. Rules 1 to 4 (blocked contract, Orca exit proof, fenced, waiting signal) keep precedence. It matches only when all hold:

- `row.cap` is a verified row (2.3) and `row.orca` exists and is not settled;
- the worker has not resumed: the transcript's last activity (`_last_activity`, `classify.py:794`) is not later than the row's `time` plus 60 s, or no transcript is joined. If the transcript shows later activity the rule returns nothing and the row is classified as today.

It returns `C_UNKNOWN` (`could not determine`) with rule `cap_reached`, evidence "cap row `<kind>` for `<dispatch>`: blocks 2 at `<time>`; reason codes `<codes>`; Orca liveness `<v>`, outcome `<o>`; last transcript activity `<ts or none>`", and the note "hook cap reached: probe the worker (L1); not proof of a stall".

Why not `idle`:

1. The only idle rule, `_rule_idle` (`classify.py:296-312`), is for person sessions (`person_started is True and orca is None`).
2. `_sessions` leaves idle rows out of the Sessions table (`report.py:408`), and "Historical sessions" prints only ID, last activity and evidence (`report.py:479-498`); a cap note would be hidden.
3. The sweep cannot read a screen (no screen read is in `ALLOWED_ORCA`), and the contract's idle state S3 needs "the screen shows an empty prompt" (`WORKER-CONTRACT.md:124`).

Why never `finished`: the `finished` rule needs an Orca settled outcome plus a parsed contract (`classify.py:273-292`); the new rule requires the row to be unsettled, so it cannot create or displace a `finished`. Why never `stalled (proved)`: only Orca's stall proofs make a worker stalled (`WORKER-CONTRACT.md:307`).

### 2.6 What the report shows (all existing places; the report stays read-only and local)

| Place | What appears |
|---|---|
| Source coverage (`report.py:215-230`) | New row `worker-stop cap rows`: coverage `<n> rows`, or `unscanned: <reason>`, like the tab-map row (`probes.py:1608-1615`) |
| Could not determine (`report.py:328-351`) | ID, rule `cap_reached`, evidence above, note |
| Sessions (`report.py:406-444`) | Same row with class `could not determine`; Next inspection from `NEXT_INSPECTION` (`report.py:54-68`) gets `"cap_reached": "run the L1 probe of S13 (worker-show, transcript tail, screen read); the row is a trigger, not proof"` |
| Shift Brief (`report.py:501-516`) | Counted among "could not determine" |
| What I could not determine (`report.py:519-539`) | Any unscanned reason from 2.3 |
| JSON v1 (`report.py:615-663`) | Through the existing `rule`, `evidence`, `notes` and `sources` keys |

The sweep recommends nothing, as before (`WORKER-CONTRACT.md:307`): the note says "probe", not "retry" or "stop".

### 2.7 Replacement text for design-report 8, row "After the cap the worker stops again"

| Failure | Component | Handling | Residual risk |
|---|---|---|---|
| After the cap the worker stops again | K7, K9, sweep | E8 allows; K9 writes `cap_reached.json` once; the next `/sc:sweep` shows a `cap_reached` row under `could not determine`; the coordinator probes (S13) | ACCEPTED (INV-019): the hook still cannot stop the worker, and a sweep that is not run does not see the row |

## 3. The coordinator rule: a cap row is a trigger to probe, never proof of a stall

### 3.1 The row to add (source file `src/superclaude/core/WORKER-CONTRACT.md`, after the S12 row at line 133, inside the table that starts at line 119)

| State | Trigger | Response |
|---|---|---|
| S13 hook cap reached | The `/sc:sweep` report shows rule `cap_reached` for a dispatch: the worker-stop hook spent its 2 blocks and the worker stopped again (or, kind `retry_cap`, the StopFailure retries ended). The row is a hint from a file, not an Orca fact | L1 only (read-only: `worker-show`, `worker-read --source transcript`, a screen read, the contract `stat`), once when the row is first seen and again only after 15 minutes or a semantic change; then act as the state the probe shows (S3, S5, S6, S9, S12). Never L2, L3 or L4 on the row alone. The row never makes a worker stalled (WC-10) |

Why S-row and not only the sweep paragraph: the table is where triggers and responses live, and the L1 row (`WORKER-CONTRACT.md:155`: "Read-only ... | A trigger fired | Every sweep; at most 2 costly probes per triggered worker per sweep") only says that a trigger is needed. The 15-minute re-probe keeps a row that never expires inside a dispatch from causing an L1 probe on every 5-minute sweep (the existing starting value is "a read-only probe after 10 minutes with no semantic change", `:117`).

### 3.2 One sentence in the sweep paragraph (the paragraph at line 307)

After "anything else it cannot prove is could not determine." add: "A `cap_reached` row in the report is a trigger for an L1 probe under S13 and never proof of a stall."

### 3.3 What does not change

- **WC-7** (`WORKER-CONTRACT.md:61`): lifecycle messages are sent only by the worker's top-level session. The hook sends nothing and the row is a file, so WC-7 is untouched. It would change only at the later direct-send step (section 4).
- **The launch guard** (`src/superclaude/hooks/scripts/launch-level-guard.sh`, registered under `UserPromptSubmit` and `PreToolUse`, `hooks.json:44,84`): it checks tool calls and prompts of a bound session, including the "no address flag" rule for `orca orchestration send` (`launch-level-guard.sh:515-545`). A Stop hook writing a file is neither, and the hook never touches `~/.claude/state/launch-level/` (a test pins this, 6.1).
- **WC-10, the L-ladder caps, "the sweep recommends nothing"** (`:307`), and the rule that the person-started sessions are never messaged.

### 3.4 How the contract change is carried

- One edit to the source contract (row S13 plus the sentence); the installed copy `~/.claude/WORKER-CONTRACT.md` (359 lines) is older than the source (375 lines) and updates through `superclaude install`. The new text names no `src/superclaude/` path, so it is safe to install elsewhere.
- `tests/skills/test_worker_contract.py` pins contract phrases in groups; the S rows are pinned in the group `liveness-sweep-and-states` (`:212-222`). Add a group `liveness-cap-row` with the S13 row start and the sentence of 3.2.
- This is a contract change, so it needs its own plan and the owner's go. This addendum edits nothing.

## 4. The later direct-send step (documented, not designed to build)

The owner kept it as a later step. It becomes possible only when every gate below is met:

| Gate | Condition | Evidence needed |
|---|---|---|
| G1 | Phase P2 proves an Orca call works from inside a hook subprocess: `orca_exit=0` for `dispatch-show` from the hook shell (already required before `enforce`), and the same for the send verb | P2 log rows |
| G2 | Exactly one message per task: the existing cap row is the "once" guard; a `cap_sent` marker is created with the same no-replace publish **before** the send and is never removed, so a crash after the marker may lose the message but never repeats it | Test: two hook processes and a crash between marker and send |
| G3 | WC-7 change: WC-7 allows lifecycle messages only from the top-level session (`WORKER-CONTRACT.md:61`); a hook-sent message is not sent by that session, so the contract needs one explicit hook-sender exception and a named message type | Contract edit plus its test group |
| G4 | Launch-guard check: the guard sees only prompts and tool calls (`hooks.json:44,84`), so a hook's own subprocess is probably outside it. UNVERIFIED; P2 must run one send from a hook in a bound worker. If it is blocked, the change is one allow row | P2 observation |
| G5 | Message type and receiver: no `--to` (Orca's default is the owning Run mailbox, `WORKER-CONTRACT.md:67`); candidate type `escalation`, which the coordinator already answers with L1 then L5 and checks against the sender's Task and Dispatch IDs (`:109`, `:111`). A `status` is only logged (`:111`), so it would not act as a trigger | Contract text; coordinator wake test |
| G6 | The row stays: the file row remains the fallback and the sweep path is unchanged; a failed send logs `send_failed` and changes nothing else | Test |
| G7 | The owner's go at that time | Recorded in chat |

Until G1 to G7 hold, nothing in section 1 or 2 changes.

## 5. The StopFailure retry (owner answer 3)

- **What exists:** owner answer 3 (`merged-requirements.md:391`) asks for a retry message within 60 seconds after the final built-in retry, then every 5 minutes, with a cap or end condition (item b) and coordination with issue 901 (item c). I found no StopFailure design in `.dev/issues/950/` (the folder holds the issue files, `worker-spec/` and `worker-design/` only), so "as designed" can only mean the owner's wording. This addendum does not design the retry loop.
- **Does it need the same row? Yes, for its end condition.** When the retries stop (cap or end condition reached), the coordinator must be able to learn that the hook gave up, exactly as for the stop cap. Use the same mechanism, not a new one:
  - the same dispatch folder, a second fixed file name `retry_cap_reached.json`, written once by the same `mark_cap` publish (kind `retry_cap`);
  - schema: the keys of 1.3 with `retries` (integer, the number of retries sent) in place of `blocks`, and `reason_codes` from `retry_cap_reached`, `api_error`; the sweep reader holds two closed key sets, selected by `kind`;
  - the same sweep read, trust checks, rule `cap_reached`, class `could not determine`, and S13 row (its note says "retry cap reached"; the follow-up state after the probe is S12, the API-error halt);
  - the same limits: the hook sends nothing to the coordinator.
- **Open and not settled here:** whether a StopFailure hook can send a message to the worker or continue the turn (owner item a: UNVERIFIED, the docs were not re-read in this run); the end condition and number of the 5-minute repeats; which of the hook and issue 901 owns the retry and how they avoid a double send (issue 901 was not read). The row gives the 901 side one read-only fact, "the hook gave up", before the coordinator pokes.
- **If the retry hook later sends directly:** the gates of section 4 apply to it unchanged.

## 6. Tests and acceptance criteria

### 6.1 Hook side (`tests/hooks/test_worker_stop_guard.py`, added to the groups of design-report 7.4)

| Case | Expected |
|---|---|
| Enforce, 2 blocks reserved, worker stops again | `cap_reached.json` exists once; keys exactly as 1.3; mode 0600; folder 0700; `blocks` 2; `reason_codes` begin with `cap_reached`; log `cap_row_written`; no Orca call and no output other than the allow |
| Third and later stops | file unchanged (same bytes and mtime); log `cap_row_exists` |
| Log mode with the same history | no file |
| Fewer than 2 blocks | no file |
| Settled, fenced, S6 or `stop_hook_active` stops | no file |
| Two hook processes at once | one file; one `written`; the other `exists` or `contended` |
| Crash between temporary file and publish (kill after the temporary write) | no final file; next E8 stop writes it |
| Write failure (read-only folder) | stop still allowed; log `cap_row_failed`; no output |
| File content | no transcript text, no ask IDs, no environment values |
| 14-day cleanup | removes the whole dispatch folder with the row |
| Isolation | the script never touches `~/.claude/state/launch-level/` |

### 6.2 Sweep side (`tests/sweep/`, with a conftest helper like `tab_entry`, `tests/sweep/conftest.py:345`)

| Case | Expected |
|---|---|
| Valid row, unsettled live row, transcript idle since the row | rule `cap_reached`, class `could not determine`, note present, source row `worker-stop cap rows` = `1 rows` |
| Row for a dispatch with no Orca row | not read; no source row for it |
| Orca row settled | stays `finished`; the file is not read |
| Rules 1 to 4 would match (blocked contract, exit proof, fenced, waiting signal) | those rules win |
| Transcript activity later than the row time plus 60 s | classified as today (`working`) |
| Transcript not joined | rule matches, evidence says "last transcript activity none" |
| Symlinked file, symlinked state root, dispatch folder or file; FIFO; directory in place of the file | ignored, unscanned reason |
| Wrong owner (monkeypatched `lstat`); mode 0644, 0660 and 0700 on the file; group-writable folder | ignored, unscanned reason |
| Size 4097 bytes | ignored, `cap row over 4096 bytes` |
| Invalid UTF-8, bad JSON, extra key, missing key, wrong type, bad ID pattern, unknown reason code, `blocks` 3 | ignored, `cap row malformed` |
| File's `dispatch_id` differs from the folder or the Orca row | ignored, `cap row dispatch mismatch` |
| `time` more than 60 s in the future, or before the dispatch start minus 60 s | ignored, `cap row time not credible` |
| File changes during the read | `_stable` conflict reason, ignored |
| Time budget spent | remaining reads skipped with `time budget reached` |
| Report | row appears in Could not determine, Sessions (with Next inspection text), Shift Brief count and Source coverage; JSON carries it in `rows` and `sources`; `JSON_SCHEMA_VERSION` still 1 |
| Read-only proof | snapshot test over the fake HOME (`tests/sweep/test_readonly.py:312-355`, `paths` includes `sweep_root.home`) with a cap row in place: no change to any file except the one report |
| Allow-list pins | `test_allowed_orca_is_exactly_the_twelve_templates` (`test_probes_allowlist.py:387`) and `test_probes_source_holds_no_write_verb_even_as_a_string` (`:530`) still pass |
| Output overlap | `--output` inside `~/.claude/state/worker-stop` is refused (new case beside the existing input-folder rule, `commands.py:113-122`; no existing test names it) |

### 6.3 Contract side and traceability (rows to add to design-report 10)

| Requirement | Components | Tests |
|---|---|---|
| Revised answer 4: the hook writes a cap row, the sweep reads it | K9 `mark_cap`; `_cap_rows`; rule `cap_reached`; report places in 2.6 | 6.1 and 6.2 |
| WC-7 and the launch guard unchanged | no sender; no Orca call | 6.1 isolation case; no new `ALLOWED_ORCA` entry |
| Coordinator probes on a row, never acts on it | contract row S13 and the 3.2 sentence | `tests/skills/test_worker_contract.py` group `liveness-cap-row` (3.4) |

### 6.4 Acceptance criteria for this addendum

- **AC-A1** In `enforce`, a worker blocked twice that stops again leaves exactly one `cap_reached.json` in its dispatch folder with the 1.3 keys, mode 0600; in `log` mode no file is written.
- **AC-A2** The hook makes no Orca call and sends no message when it writes the row; the `Orca messages: None` rule of 4.1 holds.
- **AC-A3** `/sc:sweep` shows that dispatch as `could not determine`, rule `cap_reached`, with the note, in Sessions, Could not determine and Source coverage; it never shows `idle`, `finished` or `stalled (proved)` because of the row.
- **AC-A4** Every trust check of 2.3 has a failing-case test that ends as an unscanned reason, never a crash and never a silent "absent".
- **AC-A5** The sweep adds no subprocess verb and writes nothing outside its one report (the 12-template pin and the snapshot test pass).
- **AC-A6** The contract has row S13 and the 3.2 sentence, pinned by a test, and WC-7 and the launch guard are byte-for-byte unchanged.
- **AC-A7** The direct-send step is not built before G1 to G7 hold.

## 7. Work packages added to design-report 9

| WP | Content | Depends on | Exit check |
|---|---|---|---|
| W4 (extended) | Add K9 `mark_cap`, the closed codes of 1.5, the schema of 1.3, and the 6.1 tests to the existing state-store package | W2, W3 | 6.1 passes; AC-A1 and AC-A2 |
| W8 | Sweep read: `CapRow` and the two model fields (2.4); `_cap_rows` and its call in `collect` (2.2); the trust checks (2.3); rule `cap_reached` (2.5); report places and `NEXT_INSPECTION` text (2.6); `inputs` tuple entry; conftest helper; the 6.2 tests | The file format of 1.3 frozen (it can start as soon as 1.3 is agreed; it does not need the hook code) | `tests/sweep/` passes, including the snapshot and the two allow-list pins; AC-A3 to AC-A5 |
| W9 | Contract: row S13 and the 3.2 sentence in `src/superclaude/core/WORKER-CONTRACT.md`, plus the pinned test group `liveness-cap-row` | The owner's go; lands with or before W8 is released, so the coordinator has a rule before the sweep shows the row | `tests/skills/test_worker_contract.py` passes; AC-A6 |
| W10 | Direct send (section 4) | G1 to G7 | Not scheduled |
| StopFailure plan | The retry loop and its `retry_cap_reached.json` row (section 5) | Owner answer 3 details (a) to (c) | Its own plan |

## 8. Verification status

| Class | Items |
|---|---|
| Verified by Read in this run | `merged-requirements.md:385-400`; `src/superclaude/cli/sweep/probes.py` lines 1-115, 646-690, 844-865, 951-985, 1557-1635; `models.py` 76-125, 120-216, 250-316; `classify.py` 110-122, 252-390, 794-798, 824-848, 887-966; `report.py` 54-72, 215-232, 328-352, 387-449, 479-545, 615-694; `commands.py` 96-132, 244-302; `src/superclaude/skills/sc-sweep-protocol/SKILL.md:4`; `tests/sweep/test_probes_allowlist.py` 86-120 and 528-541; `tests/sweep/test_readonly.py` 296-355; `tests/skills/test_worker_contract.py` 200-226 and 300-310; `src/superclaude/core/WORKER-CONTRACT.md` lines 61, 67, 98-120, 133-136, 153-155, 307; `src/superclaude/hooks/hooks.json` events; `launch-level-guard.sh` 333-340 and the `--to` handling at 515-545 (grep); `design-report.md` headings and the rows named in section 0 |
| Corrections to the task text | The "ALLOWED lists" in `probes.py` are subprocess argv lists, not file paths; the file-read bound is the per-reader checks plus the `inputs` tuple in `commands.py` (2.1) |
| UNVERIFIED | Behaviour of `orca`, the environment and the file system view from inside a hook subprocess (gated for the hook itself in P2); that the coordinator and the hook run as the same account (the check in 2.3 uses the sweep's effective user; a single account is assumed in this workspace); whether `tests/sweep/test_cli_contract.py` pins anything about row keys beyond `JSON_SCHEMA_VERSION` (not read; run the whole `tests/sweep/` folder in W8); the exact shape of the conftest helpers beyond the `tab_entry` docstring (`conftest.py:345`); the `worker-list` `taskId` field as a later join (observed only in a worker shell on 2026-11-30); a StopFailure hook's ability to send or continue (owner item a); issue 901 (not read); that a Stop hook's subprocess is outside the launch guard (G4) |
| Not done by this addendum | No edit to `design-report.md`, code, tests, the contract or the sweep; no commit, push or GitHub write; no Orca message about the cap |
