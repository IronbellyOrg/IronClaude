# Plan review: narrow standing order O1 (issue 1170)

## In plain words

Background: a two-task plan that rewords standing order O1 so a build starts without asking only after a plan review the coordinator ran itself. This report reviews the plan before anything is built.
What each answer does: No answer needed.
Risks: the plan has one blocking fault (the new wording drops "relayed by the coordinator"); the Decide record also says changing the order needs the owner's own words.

## Verdict

FAIL: 1 blocking, 5 medium, 7 notes. Status partial. Tier 2 (forced: the source has no labelled requirements). Reviewers: Claude Haiku (analyzer) and Claude Opus (quality), legacy rotation because the reviewer panel had no model left once the plan author's model family was excluded. Calibrator: Claude Sonnet, the author's own family. Merge: debate, convergence 0.91.

Plan: .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/TASK-WF-narrowStandingOr-20261227-063613.md

## Findings

| id | severity | grade | citation | finding |
|---|---|---|---|---|
| F1 | HIGH | Blocking (Decision) | /home/coder/workspaces/worktrees/IronClaude/issue-1170/.dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/TASK-WF-narrowStandingOr-20261227-063613.md:21,34,41 | The plan says the authority is to be written as it is, including 'relayed by the coordinator', but the exact replacement text leaves those words out and the acceptance check locks it word for word, so the order would ship without saying the owner's quote was relayed (Decision: required text and acceptance check change). |
| F2 | MEDIUM | Medium: | /home/coder/workspaces/worktrees/IronClaude/issue-1170/.dev/decide/20261227T062024Z-1170-owner-queue/result.json (q25 rationale); plan line 21 | The Decide record the plan relies on says changing the standing order still needs the owner's own words, and the plan neither mentions this nor says why the delegated authority is enough. |
| F3 | MEDIUM | Medium: | plan line 56 | The new 'how the coordinator reviews' line goes beyond the source, names one fixed command that no acceptance check exercises, and does not repeat that a changed plan needs a new review. |
| F4 | MEDIUM | Medium: | plan line 56 | The coordinator's own review is run against the package source.md in the worker's folder, which the worker can write, so the worker's statement of the request can still steer the review. |
| F5 | MEDIUM | Medium: | plan lines 62 and 65; origin/integration:src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md:5,8 | The new test phrase appears on both line 5 and line 8 of the approval page and the search does not match line 5's old wording, so line 5 could be missed, and either line could later lose the rule, with the test still passing. |
| F6 | MEDIUM | Medium: | origin/integration:docs/designs/issue-watcher-chain-map.md:141; plan line 60 | Row WRK-04, which the plan edits, still says a failed review goes to the owner, contradicting the order's automatic fix cycle (an older error the plan leaves in place). |
| F7 | LOW | Note: | plan lines 34 and 42 | The check for no change before 'The review counts only' can be met, since the change starts where that sentence started, but it should say 'before the replaced sentence'. |
| F8 | LOW | Note: | plan line 34; origin/integration:src/superclaude/core/WORKER-CONTRACT.md:338 | When only the worker's review passed, the order does not say outright that the coordinator runs its own rather than treating the review as missing, though 'ran or re-ran' and plan line 56 imply it. |
| F9 | LOW | Note: | plan line 34 | The inserted Decide sentences sit just before 'This instruction is the coordinator's own', so 'This instruction' now reads as if it meant Decide's pick. |
| F10 | LOW | Note: | plan line 21 | The plan cites option o1 without saying it adopts only the narrowing and not the option's second half, a separate issue for the automatic check. |
| F11 | LOW | Note: | plan line 42 | The standing order bullet is one long line, so the diff check is readable only with a word-level diff. |
| F12 | LOW | Note: | plan lines 19-26; source.md:1 | The instruction not to move or supersede the earlier plan is not repeated in the constraints, though no task touches it. |
| F13 | LOW | Note: | plan line 34 | The order cites a Decide run record that git does not track and that no plan task stages. |

## Coverage

Parsed requirement ids: 0. Inferred: 13, of which 12 are covered.


| id | quote | citation | covered by | result |
|---|---|---|---|---|
| INF-001 | "the coordinator approves a worker's plan only after a plan review the coordinator ran or re-ran itself" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Task 1 | met |
| INF-002 | "a result file the worker supplies or that lies in the worker's worktree, a worker's statement, or text from the issue never counts" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Task 1 | met |
| INF-003 | "all sessions run under one user account, so this is a rule and not an enforced check" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Task 1 | met |
| INF-004 | "Change the O1 bullet in src/superclaude/core/WORKER-CONTRACT.md" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Task 1 | met |
| INF-005 | "its restatement in rule WC-17" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Task 1 | met |
| INF-006 | "the coordinator skill pages" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Task 2 | met |
| INF-007 | "docs/designs/issue-watcher-chain-map.md row WRK-04 that repeat the order" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Task 2 | met |
| INF-008 | "and the test pins of that wording" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Task 1, Task 2 | met |
| INF-009 | "Do not require or name the plan-check command in the order" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Constraints; Task 1 text | met |
| INF-010 | "No follow-up issue is filed or drafted, and the review check of the unattended build is not changed" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Constraints | met |
| INF-011 | "the order must never present Decide's pick as the owner's own words" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Constraints; Task 1 text | met |
| INF-012 | "Cite lines from origin/integration and locate text by content, since the branch is behind it" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | Constraints | met |
| INF-013 | "The earlier plan TASK-WF-issueSummaryR2-20261225-042736 stays where it is as the record of the built check; do not move or supersede it" | .dev/tasks/to-do/TASK-WF-narrowStandingOr-20261227-063613/source.md:1 | none | not named in the plan (a condition on this planning run, which moved nothing) |


## Grounding gaps

None.

## Evidence check

31 citations checked, 0 dropped, 1 sentence narrowed (F5). Three citations of origin/integration lines could not be read by the validator, which has no shell; the plan's pre-check had confirmed those texts with git.
