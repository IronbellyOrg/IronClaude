# Round 2.5 invariant probe

Run by the orchestrator, read-only, 2026-12-01.

| Invariant | Check | Result |
|---|---|---|
| The S13 row's pointers to other states are real | `grep -c "^| S<n> "` in `src/superclaude/core/WORKER-CONTRACT.md` for S3, S5, S6, S9, S12 | 1 each: ADDRESSED |
| The row's pointer to WC-10 is real | grep for a WC-10 heading | 1: ADDRESSED |
| WC-16 paragraph stays one line when a sentence is inserted (A-003, unstated by both reviewers) | Lines 305 to 307: heading 27 chars, blank, then one 1825-char paragraph line. Task 2 acceptance requires one line, Task 5 pins it | ADDRESSED by the plan |
| Worktree untouched by the review | `git status --short` shows only the two untracked paths | ADDRESSED |

No HIGH-severity UNADDRESSED invariant. `unaddressed_invariants: []`.
