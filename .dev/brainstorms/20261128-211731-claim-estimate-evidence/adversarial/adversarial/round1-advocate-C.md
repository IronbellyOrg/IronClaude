# Round 1 advocate C

## Position summary

Use C as the data-integrity and operational backbone: unknown effort stays unknown, reference snapshots are immutable, and refreshed estimates cannot escalate an existing launch. Merge A's component boundaries with B's diagnostic evidence and comparative evaluation, without reintroducing unsupported hours (C, Data contract; FR-4, FR-8, FR-10).

## Steelman of A

A makes the strongest maintainability argument: five components separate acquisition, definitions, lookup and launch policy; adapters prevent new sources from changing aggregation (A §1–2, FR-5). Its separate definitions file addresses routing leakage structurally, and its stable Wave 5 label respects ordering and downstream ownership (A §4–5, FR-19). Its 28 requirements and dependency table are easier to audit than C's compact list (A §8–9).

## Steelman of B

B makes the strongest empirical argument: reported 23/24 scout-label agreement, clustered estimates and a redundant hours branch expose mechanisms rather than merely proposing architecture (B RC2–RC5). It correctly calls agreement “consistent with anchoring, not proof,” records re-claim timestamp mismatch, and compares inside-view, hybrid and median-only arms using error, bias and launch agreement (B RC2; Clock start; Back-test design). Its acceptance rule supplies a useful rejection path: no passing arm means no launch-rule change (B FR-21).

## Strengths claimed

1. **A real data boundary.** C specifies canonical keys, nullable finite values, schemas, provenance hashes, stable ordering, conflict handling and rejection counts. Repeated captured inputs produce identical bytes; arrival order cannot decide conflicts (C, Data contract; FR-2–FR-4). A §2 lacks these validation semantics; B FR-5 covers reproducibility without C's publication safeguards.
2. **Missingness cannot masquerade as effort.** Incomplete session coverage yields “null authoritative active hours”; elapsed time or zero cannot substitute (C, Back-test and operations; FR-4). This respects active-time requirements without pretending the seed's unconfirmed sources are complete (seed, Constraints; Known Context).
3. **Safe repeated operations.** C requires atomic publication, preservation of the previous snapshot after failure, and conflict checking before pointer changes (C, Back-test and operations; FR-8). Its no-restart/no-escalation rule preserves the live protocol's stored-level precedence (C FR-10; source `refs/claim.md`, Final output item 3).
4. **No fabricated decomposition.** “Never allocate a median arbitrarily across pieces” prevents a reference-class statistic becoming fictitious phase measurements (C, Script-readable contract). FR-5 makes the supported headline checkable against the pinned median.
5. **Boundary-based subsystems.** C counts behavioral contracts or persistent-state boundaries, not directory names (C, Complexity definition). That is stronger than assuming directory layout always captures architecture (A §4; B Subsystem).

## Weaknesses identified in A and B

1. **Sparse-data fallbacks recreate the original failure.** Without a sufficiently populated class, A's headline becomes the worker's breakdown total (A §3 step 3; FR-11). B E-A/E-B likewise permit unmeasured piece hours to govern routing (B Estimate method; FR-9–FR-10). C's unavailable state is safer than relabeling a guess “thin evidence” (C, Script-readable contract).
2. **B's wall-clock diagnostic is conditional.** RC5's 28/51 argument needs single-agent, post-claim, unchanged-estimate assumptions; B's Clock start and Risks acknowledge edited re-claims and parallel agents. Carry that diagnostic with flags, not as unconditional proof. C's planning-inclusive start and null partial coverage avoid treating timestamps as effort (C, Back-test and operations).
3. **Registries do not prove subsystem boundaries.** A's `unmapped:<folder>` fallback and B's “one folder always maps to one entry” can undercount multiple contracts in one directory (A §4; B Subsystem). Maps should support C's boundary definition, not replace it.
4. **Installed tables need population control.** A P2 and B FR-12 improve portability, but shipping a table does not establish suitability elsewhere. C forbids silent pooling and pins approved populations (C, Estimate method); A's Risks recognize cross-repository misapplication.
5. **B's probability candidate is premature.** B Launch rule permits it at n ≥ 10 without local calibration evidence for that boundary. C's non-goals exclude probability decisions; seed Enrichment describes comparable samples as a rough-range floor, not precise probabilities.

## Concessions (own weaknesses)

- C's ten FRs bundle independent checks; adopt A's grouped granularity and numbered decisions (C Requirements; A §9–10).
- C's fixed schema omits separate create/claim labels and claim-comment `updatedAt`; adopt B FR-1 and its re-claim warning.
- C's `unavailable hours` exercises the unreadable fallback but departs from the seed's numeric-line expectation. It needs an approved unavailable-value contract and compatibility fixtures, not a claim of unchanged syntax (C Script-readable contract; seed Constraints; source Wave 5 step 3).
- Thin-median routing eligibility remains unresolved; preserving the hours-coupled rubric pending approval also blocks a clean estimator (C Estimate method; Complexity definition; owner decisions).
- Project-local snapshots need an access/distribution plan across worktrees; A P2 and B FR-12 address installation more directly. C's capability definition needs executable examples (C Data contract; Complexity definition).

