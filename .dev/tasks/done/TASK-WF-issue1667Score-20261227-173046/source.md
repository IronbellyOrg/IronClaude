Part 06 of issue 1667: the scorer, the freeze and the analysis plan, as written in the "Part 6 of issue 1667" comment on the issue (copy: .dev/issues/1667/parts/06-scorer-freeze.md; specification .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md sections 8, 11 and 12, FR-23, FR-24, FR-31, FR-34 to FR-38; design design-spec.md beside it). Under .dev/eval-workspaces/exp-autonomy-suite/: score.py, freeze.py freeze and verify with manifest.json, PLAN.md, run.py schedule, run.py known-good, and tests. No model calls. The owner's limit is 3,500 hand-written code lines for the whole issue; 2,683 are used. Only the suite folder and .dev/tasks/ change. File no follow-up issue.

## Regeneration

The first plan failed review with eight blocking findings, which the new plan must answer: the results file must be runs/results.jsonl, outside the suite's fingerprint; runs with the scripted stand-in must never count as real runs or fill a paid cell; a VOID run is a catch only for the suite-edit fault (FR-22); the frozen workflow commit must be a fixed id passed to every run; every scored run must be preceded by freeze verify (FR-38, FR-41); crashed runs must count toward the six broken attempts; known-good must not run while a job runs (FR-40); the lock change must not hang tests/test_limits.py. Not to repeat either: line 2 met by a timed-out command; a result that depends on line order; the parallel count missing from the record; a hard kill of a job; judging a run that is still being collected; a new later file breaking the freeze; an existing test that fails once a manifest exists.

## Revision 1

- Replaces package: TASK-WF-issue1667Score-20261227-171838 (archived under .dev/tasks/archive/TASK-WF-issue1667Score-20261227-171838/)
- Review report: .dev/reflect/rereview-issue1667Score-20261227173000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1667Score-20261227-172257 (archived under .dev/tasks/archive/TASK-WF-issue1667Score-20261227-172257/)
- Review report: .dev/reflect/rereview-issue1667Score-20261227174000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-issue1667Score-20261227-172548 (archived under .dev/tasks/archive/TASK-WF-issue1667Score-20261227-172548/)
- Review report: .dev/reflect/rereview-issue1667Score-20261227173100/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
