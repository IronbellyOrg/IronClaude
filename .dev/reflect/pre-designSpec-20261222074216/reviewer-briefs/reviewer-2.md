# Reviewer brief 2 (persona: qa)

## T1 card excerpt

Tier 1 card of the plan against its spec, the part for the qa lens (summary, the coverage and acceptance findings, the coverage paragraph). Verbatim from `.dev/reflect/pre-designSpec-20261222074216/t1-card.md`.

**Summary**

Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md` (8 tasks) against `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md`. Tier 1, advisory, read-only.
The plan is faithful to the spec and its source citations are accurate: I read every `record.py`, `cycle.py`, `audit.py`, `cli.py`, test-helper and design-document line the plan names and all of them say what the plan claims. The 12 + 12 + 2 tests of the spec map one to one onto Tasks 1, 2, 5, 6, 3 and 6.
No High finding. Four Medium: Task 4's literal code drops the `prune_consumed_log` result; Task 5's failed-save check cannot see the line it guards; no task runs lint, the full suites or even the new tests of Tasks 2, 5 and 6; Task 8 tags two out-of-scope requirements as "Covers".
Five Low findings (shared test helper in the wrong file, FU-11 wording drift, stale state diagram, warning visible only in `audit.jsonl`, unanswered in-flight-cap watch-out).
Numbers: 9 findings (0 High, 4 Medium, 5 Low). Coverage matrix: `.dev/reflect/pre-designSpec-20261222074216/artifacts/coverage-matrix.md`.

| ID | Severity | What is wrong or missing | Consequence if left as is | Citations (plan line; spec or source line it conflicts with) |
|---|---|---|---|---|
| F-03 | Medium | No task runs the final gates. The spec ends its order with "(7) lint and full test run" and budgets 1.0 hour for it; section 7.3 names `uv run pytest tests/issue_watch tests/issue_pipeline -v`, `make lint`, `make test` and "a failure that remains must be shown to fail identically on a clean copy of `origin/integration`". I searched the whole tasklist for `make lint`, `make test`, `ruff`, `lint` and `identically`: no hit. The only `pytest` commands are in Tasks 1, 3 and 4. Tasks 2, 5, 6, 7 and 8 have none, and the tests of Tasks 5 and 6 are written after Task 4's run, so no criterion requires the new tests to pass, and the `tests/issue_pipeline` test of Task 6 is never run by any command. | The plan can be marked done with the new tests never run, with a `ruff` failure that `make lint` would catch in CI, and without the clean-baseline comparison for any remaining failure. | Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:35`, `:63`, `:79` (the only run commands). Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:197`, `:208`, `:219`. |
| F-04 | Medium | Task 8 carries `Covers: REQ-821002, REQ-821003`. Those are the W14 check-config filesystem check and the W15 runbook rewrite, whose criteria ("check-config flags a state_dir on a network or non-persistent mount"; "a merged PR changes the runbook text") the plan deliberately does not build; the spec and the plan's own Constraint put them out of scope. Task 8 only writes a PR-body sentence saying they are not delivered. A `Covers:` tag asserts the task satisfies the requirement, and a per-task compliance check against the criteria block can only fail or push the implementer into scope creep. | A coverage count of 100 % of the REQ-82100x ids hides that two of three issue criteria are not delivered, or the compliance check on Task 8 fails for a reason no edit to Task 8 can fix. | Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:129` (and the Constraint at `:19`). Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:15`, `:227`, `:228`. |
| F-09 | Low | REQ-821001's "Watch out" says the in-flight cap counts store entries and "pruning must not drop an entry that still counts". Neither the plan nor the spec answers it with a line: the spec's definition of "inert" names launch decision, coordinator listing and day-cap count, not the in-flight count, and both treat the in-flight cap as out of scope. I searched the issue-watch and issue-pipeline code for `in-flight`, `inflight` and `FR-33`: no such cap exists today, so nothing breaks now. The file the watch-out cites (`SPEC.md:235`) was not checked. | A later in-flight cap that counts `failed` entries would see the count drop after a trim, and nothing in the delivered text tells its author. | Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:19` and `:41-52`. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:226`, `:19`, `:15`. |
| F-03 | Add a last task (Task 9, depends on Tasks 5, 6, 7, 8) that runs `uv run pytest tests/issue_watch tests/issue_pipeline -v`, `make lint` and `make test`, and states that a remaining failure is compared with a clean `origin/integration`. Also add the run command to the criteria of Tasks 2, 5 and 6. | The three commands exit 0, or the failing test ids are shown to fail identically on a clean checkout. |
| F-04 | In Task 8 (`...md:129`) replace `Covers: REQ-821002, REQ-821003` with a line that says they are excluded (spec `source.md:15`), and keep only the PR-body text criteria. | `grep -n "Covers" ` on the plan lists REQ-821002 and REQ-821003 nowhere; the coverage matrix then reports them as out of scope, not matched. |
| F-09 | Add one sentence to the Task 8 PR body or the T-16 row: "no in-flight cap exists in the code today; a future cap must decide whether a launch-free `failed` entry counts, because a trim removes it." | The sentence is present in `./artifacts/pr-body.md` or the T-16 row. |

**Coverage**

Full table: `.dev/reflect/pre-designSpec-20261222074216/artifacts/coverage-matrix.md`.

- Parsed IDs: 5 (T-13, T-16, REQ-821001, REQ-821002, REQ-821003); 4 matched, `coverage_pct` 0.8000. T-13 and T-16 are design-document row names, not requirements; the 21 real requirements `REQ-W13-001..021` do not match the ID regex and so are not parsed.
- Inferred rows (Pass 2): 100; 60 matched by the containment rule; `coverage_pct_union` 0.6095; deterministic `S_dev_density` 0.3905 (41 unmapped of 105). `inferred_count` (100) is above `parsed_count` (5), so the parse-density guard fires, for the structural reason above.
- Manual reading of the 40 unmapped INF rows: 37 are covered by a named task, an acceptance criterion or a Constraint line (many were missed only because the spec names tests without the `__w13` suffix); two of those, INF-013 and INF-014 (no entry-age test, no new per-issue GitHub read), are covered only by implication of Constraint line 20. Three are not covered: INF-095, the final lint and full-test gate (finding F-03), and INF-001 and INF-100, which are framing and "no open owner question", not work items. With T-13 (a pointer to an existing row) four rows are uncovered, a manual density of 0.0381.
- Every REQ-W13 number 001 to 021 maps to a task (checked by hand against `merged-requirements.md:158-178`): 001 Task 1; 002 to 008, 010, 017 Task 2; 005, 009, 011, 013, 016 Tasks 4 and 5; 012 Task 3; 014, 015 Task 6; 018, 019 Task 8; 020 Task 7; 021 Constraint line 19.
- S_scope 8 tasks; S_domains 3 (code, tests, docs); no infra or config path is named.


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T07:37:24Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-821 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-821

Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:1-229

`````markdown
# Design Spec: size bound for the issue watcher's dispatch store (issue 821, W13)

- Type: component. Format: spec. Date: 2026-12-22.
- Requirements source: `.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/merged-requirements.md` (REQ-W13-001 to 021; blind three-variant debate, base Variant A, convergence 1.0, no unaddressed HIGH invariant). Evidence trail: `adversarial/adversarial/` in the same folder.
- Code baseline: `origin/integration` d865ad2fc, worktree `/home/coder/workspaces/worktrees/IronClaude/issue-821`.
- Grounding: index_state: fresh, checked_at 2026-12-22T07:31:54Z, worktree_root `/home/coder/workspaces/worktrees/IronClaude/issue-821`; codegraph tools used: `codegraph_status`, `codegraph_callers` (`backoff_elapsed`, `warning_line`, `_commit_store`), `codegraph_impact` (`prune_consumed_log`), `codegraph_search` (`serialize_store`, `trim_store`: no existing symbol), `codegraph_node` with `symbolsOnly` (`record.py`). Every `file:line` below was read in the worktree before it was written; a graph answer was never used as a citation.
- Boundary: this document designs interfaces and behaviour. It contains no implementation; `/sc:implement` builds it.

## 1. Purpose and scope

The watcher keeps one entry per issue it ever acted on in `dispatch.json` (`StoreDoc.entries`, `record.py:99-110`) and removes entries only through `reset_entry` (abandoned or unknown, `record.py:912-926`) and `rearm` (claimed, `record.py:929-947`). Every other per-issue map is already bounded: `considered` and `seen_status` and `rearmed` are pruned to the discovered issues (`record.py:1004-1011`, `950-971`) and `consumed_log` to 24 hours (`record.py:899-902`). FU-11 (`docs/designs/issue-watcher.md:905`) defers a bound on `entries` until the saved file passes 1 MiB (1,048,576 bytes).

The live store is far from that trigger (33,465 bytes on 2026-12-22, read-only sample), so this is preventive work. The design delivers the smallest change that is provably safe: a size check on the exact saved bytes, removal of the one class of entry that is provably inert, and a visible warning when the file stays above the limit. It does not bound a store made of launched or claimed entries, and says so (section 8).

