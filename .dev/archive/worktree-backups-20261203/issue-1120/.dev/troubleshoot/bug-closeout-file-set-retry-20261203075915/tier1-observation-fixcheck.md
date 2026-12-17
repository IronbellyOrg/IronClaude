# Fix-design check (observation, same shell, `bash /tmp/ic1120/fix.sh`, exit 0)

```text
A  rebase: add tmp, edit keep, delete tmp; one parent; pairwise file sets and headlines equal  => same      (want same)
B  squash that lost b.txt: pair 0 headline differs: 'pr keep' vs 'title of the pull request (#7)' => differs (want differs)
C  two-parent commit that dropped e.txt: gate: two parents, no retry                              => differs (want differs)
single-parent probe: diff-tree of "<A3>^2" against "<A3>" exits rc=128
```

Only `git diff-tree` is used (allowed by `_check_git_calls`). Known limit: a squash whose title equals a PR commit headline and whose per-commit file sets pair up would pass; not constructed. GitHub's preservation of rebase commit headlines is not observed in this run (UNVERIFIED here).
