f718c22af19f64e29e1f54d0045cdcde874ec060
reviewed=6b9d1d49e9013aade50c512b79c043a652005faa ref=r2-1
F2.1 sev=blocking trigger=B2 ac=T15.AC1 at=william-removal/result-handoff-rebuild.md:161 anchor="`git diff --check` is clean for the whole branch" chk=n,y,n,n family=diffcheck-scope fix=commit the staged whitespace repair (the third commit that line 148 promises) and push it, then re-run `git diff --check origin/integration...HEAD` and confirm it prints nothing origin=late: the repair was only staged, so the committed branch (the head of pull request 1409) still printed 157 lines for `git diff --check origin/integration...HEAD`, and the result file said the whole branch is clean
applied tree=da782f975b8e933c14515c00d749846362168f83
