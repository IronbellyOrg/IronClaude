# Source: issue 1420, stage 3 request (inline, relayed by the coordinator on 2026-12-23)

Coordinator, issue 1420: The owner answered in chat on 2026-12-23, verbatim: "everything approved except 10 - hold until 80%". Item 5 was your issue, approved as recommended. So: (1) sample rule: at least three runs before and three after, median with its spread; (2) the total wait until every required result is in is also part of the fivefold target; (3) I, the coordinator, approve 'keep' rows of the ledger (all 191 are approved now, approver COORD-IronClaude, 2026-12-23); only the owner approves a row that drops, merges, moves or reduces a test; (4) no test moves to a later lane without the owner's own yes for that test. PR 1653 is merged (546ade69b). Please merge origin/integration, record these four rules where the plan expects them, and plan the next stage (/sc:workflow, checked plan) that gets from about 328 s to under 223 s without dropping a test, for example more shards or splitting the slowest file, plus the ten strategy trials. List the exact hosted-run commands I must start for the after-side measurement; I start them. Show me the reviewed plan; I approve it.

## Facts gathered by this session before planning (measured, with their sources in ./artifacts/timing-evidence.md)

- The branch was brought up to origin/integration at 28d5ec0c9 by a fast-forward (the launch guard refuses a merge; the old branch head was already contained in integration, so no history changed).
- The longest shard is slow because one pytest worker runs alone for most of it, not because the shard holds too many files.
- The total wait today is about 418 to 586 s; the baseline total wait median is 1,166 s.

## Revision 1: findings of the first review, to be fixed

The first plan failed its review (`.dev/reflect/pre-TASK-WF-issue1420Stage3-20261223-034103-20261223034541/REPORT.md`). The new plan must fix the blocking findings:

- M-01: the before-side runs as written (old workflow on the new tests) fail their own tests, and fresh before runs would move the goal. Take the before side from the six saved runs of the stage 2 package, and compare test records against run 51151346015 with a file of expected differences.
- M-02: the later-lane and no-duplicate-swarm trials had no working mechanism. Their patches change only their trial test list; no lane, ledger or workflow change until the owner says yes per test.
- M-03: `tests/ci_support/test_selection_check.py` asserts the pending note on the real ledger; update it with the ledger.
- M-04: nothing is committed during implementation, so each trial patch holds only its own files and the clean check covers only those files.
- M-05: every trial dispatch names strategy, arm and manifest.
- M-06: a removal row needs an approver that shows the owner approved it, not merely any text.

The new plan must not repeat these smaller findings:

- M-07: a pass rule that compares the margin with the raw before-side spread can never pass.
- M-08: a matrix patch in the trial workflow breaks its one-job test; the production split is strategy S-02's change.
- M-09: hand-over paths must hold after the package moves to done, and the checkout must be named.
- M-10: the hand-over starts with pushed branch, pull request, green run and the fixed review-panel test.
- M-11: two test fixtures use the approver text "an owner".

## Revision 2

- Replaces package: TASK-WF-issue1420Stage3R-20261223-040531 (archived under .dev/tasks/archive/TASK-WF-issue1420Stage3R-20261223-040531/)
- Review report: .dev/reflect/pre-TASK-WF-issue1420Stage3R-20261223-040531-20261223040759/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
