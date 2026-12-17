# Base Selection

Method note: the scores below were computed by the orchestrator in one context from the three variants and the debate files. The two-pass position-bias check was done by evaluating in input order (V1, V2, V3) and in reverse order in the same context; that is weaker than two independent passes. No verdict changed between passes. The 30-criterion rubric is applied as dimension subtotals with the evidence named below, not as a 30-row table.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 | V2 | V3 | Basis |
|--------|--------|----|----|----|-------|
| Requirement coverage (3 success criteria + 5 open questions of the seed brief) | 0.30 | 0.94 | 0.94 | 0.88 | V3 gives no owner for option (c) beyond "outside this issue" |
| Internal consistency | 0.25 | 0.95 | 0.85 | 0.90 | V2: "no fail-open" vs its legacy fallback; sized "about 25 lines" vs an unverified history read. V3: lock claimed over private helpers |
| Specificity ratio | 0.15 | 0.90 | 0.88 | 0.80 | V3 uses more abstract phrasing in FR text |
| Dependency completeness | 0.15 | 0.90 | 0.90 | 0.90 | V1 fixture audit untraced; V2 events reader conditional |
| Section coverage | 0.15 | 1.00 | 1.00 | 0.50 | V3 has about half the H2 sections |
| **quant_score** | | **0.940** | **0.912** | **0.819** | |

## Qualitative Scoring (50% weight)

| Dimension (5 criteria each) | V1 | V2 | V3 | Evidence |
|---|---|---|---|---|
| Completeness | 5 | 5 | 5 | All name files, tests, docs, limits |
| Correctness | 4 | 3 | 4 | V1: empty-evidence guess (conceded). V2: unverified history read, fallback (conceded). V3: lock over private helpers (conceded) |
| Structure | 5 | 5 | 3 | V3 has no separate files section |
| Clarity | 5 | 5 | 4 | |
| Risk coverage | 4 | 4 | 3 | V1 and V2 give rollback and migration; V3 gives deployment risk and rollback in prose |
| Invariant and edge-case coverage | 3 | 3 | 5 | V3: refusal side-effect assertions, symlink, revoked-with-`.ok`, release-versus-revoke |
| **Total / 30** | **26** | **25** | **24** | |
| **qual_score** | **0.867** | **0.833** | **0.800** | |

Edge-case floor (needs at least 1/5): all three pass.

## Combined Scoring

| Variant | 0.5 x quant + 0.5 x qual |
|---|---|
| V1 (architect) | 0.903 |
| V2 (refactorer) | 0.872 |
| V3 (qa) | 0.810 |

Margin between V1 and V2: 3.1 points, inside the 5% band. Tiebreaker level 1 (debate performance): V1 won or shared the win on C-003, C-005, X-001, X-002, X-003 and conceded C-002, C-006; V2 conceded C-003, C-005 and its legacy fallback. V1 wins the tiebreak.

## Selected Base: Variant 1 (architect)

- Selection rationale: highest combined score, best debate record, no unverified claims on the critical path, and the only variant with a does-not-stop list, extension seams and a docs-marker test.
- Strengths to preserve: single approver policy point (`_is_allowed_actor`), no guard edit, FR-8 docs list, FR-9 pre-deploy check, six-item limits list, rollback by revert.
- Strengths to incorporate from others: check inside `release()` itself (V2, V3); row check before `.ok` handling (V3); named refusal words (V2); end-to-end guard chain test and sampling contract and revoke-after-release limit (V3); decision record and the owner-facing follow-up text for the event-time idea (V2); revoke-old-rows step (V3).