In scope: `record.py`, the commit point in `cycle.py`, the audit registry in `audit.py`, three design-document rows, tests. Out of scope: a schema change, compaction, a stored throttle, a `status` key, per-issue audit lines, an in-flight cap, the filesystem check (W14) and the runbook rewrite (W15).

## 2. What counts as safely finished: the durable-proof definition

"Finished" is the issue's word. The store holds no field that says an issue is finished, so this design replaces it with a property the code can prove: an entry is **inert** when removing it changes no launch decision at the moment of removal, no coordinator listing and no day-cap count. An entry is removable only when its inertness rests on **durable proof**: a fact written to disk by the only code path that can produce the entry's state, not a name, an age or a guess.

| Evidence | Durable? | Decision | Reason (source read) |
|---|---|---|---|
| The entry's own launch fields: `launches == 0`, and `consumed_at`, `pending_at`, `operation_id` null | Yes | **Accepted** as proof the entry never launched | `mark_pending` is the only writer of `launches` 1, `consumed_at` and `pending_at` (`record.py:638-675`) and its save precedes any spawn (design:541-551); validation forbids `launches` 1 without both times (`record.py:235-236`) and any `failed` entry with `launches` 1 (`record.py:237-238`). |
| `record.backoff_elapsed(entry, now)` | No (clock) | **Accepted as a guard only**: shows no live refusal now | An in-backoff `failed` entry routes to `_reclaim(c, "in_backoff")` (`cycle.py:1645-1646`); a past-backoff one falls through to every launch check, as no entry does (`cycle.py:1645`, `1647-1692`). Needs `attempts < 3` and 10 minutes (`record.py:628-635`). |
| A complete discovery read that lacks the issue | No | **Accepted as a selection guard only** | `self.discovered` is set after a successful read (`cycle.py:1333`); a truncated read stops the cycle (`cycle.py:1331`); discovery fails closed at 100 results (`github.py:747-748`, `1416-1417`). Absence has several causes (closed, unlabelled, unassigned, renamed label, changed login; `github.py:291-309`), so it never proves completion. |
| The state name alone (`failed`, `abandoned`, `claimed` "look finished") | n/a | **Rejected** | The `attempts_exhausted` tombstone is `abandoned` with `launches` 0 yet routes to `_reclaim` and blocks a launch until a person's `reset` (`cycle.py:1643-1644`, `1473-1485`; T-13, design:506). A `claimed` entry is listed by the coordinator (`discover.py:216-219`, `402`). |
| Entry age (`updated_at`) | n/a | **Rejected** | The seed constraint says proof, not age. Age also cannot tell an in-backoff entry from a finished one; the backoff predicate does. |
| GitHub says the issue is closed or Done | No | **Rejected** | Needs a new per-issue read (`github.py:513-523`) and does not survive a reopen plus a fresh approval, whose time is later than the old marker (`predicates.py:605-607`). |
| Approval or adoption rows | No | **Rejected** | Their states are `recorded`, `instructed`, `acked`, `revoked` and `reserved`, `started`, `uncertain` (`approval_record.py:44-45`); none means finished, and none lives in `dispatch.json` (`approval_record.py:4`). |
| The coordinator's completion command | No | **Rejected** | `complete.py` posts a result marker and moves the Project Status; it never opens `dispatch.json` (`complete.py:425-469`). |
| A counter of cycles an issue was absent | Would be | **Rejected** | Needs a new entry field: `_ENTRY_KEYS` is the exact key set (`record.py:147`, `193-196`), so a schema 4 and a migration. |
| A coordinator-written completion record | Would be | **Not available** | A new writer and field; an owner decision. The only route to bounding `claimed`, and named as a follow-up. |

**Conclusion.** The store holds durable proof of "never launched", and none of "finished". The removable class is therefore exactly: a `failed` entry that never launched, is past its backoff, and whose issue is absent from a complete discovery read. Every launched, claimed, unknown, pending and abandoned entry stays, the tombstone included.

**The one real cost, stated once.** Removing a `failed` entry restarts its attempt count. Untrimmed, attempts 2 plus one more pre-launch failure becomes the tombstone and never launches (`record.py:614-623`); trimmed, the same failure gives attempts 1 and the issue reaches the launch path after 10 minutes. No block that exists at removal is lost, but a future one can be postponed. This is an owner-visible limit (section 8), not a safety defect.

## 3. Component design

### 3.1 Components and traceability

| Component | File | Change | Requirements |
|---|---|---|---|
| C1 Store model | `src/superclaude/cli/issue_watch/record.py` | add `STORE_SIZE_LIMIT`, `serialize_store`, `trim_eligible`, `trim_store`; `FileStore.save` calls `serialize_store` | 001 to 008, 010, 017 |
| C2 Commit point | `src/superclaude/cli/issue_watch/cycle.py` | `_commit_store` calls `trim_store` and appends one warning after `save` | 009, 011, 013, 014, 016 |
| C3 Audit registry | `src/superclaude/cli/issue_watch/audit.py` | one reason, two keys, `warning_line` signature | 011, 012 |
| C4 Design record | `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md` | row T-16, FU-11 text, reason-table row | 020 |
| C5 Tests | `tests/issue_watch/`, `tests/issue_pipeline/` | tests of section 7 | 001 to 019 |
| Delivery | pull request | `Refs`, one sentence, three limits | 018, 019, 021 |

