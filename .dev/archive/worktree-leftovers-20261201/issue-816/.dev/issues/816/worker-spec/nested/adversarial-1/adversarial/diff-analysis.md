# Diff Analysis: Requirements-spec Comparison (issue 816, W8 alert after three bad cycles)

## Metadata
- Generated: 2026-12-01T00:00:00+00:00
- Variants compared: 3 (blind: A, B, C)
- Total differences found: 90 (plus 17 shared-assumption points, 12 of them promoted as [SHARED-ASSUMPTION] diff points)
- Categories: structural (12), content (31), contradictions (25), unique (22), shared assumptions (17)
- Source: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-spec/seed-brief.md`
- Code spot-checked: `src/superclaude/cli/issue_watch/{audit,cycle,cli,launch,record}.py`, `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `tests/issue_watch/`
- Taxonomy: L1 surface (naming, wording, format), L2 structural (architecture, API, modules), L3 state mechanics (state, guard, boundary, invariant, concurrency, validation rule, transition)

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity | Level |
|---|------|-----------|-----------|-----------|----------|-------|
| S-001 | Abstraction level | Names modules, signatures, line numbers (260 lines) | Names modules and lines, smallest-diff framing (167 lines) | "Observable behavior only"; few symbols named (260 lines) | Medium | L2 |
| S-002 | Interface sketch | Section 4 Python sketch: `audit.read_tail`, `AuditTail`, `read_jsonl_tail`, `cycle_streak`, `classify_cycle`, `shadow_acceptance` | Section 4 reuse/change list: `AuditLog.read_lines`, `consecutive_bad`, `ALERT_EXITS` | None | Medium | L2 |
| S-003 | Pre-analysis of premise | None | Section 1.1 finding: health stamp already trips exit 1 after ~3 missed 5-min cycles | None | Medium | L2 |
| S-004 | Edge-case matrix | None (AC list only) | None (AC list only) | Section 4: E1-E26 input-log-shape to status-result table | Medium | L3 |
| S-005 | Test plan structure | 3 new files + 5 changed/unchanged rows, each with covered FR/AC | Per existing file only (`test_audit/cycle/cli/slo_helper/module_boundaries`); no new file | 5 new files + regression-surface table naming existing tests and lines | Medium | L2 |
| S-006 | "Do not build" / order of work | One-line out-of-scope; no order | Explicit Do-NOT-build list plus 4-step order of work | Scope sentence only; R-10 guards W11 creep | Low | L2 |
| S-007 | Scope-table columns | Decision, trigger/gate, reason; "Reader" is its own row | Class, why; W15 split into two rows | Class, outcome/trigger; reader folded into W6 row | Low | L2 |
| S-008 | Open-question format | OQ-1..OQ-9 prose with recommendation; includes dry-run (OQ-3), W6 surface (OQ-9) | Q1..Q8 list; W6 packaging (Q5) | OQ-1..OQ-9 table; adds undecidable-exit question (OQ-9) | Low | L1 |
| S-009 | Doc-change list | 7 bullets with line numbers; incl. section 7 (line 186) | D-1..D-6 labelled; incl. line 127, 10.3, runbook wording | 7 numbered; incl. section 8.1, FU 15.3, planned-stop note | Low | L1 |
| S-010 | Acceptance IDs | AC-1..AC-16 with fixtures | AC-1..AC-12 | A1..A15 (table, behavioral) | Low | L1 |
| S-011 | Risk register | R-1..R-7 with mitigation | 9 rows with Low/Medium/High level | R-1..R-10 with "why it matters" | Low | L1 |
| S-012 | NFR numbering | Flat NFR-1..7 | Flat NFR-1..6 | Sub-numbered NFR-1.1..4.2 | Low | L1 |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity | Level |
|---|-------|--------------------|--------------------|--------------------|----------|-------|
| C-001 | Shared reader design | `audit.read_tail(state_dir,*,budget_bytes,min_cycle_lines)` returns frozen `AuditTail(lines,skipped,files_read,exhausted,read_error)`; plus generic `read_jsonl_tail(path,budget)` reused for cron log | One function/method with `rotations` (0-4) and `max_bytes`; returns list plus `readable` flag | Behavioral only: oldest-first dicts, completeness, skipped count, fixed diagnostic codes; also frames raw cron text for W6; no signature | High | L2 |
| C-002 | Reader location | `audit.py` module-level function beside the writer; reducers in `cycle.py` | `AuditLog.read_lines` method in `audit.py` (avoids `audit` parameter shadowing); rule `consecutive_bad` in `cycle.py` | Not stated | Medium | L2 |
| C-003 | Byte budget | `STATUS_TAIL_BYTES` 256 KiB total, current file first, `.1` only for the remainder | 256 KiB per file, both files always read (max 512 KiB) | 1 MiB per file, up to `.1` for W8; single line over bound skipped unbuffered | Medium | L3 |
| C-004 | Line tolerance | Skip and count: partial first line, no-newline last line, non-ASCII, non-JSON, non-object, no string `kind`; unknown `kind` returned | Partial first line dropped; bad lines skipped silently, not counted | Skip and count torn, non-JSON, wrong type, unknown kind; bool `exit` invalid; `dry_run` must be bool; huge line skipped | Medium | L3 |
| C-005 | Exit 0 | `cycle_complete` good (reset); `disabled`, `disabled_mid_cycle`, `not_enabled` neutral | Same as A | All exit 0 reset, including disabled and not-enabled | High | L3 |
| C-006 | Exits 1 and 2 | Bad, +1 (OQ-2 recommends bad) | Bad via `ALERT_EXITS={1..7}` | Ignored: neither increment nor clear | High | L3 |
| C-007 | Exit 75 and unknown exits | 75 neutral; any other int bad ("fail loud") | 75 neutral; unlisted ints not in `ALERT_EXITS`, effect unspecified | 75 neutral; unknown int ignored and diagnosed, never success | Medium | L3 |
| C-008 | Dry-run cycles | Classified like live (OQ-3 yes) | Ignored (`dry_run` not true) | Ignored both ways: cannot raise or clear | High | L3 |
| C-009 | Classification mechanism | `STREAK_CLASS` table keyed on exit, reason split for exit 0; pin test AC-13 against `REASON_TABLE` | One `ALERT_EXITS` frozenset beside the function; no pin test | One pure classification function; A3 pins exits 0-7, 75 and bool rejection | Medium | L2 |
| C-010 | Rotation window | Tail of `audit.jsonl`; `.1` read only if fewer than 3 cycle lines and budget remains; never `.2`-`.4` | Always `.1` then current; never past `.1` | Current then `.1` until decidable or budget ends; generations `.1`-`.4` exist in reader | High | L3 |
| C-011 | Short history / completeness | `window_complete` bool; short history cannot alert, never invents one | Fewer than 3 cycle lines: no alert; no flag | `audit_evidence` enum `complete/short/missing/limited/error`; alert null when undecidable | Medium | L3 |
| C-012 | Rotation race | Open `audit.jsonl` before `.1`; dedupe by `cycle_id` | Vanished file skipped (NFR-2) | File identity, bounded re-open, `limited` state; "do not sort by time or cycle id" | Medium | L3 |
| C-013 | Status JSON fields | One nested `cycle_streak{count,alert,last_bad_reason,window_complete,skipped_lines[,read_error]}` | 5 flat: `consecutive_bad_cycles`, `alert`, `alert_reason`, `last_cycle_exit`, `audit_readable` | 7 flat: `alert` (nullable), `consecutive_bad_cycles` (0..3 or null), `audit_evidence`, `audit_skipped_lines`, `health_reasons`, `slo`, `slo_complete` | High | L2 |
| C-014 | `healthy` meaning | Unchanged (age only); exit combines | Unchanged; exit combines | Redefined: age ok and no alert and no evidence failure | High | L3 |
| C-015 | Exit mapping | 1 if `not healthy or alert`; 2 and 6 unchanged | Same | Same, plus 1 for limited/error evidence; states 6 beats audit findings | Medium | L3 |
| C-016 | Unreadable audit log | `read_error` set, exit decided by `healthy` alone | `audit_readable=false`, exit unaffected | `error`, alert null, healthy false, exit 1 | High | L3 |
| C-017 | `audit=None` / missing file | Default `cycle_streak` object, reader not called | Defaults 0,false,null,null,true; reader not called | Missing audit is `missing`, age-only health, E1 and E22 byte-identical | Low | L3 |
| C-018 | Alert sink | Exit code only; future sink wraps `status --json` | Exit code only; excludes marker, GitHub, chat with reasons | Exit code only; non-zero on every check while unhealthy, dedup is monitor's job, stopped-workspace caveat | Low | L2 |
| C-019 | W9, W10, W11, W13 split | W9 later (call budget); W10, W11 live test; W13 later (>1 MiB) | Same classes | Same classes | Low | L2 |
| C-020 | W12 scope | Build later, trigger 7 days live; own byte budget so `status` keeps 256 KiB | Build later, same trigger | Build now: `slo` and `slo_complete` in `status`; review after 7 days | High | L2 |
| C-021 | W14 class | Build later, trigger per-host facts | Build later, same trigger | Needs live test | Medium | L2 |
| C-022 | W15 class | Needs live test (whole) | Split: section 12 + FU-4 row now; full rewrite needs live test | Needs live test; update W8 instructions now | Medium | L2 |
| C-023 | W6 acceptance check | Pure reducer `cycle.shadow_acceptance(lines,cron_lines)` + runbook snippet; cron `.1` via `read_jsonl_tail`; named reason = key of `audit.REASONS` | Wording fix in runbook plus a test over the reader; no new verb or checker code | Checker takes 2 audit paths + cron path; pass vs inconclusive classes; counts only; no repo merging | High | L2 |
| C-024 | Doc changes | `issue-watcher.md:121,733,863`; setup `548-558,672`, section 7; keeps 406 | Same plus line 127, 10.3 sentence, runbook "reads only the local store" wording | Same plus section 8.1 note, 15.3 FU row, planned-stop promise | Medium | L1 |
| C-025 | Test plan | New: `test_audit_reader`, `test_cycle_streak`, `test_shadow_acceptance`; property test over cut points; byte-counting wrapper | Edit 4 existing files; no new file | New: `test_audit_reader`, `test_health_streak`, `test_status_alert`, `test_shadow_acceptance`, `test_slo_report`; names the exact-field-set test to update | Medium | L2 |
| C-026 | Packaging | Section 1: W6 same PR as reader; OQ-7: W6 in a second PR | One change for reader + W6 wording | One change for reader, W8, W6 and W12 | Medium | L2 |
| C-027 | Streak count / reason reporting | Uncapped `count`, `last_bad_reason` token | Run length, `alert_reason` string, `last_cycle_exit` | Count capped at 3; `health_reasons` code list | Low | L3 |
| C-028 | Untrusted-input hygiene | NFR-7: only ints, bools, closed reason tokens | Not addressed | NFR-3.3/3.4, A15: no eval, no backtracking regex, no hostile text in output | Medium | L3 |
| C-029 | Import boundary | NFR-6 cites `test_module_boundaries.py` | NFR-5 same | Not addressed | Low | L2 |
| C-030 | Text output | One extra line `bad cycles in a row: N` (+ `(alert)`) | Two extra lines | All fields expressed in text, unspecified form | Low | L1 |
| C-031 | Spot-check, references that held | `cycle.py:45,493-504,1580,1659`; `cli.py:36,179-197`; `audit.py:112,300,389`; `record.py:741`; `launch.py:76`; `issue-watcher.md:121,406,733,863`; `test_cli.py:1006,1031`; `test_audit.py:226`; `test_module_boundaries.py:55,67-70` all correct | `cycle.py:45,493,1562,1564,1579`; `audit.py:131,389`; `cli.py:152,197`; `issue-watcher.md:121,127,364,733,750,863,873`; `setup.md:558,672`; `launch.py:76` correct | `issue-watcher.md:121,731,863`; `setup.md:546,556,558`; `test_cli.py:893,1090,1104-1129,1140`; `test_cycle.py:980-1032,1079,2252,2299`; `test_audit.py:226,235,558-614` correct | Low | L1 |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact | Level |
|---|-------------------|--------------------|--------------------|--------------------|--------|-------|
| X-001 | Do exits 1 and 2 count? | "1 ... `cycle_crashed` bad +1", "2 ... bad +1" | "`ALERT_EXITS = frozenset({1, 2, 3, 4, 5, 6, 7})`" | "Ignore for streak; neither increment nor clear" (also OQ-2 "Leave unchanged") | High | L3 |
| X-002 | Planned-stop exit 0 reasons | "`disabled`... neutral, unchanged" | "leaves the run unchanged" | "0 \| Good, including disabled, not-enabled ... Reset bad streak to zero" | High | L3 |
| X-003 | Dry-run cycles | "Dry-run cycle lines are classified like live ones" | "`dry_run` not true" only considered | "A dry-run success cannot clear a live alert, and a dry-run failure cannot raise one" | High | L3 |
| X-004 | W12 timing | "Build later ... 7 days live" | "build later, trigger: 7 days live" | "Build now; review later" and `slo` in `status` | High | L2 |
| X-005 | W14 class | "Build later ... per-host facts gathered" | "build later, trigger: per-host facts" | "Needs live test" | Medium | L2 |
| X-006 | Unreadable audit log and exit | "does not change the exit code"; AC-12 "decided by `healthy` alone" | `audit_readable=false`, exit rule unchanged (FR-12) | "limited/error ... alert null, healthy false and exit 1"; E23 exit 1 | High | L3 |
| X-007 | Meaning of `healthy` | "`healthy` keeps its current meaning" | exit 1 "when `healthy` is false or `alert` is true" (healthy unchanged) | "`healthy` shall mean ... with no alert or evidence read failure" | High | L3 |
| X-008 | Budget unit | 256 KiB total per call | 256 KiB per file | 1 MiB per file | Medium | L3 |
| X-009 | JSON placement | Nested `cycle_streak` object | Five flat keys | Seven flat keys | Medium | L2 |
| X-010 | Cron-log format | Cron log read as "JSON lines" via `read_jsonl_tail` | Not specified | "cron is not JSON"; framed bounded raw text. Code: `stderr_fallback` (`audit.py:389-411`) emits one JSON line to stderr only, so a cron capture is mixed text | Medium | L2 |
| X-011 | Unknown exit value | Bad, +1 | Not in `ALERT_EXITS`; clear/ignore unspecified | Ignored and diagnosed | Medium | L3 |
| X-012 | W6 deliverable | Reducer plus runbook snippet | "doc change plus a test over the reader", no checker | Checker with pass/inconclusive verdict | Medium | L2 |
| X-013 | Dedup identity across files | Drop repeated `cycle_id` | Not addressed | "Identify each file by identity ... do not sort by time or cycle id" | Medium | L3 |
| X-014 | Intra-A: W6 packaging | Section 1: "Build now, same PR as the reader" | OQ-7: "one PR for reader plus W8, a second for W6" | n/a | Medium | L2 |
| X-015 | Intra-B: reader form | FR-1 "one pure function" returning "a list of dicts" | FR-4 flag "in the return value (`readable=False`)" and section 4 "add one method `read_lines` on `AuditLog`" (does I/O, returns more than a list) | n/a | Low | L2 |
| X-016 | Intra-C: planned stop vs runbook | n/a | n/a | Doc item 7: planned stops "do not raise the alert ... consistent with ... line 556 'planned stop raises the staleness alert'"; real `setup.md:556`: "A planned stop raises the alert too" | Medium | L3 |
| X-017 | Intra-C: null vs integer streak | n/a | n/a | FR-4 "`consecutive_bad_cycles` ... null when evidence is incomplete" vs E3/E14 integer 1 and 2 under `short`; FR-3 "A recent good cycle ... is decisive" vs E2 good cycle labelled `short`; E16 "alert false (or null with short)" | Medium | L3 |
| X-018 | Intra-C: field stability vs healthy redefinition | n/a | n/a | NFR-4.2 "Existing JSON field names and shapes stay" vs FR-4 redefinition of `healthy` | Medium | L3 |
| X-019 | Wrong reference (C): design Q2 | n/a | n/a | OQ-1 "Q2 at `issue-watcher.md:873` answered 'default: no new infrastructure'"; doc item 3 "Q2 ... stays open for any second sink". Real Q2 (`issue-watcher.md:873`) is the full-argv retry form; no sink answer exists. A's R-6 states this correctly | Medium | L2 |
| X-020 | Wrong reference (A): shadowed module | `status_report` "calls `audit.read_tail(audit.state_dir, ...)`" | B notes parameter `audit` shadows module (`cycle.py:1564`) | n/a. Real `status_report(store, audit: audit.AuditLog \| None, ...)`: inside it `audit` is the `AuditLog` instance, which has no `read_tail`; call as written fails | Medium | L2 |
| X-021 | Wrong reference (B): runbook line | n/a | D-5 "Runbook line 548 says `status` reads only the local store"; real text is `setup.md:554` (548 is the rule paragraph start) | n/a | Low | L1 |
| X-022 | Overclaim (B): stamp already alerts | n/a | Section 1.1 "three bad cycles ... already push the stamp past 900 s". `setup.md:548` says 900 s "is three missed 5-minute cycles" and the rule is "above 900"; so exit 1 appears at about the fourth tick, only at 5-min cadence; reasoning direction is right (premise "no alert" is weaker than the brief says), certainty is not | Medium | L3 |
| X-023 | Off-by-one / unverifiable (C) | n/a | n/a | `test_status_exit_code_follows...` cited at 1078; def is at `test_cli.py:1079`. "roughly 300 bytes per cycle line" has no source in the files read | Low | L1 |
| X-024 | Existing exact-field-set test (A, B) | AC-11 "existing keys unchanged (tests at 1006 and 1031 pass untouched)"; no mention of `test_status_json_has_exactly_the_design_fields` | Test row lists "`--json` field set" only as new tests; no statement that the existing test must change | R-6 names it. Real `test_cli.py:893-910` asserts `set(report) == {8 keys}`; any added key fails it | Medium | L3 |
| X-025 | Unverifiable source for W6 | Check covers "the audit log of each `state_dir`" with no names | D-6 "names of the two audit logs are not in the files read ... take them from the 814 comment" | Caller supplies "two audit source paths"; no filenames invented | Low | L2 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | A | `window_complete` flag: a cut log never invents or hides an alert | High |
| U-002 | A | AC-13 pin test: every cycle-kind exit in `REASON_TABLE` must have a streak class; a new exit fails until classified | High |
| U-003 | A | R-6: design Q2 (`issue-watcher.md:873`) is the retry-argv question, not the sink; record the sink under FU-4 (verified true) | High |
| U-004 | A | `cycle_id` de-duplication plus open order for the rotation race | Medium |
| U-005 | A | Property test over random cut points of a real `cycle_line` stream; counting file wrapper for the byte bound (AC-9) | Medium |
| U-006 | A | OQ-3 raises dry-run counting as an owner decision (B and C fix it silently) | Medium |
| U-007 | A | Extension-point statement: reader seam plus pure reducers; W12 reuses `read_tail` with its own budget | Medium |
| U-008 | A | Unknown exit counts bad ("fail loud on a writer newer than the reader") | Low |
| U-009 | A | AC-10 also proves `status` works while `once` holds the lock | Low |
| U-010 | B | Section 1.1: health stamp already fires near 3 missed cycles; W8 adds reason and cadence independence (partly supported by `setup.md:548`) | High |
| U-011 | B | Shadowing trap (`audit` parameter vs module, `cycle.py:1564`) drives the `AuditLog` method choice (verified) | High |
| U-012 | B | `ALERT_EXITS` constant makes the owner's exit-1/2 answer a one-token change | Medium |
| U-013 | B | Smallest-diff path: reuse list, Do-NOT-build list, order of work, docstring rewrite at `cycle.py:1579` | Medium |
| U-014 | B | Extra stale-doc catches: `issue-watcher.md:127`, section 10.3, runbook "reads only the local store" | Medium |
| U-015 | B | W15 split: FU-4 runbook part now, full rewrite after S17 live tests | Medium |
| U-016 | C | Edge-case matrix E1-E26 incl. bool `exit`, string `dry_run`, huge line, never-completed plus 3 bad, store-error precedence | High |
| U-017 | C | Regression-surface table with real test names and lines; flags the exact-field-set test (verified) | High |
| U-018 | C | W6 checker semantics: inconclusive class, no repo merging, expectation matching, coverage counts, raw cron text never echoed | Medium |
| U-019 | C | Tri-state `alert` (null when undecidable) with `audit_evidence` and `health_reasons` | Medium |
| U-020 | C | Untrusted-input rules: no eval, no backtracking regex, single line over bound skipped unbuffered, A15 hostile-text test | Medium |
| U-021 | C | R-7: exit 1 now means "needs attention"; existing consumers keyed on staleness change meaning | Medium |
| U-022 | C | Stopped-workspace caveat and dedup left to the monitor (FR-5) | Low |

