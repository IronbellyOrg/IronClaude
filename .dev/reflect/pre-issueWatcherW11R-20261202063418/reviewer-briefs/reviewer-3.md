## T1 card excerpt

## Structural / tech-debt section

- Task 8 changes `_Cand.issue` to optional; the only reader needing a value is `_approve`, which the new pass does not call.
- Task 4 changes the store schema 2 to 3 with a pure migration (no clock); retry_at stamped from updated_at (D-6).
- Docs Tasks 12 and 13 edit by line number from the source; line numbers can drift after code tasks (the plan says to re-read each location).

Return one reflection card in your reply (the orchestrator saves it). Begin with a line `persona: refactorer`. List findings as `F<n> [Blocking|Medium|Note] <claim>` with a file:line citation each and the consequence (what changes if the text is corrected). Blocking only for Decision, Missing or Safety consequences, and say which. Audit only what is supplied here plus what you can Read, Grep or Glob under the worktree. A zero-finding result is valid if you state what you checked. End with `calibrated self-confidence: <0-1>`.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-02T06:28:44Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/TASK-WF-issueWatcherW11R-20261202-062844.md:59-80

````markdown
## Task 4: Add the two entry fields, the pending-save binding and the schema 3 migration

In `src/superclaude/cli/issue_watch/record.py`: add `retry_at: datetime | None = None` and `launch_prompt: str | None = None` at the end of `Entry` (`record.py:72`); set both to None in `_new_entry` (`record.py:501`); validate them in `_entry` (`record.py:187`) with `_opt_time` for `retry_at` and a check for `launch_prompt` of "a `str` of at most 200 characters" (this module does not import `PROMPT_PATTERN`; `cycle.py` applies it at use); add `launch_prompt: str | None = None` to `PendingContext` (`record.py:110`) so `mark_pending` writes it through `**asdict(ctx)` with no other change. Raise `SCHEMA_VERSION` to 3 (`record.py:31`) and register `_migrate_2_to_3` in `MIGRATIONS` (`record.py:277`): every entry gains `launch_prompt: null`; every entry gains `retry_at`, set to that entry's own `updated_at` string when its state is `unknown` and null otherwise (the migration is a pure function with no clock); `schema_version` becomes 3. In `src/superclaude/cli/issue_watch/cycle.py`, make `_launch` pass the `prompt` it built (`cycle.py:1295`) into `PendingContext` (`cycle.py:1321-1328`). Update the tests that hard-code store schema 2: `tests/issue_watch/test_cycle.py:5161`; `tests/issue_watch/test_record.py` at lines 132, 181, 461, 559, 1820, 1825, 2406 and 2411; and the case at `tests/issue_watch/test_record.py:484`, which patches `SCHEMA_VERSION` to 3 and needs a number higher than the new real one. The `schema_version=2` arguments at `tests/issue_watch/test_cycle.py:204` and `tests/issue_watch/test_cli.py:1145` describe a config file, not the store, and stay. Add tests for the round trip, a hostile `launch_prompt` (a non-string and a string over 200 characters are refused), `mark_pending` writing the prompt, and the migration (legacy `unknown` entry stamped from its `updated_at`, other states null, `launch_prompt` null).

Acceptance criteria:
- A schema 2 store loads, is migrated to 3 with the stamp rule above, and is saved by a real cycle; a dry run does not save it (`cycle.py:781-782`).
- After a first launch in a test, the entry's `launch_prompt` equals the prompt sent to the fake launcher.
- Existing `PendingContext(...)` callers (`tests/issue_watch/test_cycle.py:2476` and `:2030`, `tests/issue_watch/test_dispatch.py:227`, `tests/issue_watch/test_record.py:961`) still construct without change.
- `uv run pytest tests/issue_watch -q` passes.

## Task 5: Add `retry_due`, `RETRY_MAX_AGE` and the transitions T-14 and T-15

Depends on: Task 4

