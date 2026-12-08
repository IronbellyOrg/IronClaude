---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issue916Ironbell-20261201-045608
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Give the 32 agents with no model line an explicit `model: inherit` (issue 916, unblocked part)

Source: ./source.md
Goal: Every agent file in `src/superclaude/agents/` except `README.md` states one explicit `model:` outcome, a test enforces it, and the held move of the 12 `sonnet` agents to `claude-gw-tier1b` is recorded as a blocker on issue 932.

## Constraints

- Only the 32 agents named in Tasks 2 to 6 change. The 12 `model: sonnet` agents, the 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, and every `effort:` line stay as they are.
- The line added is exactly `model: inherit`, placed as the last line of the agent's frontmatter, directly before the closing `---`. No undated native model id (for example `claude-sonnet-5-5`) appears in any file.
- Edit `src/superclaude/` and the one plugin copy named in Task 7 only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- The move of the 12 `sonnet` agents waits for issue 932 (role tier limits must not apply to models named in agent files); the owner answered this on 2026-11-28 and it is out of this plan.

## Phase 1: Record the caller check, then add the explicit lines

## Task 1: Write the caller-override inventory

Create `.dev/issues/916/caller-override-inventory.md`. It states, from `./artifacts/codegraph-grounding.md` (section `## Dependents`) and a fresh Grep of `src/superclaude/skills` and `src/superclaude/commands`, which callers pass a per-call `model` and whether any of them names one of the 32 agents. It must list `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` (dispatch of `merge-executor` with the text `opus or sonnet (highest available)`, the decision D12 exception, not edited), `src/superclaude/skills/sc-recommend/SKILL.md` (unnamed classifier subagent with `model: haiku`), and `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` with `src/superclaude/commands/auggie-review.md` (`--revagent`, which concerns `auggie-reviewer`, an `opus` exception). It must also list `implement-retry-adviser` (`src/superclaude/skills/sc-implement-protocol/refs/retry.md`, lines 187 and 189: the Agent call always passes a per-call `model`, `opus` on the primary ladder and the rung alias on the fallback ladder) and `troubleshoot-analyst` (`src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md`, lines 406 and 414, and `src/superclaude/commands/troubleshoot.md`, line 55: a per-tier override applied only when `--models` is passed) (M1). It also states the residual risk that `CLAUDE_CODE_SUBAGENT_MODEL` and its force form cannot be inventoried from the repository.

Acceptance criteria:
- `.dev/issues/916/caller-override-inventory.md` exists and names each caller above (M1) with its file path and line.
- The file states that `merge-executor`, `implement-retry-adviser` and `troubleshoot-analyst` among the 32 have a caller that can override the new `inherit` line, that this list comes from a per-agent-name sweep of `src/superclaude/skills` and `src/superclaude/commands` and may be incomplete (M1), and states the residual environment-variable risk.

## Task 2: Add `model: inherit` to the 9 engineering persona agents

Depends on: Task 1

In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line: `backend-architect.md`, `devops-architect.md`, `frontend-architect.md`, `performance-engineer.md`, `python-expert.md`, `quality-engineer.md`, `refactoring-expert.md`, `security-engineer.md`, `system-architect.md`.

Acceptance criteria:
- Each of the 9 files has exactly one `model:` line in its frontmatter and its value is `inherit`; no other line of any of them changed (`git diff --stat` shows one added line per file).
- `uv run pytest tests/skills/test_model_alias_policy.py -q` still passes, because `inherit` is an allowed value.

## Task 3: Add `model: inherit` to the 7 analysis and teaching agents

Depends on: Task 1

In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line: `business-panel-experts.md`, `learning-guide.md`, `requirements-analyst.md`, `root-cause-analyst.md`, `self-review.md`, `socratic-mentor.md`, `technical-writer.md`.

Acceptance criteria:
- Each of the 7 files has exactly one `model:` line in its frontmatter and its value is `inherit`; `git diff --stat` shows one added line per file.

## Task 4: Add `model: inherit` to the 4 orchestration agents

Depends on: Task 1

In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line: `debate-orchestrator.md`, `merge-executor.md`, `pm-agent.md`, `repo-index.md`. `merge-executor.md` is dispatched by `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` with its own per-call model text (recorded in Task 1); that skill is not edited.

Acceptance criteria:
- Each of the 4 files has exactly one `model:` line in its frontmatter and its value is `inherit`; `git diff --stat` shows one added line per file.
- `uv run pytest tests/commands/test_help_text_fixes.py tests/skills/test_review_severity_rule.py -q` passes, which covers the `pm-agent.md` text checks.

## Task 5: Add `model: inherit` to the 4 tool-restricted agents

Depends on: Task 1

In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line, after the existing `tools:`, `effort:` and `permissionMode:` lines, which stay unchanged: `implement-retry-adviser.md` (keeps `effort: high`), `troubleshoot-analyst.md` (keeps `permissionMode: plan`), `deep-research.md`, `deep-research-agent.md`.

Acceptance criteria:
- Each of the 4 files has exactly one `model:` line with the value `inherit`, and its `tools:` line and, where present, its `effort:` and `permissionMode:` lines are byte-identical to before.
- `git diff` of `implement-retry-adviser.md` shows only the added `model: inherit` line.

## Task 6: Add `model: inherit` to the 8 `rf-*` agents

