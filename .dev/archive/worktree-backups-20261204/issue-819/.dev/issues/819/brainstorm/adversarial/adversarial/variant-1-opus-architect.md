# Spec variant 1 (architect): W11, one automatic retry of an unknown launch through Orca's operation id

Issue 819, umbrella 717, follow-up FU-8. Stage: spec. No code, no live Orca call. Evidence labels: VERIFIED = read in a repo file in this session; UNVERIFIED = read only in Orca's installed JavaScript (enrichment file) or in the design's quotation of Orca help, settled only by the live test FU-1.

## 1. Goal and non-goals

**Goal.** When a claim launch ends `unknown` and Orca gave an operation id, the watcher replays that launch once with `--retry-launch <id>`, so one session exists and the entry leaves `unknown` without a person, or is reported with a clear reason why it cannot.

**Non-goals.**
- No fresh launch for an `unknown` entry, ever (Orca's own rule, UNVERIFIED; the watcher's promise, VERIFIED design NG-5 line 76).
- No second retry, no loop, no retry for an entry whose stored `operation_id` is null.
- No change to the first launch, the day cap, the lease, or the `reset` verb.
- No new config key. The retry switch is a reviewed code constant, as `GOVERNED_LEVELS_ALLOWED` is today (VERIFIED `launch.py:49-62`).
- Not deciding Q2 (section 7).

## 2. Functional requirements

- **FR-1 Eligibility.** A retry is attempted only when all hold: the gate constant is True; the entry is `unknown`; `operation_id` passes `OPERATION_ID_PATTERN`; no retry was spent; no claim marker was found this cycle; `launch_cwd` equals the configured worktree; the kept prompt exists and passes `PROMPT_PATTERN`; at least the settle wait has passed since the entry became `unknown`; the entry's `pending_at` is younger than the retry age limit; the issue still passes the same approval and origin checks a fresh launch needs.
- **FR-2 One retry.** The record marks the retry spent and saves it durably before the Orca call. A crash after that save never yields a second retry.
- **FR-3 Same command.** The retry argv is the form Q2 approves, built from the stored `launch_cwd` and the kept prompt, run with `cwd` = `launch_cwd`. The prompt is not rebuilt from the current Project item.
- **FR-4 No day-cap charge.** The retry changes neither `consumed_at` nor `launches`.
- **FR-5 Outcome mapping.** Each retry reply moves the entry exactly as in the table of section 3.3; no reply can put the entry in a state from which T-4 (a fresh `pending`) is reachable.
- **FR-6 Marker first.** In the retry cycle the claim-marker read runs before any retry; a hit records `claimed` (T-10) and no retry starts.
- **FR-7 Deadline.** The retry starts only when `Deadline.launch_allowed()` is True and `timeout_for` returns a number; otherwise it waits for the next cycle without spending the retry.
- **FR-8 Status.** `status` shows, per `unknown` entry, whether the retry is pending, spent (with its reason and time), or not possible (with why). It writes nothing.
- **FR-9 Audit.** Each retry writes one decision line with a closed reason from section 3.3.
- **FR-10 Gate closed means today's behaviour.** With the gate False, the cycle, store and `status` behave byte-for-byte as now (apart from the schema version).

## 3. Design direction

### 3.1 Where the retry runs: the next cycle, not the same one

Recommendation: next cycle, at the existing `unknown` branch of examine.

Reasons (all VERIFIED unless marked):
- The cycle budget does not fit two launches. `LAUNCH_CUTOFF_S` is 120 s, `LAUNCH_TIMEOUT_S` 120 s and `DEADLINE_TOTAL_S` 240 s (`cycle.py:40-43`). A lost reply often is the 120 s timeout, after which `launch_allowed()` (`cycle.py:454-456`) is already False.
- NG-5 forbids an in-cycle retry by name (design line 76); keeping that clause intact shrinks the design change to "automatic Orca retry".
- The next cycle already reads claim markers for `unknown` entries before anything else (`cycle.py:1117-1128`): today a miss ends in `_Skip("already_dispatched")`. W11 replaces that skip, for an eligible entry only, with the retry step. The marker read is the cheapest proof that a session exists.
- A settle wait gives a session that did start time to post its marker. Proposal: `RETRY_SETTLE` = 10 minutes after the `unknown` write, a constant beside `BACKOFF` in `record.py`.
- Age limit: `RETRY_MAX_AGE` = 24 hours from `pending_at`. It sits inside Orca's replay window of about 48 hours (UNVERIFIED) and matches `STALE_AGE_S` = 86400 (`cycle.py:46`), so an entry is either retried or shown as stale, never both silently.

### 3.2 How the record remembers the spent retry

A new nullable `Entry` field, `retry_at: datetime | None`. Null means not spent; a time means spent and when.

Why not reuse `launches`: `validate` rejects any `launches` outside {0, 1} and requires an exact key set (VERIFIED `record.py:189, 197`), so either choice changes the schema; an explicit field is the one a later reader understands. This is `SCHEMA_VERSION` 3 with one step registered in the existing `migrate` chain (VERIFIED `record.py:284-298`), which adds `retry_at: null` to every entry.

