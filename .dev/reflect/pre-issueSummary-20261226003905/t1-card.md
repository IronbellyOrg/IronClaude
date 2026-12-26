# Tier 1 reflection card (pre-execution, UC-1)

- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/source.md` (85 lines)
- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md` (209 lines, 9 tasks, 4 phases)
- Grounding: native Read and Grep on the worktree; codegraph index fresh but markdown is not indexed.

## Coverage and acceptance

- Parsed requirements: 8 (REQ-1418001 to REQ-1418008, source.md:77-84). Every one is named on a `Covers:` line: 001 by Task 2; 002 by Tasks 3, 4, 5; 003 by Tasks 5, 6; 004 by Task 7; 005 by Task 8; 006 by Task 9; 007 by Tasks 1, 9; 008 by Tasks 2, 5, 9. `coverage_pct` = 1.0.
- Inferred requirements (Pass 2): 5 rows, four sentences of source.md:43 and the keep-unchanged cell of source.md:61. Containment match at 0.6: INF-001 Task 2 (0.750), INF-002 Task 3 (0.733), INF-005 Task 7 (0.833); INF-003 (0.529) and INF-004 (0.583) are below the threshold, so they count as unmatched. `coverage_pct_union` = 11/13 = 0.8462; `S_dev_density` = 2/13 = 0.1538.
- [INFERRED] INF-003 (skills warn, other instructions refer to the rule) is delivered in substance by Tasks 5, 6, 7, 8 and 9, and INF-004 (one small test) by Task 1; the mechanical rule misses them because the plan words them differently.

## Root cause and deviation candidates

- C1 (acceptance check wording). Task 2's second acceptance bullet (plan line 71) excuses only "`agreement_errors` findings about files that Tasks 3 to 8 change", and Task 1 (plan line 46) calls its failing run "the recorded failure on the instructions as they stand before Tasks 2 to 8". Task 9 (plan lines 195-198) also adds two of the sixteen pointers (`src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md`, both in the pointer list at plan line 43). Read strictly, the Task 2 check cannot pass until Task 9 is done.
- C2 (trim drops listed states). Task 2 (plan line 67) shortens "Any other state (PR closed unmerged, no PR, several worktrees, a worktree missing from `orca worktree list`, anything unknown): stop and ask." (guide line 415) to "Any other state: stop and ask." The rule stays; the five named states go. The plan's own constraint says "without dropping a rule".
- C3 (word counts in the plan are estimates). The draft sentence at plan line 65 is called 34 words and the parenthetical 17; a count by whitespace gives about 31 and 16. The section is at 499 of 500 today; the result stays under the cap either way, and Task 2 measures it with the test.
- C4 (no-issue form with a digit-run login). The guide rule tells a login with a run of 2 to 4 digits to leave the login out. Task 1 (plan line 41) rejects `no-login-words`, so a person with such a login has no valid no-issue name. The coordinator's decision (2A) does not cover this case.

## Structure and risk

- Order: Task 1 writes the failing test first; Tasks 3 to 8 depend only on Task 2; Task 9 depends on Tasks 3 to 8 and is the only task whose run of the agreement file must pass completely.
- Pinned text checked on disk: `_KEY_PHRASES` (tests/core/test_how_we_work_worktree_policy.py:149-183) holds none of the sentences Task 2 removes; "stop and ask" stays once. The backticked example check (line 229-233) matches only examples that hold `/issue-` and no angle bracket, so the new exception names are not fed to `branch_errors`. `tests/core/test_claude_md_worktree_rule.py:51-64` pins eight phrases inside the worktree section; lines 128 and 132 of `CLAUDE.md` are outside that section.
- No test, script or workflow file pins `feature/*`, `feature/your-feature`, `feature/login` or `feature/auth` in the files Task 3, 5 and 6 edit (Grep over `tests/`, `scripts/`, `src/superclaude/cli/`, `.github/`); `feature/x` appears in tests only as fixture data.
- Not checked by this card: whether `WORKER-CONTRACT.md`, the pr-submit `SKILL.md` or the release skills have a size cap or a pinned-line test that an added sentence breaks; whether the rendered launch prompt has a part that every level and stage renders (Task 7 assumes one).

## Recommendations

- Reword plan lines 46 and 71 to say "Tasks 3 to 9" (file: the plan; check: the Task 2 acceptance bullet then matches the pointer list of plan line 43).
- Keep the five named states of guide line 415 unless the word cap cannot hold them, or record in the plan that dropping them is intended (file: the plan, Task 2).
- State in Task 1 what a login with a digit run uses for work with no issue, or record that the case is left out on purpose.
