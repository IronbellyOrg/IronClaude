3f17b4534ce8d91d729178d80e8af2f5af1c4e4b 6e8d093aa048245426ee43118f5f2bb29c2314e0
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
T1.AC1 unmet T1.AC1@<art>/t1-git-behaviour.md:23 (F2.1). Every other case has a result line that matches its saved output, and the git version is at line 3.
T1.AC2 met T1.AC2@tests/unit/test_dev_submodule_probe.py:23 (checks at lines 23-30; the saved pass is at `/tmp/r1442/impl/t1-test.log:9`).
T1.AC3 met T1.AC3@.gitmodules:1 (its three lines are identical to those in the main checkout). I have no git command, so the `git status` part rests on the brief's statement.
T1.AC4 met T1.AC4@<art>/owner-answers.md:9 (date at line 5).
T1.AC5 met T1.AC5@scripts/dev_submodule_probe.py:1
F2.1 sev=blocking trigger=B1 ac=T1.AC1 at=<art>/t1-git-behaviour.md:23 anchor="states the observed result of every case" chk=y,n,n,n first=A1 origin=late family=reflog-bundle-unobserved fix=In C17, create a commit that only the reflog reaches and an older second stash, bundle them, and state whether each can be recovered from the bundle in a fresh clone. [covers="whether unpushed commits, the reflog and stashes can be read and bundled straight from `modules/.dev`"]: C17 says the reflog is readable, but lists only the other-branch, detached and stash commits as restored from the bundle. It gives no result for bundling the reflog. The probe never makes a reflog-only commit: `scripts/dev_submodule_probe.py:111-121` leaves each commit on a branch, HEAD or the newest stash. The bundle command passes `--reflog` and exits 0, but its listed heads are only `side`, `refs/stash` and `HEAD` (lines 479-481). Task 2 must save a commit that exists "only in the reflog" and must quote its git behaviour from this file.
F2.2 sev=blocking trigger=B2 ac=scope at=scripts/dev_submodule_probe.py:6 anchor=scripts/dev_submodule_probe.py:448 chk=n,y,n,n first=A1 origin=late family=keep-docstring-count fix=Change "the two worktrees" to "the three worktrees". [covers="Create `scripts/dev_submodule_probe.py`"]: The docstring says `--keep DIR` builds two worktrees for the orca observation. `keep()` builds three: `fetched`, `deinited` and `cleared` (lines 445, 446 and 448). The effect is small, because the script prints all three paths.
