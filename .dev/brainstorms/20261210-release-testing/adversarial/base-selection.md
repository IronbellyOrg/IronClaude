# Base Selection Report

Generated on resume from `scoring/quant.py` (deterministic), `scoring/pass1.md` (forward order) and `scoring/pass2.md` (reverse order). Judges were fresh agents that had not seen the debate files.

## Quantitative Scoring (50% weight)

| Metric | Weight | V1 (opus:architect) | V2 (sonnet:analyzer) | V3 (haiku:backend) |
|---|---|---|---|---|
| requirement_coverage | 0.30 | 1.000 (10/10) | 1.000 (10/10) | 1.000 (10/10) |
| internal_consistency | 0.25 | 0.994 (1 contradictions / 166 claims) | 0.978 (4 contradictions / 183 claims) | 0.985 (2 contradictions / 136 claims) |
| specificity_ratio | 0.15 | 1.000 (861 concrete (393 numbers, 468 backticked) / 0 vague) | 1.000 (891 concrete (489 numbers, 402 backticked) / 0 vague) | 1.000 (746 concrete (287 numbers, 459 backticked) / 0 vague) |
| dependency_completeness | 0.15 | 1.000 (86/86 refs) | 1.000 (39/39 refs) | 1.000 (40/40 refs) |
| section_coverage | 0.15 | 0.923 (12/13 H2) | 1.000 (13/13 H2) | 0.923 (12/13 H2) |
| **quant_score** | | **0.987** | **0.995** | **0.985** |

Reading: the five metrics are nearly saturated (all three variants carry every requirement, have almost no vague words and resolve their references), so they separate the variants by 0.01 at most. Section coverage rewards V2 for its extra Section 0. The numbers are real but weak evidence; the qualitative layer and the debate carry the decision.

## Qualitative Scoring (50% weight): Additive Binary Rubric

### Completeness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|---|---|---|---|---|---|---|
| 1 Covers all seven brief items | MET | Sections 2 to 8 map to items 1 to 7: promotion, issues, 27-row catalogue, scorecard, fix loop, Coder table, record D8.1 to D8.6 | MET | Sections 2 to 8 cover items 1 to 7; R01 to R28 in section 4, Coder list in section 7, record in section 8 | MET | Sections 2 to 8 cover all seven; T01 to T27, Coder item in section 7, record and score.sh check in section 8 |
| 2 Edge cases and failure scenarios | MET | D2.5 stops on any failure; D2.7 previous candidate; D6.3 three-round cap; D7.2 Coder template missing | MET | E-CANDIDATE-OPEN stop; fallback if --parent fails; orphan print; rollback of a wrong staging pin (section 7) | MET | Section 2 table gives a failure token per write (head_moved, merge_unconfirmed, tree_differs); orphan escalation; abandon path |
| 3 Dependencies and prerequisites | MET | D2.8 table P1 to P6, each with evidence it is missing today (git ls-remote printed nothing) | MET | Section 2 prerequisites P1 to P5: staging ruleset, test.yml lines 5 and 7, identity file, Coder template, scratch --parent run | MET | Section 2 prerequisites P1 to P4: staging branch, protect-staging.json, test.yml lines 5 and 7, approvals decision |
| 4 Success or completion criteria | MET | D5.3: decision is a rule on three parts, all required; D8.6 closes 429 with RECORD ok | MET | Section 5: GO needs rules 1 to 4 clean and score at least 90; section 8 closes 429 | MET | Section 5: PASS needs five conditions; RECORD ok plus decision go closes the per-release gate (section 8) |
| 5 Explicit out of scope | MET | Section 11 lists merge pause, state file, parent flag on /sc:issue, blocked-by links, time estimates, plugin copy | MET | Section 11 lists runner, merge pause, fast-forward, new labels, fitted weights, dead tests, unattended mode | MET | Section 11 lists merge pause, fast-forward, candidate tags, runner, Coder writes, per-fix flow-back, state file |
| **Subtotal** | **5/5** | | **5/5** | | **5/5** | |

