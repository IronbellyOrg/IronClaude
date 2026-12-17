# Variant check (observation, same shell, `bash /tmp/ic1120/fix3.sh`, exit 0)

Variant: retry only when `%at %s` of each of the K newest base commits equals that of `head~i` (git-sourced, no gh `commits` data), then compare the NET change `diff-tree merge~K merge` with the three-dot held set. No separate one-parent gate. Only `git diff-tree` and `git diff` (three-dot, `--no-renames`) are used.

```text
A  rebase add tmp / edit keep / delete tmp                         => same      (want same)
B  squash lost b.txt: identity differs at i=0: '1700000900 title of the pull request (#7)' vs '1700000700 pr keep' => differs (want differs)
B2 squash lost b.txt, subject equal to the newest PR commit subject, no (#N): identity differs at i=0: '1700001300 pr keep2' vs '1700001100 pr keep2' => differs (want differs)
C  two-parent merge (parents: 2) that dropped e.txt: identity differs at i=0: '' vs '1700001500 pr keep3' => differs (want differs)
```

Reading: author time distinguishes a squash even when its subject equals the PR's newest subject; a two-parent merge prints no `diff-tree -s` identity for a single commit-ish, so it fails the first pair without a separate gate. Not observed: that GitHub's rebase merge keeps the author time and subject of each commit (behaviour-definitions.md row 1 is partial). If it does not, every real rebase gives `differs` (escalates, writes nothing).
