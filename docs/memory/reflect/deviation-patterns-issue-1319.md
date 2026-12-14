# Reflect deviation patterns — issue-1319

## pre-TASK-WF-designSpec-20261213-055531 (UC-1, issue #1319 workflow Wave 4R plan, 2026-12-13)
- Recurring pattern: an acceptance check in one task cannot pass where it stands because an existing test pins a file that a later task changes (plugin twin byte equality, agent body-hash pins, a wording test that needs a later task's text). Check every "existing tests pass" bullet against the tests that pin the edited file, and against the task order.
- Recurring pattern: a plan task copies a spec sentence that contradicts its own acceptance (a new log line against "byte-identical to today"). Read the code the task changes before trusting a pair of sentences copied from the spec.
- New pattern: a plan that narrows a generic spec phrase to a literal format name (here `findings-v1`) can break on the default engine's output (`findings-v2`, no anchors, or no block at all at Tier 1); open one recorded report from each engine before accepting a parser task.
- New pattern: the invariant probe found the two highest-impact defects (agent body-hash pins with an owner gate; Tier 1 reports with no findings block) that neither reviewer card found; keep Round 2.5 on for plans that edit many test-pinned files.
- Process note: messaging a running agent is blocked in a launch-level session, so a findings-block re-ask runs as a fresh reviewer-class agent given the card path. The evidence validator passed with zero drops and three overreaching claims; reword those rather than drop the finding.

## pre-TASK-WF-designSpecRegen1-20261213-071027 (UC-1, issue #1319 regenerated plan, 2026-12-13)
- Recurring pattern: acceptance bullets that name a result a later task writes (a notes file written in the last task, CLI tests wired in a later task) came back after the regeneration; a plan rule that forbids it was not enough, so check every bullet of every task against the Depends-on graph before the review.
- New pattern: a substring test filter (`-k "... or package"`) selects tests the plan itself makes red later; list tests by name or node id in acceptance bullets.
- New pattern: a normative companion file and the spec's final notes disagreed on one protocol line (line 83 of the remediation ref); put one precedence sentence in the task.
- Process note: the invariant probe produced one refuted claim (task 7 row comments); the evidence validator dropped it. Keep the validator's full re-read on.
