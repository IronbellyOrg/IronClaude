# Behaviour definitions (fetched before Tier 2 weighting)

| # | Primitive | Asserted behaviour | Defining artifact | Fetch query | Status |
|---|---|---|---|---|---|
| 1 | GitHub "Rebase and merge" | keeps each PR commit's message headline, one new commit per PR commit | https://docs.github.com/articles/about-merge-methods-on-github : "GitHub creates a modified commit, using the data and content of the original commit"; "Always updates the committer information and creates new commit SHAs"; "Drops commits that were empty to begin with" | the clause that specifies what rebase and merge does to each commit | fetched:docs.github.com (partial: the docs reuse the original commit's data and say SHAs and committer change; message preservation is implied, not stated; originally-empty commits are dropped, so N rebased commits can be fewer than the PR's commits) |
| 2 | gh pr view --json commits | returns every PR commit | https://github.com/cli/cli/issues/5415 : "only the first 100 commits are shown"; fields include oid and messageHeadline (issue 9680 query) | the code or clause that limits commits | fetched:github.com/cli/cli (capped at 100; a PR with more than 100 commits misaligns any pairing from the newest commit) |
| 3 | git diff-tree with one commit-ish that has no second parent | exits non-zero for `<merge>^2` | observed in this run: tier1-observation-fixcheck.md, rc=128 | n/a | observed |

Every row 1 and 2 failure direction is safe: a misaligned pairing gives `match=differs`, which escalates and writes nothing.

Pending probe (not run): confirm on a real rebase-merged PR in the origin repo that the base commits keep the PR commit headlines. Carried to the remediation plan as a verification row, with `differs` as the safe fallback.
