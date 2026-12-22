result: not run
issue 1614 is not on this branch: src/superclaude/cli/sweep/probes.py still reads only the worker-list fields resource.worktreeId and projection.workspace.id (probes.py:653-657), and origin/integration at f7c196369 (fetched 2026-12-22T18:53Z) holds no change to that file, so the live check would still show "Scope: Runs none" for a current Orca worker row.
command that was not run: superclaude sweep run --root <this checkout> with the Orca identity variables unset, then grep for the Scope line of its report.
