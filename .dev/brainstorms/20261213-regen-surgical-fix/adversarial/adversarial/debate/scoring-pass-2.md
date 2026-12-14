# Scoring pass 2 (order C, B, A)

Evaluator: independent pass 2, blind. Variants read and scored strictly in the order C, then B, then A. Inputs: `blind/variant-{C,B,A}.md` as generated, `seed-brief.md`, `diff-analysis.md`, `invariant-probe.md`, `debate/round-{1,2,3}-*.md`. Facts my verdicts hang on were re-checked in the working tree at 5d639ea68 (listed under "Verified facts").

Verified facts used as evidence:
- V1 (against C): `tests/skills/test_worker_contract.py:4639` asserts `bullet.startswith(f"- {date} ({oid}):")`; C's O8 opens "- 2026-12-03 (O8), revised by ..." and fails it (C conceded, `round-1-C.md:26`).
- V2 (against C): `tests/skills/test_review_severity_mapping.py:130` asserts "no issue is created without the user's answer"; C's Medium bullet says "creates no issue without the user's answer" while C §5 keeps that test unchanged (C conceded, `round-2-C.md:5`).
- V3 (against B): B §2 says the placed package "has no digest, so `gate` refuses it (`:1067-1072`)". `remediate.py:1067` refuses only a verdict without a digest; a contract with neither is `unreviewed` (`:1073-1077`) and `gate` prints `"status": "ok"` (`:1238`) (B conceded, `round-2-B.md:6`).
- V4 (B internal): B §1 Notes say "S3 forbids a fourth review" and, in the same paragraph, "the longest chain is review 1 (regenerate), review 2, ... review 4, then `escalate`", with S3 left unchanged (B §5).
- V5 (A internal): A truth-table row 18 prints `regenerate`, true at a later review with an owner order; A's own O8 text (§6) says "a full regenerate is chosen only after the first review ... every later review is repaired surgically, whatever the counts" (A conceded row 18, `round-2-A.md:6`).
- Checked true: C's S2 keeps the three `test_p1` substrings (`test_implement_severity_static.py:509-511`); C's S3 keeps `CANONICAL_CAP_TEXT` (`test_review_severity_rule.py:237`); B's cites `remediate.py:761,1318,1387`, `test_workflow_remediation.py:116-117` are accurate; A's cites `remediate.py:644-665`, reflect `SKILL.md:382`, troubleshoot `SKILL.md:81` are accurate.

## Quantitative scoring

Method (same for all three, run with grep on `blind/variant-X.md`):
- SR: body = lines that are not headings, blank or code fences. Concrete = body lines matching `[0-9]|\`|REQ-|\.md|\.py`; vague = body lines matching (case-insensitive) `appropriate|as needed|properly|adequate|should consider|\bmight\b|various|etc\.|best practices`.
- IC claims = route/truth-table rows + state rows + numbered sequencing steps + test rows (+ scenario bullets for C) + `file:line` citations (grep `\.(md|py|yaml|js):[0-9]+`, plus `REM:`/`REF:` for A). Contradictions counted by hand (V4, V5).
- DC: numbered internal references (section numbers, row numbers, R/K/Q/OQ ids) hand-classified from `grep -noE`; references to sections of `refs/remediation.md` ("REF section 4", "remediation ref section 3", "section 2a") and to the dialogue (Q14) are external and excluded; definitions are excluded.
- SC: `grep -c '^## '` = 10 for C, B and A; max 10.

RC topic coverage (P = Problem Statement item, S = Success Criteria bullet):

