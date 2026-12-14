## Feature Summary

Define and document how work moves from `integration` (the default branch since 2026-11-24, where feature pull requests now land) to `master` (production), and update the release tooling that still assumes `master` is where pull requests merge.

## Problem Statement

On 2026-11-24 the owner made `integration` the default branch and reset it to `master` (both at `f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9`). Feature pull requests now target `integration` (pull request 824 changes the repo's rules and hooks to match). Nothing yet says how a batch reaches `master`, and the release procedure assumes the opposite: it opens the release pull request against `master` and checks CI on `master`. Anyone cutting a release now follows steps that no longer match where the code is. The owner has the problem; so does any agent running `/sc:post-release`.

## User Story

As the owner cutting a release, I want a written, tested path from `integration` to `master` and release tooling that follows it, so that a release contains exactly what was reviewed on `integration` and nothing lands on `master` by accident.

## Proposed Solution

Not decided. The owner needs to pick the promotion rule first; options to choose from:

1. A release pull request from `integration` to `master`, opened by a person when a batch is ready, merged as a merge commit (so `master` history shows each release) and tagged on that merge commit, as `docs/developer-guide/release-procedure.md` already requires.
2. A fast-forward of `master` to a tested `integration` commit by a person (no merge commit; history stays linear).
3. Keep releases cut from `integration` directly and let `master` follow after the tag (production moves second).

Then change what assumes master: `docs/developer-guide/release-procedure.md` (5 mentions: the release pull request `--base master` at line 59, the CI check on `master` at line 71, the tag rule at line 88, and the explanation at line 22), `/sc:post-release` and its protocol, and the `/sc:impact` and `/sc:auggie-review` examples that use `origin/master`.

## Acceptance Criteria

- [ ] The owner has chosen one promotion rule and it is written in `docs/developer-guide/release-procedure.md` and in the project `CLAUDE.md` Git Workflow section.
- [ ] The release procedure's pull request, CI check and tag steps name the branches the rule uses, with the exact commands.
- [ ] `/sc:post-release` reads the right base for the release it checks, and a test covers it.
- [ ] A release rehearsal (a dry run on a throwaway tag or a scratch fork) goes from `integration` to `master` following only the written steps.
- [ ] `integration` and `master` cannot be pushed to directly by a governed agent (covered by the guard issue and pull request 824).

## Out of Scope

GitHub branch protection or rules for the two branches (issues #702 and #723); the launch-level guard code (its own issue); historical docs under `docs/testing`.

## Components Affected (from `/sc:analyze`)

- `docs/developer-guide/release-procedure.md` (mentions of `master` at lines 3, 22, 59, 71, 88)
- `src/superclaude/skills/sc-post-release-protocol/` and `src/superclaude/commands/post-release.md`
- `CLAUDE.md` (Git Workflow, lines 290 to 297, and the pre-PR checks)
- `src/superclaude/commands/impact.md`, `src/superclaude/commands/auggie-review.md` (diff examples)
- `tests/` for post-release (to add)

## Related Issues/PRs

- #702 (protect the default branch: no direct push, no force push) and #723 (protect master and integration with GitHub rules, parked): the GitHub-side protection of the same two branches.
- Pull request 824: aligns the repo's base-branch references with the new default.
- #571 (Release 6.0.0 plan): shows how releases were run before the change.
- #769 follow-up 1: where this came up.

## Priority

Medium: a planned feature; releases still work by hand but the written procedure no longer matches (Priority rule set, Medium trigger "a planned feature").

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: first ask the owner to pick the promotion rule (the options above); then `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3 --base integration`.

Steps, in order:

- Step 1: owner chooses the promotion rule in chat; record it in the issue.
- Step 2: rewrite the branch names and commands in `docs/developer-guide/release-procedure.md` for that rule.
- Step 3: change `/sc:post-release` and its protocol to read the base the rule names; add a test.
- Step 4: update `CLAUDE.md` Git Workflow wording and the `/sc:impact` and `/sc:auggie-review` examples if the rule changes what a "diff against base" means.
- Step 5: run a rehearsal release and attach the result to the issue.

## Test plan

- Tests to add or change: a post-release test that the base branch it checks matches the rule; the existing `tests/skills` post-release tests stay green.
- Regression gate: `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: follow `release-procedure.md` on a scratch fork or a throwaway tag, start to finish, without any step the document does not state.

<!-- sc:issue:create template=issue-feature-simple -->
