# Refactoring Plan: Merge into Base (Variant 2)

## Overview

- Base: Variant 2 (qa card, opus class, `claude-gw-tier1a[1m]`, verdict PASS, 8 findings); combined score 0.9056 against 0.8446 for Variant 1.
- Incorporating strengths from: Variant 1 (analyzer card, haiku class, verdict FAIL, 3 findings).
- Output: ONE reflection card in the variants' own format (persona, model_class, model, verdict, self_confidence, findings with id / grade / plan_ref / evidence / claim / fix, checked, reviewer_model_self_report). It holds nine findings, the judge's adjudicated set C-001 to C-009, in the order Blocking, Medium, Note. Merged verdict: FAIL, because one Blocking finding (C-001) stands.
- Planned changes: 7 (5 take content from Variant 1: Changes 1 to 5; 2 repair or reorder the base: Changes 6 and 7).
- Risk level: Medium overall. The deciding grade (C-001 Blocking) was ruled at 70% confidence, and the debate did not converge (40%, NOT_CONVERGED); the other changes are wording-level.
- Evidence rule for the merge: every adjudicated finding keeps a verbatim `evidence` line from a card (the lines are listed in the target card below; the merge-executor copies them character for character).

## Planned Changes

### Change 1: Verdict FAIL (from Variant 1)
- **Source**: Variant 1, header `verdict: FAIL` (X-001).
- **Target**: Base, header `verdict: PASS` (replace). Also lower `self_confidence` from 0.80 to 0.75.
- **Rationale**: X-001 ruling, Variant 1 on the verdict, 65%: one Blocking finding (C-001) stands after adjudication, so the merged verdict is FAIL. The base's closing sentence in `checked` ("None of the findings changes a named decision ... so the verdict is PASS with these notes") contradicts its own F1 and F4 (IC 0.933, K4 NOT MET) and must go with the verdict. The 0.75 reflects the 65 to 70% judge confidence on the deciding points and the 40% convergence.
- **Integration point**: `verdict:` line and the last sentence of the base `checked` text (see Change 7).
- **Risk**: Low. One word and one number; follows from Change 2.

### Change 2: C-001 raised to Blocking, with the fix at the end of every case (from Variant 1)
- **Source**: Variant 1, F2 (`plan_ref` "Task 3, line 61; Task 4, lines 75-79; Task 5, line 93"; grade Blocking; fix "Add a free test that raises the menu HarnessError through the real case context and checks the saved coordinator_tools list").
- **Target**: Base, F1 (replace the grade Medium with Blocking; replace `plan_ref`; keep the base evidence line; rewrite the claim and fix as below). It becomes merged F1.
- **Rationale**: Debate row C-001, Variant 1 on the weight of the defect, Variant 2 on its reason, 70%. The defect is real (`test_terminal_asks_real.py:125-126`: `wait_relay` runs before `check_scan`; C0 and C3 never call `delivered_within_limit`; C6 nests the list under the ask id), and correcting it changes Task 4's behaviour and acceptance, so the judge ruled Blocking (Decision). X-002 (split, 70%) is settled the same way. A-001 stays REJECT (85%): the spec's R4 is met through `Suite.save` (`harness.py:750-771`), and the claim must say so, which is the base's contribution. The grade tags "Missing, Drift" of Variant 1 are not carried over; the merged claim opens "Blocking (Decision)".
- **Integration point**: Merged claim = base F1 claim, with its closing "which is why this is Medium and not Blocking" sentence replaced by "The spec's R4 stays met because Suite.save copies the coordinator transcript and screen on every case exit (harness.py:750-771); the defect is that Task 4's own required behaviour, a per-case structured list, cannot be delivered on the failure the plan targets." Merged fix = "Record `coordinator_tools` where every case ends, in the `finally` of `case` before `suite.save`, or in Suite.save when `self.coordinator.transcript` is set. Add a free test that raises the menu HarnessError through the real case context and checks the saved `coordinator_tools` list (the planned 'no relay message' assertion test exercises a different path)." The base's third option ("or change Task 5 to read the tool names from the copied transcript") is dropped (see Changes NOT Being Made).
- **Risk**: Medium. The Blocking grade rests on a 70% ruling; if a reader holds that R4 alone decides the grade, the card still reads correctly because the claim states that R4 stays met.

