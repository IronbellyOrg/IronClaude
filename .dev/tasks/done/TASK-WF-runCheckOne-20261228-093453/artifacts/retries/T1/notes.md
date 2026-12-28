# T1 notes
- minor F1.5: no saved record of the first failing run; the run before the code had 9 failed, 42 passed (seen in this session, not captured).
- minor F2.1: the figures test has no case with two usable rows of different times.
- T1.AC8: run in the worktree fails on stale ignored local copies (t1-make.md); the passing run is the coordinator's in a throwaway clone, relayed by message (t1-make-clone.md).
- Later review from the saved prompt (prompt-1-2.md) marked T1.AC1 and T1.AC8 unmet. AC1: no saved failing run; the original failing output is now saved in ../../t1-red.md. AC8: no make test run has exited 0; to be settled by the checks GitHub runs on the branch before FINAL and archiving.
- minor F1.3: PLAN.md (frozen) calls the flag's location a common folder; for a one-file fix it is that file.
- Settled after review-3.md: T1.AC8, the hosted checks of the branch (head 77fe0807a1) passed, 21 pass and 0 fail, saved in ../../t1-ci.md; T1.AC1, the failing run saved in ../../t1-red.md.
