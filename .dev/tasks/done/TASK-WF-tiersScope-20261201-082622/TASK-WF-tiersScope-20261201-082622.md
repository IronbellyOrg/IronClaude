---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-tiersScope-20261201-082622
version: "1"
priority: Medium
created_date: "2026-12-01"
---

# Move the 12 `model: sonnet` agents to `claude-gw-tier1b` and mirror every model line into the plugin copies (issue 916, second part)

Source: ./source.md
Goal: The 12 agents that say `model: sonnet` name `claude-gw-tier1b` in batches, every plugin agent copy carries the same model line as its source, a test enforces that, and the docs and blocker note say the work is done.

## Constraints

- Only these agent files change: the 12 sources named in Tasks 2 to 5 (to `model: claude-gw-tier1b`), their one plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (same line), and the 20 plugin copies named in Task 6 (to `model: inherit`). The 2 `model: opus` agents (`auggie-reviewer.md`, `eval-suite-author.md`), the 3 `issue-worker-t1.md`, `issue-worker-t2.md`, `issue-worker-t3.md` pins, `sc-bare-review`, every per-call alias inside a skill, the 32 source agents that already say `model: inherit`, and every `effort:`, `tools:` and `permissionMode:` line stay as they are.
- An edited `model:` line keeps its position in the frontmatter, and no undated native model id (for example `claude-sonnet-5-5`) is added to any file.
- Edit `src/superclaude/agents/`, `plugins/superclaude/agents/`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Never stage a path under `.claude/` other than `.claude/settings.json`; `make sync-dev` refreshes the ignored dev copies.
- Run every pytest command of this plan with an empty `XDG_CONFIG_HOME` (for example `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest ...`): this workstation's global git ignore otherwise makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail for a reason unrelated to this change.

## Phase 1: Check the callers, then move the 12 agents in batches

## Task 1: Write the caller-override inventory for the 12 agents

