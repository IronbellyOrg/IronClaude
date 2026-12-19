# Rubric pass 1: W11 spec variants (issue 819)

Evaluator order: V1, V2, V3. Source brief: `/home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/issues/819/brainstorm/seed-brief.md`. Citations in V1 and V2 were checked against `src/superclaude/cli/issue_watch/{launch,cycle,record}.py` and `docs/designs/issue-watcher.md` (NG-5 line 76, C20 line 107, FU-8 line 881, Q2 line 887, AC-9 line 903: all as V1 states). Source checks that drove verdicts: `Entry` has no `detail` field (`record.py:73-90`), so a stored entry only carries `last_reason="launch_unknown"`; `_hit` applies the five-minute skew; `record.py:227` rejects `failed` with `launches` 1; `LEASE` is 60 minutes; `record.SCHEMA_VERSION` is 2.

## V1 (variant-1-opus-architect.md)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all explicit requirements | MET | S3.1 where, S3.2 record memory (`retry_at`, T-14/T-15), S3.3 reply table, S5 unverified list with FU-1 steps, S7 Q2 with answer lines and recommendation, S6 four required test cases, S3.4 doc changes (NG-5, AC-9, FR-015/C20, runbook 11.4, FU-8) |
| C2 edge cases and failure scenarios | MET | FR-2 "A crash after that save never yields a second retry"; null id excluded; `retry_spawn_error`; `retry_id_mismatch`; approval withdrawn (S8) |
| C3 dependencies and prerequisites | MET | S4 "Prerequisite: the operation-id path mismatch"; FU-1 and Q2 gates; schema 3 migration |
| C4 success/completion criteria | MET | S1 Goal "the entry leaves `unknown` without a person, or is reported"; FR-5; S4 "a test proves that a recorded real success reply maps to `launched`" |
| C5 out of scope | MET | S1 Non-goals: "No second retry, no loop...", "No new config key", "Not deciding Q2" |
| K1 no factual errors | MET | Line cites verified: `cycle.py:40-43`, `454-456`, `1117-1128`, `launch.py:76-82`, `record.py:227-228`; design lines 76, 887, 903, 881 all match |
| K2 feasible | MET | Next-cycle retry at the existing marker-miss branch; `retry_at` field plus registered migration step fits `migrate` chain |
| K3 terminology consistent | MET | "spent", `retry_at`, `abandoned` vs `failed` used the same way throughout |
| K4 no contradictions | MET | FR-5 (no path to T-4) agrees with S3.3 (`abandoned`, not `failed`) |
| K5 claims supported | MET | S3.1 "Reasons (all VERIFIED unless marked)"; S3.3 "`failed` is the doorway to T-4... `validate` already rejects `failed` with `launches` 1" |
| S1 logical ordering | MET | Goal, FR, design, prerequisite, assumptions, tests, Q2, risks |
| S2 consistent hierarchy | MET | Numbered `##` sections with `###` 3.1-3.4 |
| S3 separation of concerns | MET | Separate sections for requirements, design, prerequisite, assumptions, tests |
| S4 navigation aids | MET | FR-1..FR-10, T-14/T-15, U1..U8, "(section 7)", "(section 3.3)" cross-references |
| S5 spec conventions | MET | Goal/non-goals, FRs, transitions table, test plan, risks |
| L1 unambiguous | MET | Closed reason set; exact constants (`RETRY_SETTLE` 10 min, `RETRY_MAX_AGE` 24 h) |
| L2 concrete | MET | Named functions `record.mark_retry_started`, `retry_due`, `retry_outcome_of`; named test cases |
| L3 section purpose | MET | Each section opens with its role (e.g. "Prerequisite", "Owner question Q2") |
| L4 terms defined | MET | Evidence labels defined in the header; T-14/T-15 defined in table; C20 glossed in Q2 |
| L5 actionable next steps | MET | Q2 answer lines "Q2: A, full original argv..."; "path fix ... should ship first"; per-U fallback |
| R1 3+ risks with prob/impact | MET | S8 "Second session (high)", "Partial path fix (high)", "Approval withdrawn (medium)", low items |
| R2 mitigation per risk | MET | S8 gives a mitigation line for each (gate constant, marker-first, revalidation, ship as one unit) |
| R3 failure modes and recovery | MET | S3.3 table; FR-8 status: "inspect in Orca, then `reset N --forfeit-guarantee` only after confirming no session runs" |
| R4 external dependency failure | MET | S5 U1-U8 each with "If the answer is unfavourable" (e.g. U1 "W11 is not built; gate stays False") |
| R5 validation/monitoring | MET | FR-8 `status` states, FR-9 audit decision line per retry, S6 tests, live U1-U7 |
| E1 collection boundaries | NOT MET | Null id and single-entry handled, but no rule for several `unknown` entries in one cycle or a maximum per cycle |
| E2 state-variable interactions | MET | FR-4 "changes neither `consumed_at` nor `launches`"; `retry_at` vs `launches` {0,1} validation; lease on success |
| E3 guard-condition gaps | MET | FR-1 ten-part eligibility; FR-7 deadline "without spending the retry" |
| E4 count/off-by-one semantics | MET | FR-2 write-ahead before call; "spawn error spends the retry" test; no day-cap charge |
| E5 interaction effects | MET | S4 partial path fix makes every success a retry candidate; marker-first vs settle wait |

