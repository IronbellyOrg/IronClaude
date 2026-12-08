```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.75
citations_total: 31
citations_revalidated: 31
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: null
```

# Reflection report (UC-1): issue 950 shrunk-scope plan

Spec: .dev/tasks/to-do/TASK-WF-issue950ShrunkSc-20261203-082753/source.md (R-1 to R-6). Plan: .dev/tasks/to-do/TASK-WF-issue950ShrunkSc-20261203-082753/TASK-WF-issue950ShrunkSc-20261203-082753.md (4 phases, 7 tasks).

**Verdict: FAIL.** 3 Blocking (WSG-01 Decision, WSG-02 Decision, WSG-03 Safety), 1 Medium (WSG-04), 5 Note (WSG-05 to WSG-09). Full register with evidence: adversarial/merged-output.md. The evidence validator re-read all 31 distinct citations: none dropped.

Why Tier 2: S_domains 3 (code, tests, docs) triggers tier rule 4. Coverage is parsed: R-1 to R-6 all matched, coverage_pct 1.0, no inferred rows. Reviewers: haiku (analyzer), opus (qa); executor class sonnet excluded; calibrators sonnet (check card 0.71, reviewer cards 0.75 and 0.78).

**Weakness of this review:** the debate was degraded. The two advocate agents never returned, so the debate orchestrator wrote both rounds, the fault-finder pass and the merge itself (adversarial/return-contract.yaml: status partial, fallback_mode true). The findings were still checked by Reading the files and by the independent evidence validator, but they did not survive a real two-sided debate.

## Blocking findings

- WSG-01 (Decision): Task 1 replaces the 5-minute A2 and A3 steps with the one-minute check; the owner asked to add a check after every reply. A worker busy at minute 1 that goes idle without acking gets no typed copy, only the 15-minute report. Fix: add the one-minute read and nudge as a new step and keep A2 and A3 at 5 minutes; change the acceptance lines that say the old 5-minute wording is gone (plan lines 33 and 34, which also holds the grep for "at 5 minutes"), and Task 2 pins the new step instead of rewriting the old pin.
- WSG-02 (Decision): Task 4's smoke check cannot show identity yes or no_row, because the row is only extended in Task 5 and the hook hides stderr (script line 15). Fix: move the smoke check and its record into Task 5's acceptance (validator note: the claim is valid as "not observable from the script's own output"; other tracing routes exist but are not what the plan prescribes).
- WSG-03 (Safety): plain timeout sends only TERM; an orca that ignores it runs until Claude Code kills the hook at 5 s, losing the log row and breaking "exits 0 on every path". Fix: call timeout with -k and keep t plus k inside the remaining budget (for example k 0.5, t min(2.5, 3.5 - elapsed)), map exit 137 as well as 124 to orca_timeout, and add a fake orca that ignores TERM to Task 5's and Task 6's checks; the fake's expected orca_exit is then 137 (validator note), not 124.

## Medium and Note findings (recorded, not repaired)

WSG-04 Task 3 counts pending or assigned as open on sight (only completed and failed exist today; the dispatched citation is true). WSG-05 order and id shape claims lack a citation (checked: worker-list help says newest first; 768 of 768 ids match). WSG-06 Task 2 points at pins near lines 4734 and 4820 that are not A2/A3 text. WSG-07 Task 7 should depend on Task 2. WSG-08 the new row key identity_reason and the version bump go in the pull request note. WSG-09 the "pin fails" check is by reading.

## Inferred-claim audit

- citations_inferred: 1
- Inferred-fraction: 1 / 31 = 0.03
