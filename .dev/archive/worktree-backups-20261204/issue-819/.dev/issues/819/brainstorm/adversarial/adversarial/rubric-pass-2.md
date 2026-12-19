# Rubric pass 2 (reverse order: V3, V2, V1)

Independent evaluator. Source facts checked against `/home/coder/workspaces/worktrees/IronClaude/issue-819/src/superclaude/cli/issue_watch/{launch,cycle,record}.py`. Checked and found true: cycle.py 40-46 constants, 454-456 `launch_allowed`, 1117-1128 marker skip, 1536/1547 prompt helpers, 1634-1651 `status_report`; launch.py 49, 73, 76-85, 169, 361, 400-401; record.py 197, 227, 240, 281-298, 634-651; `SCHEMA_VERSION` = 2; `SKEW_TOLERANCE_S` = 300 (predicates.py). No hallucinated constants found in any variant.

## V3 (variant-3-haiku-qa.md)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all brief requirements | MET | Next-cycle choice, `retry_spent`/`retry_result`, reply table, FU-1 list, Q2 A/B/C, four named test cases, id-path prerequisite, doc changes |
| C2 edge cases/failures | MET | CrashBoundaryMatrix, InvalidEvidenceMatrix, "A crash after reservation but before process start deliberately loses the opportunity" |
| C3 dependencies/prereqs | MET | "FU-1 and the owner's Q2 answer are release gates"; "Id-path prerequisite" section |
| C4 success/completion criteria | MET | "Recover a lost launch reply with at most one automatic replay"; FU-1 ship/no-ship rules; NoFreshRelaunchProperty |
| C5 out of scope | MET | "Non-goals: repeated retries, a background service ... automatic reset, cross-host recovery" |
| K1 no factual errors | MET | "existing retry builder inserts `--retry-launch` before `--json`"; "`failed` ... requires `launches = 0`" both true |
| K2 feasible | MET | Reserve-before-dispatch under the existing store lock; schema transition stated explicitly |
| K3 terminology consistent | MET | `retry_spent`, "replay", "reserved" used consistently |
| K4 no contradictions | MET | "Keeping a definite replay failure in `unknown` is intentional"; the goal does not promise `claimed` or `failed` |
| K5 claims supported | MET | Rationale given for staying `unknown` and for reserve-first; evidence labels on each fact |
| S1 logical ordering | MET | Goal, FR, design, id-path, assumptions, tests, Q2, risks |
| S2 consistent hierarchy | MET | H2 sections with H3 subsections under Design direction |
| S3 separation of concerns | MET | Separate sections for requirements, design, prerequisite, assumptions, tests |
| S4 navigation aids | MET | FR-1 to FR-9 numbering; "the reply table below"; named tests |
| S5 spec conventions | MET | Goal/non-goals, FRs, change surface, test plan |
| L1 unambiguous | MET | "Set `retry_spent = true` and `retry_result = reserved` before dispatch" |
| L2 concrete | MET | Absolute file paths; named tests; closed reply table |
| L3 section purpose | MET | Each heading states its purpose |
| L4 terms defined on first use | NOT MET | FU-1, T-6, T-10, NG-5 used without definition (only the VERIFIED/UNVERIFIED labels are defined) |
| L5 actionable next steps | MET | Q2 answer lines "Q2 A"; FU-1 checks 1-5 each with a stop rule |
| R1 at least 3 risks with probability/impact | NOT MET | Risks is one prose paragraph; no probability or impact ratings |
| R2 mitigation per risk | NOT MET | Risks paragraph names trade-offs ("Reservation-before-call trades availability for safety") but gives no mitigation per risk |
| R3 failure modes and recovery | MET | Reply-handling table; "Legacy unknown entries remain inspection-only" |
| R4 external dependencies | MET | "A replay guarantee belongs to Orca, not the watcher's local lock" |
| R5 validation/monitoring | MET | FR-8 status; FU-1 live checks; test plan |
| E1 collection boundaries | MET | "only one replay may run per cycle"; "deterministic issue order within existing call and candidate budgets"; legacy entries without evidence |
| E2 state-variable interactions | MET | "Do not reuse `attempts` ... or increase `launches`" |
| E3 guard-condition gaps | MET | FR-5 guards; InvalidEvidenceMatrix |
| E4 counter semantics | MET | "Keep `launches = 1`, the original `consumed_at`"; day-cap unchanged |
| E5 interaction effects | MET | Crash plus reservation, migration plus exact-key validation, marker-first plus spent retry |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk 3/5, Invariant 5/5. **Total 27/30.**

