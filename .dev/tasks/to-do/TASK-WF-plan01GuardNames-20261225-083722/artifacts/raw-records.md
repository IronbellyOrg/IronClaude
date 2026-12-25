# Raw records kept out of git

Owner rule of 2026-12-23, relayed by the coordinator during issue 1616, his words: "no files longer than 1000 lines kept out but only log files ir evidence, not code or planning docs. just generated artifacts".

One generated log of this held package (sub-issue 1816) is longer than 1000 lines. It was moved, unchanged, to a folder that git ignores, on 2026-12-25 when the package was first staged. Nothing else in this package was changed; the package stays held. Where a file of this package cites `./artifacts/t1-red.log`, read the file below.

| File | Lines | sha256 | Location |
|---|---|---|---|
| t1-red.log (the failing run of the Task 1 tests before any script change) | 2290 | 3a36706993d2e405e508993a417b2ab28b6b4a9ddbd9482c501ed81f75e8d34a | `.dev/eval-runs/issue-1775/plan01/t1-red.log` in the worktree `/home/coder/workspaces/worktrees/IronClaude/issue-1775` |

The worktree must be archived and the archive verified before the worktree is removed, or this log is lost.
