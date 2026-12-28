f9ae9e196adfee6b0f452b7f5476837ecc2798c3 007749a1b34e8972b0db0a60144762dfbab3bc32
F1.1 resolved
F1.2 resolved
F2.1 resolved
T2.AC1 met tests/worktree_cleanup/test_archive.py:3222
T2.AC2 met tests/worktree_cleanup/test_archive.py:3274
T2.AC3 met tests/worktree_cleanup/test_removal.py:1112 scripts/worktree_cleanup.py:5969
T2.AC4 met tests/worktree_cleanup/test_removal.py:1106
T2.AC5 met tests/worktree_cleanup/test_rules.py:1234
T2.AC6 met scripts/worktree_cleanup.py:4963
T2.AC7 met .dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-test-3.md:2
T2.AC8 unmet .dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-result.md:3 (F3.1)
F3.1 sev=blocking trigger=B1 ac=T2.AC8 at=.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-result.md:3 anchor="Every git behaviour the design uses is quoted from `./artifacts/t1-git-behaviour.md` in the task result." chk=y,n,n,n family=evidence-quotes fix=Add the C06 sentence from t1-git-behaviour.md line 12 to the task result, and replace the reworded C21 bullet with the recorded sentence from line 708 covers="Every git behaviour the design uses is quoted" first=A1 origin=late: The script decides that `.dev` is a submodule by looking for the `160000 commit` entry in the parent's committed file list (scripts/worktree_cleanup.py:1821). That behaviour is recorded as C06 but is not quoted anywhere in the task result.