In `src/superclaude/cli/issue_watch/record.py`, beside `BACKOFF` and `LEASE` (`record.py:472-475`) add `RETRY_MAX_AGE = timedelta(hours=24)` and a compiled pattern for Orca's id format `^\d{13}-[0-9a-f]{32}$`. Add the pure function `retry_due(entry: Entry, now: datetime, *, max_age: timedelta = RETRY_MAX_AGE) -> str | None` that returns None when the entry may be replayed as far as local data can tell, else one of: `not_unknown`, `retry_closed`, `retry_no_id`, `retry_id_unusable`, `retry_no_prompt`, `retry_context_changed` (launch_cwd is None), `retry_too_old` (pending_at is None or `now - pending_at >= max_age`), checked in that order. Add T-14 `mark_retry_closed(doc, n, reason, now)`: from an `unknown` entry whose `retry_at` is None only, sets `retry_at = now` and `last_reason` to `retry_started` or `retry_not_attempted` (any other reason raises `ValueError`), leaves `updated_at` unchanged, and raises `TransitionError` through `_refuse` (`record.py:486`) from any other start. Add T-15 `mark_retry_outcome(doc, n, outcome_reason, now)`: from an `unknown` entry with `retry_at` set and `last_reason == "retry_started"` only; `retry_launched` moves the entry to `launched` with `lease_expires_at = now + LEASE` and `updated_at = now`; `retry_unknown`, `retry_refused`, `retry_protocol_fault` and `retry_spawn_error` change only `last_reason`; `operation_id`, `retry_at` and `launches` are always kept; it never calls `mark_unknown`. Add the tests in `tests/issue_watch/test_record.py`.

Acceptance criteria:
- `retry_due` has one test case per reason string and one for None.
- T-14 and T-15 each have table-style cases, and a negative test shows every other state pair for these two functions raises `TransitionError` (`test_t14_table_rejects_unintended_edges`-style).
- A test shows a refused or lost reply leaves `operation_id` and `launches` unchanged and `updated_at` unchanged, and a success sets the lease to 60 minutes after `now`.
- `uv run pytest tests/issue_watch/test_record.py -q` passes.

````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/TASK-WF-issueWatcherW11R-20261202-062844.md:106-116

````markdown
## Task 8: Extract the shared launch guards and make the candidate issue optional

Depends on: Task 4

In `src/superclaude/cli/issue_watch/cycle.py` make two behaviour-preserving moves out of `_launch` (`cycle.py:1261-1369`): `_find_orca_or_skip(self) -> str` takes the deadline timeout, `probe_allowance`, `launch.find_orca`, and the `_Skip("budget_exhausted")` or `_Stop("orca_not_found", stamp=True)` outcomes (`cycle.py:1271-1287`); `_origin_gate(self) -> None` takes the tail of the guards: `store.disabled()`, `launch_allowed()`, the origin timeout and `_origin_ok`, and the second `launch_allowed()` (`cycle.py:1302-1318`). `_launch` calls both in the same order as today, keeps its day-cap checks and its `_revalidate` call where they are, and does not change its results. Change `_Cand.issue` (`cycle.py:548`) to `DiscoveredIssue | None`; the only reader that needs a value is `_approve` (`cycle.py:954-974`), which the new pass never calls, and any type-checker complaint must be answered without changing behaviour.

Acceptance criteria:
- Every existing test in `tests/issue_watch/test_cycle.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_shadow_acceptance.py` and `test_first_run.py` passes without edits.
- `_launch` contains no copy of the moved lines; both helpers are called from `_launch`.
- `uv run pytest tests/issue_watch -q` passes.

````

### .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/source.md:73-129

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

````

### src/superclaude/cli/issue_watch/record.py:72-125

