# Diff Analysis: Reviewer Card Comparison (reflect-pre, plan versus spec, run 2)

## Metadata
- Generated: 2026-12-22T15:23:24Z
- Variants compared: 2 (V1 = variant 1, reviewer 1, persona analyzer, model class sonnet; V2 = variant 2, reviewer 2, persona qa, model class haiku)
- Mode: A (--compare), Step 1 (Diff Analysis); depth standard; focus correctness, coverage, deviation-classification
- Subject: both cards review the same plan (`.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/TASK-WF-designSpecR2-20261222-145506.md`, "plan") against its spec snapshot (same folder, `source.md`, "spec")
- Inputs: `variant-1-original.md`, `variant-2-original.md` (same folder; trailing whitespace stripped, otherwise identical to the cards)
- Blind calibration blocks (copied from the cards, used to weight the debate, not the reviewers' own tone): V1 card score 0.77 (per finding F1 0.90, F2 0.70, F3 0.85, F4 0.15); V2 card score 0.72 (per finding F1 0.85, F2 0.80, F3 0.70)
- Live files read by the orchestrator, read-only, in pieces of at most 80 lines: the plan (lines 14-40, 40-119, 180-259, 260-311), `source.md` (lines 60-129), `tests/skills/test_issue_prepare.py` (lines 1012-1100, 1104-1165, 1170-1200), `issue_prepare.py` (grep), `issue_criteria.py` lines 74-76, `done-check.md` line 15, `coverage-matrix.json` (summary and the rows citing source lines 118-119)
- Taxonomy levels: L1 surface, L2 structural, L3 state mechanics, guards, boundaries (a gate or acceptance check that can or cannot pass is tagged L3)
- Total differences found: 24 (structural 7, content 7, contradictions 5, unique 8 listed separately and not debated, shared assumptions promoted 5); debated points = S 7 + C 7 + X 5 + A 5 = 24
- Categories: structural (7), content (7), contradictions (5), unique (8), shared assumptions (7 enumerated, 5 promoted)

## Structural Differences
| # | Area | V1 | V2 | Level | Severity |
|---|------|----|----|-------|----------|
| S-001 | Header identity fields | persona analyzer, `model: claude-sonnet-5-5`; self-report line says `claude-gw-tier1b` (a different identity) | persona qa, `model: claude-haiku-5-5`; self-report says "ChatGPT; exact runtime model identifier unavailable" | L1 | Low |
| S-002 | Number and shape of findings | 4 findings (F1 and F2 MAJOR blocking; F3 and F4 MINOR) plus a "Not verified" paragraph | 3 findings (F1 MAJOR blocking; F2 and F3 MAJOR, blocking false) | L1 | Low |
| S-003 | Verdict statement | No PASS or FAIL word anywhere; the opening says "Two defects in the plan's own acceptance checks do not hold up" and the block carries `blocking: true` twice | Opens "**FAIL: one blocking finding and two nonblocking findings.**" | L2 | Medium |
| S-004 | Severity and blocking encoding versus prose labels | Prose and block agree (F1, F2 blocking; F3, F4 minor) | Prose says F2 "Medium" and F3 "Medium"; the block gives both `MAJOR` with `blocking:false`, so label and severity disagree | L2 | Medium |
| S-005 | Citation form | Of seven plan citations, five carry quote fields, but four plan line ranges are wrong (calibrator: 55, 76, 97, 69; the ranges 243-244, 253-258 and 290 are right) | Line ranges only, no quote fields; the plan ranges are right (240-243, 253-258, 186-196, 240-253) | L1 | Medium |
| S-006 | "What was checked" part | A 14-bullet list of what was verified true, each with a file and line | One sentence ("I checked the test counts, acceptance checks, task dependencies, and coverage rows") | L1 | Low |
| S-007 | Deviation classification labels | None; uses a `category` tag (`unpassable-check`, `other`) | Labels each finding with a taxonomy word: "Decision, Drift" (F1), "Drift, consumer-unknown" (F2), "Drift" (F3) | L2 | Medium |

## Content Differences
| # | Topic | V1 approach | V2 approach | Level | Severity |
|---|-------|------------|------------|-------|----------|
| C-001 | Task 16 gate "`uv run pytest tests/skills/test_issue_prepare.py -q` still passes" cannot pass while Task 17 may not change an existing test | F1 blocking: names four tests (lines 1025-1033, 1052-1062, 1079-1089, 1152-1159), says the fake World has no `priorityField` before Task 17 so the extra row is `not set ... field not found` and the last line becomes `prepare: partial`, and says the exact lists fail even after Task 17; offers two repairs (update the four expected lists and allow it in the plan, or make the new rows opt-in) | F1 blocking: same defect, cites lines 1025-1062 only, repair stated as "explicit updates to existing expectations and earlier test-fixture changes", plus "changes when the passing-test gate runs" | L3 | High |
| C-002 | Task 1 acceptance sentence about which `layout_problems` messages the 28 items show | F2 blocking: no mutation yields `Acceptance Criteria is not after Priority` (L4b), so the exceptions list needs a third message or a ninth mutation | Not raised; says it checked acceptance checks | L3 | High |
| C-003 | Dependency list of Task 12 (`Depends on: Task 11, Task 7`) against its "all 28 items passed" check | Not raised | F2: omits Tasks 8, 9, 10; numeric order hides it; Medium, not blocking | L2 | Medium |
| C-004 | Source D-B3 and D-B4 (source.md:118-119) carried into Tasks 16-17, and the coverage inventory of them | Not raised (coverage statement is task-level) | F3: the matrix omits case-insensitive Project option match, read-back, agreement format and mismatch-to-partial; says "Tasks 16-17 carry them" | L2 | Medium |
| C-005 | Line numbers cited for the reader's heading regexes (plan line 34 says `issue_criteria.py` "lines 74 to 76") | F3 minor: 74 is `_FENCE`, regexes are lines 75 and 76 | Not raised | L1 | Low |
| C-006 | `sc-closeout-protocol/refs/done-check.md:15` still says "Done when" | F4 minor: not in the Task 20 lead list | Not raised | L1 | Low |
| C-007 | Unverified predictions (9 failed and 19 passed; `## Acceptance Criteria` before character 20,000 of `ISSUE-FULL.md`; runtime results) | "Not verified": names both as stop-rule risks, not wrong edits | "Runtime results, live Project fields, and the predicted test counts remain unverified" | L2 | Low |

## Contradictions
| # | Point of conflict | V1 position | V2 position | Level | Impact |
|---|-------------------|-------------|-------------|-------|--------|
| X-001 | Is `done-check.md` outside the Task 20 leads? | F4: "not in the Task 20 lead list" (and calls it a gap) | Not stated | L1 | Low |
| X-002 | Do Tasks 16-17 carry every D-B3 and D-B4 requirement? | Not stated | F3: "Tasks 16-17 carry them", including case-insensitive Project option matching | L3 | Medium |
| X-003 | Does the prose severity word match the block severity (V2 F2, F3)? | n/a | Prose "Medium"; block `MAJOR`, `blocking:false` | L1 | Low |
| X-004 | Are V1's cited plan line numbers right, given its statement that "almost every name, line and quoted sentence ... exists exactly as quoted"? | The plan line ranges in F1, F2, F3 (55, 76, 97, 69) are off | n/a | L1 | Medium |
| X-005 | Do the eight Task 3 mutations show every `layout_problems` message except the two the plan names? | F2: no, L4b is a third one that is not shown | Silent; says the acceptance checks were checked | L3 | High |

Truth per the live files (read by the orchestrator, before the debate):
- C-001 (both): TRUE. Plan line 243 requires `tests/skills/test_issue_prepare.py` to still pass before Task 17; plan line 253 says "change or remove no existing test"; plan line 258 requires "no removed assertion line"; plan line 24 says "No existing assertion is deleted or loosened". `tests/skills/test_issue_prepare.py:1025-1033`, `1052-1062`, `1079-1089` and `1152-1159` assert whole `lines == [...]` lists that end in `prepare: complete` or `prepare: partial` and contain no `Project Priority` or `Priority check` row. Task 16 prints those rows whenever `--priority` is given (plan line 240). The test at lines 1180-1189 (`test_a_run_with_every_item_stays_inside_the_call_budget`) asserts `lines[-1] == "prepare: complete"` and `len(world.calls) <= ip.MAX_CALLS`; it is not an exact-list test, but it fails before Task 17 extends the World and it runs inside the same 30-call budget Task 16 adds a read-back call to. Neither card names it. The spec asks only for "new cases for the Project field and the check" in this file (source.md:46); the stricter "change or remove no existing test" of Task 17 is the plan's own wording (source.md:106 applies "no assertion is deleted or loosened" to the core-template pin tests).
- C-002 / X-005 (V1 TRUE): plan line 40 says the Task 3 mutation items show every message except `Priority value line lacks the level phrase` and `Acceptance Criteria is not before the closing headings`. The mutation list at plan line 61 names, per mutation, the message it shows: criteria-sources and the count message (1), `Priority is not the first heading` (2), `headings at the end` (3), the bold-line message (4), the criteria-sources message (5), the count message (6), the Priority count message (7), the count message of that heading (8). L4b (`Acceptance Criteria is not after Priority`, source.md:63 and 76) appears in no row. V1 is right that a third message is unshown. How `layout_problems` behaves when `## Priority` is absent (mutation 7) or `## Acceptance Criteria` is absent (mutation 1) is not stated in the plan, so it is not shown that L4b fires there either. The calibrator rates the finding real but notes that behaviour as unspecified.
- C-003 (V2 TRUE): plan lines 186-188: Task 12 `Depends on: Task 11, Task 7`. Task 11 depends only on Task 3 (plan line 173), Task 7 on Tasks 5 and 6. Tasks 8, 9, 10 (the HANDOFF, BACKLOG, STANDARD edits, plan lines 132-160) are not in its dependency chain, yet its acceptance check (plan line 196) needs all 28 items green, which includes the T-real cases of those three templates. Task 21 reaches Tasks 8-10 through Tasks 15 and 14. Execution in numeric order works; the declared list is incomplete.
- C-004 / X-002 (V2 PARTLY TRUE): the matrix rows citing source.md:118-119 are INF-031 to INF-035 only (five fragments), so the omitted items are not rows. Task 16 does carry the read-back (`read_live`), the `priority check` line shape and the mismatch-to-`prepare: partial` rule (plan line 240). It does NOT carry case-insensitive Project option matching: source.md:118 says "the option whose name equals the level (case-insensitive)", plan line 240 says only "a value missing from its options gives `option not found`", and the helper's Project move path does an exact `value not in field.options` test (`issue_prepare.py:1175`) while its issue-field path casefolds (`issue_prepare.py:790`). The Project's real option names were never read (source.md:112). The only case-insensitive item in Task 16 is the label pattern. The claim "Tasks 16-17 carry them" is therefore false for case-insensitivity.
- C-005 (V1 TRUE): `issue_criteria.py:74` is `_FENCE`, `:75` is `_ATX`, `:76` is `_BOLD_LINE`. Plan line 34 says "lines 74 to 76", which contains both regexes plus one extra line. The statement is true; the range is one line wide.
- C-006 / X-001 (V1 FALSE): plan line 290 (Task 20) names `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md` as a lead ("reads acceptance criteria, Test plan and Done when, not Priority"). `done-check.md:15` says `any "Done when" list`, harmless because the reader accepts both names. The finding's own claim ("not among the Task 20 reader leads") is wrong.
- X-003 (V2 TRUE): the prose says Medium, the block says MAJOR with `blocking:false`. The calibrator treats it as a label mismatch only.
- X-004 (V1 TRUE): plan line numbers V1 gave: 55 (the real line is 24 for "No existing assertion is deleted or loosened"), 76 (the real line for the acceptance sentence is 40), 97 (the mutation list is at 61), 69 (the "lines 74 to 76" text is at line 34). The substance of each cited plan sentence is right; only the line ranges are wrong.
- C-007: both disclose that nothing was run. The 9 failed and 19 passed prediction is in the plan (line 67) with a stop rule; the 20,000 character check is in plan line 181.

## Unique Contributions
| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | Names the four existing exact-list tests, explains the fake World has no `priorityField` before Task 17 so the extra row is a `not set` line and the last line becomes `prepare: partial`, and gives two repairs (update the four lists and allow it, or make the rows opt-in). Verified true. | High |
| U-002 | V1 | Finds the unshown L4b message in Task 1's acceptance sentence (C-002). Verified: no mutation row names it. | High |
| U-003 | V1 | A 14-bullet list of what was checked and found true (templates, pins, refs, tests, helper symbols), which lets a later reader see the covered ground. Spot checks of items agree. | Medium |
| U-004 | V1 | Names two stop-rule risks that rest on nothing being run (9 failed and 19 passed; character 20,000). | Low |
| U-005 | V2 | Finds the incomplete dependency list of Task 12 (C-003). Verified true. | Medium |
| U-006 | V2 | Audits the coverage inventory of source lines 118-119 and finds the omitted requirements (C-004). Verified true for the matrix; its statement that the plan carries the case-insensitive match is false. | Medium |
| U-007 | V2 | Labels every finding with a deviation word and states, per finding, what correcting it changes. Useful for the focus area; "Decision" and "consumer-unknown" are not 4-category taxonomy words and the F2 and F3 labels do not match their `MAJOR` severity. | Medium |
| U-008 | V1 | Notes the line numbers of the reader regexes (C-005). Verified. | Low |

## Shared Assumptions
| # | Agreed point | Preconditions | Status | Level | Impact |
|---|--------------|---------------|--------|-------|--------|
| A-001 | Both cards read the plan's "change or remove no existing test" and "no removed assertion line" as binding and not overridable by the executor | The plan's text (24, 253, 258) is the rule; no owner answer lets the executor update an existing test | STATED (both cards cite it). Verified. | L2 | Low |
| A-002 | The plan and the spec the cards quote have not changed since the review | No edit to the plan, `source.md`, or the four cited source files after the cards were saved | UNSTATED [SHARED-ASSUMPTION]. Held at analysis time: the lines read by the orchestrator match the quotes in both cards (except V1's off plan line ranges, X-004). | L2 | Medium |
| A-003 | The four exact-list tests at 1025-1033, 1052-1062, 1079-1089, 1152-1159 are the whole breakage the new rows cause in `test_issue_prepare.py` | No other existing test depends on the final `prepare:` line or the call count once Task 17 extends the World | UNSTATED [SHARED-ASSUMPTION]. Held for exact lists. Not held for `test_a_run_with_every_item_stays_inside_the_call_budget` (lines 1180-1189), which asserts `prepare: complete` and the 30-call budget and fails before Task 17 extends the World. | L3 | High |
| A-004 | Repairing F1 is a local plan edit (reword two rules, move one gate) and needs no owner decision | The owner has not ruled on whether existing helper tests may be edited; the spec (source.md:46, 106) is silent for this file | UNSTATED [SHARED-ASSUMPTION]. V2 calls it a "Decision"; V1 treats it as a plan edit; the claim about what is needed differs. | L3 | High |
| A-005 | The Project "Priority" field and its option names behave as the plan assumes (the field exists, options are named Urgent, High, Medium, Low in that case) | The live Project was read | UNSTATED [SHARED-ASSUMPTION]. Source.md:112 says the field and its options were NOT read (UNVERIFIED); the plan treats the field as optional. Neither card raises it. | L3 | Medium |
| A-006 | A finding is blocking only when correcting it changes a named decision, destination, required behaviour or acceptance check, or a required step is absent, or data or a safety boundary is exposed; otherwise Medium or Note | The caller's rule in the task, not stated in either card | UNSTATED [SHARED-ASSUMPTION]. V2 gives F2 and F3 `MAJOR` with `blocking:false`; V1 gives F3 and F4 `MINOR` with `blocking:false`. | L2 | Medium |
| A-007 | The per-mutation message map written in plan line 61 is complete: a message not named there is not produced by any of the 8 items | `layout_problems` emits a message only for the rule named | STATED by V1 (F2). V2 silent. Verified as the plan's own text; the behaviour when a heading is absent is unstated. | L3 | Medium |

Promoted [SHARED-ASSUMPTION] diff points (UNSTATED only): A-002, A-003, A-004, A-005, A-006 (five). A-001 and A-007 are STATED and are documented, not promoted.

## Summary
- Total structural differences: 7
- Total content differences: 7
- Total contradictions: 5
- Total unique contributions: 8
- Total shared assumptions surfaced: 7 (UNSTATED: 5, STATED: 2, CONTRADICTED: 0)
- Debated diff points (S + C + X + promoted A): 24
- Highest-severity items: C-001, C-002, X-005, A-003, A-004