### Correctness (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|---|---|---|---|---|---|---|
| 1 No factual errors (three repo spot-checks) | MET | Live checks match: closeout 13 files and 127 lines, post-release 354, banned merge options at test_release_procedure.py:52, routing set at line 37 | MET | real.yaml 17 vs "15" in line 22, pr-submit 377 lines and 8 scripts, issue_criteria.py:166 all match. Minor: says three tags, git tag lists six | MET (settled) | gh --parent and --add-blocked-by exist; probe-merge.sh and finish-merge.sh exist; routing set matches. Minor mis-cite: release-procedure.md:24 |
| 2 Feasible with the stated constraints | MET | Every command exists (issue create --type and --parent, edit --parent, pr merge --match-head-commit); scripts 250, 250, 300 lines fit closeout pattern | MET | Own session runs rows; fourth script justified by v6 run hazards; --add-sub-issue fallback exists in gh 2.103.0 | MET | --add-sub-issue and --add-blocked-by exist; scripts of 450, 600 and 450 lines are heavy but feasible |
| 3 Terminology consistent and accurate | MET | Roles daily, staging, release throughout; blocks hard, yes, no and who agent-here, agent-worker, human used alike in D4.1 and D5.3 | MET | Block codes NW, B, S and tier codes L, X defined in section 4 and reused in section 5 rules | MET | Gate B3, B2, A1 and when E, P, F defined before the table, reused in sections 5 and 6 |
| 4 No internal contradictions (intra rows verified) | MET | D4.2 stale-commit rule and D6.2 carry rule reconciled by the D5.3 STALE clause; parent closing stated once (D8.6) | NOT MET | Section 5 rule 1 makes a missing S row NO_GO, rule 4 says S rows never block alone. Section 6 says four rows rerun, lists five | NOT MET | Section 3 closes the parent at go; section 8 has the read-only check close it after RECORD ok; Decision 4 guard needs it open |
| 5 Claims supported by evidence or rationale | MET | Each decision has a Reason line; hand score 93.3 recomputed correct (11 + 1.56 + 0.5 over 14); 50 and 90 labelled judgment | MET | Five worked score cases recomputed correct (94.4, 77.8, 90.0); weights labelled judgment in section 0 | MET | Decisions 1 to 4 carry reasons with cites; 0.90 and 50 merges labelled UNVERIFIED judgment |
| **Subtotal** | **5/5** | | **4/5** | | **4/5** | |

### Structure (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|---|---|---|---|---|---|---|
| 1 Logical section ordering | MET | Shape, promotion, issues, catalogue, score, fix loop, Coder, record, boundary, registration, left out, questions | MET | Section 0 evidence base first, then the same dependency order through section 12 | MET | Opening summary paragraph, then shape through open questions in dependency order |
| 2 Consistent hierarchy depth | MET | Decision ids D1.1 to D8.6 sit at one level in every section 1 to 8 | MET | Every section is a level-2 heading with bold decision paragraphs; no deeper nesting | MET | Every section is a level-2 heading with bold Decision and step labels; no deeper nesting |
| 3 Separation of concerns | MET | One topic per section; prerequisites split into D2.8; Coder alone in section 7 | MET | Evidence base kept apart in section 0; boundary in 9, registration in 10 | MET | Sections 2 to 8 each own one concern; return block kept at end of section 8 |
| 4 Navigation aids | MET | Decision ids cited across sections (D8.4 inside D1.3, D6.4 inside D2.7); files table in D1.3. No contents list | MET | Cross-references such as "section 6" and "Table 2"; cite keys defined in section 0. No contents list | MET | "Decisions in one paragraph" summary, cite key, references such as "check from section 2". No contents list |
| 5 Artifact-type conventions (ceilings, registration list) | MET | D1.3 12 files under the 127-line ceiling; section 10 registration list; section 11 left out; UNVERIFIED roll-up | MET | 14 files and 4 scripts with a written reason (section 1); section 10 registration; section 11 left out | MET | 13 files and 3 scripts at the ceiling; section 10 registration; section 11 left out; open questions with answers |
| **Subtotal** | **5/5** | | **5/5** | | **5/5** | |