## V2 (variant-2-sonnet-refactorer.md)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all brief requirements | MET | Section 3.1 where, 3.2 memory, 3.3 reply table, section 5 assumptions, section 6 tests, section 7 Q2, section 4 id-path |
| C2 edge cases/failures | MET | FR-9 no id; FR-10 budget; `test_retry_mark_saved_before_call` crash test; the 3.5 `failed` conflict |
| C3 dependencies/prereqs | MET | Section 4 "the path fix ships first, as its own change"; "FU-1 gates the whole build" |
| C4 success/completion criteria | MET | Goal "at most one session exists and the entry ends `claimed`, or is reported"; gate test in section 4 |
| C5 out of scope | MET | Section 1 Non-goals list |
| K1 no factual errors | MET | `record.py:227` rejects `failed` with `launches` 1 (true); `cycle.py:1346`, `launch.py:73`, `launch.py:400-401` (true); "300 s" matches `SKEW_TOLERANCE_S` |
| K2 feasible | MET | Reuse `last_reason` with a `retry_spent` field as fallback; one new T-14 row |
| K3 terminology | MET | "mark", "spent", "replay" are stable |
| K4 no contradictions | MET | The 3.5 `abandoned` ending is consistent with FR-8 |
| K5 claims supported | MET | 3.5 explains the `launches` invariant; the section 5 table gives a live step and a fallback |
| S1 ordering | MET | Goal, FR, design, prerequisite, assumptions, tests, Q2, risks |
| S2 hierarchy | MET | Numbered sections 1-8 with 3.x subsections |
| S3 separation | MET | Distinct sections for each concern |
| S4 navigation | MET | "section 3.5", "FR-2", numbered sections |
| S5 conventions | MET | FR list, design direction, test plan, risks |
| L1 unambiguous | NOT MET | 3.2 leaves the memory mechanism open: "text cut off in my read ... If it turned out to be too loose ... the fallback is a new `retry_spent: bool`" |
| L2 concrete | MET | Named tests; `last_reason` values; "pending_at minus 300 s" |
| L3 section purpose | MET | Each section states its purpose |
| L4 terms defined on first use | NOT MET | FU-1, T-10, NG-5, C20 undefined |
| L5 actionable | MET | `Q2: A` / `B` / `C` answer line; fallbacks per assumption |
| R1 at least 3 risks with probability/impact | NOT MET | Only the first is rated ("Biggest risk"); the other five carry no probability or impact |
| R2 mitigation per risk | MET | Each risk has a response: FU-1 gate, ship the path fix first plus the `detail` guard, named constants plus a test, `abandoned` default, "accepted", owner chat |
| R3 failure modes and recovery | MET | Section 3.3 table; section 5 fallback column |
| R4 external dependencies | MET | Assumptions b and c about Orca; "cancel W11" fallback |
| R5 validation/monitoring | MET | Section 6 tests; status "retry spent" row |
| E1 collection boundaries | MET | "at most one per cycle"; no id; no prompt or cwd |
| E2 state interactions | MET | `last_reason` carries the spent mark; T-14 interacts with T-10 |
| E3 guard-condition gaps | MET | Guard `last_reason == "launch_unknown"` and `detail` not `no_operation_id` |
| E4 counter semantics | MET | "`launches` stays 1"; the `failed` plus `launches` 1 invariant |
| E5 interaction effects | MET | A wrong id path would fire a retry on every launch (section 4) |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 3/5, Risk 4/5, Invariant 5/5. **Total 27/30.**

