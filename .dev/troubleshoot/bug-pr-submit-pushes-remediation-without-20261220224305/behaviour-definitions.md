# Behaviour definitions

Rows are written before each fetch (refs: Wave 3 step 1). Context7 returned "Monthly quota reached" for both lookups on 2026-12-20, so the fallback chain is a remote URL fetch of the defining page.

| # | Primitive | Asserted behaviour | Defining artifact | Fetch query | Status |
|---|---|---|---|---|---|
| 1 | GitHub pull request head fields (`headRefName`, `headRefOid`) as returned by `gh pr view --json` | still returns the head branch name and head commit id after the pull request is merged and its head branch is deleted | the GitHub GraphQL `PullRequest` object field definitions of `headRefName` and `headRefOid` | the clause that specifies what `headRefName` and `headRefOid` return when the head ref has been deleted | fetched:docs.github.com/en/graphql/reference/pulls (via a search snippet; the direct page fetch returned no field text); observed 2026-12-20T23:21:06Z on a real merged pull request of the fork whose branch is gone (`repro/live-merged-pr-observation.txt`, pull request 1556: MERGED, head fields returned, branch absent from origin) |
| 2 | `gh pr view --json <fields>` | `state` is an available JSON field | the `gh pr view` manual (JSON fields list) | the clause that lists `state` among the fields `gh pr view` can output | fetched:cli.github.com/manual/gh_pr_view (field-name list only; the values `OPEN`, `MERGED`, `CLOSED` are not defined on that page and the protocol only needs `== "OPEN"`) |
| 3 | `git ls-remote --exit-code <remote> <pattern>` | exits 2 when no matching ref is found | the `git ls-remote` manual, `--exit-code` option | the clause that specifies the exit status of `--exit-code` when no matching ref is found | fetched:git-scm.com/docs/git-ls-remote |
| 4 | `git ls-remote [--exit-code] <remote> <pattern>` | a pattern that is a full ref name also matches a longer ref whose trailing components equal it (tail match), so exit status 0 does not prove that the exact ref exists | observed, not a page: a local measurement in a temporary bare repository (git 2.47.3), `repro/test_repro_ls_remote_tail.py` | measured, not fetched: push `refs/heads/fix/x`, delete it, push the decoy `refs/heads/refs/heads/fix/x`, then run `ls-remote` with pattern `refs/heads/fix/x` | measured between 2026-12-20T23:06Z and 23:07Z (no clock reading at the run), 1 passed (see "Measured row 4" below) |

## Measured row 4 (local temporary bare repository, git 2.47.3, no network)

- Exact branch present: output `<oid>\trefs/heads/fix/x`, exit 0 with and without `--exit-code`.
- Branch deleted, nothing else present: output empty, exit 0 without `--exit-code`, exit 2 with it (this also confirms row 3).
- Branch deleted, decoy `refs/heads/refs/heads/fix/x` present: output `<oid>\trefs/heads/refs/heads/fix/x`, exit 0 with `--exit-code`. The decoy satisfied the pattern. An exit-status check alone would call the deleted branch present.

## Pasted definitions (verbatim, with source)

Row 1, docs.github.com/en/graphql/reference/pulls, object `PullRequest`:

> `headRefName` String!: Identifies the name of the head Ref associated with the pull request, even if the ref has been deleted.
>
> `headRefOid` GitObjectID!: Identifies the oid of the head ref associated with the pull request, even if the ref has been deleted.

Row 2, cli.github.com/manual/gh_pr_view: the JSON field list contains `headRefName`, `headRefOid`, `isCrossRepository` and `state`.

Row 3, git-scm.com/docs/git-ls-remote:

> `--exit-code`: Exit with status "2" when no matching refs are found in the remote repository. Usually the command exits with status "0" to indicate it successfully talked with the remote repository, whether it found any matching refs.
>
> Note that `--heads` and `-h` are deprecated synonyms for `--branches` and `-b` and may be removed in the future. Also note that `git ls-remote -h` used without anything else on the command line gives help, consistent with other git subcommands.

Consequences carried to the hypothesis and the proposed fix:

- Row 1 supports the mechanism: for a merged pull request with a deleted branch, `headRefName` and `headRefOid` are still returned, so the head guard's three fields cannot reveal the closed state or the missing branch. (That `gh pr view --json headRefName` is the GraphQL field of the same name is an inference from the gh manual listing the same field names; it was not separately fetched.)
- Row 3 shows that `--heads` is a deprecated synonym; the proposed read should pass the full ref pattern `refs/heads/<name>` with `--exit-code` and no `--heads`, and distinguish exit 2 (no matching ref) from any other non-zero exit (read failed).