### Change 3: C-002 handoff line, framing from Variant 1 (from Variant 1)
- **Source**: Variant 1, F1 (the plan "provides no handoff"); Variant 2, F4 (the one-line fix).
- **Target**: Base, F4. It becomes merged F2, grade Medium (unchanged).
- **Rationale**: C-002, Variant 2, 70%, and X-003, Variant 2, 70%: `source.md:31` places the pull request after the run and outside A1 to A6, and plan line 22 matches the standing `/sc:pr-submit` step, so Medium, not Blocking. A-003 QUALIFY (65%): an outside-the-plan step is acceptable only when the spec places it after the run, the plan does not block it and it is not in the acceptance list; a handoff line is still added. Variant 1's observation that the plan "provides no handoff" and that the coverage matrix has no row for the pull request is kept as the reason the one line is needed.
- **Integration point**: Merged claim = base F4 claim plus Variant 1's wording "names no owner for the required pull request"; fix unchanged ("after Task 5, the PR is opened with `/sc:pr-submit --monitor 3` outside the executor; no merge, no issue close, no tag").
- **Risk**: Low. Wording only.

### Change 4: C-003 added as a Medium finding (from Variant 1)
- **Source**: Variant 1, F3 (evidence line and the cap facts).
- **Target**: Base, new finding after merged F2. It becomes merged F3, grade Medium (Variant 1's Blocking is not upheld).
- **Rationale**: C-003, split, 70%. There is a real wording ambiguity at plan line 91 ("If a cap is hit or a case fails, stop"); the spec asks for one run and no rerun (`source.md:24`), which the existing cap of two failed cases (`budget.py:37`, `MAX_FAILED_CASES = 2`) already meets; a first-failure stop would cut C3 to C6 evidence. Variant 1's own advocate conceded the stop is the plan's own added choice and that the override `IRONCLAUDE_PAID_MAX_FAILED_CASES` exists (`budget.py:40-49`); Variant 2's advocate conceded the wording needs a sentence. Unique contribution U-001.
- **Integration point**: Plan_ref "Task 5, line 91". Claim: "Medium (Decision): 'stop' is not defined. An ordinary assertion failure only calls `case_failed()`, and the stop comes at the cap of two failed cases (`MAX_FAILED_CASES = 2`), so the later cases can still start after the first failure." Fix: "Change the sentence to say what stop means: do not start another run (no rerun), and name the cap (`MAX_FAILED_CASES=2`, `budget.py:37`); the cases after the stop are reported as skipped with the reason. Do not add a first-failure stop; the spec asks for C0 to C6 once."
- **Risk**: Low. Additive finding, one grade below the source card.

### Change 5: Plain statement of what was not checked (from Variant 1)
- **Source**: Variant 1, `checked` (last two sentences).
- **Target**: Base, `checked` (append after the list of confirmed points, replacing the closing verdict sentence).
- **Rationale**: Completeness C5 (out-of-scope items) is NOT MET for the base and MET for Variant 1. Variant 1 also confirmed the historical `AskUserQuestion` call and the captured menu footer, which supports C-001 and C-004; these two confirmations are added.
- **Integration point**: Append "No commands were run and no files were changed. Installed flag parsing, test results and paid behavior remain unverified. Confirmed the historical AskUserQuestion call and the captured menu footer." and end with "Verdict FAIL because one Blocking finding (F1) stands; the other eight are Medium or Note."
- **Risk**: Low.

### Change 6: Repair the one factual slip and the undefined labels in the base (base weakness, no source variant)
- **Source**: Base only (K1 and L4 of base-selection.md).
- **Target**: Base F3 (it becomes merged F5) and the findings that use INF, A2 or A4.
- **Rationale**: K1 NOT MET: the base F3 claim says "Task 5 lists V2, V3, title and sweep"; plan line 93 has no V2 or V3. L4 NOT MET: INF-003, INF-005, A2, A4 are used without a gloss. Both are fixed from facts already in the debate, with no new claim.
- **Integration point**: Merged F5 claim opens "Task 5 lists the exact command, the spend, each case result with its relay body, the coordinator_tools list, the C4 push type and receipt, and the title and sweep captures, but never names the first-time gates table". In merged F1 write "A4 (the failure evidence includes the coordinator screen and tool calls)" at first use; in merged F7 write "INF-003 and INF-005 (the matrix rows for R3 and R5)"; in `checked` write "A2 (launch flags)" at first use.
- **Risk**: Low. The evidence lines are not touched.

### Change 7: Order, ids and plan_ref (structure)
- **Source**: Variant 1 F2 (plan_ref with line spans); base order.
- **Target**: The whole findings list.
- **Rationale**: Blocking first, then Medium in the order C-002, C-003, C-004, C-005, C-006, then the Notes C-007, C-008, C-009 (S1 ordering and the judge's list). Ids are renumbered F1 to F9 to match; the card records the judge ids (C-001 to C-009) in a one-line mapping inside `checked`.
- **Integration point**: Findings list order as in the table below.
- **Risk**: Low.

## Target merged card (finding by finding)

| Merged id | Judge id | Grade | plan_ref | Source of body | Verbatim `evidence` line (copied from the card named) |
|-----------|----------|-------|----------|----------------|-------------------------------------------------------|
| F1 | C-001 | Blocking | Task 3 (plan line 61); Task 4 (plan lines 75-79); Task 5 report contents (plan line 93) | Base F1 claim, Variant 1 F2 grade, plan_ref and fix | Variant 2, F1: `tests/paid/test_terminal_asks_real.py:125-126 (`message = suite.wait_relay(ask_id)` runs before `scan = timing.check_scan(...)`); calls of delivered_within_limit only at test_terminal_asks_real.py:318, 378, 525, 601, 662 (C1, C2, C4, C5, C6), and C6 passes `notes.setdefault(ask_id, {})`` (Variant 1 F2 adds the path `tests/paid/test_terminal_asks_real.py:125-126`, already inside this line) |
| F2 | C-002 | Medium | Constraints (plan line 22) | Base F4 plus Variant 1 F1 wording | Variant 2, F4: `source.md:31 "One pull request on branch `ironbelly/issue-1142-brief` into `integration` on IronbellyOrg/IronClaude, opened with `/sc:pr-submit --monitor 3` after the run; no merge, no issue close, no tag."` |
| F3 | C-003 | Medium | Task 5 (plan line 91) | Variant 1 F3, re-graded | Variant 1, F3: `tests/paid/test_terminal_asks_real.py:94-99; tests/paid/budget.py:37; tests/paid/budget.py:201-204` |
| F4 | C-004 | Medium | Constraints (plan line 24); Task 3 | Base F2 | Variant 2, F2: `source.md:32 "UNVERIFIED items stay marked until settled: R2's flag, whether R1's wording is enough, and the wrapped terminal text of the question menu on other screens."` |
| F5 | C-005 | Medium | Task 5 report contents (plan line 93) and acceptance (plan line 97) | Base F3, K1 slip repaired | Variant 2, F3: `source.md:24 "Write `./artifacts/rerun-report.md` with each case result and the first-time gates"; earlier report .dev/tasks/done/TASK-WF-designSpec-20261204-231345/artifacts/rerun-report.md:49-57 (gate table: C0 sender summary, relay message parsed with the ledger row, wrapped C3 summary parse, title, sweep)` |
| F6 | C-006 | Medium | Task 1 acceptance (plan lines 36-37) | Base F5 | Variant 2, F5: `source.md:20 "the only tool the coordinator uses is the Bash `orca-ide orchestration check` loop"` |
| F7 | C-007 | Note | Coverage matrix (`.dev/reflect/pre-briefFixSource-20261208152948/artifacts/coverage-matrix.md`, per the brief's slice) | Base F6 | Variant 2, F6: `source.md:28-32 (section 3, Constraints) has no INF row; INF-003 and INF-005 quote only the first clause of R3 and R5` |
| F8 | C-008 | Note | Task 5 acceptance (plan lines 96-97) | Base F7 | Variant 2, F7: `plan line 96 "or the task ended as blocked with the missing-go reason and no spend" vs plan line 97 "`./artifacts/rerun-report.md` and `./artifacts/u3-gate-inputs.md` exist ..."` |
| F9 | C-009 | Note | Task 3 acceptance (plan line 66); Task 2 (plan line 47) | Base F8 | Variant 2, F8: `source.md:38 "A free test feeds `C1-coordinator.txt` ..."; source.md:21 "(or the exact flag the installed `claude --help` lists)"` |

Header of the merged card: `persona: qa`, `model_class: opus`, `model: claude-gw-tier1a[1m]` (the base's), `verdict: FAIL`, `self_confidence: 0.75`, `reviewer_model_self_report: claude-gw-tier1a (Claude, Anthropic)` (the base's; Variant 1's differing self-report is not merged).

Bodies of F4, F6, F7, F8 and F9 are the base's F2, F5, F6, F7 and F8 text unchanged except the Change 6 glosses; their fixes are kept as written. F5 keeps the base fix ("Add 'the first-time gates table, as in section 4 of the earlier rerun-report.md' to Task 5's report contents and its acceptance").

## Base weaknesses to address

| Weakness of the base (Variant 2) | Where found | Handled by |
|----------------------------------|-------------|------------|
| Verdict PASS contradicts its own F1 and F4 (IC 0.933, K4 NOT MET) | base header and last sentence of `checked` | Change 1 and Change 5 |
| C-001 graded Medium although the plan's own Task 4 behaviour cannot be delivered on the targeted failure | base F1 | Change 2 |
| F1 fix offers "or change Task 5 to read the tool names from the copied transcript", which the base's own advocate conceded leaves Task 4's acceptance weaker than the failure it targets | base F1 fix; debate, Variant 2 concessions | Change 2 (option dropped) |
| No finding on the unclear stop wording and the cap of two failed cases (C-003) | whole base; U-001 | Change 4 |
| "Task 5 lists V2, V3" is not in the plan (K1 NOT MET); INF, A2, A4 not glossed (L4 NOT MET) | base F3, F6, `checked` | Change 6 |
| No statement of what was not run or checked (Completeness C5 NOT MET) | base `checked` | Change 5 |
| Hedged fix text with "for example" and "such as" (L1 NOT MET) | base F1, F5 | Change 2 sets one fix for F1; the F6 fix (base F5) keeps the phrase "Pin a phrase such as 'only tool'" and is rewritten as "Pin the phrase 'only tool' in the brief test and add it to the Task 1 acceptance list" |
| C-005 is the base advocate's own weakest Medium (60%) | debate, Variant 2 concessions | Kept at Medium: the judge ruled 75% and both advocates named Variant 2 the winner |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| X-003 / C-002 | Variant 1 F1 grades the missing pull-request owner Blocking (Missing, Drift) | Judge: Variant 2, 70%. `source.md:31` puts the pull request "after the run"; plan line 22 matches the standing `/sc:pr-submit` step; the item is outside A1 to A6. Medium with a one-line fix. |
| C-003 | Variant 1 F3 grades the stop wording Blocking and asks for a first-failure stop | Judge: split, 70%, Medium. The spec asks for C0 to C6 once and says a failure is a finding (`source.md:24`); a first-failure stop would cut C3 to C6 evidence; the cap of two already applies. Variant 1's own advocate conceded the stop is the plan's added choice (99% on the point that the mechanism is absent, but not on its weight). |
| C-004 | Variant 1 advocate would grade the wrapped-menu item Blocking | Judge: Variant 2, 80%, Medium: the captured footer sits on one line (`C1-coordinator.txt:44`), so the wrap risk is speculative. |
| C-005 | Variant 1 advocate would grade the gates-table item Blocking | Judge: Variant 2, 75%, Medium: the gate data is covered by the case results. |
| A-001 | Treat R4 as demanding the structured `notes["coordinator_tools"]` list, so C-001 would be a missing spec deliverable | Judge: REJECT, Variant 2, 85%. R4 and A4 require saved screen and tool-call evidence (`source.md:23,39`), which `Suite.save` provides; the merged claim says R4 stays met. |
| X-001 | Keep verdict PASS | Judge: one Blocking finding stands (C-001), so the merged verdict is FAIL (Change 1). |
| X-002 | Keep C-001 at Medium | Judge: split, 70%: the weight of the defect goes to Variant 1 and the reason (R4 met through `Suite.save`) stays from Variant 2 (Change 2). |
| S-001 | Variant 1 granularity: three findings, all Blocking, no Notes | Judge: Variant 2, 85%: the three-tier grading follows the brief's rule (A-002 STATED). |
| Variant 1 tags | "Missing" and "Drift" tags next to the grade | The review brief's grade rule decides the grade; the tags add no information the claim does not carry. Not merged. |
| Variant 1 `reviewer_model_self_report` | "OpenAI API assistant; exact model identifier unavailable" | The merged card keeps the base's header and self-report; mixing two reports would misstate which model wrote the card. |
| Variant 1 fix text for F3 | "Make the first-failure stop explicit and test it before spending" | See C-003 above. Only the alternative branch (state what stop means and name the cap) is merged. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A PASS verdict would sit beside a Blocking finding | Restore the base header and `checked` sentence |
| 2 | Medium | If the Blocking grade is read as an overreach, the coordinator may skip the Task 4 repair; Task 5 report would again lack the per-case list | Re-grade F1 to Medium and restore the base claim ("which is why this is Medium") |
| 3 | Low | The pull request stays unowned in the plan; no spend or safety effect | Restore base F4 text |
| 4 | Low | The stop wording stays open; at most a rerun is misread as allowed | Remove merged F3 |
| 5 | Low | The card does not say what was not run | Remove the appended sentences |
| 6 | Low | A wrong label stays in F5; evidence untouched | Restore base F3 claim text |
| 7 | Low | Order differs from the judge's list | Reorder the findings |

## Verification the merge-executor must run on the result

1. Exactly one card (one `persona:` line, one `verdict:` line, `verdict: FAIL`).
2. Nine findings F1 to F9 with the grades Blocking, Medium x5, Note x3; exactly one Blocking.
3. Each finding's `evidence` line equals, character for character, the line named for it in the target-card table.
4. F1's claim says R4 stays met through `Suite.save` (`harness.py:750-771`); F1's fix names the `finally` of `case` and a test through the real case path and does not offer reading the names from the copied transcript.
5. F3's fix does not ask for a first-failure stop.
6. No finding text says "V2, V3".

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-08


