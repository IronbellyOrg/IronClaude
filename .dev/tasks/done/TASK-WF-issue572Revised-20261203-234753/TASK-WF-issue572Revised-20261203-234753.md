---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue572Revised-20261203-234753
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Agent dispositions and removal of three unused rf-* agents (issue 572, revision 1)

Source: ./source.md
Goal: Every file in `src/superclaude/agents/` has one recorded disposition with its reason and callers, the stale text in rf-qa is fixed, and the three rf-* agents that no command or skill names (rf-task-executor, rf-task-builder, rf-team-lead) are removed, each in its own pull request that passes its own checks, is listed as a breaking change, and is retired from existing installs.

## Constraints

- Scope: record dispositions for all 54 agents, fix the stale text in rf-qa, and remove only rf-task-executor, rf-task-builder and rf-team-lead. The other six agents that no command or skill names (business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-researcher) are recorded as proposed removals in Task 1 and are not touched by any other task. The plugin mirror `plugins/superclaude/agents/` holds no rf-* file, so no task edits it.
- Delivery: each phase is its own pull request, made from its own Orca worktree created off `origin/integration` with an agent in it (`orca worktree create --name issue-572-<words> --base-branch origin/integration --agent claude --prompt "<task>"`), opened with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`, and merged in phase order. A later phase starts from `origin/integration` after the earlier pull request has merged. Never open a pull request against SuperClaude upstream.
- Source of truth: edit agents and templates under `src/superclaude/` only, then run `make sync-dev` and `make verify-sync`. Never stage anything under the ignored `.claude` mirror folder. When an earlier `make sync-dev` in the same checkout left a copy of a deleted agent in that mirror folder, delete that one ignored file before `make verify-sync` (a fresh worktree has none).
- Pins: `tests/agents/test_agent_frontmatter_policy.py` pins a sha256 of every agent body, and its header says any change to the pin table needs the issue 769 owner's yes before a pin is refreshed. In Tasks 2 to 5 ask for that yes once per pull request, in chat, before editing the table (deleting a removed agent's own entry counts), and stop and report if it is not given.
- Search scope: the acceptance searches of Tasks 3 to 5 leave out three kinds of file: the agent files still waiting for their own removal, `src/superclaude/cli/install_retired_data.py` and `tests/cli/test_install_retired_files.py` (they carry the removed names as keys on purpose), and the audit fixtures `tests/audit/fixtures/execution_context/` and `tests/audit/fixtures/hidden_input_guard/` (inert test data that the audit tests hash; never edit them).
- Retire data: regenerate it with `uv run python scripts/gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0` and confirm with the same command plus `--check`. Compare the regenerated file with the committed `src/superclaude/cli/install_retired_data.py`: the only allowed differences are the `RETIRED_AGENTS` entries for the agents removed so far and the added `v6.1.0` tag line, and entries already in the committed file (for example the command `build` and the skill `tech-research`) stay. If any other entry appears or disappears, stop and report instead of changing the expectations.

## Phase 1: Disposition record

## Task 1: Record one disposition per agent on a developer-guide page

Covers: REQ-001.

Create `docs/developer-guide/agent-dispositions.md` with one table row for each of the 54 agent files in `src/superclaude/agents/` (every `.md` file except `README.md`). Columns: agent name, disposition (exactly one of keep, refactor, simplify, remove), one-sentence reason, callers, other mentions, plugin copy (yes or no).

Callers means the commands, skills (including every skill `refs/` folder), core files, hooks, cli code and eval suites that name the agent. Find them for each agent with `git grep -l -w -- "<agent>" -- src/superclaude/commands src/superclaude/skills src/superclaude/core src/superclaude/hooks src/superclaude/cli`. Other mentions means the other agent files, templates and tests that name it, found with `git grep -l -w -- "<agent>" -- src/superclaude/agents src/superclaude/templates tests plugins` without the agent's own file. Plugin copy is yes when `plugins/superclaude/agents/<agent>.md` exists.

The disposition rule: keep when at least one caller names the agent and no defect is known; refactor when a caller names it and a defect is tracked (implement-retry-adviser, issue 393; pm-agent, issue 536; rf-qa, the stale text fixed in Task 2); remove when the callers column is empty. Run the searches again and let them decide; where a result differs from the expectation below, the table follows the search and the pull request description says so.

Expectation from the searches made while planning: remove 9 (rf-task-executor, rf-task-builder and rf-team-lead, removed by Tasks 3, 4 and 5; business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler and rf-task-researcher, recorded as proposed removals for later pull requests that need an owner decision), refactor 3, keep 42. The three eval agents (eval-docs-loader, eval-run-reporter, eval-suite-author) are kept because the sc-cli-eval-protocol skill names them. rf-analyst, rf-assembler and rf-task-researcher have no caller, although the earlier analysis said reflect names them; the page says so in one sentence. End the page with one line that counts the rows per disposition.

Acceptance criteria:
- The page has exactly one row for each of the 54 file names that `ls src/superclaude/agents/*.md` lists (without `README.md`), and a loop that greps the page for each name finds it once as a row.
- Every row carries one of the four disposition words; every keep and refactor row names at least one caller that a fresh run of the callers search finds; every remove row has an empty callers column from that same search.
- The closing count line adds up to 54 and matches the rows.
- `git diff --name-only origin/integration` lists only `docs/developer-guide/agent-dispositions.md`.

## Phase 2: Stale text in a kept agent

## Task 2: Remove the stale tech-research stage from rf-qa

Covers: REQ-005.

In `src/superclaude/agents/rf-qa.md` line 308 the task-integrity trigger reads "After task file creation (A.8 in tech-research), to verify the task file is well-formed." The tech-research skill was removed in release 6.1.0. Reword the line so it names no removed stage: "After a task file is created, to verify the task file is well-formed." Change nothing else in the file. After the owner's yes (see Constraints, Pins), refresh the `rf-qa` entry of `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py` using the helper `_body_sha256` of that file. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `git grep -n tech-research -- src/superclaude/agents/rf-qa.md` prints nothing.
- `uv run pytest tests/agents tests/audit tests/skills -q` passes.
- `git diff --name-only origin/integration` lists only `src/superclaude/agents/rf-qa.md` and `tests/agents/test_agent_frontmatter_policy.py`, so the callers of rf-qa (`src/superclaude/commands/reflect.md`, `spec-panel.md`, `spec-panel-stoprule.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`) and the eval suite `src/superclaude/cli/eval/suites/agent_grounding_drift.yaml` still name `rf-qa` unchanged.
- `make verify-sync` exits 0.

## Phase 3: Remove rf-task-executor

## Task 3: Remove the rf-task-executor agent and everything that depends on it

Covers: REQ-002, REQ-003, REQ-004, REQ-007, REQ-008, REQ-009, REQ-011.

Delete `src/superclaude/agents/rf-task-executor.md` (no command or skill names it). In the same pull request:

- `tests/unit/test_cli_install.py` line 64: remove `rf-task-executor.md` from the baseline agent names (the test requires every listed file to exist).
- `tests/agents/test_agent_frontmatter_policy.py`: delete the `rf-task-executor` entry of `_BODY_SHA256` (line 292) and, after the owner's yes, refresh the pins of `rf-assembler` and `rf-task-researcher`, which are edited below.
- `tests/skills/fixtures/review_severity_cap_edits.yaml`: delete row C-017, the only row that names the executor file, and delete the same row from `.dev/review-severity-rule/cap-edits.yaml` (the test requires the two files to be byte-identical); change `assert len(rows) == 58` in `tests/skills/test_review_severity_rule.py` line 285 to 57.
- Rewrite every whole-word occurrence of rf-task-executor (live-teammate sentences and also comments, examples and guidance text, so that the acceptance search below finds nothing) so that it names a kept agent or no agent, in `src/superclaude/agents/rf-assembler.md` (line 47), `src/superclaude/agents/rf-task-researcher.md` (lines 40 and 59) and `src/superclaude/templates/documents/agent_template_worker.md`. Leave `rf-task-builder.md` and `rf-team-lead.md` alone: they leave in Tasks 4 and 5.
- `CHANGELOG.md`: under the Unreleased heading add `### Breaking: three rf-* agents removed (IronClaude issue 572)` with the first bullet, for rf-task-executor: no command or skill used it, the installer removes an unchanged installed copy through the retire step, and the retire step removes only copies whose bytes match a released tag, so a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand. Tasks 4 and 5 add their bullets under the same heading.
- Retire data: regenerate it (see Constraints), set `_REMOVED_IN_6_1_0_AGENTS` in `tests/cli/test_install_retired_files.py` (line 170) to `("rf-task-executor",)`, and change the comment above those constants (lines 135 and 136) to say the data is generated from the v5.0.0, v6.0.0 and v6.1.0 tags.
- Run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `git grep -n -w rf-task-executor -- src tests plugins ':!src/superclaude/agents/rf-task-builder.md' ':!src/superclaude/agents/rf-team-lead.md' ':!src/superclaude/cli/install_retired_data.py' ':!tests/cli/test_install_retired_files.py' ':!tests/audit/fixtures'` prints nothing, and `git grep -n -w rf-task-executor -- plugins` prints nothing.
- `uv run pytest tests/agents tests/unit/test_cli_install.py tests/audit tests/skills tests/cli/test_install_retired_files.py -q` passes.
- The generator with `--check` exits 0, and `RETIRED_AGENTS` in `src/superclaude/cli/install_retired_data.py` holds exactly `rf-task-executor`.
- `CHANGELOG.md` has the Breaking heading exactly once, with the rf-task-executor bullet and the sentence about copies installed from a development branch.
- `make verify-sync` exits 0 and `git diff --name-only origin/integration` lists no path under the ignored `.claude` mirror folder and no rf-* agent file other than the deleted one, `rf-assembler.md` and `rf-task-researcher.md`.

## Phase 4: Remove rf-task-builder

## Task 4: Remove the rf-task-builder agent and everything that depends on it

Depends on: Task 3

Covers: REQ-002, REQ-003, REQ-004, REQ-006, REQ-007, REQ-008, REQ-009.

Delete `src/superclaude/agents/rf-task-builder.md`; this also removes its stale routing to the complex task template 02 (lines 69, 81, 115, 123, 124, 321, 353). No command or skill names it. In the same pull request:

- `tests/unit/test_cli_install.py` line 63: remove `rf-task-builder.md` from the baseline agent names.
- `tests/agents/test_agent_frontmatter_policy.py`: delete the `rf-task-builder` entry of `_BODY_SHA256` (line 291); after the owner's yes, change `_MEMORY_PROJECT` (line 47) to `frozenset({"rf-task-researcher"})`, rename the test `test_memory_project_only_on_two_rf_agents` and fix its message so they no longer say two, and refresh the pin of `rf-task-researcher`.
- `tests/skills/fixtures/review_severity_cap_edits.yaml`: delete rows C-012, C-013, C-014, C-015 and C-016 (they name the builder file), delete the same rows from `.dev/review-severity-rule/cap-edits.yaml`, and change the pinned count in `tests/skills/test_review_severity_rule.py` line 285 from 57 to 52.
- `tests/audit/test_hidden_input_guard.py`: delete the constant `RF_TASK_BUILDER_PATH` (lines 62 to 64), the test `test_rule_artifact_paths_exist` (lines 129 and 130) and the class `TestRuleArtifactsExcludeDoneReadback` (from line 138, two tests that read the builder file), and reword the module docstring and comments so that no line of the file contains the hyphenated name `rf-task-builder`. Keep every fixture-based test and do not edit the fixtures under `tests/audit/fixtures/`.
- Rewrite every whole-word occurrence of rf-task-builder (live-teammate sentences and also comments, examples and guidance text, so that the acceptance search below finds nothing) so that it names a kept agent or no agent, in `src/superclaude/agents/rf-task-researcher.md` (lines 3, 35, 39, 49, 50 and 58), `src/superclaude/templates/documents/skill_template.md`, `src/superclaude/templates/documents/agent_template_worker.md`, `src/superclaude/templates/documents/agent_template_analysis.md` and `src/superclaude/templates/workflow/03_component_authoring_template.md`. Do not change the review-severity bullets those templates carry (`tests/skills/test_review_severity_rule.py` pins them). Leave `rf-team-lead.md` alone.
- `CHANGELOG.md`: add the rf-task-builder bullet under the Breaking heading from Task 3, and say that its routing to task template 02 goes away with it.
- Retire data: regenerate it, and set `_REMOVED_IN_6_1_0_AGENTS` in `tests/cli/test_install_retired_files.py` to `("rf-task-builder", "rf-task-executor")`.
- Run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `git grep -n -w rf-task-builder -- src tests plugins ':!src/superclaude/agents/rf-team-lead.md' ':!src/superclaude/cli/install_retired_data.py' ':!tests/cli/test_install_retired_files.py' ':!tests/audit/fixtures'` prints nothing, and `git grep -n -E "template 02|02_mdtm_template_complex" -- src/superclaude/agents ':!src/superclaude/agents/rf-team-lead.md'` prints nothing.
- `uv run pytest tests/agents tests/unit/test_cli_install.py tests/audit tests/skills tests/cli/test_install_retired_files.py -q` passes.
- The generator with `--check` exits 0, and `RETIRED_AGENTS` holds exactly `rf-task-builder` and `rf-task-executor`.
- `CHANGELOG.md` still has the Breaking heading exactly once, now with two bullets.
- `make verify-sync` exits 0 and `git diff --name-only origin/integration` lists no path under the ignored `.claude` mirror folder.

## Phase 5: Remove rf-team-lead

## Task 5: Remove the rf-team-lead agent and move its Fix Cycles rule into the three agents that point at it

Depends on: Task 4

Covers: REQ-002, REQ-003, REQ-004, REQ-007, REQ-008, REQ-009, REQ-010.

The three agents `src/superclaude/agents/rf-analyst.md` (line 75), `rf-qa.md` (line 83) and `rf-qa-qualitative.md` (line 84) each carry the all-agents-fail bullet that sends control to "rf-team-lead's Fix Cycles rule" and pins its sha256 `c1c4ae4d8fa874df75b1ab4ca17891c01635ca522df6383cbfcb6fbfa480b4ee`; `rf-qa.md` line 419 names the rule once more. The rule is one line, `src/superclaude/agents/rf-team-lead.md` line 464, byte-identical to `tests/audit/fixtures/rf-team-lead-fix-cycles-rule.txt`. Before deleting the agent, in each of those three files add the fixture line verbatim as its own line (it starts with `- **Fix Cycles**: ` and occurs exactly once in the file) directly after the bullet, and replace each occurrence of the phrase "rf-team-lead's Fix Cycles rule" in the bullet and in `rf-qa.md` line 419 by "this file's Fix Cycles rule". Leave the sha256 in the bullets as it is: it is the hash of the fixture bytes, which do not change.

Then delete `src/superclaude/agents/rf-team-lead.md` (no command or skill names it). In the same pull request:

- `tests/audit/test_dnsp_all_agents_fail_bypass.py` and its fixture: rename the fixture with `git mv tests/audit/fixtures/rf-team-lead-fix-cycles-rule.txt tests/audit/fixtures/fix-cycles-rule.txt` and update its path constant; delete the constant `RF_TEAM_LEAD_SRC` (line 59), the test `test_rf_team_lead_source_exists` and the fixture `rf_team_lead_text`, which four tests use; make the byte-stability tests (class at line 368, tests at lines 376, 396 and 403) and the fourth user, `TestPathAExecutionLogHaltBinding.test_fix_cycles_line_contains_halt_verb` (line 645, asserting `HALT` in the line), loop over the three wrapper agent files, each asserting that its single Fix Cycles line equals the fixture bytes and holds the phrases `max 2 cycles per phase` and `HALT and ask user`; change the pointer test (line 320) to look for "this file's Fix Cycles rule"; keep every Path A, B and C selection test and the hash tests unchanged in meaning; reword every docstring, comment and message so that no line of the file contains the hyphenated name `rf-team-lead`.
- `tests/unit/test_cli_install.py` line 64: remove `rf-team-lead.md` from the baseline agent names.
- `tests/agents/test_agent_frontmatter_policy.py`: delete the `rf-team-lead` entry of `_BODY_SHA256` (line 294) and, after the owner's yes, refresh the pins of `rf-analyst`, `rf-qa`, `rf-qa-qualitative`, `rf-assembler` and `rf-task-researcher`.
- `tests/skills/fixtures/review_severity_cap_edits.yaml` and `.dev/review-severity-rule/cap-edits.yaml` (identical edits): rewrite the `handled_elsewhere` entries at lines 498, 500, 512, 513 and 514 so they no longer contain the hyphenated name (call it "the removed team-lead agent" and name the fixture by its new file name); keep the YAML valid and the `rows` list untouched; the pinned row count stays 52.
- Rewrite every whole-word occurrence of rf-team-lead (live-teammate sentences and also comments, examples, `recipient` values, `spec_path` and source-file lines in template metadata, and descriptive prose, so that the acceptance search below finds nothing) so that it names a kept agent, the Fix Cycles fixture or no agent, in `src/superclaude/agents/rf-assembler.md` (lines 48, 57, 58 and 64), `src/superclaude/agents/rf-task-researcher.md` (lines 41, 51 and 57), `src/superclaude/templates/documents/agent_template_analysis.md`, `src/superclaude/templates/documents/agent_template_worker.md`, `src/superclaude/templates/modularization-template-review/INDEX.md`, `pipeline-complete_report_template.md` and `track-scope-map_template.md` in the same folder. Do not change the review-severity bullets those files carry. Remove "rf-team-lead" from the agent list in the table row at `docs/developer-guide/review-severity-rule.md` line 68.
- `CHANGELOG.md`: add the rf-team-lead bullet under the Breaking heading, and say that its Fix Cycles rule now lives in rf-analyst, rf-qa and rf-qa-qualitative.
- Retire data: regenerate it, and set `_REMOVED_IN_6_1_0_AGENTS` in `tests/cli/test_install_retired_files.py` to `("rf-task-builder", "rf-task-executor", "rf-team-lead")`.
- Run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `git grep -n -w -e rf-task-executor -e rf-task-builder -e rf-team-lead -- src tests plugins ':!src/superclaude/cli/install_retired_data.py' ':!tests/cli/test_install_retired_files.py' ':!tests/audit/fixtures/execution_context' ':!tests/audit/fixtures/hidden_input_guard'` prints nothing.
- `git grep -c "^- \*\*Fix Cycles\*\*: " -- src/superclaude/agents/rf-analyst.md src/superclaude/agents/rf-qa.md src/superclaude/agents/rf-qa-qualitative.md` prints 1 for each file, and `uv run pytest tests/audit/test_dnsp_all_agents_fail_bypass.py -q` passes with the sha256 `c1c4ae4d8fa874df75b1ab4ca17891c01635ca522df6383cbfcb6fbfa480b4ee` still present in the three bullets.
- `uv run pytest tests/agents tests/unit/test_cli_install.py tests/audit tests/skills tests/cli/test_install_retired_files.py -q` passes.
- The generator with `--check` exits 0, and `RETIRED_AGENTS` holds exactly `rf-task-builder`, `rf-task-executor` and `rf-team-lead`.
- `CHANGELOG.md` has the Breaking heading exactly once with three bullets, and `src/superclaude/commands/reflect.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md` and `src/superclaude/cli/eval/suites/agent_grounding_drift.yaml` are unchanged.
- `make verify-sync` exits 0 and `git diff --name-only origin/integration` lists no path under the ignored `.claude` mirror folder.
