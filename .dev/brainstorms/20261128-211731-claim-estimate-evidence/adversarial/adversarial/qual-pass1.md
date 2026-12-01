# Qualitative scoring, evaluation pass 1 (input order A, B, C; orchestrator)

Each row: criterion, verdict (1 = MET, 0 = NOT MET), evidence (section or quote). Evaluated on the three original variants before any debate merge.

## Variant A

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all explicit requirements | 1 | Sections 2 (dataset, FR-6 table), 3-6 (proposal), 7 (back-test), 8 (interactions) cover the five success criteria |
| C2 edge cases and failures | 1 | "No merged pull request means excluded with a reason, never dropped silently"; FR-7 thin class |
| C3 dependencies | 1 | Section 8 table: #774, #772, #773, #891, #898, #899, #572, #918, #923, #930, #602, #611 |
| C4 success criteria | 1 | 28 testable requirements FR-1..FR-28 |
| C5 out of scope | 1 | Section 1 "Non-goals: building before Clay agrees; any live Jev call ..." |
| K1 no factual errors | 1 | `refs/claim.md:72`, `templates/issue-summary.md:9`, `test_issue_protocol.py:895-901` all match the code |
| K2 feasible | 1 | Wave 5 step 3 label keeps the pinned order test passing |
| K3 consistent terms | 1 | "Launch level rule", "class key", "floor" used the same way throughout |
| K4 no contradictions | 1 | None found; the estimator row and D-5 agree |
| K5 supported claims | 1 | Cites F1-F9 of the research and file lines |
| S1 ordering | 1 | Overview, dataset, method, definitions, anchoring, launch, back-test |
| S2 hierarchy | 1 | Ten H2 sections, flat |
| S3 separation | 1 | Five-part model P1-P5 with a "Changes when" column |
| S4 navigation | 1 | FR numbers, D-1..D-11, F-numbers |
| S5 conventions | 1 | Requirements and decisions sections |
| L1 unambiguous | 1 | Rules stated as regexes and exact lines |
| L2 concrete | 1 | `^- Effort estimate: [0-9]+(\.[0-9]+)? hours$` |
| L3 one purpose per section | 1 | Each H2 has one subject |
| L4 terms defined | 1 | P1-P5, class key, adapter defined at first use |
| L5 actionable | 1 | D-1..D-11 questions for Clay |
| R1 three risks with probability and impact | 0 | Five risks listed, no probability or impact |
| R2 mitigation for each | 0 | Only the cross-repository risk points to FR-9 |
| R3 failure modes and recovery | 1 | Thin class falls back to the breakdown total |
| R4 external dependencies | 1 | "Old transcripts and Orca history may be gone (UNVERIFIED)" |
| R5 monitoring | 1 | FR-2 inclusion counts, FR-24 refusal to run, FR-25 leakage test |
| E1 collection boundaries | 1 | FR-7 n one below the floor; unmapped path listed |
| E2 state across boundaries | 1 | FR-4 union of overlapping sessions; FR-5 adapters |
| E3 guard conditions | 1 | FR-24 refuses to run without a frozen sample |
| E4 count divergence | 1 | FR-7 floor boundary; FR-20 pinned tests unchanged until the cutoff step |
| E5 interaction effects | 1 | "keeping '16' while changing the basis changes the rule" |
| **Total** | **28** | Completeness 5, Correctness 5, Structure 5, Clarity 5, Risk 3, Invariant 5 |

