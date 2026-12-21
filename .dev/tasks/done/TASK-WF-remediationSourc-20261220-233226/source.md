# Remediation: Troubleshoot Report, sweep labels refused /sc:implement briefs as frozen plans

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/REPORT.md

## Summary

The sweep over-freezes because one shared filter drops only `E-RESUME-NEEDED`, and a second, separate rule freezes any blocked `/sc:implement` record. Both were observed by running the production functions on the pre-fix code: all four codes print `frozen` today. The fix is three small edits in `src/superclaude/cli/sweep/classify.py` plus new tests, and it keeps `E-NO-RULING`, `E-HALT-QA` and every other code frozen.

The four codes are `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`. The worker contract (`src/superclaude/core/WORKER-CONTRACT.md`, line 355) exempts them from the freeze whether the record is `failed` or, for a panel FAIL, `blocked`. It keeps `E-NO-RULING` and `E-NO-TASKS` frozen, and an exempt record never replaces an earlier freezing record.

Edit 1: after line 105 of `src/superclaude/cli/sweep/classify.py` add a tuple constant `_REFUSAL_CODES = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-PLAN-NOT-REVIEWED")` with a one-line comment citing WORKER-CONTRACT.md line 355.

Edit 2: at line 190 (the `_freeze_codes` filter) change the condition to `c != _RESUME_CODE and c not in _REFUSAL_CODES`. This one change corrects rule 4 (the waiting explanation at lines 304 to 311), the failed branch of `policy_of`, the frozen-worktree set (lines 1105 to 1113) and the `policy` field of each classified row (line 1140).

Edit 3: in the blocked branch of `policy_of` (lines 536 to 539) skip the implement-command fallback when the record names one of the four codes. Compute `refused = any(c in _REFUSAL_CODES for c in _stop_codes(contract))` and test `other_codes or (implement and not refused)`.

Result by case. A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. A blocked `/sc:implement` record with no code stays frozen (the existing control at tests/sweep/test_classify.py line 455). `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS` and every other code stay frozen. `E-RESUME-NEEDED` behaves as before. The `policy` field keeps its value set (`frozen` or none), so the change watcher and the report need no change, and a non-frozen row prints `unknown`, never "not frozen" (report.py line 652).

## Files

- `src/superclaude/cli/sweep/classify.py` for the three edits above
- `tests/sweep/test_classify.py` for the new cases below

## Acceptance

- A failed implement record with each of `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` gets no `frozen` policy and is not classified as a frozen plan by rule 4; `E-NO-RULING` and `E-HALT-QA` still are, with new cases in `tests/sweep/test_classify.py` and the case at line 453 kept as the control for a code that must stay frozen (issue 1363, REQ-1363001).
- `uv run pytest tests/sweep -q` passes (issue 1363, REQ-1363002).
- New policy cases in `test_policy_of_is_independent_of_the_class` or a sibling test: policy is none for a failed record with each of the four codes; none for a blocked record with command `/sc:implement x` and each of `E-PLAN-NOT-REVIEWED` and `E-NO-SOURCE`; frozen for a failed record with each of `E-NO-RULING`, `E-HALT-QA` and `E-NO-TASKS`; frozen for a blocked record with `E-NO-RULING` and command `/sc:implement x`; frozen for a failed record and for a blocked record that names an exempt code beside `E-QA-FAIL`. The cases at lines 453 to 455 stay as controls.
- A rule-4 test beside `test_resume_needed_alone_is_not_a_frozen_plan` (line 444): a failed row with each exempt code classifies as could not determine (not waiting b), and the mirror row with `E-NO-RULING` is still waiting b.
- A worktree test beside `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` (line 2207): a worktree with one exempt row and one frozen row stays frozen, and a worktree with only an exempt row is not frozen.
- The change is limited to the files listed under Files. No edit to `src/superclaude/core/WORKER-CONTRACT.md`, no pipeline or dispatch wiring.
- No new lint or type errors introduced.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/tier1-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/impact/impact.md
- Probe before the fix: .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_before.txt (re-run artifacts/probe_policy.py after the fix and compare)

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure, spec 5.4.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261220-224049 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261220-224049/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/tasks/archive/TASK-WF-remediationSourc-20261220-224049/artifacts/reflect-pre-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
