<!-- /sc:issue feature template (simple). Description revised 2026-11-28 to match the owner's decisions D1 to D13 of 2026-11-27, recorded on issue 915 (links below). The first version of this description is kept in GitHub's edit history. -->

## Feature Summary

Give the agents that today say `model: sonnet` an explicit ccsession tier id (`claude-gw-tier1b`, the tier `sonnet` already resolves to), and give the agents with no `model:` line an explicit `model: inherit` line, so every agent file states its model choice and a test can check it. The agents are not all moved to ccsession ids: the owner revised that target (decision D3 below).

## Problem Statement

The issue #384 policy of 2026-11-05 uses Claude Code aliases. Counted directly on 2026-11-27 (`ls` and `grep` over `src/superclaude/agents/`): the folder holds 50 Markdown files, which are 49 agents plus `README.md` (an index, not an agent). Of the 49 agents, 12 say `model: sonnet`, two say `model: opus` (`auggie-reviewer.md` and `eval-suite-author.md`), three pin tier ids (`issue-worker-t1` to `claude-gw-tier1b`, `issue-worker-t2` to `claude-gw-tier2`, `issue-worker-t3` to `claude-gw-tier2b`) and 32 have no `model:` line and inherit the caller's model. The original text of this issue said 33 without a model line because it counted `README.md`.

Because the aliases resolve to only three tiers, an agent cannot be pointed at a specific model and cannot be varied in an eval. The model choices for evals live in issue #915; this issue only changes the agent files.

## Owner decisions that set this scope

Given in chat on 2026-11-27 and recorded on #915: https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7228132969 (D2 to D10) and https://github.com/IronbellyOrg/IronClaude/issues/915#issuecomment-7229502249 (D11 to D13). D1 is recorded in the earlier comment on #915.

