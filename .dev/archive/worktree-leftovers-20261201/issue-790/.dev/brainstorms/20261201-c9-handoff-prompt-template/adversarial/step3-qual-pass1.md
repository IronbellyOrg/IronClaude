# Step 3 qualitative scoring, pass 1 (order: V1, V2, V3)

Totals: V1 = 28/30, V2 = 27/30, V3 = 24/30. Edge-case floor (at least 1 of E1-E5): all three PASS (5/5 each).

## Variant 1 (opus-architect)

K1 repo checks (opened): `launch-prompt.md:13-77` (block text, `:42` pr-submit step, `:69-77` three-line result: match); `orca_worktree.py:853-889`, `:2013`, `:2037-2038`, `:912-913` (match); `brief.py:52-80`, `:62`, `:79-80` (match); `predicates.py:63-65` (match); `WORKER-CONTRACT.md:341-350` with Outward line at `:348` (match); `settle.md:22,28,66` (match); `settle.sh:686,695,797` (match); `test_closeout_protocol.py:1273`, `:2637`, `:3213` (match); `test_issue_orca_worktree.py:1119,1143-1248` (match); `test_brief.py:21-30` HEAD golden, `:123-132`, `:252-276` (match); `HANDBACK_MAX` absent from src (match); `SKILL.md:24,112` (match). No error found.

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | MET | Scope table covers every requirement: R1 "T2 ... T3 `--scope partial`", R2 cut plus mapping, R3 "T9/T10", R5 "Run the regression gate", R6 "ALREADY BUILT", R7 "Design recorded in section 7", R8 "5.3 Skill statement", R9 "No sentence holds an issue-derived value", R10 "T16/T17 (edited)". |
| C2 | MET | "T12 ... round 5; round 2 with no prior; ... a repeated prior; prior 0; round `2; rm`"; "`remaining.md` missing or hostile" risk row. |
| C3 | MET | "DEFERRED to #792", "DEFERRED to #733", "#799 owns that gate"; R3 ruling for `brief.build` wiring. |
| C4 | MET | Section 8: "Existing tests that must still pass unedited ... Then `make sync-dev` and `make verify-sync`"; per-test asserts. |
| C5 | MET | Scope table OUT rows: "Orca task-spec field names OUT", "S04-F23, S04-F29 OUT", "CLI verb for `brief.build` OUT". |
| K1 | MET | Citations checked as listed above (more than three files). |
| K2 | MET | Uses existing `render_prompt` block selection and `outcome: failed`; "no schema change"; `--scope` mirrors `orca_worktree.py:2037-2038`. |
| K3 | MET | "block", "carrier", "issue-line block" used the same way throughout. |
| K4 | MET | No contradiction found; round block file order vs render order reconciled ("placed after the `full` block so the file order matches the render order"). |
| K5 | MET | Each decision cites file:line and a rationale ("A third template would be a second source ... and would drift"). |
| T1 | MET | Sections 1 summary, 2 facts, 3 scope, 4 carrier, 5 sentences, 6 round, 7 closeout, 8 tests, 9 risks, 10 rulings. |
| T2 | MET | Numbered H2 sections with uniform sub-labels (5.1, 5.2, 5.2a, 5.3, 5.4). |
| T3 | MET | Separate sections for facts, scope, sentences, round design, tests, risks. |
| T4 | MET | "(section 5.2a)", "section 7", "T6 and T16 pin them equal"; test IDs T1-T18; ruling IDs R1-R7. |
| T5 | MET | Scope IN/OUT/DEFERRED verdict table, normative exact sentences, test table, rulings with defaults. |
| L1 | MET | Exact sentences, e.g. "Write `Fixes <R>#<N>` only when ... Otherwise write `Refs <R>#<N>`". |
| L2 | MET | Named tests, file:line, ROUND_MAX = 4, exact refusal text "`bad round`". |
| L3 | MET | Each section opens with its purpose (e.g. "Carrier decision and the section order"). |
| L4 | NOT MET | No evidence found, searched sections 1-4 and 10: "SEC-16", "QG1 OD-2", "AU1-AU8", "R38" used without definition. |
| L5 | MET | Section 10 table: each ruling has a "Default if no ruling". |
| Q1 | NOT MET | No evidence found, searched section 9: risk table has Risk, Effect, Mitigation columns but no probability. |
| Q2 | MET | Section 9: every row has a Mitigation entry. |
| Q3 | MET | "a failed gate surfaces as `outcome: failed`"; "Missing file means outcome `blocked`". |
| Q4 | MET | "`result.md` is parsed by code ... (UNVERIFIED which parser)"; "The level-none brief later gains a PR route (#733)". |
| Q5 | MET | Section 8 tests T1-T18, plus "make verify-sync". |
| E1 | MET | T12 round 2 with no prior; one prior in T10; "1..`round_no - 1`" prior PRs; max round 5 refused. |
| E2 | MET | "`Secrets:` ... three copies, pinned equal by a test"; round block vs `test_pr2_prompt_submit_adds_the_submit_block`. |
| E3 | MET | T4 "`--scope partial` without `--submit` exits 2"; validation table with bool/int guards. |
| E4 | MET | "`ROUND_MAX = 4` ... pinned equal by a test (T14)"; "`HANDBACK_MAX` 3 plus the first round". |
| E5 | MET | "`PR_TOKENS` (`:1119`) must not appear in the new `Secrets:` line or the `round` block". |

