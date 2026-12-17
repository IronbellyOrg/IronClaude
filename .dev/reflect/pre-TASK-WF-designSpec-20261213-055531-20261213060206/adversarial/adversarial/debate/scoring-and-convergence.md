# Scoring and convergence (Step 2 close): reflect reviewer cards, UC-1, plan TASK-WF-designSpec-20261213-055531

Orchestrator: debate-orchestrator (process manager; took no side in the debate). Mode A, depth standard, 2 variants, 2 rounds plus the Round 2.5 invariant probe.

Inputs: `variant-1-original.md` (analyzer lens, 12 findings), `variant-2-original.md` (qa lens, 7 findings), `diff-analysis.md`, `debate/round-1-advocate-1.md`, `debate/round-1-advocate-2.md`, `debate/round-2-advocate-1.md`, `debate/round-2-advocate-2.md`, `invariant-probe.md`. Positions are taken from the two Round 2 final point tables. All paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1319`.

## 1. Per-point scoring matrix (23 diff points)

Taxonomy levels: L1 surface (form, wording, labels), L2 structural (task order, dependencies, sections, coverage), L3 state mechanics (runtime behaviour, data formats, contract state, parser validity). Confidence is calibrated: 100 is never used; 90 to 95 means both advocates held the position from Round 1; 80 to 89 means one side conceded on new evidence; 60 to 75 means the point was never argued directly or rests on a reading of the text.

| Diff point | Level | Winner | Confidence % | Final grade | Evidence summary |
|---|---|---|---|---|---|
| S-001 card layout | L1 | Both (form only) | 60 | n/a | Narrative card against table card; neither advocate argued that layout changes a finding. Not contested. |
| S-002 grading vocabulary | L1 | Variant 1 | 90 | n/a | Variant 2's table labels HIGH/MEDIUM and "Drift" disagree with its body and block (all Blocking); its own advocate conceded (R2A2 response 5). |
| S-003 findings-block validity | L3 | Variant 2 | 90 | n/a | Variant 1 failed the first parse (11-character quote, stray fence), valid after one re-ask; conceded by its advocate (R2A1 response 8). |
| C-001 Task 5 route line vs byte-identical output | L3 | Both (V1 slightly fuller) | 95 | Blocking (Decision) | PLAN:91 adds `- route:` to every log; PLAN:94 and source.md:185 require today's bytes; `remediate.py:750-757` has no such line. AGREED in both final tables. |
| C-002 Task 12 vs Task 14 | L2 | Both | 95 | Blocking (Decision) | PLAN:189 depends on Tasks 8-11 only; PLAN:191 asserts text Task 14 writes (PLAN:219); PLAN:194 claims a pass after Tasks 3-11. AGREED. |
| C-003 Task 13 vs plugin twin | L2 | Both | 95 | Blocking (Decision) | `tests/agents/test_workflow_reviser_readonly.py:52-55` compares twin bytes; PLAN:210 claims the reviser tests pass; twin copied only in Task 18 (PLAN:267). AGREED. |
| C-004 findings-v1 vs findings-v2 | L3 | Variant 1 | 88 | Blocking (Decision) | Recorded panel REPORT.md files carry only a `findings-v2` fence with no `anchor` keys (`.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md:186-188`); PLAN:105 pins `findings-v1`. Variant 2 conceded from Medium in Round 2 when its own stated bar was met. |
| C-005 tests first (red) | L2 | Variant 1 | 90 | Medium | source.md:207 orders tests first; Task 7's red check (PLAN:124) is unscheduled but runnable on the base commit. Variant 2 conceded in Round 1. |
| C-006 final verification list | L2 | Variant 1 | 75 | Medium | PLAN:272-274 omits `make lint`, the broad `tests/skills tests/agents` run and the eight-file run (source.md:207); both moved to Medium in Round 2 on the executor extras and the launch gate. The probe (INV-010) says the rationale is too easy because the broad run is what exposes INV-001; grade kept, rationale noted. The all-ids-rejected case (source.md:188, absent at PLAN:121) is Medium alone. |
| C-007 risks the plan must carry | L2 | Both (V2 more specific) | 85 | Blocking (Missing) | source.md:211 names the risks; the plan has no risk text. AGREED. INV-011 (LOW) argues part of the substance is in task text; the over-grade, if any, is in the safe direction. |
| C-008 pull-request notes | L2 | Both, split | 85 | Blocking (Missing) for OQ-1, OQ-2 and the OQ-5 follow-up; issue 905 not plan work | source.md:213-214 require the PR to name OQ-1 and OQ-2; source.md:217 files the follow-up; source.md:218 gives 905 to the coordinator. V2 split the items better; V1 was right on 905. |
| C-009 stale `refs/remediation.md` lines and unlisted pin | L3 | Variant 1 | 85 | Medium | REF:83 and :88 keep old phrases, pinned at `tests/skills/test_workflow_remediation.py:1166-1168`, not listed in Task 12 (PLAN:191). AGREED. INV-009 adds that the fix must update the pin. |
| C-010 Task 3 / Task 4 test overlap | L2 | Variant 1 (detection) | 85 | Note | PLAN:67 and PLAN:81 both claim lines 132-185; no acceptance claims green at Task 3. Variant 1 conceded the grade from Medium. |
| C-011 Task 8 literal `rg` check | L1 | Variant 1 | 90 | Note | PLAN:143 scans the whole file; REF:84 and :88 match until Task 9; "in the routing text" keeps the intent. AGREED. |
| C-012 uncaught `ValueError` | L3 | Variant 1 (detection; grade raised) | 90 | Medium | `remediate.py:1417-1424` catches only `RemediateError` and `OSError`; reachable by a hand-edited contract (INV-022 confirms). AGREED at Medium. |
| C-013 Task 18 has no `Covers:` line | L1 | Neither | 90 | Not a defect | The quality gate requires each REQ on some `Covers:` line, not a line on each task; Variant 1 withdrew F12. |
| X-001 grade of tests-first | L2 | Variant 1 | 90 | Medium | Same as C-005. |
| X-002 grade of final verification | L2 | Variant 1 (final position) | 75 | Medium | Same as C-006; both conceded to Medium in Round 2 on different evidence. |
| X-003 issue 905 hand-off | L2 | Neither (V1 closer) | 90 | Not a defect of the plan | source.md:218: the coordinator closes or narrows it after the merge. |
| X-004 plan defect or spec defect | L3 | Variant 1 | 88 | Blocking (Decision) | The literal `findings-v1` appears only at PLAN:105; source.md:112 and MR:160 name no fence. A plan defect shared with a spec gap. |
| A-001 interim test failure is a plan defect | L2 | Both | 90 | V1: QUALIFY; V2: QUALIFY | Both: a defect only when the task states the tests pass at that point. Keeps C-002 and C-003 Blocking and C-010 a Note. |
| A-002 "Risks that the plan must carry" binds the plan | L2 | Both | 90 | V1: QUALIFY; V2: QUALIFY | Both: binding on the plan for risks; OQ-1/OQ-2 bind the PR text, which the plan must schedule; 905 is the coordinator's. |
| A-003 "tests first (red)" is binding | L2 | Both | 90 | V1: QUALIFY; V2: QUALIFY | Both: binding only where an acceptance rests on it (Task 7); Medium. |

## 2. Convergence

- Agreed points: 23 of 23. Every C and X point is AGREED in both Round 2 final tables (Variant 2's table says "No point remains DISPUTED"; the four points Variant 1 marked DISPUTED were disputed against Variant 2's Round 1 grades, which Variant 2 then conceded). The S points were conceded or uncontested; the A points carry the same QUALIFY reading from both advocates.
- Convergence = 23 / 23 = 1.00.
- Caveat: S-001 counts as agreed only because nobody contested it (confidence 60).

## 3. Taxonomy coverage gate

| Level | Points addressed | Result |
|---|---|---|
| L1 | S-001, S-002, C-011, C-013 | addressed |
| L2 | C-002, C-003, C-005 to C-008, C-010, X-001 to X-003, A-001 to A-003 | addressed |
| L3 | S-003, C-001, C-004, C-009, C-012, X-004 | addressed |

Gate: PASS (every level has addressed points).

## 4. Invariant gate

Parsed from `invariant-probe.md`: 23 items; ADDRESSED 10; UNADDRESSED 13 (HIGH 3, MEDIUM 7, LOW 3).

### 4.1 HIGH UNADDRESSED, verified by the orchestrator

| ID | Verdict | Evidence read in this step |
|---|---|---|
| INV-001 | CONFIRMED | `tests/agents/test_agent_frontmatter_policy.py:242-243` hashes the body (text after the frontmatter), `:294-295` computes it, `:307-313` asserts it with the message `_OWNER_YES` defined at `:50` ("the change needs the issue 769 owner's yes before the pin is refreshed"). Pins exist for `reflect-reviewer` (`:277`), `rf-qa-qualitative` (`:281`), `rf-qa` (`:282`) and `workflow-reviser` (`:290`). Task 13 edits body lines of `src/superclaude/agents/workflow-reviser.md` (Triggers `:15`, Role `:19`, Method `:30`, Output `:35`; line 3 is frontmatter and is not hashed). Task 15 edits the S2 line in the bodies of `agents/rf-qa.md:109`, `agents/rf-qa-qualitative.md:109`, `agents/reflect-reviewer.md:120` (Grep). A Grep of the plan package and of the brainstorm folder for `frontmatter_policy` or `769` returns nothing. Task 13 says "the existing four tests stay unedited" (PLAN:206) and Task 15 says "No file outside the eleven is touched by this task" (PLAN:237). Four `test_agent_body_is_unchanged` cases go red, and the spec's own verification run `uv run pytest tests/skills tests/agents -q` (source.md:207) fails. |
| INV-002 | CONFIRMED | `src/superclaude/skills/sc-workflow-protocol/SKILL.md:91` passes `--depth quick` for a quick run "so the review stays in Tier 1"; reflect `SKILL.md:415` makes `--depth quick` "STOP at T1". The findings-v2 instruction is appended only to Tier 2 reviewer briefs under the shadow or panel engine (`refs/reviewer-spec.md:39`); the Tier 1 card of this very run (`.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/t1-card.md`) has no `findings-` fence (Grep count 0). PLAN:105 makes "a missing findings block" add to `unreadable` (never zero), and source.md:87 takes `--medium` from `medium-ids` whenever B == 0, so a clean quick-depth plan routes `medium`, not `none`, even with a two-fence parser. Reflect's `--depth standard` is "Tier-1-then-rubric" (reflect `SKILL.md:84`), so a standard first review can also end at Tier 1. The fix is a defined rule for a block-less report (for example fall back to reflect's `finding_counts.medium`, reflect `SKILL.md:851`). |
| INV-003 | PARTLY | Confirmed: `medium-ids` prints ids as `R<k>:<id>` "with k the report order" (PLAN:105) and its output `{"medium","ids","stale","unreadable"}` carries no map from k to a file; its sources include `artifacts/prior-findings.md` files it finds itself. The reviser "sees only the copy, the review report and this brief" (`refs/remediation.md:64`, unchanged by Tasks 8 and 9); the new Triggers text names "the review report" (MR:231); the Medium brief applied word for word (MR:241, PLAN:137) names `{{IDS}}` and `{{CANDIDATE}}` and no report path. In Task 6's own case (PLAN:108) the five ids come from `prior-findings.md`, not from the re-review report being routed. Not confirmed as stated: the probe says the ids sit in an ancestor the reviser is "never given" and "come back rejected". In that case the file is the placed package's own `artifacts/prior-findings.md`, the coordinator could choose to pass it, and the reviser has Read. The plan never says which report to pass, and with ids from two or more reports no single report can carry them all. The defect is real; its certain outcome is overstated. |

### 4.2 MEDIUM UNADDRESSED (warnings)

| ID | Orchestrator check | Disposition |
|---|---|---|
| INV-004 | CONFIRMED: the re-review format states only a held count of critical or major findings (`src/superclaude/rules/prompts/document_review_loop_prompts.md:46`), no Medium count; PLAN:105 reconciles "each report's stated Medium count". | Medium finding |
| INV-005 | CONFIRMED as an ambiguity: PLAN:105 names "a placed ancestor without `prior-findings.md`"; only `place` writes that file (`remediate.py:748`); a regenerated package never uses `place` (`refs/remediation.md:81`). | Medium finding |
| INV-006 | CONFIRMED: `refs/remediation.md:51` "After the re-review, call `mark` exactly once"; PLAN:157 keeps section 2's steps unchanged; the Medium pass needs the mark after the final review. | Medium finding |
| INV-007 | CONFIRMED: `src/superclaude/commands/workflow.md:100` "repair only blocking findings (surgical route, at most 2 fix cycles)" and `:44` "printed as forced"; Task 11 lists only lines 54 and 102 (PLAN:178). | Medium finding |
| INV-008 | CONFIRMED: PLAN:261 needs a PR description that no task writes. | Folded into the pull-request-notes finding |
| INV-009 | CONFIRMED: `tests/skills/test_workflow_remediation.py:1168` pins "repeats the link flags unchanged". | Folded into the C-009 finding |
| INV-010 | CONFIRMED as a rationale note: the omitted broad run is the run that would expose INV-001. | Folded into the C-006 finding (grade stays Medium) |

LOW UNADDRESSED: INV-011 (grade note on C-007; kept Blocking), INV-017 (Task 4 literal `--fix-cycles 1`; confirmed at PLAN:78, Note finding), INV-018 (truth-table rows 18-19 include rejected combinations; not taken into the merge, see the refactor plan).

### 4.3 Gate result

- Blocking invariants: INV-001 (CONFIRMED), INV-002 (CONFIRMED), INV-003 (PARTLY, real part confirmed).
- Status: **BLOCKED_BY_INVARIANTS**. Point convergence is 1.00 and the taxonomy gate passes, but the debate consensus does not handle three verified HIGH items.
- Disposition: no third debate round (depth standard). The three items go into the merged review as findings (INV-002 folded into the Task 6 report-format finding; INV-001 and INV-003 as their own Blocking findings), so the merged artifact addresses them. The MEDIUM warnings are carried as Medium findings or folded into existing ones.
