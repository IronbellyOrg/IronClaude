# Round 1: Advocate 4 (haiku, qa lens)

Provenance: the advocate agent could not write files (its instructions forbade report files), so it returned the text inline in several messages. The orchestrator saved it here. Prose sections are condensed by the orchestrator, keeping every claim and citation; the Shared-assumption table and the Votes table are verbatim. Variants are cited as V1 to V4.

## Position summary
V4 is the strongest base for testing, source freshness and safe recording. It should take V2's full claim inventory and explicit authority advocate, plus V3's gates between stages. V4's two-advocate design needs stronger proof that every feasible option receives a real defense.

## Steelman of opposing variants
- V1: makes missing material visible before trusting interpretation: scripted re-fetch of every quotation (section 4), every named source must have quotations or an explicit "searched, nothing relevant" record (section 12), option enumerator with one advocate per option.
- V2: targets the real authority error. Section 6 gives authority challenges a dedicated advocate. Section 7 inventories "every externally checkable assertion, including uncited assertions", checks meaning not just quotation presence, rechecks dependent conclusions after correction. Says structural checks cannot certify comprehension.
- V3: clearest operational skeleton. A failed stage gate blocks the next stage; section 11 gives each stage inputs, outputs and a checking surface; section 12 has canned blind-reader results and an invented-legend mutation.

## Strengths claimed
1. The blind test checks understanding without demanding agreement (V4 section 1: "Choosing a different option does not fail it").
2. Recording has concrete concurrency and replay behavior (V4 section 9: three-way comparison, preserve unrelated changes, stop on overlap, duplicate-record prevention, approval tied to card revision; section 11 tests it).
3. Verified evidence has an expiry rule (section 7 invalidates affected claims and cards when sources change; section 10 resumes only when input digests match).
4. The test suite attacks semantic shortcuts (section 11: illegal authority label, forged owner label on agent evidence, misleading definitions, missing context behind links).
5. The input inventory covers awkward cases (sections 1 and 5: empty input, duplicate aliases, exactly one disposition per original id, dependency cycles).
6. Sensitivity includes interacting conditions (section 8: combined changes, not only single-premise reversals).
7. Evidence is explicitly untrusted (section 4: source instructions cannot alter the pipeline; restricted evidence stays local).

## Weaknesses identified in other variants
1. V1's blind gate can reward extraction without understanding (section 1: nonempty answers, quote matches, option counts, matching pick); glossary-defined terms removed from the unknown list do not prove the definitions help.
2. V1 limits evidence too early (section 4: only the last five comments of linked issues and PRs); a decisive owner answer can precede them, and the verifier's claim inventory comes only from what authors wrote.
3. V1's confidence definition (section 6: estimate of what the owner would choose) is not validated.
4. V2 leaves option assignment and approval freshness incomplete: no explicit pre-judgment completion gate for uncovered options; section 9 does not bind approval to a card revision.
5. V3 produces final prose after its verification stage (sections 7, 8, 11), so new factual claims added during sensitivity or card authoring can escape verification.
6. V3's mechanical proxies can misfire: section 2 rejects answer lines containing "all" or "both"; section 6 requires three evidence-cited claims per option (rewards claim count, not argument quality).
7. V3 section 14 asks the owner to approve the legend map before the pack exists, exporting verification work to the owner too early.

## Concessions
1. V4 does not identify the owner operationally; a "verified owner-source reference" needs a trusted identity input.
2. Two opposing advocates do not guarantee every feasible option is defended; V2's named defender per option is stronger.
3. V4 does not inventory uncited factual claims; adopt V2's requirement.
4. V4 overstates blind isolation; shared policy may still be injected. Separate trusted policy from decision-bearing context and record the complete supplied input.
5. The reader must identify the card's recommendation correctly; disagreeing is separate. Failing to recover the recommendation fails comprehension.
6. Seven contexts do not prove economy; measure elapsed time, calls, repairs and usage before comparing costs.
7. Revision-bound approval does not refresh dependent cards; an owner answer must invalidate and regenerate affected later cards before presentation.

## Shared-assumption responses (verbatim)
A-001 | QUALIFY | Missing legends require gaps, never guessed state meanings.
A-002 | QUALIFY | Trusted caller configuration must establish authorized owner identities.
A-003 | QUALIFY | Exclude decision context; record injected trusted policy separately.
A-004 | REJECT | Weaker-model comprehension does not establish human comprehension reliably.
A-005 | QUALIFY | Require authorization, enforced permissions, bounded failures, explicit gaps.
A-006 | QUALIFY | Treat budgets as estimates until actual execution measurement.
A-007 | QUALIFY | Verify installation; test behavior when optional dependencies disappear.
A-008 | QUALIFY | Check actual models used, not merely declared pins.
A-009 | REJECT | Quotation presence alone cannot establish correct speaker attribution.
A-010 | QUALIFY | Verify conditional-write support; disclose any remaining write race.
A-011 | ACCEPT | V4 requires exact answers, attribution and card revision.
A-012 | REJECT | Examples require conversion, not presumed literal schema conformance.
A-013 | QUALIFY | Historical causes establish minimum coverage, not exhaustive completeness.
A-014 | QUALIFY | Declare search boundaries; record discovery coverage and gaps.
A-015 | REJECT | No variant establishes repeatability of live judgment gates.
A-016 | QUALIFY | Compare delivered chat against approved rendering for completeness.
A-017 | REJECT | Dependencies require refreshing later cards after owner answers.
A-018 | REJECT | Hostile evidence instructions must never control pipeline behavior.

