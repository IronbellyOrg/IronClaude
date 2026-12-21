---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1472TheScRe-20261220-032216
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Run release stages through the Coder pin merge

Source: ./source.md
Goal: One personal invocation starts or resumes the release through the merged Coder pin.

## Constraints
- Issue 1472 and its correction of 19 Dec govern. Use plain English without long dashes. Keep Tier 0 inherited. No real release, pin dispatch or merge during development. Only the requested fork pull request after implementation, with reuse and separate code and test line counts.
- Follow the size and shape of release, closeout, workflow and implement, not iteration planning or ClickUp. No new script, state file, design rules, stage edits, copied checks, new tests, template activation stop or fast path. Leave live behavior to rehearsal #1476. Keep all four standalone commands including post-release.

## Phase 1: Release flow

## Task 1: Connect the stages and return one result

Create src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md and its templates/result.md per issue 1472, Proposed Solution and correction. Use the stage skills and scripts/release_prep.py, not a second implementation.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:1
- Personal session only, no arguments. Use Skill with PREP_STAGE, TEST_STAGE and RELEASE_STAGE defaulting to the existing prep, testing and release commands. Use installed then project skill paths. Leave stage waits and escalation after two failed fix rounds to the stages. Start release immediately for matching RECORD ok only.
- Choose the newest unfinished prep version from GitHub and git, including worktrees. Use release.sh state, the candidate parent, record.sh check and propose. First match: integrated tag with open parent, merge or tag awaiting merge-back, open release request, verified GO, open parent, merged prep, open prep, prep checkout, fresh prep. Resume outstanding pins before new prep. Stop on uncertain reads rather than duplicate work.
- Create a temporary release-prep-YYYYMMDD worktree from origin/integration, propose there without a version and pass the selected version to prep there. Preserve prep refusals. Only remove the pipeline's own clean checkout after merge. In the background use release.sh wait with RELEASE_WAIT_SECONDS=30; after each ended=approved, pause 30 seconds before calling it again, and proceed only on ended=merged. Name closed, missing and lasting failures and stop. Each wait ends with one line and makes no writes.
- After completed release, merge-back and parent closure, use IronbellyOrg/Coder's ironclaude-upstream-monitor.yml without inputs. Match auto/ironclaude-bump- plus seven characters of the released master head. Reconcile existing requests and pending runs before dispatch and on restart, including the gap before a request appears. Wait in the background by running gh pr view <n> --repo IronbellyOrg/Coder --json state every 30 seconds (release.sh and branch-landed.sh read IronClaude, never use them for the pin), for human approval of held checks and actual merge; never approve or merge. Stop as the other waits do on closed, missing and lasting read failure. On restart find the request by branch name, merged first, then open. Stop on a failed workflow, or when this session's dispatched run (not the daily scheduled run) has ended and no merged or open request matches (read merged first), with one line naming the run link. A Coder pin already equal to the released head is done. Complete only on merged pin.
- Check the result against stage outputs on paper: status, stage, version and reason, pull requests including pin, parent, verdict, issues filed, tag, release link, human work and next in words, never a command to type. Missing evidence is not success.

## Phase 2: Personal entry point

## Task 2: Activate the pipeline from its command

Depends on: Task 1

Add src/superclaude/commands/release-pipeline.md following the activation pattern in src/superclaude/commands/release.md for the corrected personal release path of issue 1472.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:1
- Only an explicit no-argument personal invocation activates sc:release-pipeline-protocol through Skill. Arguments and worker use stop before action. Explain writes, waits, restart and the final human pin merge without duplicating stage instructions.

## Phase 3: Release guidance

## Task 3: Route maintainers to the pipeline

Depends on: Task 2

Add a row by the release rows in src/superclaude/core/HOW-WE-WORK.md and mirror it byte for byte in plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md. Add the command to docs/user-guide/commands.md and name it as the whole agent path in docs/developer-guide/release-procedure.md.

Acceptance criteria:
- Both guides and the procedure explain personal use through the merged Coder pin, not a template activation. Preserve manual and standalone paths and historical counts.
- Check tests/commands/test_routing_plugin_parity.py, tests/core/test_how_we_work_routing_table.py and tests/docs/test_release_procedure.py without changing them.

## Phase 4: Release coverage

## Task 4: Register the command and skill together

Depends on: Task 3

Add the command and skill to G06 in src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md and docs/testing/release/G06-pr-git-closeout.md per issue 1472 Test plan.

Acceptance criteria:
- Both names occur once in coverage with matching paths and step headings. Checks are safe without a live release or pin dispatch. No tests of wording or resume table.
- Run uv run pytest tests/skills/test_release_testing_coverage.py, uv run pytest, make lint, make sync-dev and make verify-sync in order. Record failures, distinguish unrelated failures and stop on a broken wording pin. Confirm only the nine named product files and managed package are for submission, no generated development copies.
