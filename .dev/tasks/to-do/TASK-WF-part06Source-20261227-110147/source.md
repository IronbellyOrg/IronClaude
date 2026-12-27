# Build part 06 of the experiment of issue 1670: hidden checks and hidden judge

## In plain words

Background: issue 1670 is an experiment that compares two versions of the third attempt of a past `/sc:implement` task. Parts 01 to 05 (merged; part 05 is pull request 1984) built the case set, the counters, the scorer, the runner, the two sides, the in-run review and the one repair. This part builds what decides "accepted" without either side seeing how.
What each answer does: Approve: the plan is carried out with `/sc:implement`. Not approved: nothing is built.
Risks: the hidden checks run test code from old cases and code written by a model, on this machine. A check copied from the historical solution could reward copying history. A judge that cannot tell good from bad makes every result meaningless.

## Source of the requirement

The part file `.dev/issues/1670/sub-issues/06-hidden-checks-and-judge.md` (read it in full: "What it delivers", "Rules", "Acceptance checks" and "Tests that must fail first" are the requirement). Specification: `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` section 5.4, section 10 "Hidden judge trial", requirements FR-5, FR-13, FR-14, FR-20, NFR-3. Design: `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` sections 4 to 7.

## One requirement carried from review comment 5064163628 on pull request 1960

The runner asks the stop test (`score.reachable`) after each judged pair and starts no further side when PASS is out of reach. It has its own test, seen to fail first. Part 08 checks it again.

## Rules that bind the plan

1. Constraint, word for word (coordinator, 2026-12-27): "no real run of the executor or fixer seat before a sandbox exists or the owner says so in their own words". The plan carries this sentence in its Constraints. `run.py run` stays refused; `UNCONFINED_SEATS_ALLOWED` is not changed.
2. The paid judge trial (acceptance check 4) starts only on the coordinator's word, after the code and the check packs are built and recorded. It uses the judge seat only (`qwen4-max`, no tools that write or run), and needs neither the executor nor the fixer seat.
3. Test code from a snapshot and files written by a model are untrusted. Every command that runs them gets an environment without credentials, no network, and a copy of the files in a folder outside this checkout; when the machine cannot take the network away, the command refuses instead of running.
4. Code lines: the `.py` files directly in the experiment folder (tests not counted, `wc -l`) stay at or under 2,450. Count today: 2,089. Room 361. Part 07 is estimated at 80, so this part aims at 200 and never passes 280. The plan carries a line budget and reports the count at its end.
5. Experiment only: nothing outside `.dev/eval-workspaces/exp-subtract-first/` and `.dev/tasks/` changes; no installed command, skill, agent or hook changes; tests only in throwaway repositories; no GLM 5.4; no large model in two seats.
6. Regression gate before the one change record: the experiment tests (`uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`), `make lint`, `make verify-sync`, `uv run pytest tests/cli/test_verify_sync_hooks.py -q`. No local full `make test`: the hosted checks are the full gate.
7. No follow-up issues. What is left over goes on a list of known notes.

## Size

The part file says about 8 hours, with the 14 check packs the largest piece; if they do not fit, the packs of the 12 scored cases become a second piece. The plan orders the code and tests first, then the two pilot packs, then the 12 scored packs.

## Revision 1: blocking findings of the first plan review to fix

The first review of the plan (two reviewers, both FAIL, `.dev/reflect/pre-part06Source-20261227103107/`) found these. The new plan must close each.

1. Historical test files find the code from their own location, so they cannot run from a separate checks mount.
2. On the `start` and `failed` snapshots a missing test file or a missing name of the task's own change is normal and must not reject the case.
3. A side's code can forge a pass (a shadow module on the import path, an early exit with code 0).
4. Links written by a model can pull files of this machine into a copy or the judge's prompt.
5. The judge must not see the old run's own records (ledger, reviews, retry files).
6. The judge function of the runner does not receive the random code.
7. A side that already ended "not accepted" must not be judged again.
8. A judge outage must not become "not accepted".
9. Replacing a case must not erase the judge's misses.
10. The container needs a user who can read the copy.

Also counted: the image needs a build step and a name; a timed-out container must be removed; the stop test must be asked before each scored side; the judge needs turn and time limits in PLAN.md; a replacement needs its archive saved and the recorded no-change counts updated; the names rule must ignore names the tests define themselves; the change shown to the judge is data, not instructions; the existing list of prompts in the tests must gain the judge prompt.

## Revision 2

- Replaces package: TASK-WF-part06Source-20261227-103600 (archived under .dev/tasks/archive/TASK-WF-part06Source-20261227-103600/)
- Review report: .dev/reflect/pre-part06Source-20261227103107/review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-part06Source-20261227-104031 (archived under .dev/tasks/archive/TASK-WF-part06Source-20261227-104031/)
- Review report: .dev/reflect/pre-part06Source-20261227103107/review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 4

- Replaces package: TASK-WF-part06Source-20261227-104424 (archived under .dev/tasks/archive/TASK-WF-part06Source-20261227-104424/)
- Review report: .dev/reflect/pre-part06Source-20261227103107/review-final.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-part06Source-20261227-104643 (archived under .dev/tasks/archive/TASK-WF-part06Source-20261227-104643/)
- Review report: .dev/reflect/pre-part06Source-20261227103107/review-coordinator.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 6

- Replaces package: TASK-WF-part06Source-20261227-105411 (archived under .dev/tasks/archive/TASK-WF-part06Source-20261227-105411/)
- Review report: .dev/reflect/pre-part06Source-20261227103107/review-6.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
