# Step 3 qualitative pass 2 (reversed order: Variant 3, Variant 2, Variant 1)

Method: Claim-Evidence-Verdict, binary, no partial credit. Rubric: step3-rubric.md. Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-790.

Totals: Variant 3 = 24/30, Variant 2 = 27/30, Variant 1 = 27/30. Edge-case floor (at least 1 of E1-E5): all three pass (5 of 5 each), so all are eligible as base.

## K1 citation spot-checks (files opened)

- V3: brief.py:49-80 (nonce regex at 49, build 52-80, correct); launch-prompt.md:20-42 and 68-77 (correct); orca_worktree.py:853-914 and 892-905 (correct); test_closeout_protocol.py:1269-1278 (correct); predicates.py:63-65 (correct); WORKER-CONTRACT.md:315-317 (correct); test_brief.py:209-239, 252-308 (correct).
- V2: launch-prompt.md:13-22, 36-42, 69 (correct); orca_worktree.py:844, 872-873, 882-889, 893-905 (correct); worker-brief.txt:16 (correct); test_brief.py:123-133, 252-276 (correct); settle.md:28, 62-66 (correct); sc-closeout-protocol/SKILL.md:24, 112 (correct).
- V1: brief.py:52-80, 62, 79-80 (correct); orca_worktree.py:846-850, 2007-2022, 2013, 2037-2038, 912-913 (correct); test_issue_orca_worktree.py:1119, 1160-1171 (correct); settle.sh:686, 695, 797 (correct); settle.md:22, 28 (correct); test_closeout_protocol.py:1273, 2637, 3213 (correct); issue-feature-simple.md:53 (correct); WORKER-CONTRACT.md:341-350, line 348 (correct); SKILL.md:24, 112, 116 (correct).
- Contradiction found for V3 (K2, K4): tests/issue_pipeline/test_brief.py:21-30 holds `HEAD` as a literal string golden used by `golden()` (line 59-60). V3 adds the secrets and gate sentences to the brief head yet says "test_keep_rule: the existing contract and boundary tests continue to pass unchanged" and "Tests must not be weakened to accommodate new template text". Adding head lines breaks that literal golden, so the golden must be edited (V1 states this and edits it on purpose, T17).

---

