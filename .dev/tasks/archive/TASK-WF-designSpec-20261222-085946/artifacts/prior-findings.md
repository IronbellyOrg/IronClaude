```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 220
citations_revalidated: 220
citations_dropped: 0
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
review_verdict: FAIL
finding_counts: {blocking: 1, label_high: 0, medium: 6, note: 8}
```

> Citation count note: 120 `path:line` citations of the merged findings were re-read by the evidence validator agent (0 dropped); the other 100 are the Pass 2 inferred rows, each checked by a script that confirmed its quote sits in the cited spec lines (0 dropped). All 220 were re-read, which is stricter than the sampling that the policy allows above 20 citations, so the policy is recorded as `full_reread`. A pass with zero drops is flagged `zero-drop-flag: true` in `audit.log`; the validator named eight citations it kept as weak (listed under "Weak citations kept").

## In plain words

Background: this reviews the 8-task plan for issue 821 (a size limit that trims the issue watcher's dispatch store) against its design spec, before anyone builds it. Two independent reviewers and a fault-finder checked it; they agree the plan is close but has one wrong instruction and six smaller gaps.
What each answer does: No answer needed. The plan goes back through the workflow's repair step, which fixes the one blocking finding (Task 4's code order) and then the six Medium findings in the plan and in the spec text it copies.
Risks: if the Task 4 instruction is not corrected in both the plan and the spec, the first saving cycle would overwrite the pruned `consumed_log` with the unpruned one and an existing test would fail; the final test and lint run is not carried by the plan, so new tests could stay unrun.

## Summary

- Verdict: FAIL. One Blocking finding (B-1), six Medium (M-1 to M-6), eight Note (N-1 to N-8), no label-HIGH finding. Every grade is the one both advocates settled on in Round 2 of the debate; `finding_counts` is computed from the merged findings after the evidence validator.
- Route: Tier 2. Rule 4 fired (`S_domains` 3: code, tests, docs); the parse-density guard (100 inferred rows against 5 parsed) is a table-wide pre-filter that also forbids a Tier 1 stop; the Tier 1 card's calibrated confidence was 0.82 (the calibrator advised ESCALATE); the deterministic `S_dev_density` was 0.3905 (union), 0.0381 after a manual read of the unmapped rows.
- Reviewers: reviewer 1 (haiku class, analyzer lens, calibrated 0.83) and reviewer 2 (opus class, qa lens, calibrated 0.76). The executor class (sonnet, taken from the session identity) was removed from the pool, so the pool is two reviewers; the calibrators were sonnet class (disjoint from the reviewers). `t2_model_class_diversity: degraded`, `t2_vendor_diversity: single`, `calibrator_diversity: full`.
- Engine: `--t2-engine panel` was requested (the default) and fell back to the legacy rotation (rule D4): the three model aliases of this workspace resolve to `claude-gw-tier1a`, `claude-gw-tier1b` and `claude-gw-tier2`, so the pinned model ids of the panel template cannot be launched or checked. `panel resolve` itself returned two reviewers (sonnet, haiku).
- Adversarial merge: `sc-adversarial-protocol` Mode A, standard depth. Convergence 1.0 (17 of 17 points agreed after Round 2; 88.2 percent after Round 1). Base variant: reviewer 1, chosen by tiebreaker level 1 (combined scores 0.8424 against 0.8561). The invariant probe returned 29 findings, none HIGH and open; its two open Medium findings are merged as M-5 and M-6 and its six open Low findings as notes.
- Input integrity: `input_tree_sha256` 12d716562098d798918531119a99962baa271a9db8739d6138a085d1a811a09a over 13 files; re-computed after the merge, no drift.

Findings in full, with every citation and quote, are in `.dev/reflect/pre-designSpec-20261222074216/adversarial/merged-output.md`; the compact list below keeps each finding's grade, claim and fix.

## Findings

### Finding B-1 (Blocking, Decision): Task 4 drops the pruned document

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:73 and .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:70-73
- **Mapped task:** Task 4. **Spec section:** 3.3 step 2.
- **Evidence:** "self.doc = record.prune_consumed_log(doc, now)" (src/superclaude/cli/issue_watch/cycle.py:2164); "Call `doc, removed, size = record.trim_store(doc, keep, now)`" (the plan, line 73); the test asserts "assert tuple(stored.consumed_log) == (kept,)" (tests/issue_watch/test_cycle.py:4989-5001).
- **Why Blocking:** the plan names a code form that is false against the code it names, and the spec it tells the executor to follow carries the same form. `trim_store` returns the same object at or below the limit, so every ordinary saving cycle would restore `consumed_log` records older than 24 hours, and Task 4's own check (the existing cycle tests still pass) cannot be met as written.
- **Default remediation:** assign `doc = record.prune_consumed_log(doc, now)` first, then trim, then `self.doc = doc`, in the plan AND in the spec.

