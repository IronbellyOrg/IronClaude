## What was tried

Part 3 of the v5.0.0 impact validation (#354) measured one codegraph first-index build at a time. A session-start hook builds an index for every new git checkout (every clone and every worktree) that has no `.codegraph/codegraph.db`. The hook has no lock and no limit on how many builds run at once. Several agent worktrees opened together in one workspace run several builds together. Nobody has measured that.

**William's single-build results (2026-11-17, #354 comment https://github.com/IronbellyOrg/IronClaude/issues/354#issuecomment-6955365431).** Fresh shallow clones, sequential, codegraph 1.6.2. Limits: peak memory at most 1,048,576 KiB, index at most 140 KiB per indexed file.

| Project | Init time | Peak memory (KiB) | Indexed files | KiB per file | Result |
|---|---:|---:|---:|---:|---|
| PrivateProjectA | 15.551 s | 1,472,456 | 1,063 | 62.81 | FAIL: memory |
| PrivateProjectB | 1.019 s | 484,332 | 37 | 43.57 | PASS |
| EndlessRunnerSampleGame | 2.820 s | 460,776 | 101 | 57.90 | PASS |

**Claude's quick check (2026-11-18, not a full measurement).** IronClaude master (`3f3b34a2`, 33,697 tracked files) copied once per build, on a shared Coder workspace with about 23 GiB of memory available. One run per level, not repeated. The run was stopped on Clay's instruction before 5 and 10 builds.

| Builds at the same time | Per-build peak (KiB) | Sum of peaks | Available-memory drop | Wall time |
|---:|---|---:|---:|---:|
| 1 | 3,720,212 | 3,720,212 KiB (3.5 GiB) | 3,326,192 KiB | 44 s |
| 3 | 3,693,536; 3,768,368; 3,718,280 | 11,180,184 KiB (10.7 GiB) | 11,298,544 KiB | 63 s |

The one-build IronClaude index had 3,430 indexed files, 46,776 nodes, a 160 MB database. Peak memory appears to grow with the number of indexed files. A single IronClaude build peaks at 3.5 times the limit that PrivateProjectA failed.

Each person has their own Coder workspace, so memory from different people does not add up. Only concurrent worktrees in one workspace do. The hook and its documented cost: `src/superclaude/hooks/scripts/codegraph-session-start.sh`; `docs/user-guide/codegraph.md` lines 23 to 30 ("about 70 KB of disk per indexed file and up to about 1 GB of memory during the first init"). The off switch is `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0`.

## Relevant files and links

- Parent: #354 (runbook row RB8, "codegraph auto-index hook cost"). William's single-build comment is linked above.
- Hook script: `src/superclaude/hooks/scripts/codegraph-session-start.sh`. Docs: `docs/user-guide/codegraph.md`, `CHANGELOG.md` line 332.
- Method used for the single builds: `docs/testing/v5.0.0/impact-validation/william.md` lines 88 to 104.
- Claude's quick-check script and raw results are in `/tmp/cgtest/` on the coordinator workspace (`run.py`, `results.json`, `out.log`). They are temporary.

## Done when

1. On one workspace, for N = 1, 3, 5 and 10 fresh shallow clones of the same repository started at the same moment, the comment on this issue reports each build's peak memory, each build's wall time, the sum of the peaks, and the lowest available memory (`MemAvailable` in `/proc/meminfo`, sampled every second or faster).
2. The same is done for PrivateProjectA and for the IronClaude repository itself.
3. Any build that failed, was killed, or made the machine slow is reported, with the workspace's total memory.
4. The result is posted as one comment on this issue and linked on #354.
5. No product code is changed.

## Who it is for

William (GitHub `swill-ib`).

How to run it:
- Use the same method as Part 3 (`git clone --no-local --depth 1`, then `codegraph init --yes <clone>`, peak memory from `resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss` taken after the build exits, `codegraph status` after init has exited).
- Stop raising N if available memory falls below about 4 GiB, and say so in the report.
- Run it in a fresh test workspace, not your everyday one, as in the Part 3 setup.
- Clay's decision: the 2,000-token overage and the `init-lite --dry-run` exit code are accepted and need no work from this issue.

