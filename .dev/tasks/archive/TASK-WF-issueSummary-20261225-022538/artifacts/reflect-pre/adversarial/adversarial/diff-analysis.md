# Diff Analysis: Plan Review Card Comparison

## Metadata
- Generated: 2026-12-25T02:40:23Z
- Variants compared: 2
- Total differences found: 31
- Categories: structural (4), content (8), contradictions (4), unique (11), shared assumptions (4)
- Focus areas: correctness, coverage, deviation-classification
- Variant 1: `variant-1-original.md` (persona analyzer, findings F1 to F6)
- Variant 2: `variant-2-original.md` (persona qa, findings F1 to F3)
- Taxonomy column: the level set by the `debate_topic_taxonomy` auto-tagging rule, with the signal word that set it in brackets. Signals are matched as whole words, highest level wins, and "fallback" means no signal matched, so the rule's default L2 applies.
- Finding numbers repeat across the cards (both have an F1), so every reference names its variant or sits in that variant's column.
- The rows report what the cards say. Whether a card is right is left to the debate.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Taxonomy |
|---|------|-----------|-----------|----------|----------|
| S-001 | Section granularity | Two H1 headings and one H2 ("Findings block"); parts of the review body are marked by bold lead-ins, not headings. | Two H1 headings and four H2 headings ("Deviations", "Adherence summary", "Notes", "Findings block"). | Medium | L2 (fallback) |
| S-002 | Organization of the findings | Grouped by consequence: one blocking finding, then "Non-blocking weaknesses", then what was found consistent, then what was not checked. | One table with a row per deviation and columns for category, location, divergence, evidence and severity. | Medium | L2 (organization) |
| S-003 | Presentation of the verdict | One opening sentence: "One defect blocks." No verdict word. | A header block with persona, scope, total deviations and "**Verdict**: FAIL, two blocking findings and one non-blocking note." | Low | L1 (presentation) |
| S-004 | Placement of passing evidence | Its own labelled list, "Checked and found consistent", with four bullets naming the individual checks. | Totals under "Adherence summary" plus one sentence under "Notes" that lists the checked areas. | Low | L2 (fallback) |

Not a difference: both cards nest to H2 at most, open with the same four identity lines, and put a `findings-v2` block and then a blind calibration block last, in that order.

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Taxonomy |
|---|-------|--------------------|--------------------|----------|----------|
| C-001 | Which defects block the plan | One blocker, in Task 5: the user guide must keep calling the built `watch` step a placeholder (F1). | Two blockers, in Task 2 (no required `run-use` when a Run is already bound, F1) and Task 4 (leftover generated copy of the deleted template, F2). The two blocking sets do not overlap. | High | L2 (fallback) |
| C-002 | Deviation classification | Does not use the four deviation categories. Its findings carry only the block categories "contradiction" (F1, F5, F6) and "other" (F2, F3, F4). | Classifies every row: Regression for F1, Drift for F2 and F3; counts "Authorized expansion: 0", "Necessary deviation: 0", "Drift: 2", "Regression: 1". | Medium | L2 (fallback) |
| C-003 | Severity scale and its link to blocking | MAJOR or MINOR plus a separate blocking flag. Three MAJOR findings (F2, F3, F4) do not block. | HIGH, MEDIUM or LOW in the table and MAJOR or MINOR in the block. Both MAJOR findings block, and the MINOR one does not. | Medium | L2 (fallback) |
| C-004 | Coverage accounting | Counts 27 issue items: "The counts 15, 2, 9 and 1 match the accuracy check and add up to 27, and every spec item is covered by some task." | Counts 30 units ("27 parsed items, two supplied inferred items, and the omitted unfinished-step ownership question"), calls 27 adherent, and reports an accounting gap in the reviewer brief's coverage matrix (F3). | Medium | L2 (fallback) |
| C-005 | Tests that could pass without the wanted behaviour | Raises it for Task 3: a test may pin only the new rule's opening words (F4). | Raises it for Task 2: "Task 2's word-order tests can pass while this required restart behavior is absent" (part of F1). | Low | L2 (fallback) |
| C-006 | Stated limits of the review | Ran no tests, did not read issue 786 on GitHub, did not read the whole worker-rules test file. | Ran no commands or tests; "Actual coordinator restart behavior remains unverified." Names no unread file. | Low | L2 (fallback) |
| C-007 | Remedies offered | Gives a fix for its blocker: drop `watch` from the list, say which steps are built, allow guide lines 48 and 555 to be corrected. No explicit fix for F2 to F6. | Gives no explicit fix. For F2 it says the plan leaves "no permitted cleanup step"; it marks F1 as "Blocking (Decision)". | Medium | L2 (fallback) |
| C-008 | Blind calibration scores | Overall 0.81; coverage 0.78; blocker F1 at 0.9; lowest finding F6 at 0.6. | Overall 0.75; coverage 0.65; blockers F1 at 0.7 and F2 at 0.8; F3 at 0.68. | Low | L2 (fallback) |