### Finding M-1 (Medium): the spec's final gate is carried nowhere in the plan

The combined suites, `make lint`, `make test` and the clean-baseline rule (`source.md:197`, `:208`) have no carrier; only Tasks 1, 3 and 4 run a command (plan lines 35, 63, 79). A new verification task is barred by the plan format, so the cure is a `## Constraints` line, run bullets in Tasks 2, 5, 6 and 7, and Task 6 added to Task 7's `Depends on:` line. Evidence: "must be shown to fail identically on a clean copy of `origin/integration`" (source.md:197).

### Finding M-2 (Medium): Task 5's failed-save criterion names no observable

On the failed-save path `audit.jsonl` is empty (cycle.py:2220-2221) and the standard reader `_lines_of` fails there; only `res.lines` (cycle.py:2235) can detect a warning placed before `save`. Fix: name `_warnings_of(res.lines, "store_size_limit") == []` in plan line 95.

### Finding M-3 (Medium): Task 8's acceptance lines do not test the one-line issue rule or the banned words

The body (plan line 131) states both; the checks (plan lines 134-136) ask only for the `Refs` line. Fix: two acceptance bullets with `grep` checks.

### Finding M-4 (Medium): the second follow-up is not named

`source.md:203` names a durable completion record and per-issue audit lines; Task 8 names only the first. Fix: one sentence in Task 8 and in its last bullet.

### Finding M-5 (Medium): the setup document's reason count goes stale and Task 7 forbids fixing it

`docs/designs/issue-watcher-setup.md:576` says "the 79 names" and "lists 78"; after Tasks 3 and 7 the figures are 80 and 79, and Task 7's last criterion (plan line 123) allows no other change. No test checks the number. Fix: let Task 7 change that sentence and say so. Source: invariant probe INV-011; the line was read by the orchestrator and by the evidence validator.

### Finding M-6 (Medium): the failed-discovery warning claim holds only in a cycle that saves

The spec row (`source.md:150`) and the plan Goal ("whenever", line 15) promise a warning when discovery failed and the store is above the limit, but `_commit_store` saves only when `self.dirty`, after a complete read, or at a clean finish (cycle.py:2155-2163). [INFERRED] That a failed-discovery cycle is usually not dirty is a reading of the code paths, not a run. Fix: say "in a cycle that saves" in both. Source: invariant probe INV-004.

### Notes N-1 to N-8 (Note)

N-1 the test name `test_reasons_pin_79_names__ac14_fr020_nfr006` keeps 79 (tests/issue_watch/test_audit.py:258); N-2 Task 7's FU-11 text differs from the spec by punctuation and does not name the cell it replaces; N-3 Task 3's "27 existing callers" of `warning_line` is a miscount (29 test sites plus `cycle.py:1054` and `cli.py:448`, counted by the merge and by the validator; the same figure is at `source.md:90`); N-4 the setup document's warning key list (line 667) and reading list (line 460) will not name the new warning, and are already stale; N-5 `tests/issue_watch/test_no_text.py:77-85` keeps its own copy of the closed audit key sets; N-6 padding must use plain letters because `json.dumps` escapes a double quote, a backslash and control characters to two or more bytes (`record.py:452`); N-7 `trim_store`'s default `limit` is fixed at definition while the warning check reads `record.STORE_SIZE_LIMIT` at call time, so a test must not patch the constant; N-8 the trim also runs in a cycle that stopped after a complete read [INFERRED: safe by the four removable-class clauses, which do not read the stop reason; untested].

### Dropped findings (not defects)

Task 8's `Covers: REQ-821002, REQ-821003` (the workflow quality gate requires it); the in-flight watch-out (no in-flight cap exists in the code; the spec answers it at `source.md:140`); the shared test helper location; the state diagram; where the warning is seen; the patch target for `write_prepared_bytes`; the mixed-store size; Task 4's `Start state:` line; the Tier 1 recommendation to add a Task 9 (a verification-only task is barred by the plan format). Reasons and evidence: merged-output.md, "Dropped findings".

## Coverage

