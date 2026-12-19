<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Add Ready to the issue watcher's trigger statuses. An approved, assigned, correctly labelled issue in Ready is claimed without `--stage`; its chosen pipeline governs what happens after setup.

## Problem Statement

Ready currently fails the watcher Project check, so an issue owner cannot use Ready to start a normal claim and its recommended work chain (`src/superclaude/cli/issue_watch/predicates.py:300`).

## User Story

As an issue owner, I want a Ready issue with the required approval, assignment, label and pipeline to be claimed and progressed automatically, so the selected pipeline carries the work forward.

## Proposed Solution

The pipeline is a GitHub Project item single-select field named `Pipeline`, not a label (`src/superclaude/cli/issue_watch/github.py:99-110`). The current checkout accepts Research, Spec, Plan and Debug (`predicates.py:300`); `src/superclaude/cli/issue_watch/launch.py:33-45` maps them respectively to `--stage research`, `spec`, `plan` and `debug`. Claim runs research, design or brainstorm/design, workflow, and troubleshoot respectively (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:80-81`). The closed #891 and PR #944 describe Implement work, but this checkout's watcher does not include Implement; do not assume that precedent's runtime changes are present.

Add Ready to the accepted status list and map it to a claim with no `--stage`, retaining the closed prompt validation and existing checks. A no-stage claim uses `/sc:recommend` and its next-steps chain (`refs/claim.md:80-84`). After the worktree and setup are complete, Full runs the chain through completion; Full Submit runs it and pushes the branch and submits the PR. Preserve the existing protections and the behavior of other statuses.

## Acceptance Criteria

- [ ] An open Ready issue with the required trigger label, valid approval, intended assignment and Project item is eligible for the normal claim checks; missing or invalid prerequisites do not launch a claim.
- [ ] Ready with Project Pipeline `Full` builds `/sc:issue --claim <N> --pipeline full` with no `--stage`; `Full Submit` builds `/sc:issue --claim <N> --pipeline full --submit` with no `--stage`. The existing prompt validation accepts those exact forms and rejects malformed or injected text.
- [ ] The claim performs its usual assignment, accuracy check, summary and claim comments, recommendation and next-steps preparation; worktree creation and setup precede agent execution.
- [ ] A Ready Full agent runs the recommended next steps through completed work without committing or pushing; a Ready Full Submit agent continues through commit, push and PR submission, without merging.
- [ ] Existing Research, Spec, Plan and Debug mappings and pipeline behavior remain unchanged; changed Project Status or Pipeline before launch still prevents a stale prompt from launching.
- [ ] Document and test Ready's behavior for all existing Pipeline values; preserve existing None and Worktree boundaries and safety gates.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/issue_watch/predicates.py:300`, `launch.py:33-70` and `launch.py:120-150`: eligibility, stage and pipeline mapping, prompt generation and closed validation.
- `src/superclaude/cli/issue_watch/cycle.py:1000-1037` and `:1055-1151`: claim checks, Project revalidation, and launch; `github.py:99-110`: Project field reads.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:80-84` and `templates/launch-prompt.md:11-36`: no-stage recommendation, worktree/full boundaries and submit steps. `src/superclaude/cli/issue_watch/generate.py` generates configuration, not the claim prompt; inspect for affected guidance rather than assuming it needs a change.
- `docs/designs/issue-watcher-status-pipelines.md:5-23` and `docs/designs/issue-watcher.md:21`: current status design; watcher and claim tests under `tests/issue_watch/` and `tests/skills/`.
- Quick static pass: Codegraph index_state=fresh, checked_at=2026-12-02T05:44:05Z; degraded: graph:unlisted (lookup MCP tools unavailable); Auggie unavailable. Used Glob, Grep and Read; no runtime verification.

## Related Issues/PRs

#891 is the closed Implement-status precedent; its closeout names #944 and #946 and says the full live pipeline behavior was not confirmed. Possible overlaps: #773, #770, #761, #717 and #918.

## Priority

Medium: planned feature, the planned-feature trigger in the priority rules.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Use `/sc:workflow` to plan the change against `predicates.py`, `launch.py`, `cycle.py`, the claim protocol and launch-prompt template; check the integration branch's actual state and reconcile the #891 precedent before implementation.
- Step 2: Use `/sc:implement` to add Ready eligibility and a narrowly validated no-stage prompt, preserve revalidation and existing mappings, and update `docs/designs/issue-watcher-status-pipelines.md`, `docs/designs/issue-watcher.md`, claim/launch guidance and focused watcher and claim tests. Inspect `generate.py` and change it only if it contains affected behavior or guidance.
- Step 3: Run the test plan and use `/sc:pr-submit --monitor 3` to submit the changed watcher, protocol, docs and test files against integration.

Assumption: Ready with an empty or `None` Pipeline keeps the existing `none` behavior, and Ready with `Worktree` keeps the existing approval boundary; the request specifies automatic continuation for Full and Full Submit.

## Test plan

- Tests to add or change: `tests/issue_watch/test_predicates.py`, `test_launch.py`, `test_cycle.py`, `test_security_invariants.py` and `tests/skills/test_issue_protocol.py`: exercise Ready for each pipeline, missing prerequisites, closed prompt rejection, existing stages, revalidation, no-stage recommendation, and full versus submit continuation. Use mocked GitHub, Orca and agent calls; check generated launch-prompt behavior against `templates/launch-prompt.md`.
- Regression gate: `uv run pytest`, `make lint` and `make verify-sync` must pass.
- How a reviewer verifies: run `uv run pytest tests/issue_watch/ tests/skills/test_issue_protocol.py`, then the regression gate; inspect the generated Ready prompts and mocked execution ordering. Assumption: automated tests use mocks rather than changing a live Project or opening a live PR.

<!-- sc:issue:create template=issue-feature-simple -->
