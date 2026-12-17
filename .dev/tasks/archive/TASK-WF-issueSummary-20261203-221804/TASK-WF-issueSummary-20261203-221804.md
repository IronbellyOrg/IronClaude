---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-221804
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Agent dispositions and the first rf-* agent removals (issue 572)

Source: ./source.md
Goal: Every file in `src/superclaude/agents/` has one recorded disposition with its reason and its caller, the two stale-text defects are gone, and the three rf-* agents that no command or skill names (rf-task-executor, rf-task-builder, rf-team-lead) are removed, listed as a breaking change and retired from existing installs.

## Constraints

- Scope is the part of issue 572 agreed for this plan: the disposition record for all 54 agents, the two stale-text fixes (rf-qa, rf-task-builder), and the three removals. Dispositions of other agents are recorded only; their removal or refactor is later work.
- The stale text in rf-task-builder (`src/superclaude/agents/rf-task-builder.md` lines 69, 81, 115 and 319-378 still route to the complex task template 02) is fixed by removing that file in Task 4. If the owner decides to keep rf-task-builder, apply the fix at those lines instead of removing it.
- Each removal (Tasks 3, 4, 5) ships in its own pull request from its own worktree off `integration`, in that order, each rebased on `integration` after the previous one merges. The release-note and retire-data tasks (6, 7) ship after them.
- Edit agents under `src/superclaude/agents/` only, then run `make sync-dev` and `make verify-sync`; never edit the `.claude/` copy. `plugins/superclaude/agents/` has no rf-* file, so the plugin mirror needs no change.
- Every agent body is pinned by sha256 in `tests/agents/test_agent_frontmatter_policy.py` (`_BODY_SHA256`), and that test says refreshing a pin needs the issue 769 owner's yes. Any task below that edits an agent body must stop and ask the owner for that yes before it refreshes the pin; deleting a removed agent's own pin does not need it.
- A live search found that `rf-analyst`, `rf-assembler` and `rf-task-researcher` are named by no command or skill, which differs from the earlier analysis that said reflect names them. Record what the search shows.

## Phase 1: Disposition record

## Task 1: Record one disposition per agent in a new developer-guide page

Create `docs/developer-guide/agent-dispositions.md`. For each of the 54 files in `src/superclaude/agents/` (every `.md` except `README.md`) it gives the agent name, one disposition (keep, refactor, simplify or remove), a one-sentence reason, and the commands, skills (skill `refs/` folders included), hooks, eval suites and tests that name it, found by a fresh whole-word `git grep` of the agent name over `src/superclaude/commands`, `src/superclaude/skills`, `src/superclaude/core`, `src/superclaude/hooks`, `src/superclaude/cli` and `tests`. Rule for the disposition: keep when a command or skill names the agent; refactor when it is kept and carries a known defect; remove when no command or skill names it. Re-run the search for each row; do not copy the lists below without checking them. The page ends with a one-line count per disposition.

Expected rows from the search made while planning (confirm each):
- Keep, named by sc-cleanup-audit-protocol: audit-analyzer, audit-comparator, audit-consolidator, audit-scanner, audit-validator (also sc-reflect-protocol, commands/reflect.md).
- Keep, named by commands or skills: auggie-reviewer (commands/auggie-review.md, sc-auggie-review-protocol), backend-architect (commands/pm.md, sc-pm-protocol, core/RULES.md), confidence-calibrator (reflect, troubleshoot), debate-orchestrator and merge-executor (sc-adversarial-protocol, sc-cli-eval-protocol), deep-research-agent (commands/research.md), deep-research (commands/research.md, commands/agent.md, sc-recommend), devops-architect and performance-engineer (sc-troubleshoot-protocol), evidence-validator (sc-reflect-protocol, sc-pr-submit-protocol, sc-troubleshoot-protocol, sc-cli-eval-protocol), finding-grader (sc-spec-panel-stoprule-protocol), implement-retry-adviser (sc-implement-protocol; its defect is tracked in issue 393), pm-agent (commands/pm.md; its text is tracked in issue 536), python-expert (commands/task.md), quality-engineer, refactoring-expert, requirements-analyst, root-cause-analyst, security-engineer, self-review, system-architect, technical-writer (several commands and skills), repo-index (commands/agent.md), reflect-reviewer (sc-reflect-protocol, sc-workflow-protocol), reuse-auditor (sc-reflect-protocol), socratic-mentor (commands/reflect.md, sc-reflect-protocol), troubleshoot-analyst (sc-troubleshoot-protocol), workflow-reviser (sc-workflow-protocol).
- Keep, named by sc-cli-eval-protocol: eval-docs-loader, eval-run-reporter, eval-suite-author. Keep, named by sc-issue-protocol: issue-estimator (also the hook `src/superclaude/hooks/scripts/estimate-agent-guard.sh`), issue-judge-t1, issue-judge-t2, issue-judge-t3, issue-worker-t1, issue-worker-t2, issue-worker-t3.
- Keep: rf-qa-qualitative (commands/reflect.md, sc-reflect-protocol, eval suite `agent_grounding_drift.yaml`). Refactor: rf-qa (commands/reflect.md, spec-panel.md, spec-panel-stoprule.md, sc-reflect-protocol; stale text fixed in Task 2).
- Remove, in this plan: rf-task-executor, rf-task-builder, rf-team-lead (Tasks 3, 4, 5).
- Remove, later pull requests (no command or skill names them): business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-researcher. Note for the three rf agents that other rf-* files, templates and `tests/audit/test_dnsp_all_agents_fail_bypass.py` still name them.

