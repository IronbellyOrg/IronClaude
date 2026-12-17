# Patch for CLAUDE.md (review finding N3, OWNER-GATED)

Who must act: the issue 769 owner. `CLAUDE.md` is not edited by the `/sc:release` fix: guard tests tied to issue 769 refuse a change to it. Both lines below were read from the current `CLAUDE.md` on 15 Dec 2026.

## Line 135 (Git Workflow, step 4)

Before:

```text
4. Merge to `integration` after 1 approval (`docs/developer-guide/branch-protection.md`) → validate. Release: a person merges `integration` to `master` by PR (merge commit), tags it, merges `master` back by PR (`docs/developer-guide/release-procedure.md`)
```

After:

```text
4. Merge to `integration` after 1 approval (`docs/developer-guide/branch-protection.md`) → validate. Release: `/sc:release X.Y.Z` takes the tested candidate from `integration` to `master` (one release pull request merged by the owner by hand in GitHub, or by the command when it is approved), tags the merge commit, publishes the GitHub release and merges `master` back by PR; a person still gives the go and merges the unapproved pull requests (`docs/developer-guide/release-procedure.md`)
```

## Line 152 (the exception for internal temporary checkouts, the bullet that begins `- **Exception`)

Only the sentence that lists the cases changes (the rest of the line stays as it is).

Before:

```text
The four cases are: the reflect `--isolate-reviewers` review snapshot; the troubleshoot backtest replay; test fixtures in a pytest temporary directory; and the optional read-only release-tag checkout in `/sc:post-release`, removed after the scan.
```

After:

```text
The five cases are: the reflect `--isolate-reviewers` review snapshot; the troubleshoot backtest replay; test fixtures in a pytest temporary directory; the optional read-only release-tag checkout in `/sc:post-release`, removed after the scan; and the temporary checkout that `release.sh open` makes under `${TMPDIR:-/tmp}` for `/sc:pr-submit --frozen-head`, which a later `open` removes.
```