## Variant 3 (haiku-qa)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all R1-R10 | NOT MET | No evidence found, searched sections 3, 4, 6, 7, 8: R2 "No nine section headings or order are adopted or pinned"; R3 and R7 are deferred designs only; R1 has one render test and no part-done vs full-scope pair (section 8 `test_submit_prompt_carries_fixes_refs_policy`). |
| C2 edge cases/failures | MET | Section 6: "Reject inconsistent combinations, duplicate PR numbers, zero, negatives, booleans, floats, numeric strings, overflow..."; section 4 "if it cannot run, report not run and why, never a pass". |
| C3 dependencies | MET | Section 5: "Test the operation through its real argument parser"; section 3 defers to "#799", "#792", "#733". |
| C4 success criteria | MET | Section 8: "Implementation is acceptable when all selected tests pass through real entry points and every existing prompt, boundary and closeout test still passes." |
| C5 out of scope | MET | Section 3 table, rows marked OUT (Orca task field names, coordinator brief CLI). |
| K1 no factual errors | MET | Seven citations opened and all correct (see K1 list); proposed tests are labelled "none exist today". |
| K2 feasible | NOT MET | Adds sentences to the brief head (section 4) while requiring existing tests "pass unchanged" (section 8 `test_keep_rule`); test_brief.py:21-30 literal HEAD golden cannot pass unedited. |
| K3 terminology | MET | "launched-agent", "supervised worker brief", "level-none" used the same way throughout (sections 1, 4, 5). |
| K4 no contradictions | NOT MET | "Tests must not be weakened to accommodate new template text" / "continue to pass unchanged" (section 8) vs the new head sentences (section 4, `test_level_none_brief_head_has_secrets_and_gate`). |
| K5 supported claims | MET | Section 2 gives a Source file:line for each baseline claim, e.g. "Source: .../brief.py:49-80". |
| T1 section order | MET | Decision, baseline, scope, wording, reachability, deferred, closeout, tests, risks, rulings. |
| T2 hierarchy | MET | Ten `##` sections, no uneven nesting. |
| T3 separation | MET | Wording (4), reachability (5), deferred round contract (6), closeout (7) in separate sections. |
| T4 navigation | NOT MET | No evidence found, searched sections 1-10: no table of contents and no cross-references like "see section N" or rule IDs. |
| T5 spec conventions | MET | "The following quoted sentences are normative"; section 7 "Required audit acceptance"; scope table with IN/OUT/DEFER. |
| L1 unambiguous | MET | Exact quoted sentences in section 4, e.g. "Write `Fixes <R>#<N>` ... only when this pull request fully delivers every requirement of the issue". |
| L2 concrete | MET | 13 named proposed tests in section 8, exact sentences, file:line sources. |
| L3 section purpose | MET | Each `##` heading states one purpose. |
| L4 terms defined | NOT MET | No evidence found, searched sections 1-9: "AU1-AU8", "level-none", "SEC-16" used with no definition; "UNVERIFIED" defined only at the end (section 9). |
| L5 next steps | MET | Section 9: "Owner rulings required before implementation: approve the reduced C9 scope; approve exact sentences; ...". |
| Q1 3 risks with prob+impact | NOT MET | Section 9 table has columns Risk, Impact, Mitigation only; no probabilities. |
| Q2 mitigation each | MET | Every section 9 row has a mitigation, e.g. "Default wording plus person-run post-merge audit". |
| Q3 failure/recovery | MET | Section 4 "if it cannot run, report not run and why"; section 9 "Audit assigned but never built | ... explicit unbuilt status with named owner follow-up". |
| Q4 external deps | MET | Section 4 "A closing keyword can close the issue at merge"; section 9 "Supervised bridge remains unobserved ... labeled integration gap". |
| Q5 validation | MET | Section 8 golden tests; section 7 read-only post-merge audit. |
| E1 collections | MET | Section 6: "Round 1 accepts no history/file ... round 2 requires history"; "do not silently truncate history". |
| E2 state interactions | MET | Section 5: "The kept-prompt branch must remain unchanged"; "existing sessions need an approved new launch". |
| E3 guard gaps | MET | Section 6 path rules: "Reject absolute paths, traversal, control characters ... symlink escapes"; section 8 `test_submit_rejected_at_worktree_level_unchanged`. |
| E4 count divergence | MET | Section 6: "do not infer that one PR equals one round"; "Do not add `Round n of at most 4`". |
| E5 combined effects | MET | Section 8 `test_level_none_brief_forbidden_commands_unchanged`; section 9 "Gate sentence read as authority to run tests". |

Subtotals V3: Completeness 4/5, Correctness 3/5, Structure 4/5, Clarity 4/5, Risk 4/5, Edge 5/5. Total 24/30. Edge floor: PASS (5 of 5).

---

