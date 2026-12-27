Explore recorder gaps: part 02 of issue 1666, deliverables 1 and 2 only.

Part file: .dev/issues/1666/parts/02-recorder-check.md.

Coordinator order (2026-12-27): "Decide result for issue 1666 part 02 (in your worktree, .dev/decide/20261227T062024Z-1666-owner-queue/result.json): explore first. Compare three sessions outside the 12, name the cause of each gap, then send me one proposed rule with the gap per token kind, before any freeze. Plan it first."

Decide condition (same result file, rationale): the new rule should follow from named causes, not be loosened to fit the gap. Sessions outside the 12 keep the test set unseen.

From the part file:

Deliverable 1. Exploration on at least three sessions that are not among the 12: compare the recorder and the client's running total, and name the cause of each gap. One of these sessions is resumed once to check that the running total carries over (one small paid call, started only on the coordinator's word).

Deliverable 2. One question before the freeze: "The issue says the sum per task must be within 1% of the session total. May the check be made per kind of token (new input, cached read, cache write, output), which is stricter, and if exploration shows 1% cannot be met, what should the rule be?" A second point to confirm at the same time: the plan and all pass rules are frozen now, and each saving's own cases and scorer are frozen before that saving's first scored call.

Background: a first look at real sessions showed the recorder's sum below the client's running total by 2.1% and by about 12% for cached reads, cause unknown.

The independent total is the running counter the client saves in the session file. Each session is checked on its own.

Out of scope: the eligibility walk, choosing the 12 packages, the freeze, the verdict, parts 03 to 10, and any pass rule taking effect.

Privacy: saved session files are private; keep no message text or command text; no session file is copied into the repository; generated logs or evidence over 1000 lines stay out of the repository.

## Revision 1

- Replaces package: TASK-WF-exploreRecorderG-20261227-063132 (archived under .dev/tasks/archive/TASK-WF-exploreRecorderG-20261227-063132/)
- Review report: .dev/reflect/pre-exploreRecorderG-20261227063245/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-exploreRecorderG-20261227-063457 (archived under .dev/tasks/archive/TASK-WF-exploreRecorderG-20261227-063457/)
- Review report: .dev/reflect/coord-exploreRecorderG-20261227065400/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-exploreRecorderG-20261227-065430 (archived under .dev/tasks/archive/TASK-WF-exploreRecorderG-20261227-065430/)
- Review report: .dev/reflect/rereview3-exploreRecorderG-20261227070100/card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
