f718c22af19f64e29e1f54d0045cdcde874ec060 tree=6b9d1d49e9013aade50c512b79c043a652005faa
F1.1 open
T15.AC1 unmet (F1.1, F2.1); T15.AC2 met; T15.AC3 met; T15.AC4 met
F2.1 sev=blocking trigger=B2 ac=T15.AC1 at=william-removal/result-handoff-rebuild.md:161 anchor="`git diff --check` is clean for the whole branch" chk=n,y,n,n family=diffcheck-scope fix=commit the staged whitespace repair (the third commit that line 148 promises) and push it, then re-run `git diff --check origin/integration...HEAD` and confirm it prints nothing origin=late: the repair was only staged, so the committed branch (the head of pull request 1409) still printed 157 lines for `git diff --check origin/integration...HEAD`, and the result file said the whole branch is clean
