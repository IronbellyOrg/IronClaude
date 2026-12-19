## Feature Summary

Replace the temporary `/sc:handoff` with a full command that uses the Review Panel and its review engine to generate a handoff from a session log.

## Problem Statement

The temporary command extracts information a replacement agent needs. A full version must handle very large logs and use the review engine for the handoff.

## User Story

As a coordinator respawning a worker after a workspace restart, I want a handoff generated from the worker's session log so the replacement can resume the work.

## Proposed Solution

The owner's request, verbatim:

> " - Create the full version of this command to replace the temporary one that is in place.
>  - This command should be an entry point into the Review Panel and hte Review Panel engine should be the core of the handoff document generation process
>  - The Review Engine is responsible for reviewing the session log being analyzed and used as the source of informaiton for hte handoff document
>  - The handoff pipeline should account for and assume that the session logs are going to be VERY large and should be analyzed and summarized in chunks by parallel agents
>  - sc:recomemnd --plugin should be invoked ot research other handoff plugins and extract best practices or reference code/prose used in the most popular and actively developed ones
>  - sc:brainstorm should be invoked to determine the best way to use the review engine for this purpose
>   -- How multiple agents with different models can work in parallel, what roles do they server, how is the work batched up? All to achieve maximum quality output at minimum time and cost
>  - Re-useable evals need to be created, utilizing existing eval stacks so they can be re-run wiht future model releases
>  - Just like previous review panel work, extensive evals need to be run to test at least 15 model combinations.  Review the past runs and determine what the most likely best 15 combinations would be that use Tier 2 and Below models only"

Context supplied with the request: issue #1399 ships the temporary v0 and describes its use when a coordinator respawns a worker after a workspace restart. Do not copy secrets from session logs into handoffs, research, tests, or evaluation artifacts.

## Acceptance Criteria

- [ ] The full `/sc:handoff` replaces v0 and uses the Review Panel engine to review session logs and generate the handoff.
- [ ] Very large logs are analyzed and summarized in chunks by parallel agents.
- [ ] Research popular, actively developed handoff plugins with `/sc:recommend --plugin`; brainstorm agent roles, model choices, batching, quality, time and cost before design.
- [ ] Reusable evaluations use the existing evaluation stack and test at least 15 model combinations selected from past review-panel runs, using Tier 2 and below only.
- [ ] Handoff and evaluation outputs contain no copied secrets.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `src/superclaude/cli/review/panel_cmd.py` resolves and validates reviewer panel templates; `src/superclaude/cli/review/` contains review components.
- VERIFIED: `src/superclaude/commands/spec-panel.md` describes a multi-expert specification panel; whether it is the requested engine entry point needs design investigation.
- VERIFIED: `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` describes creation and execution of reusable evaluation suites.
- VERIFIED: `src/superclaude/skills/ccsession-tag/ccsession-models.json` lists Tier 2, 2b, 3 and 4 slots, not their current resolved model values.
- VERIFIED: `~/.claude/commands/sc/recommend.md` documents plugin search; `~/.claude/commands/sc/brainstorm.md` documents parallel proposals and design handoff.
- VERIFIED: prior run folders `.dev/eval-workspaces/shadow-model-combos/` and `.dev/eval-workspaces/tasklist-review-panel/` exist. A search for a handoff command in `src/superclaude/` found no such command; the v0 branch was not inspected.
- Codegraph: index_state=fresh, checked_at=2026-12-15T16:52:07Z; access=cli, degraded: graph:unlisted. Auggie was unavailable; Glob, Grep and Read were used.

## Related Issues/PRs

Not known yet. The supplied context identifies #1399 as the temporary v0's source; it was not independently judged as a related issue.

## Priority

Medium: planned feature.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Assumption: allowed implementation areas are `src/superclaude/commands/`, `src/superclaude/skills/`, `src/superclaude/cli/review/`, evaluation-suite files and `tests/`, plus required task artifacts under `.dev/tasks/`; estimate 2,000 changed lines, subject to the design. Stop and ask first if work leaves those areas, needs a GitHub write outside the requested pull request, or breaks a test that pins existing wording.

Commands, in order: `/sc:recommend --plugin` for handoff plugin research; `/sc:brainstorm` for review engine use; `/sc:design`; `/sc:workflow`; `/sc:implement`; `/sc:pr-submit --monitor 3` targeting IronbellyOrg/IronClaude and base integration.

Steps, in order:

1. Research handoff plugins and extract applicable practices or reference material; brainstorm parallel agent roles, models, batching, quality, time and cost using the review components and `src/superclaude/commands/spec-panel.md` as starting points.
2. Design and plan the handoff entry point, review-engine integration, chunked parallel processing and secret protection. Inspect the v0 from #1399 before replacing it; the present checkout did not expose it.
3. Implement the approved design in the command and relevant review components. Build reusable evaluations on the existing evaluation stack. Review `.dev/eval-workspaces/shadow-model-combos/` and `.dev/eval-workspaces/tasklist-review-panel/` to choose and run at least 15 likely-best model combinations, restricted to Tier 2 and below; verify current tier mappings before selection.
4. Verify the change and submit the pull request to the named repository and base.

Drawback: parallel analysis and extensive evaluations add execution and coordination overhead. Rollback: revert the merged change and restore the previous command version.

## Test plan

- Assumption: add handoff tests under `tests/` covering large multi-chunk inputs, parallel result assembly, missing chunks, secret exclusion and review-engine invocation; an invocation test must fail without the new command or integration. Add reusable evaluation cases for handoff quality and record results for all 15 or more eligible combinations.
- Regression gate: `make test`, `make lint`, and `make verify-sync`.
- How a reviewer verifies:
  - [ ] `uv run pytest tests/review -v` passes the existing review-panel regression tests; run the new handoff test path selected by the implementation plan and verify the large-log and secret cases pass.
  - [ ] `make test`, `make lint`, and `make verify-sync` pass; `git diff --cached --name-only` lists only the allowed areas.
  - [ ] Run the reusable evaluation suite using its verified, implementation-specific invocation and inspect recorded results for at least 15 Tier 2-and-below combinations. Assumption: the exact suite command is determined during design.

<!-- sc:issue:create template=issue-feature-simple -->
