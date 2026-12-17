# Diff Analysis: spec Comparison (W11, issue 819)

## Metadata

- Generated: 2026-12-02T05:35:00+00:00
- Variants compared: 3 (V1 = opus:architect, V2 = sonnet:refactorer, V3 = haiku:qa)
- Variant files: `variant-1-opus-architect.md`, `variant-2-sonnet-refactorer.md`, `variant-3-haiku-qa.md` (same folder)
- Total diff points: 26
- Categories: structural (5), content (14), contradictions (4), unique (15, not counted as debate points), shared assumptions promoted (3)
- Level tags (AD-5): L1 surface, L2 structural, L3 state-mechanics. Each debate point has exactly one.
- Checks made by the orchestrator against repo files while writing this analysis: `record.py:31` `SCHEMA_VERSION = 2`; `record.py:475` `LEASE` = 60 minutes; `record.py:472` `BACKOFF` = 10 minutes; `validate` checks `last_reason` as a string or null only (`record.py:240-242`); `cycle.py:854-858` candidates are built only from discovered issues; `cycle.py:1117-1128` the `launched`/`unknown` branch of `_examine`; `cycle.py:1362-1366` the first-launch `unknown` path; `cycle.py:874-875` a launch-step outcome halts the cycle.

## Structural Differences

| # | Area | V1 | V2 | V3 | Level | Severity |
|---|---|---|---|---|---|---|
| S-001 | Section layout | numbered sections 1-8, numbered subsections | numbered sections 1-8 | unnumbered headings, em-dash FR titles | L1 | Low |
| S-002 | Where the file-by-file change list sits | section 3.4 "Changes per file" with line citations | section 3.4 "Files" | "Change surface" with absolute paths | L1 | Low |
| S-003 | Record transitions as a table | T-14 and T-15 table (3.2) | T-14 inline sentence only | none; prose "reservation and result transitions" | L2 | Medium |
| S-004 | Unverified assumptions table | 8 rows: assumption, FU-1 step, unfavourable answer | 6 rows, same three columns | numbered list of 5 with step and fallback inside | L2 | Low |
| S-005 | Q2 placement | section 7 | section 7 | `## Q2` near the end | L1 | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Level | Severity |
|---|---|---|---|---|---|---|
| C-001 | How the record remembers the one spent retry | new nullable `retry_at`, schema 3 with a migration step | reuse `last_reason` (no schema bump); fallback a `retry_spent` bool | `retry_spent` + `retry_result` + saved host and request identity, schema transition | L3 | High |
| C-002 | Entry state after Orca proves nothing started | `abandoned`, reason `retry_failed` | `abandoned`, reason `retry_refused_failed` | stays `unknown`, spent, a definite-failure category | L3 | Medium |
| C-003 | A master switch | code constant `AUTO_RETRY_ALLOWED = False`, like `GOVERNED_LEVELS_ALLOWED` | none; the build gate is FU-1 and Q2 | FU-1 and Q2 are release gates; no named switch | L2 | Medium |
| C-004 | Eligibility strictness | 10-minute settle wait, 24-hour age limit, approval and origin recheck, cwd equals configured worktree, prompt from the kept file | id, cwd, kept prompt, no spent mark, plus detail guard (`timeout` or `op_unknown` only) | unchanged launch context, approval recheck, kill switch, origin, directory; no settle wait | L3 | High |
| C-005 | Which entries the retry looks at | inside `_examine` unknown branch, so only issues still discovered | "one new step before discovery of new work: each eligible unknown entry" | recovery pass that reads retained unknown entries even if discovery no longer returns them | L3 | High |
| C-006 | Replays per cycle and halt | not stated | at most one per cycle | one per cycle, then no other dispatch work in that cycle | L3 | Medium |
| C-007 | Mapping of a successful replay | `launched`, new 60-minute lease, id must equal the stored id | `launched`, `last_reason` "launched" | `launched` with marker-wait lease; success envelope and id must match; only a marker gives `claimed` | L3 | Medium |
| C-008 | Hostile or odd replies | id mismatch gives `unknown` (`retry_id_mismatch`) | not covered | zero-exit error is not success; never run a recovery command returned as text; different id is a protocol fault | L3 | Medium |
| C-009 | What `status` shows | retry pending, spent or not possible, with reason | spent or not spent, reason | eligible, deferred, spent, unresolved | L2 | Low |
| C-010 | Saved original host and request identity; legacy entries | not proposed | not proposed | saved before the first call; older `unknown` entries are inspection-only | L3 | Medium |
| C-011 | Meaning of Q2 option C | decide after FU-1 tries both forms | keep manual retry; W11 closes as not done | keep manual recovery pending evidence | L2 | Low |
| C-012 | Test plan shape | named unit cases plus a guards list | named cases | matrix style: crash boundary, envelope matrix, a no-fresh-relaunch property | L2 | Medium |
| C-013 | Documents to change | NG-5, AC-9, FU-8, 7.3 note, 7.4 table, runbook 11.4 and FU-8 row | NG-5, AC-9, FR-015, C20, FU-8, T table, runbook 11.4 | NG-5, AC-9, FR-015, FU-8, Q2, T table, runbook sections 10 and 11.4 | L1 | Low |
| C-014 | Effect of today's id-path mismatch | the retry never fires; the danger is a partial fix | a wrong path fix would fire on every launch | normal successes could all become unknown and trigger needless replays | L3 | Medium |

