# Coverage matrix: UC-1 pre-execution, spec vs tasklist

- Spec: /home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md (230 lines)
- Tasklist: /home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md (137 lines)
- Algorithm: /home/coder/.claude/skills/sc-reflect-protocol/refs/coverage-mapping.md

<!-- sections appended below: Pass 1, Pass 2, Matching, Summary -->

## 1. Pass 1: regex extraction (authoritative for labelled IDs)

Regex: `\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b`, applied line by line to `source.md`; the spec has no fenced code block (0 fence lines), so nothing was skipped. No range token (`PREFIX-NNN..MMM` or `PREFIX-NNN-MMM`) occurs, so range expansion added nothing. Script: `/tmp/w13/pass1.py`.

| Parsed ID | Spec lines | Kind | Span (owner of the ID) | Note |
|---|---|---|---|---|
| T-13 | 26 | design-row reference, not a requirement | table row of section 2 (line 26) | Names row T-13 of `docs/designs/issue-watcher.md` ("T-13, design:506"). It is a pointer to existing design text, not a statement the plan must implement. |
| T-16 | 47, 96, 208, 218 | design-row reference, not a requirement (but the NEW row the plan must add) | lines 47, 96, 208, 218 | Row T-16 of `docs/designs/issue-watcher.md` is a deliverable of C4 (line 96 says "add row **T-16**"). It is a document row, not a REQ id. Treated as parsed because the regex parses it; a reader may count it as a real deliverable. |
| REQ-821001 | 226 | real requirement | list item, line 226 | Criteria block written by `/sc:issue`: bound finished tombstone entries once the store passes 1 MiB. |
| REQ-821002 | 227 | real requirement, but the spec puts it out of scope | list item, line 227 | W14 (check-config refuses a non-local state folder). Spec line 15: "Out of scope: ... the filesystem check (W14) and the runbook rewrite (W15)." |
| REQ-821003 | 228 | real requirement, but the spec puts it out of scope | list item, line 228 | W15 (owner runbook update after the live test). Same out-of-scope line 15. |

Not matched by the regex, and so NOT parsed: the 21 merged requirements `REQ-W13-001` to `REQ-W13-021` that the spec cites at lines 4, 44-49, 172-191 and 202 (the `W13-` infix defeats `REQ-\d+`). The spec carries only their numbers (001 to 021) in the traceability tables, not their text. They are covered through Pass 2 rows (the design content itself), not through IDs.

parsed_total (distinct IDs) = 5 (T-13, T-16, REQ-821001, REQ-821002, REQ-821003). Span lines used for the Pass 2 drop rule: 26, 47, 96, 208, 218, 226, 227, 228.

## 2. Pass 2: inferred requirements (whole spec body read)

I read all 230 lines of `source.md`. Each row has a verbatim quote (checked by script as a substring of the cited spec line) and a `source.md:line` citation. Rows whose lines lie inside a parsed requirement's span (lines 26, 47, 96, 208, 218, 226, 227, 228) were dropped by the rule and are listed after the table. About 22 further candidates were dropped for being restatements of a row already listed (for example the section 3.4 sub-table cells for `_RULES` and `_KEYS`, the data-flow step list, and the hours table, which is an estimate, not a requirement).

