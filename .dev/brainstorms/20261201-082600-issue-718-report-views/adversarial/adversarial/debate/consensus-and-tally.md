# Consensus and tally after Round 2 (orchestrator record)

Winners are taken from the three Round 2 tables (`round2-A.md`, `round2-B.md`, `round2-C.md`). Confidence is the mean of the confidences given by the advocates who chose the winner. Agreement rule: unanimous (3 of 3) or majority (2 of 3) = agreed. Votes are listed in the order A-advocate, B-advocate, C-advocate.

## Scoring Matrix

| Diff Point | Level | Votes | Winner | Confidence | Evidence Summary |
|------------|-------|-------|--------|------------|------------------|
| S-001 | L2 | A,A,A | Variant A | 78% | Test table with requirement ids, "runnable today" and kind per test |
| S-002 | L2 | A,A,A | Variant A | 80% | Gate table maps each gate to each item and layer |
| S-003 | L2 | TIE,TIE,TIE | Combine A and C | 65% | A's decision blocks with context plus C's "ask only the next applicable one; none needed to keep the hold" |
| S-004 | L1 | A,A,A | Variant A | 68% | Risk table ties risk to effect and mitigation ids |
| S-005 | L1 | C,C,C | Variant C | 62% | Absolute evidence paths remove ambiguity; no decision turns on it |
| C-001 | L2 | A,A,A | Variant A | 72% | Contract layer and wiring layer, each behind an owner go |
| C-002 | L2 | C,C,C | Variant C | 88% | Repository-qualified identity (archive keys files by owner, repo, number, techref:801; removal by URL, techref:809) |
| C-003 | L3 | C,C,C | Variant C | 75% | Unreadable input gives a visible incomplete result; valid unrelated entries stay usable |
| C-004 | L2 | C,C,C | Variant C | 77% | Decision continuity is a requirement with its own test |
| C-005 | L3 | C,C,C | Variant C | 88% | Unknown or stale evidence never proves absence; SPEC:262 (FR-79) is the same rule |
| C-006 | L2 | C,C,C | Variant C | 83% | Exact session-id match (`view.py:898-902`) and link validation apart from sanitising |
| C-007 | L1 | B,B,B | Variant B | 83% | Cap value is the owner's (SPEC:500); no number in the spec |
| C-008 | L3 | TIE,TIE,TIE | None; merge adopts a non-mutating capability check | 70% | No variant had a sound detector; `settle.sh:1037` probe is the nearest signal, limits in Open Items |
| C-009 | L2 | C,C,C | Variant C | 72% | Ask no D3 or D4 question now; record findings as deferred |
| C-010 | L2 | C,C,C | Variant C | 65% | Compare, approved apply, compare again; the write step needs its own owner go naming repository, files, operation |
| C-011 | L1 | A,A,A | Variant A | 73% | Narrow-or-split recorded as a decision with a no-change recommendation |
| C-012 | L2 | A,A,A | Variant A | 67% | Restore question stays with issue 720; spec states the SPEC:786 No branch |
| C-013 | L2 | A,A,A | Variant A | 80% | `tests/observe/` placement and one shared fixture with the writer's tests |
| C-014 | L1 | B,B,B | Variant B | 68% | Safety work does not settle where the session lives; inspect before migrating |
| X-001 | L3 | C,C,C | Variant C | 92% | "Session availability unknown" instead of "no live session: unknown" |
| X-002 | L2 | A,A,A | Variant A | 72% | Describe examples and expected outcomes now; write no test, builder or fixture file before C14 and an owner go |
| X-003 | L2 | C,C,C | Variant C | 73% | No owner question about D3 or D4 now |
| A-001 | L2 | B,B,TIE | Variant B (majority) | 55% | Name the archived `human_assignee` field (techref:805) as expected, UNVERIFIED until C14 |
| A-002 | L3 | TIE,TIE,TIE | Combine | 65% | Folders relative to the FR-46 per-user root; identity from the owner, repo, number key |
| A-003 | L2 | TIE,TIE,TIE | Combine | 70% | State the SPEC:786 No branch: drop or rewrite, not automatic cancellation |
| A-004 | L2 | A,A,A | Variant A | 73% | Observer placement is a recommendation with reasons, put to the owner |
| A-005 | L3 | TIE,TIE,TIE | Combine | 70% | One writer-presence check that does not read entry files; see Open Items |
| A-006 | L2 | TIE,TIE,TIE | Combine | 77% | Conditional specification is allowed; building is not |

## Convergence

- Total diff points: 28 (S 5, C 14, X 3, A 6).
- Agreed: 28 of 28 (27 unanimous, 1 by 2-of-3 majority: A-001).
- Convergence score before the invariant probe: 1.00 by the formula; unanimity-only score 0.96.
- Taxonomy coverage: L1 5 points, L2 17 points, L3 6 points; every level debated (no forced round needed).
- Caution for the reader: three advocates reached the same table in two rounds, partly by conceding to each other. That is the pattern the invariant probe (Round 2.5) is meant to test with an independent agent.

## Merged position (what the merge would adopt)

1. Structure from variant A (layer split, gate table with per-item mapping, test table with readiness column, risk table, `tests/observe/` placement, shared fixture, narrow-or-split decision).
2. Content rules from variant C: repository-qualified issue key; visible incomplete result on unreadable input; decision-continuity requirement and test; four session displays (verified live; "no live session: <reason>"; "no live session, reason not recorded"; "session availability unknown"); exact session-id match; link validation separate from text cleaning; interrupted-publication check; compare, approve, apply, compare again for D4 with a separate write go.
3. From variant B: root-cause opening and build order (completed with S5 and S12), `human_assignee` named and never inferred from `assignees`, `session_id`-only records, cap value left to the owner (no number), the sentence on what D3 adds beyond FR-46 and issue 719.
4. Owner questions: none needed to keep the hold; ask only the next applicable one, in blocks with context and one line per answer: observer or report skill; field list and cap (no number); whether D1 survives a restore; narrow or split. No D3 or D4 question now; the restore question stays with issue 720.
5. Writer presence (open): a non-mutating capability check shared once, never inferred from entry files and never by running the closing operation; a failed check keeps "titles and links only" with an honest failure reason. The `report-entry --help` probe (`settle.sh:1037`) is the nearest existing signal; C notes it cannot tell a missing command from a broken one; B notes a subprocess per refresh is unsuitable; neither was resolved.

## Open Items entering Round 2.5

- Whether a failed probe proves absence (C says no).
- How often the observer would run the check (B: once at start-up and on explicit refresh; refresh mechanism UNVERIFIED).
- What "stale" means for a session record (owner input, cf. SPEC:559 OA-17).
- All C14 field names (UNVERIFIED).
