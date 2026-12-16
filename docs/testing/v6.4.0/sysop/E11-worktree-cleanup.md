# Sysop E2E Test Guide: worktree cleanup, `/sc:worktrees` (v6.4.0, tag f06c16c61)

Anchor: v6.4.0 (tag f06c16c61, `superclaude --version` prints `SuperClaude, version 6.4.0`)

**Carried forward unchanged.** This guide is verified unchanged at v6.4.0. Run the guide at `docs/testing/master-51f0c9a1/sysop/E11-worktree-cleanup.md` as written, but use `scripts/worktree_cleanup.py` of your checkout of v6.4.0 (tag f06c16c61), not of commit 51f0c9a1 as that guide's line 28 says, and record the build as v6.4.0 (not 51f0c9a1) when you fill in its result line.

Why it still holds: `scripts/worktree_cleanup.py`, `src/superclaude/commands/worktrees.md`, `src/superclaude/commands/coordinator.md` and `branch-landed.sh` have no diff between 51f0c9a1 and v6.4.0, and `/sc:worktrees` is still on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:24`). No step in the old guide asserts a version string or a count. Only its title, its "version metadata 6.1.0" line and its final "Build 51f0c9a1" line are historic; read them as the build the steps were first run on.

Not re-checked at v6.4.0: the exit-69 failure path and the `prune-<stamp>` files (the script is unchanged); Part B of the old guide needs GitHub (`UNVERIFIED (not run: needs GitHub access)`).