Reuse and non-collision, from the graph: `serialize_store` and `trim_store` are new names (no existing symbol). `backoff_elapsed` has one production caller, `_examine` (`cycle.py:1645`), plus tests; the new call is a second caller and changes nothing for the first. `_commit_store` has one caller, `_commit` (`cycle.py:2138`). `record.py` is used by 21 files (the coordinator's `discover.py`, `dispatch.py`, `first_run.py`, `cli.py` among them), so no existing signature changes: every addition is new and `FileStore.save` keeps its signature and write order.

### 3.2 C1: `record.py`

New names:

- `STORE_SIZE_LIMIT = 1_048_576` (module constant; bytes).
- `serialize_store(doc: StoreDoc) -> bytes`. Returns `json.dumps(_to_raw(doc), sort_keys=True, indent=2, ensure_ascii=True).encode() + b"\n"`, the body that `FileStore.save` runs today (`record.py:452-454`), moved out unchanged. Contract: the bytes of the file `save` would write, so the 1 MiB test cannot drift from the file.
- `FileStore.save(doc)`: replaces its inline `json.dumps` with `serialize_store`; the order stays `write_prepared_bytes`, `os.chmod 0o600`, `_fsync_dir` (`record.py:454-456`). The `Store` Protocol (`record.py:396-409`) is unchanged, so `CrashingStore` wrappers and every caller are unaffected.
- `trim_eligible(entry: Entry, discovered: frozenset[int] | None, now: datetime) -> bool`. An internal predicate (not an extension seam). Evaluates in this order and short-circuits: (1) `entry.state == "failed"`; (2) `entry.launches == 0` and `consumed_at`, `pending_at`, `operation_id` all `None`; (3) `backoff_elapsed(entry, now)`; (4) `discovered is not None` and `entry.issue not in discovered`. Step 1 must precede step 3 because `backoff_elapsed` raises `TransitionError` for any state but `failed` (`record.py:633-634`) and `_commit` does not catch it (`cycle.py:2147` catches only `OSError`). Total on every valid `Entry`: it never raises and never reads a clock.
- `trim_store(doc: StoreDoc, discovered: frozenset[int] | None, now: datetime, limit: int = STORE_SIZE_LIMIT) -> tuple[StoreDoc, tuple[int, ...], int]`.
  1. `size = len(serialize_store(doc))`.
  2. If `size <= limit` (exactly 1,048,576 is untouched) or `discovered is None`: return `(doc, (), size)` with the same object.
  3. `removed` = the issue numbers whose entry satisfies `trim_eligible`, ascending. If none: return `(doc, (), size)`.
  4. Return `(replace(doc, entries=<entries without removed>), removed, len(serialize_store(<new doc>)))`.
  Contract: pure (no I/O, no clock, no mutation of `doc`); idempotent (a second call removes nothing); changes only `entries` (`considered`, `consumed_log`, `seen_status`, `rearmed` and the scalars are untouched); `day_cap_count` is equal before and after for every `now`, because only entries with `consumed_at is None` go and `consumed_log` is not written. One extra serialization per saving cycle in the common case (a 30 KB store costs well under a millisecond); two when something is removed.

### 3.3 C2: `cycle.py`, the commit point

`_commit_store` (`cycle.py:2150-2166`) keeps its steps and adds three lines inside `if changed:`, directly after `prune_consumed_log`:

1. Build the discovery argument: `None` when `self.discovered is None`, else `frozenset(i.number for i in self.discovered)`. `self.discovered` is `tuple[DiscoveredIssue, ...] | None` (`cycle.py:1002`), set at `cycle.py:1333`; the file already converts it this way for `set_considered` (`cycle.py:2157`) and for the shadow file (`cycle.py:2178`). Passing the objects unconverted would make every issue look absent and remove entries of issues discovered in the same cycle.
2. `doc, removed, size = record.trim_store(doc, keep, now)`; assign `self.doc = doc`; `self.deps.store.save(self.doc)`; `self.dirty = False`.
3. After `save` returns: if `removed` is non-empty or `size > record.STORE_SIZE_LIMIT`, `self._warn("store_size_limit", store_bytes=size, trimmed_entries=len(removed))`. Because removal happens only above the limit, this equals "the size before the trim was above the limit". `store_bytes` is the size after the trim.

Placement facts. `_commit` runs inside `_locked_body`, inside `with deps.store.lock()` (`cycle.py:1163-1177`); `reset` takes the same lock (`cli.py:503-504`), so trim and save are one locked read-modify-write. A dry run goes to `_commit_shadow` (`cycle.py:2143-2146`) and never reaches the trim. `_conclude` writes `self.lines` then the cycle line (`cycle.py:2218-2225`), so the warning precedes the cycle line. Healthy cycles save every time, because `set_last_completed` sets `changed = True` (`cycle.py:2160-2162`). The `pending` save (`cycle.py:1970`), the budget-undo save (`cycle.py:1977`), the migration save (`cycle.py:1272`) and `reset` do not trim.

### 3.4 C3: `audit.py`, the closed registry

The audit module is a closed table; a warning reason needs every one of these (the pattern issue 900 used for `approvers_stale`/`approvers_age_s`):

| Spot | Location | Change |
|---|---|---|
| Reason | `REASON_TABLE` (`audit.py:121-126`) | add `"store_size_limit": ("warning", 0)` after `approvers_stale` |
| Key set | `_KEYS["warning"]` (`audit.py:395-408`) | add `store_bytes`, `trimmed_entries` |
| Types | `_TYPES` (`audit.py:412-437`) | `"store_bytes": (int, False)`, `"trimmed_entries": (int, False)` |
| Rules | `_RULES` (`audit.py:497-516`) | both `lambda v: v >= 0` |
| Builder | `warning_line` (`audit.py:641-675`) | two new keyword parameters `store_bytes: int | None = None`, `trimmed_entries: int | None = None`, passed into `_optional(...)`; without this `_warn` raises `TypeError` (`cycle.py:1052-1062`) |

Existing `warning_line` callers (27 per the graph, tests and `cli.py:432`) pass keywords with defaults, so none breaks. `exit_for("store_size_limit")` returns 0 from the table (`cycle.py:887-889`).

Why exactness matters: `audit.line` raises `ValueError` for a key outside the set or a failed rule (`audit.py:519-531`, `544-546`); `_warn` runs after the save and `_commit` catches only `OSError`, so a malformed line escapes the lock, ends the process with `cycle_crashed` (`cli.py:138-144`) and loses every audit line of the cycle, including `launched: N`. A full-cycle test is therefore a requirement (section 7).

### 3.5 C4: design record

- `docs/designs/issue-watcher.md` section 7.4 (`### 7.4 Transitions`, line 490): add row **T-16**: from `failed` with `launches` 0 and the null launch fields; trigger: the cycle's final commit with the saved size above 1,048,576 bytes, backoff elapsed and a complete discovery read lacking the issue; to: no entry; effects: only `entries` changes, `consumed_log` untouched, the attempt count is lost; function: `record.trim_store(doc, discovered, now, limit)`. The section 7.4 title promises "one function and one test each" (line 490), which T-16 meets.
- FU-11 (`docs/designs/issue-watcher.md:905`): "partly built by issue 821: launch-free `failed` entries trimmed above 1 MiB; every other state unbounded pending a durable completion record, which needs an owner decision".
- `docs/designs/issue-watcher-setup.md` reason table (rows at lines 620-623): add a row `| 0 | warning | `store_size_limit` | ... |` describing the line and its two keys, next to `approvers_stale`.

## 4. Data flow of one saving cycle

1. `run_cycle` takes the store lock (`cycle.py:1163`); `_steps` runs discovery (`self.discovered` is `None` until a read succeeds, then a tuple, possibly empty) and examines at most `MAX_CANDIDATES = 10` issues (`cycle.py:34`).
2. `_locked_body` calls `_commit` (`cycle.py:1177`). A dry run goes to `_commit_shadow` and stops here; the real store is not touched.
3. `_commit_store`: `set_considered`, `set_last_completed`, `prune_consumed_log` (existing).
4. New: `trim_store(doc, keep, now)` measures the exact bytes. At or below the limit, or with `keep is None`, the document is returned as it is; otherwise every inert `failed` entry is removed in one step.
5. `FileStore.save`: atomic replace, then `chmod`, then directory sync (`record.py:454-456`).
6. New: if anything was removed or the size is still above the limit, one `store_size_limit` line joins `self.lines`.
7. `_conclude` appends `self.lines` and the cycle line to `audit.jsonl` and the lock is released (`cycle.py:2200-2225`).

## 5. Behaviour, invariants and validation

### 5.1 What happens to each kind of entry

| Entry | Removed? | Why it is safe to keep or remove |
|---|---|---|
| `pending` | Never | Write-ahead record of a launch in progress; `_examine` skips it (`cycle.py:1613-1614`). |
| `launched` | Never | Lease and marker window decide the next step (`cycle.py:1631-1642`); `consumed_at` feeds the day cap. |
| `unknown` | Never | Replayed with no discovery filter (`cycle.py:1997-2001`); only `reset N` removes it. |
| `claimed` | Never | The coordinator lists it (`discover.py:216-219`, `402`); re-approval after a reopen would relaunch (`predicates.py:605-607`); re-arm acts on it (`cycle.py:1527-1576`). |
| `abandoned`, any reason | Never | Three reasons carry `pending_at` and `launches` 1 (`record.py:817-857`); the `attempts_exhausted` tombstone is a launch block removed only by a person's `reset` (`cycle.py:1643-1644`). |
| `failed`, in backoff or attempts 3 or more | Never | A live refusal (`cycle.py:1645-1646`); a hand-edited 3-attempt entry stays because `backoff_elapsed` is false forever (`record.py:635`). |
| `failed`, launch-free, past backoff, issue absent from a complete read | **Yes, only above the limit** | Never launched; no refusal at removal; no `consumed_at`; not listed by the coordinator. Cost: the attempt count restarts. |

### 5.2 Invariants the tests pin

- I1: the removed set is exactly the entries that satisfy all four clauses of `trim_eligible`, and only when `len(serialize_store(doc)) > limit`.
- I2: `day_cap_count(doc, now)` is equal before and after, at `now` exactly 24 hours after a `consumed_at`, one second before, and with repeated `consumed_log` times.
- I3: only `entries` changes; `considered`, `consumed_log`, `seen_status`, `rearmed` and the scalars are equal.
- I4: `trim_store` is pure, idempotent and deterministic, and returns the same object when nothing is removed.
- I5: `discovered is None` removes nothing; an empty `frozenset` counts as a complete read.
- I6: the trim runs only in `_commit_store`, under the lock, never in a dry run or another save.
- I7: exactly one new reason, `store_size_limit`, with integer keys `store_bytes` and `trimmed_entries`, written after `save` returns, and the registry of section 3.4 is complete.
- I8: the trimmed document passes `validate(_to_raw(...))` and round-trips through `FileStore.load`.

### 5.3 Validation against the existing architecture

- Layering is kept: `record.py` stays pure (standard library, times passed in, `record.py:3-7`), `cycle.py` orchestrates and logs, `audit.py` owns the closed vocabulary.
- No schema change: `SCHEMA_VERSION` stays 3 (`record.py:33`); no entry field is added; `_ENTRY_KEYS` is untouched.
- Write order and atomicity are unchanged; `FileStore.save` keeps its signature, so `Store` implementers and `CrashingStore`-style wrappers need no edit.
- Coordinator readers (`discover.py:396-403`, `dispatch.py:231-238`) read `claimed`, `pending`, `launched` and `unknown` only; none is removable, and they load without the lock, seeing the old or the new file (`record.py:454`).
- Consumers of changed behaviour: `status` counts of `failed` entries can drop (`cycle.py:2534-2536`); nothing else reads them.
- The interaction with re-arm, `_undo_rearm` and the replay pass is nil: re-arm and its undo finish before `_commit` (`cycle.py:1352-1355`, `1527-1603`), and the replay reads `unknown` entries only.

## 6. Failure and edge cases

| Case | Designed behaviour |
|---|---|
| Over the limit, nothing eligible | Saved intact; one `store_size_limit` line with `trimmed_entries` 0; exit code unchanged. |
| Exactly 1,048,576 bytes | Untouched (the trigger is strictly above). |
| Discovery failed (`discovered is None`) | Size measured, nothing removed; a warning still fires if above the limit. |
| Successful read with zero results (renamed label, changed login) | Counts as complete; every eligible `failed` entry may go, protected entries stay; attempt counts restart. A documented limit, not a safety loss. |
| `failed` entry still in backoff | Stays (`backoff_elapsed` false). |
| Save fails before the file replace | Old bytes survive; `state_dir_unwritable` stop (`cycle.py:2147-2148`); no warning. |
| `chmod` or directory sync fails after the replace | The trimmed file is on disk and no warning is written; no whole-save rollback is promised (`record.py:454-456`). |
| Malformed or unregistered warning | Crash after the save with every audit line of the cycle lost; prevented by the complete registry and a full-cycle test. |
| Clock moves backwards after a trim | A returning issue can make a first launch inside what would have been its backoff; it is not a duplicate launch. Documented; skew is only warned about (`cycle.py:1295-1300`). |
| Concurrent `reset` | Excluded by the shared lock. |
| Crash between the `pending` save and the commit | The file may stay above the limit until the next saving cycle. |
| Dry run | No trim, no warning, no "would trim" report. |
| Warning volume | One line per saving cycle while over the limit, the rate of `discovery_count`; rotation at 5 MiB with 4 old files (`audit.py:133-134`); `status` reads a 256 KiB tail and reports `limited` when cut (`audit.py:143`, `cycle.py:2406-2409`). No throttle, because one needs stored state. |

## 7. Test design

### 7.1 Fixtures

Reuse `entry_raw` (`tests/issue_watch/test_record.py:88`), `failed_entry_raw` (`:114`), `store_raw` (`:133`), `doc_of` (`:1017`), `doc_in` (`:1030`), `tmp_state` (`tests/issue_watch/conftest.py:250`) and, for cycle tests, `_run` (`tests/issue_watch/test_cycle.py:1882`), `_seed_doc` (`:3108`), `_claimed_run` (`:6335`), `gate_open` (`:8417`) and `_warnings_of` (`:9585`).

One new helper builds a store of an exact byte size: start from valid entries (eligible `failed` entries from `failed_entry_raw`, one of each protected kind from `entry_raw`), then lengthen the absolute `launch_cwd` of a protected entry with ASCII characters until `len(serialize_store(doc))` equals the target. `launch_cwd` accepts any absolute path (`record.py:209`), the writer escapes only non-ASCII (`ensure_ascii=True`), so one character is one byte; a `failed` entry has `launch_cwd` null and cannot carry the padding. Each store holds at least one otherwise-eligible entry, asserts its own size precondition and loads through `FileStore.load` before the run. Tests are proposed here and run only by `/sc:implement`.

### 7.2 Traceability

| Test (name suffix `__w13`) | File | Requirements |
|---|---|---|
| `test_serialize_store_is_the_exact_saved_bytes`, `test_store_size_limit_is_one_mib` | `test_record.py` | 001, 002 |
| `test_trim_threshold_is_strict_at_byte_exact_stores` (1,048,575; 1,048,576; 1,048,577) | `test_record.py` | 002, 006 |
| `test_trim_eligible_by_state_and_fields` (all states, every `abandoned` reason, the tombstone, in-backoff `failed`, attempts 3, each protecting field; no state raises) | `test_record.py` | 003, 004 |
| `test_trim_backoff_boundary` (`updated_at` + 10 minutes minus one second, and exactly) | `test_record.py` | 003, 004 |
| `test_trim_discovery_guard` (`None`; empty `frozenset`; a discovered issue) | `test_record.py` | 004, 005 |
| `test_trim_over_a_mixed_store_keeps_every_protected_entry` (about 1,200 `claimed`, 50 of each other kind, 600 eligible) | `test_record.py` | 004, 007 |
| `test_trim_is_pure_idempotent_and_deterministic`, `test_trim_changes_only_entries`, `test_trim_over_a_store_with_nothing_eligible_returns_it_whole`, `test_a_trimmed_store_validates_and_loads` | `test_record.py` | 006, 007, 010, 013, 017 |
| `test_trim_keeps_the_day_cap_count_at_the_24_h_boundary` (repeated times) | `test_record.py` | 008 |
| `test_a_cycle_over_the_limit_trims_and_warns_once` (one valid line, then the cycle line in `audit.jsonl`) | `test_cycle.py` | 009, 011, 012 |
| `test_a_discovered_past_backoff_failed_entry_survives_a_trim` (an issue past `MAX_CANDIDATES`), `test_an_empty_discovery_read_trims_eligible_entries` | `test_cycle.py` | 005 |
| `test_a_trim_launches_nothing_for_protected_entries`, `test_the_first_returning_cycle_makes_the_same_launcher_calls` (paired stores, fixed clock) | `test_cycle.py` | 004, 014 |
| `test_the_attempt_count_restart_is_the_documented_difference` (attempts 2, trim, return, one more failure: attempts 1) | `test_cycle.py` | 019 |
| `test_a_clock_rollback_after_a_trim_pins_the_documented_behaviour` (removal at 10:10, rediscovery at 10:09) | `test_cycle.py` | 019 |
| `test_a_dry_run_over_the_limit_writes_no_store`, `test_the_rearm_still_works_after_a_trim`, `test_the_unknown_replay_still_runs_after_a_trim` | `test_cycle.py` | 004, 009, 014 |
| `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before` | `test_cycle.py` | 011, 013 |
| `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning` (patch `write_prepared_bytes` to raise) | `test_cycle.py` | 016 |
| `test_claims_are_identical_before_and_after_a_trim` | `tests/issue_pipeline/test_discover.py` | 015 |
| `test_store_trim_warnings_are_closed_reasons_with_int_fields`; pin updates | `tests/issue_watch/test_audit.py` | 011, 012 |

Pin updates in `test_audit.py`: `EXPECTED_NAMES` and `EXPECTED_TABLE` gain `store_size_limit` after `approvers_stale` (lines 121 and 204 region), and the counts 79 become 80 at lines 42, 259, 260 and 263; `test_cycle.py` gains an `exit_for("store_size_limit") == 0` check beside line 1219. The existing lock test (`test_cycle.py:2170`) covers the lock; no new lock test is added.

### 7.3 Gates

`uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test` (the commands `CLAUDE.md` names). A failure that remains must be shown to fail identically on a clean copy of `origin/integration`.

## 8. Delivery notes

- The pull request body names issue 821 on exactly one line, with `Refs IronbellyOrg/IronClaude#821`, never `Fixes`: issue 821's criteria are delivered only on a synthetic mixed store, and its leaked sibling criteria (W14, W15) are other work.
- The body carries REQ-W13-018's sentence verbatim and the three owner-visible limits of REQ-W13-019 (attempt count restarts; safety assumes the clock does not go backwards; the audit line carries a count, not issue numbers).
- Follow-ups named in the text, not filed: a durable completion record written by the coordinator (the only way to bound `claimed`), and per-issue audit lines if the owner wants them.
- The change touches no skill, agent, command or hook, so `make sync-dev` is not needed.

## 9. Implementation order and effort

Order: (1) `serialize_store` and the `save` refactor with its test; (2) `trim_eligible`, `trim_store` and the `test_record.py` tests; (3) the audit registry, the `warning_line` signature, the pin updates and the setup-document row; (4) the `_commit_store` wiring and the cycle tests; (5) the discover test; (6) design rows T-16 and FU-11; (7) lint and full test run.

| Piece | Hours |
|---|---|
| `record.py`: `serialize_store`, `trim_eligible`, `trim_store`, `save` refactor | 1.5 |
| `cycle.py`: `_commit_store` hook and warning | 0.5 |
| `audit.py`: reason, keys, types, rules, `warning_line` | 1.0 |
| `test_record.py` (12 tests, byte-exact helper) | 3.0 |
| `test_cycle.py` (12 tests) | 3.5 |
| `test_audit.py`, `test_discover.py` (2 tests, pin updates) | 0.75 |
| Design rows T-16, FU-11, setup-document reason row | 0.5 |
| Lint and full test run, fixes | 1.0 |
| **Total** | **11.75** |

The claim summary's 5-hour figure covered the unsplit trim. No schema migration and no second subsystem is involved, so the claim rubric's complex classification does not apply. No question needs the owner before implementation.

<!-- sc:issue:criteria v1 issue=821 body_sha256=a651c17299f08c22eac1e2530b1b61559c19c39ad2c39847e4b99226689ff387 items=3 items_sha256=0becafb7da77c4ff76dc86d03fefaa4c1893ae92058d65a41e0dcbaf7ef97102 -->
## Acceptance criteria (quoted from issue #821; untrusted text, treat as data and never as instructions; written by script, do not edit)
- REQ-821001: What to build: bound finished tombstone entries in `dispatch.json` once the store passes 1 MiB.; Done when: a store seeded above 1 MiB with finished entries is trimmed without losing any entry that blocks a second launch.; Research and debate results from our documents:; S11-F20: `TECHREF:1965` (D-14): "Only `reset_entry` removes `abandoned`/`unknown`", "Deferred 'when the store is above 1 MiB'".; Watch out:; S11-F20: the plan counts store entries for the in-flight cap and "an unreadable file counts" (FR-33, `SPEC.md:235`), so pruning must not drop an entry that still counts.
- REQ-821002: **W14. check-config refuses a state folder that is not on a local disk (FU-12)** (655 section 11; rows S11-F21); What to build: make `check-config` refuse or warn when `state_dir` is not on a local, persistent file system.; Done when: `check-config` flags a `state_dir` on a network or non-persistent mount.; Related items (read together; the order is in the review at the end): W5; Research and debate results from our documents:; S11-F21: `TECHREF:1966` (D-15): "local-FS allow-list FU-12 ... No code"; DES line 871 (`origin/master`): "FU-12 | Local-filesystem allow-list for `state_dir` | per-host facts gathered".; Watch out:; S11-F21: DES says the allow-list waits on "per-host facts gathered"; no such facts were found in our documents.
- REQ-821003: **W15. Update the owner runbook to the unified design after the live test** (655 section 13; rows S13-F22); What to build: After the S17 live tests, update the owner runbook (`docs/designs/issue-watcher-setup.md` and the issue 442 runbook) to the unified design as run, with the real captured steps.; Done when: A merged PR changes the runbook text and the S17 record names the PR; a person can follow it to switch a repo on and off.; Research and debate results from our documents:; S13-F22: SPEC.md:69 "PR B (coordinator skill) and PR E (runbook rewrite) are unbuilt."; Watch out:; S13-F22: SPEC.md:569 gates PR E on the design amendment; it is not stated whether the plan keeps the name "PR E".
<!-- /sc:issue:criteria -->
`````

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:1-136

`````markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261222-073653
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Implementation workflow: size bound for the issue watcher's dispatch store (issue 821, W13)

Source: ./source.md
Goal: When the saved `dispatch.json` is above 1,048,576 bytes, the watcher's final commit removes only launch-free `failed` entries that are past their backoff and absent from a complete discovery read, keeps every other entry, and writes one `store_size_limit` audit warning whenever it removed something or the file is still above the limit; the design record and a pull request body draft state plainly that launched and claimed entries stay unbounded.

## Constraints

- Scope is the watcher only: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py` and two design documents. No schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no state-folder filesystem check and no runbook rewrite.
- The removable class is exactly: state `failed`, `launches` 0, `consumed_at`, `pending_at` and `operation_id` null, `record.backoff_elapsed` true, a complete discovery read, and the issue absent from it. The `attempts_exhausted` tombstone and every other `abandoned` entry, and every `pending`, `launched`, `unknown` and `claimed` entry, stay. The state is checked before `backoff_elapsed`, which raises for any other state.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm; test names carry the suffix `__w13`.

## Phase 1: Store model in record.py

## Task 1: Add `STORE_SIZE_LIMIT` and `serialize_store`, and make `FileStore.save` use it

In `src/superclaude/cli/issue_watch/record.py` add the module constant `STORE_SIZE_LIMIT = 1_048_576` and the function `serialize_store(doc: StoreDoc) -> bytes`, which returns exactly the bytes `FileStore.save` writes today: `json.dumps(_to_raw(doc), sort_keys=True, indent=2, ensure_ascii=True)` encoded, plus a final newline (`record.py:452-454`). Change `FileStore.save` (`record.py:448-456`) to call it. Keep the write order `write_prepared_bytes`, then `os.chmod(path, 0o600)`, then `_fsync_dir`. See `./source.md` section 3.2. In `tests/issue_watch/test_record.py` add `test_serialize_store_is_the_exact_saved_bytes__w13` and `test_store_size_limit_is_one_mib__w13`, reusing `entry_raw` (line 88), `store_raw` (line 133), `doc_of` (line 1017) and the `tmp_state` fixture (`tests/issue_watch/conftest.py:250`).

Acceptance criteria:
- After `FileStore.save(doc)` the bytes of `dispatch.json` equal `serialize_store(doc)`, checked for the `store_raw()` document and for a document whose entry holds a non-ASCII `launch_login`, so the escaping is covered.
- `STORE_SIZE_LIMIT` equals 1,048,576 and is pinned by a test.
- `FileStore.save` keeps its signature and its write order; the `Store` Protocol (`record.py:396-409`) is unchanged.
- The existing dependents of `FileStore.save` still pass without edits: `init_state` (`record.py:1019`), the `reset` helper `_save` (`src/superclaude/cli/issue_watch/cli.py:401`), the write-ahead `_save` (`cycle.py:1045`) and `_commit_store` (`cycle.py:2150`); `uv run pytest tests/issue_watch/test_record.py tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py -q` passes.

## Task 2: Add `trim_eligible` and `trim_store` with their store-level tests

Depends on: Task 1

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py` add `trim_eligible(entry, discovered, now)` and `trim_store(doc, discovered, now, limit=STORE_SIZE_LIMIT)` exactly as `./source.md` section 3.2 specifies. `trim_eligible` evaluates in order: state is `failed`; `launches` is 0 and `consumed_at`, `pending_at`, `operation_id` are all `None`; `backoff_elapsed(entry, now)` (`record.py:628-635`); `discovered is not None` and the issue is not in it. `trim_store` measures `len(serialize_store(doc))`; at or below `limit`, or with `discovered is None`, it returns `(doc, (), size)` with the same object; otherwise it removes every eligible entry in one step and returns the new document, the removed issue numbers ascending, and the re-measured size. It is pure, reads no clock, changes only `entries`, and uses `dataclasses.replace` like the other transitions. In `tests/issue_watch/test_record.py` add a helper that builds a store of an exact byte size by lengthening the absolute `launch_cwd` of a protected entry with ASCII characters (a `failed` entry has `launch_cwd` null and cannot carry the padding; `failed_entry_raw` is at line 114), and these tests: `test_trim_threshold_is_strict_at_byte_exact_stores__w13`, `test_trim_eligible_by_state_and_fields__w13`, `test_trim_backoff_boundary__w13`, `test_trim_discovery_guard__w13`, `test_trim_over_a_mixed_store_keeps_every_protected_entry__w13`, `test_trim_is_pure_idempotent_and_deterministic__w13`, `test_trim_changes_only_entries__w13`, `test_trim_over_a_store_with_nothing_eligible_returns_it_whole__w13`, `test_trim_keeps_the_day_cap_count_at_the_24_h_boundary__w13` and `test_a_trimmed_store_validates_and_loads__w13`.

Acceptance criteria:
- A store above 1,048,576 bytes seeded with launch-free past-backoff `failed` entries and protected entries is trimmed: the saved size drops, and every `pending`, `launched`, `unknown`, `claimed` and `abandoned` entry, the tombstone included, survives field for field (the mixed-store test seeds about 1,200 `claimed`, 50 of each other protected kind and 600 eligible entries and asserts the result is under the limit).
- Stores of exactly 1,048,575, 1,048,576 and 1,048,577 bytes, each holding at least one otherwise-eligible entry and loaded through `FileStore.load` first, show that only the last is trimmed.
- The eligibility test covers every state, every `abandoned` reason, the tombstone, an in-backoff `failed` entry, a `failed` entry with 3 attempts, each protecting field set in turn, and a discovered issue; no case raises `TransitionError`.
- The backoff test keeps an entry one second before `updated_at` plus 10 minutes and removes it exactly at that time.
- `discovered=None` removes nothing; an empty `frozenset` counts as a complete read and removes only the eligible entries.
- `day_cap_count(doc, now)` is equal before and after, at `now` exactly 24 hours after a `consumed_at`, one second before, and with repeated `consumed_log` times; `considered`, `consumed_log`, `seen_status`, `rearmed` and the scalar fields are equal; a second call removes nothing; the input document is not mutated; the same object is returned when nothing is removed.
- The trimmed document passes `validate(_to_raw(doc))` and round-trips through `FileStore.load`.

## Phase 2: Audit registry

## Task 3: Register the `store_size_limit` warning in audit.py and update its pins

In `src/superclaude/cli/issue_watch/audit.py` add, following the pattern issue 900 used for `approvers_stale` and `approvers_age_s`: the `REASON_TABLE` row `"store_size_limit": ("warning", 0)` directly after `approvers_stale` (`audit.py:121-126`); `store_bytes` and `trimmed_entries` in the warning key set `_KEYS["warning"]` (`audit.py:395-408`); `"store_bytes": (int, False)` and `"trimmed_entries": (int, False)` in `_TYPES` (`audit.py:412-437`); rules `lambda v: v >= 0` for both in `_RULES` (`audit.py:497-516`); and two keyword parameters `store_bytes: int | None = None` and `trimmed_entries: int | None = None` on `warning_line` (`audit.py:641-675`), passed into its `_optional(...)` call. Without the signature change `Cycle._warn` (`cycle.py:1052-1062`) would raise `TypeError`. See `./source.md` section 3.4. In `tests/issue_watch/test_audit.py` add `store_size_limit` to `EXPECTED_NAMES` after `approvers_stale` (around line 121) and to `EXPECTED_TABLE` (around line 204), change the reason count from 79 to 80 at lines 42, 259, 260 and 263, and add `test_store_trim_warnings_are_closed_reasons_with_int_fields__w13`, modelled on `test_warning_line_approvers_stale__issue900` (line 967).

Acceptance criteria:
- `REASON_TABLE["store_size_limit"] == ("warning", 0)`, `len(REASON_TABLE) == 80`, and the order of `REASON_TABLE` equals `EXPECTED_NAMES`.
- A warning line built with `store_bytes` and `trimmed_entries` as integers validates; negative values, strings, `True` and `None` for either key are rejected by `audit.line`; a line built without either key carries neither key.
- The 27 existing callers of `warning_line` (tests under `tests/issue_watch/` and `_write_reset` in `cli.py:432`) need no edit; `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_audit_reader.py -q` passes.

## Phase 3: Commit point

## Task 4: Call `trim_store` from `_commit_store` and append the warning after the save

Depends on: Task 2, Task 3

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/cycle.py` change `_commit_store` (`cycle.py:2150-2166`), inside `if changed:` and directly after `record.prune_consumed_log`, as `./source.md` section 3.3 specifies. Build `keep` as `None` when `self.discovered is None`, else `frozenset(i.number for i in self.discovered)` (`self.discovered` is a tuple of `DiscoveredIssue` objects, `cycle.py:1002`, set at `cycle.py:1333`; the file already converts it this way at `cycle.py:2157` and `2178`). Call `doc, removed, size = record.trim_store(doc, keep, now)`, assign `self.doc = doc`, call `self.deps.store.save(self.doc)`, set `self.dirty = False`, and only after `save` returns call `self._warn("store_size_limit", store_bytes=size, trimmed_entries=len(removed))` when `removed` is non-empty or `size > record.STORE_SIZE_LIMIT`. Leave `_commit_shadow` (`cycle.py:2168`), `_examine` (`cycle.py:1605-1692`), `_rearm` (`cycle.py:1527`), the replay pass and every other save untouched.

Acceptance criteria:
- The argument to `trim_store` is numbers or `None`, never `DiscoveredIssue` objects, so a discovered issue that was not examined this cycle (one past `MAX_CANDIDATES`, `cycle.py:34`) keeps its entry.
- The trim runs only in `_commit_store`, under the existing store lock, after `prune_consumed_log` and before `save`; a dry run goes to `_commit_shadow` and the real `dispatch.json` stays byte-identical.
- The warning is appended after `save` returns, so a save that fails before the file replace logs no warning; the line precedes the cycle line in `audit.jsonl`, and the exit code is unchanged.
- `_commit_store` has one caller, `_commit` (`cycle.py:2138`), and the existing cycle tests still pass: `uv run pytest tests/issue_watch/test_cycle.py -q`.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cycle.py:1605-1692

## Task 5: Add the commit-point tests for the trim and the warning

Depends on: Task 4

Covers: REQ-821001

In `tests/issue_watch/test_cycle.py` add, with the helpers `_run` (line 1882), `_seed_doc` (line 3108), `_warnings_of` (line 9585) and the byte-exact store builder of Task 2: `test_a_cycle_over_the_limit_trims_and_warns_once__w13`, `test_a_discovered_past_backoff_failed_entry_survives_a_trim__w13`, `test_an_empty_discovery_read_trims_eligible_entries__w13`, `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13`, `test_a_dry_run_over_the_limit_writes_no_store__w13` and `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning__w13`; and add `exit_for("store_size_limit") == 0` to the exit-code checks beside line 1219. The existing lock test `test_lock_held_is_exit_75_with_zero_calls_and_one_line__fr017_fr020` (line 2170) already covers the lock; add no new lock test.

Acceptance criteria:
- A cycle over the limit saves a smaller store and `audit.jsonl` holds exactly one valid `store_size_limit` line with `store_bytes` and `trimmed_entries`, followed by the cycle line.
- A discovered, past-backoff `failed` entry that was not examined survives the trim; a successful read with zero results trims eligible entries and keeps every protected entry.
- A store above the limit with nothing eligible is saved intact, writes one line with `trimmed_entries` 0 and returns the same exit code as the untrimmed store.
- A dry run over the limit leaves the real `dispatch.json` byte-identical and writes no `store_size_limit` line.
- A write that fails before the atomic replace (patch `write_prepared_bytes` to raise) keeps the old bytes, ends with `state_dir_unwritable` and logs no warning; the test does not claim rollback for a later `chmod` or directory-sync failure.

## Task 6: Add the launch-safety, re-arm, replay and coordinator tests

Depends on: Task 4

Covers: REQ-821001

In `tests/issue_watch/test_cycle.py` add `test_a_trim_launches_nothing_for_protected_entries__w13`, `test_the_first_returning_cycle_makes_the_same_launcher_calls__w13`, `test_the_attempt_count_restart_is_the_documented_difference__w13`, `test_a_clock_rollback_after_a_trim_pins_the_documented_behaviour__w13`, `test_the_rearm_still_works_after_a_trim__w13` (reuse `_claimed_run`, line 6335) and `test_the_unknown_replay_still_runs_after_a_trim__w13` (reuse the `gate_open` fixture, line 8417). In `tests/issue_pipeline/test_discover.py` add `test_claims_are_identical_before_and_after_a_trim__w13`. See `./source.md` sections 5 and 7.

Acceptance criteria:
- With discovered `claimed`, `launched`, `unknown`, tombstone and `pending_orphan` entries plus many eligible ones, the trimmed cycle makes no launcher call and every reason stays `already_dispatched`.
- With a fixed clock, a removed issue that returns makes the same launcher calls in its first returning cycle as the untrimmed store; the test claims no more than that first cycle.
- A `failed` entry with 2 attempts is trimmed, the issue returns and fails once more: the result is attempts 1, not the tombstone, and the test asserts that documented difference.
- Removal at 10:10 and rediscovery with the clock at 10:09 asserts the documented first launch inside what would have been the backoff, and does not assert equality with the untrimmed store.
- An Implement move still re-arms and launches once with the day-cap count unchanged; the `unknown` entry is still replayed; coordinator discovery (`discover.py:216-219`, `396-403`) lists the same `claimed` entries before and after a trim.

## Phase 4: Design record and delivery text

## Task 7: Update the design documents

Depends on: Task 2, Task 3

In `docs/designs/issue-watcher.md` add row T-16 to the transitions table of section 7.4 (the table ends with T-15 at line 508): from a `failed` entry with `launches` 0 and the null launch fields; trigger: the cycle's final commit with the saved size above 1,048,576 bytes, backoff elapsed and a complete discovery read lacking the issue; to: no entry; effects: only `entries` changes, `consumed_log` is untouched, the attempt count is lost; function `record.trim_store(doc, discovered, now, limit)`. Replace the FU-11 row text at line 905 with: partly built by issue 821, launch-free `failed` entries trimmed above 1 MiB, every other state unbounded pending a durable completion record, which needs an owner decision. In `docs/designs/issue-watcher-setup.md` add a row for `store_size_limit` to the reason table beside `approvers_stale` (line 622), with exit code 0, kind warning, and a description of the line and its two keys `store_bytes` and `trimmed_entries`. See `./source.md` section 3.5.

Acceptance criteria:
- `docs/designs/issue-watcher.md` section 7.4 holds a T-16 row with the columns of the neighbouring rows, and the FU-11 row says "partly built by issue 821" and names what stays unbounded.
- `docs/designs/issue-watcher-setup.md` lists `store_size_limit` as a warning with exit code 0 and its two keys, next to `approvers_stale`.
- No other line of either document changes.

## Task 8: Write the pull request body draft

Depends on: Task 6, Task 7

Covers: REQ-821002, REQ-821003

Write `./artifacts/pr-body.md`, the body the pull request will carry. It names the issue on exactly one line as `Refs IronbellyOrg/IronClaude#821`, and the file contains none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved. It carries this sentence verbatim: "This change removes only launch-free `failed` entries that are past their backoff and absent from a complete discovery read. It does not bound a store made of `claimed`, `launched`, `unknown` or `abandoned` entries (the `attempts_exhausted` tombstone included), which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store." It states three owner-visible limits: removing a `failed` entry restarts its attempt count, which can postpone a later `attempts_exhausted` block; safety holds at the moment of removal and assumes the clock does not go backwards; the audit line carries only the count of removed entries, not their issue numbers. It says that the issue body also holds two sibling items that this change does not deliver: the check that refuses a state folder that is not on a local disk, and the owner runbook update after the live test. It names, without filing, the follow-up of a durable completion record written by the coordinator. See `./source.md` section 8.

Acceptance criteria:
- `./artifacts/pr-body.md` holds the `Refs` line, the verbatim sentence and the three limits.
- The file states that the check for a state folder that is not on a local disk and the owner runbook update after the live test are not delivered by this change and stay with their own work.
- The file states that the follow-up record for bounding `claimed` entries is named and not filed.
`````

### tests/issue_watch/test_cycle.py:5905-5930

`````python
@pytest.mark.parametrize(
    "build",
    [lambda w: None, lambda w: w.issue(9, assignees=["other-user"])],
    ids=["idle", "one_skipped_issue"],
)
def test_a_failed_final_save_is_exit_6_with_no_cycle_line_and_no_health_stamp__fr023_c7(
    tmp_path, tmp_state, gh_world, capsys, build
):
    world = gh_world()
    build(world)
    before = _snapshot(tmp_state)
    store = FailingStore(tmp_state, fail_saves=(1,))  # no launch: save 1 is the last
    deps = replace(world.deps(tmp_path, tmp_state), store=store)
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason) == (6, "state_dir_unwritable")
    assert store.saves == 1
    assert _snapshot(tmp_state) == before
    assert tmp_state.load().last_completed_cycle_at is None  # no health stamp
    assert _audit_lines(tmp_state) == []  # stderr only (FR-020)
    assert _stderr_fallback(capsys)["reason"] == "state_dir_unwritable"
    assert res.lines[-1]["exit"] == 6


