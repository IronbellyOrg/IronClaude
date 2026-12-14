# Round 2 statement: Advocate for Variant 2 (qa persona), rebuttals

Path keys (full paths).
- PLAN = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- SPEC = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md`
- MR = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`
- DRP = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/rules/prompts/document_review_loop_prompts.md`
- WSKILL = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-workflow-protocol/SKILL.md`
- ISKILL = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-implement-protocol/SKILL.md`
- RSKILL = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/src/superclaude/skills/sc-reflect-protocol/SKILL.md`
- REC1 = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-designSpec-20261211162724/REPORT.md`
- REC2 = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md`
- T1 = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/t1-card.md`
- LAUNCH = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/issues/1319/launch-prompt.md`
- ISSUE = `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/issues/1319/issue-body.md`

Every line number below was read in this run. Where I describe how the routing flows, I read the text; I did not execute anything.

## Responses to criticisms

The criticisms of Variant 2 in Variant 1's Round 2 statement ("Updated assessment of Variant 2"):

1. **"It missed C-004 and scored the Medium-id source adherent."**
   - Conceded that I missed it as a defect. My Round 1 calibration said the grade becomes Blocking if a panel-engine `REPORT.md` is shown with only findings-v2 lines and no anchor. It is shown (next section), so I move to Blocking.
   - One correction to Variant 1's framing. "Adherent to the spec's generic sentence" is not quite the right defence. SPEC:112 and MR:160 never name a fence. They say "a findings-block line ... graded `Medium:` or, on the panel path, MAJOR with `blocking` false". The literal "the report's `findings-v1` block" appears only at PLAN:105. So the plan narrowed a generic sentence to the one format the default engine does not write. That makes it a plan defect (shared with a spec gap about anchor-less lines), not only the spec's own gap.
2. **"Its F4 (tests-first) is graded one step high."** Conceded in Round 1 (C-005 Medium). No change.
3. **"Its F7 contains the issue 905 overreach."** Conceded in Round 1 (C-008: issue 905 is not plan work, SPEC:218). No change.
4. **"It missed C-009, C-012, C-010 and the all-ids-rejected case."** Conceded in Round 1. The all-ids-rejected case stays Medium alone (Task 8 writes the behaviour, PLAN:137).
5. **"Its table severities disagree with its findings block."** Conceded (S-002). Nothing rests on the label; the grades in the point table below are the ones that count.
6. **"Its C-006 grade (Blocking, Missing) is the stricter reading."** I held it in Round 1. After checking the executor protocol I now concede Medium. Reasons are in "New evidence", C-006. This is a concession on evidence Variant 1 only half-cited: its launch-gate argument alone does not carry the point (the launch prompt is not part of the plan), but the executor's own extras step does.

## New evidence

### C-004 / X-004: can the Task 6 parser deliver the Medium pass on the default path?

What I opened and read:

- **REC1, lines 184-203 and REC2, lines 186-203.** Both end with `## Findings block (merged, findings-v2)` and a fence whose info string is `findings-v2`. Lines carry `severity`, `blocking`, `category`, `lens`, `claim`, `refs` and `citations`. A Grep of `"anchor"` over every `REPORT.md` under `/home/coder/workspaces/worktrees/IronClaude/issue-1319/.dev/reflect/` returns no match. Non-blocking rows are `severity: MAJOR, blocking: false` (REC2 lines 191-194).
- **Which reports carry which fence.** A Grep for a line-start `findings-v` fence over `REPORT.md` files finds exactly those two files, both v2. The re-review reports carry `findings-v1`, for example `.dev/reflect/pre-briefFixSource-20261208152948/re-review-2.md:32` and `.dev/reflect/pre-designSpec-20261204055824/rereview/review-2.md:61`. So v1 belongs to re-reviews (DRP:57-59, DRP:50) and v2 to the panel-engine first review. This confirms Variant 1's claim.
- **Tier 1.** The Tier 1 card of this very run (T1) holds no findings fence at all. A first review that stays in Tier 1 (WSKILL:91 passes `--depth quick` for a quick run) yields no block.
- **Scope of the two recorded reports.** They review other plans (the closeout design). They are the output of the same engine that WSKILL:91 calls for a workflow first review (`/sc:reflect --mode pre`, default engine; RSKILL:356 "a findings-v2 block in every card"; RSKILL:851 says `medium` counts "severity MAJOR not blocking" on the panel path). That is evidence of format, which is what matters here.
- **What the spec says and what the plan says.** SPEC:112 and MR:160 are generic and point at DRP:57-67 for line shape. PLAN:105 adds "the report's `findings-v1` block". The same sentence adds "or, on the panel path, severity MAJOR with `blocking` false", which an implementer could read as covering v2 severity. But the plan then keys dedupe and `stale` on `anchor` (PLAN:105, PLAN:109), and v2 lines carry `citations`, with `quote` optional (REC2 line 190 has citations with no quote). So even a lenient reader has no stated key for anchor-less lines.
- **Flow (reading of PLAN:105 with SPEC:87, not an executed run).**
  - First review, zero blockers, real M of 3 to 9: `--medium` comes from `medium-ids` (SPEC:87). The v2 fence is "a missing findings block" to a v1-only parser, so `unreadable` is 1 and `n` is 1. `route` prints `medium`; step 6 finds no readable id and skips with one `unresolved` line. The pass of REQ-1319003 does not run.
  - First review, zero blockers, M of 10 or more: `n` is 1, so R7 prints `medium`, not `regenerate`. REQ-1319008's ten-Medium clause is not reached.
  - Clean plan (zero and zero): `unreadable` is 1, route is `medium`, not `none`. This is REQ-1319007 (SPEC:228). Variant 1's M-1 is right.
  - PLAN:108's acceptance (first review two blockers and five Medium, scoped re-review none, gives `medium: 5`) passes on v1 fixtures and fails on a real first-review report.