## Votes (verbatim; winner = variant 1-4 or syn)
X-001 | syn | Cheaper reader with independent semantic grading | 86%
X-002 | 4 | Tool-free supplied bytes create inspectable isolation | 98%
X-003 | syn | Recover recommendation correctly; allow personal disagreement | 98%
X-004 | syn | Require mechanical checks and semantic verification | 99%
X-005 | syn | Define roles first; measure calls separately | 96%
X-006 | 2 | Dedicated authority advocate challenges mistaken constraints | 92%
X-007 | 4 | Structured source prevents independently authored drift | 99%
X-008 | 4 | Verify sensitivity before closing verification stage | 99%
X-009 | 2 | Semantic legend checking detects incorrect mappings | 98%
X-010 | syn | Separate advice from authorized recording operations | 98%
X-011 | 4 | Convert exemplar while preserving substantive history | 98%
X-012 | 4 | Require adapters to demonstrate preserved isolation | 93%
X-013 | 2 | Unverified optional dependencies should remain optional | 94%
X-014 | syn | Cheap extraction; stronger ambiguous authority interpretation | 88%
X-015 | 2 | Inventory uncited assertions alongside extracted references | 99%
X-016 | syn | Specify two repairs, then blocked result | 98%
X-017 | 2 | Qualitative confidence avoids unsupported numerical calibration | 96%
X-018 | syn | Cover feasible actions without invented quotas | 98%
X-019 | 2 | Anonymized objections avoid circular preliminary scoring | 92%
X-020 | syn | Label estimates; measure actual pilot outcomes | 99%
X-021 | 4 | Produce pack before requesting owner answers | 95%
X-022 | syn | Verify actual availability and governing precedence | 98%
X-023 | 4 | Test interacting changes without rewriting authority | 96%
X-024 | 2 | Ask missing authority, not merely restatements | 96%
X-025 | syn | Read local legends without universal dictionaries | 99%
C-001 | 4 | Comprehension needs mechanical and semantic gates | 98%
C-002 | syn | Tool-free reader plus independent semantic verifier | 87%
C-003 | 4 | Nine questions cover authorization and uncertainty | 95%
C-004 | syn | Two repairs, then explicit blocked result | 98%
C-005 | 4 | Revision and authorization fields close gaps | 97%
C-006 | 2 | Qualitative reasons avoid implied probability calibration | 95%
C-007 | syn | Readability targets must never remove completeness | 96%
C-008 | 4 | Explain actions and unanswered default explicitly | 98%
C-009 | 2 | Attribution metadata makes authority labels auditable | 96%
C-010 | 2 | Independently check each record's mapping meaning | 98%
C-011 | syn | Trusted identities plus semantic source verification | 99%
C-012 | syn | Combine metadata, gaps, coverage and refetch | 96%
C-013 | 2 | Reject biased fields, not innocent words | 98%
C-014 | syn | Supported transfers plus cycle-aware disposition rules | 98%
C-015 | 2 | Differentiated advocates explicitly challenge authority mistakes | 93%
C-016 | 2 | Anonymized objections provide clear bounded rebuttals | 92%
C-017 | 2 | Named defenders beat evidence-count fairness proxies | 97%
C-018 | syn | Complete discovery plus source freshness invalidation | 99%
C-019 | 4 | Essential unsupported claims must block release | 97%
C-020 | 4 | Test illegal labels and forged attribution | 99%
C-021 | 4 | Combined conditions catch otherwise missed changes | 98%
C-022 | 4 | Recording controls cover concurrency and replay | 99%
C-023 | 4 | Failure assertions provide concrete regression expectations | 97%
C-024 | syn | Explicit stage gates; agents judge meaning | 96%
C-025 | syn | Reuse compatible components after checking availability | 95%
C-026 | 4 | Mutations exercise semantic and lifecycle failures | 99%
C-027 | syn | Measure roles, calls, usage and duration | 99%
C-028 | syn | Combine coverage, disproof and deletion tests | 97%
C-029 | 4 | Recorded inputs make isolation boundaries inspectable | 98%
C-030 | 4 | Untrusted evidence cannot control pipeline behavior | 99%