- Parsed requirement ids: 5 (`T-13` and `T-16`, which are design-document row names, not requirements; `REQ-821001` to `REQ-821003`, the issue criteria). 4 matched: `coverage_pct` 0.8000; `unmapped_requirements`: `T-13`.
- Union (parsed plus 100 inferred rows): 64 of 105 matched by the deterministic containment rule: `coverage_pct_union` 0.6095; `S_dev_density` 0.3905. Manual reading of the 40 unmapped inferred rows: 37 are covered by a task, an acceptance line or a Constraint line (many only missed by the matcher because the spec names tests without the `__w13` suffix); 3 are not covered (INF-095 the final gate, now finding M-1; INF-001 and INF-100, framing sentences that need no task). The real requirement ids of this spec are `REQ-W13-001..021`; the regex does not parse them, which is why the parse-density guard fires. Each of the 21 maps to a task (checked by hand against the merged requirements).
- The one issue criterion not delivered by design: `REQ-821002` and `REQ-821003` (the state-folder filesystem check and the runbook update) are named in Task 8 as not delivered; the pull request body must say `Refs`, never `Fixes`.
- Full matrix: .dev/reflect/pre-designSpec-20261222074216/artifacts/coverage-matrix.md.

## Inferred requirements (Pass 2)

100 rows; every quote was checked by script against its cited spec lines (0 dropped). Match result is the deterministic containment rule (threshold 0.6); the ratio is the best ratio found.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Boundary: this document designs interfaces and behaviour. It contains no implementation; `/sc:implement` builds it. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:7 | none (0.308 (best Task 2)) |
| INF-002 | (REQ-W13-001 to 021; blind three-variant debate, base Variant A, convergence 1.0, no unaddressed HIGH invariant) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:4 | none (0.250 (best Task 2)) |
| INF-003 | FU-11 (`docs/designs/issue-watcher.md:905`) defers a bound on `entries` until the saved file passes 1 MiB (1,048,576 bytes). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:11 | containment, Task 7 (0.750) |
| INF-004 | The design delivers the smallest change that is provably safe: a size check on the exact saved bytes, removal of the one class of entry that is provably inert, and a visible warning when the file stays above the limit. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:13 | none (0.391 (best Task 2)) |
| INF-005 | It does not bound a store made of launched or claimed entries, and says so (section 8). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:13 | containment, Task 8 (1.000) |
| INF-006 | In scope: `record.py`, the commit point in `cycle.py`, the audit registry in `audit.py`, three design-document rows, tests. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:15 | none (0.462 (best Task 5)) |
| INF-007 | Out of scope: a schema change, compaction, a stored throttle, a `status` key, per-issue audit lines, an in-flight cap, the filesystem check (W14) and the runbook rewrite (W15). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:15 | none (0.250 (best Task 3)) |
| INF-008 | an entry is **inert** when removing it changes no launch decision at the moment of removal, no coordinator listing and no day-cap count. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:19 | none (0.533 (best Task 6)) |
| INF-009 | An entry is removable only when its inertness rests on **durable proof** | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:19 | none (0.500 (best Task 7)) |
| INF-010 | The entry's own launch fields: `launches == 0`, and `consumed_at`, `pending_at`, `operation_id` null | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:23 | containment, Task 2 (0.818) |
| INF-011 | **Accepted as a guard only**: shows no live refusal now | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:24 | none (0.375 (best Task 2)) |
| INF-012 | **Accepted as a selection guard only** | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:25 | none (0.250 (best Task 2)) |
| INF-013 | The seed constraint says proof, not age. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:27 | none (0.333 (best Task 8)) |
| INF-014 | Needs a new per-issue read (`github.py:513-523`) and does not survive a reopen plus a fresh approval, whose time is later than the old marker (`predicates.py:605-607`). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:28 | none (0.318 (best Task 2)) |
| INF-015 | Needs a new entry field: `_ENTRY_KEYS` is the exact key set (`record.py:147`, `193-196`), so a schema 4 and a migration. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:31 | none (0.438 (best Task 2)) |
| INF-016 | A new writer and field; an owner decision. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:32 | none (0.400 (best Task 2)) |
| INF-017 | The removable class is therefore exactly: a `failed` entry that never launched, is past its backoff, and whose issue is absent from a complete discovery read. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:34 | containment, Task 8 (0.722) |
| INF-018 | Every launched, claimed, unknown, pending and abandoned entry stays, the tombstone included. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:34 | containment, Task 2 (0.900) |
| INF-019 | Removing a `failed` entry restarts its attempt count. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:36 | containment, Task 8 (1.000) |
| INF-020 | add `STORE_SIZE_LIMIT`, `serialize_store`, `trim_eligible`, `trim_store`; `FileStore.save` calls `serialize_store` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:44 | containment, Task 2 (0.750) |
| INF-021 | `_commit_store` calls `trim_store` and appends one warning after `save` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:45 | containment, Task 4 (0.750) |
| INF-022 | `STORE_SIZE_LIMIT = 1_048_576` (module constant; bytes). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:57 | containment, Task 1 (1.000) |
| INF-023 | Returns `json.dumps(_to_raw(doc), sort_keys=True, indent=2, ensure_ascii=True).encode() + b"\n"`, the body that `FileStore.save` runs today (`record.py:452-454`), moved out unchanged. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:58 | containment, Task 1 (0.692) |
| INF-024 | Contract: the bytes of the file `save` would write, so the 1 MiB test cannot drift from the file. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:58 | none (0.500 (best Task 1)) |
| INF-025 | the order stays `write_prepared_bytes`, `os.chmod 0o600`, `_fsync_dir` (`record.py:454-456`). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:59 | containment, Task 1 (0.909) |
| INF-026 | Evaluates in this order and short-circuits: (1) `entry.state == "failed"`; (2) `entry.launches == 0` and `consumed_at`, `pending_at`, `operation_id` all `None`; (3) `backoff_elapsed(entry, now)`; (4) `discovered is not None` and `entry.issue not in discovered`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:60 | containment, Task 2 (0.833) |
| INF-027 | Step 1 must precede step 3 because `backoff_elapsed` raises `TransitionError` for any state but `failed` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:60 | containment, Task 2 (0.727) |
| INF-028 | Total on every valid `Entry`: it never raises and never reads a clock. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:60 | containment, Task 2 (0.667) |
| INF-029 | `trim_store(doc: StoreDoc, discovered: frozenset[int] \\| None, now: datetime, limit: int = STORE_SIZE_LIMIT) -> tuple[StoreDoc, tuple[int, ...], int]`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:61 | containment, Task 2 (0.667) |
| INF-030 | If `size <= limit` (exactly 1,048,576 is untouched) or `discovered is None`: return `(doc, (), size)` with the same object. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:63 | containment, Task 2 (0.846) |
| INF-031 | Contract: pure (no I/O, no clock, no mutation of `doc`); idempotent (a second call removes nothing); changes only `entries` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:66 | containment, Task 2 (0.688) |
| INF-032 | `day_cap_count` is equal before and after for every `now`, because only entries with `consumed_at is None` go and `consumed_log` is not written. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:66 | containment, Task 2 (0.800) |
| INF-033 | Build the discovery argument: `None` when `self.discovered is None`, else `frozenset(i.number for i in self.discovered)`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:72 | containment, Task 4 (0.900) |
| INF-034 | Passing the objects unconverted would make every issue look absent and remove entries of issues discovered in the same cycle. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:72 | none (0.429 (best Task 6)) |
| INF-035 | After `save` returns: if `removed` is non-empty or `size > record.STORE_SIZE_LIMIT`, `self._warn("store_size_limit", store_bytes=size, trimmed_entries=len(removed))`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:74 | containment, Task 4 (1.000) |
| INF-036 | `store_bytes` is the size after the trim. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:74 | containment, Task 4 (1.000) |
| INF-037 | A dry run goes to `_commit_shadow` (`cycle.py:2143-2146`) and never reaches the trim. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:76 | containment, Task 4 (0.727) |
| INF-038 | The `pending` save (`cycle.py:1970`), the budget-undo save (`cycle.py:1977`), the migration save (`cycle.py:1272`) and `reset` do not trim. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:76 | none (0.385 (best Task 4)) |
| INF-039 | `_conclude` writes `self.lines` then the cycle line (`cycle.py:2218-2225`), so the warning precedes the cycle line. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:76 | none (0.545 (best Task 4)) |
| INF-040 | add `"store_size_limit": ("warning", 0)` after `approvers_stale` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:84 | containment, Task 3 (1.000) |
| INF-041 | two new keyword parameters `store_bytes: int \\| None = None`, `trimmed_entries: int \\| None = None`, passed into `_optional(...)`; without this `_warn` raises `TypeError` (`cycle.py:1052-1062`) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:88 | containment, Task 3 (0.833) |
| INF-042 | `exit_for("store_size_limit")` returns 0 from the table (`cycle.py:887-889`). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:90 | containment, Task 5 (0.667) |
| INF-043 | A full-cycle test is therefore a requirement (section 7). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:92 | none (0.429 (best Task 1)) |
| INF-044 | FU-11 (`docs/designs/issue-watcher.md:905`): "partly built by issue 821: launch-free `failed` entries trimmed above 1 MiB; every other state unbounded pending a durable completion record, which needs an owner decision". | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:97 | containment, Task 7 (1.000) |
| INF-045 | add a row `\\| 0 \\| warning \\| `store_size_limit` \\| ... \\|` describing the line and its two keys, next to `approvers_stale`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:98 | containment, Task 7 (0.917) |
| INF-046 | Write-ahead record of a launch in progress; `_examine` skips it (`cycle.py:1613-1614`). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:116 | none (0.500 (best Task 1)) |
| INF-047 | Lease and marker window decide the next step (`cycle.py:1631-1642`); `consumed_at` feeds the day cap. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:117 | none (0.286 (best Task 6)) |
| INF-048 | Replayed with no discovery filter (`cycle.py:1997-2001`); only `reset N` removes it. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:118 | none (0.385 (best Task 2)) |
| INF-049 | The coordinator lists it (`discover.py:216-219`, `402`) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:119 | containment, Task 6 (0.750) |
| INF-050 | the `attempts_exhausted` tombstone is a launch block removed only by a person's `reset` (`cycle.py:1643-1644`). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:120 | none (0.462 (best Task 8)) |
| INF-051 | a hand-edited 3-attempt entry stays because `backoff_elapsed` is false forever (`record.py:635`). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:121 | none (0.462 (best Task 2)) |
| INF-052 | Never launched; no refusal at removal; no `consumed_at`; not listed by the coordinator. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:122 | none (0.556 (best Task 6)) |
| INF-053 | the removed set is exactly the entries that satisfy all four clauses of `trim_eligible`, and only when `len(serialize_store(doc)) > limit`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:126 | containment, Task 2 (0.800) |
| INF-054 | `day_cap_count(doc, now)` is equal before and after, at `now` exactly 24 hours after a `consumed_at`, one second before, and with repeated `consumed_log` times. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:127 | containment, Task 2 (1.000) |
| INF-055 | only `entries` changes; `considered`, `consumed_log`, `seen_status`, `rearmed` and the scalars are equal. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:128 | containment, Task 2 (0.889) |
| INF-056 | `trim_store` is pure, idempotent and deterministic, and returns the same object when nothing is removed. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:129 | containment, Task 2 (0.778) |
| INF-057 | `discovered is None` removes nothing; an empty `frozenset` counts as a complete read. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:130 | containment, Task 2 (1.000) |
| INF-058 | the trim runs only in `_commit_store`, under the lock, never in a dry run or another save. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:131 | containment, Task 4 (0.900) |
| INF-059 | exactly one new reason, `store_size_limit`, with integer keys `store_bytes` and `trimmed_entries`, written after `save` returns, and the registry of section 3.4 is complete. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:132 | none (0.556 (best Task 2)) |
| INF-060 | the trimmed document passes `validate(_to_raw(...))` and round-trips through `FileStore.load`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:133 | containment, Task 2 (1.000) |
| INF-061 | No schema change: `SCHEMA_VERSION` stays 3 (`record.py:33`); no entry field is added; `_ENTRY_KEYS` is untouched. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:138 | none (0.571 (best Task 4)) |
| INF-062 | Saved intact; one `store_size_limit` line with `trimmed_entries` 0; exit code unchanged. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:148 | containment, Task 5 (0.900) |
| INF-063 | Size measured, nothing removed; a warning still fires if above the limit. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:150 | containment, Task 2 (0.667) |
| INF-064 | Counts as complete; every eligible `failed` entry may go, protected entries stay; attempt counts restart. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:151 | containment, Task 2 (0.667) |
| INF-065 | Old bytes survive; `state_dir_unwritable` stop (`cycle.py:2147-2148`); no warning. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:153 | containment, Task 5 (0.636) |
| INF-066 | The trimmed file is on disk and no warning is written; no whole-save rollback is promised (`record.py:454-456`). | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:154 | none (0.429 (best Task 4)) |
| INF-067 | Crash after the save with every audit line of the cycle lost; prevented by the complete registry and a full-cycle test. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:155 | none (0.462 (best Task 4)) |
| INF-068 | A returning issue can make a first launch inside what would have been its backoff; it is not a duplicate launch. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:156 | containment, Task 6 (0.750) |
| INF-069 | No trim, no warning, no "would trim" report. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:159 | containment, Task 4 (0.750) |
| INF-070 | No throttle, because one needs stored state. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:160 | none (0.429 (best Task 2)) |
| INF-071 | then lengthen the absolute `launch_cwd` of a protected entry with ASCII characters until `len(serialize_store(doc))` equals the target. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:168 | containment, Task 2 (0.692) |
| INF-072 | Each store holds at least one otherwise-eligible entry, asserts its own size precondition and loads through `FileStore.load` before the run. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:168 | containment, Task 2 (0.684) |
| INF-073 | `test_serialize_store_is_the_exact_saved_bytes`, `test_store_size_limit_is_one_mib` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:174 | none (0.000 (best Task 1)) |
| INF-074 | `test_trim_threshold_is_strict_at_byte_exact_stores` (1,048,575; 1,048,576; 1,048,577) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:175 | containment, Task 2 (0.833) |
| INF-075 | `test_trim_eligible_by_state_and_fields` (all states, every `abandoned` reason, the tombstone, in-backoff `failed`, attempts 3, each protecting field; no state raises) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:176 | containment, Task 2 (0.882) |
| INF-076 | `test_trim_backoff_boundary` (`updated_at` + 10 minutes minus one second, and exactly) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:177 | containment, Task 2 (0.750) |
| INF-077 | `test_trim_discovery_guard` (`None`; empty `frozenset`; a discovered issue) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:178 | containment, Task 2 (0.833) |
| INF-078 | `test_trim_over_a_mixed_store_keeps_every_protected_entry` (about 1,200 `claimed`, 50 of each other kind, 600 eligible) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:179 | containment, Task 2 (0.900) |
| INF-079 | `test_trim_is_pure_idempotent_and_deterministic`, `test_trim_changes_only_entries`, `test_trim_over_a_store_with_nothing_eligible_returns_it_whole`, `test_a_trimmed_store_validates_and_loads` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:180 | none (0.000 (best Task 1)) |
| INF-080 | `test_trim_keeps_the_day_cap_count_at_the_24_h_boundary` (repeated times) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:181 | containment, Task 2 (0.667) |
| INF-081 | `test_a_cycle_over_the_limit_trims_and_warns_once` (one valid line, then the cycle line in `audit.jsonl`) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:182 | containment, Task 5 (0.857) |
| INF-082 | `test_a_discovered_past_backoff_failed_entry_survives_a_trim` (an issue past `MAX_CANDIDATES`), `test_an_empty_discovery_read_trims_eligible_entries` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:183 | containment, Task 4 (0.600) |
| INF-083 | `test_a_trim_launches_nothing_for_protected_entries`, `test_the_first_returning_cycle_makes_the_same_launcher_calls` (paired stores, fixed clock) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:184 | none (0.333 (best Task 2)) |
| INF-084 | `test_the_attempt_count_restart_is_the_documented_difference` (attempts 2, trim, return, one more failure: attempts 1) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:185 | none (0.556 (best Task 6)) |
| INF-085 | `test_a_clock_rollback_after_a_trim_pins_the_documented_behaviour` (removal at 10:10, rediscovery at 10:09) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:186 | containment, Task 6 (0.800) |
| INF-086 | `test_a_dry_run_over_the_limit_writes_no_store`, `test_the_rearm_still_works_after_a_trim`, `test_the_unknown_replay_still_runs_after_a_trim` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:187 | none (0.000 (best Task 1)) |
| INF-087 | `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:188 | none (0.000 (best Task 1)) |
| INF-088 | `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning` (patch `write_prepared_bytes` to raise) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:189 | containment, Task 5 (0.750) |
| INF-089 | `test_claims_are_identical_before_and_after_a_trim` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:190 | none (0.000 (best Task 1)) |
| INF-090 | `test_store_trim_warnings_are_closed_reasons_with_int_fields`; pin updates | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:191 | none (0.000 (best Task 1)) |
| INF-091 | `EXPECTED_NAMES` and `EXPECTED_TABLE` gain `store_size_limit` after `approvers_stale` (lines 121 and 204 region), and the counts 79 become 80 at lines 42, 259, 260 and 263 | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:193 | containment, Task 3 (0.778) |
| INF-092 | `test_cycle.py` gains an `exit_for("store_size_limit") == 0` check beside line 1219. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:193 | containment, Task 5 (0.800) |
| INF-093 | no new lock test is added. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:193 | containment, Task 5 (0.800) |
| INF-094 | `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:197 | containment, Task 1 (0.700) |
| INF-095 | A failure that remains must be shown to fail identically on a clean copy of `origin/integration`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:197 | none (0.200 (best Task 5)) |
| INF-096 | The pull request body names issue 821 on exactly one line, with `Refs IronbellyOrg/IronClaude#821`, never `Fixes` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:201 | containment, Task 8 (0.929) |
| INF-097 | The body carries REQ-W13-018's sentence verbatim and the three owner-visible limits of REQ-W13-019 | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:202 | containment, Task 8 (0.692) |
| INF-098 | Follow-ups named in the text, not filed: a durable completion record written by the coordinator (the only way to bound `claimed`), and per-issue audit lines if the owner wants them. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:203 | containment, Task 8 (0.714) |
| INF-099 | The change touches no skill, agent, command or hook, so `make sync-dev` is not needed. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:204 | none (0.250 (best Task 4)) |
| INF-100 | No question needs the owner before implementation. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:222 | none (0.500 (best Task 7)) |