## Variant 2 (sonnet-refactorer)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all R1-R10 | NOT MET | No evidence found, searched sections 1, 3, 6, 7: R2 is replaced ("Cut. Do not adopt the 655 nine-section order"); R5 "No regression-gate sentence ships"; R3 and R7 deferred. |
| C2 edge cases/failures | MET | Section 6 "`prior_prs` must be non-empty and equal `round - 1` in length. Any failure raises `ValueError`"; section 9 R3 "if one is golden, update it in the same change". |
| C3 dependencies | MET | Section 8 "Sync checks before commit: `make sync-dev`, `make verify-sync`"; section 10 unverified items listed. |
| C4 success criteria | MET | Section 1 "Ships in C9: Fixes/Refs sentence, no-secrets sentence, block-order pin, golden tests, `already_closed` pin"; section 8 T1-T11 assertions. |
| C5 out of scope | MET | Section 3 table, OUT rows for the nine-section template, Orca task-spec fields, new `brief.build` verb. |
| K1 no factual errors | MET | Seven or more citations opened, all correct (see K1 list). Fact 7 openly marks six test files as unread. |
| K2 feasible | MET | Edits only `launch-prompt.md` blocks and adds one new test file; leaves the brief and its goldens alone (section 4 "no other line changes"). |
| K3 terminology | MET | "`common`", "`submit`", "block order" used the same way in sections 4, 5, 8. |
| K4 no contradictions | MET | "I left out 'report it in your result' on purpose: the `result` block fixes the file to exactly three lines" matches launch-prompt.md:69-77 and T11. |
| K5 supported claims | MET | Section 2 "Facts relied on (file:line)" numbered 1-8. |
| T1 section order | MET | Decisions, facts, scope, text, nine-section question, round design, closeout, tests, risks, rulings. |
| T2 hierarchy | MET | Ten `##` sections. |
| T3 separation | MET | Section 5 (nine sections), 6 (round), 7 (closeout) are separate. |
| T4 navigation | MET | "(section 10)", "(section 3)", "T9" references, e.g. "Decide... (section 4)"; short-names list at top. |
| T5 spec conventions | MET | Scope table with IN/OUT/DEFERRED, "exact sentences", test table with Asserts column, rulings list. |
| L1 unambiguous | MET | Sentence B: "`Fixes <R>#<N>` only when this pull request delivers every item of the issue, or `Refs <R>#<N>` when any item is left". |
| L2 concrete | MET | T1-T11 with names and assertions; exact block order list in T7. |
| L3 section purpose | MET | Each section header states a purpose. |
| L4 terms defined | NOT MET | No evidence found, searched sections 1-10: "OD-2", "R38", "AU1-AU8", "S04-F24", "C21" are used with no definition (only file short names and UNVERIFIED are defined, at the top). |
| L5 next steps | MET | Section 10: "1. Accept the cut? ... Yes or no." through 7. |
| Q1 3 risks with prob+impact | NOT MET | Section 9 table has Risk and Mitigation only; no probability or impact columns (one "Medium until read"). |
| Q2 mitigation each | MET | Every row R1-R7 has a mitigation. |
| Q3 failure/recovery | MET | R3 "Read the six test files before editing; if one is golden, update it in the same change." |
| Q4 external deps | MET | Section 10 "whether `/sc:pr-submit` rewrites the `--body` it is given (would defeat sentence B)". |
| Q5 validation | MET | Section 8 golden tests T1-T11; sync checks. |
| E1 collections | MET | Section 6 "`prior_prs` must be non-empty and equal `round - 1` in length"; "`round` must be an int in 2..4". |
| E2 state interactions | MET | R4 "`cmd_prompt` keeps an existing prompt when the agent has read it ... so running agents are unaffected." |
| E3 guard gaps | MET | Section 4 "Only a `--submit` run carries B, because `submit` is dropped otherwise"; T4 no Fixes/Refs without submit. |
| E4 count divergence | MET | Section 6 length equals `round - 1`; "cap UNVERIFIED". |
| E5 combined effects | MET | T6 "For levels `worktree`, `full`, with and without `submit`, and every stage"; T7 ordering across blocks. |

Subtotals V2: Completeness 4/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk 4/5, Edge 5/5. Total 27/30. Edge floor: PASS (5 of 5).

---

