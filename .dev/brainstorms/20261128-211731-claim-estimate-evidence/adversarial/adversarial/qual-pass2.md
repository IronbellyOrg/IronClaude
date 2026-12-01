# Qualitative evaluation, pass 2 (reverse order: C, B, A)

Protocol: Claim-Evidence-Verdict, 30 binary criteria, no partial credit. Source: `seed-brief.md`. Citations spot-checked read-only against `src/superclaude/skills/sc-issue-protocol/` (refs/claim.md, refs/create.md, refs/tiers.md, refs/chains.md, SKILL.md, templates/*), plus the two worker files `src/superclaude/agents/issue-worker-t1.md` and `-t2.md`, `tests/skills/test_issue_protocol.py` and `.dev/issues/*/issue-summary.md` that the variants cite. No debate file was read.

Constraint coverage used for C1 (seed-brief Constraints): evidence first with approval stop; active time not wall clock; script-readable hours line; no hardcoded `src/superclaude/` paths, edit `src/` then `make sync-dev`, never stage `.claude/` or `.dev/issues/`; PR target fork only, never merge; Jev permission per run and #602 vocabulary.

## Variant C

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 Covers all explicit requirements | NOT MET | No text covers "no hardcoded src/superclaude/ paths, edit src then make sync-dev, never stage .claude/ or .dev/issues/" or "PR target is the fork only; never merge" |
| C2 Edge cases and failure scenarios | MET | Data contract: "Missing complexity preserves the record..."; "Missing transcripts leave active hours null"; "Invalid JSON, impossible ordering... enter the rejection ledger"; "Reopened issues remain one record" |
| C3 Dependencies and prerequisites | MET | Launch rule section: "Leave 16 hours unchanged until #772 defines Full"; "Respect shared-file merge order #774, #721, then #773 and #891"; FR-1 approval gate |
| C4 Success or completion criteria | MET | Requirements list FR-1 to FR-10, each a testable fixture outcome; FR-9 "missing thresholds prohibit success" |
| C5 Explicit out of scope | MET | Overview: "Non-goals: a prediction service, external benchmark hours, calibrated confidence scores, live experimental decision services, GitHub writes by the collector..." |
| K1 No factual errors | MET | Spot-checked: summary lines match templates/issue-summary.md:7-9; launch order (unreadable first, then bug, then 16 h) matches refs/claim.md:82; pipeline_level and launch_status exist at SKILL.md:124 and :131; stored-level precedence matches refs/claim.md:147 |
| K2 Feasible approach | MET | "Missing/unusable approved snapshots produce unavailable evidence and conservative default routing"; "Effort estimate: unavailable hours" reuses the existing unreadable-hours fallback of refs/claim.md:82 |
| K3 Consistent terminology | NOT MET | completion_reason row sends other closures to "the exclusion ledger", invalid data goes to "the rejection ledger", and only rejects.jsonl is defined; Jev is "live experimental decision services" then "Experimental probability services" |
| K4 No internal contradictions | MET | Hours-coupled rubric is held open rather than contradicted: "removing that coupling requires explicit owner approval. Preserve its current meanings until then and flag conflicts" |
| K5 Claims supported | MET | Rules carry rationale ("instead of inventing zero", "to avoid double-counting concurrent workers"); unconfirmed facts marked UNVERIFIED (sample minimum, thresholds, retention, linkage) |
| S1 Logical ordering | NOT MET | Clock start and end and active-time reconstruction, prerequisites of the Data contract fields start_at, end_at and active_hours, appear only later in "Back-test and operations" |
| S2 Consistent hierarchy depth | MET | Flat set of ## sections with tables and lists, no uneven nesting |
| S3 Separation of concerns | NOT MET | "Back-test and operations" mixes back-test freezing, clock definition, active-time reconstruction, refresh and pointer publication, and claim display |
| S4 Navigation aids | NOT MET | Sections unnumbered; FR-1 to FR-10 are never referenced from the body; owner decisions are unnumbered prose |
| S5 Requirements-spec conventions | MET | Status line, overview and non-goals, data contract table, numbered FR-1 to FR-10, risks and open decisions |
| L1 Unambiguous language | NOT MET | Script-readable contract: "Cover implementation, verification and integration/review where applicable"; "Bound retries in the approved operations policy" names no bound |
| L2 Concrete | MET | Data contract table names every field, type and enum (start_kind work_event, claim_proxy, launch_proxy; active_coverage complete, partial, unavailable) |
| L3 One purpose per section | NOT MET | "Back-test and operations" carries five purposes (see S3) |
| L4 Terms defined on first use | NOT MET | "Wave 5", "Full" (#772) and "Clay" (first used in the Overview; owner role only in the last heading) are never defined |
| L5 Actionable next steps or decisions | MET | "Risks and open decisions for the owner (Clay)": approve scope, clock endpoints, idle thresholds; freeze sample minimum and acceptance thresholds; decide thin-median routing |
| R1 Three risks with probability and impact | NOT MET | "Sparse samples, incomplete transcripts, selection bias and shared PRs undermine precision" gives no probability or impact rating for any risk |
| R2 Mitigation per risk | NOT MET | Selection bias is named as a risk and has no mitigation anywhere in the text |
| R3 Failure modes and recovery | MET | "exhaustion aborts publication"; "Failures preserve the previous pointer; concurrent refreshes must revalidate instead of overwriting"; FR-8 |
| R4 External dependencies and failures | MET | "Refresh from captured GitHub and local evidence using read-only, repository-explicit acquisition. Paginate fully and detect caps"; "Missing transcripts produce coverage warnings" |
| R5 Monitoring or detection | MET | "Claims show snapshot age and warnings"; "Every rejection is counted; truncated enumeration cannot be published as complete" |
| E1 Collection boundaries | MET | "Empty groups have zero samples and null statistics"; "With no observations, print unavailable"; "Paginate fully and detect caps" |
| E2 State across component boundaries | MET | "A refreshed estimate never restarts an agent or escalates its recorded level"; claims "pin it for the entire run"; FR-10 reclaim fixtures |
| E3 Guard-condition gaps | MET | "Unknown schema versions fail validation"; "Unknown evidence must not grant implementation permission"; FR-2 rejection fixtures |
| E4 Count divergence | MET | "Test below, at and above the boundary"; FR-7 "below, at and above 16 hours" |
| E5 Interaction effects | MET | "Union overlapping issue intervals to avoid double-counting concurrent workers"; "the reference-class total need not equal independently measured pieces" |

Subtotals, Variant C: Completeness 4/5; Correctness 4/5; Structure 2/5; Clarity 2/5; Risk coverage 3/5; Invariant and edge-case coverage 5/5. **Total 20/30.**

## Variant B

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 Covers all explicit requirements | NOT MET | Nothing covers "edit src, then make sync-dev; never stage .claude/ or .dev/issues/" or "PR target is the fork only; never merge" (FR-12 covers only the src path rule) |
| C2 Edge cases and failure scenarios | MET | "A re-claim edits the comment in place... record updatedAt and flag any difference"; "Close can lag the work: #346 and #394 closed two seconds apart"; "otherwise the issue is excluded" |
| C3 Dependencies and prerequisites | MET | Launch rule: "edited after #772 defines Full. Merge order: #774, then #721, then #773 and #891"; FR-8 "Nothing under src/ changes before Clay approves" |
| C4 Success or completion criteria | MET | FR-1 to FR-22; Back-test "Acceptance, fixed before the first run" with margin M, bias and launch-agreement conditions |
| C5 Explicit out of scope | MET | Overview: "Non-goals: no live Jev call (#611, #602); no external benchmark...; no Monte Carlo...; no change to explicit --pipeline precedence" |
| K1 No factual errors | MET | Spot-checked: templates/issue-summary.md:9, templates/claim-comment.md:10, refs/claim.md:93 (re-claim PATCH), test_issue_protocol.py:908-915, worker t1 and t2 line 21 job titles, issue-feature-complex.md:66, .dev/issues/721/issue-summary.md:29 all match |
| K2 Feasible approach | MET | Back-test adds a measure that "needs no transcripts" (estimate above claim-to-close wall clock, all 51 issues), so evaluation survives thin transcript coverage |
| K3 Consistent terminology | MET | Inside view, outside view, arms 0 to 3, rules E-A and E-B, T and class key are defined once and reused unchanged in FR-3, FR-10, FR-21 |
| K4 No internal contradictions | MET | Thin rule agrees everywhere: "n < 10 prints thin evidence" (dataset section, FR-6) and "E-B uses the class median when n ≥ 10" |
| K5 Claims supported | MET | Root causes carry counts and line citations; RC2 bounds its own claim: "That is consistent with anchoring, not proof" |
| S1 Logical ordering | MET | Root causes precede remedies; clock start, end and active-time rules sit in the dataset section before Estimate method uses them |
| S2 Consistent hierarchy depth | MET | ## sections with bold-labelled paragraphs (RC1 to RC5, Clock start, Clock end, Active time) at one level |
| S3 Separation of concerns | MET | Separate sections for root causes, dataset, method, definitions, anchoring, launch rule, back-test, requirements, risks |
| S4 Navigation aids | MET | Numbered RC1-RC5, FR-1-FR-22, D1-D13 with cross-references ("Removed by FR-9 and FR-10", "class key (decision D3)") |
| S5 Requirements-spec conventions | MET | Purpose statement, non-goals, numbered testable FRs with regexes, risks and open decisions |
| L1 Unambiguous language | MET | No hedging terms; the only "may" ("The guess may stay for tier routing") is tied to decision D7 |
| L2 Concrete | MET | FR-10 regex "^- Effort estimate: [0-9]+(\.[0-9]+)? hours$"; T = 5, 15 and 30 minutes; nearest-rank rule floor((n-1)p) |
| L3 One purpose per section | MET | Each section has one subject; "Back-test design" holds only sample, leakage, arms, measures, sensitivity, acceptance |
| L4 Terms defined on first use | NOT MET | "no live Jev call (#611, #602)", "METR measures human time" and "the Wave 4 worker" use Jev, METR and Wave 4 without definition |
| L5 Actionable next steps or decisions | MET | "Open decisions" D1 to D13 for Clay, each naming the choice |
| R1 Three risks with probability and impact | NOT MET | Six risks listed (circular classes, small sample, thin coverage, parallel agents, feedback, file conflicts) with no probability or impact rating |
| R2 Mitigation per risk | MET | Each risk has a control: D3 and D5 class key (circular), FR-6 thin print (small sample), wall-clock measure without transcripts (coverage), FR-4 flags (parallel agents), active time (feedback), merge order and FR-22 (conflicts) |
| R3 Failure modes and recovery | MET | "If no arm passes, the breakdown and the class line ship, but the launch rule stays"; a threshold flip "is reported as threshold-sensitive, and the launch rule does not change" |
| R4 External dependencies and failures | MET | "Transcripts here start 2026-11-16; other hosts and older work may have none; issue attribution is UNVERIFIED"; Orca and other repositories marked "not checked" |
| R5 Monitoring or detection | MET | FR-4 "Every row whose estimate exceeds claim-to-close wall clock is flagged"; threshold-sensitive reporting |
| E1 Collection boundaries | MET | "n < 10 prints thin evidence (n=<n>)" covers empty and small classes; FR-13 "a path list from one folder yields one subsystem" |
| E2 State across component boundaries | MET | "A re-claim edits the comment in place, so the hours text belongs to the last edit while createdAt belongs to the first claim" |
| E3 Guard-condition gaps | MET | FR-4 "Rows that break the single-agent, pre-claim or re-claim assumptions are flagged rather than dropped" |
| E4 Count divergence | MET | "Quantiles use the nearest-rank rule (element floor((n-1)p) of the sorted list)"; n < 10 versus n ≥ 10 split stated without overlap |
| E5 Interaction effects | MET | "Parallel sessions report both summed agent-hours and the union"; RC4 "moving the number alone would change nothing" because the complexity word decides |

Subtotals, Variant B: Completeness 4/5; Correctness 5/5; Structure 5/5; Clarity 4/5; Risk coverage 4/5; Invariant and edge-case coverage 5/5. **Total 27/30.**

## Variant A

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 Covers all explicit requirements | NOT MET | FR-28 covers sync-dev and source paths, but nothing covers "never stage .claude/ or .dev/issues/" or "PR target is the fork only; never merge" |
| C2 Edge cases and failure scenarios | MET | "No merged pull request means excluded with a reason, never dropped silently"; "An unmapped path counts as unmapped:<top-level folder>"; "A repository with no map uses the fallback in D-3" |
| C3 Dependencies and prerequisites | MET | Section 8 interactions table (#774 first, #772 gates the cutoff, #773 after) and section 6 three-step edit-last ordering |
| C4 Success or completion criteria | MET | FR-1 to FR-28 with tests; FR-26 "pass or fail against the pre-fixed threshold" |
| C5 Explicit out of scope | MET | Section 1: "Non-goals: building before Clay agrees; any live Jev call; a calibrated-probability model (F7) or Monte Carlo (F2)..." |
| K1 No factual errors | MET | Spot-checked: templates/scout-report.md:35-38, templates/issue-summary.md:3, refs/tiers.md:58, refs/create.md:36, test_issue_protocol.py:895-901 and :903, and "no Python code parses the hours line" all match; refs/chains.md:9 is the rows table header (rows 11-16), imprecise not false |
| K2 Feasible approach | MET | Replay uses "git show <commit>:<path> (a replay checkout is not one of the allowed internal temporary checkouts)"; lookup script sits beside existing scripts/origin_repo.py and scripts/orca_worktree.py |
| K3 Consistent terminology | MET | Lead time and cycle time defined in section 2 and kept apart ("never mixed"); P1 to P5, floor, class key and headline reused unchanged in FR-6 to FR-12 |
| K4 No internal contradictions | MET | Headline rule identical in section 3 step 3 and FR-11 ("p50 of the most specific key at the floor, else the breakdown total") |
| K5 Claims supported | MET | Claims tied to line citations and research findings F1-F9; unchecked items marked UNVERIFIED (Complexity field fill, retention, #891 state) |
| S1 Logical ordering | MET | Section 1 part table declares the P1-P5 data flow; dataset (section 2) precedes method (section 3), definitions, anchoring and launch |
| S2 Consistent hierarchy depth | MET | Ten numbered ## sections, no sub-headings, tables and lists at one level |
| S3 Separation of concerns | MET | Interactions isolated in section 8; requirements grouped Dataset, Estimate, Definitions, Anchoring, Launch, Back-test |
| S4 Navigation aids | MET | Numbered sections plus P1-P5, F1-F9, D-1 to D-11 and FR-1 to FR-28, cross-referenced ("section 4", "each section 6 copy", "D-3") |
| S5 Requirements-spec conventions | MET | Status and sources header, overview and non-goals, numbered testable FRs by area, risks and decisions |
| L1 Unambiguous language | MET | No hedging terms; "may" appears only in the section 5 permission table and one UNVERIFIED risk |
| L2 Concrete | MET | FR-8 regex, FR-9 three Estimate basis forms, FR-17 exact grep strings "First guesses", "sizes the issue", "complex claim" |
| L3 One purpose per section | MET | Each numbered section has one subject (section 5 only anchoring removal, section 8 only interactions) |
| L4 Terms defined on first use | NOT MET | "any live Jev call", "#772 has said what Full means", "Wave 4" and "T1 to T2 fallback" are used without definition |
| L5 Actionable next steps or decisions | MET | Section 10 lists decisions D-1 to D-11 for Clay as direct questions |
| R1 Three risks with probability and impact | NOT MET | Section 10 risks ("Complex and Bug classes are thin", "Old transcripts ... may be gone", "arm A is small") carry no probability or impact rating |
| R2 Mitigation per risk | NOT MET | "The claim flow is recent, so arm A is small" and "Old transcripts and Orca history may be gone" have no mitigation |
| R3 Failure modes and recovery | MET | FR-24 "refuses to run when the frozen sample file is missing or its acceptance-threshold field is empty"; fallback to coarser class keys in section 3 step 2 |
| R4 External dependencies and failures | MET | Section 2 source table marks each source reachable or UNVERIFIED (transcript retention, Orca history depth, watcher audit); "#891 ... current state UNVERIFIED" |
| R5 Monitoring or detection | MET | FR-2 "Included plus excluded equals the population count"; FR-12 "Estimate check:" line; sensitivity report says "not robust" |
| E1 Collection boundaries | MET | "No merged pull request means excluded with a reason" (empty); FR-15 "A fixture change under one map entry counts one subsystem" (single) |
| E2 State across component boundaries | MET | "Each source is an adapter emitting the same interval record; aggregation never branches on source"; #898 and #899 "each keeps the other's fields" |
| E3 Guard-condition gaps | MET | FR-24 refuses a missing frozen sample or empty acceptance threshold; "Whether a worker sees its own frontmatter description ... is UNVERIFIED" |
| E4 Count divergence | MET | FR-7 "A class with n one below the floor shows thin evidence"; FR-4 "a gap over the threshold adds exactly the threshold" |
| E5 Interaction effects | MET | "Overlapping sessions of one issue ... count once, as the union of intervals"; "keeping 16 while changing the basis changes the rule" |

Subtotals, Variant A: Completeness 4/5; Correctness 5/5; Structure 5/5; Clarity 4/5; Risk coverage 3/5; Invariant and edge-case coverage 5/5. **Total 26/30.**

## Pass 2 totals

- Variant C: 20/30
- Variant B: 27/30
- Variant A: 26/30
