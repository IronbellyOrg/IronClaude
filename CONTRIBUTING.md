# Contributing to SuperClaude Framework

This document captures lightweight contributor conventions for the IronClaude fork. It is intentionally short — the goal is to make it easy to do the right thing by default, not to encode every possible rule.

## CI Hygiene

### The rot-budget rule

**No PR may introduce a *new* lint or test failure.** Pre-existing failures on `integration` are allowed to remain — they will be addressed in dedicated rot-cleanup PRs — but a PR that *adds* a failure must fix it before it merges.

This rule keeps two things separate:

- **New regressions** — strictly disallowed; the PR author owns the fix.
- **Inherited rot** — acceptable in any individual PR; tracked separately and cleaned up in focused PRs.

### What counts as a "new failure"

A "new failure" is any lint or test failure that is **NOT present in the most recent CI run on `integration`** at the time the PR branch was created.

To check whether a failure in your PR is new or inherited:

1. Look at the latest CI run on `integration` (the merge commit your branch was cut from).
2. If the same test ID or lint rule + file:line is failing on `integration`, it is **inherited** (acceptable for your PR).
3. If the failure appears on your branch but NOT on the `integration` baseline, it is **new** (must be fixed before merge).

When in doubt, run the same check locally on `integration` in a second, clean checkout (not the one that holds your PR branch) and compare. Do not use `git stash` for this: the stash stack is shared by every worktree and session of the repository, so another session can pop your changes.

```bash
git fetch origin integration
git switch --detach origin/integration
<run check>
```

### Pre-PR local checks

Before opening a PR, run these four commands from the repo root:

```bash
scripts/ruff.sh check src/ tests/
scripts/ruff.sh format --check src/ tests/
uv run pytest tests/<changed-area>/ -v
make verify-sync
```

What each one checks:

- `scripts/ruff.sh check src/ tests/` — Ruff lint over the whole source + tests tree. Catches new F-class, E-class, I-class, N-class, and W-class violations introduced by your branch.
- `scripts/ruff.sh format --check src/ tests/` — Ruff format check over the same tree. It changes no file; run `scripts/ruff.sh format src/ tests/` to apply the formatting it asks for. CI runs this same check and fails the PR when it is red.
- `uv run pytest tests/<changed-area>/ -v` — Pytest for the specific subtree your PR modifies (e.g. `tests/audit/` if you touched audit code). Faster than the full suite; catches functional regressions in the area you changed.
- `make verify-sync` — Drift check between `src/superclaude/` (source of truth for skills/agents/commands) and `.claude/` (the synced dev copies). If you edit `src/superclaude/skills/`, `src/superclaude/agents/`, or `src/superclaude/commands/`, run `make sync-dev` before this check.

The ruff version lives only in `.ruff-version` at the repository root. CI and pre-commit read the same file through `scripts/ruff.sh`, so a local run, a commit hook and CI all format alike. Outside the Coder workspace you need only `uv` and `bash`, and you get the same ruff version as CI: the first run downloads that version once into the uv cache, and later runs use the cache. When the Coder ruff version is bumped, IronClaude changes first (one pull request that changes `.ruff-version` and reformats with that version), and Coder follows. The literal command `uv run ruff format --check src/ tests/` equals the gate only while the ruff on your PATH equals `.ruff-version`; a bare `ruff` or `uv run ruff` is not a supported gate.

### Opening a PR

This repository is a fork. PRs go to `IronbellyOrg/IronClaude`, never to the upstream parent `SuperClaude-Org/SuperClaude_Framework`. A bare `gh pr create` in a fork targets the parent repository by default.

Open PRs from Claude Code with the `/sc:pr-submit` slash command, which opens the PR on the fork and monitors its reviews:

```text
/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."
```

When `/sc:pr-submit` cannot run, pass the fork explicitly:

```bash
gh pr create --repo IronbellyOrg/IronClaude --base integration --head <branch> --title "..." --body "..."
```

Check that the returned URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

### Branch rule

`master` and `integration` take pull requests only. The server refuses direct pushes (including edits in the GitHub web editor), force pushes and deletion, so open a pull request from a branch. Merging `master` into `integration` is a pull request too. The staging branch (the release-candidate role in `.github/branch-roles.conf`; an owner creates it, and it did not exist on `origin` at tag `v6.4.0`) takes pull requests only by the same rule once it exists (`.github/rulesets/protect-staging.json`). Release tags (`v*`) can be created but never deleted, rewritten or moved. See [Branch Protection](docs/developer-guide/branch-protection.md).

Every pull request into `master`, `integration` or the staging branch needs one approving review before it can be merged, and a push to the pull request voids the approvals it already has. A pull request that changes `.github/issue-watch-approvers/` or `.github/CODEOWNERS` needs the code owner's review. The author cannot approve their own pull request, so ask a second person with write access, or, for the repository owner, use the admin bypass described in the branch-protection page.

Release PRs are the one exception to the usual flow: a maintainer takes a tested commit from the staging branch to the release branch (`/sc:release X.Y.Z` runs the steps) as described in [Release Procedure](docs/developer-guide/release-procedure.md). The exception is only in how they merge (a merge commit); they need the same review, or the owner's hand merge with the admin bypass.

### Claiming and filing issues

Take an issue with `/sc:issue --claim <number>`: it assigns the issue to you on the fork (and its ClickUp task when `CLICKUP_API_TOKEN` and `CLICKUP_WORKSPACE_ID` are set), checks whether the issue text still matches the code, writes a summary and a next-step prompt to `.dev/issues/<N>/`, and posts two comments. Unless you pass `--pipeline none`, it then creates (or reuses) the Orca worktree `issue-<N>` (a separate working folder of the repository) and writes a handoff for the project's coordinator, which starts one agent in that worktree at the `--pipeline` level; the claim itself starts no agent, and it stops with `E-ORCA-REQUIRED` when Orca is not running. File a new issue with `/sc:issue --create "<description>"`: it builds the issue from one of four templates, sets a GitHub issue type and the Complexity issue field, and applies the mode label (`enhancement` or `bug`) when the repository already has it. It creates no ClickUp task. Both modes read the repository from `origin` only, so they always act on `IronbellyOrg/IronClaude` here. The command never stages or commits `.dev/issues/`. See [`/sc:issue`](docs/user-guide/commands.md#scissue---github-issue-claim-and-create) for the flags.

New team members: to propose or change a skill, command or agent, file an issue first and do not open a pull request that changes one yet. See [HOW-WE-WORK, section 4](src/superclaude/core/HOW-WE-WORK.md#4-rules-everyone-follows).

### Disclaimer: social convention, not a CI-enforced gate

This rot-budget rule is a **social convention** agreed by maintainers, **NOT** a CI-enforced gate. CI will still pass PRs that violate the rot-budget if the underlying job is green (or if the underlying job has been failing on integration and continues to fail at the same level). Enforcement relies on PR reviewers checking the rule during code review.

If you find a PR that violates the rule (a new failure that wasn't present on integration), call it out in the review and ask the author to either fix the regression or document why it's acceptable.
