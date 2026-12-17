<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Let an agent file name a model or tier its user's role may not pick directly; role tier limits must not apply to agent-specified models. The user's own `/model` choice and start tier remain governed by their role.

## Problem Statement

ccsession limits which tiers a person may use by Coder role. A Member sees Tiers 2, 2b, 3 and 4 only; roles above Member see every tier (`src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1; Coder issue 494 closing comment: member rule `*=tier2:tier2,tier2b,tier3,tier4`). Note: that section currently lists only 2, 3 and 4, omitting 2b. The limit is enforced in code, not in agent files: `tier_access` in `src/superclaude/skills/ccsession-tag/models.py` (line 628), called by the proxy at `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` (line 232), driven by `CCSESSION_TIER_RULES` from the Coder env file. A request for a tier the role may not use is answered with HTTP 400 `ccsession tier1b:` (`src/superclaude/skills/sc-issue-protocol/refs/tiers.md`, T1 to T2 fallback; proxy lines 827–835).

An agent file naming `claude-gw-tier1b`, such as one of the 12 agents moving off `model: sonnet` in #916, stops for a Member.

## User Story

As a Member, I want an agent to use the model or tier named in its agent file regardless of my role's tier limits, so that the agent works without changing what I can select for myself.

## Proposed Solution

The owner decided on 2026-11-28, when asked whether breaking Members is accepted for the move, NO: "The model restrictions based on roles should not extend to models being specified in agents." The decision is recorded in #916 and the comments on [#915](https://github.com/IronbellyOrg/IronClaude/issues/915).

Serve a model or tier named in an agent file whatever the user's role, while preserving the role limit for the person's own `/model` choice and start tier. Resolve the following questions with the owner rather than deciding policy here:

1. Can the proxy tell a request made for an agent from a request the user chose directly? UNVERIFIED: nothing was read that shows a field on the request that says so. If it cannot, the change may have to open a tier to every request that names it, or add a marker on agent requests. That is a policy decision about who may use Tier 1, and it is the owner's. Codebase pass: no agent-origin marker is recognized in the examined proxy request routing: `_post` reads the body `model` field (lines 665–711), and header handling forwards non-hop headers without identifying an agent (lines 598–617). This does not establish what Claude Code sends or whether a trustworthy marker exists.
2. Which side changes: the proxy in this repository (`tier_access` and its caller), the Coder rules in `IronbellyOrg/Coder` (`templates/VSCode-AIDev02/image/aienv.d/defaults.sh`, read-only for this work), or both? Coder is a separate repository.
3. What do Members see in the model picker after the change (unchanged, presumably)?

## Acceptance Criteria

- [ ] A model or tier named in an agent file is served whatever the user's role, subject to the owner's decision on the open policy questions.
- [ ] Role tier limits still govern the person's own `/model` choice and start tier.
- [ ] The 12-agent move in #916 does not break for Members because of their tier access.

## Out of Scope

The three `issue-worker` pins, which already stop with `E-TIER-UNAVAILABLE` by design.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/skills/ccsession-tag/models.py`: `tier_env` reads settings and `tier_access` obtains defined tiers and user access (lines 459–471, 628–632).
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`: curation filters tiers (lines 218–249); request routing and the refusal are at lines 665–711 and 827–835. Named-model fallback selects only allowed tiers (lines 440–457); named models outside allowed tiers can still be forwarded without that fallback (`tests/unit/test_ccsession_tiers.py` lines 3892–3899).
- `tests/unit/test_ccsession_tiers.py`: existing named-model and access tests, including lines 3892–3909.
- Potential separate-repository component, subject to question 2: `IronbellyOrg/Coder` `templates/VSCode-AIDev02/image/aienv.d/defaults.sh` (read-only for this work).

Codegraph: index_state=fresh, access=cli, checked_at=2026-11-28T21:32:42Z; degraded: graph:unlisted. MCP codegraph and Auggie tools were not available; the quick pass used Grep and Read.

## Related Issues/PRs

- IronClaude #915, #916, #488, #311 and #489.
- [Coder #445](https://github.com/IronbellyOrg/Coder/issues/445) and [Coder #494](https://github.com/IronbellyOrg/Coder/issues/494).
- Possible duplicates from the scout, not confirmed: #517, #737, #339, #917, #354, #462, #407 and #765.

## Priority

High: other work is blocked, specifically the 12-agent move in #916 for Members.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Establish whether proxy request origin can be reliably distinguished; bring the three open questions, including any Tier 1 access policy change, to the owner before choosing the design. Inspect request handling in `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` and access settings in `src/superclaude/skills/ccsession-tag/models.py`.
- Step 2: Implement the owner's chosen design in the affected proxy/access components, preserving direct-user restrictions and handling named models as well as tiers; change the Coder side only if the owner decides it is needed. Assumption: a trustworthy way to implement the distinction or an explicitly approved alternative can be established; do not treat an untrusted marker as authorization without review.
- Step 3: Add coverage in `tests/unit/test_ccsession_tiers.py` and verify picker/start-tier behavior against the owner's answers. Assumption: the existing shim fixtures can exercise the approved design.

## Test plan

- Tests to add or change: in `tests/unit/test_ccsession_tiers.py`, cover a Member agent's named tier and model, direct-user denied tier, role start tier and picker behavior according to the approved design; retain named-model fallback regressions. Assumption: the existing shim fixtures can exercise the approved design.
- Regression gate: full suite, lint and sync checks: `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run `uv run pytest tests/unit/test_ccsession_tiers.py -v` and the regression gate; pass means the tests and checks succeed, with agent and direct-user cases proving the approved policy. Assumption: the approved request-origin design is testable with the existing fixtures.

<!-- sc:issue:create template=issue-feature-simple -->
