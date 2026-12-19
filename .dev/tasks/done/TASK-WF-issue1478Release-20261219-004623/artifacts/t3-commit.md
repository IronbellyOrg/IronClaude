# T3: the installed commit on the workspace

Run on 2026-12-19 (UTC) against `clay/rt-staging-1478`.

## Staging head

The staging branch name is `staging` (`git config -f .github/branch-roles.conf --get roles.staging`). Its head, read from GitHub:

```text
$ gh api repos/IronbellyOrg/IronClaude/commits/staging --jq .sha
35c13f457b947d1e3dd6d6b90abe7381bcc41261
```

`git ls-remote origin refs/heads/staging` prints the same commit.

## Installed commit, read on the workspace

The image build writes the pinned commit in three places. Each is read with a plain `coder ssh` command (the second one runs `bash -lc` only to be sure the variable comes from a login shell; a plain command prints the same value):

```text
$ coder ssh rt-staging-1478 -- "sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance"
35c13f457b947d1e3dd6d6b90abe7381bcc41261
$ coder ssh rt-staging-1478 -- 'bash -lc "echo \$IRONCLAUDE_GIT_SHA"'
35c13f457b947d1e3dd6d6b90abe7381bcc41261
$ coder ssh rt-staging-1478 -- 'tail -1 ~/.aidev/installed/ironclaude.configured'
35c13f457b947d1e3dd6d6b90abe7381bcc41261
```

`/etc/aidev02/ironclaude-provenance` is the source: it holds `git_sha=` and `install_url=git+https://github.com/IronbellyOrg/IronClaude.git@<sha>`.

All three values equal the staging head: the check printed `ALL EQUAL`.

## The files really are that commit

A commit name alone does not prove the installed files. Two installed files were hashed on the workspace and compared with the same files at the staging head in this checkout (`git show <head>:<path> | sha256sum`):

```text
~/.claude/commands/sc/pr-submit.md                        c742d7e50cdc7b227053cac20a74ebfdd2d3971bddc3e0cb255e9748e33b3f3d  MATCH
~/.claude/skills/sc-release-testing-protocol/SKILL.md     d9e5c96d32b641877dea759b7e3b718a4c23980181e4692c0fb5c1244d939395  MATCH
```

`superclaude --version` on the workspace prints `SuperClaude, version 6.4.0`. That is a package version, not a commit, so it is not used for the comparison.

## Template version name

`coder list` shows the workspace on `stg-35c13f457b94-49969847578-1`. The name carries the first 12 characters of the commit. This is a hint only: the full commit above is what is compared.
