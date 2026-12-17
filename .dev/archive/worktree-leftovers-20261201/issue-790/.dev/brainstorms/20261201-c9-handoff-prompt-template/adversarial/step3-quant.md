# Step 3 quantitative layer

## Summary table

| Metric (weight) | V1 architect | V2 refactorer | V3 QA |
|---|---|---|---|
| RC (0.30) | 8.5/10 = 0.850 | 7.0/10 = 0.700 | 8.0/10 = 0.800 |
| IC (0.25) | 1 - 5/104 = 0.952 | 1 - 8/76 = 0.895 | 1 - 6/117 = 0.949 |
| SR (0.15) | 96/104 = 0.923 | 64/76 = 0.842 | 92/117 = 0.786 |
| DC (0.15) | 24/24 = 1.000 | 20/20 = 1.000 | 5/6 = 0.833 |
| SC (0.15) | 10/10 = 1.000 | 10/10 = 1.000 | 9/10 = 0.900 |
| **quant_score** | **0.931** | **0.860** | **0.855** |

Arithmetic: V1 0.255 + 0.2380 + 0.1385 + 0.15 + 0.15 = 0.9315. V2 0.210 + 0.2237 + 0.1263 + 0.15 + 0.15 = 0.8600. V3 0.240 + 0.2372 + 0.1179 + 0.125 + 0.135 = 0.8551.

Caveat: SR claim counts (total claims, vague counts) are by-hand tallies of normative lines, not tool output; they can be off by a few. They do not change the ranking V1 > V2 ~ V3 unless V1's vague count rose above 30.

## Counting rules

- RC scoring: shipped = 1; designed-but-deferred or half shipped = 0.5; bare deferral or silent = 0.
- Claims (IC, SR denominator): each numbered fact, bullet, table row (decision, scope, mapping, test, risk, ruling), fenced template sentence or numbered step that states a normative or factual point is one claim.
- IC contradictions: a diff-analysis row X-NNN counts against a variant only when the row attributes a flaw to it (internal inconsistency, factual or cite error, or a conflict with the seed brief). Rows that only record differing positions (X-003, X-014) count for nobody. No extra contradictions were added by me.
- SR vague = hedged, deferred-to-someone-else or unspecified statements (UNVERIFIED gaps, "as its Makefile ... names them", "choose with #799"); concrete = the rest.
- DC: internal references = section references, T-n ids, R-n ids, fact numbers that point inside the same document.
- SC: H2 headings counted with the `## ` prefix: V1 10, V2 10, V3 9; max 10.

## Variant 1 (architect) working

