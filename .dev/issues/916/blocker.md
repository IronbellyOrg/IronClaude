# Issue 916: blocker on the move of the 12 `sonnet` agents to `claude-gw-tier1b`

## Resolved

Date: 2026-12-01. Issue 932 is closed by pull request 983 (merged 2026-12-01T06:47Z): the proxy now serves an agent request for any tier whatever the person's role, so the blocker is gone. The 12 `sonnet` agents and the `workflow-reviser` plugin mirror now say `model: claude-gw-tier1b`, moved in this change (branch `clayphi/issue-916-tiers`). The text below is the history of the blocker.

Date: 2026-12-01. Status: BLOCKED (the move is not done; the rest of issue 916 is done in this change).

## What is blocked

These 12 agents still say `model: sonnet`: `audit-analyzer`, `audit-comparator`, `audit-consolidator`, `audit-scanner`, `audit-validator`, `confidence-calibrator`, `eval-docs-loader`, `eval-run-reporter`, `evidence-validator`, `reflect-reviewer`, `reuse-auditor`, `workflow-reviser` (all in `src/superclaude/agents/`). The plugin mirror `plugins/superclaude/agents/workflow-reviser.md` still says `model: sonnet` too. The move would change each line to `model: claude-gw-tier1b`, the tier that `sonnet` already resolves to (owner decision D13 on issue 915).

## Why it is blocked

- A user with the Coder role Member is not allowed tier 1b: the proxy answers HTTP 400 (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, the T1 to T2 fallback; `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1). Today `sonnet` keeps the model the user already has, so the 12 agents work for a Member. With `claude-gw-tier1b` they would stop.
- The owner answered on 2026-11-28 (issue 916, open question 1): "The model restrictions based on roles should not extend to models being specified in agents." The role limit is enforced in code (`tier_access` in `src/superclaude/skills/ccsession-tag/models.py`, called by the proxy in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`), so agent files cannot lift it. The change that makes the owner's rule true is issue 932 (https://github.com/IronbellyOrg/IronClaude/issues/932).
- Issue 932 was OPEN on 2026-12-01 (last updated 2026-11-28T21:34:39Z). It also needs owner policy decisions: whether the proxy can tell an agent request from a user request, and whether the change belongs in this repository or in `IronbellyOrg/Coder`.

## What was done instead

The 32 agents that had no `model:` line now carry `model: inherit`, the completeness test `test_every_agent_has_an_explicit_model_outcome` in `tests/skills/test_model_alias_policy.py` enforces one explicit outcome per agent, and `docs/reference/model-aliases.md` says so. Nothing about the 12 `sonnet` agents, the 2 `opus` owner exceptions, `sc-bare-review`, the 3 `issue-worker` pins or any `effort:` line changed.

## What unblocks it

Issue 932 is done, or the owner decides the 12 agents may break for Members. Then the move runs in the batches of issue 916 (steps 2 to 5): the canary pair (`eval-run-reporter`, `eval-docs-loader`), the audit family of five, the reviewer family of four, then `workflow-reviser` with its plugin mirror.

The audit batch must change `test_cleanup_audit_docs_match_the_audit_scanner_pin` in `tests/skills/test_model_alias_policy.py` (it expects `audit-scanner` to say `sonnet`) in the same batch as `audit-scanner`. The first batch that changes an id also updates `docs/reference/model-aliases.md`, runs `make sync-dev` and `make verify-sync`, and states the before and after `model:` lines and one revert command in its pull request.
