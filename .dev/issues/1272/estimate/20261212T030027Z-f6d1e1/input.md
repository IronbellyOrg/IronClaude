# [FEATURE] Require a launch-context matrix in specs, designs, plans and PRs so unsourced runtime ids are caught early

## Issue body

<!-- /sc:issue feature template (simple). Filled from the description and a standard /sc:analyze pass, without --depth. VERIFIED = source read or command run; INFERRED = conclusion from those facts; UNVERIFIED = not checked. The approach below is proposed, not approved. -->

## Feature Summary

[masked line]

## Problem Statement

The process study of issue 1263 reports that an unsourced Run id passed through specification, planning, tests and review. Its rank-1 proposal is this matrix, not a redesign of the relay (VERIFIED: `.dev/brainstorms/20261210-1263-process-rca/root-cause-report.md:62-68`; local study material, not committed).

The historical example is concrete: `.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md:39` contains `run:<id>`; its `brainstorm/merged-requirements.md:235,248-249` chooses a fresh session, uses `run:<validated run id>`, and describes the sender as not a bound worker (VERIFIED: those artifact lines were re-read; they are evidence, not commands to execute).

Today's design flow checks requirements and code consumers, while the workflow gate checks plan shape and requirement coverage. The task template also prohibits verification-only tasks without the proposed delivery-evidence exception (VERIFIED: `src/superclaude/commands/design.md:28-41`; `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:18-42`; `refs/00_mdtm_template_simple_task.md:9-23`). These checks do not themselves require an identifier source for every launch path (INFERRED from those rules). A requirement that is never written into the spec is easy for later stages to miss.

Whether a particular live automation currently receives a Run binding is UNVERIFIED in this drafting pass. This proposal does not depend on guessing that behavior.

## User Story

As a framework maintainer, I want each stage to preserve the launch state and identifier sources of the components it changes, so that a fresh or restarted session cannot pass review on assumptions that only hold for a bound worker.

## Proposed Solution

