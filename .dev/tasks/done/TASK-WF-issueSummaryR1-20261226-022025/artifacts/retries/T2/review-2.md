1b76e56ff9ec5c63d6e7dde71f152de2cf17479a a95bc787fc73432f49de14396533e0e048352ed1
F1.1 resolved
F1.2 resolved

T2.AC1: met. docs/designs/worktree-write-boundary.md:36, docs/designs/worktree-write-boundary.md:38, docs/designs/worktree-write-boundary.md:62 (25 rows: the 22 files in the scripts folder and 3 from other folders, each with a reason)
T2.AC2: met. T2.AC2@.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t2-registered-hooks.log:2, T2.AC2@.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t2-registered-hooks.log:25, src/superclaude/hooks/hooks.json:8 (all 24 command entries are listed and each has a row)
T2.AC3: unmet [F2.1]. docs/designs/worktree-write-boundary.md:52, src/superclaude/hooks/scripts/launch-level-guard.sh:922
T2.AC4: met. T2.AC4@.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t2-hooks-exist.log:2, T2.AC4@.dev/tasks/to-do/TASK-WF-issueSummaryR1-20261226-022025/artifacts/t2-hooks-exist.log:27
T2.AC5: met. docs/designs/worktree-write-boundary.md:38, src/superclaude/hooks/hooks.json:86, src/superclaude/hooks/hooks.json:146, src/superclaude/hooks/hooks.json:236, .claude/settings.json:5, src/superclaude/agents/issue-estimator.md:9, src/superclaude/hooks/scripts/freshness-file-changed.sh:6, src/superclaude/hooks/scripts/launch-level-pre-push.sh:4, src/superclaude/hooks/scripts/run-ledger-record.sh:19
T2.AC6: met. docs/designs/worktree-write-boundary.md:125, docs/designs/worktree-write-boundary.md:167, CLAUDE.md:143, CLAUDE.md:148, CLAUDE.md:152, CLAUDE.md:154
T2.AC7: met. docs/designs/worktree-write-boundary.md:106, docs/designs/worktree-write-boundary.md:138, docs/designs/worktree-write-boundary.md:139, src/superclaude/hooks/scripts/launch-job-identity.sh:501
T2.AC8: met. T2.AC8@docs/designs/worktree-write-boundary.md:22 (the search for the retired tool's name prints 0)
T2.AC9: met. T2.AC9@docs/designs/worktree-write-boundary.md:1, T2.AC9@docs/memory/reflect/deviation-patterns-issue-322.md:1 (git status shows only the delivery file, docs/memory/ and .dev/)

F2.1 sev=blocking trigger=B2 ac=T2.AC3 at=docs/designs/worktree-write-boundary.md:52 anchor=src/superclaude/hooks/scripts/launch-level-guard.sh:922 chk=n,y,n,n family=hook-description fix=In the list of control paths, replace "the launch-level state" with "the whole state folder under .claude, which holds the launch-level state", and "the Git push hook" with "the Git hooks folder and the push hook's files" first=A1 origin=late: The row understates what the guard refuses. The match at line 922 is built from `.claude` and `state` only (lines 20 and 21), so a governed session's Edit, Write or NotebookEdit is refused anywhere under `.claude/state`, not just under the launch-level folder. Line 931 likewise matches the whole `.git/hooks` folder. A reader would think the other state folders there are writable by a governed session.
F2.2 sev=note trigger=none ac=scope at=docs/designs/worktree-write-boundary.md:62 anchor=docs/designs/worktree-write-boundary.md:62 chk=n,n,n,n family=forward-reference fix=No change needed if Task 3 lands; check that its new section cites the helper's lines first=A1 origin=late: The row says "the allowlist section gives the lines", but the file has no such section yet. Task 3 of the plan adds it and requires the helper's lines there, so I treat this as a planned forward reference, like the references to the closing questions, and not as a false claim.
F1.1 resolved
F1.2 resolved
F2.1 resolved