Subtotals: Completeness 5/5; Correctness 5/5; Structure 5/5; Clarity 5/5; Risk 5/5; Invariant 4/5. **Total V1: 29/30.**

## V2 (variant-2-sonnet-refactorer.md)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all explicit requirements | MET | S3.1-3.3 where/record/replies, S5 assumptions table, S7 Q2 with A/B/C, S6 named test cases covering the four brief cases, S3.4 doc edits |
| C2 edge cases and failure scenarios | MET | FR-9 no id; FR-4 crash after save; FR-10 budget; S3.5 `failed` ending |
| C3 dependencies and prerequisites | MET | S4 "Id-path prerequisite" with 3 steps; FU-1 gate (S8 "FU-1 gates the whole build") |
| C4 success/completion criteria | MET | S1 Goal "at most one session exists and the entry ends `claimed`, or is reported"; S4 gate "a test that a recorded success reply gives `launched`" |
| C5 out of scope | MET | S1 Non-goals: "No loop", "no new files, daemon or config key", "Q2 is not decided here" |
| K1 no factual errors | MET | Cites verified: `launch.py:169-182`, `79-82`, `400-401`, `record.py:227`, `cycle.py:1634-1651`; 300 s marker skew matches `_hit` |
| K2 feasible | NOT MET | S4 guard "requires `last_reason == "launch_unknown"` and `detail` in (`timeout`, `op_unknown`)": `detail` is not stored on `Entry`, so the guard cannot be evaluated from the store without a new field, which contradicts the "no schema bump" choice in S3.2 |
| K3 terminology consistent | MET | "spent-retry mark", `retry_unknown`, `retry_refused_unknown` used coherently |
| K4 no contradictions | MET | FR-8 `failed` ending resolved by S3.5 to `abandoned` |
| K5 claims supported | MET | S3.5 "VERIFIED conflict: `record.py:227` rejects a `failed` entry with `launches` 1"; S3.1 reasons |
| S1 logical ordering | MET | Goal, FR, design, prerequisite, assumptions, tests, Q2, risks |
| S2 consistent hierarchy | MET | Numbered sections with 3.1-3.5 |
| S3 separation of concerns | MET | Distinct sections |
| S4 navigation aids | MET | FR-1..FR-12; "see 3.5"; "(section 5, step c)" |
| S5 spec conventions | MET | Goal/non-goals/FR/design/tests/risks |
| L1 unambiguous | NOT MET | S3.2 leaves the record design conditional: "Check before building: `record.py` says `last_reason` 'is checked as a ...' (line 240, text cut off in my read)... fallback is a new `retry_spent: bool`" |
| L2 concrete | MET | Named functions and tests; "`mark_retry_started`", "T-14", 300 s |
| L3 section purpose | MET | Each section titled with a clear role |
| L4 terms defined | MET | Labels defined at top; `mark` is explained as `last_reason` in 3.2 |
| L5 actionable next steps | MET | Q2 answer line "`Q2: A` or `Q2: B` or `Q2: C`"; fix-first sequence in S4 |
| R1 3+ risks with prob/impact | MET | S8 "Biggest risk" (second session), wrong id path "would fire a retry on every launch", `failed` conflicts with `launches` invariant |
| R2 mitigation per risk | MET | S8 gives "Mitigated by shipping the path fix first and the `detail` guard", "schema bump is the fallback", "safe default is `abandoned`" |
| R3 failure modes and recovery | MET | S3.3 reply table; FR-7 reported, exit 7; manual `reset N --forfeit-guarantee` path kept |
| R4 external dependency failure | MET | S5 "Fallback if unfavourable" column (e.g. b: "If a second session appears, cancel W11") |
| R5 validation/monitoring | MET | FR-11 `status` spent branch; S6 tests incl. `test_status_spent_retry_prints_no_argv` |
| E1 collection boundaries | MET | S3.4 "for each eligible `unknown` entry, at most one per cycle"; FR-9 no id; FR-5 spent never again |
| E2 state-variable interactions | MET | S3.5 `failed` needs `launches` 0 which "hands back a day-cap slot"; non-goal "`launches` stays 1" |
| E3 guard-condition gaps | MET | FR-1 conditions, FR-2 marker-first, FR-10 budget, id-path `detail` guard |
| E4 count/off-by-one semantics | MET | FR-4/5 spent mark saved before call; marker skew "pending_at minus 300 s" |
| E5 interaction effects | MET | S4 wrong id-path fix would fire retry on every launch; T-14 vs T-10 |

Subtotals: Completeness 5/5; Correctness 4/5; Structure 5/5; Clarity 4/5; Risk 5/5; Invariant 5/5. **Total V2: 28/30.**

