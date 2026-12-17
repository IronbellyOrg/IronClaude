## T1 card excerpt

## Coverage / acceptance section

- Unmapped by the matcher: R-1 and T-11 (labels not carried in the plan text; Tasks 2 and 3 implement R-1) and INF-004 (0.571, just under the 0.6 limit; Task 4 binds `launch_prompt`) and INF-021 (the B1 report attribute; Task 9).
- Every task still has Acceptance criteria with a `uv run pytest` command or a read-checkable statement.

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

This is a scoped re-review. The plan was regenerated after a first review (prior merged card: .dev/reflect/pre-issueWatcherW11R-20261202063418/merged-card.md, 6 blocking findings B1-B6 are listed in .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md lines 445-465 as the Revision 1 section). The plan diff against the first plan is in .dev/reflect/pre-issueWatcherW11R-20261202065600/artifacts/plan.diff. For each of the six prior blocking findings decide `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grade any NEW finding by the rule below. Do not re-raise the Medium findings M-07..M-15 unless the new text makes one worse.

Return one reflection card in your reply (the orchestrator saves it). Begin with `persona: qa`. First list the six prior blockers B1..B6 with a verdict each (resolved|open|regressed) and one line of evidence with a file:line. Then new findings as `F<n> [Blocking|Medium|Note] <claim>` with a file:line citation and the consequence (what changes if the text is corrected). Blocking only for Decision (a named decision, acceptance check or quoted number would change), Missing (a spec-named deliverable absent) or Safety (data loss, exposure, or acting outside declared scope); say which. Check any file:line you cite by reading it. A zero-new-finding result is valid if you state what you checked. End with `calibrated self-confidence: <0-1>`.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-02T06:28:44Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md:1-72

````markdown
# Design: issue watcher W11, one automatic retry of an unknown launch outcome

Grounding: index_state: fresh, checked_at 2026-12-02T06:03:09Z, worktree_root `/home/coder/workspaces/worktrees/IronClaude/issue-819`. Codegraph tools used: `codegraph_status`, `codegraph_files`, `codegraph_node` (file outline of `record.py`), `codegraph_callers` (`mark_unknown`, `retry_argv`), `codegraph_impact` (`Entry`). Every `file:line` below was then read directly with Read or Grep on 2026-12-02; line numbers must be re-read before any edit.

Status: design for owner review. Stage: spec. No code was written and no Orca command was run. This document extends the requirements in `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/merged-requirements.md` (called "the requirements" below; its FR-1 to FR-15 are quoted as FR-n). It writes no file other than itself.

Orca facts are UNVERIFIED until the live test FU-1 (the design's follow-up 1, a planned test against a real Orca that has never been run). VERIFIED means read in a repo file.

Source paths. `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/` holds `launch.py`, `cycle.py`, `record.py`, `audit.py`, `predicates.py`, `github.py`, `cli.py`. In this document those names stand for that folder.

## 1. What this design decides

The requirements left eleven choices to the design stage. This table settles each one and says why. Rows D-2, D-3 and D-6 change what the requirements said; the owner accepted them (DQ-1: yes, section 12).

| # | Choice | Decision | Why (VERIFIED unless marked) |
|---|---|---|---|
| D-1 | Where the recovery pass runs | One new method `_recover_unknown`, called in `_steps` after `_discover` and before `_candidates` (`cycle.py:758-772`) | `_candidates` stops at `self.halt` (`cycle.py:854-856`), so a replay that sets `halt` leaves no fresh launch in the same cycle, and an old `unknown` entry gets the launch slot before new work |
| D-2 | How many entries the pass revalidates per cycle | At most one | `_revalidate` uses the reserved GitHub calls, and the pool is `RESERVED_CALLS = 4` per cycle (`github.py:54, 577-587`); one revalidation (re-read, two event reads, Project read) spends all four. This narrows requirement FR-11 for the revalidation step only (section 4.4). Accepted by the owner (DQ-1) |
| D-3 | What a definite "no" does | Closes the entry's allowance with reason `retry_not_attempted`; the entry stays `unknown` | Without it, an entry whose issue was closed or de-approved would be the head of the queue every cycle and starve the rest (D-2). Every definite no is a person's action (close, unlabel, de-approve, move the Status), so closing is right. Requirement FR-1 said the allowance stays open on a definite no. Accepted by the owner (DQ-1) |
| D-4 | Prompt binding (requirements 3.2, option a or b) | Option a: a nullable `launch_prompt` in the entry, written in the `mark_pending` save | `_launch` builds the prompt before it builds the pending context (`cycle.py:1293-1299`, then `1321-1328`), so the value is at hand; one durable, validated place; the same schema step as `retry_at` |
| D-5 | How stage drift, the ship gate and the prompt are checked together | After `_revalidate` returns the live Project item, rebuild the prompt with `build_claim_prompt` and require it to equal the bound prompt | One equality test replaces three separate rules (requirements FR-1 checks 10, 11, 13); `_revalidate` already returns the live item (`cycle.py:1195-1251`) |
| D-6 | Migration time stamp | The schema 3 step stamps each `unknown` entry's `retry_at` with that entry's own `updated_at`, not the migration time | A migration step is a pure function of the document with no clock (`record.py:272-308`, `MIGRATIONS` maps a version to `Callable[[dict], dict]`). Meaning is unchanged: "allowance closed". Accepted by the owner (DQ-1) |
| D-7 | `updated_at` | T-14 and every non-success T-15 leave `updated_at` alone; a successful T-15 sets it | `_is_stale` ages an entry from `updated_at` (`cycle.py:1509-1517`); touching it would delay the stale list by up to a day |
| D-8 | Implement launches and the re-arm hazard | The root cause is fixed inside W11 (section 4.9): re-arming a `claimed` entry needs a Project Status move newer than the launch it would repeat. The pass then treats Implement entries like every other entry | Owner answer OQ-IMPL, 2026-12-02: no separate defect issue; root-cause debug and remediation are part of W11 |
| D-9 | Shared guards | Extract two helpers from `_launch` and call them from both `_launch` and `_replay`: `_find_orca_or_skip` and `_origin_gate` (section 4.6) | The replay must run the same probe, deadline, kill-switch and origin guards in the same order; two copies would drift. Behaviour of `_launch` must not change; the existing launch tests pin it |
| D-10 | Status for an entry without an id | Unchanged: the `retry` list holds only `unknown` entries with an id and a `launch_cwd` | An existing test pins it (`tests/issue_watch/test_cli.py:1047`, name `..._only_unknown_entries_with_an_id_and_a_cwd__ac9_fr015`); entries without an id stay visible in `stale`. Requirement FR-8 said "each `unknown` entry"; this reads it as "each entry in the retry list" |
| D-11 | `deferred` in status | Not stored. `status` shows `pending` and, when the audit tail holds a decision line for the issue, its last skip reason as `retry_reason` | A deferral writes nothing to the store, and `status` reads local state only (requirements FR-8) |

## 2. Components and where they sit

```text
                         superclaude issue-watch (cron, every cycle)
                                       |
                                  cycle.py
   +-----------------------------------------------------------------------+
   | _steps: disabled? -> _load -> _login_step -> origin -> _sweep         |
   |         -> _discover                                                  |
   |         -> _recover_unknown   <== NEW (D-1)                           |
   |              |  local filter: record.retry_due(entry, now)            |
   |              |  marker read -> hit: _claim (T-10)                     |
   |              |  _revalidate (reused) -> definite no: T-14 closes (D-3)|
   |              |  prompt equality (D-5), ship gate                      |
   |              |  _origin_gate (shared, D-9)                            |
   |              |  T-14 write-ahead + save  ->  launcher.retry(...)      |
   |              |  T-15 outcome -> halt, _cond(reason)                   |
   |         -> _candidates (breaks at halt)                               |
   |         -> _commit (final write)                                      |
   +-----------------------------------------------------------------------+
        |                     |                         |
   record.py             launch.py                  audit.py
   Entry + retry_at,     AUTO_RETRY_ALLOWED,        REASON_TABLE
   launch_prompt         Launcher.retry,            + 9 retry_* rows
   T-14, T-15            retry_outcome_of,
   retry_due, migrate    RETRY_REPLY_PATHS
   2 -> 3
        |
   status_report (cycle.py:1584-1651) reads retry_due + gate; prints no argv while the gate is on