### Clarity (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|---|---|---|---|---|---|---|
| 1 Unambiguous language | MET | Search for might, as appropriate, should consider found none; fixed limits such as "at most 100", "never --squash" | MET | Search found one soft phrase; rules are exact: "at most 2 waivers", "pass mark 90" | MET | Search found no hedge phrases; fixed tokens (settled, already_final, escalated) and exit codes 0, 1, 2 |
| 2 Concrete rather than abstract | MET | Exact gh commands (D3.2), record fields (D8.2), 27 catalogue rows with commands | MET | Exact gh commands, 28 rows, record block, five worked score cases | MET | Exact gh commands, refusal token table, record block with every key |
| 3 Each section has a clear purpose | MET | Each section opens with its decision (D2.1 merge commit, D3.1 plain gh) | MET | Each section opens with a Decision line stating its purpose | MET | Each section opens with its decision or a one-line contract |
| 4 Terms and acronyms defined on first use | NOT MET | No evidence found: only FSM, FTC, FGC defined; RB, G1 to G9, R6, I354, BRM used unexpanded (D2.5, D4.1, D4.4) | NOT MET (settled) | No evidence found: BRM, I354, R5, R6 defined in section 0, but RB, G labels and WC-3 never expanded | NOT MET | No evidence found: SM, TC, GC defined, but RB, G3 and BRM used unexpanded (section 2 Decision 3, section 4) |
| 5 Actionable next steps or decision points | MET | Section 12 has nine questions, each with a recommendation and what each answer does; UNVERIFIED roll-up | MET | Section 12 has nine questions with a recommendation and per-answer effect | MET | Section 12 has nine questions with a recommendation and per-answer effect; first use order is dry run, one sub-issue, rest |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Risk Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|---|---|---|---|---|---|---|
| 1 At least 3 risks with probability and impact | NOT MET | No evidence found: D3.5, D2.4 and D8.5 name risks and impact but give no probability; searched sections 2, 3, 5, 8, 11 | NOT MET | No evidence found: section 0 and section 5 name unproven weights but no probability and impact pairs | NOT MET | No evidence found: section 3 calls a session race "rare" but pairs no impact; no risk list in sections 2 to 8, 11 |
| 2 Mitigation for each risk | MET | D2.4 leftover race caught by step 10 first-parent check; D3.5 accepted; D8.5 owner reads the printed record | MET | Orphan read-back, "UNKNOWN, never GO", cap of two waivers, rollback by re-dispatch (section 7) | MET | Section 2 table gives a refusal token per failure; section 3 one repair then escalated why=orphan |
| 3 Failure modes and recovery | MET | D1.2 rerun of the same command resumes; D2.7 flow-back then supersede; D6.3 cap hands the choice to the owner | MET | Rerun creates only missing issues (section 3); flow-back before supersede; three-round cap (section 6) | MET | verify gives escalated why=tree_differs and no parent; backflow stops on conflict; rerun prints already_final |
| 4 External dependencies and their failure | MET | D7.2 Coder template absent makes S9 MISSING and blocking; D3.2 --parent chain UNVERIFIED until P6 rehearsal | MET | Search-index delay UNVERIFIED; Coder token not assumed (open question 5); missing login makes R11 missing evidence | MET | First use is --dry-run; journal read before search for index lag; skipped CODER rows make the verdict INCOMPLETE |
| 5 Monitoring or validation mechanism | MET | Read-back of subIssues and parent (D3.2); catalogue parse test (D5.6); record.sh check | MET | issues.sh prints orphan; negative-case tests in section 8; record.sh score prints each term | MET | status prints DUPLICATE ids; digest_bad and recompute_differs tokens; script tests with fake gh (section 10) |
| **Subtotal** | **4/5** | | **4/5** | | **4/5** | |

### Invariant and Edge Case Coverage (5 criteria)