| ID | Owner answer | Effect here |
|---|---|---|
| D1 | Approved. | Primitives may name tier ids and maintained named ids. Surfaces were not narrowed, so the proposal's default applies. |
| D3 | The 32 agents with no `model:` line keep inheriting and get an explicit `model: inherit` line. | No migration of those 32 to ids. A completeness test can enforce one explicit outcome per agent. |
| D4 | A: production accepts failover silently. | No served-model check or warning in production. Eval runs still stop on substitution (that is #915). |
| D5 | Yes: "I don't care about breaking anyone outside the gateway." | Agents may require the gateway. See the open question below about the Member role. |
| D6 | b: keep `opus` as owner-approved exceptions. | `auggie-reviewer` and `eval-suite-author` are not changed. |
| D7 | Follow the caller. | `sc-bare-review` is not edited. |
| D8 | No. | Undated native ids such as `claude-sonnet-5-5` never appear in files. |
| D10 | Keep the pin map. | The three `issue-worker` pins and their tests are not changed. |
| D12 | Accept as exceptions. | Per-call aliases inside skills stay (list below). |
| D13 | Tier ladder for the 14 alias agents. | Each gets the tier its alias already resolves to, so behavior stays the same. Named ids only where an eval gives a reason. |

Readings used where an answer was not literal (the owner may correct them):
- D13 names 14 alias agents (12 `sonnet` and 2 `opus`), and D6 keeps `opus` on two of them. Read as: the 12 `sonnet` agents move to `claude-gw-tier1b`, and the two `opus` agents keep `opus` because D6 is the more specific answer.
- D5 was answered as "breaking anyone outside the gateway is fine". Read broadly: general shipped agents may require the gateway.

## User Story

As an agent evaluator, I want each agent's model choice stated in its file, so that evaluations can compare models and a test can show that no agent was left without a choice.

## Proposed Solution

**Depends on #915.** Migration steps 1 to 4 of the proposal belong to #915. Step 4 (owner approved, D1) is the narrow policy-test change that lets a non-pin agent carry a tier id; without it the frontmatter check and the tier-text check in `tests/skills/test_model_alias_policy.py` fail on `model: claude-gw-tier1b`. The `model: inherit` lines need no such change, because `inherit` is already an allowed value.

Then, in small batches, each with its own revert command:
- the 12 `sonnet` agents change from `model: sonnet` to `model: claude-gw-tier1b`;
- the 32 agents with no `model:` line each get `model: inherit`;
- the two `opus` agents, `sc-bare-review`, the three pins and the per-call aliases in skills stay as they are.

## Acceptance Criteria

- [ ] #915's narrow policy-test change (migration step 4) is merged before the first agent carries a tier id.
- [ ] The 12 `sonnet` agents each say `model: claude-gw-tier1b`: `audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser`. The plugin copy of `workflow-reviser` (`plugins/superclaude/agents/workflow-reviser.md`, the only plugin agent with a model line) changes with it.
- [ ] The 32 agents with no model line each carry `model: inherit`, and a completeness test lists every agent file except `README.md` and fails on a file with no explicit outcome.
- [ ] `auggie-reviewer.md` and `eval-suite-author.md` keep `model: opus`, recorded as owner exceptions (D6). `/sc:auggie-review --revagent sonnet` still overrides per run.
- [ ] The three `issue-worker` pins and their exact-match tests are unchanged (D10).
- [ ] `sc-bare-review` is not edited (D7).
- [ ] The per-call aliases in skills are listed here as exceptions (D12): `src/superclaude/skills/sc-recommend/SKILL.md` line 73 (`model: haiku`), and `src/superclaude/skills/sc-adversarial-protocol/SKILL.md` line 1972, whose text read on 2026-11-27 looks like prose (`"opus or sonnet (highest available)"`), so whether it is a real launch value is UNVERIFIED. Line numbers are as of 2026-11-27; re-check before relying on them.
- [ ] No undated native id (for example `claude-sonnet-5-5`) appears in any file (D8).
- [ ] The audit-scanner assertion in `tests/skills/test_model_alias_policy.py` (`test_cleanup_audit_docs_match_the_audit_scanner_pin`, which expects `sonnet`) changes in the same batch that migrates `audit-scanner`.
- [ ] Before each batch, a caller-override inventory shows no caller still passes a per-call `model:` that defeats the new frontmatter line, including `CLAUDE_CODE_SUBAGENT_MODEL` and its `_FORCE` form, which the repository cannot inventory (stated as a residual risk).
- [ ] Each batch pull request body states the before and after `model:` lines and one revert command, updates `docs/reference/model-aliases.md` in the first batch that changes an id, runs `make sync-dev` and `make verify-sync`, and stages no `.claude/` path.
- [ ] `effort:` lines are unchanged (`issue-worker-t3` `effort: low`, `implement-retry-adviser` `effort: high`).

## Open questions for the owner

1. **Member role and `claude-gw-tier1b`.** D5 was answered for users outside the gateway. Users with the Coder role Member see only Tiers 2 to 4 and cannot be served `claude-gw-tier1b`; the proxy answers HTTP 400 (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, the T1 to T2 fallback, and `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1). Today `sonnet` keeps its inherited model id for them (`docs/reference/model-aliases.md`); whether that id is served to a Member is UNVERIFIED. If it is, moving the 12 `sonnet` agents to `claude-gw-tier1b` would stop those agents for Members.
   **Answered 2026-11-28 (owner, in chat):** not accepted. "The model restrictions based on roles should not extend to models being specified in agents." The role limit is enforced in code (`tier_access` in `src/superclaude/skills/ccsession-tag/models.py`, called by the proxy in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`), so agent files cannot lift it. The change that makes the owner's rule true is issue #932 (https://github.com/IronbellyOrg/IronClaude/issues/932). **The 12-agent move to `claude-gw-tier1b` waits for #932.** The `model: inherit` lines for the 32 agents do not depend on it.
2. **Plugin copies of the 32.** `plugins/superclaude/agents/` holds 22 agent files, and 13 differ from their source. Whether the plugin copies of the 32 inherit agents get the same line, or an owner-approved exception list is used, is not decided (proposal FR-068).

## Out of Scope

- Reflect's `_DEFAULT_MODEL = "opus"` (issue #927).
- The Decide module, and any model beyond stage one of the #915 pilot.
- Migrating the 32 no-line agents to ids (D3), the two `opus` agents (D6), `sc-bare-review` (D7) and the three pins (D10).
- Per-call aliases in skills (D12), until the Agent tool's allowed model list widens.
- Installer rendering of ids at install time.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/agents/*.md`: 12 files change `model: sonnet` to `model: claude-gw-tier1b`; 32 files gain `model: inherit`; `README.md` is excluded from the completeness test.
- `plugins/superclaude/agents/workflow-reviser.md`: mirror of one of the 12.
- `tests/skills/test_model_alias_policy.py`: the audit-scanner assertion, and the new completeness test.
- `docs/reference/model-aliases.md`: updated in the first batch that changes an id.

Quick analysis used Glob, Grep and Read; codegraph and Auggie MCP tools were unavailable.

## Related Issues/PRs

#915 (parent; dependency), #927 (reflect default model, split out by decision D11), #384, #488, #489, #516, #520, #549. Scout also identified possible related issues #393, #546, #408, #395, #517, #392, #737, #769, #879, #339, #609, #710, #523, #901, #834, #668, #512, #346 and #655.

## Priority

Medium: planned feature; this work is blocked by #915 (migration step 4), but no downstream work blocked by this feature is established.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Wait for #915 migration step 4 to merge.
- Step 2: Canary batch: `eval-run-reporter`, then `eval-docs-loader` (report and read roles, low blast radius).
- Step 3: Audit family of five, with the audit-scanner test change in the same batch.
- Step 4: Reviewer family: `confidence-calibrator`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`.
- Step 5: `workflow-reviser` together with its plugin mirror.
- Step 6: The 32 `model: inherit` lines, grouped by real caller and permitted tools, with the completeness test. These do not depend on step 1.

## Test plan

- Tests to add or change: the audit-scanner assertion in `tests/skills/test_model_alias_policy.py`; a completeness test (for example `test_every_agent_has_an_explicit_model_outcome`) over every agent file except `README.md`; a check that each plugin agent model line equals its source, or an explicit exception list (proposal FR-068).
- Regression gate: run the full suite with `uv run pytest`, lint with `make lint`, and synchronization verification with `make verify-sync`.
- How a reviewer verifies: run `uv run pytest tests/skills/test_model_alias_policy.py -v` and the regression gate; pass means zero failures, and the pull request body holds the before and after `model:` lines and the revert command. A live check that one migrated agent runs on the tier it names is UNVERIFIED and needs a ccsession tier workspace.

<!-- sc:issue:create template=issue-feature-simple -->