```

### 2.1 Reuse and new surface

| Existing piece | Reused for | Change |
|---|---|---|
| `launch.retry_argv` (`launch.py:169-182`) | the only argv builder for the replay and for `status` | none; its one production caller stays `status_report` (`cycle.py:1639`) and gains `_replay` |
| `record.mark_unknown` (`record.py:634-652`) | first launch only | none; its one production caller is `_launch` (`cycle.py:1363`); T-15 must not call it because it overwrites `operation_id` |
| `_revalidate` (`cycle.py:1195-1251`) | the issue-state checks of requirements FR-1 checks 4 to 7 and the Project check | works with a stored approval and no `DiscoveredIssue` (section 4.3) |
| `_claim` (`cycle.py:976-979`), `_hit` (`cycle.py:912-941`) | the marker read and T-10 | none |
| `Deadline.launch_allowed`, `timeout_for` (`cycle.py:443-456`) | the deadline rule | none |
| `_remember_prompt`, `launch-prompts.json` (`cycle.py:1536-1559`) | `status` for entries written before schema 3 | stays; no longer the replay's source |

Everything else is new: `AUTO_RETRY_ALLOWED`, `RETRY_MAX_AGE`, `Launcher.retry`, `retry_outcome_of`, `RETRY_REPLY_PATHS`, `Entry.retry_at`, `Entry.launch_prompt`, `retry_due`, T-14, T-15, `_migrate_2_to_3`, `_recover_unknown`, `_replay`, `_find_orca_or_skip`, `_origin_gate`, nine `retry_*` audit rows and one skip row `implement_move_not_newer` (sections 4.9 and 5), and `predicates.implement_move_newer` (section 4.9). No per-cycle entry cap is added: D-2 already limits the pass to one revalidation.

````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md:73-180

````markdown
## 3. Data model

### 3.1 Entry

`Entry` (`record.py:72-91`) is a frozen dataclass with 17 required fields and no defaults. Add two fields at the end, both with a default of `None`:

| Field | Type | Written by | Meaning |
|---|---|---|---|
| `retry_at` | `datetime \| None` | T-14, and the migration stamp | the retry allowance was closed at this time; not proof that a process ran |
| `launch_prompt` | `str \| None` | `mark_pending` (T-4), from `PendingContext.launch_prompt` | the exact prompt the first launch sent |

Defaults of `None` keep every existing `Entry(...)` call valid. `codegraph_impact` on `Entry` reports 51 affected symbols, mostly test builders in `tests/issue_watch/` (for example `entry` and `seed_rich_store` in `test_cli.py`, `_entry` in `test_slo_helper.py`); the defaults mean those builders need no edit, but their expected JSON does (section 7). `_ENTRY_KEYS` is `frozenset(Entry.__dataclass_fields__)` (`record.py:141`), so `validate` will demand both new keys; `_new_entry` (`record.py:501-522`) sets both to `None`.

`validate` (`_entry`, `record.py:187-229`) adds: `retry_at` through `_opt_time`; `launch_prompt` through `_opt` with the check "a `str` of at most 200 characters". `PROMPT_PATTERN` lives in `launch.py` (`launch.py:33`). `record.py` imports only `predicates` from the package (VERIFIED, `record.py:23`) and its docstring bars `audit` (`record.py:240-242`, DF-42); to add no new dependency, `record.py` checks type and length only, and `cycle.py` applies `PROMPT_PATTERN` at use, as `status` does today (`cycle.py:1637`).

`PendingContext` (`record.py:110-122`) gains `launch_prompt: str | None = None`; `mark_pending` copies it through `**asdict(ctx)` (`record.py:601`) with no other change. `_launch` passes the `prompt` it built (`cycle.py:1295`) into the context (`cycle.py:1321-1328`).

### 3.2 Schema 3 and the migration

`SCHEMA_VERSION` goes from 2 to 3 (`record.py:31`). Register `_migrate_2_to_3` in `MIGRATIONS` (`record.py:277`):

- every entry gains `launch_prompt: null`;
- every entry gains `retry_at`: the entry's own `updated_at` string when `state == "unknown"`, else `null` (D-6);
- `schema_version` becomes 3.

`migrate` already refuses a higher version than it knows (`record.py:296`), so rolling back to a schema 2 binary stops the watcher with `store_invalid`. A real cycle saves a migrated store (`cycle.py:781-782`); a dry run does not.

Legacy `unknown` entries therefore arrive closed, with no bound prompt: they are inspection only, as requirement FR-13 asks. Legacy entries that are `launched` or `abandoned` have `retry_at: null`; they are not in the pass (it reads `unknown` only).

### 3.3 Transitions

`record.py` gains two pure functions, each a table row of the design's section 7.4 and each one test row.

| # | From | Trigger | To | Fields written | Function |
|---|---|---|---|---|---|
| T-14 | `unknown`, `retry_at` null | the pass decides to replay, or to close without a replay (D-3) | `unknown` | `retry_at` = now; `last_reason` = `retry_started`, or `retry_not_attempted` when closing without a replay; `updated_at` unchanged | `record.mark_retry_closed(doc, n, reason, now)` |
| T-15 | `unknown`, `retry_at` set, last reason `retry_started` | replay result | `launched` on a same-id success, else `unknown` | success: `state` `launched`, `lease_expires_at` = now + `LEASE` (60 minutes, `record.py:475`), `updated_at` = now, `last_reason` `retry_launched`; any other result: only `last_reason` changes, `updated_at` unchanged; `operation_id`, `retry_at`, `launches` always kept | `record.mark_retry_outcome(doc, n, outcome_reason, now)` |

Both refuse any other starting state with `TransitionError` through `_refuse` (`record.py:486`), as the existing functions do. T-14 is the only function that writes `retry_at`, so one place enforces "at most one retry". `retry_due` is the single reader of the rules:

```text
record.retry_due(entry: Entry, now: datetime, *, max_age: timedelta = RETRY_MAX_AGE) -> str | None
    returns None when the entry may be replayed as far as local data can tell,
    else one reason string:
      "not_unknown"            state is not unknown
      "retry_closed"           retry_at is set
      "retry_no_id"            operation_id is None
      "retry_id_unusable"      operation_id does not match Orca's format ^\d{13}-[0-9a-f]{32}$ (UNVERIFIED)
      "retry_no_prompt"        launch_prompt is None
      "retry_context_changed"  launch_cwd is None
      "retry_too_old"          pending_at is None or now - pending_at >= max_age
```

`RETRY_MAX_AGE = timedelta(hours=24)` sits beside `BACKOFF` and `LEASE` (`record.py:472-475`). The Orca id format lives in `record.py` as a compiled pattern so that `retry_due` stays pure; `launch.py`'s `OPERATION_ID_PATTERN` (`launch.py:73`) is not changed, because the first launch still stores any safe id.

`retry_due` does not see the configured worktree or the gate; the cycle compares `launch_cwd` with `cfg.worktree` (section 4.2 step 2) and `status` adds the gate (section 6).

## 4. Behaviour

### 4.1 Gate

`launch.AUTO_RETRY_ALLOWED = False`, a module constant with the same docstring pattern as `GOVERNED_LEVELS_ALLOWED` (`launch.py:49-62`): no config key or environment variable is the switch; it is flipped only by a reviewed commit that also removes the skip from a coupling test (section 7.1). `_recover_unknown` returns at once when it is False. With the gate False the cycle, store and `status` behave as today apart from the schema number, the two new null-by-default keys (plus the migration stamp) and the new `retry_state` fields in `status` (requirement FR-10). One more difference: the first launch writes `launch_prompt` into the entry at every gate setting, because the binding must exist before anyone opens the gate.

### 4.2 The recovery pass

`Cycle._recover_unknown(self)` runs once per cycle, under the store lock, after `_discover`.

1. Return at once if `launch.AUTO_RETRY_ALLOWED` is False.
2. Build the work list from `self.doc.entries`: entries with `record.retry_due(e, now) is None` and `e.launch_cwd == str(cfg.worktree)` (and that directory exists), in ascending issue number. These tests read no GitHub data, so an ineligible entry costs nothing and never blocks another.
3. For each entry in the list, in order:
   1. Stop the pass if `self.halt` is set or `self.deadline.timeout_for(...)` is None.
   2. Marker read: `github.marker_comments` through `self._val` (a failed read raises `_Skip("marker_unreadable")`: defer and go to the next entry). A hit (`self._hit(markers, e.pending_at, None, rearmed)` as `cycle.py:1126`) calls `self._claim(c, None)` (T-10), writes a decision line `claimed`, and goes to the next entry. No replay, no store spend.
   3. This entry is the one revalidated this cycle (D-2). Build `c = _Cand(n, issue=None, entry=e, approval=<stored>)` (4.3), call `self._replay(c)`, and **stop the pass** whatever the result.
4. `_replay` runs the steps of 4.4. The cycle then continues to `_candidates`, which breaks at once if `self.halt` was set.

Entries counted as "examined" for the considered-time rotation (`self.examined`, `record.set_considered`, `record.py:833-840`) are not touched by the pass; that rotation is for discovered issues and prunes everything else.

### 4.3 What `_replay` needs that `_Cand` does not have

Two small type changes, both VERIFIED to be safe by reading the code:

- `_Cand.issue` (`cycle.py:548`) is `DiscoveredIssue`. An undiscovered issue has none. Change it to `DiscoveredIssue | None`. The only reader that needs a value is `_approve` (`cycle.py:954-974`, it reads `c.issue.labels`), and the pass never calls `_approve`.
- `_revalidate` compares the re-read approval with `c.approval.approval_event_id` and asserts `c.approval is not None` (`cycle.py:1214, 1226-1230`). The pass builds the stored approval as `predicates.ApprovalResult(approved=True, reason=None, approver_id=e.approver_id, approval_event_id=e.approval_event_id, approved_at=e.approved_at)` (`predicates.py:181-189`), so `_revalidate` checks that the approval the first launch used is still the live one; a newer approval makes `revalidation_failed`, which is a definite no.

`_revalidate` with `c.item` None skips its Status/Pipeline comparison (`cycle.py:1240-1244`), returns the live item and checks the Implement source rule against `c.seen_prior`; the pass sets `c.seen_prior = self.doc.seen_status.get(n)` as `_examine` does (`cycle.py:1097`).

### 4.4 `_replay(c)` step by step

Mirrors `_launch` (`cycle.py:1261-1369`) so a reader can check one against the other.

| Step | Action | On failure |
|---|---|---|
| 1 | dry run: record decision `retry_due`, set `self.would_launch = n`, write nothing, return (D-12 below) | none |
| 2 | `orca = self._find_orca_or_skip()` (the probe; `cycle.py:1271-1287`) | `budget_exhausted` skip: defer; `orca_not_found` stop, as `_launch` |
| 3 | `item = self._revalidate(c)` | `_Transient`: defer (no write). `_Skip("revalidation_failed")` or an owner or Project skip: definite no, go to step 3a |
| 3a | definite no: `T-14` with reason `retry_not_attempted`, save, decision line, return | none |
| 4 | `expected = launch.build_claim_prompt(n, item.status_name, item.pipeline_name)`; `ValueError` or `expected != e.launch_prompt`: definite no, step 3a with the skip reason `retry_stage_changed` | |
| 5 | ship gate: `not launch.GOVERNED_LEVELS_ALLOWED` and `item.pipeline_name` not in `(None, "None")`: skip `level_gated`, defer (the gate may be reopened) | |
| 6 | `self._origin_gate()`: store disabled (`_Stop("disabled_mid_cycle")`), `launch_allowed()` false (`_Skip("budget_exhausted")`), origin check (`_Stop("origin_mismatch")`); same text as `cycle.py:1300-1318` minus the day cap | as `_launch` |
| 7 | `T-14` with reason `retry_started`; `self._save()`; `c.marked = True` | a failed save raises `OSError` that the cycle already handles as `state_dir_unwritable` (`cycle.py:1382-1383`); no process started |
| 8 | if `not self.deadline.launch_allowed()` after the save: put the previous document back, save, `_Skip("budget_exhausted")` (the retry is not spent), as `cycle.py:1344-1350` | |
| 9 | `outcome = launcher.retry(orca, cfg.worktree, e.launch_prompt, e.operation_id, LAUNCH_TIMEOUT_S)` | |
| 10 | `T-15` from `outcome`; set `self.halt = True`; `launched` sets `self.launched_issue`, any other result sets `self.attempted_issue`; `self._cond(reason)` | |

D-12 (dry run): a dry run reaches step 1 only for an entry that passed the local filter and the marker read; it records one decision line with reason `retry_due` and sets `would_launch`, so the existing dry-run summary (`cycle.py:1465`, `cli.py:140-143`) shows it. It writes neither the store nor the shadow file, and adds nothing to `shadow_launches`, so `first_run` keeps passing (requirement FR-14, `first_run.py:272-306`).

The replay uses the first launch's 120-second timeout unclamped (`LAUNCH_TIMEOUT_S`, `cycle.py:40`). A replay that starts just before the 120-second cut-off may end near 240 seconds, before the final write; that is the same exposure the first launch has today and is accepted (requirements FR-7).

````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md:181-307

````markdown
### 4.5 Reply mapping: `retry_outcome_of`

`launch.py` gains a pure function and one data type beside `outcome_of` (`launch.py:381-404`), which is not changed.

```text
@dataclass(frozen=True)
class RetryOutcome:
    kind: Literal["launched", "unknown", "refused", "protocol_fault", "spawn_error"]
    detail: str            # one of RETRY_DETAILS, a closed set

