```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 74
citations_revalidated: 74
citations_dropped: 0
citations_inferred: 4
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect pre-execution review, second review: issue 753 plan (TASK-WF-approverRoles-20261203-141304)

**Verdict: FAIL.** 2 blocking findings, 5 Medium, 11 Notes. All five blocking findings of the first review (archived package TASK-WF-planSource-20261203-131231) are fixed in the new text; the two new blockers are small text defects in the plan's own Constraints and acceptance checks.

Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-753/.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/TASK-WF-approverRoles-20261203-141304.md`. Merged findings: `adversarial/merged-verdict.yaml`. Method: first grounded card (C 0.64), three reviewers on three model classes (blind calibrations 0.78, 0.81, 0.83; the three advocate agents of the merge sent nothing back, so the merge ran the debate in one session, `fallback_mode: true` in its contract), evidence validator over 74 citations with 0 dropped. Input files re-hashed: all 37 unchanged (no drift).

## Deviations (blocking only; the full list is in merged-verdict.yaml)

### Deviation D-001 (B1): Blocking (Decision): the Constraints forbid what Task 12 requires
- **Location:** plan:23, plan:223, plan:242, plan:246; code `first_run.py:224-225`, `first_run.py:240`
- **Evidence:** plan:23 says "No role data is ever written to disk ... (NFR-006)". NFR-006 (`merged-requirements.md:457-459`) says only that no new file, cache or state key holds role data. Task 12's acceptance check requires the first-run report, which `first_run.py` writes under `config.state_dir`, to carry the roster and gains and loses lines. `/sc:implement` blocks a change that breaks a quoted Constraints line (`refs/qa.md:52`, `:61`, `:311`).
- **Classification:** Drift. **Fix task:** the Constraints line and Task 12 (reword plan:23 to the NFR-006 text and say the existing first-run report and audit log may carry the `roster_report` lines).

### Deviation D-002 (QA-01): Blocking (Decision): Task 11's acceptance check cannot pass
- **Location:** plan:219, plan:234, plan:238-242; code `first_run.py:242-245`
- **Evidence:** Task 11's check says no second launch-account warning may remain outside `roster_report`; the duplicate is in `first_run.py`, which only Task 12 edits. The `first_run.py:20` docstring also holds the warning text.
- **Classification:** Drift. **Fix task:** Task 11 and Task 12 (move that grep into Task 12 and scope Task 11's grep to `issue_watch/cli.py`; make Task 12 update the docstring or scope its grep).

## Medium findings (follow-up candidates, never repaired in a fix pass)
N-04 (`now` name clash in `_stage_status`), M1 (`bounded_timeout_for` has no 5 s floor), M2 (a `_Transient` from `_revalidate` on the first-launch path becomes `record.fail`), M4 (Task 5 lacks Task 3 in its dependency line), N-02 with N4 (no timeout named for the roster read in the first run and check-config, and no clock parameter). Rejected: N-01 (FR-005 sets the verbs' launch set to `owner_account_id`, and says a different answer from the watcher is accepted).

## Citations dropped by the evidence validator
None. Two line numbers drift by one or two lines (`P/cli.py` use of `now` at :598, not :597) and the validator confirmed the claims at the right lines.

## Grounding Gaps
None.

## Inferred-claim audit
- `citations_inferred: 4` (the unverified `gh api --include` with `--jq` behaviour, gate U-10; the card's notes on `first_run.py` timeouts; the reuse neighbour search).
- Inferred-fraction: 4 / 74 = 0.05.

## Recommendations

### Recommendation R-001: Repair the two blockers on a copy of the plan
- **File:** `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/TASK-WF-approverRoles-20261203-141304.md`
- **Change:** reword plan:23 to the NFR-006 text and let the first-run report carry the `roster_report` lines; move Task 11's duplicate-warning grep to Task 12 and scope it.
- **Verifier:** re-review of the changed lines reports both blockers resolved and no new blocker.
- **Linked deviation(s):** D-001, D-002
- **Priority:** P0
