f9ae9e196adfee6b0f452b7f5476837ecc2798c3 095870cdff93ea7dd8e77a85bbd37958e2a1523b
F1.1 resolved
F1.2 resolved
T2.AC1 met tests/worktree_cleanup/test_archive.py:3222
T2.AC2 met tests/worktree_cleanup/test_archive.py:3274
T2.AC3 unmet scripts/worktree_cleanup.py:1913 (F2.1)
T2.AC4 met tests/worktree_cleanup/test_removal.py:1159
T2.AC5 met tests/worktree_cleanup/test_rules.py:1234
T2.AC6 met scripts/worktree_cleanup.py:4961
T2.AC7 met .dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-test-1.md:8
T2.AC8 met .dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-result.md:8
F2.1 sev=blocking trigger=B1 ac=T2.AC3 at=scripts/worktree_cleanup.py:6036 anchor="A worktree whose `.dev` is pushed but at another commit than recorded is not kept for a changed file, and is removed without a force flag (test)." chk=y,n,y,n family=staged-pointer fix=When the main repository's index holds a staged `.dev` change (git add .dev, not committed), either keep the worktree with a `.dev` reason before anything is deleted, or clear that case so the unforced removal succeeds; add a test for it covers="is removed without a force flag" first=A1 origin=late: The script reads "fetched, at another commit", drops `.dev` from the changed files and treats the worktree as removable. It then deletes the `.dev` checkout and its git folder, after which `git worktree remove` refuses ("contains modified or untracked files"). The run ends as "failed", with the worktree still there and its `.dev` files gone.
