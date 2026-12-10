# Qualitative scoring, pass 1 (forward order V1, V2, V3)

Judge: independent. Order of reading: V1, V2, V3. Rubric: 30 binary criteria, 6 dimensions. Evidence cites section ids or short quotes. Repo spot-checks are listed under Correctness.

## Completeness

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 Covers all seven brief items | MET | Sections 2 to 8 map to items 1 to 7: promotion, issues, 27-row catalogue, scorecard, fix loop, Coder table, record D8.1 to D8.6 | MET | Sections 2 to 8 cover items 1 to 7; R01 to R28 in section 4, Coder list in section 7, record in section 8 | MET | Sections 2 to 8 cover all seven; T01 to T27, Coder item in section 7, record and score.sh check in section 8 |
| 2 Edge cases and failure scenarios | MET | D2.5 stops on any failure; D2.7 previous candidate; D6.3 three-round cap; D7.2 Coder template missing | MET | E-CANDIDATE-OPEN stop; fallback if --parent fails; orphan print; rollback of a wrong staging pin (section 7) | MET | Section 2 table gives a failure token per write (head_moved, merge_unconfirmed, tree_differs); orphan escalation; abandon path |
| 3 Dependencies and prerequisites | MET | D2.8 table P1 to P6, each with evidence it is missing today (git ls-remote printed nothing) | MET | Section 2 prerequisites P1 to P5: staging ruleset, test.yml lines 5 and 7, identity file, Coder template, scratch --parent run | MET | Section 2 prerequisites P1 to P4: staging branch, protect-staging.json, test.yml lines 5 and 7, approvals decision |
| 4 Success or completion criteria | MET | D5.3: decision is a rule on three parts, all required; D8.6 closes 429 with RECORD ok | MET | Section 5: GO needs rules 1 to 4 clean and score at least 90; section 8 closes 429 | MET | Section 5: PASS needs five conditions; RECORD ok plus decision go closes the per-release gate (section 8) |
| 5 Explicit out of scope | MET | Section 11 lists merge pause, state file, parent flag on /sc:issue, blocked-by links, time estimates, plugin copy | MET | Section 11 lists runner, merge pause, fast-forward, new labels, fitted weights, dead tests, unattended mode | MET | Section 11 lists merge pause, fast-forward, candidate tags, runner, Coder writes, per-fix flow-back, state file |
| Subtotal | 5/5 | | 5/5 | | 5/5 | |

## Correctness