| Criterion | V1 | Evidence | V2 | Evidence | V3 | Evidence |
|---|---|---|---|---|---|---|
| 1 Collection boundaries (empty, single, maximum) | MET | Limit 100 sub-issues vs about 26 rows (D3.2); D2.5 step 4 stops when tree equals staging ("nothing new") | MET | Limit 100 vs about 30 rows; step 1 refuses when staging tree already equals the chosen tree | MET (settled) | REST list read with `--paginate`; skipped rows kept as `n/a` with reason; `version: none` when no bump; empty `--extra` |
| 2 State interaction across component boundaries | MET | D6.2 rerun rule requires evidence commit to be an ancestor of M2; D7.1 pin mismatch makes rows MISSING | MET | record.sh stale compares by sha; an old record turns STALE when the head moves; release reads STALE or NONE | MET | Result for head X posted after the move to Y is stale by the same rule; CODER rows carry a pin equal to the sha |
| 3 Guard condition gaps | NOT MET | D2.2 tests staging against the daily tip, but D1.2 allows an older --commit X; tree(M) equals tree(X) then fails only at step 10, after the merge | NOT MET | Step 1 tests staging against daily, not the chosen commit; capture only prints trees. Same post-merge gap as V1 | MET | check tests staging as ancestor of the chosen sha with a token per refusal, all before any write; Tests run must be success |
| 4 Count divergence | MET | 27 rows, 15 every, 26 before S9; hand score 93.3 recomputed correct; hard rows only in C1 to C3 | NOT MET | Section 6: head-bound set R01 to R04 and R13 is five rows; text says a docs-only fix "reruns four cheap rows" | NOT MET (settled) | Section 5 never says whether a waived B2 row stays in the applicable weight, so the 0.90 score is ambiguous |
| 5 Interaction effects when components combine | MET | D3.5: sub-issue links do not block claims, so rows stay independent; every rows rerun after any fix (D6.2) | MET (settled) | Worked case: R06 fails, score 94.4, still NO_GO; waiver removes row from denominator | MET (settled) | Condition 1 ignores score so 0.99 cannot hide a B3 failure; failed row blocked-by its bug stops a claim |
| **Subtotal** | **4/5** | | **3/5** | | **4/5** | |

### Qualitative Summary

| Dimension | V1 | V2 | V3 |
|---|---|---|---|
| Completeness | 5/5 | 5/5 | 5/5 |
| Correctness | 5/5 | 4/5 | 4/5 |
| Structure | 5/5 | 5/5 | 5/5 |
| Clarity | 4/5 | 4/5 | 4/5 |
| Risk Coverage | 4/5 | 4/5 | 4/5 |
| Invariant and Edge Case Coverage | 4/5 | 3/5 | 4/5 |
| **qual_score** | **27/30 = 0.900** | **25/30 = 0.833** | **26/30 = 0.867** |

### Edge Case Floor Check

| Variant | Invariant and Edge Case Coverage | Eligible as base |
|---|---|---|
| V1 (opus:architect) | 4/5 | yes (floor is 1/5) |
| V2 (sonnet:analyzer) | 3/5 | yes (floor is 1/5) |
| V3 (haiku:backend) | 4/5 | yes (floor is 1/5) |

## Position-Bias Mitigation

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|---|---|---|---|---|---|
| Correctness 1 | V3 | MET | NOT MET | DISAGREE | MET (sides with pass 1) |
| Clarity 4 | V2 | NOT MET | MET | DISAGREE | NOT MET (sides with pass 1) |
| Invariant and Edge Case Coverage 1 | V3 | NOT MET | MET | DISAGREE | MET (sides with pass 2) |
| Invariant and Edge Case Coverage 4 | V3 | MET | NOT MET | DISAGREE | NOT MET (sides with pass 2) |
| Invariant and Edge Case Coverage 5 | V2 | NOT MET | MET | DISAGREE | MET (sides with pass 2) |
| Invariant and Edge Case Coverage 5 | V3 | NOT MET | MET | DISAGREE | MET (sides with pass 2) |

Re-evaluation notes (the verdict of the re-evaluation is final):