New transitions, each one pure function and one test row, following section 7.4's style (design lines 481-499):

| # | From | Trigger | To | Fields | Function |
|---|---|---|---|---|---|
| T-14 | `unknown`, `retry_at` null | eligible (FR-1) | `unknown` | `retry_at` = now, `last_reason` `retry_started` | `record.mark_retry_started` |
| T-15 | `unknown`, `retry_at` set | retry outcome (3.3) | per table | `last_reason`, maybe `lease_expires_at` | `record.mark_retry_outcome` |

T-14 is the write-ahead record, saved before the Orca call, exactly as `pending` is saved before the first launch (VERIFIED `cycle.py:1329-1343`). T-10 and T-13 stay unchanged, so `claimed` and `reset` still work after a spent retry.

### 3.3 What each Orca reply does to the entry

| Retry reply (shapes UNVERIFIED) | Entry after | `last_reason` |
|---|---|---|
| Exit 0, JSON, id at the success path equal to the stored id | `launched`, new 60-minute lease; then T-10 or T-9 as today | `retry_launched` |
| Same, but a different id | `unknown` | `retry_id_mismatch` |
| Timeout, non-JSON, or reply lost again | `unknown` | `retry_unknown` |
| Refusal `agent_session_operation_unknown` or `agent_session_operation_expired` | `unknown` | `retry_refused` |
| Refusal Orca classes `failed` (proves nothing started) | `abandoned` | `retry_failed` |
| Spawn error (Orca never ran) | `unknown` | `retry_spawn_error` |

Two deliberate choices:
- The issue text says "ends `claimed` or `failed`". The record's `failed` state must not be used: `failed` is the doorway to T-4, a fresh `pending` and a new session, and `validate` already rejects `failed` with `launches` 1 (VERIFIED `record.py:227-228`). A proven failure goes to `abandoned`, from which only a person's `reset` reopens the issue.
- Any reply the watcher cannot classify falls to the `unknown` rows. The `failed` row exists only once FU-1 records the real refusal codes; until then the mapper never returns it.

New audit reasons (the six above plus `retry_started`) join the closed reason table; record membership is pinned by tests, not by `validate` (VERIFIED `record.py:240-242`).

### 3.4 Changes per file (extension scaffolding)

- **`launch.py`.** `AUTO_RETRY_ALLOWED = False`, a reviewed-commit gate like `GOVERNED_LEVELS_ALLOWED`. `MAX_LAUNCH_RETRIES = 1` as a named constant, not config. `retry_argv` stays the single argv builder (its form set by Q2). A new pure `retry_outcome_of(result, expected_id) -> RetryOutcome`, separate from `outcome_of`, with a closed detail set and the table above as its test table. `Launcher` gains `retry(orca, cwd, prompt, operation_id, timeout)`; `OrcaLauncher` implements it through the injected runner, so tests use the existing fake. No new text reaches `--prompt`.
- **`record.py`.** `retry_at` field, schema 3 and its migration, `RETRY_SETTLE`, `RETRY_MAX_AGE`, T-14, T-15, and a pure `retry_due(entry, now) -> str | None` that returns None when due or the reason it is not. One function holds every time and state rule, so a later change of policy touches one place.
- **`cycle.py`.** In the `launched`/`unknown` branch (around `cycle.py:1117-1128`), after a marker miss: if the gate is True and `retry_due` is None, run a `_retry` step that reuses `_launch`'s probe, revalidation, origin and deadline guards (`cycle.py:1271-1318`), writes T-14, saves, calls `launcher.retry`, and records T-15. `_launch` itself is unchanged. The prompt comes from `_read_prompts` (`cycle.py:1536-1544`); a missing prompt means no retry and reason `retry_no_prompt` in `status` only.
- **`status`.** `status_report`'s `retry` list (`cycle.py:1634-1651`) gains `retry_state` (`pending`, `spent`, `not_possible`), `retry_at` and `retry_reason`. Once spent, `argv` is null and the text says to inspect in Orca, then `reset N --forfeit-guarantee` only after confirming no session runs. Before it is spent the argv is still printed, labelled "automatic retry due".
- **Design doc `docs/designs/issue-watcher.md`.** NG-5 (line 76) keeps "no daemon mode, no in-cycle retry" and replaces "no automatic Orca retry" with "at most one automatic Orca replay, next cycle, gated"; AC-9 (line 903) is rewritten to the FR set above; FU-8 (line 881) points here; section 7.4 gains T-14 and T-15; the 7.3 diagram note "unknown: leaves only via claimed or reset" (line 478) gains the retry exits. The brief cites Q2 at line 873; the file read here shows it at line 887.
- **Runbook `docs/designs/issue-watcher-setup.md`.** Section 11.4 (lines 552-562) says the watcher tries the command once by itself, how `status` shows a spent retry, and that a person must not run the printed command after the retry is spent. The FU-8 row (line 769) is updated.

## 4. Prerequisite: the operation-id path mismatch

`OPERATION_ID_PATHS` is `("receipt","operation_id")` then `("error","operation_id")`, marked PROPOSAL, UNVERIFIED (VERIFIED `launch.py:76-82`). Orca's source suggests `result.operationId` on success and `error.data.operationId` on the lost-reply error, camelCase, on stdout (UNVERIFIED).

