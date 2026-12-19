# Step 3 qualitative scoring, pass 1 (variant 1 first, then variant 2)

Plan = /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-072839/TASK-WF-design-20261201-072839.md

Spot-checks done against files: plan lines 21, 27-29, 39-43, 68, 98, 102, 111, 140, 150, 155, 161, 165 (match both cards); launch-prompt.md lines 27, 39-42 (match); orca_worktree.py 877-889 and 892-914 (match); test_issue_protocol.py LAUNCH_BLOCKS 295-309 with "full" at 298 (matches V2 N1: the "below line 309" range is off, so V1's "resolved" for N8 is wrong on that range); tests that read sc-issue-protocol or launch-prompt.md exist outside the six files (test_issue_worker_agents.py, test_model_alias_policy.py, tests/commands/test_issue_command.py, tests/hooks/test_launch_level_observations.py), as V2 M3 says.

## Variant 1 (variant-1-original.md, haiku, 0 findings, PASS)

| dimension.criterion | verdict | evidence (one line) |
|---|---|---|
| completeness.1 | 1 | Lists F1-F5, N1, N3-N12 with plan line cites and a numeric walk of Tasks 1-11 (card lines 19-42); the 48-unit count (6+12+18+8+4) is arithmetically right. |
| completeness.2 | 1 | Cites the round-50 and numeric-string-with-space cases (N5) and the per-task failing-test walk (card line 42). |
| completeness.3 | 1 | "Every dependency names a lower-numbered task" (card line 44) matches plan Depends-on lines. |
| completeness.4 | 0 | Only "Verdict: PASS" and counts; no pass condition or grade meaning is stated. |
| completeness.5 | 1 | "Static pre-execution review. No commands were run ... baseline unverified" (card line 51). |
| correctness.1 | 1 | Spot-checked plan :39-43, :98, :131, orca_worktree.py:877-889 and 892-914: all match. |
| correctness.2 | 0 | Calls N1/N10 "resolved" and says Task 9 "completes the command-line tests", but no task writes the T10 command-line refusal case (plan :98, :140), so the claim is not true. |
| correctness.3 | 1 | Grades, F/N ids and task names are used the same way throughout. |
| correctness.4 | 1 | Zero findings agrees with the 0/0/0 counts and the 0 deviations. |
| correctness.5 | 1 | Each "resolved" item has a plan line cite; the zero-defect conclusion rests on the walk at card line 42. |
| structure.1 | 1 | Findings, earlier findings, checked list, adherence, verdict, calibration. |
| structure.2 | 1 | Consistent H2 sections with bullet lists. |
| structure.3 | 1 | Findings, earlier findings and coverage notes are in separate sections. |
| structure.4 | 1 | F/N ids and plan :line cross-references throughout. |
| structure.5 | 1 | The card has the table header, earlier findings, checked list, verdict, confidence and counts. |
| clarity.1 | 1 | Plain statements; each earlier finding is marked resolved or refuted. |
| clarity.2 | 1 | Line cites on each item (plan :98, launch-prompt.md:42). |
| clarity.3 | 1 | Each section has a stated purpose. |
| clarity.4 | 0 | The T-ids, "eighth anchor" and "adherence taxonomy" are not defined, and there is no path key. |
| clarity.5 | 0 | No fix or decision point, because there are no findings. |
| risk.1 | 0 | No risks with likelihood or impact are raised. |
| risk.2 | 0 | No mitigations, because there are no defects. |
| risk.3 | 1 | The walk of which tests fail at each task (card line 42) covers failure modes of running the plan in order. |
| risk.4 | 1 | Checks test_worker_contract.py keys 3465-3496 and the brief and closeout tests. |
| risk.5 | 0 | No way to detect a risk after the fix. |
| invariant.1 | 1 | Notes the round-50 and numeric-string-with-space boundary cases that Task 6 adds (card line 29). |
| invariant.2 | 1 | The cross-task state walk across Tasks 1-9 (card line 42). |
| invariant.3 | 0 | Finds no guard gap; it misses the T10 refusal gap and the T13 level ambiguity. |
| invariant.4 | 0 | Misses the off-by-one in the plan's line-shift range (plan :28 says "below 309"; the shift starts at 299) and calls N8 resolved. |
| invariant.5 | 1 | The walk covers combined effects of Tasks 7, 8 and 9 (renderer not selecting the block, round tests passing). |

Subtotals V1: completeness 4/5, correctness 4/5, structure 5/5, clarity 3/5, risk 2/5, invariant 3/5. **Total V1 = 21/30.**

## Variant 2 (variant-2-original.md, opus, 4 Medium + 5 Note, PASS)

| dimension.criterion | verdict | evidence (one line) |
|---|---|---|
| completeness.1 | 1 | Decides F1-F5, N1, N3-N12 with plan lines (card lines 25-33) and a fresh walk of Tasks 1-11 yielding M1-M4 and N1-N5. |
| completeness.2 | 1 | M1 lists the refusal cases (round 2 with no prior, round 1 with a prior, a repeated prior); M3 raises a baseline test id that disappears. |
| completeness.3 | 1 | Task-order walk at card line 40; M1 traces the Task 6 to Task 8 to Task 9 dependency. |
| completeness.4 | 1 | "No Blocking finding stands" (card line 7) plus the Verdict, counts and confidence. |
| completeness.5 | 1 | "Not checked, because I run nothing: whether the baseline files and `make lint` are green" (card line 45). |
| correctness.1 | 1 | Spot-checked LP:42, LP:27, TIP:298-299, ORCA:892-914, PLAN:98, :161, :165: all match; the four outside test files in M3 exist. |
| correctness.2 | 1 | M2 is true (the worktree block at LP:27 holds git commit, git push, /sc:pr-submit). M4 is true (plan :161 asks for an issue number for an item that has none). |
| correctness.3 | 1 | The path key defines PLAN, SPEC, LP, ORCA, TIP, TOW and TWC and uses them consistently. |
| correctness.4 | 1 | The counts (4 Medium and 5 Notes) match the table, and the PASS verdict agrees with 0 Blocking. |
| correctness.5 | 1 | Every row cites file:line for the claim, and the consequence column is tied to those cites. |
| structure.1 | 1 | Result, path key, findings, earlier findings, checked list, verdict, counts, calibration. |
| structure.2 | 1 | Consistent headings and a table of fixed columns. |
| structure.3 | 1 | New findings, earlier findings and checked items are kept apart. |
| structure.4 | 1 | M/N ids and PLAN/SPEC/LP line cross-references. |
| structure.5 | 1 | Table columns id, grade, claim, evidence, consequence, plus earlier findings, checked list, verdict, confidence and counts. |
| clarity.1 | 1 | Each claim states its trigger and what breaks. |
| clarity.2 | 1 | Names the exact tests (test_pr4, T13) and files, with line cites. |
| clarity.3 | 1 | Each section has a stated purpose. |
| clarity.4 | 1 | The path key defines every abbreviation on first use. |
| clarity.5 | 1 | M1-M4 each end with "Fix:" and the exact replacement wording. |
| risk.1 | 0 | Four Medium findings with impact are given, but likelihood is only implied ("I found no actual break"), never stated per finding. |
| risk.2 | 1 | Each Medium finding has a concrete fix. |
| risk.3 | 1 | Covers an executor who reads a check strictly and stalls under plan :29 (M1, M2, M4). |
| risk.4 | 1 | M3 names test_issue_worker_agents.py, test_model_alias_policy.py, test_issue_command.py and test_launch_level_observations.py. |
| risk.5 | 1 | M3 adds `uv run pytest tests/skills tests/commands tests/hooks -q` and a rule that every baseline id be present. |
| invariant.1 | 1 | M1 spells out the prior-list boundaries (round 2 with no prior, round 1 with a prior, repeated prior); the block count is checked as 13 to 14. |
| invariant.2 | 1 | M1 shows state across Tasks 6, 8 and 9, and N3 shows the Task 7 rename condition that can never hold. |
| invariant.3 | 1 | M1 (no test behind Task 9's refusal check), M2 (T13 cannot pass at level worktree), M4 (unmeetable bullet) are all guard-condition gaps. |
| invariant.4 | 1 | N1: the line-shift range "below 309" should start at 299 (checked against TIP:298-299). |
| invariant.5 | 1 | M3 combines Task 7's possible rename with the Task 10 baseline check, so a vanished test id passes unnoticed. |

Subtotals V2: completeness 5/5, correctness 5/5, structure 5/5, clarity 5/5, risk 4/5, invariant 5/5. **Total V2 = 29/30.**

## Edge-case floor check (invariant dimension must reach at least 1 of 5)

- V1: 3/5. Passes the floor, eligible as base.
- V2: 5/5. Passes the floor, eligible as base.
