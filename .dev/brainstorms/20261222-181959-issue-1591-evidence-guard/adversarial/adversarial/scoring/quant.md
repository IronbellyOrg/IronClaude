# Quantitative layer (Step 3, 50% weight): working

Protocol: `/home/coder/.claude/skills/sc-adversarial-protocol/refs/scoring-protocol.md` section A.1.
Variants: `.../adversarial/adversarial/blind/variant-A.md` (258 lines), `variant-B.md` (176), `variant-C.md` (186).
Source for RC: `.dev/brainstorms/20261222-181959-issue-1591-evidence-guard/seed-brief.md` (no FR/NFR ids, so the section-level topic rule of A.1 is used).
Counts were taken by shell (grep, awk, wc) in one batched, read-only Bash call each; the commands are listed under each metric.

## Results

| Variant | RC | IC | SR | DC | SC | quant_score |
|---|---|---|---|---|---|---|
| variant-A | 1.0000 | 0.9926 | 1.0000 | 1.0000 | 1.0000 | 0.9982 |
| variant-B | 1.0000 | 0.9904 | 1.0000 | 1.0000 | 0.5882 | 0.9358 |
| variant-C | 1.0000 | 1.0000 | 0.9947 | 1.0000 | 0.5294 | 0.9286 |

quant_score = RC*0.30 + IC*0.25 + SR*0.15 + DC*0.15 + SC*0.15.
A = 0.30 + 0.248162 + 0.15 + 0.15 + 0.15 = 0.998162.
B = 0.30 + 0.247596 + 0.15 + 0.15 + 0.088235 = 0.935831.
C = 0.30 + 0.25 + 0.149202 + 0.15 + 0.079412 = 0.928614.

Note: RC, SR and DC saturate (all near 1.0) for all three variants, so the ranking is driven by SC (section count) and a one-claim difference in IC.

## RC: requirement coverage (18 items, R-01..R-18)

Item list = 7 Constraints bullets (R-01..R-07) + 5 Success Criteria bullets (R-08..R-12) + the 6 issue points listed in the first Success Criteria bullet (R-13..R-18).
Match rule: variant has a section or requirement that addresses the item. Evidence is the section heading or id.

| Id | Source item | A (evidence) | B (evidence) | C (evidence) |
|---|---|---|---|---|
| R-01 | Constraint: do not change the always-staged rule | match: `## 9. Point 6`, section 16 non-goals | match: FR-050, `## 9. Non-goals` | match: FR-010, `## Rollout, rollback and non-goals` |
| R-02 | Constraint: `src/superclaude/` is source of truth, `.claude/` generated, no `src/` paths in primitives | match: NFR-006, section 6 intro (`make sync-dev`), section 2 | match: NFR-004, slice S3 (`make sync-dev`) | match: `## Rollout...` slice 6 (`make sync-dev`, installed paths) |
| R-03 | Constraint: no secret in summary, archive or log copy | match: FR-005, NFR-008 | match: FR-007, NFR-003 | match: FR-006, `## Non-functional requirements and operations` (secret paragraphs) |
| R-04 | Constraint: summary keeps cited lines or citation rewritten | match: `## 5` citation rule, AC-04 | match: FR-018, FR-019, AC-8 | match: FR-004, FR-011, `## Summary and archive contracts` (citation map) |
| R-05 | Constraint: failed archive never loses only copy, no silent bulky pass | match: NFR-005, FR-011, FR-019, `## 15` | match: FR-004, FR-006, NFR-002, `## 8` | match: FR-002, FR-006, `## Non-functional requirements and operations` |
| R-06 | Constraint: no history clean-up, no new storage service | match: `## 16. Non-goals` | match: `## 9. Non-goals` | match: `## Rollout, rollback and non-goals` (Non-goals) |
| R-07 | Constraint: `.gitignore` re-allow and 1000 KB check set deliberately, changes need a reason | match: `## 7` "Relationship to existing guards", section 3 A2/A3 | match: FR-034, rejected alternative B | match: `## Mechanical enforcement and staging` (keep re-allow, keep 1000 KB) |
| R-08 | SC: six issue points each answered with a decision | match: `## 1. Decision summary` | match: `## 2. Chosen design` + Point 1..6 | match: `## Background, decisions and risks` ("The six decisions are") |
| R-09 | SC: full gate run gives a summary of tens of lines | match: AC-01 (300 lines or fewer), `## 5` | match: AC-1, NFR-005 ("tens of lines") | match: `## Summary and archive contracts` (30-80 lines, 200 max), first acceptance bullet |
| R-10 | SC: guard test fails before, passes after; rejects bulky log and retry prompt copy; allows summary | match: AC-02, `## 14` `test_guard_refuses_bulky_evidence.py` red first | match: AC-2, AC-3, T-G1 | match: `## Acceptance criteria and test plan` (write guard regression first, observed red) |
| R-11 | SC: progress.md and ledger citations still resolve | match: AC-04 | match: FR-018, AC-8 | match: FR-004, FR-011, acceptance bullet 2 |
| R-12 | SC: `make test`, `make lint`, `make verify-sync` green | match: AC-08 | match: AC-7, Regression gate | match: "Regression gates are `make test`, `make lint` and `make verify-sync`" |
| R-13 | Point 1: where evidence goes, backup, pointer | match: `## 4. Point 1` | match: `### Point 1` under `## 3` (FR-001..FR-007) | match: FR-001, FR-002, `## Summary and archive contracts` (archive reference) |
| R-14 | Point 2: summary contents for test, lint, review, retry | match: `## 5. Point 2` | match: `### Point 2` (FR-010..FR-017) | match: `## Summary and archive contracts` |
| R-15 | Point 3: every producer by search | match: `## 6. Point 3` (P1-P14) | match: `### Point 3` (FR-020..FR-029) | match: `## Producer coverage` |
| R-16 | Point 4: mechanical guard | match: `## 7. Point 4` | match: `### Point 4` (FR-030..FR-034) | match: `## Mechanical enforcement and staging` |
| R-17 | Point 5: whether `-v` stays | match: `## 8. Point 5`, FR-020 | match: `### Point 5`, FR-040 | match: FR-009 |
| R-18 | Point 6: fit with always-staged rule | match: `## 9. Point 6` | match: `### Point 6`, FR-050 | match: FR-010, `## Mechanical enforcement and staging` (staging) |

