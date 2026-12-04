---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261204-055812
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Remove six unused agents (issue 1188, follow-up of issue 572)

Source: ./source.md
Goal: The six agents business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler and rf-task-researcher are gone from `src/superclaude/agents/` and `plugins/superclaude/agents/`; every other mention in agents, templates, tests and docs is removed or reworded; the installer's retired-file registry lists them; pins, listings and the dispositions page match; and the test plan of the issue passes.

## Constraints

- Scope is exactly the six agents. rf-task-executor, rf-task-builder and rf-team-lead are already removed (pull requests 1192 to 1194); the only work on them here is the stale rows of the dispositions page.
- A mention counts as history and stays unchanged when it is in `CHANGELOG.md` entries written for earlier issues, `docs/releases/`, `docs/testing/`, anything under `.dev/` other than `.dev/review-severity-rule/cap-edits.yaml`, the dispositions page, or the revision-history table row of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` that credits rf-assembler for the original assembly.
- Mention rewording rule for every file edited: where the name is only an example, or one entry in a list of agents, drop that example or entry; where a kept agent (rf-qa or rf-qa-qualitative) genuinely has the same trait, name that agent instead; otherwise use a generic role word ("an analysis agent", "the assembly step"). Never invent a claim about a kept agent, and never leave a path to a deleted file (for example a `spec_path` or `sources` entry pointing at `rf-analyst.md`).
- `src/superclaude/cli/install_retired_data.py` is a generated file: change it only by running `scripts/gen_retired_install_data.py`, never by hand.
- Tests change only as far as the six names require: remove names, shrink listings and counts, refresh the one pin of the edited rf-qa agent. No assertion is weakened or skipped.
- Out of scope, reported to the coordinator rather than changed: the tracked legacy folders `agents/sc-business-panel-experts.md`, `agents/sc-frontend-architect.md`, `agents/sc-learning-guide.md` and `commands/sc-pm.md` at the repository root (they carry `sc-` prefixed names outside the roster tests), and the stale agent counts in `docs/developer-guide/technical-architecture.md` and `docs/getting-started/upgrading.md`.
- Edit `src/superclaude/` and `plugins/superclaude/`, never the gitignored dev copies; the dev copies are refreshed by `make sync-dev` after Task 3 and again in the last task (F1).

## Phase 1: Delete the agents and register their retirement

## Task 1: Delete the nine agent files

Delete from the working tree `src/superclaude/agents/business-panel-experts.md`, `src/superclaude/agents/frontend-architect.md`, `src/superclaude/agents/learning-guide.md`, `src/superclaude/agents/rf-analyst.md`, `src/superclaude/agents/rf-assembler.md` and `src/superclaude/agents/rf-task-researcher.md`, plus the plugin copies `plugins/superclaude/agents/business-panel-experts.md`, `plugins/superclaude/agents/frontend-architect.md` and `plugins/superclaude/agents/learning-guide.md`. The three rf agents have no plugin copy. No command, skill, core file, hook or cli module names any of the six (accuracy check, claim 3), so nothing else loads these files.

Acceptance criteria:
- None of the nine paths exists; `ls src/superclaude/agents/*.md | wc -l` prints 46 (was 52, `README.md` included) and `plugins/superclaude/agents/` lost exactly the three files.
- `git grep -l -w -e business-panel-experts -e frontend-architect -e learning-guide -e rf-analyst -e rf-assembler -e rf-task-researcher -- src/superclaude/commands src/superclaude/skills src/superclaude/core src/superclaude/hooks src/superclaude/cli plugins/superclaude/commands plugins/superclaude/skills` still prints nothing (the no-caller claim holds).

## Task 2: Regenerate the retired-file registry and extend its test

Depends on: Task 1

After Task 1, run `uv run python scripts/gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0` from the repository root; it rewrites `src/superclaude/cli/install_retired_data.py` so `RETIRED_AGENTS` also lists the six names with the sha256 of each file at the three tags (the pattern of pull requests 1192 to 1194). In `tests/cli/test_install_retired_files.py` extend `_REMOVED_IN_6_1_0_AGENTS` (line 170) from `("rf-task-builder", "rf-task-executor", "rf-team-lead")` to the nine names, so `test_retired_names_are_what_the_releases_removed` compares against the full list.

Acceptance criteria:
- `uv run python scripts/gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0 --check` exits 0, and `RETIRED_AGENTS` in `src/superclaude/cli/install_retired_data.py` has exactly nine keys.
- `uv run pytest tests/cli/test_install_retired_files.py -q` passes, including `test_committed_data_equals_the_generator_output` and `test_retired_names_are_what_the_releases_removed`.

## Phase 2: Agent roster tests and the rf-qa mention

## Task 3: Reword the rf-analyst peer sentence in rf-qa

Depends on: Task 1

In `src/superclaude/agents/rf-qa.md` line 146 reads "You and the rf-analyst typically run **in parallel** ...". Rewrite the paragraph so it names no removed agent and keeps its meaning: the agent reads the same files and applies its own checklist, does not wait for another reviewer's report, and the orchestrator reads all reports after they finish and merges findings. Read the surrounding lines first and fix any other "the analyst" wording in rf-qa.md that depends on this sentence. Leave the Fix Cycles rule line byte-for-byte as it is: `tests/audit/test_dnsp_all_agents_fail_bypass.py` pins its sha256. Right after the rf-qa edit, run `make sync-dev` so the local dev copy matches the source, because `tests/audit/test_dynamic_enumeration_inv_010.py` asserts the two are byte-identical (F1).

Acceptance criteria:
- `git grep -w rf-analyst -- src/superclaude/agents` prints nothing.
- The Fix Cycles rule line in `src/superclaude/agents/rf-qa.md` is unchanged (`git diff` of that file shows only the line 146 paragraph and wording tied to it).
- `make sync-dev` was run after the edit and `make verify-sync` exits 0 (F1).

## Task 4: Update the frontmatter policy test

Depends on: Task 3

Edit `tests/agents/test_agent_frontmatter_policy.py`: remove `business-panel-experts`, `frontend-architect` and `learning-guide` from `_ARTIFACT_BLOCKED` (lines 25, 28, 29) and change the comment above it from "The 20 agents" to the new count (17); set `_MEMORY_PROJECT` (line 47) to `frozenset()` because rf-task-researcher was the last agent with `memory: project`, and rename `test_memory_project_only_on_rf_task_researcher` (line 172) and reword its message so it says no agent carries `memory: project`; change `_RF_WITHOUT_SKILL` (line 52) to `("rf-qa", "rf-qa-qualitative")`; delete the six entries of `_BODY_SHA256` (business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-researcher); and refresh the `rf-qa` pin (line 290) to the sha256 of the body of `src/superclaude/agents/rf-qa.md` after Task 3, taken with the test's own `_body_sha256` rule (text after the closing `---` of the frontmatter).

Acceptance criteria:
- `uv run pytest tests/agents -q` passes, including `test_every_agent_file_has_a_body_pin_and_every_pin_a_file` (45 pins, 45 agent files) and `test_agent_body_is_unchanged[rf-qa]`.
- `git grep -n -w -e business-panel-experts -e frontend-architect -e learning-guide -e rf-analyst -e rf-assembler -e rf-task-researcher -- tests/agents` prints nothing, and the `_ARTIFACT_BLOCKED` comment count equals the tuple length.

## Task 5: Update the install listing test

Depends on: Task 1

In `tests/unit/test_cli_install.py` remove the six names from the `agents` listing of `_PACKAGE_RESOURCES` (lines 57, 60, 63, 64: `business-panel-experts.md`, `frontend-architect.md`, `learning-guide.md`, `rf-analyst.md`, `rf-assembler.md`, `rf-task-researcher.md`) and the three persona names from the `agents` listing of `_PLUGIN_RESOURCES` (lines 354 to 356). Re-wrap the remaining names so each line stays short and the lists remain alphabetical.

Acceptance criteria:
- `uv run pytest tests/unit/test_cli_install.py -q` passes against the trimmed `src/superclaude/agents/` and `plugins/superclaude/agents/` folders.
- `git grep -n -w -e business-panel-experts -e frontend-architect -e learning-guide -e rf-analyst -e rf-assembler -e rf-task-researcher -- tests/unit` prints nothing.

## Phase 3: DNSP audit tests and the severity-rule edit table

## Task 6: Drop rf-analyst from the four DNSP audit tests

Depends on: Task 1

These tests read `src/superclaude/agents/rf-analyst.md` through `RF_ANALYST_SRC`, so they fail once the file is gone. In `tests/audit/test_dnsp_all_agents_fail_bypass.py` (lines 12, 60, 63, 278), `tests/audit/test_dnsp_dedup_collapse.py` (lines 8, 53, 57, 158, 167), `tests/audit/test_dnsp_does_not_serialize_cohort.py` (lines 9, 39, 59, 63, 227, 243, 260, 271, 307) and `tests/audit/test_dnsp_twice_exhaust.py` (lines 30, 40, 64, 68, 140, 251, 256, 291, 347, 368): delete the `RF_ANALYST_SRC` constant, make `WRAPPER_SOURCES` and the two `agent_sites` tuples (twice_exhaust lines 347 and 368) hold only `RF_QA_SRC` and `RF_QA_QUAL_SRC`, change docstring and comment wording from "four sites" and "four wrapper sites" to the real count of sites after the change (read each file to count), drop `rf-analyst.md` from file lists in the docstrings, and rename the sample identifiers `rf-analyst-partition-N` and `spawn-log-rf-analyst-partition-2*.txt` to `rf-qa-partition-N` and `spawn-log-rf-qa-partition-2*.txt`. Keep every behaviour check and the pinned Fix Cycles sha256 as they are.

Acceptance criteria:
- `uv run pytest tests/audit -q` (including `tests/audit/test_dnsp_all_agents_fail_bypass.py`, which reads only rf-qa and rf-qa-qualitative once the rf-analyst constant is gone; M1) passes, with the same number of test functions per file as before except for parametrisations that were per-site.
- `git grep -n -w rf-analyst -- tests/audit` prints nothing.

## Task 7: Update the cap-edits table and its byte copy

The severity-rule fixture `tests/skills/fixtures/review_severity_cap_edits.yaml` must stay a byte copy of `.dev/review-severity-rule/cap-edits.yaml` (`test_ej_fixtures_are_byte_copies_of_the_plan_tables`). In both files, in the `handled_elsewhere` list (lines 449 and 452): change the site text at line 449 so it says the same line now sits in rf-qa and rf-qa-qualitative, and delete the whole `src/superclaude/agents/rf-analyst.md:74` row (lines 452 to 454) because that file no longer exists. Make the identical edit in both files.

Acceptance criteria:
- `cmp tests/skills/fixtures/review_severity_cap_edits.yaml .dev/review-severity-rule/cap-edits.yaml` reports no difference.
- `uv run pytest tests/skills/test_review_severity_rule.py -q` passes, and `git grep -n -w rf-analyst -- tests/skills .dev/review-severity-rule/cap-edits.yaml` prints nothing.

## Phase 4: Templates

## Task 8: Rework the analysis agent template

`src/superclaude/templates/documents/agent_template_analysis.md` names rf-analyst and rf-task-researcher about 60 times as examples (header comment line 4, example column at line 30 and 32, the pattern A and pattern B sections at lines 476 to 545 and 622 to 667, the optional-sections table at lines 737 to 744, the domain-rules blocks at lines 821 to 831 and the memory example at lines 849 to 893). Apply the mention rewording rule from the Constraints: keep the template's structure, placeholders and BOILERPLATE blocks intact, change the `COVERS` comment to list the agents that really follow this template today (read `src/superclaude/agents/` for any analysis-type agent; if none does, say that the template has no covering agent), and delete example lines whose only content is a removed agent's quote. Do not touch lines pinned by `tests/skills/test_review_severity_rule.py` or `tests/skills/fixtures/review_severity_sweep_edits.yaml`.

Acceptance criteria:
- `git grep -n -w -e rf-analyst -e rf-task-researcher -- src/superclaude/templates/documents/agent_template_analysis.md` prints nothing, and every HTML comment block in the file still opens and closes.
- `uv run pytest tests/skills/test_review_severity_rule.py tests/skills/test_review_prompt_overrides.py -q` passes.

## Task 9: Rework the worker agent template

`src/superclaude/templates/documents/agent_template_worker.md` names rf-assembler at lines 4 (`COVERS` comment), 102, 189, 235, 295, 312 and 375 (the hybrid case that also names rf-qa coordination). Apply the mention rewording rule: update the `COVERS` comment and the example lines, and in the hybrid case keep the point (an agent can both receive work and spawn sub-agents) with a generic example.

Acceptance criteria:
- `git grep -n -w rf-assembler -- src/superclaude/templates/documents/agent_template_worker.md` prints nothing.
- `uv run pytest tests/skills/test_review_severity_rule.py -q` passes.

## Task 10: Rework the skill template

`src/superclaude/templates/documents/skill_template.md` names the agents at lines 34, 177, 287 to 289, 348, 378, 421 to 429, 520, 551, 737 (the "Research Analyst Agent Prompt (rf-analyst)" heading), 997, 1003 (the "Assembly Agent Prompt (rf-assembler)" heading), 1178 to 1196, 1308 and 1314. Apply the mention rewording rule. Where a gate pairs "rf-analyst + rf-qa", name rf-qa and rf-qa-qualitative (the kept pair); where a step spawns rf-task-researcher or rf-assembler, describe the step with a generic role ("a research subagent", "the assembly step"). Rename the two agent-prompt headings so they no longer carry a removed name but keep the prompt bodies, which other sections of the template refer to by heading.

Acceptance criteria:
- `git grep -n -w -e rf-analyst -e rf-assembler -e rf-task-researcher -- src/superclaude/templates/documents/skill_template.md` prints nothing, and any in-file reference to a renamed heading still resolves.
- `uv run pytest tests/skills/test_review_severity_rule.py tests/skills/test_review_prompt_overrides.py -q` passes.

## Task 11: Rework the three workflow templates

Edit `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` (lines 722 to 728, 790, 804, 813, 905, 944), `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` (lines 638, 739 to 745, 807, 821, 830, 1057, 1096) and `src/superclaude/templates/workflow/03_component_authoring_template.md` (line 94, the `if-qa`, `if-analyst` example). The gate tables list agent counts such as "2 rf-analyst + 2 rf-qa + 1 rf-qa-qualitative = 5 agents": when rf-analyst goes, keep each gate's total agent count and floor (5 intermediate, 6 output or final) true by re-assigning the analyst slots to rf-qa and rf-qa-qualitative and fixing the arithmetic in the same row and in the partitioning example, or, where the row cannot be made consistent, say so in the row text. Remove the sentences "No rf-analyst." and "rf-analyst agents replace some rf-qa/rf-qa-qualitative slots per I19" and the long line 638 mention by rewording as the rule requires. For `03_component_authoring_template.md` line 94, replace the `rf-analyst` example with another kept agent name that still illustrates the `if-` prefix rule.

Acceptance criteria:
- `git grep -n -w -e rf-analyst -e rf-assembler -e rf-task-researcher -- src/superclaude/templates/workflow` prints nothing, and every changed table row's agent counts add up to its stated total.
- `uv run pytest tests/skills tests/audit -q` passes (these tests read the workflow templates).

## Task 12: Rework the modularization template library

Edit the ten files under `src/superclaude/templates/modularization-template-review/` that name rf-analyst: `INDEX.md` (lines 12, 14, 15, 37), `analyst-completeness_report_template.md`, `analyst-coverage-matrix_template.md`, `analyst-cross-validation_report_template.md`, `analyst-gap-analysis_template.md`, `analyst-synthesis-review_report_template.md`, `qa-research-depth_report_template.md`, `qa-research-evidence_report_template.md`, `qa-research-gap_report_template.md` and `qa-task-research-alignment_report_template.md`. Apply the mention rewording rule: in the five `analyst-*` templates remove the entries that point at the rf-analyst agent file from the `spec_path` and `sources` front matter (they point at a deleted file) and describe each report as "the analyst report" instead of "the rf-analyst ... output"; in `INDEX.md` change the producer column to name `task-builder` only and, in line 37, `rf-qa, rf-qa-qualitative`; in the four `qa-*` templates change "2 rf-analyst + 2 rf-qa + 1 rf-qa-qualitative" lens-set sentences to generic wording that keeps the five-agent count. Do not change report section structure or column schemas.

Acceptance criteria:
- `git grep -n -w rf-analyst -- src/superclaude/templates/modularization-template-review` prints nothing, and no front matter still points at the deleted rf-analyst agent file.
- Every edited template still starts with a closed front matter block (`---` pair) and `INDEX.md` still lists each template file in its table.

## Phase 5: Documentation

## Task 13: Update the dispositions page

Depends on: Task 1

In `docs/developer-guide/agent-dispositions.md` change the `remove` rows of the nine removed agents (lines 26, 37, 46, 57, 58, 61, 62, 63, 64: business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-builder, rf-task-executor, rf-task-researcher, rf-team-lead) to `removed`, with a reason that says it was removed by issue 1188 or by the issue 572 plan (Tasks 3 to 5), and a plugin-copy column that no longer says `yes` for the three persona rows. Fix the sentence at line 11 ("A remove row is only a proposal. Only rf-task-executor, rf-task-builder and rf-team-lead are removed ... the other six removal rows need an owner decision") so it says all nine are removed, update line 3 (54 agent files) and the closing line "Count: keep 42, refactor 3, simplify 0, remove 9, total 54." to say 54 were audited, nine are removed and 45 remain (check the 45 against the table's `keep` and `refactor` rows), and reword line 14 (rf-analyst, rf-assembler and rf-task-researcher "have no caller") as past tense.

Acceptance criteria:
- No row of the page still says `remove` as a proposal; the nine rows say `removed`, and the counts on line 3 and in the closing line agree with each other and with `ls src/superclaude/agents/*.md` minus `README.md` (45).
- The page still names the six agents (it is a history record), and its table keeps the same column count on every row.

## Task 14: Update the user guide agents page

`docs/user-guide/agents.md` documents business personas as current agents. Delete the `### frontend-architect` section (line 302 onward) and the `### learning-guide` section (line 630 onward), remove the `@agent-frontend-architect` example at line 51 and only the keyword rows at lines 826 and 835, edit (do not delete) the command rows at lines 846, 849 and 850: drop learning-guide from the supporting cells of 846 and 850, and give 849 (/sc:explain) a replacement primary agent, socratic-mentor or technical-writer (M2); and remove or replace the two names in every "Works Best With" line and in the combination lists (lines 20, 104, 127, 207, 326, 402, 514, 598, 626, 654, 664, 672, 676, 677, 686, 752, 856, 868, 869, 899, 909, 933) with kept agents that fit (for example technical-writer for documentation, system-architect or quality-engineer for UI testing); delete a combination line when no kept agent fits. If line 42 or the page's intro states a count or list that includes the removed agents, correct it. The page does not name business-panel-experts today; leave the `/sc:business-panel` command wording alone.

Acceptance criteria:
- `git grep -n -w -e frontend-architect -e learning-guide -- docs/user-guide` prints nothing, and no heading, table or code fence in `docs/user-guide/agents.md` is left unbalanced.
- Every agent name still used in the page's "Works Best With" and combination lines exists as a file in `src/superclaude/agents/`.
- Every `/sc:` command row present in `docs/user-guide/agents.md` before Task 14 is still present after it (M2).

## Task 15: Update the architecture reference and the severity-rule page

In `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` the lines at 2065, 2075 and 2077 mention rf-analyst or rf-assembler. Apply this test: a sentence that records what a past, dated run did (task id, date, who produced a file) is history and stays; a sentence that describes the current roster or how to run something is reworded under the Constraints rule. The revision-history row at line 2241 stays. In `docs/developer-guide/review-severity-rule.md` line 68 change the first cell "rf-qa, rf-qa-qualitative, rf-analyst agents; ..." to drop rf-analyst, keeping the rest of the row and its `CHANGELOG.md:279` reference unchanged.

Acceptance criteria:
- `git grep -n -w -e rf-analyst -e rf-assembler -e rf-task-researcher -- docs/developer-guide/review-severity-rule.md docs/architecture` prints only the retained history sentences, each of which names a dated run or the line 2241 revision row.
- `uv run pytest tests/skills/test_review_severity_rule.py -q` passes.

## Task 16: Add the changelog entry

Depends on: Task 2

Under `## [Unreleased]` in `CHANGELOG.md`, above the existing "Breaking: three rf-* agents removed (IronClaude issue 572)" heading, add a section "Breaking: six more agents removed (IronClaude issue 1188)" with one bullet per agent in the style of the existing three: business-panel-experts, frontend-architect and learning-guide (persona agents with plugin copies, named by no command or skill), rf-analyst, rf-assembler and rf-task-researcher (rf agents named by no command or skill; rf-task-researcher was the last agent with `memory: project`). State that the installer removes an unchanged installed copy through the retire step, that a copy installed from `integration` or `master` after v6.1.0 stays and is deleted by hand, and that the plugin copies of the three personas are removed too. Leave every existing changelog line unchanged.

Acceptance criteria:
- `CHANGELOG.md` has the new section directly under `## [Unreleased]`, naming all six agents, and `git diff` of the file shows only added lines.

## Phase 6: Dev copies and the issue's test plan

## Task 17: Refresh the dev copies and run the issue's test plan

Depends on: Task 16

Run `make sync-dev` so the gitignored local dev copies follow `src/superclaude/` after the edits of Tasks 3 and 8 to 12, then run the issue's checks: the name grep over `src`, `plugins`, `tests` and `docs`, the focused test folders, and `make verify-sync`. Never stage or commit the dev copies. If a check fails, fix the file that the failure names and rerun; do not weaken a test.

Acceptance criteria:
- `git grep -l -w -e business-panel-experts -e frontend-architect -e learning-guide -e rf-analyst -e rf-assembler -e rf-task-researcher -- src plugins tests docs` prints only history records: `docs/developer-guide/agent-dispositions.md`, `docs/releases/v6.1.0.md`, `docs/testing/v5.0.0/c-e2e-transcript.txt`, `docs/testing/v6.0.0/c-e2e-transcript.txt`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (retained dated sentences only), `src/superclaude/cli/install_retired_data.py` and `tests/cli/test_install_retired_files.py` (the retired-name registry and its test).
- `uv run pytest tests/agents tests/unit tests/skills tests/audit tests/cli -q` passes, and `make verify-sync` exits 0.