## Contradictions

| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|---|---|---|---|---|
| X-001 | Does today's mismatch make the retry fire on every launch, or never? | "never fire": `_unknown_id` reads the same paths (`launch.py:361-373`), so the stored id is null | "would fire on every launch" (wrong path fix) | "needless replays" | Medium: the seed brief and enrichment file also said "fire on every launch"; by the code, with the mismatch as it stands the id is null and the retry never fires |
| X-002 | Where an entry goes after a proven failed replay | `abandoned` | `abandoned` | `unknown` | Medium |
| X-003 | Is `last_reason` an acceptable place to remember "spent"? | explicit field; notes `validate` does not check membership (`record.py:240-242`) | yes, "spent means `last_reason` is not `launch_unknown`" | explicit fields | Medium |
| X-004 | May a retry run for an issue the cycle no longer discovers? | no (hook inside `_examine`) | iterates entries, unclear | yes, with a fresh eligibility check | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | `AUTO_RETRY_ALLOWED` reviewed-commit gate constant | High |
| U-002 | V1 | `RETRY_SETTLE` and `RETRY_MAX_AGE` constants beside `BACKOFF` | Medium |
| U-003 | V1 | one pure `retry_due(entry, now)` holding every rule | Medium |
| U-004 | V1 | separate `retry_outcome_of` mapper with a closed detail set | Medium |
| U-005 | V1 | prompt comes from the kept file, never rebuilt from the current Project item | Medium |
| U-006 | V1 | status text after a spent retry: inspect in Orca, `reset` only after confirming no session runs | Medium |
| U-007 | V2 | detail guard: a missing id is an unreadable reply, not a lost one | Low |
| U-008 | V2 | `test_t14_table`: every other new state pair still raises `TransitionError` | Low |
| U-009 | V2 | smallest-change fallback ladder for the record (reuse, then a field) | Low |
| U-010 | V3 | recovery pass for retained unknown entries, deterministic order, one replay per cycle | High |
| U-011 | V3 | never execute a recovery command returned as text; zero-exit error is not success | High |
| U-012 | V3 | marker read failure defers the retry without spending it | Medium |
| U-013 | V3 | saved original host and request identity, corrupt fields fail closed | Medium |
| U-014 | V3 | crash boundary matrix and a "no fresh relaunch" property test | Medium |
| U-015 | V3 | FU-1 run only on a separately approved disposable issue with an observed session count | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | Replaying the same id never starts a second session | all three: the retry runs next cycle and relies on Orca's replay | the whole design | STATED (V1 U1, V2 b, V3 item 1); not promoted |
| A-002 | Claim marker absent after a wait means no session is running | V1 settle wait, V2 marker read, V3 "marker absence is not proof" | decides whether the marker read is a safety proof or only a cheap shortcut | UNSTATED, promoted; level L3; only V3 doubts it |
| A-003 | A lost reply leaves the watcher holding an operation id, including when the watcher itself stopped the Orca process at its 120-second limit | all three treat `timeout` as retryable (V1 eligibility, V2 detail guard `timeout`, V3 FR-1) | if Orca's command prints the id only when it ends, a killed process gives no id and nothing is retried; Orca source suggests the id is made before the call and printed at the end | UNSTATED, promoted; level L3 |
| A-004 | An `unknown` entry is examined in every cycle until it leaves `unknown` | V1 and V2 hook into the examine path | entries whose issue is no longer discovered are never examined (`cycle.py:854-858`) | UNSTATED, promoted; level L3 |

## Summary

- Total structural differences: 5
- Total content differences: 14
- Total contradictions: 4
- Total unique contributions: 15
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, C-004, C-005
- Points agreed by all three variants and therefore not listed as differences: next-cycle retry; marker read first; spent mark saved before the Orca call; no day-cap charge; never a fresh launch; the `failed` state must not be used while `launches` is 1; Q2 recommendation A; the path fix ships first.