| Topic | C | B | A |
|---|---|---|---|
| P1 regeneration only at first review | yes (§1 auto table, "Later review ... surgical") | yes (§1 `first` derivation, rows 9-10) | yes (R3/R10 need F, rows 9-10) |
| P2 one Medium pass + one final review outside cap | yes (§3 steps 6-8) | yes (§3 steps 6-7) | yes (§3 steps 6-8) |
| P3 first review B=0, M>=10 regenerates | yes (auto row "crosses Medium threshold") | yes (row 3) | yes (R7, row 3) |
| P4 shared wording, workflow only, implement kept | yes (§5) | yes (§5) | yes (§5) |
| S1 every REQ named in a test or reason | yes (§7 rows cite REQ-1319001..010) | no (no REQ-to-test map) | no (no REQ-to-test map) |
| S2 the six named fail-today tests | yes (§7 rows 1-3) | yes (rows 2,3,9,11,13 + `test_route_medium_pass`) | yes (`test_route_issue_cases`) |
| S3 pytest/lint/verify-sync, implement tests untouched | yes (§8 commands) | yes (§8, `git diff --stat`) | yes (§8, `git diff --stat`) |
| OQ-A persona placement | no | no | no |
| OQ-1 how route knows first review, `--revise`, G=3 | yes (§1 F, §2 `--revise`) | yes (§1, row 19, OQ-3) | yes (§1.1 `--package`, row 22) |
| OQ-2 new route value vs scope flag | yes (§1 `medium` internal) | yes (§1 Output) | yes (K7, PRINTED_ROUTES) |
| OQ-3 where "pass used" lives, cycle carry | yes (§2 keys) | yes (§2 table) | yes (§2 table) |
| OQ-4 REGEN_CAP / regenerations / owner_order | yes (§1 "Remove REGEN_CAP") | yes (§1) | yes (§1.2 decisions) |
| OQ-5 one agent vs two | yes (§4) | yes (§4) | yes (§4) |
| OQ-6 S2 structure, copies, test/fixture edits | yes (§5) | yes (§5) | yes (§5 copies table) |
| OQ-7 single source and the pin that proves it | no (wording pin only, no script/ref agreement pin) | no (prose pins only) | yes (`test_remediation_ref_rows_match_route`) |
| OQ-8 issue 905 and G1 docs in or out | yes (§10, §5 docs) | yes (OQ-6, §6 docs) | yes (Q4, §6 docs) |
| Covered / 15 | 13 | 12 | 13 |

### Variant C

| Metric | Counts | Value |
|---|---|---|
| RC | 13 / 15 | 0.867 |
| IC | claims 96 (force rows 12, auto rows 10, contract rows 7, steps 10, test rows 12, scenarios 5, cites 40); contradictions 0 | 1.000 |
| SR | concrete 145, vague 1 (§9 item 3 "might") | 0.993 |
| DC | internal refs 4 (section 1 at l.151, section 2 at l.164, section 5 at l.203, section 8 at l.254), resolved 4 | 1.000 |
| SC | H2 10 / max 10 | 1.000 |
| quant_score | 0.30*0.867 + 0.25*1.000 + 0.15*0.993 + 0.15*1.000 + 0.15*1.000 | **0.959** |

### Variant B

| Metric | Counts | Value |
|---|---|---|
| RC | 12 / 15 | 0.800 |
| IC | claims 102 (truth rows 19, state rows 5, steps 9, test rows 16, cites 53); contradictions 1 (V4) | 0.990 |
| SR | concrete 147, vague 0 | 1.000 |
| DC | internal refs 9 (row 19, "section 4 brief below" l.134, section 6 x2, "section 3 of this spec", rows 2/3/11/12/13, rows 15/16, row 17, OQ-2 l.234), resolved 8; l.134 points at "section 4 ... below" but B §4 is above and holds no final-review brief | 0.889 |
| SC | H2 10 / max 10 | 1.000 |
| quant_score | 0.30*0.800 + 0.25*0.990 + 0.15*1.000 + 0.15*0.889 + 0.15*1.000 | **0.918** |

### Variant A

| Metric | Counts | Value |
|---|---|---|
| RC | 13 / 15 | 0.867 |
| IC | claims 122 (truth rows 22, state rows 5, steps 10, test rows 12, cites 73); contradictions 1 (V5) | 0.992 |
| SR | concrete 156, vague 0 | 1.000 |
| DC | internal refs 57 (R-ids in the Row column and prose, rows 18/22/1-22, K4, Q1-Q5, sections 1.1/1.2/4/6/7, "section 3 of this spec"), resolved 57 | 1.000 |
| SC | H2 10 / max 10 | 1.000 |
| quant_score | 0.30*0.867 + 0.25*0.992 + 0.15*1.000 + 0.15*1.000 + 0.15*1.000 | **0.958** |