- **Fail visibly and safely?** The pass skip is visible (`unreadable`, `unresolved` line; MR K12 designs the rollback). The two route mislabels are not announced as such. No data is lost and nothing outside scope is touched, so it is not Safety.

**Ruling: Blocking (Decision).** It is a defect of the plan, shared with a spec gap, and not only the spec's. Correcting it changes the input format that Task 6 pins (PLAN:105), the acceptance fixtures (PLAN:108), and the behaviour of REQ-1319003, 007 and 008 on the default path. That meets the rule's Decision test (named decision, acceptance check, required behaviour), and my own Round 1 calibration is satisfied. It is not Medium: Medium would hold only if the plan's default path still ran the pass, and it does not.

What the plan author would have to change (all in the plan; no change to SPEC or MR is required, because both are generic and the anchor rule is extended, not contradicted):

- Task 6 accepts both the `findings-v1` and the `findings-v2` fence. A recognised empty block is zero; a report with no recognised fence (Tier 1) is `unreadable`, and the plan says so.
- Task 6 names a key for a v2 line with no `anchor` (for example the first citation's `quote`, else `path:line_start`) for dedupe and `stale`, and says what `stale` means when neither exists.
- PLAN:108 gets a fixture that is a real v2 first-review report, plus a clean-plan v2 fixture that routes `none`.
- Task 8 (section 2a) states which report is passed to `--review` at a first review.

That is a text change to one task's pinned format and its acceptance, so it is a Decision-level correction, but a small one. A one-sentence clarification in SPEC:112 and MR:160 is optional.

### C-006 / X-002: is the launch regression gate part of this plan's acceptance?

- **No, it is not.** LAUNCH step 2 (lines 21-24) makes the test and lint gate fail-closed before any commit, and ISSUE:65-68 names `uv run pytest`, `make lint`, `make verify-sync`. But the launch prompt is a per-run file written by `/sc:issue --claim`, active only because `--submit` was passed. It is not in PLAN, and not in SPEC section 10. The ten quoted criteria at SPEC:222-231 do not hold it either. So Variant 1's launch-gate argument, taken alone, does not show that the plan carries the step.
- **But the executor delivers the substance.** ISKILL:175-189 ("Extras") says to detect and run `make lint` (also `ruff`), `make test` or `uv run pytest`, per task, recording pass or fail, never the verdict. ISKILL:13 says the same. `refs/quality-gates.md:22` says final verification belongs to the executor, with no verification-only task. So lint and a test run happen for every task of this plan under `/sc:implement`, and again at the launch gate for this issue.
- **What is still absent.** The spec's literal list (SPEC:207): the broad `uv run pytest tests/skills tests/agents -q`, `make lint` as a named step, and the eight-file run (`test_plan_gate.py` and two severity files are only kept unedited). The plan's Task 18 states a subset. The extras step is scoped to the cheapest command for the task's files (ISKILL:185), so the broad run is not guaranteed by it, but the launch gate runs the full suite for this issue.
- **Ruling: Medium.** Nothing named rests on it, the substance is delivered by two mechanisms, and a failure cannot ship silently here. The fix is two extra acceptance bullets in Task 18 (not a new task, per `quality-gates.md:22`). Missing would require the plan to be the only carrier; it is not. I concede.
- The all-ids-rejected case (SPEC:188, MR:332, absent from PLAN:121) stays Medium alone.

## Updated assessment of Variant 1

- Its C-004 is the highest-value finding in either card, and the recorded reports confirm it. My Round 1 doubt (that `SKILL.md:356` speaks only of cards) is answered by REC1 and REC2.
- Its M-1 (a clean plan misroutes to `medium`) is a real extension of C-004 and follows from SPEC:87 and PLAN:105. Its 10-Medium variant is also sound.
- Its launch-gate evidence for C-006 is accurate as a fact about this launch (LAUNCH lines 21-24) but is not part of the plan; the stronger support for Medium is the executor's extras step (ISKILL:175-189), which Variant 1 only partly cited (ISKILL:13).
- Its other grades (C-001, C-002, C-003, C-005, C-007, C-008 and the lower ones) match what I verified. I re-checked that PLAN has no match for "risk", "OQ-", "follow-up", "ISSUE-BACKLOG" or "rollback": C-007 and C-008 stand (Missing; nothing else in the pipeline carries a risk list or the OQ-1 and OQ-2 pull request notes).
- One overstatement: "no recorded report has a `findings-v1` fence" is true only of first-review `REPORT.md` files. Re-review reports do carry it (listed above). That strengthens, not weakens, the point: Task 6's format fits the re-review and fails the first review.

## Final point table

Other side = Variant 1's final grade in Round 2.

| id | final grade | reason | AGREED or DISPUTED |
|---|---|---|---|
| C-001 | Blocking (Decision) | PLAN:91 adds a route line to every `place` log; PLAN:94 and SPEC:185 require today's bytes; both cannot hold | AGREED |
| C-002 | Blocking (Decision) | Task 12 acceptance (PLAN:194) needs Task 14's wording (PLAN:219) but depends only on Tasks 8 to 11 (PLAN:189) | AGREED |
| C-003 | Blocking (Decision) | `tests/agents/test_workflow_reviser_readonly.py:52-55` compares the twin; Task 13 says reviser tests pass; the twin changes only in Task 18 | AGREED |
| C-004 | Blocking (Decision) | First-review reports carry only a `findings-v2` fence with no anchors (REC1, REC2); PLAN:105 pins `findings-v1`; Medium pass, clean-plan `none` and ten-Medium regenerate are lost on the default path; visible skip, not Safety | AGREED (conceded from Medium) |
| C-005 | Medium | SPEC:207 order departed from; Task 7's red check can be shown on the base commit | AGREED |
| C-006 | Medium | Spec list is not in Task 18, but the executor's extras step runs lint and tests per task and the launch gate runs the full suite; all-ids-rejected case is Medium alone | AGREED (conceded from Blocking (Missing)) |
| C-007 | Blocking (Missing) | SPEC:211 says the plan must carry the risks; PLAN has no risk text | AGREED |
| C-008 | Blocking (Missing) for OQ-1, OQ-2 and the follow-up issue; issue 905 not plan work | SPEC:213-214 name the pull request notes; PLAN:261 covers only wording dispositions | AGREED |
| C-009 | Medium | `refs/remediation.md:83` and `:88` keep stale phrases; pin `tests/skills/test_workflow_remediation.py:1158-1169` is not listed in Task 12 | AGREED |
| C-010 | Note | Range label only; no acceptance claims green at Task 3 | AGREED |
| C-011 | Note | The criterion says "in the routing text", which saves the intent | AGREED |
| C-012 | Medium | `ValueError` from `route()` becomes a traceback, not an `E-REMEDIATE-*` code; hand-edited contract only | AGREED |
| C-013 | Not a defect | Quality gate needs each REQ on some `Covers:` line, not on every task | AGREED |
| X-001 | Medium | Same as C-005 | AGREED |
| X-002 | Medium | Same as C-006 | AGREED (conceded from Blocking (Missing)) |
| X-003 | Not a defect of the plan | SPEC:218 gives issue 905 to the coordinator after the merge | AGREED |
| X-004 | Blocking (Decision) | Same as C-004: the plan added the literal `findings-v1` to a generic spec sentence | AGREED (conceded from Medium) |

No point remains DISPUTED.

## Missed points

I found no new defect beyond the two in Variant 1's card. Three refinements that I verified and that belong with C-004:

- **Tier 1 first reviews have no block at all.** T1 holds no findings fence. With `--depth quick` (WSKILL:91) every first review reaches Task 6 as an unrecognised report, so `unreadable` is at least 1 even for a parser that accepts both fences, unless the plan says what a block-less report means. The fix list above covers it (Task 6 states that case); it is not a separate finding.
- **The narrowing is plan-introduced.** SPEC:112 and MR:160 do not say `findings-v1`; PLAN:105 does. This decides the answer to "plan defect or spec gap": it is both, and the correction is local to PLAN Task 6, Task 8 and PLAN:108.
- **Executor extras.** ISKILL:175-189 is the evidence that moves C-006 and X-002 to Medium. It is not a defect.