## Variant 1 (opus-architect)

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 all R1-R10 | NOT MET | No evidence found, searched sections 1, 3, 5.4, 7: R2 "Cut"; R5 has no `worker_done` field ("C9 adds no `result.md` line and no `worker_done` field"); R7 "DEFERRED to a new issue". |
| C2 edge cases/failures | MET | T12 "round 5; round 2 with no prior; round 2 with two priors; round 1 with a prior; a repeated prior; prior 0; round `2; rm`"; round block "If that file is missing, go to the last step and write outcome `blocked`". |
| C3 dependencies | MET | Section 10 R3 "Which issue wires `brief.build`"; section 8 "Then `make sync-dev` and `make verify-sync`"; defers to #799, #792, #733. |
| C4 success criteria | MET | Section 8 "Existing tests that must still pass unedited: `test_pr1` to `test_pr4` ..."; T1-T18 assertions. |
| C5 out of scope | MET | Section 3 rows marked OUT: "Orca task-spec field names", "Issue text in the prompt". |
| K1 no factual errors | MET | Ten or more citations opened, all correct (see K1 list). |
| K2 feasible | MET | Extends `render_prompt` with defaulted kwargs (section 6) and edits the HEAD golden on purpose (T17 "`test_brief.py:21-30` gains the `Secrets:` line"), matching the real golden at test_brief.py:21-30. |
| K3 terminology | MET | "issue-line block", "`round` block", "carrier" used consistently across sections 4-6. |
| K4 no contradictions | MET | Section 1 "Gate: C9 ships the instruction sentence only" matches 5.2 step 2 and 5.4 "no `result.md` line"; round block placement in section 4 matches section 6. |
| K5 supported claims | MET | Section 2 file:line for every baseline fact; Grep results dated "(Grep, 2026-12-01)". |
| T1 section order | MET | Summary, ground truth, scope, carrier, sentences, round, closeout, tests, risks, rulings. |
| T2 hierarchy | MET | Ten `##` sections with `**` sub-labels and numbered 5.1-5.4. |
| T3 separation | MET | Sections 5, 6, 7 separate secrets/PR, round, closeout concerns. |
| T4 navigation | MET | "section 5.2a", "ruling R5", "R1" through "R7" ID table in section 10; T-number references. |
| T5 spec conventions | MET | Scope rows keyed by "S04-F28" etc., normative sentences, numbered tests T1-T18, rulings with defaults. |
| L1 unambiguous | MET | "Write `Fixes <R>#<N>` only when, once this pull request merges, every acceptance criterion of issue <N> is delivered, by this pull request together with any earlier pull requests". |
| L2 concrete | MET | Exact step list 5.2, ROUND_MAX = 4, validation table with refusal text. |
| L3 section purpose | MET | Each `##` heading states one purpose. |
| L4 terms defined | NOT MET | No evidence found, searched sections 1-10: "QG1 OD-2", "FR-35", "WC-5", "AU1-AU8", "SEC-16" are used with no definition; "UNVERIFIED" is never defined. |
| L5 next steps | MET | Section 10 table: "R1 ... Default if no ruling: Block order plus mapping". |
| Q1 3 risks with prob+impact | NOT MET | Section 9 columns are Risk, Effect, Mitigation; no probability. |
| Q2 mitigation each | MET | Every section 9 row names a mitigation, e.g. "T14 pinned equal". |
| Q3 failure/recovery | MET | "Missing file means outcome `blocked`"; "If R4 is refused, the issue text records 'audit not built ...'". |
| Q4 external deps | MET | Section 9 "A worker writes `Fixes` on a partial PR anyway | GitHub closes the issue at merge". |
| Q5 validation | MET | Tests T1-T18; deferred closeout audit "print one new `why` token, `closed_by_fixes`". |
| E1 collections | MET | Section 6 table: "round 1 has no `prior_prs`; round 2 or more has 1..`round_no - 1` of them"; T12. |
| E2 state interactions | MET | Section 5.1 three `Secrets:` copies pinned equal across prompt, brief and contract (T6, T16). |
| E3 guard gaps | MET | T4 "`--scope partial` without `--submit` exits 2 and writes no file". |
| E4 count divergence | MET | Section 6 "Cap": "`HANDBACK_MAX` 3 plus the first round", T14 pins "at most 4" equal to `ROUND_MAX`. |
| E5 combined effects | MET | Section 8 "`PR_TOKENS` (`:1119`) must not appear in the new `Secrets:` line or the `round` block, which T6 and `test_pr4` together check." |

Subtotals V1: Completeness 4/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk 4/5, Edge 5/5. Total 27/30. Edge floor: PASS (5 of 5).