## Qualitative scoring

### 1. Completeness

| Criterion | C | B | A |
|---|---|---|---|
| 1.1 all explicit seed requirements | MET | MET | MET |
| 1.2 edge cases and failure scenarios | MET | MET | MET |
| 1.3 dependencies and prerequisites | MET | MET | MET |
| 1.4 success or completion criteria | MET | MET | MET |
| 1.5 explicit out of scope | MET | MET | MET |

- 1.1 C: CLAIM met | EVIDENCE §1 tables, §3 steps 6-8, §5 S2 "This exception does not change `/sc:implement`" | VERDICT MET (1)
- 1.1 B: CLAIM met | EVIDENCE §1 code + rows 2-3, 9-15; §3 step 6 "only reachable with zero open blockers"; §5 | VERDICT MET (1)
- 1.1 A: CLAIM met | EVIDENCE §1.1 R1-R11; §3 steps 6-8; §5 exception clause | VERDICT MET (1)
- 1.2 C: CLAIM met | EVIDENCE §2 "If lineage evidence is missing or contradictory, refuse ... `E-REMEDIATE-STATE`"; §7 `test_medium_failure_restores_predecessor` | VERDICT MET (1)
- 1.2 B: CLAIM met | EVIDENCE row 19 old package; §3 step 6 "no Medium id can be read ... skip the pass" | VERDICT MET (1)
- 1.2 A: CLAIM met | EVIDENCE row 21 "inconsistent input -> ValueError"; row 22 old `regenerations: 3` package | VERDICT MET (1)
- 1.3 C: CLAIM met | EVIDENCE §8 "Implementation order: write failing table/sequence tests; implement route ..."; scope clearance paragraph | VERDICT MET (1)
- 1.3 B: CLAIM met | EVIDENCE §8 "Order of work (1) ... (9) mirrors"; "In allowed list" column | VERDICT MET (1)
- 1.3 A: CLAIM met | EVIDENCE §8 "Order: tests first (red), then `remediate.py` ..."; "In the issue's list?" column | VERDICT MET (1)
- 1.4 C: CLAIM met | EVIDENCE §8 verification commands; "Demonstrate the new tests fail against the pre-change routing and pass after" | VERDICT MET (1)
- 1.4 B: CLAIM met | EVIDENCE §8 Verification; "`git diff --stat -- tests/skills/test_implement_severity_static.py` must be empty" | VERDICT MET (1)
- 1.4 A: CLAIM met | EVIDENCE §8 Verification "`git diff --stat origin/integration -- ...` (must be empty)" | VERDICT MET (1)
- 1.5 C: CLAIM met | EVIDENCE §8 "No implementation-severity file, shared critique prompt, or fixture edit is proposed"; §10 issue 905 "outside this variant" | VERDICT MET (1)
- 1.5 B: CLAIM met | EVIDENCE OQ-6 "Out of scope here"; §5 table rows "unchanged" with reasons | VERDICT MET (1)
- 1.5 A: CLAIM met | EVIDENCE §5 copies table rows "Unchanged" (`document_review_loop_prompts.md:54`, `pragmatic-helper.md`, sweep fixture) with reasons | VERDICT MET (1)

### 2. Correctness

| Criterion | C | B | A |
|---|---|---|---|
| 2.1 no factual errors about the repository | NOT MET | NOT MET | MET |
| 2.2 feasible within constraints | MET | MET | MET |
| 2.3 consistent terminology | MET | MET | MET |
| 2.4 no internal contradictions | MET | NOT MET | NOT MET |
| 2.5 claims supported by evidence | MET | MET | MET |