- Correctness 1, V3: A wrong line number on a true statement (test_release_procedure.py:141-151 for a ban that sits at line 52) is a form slip, and the same shared slip on NEVER_AS_WORKER was not counted against any variant. Pass 2 also called release-procedure.md:24 'not a merge line', but line 24 says 'merged as a merge commit'.
- Clarity 4, V2: V2 defines FSM, FTC, FGC, BRM, I354 and the NW/B/S codes, but uses RB5, RB8 and the G gates (G2, G5 to G7) without expanding them, exactly as V1 and V3 do.
- Invariant and Edge Case Coverage 1, V3: V3 reads sub-issues with `--paginate` (maximum size), keeps skipped rows as `n/a`, and accepts an empty `--extra`. It has no nothing-to-promote guard, which goes into the refactor plan.
- Invariant and Edge Case Coverage 4, V3: V3 section 5 never says whether a waived row stays in the applicable weight, so the 0.90 score has no single counting base. V1 states it (D5.2) and V2 states the opposite rule (rule 3).
- Invariant and Edge Case Coverage 5, V2: V2's blocking rules run before the score (worked case: score 94.4 and still NO_GO), the same kind of evidence that earned V1 a MET. The R11 and R14 rerun gap is a defect for the refactor plan, not a missing look at interactions.
- Invariant and Edge Case Coverage 5, V3: V3's verdict is a conjunction that ignores the score (a 0.99 cannot hide a B3 failure) and a failed row is blocked-by its bug. The closing of that bug when the fix lands on staging (not the default branch) is a defect for the refactor plan.

Disagreements re-evaluated: 6 of 90 criterion-variant pairs (the two passes agreed on the other 84).
Final verdicts that differ from pass 1: 4; from pass 2: 2.

## Combined Scoring

| Variant | Quant (x0.50) | Qual (x0.50) | **Final Score** | Debate Tiebreaker |
|---|---|---|---|---|
| V1 (opus:architect) | 0.4935 | 0.4500 | **0.9435** | 18 single-variant wins; named in 27 of 29 merge points |
| V2 (sonnet:analyzer) | 0.4975 | 0.4167 | **0.9142** | 4 single-variant wins; named in 22 merge points |
| V3 (haiku:backend) | 0.4925 | 0.4333 | **0.9258** | 13 single-variant wins; named in 22 merge points |

**Margin**: 1.77 percentage points between V1 and V3 (below the 5% threshold)
**Tiebreaker applied**: Yes, level 1 (debate performance). V1 won 18 points outright against V3's 13 and V2's 4, and its parts were named in 27 of the 29 points that ended in a merge. Levels 2 and 3 were not needed (V1 also has the most correctness criteria met, 5 of 5).

## Selected Base: Variant 1 (opus:architect)

### Selection Rationale

- V1 leads on the combined score (0.9435 against V3 0.9258 and V2 0.9142) and wins the tiebreaker by points won in the debate.
- It is the only variant that keeps inside the brief's own size rule without needing a written exception: 12 files, 3 scripts, SKILL.md at most 127 lines, command at most 100. V2 asks for 14 files and 4 scripts, and V3 asks for scripts of 450, 600 and 450 lines.
- It has the fewest internal contradictions (one, X-008, against four in V2 and two in V3) and the only hand-checked score arithmetic (93.3 recomputed correct).
- All three advocates, after Round 2, moved toward V1's layout on the shape of the skill, the catalogue families and the three-part decision rule (see `debate/votes-final-raw.md`).

### Strengths to Preserve from Base

1. One re-entrant command with no state file; GitHub is the state (D1.2).
2. The 12-file layout with three scripts, and the size ceilings (D1.3).
3. The catalogue families U, Q, S, M, A with `blocks` hard/yes/no and `when` every/paths columns (section 4).
4. The three-part decision rule with blocking parts evaluated before the score (D5.3), and a per-commit waiver comment (D5.4).
5. Boundaries section in each sub-issue body (D3.3), the `RECORD ok` one-line contract (D8.4), and the Registration list (section 10).

### Strengths to Incorporate from Non-Base Variants

1. From V3: refusal tokens per promotion step and a `check` that runs before any write, with staging an ancestor of the chosen commit and `allow_merge_commit` read (V3 section 2); `INCOMPLETE` as its own verdict word; `check` reads the live staging head itself; `criteria n/N` equals the checkbox count; the `parent-link` comment on the promotion PR; failed row blocked-by its bug.
2. From V2: the data-limit paragraph (what 3 tags and 1 defect list can and cannot support); row R13 (scan the skill's own evidence for secrets before posting); a waiver cap of 2; head-bound rows always rerun; `UNKNOWN`, never GO, on a read failure; author equals parent author and recompute from row comments.
3. From the fault-finder (Round 2.5): fixes for INV-001, INV-002, INV-007 and INV-016, which the debate did not settle (see `refactor-plan.md`).
