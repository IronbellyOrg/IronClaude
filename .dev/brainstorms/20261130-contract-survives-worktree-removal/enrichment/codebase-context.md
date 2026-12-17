# Codebase context (quality_tier: primary, Augment search plus WORKER-CONTRACT.md grep)

- `src/superclaude/core/WORKER-CONTRACT.md`: WC-4 (the contract and its hand-off), WC-5 (worker closes with `worker_done --report-path`, commits only report paths, never pushes), WC-13 (no Orca fan-out), section 4 (coordinator opens the contract, admits it, merges the child branch, then `orca worktree rm`; never removes a worktree with an unread report).
- `src/superclaude/core/HOW-WE-WORK.md` near line 365: lessons before removal; `/sc:worktrees` saves lessons to an evidence repo before removal, a person runs it.
- `src/superclaude/cli/sweep/probes.py`: `_read_contracts` reads candidates inside allowed roots only; `_outside_reason` labels a removed worktree.
- Worker contract examples are plain files under the worker's report directory; some flows commit them (`.dev/tasks/done/.../return-contract.yaml`).