Create `.dev/issues/916/caller-override-inventory-tiers.md` and save the sweep command as `.dev/issues/916/sweep-callers-tiers.sh`. The sweep matches each of the 12 names (`audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser`) as plain text in `src/superclaude/skills`, `src/superclaude/commands`, `src/superclaude/cli`, `plugins/superclaude/skills` and `plugins/superclaude/commands`, and keeps the hits that sit within a few lines of a per-call `model` value (a per-call `model` beats the agent's frontmatter). The inventory lists, per agent, each such caller with file and line, or says none was found. It must read and cite `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 (it starts `reflect-reviewer` with per-call model aliases by design, so tier 1b never applies on that path) and the `workflow-reviser` start in `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. It states that the list may be incomplete and the residual risk that `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form cannot be inventoried from the repository.

Acceptance criteria:
- `.dev/issues/916/caller-override-inventory-tiers.md` has one entry for each of the 12 agents, each with either a file and line for every caller that passes a per-call model or the words "none found".
- The file cites `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 7.1 with a line number read from the live file, states that the list may be incomplete, and states the `CLAUDE_CODE_SUBAGENT_MODEL` residual risk.
- `.dev/issues/916/sweep-callers-tiers.sh` exists and rerunning it prints the hits the inventory cites.

## Task 2: Move the canary pair to `claude-gw-tier1b`

Depends on: Task 1

In `src/superclaude/agents/eval-run-reporter.md` and `src/superclaude/agents/eval-docs-loader.md` change the line `model: sonnet` to `model: claude-gw-tier1b`. Run `make sync-dev` after the edit.

Acceptance criteria:
- Each of the two files has exactly one `model:` line and its value is `claude-gw-tier1b`; `git diff --numstat` shows `1 1` for each of them and no other file changed in this task.
- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py tests/agents -q` passes, which shows the policy test accepts the tier id for an ordinary agent and `tests/agents/test_codegraph_rosters.py` still passes.

## Task 3: Move the audit family and its test expectation in the same batch

Depends on: Task 2

In `src/superclaude/agents/audit-analyzer.md`, `audit-comparator.md`, `audit-consolidator.md`, `audit-scanner.md` and `audit-validator.md` (all under `src/superclaude/agents/`) change `model: sonnet` to `model: claude-gw-tier1b`. In `tests/skills/test_model_alias_policy.py` change the assertion in `test_cleanup_audit_docs_match_the_audit_scanner_pin` (line 325, `== "sonnet"`) to expect `claude-gw-tier1b`; update its docstring to say `audit-scanner` names tier 1b so the cleanup-audit docs do not say Haiku, and keep the function name. Run `make sync-dev` after the edits.

Acceptance criteria:
- Each of the five files has exactly one `model:` line with the value `claude-gw-tier1b`, `git diff --numstat` shows `1 1` for each, and the only test line changed is the audit-scanner assertion and its docstring.
- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py tests/audit tests/agents -q` passes.

## Task 4: Move the reviewer family

Depends on: Task 3

In `src/superclaude/agents/confidence-calibrator.md`, `evidence-validator.md`, `reflect-reviewer.md` and `reuse-auditor.md` (all under `src/superclaude/agents/`) change `model: sonnet` to `model: claude-gw-tier1b`. Run `make sync-dev` after the edits.

Acceptance criteria:
- Each of the four files has exactly one `model:` line with the value `claude-gw-tier1b`, and `git diff --numstat` shows `1 1` for each.
- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py tests/cli/reflect tests/troubleshoot tests/pr_submit tests/agents tests/skills/test_review_severity_rule.py tests/skills/test_codegraph_adoption.py tests/skills/test_worker_contract.py -q` passes.

## Task 5: Move `workflow-reviser` together with its plugin mirror

Depends on: Task 4

In `src/superclaude/agents/workflow-reviser.md` and `plugins/superclaude/agents/workflow-reviser.md` change `model: sonnet` to `model: claude-gw-tier1b`. The two files must stay byte-equal, because `tests/agents/test_workflow_reviser_readonly.py` requires it. Run `make sync-dev` after the edits.

Acceptance criteria:
- Both files have exactly one `model:` line with the value `claude-gw-tier1b`, `git diff --numstat` shows `1 1` for each, and `cmp src/superclaude/agents/workflow-reviser.md plugins/superclaude/agents/workflow-reviser.md` prints nothing.
- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/agents/test_workflow_reviser_readonly.py tests/skills/test_model_alias_policy.py -q` passes, and `grep -l '^model: sonnet' src/superclaude/agents/*.md` prints nothing.

## Phase 2: Mirror the model lines into the plugin copies and pin them with a test

## Task 6: Give the 20 plugin agent copies their source's `model: inherit` line

Depends on: Task 5

In each of these files under `plugins/superclaude/agents/` add the line `model: inherit` as the last frontmatter line, directly before the closing `---`: `backend-architect.md`, `business-panel-experts.md`, `deep-research-agent.md`, `deep-research.md`, `devops-architect.md`, `frontend-architect.md`, `learning-guide.md`, `performance-engineer.md`, `pm-agent.md`, `python-expert.md`, `quality-engineer.md`, `refactoring-expert.md`, `repo-index.md`, `requirements-analyst.md`, `root-cause-analyst.md`, `security-engineer.md`, `self-review.md`, `socratic-mentor.md`, `system-architect.md`, `technical-writer.md`. Read each file's frontmatter first: some end with a `tools:` list or other keys, and the new line goes after the last of them. `implement-retry-adviser.md` already says `model: inherit` and is not edited.

Acceptance criteria:
- Each of the 20 files has exactly one `model:` line with the value `inherit`, the line directly before the closing `---`, and `git diff --numstat` shows `1 0` for each; no `tools:`, `effort:` or `permissionMode:` line of any of them changed.
- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/commands/test_help_text_fixes.py tests/skills/test_review_severity_rule.py tests/skills/test_task_workspace_lifecycle.py tests/agents -q` passes, which covers the plugin `pm-agent.md` text checks and the plugin `implement-retry-adviser.md` byte-equality test.

## Task 7: Add the plugin-parity test

Depends on: Task 2, Task 3, Task 4, Task 5, Task 6

In `tests/skills/test_model_alias_policy.py`, directly after `test_every_agent_has_an_explicit_model_outcome` (line 186), add `test_plugin_agent_copies_carry_their_sources_model_line`. For every `plugins/superclaude/agents/*.md` it reads the model with `_frontmatter_model` and compares it with the same file name under `src/superclaude/agents/`; it fails with a message naming each plugin file whose model line differs or whose source is missing, and hard-codes no count. Put a one-line comment above it saying the plugin copies mirror their sources' model line (issue 916). Prove it fails: temporarily change the model line of one plugin copy, see the test fail and name that file, and restore the file byte for byte (compare `git hash-object` before and after).

Acceptance criteria:
- `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills/test_model_alias_policy.py -v` passes and lists the new test as passed.
- The temporary change made the new test fail with the plugin file name in the message, and the restored file has the same `git hash-object` as before; the log is saved under `./artifacts/t7-test.log`.
- `uv run ruff check tests/skills/test_model_alias_policy.py` and `uv run ruff format --check tests/skills/test_model_alias_policy.py` both pass.

## Phase 3: Docs, blocker note and the final gates

## Task 8: Rewrite the documentation sentences that say the 12 agents wait

Depends on: Task 7

In `docs/reference/model-aliases.md` read lines 3, 33, 50 and 194 (they carry the sentences pull request 979 added: the 12 `sonnet` agents wait for issue 932). Rewrite them so they say: the 12 agents now name `claude-gw-tier1b`; issue 932 is done (pull request 983: the proxy serves an agent request for any tier whatever the person's role, while the person's own `/model` choice keeps the role limit); and `test_every_agent_has_an_explicit_model_outcome` and `test_plugin_agent_copies_carry_their_sources_model_line` enforce the model lines. Change only text this edit makes false, and add no undated native model id.

Acceptance criteria:
- `grep -nE "wait(s|ing)? for \[?issue #?932|until \[?issue #?932|after issue #932|keep that alias" docs/reference/model-aliases.md` prints nothing, and the page names `test_plugin_agent_copies_carry_their_sources_model_line` by its function name.
- Positive evidence (M1): `grep -c 'claude-gw-tier1b' docs/reference/model-aliases.md` prints more than it printed before Task 8 (record that number before editing), and `grep -nE '#983|pull request 983' docs/reference/model-aliases.md` prints at least one line, in the sentence that says issue 932 is done.
- `git diff` of the page adds no line containing `claude-sonnet-`, `claude-opus-`, `claude-haiku-` or `claude-fable-` followed by a digit.

## Task 9: Mark the blocker resolved

Depends on: Task 8

At the top of `.dev/issues/916/blocker.md`, directly under the title, add a `## Resolved` section: date 2026-12-01, issue 932 closed by pull request 983, the 12 `sonnet` agents and the `workflow-reviser` plugin mirror moved to `model: claude-gw-tier1b` in this change (branch `clayphi/issue-916-tiers`), and the line "The text below is the history of the blocker." Keep every other line of the file.

Acceptance criteria:
- `.dev/issues/916/blocker.md` starts with its title, then a `## Resolved` section that names issue 932, pull request 983 and the date, and the rest of the file is byte-identical to before (`git diff --numstat` shows only added lines).

## Task 10: Run the final local gates and check the staged set

Depends on: Task 9

Run `make sync-dev`, `make verify-sync`, `make lint`, `uv run ruff format --check tests/skills/test_model_alias_policy.py`, and the wide run `XDG_CONFIG_HOME=$(mktemp -d) uv run pytest tests/skills tests/agents tests/commands tests/audit tests/troubleshoot tests/cli tests/pr_submit tests/unit/test_cli_install.py -q`, saving each output under `./artifacts/t10-gates.log` and `./artifacts/t10-pytest.log`. Then stage `.dev/tasks`, `.dev/issues/916`, `src/superclaude/agents`, `plugins/superclaude/agents`, `tests/skills/test_model_alias_policy.py` and `docs/reference/model-aliases.md`, and save `git diff --cached --name-only` and `git diff --cached --numstat -- src/superclaude/agents plugins/superclaude/agents` under `./artifacts/t10-stage.log`.

Acceptance criteria:
- `make verify-sync`, `make lint` and the format check exit 0, and the wide pytest run reports zero failures.
- `git diff --cached --name-only` lists no path starting with `.claude/` other than `.claude/settings.json`.
- The staged agent files are exactly the 12 sources of Tasks 2 to 5 plus the 21 plugin files of Tasks 5 and 6 (33 in all), with `1 1` for each of the 13 files that changed an existing line and `1 0` for each of the 20 plugin copies that gained a line.