Postscript: no inferred row was dropped by the validators, so `coverage_pct_union`, `unmapped_requirements_union` and `S_dev_density` are unchanged.

## Weak citations kept

The validator kept eight citations with a note: `CLAUDE.md:149` (the four-case list of allowed exceptions is at line 152); `source.md:219` (an effort-table row, shows the budget, not a gate); `qa.md:311` (lists the final review's inputs; "not source.md" follows from the list); plan `:73` for N-8 (locates the sentence to add); `docs/designs/issue-watcher.md:487` (shows the diagram text, the argument rests on `source.md:96` and plan `:123`); `test_cycle.py:5930` (a blank line; it is the corrected anchor of a wrong card citation); `dispatch.py:236` (the open-entry check of the sweep, `_OPEN_STATES` has no `failed`; the word "sweep" is loose); `t1-card.md:31` (the sizing ranges come from the Round 2 statement, not the card).

## Inferred-claim audit

- `citations_inferred: 2` (the M-6 reading of the failed-discovery path and the N-8 safety statement)
- Inferred-fraction: `2 / 220` = 0.01

## Recommendations

### Recommendation R-1: Correct Task 4's code order in the plan and the spec

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md (line 73) and .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md (lines 70-73)
- **Change:** say: assign `doc = record.prune_consumed_log(doc, now)` first, then `doc, removed, size = record.trim_store(doc, keep, now)`, then `self.doc = doc`, then `save` and `self.dirty = False`.
- **Verifier:** `uv run pytest tests/issue_watch/test_cycle.py -q -k prunes_the_consumed_log` passes after the work; a search for `doc = record.prune_consumed_log(doc, now)` finds the new first step in the plan and the spec.
- **Linked deviation(s):** B-1
- **Priority:** P0

### Recommendation R-2: Carry the final gate in the plan as text

- **File:** the plan (`## Constraints` after line 23; Tasks 2, 5, 6, 7; Task 7's `Depends on:` line 116)
- **Change:** add the Constraints line "Gates: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (`./source.md` section 7.3)" without naming how to make the copy; add run bullets to Tasks 2, 5 and 6, `make lint` and `make test` to Task 7, and Task 6 to Task 7's dependencies. Do not add a Task 9.
- **Verifier:** a search of the plan for `make lint` finds the Constraints line and the Task 7 bullet; a search for `uv run pytest` finds a line in each of Tasks 2, 5 and 6.
- **Linked deviation(s):** M-1
- **Priority:** P1

### Recommendation R-3: Name the observable in Task 5's failed-save criterion

- **File:** the plan, Task 5, line 95
- **Change:** add that the check is `_warnings_of(res.lines, "store_size_limit") == []` because `audit.jsonl` is empty on this path.
- **Verifier:** moving the `_warn` call before `save` in a scratch copy makes the test fail; the unmoved code passes.
- **Linked deviation(s):** M-2
- **Priority:** P1

### Recommendation R-4: Test and complete Task 8's delivery text

- **File:** the plan, Task 8 (body line 131, acceptance lines 134-136)
- **Change:** add the two acceptance bullets (exactly one line names issue 821; none of the nine banned words) and the sentence naming per-issue audit lines as a second follow-up.
- **Verifier:** `grep -c 821 ./artifacts/pr-body.md` prints 1; `grep -ciw -e close -e closes -e closed -e fix -e fixes -e fixed -e resolve -e resolves -e resolved ./artifacts/pr-body.md` prints 0; a search for `per-issue audit lines` finds the plan and the body.
- **Linked deviation(s):** M-3, M-4
- **Priority:** P1

### Recommendation R-5: Let Task 7 correct the setup document's reason count

- **File:** the plan, Task 7 (line 118 and criterion line 123); `docs/designs/issue-watcher-setup.md` line 576
- **Change:** change "79 names" to "80 names" and "lists 78" to "lists 79", and name that sentence as the one allowed exception to "no other line changes".
- **Verifier:** a search of the setup document for `80 names` finds line 576 and for `79 names` finds nothing.
- **Linked deviation(s):** M-5 (and N-4)
- **Priority:** P1

### Recommendation R-6: Say "in a cycle that saves" for the failed-discovery warning

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md (line 150) and the plan Goal (line 15)
- **Change:** insert the words "in a cycle that saves" before the warning promise in both.
- **Verifier:** a search for `in a cycle that saves` finds both lines.
- **Linked deviation(s):** M-6
- **Priority:** P1

### Recommendation R-7: Apply the eight notes as small edits

- **File:** the plan (Task 2 line 43 and 47; Task 3 lines 58 and 63; Task 4 line 73; Task 5 line 88; Task 7 line 118) and `source.md:90`
- **Change:** N-1 to N-8 as listed in merged-output.md, each a one-sentence edit; the owner may accept N-4 as an existing gap.
- **Verifier:** each edit is searchable by the phrase merged-output.md gives; `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_no_text.py -q` passes after the work.
- **Linked deviation(s):** N-1 to N-8
- **Priority:** P2

## Follow-up candidates

The six Medium findings (M-1 to M-6) are the follow-up candidates; this run was unattended-style (no person present), so it only records them. They are repaired by the workflow's remediation step when this review runs inside `/sc:workflow`.

## Findings block

The block restates the findings above and adds none (severity CRITICAL is the one Blocking finding; MAJOR with `blocking` false are the six Medium findings; MINOR are the eight Notes).

```findings-v1
{"id": "B-1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "Call `doc, removed, size = record.trim_store(doc, keep, now)`, assign `self.doc = doc`", "refs": [], "claim": "Task 4 passes the unpruned local doc to the trim and overwrites the pruned self.doc, so every saving cycle restores expired consumed_log records and the existing prune test fails."}
{"id": "M-1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the existing cycle tests still pass: `uv run pytest tests/issue_watch/test_cycle.py -q`", "refs": [], "claim": "The spec's final gate (combined suites, make lint, make test, clean-baseline rule) is carried nowhere in the plan; Tasks 2, 5, 6, 7 and 8 have no run line."}
{"id": "M-2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "keeps the old bytes, ends with `state_dir_unwritable` and logs no warning", "refs": [], "claim": "The failed-save criterion names no observable; audit.jsonl is empty on that path, only res.lines can fail on a misplaced warning."}
{"id": "M-3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "holds the `Refs` line, the verbatim sentence and the three limits", "refs": [], "claim": "Task 8 acceptance lines do not test the exactly-one-line issue rule or the banned words its body states."}
{"id": "M-4", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "It names, without filing, the follow-up of a durable completion record written by the coordinator.", "refs": [], "claim": "Task 8 names one of the two follow-ups the spec requires; per-issue audit lines are missing."}
{"id": "M-5", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "No other line of either document changes.", "refs": [], "claim": "Setup document line 576 holds a reason count (79 names, lists 78) that goes stale and this criterion forbids fixing it."}
{"id": "M-6", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "writes one `store_size_limit` audit warning whenever it removed", "refs": [], "claim": "The Goal and the spec failure row promise a warning on failed discovery, but a cycle with failed discovery and a clean store saves nothing."}
{"id": "N-1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "from 79 to 80 at lines 42, 259, 260 and 263", "refs": [], "claim": "The test name test_reasons_pin_79_names keeps 79; the plan does not say it stays."}
{"id": "N-2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "partly built by issue 821, launch-free `failed` entries trimmed above 1 MiB", "refs": [], "claim": "FU-11 text differs from the spec by punctuation and names no cell."}
{"id": "N-3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The 27 existing callers of `warning_line`", "refs": [], "claim": "The caller count is wrong (29 test sites plus two in the source)."}
{"id": "N-4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "No other line of either document changes.", "refs": [], "claim": "The setup document's warning key list and reading list will not name the new warning."}
{"id": "N-5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "from 79 to 80 at lines 42, 259, 260 and 263", "refs": [], "claim": "test_no_text.py keeps its own copy of the closed audit key sets; Task 3 does not name it."}
{"id": "N-6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "lengthening the absolute `launch_cwd` of a protected entry with ASCII characters", "refs": [], "claim": "Padding must use plain letters; json.dumps escapes quote, backslash and control characters to more than one byte."}
{"id": "N-7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the byte-exact store builder of Task 2", "refs": [], "claim": "A cycle test must not patch STORE_SIZE_LIMIT: the trim_store default is fixed at definition."}
{"id": "N-8", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "only after `save` returns", "refs": [], "claim": "The trim also runs in a cycle that stopped after a complete read; safe but unstated and untested."}
```
