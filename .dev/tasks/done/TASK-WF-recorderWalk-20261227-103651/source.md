Issue 1666: the rest of part 02 (deliverables 3, 4 and 5).

Coordinator order (2026-12-27, task task_53f0114084dc): "Issue 1666: part 02 is merged (PR 1985). Start the next part of your part split. Plan it first and send the plan for approval before building. Work in this worktree on a new branch from origin/integration. File no follow-up issues. No local full test run: the hosted checks are the full gate. If your guard refuses a push, commit locally and send me the id. Never stage .claude or .dev/issues. Report with worker_done when the part's PR is open, green and reviewed."

Which part this is: pull request 1985 delivered only part 02's exploration and its recorder pass rule. The part file says "Parts 03 to 09 start only after its PASS", so the next part of the split is the rest of part 02, not part 03.

The part: .dev/issues/1666/parts/02-recorder-check.md. Its remaining deliverables, verbatim:

Deliverable 3. An eligibility check that walks finished packages newest first and accepts a package only if every session has a running total that is up to date and never goes down, every task record line matches a tool call, and no count error or missing helper file is found. The check never looks at the size of the gap. The first 12 accepted packages are fixed; their session files are copied to a private folder outside git, and no package is swapped afterwards. Fewer than 12: stop and report.

Deliverable 4. The freeze: hashes of the plan, all six pass rules, the reader and scorer copies, and the 12 packages' session files, written before the first scored row.

Deliverable 5. The verdict file for the recorder, listing all 12 packages, every session, every number and every rejected package with its reason.

Acceptance checks of the part, verbatim: "The verdict is PASS only if all sessions of all 12 packages are within the frozen rule; a counter of zero needs exactly zero." "Removing one reply from a test file makes the check fail." "The hashes written at the freeze still match after the run." "Scoring refuses to run when a frozen file changed, and refuses a second freeze after a scored row." "A failed recorder is never fixed and rescored on the same 12 packages; a redo uses 12 packages not used before."

Tests written first, verbatim: "A stale total, a falling total, an unmatched record line, a count error and a missing helper file are each rejected by the eligibility check." "Fewer than 12 eligible packages stops the run." "A gap of exactly 1% passes and a gap just over fails." (now 3%) "A changed frozen file is refused."

Frozen already (pull request 1985): the recorder rule and its code, listed with hashes in .dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/freeze.md.

Saved session files are private: keep no message text or command text, copy no session file into the repository, keep generated logs over 1000 lines out of git.

## Regenerated from TASK-WF-recorderWalk-20261227-103500

Review: .dev/reflect/pre-recorderWalk-20261227103200/REPORT.md. Fix its blocking findings F1 to F4; do not repeat the faults of M1 to M5.

## Revision 1

- Replaces package: TASK-WF-recorderWalk-20261227-103600 (archived under .dev/tasks/archive/TASK-WF-recorderWalk-20261227-103600/)
- Review report: .dev/reflect/rereview-recorderWalk-20261227103500/card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-recorderWalk-20261227-103544 (archived under .dev/tasks/archive/TASK-WF-recorderWalk-20261227-103544/)
- Review report: .dev/reflect/rereview-recorderWalk-20261227103500/card.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