The two cards also differ on the Run step of Task 2 and on the template removal of Task 4. Those differences are conflicts, so they are listed once, as X-001 and X-002, and not repeated here.

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact | Taxonomy |
|---|-------------------|--------------------|--------------------|--------|----------|
| X-001 | Binding state after a resume: is reusing an already-bound Run without `run-use` acceptable? (Task 2, plan lines 54 and 65) | Acceptable in effect. On the same step F5 says: "The outcome is the same when a Run is bound." Rated MINOR, not blocking; cites worker rules line 105. | Not acceptable. "The existing rule requires that command after every restart or resume." Rated HIGH and blocking; cites worker rules line 106 and source line 74. | High | L3 (state) |
| X-002 | Is Task 4's removal of the report-entry template complete as written? (plan lines 92 and 101) | Listed under "Checked and found consistent": "Removing the report-entry template matches the file count (14 to 13) and the test edits listed." The card does not mention the generated copy or `make verify-sync`, so the conflict is with its "consistent" result, not with a statement about the sync. | Not complete: "Task 4's required `make verify-sync` check fails on the leftover template", with "no permitted cleanup step". Blocking. | High | L2 (fallback) |
| X-003 | Are the items other than C5 and C14 handled without a defect? (REQ-716003, REQ-716012, REQ-716016, REQ-716017) | No. F2 is raised against REQ-716003, F3 and F4 against REQ-716012, F6 against REQ-716016 and REQ-716017. | Yes, by its count: "Fully adherent at plan-review level: 27" of 30. Its three exceptions concern C5, C14 and the ownership question. Inferred from the totals; the card does not list the 27. | Medium | L2 (fallback) |
| X-004 | Severity of Variant 2's F2 (conflict inside one card) | No position; the card does not raise this finding. | The deviation table says "MEDIUM"; the findings block says "severity":"MAJOR" with "blocking":true, the same block severity as its F1, which the table rates "HIGH". | Low | L2 (fallback) |

No impossible sequence was found in either card.

## Unique Contributions

The value column says how much the point would matter to the merged verdict if the debate upholds it. It does not say that the point is right.

| # | Variant | Contribution | Value Assessment | Taxonomy |
|---|---------|--------------|------------------|----------|
| U-001 | Variant 1 (F1, MAJOR, blocking) | Task 5 (plan lines 111 and 114) requires the user guide to keep naming `watch` as a placeholder, although `SKILL.md:15` says waves 0, 5 and 9 are built and `refs/watch.md` has a body. Guide lines 48 and 555 are also out of date and the task forbids touching them. | High | L2 (fallback) |
| U-002 | Variant 1 (F2, MAJOR, not blocking) | Task 2 (plan line 54) writes that no Run id field is added to the result block and gives issue 786 as the reason, while the recorded ruling says only "no stored Run id" and source line 72 lists the Run id in the printed result. | Medium | L2 (fallback) |
| U-003 | Variant 1 (F3, MAJOR, not blocking) | Task 3 (plan line 74) tells the coordinator to probe the worker's own proxy port but names no place to find that port, and the worker rules define none. | Medium | L2 (fallback) |
| U-004 | Variant 1 (F4, MAJOR, not blocking) | Task 3 (plan lines 74 and 79) allows a test that pins only the new bullet's opening words, so later removal of the screen read or the refused-connection clause would still pass. | Medium | L2 (fallback) |
| U-005 | Variant 1 (F5, MINOR, not blocking) | The Run checks that guard a worker start differ: Task 2 (plan line 54) runs `run-list` only when no Run is bound, while worker rules line 105 says to run both `run-current` and `run-list` first. See X-001. | Low | L3 (guard) |
| U-006 | Variant 1 (F6, MINOR, not blocking) | Task 1 has the rows for dropped items C14, C16 and C17 name Task 4 as handling them (plan line 37), while its acceptance line 44 says no dropped item is marked as work to do. | Low | L2 (fallback) |
| U-007 | Variant 2 (F1, HIGH in the table, MAJOR in the block, blocking) | Task 2's resumed-session check (plan line 65) accepts reuse of a bound Run without requiring `run-use`, the command that restores the session's binding state; the proposed static checks can pass without it. See X-001. | High | L3 (state) |
| U-008 | Variant 2 (F2, MEDIUM in the table, MAJOR in the block, blocking) | Task 4 (plan lines 25, 92 and 101) deletes the source template but not its generated `.claude/` copy. The sync command only copies, so the required `make verify-sync` would fail, and the plan forbids editing the copies by hand. See X-002. | High | L2 (fallback) |
| U-009 | Variant 2 (F3, LOW in the table, MINOR in the block, not blocking) | The coverage matrix in the reviewer brief omits the question of who owns the seven unfinished steps (source line 12) and marks the hand-over option as unmapped, although Task 1 records both. By the card's own words this is a defect in the accounting, not in the plan's work. | Low | L2 (fallback) |
| U-010 | Variant 1 ("Checked and found consistent") | Named positive checks: the new section does not break the startup-order or allowed-command tests, the command table goes from 3 to 6 rows under the limit of 12, and the Task 4 on Task 2 dependency prevents colliding edits. | Medium | L2 (dependency) |
| U-011 | Variant 2 ("Adherence summary") | Two scope readings: the deliberate absence of a live restart test is not a finding, and done, dropped and moved items are status-record obligations, "not demands to rebuild them". | Low | L2 (fallback) |