Keyword cross-check (`grep -ciE '<pattern>' variant-X.md`, counts A/B/C; every count is at least 1):
```
R-01 A=3 B=3 C=3   always-staged
R-02 A=1 B=1 C=1   sync-dev
R-03 A=3 B=4 C=10  secret
R-04 A=9 B=6 C=9   citation
R-05 A=5 B=5 C=3   fail(s)? closed|fail closed|only (complete |safe complete )?copy
R-06 A=2 B=2 C=2   non-goals|no new storage
R-07 A=4 B=1 C=1   check-added-large-files
R-08 A=2 B=1 C=1   decision summary|six decisions|chosen design
R-09 A=8 B=3 C=1   tens of lines|300 lines|400 lines|30-80 lines
R-10 A=2 B=1 C=1   red first|fails before|old wiring|fails on the base
R-11 A=2 B=2 C=10  resolve
R-12 A=4 B=2 C=2   verify-sync
R-13 A=44 B=11 C=60 archive|spool
R-14 A=4 B=1 C=5   summary contract|contracts|Body by kind
R-15 A=21 B=9 C=19 producer
R-16 A=30 B=13 C=21 guard|policy
R-17 A=4 B=4 C=1   addopts
R-18 A=3 B=3 C=4   always-staged|staging rule
```
RC_A = 18/18 = 1.0000; RC_B = 18/18 = 1.0000; RC_C = 18/18 = 1.0000.

## IC: internal consistency

Claim rule (same for all variants, deterministic): a unit is every non-blank line that is not a heading, not inside a code fence, not a table separator row and not a table header row (the row just above a separator). A unit is a scorable claim when it contains a digit or one of the words `must|never|always|refus|only|at most|exit|not |no `. Command: `awk -f claims.awk variant-X.md` (script in a private `/tmp` batch dir, removed after the run).

| Variant | units | claims |
|---|---|---|
| A | 151 | 136 |
| B | 107 | 104 |
| C | 120 | 112 |

Limit: prose paragraphs count as one unit per line, so variant C (long paragraph lines) is under-counted against A and B.

Contradictions found by reading each variant for opposing claims about one subject (checked for requirement-constraint conflicts, size caps, line layouts and slice order):

- A: 1. Line 72 (kind `diff`) keeps "the whole diff when it is 400 lines or fewer", but line 76 and FR-008 (line 157) cap every summary at "300 lines and 48 KiB". A diff of 301 to 400 lines breaks the cap. Not counted as contradictions: line 50 states `saved-paths.txt` lists original paths (V) while line 51 says whether it lists each tar member is UNVERIFIED (different scope); the advisory CI job (line 121, slice S5) versus "the job that settles the result" (line 14) is explained in the text.
- B: 1. Line 58 defines the common header for every summary (line 1 `evidence-summary: v1 kind=<kind>`, line 2 `argv:` or `source:`, line 4 the pointer, also FR-005 line 52). Line 66 (FR-015, kind prompt) makes line 1 the start sha and line 2 `slots: elided`, and FR-030 (line 92) tests "line 2 is not `slots: elided`". The two line layouts cannot both hold for a prompt summary. Not counted: FR-050 (line 109) "keep the rule word for word" while `managed-workspace.md:36` gains one sentence (an addition, not an opposing claim).
- C: 0 found.

