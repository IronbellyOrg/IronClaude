# Summary: #823 [FEATURE] Issue watcher W15: Update the owner runbook to the unified design after the live test

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/823
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex, so it hands off to `/sc:design`; three owner decisions are open and the work waits on the live test (U5, U9, U11)

## What the issue asks for

Rewrite the owner runbook `docs/designs/issue-watcher-setup.md` so it describes the unified design as it actually runs, with the real captured steps, after the live test is finished. The rewrite must settle the contradiction between the manual gate in sections 14.1 and 14.2 and the automatic path in section 17, and a merged PR must be named in the live-test record. The issue is still needed. The accuracy check found two stale statements: the contradiction is now at section 14.2 line 838, not line 753, and step U2 now has a PASS. U5, U9 and U11 still wait for the Orca restart, and three owner decisions are open.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `docs/designs/issue-watcher-setup.md` | The runbook to rewrite; sections 8.5, 14.1, 14.2, 16 and 17 matter most. |
| `docs/designs/issue-watcher-live-test.md` | The live-test record; partial, with U5, U9 and U11 not run. |
| `src/superclaude/cli/issue_watch/first_run.py` | The automatic first-run check that sets `enabled` to true. |
| `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` | The 2026-11-18 owner decision on automatic switch-on (lines 106 and 107). |
| `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` | The plan: line 69 (PR E unbuilt) and line 569 (PR E gated on the design amendment). |
| `.dev/brainstorms/20261120-pr686-unify/DECISIONS.md` | The decision record. |
| Issues #717, #774, #818, #819 | Umbrella, overlapping docs refresh, and the two live-test feeders. |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/823/analysis/analyze-issue-watcher-setup.md`

## Review findings for this regeneration

A review of the first plan (package `TASK-WF-issueSummary-20261203-222116`, review report `.dev/reflect/pre-TASK-WF-issueSummary-20261203-222116-20261203223100/REPORT.md`, full text `.dev/reflect/pre-TASK-WF-issueSummary-20261203-222116-20261203223100/adversarial/merged-verdict.md`) found four blocking defects. The new plan must fix each of them.

- Gate defect (M-1). The first plan opened its live-test gate on "a result line for each of U5, U9 and U11". The record already holds `U5: NOT RUN`, `U9: NOT RUN` and `U11: NOT RUN` at `docs/designs/issue-watcher-live-test.md` lines 112 to 114, so the gate was already met. The new plan opens the gate only on a line for each of the three steps whose result is something other than NOT RUN, or on the owner's go to proceed with a step still NOT RUN, written in the owner's own words with its date and where it was given.
- Overlapping check (M-2). The first plan checked the whole runbook for the sentence "`enabled` stays `false` until the live test has passed" in the task that rewrites sections 0 and 17, while the same sentence at runbook line 760 (section 14.1) belongs to the later task that settles 14.1 and 14.2, so the early check could not pass. The new plan puts each check in the task that owns the text.
- False premise (M-3). The first plan said three lines of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` name the runbook only by path and left them unchanged. Lines 1077, 1743 and 1991 cite runbook line numbers (`:5`, `:202`, `:282`, `:384`), the file is a living document that must be updated when behaviour changes (lines 62 and 88 to 95), and line 1077 quotes the manual-gate sentence the rewrite removes. The new plan updates those three lines to cite section numbers and checks them.
- Wrong pull request (M-4). The first plan took the pull request number for the record from any pull request found for the branch. The plan-stage run opens a pull request from this branch that carries only the plan, so the number could name a pull request that never changed the runbook. The new plan accepts only a pull request whose changed files include `docs/designs/issue-watcher-setup.md`, and says "carries", not "merged": the executor never merges, and whether the pull request merged is checked by the coordinator at closeout.

## Findings the new plan must not repeat

These findings also counted toward the route and the new plan must not repeat them.

- Task order (M-5). The task that names the pull request ended blocked when no pull request existed yet and sat before the pin test; the follow-up fallback had no task.
- Option (b) (M-6). Option (b) of decision 2 named no rule, no location for the record, and the scope list omitted `first_run.py` and `tests/issue_watch/test_first_run.py`.
- SPEC gate (M-7). The plan did not list the gate of `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` line 569 on the design amendment; its binding force is unverified.
- Unsourced bullet (M-8). A task required "every captured step to switch a repository on and off", but the live-test record holds retry steps and permission-mode rows only.
- Command count (M-9). Runbook section 1.4 (line 59) says `--help` lists five commands; `src/superclaude/cli/issue_watch/cli.py` has six, including `run-all`.
- Dependencies (M-10). The task that settles 14.1 and 14.2 checked section 16 but did not depend on the task that rewrites section 16 and did not name it.
- Stop rule (M-11). Nothing stopped the run when issue 774 still claims the 14.1 and 17 lines.
- Unnamed line (M-12). Runbook line 797 ("`enabled` changes to `true` only in section 8.6") was in no edit list.
- Order under option (b) (M-13). The task that rewrites section 0 ran before the task that builds the option (b) check.
- Two result lines (M-14). No rule said which line to copy when a NOT RUN line stays and a newer result line is added, or what to do with the "Still NOT RUN" summary line 134.
- Owner go not recorded (M-15). The owner's go that opens the gate was recorded nowhere an implementing session can read.
- Half rewrite (M-16). A run that ends blocked at the live-test task could be mistaken for a finished run.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261203-231929 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-231929/)
- Review report: .dev/reflect/pre-TASK-WF-issueSummary-20261203-231929-20261203232217/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
