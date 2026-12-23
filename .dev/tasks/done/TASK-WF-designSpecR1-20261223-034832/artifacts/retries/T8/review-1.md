8b1807a99e64ff8a2a1ad670a56be21149029df4 tree=71ab32c33077985c9a328f9bbcd0f4856d9d8b54

The reviewer numbered this finding F8.1; review ids are per attempt, so the parent renumbered it F1.1.

T8.AC1: met. `tests/skills/test_worker_contract.py:8396-8410`, `src/superclaude/core/WORKER-CONTRACT.md:73`, `src/superclaude/core/WORKER-CONTRACT.md:475`
T8.AC2: met. `src/superclaude/cli/issue_pipeline/handoff.py:223`, `src/superclaude/cli/issue_pipeline/handoff.py:231`, `src/superclaude/cli/issue_pipeline/handoff.py:478`, `tests/issue_pipeline/test_handoff.py:496-514`, `tests/issue_pipeline/test_handoff_cli.py:216-218`
T8.AC3: met by reading only. `tests/skills/test_worker_contract.py:246-249`, `src/superclaude/core/WORKER-CONTRACT.md:73`, `tests/skills/test_issue_handoff_agreement.py:47-55`
T8.AC4: met. `src/superclaude/core/WORKER-CONTRACT.md:73`

F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/core/WORKER-CONTRACT.md:475 anchor="clears the record only after the archive verifies" chk=n,n,n,y family=local-only-lifts-retire-block fix=Allow `/sc:worktrees retire --apply` only while the record reads `verified` (so `local-only` blocks too), or forbid a worker's `local-only` line from replacing an absent, `pending` or `failed` record; add that phrase to the wording test. covers="A pending or failed backup blocks retire" first=A1 origin=new: A worker never runs the archive, so it normally reports `local-only` (line 73). The coordinator records that line when the worker finishes, but only `pending` and `failed` block retire. This removes the block that an absent value (meaning `pending`) gave, before any archive has verified. It also lets a later worker's `local-only` line replace a `failed` record. The retire command still saves and checks the files before removing anything (`src/superclaude/commands/worktrees.md:15`), so I found no data loss.

F1.1 resolved
