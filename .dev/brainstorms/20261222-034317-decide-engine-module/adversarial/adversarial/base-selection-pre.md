# Base Selection

## Quantitative Scoring (50% weight)

Inputs: the three blind variants (`blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`), the 12 source requirements (the six REQ-1041001..006 acceptance criteria of `.dev/issues/1041/issue-summary.md` plus the six Success Criteria bullets of `seed-brief.md`), and the contradiction rows X-001..X-010 of `diff-analysis.md`. Text was normalised (backticks and asterisks stripped, whitespace collapsed, lower-cased) before matching. The counting script is `/tmp/adv1041-score/quant.py`; it reads only the three variant files.

| Metric | Weight | Variant A | Variant B | Variant C |
|--------|--------|-----------|-----------|-----------|
| RC Requirement Coverage | 0.30 | 0.916667 (11/12) | 1.000000 (12/12) | 1.000000 (12/12) |
| IC Internal Consistency | 0.25 | 1.000000 (0 contradictions) | 1.000000 (0 contradictions) | 1.000000 (0 contradictions) |
| SR Specificity Ratio | 0.15 | 1.000000 (96 concrete, 0 vague) | 1.000000 (52 concrete, 0 vague) | 1.000000 (63 concrete, 0 vague) |
| DC Dependency Completeness | 0.15 | 1.000000 (17/17) | 1.000000 (12/12) | 1.000000 (5/5) |
| SC Section Coverage | 0.15 | 1.000000 (9/9) | 1.000000 (9/9) | 1.000000 (9/9) |
| quant_score | 1.00 | 0.975000 | 1.000000 | 1.000000 |

Weighted sum for A: 0.30 x 0.916667 + 0.25 + 0.15 + 0.15 + 0.15 = 0.275 + 0.700 = 0.975. B and C: 0.30 + 0.25 + 0.15 + 0.15 + 0.15 = 1.000.

### Computation details

**RC (12 requirements).** A requirement counts as matched when its ID (`REQ-1041nnn`) is found, or when a fixed keyword phrase of 3 or more consecutive words from the requirement text is found (case-insensitive, after normalisation). Phrases per requirement are listed in `quant.py`. Compound success criteria (SC-5 manifest guard: stage tuple plus the 13 manifests; SC-6 the four make/pytest commands) need every part to match.
- Variant A matches 11 of 12. It misses SC-6: the file has 0 hits for `make verify-sync`, 0 for `make lint` and 0 for `tests/cli/reflect`. It matches REQ-1041005 only by ID (section 4: "The REQ-1041005 scope check covers `src/` and `tests/`"), which is the protocol's mechanical rule; the substantive gap is the reason COMP-1 is NOT MET for A.
- Variant B matches all 12 (REQ-1041006 and the four commands in section 7; the 13 manifests in section 6).
- Variant C matches all 12 (REQ-1041001..006 are mapped by ID in section 7; the four commands in section 7).

**IC.** IC = 1 - contradictions / scorable claims. Scorable claims are the substantive non-heading lines (bullets, table rows): A 108, B 55, C 81. The X-001..X-010 rows of `diff-analysis.md` are cross-variant disagreements (for example X-001 first or all failures, X-003 whether the 13 manifests can be identified), not contradictions inside one variant. The two rows that look intra-variant were checked and rejected: X-008 (C says to freeze output "before either production edit" while commit 1 also carries the decide edit) is an order-of-work step plus a slicing choice, not two opposing claims; X-002 (C extends `check_citation_file` whose docstring says "Advisory, never raises") is a code fact C does not contradict in its own text. Real intra-variant contradictions: 0 for A, B and C, so IC = 1 for all.

**SR.** Per `scoring-protocol.md` A.1 detail formula SR = concrete / (concrete + vague). A substantive line is concrete when it carries a number, a backticked identifier or path, a file name or `file:line` anchor, a hash or "exactly"; it is vague when it contains one of the protocol's markers (appropriate, as needed, properly, adequate, should consider, might, various, etc., best practices, industry standard). Vague lines found: 0 in each variant, so SR = 1 for all three. For information only, the table-form ratio concrete / all substantive lines is A 0.8889 (96/108), B 0.9455 (52/55), C 0.7778 (63/81); it is not used in the score.

**DC.** References counted: `section N` cross-references (resolved when a `## N.` heading exists) and test or label IDs referenced outside their defining cell or bullet (A: 5.1a to 5.3e and 6a to 6c; B: T1 to T9, G1 to G3, 1a). External references (issue body "G2" in A, REQ ids, story line numbers, URLs) are excluded. A 17 of 17 resolve, B 12 of 12, C 5 of 5; no dangling reference.

**SC.** H2 headings per variant: A 9 (sections 1 to 8 plus "Out of scope"), B 9, C 9. Max is 9, so each variant scores 9/9 = 1.
