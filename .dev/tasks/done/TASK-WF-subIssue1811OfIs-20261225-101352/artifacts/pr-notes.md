# Pull request notes for sub-issue 1811 (background swarm runs keep their options)

The pull request must carry these three sentences:

1. `--detached --reviewers 9` (out of range) is now refused before launch, where it was accepted and ignored.
2. The job record of a background run now holds the absolute target path.
3. A background job that is refused for a reason only it can see leaves no state file (stated limit of the source).

Saved failing and passing logs under `./artifacts/`: `t1-fail.log`, `t1-move-swarm.log`, `t1-pass.log`, `t2-fail.log`, `t2-pass.log`, `t3-fail.log`, `t3-pass.log`, `t4-fail.log`, `t4-pass.log`, `t5-pass.log`.