## Shared Assumptions

Points where all three variants agree, with the precondition each relies on. Class: STATED (all three state it), UNSTATED (at least one omits it, or none states it), CONTRADICTED (code or docs conflict). UNSTATED and CONTRADICTED rows are promoted as `[SHARED-ASSUMPTION]` diff points.

| # | Agreed point | Unstated precondition | Class | Severity | Level | Promoted |
|---|--------------|-----------------------|-------|----------|-------|----------|
| A-001 | Alert sink is the `status` exit code only | A poller (cron mail or monitor) runs somewhere that stays alive and reaches a person; only C names the stopped-workspace case | UNSTATED | Medium | L2 | [SHARED-ASSUMPTION] |
| A-002 | Reuse exit 1 (no new code) | No existing consumer separates "stale age" from "alert"; only C (R-7) and A (R-5) touch it | UNSTATED | Medium | L3 | [SHARED-ASSUMPTION] |
| A-003 | Exit 75 is neutral/ignored | A 75 is a short overlap, not a stuck lock holder; a stuck holder is caught only by the 900 s age rule | UNSTATED | Medium | L3 | [SHARED-ASSUMPTION] |
| A-004 | Exits 3-7 are bad | No exit in 3-7 is steady state (for example `rate_limit_clamped` 5, `truncated` 4, one issue's `launch_unknown` 7 while others launch) | UNSTATED | Medium | L3 | [SHARED-ASSUMPTION] |
| A-005 | Rule keys on the one resolved `exit` per cycle line; stderr-only cycles are a blind spot | `resolve_exit` precedence (`cycle.py:493-504`) is the only combiner; one cycle line per cycle | STATED | Low | L3 | no |
| A-006 | Last 256 KiB to 1 MiB plus `.1` always holds the last 3 cycle lines | Decision lines per cycle are bounded; cycle lines are small. A states it (R-2); B ("far more than three") and C ("~300 bytes") assume it | UNSTATED | High | L3 | [SHARED-ASSUMPTION] |
| A-007 | Newest line is last; append order is time order | A single writer under the lock, one host, rotation never reorders; only C says "append order is authoritative" | UNSTATED | Medium | L3 | [SHARED-ASSUMPTION] |
| A-008 | One `status` call reads one audit stream | Config has one `state_dir`; no repo merging (only C says it) | UNSTATED | Medium | L2 | [SHARED-ASSUMPTION] |
| A-009 | Lock-free read is safe against an appending and rotating writer | Each line is one append; rotation is rename, so open handles stay valid | STATED | Low | L3 | no |
| A-010 | "Three in a row" is a line count with no time bound | A streak whose three lines are old still alerts; the age rule is the only time guard (B and C state "no time window", A silent) | UNSTATED | Medium | L3 | [SHARED-ASSUMPTION] |
| A-011 | W9 and W13 wait on a trigger (call pressure, store above 1 MiB) | Something observes the trigger; today `status` exposes neither call counts nor store size | UNSTATED | Medium | L2 | [SHARED-ASSUMPTION] |
| A-012 | W10 and W11 wait on live tests | Operation-id keys stay `[PROPOSAL, UNVERIFIED]` (`launch.py:76`, verified) | STATED | Low | L3 | no |
| A-013 | W6 wording follows the #814 comment (no 24-hour run, closed-table "named reason", both audit logs and cron `.1`) | The #814 comment is authoritative and readable; only B says it was not in the files read | UNSTATED | Medium | L2 | [SHARED-ASSUMPTION] |
| A-014 | Read-only, no-lock `status` stays within FR-021; docs amended in the same PR | Reading an existing log changes no mtime and creates no file (`test_cli.py:1140` pins it) | STATED | Low | L3 | no |
| A-015 | Cycle lines carry int `exit`, bool `dry_run`, str `cycle_id`, reason in the closed table | Verified true (`audit.py:167,191-193`; table pinned at 65 names, `test_audit.py:226`), but none cites it; stderr-fallback lines lack `cycle_id` | UNSTATED | Low | L3 | [SHARED-ASSUMPTION] |
| A-016 | Reader output feeds `slo_numbers(lines, doc, now)` unchanged | Hand-built lines in `test_slo_helper.py` match the parsed shape; each variant adds a test | STATED | Low | L2 | no |
| A-017 | Three bad cycles raise no alert today, so W8 adds a signal | `HEALTH_AGE_S`=900 and `setup.md:548` ("three missed 5-minute cycles") already trip exit 1 at the 5-min cadence; B alone says so | CONTRADICTED | Medium | L3 | [SHARED-ASSUMPTION] |

## Summary
- Total structural differences: 12
- Total content differences: 31
- Total contradictions: 25
- Total unique contributions: 22
- Total shared-assumption points: 17 (12 promoted: A-001, A-002, A-003, A-004, A-006, A-007, A-008, A-010, A-011, A-013, A-015, A-017)
- Highest-severity items: C-001, C-005, C-006, C-008, C-010, C-013, C-014, C-016, C-020, C-023, X-001, X-002, X-003, X-004, X-006, X-007, A-006
- Wrong references by variant: A, X-020 (shadowed `audit.read_tail`); B, X-021 (line 548 vs 554), X-022 (overclaim); C, X-019 (Q2 meaning), X-023 (line 1078); A and B, X-024 (exact-field-set test)
- Intra-variant contradictions: X-014 (A), X-015 (B), X-016, X-017, X-018 (C)