- 2.1 C: CLAIM not met | EVIDENCE §6 O8 prefix fails `test_worker_contract.py:4639` (V1); §5 Medium bullet drops the pinned sentence while keeping `test_review_severity_mapping.py` unchanged (V2) | VERDICT NOT MET (0)
- 2.1 B: CLAIM not met | EVIDENCE §2 "The new placed package has no digest, so `gate` refuses it (`:1067-1072`)" is false (V3) | VERDICT NOT MET (0)
- 2.1 A: CLAIM met | EVIDENCE spot-checked cites `REM:644-665`, `REM:758-763`, reflect `SKILL.md:382` accurate; no advocate showed a repository claim of A false | VERDICT MET (1)
- 2.2 C: CLAIM met | EVIDENCE §2 additive keys, contract stays 1.1, `mark` remains verdict writer ("it must not become a second writer of verdict keys") | VERDICT MET (1)
- 2.2 B: CLAIM met | EVIDENCE §1 append-only signature; §2 "Mirroring it costs about 12 lines" | VERDICT MET (1)
- 2.2 A: CLAIM met | EVIDENCE §1.1 stdlib contract read via `_read_lineage`; "`route` still writes nothing" | VERDICT MET (1)
- 2.3 C: CLAIM met | EVIDENCE §1 "Definitions: B/H/M ... R ... C ... U ... A ... G ... O" used unchanged through §§1-7 | VERDICT MET (1)
- 2.3 B: CLAIM met | EVIDENCE §1 truth-table legend "fc = fix_cycles ... MPU = medium_pass_used" | VERDICT MET (1)
- 2.3 A: CLAIM met | EVIDENCE §1.2 "F = first review ..., C = `--cycles`, U = `medium_pass_used`"; R-ids identical in code and table | VERDICT MET (1)
- 2.4 C: CLAIM met | EVIDENCE all five §7 scenario rows reproduce from the §1 tables (e.g. "(1,0) -> escalate. No fourth blocker-process review"); none found | VERDICT MET (1)
- 2.4 B: CLAIM not met | EVIDENCE §1 Notes "S3 forbids a fourth review" vs "longest chain is ... review 4, then `escalate`" with S3 unchanged (V4) | VERDICT NOT MET (0)
- 2.4 A: CLAIM not met | EVIDENCE row 18 later-review `regenerate`, true vs A's O8 "regenerate is chosen only after the first review" (V5) | VERDICT NOT MET (0)
- 2.5 C: CLAIM met | EVIDENCE 40 `file:line` cites, e.g. "`remediate.py:734-763`" for `place` construction; §9 rationale per rejection | VERDICT MET (1)
- 2.5 B: CLAIM met | EVIDENCE 53 cites; "Rejected:" rationale after each decision (§1, §4, §5) | VERDICT MET (1)
- 2.5 A: CLAIM met | EVIDENCE 73 cites; "Decisions in the table, each with the rejected alternative" | VERDICT MET (1)

### 3. Structure

| Criterion | C | B | A |
|---|---|---|---|
| 3.1 logical ordering | MET | MET | MET |
| 3.2 consistent hierarchy depth | MET | MET | MET |
| 3.3 separation of concerns | MET | MET | MET |
| 3.4 navigation aids | MET | MET | MET |
| 3.5 design-spec conventions | MET | MET | MET |