## V3 (variant-3-haiku-qa.md)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all explicit requirements | MET | FR-1..FR-9, "Next cycle, not the launch cycle", "Durable memory", "Reply handling" table, FU-1 checks 1-5, Test plan with LostReplyThenReplaySuccess / RetryReplyAlsoLost / UnknownOrExpiredId / FirstLaunchActuallySucceeded, Q2 with A/B/C, doc edits listed |
| C2 edge cases and failure scenarios | MET | "CrashBoundaryMatrix", "InvalidEvidenceMatrix", FR-9 legacy entries inspection-only, FR-2 unreadable marker defers |
| C3 dependencies and prerequisites | MET | "Id-path prerequisite"; "FU-1 and the owner's Q2 answer are release gates" |
| C4 success/completion criteria | MET | Goal paragraph (marker proves claim; blocked visible entry otherwise); test "NoFreshRelaunchProperty" |
| C5 out of scope | MET | "Non-goals: repeated retries, a background service, new approval mechanisms, ... automatic reset, cross-host recovery, and retries of orphaned pending entries" |
| K1 no factual errors | MET | "the existing `failed` state allows another examination after backoff and requires `launches = 0`" and "status currently offers retry argv for unknown entries without a spent-retry check" both match source |
| K2 feasible | MET | Reservation before dispatch under the store lock; schema transition with migration |
| K3 terminology consistent | MET | "reserved", "spent", "unresolved" used consistently |
| K4 no contradictions | MET | Keeping failure in `unknown` is argued consistently with the store invariant |
| K5 claims supported | MET | "Keeping a definite replay failure in `unknown` is intentional: ..." with reasons; "Do not reuse `attempts`, which belongs to pre-launch failures" |
| S1 logical ordering | MET | Goal, FR, design, prerequisite, assumptions, tests, Q2, risks |
| S2 consistent hierarchy | MET | `##` sections with `###` design sub-sections, bold FR labels |
| S3 separation of concerns | MET | Distinct sections |
| S4 navigation aids | MET | FR-1..FR-9, labelled evidence tags; no section numbers but IDs and "reply table below" |
| S5 spec conventions | MET | Goal/non-goals, FRs, design, tests, Q2, risks |
| L1 unambiguous | MET | Required behaviours stated as rules ("Never manufacture an id", "A failed reservation save starts no process") |
| L2 concrete | NOT MET | No constants or transition ids: "`retry_result` (closed set)" unspecified; "within existing call and candidate budgets"; no settle wait, age limit, or named functions |
| L3 section purpose | MET | Each heading states its role |
| L4 terms defined | MET | "VERIFIED (repo read)" / "UNVERIFIED (FU-1)" defined; "reserved" defined in Durable memory |
| L5 actionable next steps | MET | Q2 "Answer: 'Q2 A'"; FU-1 each item with "If ..., do not ship / keep unknown" |
| R1 3+ risks with prob/impact | NOT MET | Risks is one paragraph with no ranking, probability or impact per risk |
| R2 mitigation per risk | NOT MET | Only "Reservation-before-call trades availability for safety" and "Keep unresolved entries visible"; host change, store rollback, manual operator retry have no mitigation |
| R3 failure modes and recovery | MET | Reply table; "Observable exhaustion"; FU-1 fallbacks ("retain unknown/manual inspection") |
| R4 external dependency failure | MET | FU-1 checks 1-5 each with unfavourable outcome ("If either duplicates, do not ship automatic replay") |
| R5 validation/monitoring | MET | FR-8 status states; test plan "StoreAndStatusRegression" |
| E1 collection boundaries | MET | "Process recovery entries in deterministic issue order ... only one replay may run per cycle"; "retained unknown entries even if ordinary discovery no longer returns them" |
| E2 state-variable interactions | MET | "Keep `launches = 1`, the original `consumed_at`"; "Do not reuse `attempts`" |
| E3 guard-condition gaps | MET | FR-5 kill switch, identity, origin, directory, approval; "InvalidEvidenceMatrix" |
| E4 count/off-by-one semantics | MET | FR-3 persist before dispatch; "CrashBoundaryMatrix"; "boundary timing preserves 240 seconds" |
| E5 interaction effects | MET | Id-path prerequisite ("normal successful launches could all become unknown and trigger needless replays"); reservation vs crash |

Subtotals: Completeness 5/5; Correctness 5/5; Structure 5/5; Clarity 4/5; Risk 3/5; Invariant 5/5. **Total V3: 27/30.**

## Summary

| Variant | Completeness | Correctness | Structure | Clarity | Risk | Invariant | Total |
|---|---|---|---|---|---|---|---|
| V1 | 5 | 5 | 5 | 5 | 5 | 4 | 29/30 |
| V2 | 5 | 4 | 5 | 4 | 5 | 5 | 28/30 |
| V3 | 5 | 5 | 5 | 4 | 3 | 5 | 27/30 |