| ID | Verbatim quote | Citation | Deterministic result |
|---|---|---|---|
| INF-001 | Boundary: this document designs interfaces and behaviour. It contains no implementation; `/sc:implement` builds it. | source.md:7 | none (best Task 2 0.308) |
| INF-002 | (REQ-W13-001 to 021; blind three-variant debate, base Variant A, convergence 1.0, no unaddressed HIGH invariant) | source.md:4 | none (best Task 2 0.250) |
| INF-003 | FU-11 (`docs/designs/issue-watcher.md:905`) defers a bound on `entries` until the saved file passes 1 MiB (1,048,576 bytes). | source.md:11 | containment -> Task 7 (0.750) |
| INF-004 | The design delivers the smallest change that is provably safe: a size check on the exact saved bytes, removal of the one class of entry that is provably inert, and a visible warning when the file stays above the limit. | source.md:13 | none (best Task 2 0.391) |
| INF-005 | It does not bound a store made of launched or claimed entries, and says so (section 8). | source.md:13 | containment -> Task 8 (1.000) |
| INF-006 | In scope: `record.py`, the commit point in `cycle.py`, the audit registry in `audit.py`, three design-document rows, tests. | source.md:15 | none (best Task 5 0.462) |
| INF-007 | Out of scope: a schema change, compaction, a stored throttle, a `status` key, per-issue audit lines, an in-flight cap, the filesystem check (W14) and the runbook rewrite (W15). | source.md:15 | none (best Task 3 0.250) |
| INF-008 | an entry is **inert** when removing it changes no launch decision at the moment of removal, no coordinator listing and no day-cap count. | source.md:19 | none (best Task 6 0.533) |
| INF-009 | An entry is removable only when its inertness rests on **durable proof** | source.md:19 | none (best Task 7 0.500) |
| INF-010 | The entry's own launch fields: `launches == 0`, and `consumed_at`, `pending_at`, `operation_id` null | source.md:23 | containment -> Task 2 (0.818) |
| INF-011 | **Accepted as a guard only**: shows no live refusal now | source.md:24 | none (best Task 2 0.375) |
| INF-012 | **Accepted as a selection guard only** | source.md:25 | none (best Task 2 0.250) |
| INF-013 | The seed constraint says proof, not age. | source.md:27 | none (best Task 8 0.333) |
| INF-014 | Needs a new per-issue read (`github.py:513-523`) and does not survive a reopen plus a fresh approval, whose time is later than the old marker (`predicates.py:605-607`). | source.md:28 | none (best Task 2 0.318) |
| INF-015 | Needs a new entry field: `_ENTRY_KEYS` is the exact key set (`record.py:147`, `193-196`), so a schema 4 and a migration. | source.md:31 | none (best Task 2 0.438) |
| INF-016 | A new writer and field; an owner decision. | source.md:32 | none (best Task 2 0.400) |
| INF-017 | The removable class is therefore exactly: a `failed` entry that never launched, is past its backoff, and whose issue is absent from a complete discovery read. | source.md:34 | containment -> Task 8 (0.722) |
| INF-018 | Every launched, claimed, unknown, pending and abandoned entry stays, the tombstone included. | source.md:34 | containment -> Task 2 (0.900) |
| INF-019 | Removing a `failed` entry restarts its attempt count. | source.md:36 | containment -> Task 8 (1.000) |
| INF-020 | add `STORE_SIZE_LIMIT`, `serialize_store`, `trim_eligible`, `trim_store`; `FileStore.save` calls `serialize_store` | source.md:44 | containment -> Task 2 (0.750) |
| INF-021 | `_commit_store` calls `trim_store` and appends one warning after `save` | source.md:45 | containment -> Task 4 (0.750) |
| INF-022 | `STORE_SIZE_LIMIT = 1_048_576` (module constant; bytes). | source.md:57 | containment -> Task 1 (1.000) |
| INF-023 | Returns `json.dumps(_to_raw(doc), sort_keys=True, indent=2, ensure_ascii=True).encode() + b"\n"`, the body that `FileStore.save` runs today (`record.py:452-454`), moved out unchanged. | source.md:58 | containment -> Task 1 (0.692) |
| INF-024 | Contract: the bytes of the file `save` would write, so the 1 MiB test cannot drift from the file. | source.md:58 | none (best Task 1 0.500) |
| INF-025 | the order stays `write_prepared_bytes`, `os.chmod 0o600`, `_fsync_dir` (`record.py:454-456`). | source.md:59 | containment -> Task 1 (0.909) |
| INF-026 | Evaluates in this order and short-circuits: (1) `entry.state == "failed"`; (2) `entry.launches == 0` and `consumed_at`, `pending_at`, `operation_id` all `None`; (3) `backoff_elapsed(entry, now)`; (4) `discovered is not None` and `entry.issue not in discovered`. | source.md:60 | containment -> Task 2 (0.833) |
| INF-027 | Step 1 must precede step 3 because `backoff_elapsed` raises `TransitionError` for any state but `failed` | source.md:60 | containment -> Task 2 (0.727) |
| INF-028 | Total on every valid `Entry`: it never raises and never reads a clock. | source.md:60 | containment -> Task 2 (0.667) |
| INF-029 | `trim_store(doc: StoreDoc, discovered: frozenset[int] \| None, now: datetime, limit: int = STORE_SIZE_LIMIT) -> tuple[StoreDoc, tuple[int, ...], int]`. | source.md:61 | containment -> Task 2 (0.667) |
| INF-030 | If `size <= limit` (exactly 1,048,576 is untouched) or `discovered is None`: return `(doc, (), size)` with the same object. | source.md:63 | containment -> Task 2 (0.846) |
| INF-031 | Contract: pure (no I/O, no clock, no mutation of `doc`); idempotent (a second call removes nothing); changes only `entries` | source.md:66 | containment -> Task 2 (0.688) |
| INF-032 | `day_cap_count` is equal before and after for every `now`, because only entries with `consumed_at is None` go and `consumed_log` is not written. | source.md:66 | containment -> Task 2 (0.800) |
| INF-033 | Build the discovery argument: `None` when `self.discovered is None`, else `frozenset(i.number for i in self.discovered)`. | source.md:72 | containment -> Task 4 (0.900) |
| INF-034 | Passing the objects unconverted would make every issue look absent and remove entries of issues discovered in the same cycle. | source.md:72 | none (best Task 6 0.429) |
| INF-035 | After `save` returns: if `removed` is non-empty or `size > record.STORE_SIZE_LIMIT`, `self._warn("store_size_limit", store_bytes=size, trimmed_entries=len(removed))`. | source.md:74 | containment -> Task 4 (1.000) |
| INF-036 | `store_bytes` is the size after the trim. | source.md:74 | containment -> Task 4 (1.000) |
| INF-037 | A dry run goes to `_commit_shadow` (`cycle.py:2143-2146`) and never reaches the trim. | source.md:76 | containment -> Task 4 (0.727) |
| INF-038 | The `pending` save (`cycle.py:1970`), the budget-undo save (`cycle.py:1977`), the migration save (`cycle.py:1272`) and `reset` do not trim. | source.md:76 | none (best Task 4 0.385) |
| INF-039 | `_conclude` writes `self.lines` then the cycle line (`cycle.py:2218-2225`), so the warning precedes the cycle line. | source.md:76 | none (best Task 4 0.545) |
| INF-040 | add `"store_size_limit": ("warning", 0)` after `approvers_stale` | source.md:84 | containment -> Task 3 (1.000) |
| INF-041 | two new keyword parameters `store_bytes: int \| None = None`, `trimmed_entries: int \| None = None`, passed into `_optional(...)`; without this `_warn` raises `TypeError` (`cycle.py:1052-1062`) | source.md:88 | containment -> Task 3 (0.833) |
| INF-042 | `exit_for("store_size_limit")` returns 0 from the table (`cycle.py:887-889`). | source.md:90 | containment -> Task 5 (0.667) |
| INF-043 | A full-cycle test is therefore a requirement (section 7). | source.md:92 | none (best Task 1 0.429) |
| INF-044 | FU-11 (`docs/designs/issue-watcher.md:905`): "partly built by issue 821: launch-free `failed` entries trimmed above 1 MiB; every other state unbounded pending a durable completion record, which needs an owner decision". | source.md:97 | containment -> Task 7 (1.000) |
| INF-045 | add a row `\| 0 \| warning \| `store_size_limit` \| ... \|` describing the line and its two keys, next to `approvers_stale`. | source.md:98 | containment -> Task 7 (0.917) |
| INF-046 | Write-ahead record of a launch in progress; `_examine` skips it (`cycle.py:1613-1614`). | source.md:116 | none (best Task 1 0.500) |
| INF-047 | Lease and marker window decide the next step (`cycle.py:1631-1642`); `consumed_at` feeds the day cap. | source.md:117 | none (best Task 6 0.286) |
| INF-048 | Replayed with no discovery filter (`cycle.py:1997-2001`); only `reset N` removes it. | source.md:118 | none (best Task 2 0.385) |
| INF-049 | The coordinator lists it (`discover.py:216-219`, `402`) | source.md:119 | containment -> Task 6 (0.750) |
| INF-050 | the `attempts_exhausted` tombstone is a launch block removed only by a person's `reset` (`cycle.py:1643-1644`). | source.md:120 | none (best Task 8 0.462) |
| INF-051 | a hand-edited 3-attempt entry stays because `backoff_elapsed` is false forever (`record.py:635`). | source.md:121 | none (best Task 2 0.462) |
| INF-052 | Never launched; no refusal at removal; no `consumed_at`; not listed by the coordinator. | source.md:122 | none (best Task 6 0.556) |
| INF-053 | the removed set is exactly the entries that satisfy all four clauses of `trim_eligible`, and only when `len(serialize_store(doc)) > limit`. | source.md:126 | containment -> Task 2 (0.800) |
| INF-054 | `day_cap_count(doc, now)` is equal before and after, at `now` exactly 24 hours after a `consumed_at`, one second before, and with repeated `consumed_log` times. | source.md:127 | containment -> Task 2 (1.000) |
| INF-055 | only `entries` changes; `considered`, `consumed_log`, `seen_status`, `rearmed` and the scalars are equal. | source.md:128 | containment -> Task 2 (0.889) |
| INF-056 | `trim_store` is pure, idempotent and deterministic, and returns the same object when nothing is removed. | source.md:129 | containment -> Task 2 (0.778) |
| INF-057 | `discovered is None` removes nothing; an empty `frozenset` counts as a complete read. | source.md:130 | containment -> Task 2 (1.000) |
| INF-058 | the trim runs only in `_commit_store`, under the lock, never in a dry run or another save. | source.md:131 | containment -> Task 4 (0.900) |
| INF-059 | exactly one new reason, `store_size_limit`, with integer keys `store_bytes` and `trimmed_entries`, written after `save` returns, and the registry of section 3.4 is complete. | source.md:132 | none (best Task 2 0.556) |
| INF-060 | the trimmed document passes `validate(_to_raw(...))` and round-trips through `FileStore.load`. | source.md:133 | containment -> Task 2 (1.000) |
| INF-061 | No schema change: `SCHEMA_VERSION` stays 3 (`record.py:33`); no entry field is added; `_ENTRY_KEYS` is untouched. | source.md:138 | none (best Task 4 0.571) |
| INF-062 | Saved intact; one `store_size_limit` line with `trimmed_entries` 0; exit code unchanged. | source.md:148 | containment -> Task 5 (0.900) |
| INF-063 | Size measured, nothing removed; a warning still fires if above the limit. | source.md:150 | containment -> Task 2 (0.667) |
| INF-064 | Counts as complete; every eligible `failed` entry may go, protected entries stay; attempt counts restart. | source.md:151 | containment -> Task 2 (0.667) |
| INF-065 | Old bytes survive; `state_dir_unwritable` stop (`cycle.py:2147-2148`); no warning. | source.md:153 | containment -> Task 5 (0.636) |
| INF-066 | The trimmed file is on disk and no warning is written; no whole-save rollback is promised (`record.py:454-456`). | source.md:154 | none (best Task 4 0.429) |
| INF-067 | Crash after the save with every audit line of the cycle lost; prevented by the complete registry and a full-cycle test. | source.md:155 | none (best Task 4 0.462) |
| INF-068 | A returning issue can make a first launch inside what would have been its backoff; it is not a duplicate launch. | source.md:156 | containment -> Task 6 (0.750) |
| INF-069 | No trim, no warning, no "would trim" report. | source.md:159 | containment -> Task 4 (0.750) |
| INF-070 | No throttle, because one needs stored state. | source.md:160 | none (best Task 2 0.429) |
| INF-071 | then lengthen the absolute `launch_cwd` of a protected entry with ASCII characters until `len(serialize_store(doc))` equals the target. | source.md:168 | containment -> Task 2 (0.692) |
| INF-072 | Each store holds at least one otherwise-eligible entry, asserts its own size precondition and loads through `FileStore.load` before the run. | source.md:168 | containment -> Task 2 (0.684) |
| INF-073 | `test_serialize_store_is_the_exact_saved_bytes`, `test_store_size_limit_is_one_mib` | source.md:174 | none (best Task 1 0.000) |
| INF-074 | `test_trim_threshold_is_strict_at_byte_exact_stores` (1,048,575; 1,048,576; 1,048,577) | source.md:175 | containment -> Task 2 (0.833) |
| INF-075 | `test_trim_eligible_by_state_and_fields` (all states, every `abandoned` reason, the tombstone, in-backoff `failed`, attempts 3, each protecting field; no state raises) | source.md:176 | containment -> Task 2 (0.882) |
| INF-076 | `test_trim_backoff_boundary` (`updated_at` + 10 minutes minus one second, and exactly) | source.md:177 | containment -> Task 2 (0.750) |
| INF-077 | `test_trim_discovery_guard` (`None`; empty `frozenset`; a discovered issue) | source.md:178 | containment -> Task 2 (0.833) |
| INF-078 | `test_trim_over_a_mixed_store_keeps_every_protected_entry` (about 1,200 `claimed`, 50 of each other kind, 600 eligible) | source.md:179 | containment -> Task 2 (0.900) |
| INF-079 | `test_trim_is_pure_idempotent_and_deterministic`, `test_trim_changes_only_entries`, `test_trim_over_a_store_with_nothing_eligible_returns_it_whole`, `test_a_trimmed_store_validates_and_loads` | source.md:180 | none (best Task 1 0.000) |
| INF-080 | `test_trim_keeps_the_day_cap_count_at_the_24_h_boundary` (repeated times) | source.md:181 | containment -> Task 2 (0.667) |
| INF-081 | `test_a_cycle_over_the_limit_trims_and_warns_once` (one valid line, then the cycle line in `audit.jsonl`) | source.md:182 | containment -> Task 5 (0.857) |
| INF-082 | `test_a_discovered_past_backoff_failed_entry_survives_a_trim` (an issue past `MAX_CANDIDATES`), `test_an_empty_discovery_read_trims_eligible_entries` | source.md:183 | containment -> Task 4 (0.600) |
| INF-083 | `test_a_trim_launches_nothing_for_protected_entries`, `test_the_first_returning_cycle_makes_the_same_launcher_calls` (paired stores, fixed clock) | source.md:184 | none (best Task 2 0.333) |
| INF-084 | `test_the_attempt_count_restart_is_the_documented_difference` (attempts 2, trim, return, one more failure: attempts 1) | source.md:185 | none (best Task 6 0.556) |
| INF-085 | `test_a_clock_rollback_after_a_trim_pins_the_documented_behaviour` (removal at 10:10, rediscovery at 10:09) | source.md:186 | containment -> Task 6 (0.800) |
| INF-086 | `test_a_dry_run_over_the_limit_writes_no_store`, `test_the_rearm_still_works_after_a_trim`, `test_the_unknown_replay_still_runs_after_a_trim` | source.md:187 | none (best Task 1 0.000) |
| INF-087 | `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before` | source.md:188 | none (best Task 1 0.000) |
| INF-088 | `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning` (patch `write_prepared_bytes` to raise) | source.md:189 | containment -> Task 5 (0.750) |
| INF-089 | `test_claims_are_identical_before_and_after_a_trim` | source.md:190 | none (best Task 1 0.000) |
| INF-090 | `test_store_trim_warnings_are_closed_reasons_with_int_fields`; pin updates | source.md:191 | none (best Task 1 0.000) |
| INF-091 | `EXPECTED_NAMES` and `EXPECTED_TABLE` gain `store_size_limit` after `approvers_stale` (lines 121 and 204 region), and the counts 79 become 80 at lines 42, 259, 260 and 263 | source.md:193 | containment -> Task 3 (0.778) |
| INF-092 | `test_cycle.py` gains an `exit_for("store_size_limit") == 0` check beside line 1219. | source.md:193 | containment -> Task 5 (0.800) |
| INF-093 | no new lock test is added. | source.md:193 | containment -> Task 5 (0.800) |
| INF-094 | `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test` | source.md:197 | containment -> Task 1 (0.700) |
| INF-095 | A failure that remains must be shown to fail identically on a clean copy of `origin/integration`. | source.md:197 | none (best Task 5 0.200) |
| INF-096 | The pull request body names issue 821 on exactly one line, with `Refs IronbellyOrg/IronClaude#821`, never `Fixes` | source.md:201 | containment -> Task 8 (0.929) |
| INF-097 | The body carries REQ-W13-018's sentence verbatim and the three owner-visible limits of REQ-W13-019 | source.md:202 | containment -> Task 8 (0.692) |
| INF-098 | Follow-ups named in the text, not filed: a durable completion record written by the coordinator (the only way to bound `claimed`), and per-issue audit lines if the owner wants them. | source.md:203 | containment -> Task 8 (0.714) |
| INF-099 | The change touches no skill, agent, command or hook, so `make sync-dev` is not needed. | source.md:204 | none (best Task 4 0.250) |
| INF-100 | No question needs the owner before implementation. | source.md:222 | none (best Task 7 0.500) |