## Per-point verdicts

The 32-row denominator includes seven shared assumptions; their explicit responses follow separately. Confidence means confidence in the merge choice, not forecast accuracy.

| Point | Verdict | Confidence | Evidence reason |
|---|---|---:|---|
| S-001 | MERGE A+C | 96 | A §1 components organize C's Data contract. |
| S-002 | A | 97 | A §9 separates checks C FR-2–FR-10 bundle. |
| S-003 | A | 98 | A D-1–D-11 give decisions stable handles. |
| S-004 | MERGE A+C | 95 | A §8 inventory plus C Consumer obligations. |
| C-001 | C | 93 | C FR-5 median; no guess fallback like A FR-11. |
| C-002 | MERGE A+C | 92 | A §4 breaks circularity; C requires approval first. |
| C-003 | MERGE C+B | 88 | C boundaries define meaning; B FR-13 supplies map fixtures. |
| C-004 | MERGE C+B | 94 | C includes planning; B Clock start detects edited re-claims. |
| C-005 | C | 95 | C separates close-only populations and ambiguous linkage. |
| C-006 | MERGE C+B | 95 | C nulls incomplete coverage; B reports union and agent-hours. |
| C-007 | MERGE C+B | 86 | C approval/pinning; B FR-12 installed-path portability. |
| C-008 | MERGE C+A | 90 | C statuses/null pieces; A §3 separate breakdown section. |
| C-009 | MERGE C+A | 96 | C FR-5 behavioral isolation plus A FR-17 structural checks. |
| C-010 | MERGE C+A | 97 | C stored-level safety; A FR-19–FR-22 label/order/basis. |
| C-011 | MERGE B+C | 96 | B acceptance comparisons; C FR-9 forbids threshold-free success. |
| C-012 | C | 88 | C distinguishes descriptive thin data from no observations. |
| C-013 | B | 94 | B RC2–RC5 offer concrete, qualified diagnostic findings. |
| C-014 | C | 99 | C FR-8 preserves approved data on failure/conflict. |
| X-001 | C | 98 | C forbids invented numeric phase allocations. |
| X-002 | MERGE A+C | 96 | A §7 historical-file reads; C prohibits hindsight inputs. |
| X-003 | MERGE C+B | 86 | C project approval; B FR-12 avoids checkout-only lookup. |
| X-004 | C | 88 | C permits labeled descriptive medians, not certainty claims. |
| X-005 | MERGE A+C | 82 | A §8 task count for progress; C explicit state for permission. |
| X-006 | MERGE A+C | 93 | A removes circularity after C's approval gate. |
| X-007 | C | 97 | C total is reference statistic, pieces independent measurements. |
| A-001 | MERGE B+C | 93 | B process-age risk plus C population freeze need comparability checks. |
| A-002 | MERGE A+C | 90 | A facts block needs C provenance/flags for uncertain scope. |
| A-003 | C | 98 | C marks linkage unverified and active coverage nullable. |
| A-004 | C | 97 | C supports no-PR completion; ambiguity gives no authoritative end. |
| A-005 | MERGE B+C | 94 | B RC4 diagnoses redundancy; C defers policy change. |
| A-006 | MERGE A+C | 97 | A FR-22 names basis; C requires approved clock policies. |
| A-007 | C | 96 | C facts-only input excludes prior estimates; cover comments too. |

### Shared-assumption responses

- **A-001 — QUALIFY:** Require process comparability before pooling; B Risks identifies changed history, C Estimate method forbids incompatible-policy pooling.
- **A-002 — QUALIFY:** Scope is uncertain input, not observed truth; retain provenance and uncertainty using C's sources/quality flags.
- **A-003 — REJECT:** Attribution is not assured; C operations mark linkage unverified and partial authoritative hours null.
- **A-004 — REJECT:** C admits completed close without a PR and withholds an end for ambiguous links.
- **A-005 — QUALIFY:** Test independent effect first; B RC4 says historical hours added no feature-routing distinction.
- **A-006 — REJECT:** A §6 warns changing time basis changes the rule even when 16 remains unchanged.
- **A-007 — REJECT:** Diff A-007 identifies an anchoring comment; C's facts-only boundary must cover every input channel.

## Unique contributions to carry

- U-001 — separation
- U-002 — diagnostic
- U-003 — isolation
- U-004 — ordering
- U-006 — replay
- U-008 — enforcement
- U-009 — diagnosis
- U-010 — conditional
- U-011 — redundancy
- U-012 — rejection
- U-013 — integrity
- U-014 — idempotency
