<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Build an IronClaude project setup script that inventories and configures the GitHub and local project requirements for IronClaude/Coder agentic workflows, including repeat runs when requirements change.

## Problem Statement

A new project needs the right GitHub configuration and local integration before all IronClaude/Coder agentic workflows can work. The project owner needs to know what is missing and how to complete setup.

## User Story

As a project owner, I want a setup script that finds and helps configure missing requirements, so that a new project can work with all IronClaude/Coder agentic workflows.

## Proposed Solution

- Build an inventory of all required GitHub configurations and settings for IronClaude/Coder and report what is missing in the project or repository where the script runs.
- Run the commands needed to configure, create or set up missing pieces, including a GitHub Project with statuses such as Plan, Implement and Debug, issue labels and custom fields.
- Include general best-practice GitHub workflows that are important to the process but not hyper-specific to IronClaude or Coder, and issue templates.
- Display a runbook based on the findings. After the user completes the listed items, offer a confirmation step, verify completion, and proceed to finalization, completion and sign-off.
- Make the script safe to run again after project or repository configuration requirements change. Update the watcher and any other local scripts needed to work with the new project.

## Acceptance Criteria

- [ ] The script inventories the GitHub settings and configurations required for IronClaude/Coder workflows and reports missing items for the project or repository where it runs.
- [ ] It runs the commands needed to configure or create missing pieces, including Project statuses such as Plan, Implement and Debug, labels and custom fields.
- [ ] It includes general process and best-practice GitHub workflows that are not hyper-specific to IronClaude or Coder, and issue templates.
- [ ] It displays a findings-based runbook, offers user confirmation after the items are completed, verifies completion, and then finalizes and signs off.
- [ ] It can be safely rerun when project or repository requirements change.
- [ ] The watcher and any other necessary local scripts are updated to work with the new project, with the objective that all IronClaude/Coder agentic workflows work immediately after setup.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/issue_watch/repo_init.py` already creates the trigger label on first run and checks, but does not create, the organization `Approved` field and its `Yes` option. `src/superclaude/cli/issue_watch/defaults.py` names the `issue-watch:trigger` label.
- `src/superclaude/cli/issue_watch/predicates.py` currently allows watcher dispatch for Project Status values Research, Spec, Plan and Debug; Implement is a requested example, not a currently allowed trigger. `src/superclaude/cli/issue_watch/github.py` reads Project Status and Pipeline fields.
- `src/superclaude/skills/sc-issue-protocol/refs/labels.md` describes `enhancement` and `bug` labels, issue types and the organization Complexity field with Simple, Medium and Complex options; the skill does not create those classifications. Its issue templates are in `src/superclaude/skills/sc-issue-protocol/templates/`.
- Existing guidance is in `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md` and `docs/designs/issue-watcher-zero-setup-coder-handoff.md`; the latter describes Coder-side cron and coordinator responsibilities.
- Existing examples to assess, not automatically copy, are `.github/workflows/test.yml`, `.github/workflows/boundary-guard.yml`, `.github/workflows/contract3-generator-constraint-lint.yml` and the templates under `.github/ISSUE_TEMPLATE/`. Installation code includes `src/superclaude/cli/install_user_setup.py`.
- Quick pass: codegraph index_state=fresh, checked_at=2026-12-02T18:08:36Z; degraded: graph:unlisted (MCP lookup tools unavailable). Auggie unavailable; used Glob, Grep and Read.

## Related Issues/PRs

Related, not confirmed duplicates: [#773](https://github.com/IronbellyOrg/IronClaude/issues/773) (watcher issue setup), [#1057](https://github.com/IronbellyOrg/IronClaude/issues/1057) (Ready trigger), [#818](https://github.com/IronbellyOrg/IronClaude/issues/818) (launched-session permissions), [#815](https://github.com/IronbellyOrg/IronClaude/issues/815) (poll permissions), [#812](https://github.com/IronbellyOrg/IronClaude/issues/812) (GitHub throttling), [#655](https://github.com/IronbellyOrg/IronClaude/issues/655) (watcher), [#761](https://github.com/IronbellyOrg/IronClaude/issues/761) (watcher gaps), and [#1062](https://github.com/IronbellyOrg/IronClaude/issues/1062) (recoverable launch).

## Priority

Medium: planned feature; no current broken command or blocked work is established.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:brainstorm` (compare how to build it; do not choose an approach in advance), `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Compare approaches and inventory requirements across `src/superclaude/cli/issue_watch/`, `src/superclaude/skills/sc-issue-protocol/`, the watcher design and Coder handoff documents, and existing GitHub workflows and issue templates.
- Step 2: Plan and implement the selected setup flow, runbook, confirmation, verification, repeat-run behavior and needed watcher/local-script integration; assess existing installer code in `src/superclaude/cli/install_user_setup.py` for reuse. Assumption: the implementation location and exact workflow selection will be decided during brainstorming, not predetermined.
- Step 3: Verify the setup and regression gates, then submit the change using the ordered commands above.

## Test plan

- Tests to add or change: Assumption: add automated tests alongside the selected implementation covering missing and existing settings, required Project fields and statuses, runbook and confirmation, verification failure, repeat runs and watcher/local integration; include a manual setup walkthrough where a GitHub operation cannot be safely simulated.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync` must pass.
- How a reviewer verifies: run the regression gate and the new focused tests; inspect a safe test project walkthrough to confirm missing items are reported and addressed, confirmation is checked before sign-off, and a repeat run does not duplicate or damage existing configuration. Assumption: a suitably isolated test project and authorized operator are available for any live verification.

<!-- sc:issue:create template=issue-feature-simple -->
