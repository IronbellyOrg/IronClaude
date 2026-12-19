# [FEATURE] Tasklist that fails its second review after a regeneration gets a surgical fix, not another regeneration

## Issue body

<!-- /sc:issue feature template (simple) -->

## Feature Summary

Change the process for fixing task lists that fail review. The request is: “If it is regenerated once and fails the 2nd review, the next fix phase should be surgical, not another regen”.

## Problem Statement

The owner describes the current process as: “After a tasklist fails with more than a threshhold of blockers it is regenerated.” A further failed review after regeneration should lead to surgical repair instead of another regeneration.

## User Story

As the owner, I want “the next fix phase” to “be surgical, not another regen” after the described second review fails.

## Proposed Solution

“If it is regenerated once and fails the 2nd review, the next fix phase should be surgical, not another regen”.

## Acceptance Criteria

- [ ] After a tasklist is regenerated once and fails the second review, the next fix phase is surgical, not another regeneration.
- [ ] VERIFIED current routing and its exceptions are reconciled with the requested behavior, including the more-than-six-blocker rule and regeneration cap (`src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:65-111`).

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- VERIFIED `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:15-23`: normally four or more blockers, six HIGH labels, or ten Medium findings route to regeneration when blockers exist; three or fewer blockers, at most five HIGH labels and at most nine Medium findings route to surgical repair.
- VERIFIED `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:65-111`: more than six blockers normally override the already-regenerated flag and regenerate until a counter of three; at the cap they escalate. For six or fewer blockers, another regeneration route after a regeneration escalates rather than regenerates. An explicit owner order with a forced route is an exception.
- VERIFIED `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:39-57`: surgical repair uses a copy and allows at most two fix cycles, three reviews total. `src/superclaude/agents/workflow-reviser.md:19-35` confines the reviser to blocking findings and one finding per edit.
- VERIFIED `src/superclaude/skills/sc-workflow-protocol/SKILL.md:97-103` owns Wave 4R; `tests/skills/test_workflow_remediation.py:20-48` and `:63-112` pin routing and its exceptions.
- VERIFIED installed `/home/coder/.claude/skills/sc-tasklist-protocol/SKILL.md:12-16` describes a separate roadmap-to-tasklist generator; its relationship to this repair request requires investigation, not an assumed change.
- Codegraph: index_state=fresh, checked_at=2026-12-12T03:23:42Z; degraded: graph:unlisted. MCP lookup tools and Auggie were unavailable; the pass used Grep, Glob and Read. Tests were not run.

## Related Issues/PRs

- #1272 (OPEN): Related; both concern planning and review, but #1272 addresses launch-context coverage rather than repair after a failed tasklist review.

## Priority

Medium: planned feature to change the review-repair process.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration (Assumption: use the project’s usual integration branch).

Allowed files: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, `src/superclaude/commands/workflow.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_workflow_remediation.py`, `tests/skills/test_worker_contract.py`; estimated limit 200 changed lines (Assumption: this is sufficient). Stop and ask first if a change would leave these files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: reconcile the request with the more-than-six-blocker standing rule and escalation path in `remediate.py`, `refs/remediation.md` and `WORKER-CONTRACT.md`; resolve any conflict before implementation. Assumption: the requested surgical phase applies even when the second review has more than six blockers.
- Step 2: update routing and applicable protocol/command wording, then extend `tests/skills/test_workflow_remediation.py` and any affected contract test. Preserve copy-only surgical repair, review gates, and safe handling of unresolved blockers.

Drawback: surgical repair of many blockers can require substantial targeted work. Rollback: revert the routing, protocol and test changes together.

## Test plan

- Tests to add or change: `tests/skills/test_workflow_remediation.py`, including a post-regeneration failed review with seven blockers that expects surgical rather than regenerate and thus fails on current code; cover four to six blockers, clean review, forced routes and cap interactions. Update `tests/skills/test_worker_contract.py` if the standing wording changes.
- Regression gate: `uv run pytest`, `make lint`, `make verify-sync` (Assumption: sync generated development mirrors before the sync check if source primitives change).
- How a reviewer verifies:
  - [ ] `uv run pytest tests/skills/test_workflow_remediation.py tests/skills/test_worker_contract.py` passes, including the post-regeneration cases.
  - [ ] `uv run pytest`, `make lint`, and `make verify-sync` pass; `git diff --cached --name-only` lists only the allowed files and any required task package files.