- 3.1 C: CLAIM met | EVIDENCE §1 Route model -> §2 State -> §3 sequencing -> §4 reviser -> §5-6 wording -> §7 tests -> §8 files -> §9 risks -> §10 open | VERDICT MET (1)
- 3.1 B: CLAIM met | EVIDENCE same ten-section order, §1 to §10 | VERDICT MET (1)
- 3.1 A: CLAIM met | EVIDENCE same ten-section order, §1 to §10 | VERDICT MET (1)
- 3.2 C: CLAIM met | EVIDENCE H1 + ten numbered H2, no deeper headings | VERDICT MET (1)
- 3.2 B: CLAIM met | EVIDENCE H1 + ten numbered H2; bold run-in labels only | VERDICT MET (1)
- 3.2 A: CLAIM met | EVIDENCE H1 + ten H2; numbered H3 1.1/1.2 nested correctly under §1 | VERDICT MET (1)
- 3.3 C: CLAIM met | EVIDENCE §2 state separate from §3 sequencing and §4 reviser | VERDICT MET (1)
- 3.3 B: CLAIM met | EVIDENCE §2 "Fact | Carrier | Written by | Read by" separate from §3 | VERDICT MET (1)
- 3.3 A: CLAIM met | EVIDENCE §2 "Fact | Source of truth | Writer | Read by" separate from §3 | VERDICT MET (1)
- 3.4 C: CLAIM met | EVIDENCE force and automatic tables; "section 5 inventory", "section 2" cross-refs | VERDICT MET (1)
- 3.4 B: CLAIM met | EVIDENCE numbered truth table referenced as "rows 2, 3, 11, 12, 13"; OQ ids | VERDICT MET (1)
- 3.4 A: CLAIM met | EVIDENCE R1-R11 ids shared by code, table and tests; K1-K10, Q1-Q5 | VERDICT MET (1)
- 3.5 C: CLAIM met | EVIDENCE signature block, data/state table, sequence, tests, files, risks, open questions | VERDICT MET (1)
- 3.5 B: CLAIM met | EVIDENCE same set incl. full `route()` body | VERDICT MET (1)
- 3.5 A: CLAIM met | EVIDENCE same set incl. full `route()` body and CLI | VERDICT MET (1)

### 4. Clarity

| Criterion | C | B | A |
|---|---|---|---|
| 4.1 unambiguous language | MET | MET | MET |
| 4.2 concrete | MET | MET | MET |
| 4.3 each section has a purpose | MET | MET | MET |
| 4.4 terms defined on first use | NOT MET | NOT MET | NOT MET |
| 4.5 actionable next steps / decisions | MET | MET | MET |

- 4.1 C: CLAIM met | EVIDENCE §1 "The following two tables are exhaustive, first matching row wins"; minor slip "all eleven copies below" heads a 12-row table (canonical + 11) | VERDICT MET (1)
- 4.1 B: CLAIM met | EVIDENCE executable `route()` body plus 19-row table | VERDICT MET (1)
- 4.1 A: CLAIM met | EVIDENCE executable `route()` body "first match wins" plus 22-row table | VERDICT MET (1)
- 4.2 C: CLAIM met | EVIDENCE word-for-word S2, S3, Medium bullet, O8 and reviser text in §4-§6 | VERDICT MET (1)
- 4.2 B: CLAIM met | EVIDENCE word-for-word agent edits by line (`:3`, `:14`, `:15`, `:19`, `:30`, `:35`) | VERDICT MET (1)
- 4.2 A: CLAIM met | EVIDENCE word-for-word agent edits by line and exact O8 bullet | VERDICT MET (1)
- 4.3 C: CLAIM met | EVIDENCE each H2 names one concern (Route model, State, ... Open questions) | VERDICT MET (1)
- 4.3 B: CLAIM met | EVIDENCE same | VERDICT MET (1)
- 4.3 A: CLAIM met | EVIDENCE same | VERDICT MET (1)
- 4.4 C: CLAIM not met | EVIDENCE "S2", "S3", "Do not change S1, S4 or S5", "O8", "fixmap-v1" used without definition (§4-§6) | VERDICT NOT MET (0)
- 4.4 B: CLAIM not met | EVIDENCE "S3 forbids a fourth review" (§1 Notes) and "S2" used before or without definition | VERDICT NOT MET (0)
- 4.4 A: CLAIM not met | EVIDENCE "because S3 forbids a fourth review" (§1.2) before any S-definition; "S2" undefined | VERDICT NOT MET (0)
- 4.5 C: CLAIM met | EVIDENCE §10 "Evidence needed: coordinator confirmation that implementation scope includes them" | VERDICT MET (1)
- 4.5 B: CLAIM met | EVIDENCE OQ-1..OQ-6 each "Settled by: ..." | VERDICT MET (1)
- 4.5 A: CLAIM met | EVIDENCE Q1-Q5 each "Settled by ..." | VERDICT MET (1)

### 5. Risk coverage