IC_A = 1 - 1/136 = 0.9926. IC_B = 1 - 1/104 = 0.9904. IC_C = 1 - 0/112 = 1.0000.

## SR: specificity ratio

Patterns (grep -o, counted by `wc -l`, run on the whole file; headings and metadata not stripped, so counts are a slight over-count for all three):
```
num+unit : [0-9][0-9,]*(\.[0-9]+)? ?(KiB|MiB|KB|MB|ms|s|lines|line|bytes|files|commits|paths|%|hex|hours|days|week|seconds)\b
file:line: \.[a-z]{1,5}:[0-9]+
named id : `[^`]+`      (every backticked identifier, path, command or flag)
vague    : appropriate|as needed|properly|adequate|should consider|\bmight\b|various|etc\.|best practices|industry standard   (grep -oiE)
```
| Variant | num+unit | file:line | named ids | concrete total | vague |
|---|---|---|---|---|---|
| A | 35 | 59 | 379 | 473 | 0 |
| B | 36 | 63 | 328 | 427 | 0 |
| C | 18 | 50 | 119 | 187 | 1 (`adequate`, "not an adequate red test") |

SR_A = 473/473 = 1.0000. SR_B = 427/427 = 1.0000. SR_C = 187/188 = 0.9947.
The vague-phrase list of A.1 is short, so SR does not separate the variants.

## DC: dependency completeness

Reference tokens (`grep -noP`): `\b(FR|NFR|AC|OQ)-[0-9]+\b`, `(?<!T-)\b[SPQCEGX][0-9]+\b`, `[Ss]ections? [0-9]+` (section refs are normalized to `SECn`). Definitions: A bullets `- **FR|NFR|AC-nn`, table rows `| P|E|G|X<n>`, numbered slice lines `S<n>`, bullets `- **Q<n>`, numbered H2 headings (for `section N`); B bullets `- **FR|NFR|AC|OQ-n`, table rows `| FR-nnn |` and `| C<n> |`, slice lines `S<n>`, inline `**FR-010**`; C the `(FR-nnn)` tag at the start of each requirement bullet. Each token occurrence at its own defining site is not counted as a reference (definition count subtracted from both numerator and denominator).
External tokens excluded by line (names that belong to other documents, not to the variant): A line 86 `Q6` (retry.md "raw Q6 output"), line 127 `P5`/`P6` (pre-push hook stages), line 237 `Q0` (x2); B lines 15 `Q6`, 18 `P5`/`P6`, 42 `P5`, 100 `P5`, 101 `P6`. A `T-G1`-style test ids in B are excluded by the `(?<!T-)` guard.

| Variant | occurrences | external excluded | defined items | total refs | resolved | unresolved |
|---|---|---|---|---|---|---|
| A | 151 | 5 | 72 (+17 section headings) | 74 | 74 | none |
| B | 137 | 7 | 67 | 63 | 63 | none |
| C | 24 | 0 | 12 | 12 | 12 | none |

A section refs: section 6, 4, 5, 5, 7, 7, 6, 14 (all resolve to numbered H2 headings). First run of this count found 8 NFR ids in A and FR-010 in B unresolved; the cause was the definition regex (bullet `**NFR-001 Speed:**` and inline `**FR-010**`), fixed and re-run, the table above is the re-run.
DC_A = 74/74 = 1.0000. DC_B = 63/63 = 1.0000. DC_C = 12/12 = 1.0000. (Variant C has few cross-references, so its 1.0 rests on a small sample.)

## SC: section coverage (`grep -c '^## '`)

| Variant | H2 headings | SC |
|---|---|---|
| A | 17 | 17/17 = 1.0000 |
| B | 10 | 10/17 = 0.5882 |
| C | 9 | 9/17 = 0.5294 |

H2 headings, A: Decision summary, Architecture, Rejected alternatives, Point 1 to Point 6 (6 headings), Functional requirements, Non-functional requirements, Acceptance criteria, Rollout slices, Test plan, Risks and rollback, Non-goals, Open questions. B: Root cause, Chosen design, Functional requirements, Non-functional requirements, Acceptance criteria, Rollout slices, Test plan, Risks and rollback, Non-goals, Open questions. C: Background decisions and risks, Functional requirements, Summary and archive contracts, Producer coverage, Mechanical enforcement and staging, Non-functional requirements and operations, Acceptance criteria and test plan, Rollout rollback and non-goals, Open questions.

## One line per metric per variant

- A RC 1.0000 | IC 0.9926 | SR 1.0000 | DC 1.0000 | SC 1.0000 | quant 0.9982
- B RC 1.0000 | IC 0.9904 | SR 1.0000 | DC 1.0000 | SC 0.5882 | quant 0.9358
- C RC 1.0000 | IC 1.0000 | SR 0.9947 | DC 1.0000 | SC 0.5294 | quant 0.9286
