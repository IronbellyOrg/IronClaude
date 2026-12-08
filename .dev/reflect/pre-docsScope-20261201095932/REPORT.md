# Reflect report (UC-1, pre-execution): issue 916 docs follow-up plan (text made stale by the move of the 12 sonnet agents)

Plan: .dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/TASK-WF-docsScope-20261201-095750.md
Spec: .dev/tasks/to-do/TASK-WF-docsScope-20261201-095750/source.md
Tier reached: 2 (3 reviewers: sonnet, haiku, opus; blind-calibrated; adversarial merge with a Round 2.5 invariant probe). coverage_degraded: parsed-sparse (0 parsed ids, 13 inferred rows; union coverage 12/13 = 0.923 after the matrix row INF-013 was corrected at Wave 5).
Status: partial (4 Blocking findings survive; the evidence validator dropped 1 uncited claim).
Merged card: adversarial/merged-card.md. Citations re-read by the evidence validator: 126 in the card and 13 matrix rows; 117 held, 0 dropped, 9 not checkable by a re-read (command outputs and run results); 1 uncited claim dropped.

## Findings that survive (graded by consequence)

- M1 Blocking (Decision): Task 4 (plan line 66) tells the executor to write a picker id, `claude-gw-tier1b`, into the developer guide, which the plan's Constraints (line 21) and the spec (`source.md:20`) forbid. The guide paragraph's existing example `claude-gw-tier3` (guide line 414) is false. No check scans `docs/`: the policy test scans only `src/superclaude/{agents,commands,skills,cli,hooks,core}` (`tests/skills/test_model_alias_policy.py:110`, `:251-266`). Fix: describe the picker-id case in words, remove the false example, and add an acceptance check that the paragraph has no `claude-gw-` string.
- M2 Blocking (Decision): Task 1's acceptance check says the command shows "12 lines with `claude-gw-tier1b`"; it prints 14 tier1b (12 moved agents plus `issue-worker-t1` and `issue-judge-t1`), 2 tier2, 2 tier2b, 2 opus, 32 inherit, and it strips file names so it cannot check the named agents. Fix: exact expected output, a separate named-agent check, counts derived (12 + 2) and recomputed after the rebase.
- M3 Blocking (Missing): Task 1 (plan line 30) replaces the spec's "state only what it enforces" (`source.md:11`) with "says only what is true" and lists today's facts as rules. The test enforces exact pins for the six workers and judges, the two opus owner exceptions and `audit-scanner`; for other agents it only enforces an allowed form. Fix: split "enforced" from "true today" and check each rule credited to the test against the test.
- M4 Blocking (Decision): the test searches of Tasks 1, 3 and 4 (plan lines 35, 58, 71) are unfiltered `grep -rln ... tests` and can return a `.json` fixture (`tests/recommend/fixtures/routing_refresh_cases.json:485`) and `.pyc` files, which pytest rejects with exit code 4 (read from pytest's source, not run). Fix: `--include='*.py'`.
- M5 Medium: the spec's "Commit locally" (`source.md:24`) has no home in the plan, and the matrix row INF-013 wrongly marked it excluded. A commit task cannot work (INV-001, INV-002: the executor archives after the last task and does not commit without `--commit-tasks`). Fix: plan text only, the Constraints say the commit is made after the executor archives the package.
- M6 Medium: Task 1's test set misses `tests/skills/test_issue_protocol.py` and other tests that read every ref by glob. M7 Medium: Task 5's note states a per-call model as fact while the inventory marks the calibrator's argument UNVERIFIED. M8 Medium: lint and format checks do not pin `ruff==0.15.20`. M9 Medium: Task 4's wording lists only an alias, `inherit` and a tier id while the test also allows any non-image gateway picker id.
- M10 to M13 Notes: matrix spans missing; Task 4 rewrites two sentences, not one; the commit's staging list is unclear; the installed `/sc:implement` has no `--commit-tasks` while the repo copy has it.

## Dropped by the evidence validator

- One uncited claim in M6 (the probe's statement that no search on file names can find `tests/skills/test_issue_worker_agents.py`): that file names `sc-issue-protocol` at lines 127, 151-155 and 237. The finding stands without it.
- Three citations held only loosely and kept: M6 `test_issue_protocol.py:31,33` (they define `REFS`; the glob calls are at :163, :174, :522, :952), M5 `managed-workspace.md:72,76`, and `sc-implement-protocol/SKILL.md:187-189` (repo copy; the installed copy has it at 181-183).

## Rejected in the debate

- The advocates' consensus remedy for the missing commit (add a commit task, graded Blocking (Missing)) was overruled by the invariant probe (INV-001, INV-002, INV-003, all HIGH) and replaced by a plain-text fix at Medium. V2's "Drift" labels and MEDIUM table were not adopted (labels are not grades).

## Open probe notes (not findings)

INV-001 to INV-003 HIGH, resolved in the merge (see `adversarial/adversarial/invariant-probe.md`, "Status after merge"). MEDIUM: INV-004 to INV-008 (folded into M1, M3, M6, M7, M8). LOW: INV-009, INV-010.

## Recommendation

Repair M1 to M4 (Wave 4R, surgical route): they change Task 1, Task 3, Task 4 and the Constraints of the plan only. Medium and Note findings are follow-up candidates: when implementing, run the broader test set of M6, carry the Task 5 qualifiers of M7, pin ruff as in M8 and report M5 (the commit is made after the executor archives the package, staging `.dev/tasks`, the edited files and `.dev/issues/916`, nothing under `.claude/` except `settings.json`).

## Addendum: Wave 4R outcome (2026-12-01)

Route: regenerate (4 Blocking, over the surgical limit of 3). The old plan `TASK-WF-docsScope-20261201-095750` moved to `.dev/tasks/archive/` marked SUPERSEDED; the new plan is `.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/` (source: the old source plus a "Revision 1" section listing M1 to M9). The re-review (`rereview-1-card.md`: one read-only reflect-reviewer pass on the whole new plan, opus, no ensemble) says PASS: M1 to M9 and the three notes RESOLVED; new findings: 1 Medium (N1), 4 Notes (N2 to N5); counts routed once more give route `none`. The first-review findings above describe the archived plan.