Acceptance criteria:
- `docs/developer-guide/agent-dispositions.md` lists exactly the 54 names of `src/superclaude/agents/*.md` minus `README.md`, each with a disposition from the four allowed words, a reason and a named caller or `none found`; a name missing or extra fails the check.
- Every `keep` row names at least one command, skill, hook or eval suite that a fresh `git grep` finds, and every `remove` row says `none found` from that same search.
- The page records that the earlier analysis row on reflect naming rf-analyst, rf-assembler and rf-task-researcher did not hold on the live search.

## Phase 2: Fix the stale text in a kept agent

## Task 2: Remove the stale tech-research stage from rf-qa

Depends on: Task 1

In `src/superclaude/agents/rf-qa.md` line 308, the task-integrity trigger reads "After task file creation (A.8 in tech-research)". The tech-research skill was removed in release 6.1.0 (CHANGELOG.md, the 6.1.0 entry). Reword the trigger so it names no removed stage, for example "After a task file is created, to verify it is well-formed", and leave the rest of that section unchanged. Do not touch lines 83 and 419, which Task 5 handles. Refresh the `rf-qa` entry in `_BODY_SHA256` of `tests/agents/test_agent_frontmatter_policy.py` only after the owner's yes described in Constraints; run `make sync-dev`.

Acceptance criteria:
- `git grep -n "tech-research" src/superclaude/agents/rf-qa.md` prints nothing.
- `uv run pytest tests/agents/test_agent_frontmatter_policy.py -q` passes with the refreshed pin, and the commands and skills that name rf-qa (`src/superclaude/commands/reflect.md`, `src/superclaude/commands/spec-panel.md`, `src/superclaude/commands/spec-panel-stoprule.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`) and the eval suite `src/superclaude/cli/eval/suites/agent_grounding_drift.yaml` still name `rf-qa` unchanged.
- `make verify-sync` passes.

## Phase 3: First removals

## Task 3: Remove the rf-task-executor agent

Depends on: Task 2

Delete `src/superclaude/agents/rf-task-executor.md`. Remove `rf-task-executor.md` from the agent list in `tests/unit/test_cli_install.py` (line 64) and its entry from `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py` (line 292). Rewrite the sentences that name it as a live teammate in `src/superclaude/agents/rf-assembler.md` (line 47), `src/superclaude/agents/rf-task-researcher.md` (lines 40 and 59), and `src/superclaude/templates/documents/agent_template_worker.md`, then refresh the pins of the two edited agents after the owner's yes described in Constraints. Run `make sync-dev` and `make verify-sync`. This is its own pull request off `integration`.

Acceptance criteria:
- `git grep -n -w "rf-task-executor" -- src tests plugins` prints nothing.
- `uv run pytest tests/agents tests/unit/test_cli_install.py tests/audit tests/skills -q` passes.
- No command or skill file changed, because none named the agent.

## Task 4: Remove the rf-task-builder agent

Depends on: Task 3

