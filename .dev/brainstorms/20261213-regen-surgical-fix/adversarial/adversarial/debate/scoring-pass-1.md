# Scoring pass 1 (order A, B, C)

Evaluator pass 1. Order kept: `blind/variant-A.md` was read and scored in full before `blind/variant-B.md` was opened, and B before `blind/variant-C.md`. Inputs also read: `scoring-brief.md`, `seed-brief.md`, `diff-analysis.md`, `invariant-probe.md`, `debate/round-1-{A,B,C}.md`, `debate/round-2-{A,B,C}.md`, `debate/round-3-A.md`. Variants are scored as generated, not as amended in the debate. Repository facts re-checked in this pass (working tree at 5d639ea68): `tests/skills/test_workflow_remediation.py:1100-1104` (clamp-sentence pin), `tests/skills/test_worker_contract.py:4639` (O8 prefix check), `tests/skills/test_review_severity_mapping.py:129` (pinned "no issue is created without the user's answer"), `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1067-1078` (a contract with no verdict and no digest is `unreviewed`, not refused).

## Quantitative scoring

Method (all counts run with the shell on the three blind files; headings, lines starting with `#`, are skipped):

- `SR`: concrete = `grep -v '^#' | grep -oE '[0-9]+' | wc -l` (numbers, dates, line numbers) plus `grep -oE '`[^`]+`'` (exact names, flags, keys, paths); vague = `grep -oiE '\b(appropriate|as needed|properly|adequate|should consider|might|various|best practices)\b|etc\.'`.
- `IC`: claims = table data rows (table lines minus header and separator lines) plus non-table lines carrying a `file:line` citation; contradictions found by reading (listed below).
- `DC`: internal references = row/risk/question ids (`R<n>`, `K<n>`, `Q<n>`, `OQ-<n>`), `row N`, `step N` and `section N` references that point at this document (references to `refs/remediation.md` sections, `REQ-...` ids and the dialogue are external and excluded; a reference to a ref section whose new content the variant itself defines counts as internal and resolves only if that content is present).
- `SC`: H2 count (`grep -c '^## '`) divided by the maximum (10).
- `RC`: the 15 topics are scored in the coverage table after the three variant tables.

### Variant A

| Metric | Counts | Value |
|---|---|---|
| RC | 14 of 15 topics covered (misses SC1) | 0.9333 |
| IC | 103 claims (69 table rows + 34 cited lines), 2 contradictions | 0.9806 |
| SR | concrete 975 (521 numbers + 454 code spans), vague 0 | 1.0000 |
| DC | 88 internal refs (70 R/K/Q ids, 7 section, 5 row, 6 step), 0 unresolved | 1.0000 |
| SC | 10 H2 / 10 | 1.0000 |
| **quant_score** | 0.30*0.9333 + 0.25*0.9806 + 0.15*1 + 0.15*1 + 0.15*1 | **0.9751** |

A contradictions: (1) truth-table row 18 (owner order prints `regenerate` at a later review) against section 3 step 3 ("it can only print `none`, `medium`, `surgical` or `escalate`") and the O8 text ("a full regenerate is chosen only after the first review"); (2) row 19 (forced `none`, F and B "any", printed `none`, R5) against R3, which runs before R5 and regenerates a first review with B > 6 (row 7 shows R3 beating a force).

### Variant B

| Metric | Counts | Value |
|---|---|---|
| RC | 13 of 15 topics covered (misses SC1, OQ-7) | 0.8667 |
| IC | 87 claims (58 table rows + 29 cited lines), 2 contradictions | 0.9770 |
| SR | concrete 934 (490 numbers + 444 code spans), vague 0 | 1.0000 |
| DC | 31 internal refs (7 OQ ids, 10 section, 4 row, 10 step), 1 unresolved | 0.9677 |
| SC | 10 H2 / 10 | 1.0000 |
| **quant_score** | 0.30*0.8667 + 0.25*0.9770 + 0.15*1 + 0.15*0.9677 + 0.15*1 | **0.9494** |

B contradictions: (1) section 1 "Every signal fails toward `surgical`, never toward `regenerate`, so a coordinator that forgets one flag can at worst lose a regeneration" against section 9 risk 1 "The consequence is then a possible regeneration after a surgical cycle"; (2) section 1 Notes "S3 forbids a fourth review" against the same paragraph's "the longest chain is review 1 (regenerate), review 2, cycle 1, review 3, cycle 2, review 4". Unresolved reference: section 9 risk 1 cites "the rule in section 2a that the coordinator prints the four flags with each route call"; the section 2a content the variant defines (section 6) holds step 6 and one sentence, no such rule.

### Variant C

| Metric | Counts | Value |
|---|---|---|
| RC | 14 of 15 topics covered (misses OQ-7) | 0.9333 |
| IC | 90 claims (66 table rows + 24 cited lines), 0 contradictions found | 1.0000 |
| SR | concrete 554 (453 numbers + 101 code spans), vague 1 ("might", section 9 item 3) | 0.9982 |
| DC | 5 internal refs (section 1, 2, 5, 8; step 4), 0 unresolved | 1.0000 |
| SC | 10 H2 / 10 | 1.0000 |
| **quant_score** | 0.30*0.9333 + 0.25*1 + 0.15*0.9982 + 0.15*1 + 0.15*1 | **0.9797** |

Note: C's absolute paths add 71 `1319` number tokens; removing them gives SR 483/484 = 0.9979, which changes no ranking.

### RC topic coverage (cite = where the topic is settled)

| Topic | A | B | C |
|---|---|---|---|
| P1 regen only at first review, cap retired | yes: R3/R10 need `first_review`; "`REGEN_CAP` is removed" (1.2) | yes: `first` derivation; "Delete `REGEN_CAP`" (1) | yes: F definition; "Remove `REGEN_CAP`" (1) |
| P2 one Medium pass + one final review outside cap | yes: section 3 steps 6-8 | yes: section 3 steps 6-7 | yes: section 3 steps 6-8 |
| P3 first review B0 M>=10 regenerates | yes: R7, row 3 | yes: row 3 | yes: automatic row "First review crosses Medium threshold" |
| P4 S2 wording, implement keeps its rule | yes: section 5 S2 and Medium bullet | yes: section 5 | yes: section 5 S2 "This exception does not change `/sc:implement`" |
| SC1 REQ-1319001..010 each named | no: no `REQ-` id in the file | no: only REQ-1319004 and 008 | yes: section 7 rows name 001 to 010 |
| SC2 six fail-today tests | yes: `test_route_issue_cases` | yes: `test_route` rows, `test_route_medium_pass`, rows 3, 9, 11, 13 | yes: boundaries, later-never-regenerate, medium single-use rows |
| SC3 pytest, lint, verify-sync, implement tests untouched | yes: section 8 Verification | yes: section 8 Verification | yes: section 8 commands and scope inspection |
| OQ-1 first-review signal, `--revise`, `regenerations: 3` | yes: section 2, row 22, K2 | yes: four signals, row 19, OQ-3 | yes: F with vetoes; `--revise` paragraph (2) |
| OQ-2 `medium` route vs flag | yes: `PRINTED_ROUTES`, K7, `place --pass` | yes: Output paragraph, `place --route` | yes: `medium` internal route, forced tuple separate |
| OQ-3 state of Medium-pass use, cycle carry | yes: section 2 table | yes: section 2 table | yes: section 2 table |
| OQ-4 `REGEN_CAP`, `regenerations`, `owner_order` | yes: 1.2 decisions | yes: section 1 paragraphs | yes: section 1 lines on G and O |
| OQ-5 reviser | yes: section 4 one agent, two briefs | yes: section 4 | yes: section 4 `pass_kind` |
| OQ-6 wording copies, severity tests | yes: section 5 copies table | yes: section 5 tables | yes: section 5 inventory and dispositions |
| OQ-7 single source and its pin | yes: `test_remediation_ref_rows_match_route` | no: pins ref text only, no script-ref agreement | no: pins wording copies only, no script-ref agreement |
| OQ-8 issue 905 and G1 docs | yes: Q4 (905 outside), G1 docs in section 8 | yes: OQ-6 "Out of scope here", section 8 | yes: section 10 (905 outside), section 5 docs |

## Qualitative scoring

### 1. Completeness

| Criterion | A | B | C |
|---|---|---|---|
| 1.1 all seed requirements | NOT MET | NOT MET | NOT MET |
| 1.2 edge and failure cases | MET | MET | MET |
| 1.3 dependencies, prerequisites | MET | MET | MET |
| 1.4 success criteria | MET | MET | MET |
| 1.5 explicit out of scope | MET | MET | MET |

- 1.1 A: CLAIM not met | EVIDENCE row 18 lets an owner order regenerate at a later review (against seed Problem (1)); no REQ-1319001..010 mapping (Success Criteria 1) | VERDICT NOT MET (0)
- 1.1 B: CLAIM not met | EVIDENCE section 1 Notes "longest chain is ... review 4" breaks the 3-review cap the seed keeps; only two REQ ids named | VERDICT NOT MET (0)
- 1.1 C: CLAIM not met | EVIDENCE section 6 "one mark per completed review" and section 2 pending gate change the blocker process, which the seed says stays "otherwise unchanged" | VERDICT NOT MET (0)
- 1.2 A: CLAIM met | EVIDENCE 1.2 truth table rows 15, 21, 22 (cap, inconsistent input, old `regenerations: 3` package); `E-REMEDIATE-CONTRACT` on malformed keys (1.1) | VERDICT MET (1)
- 1.2 B: CLAIM met | EVIDENCE rows 15-19; step 6 "no Medium id can be read ... skip the pass" | VERDICT MET (1)
- 1.2 C: CLAIM met | EVIDENCE section 7 `test_medium_failure_restores_predecessor`, `E-REMEDIATE-STATE` on missing lineage (2) | VERDICT MET (1)
- 1.3 A: CLAIM met | EVIDENCE section 8 "Order: tests first (red), then `remediate.py` ..." and files table | VERDICT MET (1)
- 1.3 B: CLAIM met | EVIDENCE section 8 "Order of work" steps (1)-(9) | VERDICT MET (1)
- 1.3 C: CLAIM met | EVIDENCE section 8 "Implementation order" and scope clearance paragraph | VERDICT MET (1)
- 1.4 A: CLAIM met | EVIDENCE section 8 Verification commands; "Fails today" column (7) | VERDICT MET (1)
- 1.4 B: CLAIM met | EVIDENCE section 8 Verification, `git diff --stat` must be empty | VERDICT MET (1)
- 1.4 C: CLAIM met | EVIDENCE section 8 "Demonstrate the new tests fail against the pre-change routing and pass after" | VERDICT MET (1)
- 1.5 A: CLAIM met | EVIDENCE section 5 "Unchanged" rows with reasons; section 7 "Untouched and must pass" | VERDICT MET (1)
- 1.5 B: CLAIM met | EVIDENCE OQ-6 "Out of scope here"; stale line numbers "left alone, outside scope" (5) | VERDICT MET (1)
- 1.5 C: CLAIM met | EVIDENCE "Do not implement a generic workflow engine" (8); "automatic replay is not part of this change" (9.11) | VERDICT MET (1)

### 2. Correctness

| Criterion | A | B | C |
|---|---|---|---|
| 2.1 no factual errors | NOT MET | NOT MET | NOT MET |
| 2.2 feasible | MET | MET | MET |
| 2.3 consistent terms | MET | MET | MET |
| 2.4 no internal contradictions | NOT MET | NOT MET | MET |
| 2.5 claims supported | MET | MET | MET |

- 2.1 A: CLAIM not met | EVIDENCE section 6 "The clamp sentence keeps its pinned wording with 'on the first review' inserted"; the insertion breaks the exact substring at `test_workflow_remediation.py:1100-1104` (re-checked; A conceded in round 2) | VERDICT NOT MET (0)
- 2.1 B: CLAIM not met | EVIDENCE section 2 "The new placed package has no digest, so `gate` refuses it (`:1067-1072`)"; `remediate.py:1073-1078` classes it `unreviewed` with no refusal (re-checked; B conceded) | VERDICT NOT MET (0)
- 2.1 C: CLAIM not met | EVIDENCE section 6 O8 "preserving its original date and order id" but text starts "- 2026-12-03 (O8), revised", failing `test_worker_contract.py:4639`; section 5 says the mapping test stays green, but the new bullet drops "no issue is created without the user's answer" (`test_review_severity_mapping.py:129`) | VERDICT NOT MET (0)
- 2.2 A: CLAIM met | EVIDENCE standard-library `route` with contract read through `_read_lineage` (1.1); allowlist unchanged (4) | VERDICT MET (1)
- 2.2 B: CLAIM met | EVIDENCE append-only signature; `_read_contract_value` extraction (2) | VERDICT MET (1)
- 2.2 C: CLAIM met | EVIDENCE `mark` stays sole verdict writer, `place --route` reuse (2) | VERDICT MET (1)
- 2.3 A: CLAIM met | EVIDENCE "blocker fix cycles" used for `--cycles` throughout 1.1, 2, 3 | VERDICT MET (1)
- 2.3 B: CLAIM met | EVIDENCE `fix_cycles` "same name and meaning as `mark --fix-cycles`" (1) | VERDICT MET (1)
- 2.3 C: CLAIM met | EVIDENCE letter definitions B/H/M/R/C/U/A/G/O/F (1) used unchanged in both tables and section 7 | VERDICT MET (1)
- 2.4 A: CLAIM not met | EVIDENCE row 18 vs section 3 step 3; row 19 vs R3 (see IC) | VERDICT NOT MET (0)
- 2.4 B: CLAIM not met | EVIDENCE "fails toward `surgical`" vs risk 1; "S3 forbids a fourth review" vs "review 4" (see IC) | VERDICT NOT MET (0)
- 2.4 C: CLAIM met | EVIDENCE force table, automatic table and five scenario rows (7) agree; none found, searched sections 1-10 | VERDICT MET (1)
- 2.5 A: CLAIM met | EVIDENCE each 1.2 decision cites `REM:` lines and names the rejected alternative | VERDICT MET (1)
- 2.5 B: CLAIM met | EVIDENCE file:line on each script change (2), "Rejected:" reasons (1) | VERDICT MET (1)
- 2.5 C: CLAIM met | EVIDENCE absolute `file:line` citations on every section's premise (1-6) | VERDICT MET (1)

### 3. Structure

| Criterion | A | B | C |
|---|---|---|---|
| 3.1 logical order | MET | MET | MET |
| 3.2 consistent hierarchy | MET | MET | MET |
| 3.3 separation of concerns | MET | MET | MET |
| 3.4 navigation aids | MET | MET | MET |
| 3.5 design-spec conventions | MET | MET | MET |

- 3.1 A: CLAIM met | EVIDENCE route model, state, sequencing, reviser, wording, prose, tests, files, risks, questions (sections 1-10) | VERDICT MET (1)
- 3.1 B: CLAIM met | EVIDENCE same ten-section order | VERDICT MET (1)
- 3.1 C: CLAIM met | EVIDENCE same ten-section order | VERDICT MET (1)
- 3.2 A: CLAIM met | EVIDENCE H2 sections with H3 only under section 1 (1.1, 1.2), no skipped level | VERDICT MET (1)
- 3.2 B: CLAIM met | EVIDENCE H2 only, bold run-in labels inside sections | VERDICT MET (1)
- 3.2 C: CLAIM met | EVIDENCE H2 only | VERDICT MET (1)
- 3.3 A: CLAIM met | EVIDENCE state (2) kept apart from sequencing (3) and wording (5) | VERDICT MET (1)
- 3.3 B: CLAIM met | EVIDENCE script changes in 2, sequencing in 3, prose in 6 | VERDICT MET (1)
- 3.3 C: CLAIM met | EVIDENCE contract keys table (2) separate from sequencing (3) | VERDICT MET (1)
- 3.4 A: CLAIM met | EVIDENCE row ids R1-R11, K1-K10, Q1-Q5, 6 tables | VERDICT MET (1)
- 3.4 B: CLAIM met | EVIDENCE numbered truth table, OQ-1..OQ-6, 5 tables | VERDICT MET (1)
- 3.4 C: CLAIM met | EVIDENCE force and automatic tables, inventory table, 6 tables | VERDICT MET (1)
- 3.5 A: CLAIM met | EVIDENCE design principle, decisions with rejected alternatives, risks, open questions | VERDICT MET (1)
- 3.5 B: CLAIM met | EVIDENCE lens statement, rejected alternatives, risks, open questions | VERDICT MET (1)
- 3.5 C: CLAIM met | EVIDENCE decision tables, rejected alternatives (9), open questions (10) | VERDICT MET (1)

### 4. Clarity

| Criterion | A | B | C |
|---|---|---|---|
| 4.1 unambiguous | MET | NOT MET | NOT MET |
| 4.2 concrete | MET | MET | MET |
| 4.3 clear section purpose | MET | MET | MET |
| 4.4 terms defined on first use | NOT MET | MET | MET |
| 4.5 actionable decision points | MET | MET | MET |

- 4.1 A: CLAIM met | EVIDENCE every row of 1.2 gives one printed value and its deciding row id | VERDICT MET (1)
- 4.1 B: CLAIM not met | EVIDENCE step 7 "(section 4 final-review brief)" and section 5 "(section 4 brief below)" while this spec's section 4 is the reviser design and the brief sits in section 6 | VERDICT NOT MET (0)
- 4.1 C: CLAIM not met | EVIDENCE automatic table row puts "B>=4" in the H column under B ">0"; section 8 "if the original stop-and-ask restriction still applies" | VERDICT NOT MET (0)
- 4.2 A: CLAIM met | EVIDENCE word-for-word agent, S2 and O8 text (4, 5, 6) | VERDICT MET (1)
- 4.2 B: CLAIM met | EVIDENCE exact S2 and O8 text, exact agent line edits (4, 5, 6) | VERDICT MET (1)
- 4.2 C: CLAIM met | EVIDENCE exact S2, S3, Medium bullet and brief texts (4, 5) | VERDICT MET (1)
- 4.3 A: CLAIM met | EVIDENCE each section opens with its scope (e.g. 5 "Constraint: ...") | VERDICT MET (1)
- 4.3 B: CLAIM met | EVIDENCE section 5 "Approach:", section 8 table header "In allowed list" | VERDICT MET (1)
- 4.3 C: CLAIM met | EVIDENCE section 1 opening sentence; section 7 opening limits | VERDICT MET (1)
- 4.4 A: CLAIM not met | EVIDENCE 1.2 key defines F, C, U only; B, H, M in the table header are never defined | VERDICT NOT MET (0)
- 4.4 B: CLAIM met | EVIDENCE "(B, H, M = blocking, label_high, medium; fc = fix_cycles; ... MPU = medium_pass_used)" (1) | VERDICT MET (1)
- 4.4 C: CLAIM met | EVIDENCE "Definitions: B/H/M = the three counts; R = review_number; ..." (1) | VERDICT MET (1)
- 4.5 A: CLAIM met | EVIDENCE Q1-Q5 each with "Settled by" | VERDICT MET (1)
- 4.5 B: CLAIM met | EVIDENCE OQ-1..OQ-6 each with "Settled by" | VERDICT MET (1)
- 4.5 C: CLAIM met | EVIDENCE section 10 "Evidence needed: coordinator confirmation" | VERDICT MET (1)

### 5. Risk coverage

| Criterion | A | B | C |
|---|---|---|---|
| 5.1 >= 3 risks with consequence | MET | MET | MET |
| 5.2 mitigation for each | NOT MET | NOT MET | MET |
| 5.3 failure modes, recovery | MET | MET | MET |
| 5.4 external dependencies | MET | MET | MET |
| 5.5 monitoring or validation | MET | MET | MET |

- 5.1 A: CLAIM met | EVIDENCE K1-K6 with a Consequence column (9) | VERDICT MET (1)
- 5.1 B: CLAIM met | EVIDENCE risks 1-7 each with a consequence (9) | VERDICT MET (1)
- 5.1 C: CLAIM met | EVIDENCE 9.1 "permits endless repair", 9.2 "incorrect escalation", 9.8 | VERDICT MET (1)
- 5.2 A: CLAIM not met | EVIDENCE K4 gives only "none found in the workflow path (UNVERIFIED beyond grep)", no mitigation | VERDICT NOT MET (0)
- 5.2 B: CLAIM not met | EVIDENCE risk 7 ends "Only the reviser mirror is test-pinned", no mitigation | VERDICT NOT MET (0)
- 5.2 C: CLAIM met | EVIDENCE each of 9.1-9.11 pairs the risk with a reject or control (e.g. 9.8 "add pending-state refusal") | VERDICT MET (1)
- 5.3 A: CLAIM met | EVIDENCE step 6 "same `release` / `restore` undo"; step 5 escalate | VERDICT MET (1)
- 5.3 B: CLAIM met | EVIDENCE step 6 failure paths; step 9 stop definition | VERDICT MET (1)
- 5.3 C: CLAIM met | EVIDENCE step 6 release/restore; 9.11 "stop for evidence" | VERDICT MET (1)
- 5.4 A: CLAIM met | EVIDENCE Q5 plugin owner; runtime note on the SubagentStart hook (4) | VERDICT MET (1)
- 5.4 B: CLAIM met | EVIDENCE OQ-4 mirrors, OQ-5 reflect findings block, hook correction (5) | VERDICT MET (1)
- 5.4 C: CLAIM met | EVIDENCE build script and Makefile behaviour (8); issue 905 (10) | VERDICT MET (1)
- 5.5 A: CLAIM met | EVIDENCE fix-map id check after the reviser (4); `test_remediation_ref_rows_match_route` | VERDICT MET (1)
- 5.5 B: CLAIM met | EVIDENCE "coordinator checks that the fixmap ids equal the brief ids" (4); `cmp` each pair (8) | VERDICT MET (1)
- 5.5 C: CLAIM met | EVIDENCE fix-map extra/missing/duplicate rejection before archive (4); pending gate refusal (2) | VERDICT MET (1)

### 6. Invariant and edge-case coverage

| Criterion | A | B | C |
|---|---|---|---|
| 6.1 collection boundaries | MET | MET | MET |
| 6.2 cross-component state | MET | MET | MET |
| 6.3 guard-condition gaps | MET | MET | MET |
| 6.4 count divergence | MET | MET | MET |
| 6.5 interaction effects | MET | MET | MET |

- 6.1 A: CLAIM met | EVIDENCE rows 1, 3, 6, 15, 16: B 0 / >6, M 0 / >=10, C at 2 | VERDICT MET (1)
- 6.1 B: CLAIM met | EVIDENCE rows 1-3, 15; step 6 "M >= 1 but no Medium id can be read" | VERDICT MET (1)
- 6.1 C: CLAIM met | EVIDENCE `test_route_first_review_boundaries` "B=0/1/3/4/6/7, H=5/6, M=0/1/9/10" | VERDICT MET (1)
- 6.2 A: CLAIM met | EVIDENCE section 2 table: `place`, `mark` link, `route --package`, `gate` unaffected | VERDICT MET (1)
- 6.2 B: CLAIM met | EVIDENCE section 2 "Why a contract key": later `place` overwrites `remediation_route` | VERDICT MET (1)
- 6.2 C: CLAIM met | EVIDENCE section 2 writer table; "Wave 5 must merge and preserve all state keys" | VERDICT MET (1)
- 6.3 A: CLAIM met | EVIDENCE validation comment: "first_review with cycles > 0 or medium_pass_used -> ValueError" (1.1) | VERDICT MET (1)
- 6.3 B: CLAIM met | EVIDENCE "`medium_pass` accepts only the literal `used`; anything else refuses" (2) | VERDICT MET (1)
- 6.3 C: CLAIM met | EVIDENCE "Reject a decrease of R, C or U, duplicate state keys, malformed booleans" (2) | VERDICT MET (1)
- 6.4 A: CLAIM met | EVIDENCE "A regeneration counts as a fix cycle. Otherwise ... review 4 breaks 'never a fourth review'" (1.2) | VERDICT MET (1)
- 6.4 B: CLAIM met | EVIDENCE Notes state the cap count and chain length explicitly, `k` "counts blocker cycles only" (3) | VERDICT MET (1)
- 6.4 C: CLAIM met | EVIDENCE "Budget definition ... three reviews including the initial review" (1) | VERDICT MET (1)
- 6.5 A: CLAIM met | EVIDENCE row 14 and step 8: blocker in the final review after the Medium pass | VERDICT MET (1)
- 6.5 B: CLAIM met | EVIDENCE rows 14-15; scenario (F) "0/3 medium, final B 1 escalate" | VERDICT MET (1)
- 6.5 C: CLAIM met | EVIDENCE `test_route_forced_precedence_matrix` "O=true/false, all three forces, ... cap and U combinations" | VERDICT MET (1)

## Dimension subtotals

| Dimension | A | B | C |
|---|---|---|---|
| Completeness | 4 | 4 | 4 |
| Correctness | 3 | 3 | 4 |
| Structure | 5 | 5 | 5 |
| Clarity | 4 | 4 | 4 |
| Risk coverage | 4 | 4 | 5 |
| Invariant and edge-case | 5 | 5 | 5 |
| **Total (of 30)** | **25** | **25** | **27** |
| **qual_score** | **0.8333** | **0.8333** | **0.9000** |

## Edge case floor check

A 5/5, B 5/5, C 5/5: every variant meets the floor (at least 1 of 5) and is eligible as base; no warning needed. Caution for the merge: the probe's two HIGH findings (INV-001, Medium ids lost after a blocker cycle; INV-002, a wrong `--package` reads as a first review) are unaddressed in all three variants as generated, so the 5/5 scores measure stated coverage, not closure of those gaps.

## Combined

`variant_score = 0.5*quant + 0.5*qual`

| Variant | quant_score | qual_score | variant_score | Rank |
|---|---|---|---|---|
| C | 0.9797 | 0.9000 | **0.9399** | 1 |
| A | 0.9751 | 0.8333 | **0.9042** | 2 |
| B | 0.9494 | 0.8333 | **0.8914** | 3 |

Ranking: C > A > B. C leads on the REQ-id mapping (RC), no internal contradictions (IC, 2.4) and a mitigation for every risk (5.2). A leads B on RC (it alone has a script/ref agreement pin, OQ-7) and DC. Every variant has one verified false claim about the repository (2.1), so that criterion does not separate them.
