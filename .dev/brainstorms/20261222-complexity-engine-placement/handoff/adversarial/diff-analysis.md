# Diff Analysis: Scoring Design Comparison

## In plain words

Background: Five designs differ in who judges each issue, who can challenge a judgment and when to return no rating. This compares proposed tests, not measured results or deployment choices.
What each answer does: No answer needed. The comparison question below is for the debate.
Risks: Two readers can agree on the wrong answer. A cheaper replay can also hide a missing answer, dissent or a change of mind that would occur in a live test.

## Metadata

- Generated: 2026-12-22T14:38:09Z
- Variants compared: 5, read in full against the scoring brief (lines 5-30). Scope: what to measure with placement fixed. No live calls, result claims, design ranking or changes in authority.
- Total differences found: 24 marked rows. Categories: structural (2), content (8), contradictions (7), unique (5), promoted shared assumptions (2). Debate topics excluding unique contributions: 19 (1 presentation, 4 organization or comparison design, 14 decision or validity rules).
- Source check: all five file fingerprints match the final generation inventory (SHA-256).
- Citations: each paper number and parenthesized line references identify the corresponding numbered variant. Source inventory in order, lines/approximate words: single 41/924, parallel 48/894, adaptive 56/993, specialists 50/1,016, challenge 62/1,117.
- Levels: L1 presentation, L2 organization or comparison design, L3 rules that change a decision, validity or stored state. The highest applicable level controls. High, Medium and Low rate impact; for unique contributions they rate added value.

## Structural Differences

One title each. All sections sit at heading depth two with no deeper headings. Counts below give title/section/subsection totals; numbers after the sequence are section start lines. Equivalent topics are grouped by meaning, not by whether a heading prints a requirement number.

| # | Area | 1 Single | 2 Parallel | 3 Adaptive | 4 Specialists | 5 Challenge | Level | Severity |
|---|---|---|---|---|---|---|---|---|
| S-001 | Section order, grouping and granularity | 1/7/0: overview, rule, evidence, checks, costs, comparison, references to target ratings (3,9,14,18,24,32,39) | 1/7/0: mechanism, evidence, failures, costs, comparison, target ratings, bibliography (3,11,17,23,29,35,41) | 1/8/0: mechanism, equivalence, example, evidence plus failures, costs, comparison, target ratings, reversal (3,14,17,20,31,42,52,55) | 1/6/0: overview, mechanism plus evidence, failures, comparison plus target ratings, costs, reversal (3,9,20,24,34,48) | 1/7/0: overview, rule, evidence, failures, costs, comparison, target ratings (3,9,23,27,39,52,60) | L2 | Medium |
| S-002 | Presentation of the brief's requirement numbers. The labels change how readers find a topic, not what it covers. | Each numbered heading prints one requirement, R-001 through R-006 (9,14,18,24,32,39) | Six numbered headings omit requirement numbers (3,11,17,23,29,35); P1-P3 and S1-S3 identify sources instead (41-48) | Repeats R-001 for the example and prints R-002 and R-003 together, then separately in bold (3,17,20-23) | Prints paired labels R-001 and R-002, then R-005 and R-006 together under comparison (9,24) | Each numbered heading prints one requirement, R-001 through R-006 (9,23,27,39,52,60) | L1 | Low |

## Content Differences

The brief defines six requirements (lines 19-24). The cells compare the papers' proposed behavior, not verified capabilities. A missing detail means the paper does not specify it. No example fixes a production formula.

