persona: qa
model_class: haiku
model: claude-gw-tier2
reviewer: 2

## Deviations

| id | task | claim | evidence | grade |
|---|---|---|---|---|
| QA-01 | 5, 8 | The patch is taken against `HEAD`, so a separately staged version of a file is not saved, yet the restore resets both index and working files, so a staged version can be discarded without being archived. | plan Task 5 (patch against `HEAD`) and Task 8 (restore of both index and working files); source.md:11 requires saving uncommitted edits and refusing any loss | Blocking (safety) |
| QA-02 | 2 | The process check would allow removal when a process's working folder is unreadable merely because its command line omits the worktree path, which does not establish that the process is outside it. | plan Task 2; source.md:11 ("outside the worktree"); scripts/worktree_cleanup.py:2570-2583 | Blocking (decision) |
| QA-03 | 6, 7 | Accepting symlinks while keeping the existing secret-content check makes archiving follow a link and read outside the worktree, contrary to the plan's own "never followed" boundary; a dangling link cannot pass the scanner. | plan Task 6 (stores the link and never follows it) and Task 7 (keeps the secret check); scripts/worktree_cleanup.py:1971-1975, :1958-1963, :1992-1996 | Blocking (safety) |
| QA-04 | 10 | Preparing replacement text and announcing a follow-up does not deliver the required retirement of the outside repository's old tool and update of its README. | source.md:23; plan Task 10 | Blocking (missing) |
| QA-05 | 4, 8 | No task adds the new pipeline test cases named by the source; keeping existing pipeline tests green is treated as new coverage. | source.md:20; plan Task 4 and Task 8 (pipeline tests listed only as dependents) | Blocking (missing) |
| QA-06 | 8 | The full-run command-log check forbids every `rm` argument while the same task keeps `orca worktree rm`, so that acceptance check fails on the planned Orca removal path. | plan Constraints (no command may contain `rm`) and Task 8; scripts/worktree_cleanup.py:2603-2609 | Blocking (decision) |

## Coverage check

All unconditional feature requirements have matrix rows. Overstated satisfaction: INF-002 (staged version not preserved), INF-005 (Task 2 broadens "outside" to "arguments do not name it"), INF-007 (partial, required deliverable missing), INF-009 (no new pipeline case assigned). INF-010 remains conditional. The conditional artifact-update span at source.md:21 is inactive under the person-only branch (note).

## Reviewer confidence

0.94 (self-reported).

reviewer_model_self_report: GPT-5.5
