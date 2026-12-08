# Merge log

Base: Variant 2 (`variant-2-original.md`). Plan: `refactor-plan.md`. Output: `../merged-card.md`.

| Change | Applied | Where in merged-card.md | Notes |
|--------|---------|-------------------------|-------|
| C-1 one findings structure, one grade scale, no Severity column | Applied | Header (grade scale line); every finding section carries id, grade, class, claim, citations; N-05 alone carries [INFERRED] | Kept the base card's one-section-per-finding layout; the PLAN/PKG key is at the top |
| C-2 merge R1-01 and R2-01 into F-01 Blocking (Missing) with plan lines 132-133 and source.md:68 | Applied | F-01 | Provenance: both V1 and V2 |
| C-3 add R1-02 as F-02 Medium with Variant 1's dissent | Applied | F-02 (Dissent line) | Provenance: V1, grade by V2 evidence |
| C-4 add R1-03 as F-03 Medium, widened by INV-005 | Applied | F-03 | Provenance: V1, INV-005; agent_template_analysis.md:684 cited as in the plan |
| C-5 keep R2-04 as F-04 Medium; R2-02, R2-03, R2-05, R2-06, R2-07 as N-01 to N-05; add INV-008 and INV-012 as N-06 and N-07 | Applied | F-04; N-01 to N-07 | N-05 keeps [INFERRED] |
| C-6 drop the "sound" claim that every removal search passes | Applied | "What I checked and found sound" (first-review F-01 and F-06 bullet and its three sub-bullets omitted; a one-line note says it was withdrawn) | The other sound claims are kept |

## Other handling

- Base card text for the sound section and "Not checked" kept as written, except that first-review ids are labelled "first review" so they do not clash with the F-ids of this card.
- The base card's `location` and `tag` fields were folded into the plan's citations; the plan's citation strings were used as given.
- No finding, citation or line number was added beyond the plan, the variants and the probe.

## Differences between merged-card.md and the plan

None expected; none found. The card holds F-01 to F-04 and N-01 to N-07 (11 findings) with the plan's grades, classes, claims and citations.