Dropped by the span rule (parsed wins; not counted):

| Spec line | Parsed owner | Candidate (abridged) |
|---|---|---|
| 26 | T-13 span | The `attempts_exhausted` tombstone is `abandoned` with `launches` 0 yet routes to `_reclaim` and blocks a launch until a person's `reset` |
| 47 | T-16 span | row T-16, FU-11 text, reason-table row |
| 96 | T-16 span | add row **T-16**: from `failed` with `launches` 0 and the null launch fields |
| 208 | T-16 span | Order: (1) `serialize_store` and the `save` refactor with its test; (2) `trim_eligible`, `trim_store` ... |
| 218 | T-16 span | Design rows T-16, FU-11, setup-document reason row |

Note for a reader: the span rule is deliberate but it removes real content. Line 96 is the full definition of the T-16 design row, line 208 is the implementation order (7 steps, the last being "lint and full test run"), line 26 holds the tombstone rule. Those are covered by manual reading in the card, not by this table.

## 3. Matching

Stopword set (fixed, strict reading of "articles, conjunctions, prepositions, auxiliaries"): `a an the and or but nor so yet if then than as while when of in on at to for from by with without into onto over under about per via within upon is are was were be been being am do does did has have had having will would shall should can could may might must`. Tokens are `[a-z0-9_]+` after case-folding. Task items are the 8 `## Task N:` sections of the tasklist (heading, body and acceptance criteria). Threshold 0.6 of the quote's distinct content words inside ONE task item; best ratio wins; ties to the first task. Scripts: `/tmp/w13/match.py`, `/tmp/w13/gen.py`.