| # | Topic | 1 Single | 2 Parallel | 3 Adaptive | 4 Specialists | 5 Challenge | Level | Severity |
|---|---|---|---|---|---|---|---|---|
| C-001 | What is judged and combined (R-001). Changing the questions with the reader would confound the comparison. | Five yes/no questions feed two of five factors in the example; missed negative crosses a cutoff (5,11-12) | Three scores per judgment; two flags show factor votes can lower a level (5-9) | Every pair judges all needed factors; example shows a factor vote can raise a level (4-12,18) | Two roles own four judged factors alongside counts and a consequence floor; one owner can miss rejected options (11-18) | Counts cannot be rescored; equal totals can conceal opposite factor judgments (11-13,21) | L3 | High |
| C-002 | Filing, changed evidence and failed posting (R-002). Which revision is eligible and what survives failure? | Filing record first, current revision at claim; keep creation distinct from failure (16) | Added, removed and edited evidence mapped to all affected factors; retain reasons, check creation separately (13-15) | Mentions both records at filing despite excluding later evidence; changed factors and their splits at claim; preserve error (21) | Map to owner, not explicitly to questions within a role; separates error but assumes rating stays on issue, not proved by creation (15-16) | Mentions both records at filing; changed factors only at claim; failure unresolved and assessment incomplete (25) | L3 | High |
| C-003 | Coverage, conflict and severe errors (R-003). A warning need not prevent a wrong result. | Reject incomplete answers; flag conflicts without saying whether they block; measure two-level misses later (20-22) | Check negation and assembled scores; unresolved conflict or substantiated severe dissent blocks (19-21) | Missing or abstaining reader may need third; count conflicts also trigger it; unknown how to handle a skipped nondecisive split (24-29,38) | Recheck suspicious pairs once, withhold persistent conflict or secret hit; consequence floor; measure Complex rated Simple (13-14,22,28) | Check negation; refer size/breadth conflict outside vote; block unrebutted one-level drop. Failed quote triggers dispute but matching answers with one bad quote are withheld; clarify whether recovery is possible (14-17,31-37) | L3 | High |
| C-004 | Calls, successive waits, token work and upkeep (R-004). A wait counts a concurrent group once, not seconds. | 1-2 calls, 1-2 waits; one input per attempt, no combiner (26) | 0 if nothing judged, otherwise 3 calls, 1 wait for slowest or deadline; sum all inputs and outputs, one combiner (25-27) | 2-3 calls, 1-2 waits; 2-3 packet reads; trigger upkeep not estimated (32-40) | Filing 2-4 calls, 1-2 waits; claim 0-4 calls, 0-2 waits; shorter replies expected, three tables (36-44) | 3-7 calls, 1-3 waits; extra record format; reduced second input assumes same evidence remains available, no total token estimate (15,41-46) | L2 | Medium |
| C-005 | Identity, delivery and isolation (R-003, R-004). Selection alone proves neither who served nor what arrived. | Require served identity plus delivered questions and evidence fingerprint; restrict reads (20,28-30) | Require distinct identities and trusted delivery records; access denial unverified (19,27) | Check pair and substitutions, shuffle order; proof of packet delivery and third-reader blindness to the reason for a subset not specified (8,25,40) | Record identities, swap roles; separate duplicate-model diagnostic from named runs; no delivery proof specified (22,26,46) | Per-call identity evidence may not cover this route; anonymous challenge after isolated opening; access denial untested (34,37,48-50) | L3 | High |
| C-006 | Paired comparisons and what to test first (R-005; brief 11-15,23). Start with reusable independent answers against script and strong single, or collect new role and dispute responses in the first development batch too? | All-negative script, three repeats per reader; defer combinations to other designs (34-36) | Same triples for singles, factor and final votes and withholding; include code and knowledge cases (31-33) | Three starting pairs; verify equality before cost; stored answers for combination rules (12,15,43-46) | Compare two generalists with assigned roles on same models, swap, repeat three times; pair decision rule unspecified (26-28) | All designs plus identical disputes against blind third. Three reads versus three models changes diversity, not call count; stronger final reader also changes who decides (16,54-56) | L2 | High |
| C-007 | What would reverse the case for testing further (R-005) | No gain above repeat noise, concentrated consequence misses or net gains from escalation (38) | Strong single as safe and accurate for less work, shared errors or too many invalid ratings (33) | No net corrections, shared misses, single within noise, high withholding or frequent escalation (50,56) | Frozen gain and withholding limits, worsening severe misses, no mixed-model benefit or role effect (50) | Comparable-cost loss, no net corrections or severe-miss improvement, excessive persuasion errors or withholding (58) | L3 | Medium |
| C-008 | Blind reference disagreements before one confirmation (R-006). Disagreement is not a missing prediction. | Report disagreements and disclose missing references before scoring (41) | Resolve from verified evidence or record unresolved before scoring; insufficient coverage is not success (37-39) | No disagreement rule (53) | Explicitly hide old labels from reference raters; no disagreement rule (32) | No disagreement rule; explicitly count withheld predictions as misses (62) | L3 | Medium |

The first comparison question concerns development only. The smaller batch can compare deterministic rules on identical replies but cannot measure live changes of mind. The larger batch can observe those changes but needs separate controls for changed questions, timing and reader identity. Neither approach entitles a second confirmation.

## Contradictions