````python
class Entry:
    """One issue's dispatch entry; every field is always present (None = null)."""

    issue: int
    state: str
    attempts: int
    launches: int
    operation_id: str | None
    approver_id: int | None
    approval_event_id: int | None
    approved_at: datetime | None
    launch_cwd: str | None
    launch_login: str | None
    launch_account_id: int | None
    consumed_at: datetime | None
    pending_at: datetime | None
    created_at: datetime
    updated_at: datetime
    lease_expires_at: datetime | None
    last_reason: str | None


@dataclass(frozen=True)
class StoreDoc:
    """The whole ``dispatch.json`` document, keyed by ``int`` issue numbers."""

    schema_version: int
    created_at: datetime
    next_permitted_at: datetime | None
    last_completed_cycle_at: datetime | None
    considered: Mapping[int, datetime]
    consumed_log: tuple[datetime, ...]
    entries: Mapping[int, Entry]
    seen_status: Mapping[int, tuple[str, datetime]]
    rearmed: Mapping[int, datetime]


@dataclass(frozen=True)
class PendingContext:
    """Approval and launch fields the ``pending`` write copies into the entry.

    Neither the design nor the spec defines this type; it is the minimal set of
    Entry fields set by transition T-4 (Open Question OQ-48).
    """

    approver_id: int
    approval_event_id: int
    approved_at: datetime
    launch_cwd: str
    launch_login: str
    launch_account_id: int


