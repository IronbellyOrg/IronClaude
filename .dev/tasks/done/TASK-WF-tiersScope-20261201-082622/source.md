# Issue 916, second part: move the 12 sonnet agents to claude-gw-tier1b

Date: 2026-12-01. Repo: IronbellyOrg/IronClaude. Branch: clayphi/issue-916-tiers, from origin/integration at ded6fe01f. Base for the pull request: integration.

## Why now

Pull request 979 gave the 32 agents with no model line an explicit `model: inherit` and left the 12 agents that say `model: sonnet` alone, because moving them to `claude-gw-tier1b` would have stopped them for users with the Coder role Member (the proxy answers HTTP 400 for tier 1b). Issue 932 is closed: pull request 983 (merged 2026-12-01T06:47Z) makes the proxy serve an agent request for any tier whatever the person's role, using the header `x-claude-code-agent-id`. The blocker in `.dev/issues/916/blocker.md` is gone. The owner decision D13 on issue 915 says each agent that carries an alias gets the tier its alias already resolves to, so behaviour does not change: `sonnet` resolves to `claude-gw-tier1b`.

## Scope

1. The 12 agents in `src/superclaude/agents/` whose frontmatter says `model: sonnet` change to exactly `model: claude-gw-tier1b`, in these batches (one task each, in this order):
   - Canary pair: `eval-run-reporter.md`, `eval-docs-loader.md`.
   - Audit family of five: `audit-analyzer.md`, `audit-comparator.md`, `audit-consolidator.md`, `audit-scanner.md`, `audit-validator.md`. In the same batch, `test_cleanup_audit_docs_match_the_audit_scanner_pin` in `tests/skills/test_model_alias_policy.py` (it asserts `audit-scanner` says `sonnet`, around line 318) changes to expect `claude-gw-tier1b`; its docstring and name may keep saying the pin.
   - Reviewer family of four: `confidence-calibrator.md`, `evidence-validator.md`, `reflect-reviewer.md`, `reuse-auditor.md`.
   - `workflow-reviser.md` together with its plugin mirror `plugins/superclaude/agents/workflow-reviser.md` (an existing test, `tests/agents/test_workflow_reviser_readonly.py`, requires the plugin copy to be byte-equal to the source).
2. Plugin copies: every agent copy in `plugins/superclaude/agents/` gets the same `model:` line as its source in `src/superclaude/agents/` (the owner's question on plugin copies was not answered; this is the supervising session's recommendation and changes no behaviour for the `inherit` agents). Today `implement-retry-adviser.md` already has `model: inherit`, `workflow-reviser.md` has `model: sonnet` (moves with item 1), and these 20 plugin copies have no model line and get `model: inherit` as the last frontmatter line, directly before the closing `---`: backend-architect, business-panel-experts, deep-research-agent, deep-research, devops-architect, frontend-architect, learning-guide, performance-engineer, pm-agent, python-expert, quality-engineer, refactoring-expert, repo-index, requirements-analyst, root-cause-analyst, security-engineer, self-review, socratic-mentor, system-architect, technical-writer. A new test in `tests/skills/test_model_alias_policy.py`, placed beside `test_every_agent_has_an_explicit_model_outcome`, fails any plugin agent copy (README excluded) whose model line differs from its source's, naming the file.
3. Caller-override inventory before the first edit: for each of the 12 agents, which caller passes a per-call `model` that defeats the new frontmatter line (a per-call model beats frontmatter), by a per-agent-name sweep of `src/superclaude/skills`, `src/superclaude/commands` and `src/superclaude/cli`, recorded in `.dev/issues/916/caller-override-inventory-tiers.md`. Known so far (read these, re-check them): the reflect protocol (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 7.1) starts `reflect-reviewer` with per-call model aliases by design; `src/superclaude/skills/sc-implement-protocol/refs/retry.md` lines 187 and 189 are for `implement-retry-adviser` (already `inherit`, not one of the 12). The inventory states the residual risk of `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form, which the repository cannot inventory.
4. `docs/reference/model-aliases.md`: text added by pull request 979 says the 12 `sonnet` agents wait for issue 932 (lines 3, 33, 50 and 150 at the time of writing). Rewrite those sentences so they say the 12 agents now name `claude-gw-tier1b`, issue 932 is done (pull request 983), and `test_every_agent_has_an_explicit_model_outcome` plus the new plugin-parity test enforce the model lines. Read each line first; change only text this edit makes false. No undated native model id (for example `claude-sonnet-5-5`) is added anywhere.
5. `.dev/issues/916/blocker.md`: add a short `Resolved` section at the top (date 2026-12-01, issue 932 closed by pull request 983, the move done in this change) and keep the rest as history.

## Constraints

- Do not touch the 2 `opus` owner exceptions (`auggie-reviewer.md`, `eval-suite-author.md`), `sc-bare-review`, the 3 `issue-worker-t1/t2/t3.md` pins, any per-call alias inside a skill, any `effort:`, `tools:` or `permissionMode:` line, or the 32 source agents that already say `model: inherit`.
- The edited line is exactly `model: claude-gw-tier1b` (12 source files and the one plugin mirror) or exactly `model: inherit` (the 20 plugin copies), and it keeps its position in the frontmatter.
- Edit `src/superclaude/`, `plugins/superclaude/agents/`, the one test file, `docs/reference/model-aliases.md` and `.dev/issues/916/` only. Run `make sync-dev` and `make verify-sync`; stage nothing under `.claude/` except `.claude/settings.json`.
- The final local gates: `uv run pytest tests/skills/test_model_alias_policy.py`, `make lint`, `uv run ruff format --check` on the changed Python file, `make verify-sync`, and a wide run of `tests/skills tests/agents tests/commands tests/audit tests/troubleshoot tests/cli tests/pr_submit tests/unit/test_cli_install.py` with an empty `XDG_CONFIG_HOME` (this workstation's global git ignore makes `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` fail otherwise).

## Outside the plan (done by the agent afterwards)

A live proof through the gateway in a fresh session whose `CCSESSION_TIER_RULES` is the Member rule `*=tier2:tier2,tier2b,tier3,tier4`, calling at least two moved agents with no model argument, with the proxy log showing tier 1b served them, saved under `.dev/issues/916/`; then the pull request with `/sc:pr-submit --monitor 3`, every review comment handled, no merge, and `.dev/issues/916/result.md` rewritten when green.

## Revision 1

- Replaces package: TASK-WF-tiersScope-20261201-064958 (archived under .dev/tasks/archive/TASK-WF-tiersScope-20261201-064958/)
- Review report: .dev/reflect/pre-tiersScope-20261201065454/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
