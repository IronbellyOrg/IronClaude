f9ae9e196adfee6b0f452b7f5476837ecc2798c3 80a7a00dc79381685df5e3573a1644e05023af03
T2.AC1 met `tests/worktree_cleanup/test_archive.py:3222` `tests/worktree_cleanup/test_archive.py:3241` `tests/worktree_cleanup/test_archive.py:3253` `tests/worktree_cleanup/test_archive.py:3265` `tests/worktree_cleanup/test_rules.py:1183` `tests/worktree_cleanup/test_shadow_rule.py:170`
T2.AC2 met `tests/worktree_cleanup/test_archive.py:3274`
T2.AC3 met `tests/worktree_cleanup/test_removal.py:1111`
T2.AC4 met `scripts/worktree_cleanup.py:2868` `tests/worktree_cleanup/test_removal.py:1106` `tests/worktree_cleanup/test_removal.py:1159`
T2.AC5 met `scripts/worktree_cleanup.py:6752` `tests/worktree_cleanup/test_rules.py:1234`
T2.AC6 met `scripts/worktree_cleanup.py:4961`
T2.AC7 met `T2.AC7@tests/worktree_cleanup/test_removal.py:1106`
T2.AC8 unmet `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-result.md:3` F1.1
F1.1 sev=blocking trigger=B1 ac=T2.AC8 at=.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-result.md:3 anchor="Every git behaviour the design uses is quoted from `./artifacts/t1-git-behaviour.md` in the task result." chk=y,n,n,n family=evidence-quotes fix=Add the quotes for C09, C12 and O3 to the task result first=A1 origin=new: The design relies on behaviour the result never quotes (git clean cannot reach into a submodule; the main repository cannot list files inside .dev; orca worktree rm succeeds once the .dev git folder is gone).
F1.2 sev=blocking trigger=B4 ac=scope at=tests/worktree_cleanup/test_rules.py:1227 anchor="add exactly the shapes this task needs, limited to the `.dev` folder and (G1) that worktree's own `modules/.dev`, with a refusal test for each" chk=n,n,n,y family=refusal-tests fix=Add one near-miss refusal case for each new allowed command shape that has none first=A1 origin=new: No refusal case for the diff forms without .dev, the log, diff-index or cat-file shapes on modules/.dev, bundle verify or list-heads, or the results-folder log and hash-object forms inside .dev.