Subtotals: Completeness 5/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk 4/5, Edge 5/5. Total 28/30. Floor: PASS.

## Variant 2 (sonnet-refactorer)

K1 repo checks (opened): `orca_worktree.py:872-873,882-884,892-905` (match); `launch-prompt.md:9-10,13-22,36-42,69` (match); `brief.py:17,:62` (match); `test_brief.py:123-133,252-276` (match); `WORKER-CONTRACT.md:341-350` (match); `settle.md:28,62-66` (match); `SKILL.md:24,112` (match); `test_issue_orca_worktree.py` exists. Not checked: "brief.build has 17 callers". No error found.

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | NOT MET | No evidence found, searched sections 1, 3, 4, 8: R3 round block deferred ("Deferred tests (owned by #799 ...)"), R5 "No regression-gate sentence ships", R7 audit deferred with no design, R2 cut with no test of the nine headings. |
| C2 | MET | Section 9 R1-R7; "Both ... UNVERIFIED ... `/sc:pr-submit` rewrites the `--body`"; R4 "running agents are unaffected". |
| C3 | MET | "DEFERRED to #799", "#792, #733"; R3 "Read the six test files before editing". |
| C4 | MET | Section 8 test table T1-T11 plus "Sync checks before commit". |
| C5 | MET | Scope table OUT rows ("Nine-section template and builder module OUT", "Handoff-secret scanning OUT"). |
| K1 | MET | Citations checked as listed above. |
| K2 | MET | Two insertions only; "no other line changes"; uses existing `<N>`/`<R>` replacement. |
| K3 | MET | "block", "carrier", "`submit`", "`common`" used consistently. |
| K4 | MET | No contradiction found; the "left out 'report it in your result'" note matches the three-line result (`launch-prompt.md:69`). |
| K5 | MET | Each decision has a "Why (refactorer view)" with file:line. |
| T1 | MET | Sections 1-10 run decisions, facts, scope, text, nine-section, round design, closeout, tests, risks, rulings. |
| T2 | MET | Numbered H2 sections with a flat structure. |
| T3 | MET | Separate sections for text, round design, closeout, tests. |
| T4 | MET | "(section 10)", "(section 5)", "T9", "T1 and T9 pin both ends". |
| T5 | MET | Scope table, exact sentences A and B, test table, rulings. |
| L1 | MET | Sentences A and B are exact; "When in doubt, write `Refs`". |
| L2 | MET | Named tests T1-T11 and file:line facts. |
| L3 | MET | Each section titled by purpose. |
| L4 | NOT MET | No evidence found, searched sections 1-3: "SEC-16", "R38", "OD-2", "S04-F24" undefined. |
| L5 | MET | Section 10 lists 7 numbered rulings with recommendations. |
| Q1 | NOT MET | No evidence found, searched section 9: R3 says "Medium until read" only; no probability on the other risks. |
| Q2 | MET | Section 9: every risk has a Mitigation. |
| Q3 | MET | "if one is golden, update it in the same change"; R6 "file a separate issue". |
| Q4 | MET | Final paragraph: "whether `/sc:pr-submit` rewrites the `--body` it is given (would defeat sentence B ...)". |
| Q5 | MET | Section 8 tests and sync checks. |
| E1 | MET | Section 6: "`round` must be an int in 2..4 ... `prior_prs` must be non-empty and equal `round - 1` in length". |
| E2 | MET | R4: "`cmd_prompt` keeps an existing prompt when the agent has read it (`orca_worktree.py:893-905`)". |
| E3 | MET | "never force-push absent from the prompt (UNVERIFIED if a hook covers it)"; T8 "no new free-text slot". |
| E4 | MET | "`prior_prs` ... equal `round - 1` in length". |
| E5 | MET | R4: "`common` is shared by all levels; a secrets sentence there changes every launched prompt". |

