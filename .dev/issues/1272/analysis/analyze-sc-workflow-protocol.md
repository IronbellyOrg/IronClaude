# Analysis for #1272: sc-workflow-protocol and the other paths the launch-context matrix touches

Scope: `src/superclaude/skills/sc-workflow-protocol` (main path), plus `src/superclaude/skills/sc-brainstorm-protocol`, `src/superclaude/commands/design.md`, `src/superclaude/templates/workflow`, `.github/PULL_REQUEST_TEMPLATE.md`, their plugin mirrors and the tests that pin them. Depth: deep. Focus: architecture and quality (static only; nothing was run, nothing was changed). Checked against `origin/integration` at 842234ac7 on 2026-12-12.

Codegraph: index_state=unavailable, checked_at=2026-12-12; degraded: graph:none (the codegraph tools are not available to this worker; every step used Glob, Grep, Read and `git show origin/integration:<path>`).

## 1. What the change must reach (verified)

| # | Surface | Where it is today | What 1272 changes there |
|---|---|---|---|
| 1 | Brainstorm output | `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:53-60` lists `seed-brief.md`, `merged-requirements.md`, enrichment, adversarial artifacts, `return-contract.yaml`. No decision-record artifact is named in `src/` or `plugins/` (`brainstorm-decision.md` exists only in the 980 task package). No plugin mirror of this skill exists. | Add the Launch contexts table to the merged requirements (the only spec output) or define a decision record; this placement is an open design question. |
| 2 | Design flow | `src/superclaude/commands/design.md:28-41` (Behavioral Flow: Analyze, Plan, Design, Validate, Document). No launch, binding or start-state wording anywhere in the file. `plugins/superclaude/commands/design.md` is not byte-equal to it (the plugin copy is about 49 lines shorter), so no equality test covers it. | Add the table to the Document step and the missing-source HIGH rule to Validate. |
| 3 | Workflow gate | `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:18-42` holds body shape, evidence location, schema-min and the final-verification ownership rule. Plugin mirror: `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`. | Add the `Start state:` clause rule for CLI verbs, automation prompts, hooks and agent-followed rules, and the evidence-file rule. |
| 4 | Task authoring template | Line 18 of the template: `No separate "verify X" tasks ... no status field, checkbox, or verification-only task.` Three byte-compared copies: `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`. | Add the narrow shipped-command delivery-evidence carve-out in all three. The issue names two copies; the third is guarded by `test_plugin_mirror_matches_src`. |
| 5 | PR template | `.github/PULL_REQUEST_TEMPLATE.md:29-69` (Checklist at 29, Testing Methods at 60, Notes at 68). No launch-context table. No mirror. | Add the context x result x evidence table; `not run` rows name an issue. |
| 6 | PR submission | No file under `src/superclaude/skills` or `src/superclaude/commands` mentions `PULL_REQUEST_TEMPLATE` (no `git grep` hit). The root-cause report (lens 06) says PR bodies skip the template. | Nothing in scope changes this. The issue's Out of Scope bars edits to the PR submission skill, so the PR table has no enforcement path other than a reviewer reading it. See finding F2. |

## 2. Tests that pin the surfaces (verified, read at origin/integration)

- `tests/commands/test_workflow_command.py:79` `test_workflow_template_is_bundled_and_installed` (bundled template bytes equal `src/superclaude/templates/workflow/` copy and the installed copy); `:93` `test_plugin_mirror_matches_src` (every `*.md` in the workflow skill folder, plus `commands/workflow.md`, equal the plugin copy byte for byte); `:190` `test_template_00_authoring_contract`.
- `tests/skills/test_workflow_criteria_citation.py:102-106` `test_the_template_rule_is_in_the_skill_ref_and_the_template_copy` (rule text and a `Covers:` example in both copies).
- `tests/skills/test_codegraph_adoption.py:357-381` pins design.md wording clauses (`test_codegraph_wording_clause_is_present`).
- `tests/core/test_default_branch_agreement.py:17` `test_base_branch_is_the_same_everywhere` (reads the PR template); touched once since the issue opened, in a regex (commit 8831e170a, issue 1268), no change to what it pins.
- `tests/skills/test_brainstorm_protocol.py` and `tests/skills/test_primitive_dual_surface_lookup.py` exist (line ranges in the issue not re-read).
- Nothing in `tests/` mentions "verification-only" except one reflect fixture, so the carve-out wording is protected by the template-equality guards and the rule-text test, not by a rule-specific test.

## 3. Findings

Severity scale: High (blocks a correct plan), Medium (changes the plan), Low (note).