## Addition 2026-12-12 (owner): Medium findings get their own surgical pass

Owner request, in the owner's words: "By default now those should get fixed but separately to the blockers." and "once review passes and there are no more blockers but there are medium issues present in the task list then a surgical remediation is performed to eliminate those and then one final review. But only after the blockers have been removed and the tasklist rereviewed." The blocker process in this issue stays exactly as proposed above. (The request's last sentence names "issue 1309"; 1309 is a different issue, so this reads it as this issue, 1319. Please correct if wrong.)

### What the code does today (VERIFIED, read on origin/integration, 2026-12-12)

- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:3` and `:19` (routing row 1): with no blocking findings the route is `none`, and "Medium and Note findings stay in the review report as follow-up candidates ... and never start a fix pass".
- `refs/remediation.md:66`: the reviser must "leave Medium and Note findings alone"; `src/superclaude/agents/workflow-reviser.md` confines it to blocking findings.
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:106`: Medium count only matters for routing a blocked plan (`medium <= 9` keeps it surgical; ten or more regenerates).
- So today a plan with zero blockers and any number of Medium findings is published as it stands.

### Requested behaviour

1. Blockers first. Any blocker is handled by the process above (regenerate past the threshold, surgical after a regeneration), unchanged.
2. Only when the re-review shows no blockers and Medium findings remain: one surgical pass that repairs those Medium findings (on a copy, as for blockers), then exactly one final review.
3. The Medium pass never starts while a blocker is open, and never replaces the re-review of the blocker fixes.
4. Owner answer 2026-12-12 on the thresholds: a regeneration happens only as the result of the FIRST review. If the first review finds ten or more Medium findings, the plan is regenerated. After a regeneration, the second review never causes another one: even with ten or more Medium findings, or more than six blockers, the next fix is surgical. The cap of three regenerations for more than six blockers (`REGEN_CAP`, `remediate.py:68`) therefore no longer applies after the first review.
5. Owner answer 2026-12-12: the Medium pass and its final review sit outside the cap of 2 fix cycles and 3 reviews, and the Medium pass runs at most once. A new blocker found in the final review goes back through the blocker process within the existing caps; further Medium findings there are reported, not fixed again.
6. Owner answer 2026-12-12: the Pragmatic output style (and every other copy of the rule) says a Medium finding "never triggers a fix pass"; that wording must change to match, see the next section.

### Acceptance criteria (added)

- [ ] A reviewed plan with zero blockers and one or more Medium findings routes to a Medium-only surgical pass instead of `none`.
- [ ] That pass runs only after the blocker process has finished and the tasklist has been re-reviewed with no blockers.
- [ ] The Medium pass is followed by exactly one final review.
- [ ] The blocker process described in this issue is unchanged by the Medium pass.
- [ ] Plans with zero blockers and zero Medium findings still route to `none`.
- [ ] Regeneration is chosen only after the first review (four or more blockers, six or more HIGH labels, ten or more Medium findings, or more than six blockers). After a regeneration, every later review routes to a surgical pass, never to another regeneration, whatever the counts.
- [ ] The wording "Medium finding ... never triggers a fix pass" in `src/superclaude/output-styles/pragmatic.md` (lines 319 and 323) is changed to say that a Medium finding is repaired in the separate Medium pass of the workflow plan review, after the blockers are gone.
- [ ] The other copies of that wording listed under Fix approach (added) are changed to match, or each is explicitly left alone with a reason (see the open point below).

### Fix approach (added)

Files in addition to the allowed list above: `src/superclaude/agents/workflow-reviser.md` (it must be allowed to repair Medium findings, but only when the brief says it is the Medium pass), and `tests/agents/test_workflow_reviser_readonly.py` (VERIFIED to exist and to be about the reviser; UNVERIFIED whether it pins the "blocking findings only" scope, the file was not read). The earlier estimate of 200 changed lines is likely too small once the Medium pass is added (Assumption).