Depends on: Task 1

In each of these files under `src/superclaude/agents/` add the line `model: inherit` as the last frontmatter line, after the existing `permissionMode: bypassPermissions` and `tools:` lines, which stay unchanged: `rf-analyst.md`, `rf-assembler.md`, `rf-qa-qualitative.md`, `rf-qa.md`, `rf-task-builder.md`, `rf-task-executor.md`, `rf-task-researcher.md`, `rf-team-lead.md`.

Acceptance criteria:
- Each of the 8 files has exactly one `model:` line with the value `inherit`, and its `tools:` and `permissionMode:` lines are byte-identical to before.
- `grep -L '^model:' src/superclaude/agents/*.md` lists only `src/superclaude/agents/README.md`.

## Task 7: Mirror the line into the plugin copy of `implement-retry-adviser`

Depends on: Task 5

`tests/skills/test_task_workspace_lifecycle.py` (`test_adviser_is_bundled_with_the_plugin_and_selected_by_available_type`, line 919) requires `plugins/superclaude/agents/implement-retry-adviser.md` to be byte-identical to `src/superclaude/agents/implement-retry-adviser.md`. Make the plugin copy equal to the edited source file. The other plugin agent copies stay unchanged (open question 2 of the issue is undecided); `plugins/superclaude/agents/workflow-reviser.md` stays equal to its source, which is not edited.

Acceptance criteria:
- `cmp src/superclaude/agents/implement-retry-adviser.md plugins/superclaude/agents/implement-retry-adviser.md` prints nothing.
- `uv run pytest tests/skills/test_task_workspace_lifecycle.py tests/agents/test_workflow_reviser_readonly.py -q` passes.

## Phase 2: Enforce it and keep the docs true

## Task 8: Add the completeness test

Depends on: Task 6

In `tests/skills/test_model_alias_policy.py` add `test_every_agent_has_an_explicit_model_outcome`, placed beside `test_frontmatter_model_is_an_alias_when_present`. It lists every `src/superclaude/agents/*.md` except `README.md`, reads each with `_frontmatter_model`, and asserts the list of files whose model is `None` is empty, with a failure message naming each file. Add a one-line comment saying the owner decision D3 (issue 915) requires one explicit outcome per agent. Do not hard-code a count of 49.

Acceptance criteria:
- `uv run pytest tests/skills/test_model_alias_policy.py -v` passes, and the new test is in the output as passed.
- With `model: inherit` temporarily removed from one agent file the new test fails and names that file; the file is restored before the task ends (`git diff` shows the line present).
- `make lint` passes for the changed test file.

## Task 9: Update the model-aliases reference page

Depends on: Task 6

In `docs/reference/model-aliases.md` replace the sentence at line 33 ("A missing model field is still skipped; issue #916 owns migration, not this documentation change.") so that it says: skills and commands may still omit `model:`; every agent file except `README.md` now states one explicit `model:` value, `inherit` for the 32 that previously had none, and `tests/skills/test_model_alias_policy.py` (`test_every_agent_has_an_explicit_model_outcome`) enforces it; the 12 `sonnet` agents keep `sonnet` until issue 932 is done. Read the surrounding paragraph and line 17 first and change only text that this edit makes false.

Acceptance criteria:
- `docs/reference/model-aliases.md` no longer says issue 916 "owns migration" and names the completeness test by its function name.
- The file contains no undated native model id that it did not already contain (`git diff` shows none added).

## Phase 3: Record the held part and prove the whole change

## Task 10: Write the blocker for the 12-agent move

Depends on: Task 9

Create `.dev/issues/916/blocker.md` stating: the 12 agents `audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser` (plus the mirror `plugins/superclaude/agents/workflow-reviser.md`) still say `model: sonnet`; the move to `model: claude-gw-tier1b` waits for issue 932, because a Member role gets HTTP 400 for tier 1b and the owner answered on 2026-11-28 that role limits must not apply to models named in agents; issue 932 was open on 2026-12-01 and needs owner policy decisions; when it is done, the move needs the `test_cleanup_audit_docs_match_the_audit_scanner_pin` change in `tests/skills/test_model_alias_policy.py` in the same batch as `audit-scanner`, and the plugin mirror of `workflow-reviser`.

Acceptance criteria:
- `.dev/issues/916/blocker.md` exists, names issue 932 with its open state and date, and lists all 12 agents.
- `grep -l '^model: sonnet' src/superclaude/agents/*.md` lists exactly the 12 files named above and no other.

## Task 11: Sync and run the local gates

Depends on: Task 10

Run `make sync-dev`, then `make verify-sync`, `make lint`, and `uv run pytest tests/skills/test_model_alias_policy.py tests/skills tests/agents tests/commands -q`. Stage `.dev/tasks` and the changed `src/`, `plugins/`, `tests/` and `docs/` files plus `.dev/issues/916/`; stage nothing under `.claude/`.

Acceptance criteria:
- `make verify-sync` and `make lint` exit 0, and the pytest run reports zero failures.
- `git diff --cached --name-only` lists no path starting with `.claude/` other than `.claude/settings.json`.
- The changed agent files are exactly the 32 files of Tasks 2 to 6 under `src/superclaude/agents/` plus `plugins/superclaude/agents/implement-retry-adviser.md`, 33 in all.
