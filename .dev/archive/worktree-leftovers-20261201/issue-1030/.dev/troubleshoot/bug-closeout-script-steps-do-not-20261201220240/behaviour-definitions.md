# Behaviour definitions

| # | Primitive | Asserted behaviour | Defining artifact | Fetch query | Status |
|---|---|---|---|---|---|
| 1 | `gh pr view --json mergedAt` | the mergedAt field is empty or null for a pull request that is open or closed without merge | `api/queries_pr.go` PullRequest struct in cli/cli: `MergedAt *time.Time` (a pointer field, so an unset value is nil, which a JSON export writes as null) | the code or clause that specifies the mergedAt field of gh pr view --json for a pull request that is open or closed without merge | fetched:context7 (/cli/cli). Limit: the struct shows the type is a nullable pointer; that an unmerged PR leaves it nil is the type's reading plus GitHub's GraphQL contract, not a quoted sentence. settle.sh's own jq `(.mergedAt // "")` already treats null and empty alike, so the fix does not depend on the difference. Not executed live. |