Subtotals: Completeness 4/5, Correctness 5/5, Structure 5/5, Clarity 4/5, Risk 4/5, Edge 5/5. Total 27/30. Floor: PASS.

## Variant 3 (haiku-qa)

K1 repo checks (opened): `brief.py:49-80,3-9` (match); `launch-prompt.md:20-42,68-77` (match); `test_issue_orca_worktree.py:1143-1248` (match); `test_closeout_protocol.py:1269-1278` (match); `orca_worktree.py:853-914,892-905` (match); `WORKER-CONTRACT.md:315-317` (match); `test_brief.py:209-239,252-308` (match); `predicates.py:63-65` (match). No citation error. Correctness problem found for K4: see below.

| Criterion | Verdict | Evidence |
|---|---|---|
| C1 | NOT MET | No evidence found, searched sections 3, 4, 8: no part-done or full-scope test for R1 (only "contains the exact Fixes/Refs sentences"); R3 "DEFER to #799"; R2 "OUT"; R7 "excludes its implementation". |
| C2 | MET | Section 6 rejects "duplicate PR numbers, zero, negatives, booleans, ... symlink escapes"; "A failed gate stays failed". |
| C3 | MET | "DEFER to #792", "DEFER to #733", "DEFER to #799". |
| C4 | MET | "Implementation is acceptable when all selected tests pass through real entry points and every existing prompt, boundary and closeout test still passes." |
| C5 | MET | Scope table OUT and DEFER rows ("Secret scanning DEFER to #802", "Coordinator brief CLI OUT"). |
| K1 | MET | Citations checked as listed above. |
| K2 | MET | Uses existing `prompt` path; "C9 defines no new `worker_done` field". |
| K3 | MET | "launched-agent", "supervised", "carrier" used consistently. |
| K4 | NOT MET | No evidence found that it is consistent: it adds secrets and gate sentences to the level-none brief head (section 4) and requires "contract and boundary tests continue to pass unchanged" (T `test_keep_rule`, section 8). `tests/issue_pipeline/test_brief.py:21-30` pins the brief HEAD golden verbatim, so the head edit contradicts "unchanged". |
| K5 | MET | Evidence stated per bullet, e.g. "Source: ...brief.py:3-9". |
| T1 | MET | Sections 1-9 order decision, baseline, scope, wording, reachability, round, closeout, tests, risks. |
| T2 | MET | Numbered H2 sections, flat bullets. |
| T3 | MET | Separate sections for wording, reachability, round, closeout, tests. |
| T4 | NOT MET | No evidence found, searched all sections: no table of contents, test IDs, ruling IDs or "see section N" references. Only a closing list of source paths. |
| T5 | MET | "The following quoted sentences are normative"; "Required audit acceptance"; acceptance-criteria heading. |
| L1 | NOT MET | No evidence found that it is unambiguous: the gate sentence "If this task changes implementation and authorizes test execution" is conditional, with a loose test (`test_regression_gate_outcome_not_misread` "reporting-mapping test only"). Filename and path pattern "UNVERIFIED". |
| L2 | MET | Exact quoted sentences in section 4; named tests; file paths with line numbers. |
| L3 | MET | Each section's purpose is clear from its heading. |
| L4 | NOT MET | No evidence found, searched sections 1-3: "R38", "SEC-16", "AU1-AU8" used without definition. |
| L5 | MET | Final paragraph lists the owner rulings required before implementation. |
| Q1 | NOT MET | No evidence found, searched section 9: Impact column but no probability. |
| Q2 | MET | Section 9 Mitigation column for every risk. |
| Q3 | MET | "if it cannot run, report not run and why, never a pass"; "Both body and criteria unavailable is escalated". |
| Q4 | MET | "Supervised bridge remains unobserved | Untested dispatch path"; "No live GitHub calls in unit tests". |
| Q5 | MET | Section 8 golden tests and "manual, owner-run launch". |
| E1 | MET | "Round 1 accepts no history/file ...; round 2 requires history and a remaining file". |
| E2 | MET | "The kept-prompt branch must remain unchanged; a live launch is not silently rewritten". |
| E3 | MET | "Reject absolute paths, traversal, control characters, ... unknown fields". |
| E4 | MET | "Do not add `Round n of at most 4`: cap enforcement belongs to the loop"; "do not infer that one PR equals one round". |
| E5 | MET | "position additions before the level block"; "Do not infer that a research/spec/plan task authorizes implementation". |

Subtotals: Completeness 4/5, Correctness 4/5, Structure 4/5, Clarity 3/5, Risk 4/5, Edge 5/5. Total 24/30. Floor: PASS.