Delete `src/superclaude/agents/rf-task-builder.md`; this also removes its stale routing to task template 02 (lines 69, 81, 115, 319-378). Remove `rf-task-builder.md` from `tests/unit/test_cli_install.py` (line 63), its `_BODY_SHA256` entry (`tests/agents/test_agent_frontmatter_policy.py` line 291), and change `_MEMORY_PROJECT` (line 47) to the frozenset of `rf-task-researcher` alone, with the test name and failure text that say "two rf agents" updated to match (owner's yes needed for this memory-policy change, see Constraints). Rewrite the sentences that name it as a live teammate in `src/superclaude/agents/rf-task-researcher.md` (lines 3, 35, 39, 49, 50, 58), `src/superclaude/templates/documents/skill_template.md`, `src/superclaude/templates/documents/agent_template_worker.md`, `src/superclaude/templates/documents/agent_template_analysis.md` and `src/superclaude/templates/workflow/03_component_authoring_template.md`, then refresh the pin of rf-task-researcher after the owner's yes. Run `make sync-dev` and `make verify-sync`. Its own pull request off `integration`.

Acceptance criteria:
- `git grep -n -w "rf-task-builder" -- src tests plugins` prints nothing, and `git grep -n "template 02\|02_mdtm_template_complex" -- src/superclaude/agents` prints nothing.
- `uv run pytest tests/agents tests/unit/test_cli_install.py tests/audit tests/skills -q` passes.
- The templates under `src/superclaude/templates/documents/` and `src/superclaude/templates/workflow/` still render their example text without naming a removed agent.

## Task 5: Remove the rf-team-lead agent and re-point the Path A escalation pointer

Depends on: Task 4

rf-team-lead is not caller-free: the Path A bullet in `src/superclaude/agents/rf-analyst.md` (line 75), `src/superclaude/agents/rf-qa.md` (lines 83 and 419) and `src/superclaude/agents/rf-qa-qualitative.md` (line 84) names "rf-team-lead's Fix Cycles rule" as the escalation destination, and `tests/audit/test_dnsp_all_agents_fail_bypass.py` pins that pointer and the sha256 of `tests/audit/fixtures/rf-team-lead-fix-cycles-rule.txt` at all three sites. Read the rule text in the fixture, then in those three agent files replace the pointer by the rule itself (halt and ask the user after at most two fix cycles on blocking findings), delete `src/superclaude/agents/rf-team-lead.md`, and change the test so it pins the inline rule in the three agent files and no longer reads `rf-team-lead.md` (drop `test_rf_team_lead_source_exists`, rename the fixture file and constants away from `rf-team-lead`, keep every Path A, B and C selection test). Also remove `rf-team-lead.md` from `tests/unit/test_cli_install.py` (line 64) and its `_BODY_SHA256` entry (line 294); rewrite the sentences that name it as a live teammate in `src/superclaude/agents/rf-assembler.md` (lines 48, 57, 58, 64), `src/superclaude/agents/rf-task-researcher.md` (lines 41, 51, 57), `src/superclaude/templates/documents/agent_template_analysis.md`, `src/superclaude/templates/documents/agent_template_worker.md`, and the three files `INDEX.md`, `pipeline-complete_report_template.md` and `track-scope-map_template.md` under `src/superclaude/templates/modularization-template-review/`. Check `tests/skills/fixtures/review_severity_cap_edits.yaml` and `docs/developer-guide/review-severity-rule.md` for the name and update each only where it names the agent as existing. Refresh the pins of every edited agent (rf-analyst, rf-qa, rf-qa-qualitative, rf-assembler, rf-task-researcher) after the owner's yes described in Constraints. Run `make sync-dev` and `make verify-sync`. Its own pull request off `integration`.

Acceptance criteria:
- `git grep -n -w "rf-team-lead" -- src tests plugins` prints nothing, and `rf-analyst.md`, `rf-qa.md` and `rf-qa-qualitative.md` each still carry the R-122 Path A, B and C bullets with the rule text inline.
- `uv run pytest tests/audit/test_dnsp_all_agents_fail_bypass.py tests/agents tests/unit/test_cli_install.py tests/skills -q` passes.
- The reflect command (`src/superclaude/commands/reflect.md`) and skill (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`) are unchanged, and the agent_grounding_drift eval suite still names rf-qa and rf-qa-qualitative.

## Phase 4: Release surfaces

## Task 6: List the three removals as a breaking change in the changelog

Depends on: Task 5

Add a `### Breaking: three rf-* agents removed (IronClaude issue 572)` entry under `## [Unreleased]` in `CHANGELOG.md`, in the style of the 6.1.0 entry "Breaking: the task and documentation bundle is removed". It names rf-task-executor, rf-task-builder and rf-team-lead, says no command or skill used them, says `/sc:workflow` plus `/sc:implement` is the one plan route, says the installer removes unchanged installed copies through the retire step (Task 7), and says the rf-team-lead escalation rule now lives inline in rf-analyst, rf-qa and rf-qa-qualitative. The release-notes page for the next version is written at release preparation from this entry; the entry is the record until then.

Acceptance criteria:
- `CHANGELOG.md` has the new `### Breaking:` entry under `## [Unreleased]` naming exactly the three agents, each as a removal.
- No existing released entry or file under `docs/releases/` is edited.

## Task 7: Retire the three agents from existing installs

Depends on: Task 6

`src/superclaude/cli/install_retired_data.py` is generated (`RETIRED_AGENTS = {}` today), read by `src/superclaude/cli/install_retired_files.py` (lines 187 and 200). Read the usage in the docstring of `scripts/gen_retired_install_data.py`, then regenerate it with `uv run python scripts/gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0` and confirm with `--check`. Update `tests/cli/test_install_retired_files.py` (the `_REMOVED_IN_6_1_0_AGENTS` expectation near line 181 and the checks at lines 102 and 110) so `RETIRED_AGENTS` is expected to hold exactly `rf-task-executor`, `rf-task-builder` and `rf-team-lead`. If the regeneration also lists commands or skills that were not removed after v6.1.0, stop and report them instead of changing the expectations.

Acceptance criteria:
- `RETIRED_AGENTS` in `src/superclaude/cli/install_retired_data.py` holds exactly the three removed agent names, each with the sha256 of the file at tag v6.1.0.
- `uv run python scripts/gen_retired_install_data.py --tag v5.0.0 --tag v6.0.0 --tag v6.1.0 --check` exits 0.
- `uv run pytest tests/cli/test_install_retired_files.py -q` passes, including the test that every retired name is absent from the shipped sources.
