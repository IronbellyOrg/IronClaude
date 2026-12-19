<!-- /sc:issue feature template (simple). -->

## Feature Summary

Fine-tune BMAD ignore rules so contributors can commit and push shared planning artifacts without including log spam or bulky generated noise.

## Problem Statement

The installed setup-bmad skill adds blanket exclusions for `_bmad/` and `_bmad-output/` to a clone's local `info/exclude`. In this clone, `git check-ignore` confirms both exclusions. Consequently, untracked planning files under `_bmad-output/` are hidden along with noise; force-adding is a workaround. Existing tracked files are not made untracked by ignore rules. Whether this happens by default across all projects, including new ones, is not verified.

## User Story

As a contributor, I want shared planning decisions visible to Git while generated noise remains ignored, so collaborators receive the useful artifacts when changes are committed and pushed.

## Proposed Solution

Replace blanket exclusion with a split rule set: allow decision-carrying specs, PRDs, briefs, epics, stories, architecture, planning and implementation artifacts, and relevant configuration to be tracked and pushed; ignore logs, generated reports, caches, transcripts and other bulky machine output under `_bmad/` and `_bmad-output/`. Decide which rules belong in a tracked project `.gitignore` versus local `info/exclude` so the policy reaches contributors; handle existing local blanket exclusions as well as fresh setups without removing unrelated user rules. Do not automatically stage or push files.

Proposal based on the existing Coder checkout, not a prescribed directory layout: candidate tracked directories `_bmad-output/specs/`, `planning-artifacts/`, `implementation-artifacts/` and `brainstorming/`, plus `project-context.md`; within them, generated reports, logs, caches and transcripts remain candidate ignored items rather than blanket tracked. Inspect actual contents and sensitivity before finalizing patterns.

## Acceptance Criteria

- [ ] In fresh and existing clone/worktree fixtures, `git check-ignore -v` does not match representative untracked planning documents and configuration; `git status --short --untracked-files=all` shows them without force-adding.
- [ ] Representative logs, generated reports, caches and transcripts under both BMAD roots are matched by `git check-ignore -v` and absent from untracked status, while unrelated ignore rules and already tracked files are preserved.
- [ ] A second contributor's clean clone receives the shared policy, and an existing clone with the old local blanket rules can adopt it without hiding planning artifacts again on setup or startup.
- [ ] Test existing BMAD setup guards and repeat runs, including partially installed and already tracked BMAD content; no unrelated user exclusions are removed.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- Installed `~/.claude/skills/setup-bmad/SKILL.md` writes the three local exclusions and skips existing installations. Its source owner is not established; no setup-bmad source or test was found in this checkout's `src/` or `tests/` search.
- `.gitignore` has generic log and cache rules but no explicit BMAD rule; `.markdownlint-cli2.yaml` is absent. A tracked policy may need `.gitignore` changes, depending on the chosen distribution design.
- Coder checkout `templates/VSCode-AIDev02/image/catalogue/bmad/install.sh` independently writes the same exclusions and expects unchanged Git status. Its `.github/contract-tests/test-57-catalogue-configure.sh` and `test-80-bmad-first-use.sh` are relevant test candidates; coordinate changes in the owning repo.
- Quick analysis used Grep, Glob and Read; codegraph CLI index was fresh at 2026-12-07T22:03:33Z but MCP lookup tools and Auggie were unavailable (`graph:unlisted`).

## Related Issues/PRs

- #731 — reusable BMAD planning pipeline (related planning context; not established as a duplicate).

## Priority

Medium: planned feature, with degraded behavior currently worked around by force-adding files.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Inventory actual BMAD artifacts, determine safe inclusion and exclusion patterns and their ownership; inspect `.gitignore`, installed `~/.claude/skills/setup-bmad/SKILL.md`, and Coder's `templates/VSCode-AIDev02/image/catalogue/bmad/install.sh`. Assumption: the installed setup-bmad skill is maintained outside this repo until its source is located; coordinate a change with that owner rather than editing its installed copy.
- Step 2: Implement the shared policy in the appropriate tracked project policy or distribution mechanism, and update both setup paths and existing-exclude migration as appropriate. In Coder, adjust the installer's unchanged-status expectation and associated contract tests. Preserve unrelated patterns and avoid exposing secrets or existing noise; agree cross-repository delivery if needed.
- Step 3: Add regression coverage. If a distributable IronClaude skill changes, edit `src/superclaude/` as source of truth and run `make sync-dev`; never stage `.claude/` mirrors. Review and submit against integration.

## Test plan

- Tests to add or change: Assumption: add a focused Git fixture test in the owning setup-bmad source repo once located; update Coder's `.github/contract-tests/test-57-catalogue-configure.sh` and `test-80-bmad-first-use.sh` where their assertions cover setup. Cover fresh setup, existing blanket exclusions, separate worktrees, previously tracked artifacts, repeated setup, unrelated ignores and noise nested in planning folders.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync` in IronClaude; run the relevant Coder contract tests using that repo's documented harness.
- How a reviewer verifies: in disposable fresh and migrated fixture clones, run `git check-ignore -v -- _bmad-output/planning-artifacts/example.md` and expect no match (exit 1), and `git check-ignore -v -- _bmad-output/example.log` and expect a matching rule (exit 0). Create representative files in the fixture and run `git status --short --untracked-files=all`; planning appears and noise does not. Repeat for `_bmad/` configuration and noise, the second clone, and a linked worktree; check preservation of pre-existing unrelated excludes.

<!-- sc:issue:create template=issue-feature-simple -->