**RC (8.5/10)**
- R1 shipped (1): `issueline` / `issuelinerefs` blocks (section 5.2a), tests T2, T3.
- R2 designed-but-deferred (0.5): nine headings cut; block-order pin T1 plus 655 mapping table (section 4); adoption is additive.
- R3 shipped (1): `round` block, `render_prompt` args, T9-T15 (nothing production passes round 2 until #799).
- R4 shipped (1): `Secrets:` line in three files, T6, T16-T18.
- R5 half (0.5): gate step 2 in `submit` fails closed, reports via `outcome: failed`; `worker_done` field deferred to #792, no command named.
- R6 shipped (1): existing test `test_closeout_protocol.py:1269-1279` cited.
- R7 designed-but-deferred (0.5): closeout `closed_by_fixes` design (section 7), new issue R4.
- R8 shipped (1): section 5.3 sentence plus the `submit` sentence.
- R9 shipped (1): closed slots, T13, T15.
- R10 shipped (1): T16, T17 edit the pins on purpose.

**IC**: contradictions 5 = X-009, X-010, X-011, X-013, X-015. Claims 104 = decisions 5 + ground-truth bullets 12 + scope rows 14 + block-order items 7 + mapping rows 9 + section 5 sentences/steps 10 + round items 7 + closeout/audit items 6 + tests 18 + risks 9 + rulings 7.

**SR**: concrete 96, vague 8.
- Concrete examples: (1) "`brief.py:52-80`" signature cite; (2) `ROUND_MAX = 4` pinned by T14; (3) exact Secrets line in section 5.1; (4) T12 parametrized refusals (round 5, round `2; rm`); (5) `settle.sh:686`, `:695`, `:797`.
- Vague examples: (1) "exact location UNVERIFIED; the implementer reads the file first" (5.3); (2) "UNVERIFIED which parser" (risk 8); (3) "as its Makefile, CLAUDE.md or README names them" (5.2 step 2); (4) "Who passes `--scope partial` ... is ruling R5"; (5) "UNVERIFIED whether needed" (mapping row 1).

**DC**: 24/24 resolved. Checked: sections 4, 5.2, 5.2a, 5.3, 7 (referenced from sections 1, 3, 9); rulings R1-R7 (referenced R1, R2, R3, R4, R5, R6, R7, all defined in section 10); T-ids T6, T12, T13, T14, T15, T16, T17 (all in section 8 table).

**SC**: 10 H2 sections, 10/10.

## Variant 2 (refactorer) working

**RC (7.0/10)**
- R1 shipped (1): paragraph B in `submit`, T1-T3.
- R2 designed-but-deferred (0.5): cut; five-slot order pin T7, mapping table, nine headings listed for an overrule.
- R3 designed-but-deferred (0.5): section 6 design and draft sentence, "Not built in C9"; golden tests deferred to #799/#792.
- R4 shipped (1): sentence A in `common`, T6.
- R5 bare deferral (0): "No regression-gate sentence ships", minimal form not drafted.
- R6 shipped (1): pin test T9 (closeout already built).
- R7 bare deferral (0): no home chosen, three-home table, "recommend none now".
- R8 shipped (1): inside sentence B, T5.
- R9 shipped (1): T8 (no new slot).
- R10 shipped (1): T10 brief untouched, existing tests unedited.

**IC**: contradictions 8 = X-001, X-002, X-007, X-008, X-010, X-011, X-012, X-015. Claims 76 = decisions 7 + facts 8 + scope rows 13 + template paragraphs 2 + mapping rows 8 + round bullets 7 + closeout/audit 6 + tests 11 + risks 7 + rulings 7.

**SR**: concrete 64, vague 12.
- Concrete examples: (1) `orca_worktree.py:882-889` replacement of `<N>` and `<R>`; (2) sentence B quoted in full; (3) T7 lists the 13 block names in file order; (4) `brief.build` has 17 callers, all tests; (5) `uv run pytest tests/skills/test_launch_prompt_c9.py -v`.
- Vague examples: (1) "UNVERIFIED which of them pins the `submit` text" (fact 7); (2) "How it imports `render_prompt` ... is UNVERIFIED"; (3) "Medium until read" (R3); (4) "remaining_file name" unknown (section 6); (5) "no home chosen yet" (audit).

**DC**: 20/20 resolved. Checked: section 3 to sections 5, 6, 7, 9, 10; section 7 to T9 (section 8); risks R1-R7 and rulings 1-7 point at sections 10, 3, 5; "fact 7" resolves in section 2; T1, T5, T7, T9, T10 exist.

**SC**: 10 H2 sections, 10/10.

## Variant 3 (QA) working

**RC (8.0/10)**
- R1 shipped (1): three-line policy in `submit`, `test_submit_prompt_carries_fixes_refs_policy`.
- R2 bare rejection (0): "No nine section headings or order are adopted or pinned".
- R3 designed-but-deferred (0.5): section 6 contract (inputs, validation, three labels), no tests now.
- R4 shipped (1): secrets sentence in three files, equality test.
- R5 shipped (1): conditional gate sentence, reported in `worker_done` body or evidence file; no command named.
- R6 shipped (1): existing test `test_closeout_protocol.py:1269-1278` cited.
- R7 designed-but-deferred (0.5): closeout home chosen, acceptance bullets, unbuilt.
- R8 shipped (1): skill sentence plus `test_skill_states_no_script_checks_scope`.
- R9 shipped (1): `test_brief_output_stays_template_only`, no interpolation rule.
- R10 shipped (1): contract/brief equality test; the HEAD golden edit is missed (counted as X-005 in IC).

**IC**: contradictions 6 = X-002, X-004, X-005, X-006, X-015, X-016. Claims 117 = decision/boundary 9 + baseline bullets 7 + scope rows 13 + wording statements 12 + reachability statements 12 + round contract 16 + closeout/audit 17 + tests and acceptance 15 + risks 10 + rulings 6.

**SR**: concrete 92, vague 25.
- Concrete examples: (1) "`brief.py:49-80`" cite; (2) "`test_closeout_protocol.py:1269-1278`"; (3) the three quoted Fixes/Refs sentences; (4) three round labels `Round:`, `Earlier pull requests:`, `Remaining items file:`; (5) 13 named proposed tests.
- Vague examples: (1) "exact filename, path pattern and builder entry point are UNVERIFIED"; (2) "Choose a bounded input size with #799"; (3) "Run with the repository's approved commands"; (4) "documented regression gate" with no command; (5) "Remaining source document paths: seed brief, enrichment ..." with no paths.

**DC**: 5/6 resolved. Resolved: "decided by this table" (section 3), "the tests below" (section 8), "my closeout preference" (section 9 to section 7), "the future block has three labels" (section 6), "contract section 5" (resolves to WORKER-CONTRACT cite in section 5). Unresolved: the closing "Remaining source document paths" list (section 9) names documents without paths. No T-n or R-n ids exist to check.

**SC**: 9 H2 sections, 9/10 = 0.900.