- **F1 (High): three copies of the MDTM rule, not two.** The issue and its Fix approach say "both canonical template copies". The plugin mirror is a third byte-compared copy. A plan that edits two files fails `test_plugin_mirror_matches_src` and (for the skill ref versus bundled template) `test_workflow_template_is_bundled_and_installed`. The plugin edit is also exactly the scope question the issue says to confirm before changing tracked mirrors. Recommendation: settle in the brainstorm that the three workflow files change together (and `quality-gates.md` with its plugin copy), and that this is a tracked-plugin edit needing owner confirmation.
- **F2 (High): the PR table has no enforcement path.** No code path or skill fills `.github/PULL_REQUEST_TEMPLATE.md`; `/sc:pr-submit` is excluded by the issue's scope. A table in the template is only read if the author or reviewer opens it. Recommendation: the brainstorm should decide whether the PR gate is a reviewer instruction (cheap, may be the "one-liner" the evaluation compares against) or a change to the submit skill (needs a scope change).
- **F3 (Medium): the "decision record" has no producer.** The brainstorm skill writes `merged-requirements.md`; "decision record" exists only as a task-package file name. The issue admits this as an assumption. Recommendation: place the matrix in `merged-requirements.md` (Wave output) and in the design output, and say so in the design record.
- **F4 (Medium): the PR-table and plan gate depend on existing work at 755 and 1094.** Replay inputs verified: 755 Task 2 (`.dev/tasks/done/TASK-WF-remediationSourc-20261201-052014/...md:39,45`) names `run-current` and has no `Start state:`; the 1094 plan's Task 3 (`.dev/tasks/done/TASK-WF-planTheFixForIss-20261202-184542/...md:56-70`) does not itself contain `run-current` (it is on lines 34 and 45 of the plan), so a replay rule keyed on the literal `run-current` would miss it. Key the replay on the missing `Start state:` clause for a task that changes an agent-followed rule. No file under `.dev/tasks/` on `origin/integration` contains `Start state`, so the "fails on existing artifacts" requirement holds for every plan.
- **F5 (Medium): the replay command is only precise on two files.** `grep -n -E 'run:<(validated )?run[ -]?id>|run:<id>'` over the whole 980 `artifacts/` folder hits 8 files (the two named plus the debate transcript, invariant probe, merge log, merged output, refactor plan, return contract). Name the two files in the replay.
- **F6 (Medium): 1271 handed two runtime items to this issue.** `docs/developer-guide/lifecycle-matrix.md:40` (a one-Run ledger delivered to a Run other than the terminal's bound Run) and `:61` (the real automation's environment and launch folder). They are runtime facts, outside this issue's stated scope (no relay or Orca policy change). Treat them as worked rows for the matrix and replay data, or file them separately; do not quietly absorb a relay fix here.
- **F7 (Low): the lifecycle matrix is a ready example.** `docs/developer-guide/lifecycle-matrix.md` ("The seven rows") already has launch path rows (control, fresh session, restart, unbound, one Run, several Runs, several projects) with input, expected result and test case. It maps onto the issue's five `Start state:` values and can seed the "corrected synthetic example".
- **F8 (Low): the evaluation requirement is large and unscoped in cost.** Four items (eval points, baseline versus treatment on six historical pull requests, one-line alternative per gate, a real-host read-only run). The issue says the report goes under `.dev/issues/1272/`, outside the product diff. Replay inputs exist (PRs #1090, #1111, #977, #988, #1095, #1100 all merged). Existing tools that may fit: `/sc:cli-eval` and the backward transcript scan (#1304, #1259); not checked in detail.
- **F9 (Low): the 250-line product diff estimate** sits next to three mirrored files and two test files; mirrored edits double the changed lines. Treat 250 as the source-only estimate.

## 4. Risks

- Rote filling of the table (the issue says so) and extra length in every spec; the one-line alternative the issue requires to be tested is the right control.
- Wording pins in tests can be satisfied without the agent following the rule; the issue asks for a rehearsal.
- Plugin mirror edits are tracked files; `.claude/` outputs must not be staged.

## 5. Recommended order (for the brainstorm and design stages)

1. Brainstorm: decide matrix placement (F3), enforcement for the PR gate (F2), and the mirror scope (F1) before design.
2. Design: define the table columns, the HIGH open-item rule, the `Start state:` grammar and the carve-out text once, then copy it to the three template files.
3. Workflow and implement: edit the six product files plus plugin mirrors, tests last, then `make sync-dev`, `make verify-sync`.
4. Evaluate: replay on the six historical pull requests (baseline versus treatment), then the one-line alternative, then the read-only real-host run.