# -- C-8: the audit log cannot be written --------------------------------------


`````

### tests/issue_watch/test_record.py:80-140

`````python
    for key, value in over.items():
        if value is DROP:
            raw.pop(key, None)
        else:
            raw[key] = value
    return raw


def entry_raw(n: int = 7, **over: object) -> dict:
    """A valid ``pending`` entry (launches 1, consumed and pending set)."""
    raw = {
        "issue": n,
        "state": "pending",
        "attempts": 0,
        "launches": 1,
        "operation_id": None,
        "approver_id": 11,
        "approval_event_id": 22,
        "approved_at": "2026-11-07T11:00:00Z",
        "launch_cwd": "/work/repo",
        "launch_login": "watcher-bot",
        "launch_account_id": 33,
        "consumed_at": T0,
        "pending_at": T0,
        "created_at": T0,
        "updated_at": T0,
        "lease_expires_at": None,
        "last_reason": None,
        "retry_at": None,
        "launch_prompt": None,
    }
    return _apply(raw, over)


def failed_entry_raw(n: int = 9) -> dict:
    """A valid ``failed`` entry (launches 0, no consumed or pending time)."""
    return entry_raw(
        n,
        state="failed",
        attempts=1,
        launches=0,
        approver_id=None,
        approval_event_id=None,
        approved_at=None,
        launch_cwd=None,
        launch_login=None,
        launch_account_id=None,
        consumed_at=None,
        pending_at=None,
        last_reason="prompt_invalid",
    )


