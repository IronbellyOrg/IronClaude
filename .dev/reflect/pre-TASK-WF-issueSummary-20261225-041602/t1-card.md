# Tier 1 reflection card (pre-execution)

- mode: pre
- spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md`
- tasklist: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md`
- this plan replaces `TASK-WF-issueSummary-20261225-033515`, which failed its review with 10 blocking findings (spec lines 75-100 list them as M1 to M13)
- codegraph run state: index_state=fresh checked_at=2026-12-25T03:35:48Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1442 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1442

## Coverage / acceptance section

- Parsed requirement ids in the spec: 19 (`REQ-1442001` to `REQ-1442019`, source.md lines 54-72). All 19 appear on a `Covers:` line of a task (exact match). coverage_pct = 1.0000.
- Inferred rows (Pass 2): 18. Four come from the summary text (lines 20 and 28), thirteen from the review findings the spec carries (lines 81-90 and 94-96), one from the limits paragraph (line 100). Eight match by the containment rule; ten do not reach 0.6. coverage_pct_union = 27/37 = 0.7297. S_dev_density = 10/37 = 0.270.
- Reading the tasks against the ten string-rule misses [INFERRED]: INF-001 (own repository as a submodule) is Tasks 15 and 16; INF-002 (pack, search, remove after a check) is Tasks 3 and 4; INF-004 (fix and test before the move) is Tasks 7 to 12 with `Depends on` lines before Task 15; INF-008 (scratch test that can fail, who records the layout answer) is Task 12; INF-009 (committed-copy read) is Task 9; INF-010 (hook test on a staged file) is Task 5; INF-011 (name the pinning tests) is Task 14; INF-014 (restore needs the write flag) is Task 4; INF-015 (index and instructions on conversion) is Task 15; INF-018 (observe, do not assume) is Task 7 and the Constraints line on tool behaviour. None looks like a content gap on a first read; reviewers should check each.
- INF-013 (local files and open branches at the move) matched Task 8 by the string rule; by content it is Task 15's preflight.

Candidate findings on acceptance checks (first pass, not yet graded):

- C1. The plan never names "the archive folder". Task 3 writes archives "beside an index", Task 5 re-includes "the archive folder" in `.gitignore` and excludes it from the large-file hook, and Task 5's checks use `<archive folder>/<period>.zip`. The existing by-hand archives are in `.dev/tasks/done-archive/`. The path decides the ignore rule and the hook exclusion, so two executors could write different rules.
- C2. Task 12 mounts "a local bare repository standing in for the `.dev` repository" in a scratch clone. A clone of this repository already tracks about 57,000 files under `.dev/`; the task does not say that the scratch clone first stops tracking them, nor that the bare repository holds the current `.dev` content. Task 12 and Task 13 then run tests that need files under `.dev/` "with the submodule mounted" and require them to pass.
- C3. Task 12's pass condition "no worktree was removed while its `.dev` state was one of those two" cannot fail on the scratch copy, because the script keeps every scratch worktree as "not our repo" (the task says so itself). The other pass conditions (the listing states, what the three checks saw) can fail. The removal path rests on Task 8's fixture tests only.
- C4. Task 4's timing check fails when the large read takes more than ten times the small one; the spec says "about the same time" and gives no number. Timing tests of this kind can be unstable on a busy machine.

## Root-cause / deviation section

- D1. Tasks 7, 8, 10 and 11 carry no `Covers:` line. They come from the Risks line of the spec (line 20) and from findings M1 to M4, M12 and M13; the spec has no criterion id for them. Stated here so it is not read as invented scope.
- D2. Tasks 9, 10 and 11 each say `Depends on: Task 8`. Nothing in them uses Task 8's output; what they use is `./artifacts/t7-git-behaviour.md` from Task 7. The order still works because Task 8 depends on Task 7.
- D3. Phase 3 repairs the four checks the spec's Risks line names (worktree removal, plan gate, Evidence guard, sweep). No task searches product code for other git reads of paths under `.dev/` in the main repository. Two were found in this pass: `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:1283-1291` (the staging plan matches `.dev/tasks/<state>/<package>` paths of the HEAD tree) and `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:438-444` (`git ls-files .dev/issues/<N>`). Task 13 does this search for tests only. What these two do with a submodule at `.dev` was not run. [INFERRED]
- D4. The recommended staging rule ("records are staged inside the `.dev` repository and the coordinator moves the pointer") together with Task 8 (unpushed `.dev` commits keep the worktree) means every worker's `.dev` commits must be pushed to the `.dev` repository before its worktree can be removed. Constraints line 27 gives every push other than the worker's own feature branch to the coordinator. No task says which branch of the `.dev` repository a worker commits to, who pushes it, or how many open pull requests avoid conflicting on the pointer. Task 15's guide is asked to describe "how records are staged under the new rule" after the fact. [INFERRED]
- D5. Every phase after Phase 1 starts at a stop-and-ask point, and the hard limits are in Constraints. Three answers from Decide are recorded and labelled "not owner decisions"; four are still with the owner. The layout answer is asked again after the worktree test (Task 12), which answers M4's second half.
- D6. Statements about the code checked in this pass against the files: `scripts/worktree_cleanup.py` 122, 427, 1644-1645, 1702, 2377-2378, 2413-2426, 2511-2512, 2568-2590, 4376, 4406-4414, 5198-5204; `remediate.py` 1787, 1847-1873, 1895-1929, 2211, 2222, 2233-2234; `evidence/cli.py` 74-90, 454; `probes.py` 109-117, 1664-1685; `vcs_evidence.py` 17, 62, 65-66; `tests/unit/test_shadow_results_rules.py` 11-24; `tests/worktree_cleanup/test_rules.py` 90; `.gitignore` 93-94, 150, 259-267; `.pre-commit-config.yaml` 30-31. All say what the plan says they say. Not opened: `tests/skills/test_implement_unattended.py` beyond line 548 and `tests/skills/test_worker_contract.py` beyond line 3820.

## Structural / risk section

- S1. Task 8 is the largest task: one state read with six values, a save step, a rule change, a removal change and tests in four files. It depends on behaviour Task 7 has not yet observed, and says to halt when the record lacks a behaviour it needs.
- S2. Task 7 needs an owner go for submodules in throwaway repositories. This reads the hard limit ("adds a submodule") strictly.
- S3. Task 15 has three separate owner goes, a preflight for local files and open branches, and the executor never creates the repository or pushes. History is not rewritten.
- S4. Task 6 changes tracked `.dev` content only after a quoted go.
- S5. Six tool behaviours the first review could only assume are now cases of Task 7 or the hook run of Task 5 (spec line 100).

## Structural signals

- S_scope: 16 tasks. S_domains: 4 (code, tests, docs, config). S_dev_density: 0.270 by the string rule.
- best_practice_grade (self-assessed, before calibration): 4 of 5.