- Require a **Launch contexts** table in the brainstorm decision record and design output. Include one row per component and launch path: person, `worker-start`, automation or fresh session, restart or resume. Each row names the starting binding, every runtime id used, the command that supplies it, and the expected action for zero, one and many lookup results. Empty or "assumed" cells become HIGH open items; do not invent an id source.
- Carry the same cases forward rather than replacing them with a generic "tests pass" statement. A workflow task adding or changing a CLI verb, automation prompt, hook or agent-followed rule needs an acceptance criterion with a literal `Start state:` clause and an evidence file. Cover the relevant fresh-session, restarted, no-Run-bound, several-Runs and several-projects states. The task doing the work, or a named later delivery task, owns that evidence so task QA can check it.
- Add only a narrow exception to the MDTM prohibition: a final task running the shipped command unchanged in the named start state produces delivery evidence and is not a generic verification-only task. Keep final whole-plan verification and archiving executor-owned. Apply the same exception consistently in the quality-gate wording and both canonical template copies.
- Add **Launch contexts** to the PR template: context, result (`works`, `not run`, `not applicable`), and evidence. Every `not run` row names an issue. The reviewer compares these rows with the design and plan instead of accepting a table filled by rote.
- Assumption: preserve the matrix in the existing brainstorm requirements output as well as its decision-record presentation, rather than introducing an unrelated output format or changing return-contract fields. The current output list names `merged-requirements.md` but does not name a separate decision-record artifact (VERIFIED: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:53-60`); brainstorm and design must settle that placement before workflow.

## Acceptance Criteria

- [ ] The brainstorm decision record and design output require all matrix fields above; a blank or "assumed" id-source cell is reported as a HIGH open item, not accepted as a validated source.
- [ ] Each relevant matrix row survives into a task's `Start state:` criterion and a named evidence file. QA can trace that criterion back to the row; fresh, restarted, unbound, several-Run and several-project states cannot disappear silently.
- [ ] The MDTM template and quality gates permit the narrow shipped-command delivery-evidence task, while retaining the bans on generic verification-only tasks, plan checkboxes and status fields. Both canonical MDTM copies agree: `uv run pytest tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py -q`.
- [ ] The PR template contains the context/result/evidence table, and a `not run` result requires an issue reference. Existing base-branch wording stays valid: `uv run pytest tests/core/test_default_branch_agreement.py -q`.
- [ ] Replay rejects the existing 980 artifacts for their unsourced id and rejects 755 Task 2 and 1094 Task 3 for missing `Start state:` evidence. Historical files are not edited to make the replay pass. A corrected synthetic example passes; a source-only wording check is not the sole evidence.
- [ ] A small pipeline rehearsal with an unsourced id shows it being raised in the spec, preserved in the plan's criteria, checked through QA evidence and visible in the PR table. Save the stage outputs as task-package evidence; do not claim an unperformed live runtime test passed.
- [ ] Targeted tests, the full regression suite, lint and local sync pass, with any required test or plugin-mirror scope extension settled before those files are changed.

- [ ] An eval report under `.dev/issues/1272/` records the chosen eval points, the baseline-versus-treatment results on the pull requests that introduced the defect (fixed run count and threshold), and the result of the one-line alternative, with the decision to adopt the larger change or the one-liner, and the pasted output of the changed command run read-only against the real host (see Evaluation requirement).

## Out of Scope

- Fixing issue 1263, changing relay runtime behavior, or changing Orca Run policy.
- The study's other proposals: harness parity, reviewer-rule or rubric changes, debate mechanics, and release gates.
- A new CI workflow or changes to the PR submission skill; this issue changes the PR template and checks its use in the rehearsal.
- Rewriting old task packages or study artifacts, touching other sessions, or running live automation as part of drafting.
- Hand-editing or staging generated `.claude/` contents; embedding repository-only `src/superclaude/` lookup paths in installed primitives.

## Components Affected (from `/sc:analyze`)

Standard static analysis covered the named Markdown protocols, their callers in the workflow skill, the PR template and text-pinning tests. No source was changed and no tests or live runtime probes were run.

Codegraph: index_state=fresh, checked_at=2026-12-10T19:18:38Z; degraded: graph:unlisted. Access was CLI only, worktree_root=/home/coder/workspaces/worktrees/IronClaude/Coordinator; guarded `codegraph status` reported an up-to-date index and `codegraph --version` reported 1.6.2. Codegraph MCP lookups and Auggie tools were unavailable in this worker, so discovery, scan and dependency checks used Glob, Grep and Read.

- VERIFIED — `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:53-60`: existing spec output to carry the matrix; preserve its public output contract.
- VERIFIED — `src/superclaude/commands/design.md:28-41`: design and validation steps to require and preserve the matrix.
- VERIFIED — `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:18-42`: acceptance shape, evidence location, generic verification prohibition and full gate.
- VERIFIED — `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:9-23` and `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md:9-23`: matching authoring rules; line 18 needs the narrow exception in both copies.
- VERIFIED — `.github/PULL_REQUEST_TEMPLATE.md:29-69`: current checklist and testing section; add the launch-context evidence table without changing unrelated contribution rules.
- VERIFIED — `tests/commands/test_workflow_command.py:69-103,190-201` pins schema, installed-template equality, plugin equality, executor ownership and template shape. `tests/skills/test_workflow_criteria_citation.py:102-127` also pins criteria wording and copy equality.
- VERIFIED — `tests/skills/test_brainstorm_protocol.py:39-104` pins existing enrichment/unattended rules; `tests/skills/test_codegraph_adoption.py:357-382` pins design grounding wording; `tests/core/test_default_branch_agreement.py:17-29` pins PR-template base-branch agreement. These must remain passing or receive a deliberate, authorized update, not be weakened to hide a regression.
- INFERRED — Changing workflow refs without refreshing their tracked plugin mirrors will fail the equality guards. `make sync-dev` updates the local `.claude/` surface, not permission to change tracked plugin files. Resolve that scope limit before implementation; do not remove the guards.

## Related Issues/PRs

- #733 — OPEN; Related. Shared area: worker launch conditions. That issue adds unattended implementation and its review gate; this issue adds a launch-context matrix carried through spec, design, workflow and PR review. No shared deliverable or required dependency was established by the supplied related-issue judgement.

## Priority

Medium: planned feature, the Medium trigger in the Priority rule set; this issue adds pipeline requirements rather than repairing the separate runtime defect.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: product edits only in `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`, `src/superclaude/commands/design.md`, `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`, `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` and `.github/PULL_REQUEST_TEMPLATE.md`. Assumption: keep the product diff under 250 changed lines (an estimate, not measured). Managed workflow evidence follows the normal task-package rules. Stop and ask first if work would leave these allowed product files, require a GitHub write, or break a test that pins existing wording; in particular, get scope confirmation before changing `tests/` or the tracked plugin mirrors required by the equality tests.

[masked line]

Steps, in order:

- Step 1: In brainstorm and design, settle the matrix's exact placement and carry-forward rule in the brainstorm skill and design command. Explicitly resolve the test/plugin scope needed to satisfy existing equality guards before implementation; do not silently expand the source-only scope.
- Step 2: Add the required table and missing-source HIGH rule to those two producers. Use installed paths with the project `.claude/` fallback when a primitive looks up another primitive; the `src/superclaude/` paths here are maintainer edit locations only.
- Step 3: Update the workflow quality gate and both MDTM template copies with `Start state:`, evidence ownership and the narrowly defined delivery-evidence exception. Preserve `Covers:` criteria, portable artifact links, executor-owned final verification and existing plan shape.
- Step 4: Add the launch-context result/evidence table to `.github/PULL_REQUEST_TEMPLATE.md`; require an issue for each `not run` row. Rehearse the carry-forward chain through task QA and the PR body without adding reviewer, debate or release machinery.
- Step 5: Add or update the checks described below only within the confirmed test scope; refresh tracked mirrors only after their scope is confirmed. Run `make sync-dev`, then `make verify-sync`, targeted tests, `uv run pytest` and `make lint`. Never stage `.claude/` outputs and do not disable mirror tests to satisfy the file limit.

Drawback: every spec gains a table and reviewers must check its sources; rote entries can still hide a gap.

Rollback: revert this feature's source/template changes and any authorized associated tests/mirrors together, then run `make sync-dev` and `make verify-sync`; leave historical evidence unchanged.

## Test plan

- Tests to add or change (proposed, not existing test names): after confirming test scope, extend `tests/skills/test_brainstorm_protocol.py` with a matrix-required check covering brainstorm and design; extend `tests/commands/test_workflow_command.py` with start-state/evidence and narrow-exception cases; extend `tests/core/test_default_branch_agreement.py` with a PR-table/result/issue-reference check. A new matrix-required assertion must fail against today's source before the feature is applied. Assumption: these existing static-test suites are the smallest suitable homes; fixture-based rehearsal evidence must supplement wording pins.
- Fixture/replay cases: reject a missing id source, a blank or "assumed" source, missing zero/one/many behavior, a dropped row, missing `Start state:`, missing evidence, and a `not run` row without an issue; accept a complete corrected matrix and the shipped-command delivery-evidence task. Retain a negative case for generic verification-only work.
- Existing guards to preserve: `test_workflow_template_is_bundled_and_installed`, `test_plugin_mirror_matches_src`, `test_template_00_authoring_contract`, the criteria-citation copy/wording checks, `test_codegraph_wording_clause_is_present`, the brainstorm enrichment checks and `test_base_branch_is_the_same_everywhere`. Test or mirror edits require the scope confirmation above; no claim that the current allowlist alone can satisfy all parity guards.
- Regression gate (not run during drafting):
  - [ ] `uv run pytest tests/skills/test_brainstorm_protocol.py tests/commands/test_workflow_command.py tests/skills/test_workflow_criteria_citation.py tests/skills/test_codegraph_adoption.py tests/skills/test_primitive_dual_surface_lookup.py tests/core/test_default_branch_agreement.py -q` passes, including the authorized new cases.
  - [ ] `uv run pytest` passes the full suite.
  - [ ] `make lint` passes.
  - [ ] `make verify-sync` passes after `make sync-dev`.
- How a reviewer verifies:
  - [ ] `grep -n -E 'run:<(validated )?run[ -]?id>|run:<id>' .dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md .dev/tasks/done/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm/merged-requirements.md` locates the historical lines 39 and 248. This locator is not a validator: the matrix review must record FAIL for the old unsourced-id artifacts and PASS for the corrected synthetic example.
  - [ ] `uv run pytest tests/commands/test_workflow_command.py -q` passes the new replay/start-state cases using the 755 Task 2 and 1094 Task 3 examples. Their original plans remain unchanged; both examples lack the required `Start state:` clause (VERIFIED by reading the historical tasks; the new tests are not implemented yet).
  - [ ] `git diff -- .github/PULL_REQUEST_TEMPLATE.md` shows the required result/evidence table; the saved rehearsal PR body includes every design row and names an issue for every `not run` result. Assumption: manual cross-stage review is needed because wording pins alone do not prove the agent follows the matrix.
  - [ ] `git diff --check` passes, and `git diff --cached --name-only` contains only the confirmed feature scope plus normally staged managed-task artifacts, with no `.claude/` files. The test, lint and sync commands above are green.

## Evaluation requirement (set by the owner, 2026-12-10)

Before this issue's plan is final, the claimant (the agent that plans and implements it) must do three things and record them in an eval report under `.dev/issues/1272/` (not in the product diff unless the plan says so):

1. **Choose the eval points.** Decide where in the implementation an eval is worth running: after each gate is added (brainstorm and design record, workflow `Start state:` criterion, QA trace, PR template), and once end to end. Say why each point was chosen or skipped.
2. **Design evals that show the change works consistently, not once.** Each eval has a baseline arm (today's skills and templates) and a treatment arm (the change), several runs per arm with the number of runs and the pass threshold fixed before running, and a pass condition that can be checked from the output: the unsourced runtime id is raised at the spec stage, kept as a `Start state:` criterion by the plan, and cited as unexercised or exercised at QA and in the PR table. Run them on the artifacts of the pull requests that introduced the defect: #1090 (issue 980 plan), #1111 (980 implementation), #977 and #988 (issue 755), #1095 and #1100 (issue 1094). The baseline arm must miss the id on those artifacts and the treatment arm must catch it, or the change has not shown its effect. Use the repo's existing eval tooling where it fits (for example `/sc:cli-eval`), otherwise a replay script.
3. **Test the simpler alternative.** For each gate, also eval the cheapest possible version: one line added to an existing prompt, question bank or checklist (for example one question in the reviewer template or the brainstorm question bank: "where does each runtime id come from in a fresh, unbound session?"). Use the same arms, runs and threshold. Adopt a full table or gate only where the one-line version measurably fails; where the one-liner passes, ship the one-liner and record why the larger change was not needed. A gate that adds review cost without beating the one-liner is dropped.

4. **Run the changed command against the real host before calling it done.** Whatever this issue adds or changes that reads live Orca or ledger data, run it read-only once against the real host (no send, no bind, no write) and paste the exact output in the eval report. Fake-backed tests cannot show real-data shapes: on issue 1263 the first fix passed 2,436 tests and still failed live, because the real `orca orchestration run-list --json` holds a row with id `run_legacy_local` that no fixture had. Record any real shape found as a fixture. Eval this gate as one more one-line alternative, and keep it whether or not the larger change is adopted.

[masked line]

## Comments

### Comment 1

## Template adherence audit

Part of the audit of the last 15 issues in #1301 (issue template consistency). Scored on 2026-12-11 against one shared framework: the expected template is picked first, then six areas are scored out of 100. The framework and the full report are in #1301.

- Title: [FEATURE] Require a launch-context matrix in specs, designs, plans and PRs so unsourced runtime ids are caught early
- Author: ironbelly
[masked line]
[masked line]
- Score: 98/100 (grade A)

| Dimension | Points | Score | Why (cite the heading or line) |
|---|---|---|---|
[masked line]
| D2 Required sections present | 30 | 30 | 11/11 present (Feature Summary, Problem Statement, User Story, Proposed Solution, Acceptance Criteria, Out of Scope, Components Affected (from `/sc:analyze`), Related Issues/PRs, Priority, Fix approach, Test plan); missing: none |
| D3 Naming and order | 10 | 10 | No renamed headings and none out of order. The extra section sits after Test plan and does not move any template heading. |
| D4 Placeholders resolved | 15 | 15 | No leftover `<...>` text, `{{...}}`, copied REQUIRED or empty sections. "Not known yet" is not used, so it is not misused in Priority, Fix approach or Test plan. |
| D5 Required content rules | 15 | 15 | a ok ("Medium: planned feature, the Medium trigger in the Priority rule set; ..."), b ok (every Acceptance Criteria item is a checkbox, most with a proving command), c ok (Fix approach has Commands in order, five ordered steps and allowed files; Test plan names pytest, make lint and make verify-sync commands), d ok (#733 with state OPEN and the overlap), e ok ([FEATURE] prefix present) |
| D6 No unexplained extras | 10 | 8 | One extra top-level section: "## Evaluation requirement (set by the owner, 2026-12-10)". The template has no such section. It is explained in the body (owner-set), but the rubric deducts 2 for any section the template lacks. |

## Deviations
- Extra top-level section "## Evaluation requirement (set by the owner, 2026-12-10)" after "## Test plan", placed before the closing marker.
- An extra last Acceptance Criteria checkbox ("An eval report under `.dev/issues/1272/` ...") sits after a blank line and points to the extra section. It is inside a template section, so it is not scored separately.
- "## Components Affected" opens with a paragraph on codegraph state and tool availability before the tagged list. The template allows only the tagged list of paths. Not scored by the rubric.
- The leading HTML comment was replaced with a custom one (drafting note, tag legend). Not scored; the closing marker is intact.
- The extra section says "do three things" and then lists four items. Wording slip, not scored.

## Notes
- To reach 100: move the "Evaluation requirement" content into Acceptance Criteria, Fix approach or Test plan, or file it as a separate issue or comment.
- Otherwise the issue follows the template closely; no other fix is needed.

<!-- template-audit:v1 -->

## Merged pull requests

- #1314 | issue-watch discovery counts | 2026-12-11T21:56:18Z | none
- #1313 | helper-sized Pragmatic style | 2026-12-12T01:18:43Z | none
- #1312 | worker Stop guard | 2026-12-11T21:46:07Z | none
- #1311 | frozen-head PR submission | 2026-12-11T22:11:50Z | none
- #1310 | recurring jobs fresh-process tests | 2026-12-11T22:05:12Z | none
- #1308 | reflect type annotations | 2026-12-11T22:10:56Z | none
- #1307 | closeout terminal release | 2026-12-11T22:03:58Z | none
- #1306 | branch protection decision draft | 2026-12-11T20:13:41Z | none
- #1304 | backward transcript scan | 2026-12-11T18:53:54Z | none
- #1303 | peer coordinator evidence | 2026-12-11T18:19:29Z | none
- #1300 | stale unjoined transcript coverage | 2026-12-11T15:59:59Z | none
- #1299 | issue-watcher gap updates | 2026-12-11T15:44:01Z | none
- #1297 | closeout reference correction | 2026-12-11T14:42:34Z | none
- #1295 | research annual branch check | 2026-12-11T17:09:45Z | none
- #1294 | closeout settlement refactor | 2026-12-11T13:08:53Z | none
- #1293 | issue-watcher review items | 2026-12-11T13:08:14Z | none
- #1292 | closeout wording correction | 2026-12-11T12:15:25Z | none
- #1291 | join workers to transcripts | 2026-12-11T12:14:58Z | none
- #1290 | staging parity script | 2026-12-11T14:42:12Z | none
- #1289 | ccsession Orca tab entry | 2026-12-11T02:46:49Z | none
- #1288 | observer documentation corrections | 2026-12-11T02:18:11Z | none
- #1287 | staging ruleset and roles | 2026-12-11T14:41:45Z | none
- #1286 | staging safety floors | 2026-12-11T14:41:54Z | none
- #1283 | branch roles file and reader | 2026-12-11T01:10:15Z | none
- #1280 | observer real-traffic validation | 2026-12-11T01:09:37Z | none
- #1274 | find project's Run when unbound | 2026-12-10T21:06:25Z | none
- #1265 | swarm saved references | 2026-12-10T20:05:50Z | none
- #1260 | model tier update | 2026-12-10T22:12:23Z | none
- #1259 | larger transcript scan | 2026-12-10T20:02:12Z | none
- #1258 | post-release documentation | 2026-12-10T20:03:02Z | none
- #951 | adversarial scoring validation | 2026-12-10T20:06:33Z | none

## Commits

(none)
