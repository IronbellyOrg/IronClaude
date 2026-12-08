# Pull request description: issue 1183 follow-ups to the evidence-based claim estimate

Target: the fork `IronbellyOrg/IronClaude`, base `integration`, never the upstream. This file runs no `gh` command; the person who opens the pull request pastes it.

## Summary

Seven follow-ups from the review of pull request 1181 (issue 1183):

1. **Owner decision on issue 721.** The comment of 1 December 2026 said the switch waits for shadow data. A corrected comment is below; the coordinator posts it.
2. **Complex issues go to brainstorm.** When the lookup script sets `Complexity:` to `complex`, it now raises the `spec-route:` line to `brainstorm` in the same write and keeps the worker's text on the line. It never writes `design` and never lowers a route. Tests: `tests/skills/test_issue_estimate_apply.py` (route tests, including the form the brief accepts) and the end-to-end test in `tests/skills/test_issue_estimate_claim_wiring.py`. Texts updated: `refs/estimate.md`, `refs/claim.md` (step 4b), `SKILL.md`, `docs/designs/issue-watcher-status-pipelines.md` and `.dev/estimation/evidence/estimator-status.md`.
3. **Table header values.** `estimate build-table` now reads `primary_idle_s`, `clock_end` and `range_quantiles` from the constants block of `refs/estimate.md` instead of writing null and illustration values, and refuses a missing, duplicated or malformed block. The shipped `estimate-table.json` was regenerated with the command (only the header changed). Tests: `tests/estimate/test_estimate_table.py`.
4. **Class median printing.** The headline prints the class p50 with at most two decimals, rounded half up; a `Total:` headline is never rounded. Tests: `tests/skills/test_issue_estimate_apply.py`.
5. **Working hours, documented only.** `refs/estimate.md` now says the `Effort estimate:` hours are working time and when the launch level rule uses them. No rule changed.
6. **Refused rebuild, decision record only.** `.dev/estimation/evidence/dataset-rebuild-20261203.md` records that the refusal is the hash guard working as designed. No code changed.
7. **Five minor notes.** The stale path in two evidence files, the dated-record note in `launch-before-after.md`, the runnable reproduction command in `band-simple-medium.md`, the restored `overhead` assertion and a hermetic thin-class test in `tests/skills/test_issue_estimate_record.py`, and the corrected docstring of `src/superclaude/cli/estimate/rebuild.py` with a test.

## Owner answers of 2026-12-04

- Raise only (item 2): yes.
- Item 5, working hours: document only: yes.
- Item 6, refused rebuild: not "plan nothing". The cause (why `survey-local.json` no longer hashes to the manifest value) is a separately authorized investigation; this change only records the decision and the rebuild keeps refusing.

## Table regeneration check (output of the acceptance block of the plan, task 13)

```text
NO_OTHER_CHANGE
{"primary_idle_s":900,"clock_end":"merge","range_quantiles":["p25","p75"]}
```

## Comment for issue 721 (posted by the coordinator)

The coordinator posts the text below as a new comment on issue 721 with `gh issue comment 721 --repo <origin repository> --body-file <file holding that text>`.

Owner decision of 3 December 2026, recorded here because this issue's earlier comment (1 December 2026, after pull request 982) said the switch "waits for shadow data".

The owner decided on 3 December 2026 not to wait for shadow data. There is no earlier estimator, so the class figure has nothing to beat: the acceptance margin, the confusion cap and the minimum evaluable coverage of the proposal are not applicable, no back-test gate was built, and adoption does not wait for prospective shadow records. The same decisions set the owner values of the constants block and stand as the approval of the switch.

What shipped on that basis, in pull request 1181 (merged 4 December 2026, commit 2a73d55):
- Phase 2, the switch: the claim takes its Complexity word from the evidence-based estimate (complex for a change that spans two or more subsystems or carries the security or data-migration flag, else simple or medium by the 4 hour band on the breakdown total).
- Phase 3, adoption: the claim's Effort estimate is the median of working hours (active time at the 900 second idle threshold) of the exact class (issue type and structural word) when it reaches the floor of 3 records, else of all issue types with the same structural word when that reaches the floor, else the worker breakdown total.

Where it is written down: refs/estimate.md of the sc-issue-protocol skill (section Phases), .dev/estimation/evidence/estimator-status.md (section 3) and .dev/estimation/policy.json (the three entries marked "not applicable: no earlier estimator, owner decision 3 Dec 2026").

Claims still compute, record and report an estimate, so shadow records accumulate as claims run. Follow-ups from the review of pull request 1181 are in issue 1183.
