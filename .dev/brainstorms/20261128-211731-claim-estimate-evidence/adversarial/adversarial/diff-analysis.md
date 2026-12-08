# Diff Analysis: spec Comparison (blind: variants are labelled A, B, C)

## Metadata

- Generated: 2026-11-28T21:32:00+00:00
- Variants compared: 3 (A = variant-1, B = variant-2, C = variant-3; model names withheld by `--blind`)
- Source: `seed-brief.md` (claim estimate on evidence, issue 721)
- Total differences found: 4 structural, 14 content, 7 contradictions, 14 unique contributions, 7 shared assumptions
- Debate points (denominator for convergence): S 4 + C 14 + X 7 + A 7 = 32
- Taxonomy tag in the last column of each debate point: L1 surface, L2 structural, L3 state mechanics

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity | Level |
|---|---|---|---|---|---|---|
| S-001 | Document organization | Five-part component model (P1 dataset, P2 table, P3 definitions, P4 estimate step, P5 launch rule), one-way data flow, then 10 sections | Starts with root causes RC1-RC5 traced to file and line, then dataset, method, rules | Starts with a data contract (record fields, manifest), then script-readable contract, then method | Medium | L2 |
| S-002 | Requirements granularity | 28 requirements FR-1..FR-28 grouped under Dataset, Estimate, Definitions, Anchoring, Launch, Back-test | 22 requirements FR-1..FR-22 in one list | 10 coarse requirements FR-1..FR-10, each covering several behaviours | Medium | L2 |
| S-003 | Open decisions format | Numbered questions D-1..D-11, each one line | Numbered questions D1..D13, each one line | One prose paragraph, no IDs | Medium | L1 |
| S-004 | Interactions with other issues | Dedicated table, one row per issue (#774, #772, #773, #891, #898/#899, #572, #918, #923, #930, #602, #611) | Spread through sections; consumer list inline | "Consumer obligations" list for #918, #773, #930 and #899; others inline | Low | L2 |

## Content Differences

| # | Topic | Variant A approach | Variant B approach | Variant C approach | Severity | Level |
|---|---|---|---|---|---|---|
| C-001 | Where the headline hours come from | Class median (p50) of the most specific class at or above the sample floor; breakdown total only when thin; gap adds an `Estimate check:` line | Two rules, E-A (inside-view total) and E-B (class median when n>=10), chosen by the back-test | Class median always; breakdown pieces are not forced to add up to it | High | L2 |
| C-002 | Complexity definition | Facts only (subsystem count, security, data migration); hour bands dropped, to break the circle hours->class->hours | Same structural definition recommended (D5), hours clauses removed | Keep today's meanings until the owner approves; classify before lookup and never relabel from forecast hours | Medium | L2 |
| C-003 | "Subsystem" definition | Entry in a per-repository path-prefix map; tests and docs of a source share its entry; unmapped paths listed | One registry mapping path prefixes to names; source, test, sync copy, mirror and restating doc map to one entry | A coherent capability with its own contract or persistent state; each counted subsystem must name the capability and the crossed boundary | High | L2 |
| C-004 | Clock start | Earliest of claim comment, watcher `claimed` event, first Orca worker event, first transcript event; lead time starts at issue creation | Claim comment `createdAt`; else first commit on the linked PR (flagged); else excluded; `updatedAt` recorded for re-claims | Earliest attributable work event incl. planning; claim and launch times are labelled proxies only | Medium | L2 |
| C-005 | Clock end | Merge of the last linked PR before final close; close and PR-open recorded beside it | Both merge and `closedAt` reported; primary chosen by decision D2 | Last required linked merge, or completed close when no PR; merge and close populations kept apart; ambiguous linkage gives no end | Medium | L2 |
| C-006 | Active-time computation | Gap counts in full up to the idle threshold, excess idle; overlapping sessions as union; thresholds frozen first, results at every threshold | min(gap, T) with T = 5, 15, 30 minutes; reports both summed agent-hours and union | Union of attributable intervals under a frozen gap policy; known approval, queue and external waits excluded; incomplete coverage gives null | Medium | L3 |
| C-007 | Where the reference table lives | Versioned table shipped with the skill (P2) | Table ships inside the skill folder and is read by its installed path | Project-relative `.dev/estimation/claim/<snapshot-id>/` with manifest, `current.json` pointer and rejects ledger | High | L2 |
| C-008 | Summary format and breakdown | Header gains `Estimate basis:`; own `## Effort breakdown` section with `- <piece>: <h> hours` and `Total:` | `Effort pieces:` list of `piece: id/kind/hours/text` under the effort line, plus a `Reference class:` line | `Estimate status/basis/samples/range` lines; breakdown table where pieces may be `not separately measured`; `Effort estimate: unavailable hours` when no data | High | L2 |
| C-009 | Anchoring removal | Guess moved to a routing file only the orchestrator reads; blocks job-title text, template comment, issue's own Complexity field and body effort lines; grep test | Moves the guess block; drops the routing clause from worker job titles; issue body hours masked only if D8 says so; back-test measures effect | Separate facts-only input for the estimator; original estimates evaluator-only; fixture test changing scout guess must not change result | Medium | L2 |
| C-010 | Launch rule and the 16-hour line | Wave 5 step 3 itself gets a stable label, stays between step 2 and the plan-boundary step (a test orders them); cutoff edit is the plan's last commit after #772; cutoff names its time basis | One named place; before any edit publish a both-sides-of-16 table; a probability form is a candidate for classes with n>=10; all 7 restating files change in one PR | Keep rule as is; unreadable beats bug; a re-claim never changes a launched agent's stored level; unknown evidence never grants implementation | Medium | L2 |
| C-011 | Back-test method | Arms: recorded claim, new method, class median; leave-one-out unless a date split; no leakage through `git show`; script refuses to run without a frozen sample | Four arms; leave-one-out; error measures, bias, range coverage, launch agreement; acceptance with margin M; none passes means launch rule unchanged | Freeze membership, cutoff, clocks, metrics and thresholds first; missing threshold forbids a pass; no invented numbers | Medium | L2 |
| C-012 | Thin-evidence output | Floor constant in the definitions block; below it `thin evidence`, no quantiles; fall back to coarser class keys | Under 10 prints `thin evidence (n=<n>)`, no quantiles | Below an owner-approved minimum prints `thin`, count and gaps; descriptive median may still print; none prints `unavailable` | Medium | L3 |
| C-013 | Use of data already in hand | Cites the 191 closed issues and sources; no new analysis | Analysed 51 completed claims, 87 claim comments, 73 create-time fields; findings RC1-RC5 | Treats counts as unrefreshed enrichment; no analysis | Medium | L2 |
| C-014 | Operations of the dataset | Rebuild cadence and owner left as decision D-10; adapters per source | Snapshot reproducible from stored query text, raw JSON and hash | Atomic publish, immutable snapshots, pointer change guarded against concurrent refresh, previous snapshot kept on failure | Medium | L3 |

## Contradictions

| # | Point of conflict | Variant A position | Variant B position | Variant C position | Impact | Level |
|---|---|---|---|---|---|---|
| X-001 | Are numeric per-piece hours required? | FR-10: pieces add up to `Total:`; every piece has a number | FR-9: each piece matches `piece: <id> | <kind> | <number> hours | <text>` | Only independently evidenced pieces may be numeric, others `not separately measured`; "never allocate a median across pieces" | High | L2 |
| X-002 | How a past claim is replayed in the back-test | `git show <commit>:<path>`; a replay checkout is not an allowed temporary checkout | Re-estimate on a checkout of `origin/integration` at claim time | Simulated claim inputs without hindsight; method unstated | Medium | L2 |
| X-003 | Where the reference table is read from at claim time | Shipped with the skill (installed) | Inside the skill folder, read by installed path, never `src/` | `.dev/estimation/...` in the project; claims consume it offline | High | L2 |
| X-004 | Thin class prints a median? | No quantiles | No quantiles | Descriptive median allowed, marked thin | Medium | L3 |
| X-005 | What #930 reads | Plan task count (story file) | Plan task count not mentioned; #930 never parses hours | Explicit launch/return state such as `pipeline_level` and `launch_status` | Low | L2 |
| X-006 | Does complexity keep its hours clauses? | Drop them (D-1) | Drop them (D5, recommended) | Preserve until owner approval; flag conflicts | Medium | L2 |
| X-007 | Must the headline equal the sum of the pieces? | No: headline is class p50, gap flagged | Under E-A yes (FR-10); under E-B no | No: "need not equal" | High | L3 |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | A | Five-part architecture with one-way data flow and source adapters (new source added without changing aggregation) | High |
| U-002 | A | `Estimate check:` line when breakdown total falls outside the class range (compare, never average) | Medium |
| U-003 | A | Definitions in their own reference file, because worker-read Wave 4 text reveals the routing outcome | High |
| U-004 | A | Wave 5 step 3 label, order pinned by `test_issue_protocol.py:895-901` | High |
| U-005 | A | Grep over all Python: no code reads the hours line | Medium |
| U-006 | A | Replay via `git show`; a replay checkout is outside the allowed internal temporary checkouts | Medium |
| U-007 | A | Fall back to coarser class keys when a class is thin | Medium |
| U-008 | A | Grep test banning "First guesses", "sizes the issue", "complex claim" in worker definitions | High |
| U-009 | B | Measured findings: 23 of 24 claim complexities equal the scout's; 5 of 24 complex claims have 16 hours or less; estimates cluster at 6, 8, 12 hours | High |
| U-010 | B | Wall-clock upper bound: 28 of 51 completed claims estimated more hours than passed from claim to close, so over-estimates under any idle threshold | High |
| U-011 | B | Finding that no simple or medium claim was estimated above 12 hours, so the hours clause never decided a level alone for features | High |
| U-012 | B | Acceptance rule: margin M, bias and launch agreement conditions; if none passes, breakdown and class line ship and the rule stays | High |
| U-013 | C | Full record contract (schema version, canonical key, quality flags, source hashes), deterministic bytes, immutable snapshots | High |
| U-014 | C | Re-claim never restarts or escalates a launched agent; unknown evidence never grants implementation; legacy and duplicate summary lines tested | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status | Level |
|---|---|---|---|---|---|---|
| A-001 | Past issues are a valid reference class for future issues although the claim flow, models and tiers changed within the 24 days of claim history | All three build distributions from completed issues | UNSTATED (B notes the age of the sample as a risk, not as a validity condition) | Distributions could describe a process that no longer exists | Promoted | L3 |
| A-002 | The scope facts the estimator needs (expected changed paths, subsystem count) are knowable at claim time without already estimating the work | A, B, C classify by predicted scope before looking up hours | UNSTATED | The facts block is itself a guess and can re-introduce the model's judgement | Promoted | L2 |
| A-003 | Active time can be attributed to one issue from session or worker records, and an issue maps to one worktree or session set | All three rely on transcripts or worker events; each marks only retention as UNVERIFIED | UNSTATED (attribution), STATED (retention) | Without attribution the dataset has no active time and falls back to wall clock | Promoted | L3 |
| A-004 | Each completed issue has a linkable merged PR to end the clock; one issue maps to a clear PR set | All three define the end by linked merge | UNSTATED; B's own count (47 of 567 merged PRs carry a closing reference) suggests links are sparse | Many issues would be excluded or end on close time | Promoted | L2 |
| A-005 | The hours cutoff at 16 still means something once complexity is structural: for features the complexity word may decide the level without the hours | All three keep or defer the 16-hour structure | UNSTATED (B's data hints the hours clause never decided alone) | The edit-last 16-hour line may be dead rule text | Promoted | L2 |
| A-006 | The hour thresholds (4, 16) carry over from human-equivalent effort to agent active working time | All three move to "active working time" while keeping the thresholds as they are | UNSTATED (A names the basis difference only for the cutoff) | Moving the clock without moving the numbers changes the rule | Promoted | L2 |
| A-007 | The issue text and comments the estimator reads are free of earlier complexity or size statements | A and B mask the issue body and field; none mentions issue comments, yet #721's own comment carries `Complexity / size: Complex / L` | UNSTATED; CONTRADICTED by the live comment of 2026-11-24 | Anchoring survives through comments the worker reads | Promoted | L2 |

## Summary

- Total structural differences: 4
- Total content differences: 14
- Total contradictions: 7
- Total unique contributions: 14
- Total shared assumptions surfaced: 7 (UNSTATED: 7, STATED: 0, CONTRADICTED: 1, noted inside A-007)
- Highest-severity items: C-001, C-003, C-007, C-008, X-001, X-003, X-007; High-value uniques U-001, U-003, U-004, U-008, U-009, U-010, U-011, U-012, U-013
- Taxonomy coverage: L1 = S-003; L2 = most points; L3 = C-006, C-012, C-014, X-004, X-007, A-001, A-003 (all three levels present)
