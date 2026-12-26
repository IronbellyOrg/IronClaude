79f678aa39ed4965ad5ce6349b6da43a04c92860 086030997b346ba06f1b1a49f7314b93960605c5
T9.AC1 met: only the four listed files differ (git diff --stat, git status), and each changed line is in a listed passage: T9.AC1@docs/swarm/command-reference.md:22-28, docs/swarm/command-reference.md:47, docs/swarm/command-reference.md:70, docs/swarm/command-reference.md:276-282, docs/swarm/user-guide.md:186-188, docs/swarm/user-guide.md:537, docs/swarm/README.md:147-148, docs/swarm/operator-runbook.md:71-72

T9.AC2 met: T9.AC2@.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md:49-66

T9.AC3 met: 118 passed, in a log written after the last document edit (read, not re-run): T9.AC3@.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t9-pass.log:1-10

T9.AC4 met: this task changed no source code since the start sha: T9.AC4@src/superclaude/cli/swarm/commands.py:1675

F1.1 sev=blocking trigger=B2 ac=scope at=docs/swarm/command-reference.md:70 anchor=src/superclaude/cli/swarm/commands.py:3105 chk=n,y,n,n family=failed-start-overbroad fix=Say "a new run (not `--resume`)" at line 70 and at lines 278-280, and that a resume that cannot build its transport exits 1 and keeps the earlier files first=A1 origin=new: The text says a run that cannot build its transport ends with a failed result file, the final state and `done.json`. `swarm run --resume` exits 1 there before writing anything, so an older `done.json` stays with its old status.

F1.2 sev=blocking trigger=B2 ac=scope at=docs/swarm/command-reference.md:280 anchor=src/superclaude/cli/swarm/commands.py:1469 chk=n,y,n,n family=failed-start-overbroad fix=Say at lines 70 and 280 that with `--detached` the launching process refuses an empty model list and writes no result file and no `done.json` first=A1 origin=new: The text says a run whose only first-check failure is an empty model list ends with those files. With `--detached`, the launching process runs the checks with an empty folder name and exits 1 with nothing written.

F1.3 sev=blocking trigger=B2 ac=scope at=docs/swarm/command-reference.md:26 anchor=src/superclaude/cli/swarm/commands.py:2248 chk=n,y,n,n family=terminal-without-outputs fix=Say "A run that reaches its workers writes the per-worker outputs, ..." first=A1 origin=new: The rewritten sentence says the run writes the per-worker outputs and `merged.md` before it marks the job `terminal`. A failed start (transport cannot be built, or empty model list) marks the job `terminal` with no per-worker output and no `merged.md`.

Read-back by the parent: F1.1, src/superclaude/cli/swarm/commands.py lines 3100 to 3105 print the resume refusal and exit 1 with nothing written, so "a run that cannot build its transport ends with a failed result" is too broad (confirmed, false claim). F1.2, lines 1462 to 1469 show the launching process of a background run printing the refusal and exiting 1 after a check with an empty folder name, so no file is written for an empty model list there (confirmed, false claim). F1.3, a failed start reaches the final state with no worker file and no merged.md, so "The run writes the per-worker outputs" before the final state is false for it (confirmed, false claim). All three have ac=scope and are attached to every criterion: verdict missing.
F1.1 resolved (review r2-1, tree dc3db5f441ef46af37651c4ce9201d7fd88266a2)
F1.2 resolved (review r2-1)
F1.3 resolved (review r2-1)