Cross-paper conflicts concern the same proposed decision on the same input, not the existence of separate test arms. Internal conflicts name the paper and a case where the two rules cannot both hold. Quoted words are from the numbered lines in that column. A dash means no opposing claim needed from that paper.

| # | Point of conflict and consequence | 1 Single | 2 Parallel | 3 Adaptive | 4 Specialists | 5 Challenge | Level | Impact |
|---|---|---|---|---|---|---|---|---|
| X-001 | Cross: can an unquoted negative count as complete? The same unsupported answer can shift a level or invalidate it. | “A "no" needs no quote” (12) | Withhold on “unsupported decisive answers” (19) | “an answer lacks a supporting quotation” counts as missing (24) | “quote the evidence for each answer” (12); explicit withholding check narrower at 22 | “Each gives a score and a quote” (13) | L3 | High |
| X-002 | Cross: valid 2-to-1 split, no severe warning. Accept immediately or reopen before assigning a level? | No vote (22) | “Accept an exact two-of-three factor score” (7) | “Two of three equal settles the factor” (9) | One owner per factor (12) | “Code marks a factor disputed when two scores differ” (14); a fourth reader must “pick one cited position or answer "neither"” (16) | L3 | High |
| X-003 | Cross: does skipping a third answer preserve the parallel result? Two low answers agree; a third would cite a severe condition unseen by the pair. The majority value survives, the usable rating need not. | - | “Require three valid answers” (7); substantiated severe dissent means “withhold pending resolution” (21) | “So this is not a separate accuracy hypothesis” but “C's dissent is never recorded when A and B agree” (15); “Equal answers settle a factor” (7) | - | - | L3 | High |
| X-004 | Internal, adaptive: at claim both readers agree on a changed factor against a counted fact. Sending the conflict to the third reader breaks the split-only restriction; not sending it skips a required check. | - | - | “C only their splits” (21) versus “a counted fact conflicts with a judged factor” and “This also triggers C” (27) | - | - | L3 | High |
| X-005 | Internal, adaptive: escalation on three of four cases is most, yet costs 11 calls versus 12, with two waits on three cases. Equal calls on triggered cases are not equal aggregate cost. | - | - | “2 / 3” calls and “1 / 2” waits (36) versus “fires on most items (cost then equals parallel” (56); parallel uses three calls and one wait (35) | - | - | L2 | Medium |
| X-006 | Internal, specialists: a cross-role recheck transmits a selected passage. Hiding its score does not hide the selection. | - | - | - | “the other owner's quotation, never its score” (13) versus “no role sees another's output” (46) | - | L3 | High |
| X-007 | Internal, challenge: first-round answers alone cannot reproduce a revision or final judgment. Only fixed rules can be replayed without the later records. | - | - | - | - | “replaying recorded round-1 answers through each combiner with no new calls” (56) versus “It may hold or revise” (15) and “a fourth, stronger reader sees the evidence and both rounds” (16) | L3 | High |

No internal conflict identified in the first two papers. The single reader's fresh attempt is not necessarily a rerun of confirmation. The parallel paper's final-level vote is a comparison control, not its decision rule. Different illustrative cutoffs, exploratory controls, ambiguous error recovery and omitted details are not counted as further contradictions.

## Unique Contributions

Each row isolates one section-level contribution, not an entire design. Other columns show the nearest alternative or the missing feature. Value rates the coverage added, not the paper.

| # | Contribution and purpose | 1 Single | 2 Parallel | 3 Adaptive | 4 Specialists | 5 Challenge | Level | Value |
|---|---|---|---|---|---|---|---|---|
| U-001 | Fully specified script comparator: measure what changes when all judgments default to negative in the control only. | Explicit all-negative control and gains against it (34-38) | Script only (31) | Counts only (43) | Script only (26) | Script only (54) | L3 | Medium |
| U-002 | Time to a usable result under a fixed deadline: count an expired panel as no level, not a faster success. | Attempt bound (26) | Wait for all or deadline; slowest plus preparation and checks (25) | Wait counts (32-38) | Waits plus script (44) | Wait counts (43-46) | L3 | High |
| U-003 | Compare triggering on any split with triggering only when the level could change. This isolates the cost of nondecisive disputes. | No split (22) | Always collect three when needed (25) | Two explicit triggers (38) | Interaction flags (13) | Every dispute (14-16) | L3 | High |
| U-004 | Matched role experiment: compare two specialists with two generalists on the same models, then swap assignments to separate role and model effects. | Individual comparisons (34-36) | Singles versus panel (31) | Pair rotation (43-46) | Matched generalist pair and swaps (26-28) | Includes specialists, not a matched role test (54-56) | L2 | High |
| U-005 | Track correct answers that turn wrong after exposure to other positions, against blind decisions on identical disputes. | Repeat noise (34-38) | Independent replies only (31) | Blind third only (8) | Selected quote on recheck (13) | Sealed originals, appended revisions and reversal measure (13-16,54-58) | L3 | High |

## Shared Assumptions

Explicit or refuted preconditions are recorded once, not promoted. A contradiction here challenges a shortcut needed to compare figures directly; it does not say that all papers endorse the shortcut.

| Agreement source | Precondition | Classification | Promoted |
|---|---|---|---|
| Count once and compare like with like (C-001, brief 19) | The same factor definitions and mapping must apply across tests; worked examples are not a common specification. | STATED | No |
| Distinct stages (C-002, brief 20) | Only eligible evidence for that stage may reach readers. A failed comment cannot undo creation or authorize action. | STATED | No |
| Credible measurements (C-005, brief 21-22) | Record actual serving identity separately from selection and keep reference answers inaccessible. | STATED | No |
| Paired selection and independent confirmation (C-006 to C-008, brief 23-24) | Freeze rules, scorers, cases and groups before scoring. Select one candidate on development data only, then test once against blind ratings of verified work. | STATED | No |
| Comparable single-reader costs (C-004) | A single-reader control already has the same worst-case call limit everywhere. Paper 1 allows “worst 2” (26); papers 3 and 4 list “1 / 1” (34 and 38 respectively). Specify the retry policy before comparing costs. | CONTRADICTED | No |

Only the following implicit preconditions become debate points. Both are open, not established facts.

| # | [SHARED-ASSUMPTION] Agreement source and assumption | 1 Single | 2 Parallel | 3 Adaptive | 4 Specialists | 5 Challenge | Classification | Promoted | Level | Impact |
|---|---|---|---|---|---|---|---|---|---|---|
| A-001 | Claim carry-over (C-002, C-003) assumes a valid prior answer exists for each unchanged required factor. Test a filing abstention followed by an unrelated edit: what prevents a silent default or an out-of-scope reread? | Carry unchanged despite possible abstention (16,20) | Preserve answers, reject missing (13,19) | Revisit changes and splits only (21,24) | Keep settled factors only (15,22) | Carry the rest, reject missing rows (25,37) | UNSTATED | Yes | L3 | High |
| A-002 | Paired development ranking (C-006, C-007) assumes repeated outcomes can be reduced to a comparable per-case result. With two correct runs and one miss, a majority and an average give different credit. No paper specifies the reduction or handling of uneven repeat counts. | Three runs, repeat noise (34-38) | Repeat for stability, no favorable selection (31) | Repeat and replay (43-48) | Three runs, frozen margin (28,50) | Repeated paired cases and reversals (54-58) | UNSTATED | Yes | L3 | High |

## Summary

- Total structural differences: 2 (section grouping and label presentation). Total content differences: 8. Total contradictions: 7 (3 cross-paper, 4 internal). Total unique contributions: 5. Total shared assumptions surfaced: 7 (UNSTATED: 2, STATED: 4, CONTRADICTED: 1). Only the two unstated assumptions count as additional topics.
- Highest-severity items: C-001, C-002, C-003, C-005, C-006, X-001, X-002, X-003, X-004, X-006, X-007, A-001, A-002. High-value contributions: U-002, U-003, U-004, U-005.
- Coverage: 5 titles, 35 sections, all 10 paper pairs and all 5 internal scans. Decision rule: C-001. Evidence: C-002. Failure and independence: C-003 and C-005. Resources and proof of delivery: C-004 and C-005. Test priority and reversal: C-006 and C-007. Reference handling: C-008.
- Similarity check: 6 of 6 brief requirements differ in at least one material detail across the set (100%, above the 10% threshold). Each requirement counts once, even if several rows cover it. The papers are not substantially identical.
- Common confirmation limit: one untouched test, at least 80% exact at filing and separately at claim, fixed totals, missing predictions count as misses, safeguards preserved, no automatic reruns (brief 24; papers 1:41, 2:37-39, 3:53, 4:32, 5:62). This is a proposed check, not evidence of success.