### 3.1 Parsed rows (exact ID token, `\bID\b`, against the whole tasklist)

| requirement_id | source | match_method | tasklist lines | matched tasks | manual disposition |
|---|---|---|---|---|---|
| T-13 | parsed (design-row reference, not a requirement) | none | - | - | Not covered, and none needed: it points at an existing design row (`docs/designs/issue-watcher.md:506`), which no task edits. The tasklist has no `T-13` token. This is the one deterministic unmapped parsed row. |
| T-16 | parsed (design-row reference (the new row Task 7 adds)) | exact | 118, 121 | Task 7 | Matched by token in Task 7, which really adds row T-16 to `docs/designs/issue-watcher.md`. A true coverage, but the token is a design-row name, not a requirement id. |
| REQ-821001 | parsed (real requirement) | exact | 41, 71, 86, 101 | Task 2, Task 4, Task 5, Task 6 | Matched through "Covers: REQ-821001" in Tasks 2, 4, 5 and 6. Real coverage of the trim; but the spec delivers REQ-821001 only on a synthetic store (spec line 201), which the PR text says. |
| REQ-821002 | parsed (real requirement; spec says out of scope) | exact | 129 | Task 8 | Token matched in Task 8 ("Covers: REQ-821002, REQ-821003"), but Task 8 only writes a PR-body sentence saying the item is NOT delivered; the spec (line 15) and Constraint line 19 put it out of scope. Matched by token, not implemented, by design. See card finding F-04. |
| REQ-821003 | parsed (real requirement; spec says out of scope) | exact | 129 | Task 8 | Same as REQ-821002 (W15 runbook rewrite is out of scope). |

### 3.2 Inferred rows (containment rule)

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

## 4. Summary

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
