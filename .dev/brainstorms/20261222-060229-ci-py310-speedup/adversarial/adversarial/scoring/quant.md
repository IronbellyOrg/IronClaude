# Quantitative layer (scoring-protocol A.1), variants A, B, C

Script: `.dev/brainstorms/20261222-060229-ci-py310-speedup/adversarial/adversarial/scoring/quant.py` (rules in its header). Output: `quant.json`. Two runs of `uv run --no-project python -I quant.py` gave byte-identical output.

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC Requirement Coverage | 0.30 | 0.8750 | 1.0000 | 1.0000 |
| IC Internal Consistency | 0.25 | 0.9862 | 0.9934 | 1.0000 |
| SR Specificity Ratio | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| DC Dependency Completeness | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| SC Section Coverage | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| **quant_score** | | **0.9591** | **0.9984** | **1.0000** |

## RC
- Source set used: 8 items from the seed brief: the 4 ids REQ-1420001..REQ-1420004 plus its 4 Success Criteria bullets (the seed text itself names only REQ-1420002 to 004; the id set of four was fixed by the task).
- Id rule: exact string found in the variant. All three variants hit all 4 ids (each quotes them in section 10).
- Bullet rule: a bullet counts if one 3-word window of it (at least 2 non-stopword words) appears as 3 consecutive words in the variant.
- A: 7/8. It misses the regression-gate bullet (`make test`, `make lint`, `make verify-sync`; 0 of 11 windows found). B: 8/8. C: 8/8.

## IC
- IC = 1 - internal contradictions / scorable claims. Claims = statements with a concrete indicator and no vague indicator: A 145, B 152, C 46.
- Contradictions counted are same-variant only, from the diff-analysis X rows: A 2 (X-006 the 0.5 to 0.9 s per run figure against 402 s; X-008 ledger actions "drop, merge, move" against S-03 "fewer runs"), B 1 (X-006 "about 4 minutes" against 402 worker-seconds), C 0.
- X-001 (B), X-002, X-003, X-004, X-007 are cross-variant disagreements. X-005 and X-001 are claims contradicted by the repo (A and B for X-005, B for X-001), not internal conflicts, so they are not in IC. Sensitivity if they were counted: A 0.9793, B 0.9803, C 1.0000 (`ic_if_external_errors_counted` in the JSON).
- A manual pass over the three variants found no further internal conflict (the arithmetic in A and B checks out).

## SR
- Formula block of A.1: concrete / (concrete + vague), counted over statements. Statements: non-heading, non-frontmatter lines, table rows as one statement, other lines split into sentences, minimum 5 words (A 299, B 301, C 278).
- Concrete = digit (ids like FR-001 removed first), backtick span, URL, named entity from a fixed list, or a threshold word. Vague = the A.1 word list.
- A: 145 concrete, 0 vague. B: 152, 0. C: 46, 0. No statement contains an A.1 vague word, so SR is 1.0 for all three.
- A.1 also words SR as concrete statements over all substantive statements. That reading (not used for the score) gives A 0.485, B 0.505, C 0.166 (`sr_alt_concrete_over_substantive`).

## DC
- References: ids FR, NFR, S, D, G, R, B (occurrences other than their definition line) plus "section N" mentions. REQ ids and URLs are excluded as external.
- A: 141/141 resolved (119 id references, 22 section references). B: 128/128 (110 + 18). C: 18/18 (18 id references, no section references).
- Definition = bold id at line start, heading id, table first cell, or "- G1." bullet. No unresolved reference in any variant.

## SC
- H2 headings: A 10, B 10, C 10; max 10, so all 1.0. All three have the same ten sections.

## Limits
These counts cannot see: whether a statement is true (the repo contradictions X-001 and X-005 are invisible), whether a requirement is covered in substance rather than by shared words or ids, vague wording outside the short A.1 word list (so SR is saturated at 1.0), prose-level contradictions without a flagged X row, and references by term or name ("see the ledger"). C is penalised by nothing here although it states fewer numbers (46 claims against 145 and 152), because IC and SR are ratios; C's score rests on the zero contradiction count, and its IC and SR values are the least informative of the three.
