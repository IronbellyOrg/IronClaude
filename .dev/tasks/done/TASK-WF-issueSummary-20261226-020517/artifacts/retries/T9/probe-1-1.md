58e2054a7168a7a0e579c3f12c9767f1d8c9efa6
family: worker-no-branch-claim
defect form: a sentence says a worker creates no branch, while the contract elsewhere has the issue's agent start a round on a new branch.
command: grep -n -F -e 'no worktree and no branch' -e 'creates no worktree' src/superclaude/core/WORKER-CONTRACT.md src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md tests/skills/test_worker_contract.py tests/skills/test_coordinator_protocol.py
before:
src/superclaude/core/WORKER-CONTRACT.md:314: ... The coordinator creates the child; a worker still creates no worktree and no branch (WC-13).
src/superclaude/core/WORKER-CONTRACT.md:460: ... Such a claim creates no worktree and writes no worktree record ... (text present before this task, about a claim, not about a worker's rights)
tests/skills/test_worker_contract.py:2335:        "a worker still creates no worktree and no branch (WC-13)",
coupled sites: tests/skills/test_worker_contract.py:2335 (the test string that pins the sentence) and the comment on line 2327 of the same test; `refs/start-worker.md` and `tests/skills/test_coordinator_protocol.py` hold no such claim.
after:
src/superclaude/core/WORKER-CONTRACT.md:314:- A child worktree keeps the name Orca generates. That generated name is an 
src/superclaude/core/WORKER-CONTRACT.md:460:- **Adopt from sources that exist after a `--pipeline none` claim.** Such a 
tests/skills/test_worker_contract.py:2327:    # Issue 1418: a child keeps its generated name; a worker still creates no 
tests/skills/test_worker_contract.py:2335:        "a worker still creates no worktree (WC-13)",