| Criterion | C | B | A |
|---|---|---|---|
| 5.1 at least 3 risks with consequence | MET | MET | MET |
| 5.2 a mitigation for each | MET | NOT MET | NOT MET |
| 5.3 failure modes and recovery | MET | MET | MET |
| 5.4 external dependencies and their failure | MET | MET | MET |
| 5.5 monitoring or validation mechanism | MET | MET | MET |

- 5.1 C: CLAIM met | EVIDENCE §9 items 1, 2, 7 ("permits endless repair", "Consequence: incorrect escalation", "can introduce a safety blocker") | VERDICT MET (1)
- 5.1 B: CLAIM met | EVIDENCE §9 items 1, 2, 4 ("The consequence is then a possible regeneration ...") | VERDICT MET (1)
- 5.1 A: CLAIM met | EVIDENCE §9 K1-K6 with a Consequence column | VERDICT MET (1)
- 5.2 C: CLAIM met | EVIDENCE every §9 item ends in an action (persist/validate, reject, pending refusal, "stop for evidence") | VERDICT MET (1)
- 5.2 B: CLAIM not met | EVIDENCE §9 item 6 states the header consequence and no mitigation; item 3 accepts "noise" | VERDICT NOT MET (0)
- 5.2 A: CLAIM not met | EVIDENCE K4 consequence only ("none found ... UNVERIFIED beyond grep"); K6 "accepted" | VERDICT NOT MET (0)
- 5.3 C: CLAIM met | EVIDENCE §3 step 6 "Reuse `release` and `restore` on the same failures"; step 10 escalation | VERDICT MET (1)
- 5.3 B: CLAIM met | EVIDENCE §3 step 6 "`release` before `archive`; `release` then `restore` after a failed `place`" | VERDICT MET (1)
- 5.3 A: CLAIM met | EVIDENCE §3 step 6 "the same `release` / `restore` undo as the surgical route" | VERDICT MET (1)
- 5.4 C: CLAIM met | EVIDENCE §3 step 1 "incomplete, unreadable, or unavailable review is not zero findings"; §8 plugin twins not refreshed by sync | VERDICT MET (1)
- 5.4 B: CLAIM met | EVIDENCE OQ-5 reflect findings block may lack Medium ids, with skip-and-record fallback; risk 7 plugin drift | VERDICT MET (1)
- 5.4 A: CLAIM met | EVIDENCE §4 runtime note on SubagentStart hook "safe either way"; Q5 plugin owner with byte-equality tests | VERDICT MET (1)
- 5.5 C: CLAIM met | EVIDENCE §2 `gate` "refuses pending=true as `E-PLAN-CONTRACT`"; §7 sequence and gate tests | VERDICT MET (1)
- 5.5 B: CLAIM met | EVIDENCE §7 `test_review_sequences_walk_route` "asserts `regenerate` appears at most once" | VERDICT MET (1)
- 5.5 A: CLAIM met | EVIDENCE §4 fix-map id check "otherwise `release` and escalate"; §7 `test_remediation_ref_rows_match_route` | VERDICT MET (1)

### 6. Invariant and edge-case coverage

| Criterion | C | B | A |
|---|---|---|---|
| 6.1 collection boundaries | MET | MET | MET |
| 6.2 state across component boundaries | MET | MET | MET |
| 6.3 guard-condition gaps | MET | MET | MET |
| 6.4 count divergence | MET | MET | MET |
| 6.5 interaction effects | MET | MET | MET |

