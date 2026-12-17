# Qualitative scoring, pass 1 (forward order A, B, C), orchestrator

M = MET, N = NOT MET. Rubric: the 30-criterion additive binary rubric of the adversarial protocol, read for requirement specifications ("probability and impact" is read as "the consequence of each risk is stated").

| Code | Criterion | A | B | C | Evidence (CEV, short) |
|------|-----------|---|---|---|----------------------|
| CO1 | Covers all explicit requirements | M | M | M | All five questions answered; FRs map to the brief's success criteria |
| CO2 | Edge cases and failure scenarios | M | M | M | A FR-7 release-failed; B FR-4 zero or several rows, FR-6; C FR-3 freshness, FR-5 readback |
| CO3 | Dependencies and prerequisites | M | M | M | Each names Run, Dispatch identity and the contract lines it relies on |
| CO4 | Success or completion criteria | M | M | M | A FR-10 and fixture test; B tests and Run check line; C FR-8 and tests |
| CO5 | Out of scope stated | M | M | M | Section 3 in all three |
| CR1 | No factual errors or hallucinated claims | M | N | M | B: "149 retained" (README gives 175), says the sweep "already treats as releasable" the pair; A and C citations checked true |
| CR2 | Approaches feasible with stated constraints | M | M | N | C Q5 needs `handed-off`, impossible for a work agent (lines 425-439); C Q3 needs an unverified retain operation |
| CR3 | Terminology consistent | M | M | M | |
| CR4 | No internal contradictions | N | N | N | A X-006 (zero unaccounted vs its own exclusions); B X-005 (recommends same yes, risks argue against); C Q3 (retention without permission vs verified retention only via Orca readback) |
| CR5 | Claims supported by evidence or rationale | M | M | M | Citations or UNVERIFIED flags present |
| ST1 | Logical section ordering | M | M | M | Required five headings in order |
| ST2 | Consistent hierarchy depth | M | M | M | |
| ST3 | Separation of concerns | M | M | M | |
| ST4 | Navigation aids | M | M | M | FR numbering and named tests |
| ST5 | Follows artifact-type conventions | M | M | M | |
| CL1 | Unambiguous language | M | M | N | C uses "meaningful", "relevant", "conservatively" without a test |
| CL2 | Concrete rather than abstract | M | M | N | C tests are idea-level, no names |
| CL3 | Each section has a clear purpose | M | M | M | |
| CL4 | Domain terms defined on first use | M | M | M | All rely on the contract's own vocabulary |
| CL5 | Actionable next steps | M | M | M | |
| RK1 | At least 3 risks with their consequence | M | M | M | |
| RK2 | Mitigation for each risk | M | N | M | B: "leaves some reclaimable rows by design" has none |
| RK3 | Failure modes and recovery | M | M | M | |
| RK4 | External dependency failure considered | M | M | M | Orca syntax and behaviour UNVERIFIED in all |
| RK5 | Monitoring or validation mechanism | M | M | M | A FR-10, B Run check line, C FR-8 |
| IV1 | Collection boundaries (empty, single, max) | N | M | M | A has no zero-or-several rule in the variant; B FR-4; C FR-2 and FR-8 paging |
| IV2 | State across component boundaries | M | M | M | |
| IV3 | Guard condition gaps | M | M | M | |
| IV4 | Count divergence | M | M | M | |
| IV5 | Interaction effects | M | M | M | |

Subtotals: A: CO 5, CR 4, ST 5, CL 5, RK 5, IV 4 = 28 of 30. B: CO 5, CR 3, ST 5, CL 5, RK 4, IV 5 = 27 of 30. C: CO 5, CR 3, ST 5, CL 3, RK 5, IV 5 = 26 of 30.