- Step A: change routing row 1 in `refs/remediation.md` and `route()` in `remediate.py` so zero blockers with at least one Medium gives a Medium-only surgical result (a new route value or an equivalent flag; the plan decides which).
- Step B: update the reviser brief at `refs/remediation.md:66` and `workflow-reviser.md` so the reviser edits Medium findings only in the Medium pass.
- Step C: sequence it in `SKILL.md` Wave 4R: blocker cycles first, then at most one Medium pass, then one final review.

Copies of the "Medium never triggers a fix pass" wording (VERIFIED by search on origin/integration, 2026-12-12; the installed `~/.claude/output-styles/pragmatic.md` is an install copy of the first one, so edit `src/` and reinstall, never the installed file):

- `src/superclaude/output-styles/pragmatic.md:319,323` (owner-required)
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:3,19` and its mirror `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md:19` (the routing rule this issue changes)
- `docs/designs/surgical-remediation.md:45` and `docs/developer-guide/review-severity-rule.md:25`
- `src/superclaude/agents/reflect-reviewer.md:120`, `src/superclaude/agents/rf-qa.md:109`, `src/superclaude/agents/rf-qa-qualitative.md:109`
- `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md:12`, `doc_code_analyst_qa_prompt.md:28`, `documentation_expert_qa_prompt.md:29`, `recruiting_expert_qa_prompt.md:28`
- `src/superclaude/templates/documents/agent_template_qa.md:162`, `skill_template.md:830`; `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:645`, `02_mdtm_template_complex_task.md:656`
- `tests/skills/test_implement_severity_static.py:509` pins "never starts a fix pass" for the separate `/sc:implement` severity model.

### Decisions (all owner-confirmed 2026-12-12; no open assumption remains)

- Owner-confirmed: Medium findings do still count toward the first-review route (ten or more regenerates), and the Medium pass and caps are as in items 4 and 5 of Requested behaviour.
- Owner-confirmed ("Yes", 2026-12-12): a first review with ZERO blockers and ten or more Medium findings also regenerates, as the owner's sentence "if the first review finds 10 or more mediums then yes, regen" reads literally. It does not go to the Medium surgical pass.
- Owner-confirmed ("Yes", 2026-12-12): the shared severity wording changes together, for workflow plan review, in the files listed above. The `/sc:implement` severity model (`tests/skills/test_implement_severity_static.py:509`) keeps its own rule and is not changed here. UNVERIFIED: that every listed copy is the same rule; the plan must read each one before editing it and leave alone any that serves a different review loop, with a reason.

### Test plan (added)

- Add cases to `tests/skills/test_workflow_remediation.py` (existing routing tests at `:20-48` and `:63-112`): zero blockers and three Medium findings routes to the Medium pass (fails on current code, which returns `none`); zero blockers and zero Medium still returns `none`; one blocker plus Medium findings routes by the blocker rule and not to the Medium pass.
- Add a reviser-scope test: the reviser brief for a blocker pass still excludes Medium findings, and the Medium pass brief includes them.
- Add routing cases for the thresholds: first review with ten Medium findings regenerates; second review after a regeneration with ten Medium findings, or with seven blockers, returns surgical (fails on current code, which regenerates up to three times for seven blockers); a second review with zero blockers and Medium findings returns the Medium pass.
- Update the tests that pin the old wording, starting with `tests/skills/test_workflow_remediation.py:63-112` and any test that reads `pragmatic.md` or the shared severity sentence (search `tests/` for "never triggers a fix pass" and "never start a fix pass").
- Gate: `uv run pytest tests/skills -q`, `make lint`, `make verify-sync`.

[masked line]

## Comments

(none)

## Merged pull requests

- #1335 | feat(engine): start the sweep worker in / with an explicit checkout root | 2026-12-13T02:28:49Z | docs/developer-guide/sweep-engine.md, src/superclaude/cli/engine/{cli,contract,state,worker}.py, src/superclaude/cli/sweep/{commands,module}.py, tests/engine/{fake_modules,test_callsite_inventory,test_cli,test_state_record,test_worker}.py, tests/sweep/test_module_stages.py
- #1334 | docs(issue-1209): record the live check V-1 result | 2026-12-12T23:00:01Z | none
- #1325 | feat(engine): Sweep Engine stage 1, one engine for run frequency and shared functions (issue 1210) | 2026-12-12T19:46:15Z | docs/developer-guide/sweep-engine.md, plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/cli/asks/, src/superclaude/cli/engine/
- #1318 | fix(contract): count a coordinator's relay of the owner's own words as a Ruling (#1078) | 2026-12-12T12:35:48Z | none
- #1320 | fix(pr-submit): hold the merge guard for the whole run, not only while a fix cycle runs (issue 1047) | 2026-12-12T06:04:51Z | none
- #1317 | docs(contract): WC-18 states no unverified peer discovery route or reply wait (issue 1302) | 2026-12-12T03:45:05Z | plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/core/HOW-WE-WORK.md, src/superclaude/core/WORKER-CONTRACT.md, tests/core/test_how_we_work_routing_table.py, tests/skills/test_worker_contract.py

## Commits

- 8504c4e0940cb2be1c525739255aa6ee14c5ad93 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- ccf0bcb7822ba73605535c4d5489a4fa366b02f5 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 08ff6e08ded413c3948a62febb12f339353ae1b6 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 047ecc0d3d3b004648215ab9f929f94daccb9ccc | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 14fa99cf729feddea5aee574fa3ebb3de22f866e | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- f29ba4fe2ce2ca1e1799993d9c903f87fa92d9de | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- d56b1a9c986436badf97c0806e02fc8301ed2b74 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 70fcd3bc17cc563ce839dae0cd5e8fdb29fafaa9 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 66c6385d3e9f71ad7adfa61ff9c6c8cb504dc67a | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 1969fe6010375d099d232ccac134f0476902174f | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- 4aeeda133dd5bf6f4cd7072a97ab2c498e68f02e | src/superclaude/cli/engine/worker.py, tests/engine/fake_modules.py, tests/engine/test_worker.py
- 172055cc00c0eb0a11dc131f33b9618fc8cd6b2f | src/superclaude/cli/engine/worker.py, tests/engine/fake_modules.py, tests/engine/test_worker.py
- 3e0ddb52cf17d3524be155db363cfdb970c1c3d2 | src/superclaude/cli/engine/schedule.py, src/superclaude/cli/engine/worker.py, tests/engine/fake_modules.py, tests/engine/test_cli.py, tests/engine/test_schedule.py, tests/engine/test_worker.py
- ab261a66b4df8fcd5894ba8b9586fd7a65b74986 | src/superclaude/core/WORKER-CONTRACT.md, tests/skills/test_confirmation_channels.py
- 0c918ee00de5ec6016e9d926e6dc0a243dedbe11 | docs/developer-guide/sweep-engine.md, plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/cli/asks/{commands,module,policy,relay,store}.py, src/superclaude/cli/engine/{__init__,allowlist,cli,clock,contract,orca,registry,schedule,state,worker}.py, src/superclaude/cli/main.py, src/superclaude/cli/sweep/{commands,contract,ledger,module,probes}.py, src/superclaude/commands/sweep.md, src/superclaude/core/HOW-WE-WORK.md, tests/asks/, tests/engine/, tests/sweep/
- d181687de4712e401b2397e2800f9ce3f4f736e4 | src/superclaude/pr_submit/merge_guard.py, src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md, tests/pr_submit/test_merge_guard.py, tests/pr_submit/test_merge_guard_scenarios.py
- b83cead0fde69cf8031c4eb1e211d5653004aaf9 | docs/user-guide/commands.md, src/superclaude/pr_submit/merge_guard.py, src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md, tests/pr_submit/test_merge_guard.py, tests/pr_submit/test_merge_guard_protocol.py, tests/pr_submit/test_merge_guard_scenarios.py
- 1c974cd46524c5a50bfc5d38a2d0cea1fe191fc1 | tests/skills/test_confirmation_channels.py
- 5a82907f475b4d1606bf9d8ffa6da9f12bff1e03 | plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md, src/superclaude/skills/sc-implement-protocol/refs/ledger.md, tests/skills/test_confirmation_channels.py