## Shared Assumptions

Agreement points found between the cards, with the precondition each one rests on:

| Agreement | What both cards accept | Precondition | Classification | Promoted |
|-----------|------------------------|--------------|----------------|----------|
| Agreement 1 | The 27 issue items with their recorded statuses are the baseline for coverage. | The accuracy check of 2026-12-25 has the right status for each item. | UNSTATED | A-001 |
| Agreement 2 | Task 2 is judged against the Run rule of the worker rules file (lines 105 and 106). | The owner ruling that shrank item C5 did not narrow that rule for this step. | UNSTATED | A-002 |
| Agreement 3 | At least one defect blocks the plan as written. | The blockers can be fixed by editing the plan, without an answer to stop-and-ask points A, B or C. | UNSTATED | A-003 |
| Agreement 4 | Findings are sorted into blocking and not blocking. | Both reviewers mean the same thing by "blocking". | UNSTATED | A-004 |
| Agreement 5 | Seven step files are unfinished. | The list of seven is right. Variant 1 gives the evidence: waves 0, 5 and 9 are built. | STATED | No |
| Agreement 6 | Claims about test and check results come from reading. | Nothing was run. Both cards say so. | STATED | No |
| Agreement 7 | The task order raises no finding. | Task 4 runs after Task 2. Variant 1 says so; Variant 2 says it checked the dependencies. | STATED | No |

Promoted diff points, all tagged [SHARED-ASSUMPTION]:

| # | Assumption | Source Agreement | Impact | Status | Taxonomy |
|---|------------|------------------|--------|--------|----------|
| A-001 | [SHARED-ASSUMPTION] The accuracy check's statuses (15 done, 2 partly done, 9 dropped, 1 moved) are correct. Variant 1 confirms only that the plan's counts match that check; neither card says it tested a status against the code. | Agreement 1 | High | UNSTATED, open for debate | L2 (fallback) |
| A-002 | [SHARED-ASSUMPTION] The Run rule applies in full to the new startup step, including how it restores binding state after a resume, and the ruling of 2026-12-03 (issue 786) did not narrow it. X-001 turns on this. | Agreement 2 | High | UNSTATED, open for debate | L3 (state) |
| A-003 | [SHARED-ASSUMPTION] Every blocker can be repaired inside this plan without waiting for an owner answer. Variant 2 marks its F1 "Blocking (Decision)" but does not say who decides. | Agreement 3 | Medium | UNSTATED, open for debate | L2 (fallback) |
| A-004 | [SHARED-ASSUMPTION] "Blocking" has one meaning in both cards, so their flags can be merged directly. Neither card defines it, and they link it to severity differently (C-003). | Agreement 4 | Medium | UNSTATED, open for debate | L2 (fallback) |

No precondition was classified CONTRADICTED.

## Similarity Check

- Rule: the variants count as substantially identical when differences are under 10% of all comparable items.
- Comparable items: 34, made of 27 differences (S, C, X and U rows) and 7 agreement points. The A rows come from the agreement points, so they are not counted a second time.
- Result: 27 of 34, or 79%. This is above 10%, so the variants are NOT substantially identical and the debate (Steps 2 and 3) proceeds.

## Summary
- Total structural differences: 4
- Total content differences: 8
- Total contradictions: 4
- Total unique contributions: 11
- Total shared assumptions surfaced: 7 (UNSTATED: 4, STATED: 3, CONTRADICTED: 0); only the 4 UNSTATED ones are diff points
- Total diff points for the debate: 31
- Taxonomy: L1 1 (S-003), L2 26, L3 4 (X-001, U-005, U-007, A-002)
- Highest-severity items: C-001, X-001, X-002, U-001, U-007, U-008, A-001, A-002