If FU-1 confirms that, today every real launch is recorded `unknown` with detail `no_operation_id`, and `_unknown_id` (VERIFIED `launch.py:361-373`) also finds no id, so the entry stores null. W11 as specified would then never fire, rather than fire on every launch. The real danger is a partial fix: if the id is found but the success shape is still misread, every successful launch becomes a retry candidate, and the design then rests wholly on Orca's unverified no-second-session promise.

Requirement: the path fix, with fixtures copied from real FU-1 replies, lands before or in the same change as W11, and a test proves that a recorded real success reply maps to `launched`. With the gate False this fix is useful alone and should ship first.

## 5. Unverified assumptions

| # | Assumption (all UNVERIFIED) | FU-1 step that settles it | If the answer is unfavourable |
|---|---|---|---|
| U1 | A replay of an id whose launch started never starts a second session | Launch, cut the reply, confirm the session runs, replay the id, count sessions | W11 is not built; gate stays False; `status` keeps printing the command for a person |
| U2 | Id sits at `result.operationId` / `error.data.operationId` on stdout with `--json` | Record one success and one lost-reply reply verbatim | Set `OPERATION_ID_PATHS` to what was recorded; W11 waits for it |
| U3 | A lost reply carries an id (`retrySafe` true) | Same lost-reply run | When no id: entry stays `unknown` for a person, as today; FR-1 already excludes it |
| U4 | Unknown or expired id gives `agent_session_operation_unknown` / `_expired` | Replay a made-up valid-format id, and one older than the window | Map whatever appears to `retry_refused`; if indistinguishable from a lost reply, both stay `unknown` |
| U5 | A `failed` refusal proves nothing started, with a code the watcher can read | Provoke a refusal on a stopped host | Drop the `failed` row; everything maps to `unknown` |
| U6 | Replay window about 48 hours | Replay an id after more than 24 hours | Shorten `RETRY_MAX_AGE` below the observed window |
| U7 | Replay requires the same argv; Orca checks it | Replay with full argv and with the short form | Settles Q2 on evidence; pick the accepted form |
| U8 | "Same host" holds because the store and cron live on one host | Check that the state dir is not shared | Add a host check before any multi-host use |

## 6. Test plan

Unit (fake runner, fixed clock), named cases:

- `test_retry_first_lost_then_retry_launched`: first reply lost with id; next cycle, no marker, settle passed; retry exit 0 with the same id; entry `launched`, lease set, `retry_at` set.
- `test_retry_also_lost`: retry times out; entry `unknown`, `retry_unknown`; a third cycle starts no Orca call.
- `test_retry_refused_unknown_id`: retry reply carries `agent_session_operation_unknown`; `unknown`, `retry_refused`, no further call.
- `test_retry_skipped_marker_present`: the first launch had succeeded and the marker exists; T-10 `claimed`; the runner saw no retry argv.
- `test_retry_write_ahead_crash`: crash after the T-14 save; the next cycle makes no call.
- `test_retry_gate_closed_is_today`: gate False, outputs equal today's.
- `test_retry_never_reaches_failed_state`: over every reply fixture.
- Guards, one case each: id mismatch, spawn error spends the retry, settle wait, age limit, kept prompt, same cwd, null id, deadline defers without spending, no day-cap charge, v2-to-v3 migration, T-14/T-15 table rows, the three `status` retry states, real-reply id paths (after FU-1).

Live: U1 to U7, recorded in `docs/designs/issue-watcher-live-test.md` (not yet written).

## 7. Owner question Q2

**Q2. When the watcher (or a person) retries a launch, which command form should it use: the full original launch command with `--retry-launch <id>` added before `--json`, or the short form `<orca> agent launch --retry-launch <id> --json`?**

- **A, full argv (C20, what `retry_argv` builds and `status` prints today).** Recommended: it matches Orca's help, "the same command from the same directory on the same host" (design line 107, UNVERIFIED), and needs no new code.
  Answer line: `Q2: A, full original argv plus --retry-launch.`
- **B, short form (FR-015).** Fewer arguments, but a new builder and a bet that Orca accepts a replay without the original arguments.
  Answer line: `Q2: B, short form.`
- **C, decide after FU-1 tries both (U7).**
  Answer line: `Q2: C, decide after FU-1.`

## 8. Risks

- **Second session (high).** Everything rests on U1. Mitigation: gate constant, marker-first, settle wait, one retry, write-ahead record.
- **Partial path fix (high).** See section 4; ship the path fix with real fixtures first.
- **Approval withdrawn between cycles (medium).** Revalidation first; the entry stays `unknown` with the reason in `status`.
- **Kept prompt lost (low).** `_remember_prompt` is best effort (VERIFIED `cycle.py:1547-1559`); no prompt means no retry, never a rebuilt one.
- **Schema bump (low).** An older watcher cannot read schema 3; ship as one unit.
- **Doc drift (low).** NG-5, AC-9, FU-8, 7.3, 7.4 and runbook 11.4 change in the same PR, approved by the owner in chat.