Spot-checks run against the repo (read only): closeout folder (13 files, SKILL.md 127 lines, scripts folder holds 2 shell scripts plus 1 data file, so "3 scripts" is the brief's own count and all variants inherit it); post-release SKILL.md 354 lines; closeout command 99 lines; pr-submit SKILL.md 377 lines and 8 scripts; sc-issue SKILL.md 242 lines; `real.yaml` 17 evals with description line 22 still saying 15; `gh` 2.103.0 flags `--parent`, `--add-sub-issue`, `--add-blocked-by`. All three variants cite `NEVER_AS_WORKER` at `tests/skills/test_worker_contract.py:974-986`; the tuple is at lines 978-990 (form-only drift, shared, not counted against any variant).

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 No factual errors (three repo spot-checks) | MET | Live checks match: closeout 13 files and 127 lines, post-release 354, banned merge options at test_release_procedure.py:52, routing set at line 37 | MET | real.yaml 17 vs "15" in line 22, pr-submit 377 lines and 8 scripts, issue_criteria.py:166 all match. Minor: says three tags, git tag lists six | MET | gh --parent and --add-blocked-by exist; probe-merge.sh and finish-merge.sh exist; routing set matches. Minor mis-cite: release-procedure.md:24 |
| 2 Feasible with the stated constraints | MET | Every command exists (issue create --type and --parent, edit --parent, pr merge --match-head-commit); scripts 250, 250, 300 lines fit closeout pattern | MET | Own session runs rows; fourth script justified by v6 run hazards; --add-sub-issue fallback exists in gh 2.103.0 | MET | --add-sub-issue and --add-blocked-by exist; scripts of 450, 600 and 450 lines are heavy but feasible |
| 3 Terminology consistent and accurate | MET | Roles daily, staging, release throughout; blocks hard, yes, no and who agent-here, agent-worker, human used alike in D4.1 and D5.3 | MET | Block codes NW, B, S and tier codes L, X defined in section 4 and reused in section 5 rules | MET | Gate B3, B2, A1 and when E, P, F defined before the table, reused in sections 5 and 6 |
| 4 No internal contradictions (intra rows verified) | MET | D4.2 stale-commit rule and D6.2 carry rule reconciled by the D5.3 STALE clause; parent closing stated once (D8.6) | NOT MET | Section 5 rule 1 makes a missing S row NO_GO, rule 4 says S rows never block alone. Section 6 says four rows rerun, lists five | NOT MET | Section 3 closes the parent at go; section 8 has the read-only check close it after RECORD ok; Decision 4 guard needs it open |
| 5 Claims supported by evidence or rationale | MET | Each decision has a Reason line; hand score 93.3 recomputed correct (11 + 1.56 + 0.5 over 14); 50 and 90 labelled judgment | MET | Five worked score cases recomputed correct (94.4, 77.8, 90.0); weights labelled judgment in section 0 | MET | Decisions 1 to 4 carry reasons with cites; 0.90 and 50 merges labelled UNVERIFIED judgment |
| Subtotal | 5/5 | | 4/5 | | 4/5 | |

## Structure

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 Logical section ordering | MET | Shape, promotion, issues, catalogue, score, fix loop, Coder, record, boundary, registration, left out, questions | MET | Section 0 evidence base first, then the same dependency order through section 12 | MET | Opening summary paragraph, then shape through open questions in dependency order |
| 2 Consistent hierarchy depth | MET | Decision ids D1.1 to D8.6 sit at one level in every section 1 to 8 | MET | Every section is a level-2 heading with bold decision paragraphs; no deeper nesting | MET | Every section is a level-2 heading with bold Decision and step labels; no deeper nesting |
| 3 Separation of concerns | MET | One topic per section; prerequisites split into D2.8; Coder alone in section 7 | MET | Evidence base kept apart in section 0; boundary in 9, registration in 10 | MET | Sections 2 to 8 each own one concern; return block kept at end of section 8 |
| 4 Navigation aids | MET | Decision ids cited across sections (D8.4 inside D1.3, D6.4 inside D2.7); files table in D1.3. No contents list | MET | Cross-references such as "section 6" and "Table 2"; cite keys defined in section 0. No contents list | MET | "Decisions in one paragraph" summary, cite key, references such as "check from section 2". No contents list |
| 5 Artifact-type conventions (ceilings, registration list) | MET | D1.3 12 files under the 127-line ceiling; section 10 registration list; section 11 left out; UNVERIFIED roll-up | MET | 14 files and 4 scripts with a written reason (section 1); section 10 registration; section 11 left out | MET | 13 files and 3 scripts at the ceiling; section 10 registration; section 11 left out; open questions with answers |
| Subtotal | 5/5 | | 5/5 | | 5/5 | |

## Clarity

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 Unambiguous language | MET | Search for might, as appropriate, should consider found none; fixed limits such as "at most 100", "never --squash" | MET | Search found one soft phrase; rules are exact: "at most 2 waivers", "pass mark 90" | MET | Search found no hedge phrases; fixed tokens (settled, already_final, escalated) and exit codes 0, 1, 2 |
| 2 Concrete rather than abstract | MET | Exact gh commands (D3.2), record fields (D8.2), 27 catalogue rows with commands | MET | Exact gh commands, 28 rows, record block, five worked score cases | MET | Exact gh commands, refusal token table, record block with every key |
| 3 Each section has a clear purpose | MET | Each section opens with its decision (D2.1 merge commit, D3.1 plain gh) | MET | Each section opens with a Decision line stating its purpose | MET | Each section opens with its decision or a one-line contract |
| 4 Terms and acronyms defined on first use | NOT MET | No evidence found: only FSM, FTC, FGC defined; RB, G1 to G9, R6, I354, BRM used unexpanded (D2.5, D4.1, D4.4) | NOT MET | No evidence found: BRM, I354, R5, R6 defined in section 0, but RB, G labels and WC-3 never expanded | NOT MET | No evidence found: SM, TC, GC defined, but RB, G3 and BRM used unexpanded (section 2 Decision 3, section 4) |
| 5 Actionable next steps or decision points | MET | Section 12 has nine questions, each with a recommendation and what each answer does; UNVERIFIED roll-up | MET | Section 12 has nine questions with a recommendation and per-answer effect | MET | Section 12 has nine questions with a recommendation and per-answer effect; first use order is dry run, one sub-issue, rest |
| Subtotal | 4/5 | | 4/5 | | 4/5 | |

## Risk Coverage

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 At least 3 risks with probability and impact | NOT MET | No evidence found: D3.5, D2.4 and D8.5 name risks and impact but give no probability; searched sections 2, 3, 5, 8, 11 | NOT MET | No evidence found: section 0 and section 5 name unproven weights but no probability and impact pairs | NOT MET | No evidence found: section 3 calls a session race "rare" but pairs no impact; no risk list in sections 2 to 8, 11 |
| 2 Mitigation for each risk | MET | D2.4 leftover race caught by step 10 first-parent check; D3.5 accepted; D8.5 owner reads the printed record | MET | Orphan read-back, "UNKNOWN, never GO", cap of two waivers, rollback by re-dispatch (section 7) | MET | Section 2 table gives a refusal token per failure; section 3 one repair then escalated why=orphan |
| 3 Failure modes and recovery | MET | D1.2 rerun of the same command resumes; D2.7 flow-back then supersede; D6.3 cap hands the choice to the owner | MET | Rerun creates only missing issues (section 3); flow-back before supersede; three-round cap (section 6) | MET | verify gives escalated why=tree_differs and no parent; backflow stops on conflict; rerun prints already_final |
| 4 External dependencies and their failure | MET | D7.2 Coder template absent makes S9 MISSING and blocking; D3.2 --parent chain UNVERIFIED until P6 rehearsal | MET | Search-index delay UNVERIFIED; Coder token not assumed (open question 5); missing login makes R11 missing evidence | MET | First use is --dry-run; journal read before search for index lag; skipped CODER rows make the verdict INCOMPLETE |
| 5 Monitoring or validation mechanism | MET | Read-back of subIssues and parent (D3.2); catalogue parse test (D5.6); record.sh check | MET | issues.sh prints orphan; negative-case tests in section 8; record.sh score prints each term | MET | status prints DUPLICATE ids; digest_bad and recompute_differs tokens; script tests with fake gh (section 10) |
| Subtotal | 4/5 | | 4/5 | | 4/5 | |

## Invariant and Edge Case Coverage

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 Collection boundaries (empty, single, maximum) | MET | Limit 100 sub-issues vs about 26 rows (D3.2); D2.5 step 4 stops when tree equals staging ("nothing new") | MET | Limit 100 vs about 30 rows; step 1 refuses when staging tree already equals the chosen tree | NOT MET | No evidence found: no sub-issue maximum and no nothing-to-promote guard in the check row; searched sections 2, 3 |
| 2 State interaction across component boundaries | MET | D6.2 rerun rule requires evidence commit to be an ancestor of M2; D7.1 pin mismatch makes rows MISSING | MET | record.sh stale compares by sha; an old record turns STALE when the head moves; release reads STALE or NONE | MET | Result for head X posted after the move to Y is stale by the same rule; CODER rows carry a pin equal to the sha |
| 3 Guard condition gaps | NOT MET | D2.2 tests staging against the daily tip, but D1.2 allows an older --commit X; tree(M) equals tree(X) then fails only at step 10, after the merge | NOT MET | Step 1 tests staging against daily, not the chosen commit; capture only prints trees. Same post-merge gap as V1 | MET | check tests staging as ancestor of the chosen sha with a token per refusal, all before any write; Tests run must be success |
| 4 Count divergence | MET | 27 rows, 15 every, 26 before S9; hand score 93.3 recomputed correct; hard rows only in C1 to C3 | NOT MET | Section 6: head-bound set R01 to R04 and R13 is five rows; text says a docs-only fix "reruns four cheap rows" | MET | 13 E rows, 11 B3 rows, 27 rows and five flags all agree with the tables and the never-waived list |
| 5 Interaction effects when components combine | MET | D3.5: sub-issue links do not block claims, so rows stay independent; every rows rerun after any fix (D6.2) | NOT MET | R11 and R14 appear in no Table 2 row, so the rerun rule never makes them stale although the Coder pin moves with each fix | NOT MET | Failed row is blocked-by its bug, but the fix PR targets staging, not the default branch, so no auto-close and the row stays E-BLOCKED. Judge inference, not stated in V3 |
| Subtotal | 4/5 | | 2/5 | | 3/5 | |

## Pass 1 totals

| Variant | Completeness | Correctness | Structure | Clarity | Risk Coverage | Invariant and Edge Case | Total out of 30 |
|---|---|---|---|---|---|---|---|
| V1 (architect) | 5 | 5 | 5 | 4 | 4 | 4 | 27 |
| V2 (analyzer) | 5 | 4 | 5 | 4 | 4 | 2 | 24 |
| V3 (backend) | 5 | 4 | 5 | 4 | 4 | 3 | 25 |

