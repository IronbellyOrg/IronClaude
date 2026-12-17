67aa45518877e471192437beb0e74787e76a15f7
family instructed-text-drift
defect form: text added to a deliverable differs from the verbatim text the task instruction supplied (an extra clause, added backticks)
command: grep -nF 'post-baseline reads:' .dev/issues/761/gap-coverage-761.draft.md .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt
before:
.dev/issues/761/gap-coverage-761.draft.md:10:post-baseline reads: IronClaude origin/integration at `02076ed80ce47ac078d15bfacec47827b6722953` (fetched 2026-11-30T21:15Z and again 2026-11-30T22:42Z, the tip did not move; 40 commits after `44e877319`; read with 
.dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md:5:change | T1 | git fetch origin (tip 02076ed80ce47ac078d15bfacec47827b6722953, 40 commits after 44e877319, unchanged since 2026-11-30T21:15Z) | added the line `post-baseline re
coupled sites: the T1 line of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/draft-hashes.txt (its header section hash depends on the line text) and the T1 record of .dev/tasks/to-do/TASK-WF-revisionRequest2-20261130-223045/artifacts/change-feed.md (it quotes the line's start)
after:
10:post-baseline reads: IronClaude origin/integration at 02076ed80ce47ac078d15bfacec47827b6722953 (fetched 2026-11-30T21:15Z, 40 commits after 44e877319; read with git show and git grep; line numbers elsewhere in this document stay at 44e877319)
