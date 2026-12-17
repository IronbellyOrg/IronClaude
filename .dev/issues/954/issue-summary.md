# Summary: #954 [FEATURE] Keep each worker's return contract before its worktree is removed (superclaude contract keep)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/954
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex (new CLI group, trust validation across sweep modules, coordinator protocol change), so it hands off to `/sc:design`; the issue does state acceptance criteria.

## What the issue asks for

`superclaude sweep run` can only call a worker finished when it reads that worker's `return-contract.yaml`, and the worktree holding it is later removed. The issue asks for a new `superclaude contract keep` command that the coordinator runs at admit to copy the contract (with a receipt) into `.dev/run-contracts/<dispatch id>/` in the Coordinator checkout, a `--check` gate that must pass before `orca worktree rm`, and a read-only sweep fallback that reads the kept copy by dispatch id after strict trust checks. Orca's outcome alone must never finish a row. The accuracy check found the issue still current.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/main.py | Register the new `contract` group (none exists). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/ (new `contract.py`, assumed) | Writer, receipt and `--check`. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py | `_read_contracts` skips absent candidates; `WORKTREE_GONE_REASON` exists at line 2001 but only for out-of-root paths. Fallback goes here. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/models.py, classify.py, report.py | Carry dispatch identity, enforce failed/blocked/conflict rules, show kept-copy source. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md | Add keep-at-admit and the pre-removal gate (removal rule at line 292). |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/.gitignore | No `.dev/run-contracts/` rule yet. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/ and tests/cli/ | Extend sweep tests; add `tests/cli/test_contract_keep.py` (proposed). |
| Orca (worker-list, worktree rm, Run binding) | Source of dispatch id and run id; Run binding risk (#755, #786). |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
