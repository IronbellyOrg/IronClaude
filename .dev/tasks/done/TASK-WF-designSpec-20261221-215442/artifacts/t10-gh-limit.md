# Task 10: the row limit of `gh pr list`

Host: `gh version 2.103.3 (2026-10-26)` at `/home/coder/.local/bin/gh`. The text below is the output of
`gh pr list --help` (a read of help text; it makes no call to GitHub).

## Limit text of `gh pr list --help`

```text
  -L, --limit int         Maximum number of items to fetch (default 30)
  -s, --state string      Filter by state: {open|closed|merged|all} (default "open")
      --json fields       Output JSON with the specified fields
  -R, --repo [HOST/]OWNER/REPO   Select another repository using the [HOST/]OWNER/REPO format
```

`gh pr list` has no page flag. The only size flag is `--limit` (default 30), so the source reads once.
`--repo` accepts a `[HOST/]OWNER/REPO` form; the allowlist pattern admits only a plain `<owner>/<name>`,
so a host prefix is rejected.

## Count read for a repository with more than 100 open items

`not run: no gh access`

Reason: this task's brief forbids running `gh` against a real service, and a `--limit 300` read of a
repository needs GitHub access. No row count was taken.

Until a count above 100 is recorded, the behaviour of `--limit 300` above 100 rows is UNVERIFIED. Task 11's
exact-limit rule (a result of exactly `PR_LIST_LIMIT` rows is recorded as unscanned) is the safeguard.