_STORE_KEYS = frozenset(
````

### src/superclaude/cli/issue_watch/cycle.py:1261-1369

````python
    def _launch(self, c: _Cand, approval: ApprovalResult) -> tuple[str, str | None]:
        d, cfg = self.deps, self.deps.config
        c.launching = True
        if self.dry_run:  # no probe, no Orca call, nothing written (FR-019, OQ-39)
            assert self.shadow is not None
            self.would_launch = c.n
            self.shadow = replace(
                self.shadow, shadow_launches=(*self.shadow.shadow_launches, self.now())
            )
            return "launched", None
        timeout = self.deadline.timeout_for(PROBE_TIMEOUT_S)
        if timeout is None:
            raise _Skip("budget_exhausted")
        out_of_time = False

        def probe_allowance() -> float | None:
            # Re-read before each probe: the first probe may have used the time.
            nonlocal out_of_time
            left = self.deadline.timeout_for(PROBE_TIMEOUT_S)
            out_of_time = left is None
            return left

        orca = launch.find_orca(d.runner, which=d.which, timeout=probe_allowance)
        if orca is None:
            if out_of_time:  # a deadline problem is not "orca not found"
                raise _Skip("budget_exhausted")
            raise _Stop("orca_not_found", stamp=True)
        try:
            item = self._revalidate(c)
        except _Transient:
            return self._fail(c, "revalidation_transient")
        try:
            # Built from the item the re-read just confirmed, so a Status or
            # Pipeline moved since examine can never launch the old command (R27).
            prompt = launch.build_claim_prompt(
                c.n, item.status_name, item.pipeline_name
            )
        except ValueError:
            return self._fail(c, "prompt_invalid")
        if self._day_cap_reached():
            raise _Skip("day_cap")
        if d.store.disabled():
            raise _Stop("disabled_mid_cycle", stamp=True)
        # Gate C fix C-1 (design 647-649): when the 120 s cut-off has passed or
        # fewer than 5 s are left, no git call starts and the step ends with no
        # entry and a budget_exhausted decision line. origin_mismatch (exit 2)
        # is only for a git call that ran and failed.
        if not self.deadline.launch_allowed():
            raise _Skip("budget_exhausted")
        origin_timeout = self.deadline.timeout_for(GIT_TIMEOUT_S)
        if origin_timeout is None:
            raise _Skip("budget_exhausted")
        if not self._origin_ok(origin_timeout):
            raise _Stop("origin_mismatch", stamp=True)
        # Gate C cycle 2 (N-1): the git call may itself have crossed the cut-off,
        # so the launch must not start after it (design 647).
        if not self.deadline.launch_allowed():
            raise _Skip("budget_exhausted")
        assert self.doc is not None and self.login is not None
        assert self.account_id is not None
        ctx = record.PendingContext(
            approver_id=approval.approver_id,  # type: ignore[arg-type]
            approval_event_id=approval.approval_event_id,  # type: ignore[arg-type]
            approved_at=approval.approved_at,  # type: ignore[arg-type]
            launch_cwd=str(cfg.worktree),
            launch_login=self.login,
            launch_account_id=self.account_id,
        )
        before_pending = self.doc  # restored whole: a partial undo fails validate
        self._set(record.mark_pending(self.doc, c.n, ctx, self.now()))
        c.marked = True
        # Issue 891: Implement (like every Status) is recorded only now, so a
        # skipped or failed attempt leaves the earlier value for the retry.
        self._set(
            record.set_seen_status(
                self.doc,
                c.n,
                item.status_name or "",
                self.now(),
                [i.number for i in self.discovered or ()],
            )
        )
        self._save()  # FR-010: durable before the launch call
        # Reflect R-1: the pending save may itself have crossed the 120 s cut-off
        # (design 647, AC-19). Put the previous document back and start no launch.
        if not self.deadline.launch_allowed():
            self._set(before_pending)
            c.marked = False
            self._save()
            raise _Skip("budget_exhausted")
        _remember_prompt(cfg.state_dir, c.n, prompt)
        outcome = d.launcher.launch(orca, cfg.worktree, prompt, LAUNCH_TIMEOUT_S)
        now = self.now()
        if outcome.kind == "launched":
            op = outcome.operation_id or ""
            self._set(record.mark_launched(self.doc, c.n, op, now))
            self.launched_issue = c.n
            return "launched", "launched"
        if item.status_name == "Implement":
            # No child is known to run: keep the source Status for a reset retry.
            self._set(record.restore_seen_status(self.doc, c.n, c.seen_prior))
        if outcome.kind == "unknown":
            self._set(record.mark_unknown(self.doc, c.n, outcome.operation_id, now))
            self.attempted_issue = c.n
            self._cond("launch_unknown")
            return "launch_unknown", "unknown"
        self._set(record.mark_spawn_error(self.doc, c.n, now))
        self._cond("spawn_error")
        return "spawn_error", "abandoned"
````

## Coverage slice

| Requirement | Source line | Status | Tasks | Method |
|---|---|---|---|---|
| T-14 | 23 | covered | [5, 9, 12] | exact |
| T-15 | 23 | covered | [5, 9, 12] | exact |
| T-4 | 82 | covered | [9] | exact |
| INF-001: One new method `_recover_unknown`, called in `_steps` after `_discover | 17 | covered | [9] | containment |
| INF-003: Closes the entry's allowance with reason `retry_not_attempted`; the en | 19 | covered | [9] | containment |
| INF-006: The schema 3 step stamps each `unknown` entry's `retry_at` with that e | 22 | covered | [4] | containment |
| INF-008: Extract two helpers from `_launch` and call them from both `_launch` a | 25 | covered | [8] | containment |
| INF-009: Unchanged: the `retry` list holds only `unknown` entries with an id an | 26 | covered | [9] | containment |
| INF-011: `launch.AUTO_RETRY_ALLOWED = False`, a module constant with the same d | 134 | covered | [6] | containment |
| INF-012: Change it to `DiscoveredIssue | None`. | 154 | covered | [8] | containment |
| INF-014: `AUTO_RETRY_ALLOWED`; `RetryOutcome`, `RETRY_DETAILS`, `RETRY_REPLY_PA | 370 | covered | [6] | containment |
| INF-015: `_Cand.issue` optional; `_find_orca_or_skip` and `_origin_gate` extrac | 372 | covered | [9] | containment |
| INF-016: the rows of section 5, including `implement_move_not_newer` | 373 | covered | [6] | containment |
