- Added the "Updated 2026-12-03" block at the top | review verdict relevant_but_needs_edit
- Added "(checked 2026-12-03: no coordinator skill, no --hourly option)" to "Nothing is built yet" | git grep for hourly/--hourly and a tree listing of skills/commands on origin/integration found no coordinator skill or option
- Plan files: replaced "local files, not pushed" with "in the repository on origin/integration" in the plan, per-section analysis and pick-up lines | git ls-tree origin/integration lists .dev/brainstorms/20261120-pr686-unify/{DECISIONS.md,spec/SPEC.md,spec/FOLLOW-UPS.md,debates/D15/VERDICT.md} and .dev/implement/reference-our-research-a-3463b8ef/sections/section-02..04.md; SPEC.md:242 FR-40, :305 SEC-16
- Added a worker-contract link line (sweep at most every 5 minutes, input veto, DECISION NEEDED marker) | src/superclaude/core/WORKER-CONTRACT.md: "Input veto" line 178, WC-16 heading line 342, WC-20
- Marked #718 as closed as not planned (2026-12-02) | gh issue view 718: CLOSED NOT_PLANNED
- New "Prerequisites and related issues" section: open prerequisites #782, #787, #789; related #785, #980 (PR 1111), WC-16 sweep | gh issue view: 782, 787, 789, 785, 980 all OPEN; review overlap list
- Noted #795 (C14) closed as not planned, so no work-report entry dependency | gh issue view 795: CLOSED NOT_PLANNED
- Merged the four near-identical "Also in this item" rows (S04-F37, S02-F32, S08-F7, S10-F25) into one requirement, keeping every element (Orca state, optional check-in, issue re-read, configurable interval default hourly, Monday to Friday, stop on worker_done, fixed-field answer) | review recommended change; issue body lines 17-20
- Limited the typed status request to a worker idle at an empty prompt, otherwise read-only check, and stated the answer carries no approval or decision (DECISION NEEDED line instead) | WORKER-CONTRACT.md line 178 (Input veto), WC-20; D15 D14 rejection already in the issue. Flagged as open decision 1 because it changes the owner's wording
- Added "and under the worker contract's input veto" to the S04-F37 Watch out line; pointed the schedule remark at the open decisions; the original text of that line ended in "..." and now ends with a sentence | review contradiction 1 and 2
- Added "Open decisions for the owner" (typed request vs read-only, weekday schedule, where the answer is shown) | review recommended_action ask_owner
not applied:
- "Cite WC-16 and the input veto instead of FR-40 alone": applied as an addition, FR-40 and SEC-16 kept because they are in SPEC.md:242 and :305 and are the owner's own cited sources.
- "Add that the worker answer is shown on the dashboard (issues 716, 718)": not applied; 718 is closed as not planned, so no dashboard view exists. Made it open decision 3 instead.
- "Make the weekday schedule an explicit owner question or remove it": kept the owner's Monday to Friday requirement and its fake-clock acceptance line, and asked the question (open decision 2); did not remove the schedule.
- "Reword so the request is only sent to an idle worker" is applied in the requirement text, yet marked as an owner decision because the issue text said every running worker; I kept the original per-worker wording for the check itself.
- No template marker comment (`<!-- sc:issue:create ... -->`) exists at the end of the current body, so none was added.
open decisions:
- Typed hourly request only to idle-at-empty-prompt workers (A), or no typed request, sweep and report only (B)?
- Weekday schedule: keep Monday to Friday (A) or every day (B)? No source in the plan.
- Where the worker's answer is shown now that #718 is closed: sweep report only (A), or wait for a worker status view decision (B)?
title: keep