launch.retry_outcome_of(result: CommandResult, expected_id: str) -> RetryOutcome
```

Rules, in order. Reply shapes are UNVERIFIED and held in one tuple, `RETRY_REPLY_PATHS`, pinned by recorded FU-1 fixtures exactly as `OPERATION_ID_PATHS` is today (`launch.py:76-82`).

| # | Input | `kind` | Stored reason (`last_reason`) |
|---|---|---|---|
| 1 | runner reports a spawn error | `spawn_error` | `retry_spawn_error` |
| 2 | timed out | `unknown` | `retry_unknown` |
| 3 | exit 0, JSON object, no error envelope, a success envelope whose id equals `expected_id` | `launched` | `retry_launched` |
| 4 | exit 0 and a JSON object with an error envelope (`ok` false or an `error` object) | `protocol_fault` | `retry_protocol_fault` |
| 5 | exit 0, success envelope, id different from `expected_id` | `protocol_fault` | `retry_protocol_fault` |
| 6 | non-zero exit with a JSON error object that has a string code | `refused` (the code is not stored) | `retry_refused` |
| 7 | anything else: non-JSON, non-zero exit without a parsable error, exit 0 without a recognisable envelope | `unknown` | `retry_unknown` |

Never executed: any `recoveryCommand`, `nextSteps` or `launchRequest` text in the reply (requirements FR-12). The replay argv is built only by `retry_argv(orca, cwd, bound_prompt, stored_id)`. The id equality in row 3 is a cheap guard, not proof (the Orca CLI copies the flag value into its own reply, UNVERIFIED `cli/agent-launch-request.js:93-94, 103`).

The new `Launcher.retry(orca, worktree, prompt, operation_id, timeout) -> RetryOutcome` is a second method on the `Launcher` protocol (`launch.py:332-339`); `OrcaLauncher.retry` mirrors `launch` (`launch.py:413-425`): validate the timeout, build `retry_argv`, run with `cwd=str(worktree)`, map through `retry_outcome_of`.

### 4.6 The two extracted helpers

Both are pure moves of existing lines; `_launch` must behave exactly as before (the existing launch tests are the proof, section 7).

- `_find_orca_or_skip(self) -> str`: lines `cycle.py:1271-1287`: deadline timeout, `probe_allowance`, `launch.find_orca`, `_Skip("budget_exhausted")` or `_Stop("orca_not_found", stamp=True)`.
- `_origin_gate(self) -> None`: the tail `cycle.py:1302-1318`: `store.disabled()`, `launch_allowed()`, origin timeout and `_origin_ok`, and the second `launch_allowed()`.

The day-cap checks (`cycle.py:1133, 1300`) stay in `_launch` only. The `_revalidate` call stays in each caller because the order in `_launch` is: probe, revalidate, build prompt, day cap, then `_origin_gate`.

### 4.7 Sequence of one cycle that replays

```text
cron -> cycle.run -> store.lock
  _steps: load, login, origin ok, sweep, discover
  _recover_unknown:
      filter (local)      -> entry 42: unknown, id ok, prompt bound, cwd ok, age ok
      marker read #42     -> no marker
      _replay(42):
         probe orca
         _revalidate      -> open, label, owner, approval unchanged, Project ok
         prompt equality  -> equal
         origin gate      -> ok
         T-14 + save      -> retry_at set, reason retry_started       (durable)
         launcher.retry   -> Orca replay of the stored id            (up to 120 s)
         T-15             -> launched (lease 60 min) or unknown + reason
         halt = True
  _candidates: loop breaks at halt (no fresh launch this cycle)
  _commit: one final write
  exit 0 on retry_launched, 7 on any other replay result
next cycles: marker seen -> T-10 claimed; or lease ends -> sweep -> abandoned claim_not_observed (T-9)
```

### 4.8 State diagram (entry states touched by W11)

```text
                  first launch ends unknown (T-6)
                              |
                              v
        +---------------- unknown (retry_at null) ------------------+
        |                     |                                      |
   marker found           T-14 (replay or close)               reset N (T-13)
   (T-10)                     |                                      |
        |                     v                                      v
        |            unknown (retry_at set) ---- T-15 success ---> launched
        |               |   ^                                        |
        |               |   +-- any other reply: stays unknown       |
        |               |       (reason says which)                  |
        v               v                                            v
     claimed        marker later (T-10) -> claimed            lease ends -> abandoned (T-9)
                                                              marker later -> claimed