## V1 (variant-1-opus-architect.md)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all brief requirements | MET | Sections 3.1-3.4, section 4 prerequisite, section 5 U1-U8, section 6 four required cases, section 7 Q2, doc changes |
| C2 edge cases/failures | MET | FR-1 nine-part guard; `test_retry_write_ahead_crash`; id mismatch; spawn error spends the retry |
| C3 dependencies/prereqs | MET | Section 4 "path fix ... lands before or in the same change"; gate constant `AUTO_RETRY_ALLOWED = False` |
| C4 success/completion criteria | MET | Goal; FR-10 "Gate closed means today's behaviour"; U-table pass/fail |
| C5 out of scope | MET | Non-goals: "No second retry, no loop ... No new config key" |
| K1 no factual errors | MET | `cycle.py:40-43`, `454-456`, `1117-1128`, `1634-1651`; `record.py:227-228`, `284-298`; `launch.py:49-62`, `361-373`; `SCHEMA_VERSION` 3 follows from the current 2 |
| K2 feasible | MET | New `retry_at` field plus a migration step in the existing `MIGRATIONS` chain; reuses the `_launch` guards |
| K3 terminology | MET | `retry_at`, "spent", T-14/T-15 stable |
| K4 no contradictions | MET | `failed` is avoided throughout; `retry_failed` goes to `abandoned` |
| K5 claims supported | MET | The next-cycle rationale cites the 120/240 s budget and the marker read |
| S1 ordering | MET | Goal, FR, design, prerequisite, assumptions, tests, Q2, risks |
| S2 hierarchy | MET | Numbered sections with 3.1-3.4 |
| S3 separation | MET | Per-file change list separate from the FRs |
| S4 navigation | MET | FR-1 to FR-10, T-14/T-15, "section 3.3" cross-references |
| S5 conventions | MET | Requirements, design, risks, owner question |
| L1 unambiguous | MET | `RETRY_SETTLE` = 10 min, `RETRY_MAX_AGE` = 24 h, `retry_at` null or time |
| L2 concrete | MET | Line-cited changes, closed reason strings, named tests |
| L3 section purpose | MET | Each section has a stated purpose |
| L4 terms defined on first use | NOT MET | FU-1, T-10, T-4, NG-5, C20 not defined where first used |
| L5 actionable | MET | "`Q2: A, full original argv plus --retry-launch.`"; unfavourable-answer column |
| R1 at least 3 risks with probability/impact | MET | "Second session (high)", "Partial path fix (high)", "Approval withdrawn (medium)" |
| R2 mitigation per risk | MET | "Mitigation: gate constant, marker-first, settle wait, one retry, write-ahead record" and the others |
| R3 failure modes and recovery | MET | Section 3.3 table; U-table "If unfavourable" column |
| R4 external dependencies | MET | U1-U8 on Orca behaviour; U8 host check |
| R5 validation/monitoring | MET | Section 6 tests; FR-8 status; FR-9 audit line |
| E1 collection boundaries | MET | Null id; `MAX_LAUNCH_RETRIES = 1`; kept prompt missing |
| E2 state interactions | MET | `retry_at` vs `launches` vs the `failed` validate rule; T-10 and T-13 after a spent retry |
| E3 guard-condition gaps | MET | FR-1 guards; `retry_due` returns the reason it is not due |
| E4 counter semantics | MET | FR-4 "changes neither `consumed_at` nor `launches`" |
| E5 interaction effects | MET | Partial path fix turns every success into a retry candidate; gate False equals today's behaviour |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk 5/5, Invariant 5/5. **Total 29/30.**

## Summary

| Variant | Total |
|---|---|
| V3 | 27/30 |
| V2 | 27/30 |
| V1 | 29/30 |
