# CLAUDE.md patch for issue 1269: waiting for the issue 769 owner

This patch is **not applied**. `CLAUDE.md` is unchanged by this build. Both edits need the yes of the owner of issue 769, for two reasons:

- the worktree paragraph (line 152) sits in the section `### Parallel Development with Git Worktrees`, which `tests/core/test_project_claude_md_absolute_rules.py` pins by sha256, so the pin has to be refreshed with the edit;
- `CLAUDE.md` is 18560 bytes and its size ceiling `_MAX_CLAUDE_MD_BYTES` is 18563 (the same on `origin/integration`), so the longer text of edit 1 needs the ceiling raised with it.

Pull request A's body must list this file as waiting for the issue 769 owner. Pull request B either waits for this patch or is opened with the gap named in its body (meanwhile the general clause of `CLAUDE.md:152` for a script that creates and removes its own checkout already covers `release.sh open`).

Both line numbers below were read on 14 Dec 2026 on this branch and on `origin/integration` (identical there).

## Edit 1: the release sentence (line 135)

Before:

```text
4. Merge to `integration` after 1 approval (`docs/developer-guide/branch-protection.md`) → validate. Release: a person merges `integration` to `master` by PR (merge commit), tags it, merges `master` back by PR (`docs/developer-guide/release-procedure.md`)
```

After:

```text
4. Merge to `integration` after 1 approval (`docs/developer-guide/branch-protection.md`) → validate. Release: development to staging to release. `/sc:release-prep` prepares it, release testing records a go for the exact commit, and an agent runs `/sc:release X.Y.Z` while a person decides: the go, and the hand merge of the release PR and of the merge-back PR (`docs/developer-guide/release-procedure.md`)
```

## Edit 2: the internal temporary checkouts paragraph (line 152)

The count in the sentence is the number of cases actually listed after the edit. Today it lists four; the edit adds `release.sh open`, so the count becomes five. Re-read the count when this is applied: the release-testing skill's `promote.sh` (issue 1267) may add its own case first, and then the count and the list change together.

Before:

```text
- **Exception — internal temporary checkouts:** a CLI, script or test that creates and removes its own checkout keeps using `git worktree add` directly and must work without Orca. The four cases are: the reflect `--isolate-reviewers` review snapshot; the troubleshoot backtest replay; test fixtures in a pytest temporary directory; and the optional read-only release-tag checkout in `/sc:post-release`, removed after the scan.
```

After:

```text
- **Exception — internal temporary checkouts:** a CLI, script or test that creates and removes its own checkout keeps using `git worktree add` directly and must work without Orca. The five cases are: the reflect `--isolate-reviewers` review snapshot; the troubleshoot backtest replay; test fixtures in a pytest temporary directory; the optional read-only release-tag checkout in `/sc:post-release`, removed after the scan; and the checkout that `release.sh open` makes for `/sc:pr-submit` in the system temporary folder, removed by the script when the pull request exists.
```

## What the owner of issue 769 does with it

1. Apply both edits to `CLAUDE.md`.
2. Refresh the sha256 pin of the worktree section and raise `_MAX_CLAUDE_MD_BYTES` in `tests/core/test_project_claude_md_absolute_rules.py` by the bytes the two edits add.
3. Run `uv run pytest tests/core/test_project_claude_md_absolute_rules.py`.