```

No arrow leads to `failed`, to T-4 (a fresh `pending`) or from a reply to `abandoned` (requirement FR-5). `abandoned` is reached only by the existing sweep after a successful replay's lease runs out.

### 4.9 Root cause and remediation of the Implement re-arm hazard

Owner answer OQ-IMPL, 2026-12-02: no separate defect issue; the root-cause debug and the remediation are part of W11. This section is the trace and the fix. Everything below was read in the code on 2026-12-02; nothing was run, so the first step of the work is a test that fails on today's code (4.9.3). The watcher ships disabled and has never run live (design line 3), so the defect has not hit a real issue.

**Symptom.** After an Implement launch ends `unknown`, and the session did start, the watcher can launch a second Implement session for the same issue. It needs no replay: today's code does it.

#### 4.9.1 Trace

1. A person moves the issue to Implement. `_launch` records `seen_status[n] = Implement` in the same save as `pending` (`cycle.py:1334-1342`).
2. The launch reply is lost, so the outcome is `unknown`. `_launch` then puts the earlier source Status back into `seen_status` (`cycle.py:1359-1361`, `record.restore_seen_status`, `record.py:803-815`). The reason in its docstring: `reset` keeps `seen_status`, and Implement is not a source Status, so a retry after `reset` would be refused as `implement_source_invalid`.
3. The session did start and posts its claim marker. `_examine` finds it and runs T-10, so the entry is `claimed` (`cycle.py:1117-1127`, `record.py:689-721`). Nothing sets `seen_status` back to Implement.
4. The next cycle takes the `claimed` branch of `_examine` (`cycle.py:1101-1116`). The live Status is Implement. `_implement_gate` passes, because `seen_prior` is a source Status (`predicates.py:337-355`: Backlog, Ready or In review). `_rearm` runs: no own-login advance marker is newer than `seen_prior[1]` (`cycle.py:1040-1045`), and `implement_mover_check` finds the newest Status event is the person's move to Implement and authorizes it (`predicates.py:371-382`). `record.rearm` removes the claimed entry (`record.py:758-776`).
5. `_examine` goes on with no entry, and `_launch` starts a second Implement session.

**Root cause.** The re-arm decision asks "is the live Status Implement, from a source Status, moved by an approver". It never asks "is this move newer than the launch it would repeat". The only thing that told the first move from a later one was `seen_status == Implement`, and step 2 removes that on purpose. A normal launch is safe only because the step 1 record survives; the `unknown` path breaks that invariant. A replay that ends in `claimed` (W11) takes the same road.

**Repairs considered.**

| Repair | Verdict |
|---|---|
| Put `seen_status` back to Implement at T-10 | Rejected. It needs to know the launch was an Implement launch (older entries lack the prompt), and it patches one road only |
| Skip Implement entries in the W11 pass (the first version of D-8) | Rejected. It leaves the hazard for the no-replay road (marker found, then `claimed`), which exists today |
| Never restore `seen_status` after `unknown` | Rejected. It re-creates the refused retry after `reset` that the restore was written to prevent |
| **A re-arm needs a move newer than the launch** | **Chosen (R-1).** It fixes the decision, not one data field; it needs no knowledge of which road led to `claimed` |

#### 4.9.2 Remediation R-1

- `predicates.py` gains `implement_move_newer(events: Iterable[StatusEvent], project_id: str, since: datetime) -> bool`. It uses the same rule as `implement_mover_check` (`predicates.py:371-390`): only Status events of the configured Project count, the newest by `created_at` decides. It returns True only when that newest event's `created_at` is later than `since`.
- `since` is `entry.pending_at`, or `entry.updated_at` when `pending_at` is null (an entry made by T-11, a claim marker with no launch behind it), plus the existing clock-skew allowance `SKEW_WARN_S` (`cycle.py:805-810`), because GitHub stamps the event and the watcher stamps `pending_at` on different clocks. The value of `SKEW_WARN_S` was not read for this document; the design stage reads it before use.
- `_rearm` (`cycle.py:1027-1062`) calls it after `implement_mover_check` and before `record.rearm`. A False result raises `_Skip("implement_move_not_newer")`. Because it runs before `record.rearm`, the store is unchanged by a refusal, which is the rule the comment at `cycle.py:1046-1049` states.
- `audit.REASON_TABLE` gains `implement_move_not_newer` as a skip with exit 0, beside `implement_mover_unauthorized` (`audit.py:88-92`).
- `restore_seen_status` stays as it is (step 2 is correct when no session ran).

What changes for a person: a person who moves a claimed issue to Implement again, after the launch, re-arms it as before. A person who wants a re-arm and whose last move to Implement is older than the launch must move the issue out of Implement and back in.

#### 4.9.3 How the root cause is proved, then fixed

1. Write the failing test first, on today's code: an Implement launch ends `unknown`; the marker appears; T-10 gives `claimed`; the next cycle sees the same Implement move. Expected after the fix: a skip `implement_move_not_newer`, no re-arm, no second launch. On today's code it must fail with a second launch. That failure is the proof of the root cause.
2. Write the passing-direction test: a person's later move to Implement still re-arms (the existing re-arm cases must still pass).
3. Write the W11 variant: a replay ends `launched`, then `claimed`, and no re-arm follows.
4. Make the change of 4.9.2.

**Open risks.** (i) Existing re-arm tests may place their Status events earlier than the entry's `pending_at`; their fixtures then need later event times. The number of such tests was not counted. (ii) Event times have whole-second resolution, so a re-arm move made within the skew allowance after a launch is refused until the person moves the issue out and back in. (iii) GitHub's ordering of events at the same second is not read here.

````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md:308-389

````markdown
## 5. Audit reasons and exit codes

`audit.REASON_TABLE` (`audit.py:94-102` holds the entry rows) gains the rows below. `exit_for` indexes the table and raises `KeyError` for an unlisted reason (`cycle.py:507-509`), so every reason the pass can write must be listed. Kind and exit mirror the first-launch rows `launch_unknown` (entry, 7), `spawn_error` (entry, 7) and `launched` (entry, 0). Exit 7 is in `ALERT_EXITS` (`cycle.py:1670`), so a failed replay counts toward the three-bad-cycles alert once, as a first launch ending `unknown` does.

| Reason | Kind | Exit | Written when |
|---|---|---|---|
| `retry_started` | entry | 0 | T-14, before the call (stays only if the cycle dies before T-15) |
| `retry_launched` | entry | 0 | same-id success |
| `retry_unknown` | entry | 7 | lost, timeout, non-JSON, no recognisable envelope |
| `retry_refused` | entry | 7 | any refusal |
| `retry_protocol_fault` | entry | 7 | error envelope with exit 0, different id |
| `retry_spawn_error` | entry | 7 | the Orca process never started |
| `retry_not_attempted` | entry | 0 | T-14 closed the allowance after a definite no |
| `retry_due` | skip | 0 | dry run only |
| `retry_stage_changed` | skip | 0 | prompt equality failed (step 4) |
| `implement_move_not_newer` | skip | 0 | a re-arm of a `claimed` entry was refused because the Project move to Implement is not newer than the launch (section 4.9); joins the other `implement_*` skip rows (`audit.py:88-92`) |
| `retry_no_prompt`, `retry_id_unusable`, `retry_no_id`, `retry_too_old`, `retry_context_changed`, `retry_closed`, `not_unknown` | not written to the audit log | | local `retry_due` results; shown by `status` only |

Existing skip reasons are reused where a check already has one: `marker_unreadable`, `revalidation_failed`, `assigned_other`, `unassigned`, `level_gated`, `budget_exhausted`. Record membership of each reason is pinned by tests, not by `validate` (`record.py:240-242`).

## 6. `status`

`status_report` (`cycle.py:1584-1651`) builds the `retry` list from `unknown` entries that carry an id and a `launch_cwd` (D-10). Each item keeps `issue`, `operation_id`, `cwd`, `argv` and gains:

| Field | Value |
|---|---|
| `retry_state` | `pending` (allowed and the gate is on), `closed` (`retry_at` set), or `not_possible` |
| `retry_at` | UTC time or null |
| `retry_reason` | for `not_possible`: the `retry_due` reason, or `gate_closed` while `AUTO_RETRY_ALLOWED` is False; for `closed`: the entry's `last_reason`; for `pending`: the last skip reason of that issue found in the audit tail, when there is one (D-11) |

`argv` rule: printed while the gate is closed, as today, and for an entry whose retry is not closed; null while the gate is on, and null once the retry is closed (requirements FR-8). Text form: for a closed entry the line says to inspect the session in Orca first and to run `reset N --forfeit-guarantee` only after confirming that no session runs; it says "closed", never "replayed". The prompt for the printed argv comes from `entry.launch_prompt` first, then from `launch-prompts.json` for entries written before schema 3 (`cycle.py:1636`).

`status` stays read-only and reads local state and the audit tail only. The test that pins the exact JSON fields (`tests/issue_watch/test_cli.py:893`, `test_status_json_has_exactly_the_design_fields`) must be updated with the three new keys; the design's section 10.4 table (runbook line 466) lists them.

## 7. Test design

Tests use the existing fakes: `FakeRunner`, an injected clock, a temporary store, and the `_assumed_shape` fixtures until FU-1 replaces them. No routine test starts a session.

| File | New or changed cases |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/issue-819/tests/issue_watch/test_record.py` | T-14 and T-15 table rows and the negative test (every other pair raises `TransitionError`); `retry_due` for each reason; `validate` of the two new keys and of a hostile `launch_prompt`; the 2 to 3 migration (stamp from `updated_at`, `launch_prompt` null, other states null); crash and round-trip; `mark_pending` writes the prompt |
| `/home/coder/workspaces/worktrees/IronClaude/issue-819/tests/issue_watch/test_launch.py` | `retry_outcome_of` over a fixture per row of 4.5, including the zero-exit error, the different id and a reply carrying recovery text; `Launcher.retry` builds `retry_argv` and runs in the stored directory; `AUTO_RETRY_ALLOWED` is False |
| `/home/coder/workspaces/worktrees/IronClaude/issue-819/tests/issue_watch/test_cycle.py` | the named cases of requirements section 6 and the probe cases (see 7.2); `_launch` behaviour unchanged after the helper extraction (the existing cases); the three root-cause cases of 4.9.3 (the first must fail on today's code before the fix); every existing re-arm case re-checked against the new rule |
| `/home/coder/workspaces/worktrees/IronClaude/issue-819/tests/issue_watch/test_cli.py` | `status` retry fields in each state; no argv while the gate is on; the exact-JSON test updated |
| `/home/coder/workspaces/worktrees/IronClaude/issue-819/tests/issue_watch/test_crash_injection.py` | crash before T-14 save, after it, during the replay, before the final save: at most one replay |
| `/home/coder/workspaces/worktrees/IronClaude/issue-819/tests/issue_watch/test_shadow_acceptance.py` and `test_first_run.py` | dry run leaves store bytes and shadow file unchanged and reports `retry_due` |
| `/home/coder/workspaces/worktrees/IronClaude/issue-819/tests/issue_watch/test_security_invariants.py` | no reply text is ever run; the argv holds only stored values; a hostile id never reaches a command |

### 7.1 The gate coupling test

`GOVERNED_LEVELS_ALLOWED`'s docstring says a coupling test makes the flip unavoidable to review (`launch.py:53-54`). Add the same for `AUTO_RETRY_ALLOWED`: a test that fails when the constant is True while `docs/designs/issue-watcher-live-test.md` (not yet written) lacks a recorded result for U1, U2 and U9. This is a proposal; its exact condition is for the owner.

### 7.2 Cases that come from the invariant probe

Each line is one test: stale prompt slot after a failed prompt write (no replay, `retry_no_prompt`); a retained entry whose issue left discovery is reached and still passes every check; stage drift after approval (`retry_stage_changed`, allowance closed); Implement entry skipped; two `unknown` entries, the first closed by a definite no, the second replayed next cycle; marker present means T-10 and no replay; unreadable marker defers without a write; a clock step does not open a second replay; a local `invalid_argument` refusal (malformed id) never reaches Orca because `retry_due` stops it.

## 8. Files to change

Paths as in section 1. Line numbers as read.

| File | Change |
|---|---|
| `launch.py` | `AUTO_RETRY_ALLOWED`; `RetryOutcome`, `RETRY_DETAILS`, `RETRY_REPLY_PATHS`, `retry_outcome_of`; `Launcher.retry`, `OrcaLauncher.retry` |
| `record.py` | `Entry` two fields; `_new_entry`; `_entry` validation; `PendingContext.launch_prompt`; `SCHEMA_VERSION` 3 and `_migrate_2_to_3`; `RETRY_MAX_AGE`; Orca id pattern; `retry_due`; `mark_retry_closed`, `mark_retry_outcome` |
| `cycle.py` | `_Cand.issue` optional; `_find_orca_or_skip` and `_origin_gate` extracted from `_launch`; `_launch` passes the prompt into `PendingContext`; `_recover_unknown`, `_replay`; call in `_steps`; `status_report` fields |
| `audit.py` | the rows of section 5, including `implement_move_not_newer` |
| `predicates.py` | `implement_move_newer` (section 4.9.2); `tests/issue_watch/test_predicates.py` gets its cases |
| `cli.py` | text form of `status` prints the new retry lines (`cli.py:177-185`) |
| `/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher.md` | NG-5 (line 76), AC-9 (line 903), design FR-015, C20 (line 107), FU-8 (line 881), Q2 (line 887), the 7.3 note (line 478), the 7.4 table (from line 481) gains T-14 and T-15 |
| `/home/coder/workspaces/worktrees/IronClaude/issue-819/docs/designs/issue-watcher-setup.md` | section 10 reasons (line 345), section 10.4 `status` fields (line 466), section 11.4 (lines 552-562), the FU-8 row (line 769) |

Docs edits need the owner's approval in chat before they are made.

## 9. Order of work and gates

1. **Path fix** (requirements 4.1): FU-1 records real success and lost-reply replies; `OPERATION_ID_PATHS` and both `_assumed_shape` fixtures are replaced; a test proves a recorded success maps to `launched`. Useful alone.
2. **Implement re-arm repair** (section 4.9) inside W11, tests first: the failing test on today's code, then R-1. Owner answer OQ-IMPL: no separate issue. It can ship before the retry code, in the same change set.
3. **W11 code and tests** with `AUTO_RETRY_ALLOWED = False`, merged as one unit (schema 3 cannot be read by an older watcher).
4. **FU-1 retry steps U1 to U12** on a separately approved disposable issue, recording session counts and submitted-prompt counts.
5. **Owner answers Q2** in chat.
6. **A reviewed commit** flips the gate and un-skips the coupling test.

````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md:390-465

````markdown
## 10. Requirement traceability

| Requirement | Where in this design |
|---|---|
| FR-1 reach and eligibility | 3.3 `retry_due`, 4.2 steps 2 and 3, 4.4 steps 3 to 6 |
| FR-2 saved first | 4.4 steps 7 and 8, T-14 |
| FR-3 same command, same prompt | 3.1 `launch_prompt`, 4.4 step 4, 4.5 |
| FR-4 no day-cap charge | 4.4 (no day-cap step), T-15 keeps `launches` |
| FR-5 outcome mapping | 4.5, 4.8 |
| FR-6 marker first | 4.2 step 3.2 |
| FR-7 deadline | 4.4 steps 6 and 8 |
| FR-8 status | section 6 |
| FR-9 audit and exits | section 5 |
| FR-10 gate closed is today | 4.1 |
| FR-11 one replay per cycle | 4.2 and D-2 (narrowed) |
| FR-12 hostile replies | 4.5 |
| FR-13 legacy entries | 3.2 and D-6 |
| FR-14 dry run | 4.4 D-12 |
| FR-15 Implement launches | D-8 and 4.9 (R-1 replaces both options of the requirement) |

## 11. Unverified, and what is not designed

- All Orca reply shapes and behaviours: `RETRY_REPLY_PATHS`, refusal codes, whether a replay can start a second session (U1), after an Orca restart (U9), the admission of an unseen id (U6): settled only by FU-1. If U1 or U9 fails, W11 is not built and the gate stays False.
- The 60-minute lease and 24-hour age limit are the values of `LEASE` and `STALE_AGE_S` today (VERIFIED `record.py:475`, `cycle.py:46`); whether 24 hours is inside Orca's admission window is UNVERIFIED (U6).
- One revalidation per cycle (D-2) rests on `RESERVED_CALLS = 4` and on one revalidation costing four reserved calls; the cost per call was read in `_revalidate` but not counted by a run.
- A watcher-made first-launch id (OQ-ID) is not designed here: all three debate advocates called it a separate follow-up.
- The section 4.9 trace was read in the code, not run; the failing test of 4.9.3 is the first step of the work. Code, tests and doc edits are not written.

## 12. Owner answers and open questions

**Recorded from chat, 2026-12-02** (the owner's message, in the owner's words: "Q2-a", "Oq-id yes", "Oq-impl no , add root cause debug and remediation to w11 work", and "Dq-1" with no value):
- Q2: **A**, the full original launch command plus `--retry-launch <id>`. Still subject to the live-test step U7.
- OQ-ID: **yes**. A separate follow-up is wanted; a draft body for it is at `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/followup-oq-id-issue-draft.md`. The coordinator filed it, unchanged from the draft, as issue 1062 (https://github.com/IronbellyOrg/IronClaude/issues/1062).
- OQ-IMPL: **no**, with the instruction to add root-cause debug and remediation to W11. Done in D-8 and section 4.9; the OQ-IMPL block below is superseded.
- DQ-1: **yes**, given in chat on 2026-12-02 06:27 UTC, in the owner's words: "Dq-1 yes". The design stands as written: D-2, D-3 and D-6 are accepted.

The questions as first asked follow, unchanged.

**Q2. Which retry command form should the watcher use: the full original launch command with `--retry-launch <id>` before `--json`, or the short form `<orca> agent launch --retry-launch <id> --json`?**
- `Q2: A, full original argv plus --retry-launch.` Recommended. `retry_argv` is used unchanged; still subject to FU-1 step U7.
- `Q2: B, short form.` A second argv builder is added and FU-1 must show it replays the original operation.
- `Q2: C, decide after FU-1.` W11 stays unbuilt until the live test tries both forms.

**OQ-ID. Should a follow-up let the watcher make its own operation id on the first launch, so that a timeout is recoverable?**
- `OQ-ID: yes.` A separate issue is filed with its own FU-1 run; W11 is unchanged.
- `OQ-ID: no.` Nothing is filed; a first launch the watcher kills at 120 seconds stays without an id and is left to a person.

**OQ-IMPL. Should the Implement re-arm hazard be filed as its own defect issue?**
- `OQ-IMPL: yes.` A defect issue is filed; W11 skips Implement entries until it is closed.
- `OQ-IMPL: no.` Nothing is filed; the repair must be part of the W11 change before the gate opens.

**DQ-1. Do you accept the three places where this design departs from the requirements (D-2 one revalidation per cycle, D-3 a definite no closes the allowance, D-6 the migration stamp uses `updated_at`)?**
- `DQ-1: yes.` The design stands as written.
- `DQ-1: no, keep the requirement for D-2, D-3 or D-6.` Name which; I rewrite that decision and its test list to match the requirement, and list what it costs (starvation under D-2 and D-3; a clock inside the migration for D-6).

## Revision 1: findings of the review of the first plan, to be fixed by this regenerated plan

The plan generated from this design first (package `TASK-WF-issueWatcherW11R-20261202-062844`) was reviewed by `/sc:reflect --mode pre` (report `.dev/reflect/pre-issueWatcherW11R-20261202063418/REPORT.md`, merged card `merged-card.md` in the same folder). The design above is unchanged. The new plan must fix these six blocking findings:

- **B1 (dry run and the shadow file).** `_commit_shadow` (`cycle.py:1407-1419`) treats a non-null `would_launch` as a launch and then saves the shadow file, so a replay dry run that sets `would_launch` writes it. The plan must say how the replay dry run reports without that save: carry the report in a separate attribute, or make `_commit_shadow` ignore a replay report; and the acceptance check must test that the store bytes and the shadow file are unchanged.
- **B2 (dry-run output).** No source text says a dry run "prints 'would retry'". The dry run prints `would_launch: N` (`cli.py:147-148`). The plan must name the real output the test asserts (the `retry_due` decision line and the `would_launch` report) or name the `cli.py` change that prints something new.
- **B3 (docs approval).** Section 8 says docs edits need the owner's approval in chat before they are made. The plan's two document tasks must carry that as a precondition: they do not start until the approval is recorded in chat; without it they stay not started and are listed as open.
- **B4 (damaged store and the migration).** `migrate` runs before validation and the loaders catch only `ValueError` and `RecursionError` (`record.py:399-400`). `_migrate_2_to_3` must pass through unchanged any `entries` that is not a dict and any entry that is not a dict or lacks `state` or `updated_at`, so that validation still rejects the file (`store_invalid`, exit 6); a test must cover `{"schema_version": 2}` and an entry without `state`, and the existing cases `tests/issue_watch/test_cycle.py:1690` and `tests/issue_watch/test_no_text.py:692` must keep their result.
- **B5 (re-arm refusal acceptance).** The refusal test must show that the refusal does not perform the re-arm (the entry stays `claimed`, `rearmed` is unchanged, no second launch); it must not require the whole `dispatch.json` to be byte-identical across a cycle, because a normal cycle still updates the considered time and the last-completed time (`cycle.py:1391-1400`).
- **B6 (test inventory).** The plan's acceptance criteria must name each case of section 7 and of the requirements' section 6 tests: reservation-save failure starts no process; deadline deferral and rollback after the save; no day-cap charge; successful replay then lease expiry and a late marker; replies with an id on stderr, conflicting ids, and a valid id in the wrong envelope; no fresh relaunch across failures and restarts; and a task for `tests/issue_watch/test_security_invariants.py` (no reply text is run, the argv holds only stored values, a hostile id never reaches a command).

The new plan must also not repeat these Medium findings:

- **M-07.** `retry_no_prompt` and `retry_id_unusable` are status-only reasons (section 5): they are not rows of `REASON_TABLE` (source counts nine audit rows).
- **M-08.** The recovery pass stops after `_replay` whatever its result, and first stops when `halt` is set or `timeout_for` is None (section 4.2 steps 3.1 and 3.3).
- **M-09.** In `_replay` a definite no is only `revalidation_failed` or an owner or Project skip; `budget_exhausted` and the `implement_source_*` skips defer without spending the retry.
- **M-10.** The test edits for schema 3 also include `tests/issue_watch/test_record.py` lines 86-106, 420, 453, 477, 509 and 2417 and `tests/issue_watch/test_cycle.py` lines 3473 and 5146.
- **M-11.** `_Cand.issue` has two readers that need a value: `_approve` (`cycle.py:962`) and `_examine` (`cycle.py:1135`).
- **M-12.** A retained undiscovered Implement entry may fail the replay's source check, because `set_seen_status` prunes `seen_status` for undiscovered issues (`record.py:794-799`) and `implement_source_check` gives `implement_source_unknown` for a missing status (`predicates.py:349-355`). Section 7.2's case for it is unconfirmed: the plan's task must first read how discovery selects issues and then either keep the case or state what the test expects.
- **M-14.** Step 1 of section 9 (the operation-id path fix) is not in this plan; W11 is harmless to merge while `AUTO_RETRY_ALLOWED` is False, and the pull request says the gate stays closed until step 1 and the live test are done.
- **M-15.** Section 7.2's case "Implement entry skipped" contradicts D-8 and section 4.9 and is not a test of this plan.
````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/TASK-WF-issueWatcherW11R-20261202-065326.md:1-195

````markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueWatcherW11R-20261202-065326
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# Implement the issue watcher W11 retry and the Implement re-arm repair

Source: ./source.md
Goal: The watcher code, its tests and its two design documents carry the gated one-retry recovery of an unknown launch (W11) and the repair of the Implement re-arm defect, as the source design specifies, with `AUTO_RETRY_ALLOWED` left False and no live test run.

## Constraints

- All code is under `src/superclaude/cli/issue_watch/` and all tests under `tests/issue_watch/`; paths in the tasks are repo-relative. Line numbers in the source were read on 2026-12-02 and must be re-read before each edit.
- This plan covers steps 2 and 3 of the source's section 9 (the re-arm repair, then the W11 code and tests with the gate False) and the document edits of the source's section 8. It does not cover step 1 (the operation-id path fix needs real replies recorded by the live test), step 4 (the live test, U1 to U12), step 5 (Q2 is answered A) or step 6 (flipping the gate). Nothing in this plan changes `OPERATION_ID_PATHS`.
- `AUTO_RETRY_ALLOWED` stays `False` in every task. No task runs Orca or any command that starts an agent or session; all tests use `FakeRunner`, `FakeLauncher`, an injected clock and a temporary store.
- Nothing under `.claude/` is created or changed. Python commands run through `uv run` (for example `uv run pytest tests/issue_watch -q`).
- The source's section 12 records the owner's answers: Q2 is A, OQ-ID is yes (filed as issue 1062), OQ-IMPL is no (the repair is part of this work), DQ-1 is yes (design decisions D-2, D-3 and D-6 stand). The source's section 8 also says edits to the two design documents need the owner's approval in chat first; no such approval is recorded in section 12, so Tasks 12 and 13 do not start until it is recorded in chat, and a run without it leaves them not started and lists them as open.
- The source's Revision 1 section lists the findings of the review of the first plan; this plan fixes its six blocking findings and does not repeat its Medium findings. W11 is harmless to merge while `AUTO_RETRY_ALLOWED` is False; the gate stays closed until the operation-id path fix (source section 9, step 1) and the live test are done, and the pull request says so.

## Phase 1: Prove and repair the Implement re-arm defect

## Task 1: Add the failing root-cause test for the Implement re-arm defect

In `tests/issue_watch/test_cycle.py`, add `test_implement_launch_unknown_then_claimed_is_not_rearmed_by_the_same_move`. It follows section 4.9.3, step 1, of ./source.md: an Implement launch ends `unknown` (the fake launcher returns an unknown outcome, and `_launch` puts the earlier source Status back into `seen_status`, `cycle.py:1359-1361`); the entry's claim marker then appears and a cycle records `claimed` (T-10); the next cycle sees the live Project Status still Implement, moved by an approver at a time before the entry's `pending_at`. Build the scenario from the helpers the existing re-arm cases in that file already use (find them with a search for `rearm` and `Implement` in `tests/issue_watch/test_cycle.py`). The test asserts the post-fix behaviour: a skip with reason `implement_move_not_newer`, the entry still `claimed`, no second launch call on the fake launcher. Run the test on the unchanged code and keep its output.

Acceptance criteria:
- `tests/issue_watch/test_cycle.py` contains the test named above, and it uses only the existing fakes (no real Orca, no network).
- On the code as it stands before Task 3, the test fails because a second launch is made; the run output is saved at `./artifacts/t1-red.log` and names the failing assertion. This failure is the proof of the root cause in ./source.md section 4.9.1.
- Every other test in `tests/issue_watch/test_cycle.py` has the same result as before the task was started.

## Task 2: Add `implement_move_newer` to the predicates

In `src/superclaude/cli/issue_watch/predicates.py`, add `implement_move_newer(events: Iterable[StatusEvent], project_id: str, since: datetime) -> bool` next to `implement_mover_check` (`predicates.py:371`). It uses the same event rule: only Status events of the configured Project count, and the newest by `created_at` decides, a later position in `events` winning a tie. It returns True only when that newest event's `created_at` is later than `since`; with no event for the Project it returns False. If it helps, factor the newest-event selection into a private helper that both functions call, without changing the result of `implement_mover_check` (its one production caller is `_rearm`, `cycle.py:1027`, and two tests call it at `tests/issue_watch/test_predicates.py:766` and `:770`). Add a matrix test in `tests/issue_watch/test_predicates.py` beside `test_implement_mover_check_matrix__i891`.

Acceptance criteria:
- `implement_move_newer` exists with the signature above and a docstring that states the rule.
- The new matrix test covers: no events, events for another Project only, newest event older than `since`, newest event equal to `since` (False), newest event later (True), and two events with the same `created_at` where the later position wins.
- `uv run pytest tests/issue_watch/test_predicates.py -q` passes, including the unchanged `implement_mover_check` tests.

## Task 3: Refuse a re-arm whose Implement move is not newer than the launch

Depends on: Task 1, Task 2

In `_rearm` (`src/superclaude/cli/issue_watch/cycle.py:1027-1062`), after the call to `implement_mover_check` and before `record.rearm`, require `predicates.implement_move_newer(status_events, cfg.project_id, since)` where `since` is the entry's `pending_at`, or its `updated_at` when `pending_at` is None, plus the clock-skew allowance `SKEW_WARN_S` (read its value in `cycle.py` first; it is used near line 809). When it returns False, raise `_Skip("implement_move_not_newer")`; because this happens before `record.rearm`, the store is unchanged by a refusal. Add `"implement_move_not_newer": ("skip", 0)` to `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` beside the other `implement_*` skips (`audit.py:88-92`), and update the two pinned lists in `tests/issue_watch/test_audit.py` (near lines 85 and 154). Then update every existing re-arm test in `tests/issue_watch/test_cycle.py` whose Status event is dated at or before its entry's `pending_at`, so each one models a real later move. Add the passing-direction test: a later move to Implement still re-arms.

Acceptance criteria:
- The Task 1 test now passes; the run output is saved at `./artifacts/t3-green.log`.
- A new test shows a person's move to Implement made after the launch (later than `pending_at` plus the allowance) still re-arms the entry.
- In the refusal test, the refusal does not perform the re-arm: the entry is still `claimed`, its `rearmed` record and `launches` are unchanged, and the fake launcher received no second call. This is the rule in the comment at `cycle.py:1046-1049`; the test does not require the whole `dispatch.json` to be byte-identical, because a normal cycle still updates the considered time and the last-completed time (`cycle.py:1391-1400`).
- `uv run pytest tests/issue_watch/test_cycle.py tests/issue_watch/test_predicates.py tests/issue_watch/test_audit.py -q` passes.

## Phase 2: Entry and store (record.py)

## Task 4: Add the two entry fields, the pending-save binding and the schema 3 migration

In `src/superclaude/cli/issue_watch/record.py`: add `retry_at: datetime | None = None` and `launch_prompt: str | None = None` at the end of `Entry` (`record.py:72`); set both to None in `_new_entry` (`record.py:501`); validate them in `_entry` (`record.py:187`) with `_opt_time` for `retry_at` and a check for `launch_prompt` of "a `str` of at most 200 characters" (this module does not import `PROMPT_PATTERN`; `cycle.py` applies it at use); add `launch_prompt: str | None = None` to `PendingContext` (`record.py:110`) so `mark_pending` writes it through `**asdict(ctx)` with no other change. Raise `SCHEMA_VERSION` to 3 (`record.py:31`) and register `_migrate_2_to_3` in `MIGRATIONS` (`record.py:277`): every entry gains `launch_prompt: null`; every entry gains `retry_at`, set to that entry's own `updated_at` string when its state is `unknown` and null otherwise (the migration is a pure function with no clock); `schema_version` becomes 3. The migration runs before validation and the loaders catch only `ValueError` and `RecursionError` (`record.py:399-400`), so `_migrate_2_to_3` must leave unchanged any `entries` that is not a dict, and any entry that is not a dict or lacks `state` or `updated_at`, so that validation still rejects the file as `store_invalid` (exit 6) and a damaged store never becomes an uncaught `KeyError` or `TypeError` (exit 1); the existing step at `record.py:272-274` is safe only because it copies the dict. In `src/superclaude/cli/issue_watch/cycle.py`, make `_launch` pass the `prompt` it built (`cycle.py:1295`) into `PendingContext` (`cycle.py:1321-1328`). Update the tests that hard-code store schema 2: `tests/issue_watch/test_cycle.py:5161`; `tests/issue_watch/test_record.py` at lines 132, 181, 461, 559, 1820, 1825, 2406 and 2411; and the case at `tests/issue_watch/test_record.py:484`, which patches `SCHEMA_VERSION` to 3 and should use a number higher than the new real one so the patch stays meaningful. Also update, by reading each: `tests/issue_watch/test_record.py:86-106` (`entry_raw` needs the two new keys, because `_entry` checks the exact key set at `record.py:189`), `:420`, `:509` and `:2416-2417` (these treat version 3 as too new; use 4), `:453` (`V0_STEPS` needs a step for version 2) and `:477` (`set(record.MIGRATIONS) == {1}`); and in `tests/issue_watch/test_cycle.py`, `:3473-3493` (the exact pending-entry dict gains the two keys) and `:5146` (the migrations map needs the step for version 2). Other loaders of the store pass through `migrate` and gain the step with no edit of their own: `cycle.py:1504`, `cli.py:278`, `dispatch.py:233` and `:273`, `first_run.py:294`. The `schema_version=2` arguments at `tests/issue_watch/test_cycle.py:204` and `tests/issue_watch/test_cli.py:1145` describe a config file, not the store, and stay. Add tests for the round trip, a hostile `launch_prompt` (a non-string and a string over 200 characters are refused), `mark_pending` writing the prompt, and the migration (legacy `unknown` entry stamped from its `updated_at`, other states null, `launch_prompt` null).

Acceptance criteria:
- A schema 2 store loads, is migrated to 3 with the stamp rule above, and is saved by a real cycle; a dry run does not save it (`cycle.py:781-782`).
- After a first launch in a test, the entry's `launch_prompt` equals the prompt sent to the fake launcher.
- A damaged store (`{"schema_version": 2}` with no `entries`, and an entry with no `state`) still ends as `store_invalid` (exit 6), and the existing cases at `tests/issue_watch/test_cycle.py:1690` and `tests/issue_watch/test_no_text.py:692` keep their result; a new test covers the two inputs.
- Existing `PendingContext(...)` callers (`tests/issue_watch/test_cycle.py:2477` and `:2034`, `tests/issue_watch/test_dispatch.py:230`, `tests/issue_watch/test_record.py:961`) still construct without change.
- `uv run pytest tests/issue_watch -q` passes.

## Task 5: Add `retry_due`, `RETRY_MAX_AGE` and the transitions T-14 and T-15

Depends on: Task 4

In `src/superclaude/cli/issue_watch/record.py`, beside `BACKOFF` and `LEASE` (`record.py:472-475`) add `RETRY_MAX_AGE = timedelta(hours=24)` and a compiled pattern for Orca's id format `^\d{13}-[0-9a-f]{32}$`. Add the pure function `retry_due(entry: Entry, now: datetime, *, max_age: timedelta = RETRY_MAX_AGE) -> str | None` that returns None when the entry may be replayed as far as local data can tell, else one of: `not_unknown`, `retry_closed`, `retry_no_id`, `retry_id_unusable`, `retry_no_prompt`, `retry_context_changed` (launch_cwd is None), `retry_too_old` (pending_at is None or `now - pending_at >= max_age`), checked in that order. Add T-14 `mark_retry_closed(doc, n, reason, now)`: from an `unknown` entry whose `retry_at` is None only, sets `retry_at = now` and `last_reason` to `retry_started` or `retry_not_attempted` (any other reason raises `ValueError`), leaves `updated_at` unchanged, and raises `TransitionError` through `_refuse` (`record.py:486`) from any other start. Add T-15 `mark_retry_outcome(doc, n, outcome_reason, now)`: from an `unknown` entry with `retry_at` set and `last_reason == "retry_started"` only; `retry_launched` moves the entry to `launched` with `lease_expires_at = now + LEASE` and `updated_at = now`; `retry_unknown`, `retry_refused`, `retry_protocol_fault` and `retry_spawn_error` change only `last_reason`; `operation_id`, `retry_at` and `launches` are always kept; it never calls `mark_unknown`. Add the tests in `tests/issue_watch/test_record.py`.

Acceptance criteria:
- `retry_due` has one test case per reason string and one for None.
- T-14 and T-15 each have table-style cases, and a negative test shows every other state pair for these two functions raises `TransitionError` (`test_t14_table_rejects_unintended_edges`-style).
- A test shows a refused or lost reply leaves `operation_id` and `launches` unchanged and `updated_at` unchanged, and a success sets the lease to 60 minutes after `now`.
- `uv run pytest tests/issue_watch/test_record.py -q` passes.

## Phase 3: Launch layer (launch.py)

## Task 6: Add the gate constant, the replay reply mapping and `Launcher.retry`

In `src/superclaude/cli/issue_watch/launch.py` add: `AUTO_RETRY_ALLOWED = False` with a docstring that follows `GOVERNED_LEVELS_ALLOWED` (`launch.py:49-62`: no config key or environment variable is the switch; flipped only by a reviewed commit); a frozen dataclass `RetryOutcome` with `kind` in `launched`, `unknown`, `refused`, `protocol_fault`, `spawn_error` and a `detail` from a closed set `RETRY_DETAILS`; a tuple `RETRY_REPLY_PATHS` holding the key paths of the success id, the `ok` flag and the error code, marked PROPOSAL and UNVERIFIED like `OPERATION_ID_PATHS` (`launch.py:76-82`), whose values follow the source's section 4.5 (success id at `result.operationId`, error at `error.code`, both stdout JSON); and the pure function `retry_outcome_of(result: CommandResult, expected_id: str) -> RetryOutcome` that applies the seven ordered rows of the source's section 4.5 table (spawn error, timeout, same-id success, exit-0 error envelope, different id, non-zero exit with an error object, everything else), never reading or running any `recoveryCommand`, `nextSteps` or `launchRequest` text. Add `retry(self, orca, worktree, prompt, operation_id, timeout) -> RetryOutcome` to the `Launcher` protocol (`launch.py:332`) and to `OrcaLauncher` (`launch.py:407`): validate the timeout with `_check_timeout`, build the argv only with `retry_argv`, run it with `cwd=str(worktree)`, and map the result with `retry_outcome_of`. Leave `outcome_of`, `launch_argv`, `retry_argv` and `OPERATION_ID_PATHS` unchanged. In `tests/issue_watch/conftest.py` add a scripted `retry` method to `FakeLauncher` (`conftest.py:251`). Add assumed-shape reply fixtures under `tests/issue_watch/fixtures/_assumed_shape/` for a replay success, a refusal and an exit-0 error envelope, and the tests in `tests/issue_watch/test_launch.py`.

Acceptance criteria:
- `tests/issue_watch/test_launch.py` has one case per row of the source's section 4.5 table, including the zero-exit error envelope, the different id and a reply that carries recovery text (which must not change the result or be executed).
- A test shows `OrcaLauncher.retry` runs exactly the argv `retry_argv(orca, worktree, prompt, operation_id)` returns, with `cwd` set to the stored directory, and that the gate constant is False.
- `FakeLauncher.retry` exists, and the dependency wiring case at `tests/issue_watch/test_cli.py:677` still passes.
- `uv run pytest tests/issue_watch/test_launch.py tests/issue_watch/test_cli.py -q` passes.

## Phase 4: The cycle (cycle.py and audit.py)

## Task 7: Add the retry audit reasons

Depends on: Task 6

In `src/superclaude/cli/issue_watch/audit.py` add to `REASON_TABLE` the rows of the source's section 5: entry reasons `retry_started` (exit 0), `retry_launched` (0), `retry_unknown` (7), `retry_refused` (7), `retry_protocol_fault` (7), `retry_spawn_error` (7) and `retry_not_attempted` (0); skip reasons `retry_due` (0) and `retry_stage_changed` (0): nine rows in all, as the source's section 5 counts them. `retry_no_prompt` and `retry_id_unusable` are status-only reasons (source section 5): they are not written to the audit log and get no row. `exit_for` (`cycle.py:507-509`) raises `KeyError` for an unlisted reason, so every reason the pass can write must be present. Update the pinned reason lists and any exit-code table in `tests/issue_watch/test_audit.py` (near lines 85 and 154).

Acceptance criteria:
- Every reason named in the source's section 5 table as written to the audit log is a key of `REASON_TABLE` with the stated kind and exit code.
- A test shows `exit_for` returns 7 for each of `retry_unknown`, `retry_refused`, `retry_protocol_fault` and `retry_spawn_error`, and 0 for `retry_started`, `retry_launched` and `retry_not_attempted`.
- `uv run pytest tests/issue_watch/test_audit.py -q` passes.

## Task 8: Extract the shared launch guards and make the candidate issue optional

Depends on: Task 4

In `src/superclaude/cli/issue_watch/cycle.py` make two behaviour-preserving moves out of `_launch` (`cycle.py:1261-1369`): `_find_orca_or_skip(self) -> str` takes the deadline timeout, `probe_allowance`, `launch.find_orca`, and the `_Skip("budget_exhausted")` or `_Stop("orca_not_found", stamp=True)` outcomes (`cycle.py:1271-1287`); `_origin_gate(self) -> None` takes the tail of the guards: `store.disabled()`, `launch_allowed()`, the origin timeout and `_origin_ok`, and the second `launch_allowed()` (`cycle.py:1302-1318`). `_launch` calls both in the same order as today, keeps its day-cap checks and its `_revalidate` call where they are, and does not change its results. Change `_Cand.issue` (`cycle.py:548`) to `DiscoveredIssue | None`; the two readers that need a value are `_approve` (`c.issue.labels`, `cycle.py:962`, inside `cycle.py:954-974`) and `_examine` (`c.issue.assignees`, `cycle.py:1135`), and the new pass calls neither (it reads `snap.assignees` from a fresh `_revalidate` read, `cycle.py:1211`); guard both without changing behaviour, for example with `assert c.issue is not None`.

Acceptance criteria:
- Every existing test in `tests/issue_watch/test_cycle.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_shadow_acceptance.py` and `test_first_run.py` passes without edits.
- `_launch` contains no copy of the moved lines; both helpers are called from `_launch`.
- `uv run pytest tests/issue_watch -q` passes.

## Task 9: Add the recovery pass and the replay

Depends on: Task 3, Task 5, Task 6, Task 7, Task 8

In `src/superclaude/cli/issue_watch/cycle.py` add `_recover_unknown(self)` and `_replay(self, c)` exactly as the source's sections 4.2 to 4.4 and 4.7 specify, and call `_recover_unknown` in `_steps` after `_discover` and before `_candidates` (`cycle.py:758-772`). `_recover_unknown` returns at once when `launch.AUTO_RETRY_ALLOWED` is False; builds the work list from `self.doc.entries` with `record.retry_due(e, now) is None` and `e.launch_cwd == str(cfg.worktree)` (that directory existing), in ascending issue number; reads the claim marker for each entry through `github.marker_comments` and `self._val` (an unreadable marker defers that entry; a hit calls `self._claim(c, None)` and writes a `claimed` decision line); and stops as the source's 4.2 steps 3.1 and 3.3 say: before each entry it stops when `halt` is set or `timeout_for` is None, and it stops the pass after `_replay` returns, whatever the result (a step-2 deferral and a dry-run report included). `_replay` builds `_Cand(n, issue=None, entry=e, approval=<ApprovalResult from the stored approver_id, approval_event_id and approved_at>)` with `c.seen_prior = self.doc.seen_status.get(n)`, then runs the ten steps of the source's 4.4 table: dry-run report (the `retry_due` decision is reported like the other dry-run decisions, `self.would_launch = n` is set as the source says, and nothing is written; because `_commit_shadow` treats a non-null `would_launch` as a launch and then saves the shadow file (`cycle.py:1407-1419`), also set a second attribute `self.would_retry = True` and make `_commit_shadow` return before any shadow or dry-run save when it is set); `_find_orca_or_skip`; `_revalidate` (a transient read defers with no write; a definite no, meaning only `revalidation_failed` or an owner or Project skip, closes the allowance with T-14 reason `retry_not_attempted`; a `budget_exhausted` skip (`cycle.py:1189-1190`) and the `implement_source_unknown` and `implement_source_invalid` skips (`cycle.py:1247-1250`) defer without spending the retry); prompt equality, where `launch.build_claim_prompt(n, item.status_name, item.pipeline_name)` must equal the entry's `launch_prompt` (else T-14 `retry_not_attempted` with the skip reason `retry_stage_changed`) and `PROMPT_PATTERN` must match it; the ship gate (`level_gated`, deferred); `_origin_gate`; T-14 `retry_started` and `self._save()`; the second `launch_allowed()` check that restores the previous document without spending the retry; `launcher.retry(orca, cfg.worktree, e.launch_prompt, e.operation_id, LAUNCH_TIMEOUT_S)`; T-15 from the outcome, then `self.halt = True`, `launched_issue` or `attempted_issue`, and `self._cond(reason)`. Add the tests listed under Acceptance criteria to `tests/issue_watch/test_cycle.py`, `tests/issue_watch/test_crash_injection.py` and `tests/issue_watch/test_shadow_acceptance.py` (and `test_first_run.py` where the dry-run bytes are checked).

Acceptance criteria:
- With the gate False, a cycle behaves as before (`test_retry_gate_closed_is_today`: outputs equal today's apart from the schema number, the new keys and the new status fields); the tests that exercise the pass set the gate to True with `monkeypatch`.
- Named cases pass: `test_retry_first_lost_then_retry_launched`, `test_retry_also_lost`, `test_retry_refused_unknown_id`, `test_retry_skipped_marker_present`, `test_retry_write_ahead_crash`, `test_retry_never_reaches_failed_state` (no reply reaches `failed`, `abandoned` or T-4), `test_marker_read_failure_defers_unspent`, `test_retained_undiscovered_entry_requires_all_current_guards`, `test_one_replay_halts_all_dispatch`, `test_returned_recovery_text_is_never_executed`.
- Probe cases pass: a stale prompt slot gives `retry_no_prompt` with no replay; stage drift after approval closes the allowance with `retry_stage_changed`; two `unknown` entries, the first closed by a definite no and the second replayed in the next cycle; a clock step does not open a second replay; a malformed id never reaches Orca; and the source's section 4.9.3 step 3 variant: a replay ends `launched`, then `claimed`, and no re-arm follows.
- Crash cases (before the T-14 save, after it, during the replay, before the final save) show at most one replay across restarts.
- A dry run of a replay leaves the bytes of the store unchanged and creates or rewrites no shadow file and no `dry-run.json` (with no prior shadow file, none exists afterwards), adds nothing to `shadow_launches`, and reports through the existing dry-run output (`would_launch: N`, `cli.py:147-148`) plus the `retry_due` decision; no test asserts the string "would retry". `test_first_run.py` still passes.
- Further cases named by the source's section 7 and the requirements' section 6 pass: `test_retry_reservation_save_failure_starts_no_process`; `test_retry_deadline_deferral_and_rollback_after_save`; `test_retry_is_not_charged_to_the_day_cap` (`launches` and the day count unchanged); `test_retry_success_then_lease_expiry_and_late_marker`; reply-envelope cases (an id on stderr only, two conflicting ids, a valid id in the wrong envelope) each mapped by `retry_outcome_of` as the source's 4.5 table says and never to `launched` wrongly; and `test_no_fresh_relaunch_across_failures_and_restarts` (over a lost reply, a refused reply and a restart, `launcher.launch` is never called a second time).
- `test_retained_undiscovered_entry_requires_all_current_guards`: before writing it, read how discovery selects issues and how `set_seen_status` prunes `seen_status` for issues that left discovery (`record.py:794-799`, `predicates.py:349-355`). If the entry's `seen_status` is pruned, the replay is deferred by `implement_source_unknown` and the test asserts exactly that and says so in `./artifacts/t9-notes.md`; otherwise it asserts the replay proceeds through every current guard.
- `uv run pytest tests/issue_watch -q` passes.

## Phase 5: Status and CLI

## Task 10: Report the retry state in `status` and print it in the CLI

Depends on: Task 5, Task 6

In `status_report` (`src/superclaude/cli/issue_watch/cycle.py:1584-1651`) keep building the `retry` list from `unknown` entries that carry an id and a `launch_cwd` (decision D-10) and add to each item `retry_state` (`pending` when `record.retry_due` is None and the gate is on; `closed` when `retry_at` is set; otherwise `not_possible`), `retry_at` (UTC string or null) and `retry_reason` (the `retry_due` reason, or `gate_closed` while `AUTO_RETRY_ALLOWED` is False, or the entry's `last_reason` for `closed`, or, for `pending`, the issue's last skip reason found in the audit tail when there is one). `argv` is printed while the gate is closed and the retry is not closed, as today, and is null while the gate is on and once the retry is closed; the printed prompt comes from `entry.launch_prompt` first and from `launch-prompts.json` for older entries (`cycle.py:1636`). The status command stays read-only. In `src/superclaude/cli/issue_watch/cli.py` (`cli.py:177-185`) print the new fields in the text form; for a closed retry the line says to inspect the session in Orca first and to run `reset N --forfeit-guarantee` only after confirming that no session runs, and says "closed", never "replayed". Update the exact-fields test `test_status_json_has_exactly_the_design_fields` (`tests/issue_watch/test_cli.py:893`) with the three new keys and add cases for each state.

Acceptance criteria:
- `status --json` items carry `retry_state`, `retry_at` and `retry_reason`; a test per state (`pending`, `closed`, `not_possible` with `gate_closed`, `not_possible` with a `retry_due` reason) passes.
- With the gate on, no item has an `argv`; with the gate closed an open item keeps today's argv (the existing cases at `tests/issue_watch/test_cli.py:1006`, `:1034`, `:1202`, `:1213`, `:1222` still pass).
- `status` writes nothing: the existing no-write assertions pass and no store or audit file changes.
- `uv run pytest tests/issue_watch/test_cli.py tests/issue_watch/test_cycle.py -q` passes.

## Phase 6: Gate test and documents

## Task 11: Add the gate coupling test

Depends on: Task 6

Add `tests/issue_watch/test_auto_retry_gate.py`, modelled on the coupling test that guards `GOVERNED_LEVELS_ALLOWED` (find it by searching `tests/` for that constant and its un-skip comment, referenced in the docstring at `launch.py:53-54`). The new test passes while `launch.AUTO_RETRY_ALLOWED` is False and fails when it is True unless `docs/designs/issue-watcher-live-test.md` exists and records a result for each of U1, U2 and U9 (the live-test steps of the source's section 5, listed in `./source.md`). That file does not exist yet and this task does not create it.

Acceptance criteria:
- The test passes in the repository as it stands (gate False) and a second case that sets the constant True with `monkeypatch` and no live-test file fails as designed, shown by `pytest.raises` or an expected-failure marker the file explains in a comment.
- `uv run pytest tests/issue_watch/test_auto_retry_gate.py -q` passes.

## Task 12: Update the watcher design document

Depends on: Task 9

Precondition: the owner has approved the edits to the two design documents in chat (source section 8). If that approval is not recorded in the source's section 12 or in the session by the time this task is reached, do not start it: leave it not started and list it as an open step.

In `docs/designs/issue-watcher.md`, re-read each location and then edit it as the source's section 8 lists: NG-5 (line 76) keeps "no daemon mode, no in-cycle retry" and replaces "no automatic Orca retry" with "at most one automatic Orca replay, next cycle, gated; never a fresh launch"; AC-9 (line 903) is rewritten to the behaviour of Tasks 5, 9 and 10; the design's FR-015 and C20 (line 107) state the full-argv form, because the owner answered Q2 as A; FU-8 (line 881) points to this change; Q2 (line 887) records "A, answered by the owner on 2026-12-02"; the section 7.3 note "unknown: leaves only via claimed or reset" (line 478) gains the replay exit to `launched`; the section 7.4 transition table (from line 481) gains T-14 and T-15 as specified in the source's section 3.3; the section 7.2 entry field table (near line 429) gains `retry_at` and `launch_prompt` and the schema number 3 with its migration.

Acceptance criteria:
- Each of the locations above is changed and no other line of the file is changed.
- The new T-14 and T-15 rows match the behaviour tested in Task 5 (from-state, trigger, to-state and fields).
- A search of the file for "no automatic Orca retry" finds no remaining statement that contradicts the revised NG-5.

## Task 13: Update the setup runbook

Depends on: Task 10

Precondition: the same owner approval as Task 12. Without it, do not start this task and list it as an open step.

In `docs/designs/issue-watcher-setup.md`, re-read each location and then edit it as the source's section 8 lists: section 10 (exit codes and reason codes, starting at line 345; the reason table in 10.2 from line 378) lists the new reasons of Task 7 and `implement_move_not_newer` with their exit codes; section 10.4 (the status command, line 466) lists `retry_state`, `retry_at` and `retry_reason`; section 11.4 (lines 552-562) says the watcher tries the replay once by itself when the gate is on, how `status` shows a closed retry, that the printed command appears only while the gate is closed and is to be run only then, and that a person must inspect the session in Orca before any `reset N --forfeit-guarantee`; the FU-8 row (line 769) points to this change and says the live test (U1 to U12) is still open and the gate is closed.

Acceptance criteria:
- Each of the locations above is changed and no other line of the file is changed.
- The runbook states, in section 11.4, that the live test has not been run and the gate is False, so the watcher does not replay yet.
- The reason names and exit codes in section 10 equal the rows of `REASON_TABLE` after Task 7.

## Task 14: Add the security invariants tests

Depends on: Task 9

In `tests/issue_watch/test_security_invariants.py` (find the file; it exists beside the other watcher tests, and create it only if it does not), add the three cases the source's section 7 lists for it, using the existing fakes: no text of an Orca reply is ever executed or split into a command (a reply carrying `recoveryCommand`, `nextSteps` or `launchRequest` text leaves the argv and the runner calls unchanged); the argv of a replay holds only stored values (the orca path, the stored worktree, the stored prompt and the stored operation id); and a hostile operation id (a shell metacharacter string, an id of the wrong length) never reaches a command because `retry_due` stops it.

Acceptance criteria:
- The three cases exist and pass with `AUTO_RETRY_ALLOWED` set to True by `monkeypatch`, and each fails if the behaviour it names is removed (shown by reading the assertion; no mutation run is required).
- `uv run pytest tests/issue_watch/test_security_invariants.py -q` and `uv run pytest tests/issue_watch -q` pass.
````

## Coverage slice

| Requirement | Source line | Status | Tasks | Method |
|---|---|---|---|---|
| T-14 | 23 | covered | [5, 9, 12] | exact |
| T-15 | 23 | covered | [5, 9, 12] | exact |
| T-10 | 67 | covered | [1] | exact |
| T-4 | 82 | covered | [9] | exact |
| R-1 | 287 | UNMAPPED | [] | none |
| T-11 | 292 | UNMAPPED | [] | none |
| INF-001: One new method `_recover_unknown`, called in `_steps` after `_discover | 17 | covered | [9] | containment |
| INF-002: How many entries the pass revalidates per cycle | At most one | 18 | covered | [9] | containment |
| INF-003: Closes the entry's allowance with reason `retry_not_attempted`; the en | 19 | covered | [9] | containment |
| INF-004: Option a: a nullable `launch_prompt` in the entry, written in the `mar | 20 | UNMAPPED | [] | none |
| INF-005: After `_revalidate` returns the live Project item, rebuild the prompt  | 21 | covered | [9] | containment |
| INF-006: The schema 3 step stamps each `unknown` entry's `retry_at` with that e | 22 | covered | [4] | containment |
| INF-007: re-arming a `claimed` entry needs a Project Status move newer than the | 24 | covered | [3] | containment |
| INF-008: Extract two helpers from `_launch` and call them from both `_launch` a | 25 | covered | [8] | containment |
| INF-009: Unchanged: the `retry` list holds only `unknown` entries with an id an | 26 | covered | [9] | containment |
| INF-010: Not stored. `status` shows `pending` and, when the audit tail holds a  | 27 | covered | [10] | containment |
| INF-011: `launch.AUTO_RETRY_ALLOWED = False`, a module constant with the same d | 134 | covered | [6] | containment |
| INF-012: Change it to `DiscoveredIssue | None`. | 154 | covered | [8] | containment |
| INF-013: Add the same for `AUTO_RETRY_ALLOWED`: a test that fails when the cons | 358 | covered | [11] | containment |
| INF-014: `AUTO_RETRY_ALLOWED`; `RetryOutcome`, `RETRY_DETAILS`, `RETRY_REPLY_PA | 370 | covered | [6] | containment |
| INF-015: `_Cand.issue` optional; `_find_orca_or_skip` and `_origin_gate` extrac | 372 | covered | [9] | containment |
| INF-016: the rows of section 5, including `implement_move_not_newer` | 373 | covered | [6] | containment |
| INF-017: text form of `status` prints the new retry lines | 375 | covered | [10] | containment |
| INF-019: section 10 reasons (line 345), section 10.4 `status` fields (line 466) | 377 | covered | [13] | containment |
| INF-021: carry the report in a separate attribute | 449 | UNMAPPED | [] | none |
| INF-022: The plan must name the real output the test asserts | 450 | covered | [1] | containment |
| INF-023: they do not start until the approval is recorded in chat | 451 | covered | [12] | containment |
| INF-025: the refusal does not perform the re-arm | 453 | covered | [3] | containment |
| INF-026: and a task for `tests/issue_watch/test_security_invariants.py` | 454 | covered | [14] | containment |
