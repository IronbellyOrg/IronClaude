# T1: the test workspace

Run on 2026-12-19 (UTC) with Clay's Coder account (`coder whoami`: authenticated as clay).

## Before creating

- `coder templates list` shows `VSCode-AIDev02-Staging` (last updated 2026-12-17).
- `coder templates versions list VSCode-AIDev02-Staging` shows three versions; the active one is `stg-35c13f457b94-49969847578-1`. Its name carries the commit `35c13f457b94`.
- The staging branch name comes from `git config -f .github/branch-roles.conf --get roles.staging`: `staging`. `git ls-remote origin refs/heads/staging` prints `35c13f457b947d1e3dd6d6b90abe7381bcc41261`, the same commit as the template version name.
- So the active template version already holds the staging head. No template admin step was needed and none was requested.

## Create

The template has three parameters (read from the Coder API, rich-parameters of the active version): `repo_url` (optional, empty), `runtime` (default `sysbox-runc`) and `profile` (default `orca`). Plain `coder create` stops to ask for `repo_url`, so it was given on the command line:

```text
coder create clay/rt-staging-1478 --template VSCode-AIDev02-Staging --yes --parameter repo_url= --parameter runtime=sysbox-runc --parameter profile=orca --no-wait
```

Two earlier tries of `coder create` ended with `prepare build: EOF` or were stopped while waiting on that prompt. Neither created a workspace (`coder list` showed none before the third try).

## After

```text
WORKSPACE               TEMPLATE                STATUS   HEALTHY  CURRENT VERSION
clay/Master             VSCode-AIDev02          Started  true     proof-5e7a3921d42b-49549129920-1   (unchanged)
clay/orca-handson       VSCode-AIDev02          Started  true     main-3c7f953a7ef7-49665354080-1    (unchanged)
clay/rt-staging-1478    VSCode-AIDev02-Staging  Started  true     stg-35c13f457b94-49969847578-1
```

`clay/rt-staging-1478` shows STOPS AFTER `1d`, so Coder stops it a day after its build unless something extends it.

`coder ssh rt-staging-1478` works. On it: `/usr/local/bin/claude`, `/usr/local/bin/superclaude` (`SuperClaude, version 6.4.0`), `~/.local/bin/orca`, `~/.local/bin/ccsession` and `~/.local/bin/ccsession-orca` exist.