## Variant B

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | 1 | Root causes, dataset, method, back-test, requirements; risks list the conflicting issues |
| C2 | 1 | RC5 and FR-4 flag rows that break the single-agent or re-claim assumptions |
| C3 | 1 | "Merge order: #774, then #721, then #773 and #891" |
| C4 | 1 | FR-1..FR-22 and an acceptance rule fixed before the first run |
| C5 | 1 | Non-goals: no live Jev call, no external benchmark, no Monte Carlo |
| K1 | 1 | Its own data was re-counted by its advocate; cites `.dev/issues/721/issue-summary.md:29` correctly |
| K2 | 1 | E-A and E-B both buildable |
| K3 | 1 | "claim-to-close", "active time" used consistently |
| K4 | 1 | None found inside the variant |
| K5 | 1 | Counts per claim (#390, #512, #571, #638, #826) |
| S1 | 1 | Root causes before remedies |
| S2 | 1 | Ten H2 sections |
| S3 | 1 | Separate dataset, method, definitions, anchoring, launch sections |
| S4 | 1 | RC1-RC5, FR numbers, D1-D13, cross-references "Removed by FR-9" |
| S5 | 1 | Requirements and decisions sections |
| L1 | 1 | Rules stated with regexes and thresholds as decisions |
| L2 | 1 | Piece format `piece: <id> \| <kind> \| <number> hours \| <text>` |
| L3 | 1 | One subject per section |
| L4 | 1 | Class key, T, E-A, E-B defined where used |
| L5 | 1 | D1-D13 |
| R1 | 0 | Six risks, no probability or impact |
| R2 | 0 | Risks listed without mitigations ("Circular classes", "Feedback") |
| R3 | 1 | "If no arm passes, the breakdown and the class line ship, but the launch rule stays" |
| R4 | 1 | "Transcripts here start 2026-11-16; other hosts may have none" |
| R5 | 1 | `threshold-sensitive` flag; FR-4 row flags |
| E1 | 1 | n < 10 prints `thin evidence`; no claim comment falls back to first commit or exclusion |
| E2 | 1 | Parallel sessions: summed agent-hours and union |
| E3 | 1 | FR-3 thresholds pre-registered; FR-19 sample frozen |
| E4 | 1 | n >= 10 floor; features on both sides of 16 hours |
| E5 | 1 | "Feedback: plan-only launches stretch elapsed time" |
| **Total** | **28** | Completeness 5, Correctness 5, Structure 5, Clarity 5, Risk 3, Invariant 5 |

## Variant C

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | 1 | Data contract, estimate method, back-test, dependent issues all present |
| C2 | 1 | Rejection ledger, missing-transcript and refresh-failure handling |
| C3 | 1 | #774, #721, #773, #891, #899, #572, #918, #930, #923 named |
| C4 | 1 | FR-1..FR-10 |
| C5 | 1 | Non-goals paragraph |
| K1 | 0 | "#930 consumes explicit launch/return state ... never hours" is attributed to the seed; the story file says #930 uses the plan task count |
| K2 | 0 | `Effort estimate: unavailable hours` sends bugs to `worktree` (`refs/claim.md:82`); a project-relative `.dev/estimation/` table is absent in other projects |
| K3 | 1 | Terms consistent |
| K4 | 0 | FR-6 rejects malformed numbers and unsupported values, while the contract prints `unavailable hours` |
| K5 | 1 | Contract fields and rules justified |
| S1 | 1 | Contract before method before policy |
| S2 | 1 | Ten H2 sections |
| S3 | 1 | Data contract separated from script-readable contract |
| S4 | 0 | Few cross-references; decisions have no IDs |
| S5 | 1 | Requirements and risks sections |
| L1 | 1 | Rules stated as tests |
| L2 | 0 | Method and policy sections rely on "approved" or "owner-approved" without concrete values |
| L3 | 1 | One subject per section |
| L4 | 1 | Fields defined in the table |
| L5 | 1 | Final paragraph lists the decisions, though without IDs |
| R1 | 0 | No probability or impact |
| R2 | 0 | No mitigation per risk |
| R3 | 1 | Failure preserves the previous snapshot; missing transcripts stay null |
| R4 | 1 | Retention and issue-to-session linkage marked UNVERIFIED |
| R5 | 1 | Coverage warnings and snapshot validation |
| E1 | 1 | "Empty groups have zero samples and null statistics" |
| E2 | 1 | Concurrent refresh must revalidate the pointer; union of overlapping intervals |
| E3 | 1 | Unknown schema versions fail validation; rejects ledger |
| E4 | 1 | FR-7 tests below, at and above 16 hours |
| E5 | 1 | "A refreshed estimate never restarts an agent or escalates its recorded level" |
| **Total** | **23** | Completeness 5, Correctness 2, Structure 4, Clarity 4, Risk 3, Invariant 5 |