- 6.1 C: CLAIM met | EVIDENCE §7 "Cross B=0/1/3/4/6/7, H=5/6, M=0/1/9/10"; "B=1/4/7/100" | VERDICT MET (1)
- 6.1 B: CLAIM met | EVIDENCE §7 "for B in 1, 4, 7, 20; H in 0, 6; M in 0, 10"; empty Medium-id set handled (§3 step 6) | VERDICT MET (1)
- 6.1 A: CLAIM met | EVIDENCE rows 4-5 at 3/5/9 vs 4/6/10; row 21 "C = 3" refused; row 1 B=M=0 | VERDICT MET (1)
- 6.2 C: CLAIM met | EVIDENCE §2 "`place` ... calls `mark` internally"; "Wave 5 must merge and preserve all state keys" | VERDICT MET (1)
- 6.2 B: CLAIM met | EVIDENCE §2 "carried forward by every later `place`"; coordinator passes `--medium-pass-used` | VERDICT MET (1)
- 6.2 A: CLAIM met | EVIDENCE §2 "`place --pass blocker` and the regenerate link of `mark` carry it forward" | VERDICT MET (1)
- 6.3 C: CLAIM met | EVIDENCE §1 "Invalid inputs raise `ValueError`"; §2 "Reject a decrease of R, C or U, duplicate state keys, malformed booleans" | VERDICT MET (1)
- 6.3 B: CLAIM met | EVIDENCE §2 "`medium_pass` accepts only the literal `used`; anything else refuses with `E-REMEDIATE-CONTRACT`" | VERDICT MET (1)
- 6.3 A: CLAIM met | EVIDENCE §1.1 "first_review with cycles > 0 or medium_pass_used -> ValueError"; malformed key refusal | VERDICT MET (1)
- 6.4 C: CLAIM met | EVIDENCE §1 "R counts all completed reviews; C, not R alone, enforces the blocker cap" | VERDICT MET (1)
- 6.4 B: CLAIM met | EVIDENCE §1 Notes counts the longest chain review by review; "`k` counts blocker cycles only" | VERDICT MET (1)
- 6.4 A: CLAIM met | EVIDENCE §1.2 "A regeneration counts as a fix cycle. Otherwise ... review 4 breaks 'never a fourth review'" | VERDICT MET (1)
- 6.5 C: CLAIM met | EVIDENCE §9 item 7 Medium repair introducing a blocker; §3 step 8 back to remaining budget | VERDICT MET (1)
- 6.5 B: CLAIM met | EVIDENCE rows 14-15 "new blocker in the final review"; risk 2 | VERDICT MET (1)
- 6.5 A: CLAIM met | EVIDENCE §3 step 8 "Its re-review can never print `medium` again (U carries forward)" | VERDICT MET (1)

## Dimension subtotals

| Dimension | C | B | A |
|---|---|---|---|
| 1 Completeness | 5 | 5 | 5 |
| 2 Correctness | 4 | 3 | 4 |
| 3 Structure | 5 | 5 | 5 |
| 4 Clarity | 4 | 4 | 4 |
| 5 Risk coverage | 5 | 4 | 4 |
| 6 Invariant and edge cases | 5 | 5 | 5 |
| Total / 30 | 28 | 26 | 27 |
| qual_score | 0.933 | 0.867 | 0.900 |

## Edge case floor check

All three score 5 of 5 on dimension 6, so all are eligible as base; the floor is not suspended. Caveat from `invariant-probe.md`: INV-001 (Medium ids from the first review lost after a scoped re-review, HIGH) is unaddressed by all three, and INV-002/INV-003 (an omitted flag or path reads as a first review or a fresh budget) remain partly open in each: C keeps defaults "1, 0, false for direct legacy callers", B fails toward a first review when every signal is absent (§9 risk 1), A treats a missing contract as first review. These gaps do not change any binary verdict above, because each variant meets the criterion through other cited coverage.

## Combined

| Variant | quant_score | qual_score | variant_score = 0.5*quant + 0.5*qual |
|---|---|---|---|
| C | 0.959 | 0.933 | **0.946** |
| B | 0.918 | 0.867 | **0.893** |
| A | 0.958 | 0.900 | **0.929** |

Ranking: 1. C (0.946), 2. A (0.929), 3. B (0.893). Notes on the margin: C and A are almost equal on the quantitative layer (0.959 vs 0.958). C leads on qualitative because its contradictions are zero and every risk has a mitigation. Its two verified pin breaks (V1, V2) cost it 2.1 only. A loses 2.4 (row 18 vs its own O8) and 5.2. B loses 2.1 (false `gate` premise), 2.4 (fourth review vs S3), 5.2, and has lower RC and DC.