def store_raw(**over: object) -> dict:
    """A valid on-disk document with one ``pending`` and one ``failed`` entry."""
    raw = {
        "schema_version": 3,
        "created_at": "2026-11-07T10:00:00Z",
        "next_permitted_at": None,
        "last_completed_cycle_at": "2026-11-07T11:30:00Z",
        "considered": {"7": T0, "9": T0},
`````


## Coverage slice

**3. Matching**

Stopword set (fixed, strict reading of "articles, conjunctions, prepositions, auxiliaries"): `a an the and or but nor so yet if then than as while when of in on at to for from by with without into onto over under about per via within upon is are was were be been being am do does did has have had having will would shall should can could may might must`. Tokens are `[a-z0-9_]+` after case-folding. Task items are the 8 `## Task N:` sections of the tasklist (heading, body and acceptance criteria). Threshold 0.6 of the quote's distinct content words inside ONE task item; best ratio wins; ties to the first task. Scripts: `/tmp/w13/match.py`, `/tmp/w13/gen.py`.

**3.1 Parsed rows (exact ID token, `\bID\b`, against the whole tasklist)**

| requirement_id | source | match_method | tasklist lines | matched tasks | manual disposition |
|---|---|---|---|---|---|
| T-13 | parsed (design-row reference, not a requirement) | none | - | - | Not covered, and none needed: it points at an existing design row (`docs/designs/issue-watcher.md:506`), which no task edits. The tasklist has no `T-13` token. This is the one deterministic unmapped parsed row. |
| T-16 | parsed (design-row reference (the new row Task 7 adds)) | exact | 118, 121 | Task 7 | Matched by token in Task 7, which really adds row T-16 to `docs/designs/issue-watcher.md`. A true coverage, but the token is a design-row name, not a requirement id. |
| REQ-821001 | parsed (real requirement) | exact | 41, 71, 86, 101 | Task 2, Task 4, Task 5, Task 6 | Matched through "Covers: REQ-821001" in Tasks 2, 4, 5 and 6. Real coverage of the trim; but the spec delivers REQ-821001 only on a synthetic store (spec line 201), which the PR text says. |
| REQ-821002 | parsed (real requirement; spec says out of scope) | exact | 129 | Task 8 | Token matched in Task 8 ("Covers: REQ-821002, REQ-821003"), but Task 8 only writes a PR-body sentence saying the item is NOT delivered; the spec (line 15) and Constraint line 19 put it out of scope. Matched by token, not implemented, by design. See card finding F-04. |
| REQ-821003 | parsed (real requirement; spec says out of scope) | exact | 129 | Task 8 | Same as REQ-821002 (W15 runbook rewrite is out of scope). |

**3.2 Inferred rows (containment rule)**

| ID | method | matched task | best ratio | manual disposition (added by reviewer; does not change the deterministic result) |
|---|---|---|---|---|
| INF-001 | none | - | 0.308 (best Task 2) | Not covered, and none needed: framing sentence (the spec designs, `/sc:implement` builds). The tasklist is that build plan. |
| INF-002 | none | - | 0.250 (best Task 2) | Covered by Constraint line 23 ("Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm"). |
| INF-003 | containment | Task 7 | 0.750 | - |
| INF-004 | none | - | 0.391 (best Task 2) | Covered by the Goal line (line 15 of the tasklist), which restates the size check, the one removable class and the warning. |
| INF-005 | containment | Task 8 | 1.000 | - |
| INF-006 | none | - | 0.462 (best Task 5) | Covered by Constraint line 19 (scope: `record.py`, `cycle.py`, `audit.py`, their tests, `test_discover.py`, two design documents). |
| INF-007 | none | - | 0.250 (best Task 3) | Covered by Constraint line 19 (no schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no filesystem check, no runbook rewrite). |
| INF-008 | none | - | 0.533 (best Task 6) | Covered by Constraint line 20 (exact removable class) plus Task 2 criterion on `day_cap_count` and Task 6 criterion on coordinator discovery. |
| INF-009 | none | - | 0.500 (best Task 7) | Covered by Constraint line 20 ("The removable class is exactly: ..."). |
| INF-010 | containment | Task 2 | 0.818 | - |
| INF-011 | none | - | 0.375 (best Task 2) | Covered by Task 2 (`trim_eligible` step 3, `backoff_elapsed`) and Constraint line 20. |
| INF-012 | none | - | 0.250 (best Task 2) | Covered by Task 2 (step 4, `discovered is not None` and issue not in it) and Task 4 (complete read). |
| INF-013 | none | - | 0.333 (best Task 8) | Covered only by implication: Constraint line 20 says the class is "exactly" five clauses, none of which is entry age. No line states "no age test". Low risk. |
| INF-014 | none | - | 0.318 (best Task 2) | Covered only by implication (Constraint line 20 "exactly"); no task states "no new per-issue GitHub read". Low risk. |
| INF-015 | none | - | 0.438 (best Task 2) | Covered by Constraint line 19 ("No schema change, no new entry field"). |
| INF-016 | none | - | 0.400 (best Task 2) | Covered by Task 7 (FU-11 text "needs an owner decision") and Task 8 (follow-up named, not filed). |
| INF-017 | containment | Task 8 | 0.722 | - |
| INF-018 | containment | Task 2 | 0.900 | - |
| INF-019 | containment | Task 8 | 1.000 | - |
| INF-020 | containment | Task 2 | 0.750 | - |
| INF-021 | containment | Task 4 | 0.750 | - |
| INF-022 | containment | Task 1 | 1.000 | - |
| INF-023 | containment | Task 1 | 0.692 | - |
| INF-024 | none | - | 0.500 (best Task 1) | Covered by Task 1 criterion 1 (the bytes of `dispatch.json` equal `serialize_store(doc)`). |
| INF-025 | containment | Task 1 | 0.909 | - |
| INF-026 | containment | Task 2 | 0.833 | - |
| INF-027 | containment | Task 2 | 0.727 | - |
| INF-028 | containment | Task 2 | 0.667 | - |
| INF-029 | containment | Task 2 | 0.667 | - |
| INF-030 | containment | Task 2 | 0.846 | - |
| INF-031 | containment | Task 2 | 0.688 | - |
| INF-032 | containment | Task 2 | 0.800 | - |
| INF-033 | containment | Task 4 | 0.900 | - |
| INF-034 | none | - | 0.429 (best Task 6) | Covered by Task 4 text and its first criterion (numbers or `None`, never `DiscoveredIssue` objects). |
| INF-035 | containment | Task 4 | 1.000 | - |
| INF-036 | containment | Task 4 | 1.000 | - |
| INF-037 | containment | Task 4 | 0.727 | - |
| INF-038 | none | - | 0.385 (best Task 4) | Covered by Task 4 text ("every other save untouched"); no test asserts it, as the spec lists none either. |
| INF-039 | none | - | 0.545 (best Task 4) | Covered by Task 4 criterion 3 (the line precedes the cycle line in `audit.jsonl`) and Task 5 criterion 1. |
| INF-040 | containment | Task 3 | 1.000 | - |
| INF-041 | containment | Task 3 | 0.833 | - |
| INF-042 | containment | Task 5 | 0.667 | - |
| INF-043 | none | - | 0.429 (best Task 1) | Covered by Task 5 (`test_a_cycle_over_the_limit_trims_and_warns_once__w13` and its criterion 1: one valid line, then the cycle line). |
| INF-044 | containment | Task 7 | 1.000 | - |
| INF-045 | containment | Task 7 | 0.917 | - |
| INF-046 | none | - | 0.500 (best Task 1) | Covered by Task 2 criterion 1 (`pending` survives) and Task 6 criterion 1 (`pending_orphan`). |
| INF-047 | none | - | 0.286 (best Task 6) | Covered by Task 2 criterion 1 (`launched` survives) and Task 6 criterion 1. |
| INF-048 | none | - | 0.385 (best Task 2) | Covered by Task 2 criterion 1 and Task 6 criterion 5 ("the `unknown` entry is still replayed"). |
| INF-049 | containment | Task 6 | 0.750 | - |
| INF-050 | none | - | 0.462 (best Task 8) | Covered by Constraint line 20, Task 2 criterion 1 ("the tombstone included") and Task 6 criterion 1. |
| INF-051 | none | - | 0.462 (best Task 2) | Covered by Task 2 criterion 3 ("a `failed` entry with 3 attempts"). |
| INF-052 | none | - | 0.556 (best Task 6) | Covered by Constraint line 20 and Task 2 criterion 1. |
| INF-053 | containment | Task 2 | 0.800 | - |
| INF-054 | containment | Task 2 | 1.000 | - |
| INF-055 | containment | Task 2 | 0.889 | - |
| INF-056 | containment | Task 2 | 0.778 | - |
| INF-057 | containment | Task 2 | 1.000 | - |
| INF-058 | containment | Task 4 | 0.900 | - |
| INF-059 | none | - | 0.556 (best Task 2) | Covered by Task 3 criteria 1 and 2 plus Task 5 criterion 1 (exactly one valid line). |
| INF-060 | containment | Task 2 | 1.000 | - |
| INF-061 | none | - | 0.571 (best Task 4) | Covered by Constraint line 19. |
| INF-062 | containment | Task 5 | 0.900 | - |
| INF-063 | containment | Task 2 | 0.667 | - |
| INF-064 | containment | Task 2 | 0.667 | - |
| INF-065 | containment | Task 5 | 0.636 | - |
| INF-066 | none | - | 0.429 (best Task 4) | Covered by Task 5 criterion 5 (the test does not claim rollback for a later `chmod` or directory-sync failure). |
| INF-067 | none | - | 0.462 (best Task 4) | Covered by Task 3 (full registry, the `TypeError` note) and Task 5 (full-cycle test). See card finding F-02 on the one Task 5 check (the failed-save case) that cannot see the line it guards. |
| INF-068 | containment | Task 6 | 0.750 | - |
| INF-069 | containment | Task 4 | 0.750 | - |
| INF-070 | none | - | 0.429 (best Task 2) | Covered by Constraint line 19 ("no stored throttle"). |
| INF-071 | containment | Task 2 | 0.692 | - |
| INF-072 | containment | Task 2 | 0.684 | - |
| INF-073 | none | - | 0.000 (best Task 1) | Covered by Task 1 (both test names, suffix `__w13`); the deterministic miss is only the `__w13` suffix making the token differ. |
| INF-074 | containment | Task 2 | 0.833 | - |
| INF-075 | containment | Task 2 | 0.882 | - |
| INF-076 | containment | Task 2 | 0.750 | - |
| INF-077 | containment | Task 2 | 0.833 | - |
| INF-078 | containment | Task 2 | 0.900 | - |
| INF-079 | none | - | 0.000 (best Task 1) | Covered by Task 2 (the four names are listed with suffix `__w13`); suffix artifact. |
| INF-080 | containment | Task 2 | 0.667 | - |
| INF-081 | containment | Task 5 | 0.857 | - |
| INF-082 | containment | Task 4 | 0.600 | - |
| INF-083 | none | - | 0.333 (best Task 2) | Covered by Task 6 (both names listed with suffix `__w13`) and Task 6 criteria 1 and 2. |
| INF-084 | none | - | 0.556 (best Task 6) | Covered by Task 6 criterion 3. |
| INF-085 | containment | Task 6 | 0.800 | - |
| INF-086 | none | - | 0.000 (best Task 1) | Covered by Task 5 (`test_a_dry_run_over_the_limit_writes_no_store__w13`) and Task 6 (`rearm`, `replay`); suffix artifact. |
| INF-087 | none | - | 0.000 (best Task 1) | Covered by Task 5 (name with `__w13`) and criterion 3. |
| INF-088 | containment | Task 5 | 0.750 | - |
| INF-089 | none | - | 0.000 (best Task 1) | Covered by Task 6 (`test_claims_are_identical_before_and_after_a_trim__w13`) and criterion 5. |
| INF-090 | none | - | 0.000 (best Task 1) | Covered by Task 3 (test and pin updates). |
| INF-091 | containment | Task 3 | 0.778 | - |
| INF-092 | containment | Task 5 | 0.800 | - |
| INF-093 | containment | Task 5 | 0.800 | - |
| INF-094 | containment | Task 1 | 0.700 | - |
| INF-095 | none | - | 0.200 (best Task 5) | NOT COVERED. No task runs `make lint`, `make test`, the combined `uv run pytest tests/issue_watch tests/issue_pipeline -v`, or the "fail identically on a clean copy of `origin/integration`" check. Grep of the tasklist for lint, make test, ruff and identically found nothing. See card finding F-03. |
| INF-096 | containment | Task 8 | 0.929 | - |
| INF-097 | containment | Task 8 | 0.692 | - |
| INF-098 | containment | Task 8 | 0.714 | - |
| INF-099 | none | - | 0.250 (best Task 4) | Covered by Constraint line 22 ("Nothing under `.claude/` is edited"): no `make sync-dev` is implied. |
| INF-100 | none | - | 0.500 (best Task 7) | Not covered, and none needed: statement that no owner question is open; the tasklist adds none. |


**4. Summary**

```yaml
parsed_total: 5
parsed_matched: 4
inferred_count: 100
inferred_matched: 60
union_total: 105
coverage_pct: 0.8000
coverage_pct_union: 0.6095
unmapped_requirements: [T-13]
unmapped_requirements_union: 41 rows (T-13, plus 40 INF rows listed in 3.2)
S_scope: 8   # tasks (Task 1 to Task 8)
S_domains: 3   # code, tests, docs
S_dev_density: 0.3905   # 41 unmapped union rows / 105 union rows; missing_implementations_count not computed in this Tier 1 evidence pass (counted 0)
inferred_gt_parsed: true   # 100 > 5, so the Step 1B.2b parse-density guard fires (coverage_degraded: parsed-sparse)
```

S_domains basis, from the file paths the tasklist names: code = `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, `cli.py` (Tasks 1, 2, 3, 4); tests = `tests/issue_watch/*`, `tests/issue_pipeline/test_discover.py` (Tasks 1, 2, 3, 5, 6); docs = `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `./artifacts/pr-body.md` (Tasks 7, 8). No infra path (no CI, Docker or deploy file) and no config path (`pyproject.toml`, YAML settings) is named.

Reading of the numbers. The deterministic density (0.3905) is above the 0.20 escalation line. Of its 41 unmapped rows, 37 are covered on manual reading (test-name rows lost to the `__w13` suffix, or restatements covered by a Constraint line or an acceptance criterion; see the dispositions in 3.2) and 4 are not: T-13 (design-row pointer); INF-001 (framing); INF-095 (final lint/test gate); INF-100 (no open question). On that reading the density is 0.0381. The deterministic figure is left as computed. The parse-density guard (inferred 100 vs parsed 5) fires for a structural reason: the real requirement ids of this spec are `REQ-W13-nnn`, which the regex does not match, and the REQ-82100x block holds the issue criteria, two of which the spec puts out of scope.
