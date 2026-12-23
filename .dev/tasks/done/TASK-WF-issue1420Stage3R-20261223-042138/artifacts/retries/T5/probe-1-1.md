ed858792eb752c37417b28a150a902409a4a6843

family unsupported-queue-claim (review r1-1): a sentence states something about queue delays that was not measured.
search: grep -rn 'ueue delays' /home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/t5-shard-count.md
before:
t5-shard-count.md:47: **The total wait predicted from the timing record (484) misses the goal.** If the hosted runs miss, the next step is splitting the two heavy files, `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_pre_push.py`, so that no shard is bound by one file. Queue delays when other pull requests run are not something the shard count changes.
coupled: the gap row of the constants table and the with-queue column state measured gaps only
after:
t5-shard-count.md:47: **The total wait predicted from the timing record (484) misses the goal.** If the hosted runs miss, the next step is splitting the two heavy files, `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_pre_push.py`, so that no shard is bound by one file. More shards do not remove queue delays and may add to them: each shard is one more job, so 12 shards ask for five more runners per run than 7, and the repository's limit on jobs running at once is not verified.
